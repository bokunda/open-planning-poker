using System.Security.Cryptography;
using System.Text;
using System.Text.Json;
using System.Threading.Channels;
using Microsoft.Extensions.Options;
using OpenPlanningPoker.GameEngine.Application.Features.Integrations.Chat;
using OpenPlanningPoker.GameEngine.Application.Features.Integrations.Jira;
using OpenPlanningPoker.GameEngine.Domain.Integrations;
using OpenPlanningPoker.GameEngine.GraphQL.Features.Games;

namespace OpenPlanningPoker.GameEngine.GraphQL.Features.Integrations;

/// <summary>Reveal results wait here, so a reveal never waits for Slack.</summary>
public sealed class ChatNotificationQueue : IChatNotifications
{
    private readonly Channel<Guid> _channel = Channel.CreateBounded<Guid>(new BoundedChannelOptions(500) { FullMode = BoundedChannelFullMode.DropOldest });
    public ChannelReader<Guid> Reader => _channel.Reader;
    public void TicketRevealed(Guid ticketId) => _channel.Writer.TryWrite(ticketId);
}

/// <summary>Posts each queued reveal to the Slack thread the game was started from (OPP-22).</summary>
public sealed class ChatNotificationWorker(ChatNotificationQueue queue, IServiceScopeFactory scopes, ILogger<ChatNotificationWorker> logger) : BackgroundService
{
    protected override async Task ExecuteAsync(CancellationToken stoppingToken)
    {
        await foreach (var ticketId in queue.Reader.ReadAllAsync(stoppingToken))
        {
            try
            {
                using var scope = scopes.CreateScope();
                await scope.ServiceProvider.GetRequiredService<ChatGameService>().PostResultAsync(ticketId, stoppingToken);
            }
            catch (Exception ex) when (ex is not OperationCanceledException)
            {
                logger.LogWarning(ex, "Could not post the result of ticket {TicketId} to chat", ticketId);
            }
        }
    }
}

[MutationType]
public class ChatMutations
{
    /// <summary>
    /// Makes the caller the host of a game started from Slack, with the one-time link from the Slack message.
    /// False when the game already has a host or the link is not valid.
    /// </summary>
    public async Task<FieldResult<bool, ApplicationError>> ClaimGameHostAsync(
        [Service] ChatGameService chat,
        [Service] IGameAccessService gameAccess,
        [Service] ITopicEventSender eventSender,
        [Required] Guid gameId,
        [Required] string token,
        CancellationToken cancellationToken = default)
    {
        if (gameAccess.EnsureAuthenticated() is { } accessError) return accessError;
        var claimed = await chat.ClaimHostAsync(gameId, token, gameAccess.CurrentUserId, cancellationToken);
        if (claimed) await eventSender.PublishAsync(gameId, GameChangeKind.Game, cancellationToken: cancellationToken);
        return claimed;
    }
}

public static class ChatIntegrationEndpoints
{
    public static IServiceCollection AddChatIntegrations(this IServiceCollection services)
    {
        services.AddSingleton<ChatNotificationQueue>();
        services.AddSingleton<IChatNotifications>(sp => sp.GetRequiredService<ChatNotificationQueue>());
        services.AddHostedService<ChatNotificationWorker>();
        return services;
    }

    public static void MapChatIntegrations(this WebApplication app)
    {
        var slack = app.MapGroup("/integrations/slack");
        slack.MapGet("/install", SlackInstall);
        slack.MapGet("/oauth", SlackOAuthAsync);
        slack.MapPost("/commands", SlackCommandAsync);
        slack.MapPost("/events", SlackEventsAsync);
        slack.MapPost("/interactions", SlackInteractionsAsync);
    }

    // ---- Slack (OPP-22) ----

    private static IResult SlackInstall(IOptions<ChatOptions> options, ISecretProtector protector)
    {
        var o = options.Value;
        if (!o.SlackEnabled) return Results.NotFound();
        var state = protector.ProtectState("slack-install", TimeSpan.FromMinutes(15));
        var url = "https://slack.com/oauth/v2/authorize"
            + $"?client_id={Uri.EscapeDataString(o.SlackClientId)}"
            + "&scope=" + Uri.EscapeDataString("commands,chat:write,chat:write.public")
            + $"&redirect_uri={Uri.EscapeDataString(o.SlackRedirectUri)}"
            + $"&state={Uri.EscapeDataString(state)}";
        return Results.Redirect(url);
    }

    private static async Task<IResult> SlackOAuthAsync(
        string? code, string? state, string? error,
        IOptions<ChatOptions> options, ISecretProtector protector, ISlackApi slack, ChatGameService chat, CancellationToken cancellationToken)
    {
        if (!options.Value.SlackEnabled) return Results.NotFound();
        if (error is not null || code is null || state is null || protector.UnprotectState(state) != "slack-install")
        {
            return Page("Slack was not connected", "The installation was cancelled or the link expired. Start again from the install link.");
        }
        try
        {
            var result = await slack.ExchangeCodeAsync(code, cancellationToken);
            await chat.SaveSlackInstallationAsync(result, cancellationToken);
            return Page("Open Planning Poker is in Slack",
                $"It is installed in {System.Net.WebUtility.HtmlEncode(result.WorkspaceName)}. In any channel, type <code>/poker Sprint 43</code> to start a game.");
        }
        catch (ChatApiException)
        {
            return Page("Slack was not connected", "Slack did not accept the installation. Try again.");
        }
    }

    /// <summary>The body of a request signed with the app's signing secret, or null when the signature is not valid.</summary>
    private static async Task<string?> ReadSignedBodyAsync(HttpRequest request, ChatOptions options, CancellationToken cancellationToken)
    {
        request.EnableBuffering();
        using var reader = new StreamReader(request.Body, Encoding.UTF8, leaveOpen: true);
        var body = await reader.ReadToEndAsync(cancellationToken);
        return SlackSignature.IsValid(options.SlackSigningSecret, request.Headers["X-Slack-Request-Timestamp"], request.Headers["X-Slack-Signature"], body, DateTimeOffset.UtcNow)
            ? body
            : null;
    }

    public static async Task<IResult> SlackCommandAsync(
        HttpRequest request, IOptions<ChatOptions> options, ChatGameService chat, ISlackApi slack, CancellationToken cancellationToken)
    {
        var o = options.Value;
        if (!o.SlackEnabled) return Results.NotFound();
        if (await ReadSignedBodyAsync(request, o, cancellationToken) is not { } body) return Results.Unauthorized();

        var form = System.Web.HttpUtility.ParseQueryString(body);
        var workspaceId = form["team_id"] ?? string.Empty;
        var channelId = form["channel_id"] ?? string.Empty;
        var userId = form["user_id"] ?? string.Empty;
        var name = (form["text"] ?? string.Empty).Trim();

        if (SlackHelp.IsHelp(name)) return Ephemeral(SlackHelp.Text);

        var botToken = await chat.GetSlackBotTokenAsync(workspaceId, cancellationToken);
        if (botToken is null)
        {
            return Ephemeral($"Open Planning Poker is not installed in this workspace yet: {o.ApiUrl.TrimEnd('/')}/integrations/slack/install");
        }

        var game = await chat.StartGameAsync(name, cancellationToken);
        var title = string.IsNullOrWhiteSpace(name) ? "Planning poker" : name;
        var text = $"<@{userId}> started planning poker: *{Escape(title)}*";
        object[] blocks =
        [
            new { type = "section", text = new { type = "mrkdwn", text } },
            new
            {
                type = "actions",
                elements = new object[] { new { type = "button", text = new { type = "plain_text", text = "Join" }, url = game.JoinUrl, style = "primary", action_id = "join" } }
            },
        ];

        var shared = true;
        try
        {
            var ts = await slack.PostMessageAsync(botToken, channelId, text, blocks, null, cancellationToken);
            await chat.RecordPostAsync(ChatPost.Create(game.GameId, ChatProviders.Slack, workspaceId, channelId, ts), cancellationToken);
        }
        catch (ChatApiException)
        {
            shared = false; // e.g. a private channel the app was not added to
        }

        var hostLink = $"<{game.HostUrl}|Open as host>";
        return Ephemeral(shared
            ? $"Your game is ready. {hostLink} (only you see this link; the first person to open it becomes the host). Results are posted in the thread after each reveal."
            : $"Your game is ready, but I could not post in this channel (add the app to it with /invite). Share this link: {game.JoinUrl}  {hostLink} (only you see this).");
    }

    /// <summary>
    /// Slack Events API: answers the URL check and forgets the bot token of a workspace that uninstalled the app or
    /// revoked its tokens.
    /// </summary>
    public static async Task<IResult> SlackEventsAsync(
        HttpRequest request, IOptions<ChatOptions> options, ChatGameService chat, CancellationToken cancellationToken)
    {
        var o = options.Value;
        if (!o.SlackEnabled) return Results.NotFound();
        if (await ReadSignedBodyAsync(request, o, cancellationToken) is not { } body) return Results.Unauthorized();

        SlackEvent slackEvent;
        try
        {
            using var document = JsonDocument.Parse(body);
            slackEvent = SlackEvents.Read(document.RootElement);
        }
        catch (JsonException)
        {
            return Results.BadRequest();
        }

        switch (slackEvent)
        {
            case SlackEvent.UrlVerification(var challenge):
                return Results.Text(challenge, "text/plain");
            case SlackEvent.Uninstalled(var workspaceId):
                await chat.RemoveSlackInstallationAsync(workspaceId, cancellationToken);
                return Results.Ok();
            default:
                return Results.Ok();
        }
    }

    /// <summary>
    /// Slack interactivity. The only interactive element is the Join button, which is a link, so nothing has to
    /// happen: Slack only needs a 200 to stop showing a warning next to it.
    /// </summary>
    public static async Task<IResult> SlackInteractionsAsync(HttpRequest request, IOptions<ChatOptions> options, CancellationToken cancellationToken)
    {
        var o = options.Value;
        if (!o.SlackEnabled) return Results.NotFound();
        return await ReadSignedBodyAsync(request, o, cancellationToken) is null ? Results.Unauthorized() : Results.Ok();
    }

    private static IResult Ephemeral(string text) => Results.Json(new { response_type = "ephemeral", text });

    private static string Escape(string text) => text.Replace("&", "&amp;").Replace("<", "&lt;").Replace(">", "&gt;");

    private static IResult Page(string title, string message) => Results.Content(
        $"<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"><title>{title}</title>"
        + "<style>body{font-family:system-ui,sans-serif;display:grid;place-items:center;min-height:90vh;margin:0;color:#18152b}main{max-width:460px;padding:24px;text-align:center}</style></head>"
        + $"<body><main><h1>{title}</h1><p>{message}</p><p><a href=\"https://openplanningpoker.com/\">Open Planning Poker</a></p></main></body></html>",
        "text/html; charset=utf-8");
}

/// <summary>Slack request signing: v0 HMAC-SHA256 of "v0:timestamp:body", at most 5 minutes old.</summary>
public static class SlackSignature
{
    public static bool IsValid(string signingSecret, string? timestamp, string? signature, string body, DateTimeOffset now)
    {
        if (string.IsNullOrEmpty(timestamp) || string.IsNullOrEmpty(signature) || !long.TryParse(timestamp, out var seconds)) return false;
        if (Math.Abs(now.ToUnixTimeSeconds() - seconds) > 300) return false;
        using var hmac = new HMACSHA256(Encoding.UTF8.GetBytes(signingSecret));
        var expected = "v0=" + Convert.ToHexString(hmac.ComputeHash(Encoding.UTF8.GetBytes($"v0:{timestamp}:{body}"))).ToLowerInvariant();
        return CryptographicOperations.FixedTimeEquals(Encoding.ASCII.GetBytes(expected), Encoding.ASCII.GetBytes(signature));
    }
}

/// <summary>What <c>/poker help</c> answers, only to the person who asked.</summary>
public static class SlackHelp
{
    public const string Text =
        "*Open Planning Poker*\n"
        + "• `/poker Sprint 43` starts a room named Sprint 43 and posts a *Join* button in this channel.\n"
        + "• `/poker` alone starts a room called Planning poker.\n"
        + "• Only you get the *Open as host* link: the first person to open it runs the game.\n"
        + "• After each reveal, the ticket and its estimate are posted in the thread.\n"
        + "• In a private channel, add the app first with `/invite @Open Planning Poker`.\n"
        + "Help and privacy: https://openplanningpoker.com/";

    public static bool IsHelp(string text) => text.Trim().ToLowerInvariant() is "help" or "-h" or "--help" or "?";
}

public abstract record SlackEvent
{
    public sealed record UrlVerification(string Challenge) : SlackEvent;

    /// <summary><c>app_uninstalled</c> or <c>tokens_revoked</c>: the workspace's bot token is no longer valid.</summary>
    public sealed record Uninstalled(string WorkspaceId) : SlackEvent;

    public sealed record Other : SlackEvent;
}

public static class SlackEvents
{
    public static SlackEvent Read(JsonElement root)
    {
        var type = String(root, "type");
        if (type == "url_verification") return new SlackEvent.UrlVerification(String(root, "challenge") ?? string.Empty);
        if (type != "event_callback" || !root.TryGetProperty("event", out var inner)) return new SlackEvent.Other();

        var workspaceId = String(root, "team_id");
        if (string.IsNullOrEmpty(workspaceId)) return new SlackEvent.Other();
        return String(inner, "type") switch
        {
            "app_uninstalled" => new SlackEvent.Uninstalled(workspaceId),
            // Only the bot token is stored, so revoking user tokens alone changes nothing.
            "tokens_revoked" when inner.TryGetProperty("tokens", out var tokens)
                && tokens.TryGetProperty("bot", out var bot) && bot.ValueKind == JsonValueKind.Array && bot.GetArrayLength() > 0
                => new SlackEvent.Uninstalled(workspaceId),
            _ => new SlackEvent.Other(),
        };
    }

    private static string? String(JsonElement element, string name) =>
        element.ValueKind == JsonValueKind.Object && element.TryGetProperty(name, out var value) && value.ValueKind == JsonValueKind.String
            ? value.GetString()
            : null;
}

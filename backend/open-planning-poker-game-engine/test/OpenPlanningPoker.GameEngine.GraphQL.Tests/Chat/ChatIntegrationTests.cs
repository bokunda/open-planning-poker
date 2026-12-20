using System.Security.Cryptography;
using System.Text;
using System.Text.Json;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Http.HttpResults;
using Microsoft.Extensions.Options;
using OpenPlanningPoker.GameEngine.Application.Features.Integrations.Chat;
using OpenPlanningPoker.GameEngine.Domain.Abstractions;
using OpenPlanningPoker.GameEngine.Domain.Games;
using OpenPlanningPoker.GameEngine.Domain.Integrations;
using OpenPlanningPoker.GameEngine.GraphQL.Features.Integrations;
using Xunit;

namespace OpenPlanningPoker.GameEngine.GraphQL.Tests.Chat;

/// <summary>Slack request signing, events, help, host claims of Slack games and the posted results (OPP-22).</summary>
public class ChatIntegrationTests
{
    private const string Secret = "8f742231b10e8888abcd99yyyzzz85a5";

    private static string Sign(string timestamp, string body)
    {
        using var hmac = new HMACSHA256(Encoding.UTF8.GetBytes(Secret));
        return "v0=" + Convert.ToHexString(hmac.ComputeHash(Encoding.UTF8.GetBytes($"v0:{timestamp}:{body}"))).ToLowerInvariant();
    }

    [Fact]
    public void SlackSignature_AcceptsASignedRecentRequest_AndRejectsTamperingAndReplays()
    {
        var now = DateTimeOffset.UtcNow;
        var timestamp = now.ToUnixTimeSeconds().ToString();
        const string body = "team_id=T1&channel_id=C1&user_id=U1&text=Sprint+43";
        var signature = Sign(timestamp, body);

        Assert.True(SlackSignature.IsValid(Secret, timestamp, signature, body, now));
        Assert.False(SlackSignature.IsValid(Secret, timestamp, signature, body + "&x=1", now));
        Assert.False(SlackSignature.IsValid("other-secret", timestamp, signature, body, now));
        Assert.False(SlackSignature.IsValid(Secret, timestamp, signature, body, now.AddMinutes(6)));
        Assert.False(SlackSignature.IsValid(Secret, null, signature, body, now));
    }

    [Fact]
    public void HostClaim_WorksOnce_ForTheRightToken_BeforeItExpires()
    {
        var hash = Convert.ToHexString(SHA256.HashData(Encoding.UTF8.GetBytes("token")));
        var game = Game.CreateUnclaimed("Sprint 43", "", hash, DateTimeOffset.UtcNow.AddDays(7));
        var player = Guid.NewGuid();

        Assert.False(game.TryClaimHost(Convert.ToHexString(SHA256.HashData(Encoding.UTF8.GetBytes("wrong"))), player, DateTimeOffset.UtcNow));
        Assert.True(game.TryClaimHost(hash, player, DateTimeOffset.UtcNow));
        Assert.Equal(player, game.HostId);
        Assert.False(game.TryClaimHost(hash, Guid.NewGuid(), DateTimeOffset.UtcNow));
        Assert.Equal(player, game.HostId);

        var expired = Game.CreateUnclaimed("Old", "", hash, DateTimeOffset.UtcNow.AddDays(-1));
        Assert.False(expired.TryClaimHost(hash, player, DateTimeOffset.UtcNow));
    }

    [Fact]
    public void ResultText_ShowsTheEstimateSpreadAndVotes()
    {
        Assert.Equal("*OPP-1 Login*: estimate *5* (close to consensus). Votes: 3, 5 ×2",
            ChatGameService.ResultText("OPP-1 Login", ["5", "3", "5"]));
        Assert.Equal("*Empty*: nobody voted.", ChatGameService.ResultText("Empty", []));
    }

    // ---- Endpoints (Slack App Directory review) ----

    private static readonly IOptions<ChatOptions> Enabled = Options.Create(new ChatOptions
    {
        SlackClientId = "id",
        SlackClientSecret = "secret",
        SlackSigningSecret = Secret,
    });

    private static HttpRequest Request(string body, bool signed = true)
    {
        var context = new DefaultHttpContext();
        var timestamp = DateTimeOffset.UtcNow.ToUnixTimeSeconds().ToString();
        context.Request.Method = "POST";
        context.Request.Body = new MemoryStream(Encoding.UTF8.GetBytes(body));
        context.Request.Headers["X-Slack-Request-Timestamp"] = timestamp;
        context.Request.Headers["X-Slack-Signature"] = signed ? Sign(timestamp, body) : Sign(timestamp, body + "tampered");
        return context.Request;
    }

    // Only the chat repository and the unit of work are used by these endpoints; the rest stays null so that
    // starting a game by mistake fails the test.
    private static ChatGameService Service(FakeChatRepository repository) =>
        new(Enabled, null!, null!, null!, null!, repository, null!, null!, new FakeUnitOfWork());

    [Fact]
    public async Task Events_RejectAnUnsignedRequest()
    {
        var repository = FakeChatRepository.With("T1");
        var result = await ChatIntegrationEndpoints.SlackEventsAsync(
            Request("""{"type":"event_callback","team_id":"T1","event":{"type":"app_uninstalled"}}""", signed: false),
            Enabled, Service(repository), CancellationToken.None);

        Assert.IsType<UnauthorizedHttpResult>(result);
        Assert.Single(repository.Installations);
    }

    [Fact]
    public async Task Events_AnswerTheUrlVerificationChallenge()
    {
        var result = await ChatIntegrationEndpoints.SlackEventsAsync(
            Request("""{"token":"x","challenge":"3eZbrw1aBm2rZgRNFdxV2595E9CY3gmdALWMmHkvFXO7tYXAYM8P","type":"url_verification"}"""),
            Enabled, Service(new FakeChatRepository()), CancellationToken.None);

        var text = Assert.IsType<ContentHttpResult>(result);
        Assert.Equal("3eZbrw1aBm2rZgRNFdxV2595E9CY3gmdALWMmHkvFXO7tYXAYM8P", text.ResponseContent);
    }

    [Fact]
    public async Task Events_AppUninstalled_DeletesTheWorkspacesBotToken()
    {
        var repository = FakeChatRepository.With("T1", "T2");
        var result = await ChatIntegrationEndpoints.SlackEventsAsync(
            Request("""{"type":"event_callback","team_id":"T1","event":{"type":"app_uninstalled"}}"""),
            Enabled, Service(repository), CancellationToken.None);

        Assert.IsType<Ok>(result);
        Assert.Equal(["T2"], repository.Installations.Select(item => item.WorkspaceId));
    }

    [Fact]
    public async Task Events_TokensRevoked_DeletesTheBotToken_ButNotForUserTokensOnly()
    {
        var repository = FakeChatRepository.With("T1");
        await ChatIntegrationEndpoints.SlackEventsAsync(
            Request("""{"type":"event_callback","team_id":"T1","event":{"type":"tokens_revoked","tokens":{"oauth":["U1"],"bot":[]}}}"""),
            Enabled, Service(repository), CancellationToken.None);
        Assert.Single(repository.Installations);

        await ChatIntegrationEndpoints.SlackEventsAsync(
            Request("""{"type":"event_callback","team_id":"T1","event":{"type":"tokens_revoked","tokens":{"bot":["B1"]}}}"""),
            Enabled, Service(repository), CancellationToken.None);
        Assert.Empty(repository.Installations);
    }

    [Fact]
    public async Task Events_UninstallOfAnUnknownWorkspace_IsAcknowledged()
    {
        var result = await ChatIntegrationEndpoints.SlackEventsAsync(
            Request("""{"type":"event_callback","team_id":"T9","event":{"type":"app_uninstalled"}}"""),
            Enabled, Service(new FakeChatRepository()), CancellationToken.None);

        Assert.IsType<Ok>(result);
    }

    [Fact]
    public async Task Interactions_AcknowledgeASignedClick_AndRejectAnUnsignedOne()
    {
        var body = "payload=" + Uri.EscapeDataString("""{"type":"block_actions","actions":[{"action_id":"join"}]}""");
        Assert.IsType<Ok>(await ChatIntegrationEndpoints.SlackInteractionsAsync(Request(body), Enabled, CancellationToken.None));
        Assert.IsType<UnauthorizedHttpResult>(await ChatIntegrationEndpoints.SlackInteractionsAsync(Request(body, signed: false), Enabled, CancellationToken.None));
    }

    [Theory]
    [InlineData("help")]
    [InlineData(" HELP ")]
    public async Task PokerHelp_AnswersOnlyTheCaller_AndStartsNoGame(string text)
    {
        var body = "team_id=T1&channel_id=C1&user_id=U1&text=" + Uri.EscapeDataString(text);
        var result = await ChatIntegrationEndpoints.SlackCommandAsync(
            Request(body), Enabled, Service(FakeChatRepository.With("T1")), null!, CancellationToken.None);

        var json = JsonSerializer.Serialize(Assert.IsAssignableFrom<IValueHttpResult>(result).Value);
        Assert.Contains("\"response_type\":\"ephemeral\"", json);
        Assert.Contains("/poker Sprint 43", json);
    }

    [Fact]
    public async Task PokerCommand_RejectsAnUnsignedRequest()
    {
        var result = await ChatIntegrationEndpoints.SlackCommandAsync(
            Request("team_id=T1&text=help", signed: false), Enabled, Service(new FakeChatRepository()), null!, CancellationToken.None);

        Assert.IsType<UnauthorizedHttpResult>(result);
    }

    private sealed class FakeChatRepository : IChatIntegrationRepository
    {
        public List<SlackInstallation> Installations { get; } = [];

        public static FakeChatRepository With(params string[] workspaceIds)
        {
            var repository = new FakeChatRepository();
            foreach (var id in workspaceIds)
            {
                var installation = SlackInstallation.Create(id);
                installation.Update(id, "protected");
                repository.Installations.Add(installation);
            }
            return repository;
        }

        public Task<SlackInstallation?> GetSlackInstallationAsync(string workspaceId, CancellationToken cancellationToken = default) =>
            Task.FromResult(Installations.FirstOrDefault(item => item.WorkspaceId == workspaceId));

        public void AddSlackInstallation(SlackInstallation installation) => Installations.Add(installation);
        public void RemoveSlackInstallation(SlackInstallation installation) => Installations.Remove(installation);
        public Task<ChatPost?> GetPostAsync(Guid gameId, CancellationToken cancellationToken = default) => Task.FromResult<ChatPost?>(null);
        public void AddPost(ChatPost post) { }
    }

    private sealed class FakeUnitOfWork : IUnitOfWork
    {
        public Task<int> SaveChangesAsync(CancellationToken cancellationToken = default) => Task.FromResult(1);
    }
}

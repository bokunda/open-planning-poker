using System.Text.Json;
using OpenPlanningPoker.GameEngine.Application.Features.Teams;

namespace OpenPlanningPoker.GameEngine.Application.UnitTests.Integrations;

/// <summary>Session summaries reach Slack and old Office 365 connectors as text, Teams Workflows as an Adaptive Card.</summary>
public class WebhookPayloadTests
{
    private static JsonElement Serialize(string url, string text) =>
        JsonSerializer.SerializeToElement(WebhookPayload.For(url, text), new JsonSerializerOptions(JsonSerializerDefaults.Web));

    [Theory]
    [InlineData("https://hooks.slack.com/services/T0/B0/x")]
    [InlineData("https://contoso.webhook.office.com/webhookb2/x")]
    public void Slack_and_connectors_get_plain_text(string url)
    {
        var json = Serialize(url, "Sprint 43 is done\nResults: https://app");

        json.GetProperty("text").GetString().ShouldBe("Sprint 43 is done\nResults: https://app");
        json.TryGetProperty("attachments", out _).ShouldBeFalse();
    }

    [Theory]
    [InlineData("https://prod-12.westeurope.logic.azure.com:443/workflows/abc/triggers/manual/paths/invoke?sig=x")]
    [InlineData("https://default123.environment.api.powerplatform.com/powerautomate/automations/direct/workflows/abc")]
    public void Teams_workflows_get_an_adaptive_card_with_one_block_per_line(string url)
    {
        var json = Serialize(url, "Sprint 43 is done\n\nResults: https://app");

        json.GetProperty("type").GetString().ShouldBe("message");
        var attachment = json.GetProperty("attachments")[0];
        attachment.GetProperty("contentType").GetString().ShouldBe("application/vnd.microsoft.card.adaptive");
        var card = attachment.GetProperty("content");
        card.GetProperty("type").GetString().ShouldBe("AdaptiveCard");
        card.GetProperty("$schema").GetString().ShouldNotBeNull();
        var lines = card.GetProperty("body").EnumerateArray().Select(block => block.GetProperty("text").GetString()).ToList();
        lines.ShouldBe(["Sprint 43 is done", "Results: https://app"]);
    }
}

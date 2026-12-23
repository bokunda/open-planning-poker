using System.Net;
using System.Text;
using Microsoft.Extensions.Logging.Abstractions;
using Microsoft.Extensions.Options;
using OpenPlanningPoker.GameEngine.Application.Features.Integrations.Trackers;
using OpenPlanningPoker.GameEngine.Infrastructure.Integrations;

namespace OpenPlanningPoker.GameEngine.GraphQL.Tests.Integrations;

/// <summary>The project list of Azure DevOps (OPP-132) when some of the user's organizations do not answer.</summary>
public class AzureDevOpsSourcesTests
{
    [Fact]
    public async Task AnOrganizationThatRefuses_DoesNotHideTheOthers()
    {
        var sources = await Client(refused: ["closed"]).GetSourcesAsync("token", default);

        Assert.Equal(["open/Shop"], sources.Select(s => s.Id));
    }

    [Fact]
    public async Task WhenEveryOrganizationRefuses_TheErrorIsReported()
    {
        await Assert.ThrowsAsync<TrackerApiException>(() => Client(refused: ["closed", "open"]).GetSourcesAsync("token", default));
    }

    [Theory]
    [InlineData("")]
    [InlineData("Shop\\Sprint 4")]
    public void TheDefaultQuery_FindsTheBacklogItemsOfEveryProcess(string filter)
    {
        // The Basic process calls them "Issue", so a fixed list of type names missed them.
        Assert.Contains("[System.WorkItemType] IN GROUP 'Microsoft.RequirementCategory'", AzureDevOpsTrackerClient.BuildWiql(filter));
    }

    private static AzureDevOpsTrackerClient Client(string[] refused) => new(
        new HttpClient(new FakeAzure(refused)), Options.Create(new AzureDevOpsOptions()), NullLogger<AzureDevOpsTrackerClient>.Instance);

    private sealed class FakeAzure(string[] refused) : HttpMessageHandler
    {
        protected override Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken)
        {
            var path = request.RequestUri!.AbsolutePath;
            if (path.EndsWith("/profiles/me")) return Json("""{ "id": "me" }""");
            if (path.EndsWith("/accounts")) return Json("""{ "value": [{ "accountName": "closed" }, { "accountName": "open" }] }""");
            return refused.Contains(path.Split('/')[1])
                ? Task.FromResult(new HttpResponseMessage(HttpStatusCode.Forbidden))
                : Json("""{ "value": [{ "name": "Shop" }] }""");
        }

        private static Task<HttpResponseMessage> Json(string body) =>
            Task.FromResult(new HttpResponseMessage(HttpStatusCode.OK) { Content = new StringContent(body, Encoding.UTF8, "application/json") });
    }
}

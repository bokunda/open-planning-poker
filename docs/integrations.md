# Integrations: Jira, Slack and Microsoft Teams

Jira and Slack run in the Game Engine and are **off until their secrets are set**. The Microsoft Teams app is a
tab without a bot and needs no secrets. Without them, the app hides the
feature. The **Deploy OPP** workflow passes the secrets to the Game Engine container. After changing them, run
**Deploy OPP** again.

| Integration | Repository secrets | Game Engine settings |
|---|---|---|
| Jira Cloud (OPP-10, 11, 12) | `JIRA_CLIENT_ID`, `JIRA_CLIENT_SECRET` | `Jira__ClientId`, `Jira__ClientSecret` |
| Slack (OPP-22) | `SLACK_CLIENT_ID`, `SLACK_CLIENT_SECRET`, `SLACK_SIGNING_SECRET` | `Chat__SlackClientId`, `Chat__SlackClientSecret`, `Chat__SlackSigningSecret` |
| GitHub (OPP-131) | `GH_TRACKER_CLIENT_ID`, `GH_TRACKER_CLIENT_SECRET` | `GitHub__ClientId`, `GitHub__ClientSecret` |
| Linear (OPP-133) | `LINEAR_CLIENT_ID`, `LINEAR_CLIENT_SECRET` | `Linear__ClientId`, `Linear__ClientSecret` |
| Azure DevOps (OPP-132) | `AZURE_DEVOPS_CLIENT_ID`, `AZURE_DEVOPS_CLIENT_SECRET` | `AzureDevOps__ClientId`, `AzureDevOps__ClientSecret` |

Tokens (the Jira user tokens and the Slack bot tokens) are encrypted with ASP.NET Core Data Protection, with the keys
in the database (`data_protection_keys`). Only the SHA-256 hash of a chat game's host link is stored.

## Jira Cloud

1. In the [Atlassian developer console](https://developer.atlassian.com/console/myapps/), create an
   **OAuth 2.0 (3LO) integration** with **Resource-level** access.
2. **Permissions → Jira API**: add the classic scopes `read:jira-work`, `write:jira-work` and `read:jira-user`, and
   the granular scopes `read:board-scope:jira-software`, `read:project:jira`, `read:sprint:jira-software`,
   `read:issue-details:jira` and `write:sprint:jira-software`. Boards, sprints and the move into a sprint use the
   Jira Software API, which has no classic scopes: without these it answers 401 and the app asks to reconnect.
   After adding scopes, every connected player has to connect Jira again to grant them.
3. **Authorization → OAuth 2.0 (3LO)**: set the callback URL to `https://app.openplanningpoker.com/integrations/jira/callback`.
4. **Settings**: copy the Client ID and Secret into `JIRA_CLIENT_ID` and `JIRA_CLIENT_SECRET`.

In the app, the host opens **Import → From Jira**, connects once, and imports issues from a sprint, a board or a JQL
query. After the reveal, **Save to KEY** writes the estimate to the Story Points field.

## GitHub, Linear and Azure DevOps

The three trackers share one flow (OPP-130): **Import → From GitHub / Linear / Azure DevOps**, connect once, pick a
repository, team or project, preview and import. After the reveal, **Save to KEY** writes the estimate back. Each tab
appears only when its secrets are set. The callback URL is `https://app.openplanningpoker.com/integrations/tracker/<provider>/callback`.

- **GitHub**: create an OAuth app (Settings → Developer settings → OAuth Apps) with the callback
  `…/integrations/tracker/github/callback`. The app asks for the `repo` scope. Issues come from a repository, filtered by
  labels. The estimate is saved as an `estimate: N` label; older `estimate:` labels are removed.
- **Linear**: create an OAuth application (Settings → API → OAuth applications) with the callback
  `…/integrations/tracker/linear/callback` and the scopes `read,write`. Issues come from the team's active cycle (or
  all open issues with the filter `open`). Linear estimates are whole numbers.
- **Azure DevOps**: register an app in Microsoft Entra ID (multi-tenant, web redirect
  `…/integrations/tracker/azure-devops/callback`) with the delegated Azure DevOps permission `user_impersonation`, and
  create a client secret. Work items come from a project, filtered by an iteration path or a WIQL query. The estimate
  goes to Story Points, Effort or Size, whichever the work item type has. Without a query, open items of the
  requirement category (User Story, Product Backlog Item, Requirement, or Issue in the Basic process) and bugs are
  listed; epics and tasks need a WIQL query. People can connect only with a work or school account.

## Slack

1. Go to [api.slack.com/apps](https://api.slack.com/apps) and choose **Create New App → From a manifest**. Paste
   [`integrations/slack/manifest.yml`](../integrations/slack/manifest.yml).
2. From **Basic Information**, copy the Client ID, Client Secret and Signing Secret into the three `SLACK_*`
   secrets, then run **Deploy OPP**.
3. Install the app in a workspace at `https://ge.openplanningpoker.com/integrations/slack/install`. You can share
   the same link as the public install link.

In a channel, type `/poker Sprint 43`. Open Planning Poker posts the room with a **Join** button, and only the
person who ran the command gets the **Open as host** link. After each reveal, the result is posted in the thread.
In a private channel, add the app first with `/invite @Open Planning Poker`. `/poker help` shows these instructions
only to the person who typed it and starts no game.

Besides `/poker` (`/integrations/slack/commands`), the app has two more endpoints, both checked with the signing
secret:

- **Events** (`/integrations/slack/events`): answers Slack's URL check, and deletes the workspace's bot token when
  the app is uninstalled (`app_uninstalled`) or its tokens are revoked (`tokens_revoked`). The workspace can install
  the app again from the install link.
- **Interactivity** (`/integrations/slack/interactions`): acknowledges a click on **Join** (a link button), so Slack
  shows no warning next to it.

**After changing the manifest**, open the app at [api.slack.com/apps](https://api.slack.com/apps) →
**App Manifest**, paste the new [`manifest.yml`](../integrations/slack/manifest.yml) and **Save changes**. Slack
sends a `url_verification` request to the events URL when it is saved, so deploy the Game Engine first. If Slack
asks for new permissions, reinstall the app in the workspaces where it is installed.

## Microsoft Teams

The Teams app (OPP-23) is a **tab**, without a bot: it needs no Azure resources and no secrets, and any
organisation can add it. When someone adds the tab to a meeting, a channel or a chat, Teams opens
`https://app.openplanningpoker.com/teams/config`. There they start a new game (they become the host) or paste the
link of a game they already have. The tab then shows the game to everyone, in a channel or chat tab or in the
meeting side panel, without the site header and footer. Inside Teams the app loads the Teams JavaScript client
(TeamsJS, from `res.cdn.office.net`) and follows the Teams theme: default is light, dark and high contrast are dark.
The tab does not use single sign-on; people type a name as on the website.

**Sharing to the meeting stage** needs more than the release package. Teams lets a tab share itself to the stage
(the native share icon at the top of the side panel, and the app's own **Share to stage** button) only when the
manifest declares the delegated resource-specific consent (RSC) permissions `MeetingStage.Write.Chat` and
`ChannelMeetingStage.Write.Group`, and declaring RSC needs `webApplicationInfo.id`: the application (client) ID of a
Microsoft Entra app registered **in the same organisation** as the uploaded custom app. One package cannot carry an ID
for every organisation, so the release package has no RSC and no stage sharing. In the side panel the **Share to
stage** button appears only when Teams reports, through `meeting.getAppContentStageSharingCapabilities`, that the
user may share; outside the side panel and outside Teams it never appears.

**For a Teams admin of any organisation:**

1. Download `open-planning-poker-teams.zip` from the
   [latest release](https://github.com/bokunda/open-planning-poker/releases/latest/download/open-planning-poker-teams.zip).
2. In the [Teams admin center](https://admin.teams.microsoft.com/), go to **Teams apps → Manage apps → Upload new app**
   and upload the zip. Your app permission policies decide who can use it.
3. People then add it from **Apps → Built for your org**, or with **+** on a meeting, a channel or a chat.

Where the organisation allows custom apps, anyone can also upload the zip for themselves: **Apps → Manage your apps →
Upload an app**.

**To turn on sharing to the meeting stage (optional, admin):**

1. In the [Microsoft Entra admin center](https://entra.microsoft.com/), go to **App registrations → New registration**
   and register an app, for example "Open Planning Poker Teams", for accounts in this organisational directory only.
   It needs no redirect URI, no secret and no API permissions; Teams only needs its ID.
   Copy its **Application (client) ID**.
2. Build your own package from a checkout of this repository:
   `TEAMS_ENTRA_APP_ID=<client id> sh integrations/teams/build-package.sh`. The script adds `webApplicationInfo` and
   the two RSC permissions to the manifest in the zip. `webApplicationInfo.resource` only matters for single sign-on,
   which the tab does not use, but the schema asks for a value on a domain you control: it is
   `https://app.openplanningpoker.com` unless you set `TEAMS_WEBAPP_RESOURCE` (for a self-hosted app, its own URL).
3. Upload that zip instead of the release package. The manifest `id` is the same, so it replaces the release version.
4. Whoever adds the app to a meeting, a chat or a team consents to the RSC permissions at install time; Teams shows
   them on the app's details page and does not list them in Entra. Your RSC consent settings and app permission
   policies can block that consent. The permissions only let the app show content on the stage of meetings in that
   chat or team, and only presenters and organizers can share.

Upload a new package after every release that raises the manifest `version`.

**For this project:**

- The package is built from [`integrations/teams/`](../integrations/teams/) with
  `integrations/teams/build-package.sh`, and attached to every release. Raise `version` in `manifest.json` when
  the manifest changes; the `id` stays the same.
- nginx must let Teams frame `app.openplanningpoker.com`. Instead of `X-Frame-Options: DENY`, the site sends:

```nginx
add_header Content-Security-Policy "frame-ancestors 'self' https://teams.microsoft.com https://*.teams.microsoft.com https://*.cloud.microsoft https://*.office.com https://*.skype.com" always;
```

Without a bot, Teams does not get the result of each reveal in the chat; the result is in the tab.

## Smoke test

[`integrations-smoke.yaml`](../.github/workflows/integrations-smoke.yaml) runs
[`.github/scripts/integrations-smoke.sh`](../.github/scripts/integrations-smoke.sh) after each deploy and release, and
once a day. It checks from outside that every integration the website advertises works: Jira, GitHub, Linear and Azure
DevOps are switched on, the Slack install link goes to Slack, the Teams package downloads and matches
`integrations/teams/manifest.json`, and Teams may frame the app. A failure opens one issue labeled `integrations`.
Every `planning-poker-for-<slug>.html` page needs a `check_<slug>` function in the script, so a new integration page
fails the test until it has a check. Run it locally from the repository root with
`bash .github/scripts/integrations-smoke.sh`.

## Forge

The Forge issue panel was a spike; see [jira-forge-spike.md](integrations/jira-forge-spike.md).

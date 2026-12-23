# Changelog

All notable changes to Open Planning Poker are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [3.11.3] — 2026-12-23

Azure DevOps import for projects on the Basic process.

### Fixed
- **Azure DevOps**: projects on the **Basic** process list their Issues; before, the import always said "No issues found". Custom backlog item types are found too

### Developers
- The integration docs say which work items the default Azure DevOps query returns, and that only work or school accounts can connect

## [3.11.2] — 2026-12-23

Every import source at a glance, and a more forgiving Azure DevOps connection.

### Fixed
- The **Import tickets** dialog shows all six sources at once; GitHub, Linear and Azure DevOps are no longer hidden behind a sideways scroll
- The names of the sources are easier to read, in the light and the dark theme
- **Azure DevOps**: when one organization refuses access, the projects of your other organizations are still listed

### Developers
- Failed GitHub, Linear and Azure DevOps calls are logged with the host and status, never the token

## [3.11.1] — 2026-12-22

A small fix for the Bitcrafta links and up-to-date setup docs.

### Fixed
- The **Bitcrafta** links in the website and the app open the page again; before, Bitcrafta's host answered them with an error

### Developers
- README and setup docs match the code. The backend starts with `docker compose up -d --build openplanningpoker.fusion.gateway`; `dotnet run` is for a single subgraph
- `launchSettings.json`: Game Engine on 9091, User Management on 9090, the gateway on 10010; the subgraphs use PostgreSQL and Redis on `localhost`
- Hot Chocolate packages updated to 16.8.3

## [3.11.0] — 2026-12-20

Microsoft Teams and Slack integrations that do what the website says, the GitHub, Linear and Azure DevOps trackers switched on with each deploy, and a "Powered by Bitcrafta" link.

### Added
- **Microsoft Teams**: the game tab follows the Teams theme (Teams' dark and high-contrast themes show the app's dark theme). In the meeting side panel, **Share to stage** puts the game on the meeting stage for everyone. Stage sharing needs a package built by your organization with its own Microsoft Entra app ID; the public package has the side panel and the theme (see `docs/integrations.md`)
- **Slack**: `/poker help` (also `?`, `-h`, `--help`) shows how to use the command, only to you, and starts no game
- **"Powered by Bitcrafta"** in the website and app footers, linking to Bitcrafta's Open Planning Poker case study

### Fixed
- **GitHub, Linear and Azure DevOps** import and save-back were off in production even with their secrets set: Deploy OPP did not pass the secrets to the Game Engine
- **Teams package download**: `open-planning-poker-teams.zip` is attached to every release again, so the download link on the website and in the docs works
- **Session and retro summaries to Microsoft Teams Workflows** webhooks are sent as an Adaptive Card; before, Workflows accepted the message and then dropped it
- **Slack**: removing the app from a workspace, or revoking its token, deletes the stored bot token. The **Join** button no longer shows a warning in Slack

### Developers
- Integrations smoke test (`.github/scripts/integrations-smoke.sh`, workflow `integrations-smoke.yaml`): after each deploy and release, and daily, checks that every integration the website advertises works in production. A failure opens one issue labeled `integrations`. Each `planning-poker-for-<slug>.html` page needs a check
- Slack: new endpoints `POST /integrations/slack/events` and `/integrations/slack/interactions`; the manifest adds `event_subscriptions` and `interactivity`. **After deploying, paste the manifest in api.slack.com and save it**
- Teams: manifest 2.2.0; the TeamsJS helper is in `src/app/shared/teams-sdk.ts`. `build-package.sh` adds `webApplicationInfo` and the stage permissions when `TEAMS_ENTRA_APP_ID` is set
- Teams bot leftovers removed (`ChatProviders.Teams`, `ChatPost.ServiceUrl` in code; the column stays)
- Node 24 LTS in Docker images and CI; app unit tests run on Vitest instead of Karma, and run in CI
- `OpenPlanningPoker.Shared` 1.3.0 on net10.0, used by all three services; Hot Chocolate 16.8.2, Microsoft.* 10.0.16; MediatR stays on 12.x (last Apache-2.0 release)
- npm security advisories patched in the app, e2e and the promo video

## [3.10.0] — 2026-12-18

New website guides for estimation, Slack, Microsoft Teams and retros, a blog feed, and fixes that help search engines index the right pages.

### Added
- **Website guides**: story points vs hours, Fibonacci estimation, backlog refinement, planning poker in Slack (`/poker`) and in Microsoft Teams, and sprint retrospective templates, in English, Serbian and German
- **Longer pages** for Jira (story point fields, JQL examples, the comment saved with the estimate), GitHub, Linear, Azure DevOps, magic estimation, sprint planning, Scrum estimation for beginners, remote planning poker and the tools comparison, each with a short FAQ
- **"Beyond the vote"** on the home page: integrations, Slack and Teams, magic estimation, capacity and retros, organizations and the public API at a glance. Integrations and Blog are in the header
- **Blog feed** in Atom format for each language: `/blog/feed.xml`, `/sr/blog/feed.xml` and `/de/blog/feed.xml`

### Fixed
- Game rooms, team rooms, retros and session recaps are no longer offered to search engines; only the app's entry pages (`/`, `/game`, `/team`, `/org`) are, and those have a correct canonical link
- The 404 page had two contradicting robots tags, and the servers sent an "index" header even on 404 pages; the internal API and monitoring hosts now send "noindex"
- New pages are reported to Bing and other IndexNow search engines after each deploy; before, the key file was missing and the reports were rejected
- Shorter page titles and descriptions, so search results no longer cut them off

### Developers
- `Microsoft.Bcl.Cryptography` is pinned to 10.0.16 in the Game Engine, the gateway and `OpenPlanningPoker.Shared` (GHSA-jhxf-6qff-p2jg, comes in through JwtBearer). `OpenPlanningPoker.Shared` 1.2.1 has the fix; the services keep 1.1.0
- The deploy workflows take the optional `INDEX_NOW` secret; the website build writes the key file and the workflows submit the sitemap URLs to `api.indexnow.org`
- The app's `/sitemap.xml` (Game Engine) lists `/`, `/game`, `/team` and `/org` and has no `lastmod`
- Website JSON-LD: `@id` and `mainEntityOfPage` on every article, `BlogPosting` for blog posts, no `HowTo`; the app's `WebApplication` links to the website's organization

## [3.9.0] — 2026-11-27

See who changed what in the room, the team room and the organization, with the app on Angular 22 and the backend on Hot Chocolate 16.

### Added
- **Activity log** ([#20](https://github.com/bokunda/open-planning-poker/issues/20)): hosts and co-hosts see who revealed or cleared the votes, edited or deleted tickets, changed the deck or the options and removed or promoted players, in an "Activity" panel in the room. Team owners see membership, reference tickets, API tokens and webhooks in the team room, and organization admins see members, roles and teams on the organization page. Entries are kept for 90 days; votes are never logged

### Changed
- **App on Angular 22** (from 21) with Angular Material 22 and TypeScript 6.0. Nothing changes for players

### Fixed
- Emoji reactions work for players who open the room from a link: the reactions stream opened before they had joined, so the server turned it away and they saw no reactions
- Missing icons in the retro ("Sprint in numbers", "Reveal all cards", "Start dot voting", "End voting and show results", card menus) and in a few other places showed as stray glyphs; the icon font now has them
- In the team room's member list, the "Owner" and "You" badges no longer stick out of the card for long names

### Developers
- The Game Engine writes the `audits` table (migration `AddAuditLog` reshapes it): commands implement `IAuditedRequest` and `AuditBehavior` writes the entry after a successful handler; services call `IAuditLog`. New query `activityLog(scope, scopeId, before, take)`, access-checked per scope. See `docs/audit-logs.md`
- Building the app needs Node.js 22.22.3 or 24.15 or newer (Angular CLI 22)
- Hot Chocolate 16.7.7 in both subgraphs, the shared package and the gateway. The gateway moves to Fusion v2: it serves `gateway.far` (composed with the Nitro CLI by `backend/open-planning-poker-graphql-gateway/compose-gateway.sh`) instead of `gateway.fgp`, and each subgraph's name and URL are in its `schema-settings.json`
- The report and retro export bytes are typed `[UnsignedByte!]!` (was `[Byte!]!`); the values are unchanged
- `OpenPlanningPoker.Shared` 1.2.0 is built against Hot Chocolate 16; the services keep 1.1.0 until it is published

## [3.8.1] — 2026-11-26

New fonts in the app, on the website and in the PDF reports, with smaller font files.

### Changed
- **New fonts**: Red Hat Display for headings and card numbers, Red Hat Text for text and Red Hat Mono for ticket keys, the timer and codes, in the app, the website, the PDF reports and the recap preview image. The font files are smaller than before

## [3.8.0] — 2026-11-22

Build on your team's estimates with the public API, compare teams in an organization, and get optional AI help that never picks a card.

### Added
- **Public API and webhooks**: team owners create API tokens and read the team's sessions, tickets and estimates at `https://ge.openplanningpoker.com/api/v1`. Signed webhooks for `ticket.estimated` and `session.finished`, with retries and the last 20 deliveries in the team room. Docs at `/public-api/`
- **AI assistant** (optional, off unless the server has an API key and the host turns it on): a clarity check before voting, ideas to split a ticket the team found too big, and a one-sentence summary of the discussion for the Jira comment and the PDF report. It never suggests a card
- **Organizations**: several team rooms of a company in one place, invite link, roles admin and member, and every team's first-vote agreement, re-votes and velocity side by side with a CSV download
- **Website**: a velocity and capacity calculator, story point scales with a T-shirt converter, pages for Jira, GitHub, Linear and Azure DevOps, remote teams, Scrum beginners, magic estimation and sprint planning, a fair comparison of planning poker tools, and a blog
- Page views and rooms per website page, counted without cookies, in a Grafana report

### Fixed
- The game engine limits public API requests per token and website visit counts per address

### Developers
- Migrations `AddPublicApi`, `AddAiAssistant`, `AddOrganizations`
- Optional secret `ANTHROPIC_API_KEY` for the deploy; Prometheus keeps 45 days
- Mobile Lighthouse check over every website page in CI

## [3.7.0] — 2026-11-21

Run the sprint retro in the same team room, starting from the team's own numbers.

### Added
- **Sprint retros**: the team owner starts a retro for a sprint from the team room, with Went well / To improve / Ideas, Start / Stop / Continue, Mad / Sad / Glad or 4Ls. Everyone in the sprint's room joins with the link, guests too, and every change reaches everyone at once
- **Write in silence**: each person sees only their own cards and a count per column until the host reveals them. Names stay hidden unless the host shows them
- **Group and vote**: drag similar cards onto each other (or use the card menu on a phone) and name the group, then place dots (3 each by default). Dots stay hidden until the results, then the cards sort by dots
- **Action items** with an owner, per card or for the whole retro. Open items come back at the next retro and stay in the team room until they are done
- **Sprint in numbers**: estimated and planned points, the velocity of the last sprints, tickets that took much longer or shorter than their card, and tickets the team was unsure about. Any fact becomes a card in one click
- **Retro download** as Markdown or PDF, and a short summary to the team's Slack or Teams webhook

### Fixed
- The PDF report and the recap preview image failed when a game or ticket name held an emoji
- Jira boards and sprints asked to reconnect right after connecting: the app now asks Jira for the board and sprint permissions. Connected players connect Jira once more
- "Post the session summary" and "Save all estimates to the tracker" show only when they can do something

### Developers
- Migration `AddRetros`

## [3.6.0] — 2026-11-18

Share how a session went, and make the room feel like the team's own.

### Added
- **Share the recap**: the host turns on a read-only link from the room menu. It shows the tickets, final estimates, total points, the consensus rate and how long the talk took. No descriptions, notes or single votes; names only if the host allows them. Turning sharing off stops the link
- **Link previews**: a recap link in Slack, Teams or email shows a card with the room name and three numbers. A game invite link shows "Join „room name” — planning poker" in the visitor's language
- **Confetti on consensus** when everyone picks the same card, with a "3 in a row!" note from the third one. Respects reduced motion; the host can turn it off
- **Room look**: six table themes everyone in the room sees, winter card backs from 1 December to 6 January, and an emoji avatar each player picks
- **Run this with your team**: after a session a guest sees a card, at most once a week, that opens a new room with the same deck
- **Badge** for a README or website, light and dark, with Markdown and HTML on the support page

### Fixed
- Changing a discussion option in the room menu (notes, reactions, timer) failed on the server

### Developers
- Migration `AddRecapsAndRoomLook`
- `GET /recap/{token}/card.png` on the game engine

## [3.5.0] — 2026-11-18

Sort a long backlog in minutes, and plan what fits in the sprint from the team's own numbers.

### Added
- **Sort the backlog**: a board with one column per card. Players drag tickets to the card they think fits, without talking; on a phone the ⋮ menu of a ticket moves it. Everyone sees each move at once
- **Discuss**: a ticket moved three times, or moved by another player to a different card, is marked for a talk. The host can send it to a normal vote or clear the mark
- **Apply estimates**: the host turns the columns into final estimates in one step. Marked tickets are skipped. The estimates count in velocity, the PDF, the CSV and the reference history like voted ones
- **Save all estimates to the tracker**: every linked ticket with a final estimate is saved to Jira, GitHub, Linear or Azure DevOps one after another, with progress and a retry for the ones that failed
- **Plan the sprint** in the team room: the sprint length and each member's available days, a point budget from the last sprints (points per person-day when the days are known), the tickets chosen for the sprint with a fill bar, and a plain-text copy of the plan
- **Move into a Jira sprint**: the planned Jira issues go into an active or future sprint of a board, with the owner's Jira connection

### Developers
- Migrations `AddSortingBoard` and `AddSprintPlan`

## [3.4.0] — 2026-11-18

Better discussions after the reveal, reference stories for team rooms, three more issue trackers, estimation insights, and everything the store listings need.

### Added
- **Ask the outliers**: after a wide spread, the lowest and highest voters can add a short note on why they chose their card. Everyone sees it next to the results, and it goes into the PDF report and the Jira comment
- **Discussion timer**: a room option (2, 3 or 5 minutes) that starts at the reveal and then asks "vote again or move on?"
- **Confidence check**: after the final estimate, players rate how sure they are, from 1 to 5. Tickets below 3 are flagged in the ticket list, the PDF and the CSV
- **Reactions**: 👍 🤔 ☕ 🎉 😂 👀 float over the table for a moment. They are not stored and respect "reduce motion"
- **"?" and break cards**: counted apart from the numbers. When half the room is unsure, the host can mark the ticket as "needs more information"; when half asks for a break, the host gets a prompt
- **Reference tickets in team rooms**: pin an estimated ticket as the example for its card (two per card, with a note). While voting, a Reference panel shows them with up to three similar tickets from past sprints
- **Estimate history**: search every estimated ticket of a team by title, key or description, filter by card, and pin from the results
- **GitHub, Linear and Azure DevOps**: connect once, import issues from a repository, team or project, and save the agreed estimate back after the reveal. Each tracker appears when the server has it set up
- **How the sessions went**: per sprint in the team room, the share of tickets agreed on the first vote, re-votes per ticket, discussion time and tickets that need more information. Team numbers only, never per player
- **Estimate accuracy**: how long the Jira tickets of each card really took, with the median, the range and the tickets worth a look in the retro
- **Session summary**: the host can post a short summary of the session to the game's Slack thread, or to a Slack or Teams channel through the team's incoming webhook
- **Estimate a Jira issue from Jira**: the Jira issue panel app opens a game with the issue as its first ticket, ready for "Save to KEY"
- **Integrations, privacy, support and terms pages** on the website, in English, Serbian and German

### Changed
- Room options: the new discussion options are in the Room menu. Outlier notes and reactions are on by default, and the confidence check and the discussion timer are off
- The Teams app package (2.1.0) links to the new privacy policy and terms

### Developers
- Migrations `AddFacilitation`, `AddTeamAnchors`, `AddTrackers` and `AddInsights`. Existing ticket links are marked as Jira
- New secrets for the trackers: `GH_TRACKER_CLIENT_ID/SECRET`, `LINEAR_CLIENT_ID/SECRET`, `AZURE_DEVOPS_CLIENT_ID/SECRET` (see `docs/integrations.md`). The store submission checklists are in `docs/integrations/marketplace.md`

## [3.3.0] — 2026-11-17

Microsoft Teams, for every organisation: Open Planning Poker is now a Teams tab.

### Added
- **Microsoft Teams tab**: add Open Planning Poker to a meeting, a channel or a chat. Start a new game in the tab (you become the host) or show a game you already have. Everyone votes from the tab, in the side panel or on the meeting stage, in a compact layout without the site header and footer
- **For Teams admins**: the app package `open-planning-poker-teams.zip` is attached to every release. Upload it once in the Teams admin center; it needs no Azure setup and no sign-up

### Changed
- The Teams bot and its message extension are replaced by the tab. They needed an Azure bot in our own Microsoft 365 organisation, so other organisations could not have used them

## [3.2.1] — 2026-11-17

### Fixed
- **Deck**: when you created a game with a deck other than Fibonacci, you as the host still saw the Fibonacci cards, while everyone who joined saw the deck you chose. Now everyone gets the chosen deck from the start

## [3.2.0] — 2026-11-17

Open Planning Poker works with the tools your team already uses: Jira, Slack and Microsoft Teams.

### Added
- **Jira Cloud**: connect your Jira site once from the import dialog. **From Jira** imports the issues of a sprint, a board or a JQL query (up to 100, with their story points; issues already in the game are skipped). Each ticket keeps its key and a link to the issue. After the reveal, **Save to KEY** writes the agreed estimate to the issue's story points, optionally with a comment showing the votes
- **Slack**: `/poker Sprint 43` in any channel creates a room and posts a **Join** button. Only the person who ran the command gets the link to run the game, and the result of each reveal is posted in the thread
- **Microsoft Teams**: start a room from the message extension and share it as a card, or add Open Planning Poker as a meeting tab. The result of each reveal is posted back to the chat

### Security
- Jira and Slack tokens are stored encrypted on the server and never reach the browser. Disconnecting Jira deletes them
- Slack requests are checked with Slack's signature, and Teams requests with the Bot Framework's keys

### Developers
- Setup for each integration is in `docs/integrations.md`; each one stays off until its secrets are set
- Spike on an Atlassian Forge issue panel, with a prototype and a recommendation: `docs/integrations/jira-forge-spike.md`


## [3.1.0] — 2026-11-17

Safer and easier to run: nightly backups, an alert for server errors, and a password on Redis.

### Added
- **Nightly database backups**: an encrypted copy of the games, tickets and votes every night, kept for 14 days on the server and on a separate Hetzner Storage Box. Every backup is checked, and once a month it is restored into a throwaway database to prove it works. A failed backup opens a GitHub issue
- **Alert for server errors**: Grafana emails when the gateway, the Game Engine or User Management answers more than 2% of requests with an error for 5 minutes, with links to the metrics and the logs

### Security
- Redis requires a password; the services get it at runtime from a secret
- The Redis and PostgreSQL deploys reach the private server through the public server only

### Changed
- Redis keeps its data on a volume, so restarting or updating it no longer clears usernames, chat and timers
- Grafana is pinned to 11.5.2 and its data sources are provisioned from the repository


## [3.0.0] — 2026-11-13

Every part of Open Planning Poker on current, supported versions. Nothing changes for players; self-hosters need the new runtimes.

### Changed
- **Backend on .NET 10 LTS**: all services and Docker images, with EF Core 10, Npgsql 10, Microsoft.Extensions 10, FluentValidation 12, OpenTelemetry 1.21, QuestPDF 2026.9 and Serilog 10
- **App on Angular 21** (from 19) with Angular Material 21, the built-in control flow in every template, Apollo Client 4 with apollo-angular 14, GraphQL 16, Express 5 for server rendering and zone.js 0.16
- **Website on Tailwind CSS 4**; the unused Flowbite package is removed. Pages look the same, and the GitHub star count now has its separator line

### Removed
- Unused packages: Duende.AccessTokenManagement, Entity Framework 6 and AutoMapper

### Developers
- Self-hosting needs the .NET 10 runtime (the Docker images include it) and Node.js 22.12 or newer for the app
- Kept on purpose: **HotChocolate and Fusion 15** (Fusion 16 uses a new gateway format and composition, a separate migration), **Angular 22** (its CLI needs Node.js 22.22 / 24.15, the next step), **MediatR 12** (later versions need a commercial license), **xUnit 2** (xUnit v3 is a new test model), **TypeScript 5.9** (Angular 21 does not support TypeScript 7), and the shared NuGet package on .NET 9 (services on .NET 10 use it as it is)

## [2.4.1] — 2026-11-13

The app fits on phones, and two new guides about the game.

### Added
- **New guides**: "How to use Open Planning Poker", a tour of the whole game (rooms, roles, voting, the reveal, the final estimate, reports, async voting and team rooms), and "Async planning poker", on estimating before the meeting. Both in English, Serbian and German, and on the home page

### Fixed
- **Phones**: the header no longer cuts off your name (under 420 px the chip shows your initial), and the footer links wrap instead of running off the screen. No sideways scrolling at 360–390 px
- **New game dialog**: the Create game button stays visible at the bottom while you scroll through the decks


## [2.4.0] — 2026-11-13

The guides and the changelog in Serbian and German, and deploys without passwords.

### Added
- **Guides and changelog in Serbian and German**: all four guides and the changelog at `/sr/` and `/de/`, linked with `hreflang`. The language switch in the footer stays on the same page, and the sitemap lists every page in every language
- **User Management messages in your language**: errors about the username, too many requests and an unknown user follow the app's language, like the Game Engine's

### Changed
- "What's new" on the Serbian and German home pages comes from the translated changelog, with the date in the page's language

### Fixed
- On `/sr/` and `/de/` the "English" link in the footer went to the same localized page

### Security
- Deploys log in to the servers with a dedicated SSH key instead of a password; `appleboy/scp-action` 1.0.0

### Developers
- Translated changelogs are in `frontend/open-planning-poker-website/i18n/<lang>/CHANGELOG.md`: every release in `CHANGELOG.md` must be added there in the same PR, or the website build fails


## [2.3.1] — 2026-11-13

### Changed
- The website footer no longer links to the "What is planning poker" and "Cards and scales" guides; they are still under Guides in the menu and on the home page

## [2.3.0] — 2026-11-13

Open Planning Poker in your language, installable on your phone, and every pull request tested end to end.

### Added
- **Serbian and German**: the app is available in English, Serbian (Latin script) and German. It follows the browser language, and you can change it in the menu; the choice is remembered. Dates, the CSV export, error messages from the server and the PDF report are translated too
- **Website in Serbian and German**: the home page at `/sr/` and `/de/`, linked with `hreflang` and listed in the sitemap, with a language switch in the footer
- **Installable app**: install Open Planning Poker on your phone or desktop. The app opens offline and shows a "You are offline" notice until the connection is back. The install offer appears at most once a week, and "Install app" is in the menu
- **Reload offer** when a new version of the app is ready

### Changed
- Pages are rendered on the server for each visitor's language instead of being prerendered
- The website menu shows from wider screens on, so longer labels fit

### Developers
- Game Engine integration tests against real PostgreSQL and Redis (Testcontainers): host-only actions, hidden votes, vote again, the timer, chat access, translated errors and the PDF report
- Playwright end-to-end tests on the full stack (`docker-compose.e2e.yml`): create a game, a second player joins, add and import tickets, vote, reveal, vote again, the shared timer and the PDF export, with axe accessibility checks on desktop and phone
- A CI workflow for every pull request: backend unit and integration tests, a vulnerable-package check, app and website builds, the translation check, end-to-end tests and Lighthouse budgets (performance ≥ 90, accessibility 100, best practices ≥ 95, SEO ≥ 92, with each SEO audit checked on its own)

## [2.2.1] — 2026-11-13

### Security
- Security hardening of the chat and the WebSocket connection; the chat loads after joining the game
- Dependency security updates: HotChocolate 15.1 in all services, OpenTelemetry 1.19 in the shared package

### Fixed
- Switching a player to observer or making them co-host failed with a server error (players loaded from the database lost their id, so the update matched no row)
- Server rendering of game pages no longer opens WebSocket subscriptions (Node 22 has a global `WebSocket`), which could crash the app server

### Changed
- Shared package `OpenPlanningPoker.Shared` 1.1.0 no longer depends on prerelease packages; the unused Console, Prometheus and Zipkin exporters, the HTTP instrumentation and the process metrics were removed

## [2.2.0] — 2026-11-13

Run the room together, estimate before the meeting, and keep a team's history in one place.

### Added
- **Observers**: join a game only to watch. Observers have no cards, are not counted in "x/y voted" and cannot vote on the server either. Switch with the menu next to your name
- **Co-hosts and handing the game over**: the host can make players co-hosts (they add tickets, reveal, run the timer and the room options) or make someone else the host. Hosts and co-hosts can remove a player; their votes stay on the tickets
- **Final estimate**: after the reveal the host picks the card the team agreed on (the most common card is marked). It is shown in the ticket list and used in the PDF report, the CSV export and the team velocity
- **Auto-reveal**: a room option that turns the cards over as soon as every player (not observers) has voted
- **Edit, delete and reorder tickets**: from the ticket list menu, or drag tickets into order. Ticket descriptions support a small Markdown subset (bold, italic, code, lists, links)
- **CSV export** of the results, next to the PDF report
- **Async voting**: the host opens a voting window (24 hours, 3 days or a week). Everyone votes on all tickets on their own; votes stay hidden until the host reveals each ticket in the meeting
- **Team rooms** (`/team`): a persistent room per team with an invite link, members, sprint planning sessions, the sprint history and a velocity chart (points per sprint, average of the last three sprints, with a table view)
- **Support the project**: a "Buy me a coffee" button (Ko-fi) in the app header and footer and on the website, and GitHub Sponsors in the app menu, About, the website support section and the README (`.github/FUNDING.yml`). Clicks are counted as a `donate_click` GA4 event (platform and placement, no personal data). The About dialog and the website introduce the creator

### Changed
- Players in a room get live updates when someone changes role, becomes co-host, leaves or is removed, and when tickets or room options change (`onGameChanged`)
- Deleting a game is limited to the host (not co-hosts)
- Database: new columns for the host, roles, ticket order, final estimate and room options, and tables for team rooms. Existing games keep their creator as host and their tickets keep their order

## [2.1.1] — 2026-11-13

A redesigned PDF report, plus clean CI runs and builds.

### Changed
- **PDF report redesigned** to match the app and the website: the logo and brand violet, Figtree and Bricolage Grotesque (full character set, so names like "Đorđe Čolić" print correctly), summary tiles (tickets, revealed, players, average estimate) and one card per ticket with the estimate, average, median, a consensus / close / wide spread label, a vote distribution and who voted what. Page numbers and a link back to openplanningpoker.com in the footer
- The estimate on each ticket is the most common card (ties go to the card closest to the median) instead of a raw average
- QuestPDF 2025.1.7 → 2025.7.4 (rounded corners)
- **GitHub Actions on Node 24**: `actions/checkout` v7.0.1 and `actions/setup-dotnet` v6.1.0 (the old versions ran on the deprecated Node 20)
- **Runners pinned to `ubuntu-24.04`** instead of `ubuntu-latest`, so the move of `ubuntu-latest` to Ubuntu 26 does not change the build without notice

### Fixed
- **Ticket votes could fail with a null reference** when the votes query returned an error; the mapping now returns an empty list instead
- **Build warnings**: nullable warnings in the GraphQL mappings, missing XML documentation on the JWT setup, and two versions of `Microsoft.EntityFrameworkCore.Relational` in the Game Engine (now 9.0.3 everywhere). The Game Engine, User Management and the Fusion gateway build without warnings
- **Website check marks**: the icons in the hero list ("No sign-up", "Works on phones", ...) sat 2px below the text; they are now centred on the line at any font size

## [2.1.0] — 2026-11-12

A shared timer for the whole team, a faster first load, and guides on the website.

### Highlights
- **Shared timer**: the host starts it, everyone sees the same countdown, and the cards are revealed when it runs out
- **Faster**: about 25% less JavaScript on the first load, fonts from our own domain, the game room loads only when a game is open
- **Room actions always visible**: copy link, export PDF and leave are buttons next to Invite instead of a menu
- **Guides on the website**: what planning poker is, how to run a session, card scales and self-hosting
- **Search and AI agents**: private rooms are no longer indexed, real 404 pages, and an ARD manifest (`/.well-known/ard.json`) for AI agents

### Added
- **Shared voting timer**: the host's timer now runs on the server, so every player sees the same countdown (and the ring on the table), including players who join while it runs. New `startTimer` / `stopTimer` mutations (host only), `gameTimer` query and `onTimerChanged` subscription; the state is kept in Redis. When it reaches zero the cards are revealed, as before

### Changed
- **Timer control**: one pill with the time, duration chips (30s, 1m, 2m, 3m, 5m) and Start/Stop, instead of a dropdown and three icon buttons
- Sentence case for the remaining labels: "Reveal cards", "Vote again", "New ticket", "Chat", "Paste a list", "Upload a file", "T-shirt sizes"
- **Room header**: "Copy link", "Export PDF" and "Leave" are always visible next to "Invite" (icons only on phones); the ⋮ menu is gone
- **Ticket description** is shown by default under the ticket name; the info button hides it
- **"Modified Fibonacci" is now "Fibonacci v2"**, with a tooltip that explains it
- **Breadcrumb** lines up with the header on wide screens

### Project
- **Releases**: when the version in `package.json` has no tag yet, a workflow tags `vX.Y.Z` and publishes a GitHub Release with that version's CHANGELOG section
- **Dependabot**: weekly grouped updates for npm (app, website), NuGet (all services), Docker images and GitHub Actions
- **Uptime check** every 15 minutes (website, changelog, app, ai-catalog, GraphQL gateway); a failure opens a GitHub issue labeled `uptime`, recovery closes it
- The website's build output (`dist/`) and four unused images are no longer in the repository

### Performance
- **Smaller first load**: initial JavaScript 1148 → 857 KB (raw). The game room is a separate chunk loaded once a game is open (`@defer`); dialogs (new game, join, ticket, import, invite, username, about) load on first open; the animation engine loads after start-up (`provideAnimationsAsync`)
- **Demo table hydrates on idle**: still rendered on the server, its JS loads when the browser is idle (incremental hydration)
- **Icons**: only the 25 Material Symbols the app uses are downloaded instead of the full Material Icons font
- **Global CSS** 168 → 74 KB: Material themes only for the components the app uses
- **Analytics** (GA4, Clarity) load after the page has loaded and the browser is idle; almost all forced layout reads on the landing page came from Clarity
- **Fonts served from our own domain** (app and website): no requests to Google Fonts, latin + latin-ext subsets, Bricolage Grotesque fixed at optical size 48 (42 KB instead of 77 KB), preloaded
- **The app calls the Fusion gateway directly**; the YARP API gateway is removed (one less network hop on every request)
- **Website caching**: the stylesheet has a content hash in its name, so a new release is never hidden behind a year-long cache; images are cached for a week

### SEO
- **Website guides**: four new pages — what planning poker is, how to run a session, cards and scales, self-hosting — with Article, FAQ, HowTo and breadcrumb structured data, linked from the home page, the header and the footer
- **Real 404s** on the website and the app (both answered unknown URLs with 200 and the home page); the website 404 page uses the site design
- **App**: game rooms and tickets are `noindex` (they are private and short-lived); `/game` points to `/` as canonical; the landing heading is the page's `h1`; new description and a 1200×630 social card
- Sitemap with the guides and screenshots; `robots.txt` without `Crawl-delay`; `llms.txt` for the website
- Shared head, header and footer partials for every website page
- **AI agents**: the ARD manifest is served at `/.well-known/ard.json` (the location the current spec and Lighthouse use), announced with `<link rel="ard">` and an `Agentmap:` line in `robots.txt`; `ai-catalog.json` stays for older tools. Before, `/.well-known/ard.json` returned the HTML page, which Lighthouse reported as invalid JSON
- **Website speed**: the stylesheet is inlined (no render-blocking request), screenshots have 480/800/1200 px sizes for smaller screens, and the GitHub star button is a plain link with the count fetched at build time instead of a third-party script

## [2.0.0] — 2026-11-11

A new look for the whole app, built around a real poker table, plus a security and reliability pass on the backend.

### Highlights
- **A real poker table**: every player has a seat, your card flies to the table, and on reveal the cards flip one after another
- **Results that guide the talk**: distribution, average, median and a next step when the votes are far apart
- **Pick your deck when you create a game**, with a preview of the cards
- **Keyboard and screen reader support**: type a card's value to vote; WCAG AA contrast in light and dark mode
- **Built for phones**: your cards stick to the bottom of the screen and the table shows everyone
- **Safer by default**: the host role and hidden votes are enforced on the server, with rate limits and stricter GraphQL limits

### Release polish
- **Header**: light bar that stays on top, with the logo, the brand in the display font and your name as a chip with an initial
- **Dialogs**: one style for every dialog (new game, join, new ticket, import, invite, your name, about): blurred backdrop, a line that says what the dialog is for, a full-width main button
- **New game dialog**: deck picker with mini cards, a live preview for a custom deck, the description is optional and Enter in the name field creates the game
- **Version**: the footer shows the version from `package.json` (it was stuck at 1.2.1)
- **Agent discovery**: `/.well-known/ai-catalog.json` on the app and the website, served as JSON (it returned the HTML page before)
- **Website**: new screenshots, the app's fonts and colors, and "What's new" and the version are generated from this changelog on every deploy

### Fixed
- The keyboard focus ring on a card in your hand was drawn on the flat button behind the card; it now follows the card's rounded corners and lifts it like hover

### Redesign — phase 4 (accessibility & polish)
- **Keyboard**: the hand is one Tab stop; arrow keys, Home and End move between cards and Enter/Space votes. Typing a card's value votes for it ("5", "13", "0.5", "?") when you are not typing in a field
- **Screen readers**: a live region announces who voted ("Ana voted. 3 of 5 voted."), a new round and the next ticket; the results panel announces the outcome
- **Contrast (WCAG AA)**: darker muted text, consensus/spread/danger colors in light mode; dark text on the light violet in dark mode (panel headers, chips); lighter violet for text buttons in dark mode
- **Structure**: a single `main` landmark with the page heading inside it; the username control in the header is one button (no button inside a button); panel headers no longer nest a button in a button and expose `aria-expanded`
- The timer controls are hidden after the reveal instead of shown greyed out
- axe-core (WCAG 2 A/AA + best practices): 0 violations on the landing page and the game room, light and dark, before and after the reveal

### Redesign — phase 3 (other screens)
- **Landing page**: a live demo table plays rounds on its own next to the pitch; "Join" accepts a pasted game link or code inline (no dialog) with a clear error for anything else
- **Room header**: game name and description as text, a labeled **Invite** button (link and QR code together) and a menu for copy link, PDF export and leave
- **Tickets list** replaces the history accordion: each ticket shows its revealed votes, the estimate and (for the host) a "vote again" button
- **Timer ring**: while the host's timer runs, a ring drains around the vote counter on the table and turns orange in the last 10 seconds
- **Phone**: your cards stick to the bottom of the screen and scroll sideways; the players panel is hidden (the table shows everyone) and chat starts collapsed

### Fixed
- Reloading a game with several tickets opened the first ticket and dropped the ticket from the URL; it now stays on the ticket in the URL

### Redesign — phase 2 (the table and the reveal)
- **Poker table**: every player has a seat on the edge of a felt table with their card; the current user sits at the bottom. The center shows a progress ring ("3/5 voted") and, after the reveal, the average
- **Card flight**: the chosen card flies from your hand to your seat (FLIP with the Web Animations API); other players' cards drop onto their seats
- **Staggered reveal**: cards flip one after another around the table; the lowest and highest card of a wide spread get an orange ring
- **Results panel**: distribution bars, average, median, vote count and a next step ("Consensus", "Close to consensus", or "Ask X and Y to explain, then vote again")
- After the reveal the hand is locked; "Vote Again" clears your chosen card
- "Reveal Votes" uses the brand violet instead of the grey/orange style; the "(Avg: ?)" next to the ticket title is gone (the table shows it)

### Fixed
- Card faces briefly showed through the back while a card dropped in (opacity on a 3D element flattened it)

### Redesign — phase 1 (foundation)
- **New visual foundation**: violet-tinted neutrals for both themes, a refined brand violet, and new roles for the coming table layout (felt, card face/back, consensus, spread) in `styles/_variables.scss`
- **Typography**: Bricolage Grotesque for headings and card numbers, Figtree for text, JetBrains Mono for keys and the timer (Roboto removed)
- **Poker card component** (`app-poker-card`): light face with corner indices, patterned back, flip animation (staggered on reveal), empty slot and a drop-in animation when a vote arrives
- **Your cards** lift on hover and stay raised when selected; the **players list** shows small cards (empty slot / face down / revealed) instead of "?" boxes
- **Pill buttons** across all Material button variants; motion tokens (durations, easing) and a global reduced-motion rule
- **Room skeleton** while a game loads instead of an empty screen

### Fixed
- Opening a link to a game that no longer exists showed an empty room and redirected to `/game/undefined`; it now says the game no longer exists

### Security (P1)
- **Rate limiting that actually applies** — per-client-IP token bucket on the Fusion gateway (the YARP policy was never attached) plus per-action limits for registration, game creation, reports, chat, tickets, votes and joins
- **Container ports bound to 127.0.0.1** — every service was also reachable directly over plain HTTP, bypassing nginx and TLS
- **GraphQL limits** — max depth 10, execution timeout, 256 KB request body; introspection, Nitro IDE and exception details disabled outside Development
- **Production environment** — services run with `ASPNETCORE_ENVIRONMENT=Production`; `/_health` hidden from public traffic
- **Validation runs** — FluentValidation validators were registered but never executed for GraphQL requests; a MediatR `ValidationBehavior` now enforces them. Deck setups and votes are validated
- **AutoMapper removed** (known high-severity vulnerability in 14.0.0) — replaced with explicit mapping code
- Single resilient Redis connection (`abortConnect=false`) instead of two blocking ones

### Fixed (P1)
- `deleteTicket` returned a mapping error on every call; it now returns `Boolean`
- `game`, `ticket` and `settings` queries return `GameNotFound` / `TicketNotFound` / `GameSettingsNotFound` instead of a null-mapping error

### Security
- **Server-side host role** — the game creator is the host (`Game.hostId`); only the host can create/update/delete tickets, change settings, reveal votes and start a re-vote
- **Membership checks** — only players who joined a game can vote, chat or export the PDF report; anonymous requests are rejected
- **Votes are hidden on the server** until the host reveals them (queries, subscriptions, averages and PDF report); re-vote hides them again
- **JWT secret rotated out of the repository** — read from `Authentication__Secret` only, minimum 32 characters, issuer and audience validated
- **Fusion Gateway CORS** limited to configured origins (was: any origin with credentials); query plans disabled
- **CI secrets at runtime** — DB password and JWT secret are passed as container env vars instead of being baked into images

### Added
- `deleteGame` mutation (host only) — deletes a game with its tickets, votes and players

### Fixed
- **Re-vote starts a clean round** — `reVoteTicket` deletes the ticket's previous votes on the server, so old votes no longer count after "Vote Again"
- **Reveal state is order-independent in the UI** — a late query result can no longer hide votes that were already revealed; only a re-vote hides them again
- **Gateway deploy uses the freshly composed schema** — CI now composes the `gateway.fgp` that the Docker image copies (with a pinned Fusion CLI) instead of an unused file
- Joining a game via link before the user identity resolved no longer skips the join
- `updateSettings` can no longer move settings to another game
- Chat messages limited to 1000 characters

## [1.2.1] — 2026-07-16

### Added
- **Re-vote syncs across all players** — new `reVoteTicket` GraphQL mutation broadcasts ticket re-activation to all connected clients via `onTicketReVoted` subscription; all players see the re-voted ticket, votes reset, URL updated

### Changed
- **Vote Again unified with Re-vote** — both buttons now use identical logic (URL update via `replaceState`, vote reset, subscription re-binding)
- Timer controls visible only to host with configurable duration (1-5 minutes)
- Smarter waiting message: distinguishes "no tickets" from "host not selecting a ticket"
- Arrows restore ticket browsing for all players; Re-vote action is host-only

### Fixed
- **Reveal votes** now syncs to all players — auto-selected tickets set up vote subscriptions
- **Join Game** extracts game ID from full URLs (e.g. `/game/UUID` or `https://...`) and supports UUIDs with dashes
- **URL now updates** when joining a game (`/game/:id`) or creating a ticket (`/game/:id/ticket/:ticketId`)
- **Page blink eliminated** — replaced `router.navigate` with `location.replaceState` for in-game navigation
- **Empty player** no longer joins — `joinGame` guarded with `currentUserId` check
- **Ticket auto-select** when joining a game with existing tickets (no more "Waiting for host..." when tickets exist)
- **Import tickets preserves input order** — tickets are now sorted by their original order in the import input
- **Timer duration selector** disabled instead of hidden while timer is running
- **SSR crashes** fixed — `document` access guarded in chat scroll, WebSocket client only created in browser
- **`--restart unless-stopped`** added to all 8 Docker containers in CI pipelines
- **Vote subscriptions** now properly set up on all code paths (host create, player join, re-vote)
- **Ticket navigation arrows** visible to all players for browsing; Re-vote in history restricted to host

## [1.2.0] — 2026-07-15

### Architecture — Standalone Components Migration
- **All 26 components converted to standalone** — removed 9 NgModule files (app, home, game, ticket, user, errors, shared, material, server)
- **Per-component Material imports** — each component imports only the Material modules it uses (no more 17-module `MaterialModule` barrel)
- **`bootstrapApplication`** replaces `platformBrowserDynamic` — modern Angular bootstrapping
- **`provideAnimations()`** replaces `BrowserAnimationsModule` in app config
- **Deleted `AppServerModule`** — SSR now uses default bootstrap export (`main.server.ts`)

### Performance — SSR & Optimizations
- **SSR enabled in production** — Node.js Express server replaces nginx for static file serving
- **Prerendered 2 static routes** (`/` and `/game`) — near-instant FCP via pre-rendered HTML
- **Critical CSS inlining** (`inlineCritical: true`) — Beasties extracts above-the-fold CSS, no render-blocking stylesheet
- **Font Awesome removed** — replaced with Material Icons + inline SVG for GitHub icon
- **CSS bundle reduced 63%** (29 kB → 11 kB gzipped)
- **Source maps disabled in production** (saved ~2-3 MB download)
- **Build budgets tightened** — 1.5 MB warning, 2.5 MB error (was 5/10 MB)
- **Google Tag Manager deferred** to `requestIdleCallback` — no longer in critical path
- **Preconnect hints optimized** — removed unused origins, fixed `crossorigin` attributes
- **Environment files introduced** (`environment.ts` / `environment.prod.ts`) with `fileReplacements`
- **Removed runtime `config.json` fetch** — build-time config via environment files eliminates blocking network call on bootstrap

### Performance — Landing Page Rendering
- **Landing UI visible immediately** — GameComponent renders in SSR HTML without waiting for user registration
- **`setupUser()` deferred** via `afterNextRender` — runs in background after hydration
- **ThemeService hardened for SSR** — `localStorage` access guarded with `isPlatformBrowser`
- **All `localStorage` calls guarded** for SSR compatibility (GameComponent, HomeComponent, ThemeService)

### Fixes
- **Duplicate meta tags** removed from `index.html` (charset, viewport, theme-color)
- **Font loading** — Google Fonts and Material Icons now loaded asynchronously (`preload` + `onload`)
- **Microsoft Clarity** moved to end of `<head>` to avoid blocking parsing
- **Allowed hosts** configured in `CommonEngine` constructor (SSR was falling back to CSR)
- **SSR hydration mismatch** fixed — `afterNextRender` prevents client/server DOM differences
- **Dockerfile updated** — production stage uses `node:22-alpine` with Express SSR server
- **CI pipeline** — gateway URL injection via `sed` replaced with Node.js script (handles URL characters safely) then `env:`-based injection

### Breaking Changes
- **Docker container port changed** — app now listens on port 4000 (was 80). Docker Compose port mapping updated (`10000:4000`).
- **`public/assets/config.json` deleted** — gateway URLs now configured via `environment.prod.ts`
- **All NgModule files deleted** — any external imports of these modules must be updated

### Changed
- **Voting history UI redesigned** — ticket title dominates panel space, AVG value minimal right-aligned, active chip badge
- **GitHub icon** now uses registered SVG via `MatIconRegistry` instead of Font Awesome

## [1.1.0] — 2026-07-15

### Added
- **Import Tickets** — bulk paste (one per line) or file upload (CSV/JSON) dialog
- **Footer component** with logo, links, theme toggle, About dialog, and version number
- **Ticket navigation arrows** (◀ ▶) for switching between tickets without page reload
- **Ticket description** — expandable panel below ticket name (multi-paragraph support)
- **Re-vote on past tickets** from voting history with `Re-vote this ticket` button
- **Active ticket badge** in voting history indicating current ticket
- **Average voting value** displayed inline next to ticket title (only when votes exist)
- **Chat link support** — URLs auto-converted to clickable links (`linkify`)
- **Fluid transitions** — fade/slide animations using `@angular/animations`
- **Website changelog page** — auto-generated from `CHANGELOG.md` using `marked` (build-time)
- **Website "What's New" section** — changelog preview on homepage with version badges
- **Cross-platform build script** (`build.js`) for the marketing website
- **`llms.txt`** for AI agent browsing compliance
- **`MatMenuModule`, `MatTabsModule`, `MatDividerModule`** added to Material module

### Changed
- **Header redesign**: hamburger menu on left, brand text smaller, username on right
- **Welcome/username** moved from dedicated row into header toolbar (saves vertical space)
- **Theme toggle** moved into header menu (no longer standalone icon)
- **Landing page** now uses hero CTA style matching "Create Ticket" (, big buttons)
- **All game actions** (New Ticket, Reveal Votes, Vote Again) unified below voting cards
- **Players & Chat panels** are now collapsible with smooth toggle
- **Timer** always visible (disabled/dimmed after votes revealed)
- **Chat messages**: own messages right-aligned with purple background, others left-aligned
- **Players list**: current user bolded with purple highlight background
- **Voting history** only visible after first ticket created
- **Join Game** field accepts full URL (auto-extracts game ID)
- **Edit username** — clicking username text or edit icon opens update modal
- **Ticket navigation** uses `Location.replaceState` instead of route navigation (no blink)
- **Home layout** refactored to flex-based (no vertical scroll on short pages)
- **Website redesign**: smooth scroll, fade-in animations, hover-lift effects, consistent nav/footer
- **Footer text contrast** improved (`text-muted` → `text-secondary`) for accessibility
- **Footer logo** upgraded to 64x64 PNG for retina displays
- **Website nav**: backdrop-blur header, gradient top border on What's New section

### Fixed
- Chat collapse showing white background (HostBinding + CSS fix)
- Chat messages not scrolling (max-height constraint + flex chain fixes)
- Dark mode chat text unreadable (added dark overrides for primary-50/100/200)
- Mobile sidebar overlapping vote history (responsive overflow fixes)
- Vote count showing wrong numbers when switching tickets (data leak fix)
- Re-vote navigation 404 (missing `/ticket/` path segment)
- Empty players-actions div when no buttons to show
- Footer double margin causing vertical scroll
- `mat-option` selected state low contrast (global CSS override)
- Hardcoded colors replaced with design tokens in create-game component
- **Lighthouse optimizations**: charset first in `<head>`, non-blocking CSS, image dimensions, preconnects
- **Hero image aspect ratio** corrected to natural dimensions (1064×832)
- **Social links** missing `aria-label` attributes (accessibility)
- **Changelog page 404** — now built as `/changelog/index.html` for nginx static serving
- **CI changelog build** — copy `CHANGELOG.md` to website dir before Docker build

## [1.0.0] — 2026-07-14

> First stable release. Previously the application existed as **beta [0.0.1]** which
> contained most of the same features but was unstable, had unpolished UI, and
> lacked production hardening.

### Added
- **Microservices architecture** with GraphQL Federation
  - API Gateway (YARP reverse proxy)
  - GraphQL Fusion Gateway (HotChocolate)
  - Game Engine (game rooms, tickets, voting, PDF reports)
  - User Management (anonymous usernames, JWT auth, Redis-backed)
- **Angular 19 Web App** with:
  - Real-time voting via GraphQL WebSocket subscriptions
  - Hidden votes mechanism (votes concealed until "Reveal" clicked)
  - Server-Side Rendering (SSR) with prerendering for `/` and `/game`
  - PWA support with service worker and installable manifest
  - Apollo Angular GraphQL client with typed codegen
  - Angular Material UI with azure-blue theme
- **Marketing Website** with Tailwind CSS + Flowbite
- **SEO Optimizations:**
  - Comprehensive meta tags (OG, Twitter, canonical, hreflang)
  - JSON-LD structured data (WebSite, SoftwareApplication, FAQPage, WebApplication, BreadcrumbList)
  - robots.txt and sitemap.xml for both domains
  - Dynamic per-route page titles and meta descriptions
  - Semantic HTML landmarks and skip-to-content link
  - Dynamic sitemap endpoint on Game Engine
- **CI/CD Pipeline** (GitHub Actions):
  - Multi-stage deployment workflow with dependency ordering
  - Docker image builds pushed to GitHub Container Registry (ghcr.io)
  - SSH deployment to production servers
  - Separate workflows for infrastructure (PostgreSQL, Redis, monitoring)
- **Monitoring Stack** (OpenTelemetry, Prometheus, Loki, Grafana)
- **Rate limiting** on API Gateway (100 req/min fixed window)
- **Security headers** on all Nginx configs (CSP, HSTS, X-Frame-Options, etc.)
- **Nginx reverse proxy** with SSL termination (Let's Encrypt)
- Infrastructure split: public application server + private database server
- Central .NET package management (`Directory.Packages.props`)
- Clean Architecture across all backend services
- QuestPDF for PDF game report generation
- EF Core with PostgreSQL (code-first migrations)
- Redis caching (HybridCache + StackExchange.Redis)
- Shared NuGet package (`OpenPlanningPoker.Shared`) published to NuGet.org
- Health checks with UI response writer
- Game report PDF download
- Custom 404 error pages
- Microsoft Clarity analytics integration (ID: `xmim6e317s`)
- Breadcrumb navigation with `BreadcrumbList` structured data
- Comprehensive documentation (`docs/`, `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`)

### Changed
- Upgraded Node.js Docker images to 22 LTS (from 23 non-LTS and 18 EOL)
- Replaced `apollo-client` v2 with `@apollo/client` v3
- Exported BreadcrumbComponent from GameModule for use in HomeComponent
- Moved breadcrumb above player name in home layout
- Tailwind primary color palette aligned to brand purple (#7e3af2)

### Fixed
- **CRITICAL: `Database.Migrate()` was commented out** — database never created on fresh deploy
- Double COPY in website Dockerfile (security: source tree was copied to production image)
- CORS middleware ordering (now executes before GraphQL endpoint)
- `HeaderPropagationHandler` fragile Bearer token parsing
- `ApplicationErrorContants` typo → `ApplicationErrorConstants`
- FAQ structured data mismatched with visible HTML content
- `site.webmanifest` had empty `name` and `short_name` fields
- Twitter card typo: `@openplanninpoker` → `@openplanningpoker`
- User Management nginx proxy port (9091 → 9090)
- Footer copyright year updated to 2026
- Duplicate player display on game table (race condition in `getGamePlayers`)
- Hidden vote card width mismatch (added `box-sizing: border-box`)
- Enter key now submits create game form
- Voting history now respects hidden votes state
- `generate-schema.ps1` paths corrected in both projects
- Game Engine GraphQL project: added `Domain.Games` to GlobalUsings

## [0.0.1] — 2026-06 (Beta)

> Initial beta release. The application was functional end-to-end but had
> rough UI edges, missing polish, and stability issues that were addressed in v1.0.0.

### Added
- Basic game room creation and joining
- Real-time voting with GraphQL subscriptions
- Ticket creation and management
- Vote reveal mechanism
- PDF game report generation
- Angular Material UI (pre-redesign)
- Initial microservices setup (Game Engine, User Management, API Gateway)
- Docker Compose for local development
- Basic nginx configuration

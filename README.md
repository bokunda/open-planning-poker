# Open Planning Poker

 [Project Website](https://openplanningpoker.com) &nbsp;|&nbsp;  [Play Now](https://app.openplanningpoker.com)

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![.NET](https://img.shields.io/badge/.NET-10.0-512bd4.svg)](https://dotnet.microsoft.com/)
[![Angular](https://img.shields.io/badge/Angular-22-dd0031.svg)](https://angular.dev/)
[![GraphQL](https://img.shields.io/badge/GraphQL-HotChocolate%2016-e10098.svg)](https://chillicream.com/)

**Open Planning Poker** is a free and open-source agile estimation tool for Scrum teams. Create game rooms, invite your team, estimate user stories collaboratively, and export results — all in real-time.

## Features

- **Create & Join Poker Rooms** — Start a game and share the link with your team
- **Classic Planning Poker Voting** — Estimate user stories using Fibonacci, T-shirt sizes, or custom decks
- **Hidden Votes** — Votes are concealed until the team is ready to reveal them
- **Real-Time Updates** — GraphQL WebSocket subscriptions for instant vote and player updates
- **Run the Room Together** — Co-hosts, handing the host role over, observers who watch without voting, and removing a player
- **Auto-Reveal and Final Estimate** — Cards turn over when everyone has voted; the host records the agreed card
- **Ticket List** — Edit, delete and drag tickets into order; descriptions support a small Markdown subset
- **Async Voting** — Everyone votes on the tickets before the meeting; votes stay hidden until the reveal
- **Team Rooms** — Keep every sprint planning of a team, with the sprint history and a velocity chart
- **Run the Discussion** — Notes from the lowest and highest voters, a discussion timer, a confidence check, reactions and a "needs more information" flag
- **Sort a Long Backlog** — Players drag tickets onto card columns in silence; tickets they disagree on are marked for a talk
- **Plan the Sprint** — Available days per member, a point budget from past sprints, the chosen tickets, and a move into a Jira sprint
- **Reference Tickets and Insights** — Pin example tickets per card, search the estimate history, and see how sessions went and how long each card really took in Jira
- **Export Results** — Download game reports as PDF or CSV
- **Share the Recap** — A read-only recap link with a rich preview in Slack, Teams and email; confetti on consensus, room themes and emoji avatars
- **Sprint Retros** — Write in silence, group, vote with dots and carry action items over to the next sprint, with the sprint's numbers on the board
- **Public API and Webhooks** — Read a team's sessions and estimates with a token and get signed webhooks when tickets are estimated
- **Activity Log** — Who revealed votes, edited tickets or changed options, for hosts, team owners and organization admins; votes are never logged
- **Organizations** — Several team rooms of a company in one place, with every team's numbers side by side
- **AI Assistant (optional)** — A clarity check, split ideas and a discussion summary; it never suggests a card
- **Integrations** — Slack (/poker), a Microsoft Teams tab with a meeting side panel, Jira (import, save back, issue panel), GitHub, Linear and Azure DevOps
- **No Registration Required** — Anonymous usernames, no passwords, no personal data
- **English, Serbian and German** — The app follows the browser language and can be switched in the menu; the website, its guides and the changelog are translated too
- **Installable App** — Install on mobile and desktop; opens offline with a friendly notice
- **SEO Optimized** — Server-side rendering, structured data, meta tags for search engines
- **Docker Ready** — Run locally or deploy to production with Docker Compose
- **Rate Limiting & Security Headers** — Protected by design
- **Monitoring** — OpenTelemetry, Prometheus, Loki, and Grafana dashboards

## Documentation

| Document | Description |
|----------|-------------|
| [Architecture](docs/architecture.md) | System design, service matrix, data flow, Clean Architecture layers |
| [Setup & Development](docs/setup-and-development.md) | Prerequisites, local setup, project structure, env vars, tests |
| [Deployment](docs/deployment.md) | Production deployment, CI/CD, nginx, SSL, firewall, rollback |
| [SEO & Analytics](docs/seo-and-analytics.md) | SEO features, structured data, sitemap, GA4, Clarity |
| [Contributing](CONTRIBUTING.md) | How to contribute, coding standards, PR checklist |
| [Security](SECURITY.md) | Vulnerability reporting, security features, known limitations |
| [Changelog](CHANGELOG.md) | Release history and changes |
| [Code of Conduct](CODE_OF_CONDUCT.md) | Community standards |

## Architecture

Open Planning Poker follows a **microservices architecture with GraphQL Federation**:

```
Browser → Nginx (SSL) → Fusion Gateway → GraphQL Subgraphs
                                                                    ├── Game Engine (PostgreSQL)
                                                                    └── User Management (Redis)
```

See the [Architecture documentation](docs/architecture.md) for the full system design, service responsibility matrix, and data flow diagrams.

## Quick Start

```bash
# Clone the repo
git clone https://github.com/bokunda/open-planning-poker.git
cd open-planning-poker

# Start infrastructure (PostgreSQL + Redis)
docker compose up -d opp-db OpenPlanningPoker.Cache

# Build and start the backend: Game Engine :9091, User Management :9090, Fusion Gateway :10010
docker compose up -d --build openplanningpoker.fusion.gateway

# Start the frontend (Node.js 24.15+): Angular dev server :4200
cd frontend/open-planning-poker-web-app && npm install --legacy-peer-deps && npm start
```

Full setup guide: [docs/setup-and-development.md](docs/setup-and-development.md)

## Screenshots

### Game room

![A game room after the reveal: six players around the table, the average in the middle and each vote in the players list](./images/open-planning-poker-game-demo.png)

### Dark mode

![The same game room in dark mode](./images/open-planning-poker-game-demo-history.png)

## Technology Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | Angular 22 (SSR, PWA), TypeScript 6, Angular Material, Apollo Client, SCSS |
| **Website** | Static HTML, Tailwind CSS 4 |
| **Backend** | .NET 10, HotChocolate 16 GraphQL, MediatR, Entity Framework Core |
| **Gateway** | HotChocolate Fusion v2 |
| **Database** | PostgreSQL 15.5 |
| **Cache** | Redis 8.8 |
| **Testing** | xUnit, Testcontainers, Vitest, Playwright, Lighthouse CI |
| **Monitoring** | OpenTelemetry, Prometheus, Loki, Grafana |
| **Infrastructure** | Docker, Nginx, GitHub Actions, Let's Encrypt |
| **Shared** | OpenPlanningPoker.Shared NuGet package |

## Roadmap

- [x] Import tickets from CSV / JSON
- [x] Multiple deck types (Fibonacci, T-shirt sizes, custom)
- [x] Shared voting timer, auto-reveal
- [x] Dark mode theme
- [x] Co-hosts, host hand-over, observers, final estimate, CSV export
- [x] Team rooms with sprint history and velocity, async voting
- [x] Jira integration (import issues, save estimates back)
- [x] Slack app and a Microsoft Teams tab
- [x] GitHub, Linear and Azure DevOps import and save-back
- [x] Facilitation tools, reference tickets and estimation insights
- [x] Backlog sorting board, sprint capacity and plan
- [x] Shareable session recaps, room themes and celebrations
- [x] Sprint retrospectives in the team room
- [x] Public API and webhooks
- [x] Organizations with insights across teams
- [x] Optional AI assistant
- [ ] Sign-in with work accounts and a Pro plan
- [ ] Listings in the Slack App Directory, the Teams Store and the Atlassian Marketplace
- [x] English, Serbian and German, installable app (PWA)
- [x] Integration, end-to-end and Lighthouse checks on every pull request

## Support the project

Open Planning Poker is free, with no ads and no paid plan. If it saves your team time, you can help pay for the servers and new features:

- [Sponsor on GitHub](https://github.com/sponsors/bokunda) (no fee)
- [Buy me a coffee on Ko-fi](https://ko-fi.com/bpiskulic) (one-off, no account needed)

Stars, bug reports and pull requests help just as much. If your team uses it, you can add the badge to a README or wiki:

[![We estimate with Open Planning Poker](https://openplanningpoker.com/images/badge-light.svg)](https://openplanningpoker.com/?utm_source=badge)

The Markdown and HTML snippets (light and dark) are on the [support page](https://openplanningpoker.com/support/#badge).

## About the creator

Open Planning Poker is built by **Bojan Piskulic**, founder of **Bitcrafta**, a software agency that designs and builds web applications for its clients. Bojan created Open Planning Poker as the estimation tool he wanted for his own teams: free, without sign-up or ads, and open source, so anyone can read the code or run it on their own server.

## License

This project is licensed under the [GNU General Public License v3.0](LICENSE).

---

Built with  by [Bojan Piskulic](https://github.com/bokunda)


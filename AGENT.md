# Open Planning Poker — Agent Context

## Project Overview
Open Planning Poker is a free, open-source agile estimation tool for Scrum teams. Microservices architecture with GraphQL Federation, Angular 22 frontend, .NET 10 backend.

- **Website**: https://openplanningpoker.com
- **App**: https://app.openplanningpoker.com
- **Repo**: https://github.com/bokunda/open-planning-poker
- **Owner**: Bojan Piskulic (bokunda)

## Architecture

### Backend Services (Docker, .NET 10)
| Service | Port | Purpose |
|---------|------|---------|
| Fusion Gateway (HotChocolate) | 10010 | GraphQL schema stitching, header propagation |
| Game Engine | 9091 | Core: games, tickets, voting, PDF reports (PostgreSQL) |
| User Management | 9090 | Auth, anonymous usernames (Redis) |
| Shared NuGet | — | CORS, Auth, OTEL, HybridCache |

### Frontend
| App | Port | Tech |
|-----|------|------|
| Web App | 4200/10000 (ext) / 4000 (container) | Angular 22, Apollo, Angular Material, SSR, PWA |
| Website | 9010 | Tailwind CSS 4 |

### Infrastructure
- PostgreSQL 15.5 (private server 91.99.28.247)
- Redis 8.8 (private server, password required)
- Nginx reverse proxy with SSL (public server 162.55.213.9)
- Monitoring: OpenTelemetry, Prometheus, Loki, Grafana
- CI/CD: GitHub Actions (15 workflows)

## Key Files & Paths

### Critical Source Files
- `backend/open-planning-poker-game-engine/src/.../Program.cs` — Game Engine startup, sitemap endpoint
- `backend/open-planning-poker-game-engine/src/.../Extensions/ApplicationBuilderExtensions.cs` — **Database.Migrate() was commented out! Fixed.**
- `backend/open-planning-poker-graphql-gateway/Program.cs` — Fusion Gateway setup
- `backend/open-planning-poker-graphql-gateway/gateway.far` — **Fusion v2 archive (zip) — composed by `compose-gateway.sh`; CI/CD recomposes it on deploy**
- `backend/open-planning-poker-game-engine/src/.../schema-settings.json` — Fusion subgraph name + Docker DNS: `http://OpenPlanningPoker.GameEngine.GraphQL:8080/graphql`
- `backend/open-planning-poker-user-management/src/.../schema-settings.json` — Fusion subgraph name + Docker DNS: `http://OpenPlanningPoker.UserManagement.GraphQL:8080/graphql`

### Frontend Critical Files
- `frontend/open-planning-poker-web-app/src/app/features/home/game/game.component.ts` — Main game logic, voting state
- `frontend/open-planning-poker-web-app/src/app/features/home/home.component.ts` — Home + breadcrumb
- `frontend/open-planning-poker-web-app/src/app/app.config.ts` — Apollo setup, SSR-safe guards, GitHub icon registration
- `frontend/open-planning-poker-web-app/src/app/app.routes.ts` — Routes with SEO titles
- `frontend/open-planning-poker-web-app/src/environments/environment.ts` — Dev gateway URLs (localhost)
- `frontend/open-planning-poker-web-app/src/environments/environment.prod.ts` — Production gateway URLs (CI/CD may override)
- `frontend/open-planning-poker-website/index.html` — Landing page with structured data

### Config Files
- `docker-compose.yml` — Build contexts point to `./backend/...` and `./frontend/...`
- `docker-compose.override.yml` — Dev ports, OTEL endpoint (162.55.213.9)
- `docker-compose.prod.yml` — Production: restart policies, named volumes
- `.github/workflows/deploy-opp.yaml` — Orchestrates full deploy
- `nginx-config/*.md` — Reference nginx configs (HSTS, gzip, www redirect)

## Database Schema (PostgreSQL — opp-gameengine)
7 tables: Games, GameSettings, GamePlayer, Tickets, Votes, Audits, __EFMigrationsHistory
- **Migration was commented out** — `Database.Migrate()` now uncommented in ApplicationBuilderExtensions.cs

## Voting Feature (Latest Implementation)
- **Hidden votes**: `votesRevealed` flag in game.component.ts
- Votes show "?" (purple badge) until "Reveal Votes" clicked
- Average voting value also hidden until reveal
- Auto-reset on new ticket: `votesRevealed = false`, `votes = []`
- History accordion respects hidden state for current ticket
- `getVoteDisplay()` in players.component.ts returns "?" or value

## SEO Features Implemented
- Structured data: WebSite, SoftwareApplication, FAQPage, BreadcrumbList, WebApplication
- Dynamic sitemap from Game Engine (`/sitemap.xml`)
- SSR + prerendering for / and /game routes
- PWA with service worker and manifest
- Security headers: CSP, HSTS, X-Frame-Options, X-Content-Type-Options
- Meta tags: OG, Twitter cards, canonical, hreflang, keywords
- robots.txt + sitemap.xml for both domains
- Breadcrumb navigation with JSON-LD BreadcrumbList
- Microsoft Clarity: xmim6e317s
- GA4: Website G-03VCK0K926, App G-DEXZ4JTESJ

## Known Limitations
- All projects target net10.0; `dotnet run` works for a single subgraph only, the gateway needs the Docker DNS names in `gateway.far`
- `gateway.far` must be recomposed after schema changes (use `backend/open-planning-poker-graphql-gateway/compose-gateway.sh` or `regenerate-gateway.sh`)
- Fusion Gateway HTTPS port removed in local override (no dev cert in Docker)
- CORS only localhost in appsettings (CI/CD overwrites)
- Node 24-alpine for both Docker stages
- Apollo client uses `--legacy-peer-deps` due to version conflicts
- App container runs Node.js SSR server on port 4000 (not nginx on 80)
- All components are standalone (NgModules removed in 1.2.0)
- Font Awesome removed (1.2.0); replaced with Material Icons + inline SVG
- Gateway URLs configured via environment.ts/environment.prod.ts (not config.json)

## Local Development Setup
```bash
# Start infrastructure
docker compose up -d opp-db OpenPlanningPoker.Cache

# Create database
docker exec OpenPlanningPoker.Db createdb -U postgres opp-gameengine

# Build & start all services
docker compose up -d --build

# Start Angular dev server
cd frontend/open-planning-poker-web-app
npm install --legacy-peer-deps
npm start  # http://localhost:4200
```

## CI/CD Info
- Registry: ghcr.io/bokunda/*
- Deploy via SSH to 162.55.213.9
- gateway.far recomposed during deploy-opp-gateway workflow
- config.json overwritten during deploy-opp-ui workflow
- Private server 91.99.28.247: PostgreSQL + Redis only
- CI/CD uses GitHub Variables (SSH_HOST, POSTGRES_PASSWORD, etc.)
- Branch protection: requires PR (bypassed for admin)

## Common Pitfalls
1. **Database not created** — `Database.Migrate()` was commented out. Run `createdb opp-gameengine` manually if needed.
2. **gateway.far has Docker DNS URLs** — Recompose after schema changes. CI/CD handles production.
3. **Fusion Gateway HTTPS crash** — Exit code 139. Fixed by removing ASPNETCORE_HTTPS_PORTS from override.
4. **User Management / Game Engine hang** — Serilog Loki sink blocks startup if Loki unavailable. Added console sink to Dev configs.
5. **Duplicate players** — getGamePlayers() was overwriting list. Fixed with merge logic.
6. **config.json localhost** — CI/CD overwrites during build. Safe to keep localhost for dev.
7. **Angular Material imports** — `MatSelectModule`, `MatProgressSpinnerModule`, `MatSlideToggleModule`, `MatBadgeModule` added to MaterialModule.
8. **Schema changes require gateway.far recomposition** — Run `compose-gateway.sh` (or `generate-schema.ps1`) then `docker compose build` + `up -d`.
9. **takeUntilDestroyed context error (NG0203)** — Must inject `DestroyRef` and pass to `takeUntilDestroyed(this.destroyRef)` when used outside injection context (e.g., in paramMap subscription callbacks).
10. **RedisValue ambiguity** — `JsonSerializer.Deserialize<T>(RedisValue)` is ambiguous; cast to `(string)value` explicitly.
11. **Shared project is a NuGet package** — `OpenPlanningPoker.Shared` 1.3.0. Local changes to `backend/open-planning-poker-shared/` are **ignored by Docker**. Register services directly in the consuming project's `Program.cs` instead.
12. **Gateway regeneration workflow** — After schema/C# changes to GameEngine GraphQL types, run `compose-gateway.sh` (or `generate-schema.ps1`) for local Docker (`docker compose build` → `docker compose up -d --force-recreate`) and commit the updated `gateway.far`. The Deploy OPP Gateway workflow recomposes the same `backend/open-planning-poker-graphql-gateway/gateway.far` (the file the image copies) and fails if the composed schema lacks expected fields. Subgraph URLs inside it are Docker DNS names; do not point them at public URLs.
13. **Nginx: `location ~*` blocks without `proxy_pass`** — These capture static asset requests but don't forward to containers. Remove them when proxying to Docker containers; use only `location /` with `proxy_pass`.
14. **Nginx: use `127.0.0.1` not public IP** — Proxy to `127.0.0.1:PORT` for Docker containers on the same host. Public IP loops through external network.
15. **Website container shows default nginx page** — Build script (`package.json`) must copy HTML, images, robots.txt etc. to `dist/`. Fixed: `cp` commands added to `npm run build`.
16. **Sitemap entity property: `CreatedOn`** — Domain entity uses `DateTimeOffset CreatedOn`, column in PostgreSQL is `"CreatedOn"`. Not `CreatedAt`.
17. **DNS propagation after nameserver change** — Use `nslookup domain.com 8.8.8.8` for global check. Local ISP DNS may lag 24-48h. Google DNS can be set manually as workaround.

## Technical Notes

### Redis & Chat Infrastructure
- `IConnectionMultiplexer` registered as singleton in GameEngine `Program.cs` (not in Shared NuGet pkg)
- Chat messages stored in Redis list with key `chat:{gameId}`, 100 msg max, 24h TTL
- Pub-sub via `ITopicEventSender` (HotChocolate) for real-time delivery
- History query `chatMessages(gameId)` reads from Redis via `IDatabase.ListRangeAsync`

### HotChocolate Mutation Conventions
- Payload field name = camelCase of **return type** (e.g., `VotesRevealed` → `votesRevealed`), NOT method name
- `[MutationType]` + `[SubscriptionType]` attributes auto-generate schema types
- Topic format: `{nameof(MutationMethod)}_{parameterValue}`

### Frontend Subscription Lifecycle
- Use `takeUntilDestroyed(this.destroyRef)` (with injected `DestroyRef`) when subscribing outside injection context
- `ngOnChanges` for inputs that arrive after init (e.g., `gameId` via `@Input()`)
- Apollo subscriptions via `this.apollo.subscribe()`, queries via `this.apollo.watchQuery().valueChanges`

## Features Implemented (2026-07-15)

### Custom Purple Material Theme
- `src/theme.scss` — #7e3af2 purple palette (m2-define-palette)
- Dark theme variant: `mat.m2-define-dark-theme` applied via `.dark-theme` class
- `angular.json` references `src/theme.scss` instead of prebuilt CSS

### Dark Mode
- `ThemeService` (`src/app/shared/theme.service.ts`) — localStorage persistence, prefers-color-scheme detection
- Toggle button in header with sun/moon icon
- Material dark theme colors via `.dark-theme` class
- CSS custom properties for non-Material elements in `styles.scss`

### Host/Admin Role (enforced server-side)
- Host = game creator, stored as `Game.CreatedBy` and exposed as `Game.hostId`; `createGame` requires a valid token
- `IGameAccessService` (`GameEngine.Application/Abstractions/Authorization`) checks host / membership in every mutation
- Host-only: create/update/delete ticket, settings, `revealVotes`, `reVoteTicket`
- Members only (joined the game): vote, chat, PDF report
- Frontend `isHost` getter just compares `game.hostId` with the current user id (no localStorage)

### Hidden Votes (enforced server-side)
- `Ticket.VotesRevealed` column (migration `AddTicketVotesRevealed`; existing tickets marked revealed)
- Before reveal `getVotes`, `Ticket.votes`, `onVoteCreatedOrUpdated` and the PDF report never expose other players' values (value `""`, average `0`)
- `revealVotes` sets the flag and its payload/subscription carries all votes; `reVoteTicket` hides them again

### Request limits & rate limiting
- Container ports are published on `127.0.0.1` only; nginx (same host) is the single public entry. This is what makes `X-Real-IP` trustworthy.
- Fusion gateway: token bucket per client IP (`X-Real-IP`), burst 200, 100 tokens / 10 s (`RateLimiting:*` config). The gateway forwards `X-Real-IP` to subgraphs.
- Game Engine / User Management: the same limiter, but only for traffic that came straight from nginx (has `X-Forwarded-For`, e.g. WebSocket on ge.); gateway traffic is not counted twice.
- Per-action limits (`ActionRateLimiter`): createGame 10/min, report 5/min, chat 30/min, createTicket 300/min, vote 120/min, joinGame 60/min per user; registerUser 30/min per IP; changeUsername 10/min per user. Error code `RateLimited`.
- GraphQL: max depth 10, execution timeout 10 s (gateway 15 s), request body max 256 KB; introspection, Nitro IDE and exception details only in Development.
- FluentValidation runs through `ValidationBehavior` in the MediatR pipeline (error code `ValidationFailed`). Decks: 2-30 unique cards, each up to 10 chars; votes must be a card of the game's deck.
- `/_health` returns 404 for requests that came through nginx.
- Production runs with `ASPNETCORE_ENVIRONMENT=Production`; logs go to the console (`docker logs`). Loki is not wired in (it never was in production).
- Mapping is explicit code (`Application/Mappings.cs`, `GraphQL/Features/GraphQLMappings.cs`); AutoMapper was removed.

### Monitoring
- Stack in `backend/open-planning-poker-monitoring-services` (compose project `opp-metrics`, `/home/root/opp-metrics` on the app server). All ports bind to 127.0.0.1; Grafana is reached via nginx (`grafana.openplanningpoker.com` → 127.0.0.1:3000).
- Grafana data lives in the `opp-metrics_grafana-data` volume (it used to live only inside the container).
- Apps send OTLP to `http://otel-collector:4317` over `oppnetwork` (`vars.OTEL_ENDPOINT`); the collector joins that network.

### Secrets
- JWT secret comes only from env `Authentication__Secret` (min. 32 chars); services refuse to start without it. The old committed secret is rejected.
- Tokens are issued/validated with issuer + audience (`open-planning-poker`), registered locally in each service (`JwtAuthenticationExtensions`), not via the Shared NuGet
- CI passes the DB password and the JWT secret as container env vars at `docker run`; they are no longer baked into images
- Required GitHub secrets: `OPP_JWT_SECRET`, `POSTGRES_PASSWORD`
- Redis requires a password (`REDIS_PASSWORD` secret, min. 32 letters and digits), set by the Deploy Redis workflow
- Local dev: `launchSettings.json` and `docker-compose.override.yml` provide a local-only secret

### Multiple Voting Decks
- Presets in `src/app/shared/deck-presets.ts`: Fibonacci, Modified Fibonacci, T-Shirt Sizes, Powers of 2
- Backend: `CreateGameInput.deckSetup` optional string param in `GameMutations.CreateGameAsync`
- Frontend: Deck selector dropdown in create-game dialog, defaults to Fibonacci
- Custom deck editor: select "Custom Deck" and enter comma-separated values with live preview

### Game Timer
- `VotingComponent` — 60-second countdown timer (host-only)
- Play/Stop/Reset controls, auto-reveal votes on expiry
- Pulse animation when ≤10 seconds remaining (`timerWarning` class)

### Voting Consensus Indicator
- "X/Y voted" displayed on the poker table (center) and mobile view
- `votedCount`, `totalPlayers`, `consensusLabel` getters in `PlayersComponent`

### QR Code Sharing
- `QrShareDialogComponent` — QR code via `api.qrserver.com` (zero dependencies)
- Purple-colored QR code (#7e3af2), copy link button with clipboard API
- Share button (qr_code icon) in game details next to copy button

### Chat/Discussion (Redis, 24h TTL)
- Backend: `ChatMessage` GraphQL type, `ChatMutations.SendChatMessageAsync`, `ChatSubscriptions.OnChatMessage`
- Uses `ICurrentUserProvider` for player name, `ITopicEventSender` for Redis pub-sub
- **Persistence**: Messages stored in Redis list (`chat:{gameId}`) with 24h TTL (max 100 messages)
- **History**: `ChatQueries.GetChatMessagesAsync` — `chatMessages(gameId)` query fetches on page refresh
- Frontend: `ChatComponent` — FAB toggle, slide-up panel, `ngOnChanges` for gameId binding
- Real-time delivery via WebSocket subscription + history via watchQuery
- Dark mode: black message bubbles (#000), white text (#fff), purple author names

### Reveal Votes (Broadcast)
- Backend: `RevealVotesAsync` mutation + `OnVotesRevealed` subscription
- `VotesRevealed` type: `{ ticketId, revealedBy }`
- When host clicks "Reveal Votes": mutation publishes event, all clients receive subscription → `votesRevealed = true`
- Replaces previous client-side-only flag

### Consensus Counter Fix
- `subscribeToPlayerJoined` now increments `totalCount` when adding new players
- `consensusLabel` properly updates to reflect "X/Y voted" after players join

### Performance Optimizations
- `takeUntilDestroyed()` on all subscription-based methods
- `trackBy` on all 9 `*ngFor` loops: breadcrumb, players (6), voting-history (2), voting cards
- Mobile responsive: `max-width`/`width:100%` on table-container, game, voting cards

### Loading & Error States
- `LoadingComponent` with `mat-spinner` and configurable message
- Apollo error link in `app.config.ts` for global error handling
- Loading state in game component while game data loads

### SEO Optimizations (2026-07-15)
- **Deleted static `public/sitemap.xml`** — dynamic Game Engine endpoint serves game URLs (`/game/{id}`, `/game/{id}/ticket/{ticketId}`)
- **Dynamic canonical URL** per route — `HomeComponent.updatePageMeta()` updates `og:title`, `og:description`, `og:url`, `twitter:title`, `twitter:description`
- **Nginx cache headers**: `expires 1y` + `Cache-Control: public, immutable` for static assets (JS, CSS, images, fonts)
- **App `index.html`**: added `hreflang`, `apple-touch-icon`, `twitter:image:width/height`, granular `robots` meta
- **Website**: aligned FAQ structured data with visible HTML, uncommented footer logo, PNG logo instead of SVG
- **`font/woff2 font/woff`** added to `gzip_types` in all nginx configs

### CI/CD Notes
- **GitHub Actions**: `actions/checkout@v4.2.2`, `actions/setup-dotnet@v4.3.0` (Node 24 support)
- **Lazy Redis connection**: `IConnectionMultiplexer` uses factory lambda to avoid connect during `schema export` in CI
- **Angular schema**: `serviceWorker` must be string path (`"ngsw-config.json"`), not boolean `true`
- **Website Dockerfile fix**: Build script copies ALL assets (CSS, HTML, images, robots.txt, sitemap) to `dist/` before container packaging. Uses `cp` commands in `npm run build`.
- **Nginx proxy**: Both website and app use `127.0.0.1` for Docker container proxy. No `location ~*` blocks — all traffic goes through `location /` with `proxy_pass`. Sitemap endpoint on app proxies to GameEngine on port 9091.

## Naming Conventions
- Docker containers: PascalCase with dots (OpenPlanningPoker.GameEngine.GraphQL)
- Docker DNS: lowercase with dots (openplanningpoker.gameengine.graphql)
- Commits: Conventional Commits (feat:, fix:, docs:, chore:)
- Branches: feature/, fix/, docs/, chore/

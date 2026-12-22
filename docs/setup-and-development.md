# Setup & Development

## Prerequisites

| Tool | Minimum Version | Purpose |
|------|----------------|---------|
| [.NET SDK](https://dotnet.microsoft.com/download/dotnet/10.0) | 10.0 | Backend services |
| [Node.js](https://nodejs.org/) | 24.15 (or 22.22.3) | Frontend build |
| [Docker](https://www.docker.com/) | 24+ | PostgreSQL, Redis, containerized builds |
| [Angular CLI](https://angular.dev/cli) | 22.x | Frontend development server |
| [Git](https://git-scm.com/) | 2.40+ | Version control |
| [PowerShell](https://learn.microsoft.com/powershell/) | 7+ | Schema generation scripts |

## Quick Start (Local Development)

### 1. Clone the Repository

```bash
git clone https://github.com/bokunda/open-planning-poker.git
cd open-planning-poker
```

### 2. Start Infrastructure

```bash
docker compose up -d opp-db OpenPlanningPoker.Cache
```

This starts PostgreSQL (port 5432) and Redis (port 6379).

### 3. Start Backend Services

```bash
docker compose up -d --build openplanningpoker.fusion.gateway
```

This builds and starts the gateway and both subgraphs:

| Service | URL |
|---------|-----|
| Fusion Gateway | http://localhost:10010/graphql |
| Game Engine | http://localhost:9091/graphql |
| User Management | http://localhost:9090/graphql |

The Game Engine creates its database and applies the migrations on startup.

#### Running one service with `dotnet run`

To debug a subgraph outside Docker, stop its container and run it on the same port:

```bash
docker compose stop OpenPlanningPoker.GameEngine.GraphQL
cd backend/open-planning-poker-game-engine/src/OpenPlanningPoker.GameEngine.GraphQL
dotnet run
# → http://localhost:9091/graphql
```

`launchSettings.json` points it at PostgreSQL and Redis on `localhost`. Use the service's own `/graphql` page to
test it: the gateway reaches the subgraphs by their Docker DNS names (stored in `gateway.far`), so it does not
see a service started with `dotnet run`, and the gateway itself has to run in Docker.

### 4. Start Frontend

```bash
cd frontend/open-planning-poker-web-app
npm install --legacy-peer-deps
npm start
# → http://localhost:4200
```

### 5. Generate GraphQL Types (Optional)

```bash
cd frontend/open-planning-poker-web-app
npm run generate-types
```

This uses `graphql-codegen` to generate TypeScript types from the Fusion Gateway schema.

## Project Structure

```
open-planning-poker/
├── backend/
│   ├── open-planning-poker-graphql-gateway/      # HotChocolate Fusion Gateway
│   ├── open-planning-poker-game-engine/          # Core game logic
│   │   └── src/
│   │       ├── OpenPlanningPoker.GameEngine.Domain/        # Entities, interfaces
│   │       ├── OpenPlanningPoker.GameEngine.Application/   # MediatR commands/queries
│   │       ├── OpenPlanningPoker.GameEngine.Infrastructure/# EF Core, Redis, OTEL
│   │       ├── OpenPlanningPoker.GameEngine.GraphQL/       # GraphQL API layer
│   │       └── OpenPlanningPoker.GameEngine.Api.Models/    # Shared DTOs
│   ├── open-planning-poker-user-management/      # User identity
│   ├── open-planning-poker-shared/               # NuGet package (auth, CORS, OTEL, cache)
│   └── open-planning-poker-monitoring-services/  # Docker Compose (metrics stack)
├── frontend/
│   ├── open-planning-poker-web-app/              # Angular 22 SPA + SSR + PWA
│   └── open-planning-poker-website/              # Tailwind CSS landing page
├── nginx-config/                                 # Nginx reference configs for each subdomain
├── diagrams/                                     # Architecture and database diagrams
├── docs/                                         # Documentation
├── docker-compose.yml                            # Docker Compose configuration
├── docker-compose.override.yml                   # Development overrides (ports, volumes)
└── docker-compose.prod.yml                       # Production overrides (env, restart policy)
```

## Environment Variables

### Backend Services

| Variable | Service | Default | Description |
|----------|---------|---------|-------------|
| `ASPNETCORE_ENVIRONMENT` | All | `Development` | ASP.NET environment |
| `ASPNETCORE_HTTP_PORTS` | All | `8080` | HTTP port inside container |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | All | — | OpenTelemetry collector |
| `POSTGRES_DB` | PostgreSQL | `postgres` | Database name |
| `POSTGRES_USER` | PostgreSQL | `postgres` | Database user |
| `POSTGRES_PASSWORD` | PostgreSQL | `postgres` | Database password |
| `DOCKER_REGISTRY` | Compose | — | Container registry prefix |

### Connection Strings

Game Engine `appsettings.json`:
```json
"ConnectionStrings": {
    "Database": "Host=opp-db;Port=5432;Database=opp-gameengine;Username=postgres;Password=postgres;",
    "Cache": "OpenPlanningPoker.Cache:6379"
}
```

User Management `appsettings.json`:
```json
"ConnectionStrings": {
    "Cache": "OpenPlanningPoker.Cache:6379"
}
```

> ** Production warning:** Do not use hardcoded credentials in production. Use environment variables or a secrets manager.

## Running Tests

### Backend Tests

```bash
# Game Engine — all test projects
cd backend/open-planning-poker-game-engine
dotnet test

# Specific test project
dotnet test test/OpenPlanningPoker.GameEngine.Domain.UnitTests
dotnet test test/OpenPlanningPoker.GameEngine.GraphQL.Tests
dotnet test test/OpenPlanningPoker.GameEngine.Architecture.Tests
dotnet test test/OpenPlanningPoker.GameEngine.IntegrationTests   # needs Docker
```

Test types:
- **Domain and Application Unit Tests** — Pure business logic, validation, server texts
- **GraphQL Tests** — Schema snapshot, chat access, WebSocket tokens
- **Integration Tests** — The GraphQL API against real PostgreSQL and Redis started by Testcontainers (Docker must be running)
- **Architecture Tests** — NetArchTest rules enforcing Clean Architecture boundaries

### Frontend checks

```bash
cd frontend/open-planning-poker-web-app
node scripts/check-i18n.mjs   # en, sr and de have the same keys; templates use only existing keys
npm test                      # unit tests with Vitest (add -- --watch=false for a single run)
```

Texts live in `src/app/i18n/en.ts`, `sr.ts` and `de.ts`. Add a key to all three; templates use
`{{ 'section.key' | transloco }}` and code uses `TranslocoService.translate('section.key')`.
The website is in English, Serbian (`/sr/`) and German (`/de/`), in `frontend/open-planning-poker-website/i18n/`:

- `<lang>.json` translates the home page and the shared header and footer (English text → translation); the
  build fails if a text in those files is no longer on the page.
- `<lang>/<guide>.html` and `<lang>/changelog.html` are the guides and the changelog page, translated as whole
  files. A new guide in `pages/` needs both translations, or the build fails.
- `<lang>/CHANGELOG.md` is the translated changelog. **Every release in `CHANGELOG.md` must be added to both
  translations in the same PR**; the website build fails when the releases differ.

Error messages of the Game Engine and User Management are translated by error code
(`Localization/ServerText.cs` in each service) and follow the `Accept-Language` header, which the gateway forwards.

### End-to-end tests and Lighthouse

```bash
# Backend: PostgreSQL, Redis, both subgraphs and the gateway
docker compose -f docker-compose.e2e.yml up -d --build --wait

# App built against the local backend
cd frontend/open-planning-poker-web-app && npx ng build --configuration e2e && cd -

# Playwright starts the SSR app on :4000
cd e2e && npm ci && npx playwright install chromium && npx playwright test
```

CI (`.github/workflows/ci.yaml`) runs all of this on every pull request, plus Lighthouse budgets
(`e2e/lighthouserc.cjs`: performance ≥ 90, accessibility 100, best practices ≥ 95, SEO ≥ 95).

## Schema Generation & Fusion Compose

When GraphQL types change, recompose the gateway's Fusion v2 archive (`gateway.far`) and commit it:

```bash
# Once: the Nitro CLI
dotnet tool install -g ChilliCream.Nitro.CommandLine --version 16.7.7

# Exports both subgraph schemas and composes backend/open-planning-poker-graphql-gateway/gateway.far
./backend/open-planning-poker-graphql-gateway/compose-gateway.sh
# Windows: ./backend/open-planning-poker-graphql-gateway/generate-schema.ps1
```

Each subgraph's name and URL (Docker DNS) are in its `schema-settings.json`. A field or type defined in both
subgraphs must be `@shareable`, or composition fails with `INVALID_FIELD_SHARING`.

## Database Migrations

```bash
cd backend/open-planning-poker-game-engine/src/OpenPlanningPoker.GameEngine.GraphQL

# Create a migration
dotnet ef migrations add MigrationName --startup-project . --project ../OpenPlanningPoker.GameEngine.Infrastructure

# Apply migrations
dotnet ef database update
```

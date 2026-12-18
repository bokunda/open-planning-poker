# SEO & Analytics

Open Planning Poker implements a comprehensive SEO strategy across both the marketing website and the web application.

## SEO Features

### Website (`openplanningpoker.com`)

| Feature | Implementation |
|---------|---------------|
| **Title Tag** | `Open Planning Poker — Free Open-Source Agile Estimation` (55 chars; all guides & landing pages tuned to ≤60 chars) |
| **Meta Description** | Intent-aligned descriptions tuned to ≤155 chars across EN, SR, and DE |
| **Localization & hreflang** | Full trilingual editions (`/`, `/sr/`, `/de/`) with bidirectional `hreflang` (`en`, `sr-Latn`, `de`, `x-default`) and `og:locale` (`en_US`, `sr_RS`, `de_DE`) |
| **Canonical URL** | Self-referencing canonical per language and page |
| **Open Graph Tags** | Full set: `og:title`, `og:description`, `og:image` (1200×630 `og-card.png`), `og:image:width/height/alt`, `og:type`, `og:url`, `og:site_name`, `og:locale` |
| **Twitter Card** | `summary_large_image` with title, description, image and alt text |
| **Robots Meta** | Per-page `<meta name="robots">` (`index, follow, ...` on content pages; `noindex, follow` on `404.html`; no conflicting `X-Robots-Tag: index` header on 404s) |
| **robots.txt** | Allows all crawlers, references same-host `sitemap.xml` and `Agentmap` (`/.well-known/ard.json`) |
| **sitemap.xml** | Same-host only (`openplanningpoker.com`), trilingual `xhtml:link` alternates, image sitemap on home, priority tiers (`1.0`/`0.9` home, `0.8` guides/tools/blog, `0.6` changelog, `0.3` legal/support) |
| **AI & Agent Discovery** | `llms.txt` directory and `/.well-known/ard.json` + `/.well-known/ai-catalog.json` |
| **Custom 404 Page** | Semantic, branded, with `noindex` meta tag |
| **Semantic HTML** | `<header>`, `<main>`, `<footer>`, `<nav>`, `<section>`, proper heading hierarchy (`h1` → `h2` → `h3`) |
| **Image Alt Text** | Descriptive alt attributes on all images |
| **Image Dimensions** | Explicit `width`/`height` to prevent CLS |
| **Lazy Loading** | `loading="lazy"` on below-fold images |
| **Preconnect** | Google Tag Manager, app subdomain |
| **Preload** | Critical hero image |
| **DNS Prefetch** | GitHub buttons CDN |
| **Web Manifest** | PWA-capable with icons, theme color `#7e3af2` |

### Structured Data (JSON-LD)

| Schema Type | Purpose |
|-------------|---------|
| `Organization` (`#org`) | Site publisher entity with logo, `sameAs`, founding date |
| `WebSite` (`#website`) | Site identity linked to `#org` |
| `SoftwareApplication` (`#app`) | Free tool metadata (`isAccessibleForFree: true`, `price: 0`, linked to `#org`) |
| `Article` & `BlogPosting` | Guides and blog posts with `@id`, `mainEntityOfPage`, `image`, `datePublished`, `dateModified`, `author`, and `#org` publisher (deprecated `HowTo` blocks removed) |
| `CollectionPage` | Blog index (`/blog/`) |
| `FAQPage` | FAQ blocks matching visible HTML verbatim |
| `BreadcrumbList` | Per-language breadcrumb navigation |

### Web App (`app.openplanningpoker.com`)

| Feature | Implementation |
|---------|---------------|
| **Dynamic Title & Meta** | Per-route titles, descriptions, OG and Twitter cards in Angular SSR (`HomeComponent`, `RecapComponent`, `ErrorsComponent`) |
| **Canonical URL** | Real `<link rel="canonical">` updated via `DOCUMENT` per route |
| **Indexability Control** | Public entry routes (`/`, `/game`, `/team`, `/org`) are `index, follow`; ephemeral rooms (`/game/:id`, `/team/:teamId`, `/org/:orgId`, `/retro/:gameId`), `/recap/:token` and 404s render `noindex, nofollow` |
| **robots.txt** | Allows public routes, disallows `/_health`, `/integrations/`, `/teams/config`, `/estimate` |
| **sitemap.xml** | Static public entry routes (`/` and `/game`) served by Game Engine (ephemeral rooms excluded to avoid 404s) |
| **Angular SSR (Server-Side Rendering)** | Prerendered HTML for `/` and `/game` routes for crawlers |
| **PWA** | Service worker with caching strategy, installable manifest |
| **Security Headers** | CSP, HSTS, X-Frame-Options, X-Content-Type-Options, Referrer-Policy, Permissions-Policy, Cross-Origin-Resource-Policy |
| **Gzip Compression** | Enabled for text-based assets |
| **Cache Headers** | 1-year expiry with `immutable` for static assets, `no-cache` for HTML |
| **Semantic HTML** | `<header>`, `<main id="main-content">`, `<section>` with `aria-label`, skip-to-content link |
| **Breadcrumbs** | Dynamic breadcrumb navigation with `BreadcrumbList` structured data |

### Structured Data (Web App)

| Schema Type | Purpose |
|-------------|---------|
| `WebApplication` | App identity, free pricing, author |
| `BreadcrumbList` | Dynamic per-route breadcrumbs (Home → Game → Voting) |

## Dynamic Sitemap

The Game Engine serves `/sitemap.xml` with:
- Static routes (Home, Game creation page)
- Up to 1000 dynamic game URLs with `<lastmod>` dates from the database
- Appropriate `changefreq` and `priority` per URL type

## Performance Optimizations

- **CSS**: Tailwind CSS (purged/minified in production), Angular Material with lazy-loaded styles
- **JavaScript**: Angular bundles with code splitting, service worker for offline caching
- **Images**: Explicit dimensions, lazy loading, alt text
- **Fonts**: Google Fonts with `display=swap`, Material Icons from CDN
- **Caching**: Static assets 1-year immutable cache, HTML no-cache via nginx

## Analytics

### Google Analytics 4

| Property | GA4 ID | Domain |
|----------|--------|--------|
| Website | `G-03VCK0K926` | `openplanningpoker.com` |
| Web App | `G-DEXZ4JTESJ` | `app.openplanningpoker.com` |

### Microsoft Clarity

| Property | Clarity ID | Domain |
|----------|-----------|--------|
| Shared | `xmim6e317s` | Both domains |

Clarity provides heatmaps, session recordings, and user behavior insights.

## SEO Checklist (Google Lighthouse)

| Criterion | Status |
|-----------|--------|
| Valid `robots.txt` |  Both domains |
| Valid `sitemap.xml` |  Static + dynamic |
| Unique, descriptive title tags |  Dynamic per route |
| Unique meta descriptions |  Dynamic per route |
| `hreflang` tags |  Website |
| Canonical tags |  Both domains |
| Valid structured data |  5 schema types (website) + 2 (web app) |
| Mobile-friendly |  Responsive Tailwind + Angular Material |
| HTTPS enforced |  Via nginx 301 redirects |
| Semantic HTML landmarks |  `<header>`, `<main>`, `<footer>`, `<section>`, `<nav>` |
| Accessible skip-to-content link |  Web app |
| Proper 404 page |  Both domains |
| Image alt text |  All images |
| Page speed |  SSR, PWA caching, gzip, lazy loading |

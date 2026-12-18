/**
 * Cross-platform build script for the marketing website.
 * Generates changelog HTML and copies all assets to dist/.
 */
const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const dist = path.resolve(__dirname, 'dist');

// Clean dist
if (fs.existsSync(dist)) {
  fs.rmSync(dist, { recursive: true });
}
fs.mkdirSync(dist, { recursive: true });

// Generate changelog
console.log('📋 Generating changelog...');
const { english, translated } = require('./generate-changelog');

// Build Tailwind CSS
console.log('🎨 Building Tailwind CSS...');
execSync('npx @tailwindcss/cli -i input.css -o dist/output.css --minify', { stdio: 'inherit' });

// Copy and process changelog.html → changelog/index.html (so /changelog works)
const changelogDir = path.join(dist, 'changelog');
fs.mkdirSync(changelogDir, { recursive: true });
const changelogTemplate = fs.readFileSync(path.resolve(__dirname, 'changelog.html'), 'utf-8');
const changelogContent = fs.readFileSync(path.resolve(__dirname, 'changelog-content.html'), 'utf-8');
const changelogFinal = changelogTemplate.replace('<!-- CHANGELOG_CONTENT -->', changelogContent);

// Home page: "What's new" card and version from the newest release in CHANGELOG.md
const release = english.release;
const latestRelease = { en: english.card, sr: translated.sr.card, de: translated.de.card };
// The stylesheet is small (~7 KB gzipped), so it is inlined into every page: no render-blocking request.
const css = fs.readFileSync(path.join(dist, 'output.css'), 'utf-8');
fs.rmSync(path.join(dist, 'output.css'));
console.log(`  ✓ CSS inlined (${Math.round(css.length / 1024)} KB)`);

// GitHub star count for the header button, fetched at build time (no third-party script on the page).
let stars = '';
try {
  stars = execSync(
    `node -e "fetch('https://api.github.com/repos/bokunda/open-planning-poker',{headers:{'User-Agent':'opp-website-build'}}).then(r=>r.json()).then(j=>console.log(j.stargazers_count ?? ''))"`,
    { timeout: 8000, encoding: 'utf-8' }).trim();
} catch { /* offline build: the button shows without a count */ }
const starsHtml = /^\d+$/.test(stars) ? `<span class="star-count">${stars}</span>` : '';
console.log(`  ✓ GitHub stars: ${stars || 'unknown'}`);

// Shared <head> parts, header and footer (partials/), used by every page.
const partial = name => fs.readFileSync(path.resolve(__dirname, 'partials', name), 'utf-8');
const sitePartials = { head: partial('head.html'), header: partial('header.html'), footer: partial('footer.html') };

const fillRelease = (html, lang = 'en') => html
  .replace('<!-- SITE_HEAD -->', sitePartials.head)
  .replace('<!-- SITE_HEADER -->', sitePartials.header)
  .replace('<!-- SITE_FOOTER -->', sitePartials.footer)
  .replace('<!-- LATEST_RELEASE -->', latestRelease[lang])
  .replace(/<!-- APP_VERSION -->/g, `v${release.version}`)
  .replace(/__APP_VERSION__/g, release.version)
  .replace('<!-- GITHUB_STARS -->', starsHtml)
  .replace(/<link href="\.?\/output\.css" rel="stylesheet">/g, () => `<style>${css}</style>`);
// Every page in English, Serbian and German (localize.js, OPP-24), linked with hreflang.
const { LANGUAGES, GUIDES, PAGES, localize, localizeChrome, finishPage, pageUrl } = require('./localize');
const read = (...parts) => fs.readFileSync(path.resolve(__dirname, ...parts), 'utf-8');
/** Page name of an output file, the same in every language: 'sr/velocity-calculator/index.html' → 'velocity-calculator'. */
const refOf = file => file.replace(/^(sr|de)\//, '').replace(/\/?index\.html$/, '').replace(/\//g, '-') || 'home';
// Links into the app carry ?ref=<page>, so the rooms a page brings are counted (OPP-181). Only the page name is sent.
const withRef = (html, ref) => html.replace(/href="(https:\/\/app\.openplanningpoker\.com)(\/[^"]*)?"/g, (match, origin, rest = '/') =>
  rest.includes('ref=') ? match : `href="${origin}${rest}${rest.includes('?') ? '&amp;' : '?'}ref=${ref}"`);
const write = (file, html) => {
  fs.mkdirSync(path.dirname(path.join(dist, file)), { recursive: true });
  if (file.endsWith('.html')) html = withRef(html, refOf(file));
  fs.writeFileSync(path.join(dist, file), html);
  console.log(`  ✓ ${file}`);
};

// Home: the English page, translated text by text.
const homeEn = read('index.html');
write('index.html', finishPage(fillRelease(homeEn), 'en', ''));
for (const lang of ['sr', 'de']) write(`${lang}/index.html`, localize(fillRelease(homeEn, lang), lang));

// Changelog: one template and one CHANGELOG.md per language.
write('changelog/index.html', finishPage(fillRelease(changelogFinal), 'en', 'changelog/'));
for (const lang of ['sr', 'de']) {
  const page = read('i18n', lang, 'changelog.html').replace('<!-- CHANGELOG_CONTENT -->', translated[lang].content);
  write(`${lang}/changelog/index.html`, localizeChrome(fillRelease(page, lang), lang, 'changelog/'));
}

// Guides: pages/<slug>.html → /<slug>/, translated as whole files in i18n/<lang>/<slug>.html.
for (const slug of GUIDES) {
  write(`${slug}/index.html`, finishPage(fillRelease(read('pages', `${slug}.html`)), 'en', `${slug}/`));
  for (const lang of ['sr', 'de']) {
    const file = path.resolve(__dirname, 'i18n', lang, `${slug}.html`);
    if (!fs.existsSync(file)) throw new Error(`Guide ${slug} has no ${lang} translation: add i18n/${lang}/${slug}.html`);
    write(`${lang}/${slug}/index.html`, localizeChrome(fillRelease(read('i18n', lang, `${slug}.html`), lang), lang, `${slug}/`));
  }
}
console.log(`  ✓ v${release.version}`);

// Sitemap: every localized page in every language, with its alternates. Pages that change with every
// release (home, changelog) use the newest release date; guides use the date in their article metadata.
const LOW_PRIORITY_PAGES = new Set(['privacy', 'terms', 'support']);
const guideDate = slug => (read('pages', `${slug}.html`).match(/"dateModified": "([^"]+)"/) || [])[1] || release.date;
const sitemapUrls = PAGES.flatMap(page => Object.keys(LANGUAGES).map(lang => {
  const guide = GUIDES.find(slug => `${slug}/` === page);
  const links = Object.entries(LANGUAGES)
    .map(([code, l]) => `    <xhtml:link rel="alternate" hreflang="${l.htmlLang}" href="${pageUrl(code, page)}"/>`)
    .concat(`    <xhtml:link rel="alternate" hreflang="x-default" href="${pageUrl('en', page)}"/>`);
  const isLow = guide && LOW_PRIORITY_PAGES.has(guide);
  const priority = page === '' ? (lang === 'en' ? '1.0' : '0.9') : isLow ? '0.3' : guide ? '0.8' : '0.6';
  const changefreq = isLow ? 'yearly' : (page === 'blog/' || !guide) ? 'weekly' : 'monthly';
  return ['  <url>', `    <loc>${pageUrl(lang, page)}</loc>`, ...links,
    `    <lastmod>${guide ? guideDate(guide) : release.date}</lastmod>`,
    `    <changefreq>${changefreq}</changefreq>`,
    `    <priority>${priority}</priority>`,
    ...(page === '' && lang === 'en' ? ['<!-- HOME_IMAGES -->'] : []),
    '  </url>'].join('\n');
}));
const sitemap = read('sitemap.xml')
  .replace('<!-- PAGES -->', sitemapUrls.join('\n'))
  .replace(/RELEASE_DATE/g, release.date);
const homeImages = sitemap.match(/<!-- HOME_IMAGES_START -->\r?\n([\s\S]*?)<!-- HOME_IMAGES_END -->\r?\n/);
write('sitemap.xml', sitemap.replace(homeImages[0], '').replace('<!-- HOME_IMAGES -->', homeImages[1].trimEnd()));

// Localized Atom 1.0 feeds (/blog/feed.xml, /sr/blog/feed.xml, /de/blog/feed.xml)
const xmlEscape = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const blogSlugs = GUIDES.filter(slug => slug.startsWith('blog/'));
const FEED_META = {
  en: { title: 'Open Planning Poker Blog', subtitle: 'Guides and release stories on agile estimation, planning poker, story points and sprint retrospectives.' },
  sr: { title: 'Open Planning Poker Blog (Srpski)', subtitle: 'Vodiči i novosti o agilnoj proceni, planning pokeru, story poenima i sprint retrospektivama.' },
  de: { title: 'Open Planning Poker Blog (Deutsch)', subtitle: 'Artikel und Neuigkeiten zu agiler Schätzung, Planning Poker, Story Points und Sprint-Retrospektiven.' },
};
for (const [lang, meta] of Object.entries(FEED_META)) {
  const entries = blogSlugs.map(slug => {
    const raw = lang === 'en' ? read('pages', `${slug}.html`) : read('i18n', lang, `${slug}.html`);
    const blocks = [...raw.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)]
      .map(m => { try { return JSON.parse(m[1]); } catch { return null; } })
      .filter(Boolean);
    const post = blocks.find(b => b['@type'] === 'BlogPosting') || {};
    const url = pageUrl(lang, `${slug}/`);
    const published = post.datePublished || release.date;
    const updated = post.dateModified || published;
    return {
      url,
      title: post.headline || slug,
      summary: post.description || '',
      published: `${published}T00:00:00Z`,
      updated: `${updated}T00:00:00Z`,
    };
  });
  const feedUpdated = entries.map(e => e.updated).sort().reverse()[0] || `${release.date}T00:00:00Z`;
  const feedFile = lang === 'en' ? 'blog/feed.xml' : `${lang}/blog/feed.xml`;
  const atom = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    `<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="${LANGUAGES[lang].htmlLang}">`,
    `  <title>${xmlEscape(meta.title)}</title>`,
    `  <subtitle>${xmlEscape(meta.subtitle)}</subtitle>`,
    `  <link href="${pageUrl(lang, 'blog/feed.xml')}" rel="self" type="application/atom+xml"/>`,
    `  <link href="${pageUrl(lang, 'blog/')}" rel="alternate" type="text/html"/>`,
    `  <id>${pageUrl(lang, 'blog/')}</id>`,
    `  <updated>${feedUpdated}</updated>`,
    '  <author>',
    '    <name>Bojan Piskulic</name>',
    '    <uri>https://openplanningpoker.com/</uri>',
    '  </author>',
    ...entries.map(e => [
      '  <entry>',
      `    <title>${xmlEscape(e.title)}</title>`,
      `    <link href="${e.url}" rel="alternate" type="text/html"/>`,
      `    <id>${e.url}</id>`,
      `    <published>${e.published}</published>`,
      `    <updated>${e.updated}</updated>`,
      `    <summary>${xmlEscape(e.summary)}</summary>`,
      '  </entry>',
    ].join('\n')),
    '</feed>',
    '',
  ].join('\n');
  write(feedFile, atom);
}

// IndexNow domain verification key file (written only when INDEX_NOW is provided at build time; never logged).
const indexNowKey = (process.env.INDEX_NOW || '').trim();
if (/^[A-Za-z0-9-]{8,128}$/.test(indexNowKey)) {
  fs.writeFileSync(path.join(dist, `${indexNowKey}.txt`), indexNowKey, 'utf-8');
  console.log('  ✓ IndexNow verification file written');
}

fs.writeFileSync(path.join(dist, '404.html'), fillRelease(fs.readFileSync(path.resolve(__dirname, '404.html'), 'utf-8')));

const files = [
  'robots.txt',
  'llms.txt',
  'site.webmanifest',
  'browserconfig.xml'
];

console.log('📁 Copying files...');
for (const file of files) {
  const src = path.resolve(__dirname, file);
  if (fs.existsSync(src)) {
    fs.copyFileSync(src, path.join(dist, file));
    console.log(`  ✓ ${file}`);
  } else {
    console.log(`  ⚠ ${file} not found, skipping`);
  }
}

// Agent discovery manifest (ARD): /.well-known/ai-catalog.json
const wellKnownSrc = path.resolve(__dirname, '.well-known');
if (fs.existsSync(wellKnownSrc)) {
  fs.cpSync(wellKnownSrc, path.join(dist, '.well-known'), { recursive: true });
  console.log('  ✓ .well-known/');
}

// Self-hosted fonts
fs.cpSync(path.resolve(__dirname, 'fonts'), path.join(dist, 'fonts'), { recursive: true });
console.log('  ✓ fonts/');

// Copy images directory
const imagesSrc = path.resolve(__dirname, 'images');
const imagesDest = path.join(dist, 'images');
if (fs.existsSync(imagesSrc)) {
  fs.cpSync(imagesSrc, imagesDest, { recursive: true });
  console.log('  ✓ images/');
}

console.log('✅ Build complete → dist/');

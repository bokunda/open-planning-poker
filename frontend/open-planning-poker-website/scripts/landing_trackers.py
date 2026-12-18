"""Detailed tracker integration landing pages (Jira, GitHub, Linear, Azure DevOps) in EN, SR, and DE.
Every technical detail matches JiraApiClient.cs, JiraService.cs, and TrackerClients.cs.
"""
import html
from landing_render import picture

DATE = "2026-12-18"


def code(text):
    return f'<pre class="overflow-x-auto rounded-lg bg-gray-100 p-3 text-sm dark:bg-gray-800"><code>{html.escape(text.strip())}</code></pre>'


JQL_EXAMPLES = """# Unestimated stories and bugs in a project, ordered by board rank
project = PAY AND issuetype in (Story, Bug) AND "Story Points" is EMPTY ORDER BY Rank ASC

# Team-managed Jira project using "Story point estimate"
project = WEB AND statusCategory != Done AND "Story point estimate" is EMPTY ORDER BY created DESC"""

JIRA_COMMENT = """Estimated with Open Planning Poker: 5
Votes: 5 ×4, 8
Summary: Includes webhook retry handling and signature timestamp check.
Note (3): Auth middleware helper already exists
Note (8): Needs idempotency test coverage for duplicate deliveries"""

WIQL_EXAMPLE = """SELECT [System.Id]
FROM WorkItems
WHERE [System.TeamProject] = @project
  AND [System.WorkItemType] IN ('User Story', 'Product Backlog Item', 'Bug')
  AND [System.State] IN ('New', 'Active', 'Approved')
  AND [Microsoft.VSTS.Scheduling.StoryPoints] = ''
ORDER BY [Microsoft.VSTS.Common.BacklogPriority] ASC"""


TRACKER_PAGES = {
    "planning-poker-for-jira": {
        "kind": "WebPage",
        "date": DATE,
        "en": {
            "title": "Planning poker for Jira Cloud",
            "metaTitle": "Free Planning Poker for Jira Cloud | Open Planning Poker",
            "nav": "Planning poker for Jira",
            "description": "Free planning poker for Jira Cloud: import from sprints, boards or JQL, vote in secret and save Story Points back in one click. No player accounts.",
            "lead": "Estimate your Jira Cloud backlog without paying per seat or forcing guests to log in. Only the host connects Jira; everyone else joins the room with one link, votes in secret and sees cards flip at the same moment.",
            "body": f"""
<h2>How the Jira Cloud workflow works</h2>
<ol>
  <li><strong>Connect Jira once (OAuth 2.0):</strong> Open <strong>Import → From Jira</strong> and authorize your Atlassian Cloud site. If your account belongs to multiple Jira sites, pick the one for this session.</li>
  <li><strong>Import from a sprint, board or JQL:</strong> Pull up to 100 issues at a time with their key, summary, plain-text description, existing points and direct browse link. Re-importing skips keys already in the room.</li>
  <li><strong>Vote and discuss outliers:</strong> Cards stay hidden on the server until the reveal. Lowest and highest voters can attach a short note explaining their number.</li>
  <li><strong>Save Story Points back to Jira:</strong> Click <strong>Save to KEY</strong> on a single ticket or save the whole session at once, optionally posting a structured breakdown comment on the Jira issue.</li>
</ol>
{picture('room', 'Planning poker room after the reveal, with Jira ticket keys, votes and the agreed estimate')}

<h2>Company-managed vs. team-managed Story Points fields</h2>
<p>Jira Cloud uses two different field names depending on how the project was created. Open Planning Poker checks both automatically via the Jira REST API v3 and verifies that the field is editable on the issue screen before writing:</p>
<ul>
  <li><strong>Company-managed projects:</strong> writes to <code>Story Points</code>.</li>
  <li><strong>Team-managed projects:</strong> writes to <code>Story point estimate</code>.</li>
</ul>
<p>If saving returns a missing-field notice, add <em>Story Points</em> (or <em>Story point estimate</em>) to the issue type's <strong>Edit screen</strong> in Jira project settings. Only numeric estimates (such as <code>0.5</code>, <code>1</code>, <code>2</code>, <code>3</code>, <code>5</code>, <code>8</code>, <code>13</code>) can be written to Jira's numeric point fields; if you estimate in T-shirt sizes, map them first with the <a class="link" href="/story-point-scales/">story point scales converter</a>.</p>

<h2>Importing with boards, sprints or custom JQL</h2>
<p>Scrum boards list active and future sprints in order of board rank. Kanban boards (which have no sprints) import open backlog items using <code>statusCategory != Done ORDER BY Rank ASC</code>. When you need finer control, switch to <strong>JQL</strong> and run any valid Jira query:</p>
{code(JQL_EXAMPLES)}

<h2>What the optional Jira comment looks like</h2>
<p>When you enable the comment option on save-back, Open Planning Poker posts an Atlassian Document Format comment summarizing the vote distribution, any <a class="link" href="/blog/ai-help-that-never-picks-a-card/">AI discussion summary</a> edited by the host, and outlier notes — without exposing individual player names:</p>
{code(JIRA_COMMENT)}

<h2>Capacity planning, sprint moves and cycle-time insights</h2>
<p>Inside a <a class="link" href="/sprint-planning-tool/">team room</a>, Jira integration goes beyond voting:</p>
<ul>
  <li><strong>Move planned issues into a Jira sprint:</strong> Set each member's available days, check your point budget from past velocity, select the tickets that fit and move up to 50 issues per batch into an active or future Jira sprint.</li>
  <li><strong>Compare story points against actual Jira cycle time:</strong> Estimation insights read the first status transition and <code>resolutiondate</code> from Jira's changelog so your team can see during <a class="link" href="/blog/sprint-retros-in-the-team-room/">sprint retrospectives</a> which 3-point tickets actually took two weeks.</li>
  <li><strong>Sort large backlogs first:</strong> Have 60 unestimated Jira tickets? Use <a class="link" href="/magic-estimation/">magic estimation</a> to sort them silently onto card columns, vote only on disputed items, and save all estimates back together.</li>
</ul>

<h2>Security, permissions and stored data</h2>
<p>Atlassian OAuth 2.0 (3LO) access and refresh tokens are encrypted on the server using ASP.NET Core Data Protection and never reach the browser. Refresh tokens rotate automatically; clicking <strong>Disconnect</strong> deletes the stored connection immediately. Read the <a class="link" href="/privacy/">privacy policy</a> and <a class="link" href="/integrations/">all integrations</a> for full details.</p>
""",
            "faq": [
                ("Is the Jira Cloud integration completely free?", "Yes. Every Jira feature in Open Planning Poker — sprint and JQL import, saving Story Points back, comment summaries and moving issues into a Jira sprint — is free with no user or session limits."),
                ("Do players need a Jira account to vote?", "No. Only the host who imports and saves estimates connects Jira. Developers, QA, designers or external stakeholders join the voting room via a regular link with no sign-up."),
                ("Why did Jira say the Story Points field is missing on an issue?", "Jira only allows writing to fields present on that issue type's Edit Screen. Add 'Story Points' (company-managed) or 'Story point estimate' (team-managed) to the screen in Jira Project Settings → Screens."),
                ("Does it work with Jira Data Center / Server or only Jira Cloud?", "The built-in OAuth 2.0 integration targets Jira Cloud (api.atlassian.com). For self-hosted Jira Data Center, you can import via CSV/JSON or connect through our free Public API and webhooks."),
            ],
        },
        "sr": {
            "title": "Planning poker za Jira Cloud",
            "metaTitle": "Besplatan Planning Poker za Jiru | Open Planning Poker",
            "nav": "Planning poker za Jiru",
            "description": "Besplatan planning poker za Jira Cloud: uvezi sprint, tablu ili JQL, glasaj tajno i sačuvaj Story Points nazad jednim klikom. Bez naloga za igrače.",
            "lead": "Procenite Jira Cloud backlog bez plaćanja po korisniku i bez pravljenja naloga za učesnike. Samo host povezuje Jiru; ostali ulaze preko jednog linka, glasaju tajno i otkrivaju karte u istom trenutku.",
            "body": f"""
<h2>Kako izgleda rad sa Jira Cloud-om</h2>
<ol>
  <li><strong>Poveži Jiru jednom (OAuth 2.0):</strong> Otvori <strong>Import → From Jira</strong> i odobri pristup svom Atlassian Cloud sajtu. Ako imaš pristup na više Jira sajtova, izaberi onaj za trenutnu sesiju.</li>
  <li><strong>Uvezi iz sprinta, table ili JQL upita:</strong> Učitaj do 100 issue-a odjednom sa ključem, naslovom, opisom, postojećim poenima i direktnim linkom. Ponovni uvoz automatski preskače tikete koji su već u sobi.</li>
  <li><strong>Glasajte tajno i prodiskutujte odstupanja:</strong> Karte su skrivene na serveru sve do otkrivanja. Najniži i najviši glas mogu da dodaju kratku belešku uz svoj broj.</li>
  <li><strong>Sačuvaj Story Points nazad u Jiru:</strong> Klikni <strong>Save to KEY</strong> za pojedinačni tiket ili sačuvaj celu sesiju odjednom, uz opcioni komentar sa raspodelom glasova na samom Jira tiketu.</li>
</ol>
{picture('room', 'Soba za planning poker posle otkrivanja sa Jira ključevima, glasovima i konačnom procenom')}

<h2>Company-managed i Team-managed Story Points polja</h2>
<p>Jira Cloud koristi dva različita naziva polja u zavisnosti od tipa projekta. Open Planning Poker automatski prepoznaje oba preko Jira REST API v3 i proverava da li je polje dozvoljeno za izmenu na ekranu tiketa:</p>
<ul>
  <li><strong>Company-managed projekti:</strong> upisuje u polje <code>Story Points</code>.</li>
  <li><strong>Team-managed projekti:</strong> upisuje u polje <code>Story point estimate</code>.</li>
</ul>
<p>Ako Jira javi da polje nedostaje, dodaj <em>Story Points</em> ili <em>Story point estimate</em> na <strong>Edit screen</strong> odgovarajućeg tipa tiketa u podešavanjima Jira projekta. U numerička polja Jire upisuju se brojevi (npr. <code>0.5</code>, <code>1</code>, <code>2</code>, <code>3</code>, <code>5</code>, <code>8</code>, <code>13</code>); za veličine majica prvo dogovori mapiranje kroz <a class="link" href="/sr/story-point-scales/">konvertor skala story poena</a>.</p>

<h2>Uvoz sa table, sprinta ili prilagođenog JQL-a</h2>
<p>Scrum table prikazuju aktivne i buduće sprintove poređane po rangu. Kanban table (koje nemaju sprintove) uvoze otvorene stavke upitom <code>statusCategory != Done ORDER BY Rank ASC</code>. Za potpunu kontrolu izaberi <strong>JQL</strong> i unesi bilo koji validan upit:</p>
{code(JQL_EXAMPLES)}

<h2>Kako izgleda opcioni Jira komentar</h2>
<p>Kada uključiš komentar pri čuvanju, Open Planning Poker ostavlja uredan komentar sa raspodelom glasova, opcionim <a class="link" href="/sr/blog/ai-help-that-never-picks-a-card/">AI rezimeom diskusije</a> i beleškama krajnjih glasova — bez otkrivanja imena pojedinačnih igrača:</p>
{code(JIRA_COMMENT)}

<h2>Planiranje kapaciteta, prebacivanje u sprint i uvid u trajanje</h2>
<p>U <a class="link" href="/sr/sprint-planning-tool/">timskoj sobi</a> integracija sa Jirom pokriva ceo ciklus:</p>
<ul>
  <li><strong>Prebacivanje tiketa u Jira sprint:</strong> Unesi dostupne dane članova, proveri budžet poena iz istorijske brzine i jednim klikom prebaci izabrane tikete u aktivan ili budući Jira sprint.</li>
  <li><strong>Poređenje poena i stvarnog trajanja u Jiri:</strong> Uvidi čitaju prvi prelazak statusa i <code>resolutiondate</code> iz Jira istorije, pa na <a class="link" href="/sr/blog/sprint-retros-in-the-team-room/">retrospektivi sprinta</a> vidiš koji su tiketi od 3 poena zapravo trajali dve nedelje.</li>
  <li><strong>Brzo sortiranje velikog backloga:</strong> Za 60 neprocenjenih tiketa pokreni <a class="link" href="/sr/magic-estimation/">magičnu procenu</a>, sortirajte ih u tišini, glasajte samo o spornim i sačuvajte sve procene odjednom.</li>
</ul>

<h2>Bezbednost i čuvanje podataka</h2>
<p>Atlassian OAuth 2.0 tokeni se čuvaju šifrovani na serveru (ASP.NET Core Data Protection) i nikad ne stižu u browser. Prekid veze odmah briše tokene. Detalji su u <a class="link" href="/sr/privacy/">politici privatnosti</a> i na stranici <a class="link" href="/sr/integrations/">integracije</a>.</p>
""",
            "faq": [
                ("Da li je Jira Cloud integracija potpuno besplatna?", "Da. Uvoz iz sprinta i JQL-a, čuvanje Story Points polja, komentari i prebacivanje tiketa u Jira sprint su besplatni bez ograničenja broja igrača ili sesija."),
                ("Da li igračima treba Jira nalog za glasanje?", "Ne. Samo host povezuje Jiru. Ostali članovi tima ulaze u sobu preko običnog linka bez registracije."),
                ("Zašto Jira javlja da Story Points polje nedostaje na tiketu?", "Jira dozvoljava upis samo u polja koja se nalaze na Edit Screen-u tog tipa tiketa. Dodaj 'Story Points' ili 'Story point estimate' na ekran u podešavanjima Jira projekta."),
                ("Da li radi sa Jira Data Center / Server verzijom?", "Ugrađena OAuth 2.0 veza je namenjena za Jira Cloud. Za self-hosted Jira Data Center možeš koristiti CSV/JSON uvoz ili naš besplatni javni API i webhookove."),
            ],
        },
        "de": {
            "title": "Planning Poker für Jira Cloud",
            "metaTitle": "Kostenloses Planning Poker für Jira | Open Planning Poker",
            "nav": "Planning Poker für Jira",
            "description": "Kostenloses Planning Poker für Jira Cloud: Sprints, Boards oder JQL importieren, geheim abstimmen und Story Points mit einem Klick zurückspeichern.",
            "lead": "Schätzt euer Jira-Cloud-Backlog ohne Lizenzkosten pro Person und ohne Anmeldezwang. Nur der Host verbindet Jira; alle anderen treten per Link bei, stimmen geheim ab und sehen das Aufdecken gleichzeitig.",
            "body": f"""
<h2>So läuft der Jira-Cloud-Workflow</h2>
<ol>
  <li><strong>Jira einmal verbinden (OAuth 2.0):</strong> Öffne <strong>Import → From Jira</strong> und autorisiere deine Atlassian-Cloud-Site. Bei mehreren Sites wählst du die passende aus.</li>
  <li><strong>Aus Sprint, Board oder JQL importieren:</strong> Lade bis zu 100 Issues gleichzeitig inklusive Key, Zusammenfassung, Beschreibung, vorhandenen Punkten und Direktlink. Bereits importierte Keys werden übersprungen.</li>
  <li><strong>Geheim abstimmen und Ausreißer klären:</strong> Stimmen bleiben bis zum Aufdecken auf dem Server verborgen. Niedrigste und höchste Stimme können eine kurze Begründung anfügen.</li>
  <li><strong>Story Points nach Jira zurückschreiben:</strong> Speichere einzelne Tickets über <strong>Save to KEY</strong> oder die gesamte Sitzung auf einmal — optional mit strukturiertem Kommentar im Jira-Issue.</li>
</ol>
{picture('room', 'Planning-Poker-Raum nach dem Aufdecken mit Jira-Keys, Stimmen und vereinbarter Schätzung')}

<h2>Company-managed vs. Team-managed Story-Points-Felder</h2>
<p>Jira Cloud verwendet je nach Projekttyp zwei unterschiedliche Feldnamen. Open Planning Poker erkennt beide automatisch über die Jira REST API v3 und prüft vorab per <code>editmeta</code>, ob das Feld bearbeitbar ist:</p>
<ul>
  <li><strong>Company-managed Projekte:</strong> schreibt in <code>Story Points</code>.</li>
  <li><strong>Team-managed Projekte:</strong> schreibt in <code>Story point estimate</code>.</li>
</ul>
<p>Meldet Jira ein fehlendes Feld, füge <em>Story Points</em> bzw. <em>Story point estimate</em> in den Jira-Projekteinstellungen der <strong>Bearbeitungsmaske (Edit Screen)</strong> hinzu. Für T-Shirt-Größen hilft vorab der <a class="link" href="/de/story-point-scales/">Story-Point-Skalen-Umrechner</a>.</p>

<h2>Import per Board, Sprint oder eigener JQL-Abfrage</h2>
<p>Scrum-Boards listen aktive und zukünftige Sprints nach Board-Rang auf. Kanban-Boards importieren offene Einträge per <code>statusCategory != Done ORDER BY Rank ASC</code>. Für gezielte Filter wechselst du auf <strong>JQL</strong>:</p>
{code(JQL_EXAMPLES)}

<h2>Aufbau des optionalen Jira-Kommentars</h2>
<p>Ist die Kommentaroption aktiviert, speichert Open Planning Poker die Stimmverteilung, eine optionale <a class="link" href="/de/blog/ai-help-that-never-picks-a-card/">KI-Zusammenfassung</a> und Ausreißer-Notizen direkt am Jira-Issue — ohne Spielernamen preiszugeben:</p>
{code(JIRA_COMMENT)}

<h2>Kapazitätsplanung, Sprint-Übergabe und Durchlaufzeiten</h2>
<p>In einem <a class="link" href="/de/sprint-planning-tool/">Team-Raum</a> deckt die Jira-Anbindung den gesamten Sprint-Zyklus ab:</p>
<ul>
  <li><strong>Geplante Issues in einen Jira-Sprint verschieben:</strong> Verfügbare Personentage eintragen, Punkte-Budget prüfen und ausgewählte Tickets in einem Schritt einem aktiven oder künftigen Jira-Sprint zuweisen.</li>
  <li><strong>Story Points mit echter Jira-Durchlaufzeit abgleichen:</strong> Die Schätz-Statistik liest den ersten Statuswechsel und <code>resolutiondate</code> aus dem Jira-Changelog — ideal für <a class="link" href="/de/blog/sprint-retros-in-the-team-room/">Sprint-Retrospektiven</a>.</li>
  <li><strong>Große Backlogs vorab sortieren:</strong> Mit <a class="link" href="/de/magic-estimation/">Magic Estimation</a> Dutzende Jira-Issues still sortieren, nur strittige abstimmen und alles gemeinsam zurückspeichern.</li>
</ul>

<h2>Sicherheit und gespeicherte Daten</h2>
<p>OAuth-2.0-Tokens werden auf dem Server mit ASP.NET Core Data Protection verschlüsselt und gelangen nie in den Browser. Beim Trennen werden sie sofort gelöscht. Mehr in der <a class="link" href="/de/privacy/">Datenschutzerklärung</a> und unter <a class="link" href="/de/integrations/">Integrationen</a>.</p>
""",
            "faq": [
                ("Ist die Jira-Cloud-Integration komplett kostenlos?", "Ja. Sprint- und JQL-Import, Zurückschreiben der Story Points, Kommentare und das Verschieben in Jira-Sprints sind dauerhaft kostenlos ohne Teilnehmerlimit."),
                ("Brauchen Mitspieler ein Jira-Konto?", "Nein. Nur der Host verbindet Jira. Alle anderen treten über einen Link ohne Registrierung bei."),
                ("Warum meldet Jira, dass das Story-Points-Feld fehlt?", "Jira erlaubt Schreibzugriffe nur auf Felder der Edit-Maske des Issue-Typs. Füge 'Story Points' oder 'Story point estimate' in den Projekteinstellungen unter Screens hinzu."),
                ("Funktioniert das auch mit Jira Data Center / Server?", "Die integrierte OAuth-2.0-Anbindung nutzt Jira Cloud. Für selbst gehostetes Jira Data Center stehen CSV/JSON-Import sowie unsere kostenlose öffentliche API mit Webhooks bereit."),
            ],
        },
    },
    "planning-poker-for-github": {
        "kind": "WebPage",
        "date": DATE,
        "en": {
            "title": "Planning poker for GitHub Issues",
            "metaTitle": "Free Planning Poker for GitHub Issues | Open Planning Poker",
            "nav": "Planning poker for GitHub",
            "description": "Free planning poker for GitHub Issues: filter open issues by repository and labels, estimate in secret and save estimate: N labels back automatically.",
            "lead": "Estimate GitHub Issues directly with your engineering team. Import open issues from any repository, filter by labels, vote with hidden cards and write the agreed estimate back as a clean GitHub label.",
            "body": f"""
<h2>How GitHub Issues estimation works</h2>
<ol>
  <li><strong>Authorize GitHub once:</strong> Open <strong>Import → From GitHub</strong>. The host signs in via GitHub OAuth (<code>repo</code> scope so private repositories work when needed); voters never need to connect GitHub.</li>
  <li><strong>Pick a repository and optional labels:</strong> Repositories with Issues enabled appear sorted by recent activity. Filter open issues with comma-separated labels such as <code>sprint-14, backend</code>. Pull requests are automatically excluded.</li>
  <li><strong>Vote in secret and reveal together:</strong> Every issue becomes a ticket with its Markdown body, <code>repo#number</code> key and clickable GitHub link.</li>
  <li><strong>Save back as an <code>estimate: N</code> label:</strong> Clicking <strong>Save</strong> applies <code>estimate: 5</code> (or <code>estimate: M</code> for T-shirt decks) to the issue and removes any previous <code>estimate: …</code> label automatically.</li>
</ol>
{picture('room', 'Planning poker room estimating GitHub Issues with hidden votes and label sync')}

<h2>Why <code>estimate: N</code> labels work so well on GitHub</h2>
<p>GitHub Issues do not have a universal built-in story-point column across all repositories, whereas labels work everywhere — in issue lists, search filters (<code>label:"estimate: 5"</code>), GitHub Projects workflows and the REST/GraphQL APIs:</p>
<ul>
  <li><strong>Works with every deck scale:</strong> Numeric Fibonacci cards (<code>estimate: 3</code>, <code>estimate: 8</code>) and T-shirt sizes (<code>estimate: S</code>, <code>estimate: XL</code>) both save cleanly.</li>
  <li><strong>No duplicate estimate labels:</strong> Re-estimating an issue from <code>estimate: 8</code> to <code>estimate: 5</code> removes the old <code>estimate:</code> label first, keeping repository labels tidy.</li>
  <li><strong>Reads existing estimates on import:</strong> If an issue already carries an <code>estimate: 3</code> label, Open Planning Poker parses that value when previewing and importing.</li>
</ul>

<h2>Size a long GitHub backlog in minutes</h2>
<p>Before a milestone or open-source roadmap push, import up to 100 open issues and switch to <a class="link" href="/magic-estimation/">magic estimation</a>: contributors drag issues onto card columns in silence, discuss only the tickets that bounce between columns, and write all <code>estimate: N</code> labels back to GitHub in one batch.</p>

<h2>Security and data privacy</h2>
<p>The host's GitHub OAuth token is stored encrypted on the server and never sent to the browser. Disconnecting deletes the token immediately. Because Open Planning Poker is GPL-3.0 open source, you can also <a class="link" href="/self-hosted-planning-poker/">self-host the entire stack</a> with your own GitHub OAuth App. See the <a class="link" href="/privacy/">privacy policy</a>.</p>
""",
            "faq": [
                ("Is GitHub Issues integration free for private repositories?", "Yes. Both public and private GitHub repositories are supported for free with no limits on contributors, rooms or saved estimates."),
                ("Do all voters need GitHub write access?", "No. Only the host connects GitHub to import issues and write labels back. Everyone else joins the poker room via a link."),
                ("Does importing a repository also pull open Pull Requests?", "No. GitHub's REST API returns PRs in the issues endpoint, so Open Planning Poker filters out every item with a pull_request property automatically."),
                ("Can we save T-shirt size estimates like S, M, L to GitHub?", "Yes. Because estimates are stored as 'estimate: <card>' labels, both numeric Fibonacci values and T-shirt sizes save directly to GitHub Issues."),
            ],
        },
        "sr": {
            "title": "Planning poker za GitHub Issues",
            "metaTitle": "Besplatan Planning Poker za GitHub | Open Planning Poker",
            "nav": "Planning poker za GitHub",
            "description": "Besplatan planning poker za GitHub Issues: filtriraj otvorene issue-e po repozitorijumu i labelama, glasaj tajno i sačuvaj estimate: N labele nazad.",
            "lead": "Procenite GitHub Issues direktno sa razvojnim timom. Uvezi otvorene issue-e iz bilo kog repozitorijuma, filtriraj po labelama, glasajte skrivenim kartama i upišite dogovorenu procenu kao urednu GitHub labelu.",
            "body": f"""
<h2>Kako radi procena GitHub Issue-a</h2>
<ol>
  <li><strong>Poveži GitHub jednom:</strong> Otvori <strong>Import → From GitHub</strong>. Host se prijavljuje preko GitHub OAuth-a (opseg <code>repo</code> kako bi radili i privatni repozitorijumi); glasačima ne treba GitHub nalog.</li>
  <li><strong>Izaberi repozitorijum i labele:</strong> Prikazuju se repozitorijumi sa uključenim Issues modulom. Filtriraj otvorene stavke zarezom odvojenim labelama poput <code>sprint-14, backend</code>. Pull requestovi se automatski preskaču.</li>
  <li><strong>Glasajte tajno i otkrijte zajedno:</strong> Svaki issue postaje tiket sa Markdown opisom, ključem <code>repo#broj</code> i direktnim linkom ka GitHubu.</li>
  <li><strong>Sačuvaj nazad kao <code>estimate: N</code> labelu:</strong> Klikom na <strong>Save</strong> upisuje se <code>estimate: 5</code> (ili <code>estimate: M</code> za veličine majica) i automatski uklanja stara <code>estimate: …</code> labela.</li>
</ol>
{picture('room', 'Soba za planning poker tokom procene GitHub Issue-a')}

<h2>Zašto <code>estimate: N</code> labele rade odlično na GitHubu</h2>
<ul>
  <li><strong>Podržava sve vrste špilova:</strong> Rade i brojevi (<code>estimate: 3</code>, <code>estimate: 8</code>) i veličine majica (<code>estimate: S</code>, <code>estimate: XL</code>).</li>
  <li><strong>Bez duplih labela za procenu:</strong> Ako promeniš procenu sa 8 na 5, stara <code>estimate: 8</code> labela se automatski briše pre dodavanja nove.</li>
  <li><strong>Čita postojeće procene pri uvozu:</strong> Ako issue već ima numeričku <code>estimate: 3</code> labelu, Open Planning Poker je prepoznaje tokom pregleda i uvoza.</li>
</ul>

<h2>Brzo sortiranje velikog GitHub backloga</h2>
<p>Za planiranje većeg milestone-a uvezi do 100 otvorenih issue-a i pokreni <a class="link" href="/sr/magic-estimation/">magičnu procenu</a>: tim u tišini raspoređuje kartice po kolonama, razgovara samo o spornim stavkama i upisuje sve <code>estimate: N</code> labele u GitHub odjednom.</p>

<h2>Bezbednost i privatnost</h2>
<p>GitHub OAuth token hosta se čuva šifrovan na serveru i nikad ne odlazi u browser. Prekid veze ga odmah briše, a ceo sistem možeš i <a class="link" href="/sr/self-hosted-planning-poker/">hostovati na svom serveru</a>. Pogledaj <a class="link" href="/sr/privacy/">politiku privatnosti</a>.</p>
""",
            "faq": [
                ("Da li radi besplatno i za privatne GitHub repozitorijume?", "Da. Podržani su i javni i privatni repozitorijumi, potpuno besplatno i bez ograničenja broja članova ili sesija."),
                ("Da li svi učesnici moraju da imaju pristup GitHub repozitorijumu?", "Ne. Samo host povezuje GitHub za uvoz i čuvanje labela, dok ostali glasaju preko linka sobe."),
                ("Da li uvoz povlači i otvorene Pull Requestove?", "Ne. Iako GitHub API vraća PR-ove na istoj putanji, Open Planning Poker automatski filtrira svaki zapis koji je pull request."),
                ("Možemo li da čuvamo veličine majica (S, M, L) u GitHub?", "Da. Pošto se procena čuva kao labela 'estimate: <karta>', i Fibonači brojevi i veličine majica rade bez ograničenja."),
            ],
        },
        "de": {
            "title": "Planning Poker für GitHub Issues",
            "metaTitle": "Kostenloses Planning Poker für GitHub | Open Planning Poker",
            "nav": "Planning Poker für GitHub",
            "description": "Kostenloses Planning Poker für GitHub Issues: offene Issues nach Repository und Labels filtern, geheim schätzen und als estimate: N-Label speichern.",
            "lead": "Schätzt GitHub Issues direkt im Entwicklerteam. Importiere offene Issues aus jedem Repository, filtere nach Labels, stimmt verdeckt ab und speichert das Ergebnis als sauberes GitHub-Label zurück.",
            "body": f"""
<h2>So funktioniert das Schätzen mit GitHub Issues</h2>
<ol>
  <li><strong>GitHub einmal verbinden:</strong> Öffne <strong>Import → From GitHub</strong>. Der Host meldet sich per GitHub OAuth an (Scope <code>repo</code> auch für private Repositories); Mitspieler brauchen kein GitHub-Konto.</li>
  <li><strong>Repository und optionale Labels wählen:</strong> Repositories mit aktivierten Issues erscheinen nach Aktualität sortiert. Filtere offene Issues per Kommaliste wie <code>sprint-14, backend</code>. Pull Requests werden automatisch ausgefiltert.</li>
  <li><strong>Geheim abstimmen und gemeinsam aufdecken:</strong> Jedes Issue erscheint mit Markdown-Text, <code>repo#Nummer</code> und direktem GitHub-Link.</li>
  <li><strong>Als Label <code>estimate: N</code> zurückspeichern:</strong> Ein Klick auf <strong>Save</strong> setzt z. B. <code>estimate: 5</code> (oder <code>estimate: M</code>) und entfernt ältere <code>estimate: …</code>-Labels automatisch.</li>
</ol>
{picture('room', 'Planning-Poker-Raum bei der Schätzung von GitHub Issues')}

<h2>Warum <code>estimate: N</code>-Labels auf GitHub ideal sind</h2>
<ul>
  <li><strong>Funktioniert mit jedem Kartendeck:</strong> Sowohl Fibonacci-Zahlen (<code>estimate: 3</code>) als auch T-Shirt-Größen (<code>estimate: L</code>) lassen sich direkt als Label speichern.</li>
  <li><strong>Keine doppelten Schätz-Labels:</strong> Bei einer geänderten Schätzung wird das alte <code>estimate:</code>-Label zuerst gelöscht.</li>
  <li><strong>Vorhandene Labels werden erkannt:</strong> Trägt ein Issue bereits <code>estimate: 3</code>, liest Open Planning Poker den Wert beim Import ein.</li>
</ul>

<h2>Große GitHub-Backlogs schnell vorsortieren</h2>
<p>Importiere bis zu 100 offene Issues vor einem Milestone und nutze <a class="link" href="/de/magic-estimation/">Magic Estimation</a>: Alle ziehen Tickets still auf Kartenspalten, diskutieren nur strittige Punkte und speichern sämtliche <code>estimate: N</code>-Labels gesammelt nach GitHub zurück.</p>

<h2>Sicherheit und Datenschutz</h2>
<p>Das OAuth-Token wird verschlüsselt auf dem Server abgelegt und erreicht nie den Browser. Beim Trennen wird es sofort gelöscht. Zudem kannst du Open Planning Poker per Docker <a class="link" href="/de/self-hosted-planning-poker/">selbst hosten</a>. Details in der <a class="link" href="/de/privacy/">Datenschutzerklärung</a>.</p>
""",
            "faq": [
                ("Ist die GitHub-Integration auch für private Repositories kostenlos?", "Ja. Öffentliche wie private Repositories werden komplett kostenlos ohne Limits bei Nutzern oder Sitzungen unterstützt."),
                ("Brauchen alle Abstimmenden Schreibrechte auf GitHub?", "Nein. Nur der Host verbindet GitHub; das restliche Team stimmt einfach über den Raum-Link ab."),
                ("Werden beim Import auch offene Pull Requests geladen?", "Nein. Open Planning Poker filtert Einträge mit pull_request-Eigenschaft automatisch heraus, sodass nur echte Issues importiert werden."),
                ("Können wir auch T-Shirt-Größen wie S, M, L nach GitHub speichern?", "Ja. Da Schätzungen als 'estimate: <Karte>'-Label angelegt werden, funktionieren Zahlen und T-Shirt-Größen gleichermaßen."),
            ],
        },
    },
    "planning-poker-for-linear": {
        "kind": "WebPage",
        "date": DATE,
        "en": {
            "title": "Planning poker for Linear",
            "metaTitle": "Free Planning Poker for Linear | Open Planning Poker",
            "nav": "Planning poker for Linear",
            "description": "Free planning poker for Linear: import your team's active cycle or open backlog, vote with hidden cards and save estimates to Linear in one click.",
            "lead": "Run fast, bias-free estimation sessions on top of Linear. Import issues from your team's active cycle or open backlog, reveal everyone's cards simultaneously and write the final points straight to Linear's native estimate field.",
            "body": f"""
<h2>How the Linear integration works</h2>
<ol>
  <li><strong>Connect Linear once:</strong> Open <strong>Import → From Linear</strong> and authorize via Linear OAuth (<code>read,write</code> scopes). Only the host connects; teammates join the poker room via a link with zero sign-up.</li>
  <li><strong>Select your Linear team &amp; scope:</strong> Leave the filter empty to load your team's <strong>active cycle</strong> automatically, or type <code>open</code> to pull open issues across the team (excluding <code>completed</code> and <code>canceled</code> states).</li>
  <li><strong>Estimate without anchoring:</strong> Each imported Linear issue keeps its identifier (such as <code>ENG-142</code>), description, current estimate and direct Linear URL.</li>
  <li><strong>Write back to Linear's native <code>estimate</code> field:</strong> After revealing cards, save individual estimates or update the whole batch via Linear's GraphQL <code>issueUpdate</code> mutation.</li>
</ol>
{picture('room', 'Planning poker session with Linear cycle issues and agreed point estimates')}

<h2>Choosing a deck that matches Linear's point scale</h2>
<p>Linear stores issue estimates as <strong>non-negative whole numbers</strong> (integers). Open Planning Poker validates this before saving so you never hit silent API errors:</p>
<ul>
  <li><strong>Best deck choices for Linear:</strong> Fibonacci (skipping <code>½</code>, using <code>0, 1, 2, 3, 5, 8, 13, 21</code>), Modified Fibonacci, or Powers of 2 (<code>1, 2, 4, 8, 16</code>) — matching Linear's own Exponential, Fibonacci and Linear scale presets.</li>
  <li><strong>Using T-shirt sizes in Linear?</strong> Linear maps T-shirt sizes to underlying integers in its database. Run T-shirt estimation or use our <a class="link" href="/story-point-scales/">story point scales converter</a> to agree on integer equivalents.</li>
</ul>

<h2>Active cycle refinement and async pre-voting</h2>
<p>Linear teams usually keep meetings short. Combine Linear import with <a class="link" href="/async-planning-poker/">async planning poker</a>: import the upcoming cycle's issues in the morning, post the room link in Slack, let engineers vote before standup, and spend 15 minutes live discussing only the tickets where cards diverged. For larger quarterly backlogs, use <a class="link" href="/magic-estimation/">magic estimation</a> first.</p>

<h2>Security and token storage</h2>
<p>Linear OAuth tokens are encrypted at rest on the server and refreshed automatically. Disconnecting removes them immediately. Read the <a class="link" href="/privacy/">privacy policy</a> and explore <a class="link" href="/integrations/">other integrations</a>.</p>
""",
            "faq": [
                ("Is the Linear integration free?", "Yes. Importing cycles or open issues and saving estimates back to Linear is completely free with no team-size or monthly session limits."),
                ("Do all voters need a Linear seat?", "No. Product managers, guests or external collaborators can join the estimation room with a link; only the host needs a connected Linear account."),
                ("How do I import backlog issues when our Linear team does not use Cycles?", "Type 'open' into the query filter in the Linear import dialog (or if no active cycle exists, Open Planning Poker automatically falls back to open, non-canceled issues)."),
                ("Why can't I save 0.5 or T-shirt letters directly to Linear?", "Linear's GraphQL API accepts whole integers (Int!) for issue estimates. Use whole numbers like 1, 2, 3, 5, 8 or map T-shirt sizes to whole numbers before saving."),
            ],
        },
        "sr": {
            "title": "Planning poker za Linear",
            "metaTitle": "Besplatan Planning Poker za Linear | Open Planning Poker",
            "nav": "Planning poker za Linear",
            "description": "Besplatan planning poker za Linear: uvezi aktivan ciklus ili otvorene issue-e tima, glasaj tajno i sačuvaj poene direktno u Linear.",
            "lead": "Vodite brze sesije procene bez sidrenja direktno nad Linear-om. Uvezi tikete iz aktivnog ciklusa ili otvorenog backloga, otkrijte karte istovremeno i upišite konačne poene direktno u Linear polje za procenu.",
            "body": f"""
<h2>Kako radi integracija sa Linear-om</h2>
<ol>
  <li><strong>Poveži Linear jednom:</strong> Otvori <strong>Import → From Linear</strong> i potvrdi pristup preko Linear OAuth-a (opseg <code>read,write</code>). Samo host povezuje nalog; ostali ulaze preko linka bez registracije.</li>
  <li><strong>Izaberi Linear tim i opseg:</strong> Ostavi polje filtera prazno da automatski učitaš <strong>aktivan ciklus (active cycle)</strong>, ili ukucaj <code>open</code> za sve otvorene issue-e tima (bez <code>completed</code> i <code>canceled</code> statusa).</li>
  <li><strong>Glasajte bez sidrenja:</strong> Svaki uvezeni tiket zadržava svoj identifikator (npr. <code>ENG-142</code>), opis, postojeću procenu i direktan link ka Linearu.</li>
  <li><strong>Upis u izvorno Linear <code>estimate</code> polje:</strong> Posle otkrivanja karata sačuvaj pojedinačnu procenu ili celu sesiju odjednom preko Linear GraphQL API-ja.</li>
</ol>
{picture('room', 'Sesija planning pokera sa uvezenim Linear tiketima')}

<h2>Izbor špila karata za Linear</h2>
<p>Linear čuva procene isključivo kao <strong>cele nenegativne brojeve</strong>. Open Planning Poker to proverava pre čuvanja kako ne bi došlo do greške:</p>
<ul>
  <li><strong>Preporučeni špilovi za Linear:</strong> Fibonači (bez <code>½</code>: <code>0, 1, 2, 3, 5, 8, 13, 21</code>), Modifikovani Fibonači ili Stepeni dvojke (<code>1, 2, 4, 8, 16</code>) — potpuno usklađeno sa Linear skalama.</li>
  <li><strong>Koristiš veličine majica?</strong> U Linear bazi veličine majica se takođe čuvaju kao celi brojevi; dogovori preslikavanje pomoću našeg <a class="link" href="/sr/story-point-scales/">konvertora skala story poena</a>.</li>
</ul>

<h2>Asinhrona procena pre sastanka</h2>
<p>Timovi koji koriste Linear vole kratke sastanke. Ukombinuj uvoz iz Lineara sa <a class="link" href="/sr/async-planning-poker/">asinhronim planning pokerom</a>: uvezi sledeći ciklus ujutru, podeli link u Slacku da svi glasaju kad stignu, a na pozivu od 15 minuta prođite samo tikete gde su se karte razišle. Za veće kvartalne backlogove iskoristi <a class="link" href="/sr/magic-estimation/">magičnu procenu</a>.</p>

<h2>Bezbednost i čuvanje tokena</h2>
<p>Linear OAuth tokeni se čuvaju šifrovani na serveru i osvežavaju automatski. Prekid veze ih odmah briše. Pročitaj <a class="link" href="/sr/privacy/">politiku privatnosti</a> i pregledaj <a class="link" href="/sr/integrations/">ostale integracije</a>.</p>
""",
            "faq": [
                ("Da li je Linear integracija besplatna?", "Da. Uvoz ciklusa ili otvorenih tiketa i čuvanje procena nazad u Linear su potpuno besplatni bez limita na veličinu tima ili broj sesija."),
                ("Da li svi glasači moraju da imaju Linear nalog?", "Ne. Samo host povezuje Linear, dok ostali učesnici ulaze u sobu za glasanje preko linka."),
                ("Kako da uvezem tikete ako naš tim u Linearu ne koristi Cycles?", "Ukucaj 'open' u polje filtera pri uvozu (a ako aktivan ciklus ne postoji, Open Planning Poker i sam automatski prelazi na otvorene tikete)."),
                ("Zašto ne mogu da sačuvam 0.5 ili slova S/M/L direktno u Linear?", "Linear GraphQL API prima isključivo cele brojeve (Int!) u polje estimate. Koristi cele brojeve 1, 2, 3, 5, 8 za direktan upis."),
            ],
        },
        "de": {
            "title": "Planning Poker für Linear",
            "metaTitle": "Kostenloses Planning Poker für Linear | Open Planning Poker",
            "nav": "Planning Poker für Linear",
            "description": "Kostenloses Planning Poker für Linear: aktiven Zyklus oder offene Issues importieren, verdeckt abstimmen und Punkte direkt nach Linear speichern.",
            "lead": "Schätzt eure Linear-Issues schnell und ohne Ankereffekt. Importiere den aktiven Zyklus oder offene Backlog-Tickets, deckt alle Karten gleichzeitig auf und schreibt die Punkte direkt in Linears natives Estimate-Feld.",
            "body": f"""
<h2>So funktioniert die Linear-Integration</h2>
<ol>
  <li><strong>Linear einmal verbinden:</strong> Öffne <strong>Import → From Linear</strong> und autorisiere per Linear OAuth (Scope <code>read,write</code>). Nur der Host verbindet sich; das Team tritt ohne Konto über den Raum-Link bei.</li>
  <li><strong>Linear-Team &amp; Filter wählen:</strong> Lass das Filterfeld leer, um automatisch den <strong>aktiven Zyklus (Active Cycle)</strong> zu laden, oder gib <code>open</code> ein, um alle offenen Issues (ohne <code>completed</code> und <code>canceled</code>) zu holen.</li>
  <li><strong>Verdeckt schätzen:</strong> Jedes Issue behält sein Kürzel (z. B. <code>ENG-142</code>), seine Beschreibung, vorhandene Punkte und den Direktlink nach Linear.</li>
  <li><strong>Direkt ins Linear-Feld <code>estimate</code> speichern:</strong> Nach dem Aufdecken speicherst du einzelne Karten oder die gesamte Sitzung per GraphQL-Mutation <code>issueUpdate</code> zurück.</li>
</ol>
{picture('room', 'Planning-Poker-Sitzung mit importierten Linear-Issues')}

<h2>Das passende Kartendeck für Linear wählen</h2>
<p>Linear speichert Schätzungen als <strong>ganze Zahlen</strong> (Integer ≥ 0). Open Planning Poker prüft das vorab:</p>
<ul>
  <li><strong>Ideale Decks für Linear:</strong> Fibonacci (ohne <code>½</code>: <code>0, 1, 2, 3, 5, 8, 13, 21</code>), Modifiziertes Fibonacci oder Zweierpotenzen (<code>1, 2, 4, 8, 16</code>) — passend zu Linears eigenen Skalen.</li>
  <li><strong>T-Shirt-Größen umrechnen:</strong> Nutze bei Bedarf unseren <a class="link" href="/de/story-point-scales/">Story-Point-Skalen-Umrechner</a> für ganze Punktwerte.</li>
</ul>

<h2>Asynchron vorab abstimmen</h2>
<p>Kombiniere den Linear-Import mit <a class="link" href="/de/async-planning-poker/">asynchronem Planning Poker</a>: Zyklus morgens importieren, Link in Slack teilen, vorab abstimmen lassen und im 15-Minuten-Call nur abweichende Tickets klären. Bei großen Backlogs hilft vorab <a class="link" href="/de/magic-estimation/">Magic Estimation</a>.</p>

<h2>Sicherheit und Datenschutz</h2>
<p>OAuth-Tokens werden verschlüsselt auf dem Server gespeichert und beim Trennen sofort gelöscht. Mehr in der <a class="link" href="/de/privacy/">Datenschutzerklärung</a> und unter <a class="link" href="/de/integrations/">Integrationen</a>.</p>
""",
            "faq": [
                ("Ist die Linear-Integration kostenlos?", "Ja. Der Import von Zyklen oder offenen Issues sowie das Zurückspeichern nach Linear sind komplett kostenlos ohne Sitzungs- oder Teamlimits."),
                ("Brauchen alle Mitspieler einen Linear-Zugang?", "Nein. Nur der Host verbindet Linear; alle anderen stimmen über den geteilten Raum-Link ab."),
                ("Wie importiere ich Issues, wenn unser Team keine Zyklen in Linear nutzt?", "Gib im Filterfeld einfach 'open' ein (fehlt ein aktiver Zyklus, lädt Open Planning Poker ohnehin automatisch die offenen Issues)."),
                ("Warum akzeptiert Linear keine 0.5 Punkte?", "Linears GraphQL-API verlangt ganze Zahlen (Int!) für das Feld estimate. Nutze ganzzahlige Karten wie 1, 2, 3, 5, 8."),
            ],
        },
    },
    "planning-poker-for-azure-devops": {
        "kind": "WebPage",
        "date": DATE,
        "en": {
            "title": "Planning poker for Azure DevOps Boards",
            "metaTitle": "Free Planning Poker for Azure DevOps | Open Planning Poker",
            "nav": "Planning poker for Azure DevOps",
            "description": "Free planning poker for Azure DevOps Boards: import work items by iteration path or WIQL, vote in secret and save Story Points, Effort or Size back.",
            "lead": "Estimate Azure Boards work items without installing heavy marketplace extensions or requiring accounts for every participant. Import by iteration path or WIQL, reveal cards together and write estimates back to your process template's native field.",
            "body": f"""
<h2>How Azure DevOps Boards integration works</h2>
<ol>
  <li><strong>Sign in with Microsoft Entra ID:</strong> Open <strong>Import → From Azure DevOps</strong>. The host connects once using delegated Azure DevOps OAuth (<code>user_impersonation</code>); Open Planning Poker automatically discovers the organizations and projects you belong to.</li>
  <li><strong>Filter by Iteration Path or WIQL:</strong> Choose an <code>Organization / Project</code> and import open backlog items, narrow to a sprint iteration path, or paste a full WIQL query. HTML descriptions are converted cleanly into readable text.</li>
  <li><strong>Vote with hidden cards:</strong> Teammates join via a browser link (or directly inside a <a class="link" href="/integrations/">Microsoft Teams meeting tab</a>) and pick cards in secret.</li>
  <li><strong>Save back via JSON Patch:</strong> Agreed numeric estimates are written directly to Azure DevOps REST API v7.1 on single work items or across the whole session.</li>
</ol>
{picture('room', 'Planning poker room estimating Azure DevOps work items')}

<h2>Works with Agile, Scrum and CMMI process templates</h2>
<p>Different Azure Boards process templates name their estimation fields differently. Before saving, Open Planning Poker inspects the work item type's schema and writes to whichever standard scheduling field exists:</p>
<ul>
  <li><strong>Agile process:</strong> <code>Microsoft.VSTS.Scheduling.StoryPoints</code> (Story Points on User Stories and Bugs).</li>
  <li><strong>Scrum process:</strong> <code>Microsoft.VSTS.Scheduling.Effort</code> (Effort on Product Backlog Items and Bugs).</li>
  <li><strong>CMMI process:</strong> <code>Microsoft.VSTS.Scheduling.Size</code> (Size on Requirements).</li>
</ul>

<h2>Three ways to filter work items (Iteration Path &amp; WIQL)</h2>
<ul>
  <li><strong>Leave the filter empty:</strong> Imports open <code>User Story</code>, <code>Product Backlog Item</code>, <code>Requirement</code> and <code>Bug</code> items not in <code>Done</code>, <code>Closed</code> or <code>Removed</code>, newest changes first.</li>
  <li><strong>Enter an Iteration Path:</strong> Type e.g. <code>MyProject\\Sprint 14</code> to load open items under that iteration ordered by <code>BacklogPriority</code>.</li>
  <li><strong>Run a custom WIQL query:</strong> Start the filter with <code>SELECT</code> to execute any Work Item Query Language statement (up to 200 items):</li>
</ul>
{code(WIQL_EXAMPLE)}

<h2>Pair Azure Boards with Microsoft Teams</h2>
<p>Organizations using Azure DevOps almost always run meetings in Microsoft Teams. Add Open Planning Poker as a tab inside your Teams sprint planning call, import the iteration's work items, or sort a big backlog first with <a class="link" href="/magic-estimation/">magic estimation</a>.</p>

<h2>Security and privacy</h2>
<p>OAuth tokens are encrypted on the server with ASP.NET Core Data Protection and never sent to the browser. Disconnecting deletes them immediately, or you can <a class="link" href="/self-hosted-planning-poker/">self-host with Docker</a> using your own Entra ID app registration. See the <a class="link" href="/privacy/">privacy policy</a>.</p>
""",
            "faq": [
                ("Is Azure DevOps Boards integration free?", "Yes. Importing work items via Iteration Path or WIQL and saving Story Points, Effort or Size back to Azure Boards is completely free without per-user fees."),
                ("Do all players need Azure DevOps Stakeholder or Basic licenses?", "No. Only the host connects Azure DevOps. Everyone else votes in the planning poker room via a link without signing in."),
                ("Which Azure Boards process templates are supported?", "All three built-in templates — Agile (Story Points), Scrum (Effort) and CMMI (Size) — plus custom inherited processes that use any of those three scheduling fields."),
                ("Can we run this inside Microsoft Teams during refinement?", "Yes. You can add Open Planning Poker as a Microsoft Teams meeting tab so everyone votes in the side panel or stage while the host saves estimates back to Azure Boards."),
            ],
        },
        "sr": {
            "title": "Planning poker za Azure DevOps Boards",
            "metaTitle": "Besplatan Planning Poker za Azure DevOps | Open Planning Poker",
            "nav": "Planning poker za Azure DevOps",
            "description": "Besplatan planning poker za Azure DevOps: uvezi work item-e po Iteration Path putanji ili WIQL upitu, glasaj tajno i sačuvaj Story Points, Effort ili Size.",
            "lead": "Procenite Azure Boards stavke bez skupih ekstenzija i bez naloga za svakog učesnika. Uvezi po putanji iteracije ili WIQL upitu, otkrijte karte zajedno i upišite procenu nazad u odgovarajuće polje procesa.",
            "body": f"""
<h2>Kako radi integracija sa Azure DevOps Boards</h2>
<ol>
  <li><strong>Prijava preko Microsoft Entra ID-a:</strong> Otvori <strong>Import → From Azure DevOps</strong>. Host se povezuje jednom preko OAuth-a, a aplikacija automatski pronalazi sve organizacije i projekte kojima pripadaš.</li>
  <li><strong>Filtriraj po Iteration Path-u ili WIQL-u:</strong> Izaberi <code>Organizacija / Projekat</code> i učitaj otvoreni backlog, određeni sprint ili sopstveni WIQL upit. HTML opisi se automatski čiste u pregledan tekst.</li>
  <li><strong>Glasajte skrivenim kartama:</strong> Članovi tima ulaze preko linka (ili direktno iz <a class="link" href="/sr/integrations/">Microsoft Teams taba na sastanku</a>).</li>
  <li><strong>Čuvanje nazad u Azure Boards:</strong> Dogovorene numeričke procene se upisuju direktno preko Azure DevOps REST API v7.1 za jedan tiket ili celu sesiju odjednom.</li>
</ol>
{picture('room', 'Soba za planning poker tokom procene Azure DevOps stavki')}

<h2>Podrška za Agile, Scrum i CMMI šablone procesa</h2>
<p>Različiti Azure Boards procesi koriste različita polja za procenu. Open Planning Poker automatski proverava tip stavke i upisuje vrednost u polje koje tvoj projekat koristi:</p>
<ul>
  <li><strong>Agile proces:</strong> <code>Story Points</code> (na User Story i Bug stavkama).</li>
  <li><strong>Scrum proces:</strong> <code>Effort</code> (na Product Backlog Item i Bug stavkama).</li>
  <li><strong>CMMI proces:</strong> <code>Size</code> (na Requirement stavkama).</li>
</ul>

<h2>Tri načina filtriranja (Iteration Path i WIQL)</h2>
<ul>
  <li><strong>Prazan filter:</strong> Uvozi otvorene <code>User Story</code>, <code>Product Backlog Item</code>, <code>Requirement</code> i <code>Bug</code> stavke koje nisu <code>Done</code>, <code>Closed</code> ili <code>Removed</code>.</li>
  <li><strong>Iteration Path:</strong> Unesi npr. <code>MojProjekat\\Sprint 14</code> da učitaš stavke tog sprinta poređane po <code>BacklogPriority</code>.</li>
  <li><strong>Prilagođen WIQL upit:</strong> Započni unos sa <code>SELECT</code> za punu WIQL pretragu:</li>
</ul>
{code(WIQL_EXAMPLE)}

<h2>Idealna kombinacija sa Microsoft Teams-om</h2>
<p>Timovi na Azure DevOps-u najčešće drže sastanke u Microsoft Teams-u. Dodaj Open Planning Poker kao tab u Teams sastanak ili prvo brzo sortiraj dugačak backlog kroz <a class="link" href="/sr/magic-estimation/">magičnu procenu</a>.</p>

<h2>Bezbednost i privatnost</h2>
<p>OAuth tokeni se čuvaju šifrovani na serveru i nikad ne stižu u browser. Prekid veze ih odmah briše, ili možeš <a class="link" href="/sr/self-hosted-planning-poker/">hostovati aplikaciju uz Docker</a> sa sopstvenom Entra ID registracijom. Pogledaj <a class="link" href="/sr/privacy/">politiku privatnosti</a>.</p>
""",
            "faq": [
                ("Da li je Azure DevOps integracija besplatna?", "Da. Uvoz preko Iteration Path-a ili WIQL-a i čuvanje u Story Points, Effort ili Size polja su potpuno besplatni bez naknade po korisniku."),
                ("Da li svim glasačima treba Azure DevOps licenca?", "Ne. Samo host povezuje Azure DevOps, dok ostali glasaju u sobi preko linka bez prijave."),
                ("Koji Azure Boards procesi su podržani?", "Sva tri standardna procesa — Agile (Story Points), Scrum (Effort) i CMMI (Size) — kao i izvedeni procesi koji koriste ta polja."),
                ("Možemo li da glasamo direktno iz Microsoft Teams sastanka?", "Da. Open Planning Poker radi kao tab u Microsoft Teams sastanku, dok host jednim klikom čuva procene nazad u Azure Boards."),
            ],
        },
        "de": {
            "title": "Planning Poker für Azure DevOps Boards",
            "metaTitle": "Kostenloses Planning Poker für Azure DevOps | Open Planning Poker",
            "nav": "Planning Poker für Azure DevOps",
            "description": "Kostenloses Planning Poker für Azure DevOps Boards: Work Items per Iterationspfad oder WIQL importieren, geheim schätzen und Story Points speichern.",
            "lead": "Schätzt Work Items aus Azure Boards ohne teure Marketplace-Add-ons und ohne Anmeldezwang für Mitspieler. Per Iterationspfad oder WIQL importieren, gemeinsam aufdecken und direkt ins passende Prozessfeld zurückschreiben.",
            "body": f"""
<h2>So funktioniert die Azure-DevOps-Integration</h2>
<ol>
  <li><strong>Anmeldung über Microsoft Entra ID:</strong> Öffne <strong>Import → From Azure DevOps</strong>. Der Host verbindet sich einmal per OAuth (<code>user_impersonation</code>); alle zugehörigen Organisationen und Projekte erscheinen automatisch.</li>
  <li><strong>Nach Iterationspfad oder WIQL filtern:</strong> Wähle <code>Organisation / Projekt</code> und lade offene Backlog-Items, einen konkreten Sprint-Pfad oder eine eigene WIQL-Abfrage. HTML-Beschreibungen werden sauber in Klartext umgewandelt.</li>
  <li><strong>Mit verdeckten Karten abstimmen:</strong> Teammitglieder treten per Link oder direkt im <a class="link" href="/de/integrations/">Microsoft-Teams-Tab</a> bei.</li>
  <li><strong>Zurückspeichern per REST API v7.1:</strong> Numerische Schätzungen werden einzeln oder für die ganze Sitzung per JSON Patch nach Azure Boards geschrieben.</li>
</ol>
{picture('room', 'Planning-Poker-Raum beim Schätzen von Azure-DevOps-Work-Items')}

<h2>Unterstützt Agile-, Scrum- und CMMI-Prozessvorlagen</h2>
<p>Je nach Azure-Boards-Prozess heißt das Schätzfeld anders. Open Planning Poker prüft die Felder des Work-Item-Typs automatisch und beschreibt das vorhandene Standardfeld:</p>
<ul>
  <li><strong>Agile-Prozess:</strong> <code>Story Points</code> (User Stories und Bugs).</li>
  <li><strong>Scrum-Prozess:</strong> <code>Effort</code> (Product Backlog Items und Bugs).</li>
  <li><strong>CMMI-Prozess:</strong> <code>Size</code> (Requirements).</li>
</ul>

<h2>Drei Filterwege: Offen, Iterationspfad oder WIQL</h2>
<ul>
  <li><strong>Leerer Filter:</strong> Lädt offene <code>User Story</code>-, <code>Product Backlog Item</code>-, <code>Requirement</code>- und <code>Bug</code>-Einträge (außer <code>Done</code>, <code>Closed</code>, <code>Removed</code>).</li>
  <li><strong>Iterationspfad:</strong> Gib z. B. <code>MeinProjekt\\Sprint 14</code> ein, sortiert nach <code>BacklogPriority</code>.</li>
  <li><strong>Eigene WIQL-Abfrage:</strong> Beginne mit <code>SELECT</code> für beliebige WIQL-Filter:</li>
</ul>
{code(WIQL_EXAMPLE)}

<h2>Perfekt im Zusammenspiel mit Microsoft Teams</h2>
<p>Wer Azure DevOps nutzt, plant meist in Microsoft Teams. Füge Open Planning Poker als Tab ins Teams-Meeting ein oder sortiere große Backlogs vorab per <a class="link" href="/de/magic-estimation/">Magic Estimation</a>.</p>

<h2>Sicherheit und Datenschutz</h2>
<p>OAuth-Tokens werden auf dem Server verschlüsselt und beim Trennen sofort gelöscht. Alternativ lässt sich alles mit eigener Entra-ID-App per Docker <a class="link" href="/de/self-hosted-planning-poker/">selbst hosten</a>. Siehe <a class="link" href="/de/privacy/">Datenschutzerklärung</a>.</p>
""",
            "faq": [
                ("Ist die Azure-DevOps-Integration kostenlos?", "Ja. Import per Iterationspfad oder WIQL und das Zurückschreiben in Story Points, Effort oder Size sind dauerhaft kostenlos ohne Lizenzkosten pro Person."),
                ("Brauchen alle Teilnehmenden eine Azure-DevOps-Lizenz?", "Nein. Nur der Host verbindet Azure DevOps; das Team stimmt ohne Anmeldung über den Raum-Link ab."),
                ("Welche Prozessvorlagen in Azure Boards werden unterstützt?", "Agile (Story Points), Scrum (Effort) und CMMI (Size) sowie abgeleitete Prozesse, die eines dieser Felder nutzen."),
                ("Lässt sich das direkt in Microsoft Teams nutzen?", "Ja. Open Planning Poker läuft als Tab direkt im Teams-Meeting, während der Host die vereinbarten Punkte nach Azure Boards speichert."),
            ],
        },
    },
}

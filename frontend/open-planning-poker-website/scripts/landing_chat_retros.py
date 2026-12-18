"""High-intent SEO landing pages for Slack, Microsoft Teams, and Sprint Retrospectives (EN, SR, DE).
Every technical detail matches SlackApiClient.cs, integrations/slack/manifest.yml,
integrations/teams/manifest.json, and retro.graphql.ts.
"""
import html
from landing_render import APP, picture

DATE = "2026-12-18"
SLACK_INSTALL = "https://ge.openplanningpoker.com/integrations/slack/install"
TEAMS_ZIP = "https://github.com/bokunda/open-planning-poker/releases/latest/download/open-planning-poker-teams.zip"


def code(text):
    return f'<pre class="overflow-x-auto rounded-lg bg-gray-100 p-3 text-sm dark:bg-gray-800"><code>{html.escape(text.strip())}</code></pre>'


CHAT_RETRO_PAGES = {
    "planning-poker-for-slack": {
        "kind": "WebPage",
        "date": DATE,
        "en": {
            "title": "Planning poker for Slack (/poker)",
            "metaTitle": "Free Planning Poker for Slack (/poker) | Open Planning Poker",
            "nav": "Planning poker for Slack",
            "description": "Start a free planning poker room from any Slack channel with /poker: public Join button, private host link, and agreed estimates posted in the thread.",
            "lead": "Start an estimation session without leaving Slack to create links by hand. Type /poker Sprint 43 in your team channel: everyone gets a Join button, only you get the host link, and every revealed estimate lands neatly in the thread.",
            "body": f"""
<h2>How the Slack /poker command works</h2>
<ol>
  <li><strong>Add to your Slack workspace once:</strong> Install the app via <a class="link" href="{SLACK_INSTALL}">Add to Slack</a> (OAuth 2.0). For private channels, invite the bot once with <code>/invite @Open Planning Poker</code>.</li>
  <li><strong>Type <code>/poker [room name]</code>:</strong> Run for example <code>/poker Sprint 43</code> in any channel. Open Planning Poker creates a fresh game room immediately.</li>
  <li><strong>Public Join button, private host controls:</strong> The channel sees a card with a <strong>Join</strong> button. Only the person who ran <code>/poker</code> receives an ephemeral Slack message containing the <strong>Open as host</strong> link.</li>
  <li><strong>Thread summaries after each reveal:</strong> Whenever the host reveals cards and locks an estimate, the ticket title and agreed points post into the channel message's thread — keeping channel noise at zero while leaving a searchable record.</li>
</ol>
{code('/poker Sprint 43 — Payments refinement')}
{picture('voting', 'Players joining from Slack and voting in secret with hidden cards')}

<h2>Combine Slack with Jira, GitHub or Linear</h2>
<p>Once your host link opens the room, click <strong>Import</strong> to load issues from <a class="link" href="/planning-poker-for-jira/">Jira Cloud</a>, <a class="link" href="/planning-poker-for-github/">GitHub Issues</a>, <a class="link" href="/planning-poker-for-linear/">Linear</a> or <a class="link" href="/planning-poker-for-azure-devops/">Azure DevOps</a>. Distributed across time zones? Drop the room link into Slack a day early for <a class="link" href="/async-planning-poker/">async voting</a>, then finish your live huddle in 15 minutes. After the session, you can also paste a <a class="link" href="/blog/share-a-session-recap/">shareable recap card</a> with rich Slack unfurling.</p>

<h2>Minimal permissions &amp; zero message reading</h2>
<p>Many Slack bots ask to read channel history. Open Planning Poker requests only the three minimum bot scopes needed to answer <code>/poker</code> and post results:</p>
<ul>
  <li><code>commands</code> — registers the <code>/poker</code> slash command.</li>
  <li><code>chat:write</code> and <code>chat:write.public</code> — posts the room card and thread results.</li>
  <li><strong>What is stored:</strong> One encrypted bot token per workspace (ASP.NET Core Data Protection) and only the SHA-256 hash of the host link. No Slack messages or member profiles are ever read or stored.</li>
</ul>
<p>Running your own server? Paste <code>integrations/slack/manifest.yml</code> from our GitHub repository to connect your <a class="link" href="/self-hosted-planning-poker/">self-hosted Docker instance</a> in two minutes. Read the <a class="link" href="/privacy/">privacy policy</a>.</p>
""",
            "faq": [
                ("Is Open Planning Poker for Slack completely free?", "Yes. There are no workspace fees, per-user charges, monthly command limits or paid tiers."),
                ("Can the Slack app read our channel messages?", "No. The app uses only commands, chat:write and chat:write.public scopes. It has zero history-reading permissions."),
                ("Does it work in private Slack channels?", "Yes. Type /invite @Open Planning Poker once in the private channel so Slack allows the bot to post the thread replies after reveals."),
                ("Do external guests in Slack Connect channels need an account to vote?", "No. Clicking Join opens the browser room with a temporary anonymous name — no registration or password required."),
            ],
        },
        "sr": {
            "title": "Planning poker za Slack (/poker)",
            "metaTitle": "Besplatan Planning Poker za Slack | Open Planning Poker",
            "nav": "Planning poker za Slack",
            "description": "Pokreni besplatnu planning poker sobu iz bilo kog Slack kanala komandom /poker: javno Join dugme, privatan link za hosta i procene u thread-u.",
            "lead": "Pokreni sesiju procene direktno iz Slack kanala bez ručnog pravljenja linkova. Ukucaj /poker Sprint 43: ceo kanal dobija dugme Join, samo ti dobijaš link za hosta, a svaka otkrivena procena ostaje uredno zapisana u thread-u.",
            "body": f"""
<h2>Kako radi Slack komanda /poker</h2>
<ol>
  <li><strong>Dodaj aplikaciju u Slack workspace:</strong> Instaliraj jednom preko <a class="link" href="{SLACK_INSTALL}">Dodaj u Slack</a>. Za privatne kanale pozovi bota jednom komandom <code>/invite @Open Planning Poker</code>.</li>
  <li><strong>Ukucaj <code>/poker [naziv sobe]</code>:</strong> Na primer <code>/poker Sprint 43</code> u bilo kom kanalu. Soba za igru se kreira istog trenutka.</li>
  <li><strong>Javno dugme za ulaz, privatna kontrola za hosta:</strong> U kanalu izlazi kartica sa dugmetom <strong>Join</strong>, dok samo osoba koja je pokrenula komandu vidi privatnu (ephemeral) poruku sa linkom <strong>Open as host</strong>.</li>
  <li><strong>Rezultati u thread-u posle svakog otkrivanja:</strong> Čim host otkrije karte, naziv tiketa i procena stižu u thread te poruke — kanal ostaje čist, a istorija pretraživa.</li>
</ol>
{code('/poker Sprint 43 — Refinement naplate')}
{picture('voting', 'Tim ulazi iz Slack kanala i glasa skrivenim kartama')}

<h2>Spoji Slack sa Jirom, GitHubom ili Linearom</h2>
<p>Kada otvoriš sobu kao host, jednim klikom uvezi tikete iz <a class="link" href="/sr/planning-poker-for-jira/">Jire</a>, <a class="link" href="/sr/planning-poker-for-github/">GitHuba</a>, <a class="link" href="/sr/planning-poker-for-linear/">Lineara</a> ili <a class="link" href="/sr/planning-poker-for-azure-devops/">Azure DevOpsa</a>. Za timove u više vremenskih zona podeli sobu dan ranije uz <a class="link" href="/sr/async-planning-poker/">asinhrono glasanje</a>, a po završetku podeli <a class="link" href="/sr/blog/share-a-session-recap/">rezime sesije</a> sa bogatim Slack prikazom.</p>

<h2>Minimalne dozvole — nikad ne čita poruke</h2>
<p>Open Planning Poker traži samo tri minimalne Slack dozvole:</p>
<ul>
  <li><code>commands</code> — za komandu <code>/poker</code>.</li>
  <li><code>chat:write</code> i <code>chat:write.public</code> — za objavu kartice sobe i rezultata u thread-u.</li>
  <li><strong>Šta se čuva:</strong> Šifrovan bot token po workspace-u i samo SHA-256 hash host linka. Slack poruke i profili korisnika se nikada ne čitaju niti čuvaju.</li>
</ul>
<p>Za sopstveni server iskoristi <code>integrations/slack/manifest.yml</code> uz <a class="link" href="/sr/self-hosted-planning-poker/">self-hosted Docker vodič</a>. Detalji su u <a class="link" href="/sr/privacy/">politici privatnosti</a>.</p>
""",
            "faq": [
                ("Da li je Slack integracija potpuno besplatna?", "Da. Nema pretplate po korisniku, limita na broj komandi mesečno niti plaćenih paketa."),
                ("Može li Slack aplikacija da čita poruke u našim kanalima?", "Ne. Aplikacija koristi isključivo commands, chat:write i chat:write.public dozvole i nema nikakav pristup istoriji poruka."),
                ("Da li radi u privatnim Slack kanalima?", "Da. Samo jednom ukucaj /invite @Open Planning Poker u privatnom kanalu kako bi bot mogao da upisuje rezultate u thread."),
                ("Da li gostima u kanalu treba nalog za glasanje?", "Ne. Klik na Join otvara sobu u browseru sa privremenim imenom — bez registracije ili lozinke."),
            ],
        },
        "de": {
            "title": "Planning Poker für Slack (/poker)",
            "metaTitle": "Kostenloses Planning Poker für Slack | Open Planning Poker",
            "nav": "Planning Poker für Slack",
            "description": "Starte kostenloses Planning Poker aus jedem Slack-Kanal per /poker: öffentlicher Join-Button, privater Host-Link und Schätzungen direkt im Thread.",
            "lead": "Starte eure Schätzrunde direkt in Slack. Tippe /poker Sprint 43 in den Team-Kanal: Alle sehen sofort den Join-Button, nur du erhältst den privaten Host-Link, und jede aufgedeckte Schätzung landet sauber im Thread.",
            "body": f"""
<h2>So funktioniert der Slack-Befehl /poker</h2>
<ol>
  <li><strong>Einmal im Workspace installieren:</strong> Füge die App über <a class="link" href="{SLACK_INSTALL}">Zu Slack hinzufügen</a> (OAuth 2.0) hinzu. In privaten Kanälen lädst du den Bot einmal per <code>/invite @Open Planning Poker</code> ein.</li>
  <li><strong><code>/poker [Raumname]</code> eingeben:</strong> Tippe z. B. <code>/poker Sprint 43</code>. Der Raum ist sofort startklar.</li>
  <li><strong>Öffentlicher Join-Button, privater Host-Link:</strong> Im Kanal erscheint der <strong>Join</strong>-Button; nur wer den Befehl ausgeführt hat, sieht eine nur für ihn sichtbare Nachricht mit dem <strong>Open as host</strong>-Link.</li>
  <li><strong>Ergebnisse automatisch im Thread:</strong> Nach jedem Aufdecken postet der Bot Ticket und Schätzung in den Thread — der Hauptkanal bleibt übersichtlich.</li>
</ol>
{code('/poker Sprint 43 — Zahlungs-Refinement')}
{picture('voting', 'Team tritt aus Slack bei und stimmt mit verdeckten Karten ab')}

<h2>Slack mit Jira, GitHub oder Linear kombinieren</h2>
<p>Im geöffneten Raum importierst du Tickets direkt aus <a class="link" href="/de/planning-poker-for-jira/">Jira Cloud</a>, <a class="link" href="/de/planning-poker-for-github/">GitHub</a>, <a class="link" href="/de/planning-poker-for-linear/">Linear</a> oder <a class="link" href="/de/planning-poker-for-azure-devops/">Azure DevOps</a>. Über Zeitzonen hinweg hilft vorab <a class="link" href="/de/async-planning-poker/">asynchrones Abstimmen</a>, und am Ende teilst du einen <a class="link" href="/de/blog/share-a-session-recap/">Rückblick-Link</a> mit Vorschaukarte in Slack.</p>

<h2>Minimale Berechtigungen — kein Mitlesen von Nachrichten</h2>
<ul>
  <li><code>commands</code> — stellt den Slash-Befehl <code>/poker</code> bereit.</li>
  <li><code>chat:write</code> und <code>chat:write.public</code> — sendet die Raum-Karte und Thread-Antworten.</li>
  <li><strong>Gespeicherte Daten:</strong> Nur das verschlüsselte Workspace-Bot-Token und der SHA-256-Hash des Host-Links. Es werden niemals Kanalnachrichten gelesen.</li>
</ul>
<p>Für eigene Server liegt <code>integrations/slack/manifest.yml</code> im Repository bereit (<a class="link" href="/de/self-hosted-planning-poker/">Self-Hosting-Anleitung</a>). Mehr in der <a class="link" href="/de/privacy/">Datenschutzerklärung</a>.</p>
""",
            "faq": [
                ("Ist die Slack-App komplett kostenlos?", "Ja. Keine Kosten pro Nutzer, keine Monatslimits für /poker-Befehle und kein Bezahltarif."),
                ("Kann die App unsere Slack-Nachrichten mitlesen?", "Nein. Sie besitzt ausschließlich commands, chat:write und chat:write.public — keinerlei Leserechte auf Kanalverläufe."),
                ("Funktioniert /poker auch in privaten Kanälen?", "Ja. Lade den Bot einmalig mit /invite @Open Planning Poker in den privaten Kanal ein."),
                ("Brauchen Gäste in Slack-Connect-Kanälen ein Konto?", "Nein. Ein Klick auf Join öffnet sofort den Abstimmungsraum im Browser ohne Registrierung."),
            ],
        },
    },
    "planning-poker-for-microsoft-teams": {
        "kind": "WebPage",
        "date": DATE,
        "en": {
            "title": "Planning poker for Microsoft Teams",
            "metaTitle": "Planning Poker for Microsoft Teams | Open Planning Poker",
            "nav": "Planning poker for Teams",
            "description": "Add free planning poker as a native tab inside Microsoft Teams meetings, channels and chats. Vote in the meeting side panel or stage — no sign-up.",
            "lead": "Keep everyone inside your Microsoft Teams call during sprint planning and backlog refinement. Add Open Planning Poker as a meeting tab: teammates vote right from the side panel or shared meeting stage without juggling browser windows.",
            "body": f"""
<h2>Where the Microsoft Teams tab works</h2>
<p>The Teams package declares full configurable-tab support across every Teams collaboration surface, rendering in a clean embedded layout without website headers or footers:</p>
<ul>
  <li><strong>Meeting Side Panel &amp; Meeting Stage:</strong> Vote privately in the call sidebar or share the poker table onto the main meeting stage during reveals.</li>
  <li><strong>Meeting Chat &amp; Meeting Details tabs:</strong> Pre-configure the room on a recurring calendar invite before refinement starts.</li>
  <li><strong>Channel &amp; Group Chat tabs:</strong> Pin a persistent <a class="link" href="/sprint-planning-tool/">team room</a> to your squad's Teams channel for ongoing sprints and retrospectives.</li>
</ul>
{picture('room', 'Planning poker table running inside a Microsoft Teams session')}

<h2>Install in two minutes (zero bots, zero Azure setup)</h2>
<p>Unlike heavy Teams bots that demand tenant-wide Graph permissions, Open Planning Poker is a pure <strong>configurable tab</strong> framed securely via <code>Content-Security-Policy: frame-ancestors</code>:</p>
<ol>
  <li><strong>Download the Teams package:</strong> Grab <a class="link" href="{TEAMS_ZIP}"><code>open-planning-poker-teams.zip</code></a> from our latest GitHub Release.</li>
  <li><strong>Upload once:</strong> A Teams administrator uploads the zip in the <strong>Microsoft Teams Admin Center</strong> (<em>Teams apps → Manage apps → Upload new app</em>). If your org allows custom apps, any user can upload it directly via <em>Apps → Manage your apps → Upload an app</em>.</li>
  <li><strong>Add to a meeting or channel:</strong> Click <strong>+</strong>, select <strong>Open Planning Poker</strong>, and either start a brand-new game (you become host) or paste an existing room link.</li>
</ol>

<h2>Built for Azure DevOps and Jira teams on Microsoft 365</h2>
<p>Most organizations running Microsoft Teams track work in <a class="link" href="/planning-poker-for-azure-devops/">Azure DevOps Boards</a> or <a class="link" href="/planning-poker-for-jira/">Jira Cloud</a>. The host imports work items by Iteration Path, WIQL or JQL, everyone votes live inside the Teams meeting tab, and agreed Story Points / Effort save back in one click.</p>

<h2>Privacy &amp; enterprise security</h2>
<p>The Teams tab stores <strong>zero Microsoft 365 tokens</strong> and requests zero Microsoft Graph permissions. Read our <a class="link" href="/privacy/">privacy policy</a> or <a class="link" href="/self-hosted-planning-poker/">self-host the entire app</a> inside your corporate network.</p>
""",
            "faq": [
                ("Is Open Planning Poker free for Microsoft Teams?", "Yes. The Teams tab package and hosted app are 100% free and open source (GPL-3.0) with no participant or meeting caps."),
                ("Does it require Microsoft Graph or bot permissions from our IT admin?", "No. It is a pure web tab without a bot, so it needs no Azure AD / Entra bot registration or Graph API consent."),
                ("Can external guests on a Teams call vote in the tab?", "Yes, or you can drop the room's direct URL into the meeting chat so external guests vote in any browser with zero sign-in."),
                ("Does it sync estimates with Azure DevOps Boards and Jira?", "Yes. The host can connect Azure DevOps, Jira, GitHub or Linear inside the room, import issues, and write estimates back right from Teams."),
            ],
        },
        "sr": {
            "title": "Planning poker za Microsoft Teams",
            "metaTitle": "Planning Poker za Microsoft Teams | Open Planning Poker",
            "nav": "Planning poker za Teams",
            "description": "Dodaj besplatan planning poker kao tab u Microsoft Teams sastanke, kanale i chatove. Glasajte u bočnom panelu poziva bez registracije.",
            "lead": "Zadržite ceo tim unutar Microsoft Teams poziva tokom planiranja sprinta i refinementa. Dodajte Open Planning Poker kao tab u sastanku: članovi glasaju direktno iz bočnog panela ili na glavnom ekranu poziva bez prebacivanja prozora.",
            "body": f"""
<h2>Gde sve radi Microsoft Teams tab</h2>
<p>Teams paket podržava sve površine za saradnju i automatski uklanja zaglavlje i futer sajta radi čistog prikaza u pozivu:</p>
<ul>
  <li><strong>Bočni panel i glavna bina sastanka (Side Panel &amp; Stage):</strong> Tajno glasanje u panelu pored videa ili zajednički prikaz stola prilikom otkrivanja karata.</li>
  <li><strong>Detalji i chat sastanka:</strong> Unapred zakači sobu na ponavljajući kalendarski poziv za refinement.</li>
  <li><strong>Tab u kanalu ili grupnom chatu:</strong> Zakači stalnu <a class="link" href="/sr/sprint-planning-tool/">timsku sobu</a> u Teams kanal svog tima za sprintove i retrospektive.</li>
</ul>
{picture('room', 'Planning poker sto unutar Microsoft Teams sesije')}

<h2>Instalacija za dva minuta (bez bota i bez Azure podešavanja)</h2>
<p>Za razliku od kompleksnih Teams botova koji traže široke Microsoft Graph dozvole, Open Planning Poker je čist <strong>tab</strong> zaštićen strogim <code>Content-Security-Policy: frame-ancestors</code> pravilima:</p>
<ol>
  <li><strong>Preuzmi Teams paket:</strong> Skini <a class="link" href="{TEAMS_ZIP}"><code>open-planning-poker-teams.zip</code></a> sa najnovijeg GitHub izdanja.</li>
  <li><strong>Otpremi jednom:</strong> Teams administrator otprema zip u <strong>Teams Admin Centru</strong> (<em>Teams apps → Manage apps → Upload new app</em>), ili ga otpremi samostalno ako organizacija dozvoljava prilagođene aplikacije.</li>
  <li><strong>Dodaj u sastanak ili kanal:</strong> Klikni <strong>+</strong>, izaberi <strong>Open Planning Poker</strong> i pokreni novu igru (postaješ host) ili nalepi link postojeće sobe.</li>
</ol>

<h2>Prirodan par sa Azure DevOps i Jira alatima</h2>
<p>Timovi na Microsoft 365 ekosistemu najčešće vode tikete u <a class="link" href="/sr/planning-poker-for-azure-devops/">Azure DevOps Boards-u</a> ili <a class="link" href="/sr/planning-poker-for-jira/">Jira Cloud-u</a>. Host uvozi stavke po putanji iteracije, WIQL ili JQL upitu, tim glasa uživo u Teams tabu, a poeni se čuvaju nazad jednim klikom.</p>

<h2>Privatnost i bezbednost</h2>
<p>Teams tab ne traži <strong>nijedan Microsoft 365 token</strong> niti čita Graph podatke. Pročitaj <a class="link" href="/sr/privacy/">politiku privatnosti</a> ili <a class="link" href="/sr/self-hosted-planning-poker/">hostuj aplikaciju na svom serveru</a>.</p>
""",
            "faq": [
                ("Da li je Open Planning Poker za Microsoft Teams besplatan?", "Da. Paket za Teams i aplikacija su 100% besplatni i otvorenog koda (GPL-3.0) bez limita na broj učesnika ili sastanaka."),
                ("Da li IT administrator mora da odobri Microsoft Graph ili bot dozvole?", "Ne. Aplikacija je čist web tab bez bota, pa ne traži nikakve Graph API dozvole niti Azure resurse."),
                ("Mogu li eksterni gosti na Teams pozivu da glasaju?", "Da — ili direktno u tabu ili otvaranjem običnog linka sobe iz chata sastanka u bilo kom browseru bez prijave."),
                ("Možemo li iz Teams taba da čuvamo procene u Azure DevOps i Jiru?", "Da. Host direktno iz sobe uvozi tikete iz Azure DevOpsa, Jire, GitHuba ili Lineara i upisuje procene nazad."),
            ],
        },
        "de": {
            "title": "Planning Poker für Microsoft Teams",
            "metaTitle": "Planning Poker für Microsoft Teams | Open Planning Poker",
            "nav": "Planning Poker für Teams",
            "description": "Kostenloses Planning Poker als nativer Tab in Microsoft-Teams-Meetings, Kanälen und Chats: direkt im Seitenbereich oder auf der Bühne abstimmen.",
            "lead": "Behaltet beim Sprint Planning und Refinement alle direkt im Microsoft-Teams-Call. Mit Open Planning Poker als Meeting-Tab stimmt das gesamte Team im Seitenbereich oder auf der gemeinsamen Bühne ab — ohne Browserfenster zu wechseln.",
            "body": f"""
<h2>Wo der Microsoft-Teams-Tab überall läuft</h2>
<p>Das Teams-Paket unterstützt sämtliche Tab-Kontexte in einer aufgeräumten Embedded-Ansicht ohne Website-Header:</p>
<ul>
  <li><strong>Meeting-Seitenbereich &amp; Bühne (Side Panel &amp; Stage):</strong> Verdeckt in der Seitenleiste abstimmen oder den Tisch beim Aufdecken auf die Hauptbühne holen.</li>
  <li><strong>Meeting-Chat &amp; Meeting-Details:</strong> Den Raum schon vorab im Serientermin fürs Refinement hinterlegen.</li>
  <li><strong>Kanal- &amp; Gruppenchat-Tab:</strong> Einen festen <a class="link" href="/de/sprint-planning-tool/">Team-Raum</a> dauerhaft im Team-Kanal für Sprints und Retros anheften.</li>
</ul>
{picture('room', 'Planning-Poker-Tisch direkt innerhalb einer Microsoft-Teams-Sitzung')}

<h2>In zwei Minuten eingerichtet (kein Bot, kein Azure-Setup)</h2>
<p>Anders als Bots mit weitreichenden Graph-Berechtigungen ist Open Planning Poker ein reiner <strong>konfigurierbarer Tab</strong>, abgesichert per <code>Content-Security-Policy: frame-ancestors</code>:</p>
<ol>
  <li><strong>Teams-Paket herunterladen:</strong> Lade <a class="link" href="{TEAMS_ZIP}"><code>open-planning-poker-teams.zip</code></a> aus unserem aktuellen GitHub-Release.</li>
  <li><strong>Einmal hochladen:</strong> Ein Teams-Admin lädt die ZIP-Datei im <strong>Teams Admin Center</strong> hoch (<em>Teams-Apps → Apps verwalten → Neue App hochladen</em>) — oder Nutzer laden sie selbst hoch, sofern eigene Apps erlaubt sind.</li>
  <li><strong>Im Meeting oder Kanal hinzufügen:</strong> Auf <strong>+</strong> klicken, <strong>Open Planning Poker</strong> wählen und ein neues Spiel starten oder einen vorhandenen Link einfügen.</li>
</ol>

<h2>Ideal für Azure DevOps und Jira unter Microsoft 365</h2>
<p>Teams im Microsoft-Ökosystem verwalten Backlogs meist in <a class="link" href="/de/planning-poker-for-azure-devops/">Azure DevOps Boards</a> oder <a class="link" href="/de/planning-poker-for-jira/">Jira Cloud</a>. Der Host importiert per Iterationspfad, WIQL oder JQL, alle stimmen im Teams-Tab ab, und die Punkte wandern mit einem Klick zurück.</p>

<h2>Datenschutz &amp; Unternehmenssicherheit</h2>
<p>Der Teams-Tab speichert <strong>keine Microsoft-365-Tokens</strong> und fordert keine Graph-Rechte an. Lies die <a class="link" href="/de/privacy/">Datenschutzerklärung</a> oder <a class="link" href="/de/self-hosted-planning-poker/">hoste alles selbst per Docker</a>.</p>
""",
            "faq": [
                ("Ist Open Planning Poker für Microsoft Teams kostenlos?", "Ja. Sowohl das Teams-Paket als auch die gehostete App sind komplett kostenlos und Open Source (GPL-3.0) ohne Teilnehmerlimits."),
                ("Verlangt die App Microsoft-Graph- oder Bot-Berechtigungen?", "Nein. Als reiner Web-Tab ohne Bot sind weder Entra-Bot-Registrierungen noch Graph-Freigaben erforderlich."),
                ("Können externe Gäste im Teams-Meeting mit abstimmen?", "Ja, entweder direkt im Tab oder über den Raum-Link im Meeting-Chat ganz ohne Anmeldung."),
                ("Funktioniert das Zurückspeichern nach Azure DevOps und Jira im Tab?", "Ja. Der Host kann Azure DevOps, Jira, GitHub oder Linear direkt im Raum verbinden und Schätzungen zurückschreiben."),
            ],
        },
    },
    "sprint-retrospective-templates": {
        "kind": "Article",
        "date": DATE,
        "cta_href": f"{APP}/team",
        "en": {
            "title": "Sprint retrospective templates & free online retro board",
            "metaTitle": "Sprint Retrospective Templates & Tool | Open Planning Poker",
            "nav": "Sprint retro templates",
            "description": "Compare 4 proven sprint retrospective templates (Went Well, Start/Stop/Continue, Mad/Sad/Glad, 4Ls) and run bias-free retros from real sprint numbers.",
            "lead": "Most retrospectives start from whatever happened in the last two days of the sprint because nobody remembers week one. Running your retro in the same room where you estimated puts real velocity, outlier tickets and unfinished action items right next to the board.",
            "ctaTitle": "Run your next sprint retro for free.",
            "ctaText": "Silent writing, dot voting, carryover action items and PDF/Markdown export — no accounts needed.",
            "cta": "Open a team room",
            "body": f"""
<h2>4 agile retrospective templates compared</h2>
<p>Switching templates every few sprints stops people from writing the exact same generic sticky notes on autopilot. Open Planning Poker includes all four classic formats out of the box:</p>
<div class="table-wrap">
<table>
  <thead><tr><th scope="col">Template</th><th scope="col">Columns</th><th scope="col">Best used when</th></tr></thead>
  <tbody>
    <tr><th scope="row">Went well / To improve / Ideas</th><td>3 columns</td><td>Your default two-week sprint check-in: balanced, fast and action-oriented.</td></tr>
    <tr><th scope="row">Start / Stop / Continue</th><td>3 columns</td><td>Team habits feel stale and you want concrete process decisions immediately.</td></tr>
    <tr><th scope="row">Mad / Sad / Glad</th><td>3 columns</td><td>After a stressful release, scope crunch or incident where morale needs air.</td></tr>
    <tr><th scope="row">4Ls (Liked, Learned, Lacked, Longed for)</th><td>4 columns</td><td>End of a milestone, onboarding new teammates or reviewing a bigger initiative.</td></tr>
  </tbody>
</table>
</div>
{picture('room', 'A team room connecting sprint estimation numbers with retrospective cards')}

<h2>A 4-phase facilitation flow that prevents groupthink</h2>
<ol>
  <li><strong>Silent writing (with shared timer):</strong> Teammates write cards privately (optional anonymous mode hides author names). Everyone sees how many cards landed per column, never their text — so the first sticky note does not steer the whole room.</li>
  <li><strong>Reveal &amp; drag-and-drop grouping:</strong> The facilitator reveals all cards, drags duplicates onto each other into stacks, and gives each theme a crisp title.</li>
  <li><strong>Hidden dot voting:</strong> Allocate 1 to 10 dots per person (3 dots is the sweet spot). Votes stay hidden until moving to discussion so nobody piles dots onto the loudest topic just to conform.</li>
  <li><strong>Prioritized discussion &amp; owned action items:</strong> Stacks sort automatically by dot count. Attach concrete action items with an owner to the top two or three themes, and export the summary as <strong>PDF or Markdown</strong>.</li>
</ol>

<h2>Start from real sprint numbers, not fuzzy memory</h2>
<p>Because the retro lives inside your <a class="link" href="/sprint-planning-tool/">team room</a>, the <strong>Sprint in numbers</strong> side panel automatically surfaces:</p>
<ul>
  <li><strong>Planned vs. estimated points</strong> and your <a class="link" href="/velocity-calculator/">recent velocity</a> trend.</li>
  <li><strong>Cycle-time outliers</strong> (when connected to <a class="link" href="/planning-poker-for-jira/">Jira</a>): 2-point tickets that quietly took nine days compared to your team's median for that card.</li>
  <li><strong>Low-confidence tickets:</strong> Stories where voters flagged low confidence during <a class="link" href="/agile-backlog-refinement/">backlog refinement</a>.</li>
  <li><strong>Carried-over action items:</strong> Unfinished commitments from the previous sprint appear at the top automatically so follow-through never disappears into a forgotten doc.</li>
</ul>
""",
            "faq": [
                ("Is the online sprint retrospective board completely free?", "Yes. Unlike tools that cap free teams at 3 or 4 retros a month, Open Planning Poker includes unlimited retrospectives, history and PDF/Markdown exports for free."),
                ("Can cards and dot votes be completely anonymous?", "Yes. The facilitator can toggle 'Show authors' off so cards are anonymous, and dot votes stay hidden from other participants during the voting phase."),
                ("How many action items should come out of one sprint retro?", "One to three concrete, owned action items beat a laundry list of ten vague wishes. Unfinished items carry over automatically into your next retro."),
                ("Do external guests or stakeholders need an account to join a retro?", "No. Anyone with the sprint's link joins immediately in the browser — or inside a Microsoft Teams meeting tab — without registration."),
            ],
        },
        "sr": {
            "title": "Šabloni za sprint retrospektivu i besplatna online tabla",
            "metaTitle": "Šabloni za sprint retrospektivu | Open Planning Poker",
            "nav": "Šabloni za retrospektivu",
            "description": "Uporedi 4 proverena šablona za sprint retrospektivu (Went Well, Start/Stop/Continue, Mad/Sad/Glad, 4L) i vodi besplatne retrospektive uz brojke sprinta.",
            "lead": "Većina retrospektiva se svede na poslednja dva dana sprinta jer se prve nedelje više niko ne seća. Kada retrospektivu vodiš u istoj sobi gde ste planirali sprint, stvarna brzina, sporni tiketi i otvorene akcije stoje odmah pored table.",
            "ctaTitle": "Vodi sledeću retrospektivu besplatno.",
            "ctaText": "Pisanje u tišini, glasanje tačkicama, prenos akcija i PDF/Markdown izvoz — bez naloga.",
            "cta": "Otvori timsku sobu",
            "body": f"""
<h2>4 agilna šablona za retrospektivu — poređenje</h2>
<p>Povremena promena formata sprečava da tim po navici piše iste uopštene kartice. U Open Planning Poker su ugrađena sva četiri klasična šablona:</p>
<div class="table-wrap">
<table>
  <thead><tr><th scope="col">Šablon</th><th scope="col">Kolone</th><th scope="col">Kada ga izabrati</th></tr></thead>
  <tbody>
    <tr><th scope="row">Dobro / Za poboljšanje / Ideje</th><td>3 kolone</td><td>Podrazumevani dvonedeljni pregled: brz, uravnotežen i usmeren na akciju.</td></tr>
    <tr><th scope="row">Počni / Prestani / Nastavi (Start/Stop/Continue)</th><td>3 kolone</td><td>Kada želite konkretne odluke o navikama i procesima u timu.</td></tr>
    <tr><th scope="row">Ljut / Tužan / Srećan (Mad/Sad/Glad)</th><td>3 kolone</td><td>Posle napornog izdanja, pritiska sa rokovima ili produkcionog incidenta.</td></tr>
    <tr><th scope="row">4L (Liked, Learned, Lacked, Longed for)</th><td>4 kolone</td><td>Na kraju većeg milestone-a, kvartala ili posle uvođenja novih članova.</td></tr>
  </tbody>
</table>
</div>
{picture('room', 'Timska soba koja povezuje brojke procene sprinta sa karticama retrospektive')}

<h2>Tok u 4 faze koji sprečava grupno razmišljanje</h2>
<ol>
  <li><strong>Pisanje u tišini (uz zajednički tajmer):</strong> Svako piše svoje kartice privatno (uz opcioni anonimni režim bez prikaza autora). Vidi se samo broj kartica po koloni, ne i tekst — pa prva kartica ne usmeri ceo sastanak.</li>
  <li><strong>Otkrivanje i grupisanje prevlačenjem:</strong> Host otkriva kartice, spaja slične u grupe i daje im jasan naslov.</li>
  <li><strong>Skriveno glasanje tačkicama (dot voting):</strong> Dodelite od 1 do 10 tačkica po osobi (3 je najčešći izbor). Glasovi su skriveni dok glasanje traje.</li>
  <li><strong>Fokusirana diskusija i akcije sa vlasnikom:</strong> Grupe se same ređaju po broju glasova. Za prve dve-tri teme zapišite konkretne akcije sa zaduženom osobom i izvezite rezime u <strong>PDF ili Markdown</strong>.</li>
</ol>

<h2>Krenite od stvarnih brojki sprinta, ne od sećanja</h2>
<p>Pošto se retrospektiva nalazi u vašoj <a class="link" href="/sr/sprint-planning-tool/">timskoj sobi</a>, bočni panel <strong>Sprint u brojkama</strong> automatski prikazuje:</p>
<ul>
  <li><strong>Planirane i procenjene poene</strong> kao i trend <a class="link" href="/sr/velocity-calculator/">brzine tima</a>.</li>
  <li><strong>Tikete koji su odstupili po trajanju</strong> (uz povezanu <a class="link" href="/sr/planning-poker-for-jira/">Jiru</a>): zadatke od 2 poena koji su trajali devet dana u odnosu na medijanu te karte.</li>
  <li><strong>Tikete niske sigurnosti:</strong> Priče na kojima je tim označio nisku sigurnost tokom <a class="link" href="/sr/agile-backlog-refinement/">backlog refinementa</a>.</li>
  <li><strong>Prenete akcije iz prošlog sprinta:</strong> Nezavršene stavke vas čekaju na vrhu sledeće retrospektive dok se zaista ne zatvore.</li>
</ul>
""",
            "faq": [
                ("Da li je online tabla za sprint retrospektive potpuno besplatna?", "Da. Za razliku od alata koji besplatne timove ograniče na 3 ili 4 sastanka mesečno, Open Planning Poker nudi neograničene retrospektive, istoriju i PDF/Markdown izvoz besplatno."),
                ("Mogu li kartice i glasovi biti potpuno anonimni?", "Da. Host može da isključi prikaz autora kartica, a tačkice za glasanje su skrivene od ostalih učesnika sve do faze diskusije."),
                ("Koliko akcionih stavki treba dogovoriti na jednoj retrospektivi?", "Jedna do tri konkretne akcije sa jasnim vlasnikom uvek daju bolji rezultat od deset uopštenih želja. Otvorene akcije se automatski prenose u naredni sprint."),
                ("Da li učesnicima treba nalog za ulazak na retrospektivu?", "Ne. Svi ulaze preko istog linka sprinta u browseru — ili direktno u Microsoft Teams tabu — bez registracije."),
            ],
        },
        "de": {
            "title": "Sprint-Retrospektive-Vorlagen & kostenloses Online-Board",
            "metaTitle": "4 Sprint-Retrospektive-Vorlagen & Tool | Open Planning Poker",
            "nav": "Retro-Vorlagen",
            "description": "4 bewährte Sprint-Retrospektive-Vorlagen (Went Well, Start/Stop/Continue, Mad/Sad/Glad, 4Ls) im Vergleich — kostenlos mit echten Sprint-Zahlen nutzen.",
            "lead": "Viele Retrospektiven drehen sich nur um die letzten beiden Sprint-Tage, weil Woche eins längst vergessen ist. Findet die Retro im selben Raum wie eure Schätzung statt, liegen Velocity, Ausreißer-Tickets und offene Maßnahmen direkt neben dem Board.",
            "ctaTitle": "Starte eure nächste Sprint-Retro kostenlos.",
            "ctaText": "Stilles Schreiben, Dot-Voting, Maßnahmen-Übertrag und PDF/Markdown-Export — ohne Konten.",
            "cta": "Team-Raum öffnen",
            "body": f"""
<h2>4 agile Retrospektive-Vorlagen im Vergleich</h2>
<p>Wer alle paar Sprints das Format wechselt, verhindert routinierte Standard-Karten. Open Planning Poker bringt alle vier Klassiker direkt mit:</p>
<div class="table-wrap">
<table>
  <thead><tr><th scope="col">Vorlage</th><th scope="col">Spalten</th><th scope="col">Wann sie am besten passt</th></tr></thead>
  <tbody>
    <tr><th scope="row">Lief gut / Verbessern / Ideen</th><td>3 Spalten</td><td>Der ausgewogene Standard für regelmäßige Zwei-Wochen-Sprints.</td></tr>
    <tr><th scope="row">Start / Stop / Continue</th><td>3 Spalten</td><td>Wenn Routinen feststecken und klare Prozessentscheidungen gefragt sind.</td></tr>
    <tr><th scope="row">Mad / Sad / Glad</th><td>3 Spalten</td><td>Nach stressigen Releases, Engpässen oder Vorfällen, wenn Stimmung Raum braucht.</td></tr>
    <tr><th scope="row">4Ls (Liked, Learned, Lacked, Longed for)</th><td>4 Spalten</td><td>Zum Abschluss eines Meilensteins, Quartals oder nach dem Onboarding neuer Leute.</td></tr>
  </tbody>
</table>
</div>
{picture('room', 'Team-Raum mit Sprint-Kennzahlen direkt neben dem Retrospektive-Board')}

<h2>In 4 Phasen ohne Gruppendenken moderieren</h2>
<ol>
  <li><strong>Stilles Schreiben (mit Timer):</strong> Alle schreiben verdeckt eigene Karten (auf Wunsch komplett anonym ohne Autorennamen). Sichtbar ist nur die Kartenanzahl pro Spalte — niemand wird durch die erste Notiz beeinflusst.</li>
  <li><strong>Aufdecken &amp; per Drag-and-Drop gruppieren:</strong> Gleiche Themen werden übereinandergezogen und erhalten eine klare Überschrift.</li>
  <li><strong>Verdecktes Dot-Voting:</strong> 1 bis 10 Punkte pro Person (3 ist ideal). Die Punkteverteilung bleibt bis zur Besprechung unsichtbar.</li>
  <li><strong>Fokussiert besprechen &amp; Maßnahmen zuweisen:</strong> Themen sortieren sich nach Stimmen. Legt für die wichtigsten zwei bis drei Punkte konkrete Maßnahmen mit Verantwortlichen fest und exportiert alles als <strong>PDF oder Markdown</strong>.</li>
</ol>

<h2>Mit echten Sprint-Zahlen starten statt aus dem Bauchgefühl</h2>
<p>Da die Retro direkt im <a class="link" href="/de/sprint-planning-tool/">Team-Raum</a> läuft, zeigt das Seitenfeld <strong>Sprint in Zahlen</strong> automatisch:</p>
<ul>
  <li><strong>Geplante vs. geschätzte Punkte</strong> sowie den aktuellen <a class="link" href="/de/velocity-calculator/">Velocity-Verlauf</a>.</li>
  <li><strong>Durchlaufzeit-Ausreißer</strong> (mit verbundener <a class="link" href="/de/planning-poker-for-jira/">Jira-Site</a>): etwa 2-Punkte-Tickets, die neun Tage statt des Team-Medians brauchten.</li>
  <li><strong>Tickets mit geringer Sicherheit</strong> aus dem <a class="link" href="/de/agile-backlog-refinement/">Backlog Refinement</a>.</li>
  <li><strong>Offene Maßnahmen aus dem Vorsprint:</strong> Unerledigte Punkte erscheinen automatisch ganz oben, bis sie wirklich abgehakt sind.</li>
</ul>
""",
            "faq": [
                ("Ist das Online-Retrospektive-Board dauerhaft kostenlos?", "Ja. Anders als Tools mit einem Limit von 3 oder 4 Meetings pro Monat sind Retrospektiven, Verlauf und PDF/Markdown-Exporte in Open Planning Poker unbegrenzt kostenlos."),
                ("Sind anonyme Karten und verdecktes Dot-Voting möglich?", "Ja. Autorennamen lassen sich per Schalter ausblenden, und beim Dot-Voting sieht niemand die Punkte der anderen vor der Diskussionsphase."),
                ("Wie viele Maßnahmen sollten wir pro Retro beschließen?", "Ein bis drei konkrete Maßnahmen mit klaren Verantwortlichen wirken deutlich besser als zehn vage Vorsätze. Offene Punkte wandern automatisch in die nächste Retro."),
                ("Brauchen Teilnehmende ein Benutzerkonto für die Retro?", "Nein. Alle treten über denselben Sprint-Link im Browser oder im Microsoft-Teams-Tab ohne Registrierung bei."),
            ],
        },
    },
}

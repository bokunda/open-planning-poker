"""Writes the free tools, the tracker and use-case landing pages and the comparison page in English, Serbian and German
(OPP-176 to OPP-180).

Run from the website folder: python scripts/make-landing-pages.py
The output is plain HTML in pages/ (English) and i18n/<lang>/ (translations), like the guides; build.js adds them to the
site and the sitemap. App links get ?ref=<page> at build time, so the rooms they bring are counted (OPP-181).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from landing_render import APP, picture, render  # noqa: E402
from landing_tools import SCALES_SCRIPT, VELOCITY_SCRIPT, scales_tool, velocity_tool  # noqa: E402
from landing_api import api_page  # noqa: E402
from landing_story_points import PAGE as STORY_POINTS_PAGE  # noqa: E402
from landing_trackers import TRACKER_PAGES  # noqa: E402
from landing_evergreen import EVERGREEN_PAGES  # noqa: E402
from landing_chat_retros import CHAT_RETRO_PAGES  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026-11-21"
CHECKED = "2026-11-21"

# ------------------------------------------------------------------------------------------------ the pages

PAGES = {}

PAGES["velocity-calculator"] = {
    "kind": "WebPage",
    "en": {
        "title": "Sprint velocity and capacity calculator",
        "metaTitle": "Sprint Velocity & Capacity Calculator | Open Planning Poker",
        "nav": "Velocity calculator",
        "description": "Free sprint velocity calculator: enter recent sprint points and team availability to estimate story points for the next sprint. Runs in your browser.",
        "lead": "How many points fit in the next sprint? Enter what your team finished in the last sprints and how many days each person has. Nothing leaves your browser.",
        "app": "Sprint velocity and capacity calculator",
        "body": """
<h2>How the suggestion is made</h2>
<p>When at least two past sprints have <strong>person-days</strong> (the sum of the days every member was available), the calculator divides the points by the person-days of each sprint. The suggestion is that rate times the person-days of the next sprint. The range uses the slowest and the fastest of those sprints.</p>
<p>Without person-days it takes the <strong>average of the last three sprints</strong>, and the range is their lowest and highest result. Both use the last three sprints only, because older sprints say less about the team as it is now.</p>

<h2>Use it as a guide, not a target</h2>
<p>Velocity describes the past. A new member, a holiday or a sprint full of unknown work changes it. Plan a little under the suggestion when the work is new, and talk about the range rather than the single number.</p>

<h2>Let the app keep the numbers</h2>
<p>A <a class="link" href="https://app.openplanningpoker.com/team">team room</a> in Open Planning Poker keeps every sprint's points, asks for each member's days and suggests the budget with this same rule. You choose the tickets that fit and can move them into a Jira sprint.</p>
""",
        "faq": [
            ("What is sprint velocity?", "Velocity is the number of story points a team finishes in a sprint. The average of the last few sprints is a good guess for the next one."),
            ("What are person-days?", "The sum of the working days each member is available in the sprint. Four people for ten days, with one person away for two, is 38 person-days."),
            ("Is my data sent anywhere?", "No. The calculator runs in your browser and sends nothing to a server."),
        ],
        "ctaTitle": "Track this automatically in a team room.", "ctaText": "Free, no sign-up. The team room keeps your sprints and suggests the budget.", "cta": "Open a team room",
    },
    "sr": {
        "title": "Kalkulator brzine i kapaciteta sprinta",
        "metaTitle": "Kalkulator brzine sprinta | Open Planning Poker",
        "nav": "Kalkulator brzine",
        "description": "Besplatan kalkulator brzine sprinta: unesi poene prošlih sprintova i dostupne dane tima da izračunaš kapacitet za sledeći sprint.",
        "lead": "Koliko poena staje u sledeći sprint? Unesi šta je tim završio u poslednjim sprintovima i koliko dana ima svaka osoba. Ništa ne napušta tvoj browser.",
        "app": "Kalkulator brzine i kapaciteta sprinta",
        "body": """
<h2>Kako nastaje predlog</h2>
<p>Kada bar dva prošla sprinta imaju <strong>čovek-dane</strong> (zbir dana koje je svaki član bio dostupan), kalkulator deli poene sa čovek-danima svakog sprinta. Predlog je taj odnos puta čovek-dani sledećeg sprinta. Raspon koristi najsporiji i najbrži od tih sprintova.</p>
<p>Bez čovek-dana uzima <strong>prosek poslednja tri sprinta</strong>, a raspon je njihov najniži i najviši rezultat. Oba načina koriste samo poslednja tri sprinta, jer stariji sprintovi manje govore o timu kakav je sada.</p>

<h2>Koristi ga kao smernicu, ne kao cilj</h2>
<p>Brzina opisuje prošlost. Novi član, praznik ili sprint pun nepoznatog posla je menjaju. Planiraj malo ispod predloga kad je posao nov, i pričajte o rasponu, a ne o jednom broju.</p>

<h2>Neka aplikacija čuva brojke</h2>
<p><a class="link" href="https://app.openplanningpoker.com/team">Timska soba</a> u Open Planning Pokeru čuva poene svakog sprinta, pita za dane svakog člana i predlaže budžet po istom pravilu. Biraš tikete koji staju i možeš da ih premestiš u Jira sprint.</p>
""",
        "faq": [
            ("Šta je brzina sprinta?", "Brzina (velocity) je broj story pointsa koje tim završi u sprintu. Prosek poslednjih nekoliko sprintova je dobra procena za sledeći."),
            ("Šta su čovek-dani?", "Zbir radnih dana koje je svaki član dostupan u sprintu. Četiri osobe po deset dana, uz jednu odsutnu dva dana, daju 38 čovek-dana."),
            ("Da li se moji podaci negde šalju?", "Ne. Kalkulator radi u tvom browseru i ništa ne šalje na server."),
        ],
        "ctaTitle": "Prati ovo automatski u timskoj sobi.", "ctaText": "Besplatno, bez registracije. Timska soba čuva sprintove i predlaže budžet.", "cta": "Otvori timsku sobu",
    },
    "de": {
        "title": "Rechner für Sprint-Velocity und Kapazität",
        "metaTitle": "Sprint-Velocity- & Kapazitätsrechner | Open Planning Poker",
        "nav": "Velocity-Rechner",
        "description": "Kostenloser Velocity-Rechner: Gib vergangene Sprint-Punkte und Verfügbarkeit ein und berechne das Punkte-Budget für den nächsten Sprint.",
        "lead": "Wie viele Punkte passen in den nächsten Sprint? Gib ein, was dein Team in den letzten Sprints geschafft hat und wie viele Tage jede Person hat. Nichts verlässt deinen Browser.",
        "app": "Rechner für Sprint-Velocity und Kapazität",
        "body": """
<h2>So entsteht der Vorschlag</h2>
<p>Wenn mindestens zwei vergangene Sprints <strong>Personentage</strong> haben (die Summe der Tage, an denen jedes Mitglied verfügbar war), teilt der Rechner die Punkte jedes Sprints durch seine Personentage. Der Vorschlag ist dieser Wert mal die Personentage des nächsten Sprints. Die Spanne nutzt den langsamsten und den schnellsten dieser Sprints.</p>
<p>Ohne Personentage nimmt er den <strong>Durchschnitt der letzten drei Sprints</strong>, die Spanne ist ihr niedrigstes und höchstes Ergebnis. Beide Wege nutzen nur die letzten drei Sprints, weil ältere Sprints weniger über das heutige Team sagen.</p>

<h2>Eine Orientierung, kein Ziel</h2>
<p>Velocity beschreibt die Vergangenheit. Ein neues Mitglied, ein Feiertag oder ein Sprint voller unbekannter Arbeit verändern sie. Plant bei neuer Arbeit etwas unter dem Vorschlag und sprecht über die Spanne statt über eine einzelne Zahl.</p>

<h2>Lass die App die Zahlen führen</h2>
<p>Ein <a class="link" href="https://app.openplanningpoker.com/team">Team-Raum</a> in Open Planning Poker speichert die Punkte jedes Sprints, fragt die Tage jedes Mitglieds ab und schlägt das Budget nach derselben Regel vor. Du wählst die passenden Tickets und kannst sie in einen Jira-Sprint verschieben.</p>
""",
        "faq": [
            ("Was ist Sprint-Velocity?", "Velocity ist die Zahl der Story Points, die ein Team in einem Sprint fertigstellt. Der Durchschnitt der letzten Sprints ist eine gute Schätzung für den nächsten."),
            ("Was sind Personentage?", "Die Summe der Arbeitstage, an denen jedes Mitglied im Sprint verfügbar ist. Vier Personen mit je zehn Tagen, eine davon zwei Tage abwesend, ergeben 38 Personentage."),
            ("Werden meine Daten irgendwohin geschickt?", "Nein. Der Rechner läuft in deinem Browser und sendet nichts an einen Server."),
        ],
        "ctaTitle": "Verfolge das automatisch in einem Team-Raum.", "ctaText": "Kostenlos, ohne Anmeldung. Der Team-Raum speichert eure Sprints und schlägt das Budget vor.", "cta": "Team-Raum öffnen",
    },
}

PAGES["story-point-scales"] = {
    "kind": "WebPage",
    "en": {
        "title": "Story point scales and a T-shirt size converter",
        "metaTitle": "Story Point Scales & T-Shirt Converter | Open Planning Poker",
        "nav": "Story point scales",
        "description": "Compare Fibonacci, modified Fibonacci, powers of 2 and T-shirt sizes with example tickets, and convert T-shirt sizes to story points in your browser.",
        "lead": "Pick the scale that fits your team. The table puts the common decks side by side with an example ticket for each size; the converter turns T-shirt sizes into points.",
        "app": "Story point scale and T-shirt size converter",
        "body": """
<h2>Which scale to choose</h2>
<ul>
  <li><strong>Fibonacci</strong> is the usual default: the gaps grow with the size, so nobody argues about 8 versus 9.</li>
  <li><strong>Modified Fibonacci</strong> rounds the big values to 20, 40 and 100: good for refinement, when some items are still epics.</li>
  <li><strong>Powers of 2</strong> doubles at every step; easy to reason about, fewer options in the middle.</li>
  <li><strong>T-shirt sizes</strong> keep the talk about relative size. Use the converter when you later need numbers for velocity.</li>
</ul>
<p>The example tickets are only a starting point. The best reference is your own team's past work: pin two or three finished tickets per card in a team room and show them while voting.</p>
<p>More background on the special cards (? and the break card) is in the guide to <a class="link" href="/planning-poker-cards/">planning poker cards</a>.</p>
""",
        "faq": [
            ("Why do story point scales have gaps?", "Large items cannot be estimated precisely. Gaps that grow with the size make the team choose between clearly different sizes instead of arguing about small differences."),
            ("How do I turn T-shirt sizes into points?", "Agree on one point value per size with your team, for example S = 2, M = 3, L = 5, and keep it the same across sprints so velocity stays comparable."),
        ],
    },
    "sr": {
        "title": "Skale story pointsa i konverter veličina majica",
        "nav": "Skale story pointsa",
        "description": "Uporedi Fibonacci, modifikovani Fibonacci, stepene dvojke i veličine majica jedne pored drugih uz primere tiketa, i pretvori veličine majica u poene. Besplatno, u browseru.",
        "lead": "Izaberi skalu koja odgovara tvom timu. Tabela stavlja uobičajene špilove jedne pored drugih sa primerom tiketa za svaku veličinu; konverter pretvara veličine majica u poene.",
        "app": "Skale story pointsa i konverter veličina majica",
        "body": """
<h2>Koju skalu izabrati</h2>
<ul>
  <li><strong>Fibonacci</strong> je uobičajen izbor: razmaci rastu sa veličinom, pa niko ne raspravlja o 8 naspram 9.</li>
  <li><strong>Modifikovani Fibonacci</strong> zaokružuje velike vrednosti na 20, 40 i 100: dobar za refinement, kada su neke stavke još epici.</li>
  <li><strong>Stepeni dvojke</strong> se udvostručuju na svakom koraku; lako se razmišlja, ali je manje izbora u sredini.</li>
  <li><strong>Veličine majica</strong> drže razgovor o relativnoj veličini. Koristi konverter kada kasnije trebaju brojevi za brzinu.</li>
</ul>
<p>Primeri tiketa su samo početak. Najbolja referenca je prošli rad tvog tima: zakači dva-tri završena tiketa po karti u timskoj sobi i prikaži ih tokom glasanja.</p>
<p>Više o posebnim kartama (? i karta za pauzu) ima u vodiču o <a class="link" href="/planning-poker-cards/">planning poker kartama</a>.</p>
""",
        "faq": [
            ("Zašto skale story pointsa imaju razmake?", "Velike stavke ne mogu precizno da se procene. Razmaci koji rastu sa veličinom teraju tim da bira između jasno različitih veličina umesto da raspravlja o malim razlikama."),
            ("Kako da pretvorim veličine majica u poene?", "Dogovori sa timom jednu vrednost u poenima po veličini, na primer S = 2, M = 3, L = 5, i drži je istom kroz sprintove da bi brzina ostala uporediva."),
        ],
    },
    "de": {
        "title": "Story-Point-Skalen und ein Umrechner für T-Shirt-Größen",
        "nav": "Story-Point-Skalen",
        "description": "Vergleiche Fibonacci, modifiziertes Fibonacci, Zweierpotenzen und T-Shirt-Größen nebeneinander mit Beispiel-Tickets und rechne T-Shirt-Größen in Punkte um. Kostenlos, im Browser.",
        "lead": "Wähle die Skala, die zu deinem Team passt. Die Tabelle zeigt die üblichen Decks nebeneinander mit einem Beispiel-Ticket je Größe; der Umrechner macht aus T-Shirt-Größen Punkte.",
        "app": "Story-Point-Skalen und Umrechner für T-Shirt-Größen",
        "body": """
<h2>Welche Skala passt</h2>
<ul>
  <li><strong>Fibonacci</strong> ist der übliche Standard: Die Abstände wachsen mit der Größe, also streitet niemand über 8 oder 9.</li>
  <li><strong>Modifiziertes Fibonacci</strong> rundet große Werte auf 20, 40 und 100: gut fürs Refinement, wenn manche Einträge noch Epics sind.</li>
  <li><strong>Zweierpotenzen</strong> verdoppeln sich bei jedem Schritt; leicht zu verstehen, aber weniger Auswahl in der Mitte.</li>
  <li><strong>T-Shirt-Größen</strong> halten das Gespräch bei der relativen Größe. Nutze den Umrechner, wenn ihr später Zahlen für die Velocity braucht.</li>
</ul>
<p>Die Beispiel-Tickets sind nur ein Anfang. Die beste Referenz ist die vergangene Arbeit deines Teams: Pinne im Team-Raum zwei, drei erledigte Tickets pro Karte an und zeig sie beim Abstimmen.</p>
<p>Mehr über die Sonderkarten (? und die Pausenkarte) steht im Leitfaden zu <a class="link" href="/planning-poker-cards/">Planning-Poker-Karten</a>.</p>
""",
        "faq": [
            ("Warum haben Story-Point-Skalen Lücken?", "Große Einträge lassen sich nicht genau schätzen. Mit der Größe wachsende Abstände lassen das Team zwischen klar verschiedenen Größen wählen, statt über kleine Unterschiede zu streiten."),
            ("Wie rechne ich T-Shirt-Größen in Punkte um?", "Einigt euch im Team auf einen Punktwert pro Größe, zum Beispiel S = 2, M = 3, L = 5, und behaltet ihn über die Sprints bei, damit die Velocity vergleichbar bleibt."),
        ],
    },
}

# --- Trackers (OPP-179)

PAGES.update(TRACKER_PAGES)

# --- Use cases (OPP-179)

PAGES["remote-planning-poker"] = {
    "kind": "Article",
    "en": {
        "title": "Planning poker for remote teams",
        "metaTitle": "Remote Planning Poker for Agile Teams | Open Planning Poker",
        "nav": "Remote teams",
        "description": "Run planning poker with remote and hybrid teams: one link, hidden votes, shared timer, async voting across time zones, Slack and Teams.",
        "lead": "Remote estimation fails when people talk over each other or wait for the loudest voice. A shared room with hidden cards keeps everyone's first opinion honest, wherever they sit.",
        "body": f"""
<h2>What a remote session needs</h2>
<ul>
  <li><strong>One link, no accounts.</strong> People join from the meeting chat in seconds, on a laptop or a phone.</li>
  <li><strong>Hidden votes and one reveal.</strong> Nobody anchors on the first number said out loud.</li>
  <li><strong>A shared timer.</strong> The discussion after a split vote stays short.</li>
  <li><strong>Notes from the lowest and highest voters.</strong> Quiet people get heard without having to interrupt.</li>
</ul>
{picture('voting', 'Players voting in secret with a shared timer')}
<h2>Remote facilitation checklist</h2>
<ol>
  <li><strong>Import tickets before the call.</strong> Load the next sprint's candidates from Jira, GitHub, Linear, Azure DevOps or CSV so nobody watches the host type titles live.</li>
  <li><strong>Calibrate with one reference ticket.</strong> Spend 60 seconds reviewing a completed 3-point or 5-point story so distributed teammates share the same scale.</li>
  <li><strong>Timebox every split vote.</strong> Start a 2-minute discussion timer after the reveal; if the ticket is still unclear, mark it as needing more information and move on.</li>
  <li><strong>End with a shareable recap.</strong> Copy the read-only recap link into Slack or Teams so absent teammates see the agreed estimates without rewatching a recording.</li>
</ol>
<h2>Across time zones</h2>
<p>With <a class="link" href="/async-planning-poker/">async planning poker</a>, everyone votes on the tickets before the meeting; the votes stay hidden until the reveal. The call then only covers the tickets the team disagrees on.</p>

<h2>Inside the tools you already use</h2>
<p>Start a room from Slack with <code>/poker</code>, or add it as a tab to a Microsoft Teams meeting. See the <a class="link" href="/integrations/">integrations</a>.</p>
""",
        "faq": [
            ("How long should a remote planning poker session last?", "Keep live remote sessions under 45 minutes. If you have more than 12 tickets, use async voting or magic estimation before the call."),
            ("How do we stop remote teammates from staying silent?", "Turn on outlier notes so the lowest and highest voters explain their card in one line right after the reveal, without needing to talk over louder colleagues."),
        ],
    },
    "sr": {
        "title": "Planning poker za timove na daljinu",
        "metaTitle": "Remote planning poker za agilne timove | Open Planning Poker",
        "nav": "Timovi na daljinu",
        "description": "Planning poker za timove na daljinu i hibridne timove: jedan link, tajni glasovi, tajmer, asinhrono glasanje kroz vremenske zone, Slack i Teams.",
        "lead": "Procena na daljinu ne uspeva kad ljudi pričaju jedni preko drugih ili čekaju najglasnijeg. Zajednička soba sa skrivenim kartama čuva iskreno prvo mišljenje svakog, gde god da sedi.",
        "body": f"""
<h2>Šta treba sesiji na daljinu</h2>
<ul>
  <li><strong>Jedan link, bez naloga.</strong> Ljudi ulaze iz chata sastanka za par sekundi, sa laptopa ili telefona.</li>
  <li><strong>Tajni glasovi i jedno otkrivanje.</strong> Niko se ne vezuje za prvi broj izgovoren naglas.</li>
  <li><strong>Zajednički tajmer.</strong> Diskusija posle podeljenog glasanja ostaje kratka.</li>
  <li><strong>Beleške najnižeg i najvišeg glasa.</strong> Tihi ljudi budu saslušani a da ne moraju da prekidaju.</li>
</ul>
{picture('voting', 'Igrači glasaju tajno uz zajednički tajmer')}
<h2>Brza ček-lista za remote sesiju</h2>
<ol>
  <li><strong>Uvezi tikete pre poziva.</strong> Učitaj kandidate iz Jire, GitHuba, Lineara, Azure DevOpsa ili CSV-a da niko ne čeka ručno kucanje tokom sastanka.</li>
  <li><strong>Uskladi skalu jednim referentnim tiketom.</strong> Podsetite se jednog završenog tiketa od 3 ili 5 poena da svi na pozivu dele isto merilo.</li>
  <li><strong>Ograniči raspravu tajmerom.</strong> Pokreni tajmer od 2 minuta posle otkrivanja; ako je tiket i dalje nejasan, označi da treba više informacija i pređi na sledeći.</li>
  <li><strong>Završi deljenjem rezimea.</strong> Nalepi link do rezimea u Slack ili Teams da kolege koje nisu bile na pozivu odmah vide dogovorene procene.</li>
</ol>
<h2>Kroz vremenske zone</h2>
<p>Uz <a class="link" href="/sr/async-planning-poker/">asinhroni planning poker</a> svi glasaju o tiketima pre sastanka; glasovi ostaju skriveni do otkrivanja. Poziv onda pokriva samo tikete oko kojih se tim ne slaže.</p>

<h2>U alatima koje već koristiš</h2>
<p>Pokreni sobu iz Slacka komandom <code>/poker</code> ili je dodaj kao tab u Microsoft Teams sastanak. Pogledaj <a class="link" href="/sr/integrations/">integracije</a>.</p>
""",
        "faq": [
            ("Koliko treba da traje remote planning poker sesija?", "Drži live sesije ispod 45 minuta. Ako imaš više od 12 tiketa, iskoristi asinhrono glasanje ili magičnu procenu pre poziva."),
            ("Kako uključiti tiše članove tima na pozivu?", "Uključi beleške krajnjih glasova kako bi najniži i najviši glas u jednom redu objasnili svoju kartu bez potrebe da prekidaju glasnije kolege."),
        ],
    },
    "de": {
        "title": "Planning Poker für Remote-Teams",
        "metaTitle": "Remote Planning Poker für agile Teams | Open Planning Poker",
        "nav": "Remote-Teams",
        "description": "Planning Poker für Remote- und Hybrid-Teams: ein Link, geheime Stimmen, Timer, asynchrones Abstimmen über Zeitzonen, Slack und Teams.",
        "lead": "Remote-Schätzungen scheitern, wenn alle durcheinanderreden oder auf die lauteste Stimme warten. Ein gemeinsamer Raum mit verdeckten Karten hält die erste Meinung aller ehrlich, egal wo sie sitzen.",
        "body": f"""
<h2>Was eine Remote-Sitzung braucht</h2>
<ul>
  <li><strong>Ein Link, keine Konten.</strong> Man tritt in Sekunden aus dem Meeting-Chat bei, am Laptop oder am Handy.</li>
  <li><strong>Geheime Stimmen und ein Aufdecken.</strong> Niemand richtet sich nach der ersten laut genannten Zahl.</li>
  <li><strong>Ein gemeinsamer Timer.</strong> Die Diskussion nach einer geteilten Abstimmung bleibt kurz.</li>
  <li><strong>Notizen der niedrigsten und höchsten Stimme.</strong> Stille Leute werden gehört, ohne unterbrechen zu müssen.</li>
</ul>
{picture('voting', 'Spieler stimmen geheim mit einem gemeinsamen Timer ab')}
<h2>Checkliste für Remote-Sitzungen</h2>
<ol>
  <li><strong>Tickets vor dem Call importieren.</strong> Lade die Kandidaten aus Jira, GitHub, Linear, Azure DevOps oder CSV, damit niemand beim Tippen zuschaut.</li>
  <li><strong>Mit einem Referenz-Ticket kalibrieren.</strong> Erinnert euch kurz an ein erledigtes 3er- oder 5er-Ticket, damit alle dieselbe Skala im Kopf haben.</li>
  <li><strong>Jede Diskussion zeitlich begrenzen.</strong> Starte nach dem Aufdecken einen 2-Minuten-Timer; bleibt das Ticket unklar, markiere es als „braucht mehr Informationen“ und mach weiter.</li>
  <li><strong>Mit einem Rückblick-Link abschließen.</strong> Teile den schreibgeschützten Link in Slack oder Teams, damit abwesende Kollegen die Schätzungen sofort sehen.</li>
</ol>
<h2>Über Zeitzonen hinweg</h2>
<p>Mit <a class="link" href="/de/async-planning-poker/">asynchronem Planning Poker</a> stimmen alle vor dem Meeting über die Tickets ab; die Stimmen bleiben bis zum Aufdecken verborgen. Im Call geht es dann nur um die Tickets, bei denen das Team uneinig ist.</p>

<h2>In den Tools, die ihr schon nutzt</h2>
<p>Starte einen Raum in Slack mit <code>/poker</code> oder füge ihn als Tab in ein Microsoft-Teams-Meeting ein. Siehe <a class="link" href="/de/integrations/">Integrationen</a>.</p>
""",
        "faq": [
            ("Wie lange sollte eine Remote-Planning-Poker-Sitzung dauern?", "Halte Live-Sitzungen unter 45 Minuten. Bei mehr als 12 Tickets helfen asynchrones Abstimmen oder Magic Estimation vor dem Call."),
            ("Wie werden ruhigere Teammitglieder im Call gehört?", "Schalte Ausreißer-Notizen ein: Die niedrigste und höchste Stimme schreiben nach dem Aufdecken eine kurze Begründung, ohne lautere Kollegen unterbrechen zu müssen."),
        ],
    },
}

PAGES["scrum-estimation-for-beginners"] = {
    "kind": "Article",
    "date": "2026-12-18",
    "en": {
        "title": "Story point estimation for Scrum beginners",
        "metaTitle": "Scrum Estimation for Beginners | Open Planning Poker",
        "nav": "Scrum for beginners",
        "description": "New to Scrum estimation? Learn what story points are, how a first planning poker session works step by step, and common beginner mistakes to avoid.",
        "lead": "Story points measure how big a piece of work is compared with other work, not how many hours it takes. Planning poker is the simplest way for a new team to agree on them.",
        "body": f"""
<h2>What a story point actually combines</h2>
<p>Beginners often assume story points are just disguised days. In reality, a story point packs three things into one relative size:</p>
<ul>
  <li><strong>Effort:</strong> How much work there is to build, test and review.</li>
  <li><strong>Complexity:</strong> How tricky the logic, edge cases or architecture are.</li>
  <li><strong>Uncertainty:</strong> What could surprise us once we open the code or call an external service.</li>
</ul>
<p>A repetitive task with ten form fields might have low complexity but medium effort (say, a <strong>3</strong>). A five-line change inside legacy billing logic might have tiny typing effort yet high risk — also a <strong>3</strong> or <strong>5</strong>. See <a class="link" href="/story-points-vs-hours/">story points vs hours</a> for a full comparison.</p>

<h2>Your first planning poker session in five steps</h2>
<ol>
  <li><strong>Pick two reference tickets</strong> from work your team recently finished: a small, clean task as a <strong>2</strong>, and a multi-layer task as a <strong>5</strong>.</li>
  <li><strong>Read the next ticket</strong> out loud; answer questions about what "done" means, not how many hours it will take.</li>
  <li><strong>Everyone votes in secret</strong> using a <a class="link" href="/fibonacci-agile-estimation/">Fibonacci deck</a> (1, 2, 3, 5, 8, 13): is it smaller, similar, or bigger than your reference tickets?</li>
  <li><strong>Reveal together.</strong> If cards split wide (for example 2 and 8), ask only the lowest and highest voters to explain in one minute each.</li>
  <li><strong>Vote again once</strong>, pick the agreed card and move on. Never spend ten minutes chasing perfection on one ticket.</li>
</ol>
{picture('voting', 'A Scrum team voting in secret during their first planning poker session')}

<h2>What the special cards mean (? and 0)</h2>
<ul>
  <li><strong>? (question mark):</strong> "We do not know enough to size this yet." Park the ticket for <a class="link" href="/agile-backlog-refinement/">backlog refinement</a> instead of guessing.</li>
  <li><strong>0:</strong> Trivial change or already done.</li>
  <li><strong>13 or higher:</strong> Too big for one sprint — split the story into smaller pieces first.</li>
</ul>

<h2>Three mistakes new Scrum teams make</h2>
<ul>
  <li><strong>Translating points back into hours ("1 point = 4 hours").</strong> That brings back anchoring and personal speed differences.</li>
  <li><strong>Panicking in Sprint 1.</strong> Your first sprint calibrates the scale; <a class="link" href="/velocity-calculator/">sprint velocity</a> becomes useful after three completed sprints.</li>
  <li><strong>Comparing velocity across teams.</strong> Team A's 30 points and Team B's 50 points use different reference tickets and cannot be compared.</li>
</ul>
<p>Next, read <a class="link" href="/what-is-planning-poker/">what planning poker is</a> and <a class="link" href="/how-to-run-planning-poker/">how to run a session</a>, or pick a deck with the <a class="link" href="/story-point-scales/">story point scales</a> tool.</p>
""",
        "faq": [
            ("Who votes during Scrum estimation?", "Everyone who does the work to deliver the increment — developers, QA, mobile, data or designers on the team. The Product Owner clarifies scope, and managers observe without voting."),
            ("What if our first sprint estimates turn out wrong?", "That is normal. Do not go back and rewrite estimates mid-sprint; finish what you can, count completed points only, and use that real velocity to plan Sprint 2 better."),
            ("Which card deck should a beginner team start with?", "Start with standard Fibonacci (0, ½, 1, 2, 3, 5, 8, 13, ?). If numbers trigger hour-counting habits, run two sprints with T-shirt sizes (XS–XL) first."),
        ],
    },
    "sr": {
        "title": "Procena u story poenima za Scrum početnike",
        "metaTitle": "Scrum procena za početnike | Open Planning Poker",
        "nav": "Scrum za početnike",
        "description": "Nov si u Scrum procenama? Saznaj šta su story poeni, kako izgleda prva planning poker sesija u 5 koraka i koje greške prave novi timovi.",
        "lead": "Story poeni mere koliko je neki posao velik u poređenju sa drugim poslom, a ne koliko sati traje. Planning poker je najjednostavniji način da se nov tim dogovori oko njih.",
        "body": f"""
<h2>Šta sve ulazi u jedan story poen</h2>
<p>Početnici često misle da su story poeni samo prerušeni radni dani. U praksi jedan broj spaja tri stvari:</p>
<ul>
  <li><strong>Obim rada (effort):</strong> Koliko posla ima oko razvoja, testiranja i pregleda koda.</li>
  <li><strong>Složenost:</strong> Koliko su zahtevni logika, arhitektura i granični slučajevi.</li>
  <li><strong>Neizvesnost:</strong> Šta može da nas iznenadi kad otvorimo stari kod ili eksterni servis.</li>
</ul>
<p>Zadatak sa deset sličnih polja na formi ima malu složenost, ali srednji obim (npr. <strong>3</strong>). Izmena od pet linija u starom sistemu naplate nosi mali obim kucanja, ali visok rizik — pa je isto <strong>3</strong> ili <strong>5</strong>. Detaljnije u vodiču <a class="link" href="/sr/story-points-vs-hours/">story poeni ili sati</a>.</p>

<h2>Prva planning poker sesija u pet koraka</h2>
<ol>
  <li><strong>Izaberite dva referentna tiketa</strong> iz nedavno završenog posla: mali i čist zadatak nazovite <strong>2</strong>, a srednji zadatak <strong>5</strong>.</li>
  <li><strong>Pročitajte sledeći tiket</strong> naglas i razjasnite šta znači „urađeno“, bez licitiranja sati.</li>
  <li><strong>Svi glasaju tajno</strong> pomoću <a class="link" href="/sr/fibonacci-agile-estimation/">Fibonači špila</a> (1, 2, 3, 5, 8, 13): da li je manji, sličan ili veći od referenci?</li>
  <li><strong>Otkrijte karte zajedno.</strong> Kod velikog raspona (npr. 2 i 8), samo najniži i najviši glas imaju po minut da objasne šta vide.</li>
  <li><strong>Glasajte još jednom</strong>, zabeležite kartu oko koje se većina slaže i pređite na sledeći tiket.</li>
</ol>
{picture('voting', 'Scrum tim tajno glasa na svojoj prvoj planning poker sesiji')}

<h2>Čemu služe posebne karte (? i 0)</h2>
<ul>
  <li><strong>? (upitnik):</strong> „Nemamo dovoljno informacija za procenu.“ Odložite tiket za naredni <a class="link" href="/sr/agile-backlog-refinement/">backlog refinement</a> umesto da nagađate.</li>
  <li><strong>0:</strong> Zadatak je trivijalan ili već urađen.</li>
  <li><strong>13 ili više:</strong> Preveliko za jedan sprint — prvo podelite priču na manje delove.</li>
</ul>

<h2>Tri česte greške novih Scrum timova</h2>
<ul>
  <li><strong>Pretvaranje poena nazad u sate („1 poen = 4 sata“).</strong> Time vraćaš sidrenje i razlike u brzini pojedinaca.</li>
  <li><strong>Briga zbog promašaja u prvom sprintu.</strong> Prvi sprint služi za uigravanje skale; <a class="link" href="/sr/velocity-calculator/">brzina sprinta</a> postaje pouzdana posle tri završena sprinta.</li>
  <li><strong>Poređenje brzine između timova.</strong> Svaki tim ima sopstvene referentne tikete, pa 30 poena jednog tima nije uporedivo sa 50 poena drugog.</li>
</ul>
<p>Dalje pročitaj <a class="link" href="/sr/what-is-planning-poker/">šta je planning poker</a> i <a class="link" href="/sr/how-to-run-planning-poker/">kako voditi sesiju</a>, ili uporedi špilove kroz <a class="link" href="/sr/story-point-scales/">skale story poena</a>.</p>
""",
        "faq": [
            ("Ko glasa tokom Scrum procene?", "Svi koji grade i testiraju proizvod — developeri, QA, dizajneri. Product Owner pojašnjava zahteve, dok menadžeri mogu da prate kao posmatrači bez glasanja."),
            ("Šta ako u prvom sprintu pogrešno procenimo tikete?", "To je potpuno normalno. Ne menjajte procene usred sprinta; saberite samo završene poene na kraju i iskoristite tu stvarnu brzinu za planiranje drugog sprinta."),
            ("Koji špil karata je najbolji za početnike?", "Krenite sa standardnim Fibonačijem (0, ½, 1, 2, 3, 5, 8, 13, ?). Ako brojevi podstiču preračunavanje u sate, odradite prva dva sprinta sa veličinama majica (XS–XL)."),
        ],
    },
    "de": {
        "title": "Story-Point-Schätzung für Scrum-Einsteiger",
        "metaTitle": "Scrum-Schätzung für Einsteiger | Open Planning Poker",
        "nav": "Scrum für Einsteiger",
        "description": "Neu beim Schätzen in Scrum? Was Story Points messen, wie die erste Planning-Poker-Runde in 5 Schritten läuft und typische Einsteigerfehler.",
        "lead": "Story Points messen, wie groß eine Arbeit im Vergleich zu anderer Arbeit ist, nicht wie viele Stunden sie dauert. Planning Poker ist der einfachste Weg, damit sich ein neues Team darauf einigt.",
        "body": f"""
<h2>Was in einem Story Point steckt</h2>
<p>Einsteiger halten Story Points oft für versteckte Arbeitstage. Tatsächlich bündelt ein Story Point drei Faktoren in einer relativen Größe:</p>
<ul>
  <li><strong>Aufwand:</strong> Wie viel Arbeit in Umsetzung, Tests und Code-Review steckt.</li>
  <li><strong>Komplexität:</strong> Wie knifflig Logik, Architektur oder Sonderfälle sind.</li>
  <li><strong>Unsicherheit:</strong> Welche Überraschungen in Altcode oder fremden Schnittstellen lauern können.</li>
</ul>
<p>Zehn einfache Formularfelder haben wenig Komplexität, aber mittleren Aufwand (etwa eine <strong>3</strong>). Fünf Zeilen im alten Abrechnungskern haben wenig Tipparbeit, aber hohes Risiko — ebenfalls eine <strong>3</strong> oder <strong>5</strong>. Mehr dazu unter <a class="link" href="/de/story-points-vs-hours/">Story Points vs. Stunden</a>.</p>

<h2>Die erste Sitzung in fünf Schritten</h2>
<ol>
  <li><strong>Zwei Referenz-Tickets wählen:</strong> Nehmt aus erledigter Arbeit eine kleine klare Aufgabe als <strong>2</strong> und eine mittlere Querschnittsaufgabe als <strong>5</strong>.</li>
  <li><strong>Nächstes Ticket vorlesen:</strong> Klärt, was „fertig“ bedeutet — ohne über Stunden zu verhandeln.</li>
  <li><strong>Geheim abstimmen:</strong> Mit einem <a class="link" href="/de/fibonacci-agile-estimation/">Fibonacci-Deck</a> (1, 2, 3, 5, 8, 13) vergleicht jeder das Ticket mit den Referenzen.</li>
  <li><strong>Gemeinsam aufdecken:</strong> Liegen Karten weit auseinander (z. B. 2 und 8), sprechen nur die niedrigste und höchste Stimme je eine Minute.</li>
  <li><strong>Einmal neu abstimmen</strong>, Karte festlegen und weitergehen.</li>
</ol>
{picture('voting', 'Ein Scrum-Team stimmt in seiner ersten Planning-Poker-Sitzung geheim ab')}

<h2>Was die Sonderkarten (? und 0) bedeuten</h2>
<ul>
  <li><strong>? (Fragezeichen):</strong> „Uns fehlen Infos zum Schätzen.“ Ticket fürs nächste <a class="link" href="/de/agile-backlog-refinement/">Backlog Refinement</a> zurückstellen statt raten.</li>
  <li><strong>0:</strong> Trivial oder bereits erledigt.</li>
  <li><strong>13 oder höher:</strong> Zu groß für einen Sprint — Story vorher kleiner schneiden.</li>
</ul>

<h2>Drei typische Fehler neuer Scrum-Teams</h2>
<ul>
  <li><strong>Punkte wieder in Stunden umrechnen („1 Point = 4 Stunden“).</strong> Das holt Ankereffekte sofort zurück.</li>
  <li><strong>Nervosität im ersten Sprint.</strong> Sprint 1 kalibriert die Skala; die <a class="link" href="/de/velocity-calculator/">Sprint-Velocity</a> pendelt sich nach drei Sprints ein.</li>
  <li><strong>Velocity zwischen Teams vergleichen.</strong> Jedes Team hat eigene Referenz-Tickets; Punktzahlen verschiedener Teams sind nicht vergleichbar.</li>
</ul>
<p>Lies weiter unter <a class="link" href="/de/what-is-planning-poker/">Was ist Planning Poker?</a> und <a class="link" href="/de/how-to-run-planning-poker/">Sitzung leiten</a> oder teste das <a class="link" href="/de/story-point-scales/">Story-Point-Skalen-Tool</a>.</p>
""",
        "faq": [
            ("Wer stimmt beim Schätzen in Scrum mit ab?", "Alle, die an Umsetzung und Prüfung arbeiten — Entwicklung, QA, Design. Der Product Owner klärt Fragen; Führungskräfte können als Beobachter ohne Stimmrecht teilnehmen."),
            ("Was, wenn unsere Schätzungen im ersten Sprint danebenliegen?", "Völlig normal. Ändert Schätzungen nicht mitten im Sprint; zählt am Ende nur fertiggestellte Punkte und nutzt diese reale Velocity für Sprint 2."),
            ("Mit welchem Kartendeck sollten Einsteiger starten?", "Standard-Fibonacci (0, ½, 1, 2, 3, 5, 8, 13, ?) ist der bewährte Start. Falls Zahlen sofort in Stunden umgerechnet werden, helfen anfangs T-Shirt-Größen (XS–XL)."),
        ],
    },
}

PAGES["magic-estimation"] = {
    "kind": "Article",
    "date": "2026-12-18",
    "en": {
        "title": "Magic estimation: size a long backlog in minutes",
        "metaTitle": "Magic Estimation (Silent Sorting) | Open Planning Poker",
        "nav": "Magic estimation",
        "description": "Size 50+ backlog items in 15 minutes with magic estimation (silent relative sorting): drag tickets onto card columns and vote only on disputed ones.",
        "lead": "Standard planning poker takes two to three minutes per ticket. With fifty unestimated backlog items, that eats a whole afternoon. Magic estimation sorts the entire list in silence first and saves live discussion exclusively for the tickets where teammates disagree.",
        "body": f"""
<h2>How magic estimation works on the sorting board</h2>
<ol>
  <li><strong>Open the sorting board:</strong> The host switches the room into sorting mode — one column per card in your chosen <a class="link" href="/fibonacci-agile-estimation/">Fibonacci</a> or T-shirt deck, with any pinned reference tickets visible at the top.</li>
  <li><strong>Place and move tickets in complete silence:</strong> Every player grabs unestimated tickets and drags them onto the card column they think fits. Anyone may move a ticket that someone else already placed if they see hidden risk or think it is smaller.</li>
  <li><strong>Automatic dispute detection:</strong> Whenever a ticket is moved <strong>three times</strong> — or moved between columns by different players — Open Planning Poker automatically flags it for discussion so silent tug-of-war never loops forever.</li>
  <li><strong>Lock consensus &amp; vote on outliers:</strong> In one click, the host locks every undisputed column as final estimates and sends only the flagged tickets into a focused planning poker round.</li>
</ol>
{picture('room', 'Planning poker room after sorting and locking agreed backlog estimates')}

<h2>Rules that keep a 50-ticket session under 20 minutes</h2>
<ul>
  <li><strong>Strict silence during pass one (5–8 minutes):</strong> No explaining while dragging. Moving a card <em>is</em> the signal that people read the scope differently.</li>
  <li><strong>Pin at least two reference tickets first:</strong> Agree on a concrete <strong>2</strong> and <strong>5</strong> before starting the clock so every column has an anchor.</li>
  <li><strong>Do not debate 13s vs. 20s for long:</strong> Both mean the item needs splitting during <a class="link" href="/agile-backlog-refinement/">backlog refinement</a> before entering a sprint.</li>
</ul>

<h2>When to use magic estimation vs. classic planning poker</h2>
<ul>
  <li><strong>Use magic estimation for:</strong> Kickoff backlogs on new projects, quarterly roadmap sizing, neglected backlogs with 30–100 items, or release forecasting with the <a class="link" href="/velocity-calculator/">velocity calculator</a>.</li>
  <li><strong>Use classic planning poker for:</strong> Weekly refinement of the 8–12 stories about to enter the next sprint, where acceptance criteria and edge cases need thorough conversation.</li>
</ul>
<p>Every estimate locked on the sorting board counts in team velocity and reports just like voted tickets, and saves straight back to <a class="link" href="/planning-poker-for-jira/">Jira</a>, <a class="link" href="/planning-poker-for-github/">GitHub</a>, <a class="link" href="/planning-poker-for-linear/">Linear</a> or <a class="link" href="/planning-poker-for-azure-devops/">Azure DevOps</a>.</p>
""",
        "faq": [
            ("How many tickets can a team size in one magic estimation session?", "A team of 4 to 8 people typically sorts 40 to 70 tickets in 15 to 25 minutes, with around 15–20% of tickets flagged for a short follow-up vote."),
            ("Why is silence required during the sorting phase?", "Talking during sorting re-introduces anchoring by the loudest or most senior voice and slows throughput down to ticket-by-ticket speed."),
            ("Can remote teams run magic estimation effectively?", "Yes. A real-time shared board works even better remotely than physical wall cards because everyone can drag simultaneously without crowding around a whiteboard."),
        ],
    },
    "sr": {
        "title": "Magična procena: rasporedi dugačak backlog za par minuta",
        "metaTitle": "Magična procena backloga | Open Planning Poker",
        "nav": "Magična procena",
        "description": "Proceni 50+ tiketa za 15 minuta uz magičnu procenu (tiho relativno sortiranje): prevuci tikete po kolonama karata i glasaj samo o spornim.",
        "lead": "Klasičan planning poker traje dva-tri minuta po tiketu. Sa pedeset neprocenjenih stavki to pojede celo popodne. Magična procena prvo u tišini rasporedi ceo spisak, a razgovor sačuva isključivo za tikete oko kojih se tim ne slaže.",
        "body": f"""
<h2>Kako radi magična procena na tabli za sortiranje</h2>
<ol>
  <li><strong>Otvori tablu za sortiranje:</strong> Host prebacuje sobu u režim sortiranja — po jedna kolona za svaku kartu iz <a class="link" href="/sr/fibonacci-agile-estimation/">Fibonači</a> ili T-shirt špila, uz prikazane referentne tikete na vrhu.</li>
  <li><strong>Prevlačite tikete u potpunoj tišini:</strong> Svi igrači istovremeno uzimaju neprocenjene tikete i stavljaju ih u kolonu za koju misle da odgovara. Svako sme da premesti tiket u drugu kolonu ako vidi skriveni rizik ili misli da je manji.</li>
  <li><strong>Automatsko prepoznavanje spornih tiketa:</strong> Čim se neki tiket pomeri <strong>tri puta</strong> između kolona, Open Planning Poker ga automatski obeležava za razgovor kako se tiho premeštanje ne bi vrtelo ukrug.</li>
  <li><strong>Sačuvaj čiste kolone i glasaj samo za sporne:</strong> Jednim klikom host pretvara neosporne kolone u konačne procene, a obeležene tikete šalje na kratko glasanje.</li>
</ol>
{picture('room', 'Soba za planning poker sa dogovorenim procenama posle sortiranja')}

<h2>Pravila koja drže sesiju od 50 tiketa ispod 20 minuta</h2>
<ul>
  <li><strong>Potpuna tišina u prvom prolazu (5–8 minuta):</strong> Nema objašnjavanja dok traje prevlačenje. Samo pomeranje kartice je signal da dvoje ljudi različito čitaju obim posla.</li>
  <li><strong>Zakačite bar dva referentna tiketa pre starta:</strong> Dogovorite čistu <strong>2</strong> i <strong>5</strong> pre početka da svaka kolona ima jasno sidro.</li>
  <li><strong>Ne trošite vreme na 13 protiv 20:</strong> Obe karte znače da priču treba podeliti na narednom <a class="link" href="/sr/agile-backlog-refinement/">backlog refinementu</a>.</li>
</ul>

<h2>Kada koristiti magičnu procenu, a kada klasičan planning poker</h2>
<ul>
  <li><strong>Magična procena je idealna za:</strong> Početni backlog novog projekta, kvartalno planiranje, zapušten backlog od 30–100 stavki ili prognozu uz <a class="link" href="/sr/velocity-calculator/">kalkulator brzine</a>.</li>
  <li><strong>Klasičan planning poker je bolji za:</strong> Nedeljnu pripremu 8–12 priča za naredni sprint, gde detalji i kriterijumi prihvatanja traže razgovor.</li>
</ul>
<p>Sve procene sa table za sortiranje ulaze u brzinu tima i izveštaje isto kao i izglasane, i čuvaju se nazad u <a class="link" href="/sr/planning-poker-for-jira/">Jiru</a>, <a class="link" href="/sr/planning-poker-for-github/">GitHub</a>, <a class="link" href="/sr/planning-poker-for-linear/">Linear</a> ili <a class="link" href="/sr/planning-poker-for-azure-devops/">Azure DevOps</a>.</p>
""",
        "faq": [
            ("Koliko tiketa tim može da proceni u jednoj sesiji magične procene?", "Tim od 4 do 8 ljudi obično rasporedi 40 do 70 tiketa za 15 do 25 minuta, pri čemu oko 15–20% tiketa ode na kratku diskusiju i glasanje."),
            ("Zašto je tišina obavezna tokom sortiranja?", "Razgovor tokom sortiranja odmah vraća sidrenje oko najglasnijeg člana i usporava tempo na brzinu pojedinačnog glasanja."),
            ("Da li magična procena dobro radi za remote timove?", "Da, čak i bolje nego fizičke kartice na zidu, jer svi učesnici mogu istovremeno da prevlače tikete bez gužve ispred table."),
        ],
    },
    "de": {
        "title": "Magic Estimation: ein langes Backlog in Minuten schätzen",
        "metaTitle": "Magic Estimation fürs Backlog | Open Planning Poker",
        "nav": "Magic Estimation",
        "description": "50+ Backlog-Tickets in 15 Minuten schätzen mit Magic Estimation (stilles Sortieren): auf Kartenspalten ziehen und nur über strittige abstimmen.",
        "lead": "Klassisches Planning Poker dauert zwei bis drei Minuten pro Ticket. Bei fünfzig offenen Einträgen kostet das einen halben Tag. Magic Estimation sortiert die gesamte Liste zuerst still vor und hebt sich Gespräche nur für strittige Tickets auf.",
        "body": f"""
<h2>So läuft Magic Estimation auf dem Sortier-Board</h2>
<ol>
  <li><strong>Sortier-Board öffnen:</strong> Der Host wechselt in den Sortiermodus — eine Spalte pro Karte eures <a class="link" href="/de/fibonacci-agile-estimation/">Fibonacci-</a> oder T-Shirt-Decks, mit angepinnten Referenz-Tickets am Spaltenkopf.</li>
  <li><strong>Tickets komplett still einordnen:</strong> Alle ziehen gleichzeitig ungeschätzte Tickets auf die passende Spalte. Jede Person darf auch bereits abgelegte Tickets verschieben, wenn sie versteckte Risiken erkennt.</li>
  <li><strong>Automatische Konflikterkennung:</strong> Wird ein Ticket <strong>dreimal</strong> verschoben, markiert Open Planning Poker es automatisch für eine Besprechung — stilles Hin-und-Her endet sofort.</li>
  <li><strong>Konsens übernehmen &amp; Ausreißer abstimmen:</strong> Mit einem Klick übernimmt der Host alle unstrittigen Spalten als feste Schätzung und schickt nur die markierten Tickets ins reguläre Voting.</li>
</ol>
{picture('room', 'Planning-Poker-Raum mit übernommenen Schätzungen nach dem Sortieren')}

<h2>Drei Regeln für 50 Tickets in unter 20 Minuten</h2>
<ul>
  <li><strong>Konsequente Stille in Runde eins (5–8 Minuten):</strong> Keine Erklärungen beim Ziehen. Das Verschieben selbst zeigt bereits, wo Sichtweisen abweichen.</li>
  <li><strong>Vorab zwei Referenz-Tickets festlegen:</strong> Einigt euch auf eine klare <strong>2</strong> und <strong>5</strong>, damit jede Spalte einen Maßstab hat.</li>
  <li><strong>Nicht über 13 gegen 20 streiten:</strong> Beide Karten heißen, dass das Ticket im <a class="link" href="/de/agile-backlog-refinement/">Backlog Refinement</a> noch geteilt werden muss.</li>
</ul>

<h2>Wann Magic Estimation und wann klassisches Planning Poker?</h2>
<ul>
  <li><strong>Magic Estimation nutzen für:</strong> Projektstarts, Quartals-Roadmaps, gewachsene Backlogs mit 30–100 Einträgen oder Prognosen mit dem <a class="link" href="/de/velocity-calculator/">Velocity-Rechner</a>.</li>
  <li><strong>Klassisches Planning Poker nutzen für:</strong> Die 8–12 Kandidaten des nächsten Sprints, bei denen Details und Akzeptanzkriterien zählen.</li>
</ul>
<p>Alle übernommenen Werte fließen normal in Velocity und Berichte ein und lassen sich gesammelt nach <a class="link" href="/de/planning-poker-for-jira/">Jira</a>, <a class="link" href="/de/planning-poker-for-github/">GitHub</a>, <a class="link" href="/de/planning-poker-for-linear/">Linear</a> oder <a class="link" href="/de/planning-poker-for-azure-devops/">Azure DevOps</a> speichern.</p>
""",
        "faq": [
            ("Wie viele Tickets schafft ein Team in einer Runde Magic Estimation?", "Ein Team aus 4 bis 8 Personen sortiert meist 40 bis 70 Tickets in 15 bis 25 Minuten; rund 15–20 % werden anschließend kurz besprochen."),
            ("Warum darf beim Sortieren nicht gesprochen werden?", "Gespräche während des Ziehens erzeugen sofort wieder Ankereffekte und bremsen das Tempo auf Einzelabstimmungen herunter."),
            ("Eignet sich Magic Estimation für Remote-Teams?", "Ja, online funktioniert es oft sogar flüssiger als an einer physischen Wand, weil alle gleichzeitig Karten bewegen können."),
        ],
    },
}

PAGES["sprint-planning-tool"] = {
    "kind": "Article",
    "date": "2026-12-18",
    "en": {
        "title": "Free sprint planning tool: capacity, budget and the plan",
        "metaTitle": "Free Sprint Planning Tool | Open Planning Poker",
        "nav": "Sprint planning",
        "description": "Plan sprints from real team numbers: member availability, point budget from past velocity, ticket selection and one-click Jira sprint sync.",
        "lead": "Most overcommitted sprints fail on day one because the team planned against last month's best velocity while ignoring vacations, holidays and on-call days. Capacity-adjusted budgeting keeps sprint commitments realistic.",
        "body": f"""
<h2>From estimates to a realistic sprint plan</h2>
<ol>
  <li><strong>Size candidate stories ahead of time:</strong> Estimate upcoming work during <a class="link" href="/agile-backlog-refinement/">backlog refinement</a> using planning poker or <a class="link" href="/magic-estimation/">magic estimation</a>.</li>
  <li><strong>Enter real sprint availability:</strong> Set the sprint length (e.g. 10 working days) and each teammate's available days in half-day steps, subtracting PTO, public holidays and support rotations.</li>
  <li><strong>Get a data-backed point budget:</strong> When past sprints include person-days, the team room multiplies your historical <em>points per person-day</em> across the last three sprints by this sprint's available person-days (falling back to the 3-sprint rolling average otherwise).</li>
  <li><strong>Select stories against the live budget bar:</strong> Toggle candidate tickets into the plan while watching the capacity bar and min–max historical range. Copy the summary or push selected issues straight into an active or future <a class="link" href="/planning-poker-for-jira/">Jira sprint</a>.</li>
</ol>
<p>Want to test the math right now without creating a room? Try the standalone <a class="link" href="/velocity-calculator/">sprint velocity and capacity calculator</a>.</p>
{picture('new-game', 'Starting a sprint planning session with a chosen estimation deck')}

<h2>Why capacity-adjusted velocity beats a flat target</h2>
<p>Suppose your four-person team finished 24, 26 and 22 points over three full 40-person-day sprints (~0.60 points per person-day). Next sprint has a two-day holiday and one developer taking a week off, leaving 27 person-days. Committing to 24 points again guarantees spillover; adjusting for capacity suggests a realistic <strong>16 points</strong> before anyone feels pressured.</p>

<h2>Close the loop with sprint retrospectives</h2>
<p>At the end of the sprint, run the <a class="link" href="/blog/sprint-retros-in-the-team-room/">sprint retrospective in the exact same team room</a>: write cards in silence, group themes, dot-vote and assign action items — with planned vs. completed points, low-confidence tickets and re-vote counts visible right on the board. Open action items carry over automatically into the next sprint.</p>
""",
        "faq": [
            ("Why does the point budget look at the last three sprints instead of ten?", "Teams, codebases and domain familiarity change over a quarter. Using the most recent three sprints reflects how the current team performs today without stale history."),
            ("Should we fill 100% of the suggested point budget?", "Treat the budget as a ceiling, not a quota. Leaving a small buffer (10–15%) when a sprint involves unfamiliar integrations or heavy bug triage keeps delivery predictable."),
            ("Does the sprint planner require accounts for every team member?", "No. Team rooms work without email registration, and players join planning and retro sessions with a shared link."),
        ],
    },
    "sr": {
        "title": "Besplatan alat za planiranje sprinta: kapacitet, budžet i plan",
        "metaTitle": "Besplatan alat za planiranje sprinta | Open Planning Poker",
        "nav": "Planiranje sprinta",
        "description": "Planiraj sprint po stvarnim brojkama tima: dostupni dani, budžet poena iz brzine, izbor tiketa i prebacivanje u Jira sprint. Besplatno.",
        "lead": "Većina preopterećenih sprintova propadne već prvog dana jer tim planira prema najboljem prošlom sprintu, a zanemari odmore, praznike i dežurstva. Budžet prilagođen stvarnom kapacitetu čuva realan plan.",
        "body": f"""
<h2>Od procena do realnog plana sprinta</h2>
<ol>
  <li><strong>Procenite kandidate unapred:</strong> Ocenite tikete tokom <a class="link" href="/sr/agile-backlog-refinement/">backlog refinementa</a> kroz planning poker ili <a class="link" href="/sr/magic-estimation/">magičnu procenu</a>.</li>
  <li><strong>Unesite stvarnu dostupnost tima:</strong> Podesite dužinu sprinta (npr. 10 radnih dana) i dostupne dane svakog člana u koracima od pola dana, nakon oduzimanja odmora, praznika i dežurstava.</li>
  <li><strong>Dobijte budžet poena zasnovan na podacima:</strong> Kada prošli sprintovi imaju unete čovek-dane, timska soba množi ostvarene <em>poene po čovek-danu</em> iz poslednja tri sprinta sa dostupnim danima u novom sprintu (ili uzima prosek poslednja tri sprinta).</li>
  <li><strong>Izaberite tikete uz vizuelnu traku budžeta:</strong> Uključujte tikete u plan prateći popunjenost i istorijski raspon. Kopirajte plan kao tekst ili prebacite izabrane stavke direktno u <a class="link" href="/sr/planning-poker-for-jira/">Jira sprint</a>.</li>
</ol>
<p>Želiš odmah da isprobaš formulu bez otvaranja sobe? Otvori <a class="link" href="/sr/velocity-calculator/">kalkulator brzine i kapaciteta sprinta</a>.</p>
{picture('new-game', 'Početak sesije planiranja sprinta sa izabranim špilom')}

<h2>Zašto je kapacitet bolji od fiksnog cilja poena</h2>
<p>Ako četvoročlani tim u tri puna sprinta od po 40 čovek-dana završi 24, 26 i 22 poena (~0,60 poena po čovek-danu), a u sledećem sprintu zbog praznika i jednog odmora ima 27 čovek-dana, ponovno obećanje od 24 poena gotovo sigurno probija rok. Prilagođen budžet odmah predlaže realnih <strong>16 poena</strong>.</p>

<h2>Zatvorite krug retrospektivom u istoj sobi</h2>
<p>Na kraju sprinta vodite <a class="link" href="/sr/blog/sprint-retros-in-the-team-room/">retrospektivu u istoj timskoj sobi</a>: pišite kartice u tišini, grupišite, glasajte tačkicama i dodelite akcije — uz planirane i završene poene i nesigurne tikete na tabli. Otvorene akcije se automatski prenose u naredni sprint.</p>
""",
        "faq": [
            ("Zašto budžet gleda poslednja tri sprinta, a ne deset?", "Sastav tima i poznavanje domena se menjaju kroz kvartal. Poslednja tri sprinta najbolje oslikavaju kako današnji tim realno isporučuje."),
            ("Treba li uvek popuniti 100% predloženog budžeta poena?", "Budžet je gornja granica, a ne kvota. Kada sprint nosi nove integracije ili dosta nepoznanica, ostavite 10–15% rezerve."),
            ("Da li su potrebni nalozi za članove tima?", "Ne. Timske sobe rade bez registracije mejlom, a članovi ulaze na planiranje i retrospektivu preko zajedničkog linka."),
        ],
    },
    "de": {
        "title": "Kostenloses Tool für die Sprint-Planung: Kapazität, Budget und Plan",
        "metaTitle": "Kostenloses Sprint-Planungstool | Open Planning Poker",
        "nav": "Sprint-Planung",
        "description": "Plane Sprints mit echten Teamzahlen: verfügbare Tage, Punkte-Budget aus der Velocity, Ticketauswahl und Übergabe in einen Jira-Sprint.",
        "lead": "Überladene Sprints scheitern oft schon an Tag eins, weil mit der Bestmarke des Vormonats geplant wird — ohne Urlaub, Feiertage und Bereitschaft abzuziehen. Ein kapazitätsbasiertes Budget hält Sprint-Ziele realistisch.",
        "body": f"""
<h2>Von Schätzungen zum belastbaren Sprint-Plan</h2>
<ol>
  <li><strong>Kandidaten vorab schätzen:</strong> Bewertet anstehende Stories im <a class="link" href="/de/agile-backlog-refinement/">Backlog Refinement</a> per Planning Poker oder <a class="link" href="/de/magic-estimation/">Magic Estimation</a>.</li>
  <li><strong>Reale Verfügbarkeit eintragen:</strong> Sprint-Länge (z. B. 10 Arbeitstage) und verfügbare Tage pro Person in Halbtagsschritten angeben — abzüglich Urlaub, Feiertagen und Support-Diensten.</li>
  <li><strong>Datengetriebenes Punkte-Budget erhalten:</strong> Sind Personentage vorhanden, multipliziert der Team-Raum die <em>Punkte pro Personentag</em> der letzten drei Sprints mit der aktuellen Kapazität (sonst gilt der Drei-Sprint-Schnitt).</li>
  <li><strong>Stories entlang der Budget-Anzeige auswählen:</strong> Wählt passende Tickets innerhalb der historischen Spanne und kopiert den Plan oder schiebt die Auswahl direkt in einen <a class="link" href="/de/planning-poker-for-jira/">Jira-Sprint</a>.</li>
</ol>
<p>Formel sofort ohne Raum testen? Hier geht es zum <a class="link" href="/de/velocity-calculator/">Sprint-Velocity- und Kapazitätsrechner</a>.</p>
{picture('new-game', 'Start einer Sprint-Planung mit gewähltem Kartendeck')}

<h2>Warum Kapazitätsabgleich starre Punktziele schlägt</h2>
<p>Schafft ein Viererteam in drei vollen Sprints à 40 Personentagen 24, 26 und 22 Punkte (~0,60 Punkte pro Personentag) und hat im nächsten Sprint wegen Feiertagen und Urlaub nur 27 Personentage, führt eine 24-Punkte-Zusage fast sicher zu Restarbeiten. Das Kapazitätsbudget schlägt sofort realistische <strong>16 Punkte</strong> vor.</p>

<h2>Nach dem Sprint: Retrospektive im selben Raum</h2>
<p>Haltet die <a class="link" href="/de/blog/sprint-retros-in-the-team-room/">Sprint-Retrospektive direkt im selben Team-Raum</a>: still Karten schreiben, gruppieren, per Dot-Voting gewichten und Maßnahmen festhalten — mit allen Sprint-Zahlen auf dem Board. Offene Maßnahmen erscheinen automatisch in der nächsten Retro.</p>
""",
        "faq": [
            ("Warum nutzt das Budget nur die letzten drei Sprints statt zehn?", "Teams und Codebasis verändern sich. Die jüngsten drei Sprints bilden die aktuelle Lieferfähigkeit deutlich genauer ab als alte Quartalswerte."),
            ("Sollten wir das vorgeschlagene Punkte-Budget immer zu 100 % ausschöpfen?", "Versteht das Budget als Obergrenze, nicht als Pflichtquote. Bei neuen Technologien oder hoher Unsicherheit sorgen 10–15 % Puffer für verlässliche Sprints."),
            ("Brauchen Teammitglieder dafür Benutzerkonten?", "Nein. Team-Räume funktionieren ohne E-Mail-Registrierung; alle treten über einen geteilten Link bei."),
        ],
    },
}

# --- Comparison (OPP-180). Facts from each product's own pages, checked on CHECKED; "not stated" means its site does not say.

SOURCES = {
    "planitpoker": ["https://www.planitpoker.com/pricing", "https://www.planitpoker.com/"],
    "pointingpoker": ["https://www.pointingpoker.com/", "https://www.pointingpoker.com/About"],
    "parabol": ["https://www.parabol.co/pricing/", "https://www.parabol.co/agile/sprint-poker/", "https://github.com/ParabolInc/parabol"],
    "kollabe": ["https://kollabe.com/pricing", "https://kollabe.com/planning-poker"],
}
TOOLS = ["opp", "planitpoker", "pointingpoker", "parabol", "kollabe"]
TOOL_NAMES = {"opp": "Open Planning Poker", "planitpoker": "PlanITpoker", "pointingpoker": "Pointing Poker", "parabol": "Parabol", "kollabe": "Kollabe"}

COMPARE = {
    "en": {
        "na": "Not stated",
        "rows": [
            ("Free plan", ["Everything, no limits", "Up to 7 participants, unlimited rooms", "Free with ads, no paid plan", "Up to 2 teams, 10 meetings a month, 30 days of history", "10 members per room, 4 poker meetings a month, 7 days of history"]),
            ("Cheapest paid plan", ["None", "$20 a month", "None", "$8 per active user a month", "$12 per space a month"]),
            ("Source code", ["Open source (GPL-3.0)", None, None, "Public, Business Source License 1.1 (production use needs a commercial license)", None]),
            ("Self-hosting", ["Yes, free (Docker)", None, None, "On-premises on the Enterprise plan", None]),
            ("Issue trackers", ["Jira, GitHub, Linear, Azure DevOps, free", "Import from Jira XML or CSV files", "None listed", "Jira, GitHub, GitLab and more, free", "Jira, GitHub, Azure DevOps, Linear on paid plans"]),
            ("Async voting", ["Yes", None, None, None, "Yes"]),
            ("Backlog sorting / magic estimation", ["Yes, sorting board", "Reorder stories", None, None, "Reorder tickets in a game"]),
            ("Retrospectives", ["Yes, in the team room", "Separate product", "Yes", "Yes", "Yes, 4 a month on the free plan"]),
        ],
        "feature": "Feature", "checked": "Checked on {date} from each product's own pages. Tell us on GitHub if something changed.",
        "sources": "Sources",
    },
    "sr": {
        "na": "Nije navedeno",
        "rows": [
            ("Besplatan plan", ["Sve, bez ograničenja", "Do 7 učesnika, neograničeno soba", "Besplatno uz reklame, bez plaćenog plana", "Do 2 tima, 10 sastanaka mesečno, 30 dana istorije", "10 članova po sobi, 4 poker sastanka mesečno, 7 dana istorije"]),
            ("Najjeftiniji plaćeni plan", ["Nema", "20 $ mesečno", "Nema", "8 $ po aktivnom korisniku mesečno", "12 $ po prostoru mesečno"]),
            ("Izvorni kod", ["Otvoren kod (GPL-3.0)", None, None, "Javan, Business Source License 1.1 (produkcija traži komercijalnu licencu)", None]),
            ("Self-hosting", ["Da, besplatno (Docker)", None, None, "Na sopstvenim serverima u Enterprise planu", None]),
            ("Alati za tikete", ["Jira, GitHub, Linear, Azure DevOps, besplatno", "Uvoz iz Jira XML ili CSV fajlova", "Nisu navedeni", "Jira, GitHub, GitLab i drugi, besplatno", "Jira, GitHub, Azure DevOps, Linear u plaćenim planovima"]),
            ("Asinhrono glasanje", ["Da", None, None, None, "Da"]),
            ("Sortiranje backloga / magična procena", ["Da, tabla za sortiranje", "Promena redosleda priča", None, None, "Promena redosleda tiketa u igri"]),
            ("Retrospektive", ["Da, u timskoj sobi", "Poseban proizvod", "Da", "Da", "Da, 4 mesečno u besplatnom planu"]),
        ],
        "feature": "Mogućnost", "checked": "Provereno {date} na zvaničnim stranicama svakog proizvoda. Javi nam na GitHubu ako se nešto promenilo.",
        "sources": "Izvori",
    },
    "de": {
        "na": "Nicht angegeben",
        "rows": [
            ("Kostenloser Plan", ["Alles, ohne Grenzen", "Bis 7 Teilnehmende, unbegrenzt Räume", "Kostenlos mit Werbung, kein bezahlter Plan", "Bis 2 Teams, 10 Meetings im Monat, 30 Tage Verlauf", "10 Mitglieder pro Raum, 4 Poker-Meetings im Monat, 7 Tage Verlauf"]),
            ("Günstigster bezahlter Plan", ["Keiner", "20 $ im Monat", "Keiner", "8 $ pro aktivem Nutzer im Monat", "12 $ pro Space im Monat"]),
            ("Quellcode", ["Open Source (GPL-3.0)", None, None, "Öffentlich, Business Source License 1.1 (Produktion braucht eine kommerzielle Lizenz)", None]),
            ("Self-Hosting", ["Ja, kostenlos (Docker)", None, None, "On-Premises im Enterprise-Plan", None]),
            ("Issue-Tracker", ["Jira, GitHub, Linear, Azure DevOps, kostenlos", "Import aus Jira-XML- oder CSV-Dateien", "Keine genannt", "Jira, GitHub, GitLab und mehr, kostenlos", "Jira, GitHub, Azure DevOps, Linear in bezahlten Plänen"]),
            ("Asynchrones Abstimmen", ["Ja", None, None, None, "Ja"]),
            ("Backlog sortieren / Magic Estimation", ["Ja, Sortier-Board", "Stories umsortieren", None, None, "Tickets im Spiel umsortieren"]),
            ("Retrospektiven", ["Ja, im Team-Raum", "Eigenes Produkt", "Ja", "Ja", "Ja, 4 im Monat im kostenlosen Plan"]),
        ],
        "feature": "Funktion", "checked": "Geprüft am {date} auf den eigenen Seiten jedes Produkts. Sag uns auf GitHub Bescheid, wenn sich etwas geändert hat.",
        "sources": "Quellen",
    },
}


def compare_table(lang):
    import html as h
    c = COMPARE[lang]
    head = "".join(f'<th scope="col">{h.escape(TOOL_NAMES[t])}</th>' for t in TOOLS)
    na = f'<em>{h.escape(c["na"])}</em>'
    rows = "\n".join(
        f'    <tr><th scope="row">{h.escape(label)}</th>' + "".join(
            f'<td>{h.escape(v) if v else na}</td>' for v in values) + "</tr>"
        for label, values in c["rows"])
    sources = "\n".join(
        f'  <li><strong>{TOOL_NAMES[t]}</strong>: ' + ", ".join(f'<a class="link" href="{u}" rel="nofollow noopener">{u.split("//")[1]}</a>' for u in urls) + "</li>"
        for t, urls in SOURCES.items())
    return (f'<div class="table-wrap">\n<table>\n  <thead><tr><th scope="col">{h.escape(c["feature"])}</th>{head}</tr></thead>\n  <tbody>\n{rows}\n  </tbody>\n</table>\n</div>\n'
            f'<p class="text-sm">{h.escape(c["checked"].format(date=CHECKED))}</p>\n<h2>{h.escape(c["sources"])}</h2>\n<ul>\n{sources}\n</ul>')


PAGES["planning-poker-tools-compared"] = {
    "kind": "Article",
    "wide": True,
    "en": {
        "title": "Planning poker tools compared",
        "metaTitle": "Planning Poker Tools Compared (2026) | Open Planning Poker",
        "nav": "Tools compared",
        "description": "Compare Open Planning Poker, PlanITpoker, Pointing Poker, Parabol and Kollabe: free limits, pricing, open source, self-hosting and tracker sync.",
        "lead": "Every team needs something a little different. This table lists facts from each product's own website, so you can pick the tool that fits; where a site does not say, the table says so.",
        "body": "<h2>The table</h2>\n" + compare_table("en") + """
<h2>Which tool fits which team?</h2>
<ul>
  <li><strong>Teams that want zero limits and no sign-up:</strong> Open Planning Poker keeps every feature free with no player, room, meeting or history caps, and lets guests join with one link.</li>
  <li><strong>Privacy-sensitive or regulated teams:</strong> Open Planning Poker is licensed under GPL-3.0 and self-hosts for free with Docker (<a class="link" href="/self-hosted-planning-poker/">self-hosting guide</a>). Parabol offers on-premises hosting on its Enterprise plan.</li>
  <li><strong>Teams syncing with Jira, GitHub, Linear or Azure DevOps:</strong> Both Open Planning Poker and Parabol include issue-tracker integrations on their free tiers; Kollabe puts tracker integrations on paid plans, while PlanITpoker supports Jira XML and CSV imports.</li>
  <li><strong>Teams running estimation and retros in one place:</strong> Open Planning Poker, Parabol, Pointing Poker and Kollabe all include retrospectives; check monthly meeting and history limits if your team runs sprints every two weeks.</li>
</ul>
<h2>How to read it</h2>
<p>A free plan with a participant or meeting limit is fine for a small team that estimates now and then. For a team that estimates every sprint, check the history limit too: it decides whether you can look back at past estimates and velocity.</p>
<p>Names of other products are trademarks of their owners and are used only to describe them.</p>
""",
        "faq": [
            ("Which planning poker tool is completely free without limits?", "Open Planning Poker has no paid tier, no ads, and no limits on players, rooms, sprints, history or tracker integrations. Pointing Poker is also free with ads."),
            ("Which planning poker tools are open source and self-hostable?", "Open Planning Poker is GPL-3.0 open source and can be self-hosted for free with Docker. Parabol publishes its code under Business Source License 1.1 and offers on-premises deployment on its Enterprise plan."),
        ],
    },
    "sr": {
        "title": "Poređenje alata za planning poker",
        "metaTitle": "Poređenje alata za planning poker | Open Planning Poker",
        "nav": "Poređenje alata",
        "description": "Uporedi Open Planning Poker, PlanITpoker, Pointing Poker, Parabol i Kollabe: besplatni limiti, cene, otvoren kod, self-hosting i integracije.",
        "lead": "Svakom timu treba nešto malo drugačije. Tabela navodi činjenice sa zvaničnog sajta svakog proizvoda, da izabereš alat koji ti odgovara; gde sajt ne kaže, tabela to i navodi.",
        "body": "<h2>Tabela</h2>\n" + compare_table("sr") + """
<h2>Koji alat odgovara kom timu?</h2>
<ul>
  <li><strong>Timovi koji žele alat bez ograničenja i bez registracije:</strong> Open Planning Poker drži sve funkcije besplatnim bez limita na igrače, sobe, sastanke ili istoriju, a gosti ulaze jednim linkom.</li>
  <li><strong>Timovi kojima je bitna privatnost i sopstveni server:</strong> Open Planning Poker je pod licencom GPL-3.0 i besplatno se hostuje uz Docker (<a class="link" href="/sr/self-hosted-planning-poker/">vodič za self-hosting</a>). Parabol nudi on-premises na Enterprise planu.</li>
  <li><strong>Timovi koji koriste Jiru, GitHub, Linear ili Azure DevOps:</strong> I Open Planning Poker i Parabol imaju besplatne integracije sa alatima za tikete; Kollabe ih drži na plaćenim planovima, dok PlanITpoker podržava uvoz Jira XML i CSV fajlova.</li>
  <li><strong>Timovi koji žele i procene i retrospektive na jednom mestu:</strong> Open Planning Poker, Parabol, Pointing Poker i Kollabe nude retrospektive; proveri mesečne limite i trajanje istorije ako radiš dvonedeljne sprintove.</li>
</ul>
<h2>Kako je čitati</h2>
<p>Besplatan plan sa ograničenjem učesnika ili sastanaka je dovoljan malom timu koji procenjuje povremeno. Za tim koji procenjuje svaki sprint proveri i ograničenje istorije: od njega zavisi da li možeš da pogledaš prošle procene i brzinu.</p>
<p>Nazivi drugih proizvoda su žigovi njihovih vlasnika i koriste se samo da bi se ti proizvodi opisali.</p>
""",
        "faq": [
            ("Koji alat za planning poker je potpuno besplatan bez limita?", "Open Planning Poker nema plaćeni paket, reklame ni ograničenja na broj igrača, soba, sprintova, istorije ili integracija. Pointing Poker je takođe besplatan uz reklame."),
            ("Koji alati su otvorenog koda i mogu da se hostuju samostalno?", "Open Planning Poker je GPL-3.0 otvorenog koda i besplatno se pokreće uz Docker. Parabol objavljuje kod pod licencom Business Source License 1.1 i nudi on-premises na Enterprise planu."),
        ],
    },
    "de": {
        "title": "Planning-Poker-Tools im Vergleich",
        "metaTitle": "Planning-Poker-Tools im Vergleich | Open Planning Poker",
        "nav": "Tools im Vergleich",
        "description": "Vergleich von Open Planning Poker, PlanITpoker, Pointing Poker, Parabol und Kollabe: kostenlose Grenzen, Preise, Open Source und Self-Hosting.",
        "lead": "Jedes Team braucht etwas anderes. Die Tabelle nennt Fakten von der eigenen Website jedes Produkts, damit du das passende Tool wählen kannst; wo eine Website nichts sagt, steht das auch so da.",
        "body": "<h2>Die Tabelle</h2>\n" + compare_table("de") + """
<h2>Welches Tool passt zu welchem Team?</h2>
<ul>
  <li><strong>Teams ohne Grenzen und ohne Anmeldung:</strong> Open Planning Poker lässt alle Funktionen kostenlos ohne Limits bei Spielern, Räumen, Meetings oder Verlauf; Gäste treten über einen Link bei.</li>
  <li><strong>Datenschutz- oder Self-Hosting-Teams:</strong> Open Planning Poker steht unter GPL-3.0 und lässt sich kostenlos mit Docker selbst betreiben (<a class="link" href="/de/self-hosted-planning-poker/">Self-Hosting-Anleitung</a>). Parabol bietet On-Premises im Enterprise-Tarif.</li>
  <li><strong>Teams mit Jira, GitHub, Linear oder Azure DevOps:</strong> Sowohl Open Planning Poker als auch Parabol bieten kostenlose Tracker-Integrationen; bei Kollabe gehören sie zu bezahlten Tarifen, während PlanITpoker Jira-XML- und CSV-Import unterstützt.</li>
  <li><strong>Teams für Schätzungen und Retros an einem Ort:</strong> Open Planning Poker, Parabol, Pointing Poker und Kollabe enthalten Retrospektiven; prüfe Monats- und Verlaufslimits bei regelmäßigen Zwei-Wochen-Sprints.</li>
</ul>
<h2>So liest du sie</h2>
<p>Ein kostenloser Plan mit Grenzen bei Teilnehmenden oder Meetings reicht für ein kleines Team, das ab und zu schätzt. Für ein Team, das jeden Sprint schätzt, zählt auch die Grenze beim Verlauf: Sie entscheidet, ob ihr frühere Schätzungen und die Velocity noch seht.</p>
<p>Namen anderer Produkte sind Marken ihrer Inhaber und werden nur zu ihrer Beschreibung verwendet.</p>
""",
        "faq": [
            ("Welches Planning-Poker-Tool ist komplett kostenlos ohne Limits?", "Open Planning Poker hat keinen bezahlten Tarif, keine Werbung und keine Limits bei Spielern, Räumen, Sprints, Verlauf oder Integrationen. Pointing Poker ist ebenfalls kostenlos, aber werbefinanziert."),
            ("Welche Tools sind Open Source und selbst hostbar?", "Open Planning Poker ist unter GPL-3.0 Open Source und kostenlos mit Docker selbst hostbar. Parabol veröffentlicht seinen Code unter Business Source License 1.1 und bietet On-Premises im Enterprise-Plan."),
        ],
    },
}

# --- Public API documentation (OPP-161)

PAGES["public-api"] = {"kind": "Article", **{lang: api_page(lang) for lang in ("en", "sr", "de")}}
PAGES["story-points-vs-hours"] = STORY_POINTS_PAGE
PAGES.update(EVERGREEN_PAGES)
PAGES.update(CHAT_RETRO_PAGES)

# ------------------------------------------------------------------------------------------------ tools and related pages

PAGES["velocity-calculator"]["tool"] = velocity_tool
PAGES["velocity-calculator"]["script"] = VELOCITY_SCRIPT
PAGES["story-point-scales"]["tool"] = lambda lang: scales_tool(lang, APP)
PAGES["story-point-scales"]["script"] = SCALES_SCRIPT
PAGES["velocity-calculator"]["cta_href"] = f"{APP}/team"

RELATED = {
    "velocity-calculator": ["story-points-vs-hours", "sprint-planning-tool", "sprint-retrospective-templates", "planning-poker-for-jira"],
    "story-point-scales": ["fibonacci-agile-estimation", "story-points-vs-hours", "velocity-calculator", "scrum-estimation-for-beginners"],
    "story-points-vs-hours": ["fibonacci-agile-estimation", "story-point-scales", "velocity-calculator", "scrum-estimation-for-beginners"],
    "fibonacci-agile-estimation": ["story-point-scales", "story-points-vs-hours", "agile-backlog-refinement", "scrum-estimation-for-beginners"],
    "agile-backlog-refinement": ["magic-estimation", "sprint-planning-tool", "sprint-retrospective-templates", "planning-poker-for-jira"],
    "planning-poker-for-jira": ["agile-backlog-refinement", "sprint-planning-tool", "planning-poker-for-slack", "planning-poker-for-microsoft-teams"],
    "planning-poker-for-github": ["planning-poker-for-linear", "planning-poker-for-slack", "public-api", "agile-backlog-refinement"],
    "planning-poker-for-linear": ["planning-poker-for-github", "planning-poker-for-slack", "public-api", "remote-planning-poker"],
    "planning-poker-for-azure-devops": ["planning-poker-for-microsoft-teams", "planning-poker-for-jira", "sprint-planning-tool", "planning-poker-tools-compared"],
    "planning-poker-for-slack": ["planning-poker-for-microsoft-teams", "planning-poker-for-jira", "planning-poker-for-github", "remote-planning-poker"],
    "planning-poker-for-microsoft-teams": ["planning-poker-for-azure-devops", "planning-poker-for-slack", "sprint-planning-tool", "remote-planning-poker"],
    "sprint-retrospective-templates": ["sprint-planning-tool", "velocity-calculator", "agile-backlog-refinement", "planning-poker-tools-compared"],
    "remote-planning-poker": ["planning-poker-for-slack", "planning-poker-for-microsoft-teams", "agile-backlog-refinement", "planning-poker-tools-compared"],
    "scrum-estimation-for-beginners": ["story-points-vs-hours", "fibonacci-agile-estimation", "story-point-scales", "remote-planning-poker"],
    "magic-estimation": ["agile-backlog-refinement", "sprint-planning-tool", "planning-poker-for-jira", "fibonacci-agile-estimation"],
    "sprint-planning-tool": ["sprint-retrospective-templates", "velocity-calculator", "agile-backlog-refinement", "planning-poker-for-jira"],
    "planning-poker-tools-compared": ["sprint-retrospective-templates", "remote-planning-poker", "sprint-planning-tool", "planning-poker-for-jira"],
    "public-api": ["planning-poker-for-slack", "planning-poker-for-jira", "planning-poker-for-linear", "sprint-planning-tool"],
}


def page_for(slug, lang):
    page = dict(PAGES[slug][lang])
    meta = PAGES[slug]
    if "tool" in meta:
        page["tool"] = meta["tool"](lang)
        page["script"] = meta["script"]
    if "cta_href" in meta:
        page["cta_href"] = meta["cta_href"]
    page["wide"] = meta.get("wide", False)
    return page


for slug in PAGES:
    page_date = PAGES[slug].get("date", DATE)
    for lang in ("en", "sr", "de"):
        related = [(other, PAGES[other][lang]["nav"]) for other in RELATED[slug]]
        out = render(slug, lang, page_for(slug, lang), related, page_date, PAGES[slug]["kind"])
        target = ROOT / "pages" / f"{slug}.html" if lang == "en" else ROOT / "i18n" / lang / f"{slug}.html"
        target.write_text(out, encoding="utf-8", newline="\n")
    print("wrote", slug)

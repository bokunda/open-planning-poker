"""Pillar guide: Story points vs hours (EN, SR, DE)."""
from landing_render import picture

DATE = "2026-12-18"

PAGE = {
    "kind": "Article",
    "date": DATE,
    "en": {
        "title": "Story points vs hours: when to use each",
        "metaTitle": "Story Points vs Hours in Agile | Open Planning Poker",
        "nav": "Story points vs hours",
        "description": "Story points measure relative size, complexity and uncertainty; hours measure clock time. Compare both, see a concrete example, and learn when to use each.",
        "lead": "Story points measure how big and uncertain a piece of work is compared with other work. Hours measure clock time. Mixing the two is one of the fastest ways to break sprint planning.",
        "body": f"""
<h2>The short answer</h2>
<p>Use <strong>story points</strong> to size backlog items and forecast how much a Scrum team can finish per sprint. Use <strong>hours or days</strong> to measure team availability (vacations, holidays, support shifts) and to plan short, repeatable operational tasks. Never pin a fixed conversion such as "1 story point = 4 hours".</p>

<h2>Story points vs hours at a glance</h2>
<div class="table-wrap">
<table>
  <thead><tr><th scope="col">Dimension</th><th scope="col">Story points</th><th scope="col">Hours / days</th></tr></thead>
  <tbody>
    <tr><th scope="row">What it measures</th><td>Relative effort, complexity and uncertainty combined.</td><td>Elapsed or ideal clock time to complete a task.</td></tr>
    <tr><th scope="row">Depends on who does it?</th><td>No. The work has one size regardless of seniority.</td><td>Yes. A senior engineer and a new joiner need different hours.</td></tr>
    <tr><th scope="row">Handles unknowns</th><td>Gaps in Fibonacci (5, 8, 13) signal growing risk.</td><td>Invites false precision ("14 hours vs 16 hours").</td></tr>
    <tr><th scope="row">Speed of estimation</th><td>Fast once the team shares 2–3 reference tickets.</td><td>Slow; teams debate edge cases before starting.</td></tr>
    <tr><th scope="row">Best used for</th><td>Product backlogs, sprint planning, release forecasting.</td><td>Available sprint capacity, fixed support tasks, billing.</td></tr>
  </tbody>
</table>
</div>

<h2>A concrete example</h2>
<p>Suppose a team needs to add webhook signature verification to an API. A senior backend engineer expects it to take <strong>4 hours</strong>. A newer teammate expects <strong>14 hours</strong> because they have not touched the auth middleware yet. In hours, the two cannot agree on one number unless they already know who will pick up the ticket.</p>
<p>In story points, both look at a finished reference ticket — say, adding a new CSV export endpoint that the team sized as a <strong>3</strong> — and agree the webhook task has a bit more risk and security testing, so it is a <strong>5</strong>. Whoever ends up taking the ticket, the size is 5, and the team's <a class="link" href="/velocity-calculator/">sprint velocity</a> absorbs the difference automatically over time.</p>
{picture('room', 'Team members agreeing on a relative story point estimate in a planning poker room')}

<h2>Why converting points to hours breaks estimation</h2>
<p>Many teams start with story points and then quietly adopt a cheat sheet like "1 point = half a day". That gives you the worst of both worlds:</p>
<ul>
  <li><strong>Anchoring returns.</strong> People stop comparing tickets to reference stories and start mentally counting hours again.</li>
  <li><strong>Pressure to look busy.</strong> If a 5-point ticket takes 3 days instead of 2.5, developers start padding estimates to protect themselves.</li>
  <li><strong>Velocity stops reflecting reality.</strong> Story points already account for code review, waiting on QA, context switching and unexpected bugs inside the team's historical velocity. Converting points to ideal hours double-counts or hides that overhead.</li>
</ul>

<h2>How to answer "when will it be done?" without hours</h2>
<p>Stakeholders rarely care whether a team uses story points or hours — they want a realistic delivery window. Velocity bridges that gap cleanly:</p>
<ol>
  <li>Track how many points the team actually finishes over <strong>three to five sprints</strong>.</li>
  <li>Sum the points of the remaining backlog items for the milestone.</li>
  <li>Divide by your slowest and fastest recent sprint velocity to give a <strong>date range</strong>, not a false single-day promise.</li>
</ol>
<p>You can test this calculation right now with the <a class="link" href="/velocity-calculator/">sprint velocity and capacity calculator</a>.</p>

<h2>When hours still make sense</h2>
<p>Story points are not a rule for every kind of work. Hours or days are the better tool when:</p>
<ul>
  <li><strong>Planning sprint capacity.</strong> Knowing that four developers have 34 available person-days (after holidays and PTO) helps you adjust your point budget fairly.</li>
  <li><strong>Fixed operational or support work.</strong> Rotating on-call shifts, scheduled upgrades or client billing require actual clock time.</li>
  <li><strong>Sub-tasks inside a sprint.</strong> Some teams size stories in points during refinement and break the active sprint's work into rough hour tasks during daily execution.</li>
</ul>

<h2>How to switch from hours to story points in one sprint</h2>
<ol>
  <li><strong>Pick two reference tickets</strong> from recent finished work: one small, clean ticket (call it a <strong>2</strong>) and one medium, multi-layer ticket (call it a <strong>5</strong>).</li>
  <li><strong>Choose a scale with growing gaps</strong>, such as Fibonacci (1, 2, 3, 5, 8, 13). See <a class="link" href="/story-point-scales/">story point scales compared</a> to pick a deck.</li>
  <li><strong>Vote in secret with planning poker.</strong> Reveal all cards at once so nobody copies the first estimate. Read <a class="link" href="/what-is-planning-poker/">what planning poker is</a> and <a class="link" href="/how-to-run-planning-poker/">how to run a session</a>.</li>
  <li><strong>Wait three sprints before forecasting.</strong> The first sprint calibrates the scale; by sprint three, velocity stabilizes enough to plan reliably.</li>
</ol>
""",
        "faq": [
            ("How many hours is 1 story point?", "There is no universal conversion. One story point represents a small unit of relative effort defined by your own team's reference tickets, not a fixed number of hours."),
            ("Can we use both story points and hours in Scrum?", "Yes, as long as they serve different jobs: use story points to size backlog items and track velocity, and use available person-days or hours only to check team capacity for the upcoming sprint."),
            ("Why do teams use Fibonacci numbers for story points?", "Larger tasks carry more uncertainty. Growing gaps between 5, 8 and 13 prevent teams from wasting time debating whether a big story is a 9 or a 10, and signal when a ticket should be split."),
            ("What if a junior and senior developer estimate the same story differently?", "That is the main reason story points work better than hours. Both compare the story against the team's shared reference tickets rather than their personal coding speed, and discuss any hidden complexity they noticed."),
        ],
    },
    "sr": {
        "title": "Story poeni ili sati: kada koristiti koje",
        "metaTitle": "Story poeni vs sati u agilnoj proceni | Open Planning Poker",
        "nav": "Story poeni vs sati",
        "description": "Story poeni mere relativnu veličinu, složenost i neizvesnost; sati mere vreme. Uporedi oba pristupa na primeru i saznaj kad koji ima smisla.",
        "lead": "Story poeni mere koliko je zadatak velik i neizvestan u poređenju sa drugim zadacima. Sati mere vreme na satu. Mešanje ta dva je najbrži način da pokvariš planiranje sprinta.",
        "body": f"""
<h2>Kratak odgovor</h2>
<p>Koristi <strong>story poene</strong> za procenu stavki u backlogu i predviđanje koliko Scrum tim realno završava po sprintu. Koristi <strong>sate ili dane</strong> za dostupnost tima (odmori, praznici, dežurstva) i kratke ponovljive operativne zadatke. Nikad ne uvodi fiksnu formulu tipa „1 story poen = 4 sata“.</p>

<h2>Story poeni i sati — poređenje</h2>
<div class="table-wrap">
<table>
  <thead><tr><th scope="col">Kriterijum</th><th scope="col">Story poeni</th><th scope="col">Sati / dani</th></tr></thead>
  <tbody>
    <tr><th scope="row">Šta meri</th><td>Relativan napor, složenost i neizvesnost zajedno.</td><td>Proteklo ili idealno vreme na satu za zadatak.</td></tr>
    <tr><th scope="row">Zavisi li od osobe?</th><td>Ne. Zadatak ima istu veličinu bez obzira ko ga radi.</td><td>Da. Senior i junior ne trebaju isti broj sati.</td></tr>
    <tr><th scope="row">Rad sa nepoznatim</th><td>Razmaci u Fibonačiju (5, 8, 13) pokazuju rastući rizik.</td><td>Stvara lažnu preciznost („14 ili 16 sati“).</td></tr>
    <tr><th scope="row">Brzina procene</th><td>Brza čim tim ima 2–3 referentna tiketa.</td><td>Spora; tim raspravlja o detaljima pre početka rada.</td></tr>
    <tr><th scope="row">Najbolje za</th><td>Backlog proizvoda, planiranje sprinta, prognozu izdanja.</td><td>Kapacitet tima u sprintu, fiksne zadatke podrške, naplatu.</td></tr>
  </tbody>
</table>
</div>

<h2>Konkretan primer</h2>
<p>Zamisli da tim treba da doda proveru potpisa webhookova u API. Iskusan backend developer misli da mu trebaju <strong>4 sata</strong>. Novi kolega procenjuje <strong>14 sati</strong> jer još nije radio sa slojem za autentikaciju. U satima ne mogu da se slože oko jednog broja dok se unapred ne zna ko će uzeti tiket.</p>
<p>U story poenima obojica pogledaju završen referentni tiket — recimo dodavanje novog CSV izvoza koji je tim procenio na <strong>3</strong> — i slože se da webhook ima nešto više rizika i bezbednosnog testiranja, pa je <strong>5</strong>. Ko god na kraju uzme tiket, veličina je 5, a <a class="link" href="/sr/velocity-calculator/">brzina sprinta (velocity)</a> vremenom sama uračuna razliku.</p>
{picture('room', 'Članovi tima dogovaraju relativnu procenu u story poenima u sobi za planning poker')}

<h2>Zašto pretvaranje poena u sate kvari procenu</h2>
<p>Mnogi timovi krenu sa story poenima pa usput uvedu tabelu „1 poen = pola dana“. Tako dobijaš najgore iz oba sveta:</p>
<ul>
  <li><strong>Vraća se sidrenje.</strong> Ljudi prestaju da porede tikete sa referentnim zadacima i ponovo u glavi broje sate.</li>
  <li><strong>Pritisak da procena „pogodi“ vreme.</strong> Ako tiket od 5 poena traje 3 dana umesto 2,5, tim počinje da naduvava procene iz opreza.</li>
  <li><strong>Brzina prestaje da odražava stvarnost.</strong> Story poeni kroz istorijsku brzinu već obuhvataju code review, čekanje na QA, sastanke i nepredviđene bagove. Pretvaranje u idealne sate to sakriva.</li>
</ul>

<h2>Kako odgovoriti na „kada će biti gotovo?“ bez sati</h2>
<p>Stejkholderima obično nije bitno da li tim koristi poene ili sate — žele realan okvir isporuke. Brzina tima rešava to čisto:</p>
<ol>
  <li>Prati koliko poena tim zaista završi kroz <strong>tri do pet sprintova</strong>.</li>
  <li>Saberi poene preostalih tiketa za traženi cilj ili izdanje.</li>
  <li>Podeli sa najsporijim i najbržim nedavnim sprintom da dobiješ <strong>raspon datuma</strong>, a ne lažno obećanje u jedan dan.</li>
</ol>
<p>Ovu računicu možeš odmah isprobati u <a class="link" href="/sr/velocity-calculator/">kalkulatoru brzine i kapaciteta sprinta</a>.</p>

<h2>Kada sati i dalje imaju smisla</h2>
<p>Story poeni nisu obaveza za svaku vrstu posla. Sati ili dani su bolji izbor kada:</p>
<ul>
  <li><strong>Planiraš kapacitet sprinta.</strong> Kad znaš da četvoro ljudi ima ukupno 34 radna dana (posle odmora i praznika), lakše prilagođavaš budžet poena.</li>
  <li><strong>Radiš fiksne operativne zadatke ili podršku.</strong> Dežurstva, zakazana ažuriranja ili satnica za klijente traže realno vreme.</li>
  <li><strong>Razbijaš tikete u podzadatke tokom sprinta.</strong> Neki timovi procenjuju priče u poenima, a unutar aktivnog sprinta beleže kratke tehničke zadatke u satima.</li>
</ul>

<h2>Kako preći sa sati na story poene u jednom sprintu</h2>
<ol>
  <li><strong>Izaberi dva referentna tiketa</strong> iz nedavno završenog posla: jedan mali, jasan zadatak (neka bude <strong>2</strong>) i jedan srednji kroz više slojeva (neka bude <strong>5</strong>).</li>
  <li><strong>Izaberi skalu sa rastućim razmacima</strong>, poput Fibonačija (1, 2, 3, 5, 8, 13). Pogledaj <a class="link" href="/sr/story-point-scales/">poređenje skala story poena</a>.</li>
  <li><strong>Glasajte tajno kroz planning poker.</strong> Otkrijte karte u isto vreme da niko ne kopira prvi broj. Pročitaj <a class="link" href="/sr/what-is-planning-poker/">šta je planning poker</a> i <a class="link" href="/sr/how-to-run-planning-poker/">kako voditi sesiju</a>.</li>
  <li><strong>Sačekaj tri sprinta pre prognoza.</strong> Prvi sprint služi za uigravanje skale; do trećeg brzina postaje dovoljno stabilna za planiranje.</li>
</ol>
""",
        "faq": [
            ("Koliko sati je 1 story poen?", "Ne postoji univerzalna vrednost. Jedan story poen predstavlja malu jedinicu relativnog napora definisanu na osnovu referentnih tiketa tvog tima, a ne fiksni broj sati."),
            ("Možemo li koristiti i story poene i sate u Scrumu?", "Da, dokle god imaju različitu ulogu: story poeni služe za veličinu tiketa i praćenje brzine, a dostupni dani ili sati samo za proveru kapaciteta tima u narednom sprintu."),
            ("Zašto timovi koriste Fibonačijeve brojeve za story poene?", "Veći zadaci nose veću neizvesnost. Veći razmaci između 5, 8 i 13 sprečavaju gubljenje vremena na raspravu da li je zadatak 9 ili 10 i jasno pokazuju kad tiket treba podeliti."),
            ("Šta ako junior i senior drugačije procene isti tiket?", "Upravo zato story poeni rade bolje od sati. Oboje porede tiket sa zajedničkim referentnim zadacima tima, a ne sa sopstvenom brzinom kucanja koda, pa razgovor otkriva skrivenu složenost."),
        ],
    },
    "de": {
        "title": "Story Points vs. Stunden: Wann passt was?",
        "metaTitle": "Story Points vs. Stunden in Agile | Open Planning Poker",
        "nav": "Story Points vs. Stunden",
        "description": "Story Points messen relative Größe, Komplexität und Unsicherheit; Stunden messen Zeit. Vergleiche beide Ansätze am Beispiel und erfahre, wann was passt.",
        "lead": "Story Points messen, wie groß und unsicher eine Aufgabe im Vergleich zu anderen Aufgaben ist. Stunden messen Zeit auf der Uhr. Beides zu vermischen ist der schnellste Weg, die Sprint-Planung zu verderben.",
        "body": f"""
<h2>Die kurze Antwort</h2>
<p>Nutze <strong>Story Points</strong>, um Backlog-Einträge einzuordnen und vorherzusagen, wie viel ein Scrum-Team pro Sprint schafft. Nutze <strong>Stunden oder Tage</strong>, um die Verfügbarkeit des Teams zu erfassen (Urlaub, Feiertage, Support-Schichten) und kurze, wiederkehrende Routineaufgaben zu planen. Lege niemals eine feste Umrechnung wie „1 Story Point = 4 Stunden“ fest.</p>

<h2>Story Points vs. Stunden im Überblick</h2>
<div class="table-wrap">
<table>
  <thead><tr><th scope="col">Merkmal</th><th scope="col">Story Points</th><th scope="col">Stunden / Tage</th></tr></thead>
  <tbody>
    <tr><th scope="row">Was gemessen wird</th><td>Relativer Aufwand, Komplexität und Unsicherheit zusammen.</td><td>Tatsächliche oder ideale Arbeitszeit für eine Aufgabe.</td></tr>
    <tr><th scope="row">Hängt von der Person ab?</th><td>Nein. Die Aufgabe hat eine Größe, unabhängig von der Erfahrung.</td><td>Ja. Senior- und Junior-Entwickler brauchen verschieden viele Stunden.</td></tr>
    <tr><th scope="row">Umgang mit Unsicherheit</th><td>Lücken in Fibonacci (5, 8, 13) zeigen wachsendes Risiko.</td><td>Verleitet zu Scheingenauigkeit („14 statt 16 Stunden“).</td></tr>
    <tr><th scope="row">Tempo beim Schätzen</th><td>Schnell, sobald 2–3 Referenz-Tickets feststehen.</td><td>Langsam; Teams diskutieren Details schon vor dem Start.</td></tr>
    <tr><th scope="row">Am besten geeignet für</th><td>Produkt-Backlogs, Sprint-Planung, Release-Prognosen.</td><td>Verfügbare Sprint-Kapazität, feste Support-Aufgaben, Abrechnung.</td></tr>
  </tbody>
</table>
</div>

<h2>Ein konkretes Beispiel</h2>
<p>Ein Team soll eine Webhook-Signaturprüfung in einer API ergänzen. Eine erfahrene Entwicklerin rechnet mit <strong>4 Stunden</strong>. Ein neuer Kollege rechnet mit <strong>14 Stunden</strong>, weil er die Auth-Middleware noch nicht kennt. In Stunden lässt sich kaum eine gemeinsame Zahl finden, solange unklar ist, wer das Ticket übernimmt.</p>
<p>In Story Points schauen beide auf ein erledigtes Referenz-Ticket — etwa einen neuen CSV-Export, den das Team mit <strong>3</strong> bewertet hat — und sind sich einig, dass der Webhook etwas mehr Risiko und Sicherheitstests mitbringt, also eine <strong>5</strong> ist. Egal wer das Ticket später umsetzt: Die Größe bleibt 5, und die <a class="link" href="/de/velocity-calculator/">Sprint-Velocity</a> gleicht den Unterschied über die Zeit automatisch aus.</p>
{picture('room', 'Teammitglieder einigen sich im Planning-Poker-Raum auf eine relative Story-Point-Schätzung')}

<h2>Warum Umrechnen in Stunden das Schätzen kaputt macht</h2>
<p>Viele Teams starten mit Story Points und führen dann still eine Regel wie „1 Point = halber Tag“ ein. Das bringt die Nachteile beider Welten:</p>
<ul>
  <li><strong>Ankereffekte kehren zurück.</strong> Niemand vergleicht mehr mit Referenz-Tickets; alle zählen im Kopf wieder Stunden.</li>
  <li><strong>Druck auf die Zahlen.</strong> Dauert ein 5-Point-Ticket drei statt zweieinhalb Tage, bauen Teams Puffer in künftige Schätzungen ein.</li>
  <li><strong>Velocity verliert Aussagekraft.</strong> Code-Reviews, Warten auf QA, Kontextwechsel und unerwartete Bugs stecken bereits in der historischen Velocity. Eine Umrechnung in Idealstunden verzerrt dieses Bild.</li>
</ul>

<h2>Wie du „Wann ist es fertig?“ ohne Stunden beantwortest</h2>
<p>Stakeholdern ist meist egal, ob ein Team Points oder Stunden nutzt — sie brauchen ein realistisches Zeitfenster. Velocity liefert genau das:</p>
<ol>
  <li>Erfasse über <strong>drei bis fünf Sprints</strong>, wie viele Points das Team tatsächlich fertigstellt.</li>
  <li>Addiere die Points der offenen Backlog-Tickets bis zum Meilenstein.</li>
  <li>Teile durch die langsamste und die schnellste jüngste Sprint-Velocity, um eine <strong>Zeitspanne</strong> statt eines einzelnen Wunschdatums zu nennen.</li>
</ol>
<p>Du kannst das direkt mit dem <a class="link" href="/de/velocity-calculator/">Velocity- und Kapazitätsrechner</a> ausprobieren.</p>

<h2>Wann Stunden trotzdem sinnvoll sind</h2>
<p>Story Points passen nicht zu jeder Arbeit. Stunden oder Tage sind das bessere Mittel bei:</p>
<ul>
  <li><strong>Kapazitätsplanung im Sprint.</strong> Wenn vier Personen nach Urlaub und Feiertagen 34 Personentage haben, passt ihr das Punkte-Budget sauber an.</li>
  <li><strong>Festen Betriebs- und Support-Aufgaben.</strong> Bereitschaftsdienste, geplante Wartungen oder Kundenabrechnung brauchen echte Zeitwerte.</li>
  <li><strong>Unteraufgaben im laufenden Sprint.</strong> Manche Teams schätzen Stories im Refinement in Points und planen kleinteilige Aufgaben im Sprint grob in Stunden.</li>
</ul>

<h2>In einem Sprint von Stunden auf Story Points umsteigen</h2>
<ol>
  <li><strong>Wählt zwei Referenz-Tickets</strong> aus kürzlich erledigter Arbeit: eine kleine, klare Aufgabe (eine <strong>2</strong>) und eine mittlere Aufgabe über mehrere Schichten (eine <strong>5</strong>).</li>
  <li><strong>Nehmt eine Skala mit wachsenden Abständen</strong> wie Fibonacci (1, 2, 3, 5, 8, 13). Sieh dir die <a class="link" href="/de/story-point-scales/">Story-Point-Skalen im Vergleich</a> an.</li>
  <li><strong>Stimmt mit Planning Poker geheim ab.</strong> Alle Karten werden gleichzeitig aufgedeckt, damit niemand die erste Zahl kopiert. Lies <a class="link" href="/de/what-is-planning-poker/">was Planning Poker ist</a> und <a class="link" href="/de/how-to-run-planning-poker/">wie man eine Sitzung leitet</a>.</li>
  <li><strong>Wartet drei Sprints vor Prognosen.</strong> Im ersten Sprint kalibriert sich die Skala; ab dem dritten Sprint trägt die Velocity zuverlässig für die Planung.</li>
</ol>
""",
        "faq": [
            ("Wie viele Stunden ist 1 Story Point?", "Es gibt keine feste Umrechnung. Ein Story Point steht für eine kleine Einheit relativen Aufwands anhand der eigenen Referenz-Tickets deines Teams, nicht für eine feste Stundenzahl."),
            ("Können wir in Scrum Story Points und Stunden zusammen nutzen?", "Ja, wenn beide unterschiedliche Aufgaben haben: Story Points für die Größe von Backlog-Tickets und Velocity, verfügbare Personentage oder Stunden nur für die Team-Kapazität im nächsten Sprint."),
            ("Warum nutzen Teams Fibonacci-Zahlen für Story Points?", "Größere Aufgaben tragen mehr Unsicherheit. Größere Abstände zwischen 5, 8 und 13 ersparen Diskussionen über 9 gegen 10 und zeigen früh, wann ein Ticket geteilt werden sollte."),
            ("Was, wenn Junior und Senior dieselbe Story unterschiedlich schätzen?", "Genau deshalb funktionieren Story Points besser als Stunden. Beide vergleichen die Story mit den gemeinsamen Referenz-Tickets statt mit ihrem persönlichen Tempo und sprechen über übersehene Komplexität."),
        ],
    },
}

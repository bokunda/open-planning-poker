"""Evergreen SEO pillar guides:
1. /fibonacci-agile-estimation/ — Fibonacci sequence in agile estimation
2. /agile-backlog-refinement/ — How to run agile backlog refinement
Written in English, Serbian, and German.
"""
from landing_render import picture

DATE = "2026-12-18"

EVERGREEN_PAGES = {
    "fibonacci-agile-estimation": {
        "kind": "Article",
        "date": DATE,
        "en": {
            "title": "Fibonacci agile estimation: why the sequence works",
            "metaTitle": "Fibonacci Agile Estimation & Story Points | Open Planning Poker",
            "nav": "Fibonacci estimation",
            "description": "Why agile teams use the Fibonacci sequence (1, 2, 3, 5, 8, 13) for story points, what each card means, standard vs modified Fibonacci, and when to split.",
            "lead": "In the Fibonacci sequence, each number is the sum of the two before it: 1, 2, 3, 5, 8, 13, 21. Agile teams use those growing gaps to stop arguing about false precision on large, uncertain tasks.",
            "body": f"""
<h2>Why linear numbers fail in software estimation</h2>
<p>Hold a 1 kg weight in one hand and a 2 kg weight in the other: anyone notices the difference immediately. Hold 20 kg and 21 kg: they feel identical. In psychology this is known as <strong>Weber's Law</strong> — humans perceive differences in proportion to size, not in fixed steps of one unit.</p>
<p>Software work behaves the same way. Distinguishing a 1-point text change from a 2-point form validation is easy. Debating whether a complex payment migration is an 11 or a 12 is pure noise. By removing the numbers in between (no 4, no 6, no 7, no 9–12), Fibonacci cards force a clean choice between meaningfully different buckets.</p>

<h2>What each Fibonacci card means in practice</h2>
<div class="table-wrap">
<table>
  <thead><tr><th scope="col">Card</th><th scope="col">Uncertainty</th><th scope="col">Typical scope</th><th scope="col">Action during planning</th></tr></thead>
  <tbody>
    <tr><th scope="row">0 / ½</th><td>None</td><td>Config tweak, copy fix, tiny one-line change.</td><td>Accept quickly; batch small items if needed.</td></tr>
    <tr><th scope="row">1 – 2</th><td>Very low</td><td>Well-understood change in one place with clear tests.</td><td>Vote once and move on.</td></tr>
    <tr><th scope="row">3 – 5</th><td>Moderate</td><td>Standard sprint story touching multiple files or layers.</td><td>Good baseline reference stories for the team.</td></tr>
    <tr><th scope="row">8</th><td>Noticeable</td><td>Cross-cutting feature, external API or non-trivial edge cases.</td><td>Verify acceptance criteria; check if it fits comfortably.</td></tr>
    <tr><th scope="row">13</th><td>High</td><td>Large feature with unknowns; risky to finish in one sprint.</td><td>Split into 2–3 smaller stories during <a class="link" href="/agile-backlog-refinement/">backlog refinement</a>.</td></tr>
    <tr><th scope="row">20 / 21+</th><td>Too high</td><td>Epic-sized work item, not a sprint-ready story.</td><td>Do not pull into a sprint; slice vertically first.</td></tr>
  </tbody>
</table>
</div>
{picture('new-game', 'Choosing between Fibonacci and Modified Fibonacci card decks in Open Planning Poker')}

<h2>Standard Fibonacci vs. Modified Fibonacci</h2>
<p>Mike Cohn popularized a slight adjustment to the mathematical sequence: replacing <code>21, 34, 55</code> with rounded numbers <code>20, 40, 100</code>. Why? Because writing <code>21</code> can trick stakeholders into thinking the estimate is accurate to one point, whereas <code>20</code> and <code>40</code> clearly communicate a rough ballpark.</p>
<ul>
  <li><strong>Use Standard Fibonacci (<code>0, ½, 1, 2, 3, 5, 8, 13</code>)</strong> for sprint-level user stories where anything above 13 gets split anyway.</li>
  <li><strong>Use Modified Fibonacci (<code>0, 1, 2, 3, 5, 8, 13, 20, 40, 100</code>)</strong> during early roadmap or release sizing when epics are still on the board.</li>
  <li>Compare both side by side with T-shirt sizes in our <a class="link" href="/story-point-scales/">story point scales &amp; converter tool</a>, or read <a class="link" href="/planning-poker-cards/">all planning poker cards explained</a>.</li>
</ul>

<h2>How to calibrate Fibonacci cards with your team</h2>
<ol>
  <li><strong>Never map Fibonacci numbers to hours.</strong> Saying "3 = one day, 5 = two days, 8 = four days" destroys relative sizing. Read <a class="link" href="/story-points-vs-hours/">story points vs hours</a> for why.</li>
  <li><strong>Pin two real reference tickets.</strong> Pick one finished ticket everyone agrees was a straightforward <strong>2</strong>, and one multi-layer ticket that was a solid <strong>5</strong>. Keep them visible in your team room.</li>
  <li><strong>Treat wide jumps (3 vs. 13) as discovery, not conflict.</strong> When cards land two or more Fibonacci steps apart after a secret reveal, someone spotted a hidden dependency or misunderstood the scope. Let the lowest and highest voters speak for two minutes, then re-vote once.</li>
  <li><strong>Never average Fibonacci votes into non-Fibonacci numbers.</strong> If three people vote 5 and two vote 8, do not record <code>6.2</code>. Talk briefly and pick either <code>5</code> or <code>8</code> so your scale keeps its meaning.</li>
</ol>

<h2>When Fibonacci is not the right tool</h2>
<p>Fibonacci shines when a cross-functional team estimates uncertain product stories for <a class="link" href="/velocity-calculator/">sprint velocity</a>. If your team works a pure support queue of uniform small tickets, counting throughput (tickets finished per week) or using simple T-shirt buckets (<code>S / M / L</code>) can be faster with less ceremony.</p>
""",
            "faq": [
                ("Why does Fibonacci skip 4, 6 and 7 in planning poker?", "Each step in Fibonacci grows by roughly 60%. Skipping intermediate numbers prevents teams from wasting time debating minor differences that nobody can predict accurately before coding."),
                ("Should we average 5 and 8 to 6.5 after a split vote?", "No. Recording 6.5 brings back false precision. Have the 5 and 8 voters share what risk they see; if uncertainty remains, choose 8 and move on."),
                ("What is the maximum Fibonacci card allowed into a sprint?", "Most Scrum teams cap sprint-ready stories at 8 (or occasionally 13 for a two-week sprint). Anything sized 13 or higher is a signal to split the story into smaller vertical slices."),
                ("Is 20 or 21 better after 13?", "Either works, as long as both mean 'too large for one sprint — split before committing'. Modified Fibonacci uses 20 to signal a rounded rough estimate for epics."),
            ],
        },
        "sr": {
            "title": "Fibonačijev niz u agilnoj proceni: zašto radi",
            "metaTitle": "Fibonačijev niz i Story Poeni | Open Planning Poker",
            "nav": "Fibonači procena",
            "description": "Zašto agilni timovi koriste Fibonačijev niz (1, 2, 3, 5, 8, 13) za story poene, šta svaka karta znači, modifikovani Fibonači i kada podeliti tiket.",
            "lead": "U Fibonačijevom nizu svaki broj je zbir prethodna dva: 1, 2, 3, 5, 8, 13, 21. Agilni timovi koriste te rastuće razmake da prekinu rasprave o lažnoj preciznosti kod velikih i neizvesnih zadataka.",
            "body": f"""
<h2>Zašto linearni brojevi ne rade u proceni softvera</h2>
<p>Uzmi teg od 1 kg u jednu ruku i 2 kg u drugu: svako odmah oseti razliku. Uzmi 20 kg i 21 kg: deluju potpuno isto. U psihologiji je to poznato kao <strong>Veberov zakon</strong> — ljudi primećuju razlike srazmerno veličini, a ne u fiksnim koracima od po jedne jedinice.</p>
<p>Isti princip važi za razvoj softvera. Lako je razlikovati izmenu teksta od 1 poena i validaciju forme od 2 poena. Raspravljati da li je složena migracija plaćanja 11 ili 12 poena je čisto gubljenje vremena. Izbacivanjem međubrojeva (nema 4, 6, 7, 9–12), Fibonači karte teraju tim na jasan izbor između stvarno različitih veličina.</p>

<h2>Šta svaka Fibonači karta znači u praksi</h2>
<div class="table-wrap">
<table>
  <thead><tr><th scope="col">Karta</th><th scope="col">Neizvesnost</th><th scope="col">Tipičan obim</th><th scope="col">Šta uraditi na planiranju</th></tr></thead>
  <tbody>
    <tr><th scope="row">0 / ½</th><td>Nema</td><td>Sitna izmena konfiguracije, teksta ili jedne linije koda.</td><td>Brzo usvojiti bez duge priče.</td></tr>
    <tr><th scope="row">1 – 2</th><td>Veoma mala</td><td>Jasna promena na jednom mestu uz poznate testove.</td><td>Jedno glasanje i prelazak dalje.</td></tr>
    <tr><th scope="row">3 – 5</th><td>Umerena</td><td>Standardni tiket u sprintu kroz više fajlova ili slojeva.</td><td>Odlični referentni tiketi za kalibraciju tima.</td></tr>
    <tr><th scope="row">8</th><td>Primetna</td><td>Veća funkcionalnost, eksterni API ili dosta graničnih slučajeva.</td><td>Proveriti kriterijume prihvatanja pre ulaska u sprint.</td></tr>
    <tr><th scope="row">13</th><td>Visoka</td><td>Veliki zadatak sa nepoznanicama; rizičan za jedan sprint.</td><td>Podeliti na 2–3 manja tiketa tokom <a class="link" href="/sr/agile-backlog-refinement/">refinementa backloga</a>.</td></tr>
    <tr><th scope="row">20 / 21+</th><td>Previsoka</td><td>Epik, a ne tiket spreman za sprint.</td><td>Ne unositi u sprint dok se ne podeli vertikalno.</td></tr>
  </tbody>
</table>
</div>
{picture('new-game', 'Izbor između Fibonačijevog i modifikovanog Fibonačijevog špila u Open Planning Pokeru')}

<h2>Standardni ili Modifikovani Fibonači?</h2>
<p>Majk Kon je popularizovao malu izmenu matematičkog niza: zamenu <code>21, 34, 55</code> zaokruženim brojevima <code>20, 40, 100</code>. Razlog je jednostavan — broj <code>21</code> nekome može zvučati kao precizna računica u jedan poen, dok <code>20</code> i <code>40</code> jasno kažu „ovo je gruba procena velikog posla“.</p>
<ul>
  <li><strong>Standardni Fibonači (<code>0, ½, 1, 2, 3, 5, 8, 13</code>)</strong> odgovara timovima koji sve iznad 8 ili 13 ionako dele pre sprinta.</li>
  <li><strong>Modifikovani Fibonači (<code>0, 1, 2, 3, 5, 8, 13, 20, 40, 100</code>)</strong> je odličan za rano procenjivanje roadmapa i epika.</li>
  <li>Uporedi sve skale u alatu <a class="link" href="/sr/story-point-scales/">skale story poena i konvertor</a> ili pročitaj vodič kroz <a class="link" href="/sr/planning-poker-cards/">planning poker karte</a>.</li>
</ul>

<h2>Kako pravilno koristiti Fibonači skalu sa timom</h2>
<ol>
  <li><strong>Ne vezuj Fibonači brojeve za sate.</strong> Pravilo „3 = jedan dan, 5 = dva dana“ uništava relativnu procenu — detaljno objašnjenje je u vodiču <a class="link" href="/sr/story-points-vs-hours/">story poeni ili sati</a>.</li>
  <li><strong>Zakači dva stvarna referentna tiketa.</strong> Izaberite jedan završen zadatak koji je čist <strong>2</strong> i jedan srednji koji je <strong>5</strong>, pa sve novo poredite sa njima.</li>
  <li><strong>Veliki raspon (3 naspram 13) je signal, ne svađa.</strong> Kada se posle tajnog glasanja karte raziđu za dva ili više koraka, neko vidi skrivenu zavisnost koju ostali nisu primetili. Neka najniži i najviši glas govore dva minuta, pa glasajte još jednom.</li>
  <li><strong>Ne upisuj decimalni prosek između karata.</strong> Ako troje glasa 5, a dvoje 8, nemoj upisati <code>6.2</code>. Kratko razgovarajte i izaberite <code>5</code> ili <code>8</code>.</li>
</ol>

<h2>Kada Fibonači nije potreban</h2>
<p>Fibonači najviše pomaže kad tim procenjuje neizvesne razvojne priče i prati <a class="link" href="/sr/velocity-calculator/">brzinu sprinta</a>. Za tim podrške sa ujednačenim kratkim tiketima, praćenje broja završenih tiketa nedeljno ili jednostavne veličine majica (<code>S / M / L</code>) često su brži izbor.</p>
""",
            "faq": [
                ("Zašto u Fibonači špilu nema brojeva 4, 6 i 7?", "Svaki korak u Fibonačijevom nizu raste za oko 60%. Preskakanje međubrojeva sprečava gubljenje vremena na sitne razlike koje niko ne može tačno da predvidi pre rada."),
                ("Treba li uzeti prosek 6.5 kad tim glasa 5 i 8?", "Ne. Upisivanje 6.5 vraća lažnu preciznost. Neka glasači kratko kažu koji rizik vide; ako neizvesnost ostaje, izaberite kartu 8 i idite dalje."),
                ("Koja je najveća Fibonači karta koja sme da uđe u sprint?", "Većina Scrum timova postavlja granicu na 8 (ili povremeno 13 u dvonedeljnom sprintu). Sve od 13 naviše je znak da priču treba podeliti na manje celine."),
                ("Da li je bolje koristiti 20 ili 21 posle 13?", "Oba rade dokle god znače 'preveliko za jedan sprint — podeli pre planiranja'. Modifikovani Fibonači koristi 20 da naglasi da je reč o zaokruženoj gruboj proceni."),
            ],
        },
        "de": {
            "title": "Fibonacci-Schätzung in Agile: Warum die Folge funktioniert",
            "metaTitle": "Fibonacci-Schätzung & Story Points | Open Planning Poker",
            "nav": "Fibonacci-Schätzung",
            "description": "Warum agile Teams die Fibonacci-Folge (1, 2, 3, 5, 8, 13) für Story Points nutzen, was jede Karte bedeutet, modifiziertes Fibonacci und wann man teilt.",
            "lead": "In der Fibonacci-Folge ist jede Zahl die Summe der beiden vorherigen: 1, 2, 3, 5, 8, 13, 21. Agile Teams nutzen diese wachsenden Abstände, um Scheingenauigkeit bei großen, unsicheren Aufgaben zu vermeiden.",
            "body": f"""
<h2>Warum lineare Zahlen bei Software-Schätzungen scheitern</h2>
<p>Hältst du 1 kg in der einen und 2 kg in der anderen Hand, merkst du den Unterschied sofort. Bei 20 kg gegen 21 kg spürt kaum jemand einen Unterschied. In der Psychologie beschreibt das <strong>Webersche Gesetz</strong> diesen Effekt: Wir nehmen Unterschiede relativ zur Gesamtgröße wahr, nicht in festen Einer-Schritten.</p>
<p>Bei Software-Aufgaben ist es genauso. Ob eine Änderung eine 1 oder eine 2 ist, sieht das Team schnell. Ob eine komplexe Zahlungsmigration eine 11 oder 12 ist, kann vorab niemand seriös wissen. Weil Fibonacci-Decks die Zwischenwerte weglassen (keine 4, 6, 7, 9–12), zwingen sie zu klaren Entscheidungen zwischen spürbar verschiedenen Größen.</p>

<h2>Was jede Fibonacci-Karte im Alltag bedeutet</h2>
<div class="table-wrap">
<table>
  <thead><tr><th scope="col">Karte</th><th scope="col">Unsicherheit</th><th scope="col">Typischer Umfang</th><th scope="col">Vorgehen in der Planung</th></tr></thead>
  <tbody>
    <tr><th scope="row">0 / ½</th><td>Keine</td><td>Konfigurationsänderung, Textkorrektur, Einzeiler.</td><td>Kurz bestätigen und weitergehen.</td></tr>
    <tr><th scope="row">1 – 2</th><td>Sehr gering</td><td>Klar abgegrenzte Änderung an einer Stelle mit Tests.</td><td>Einmal abstimmen, keine lange Debatte.</td></tr>
    <tr><th scope="row">3 – 5</th><td>Mittel</td><td>Typische Sprint-Story über mehrere Dateien oder Schichten.</td><td>Ideale Referenz-Tickets für die Team-Skala.</td></tr>
    <tr><th scope="row">8</th><td>Spürbar</td><td>Größeres Feature, externe Schnittstelle oder viele Randfälle.</td><td>Akzeptanzkriterien prüfen; passt es sicher in den Sprint?</td></tr>
    <tr><th scope="row">13</th><td>Hoch</td><td>Großes Paket mit Unbekannten; riskant für einen Sprint.</td><td>Im <a class="link" href="/de/agile-backlog-refinement/">Backlog Refinement</a> in 2–3 Stories teilen.</td></tr>
    <tr><th scope="row">20 / 21+</th><td>Zu hoch</td><td>Epic statt sprintfertiger Story.</td><td>Nicht in den Sprint ziehen; zuerst vertikal schneiden.</td></tr>
  </tbody>
</table>
</div>
{picture('new-game', 'Auswahl zwischen Fibonacci und modifiziertem Fibonacci in Open Planning Poker')}

<h2>Klassisches vs. modifiziertes Fibonacci</h2>
<p>Mike Cohn ersetzte die oberen Werte <code>21, 34, 55</code> bewusst durch <code>20, 40, 100</code>. Eine <code>21</code> wirkt auf Stakeholder oft trügerisch exakt, während <code>20</code> und <code>40</code> sofort signalisieren, dass es sich um eine grobe Größenordnung handelt.</p>
<ul>
  <li><strong>Klassisches Fibonacci (<code>0, ½, 1, 2, 3, 5, 8, 13</code>)</strong> passt für Sprint-Stories, bei denen alles ab 13 ohnehin geteilt wird.</li>
  <li><strong>Modifiziertes Fibonacci (<code>0, 1, 2, 3, 5, 8, 13, 20, 40, 100</code>)</strong> eignet sich fürs grobe Einordnen von Epics und Roadmaps.</li>
  <li>Vergleiche alle Skalen im <a class="link" href="/de/story-point-scales/">Story-Point-Skalen- &amp; Umrechner-Tool</a> oder im Leitfaden <a class="link" href="/de/planning-poker-cards/">Planning-Poker-Karten</a>.</li>
</ul>

<h2>Vier Regeln für saubere Fibonacci-Schätzungen</h2>
<ol>
  <li><strong>Fibonacci-Zahlen niemals in Stunden umrechnen.</strong> Wer „3 = ein Tag, 5 = zwei Tage“ festlegt, verliert den Vorteil relativer Größen — siehe <a class="link" href="/de/story-points-vs-hours/">Story Points vs. Stunden</a>.</li>
  <li><strong>Zwei echte Referenz-Tickets anpinnen.</strong> Wählt eine erledigte kleine Aufgabe als <strong>2</strong> und eine typische Querschnittsaufgabe als <strong>5</strong>.</li>
  <li><strong>Große Sprünge (3 gegen 13) als Wissensgewinn nutzen.</strong> Liegen Karten zwei oder mehr Stufen auseinander, hat jemand eine Abhängigkeit entdeckt. Niedrigste und höchste Stimme sprechen zwei Minuten, danach einmal neu abstimmen.</li>
  <li><strong>Keinen krummen Mittelwert speichern.</strong> Bei drei 5ern und zwei 8ern trägt man keine <code>6,2</code> ein, sondern einigt sich kurz auf <code>5</code> oder <code>8</code>.</li>
</ol>

<h2>Wann Fibonacci nicht nötig ist</h2>
<p>Fibonacci spielt seine Stärke bei Produkt-Backlogs und der <a class="link" href="/de/velocity-calculator/">Sprint-Velocity</a> aus. Bei gleichförmigen Support-Tickets reicht oft der Durchsatz (Tickets pro Woche) oder ein schnelles T-Shirt-Sizing (<code>S / M / L</code>).</p>
""",
            "faq": [
                ("Warum fehlen 4, 6 und 7 im Fibonacci-Deck?", "Jede Fibonacci-Stufe wächst um rund 60 %. Das Weglassen der Zwischenzahlen verhindert endlose Diskussionen über minimale Unterschiede, die vorab niemand exakt kennt."),
                ("Sollen wir bei 5 und 8 einfach den Durchschnitt 6,5 nehmen?", "Nein. Krumm gerundete Mittelwerte erzeugen Scheingenauigkeit. Klärt kurz die Risiken und wählt im Zweifel die 8."),
                ("Bis zu welcher Fibonacci-Karte darf ein Ticket in den Sprint?", "Die meisten Scrum-Teams ziehen die Grenze bei 8 (selten 13 im Zwei-Wochen-Sprint). Alles ab 13 sollte vor dem Sprint kleiner geschnitten werden."),
                ("Ist 20 oder 21 nach der 13 besser?", "Beide funktionieren, solange sie 'zu groß für einen Sprint — vorher teilen' bedeuten. Modifiziertes Fibonacci nutzt 20, um grobe Epic-Schätzungen klar als gerundet zu kennzeichnen."),
            ],
        },
    },
    "agile-backlog-refinement": {
        "kind": "Article",
        "date": DATE,
        "en": {
            "title": "Agile backlog refinement: agenda, sizing and splitting",
            "metaTitle": "Agile Backlog Refinement Guide | Open Planning Poker",
            "nav": "Backlog refinement",
            "description": "How to run agile backlog refinement in 45 minutes: refinement vs sprint planning, Definition of Ready, vertical story splitting and fast estimation.",
            "lead": "Sprint planning drags on for hours when the team sees tickets for the first time during the planning call. A focused 45-minute backlog refinement session clarifies, splits and sizes work days before the sprint starts.",
            "body": f"""
<h2>Backlog refinement vs. sprint planning</h2>
<p>Many teams blur the two meetings together and wonder why everyone is exhausted. Separating discovery from commitment makes both meetings shorter:</p>
<div class="table-wrap">
<table>
  <thead><tr><th scope="col">Focus</th><th scope="col">Backlog refinement</th><th scope="col">Sprint planning</th></tr></thead>
  <tbody>
    <tr><th scope="row">When it happens</th><td>Mid-sprint (45–60 minutes per week).</td><td>First day of the new sprint.</td></tr>
    <tr><th scope="row">Main question</th><td>"Do we understand these items, and how big are they?"</td><td>"Given our capacity, which ready items fit this sprint's goal?"</td></tr>
    <tr><th scope="row">Output</th><td>Clarified acceptance criteria, split stories and story points.</td><td>A sprint goal, a capacity-checked backlog and a committed plan.</td></tr>
    <tr><th scope="row">What happens to unclear items</th><td>Parked with a <em>needs info</em> flag for the Product Owner.</td><td>Never pulled in — they were filtered out in refinement.</td></tr>
  </tbody>
</table>
</div>

<h2>A 45-minute weekly refinement agenda</h2>
<ol>
  <li><strong>Before the meeting (5 min async):</strong> The Product Owner picks 8–12 candidate tickets for the next sprint or two and imports them from <a class="link" href="/planning-poker-for-jira/">Jira</a>, <a class="link" href="/planning-poker-for-github/">GitHub</a>, <a class="link" href="/planning-poker-for-linear/">Linear</a> or <a class="link" href="/planning-poker-for-azure-devops/">Azure DevOps</a>. For distributed teams, turn on <a class="link" href="/async-planning-poker/">async voting</a> a day early.</li>
  <li><strong>Minutes 0–10 — Instant consensus pass:</strong> Reveal pre-voted tickets (or run a 45-second secret vote). Lock in items where cards match immediately.</li>
  <li><strong>Minutes 10–35 — Outliers and edge cases:</strong> Spend 2–3 timed minutes on tickets where votes split (e.g., 3 vs. 13). Capture missing acceptance criteria right in the ticket notes.</li>
  <li><strong>Minutes 35–45 — Split oversized stories &amp; park blockers:</strong> Any ticket landing at 13 or 20+ gets sliced into smaller vertical stories or marked <em>needs more information</em>.</li>
</ol>
{picture('voting', 'Team refining backlog items with a shared countdown timer and hidden cards')}

<h2>A lightweight Definition of Ready (without bureaucracy)</h2>
<p>A Definition of Ready should protect the team from vague work, not block progress with paperwork. Four checks are enough before a ticket gets a final estimate:</p>
<ul>
  <li><strong>Why and for whom:</strong> One clear sentence stating the user or system problem being solved.</li>
  <li><strong>Testable acceptance criteria:</strong> Two to four bullet points describing how the team knows it works.</li>
  <li><strong>External dependencies named:</strong> APIs, designs, feature flags or other teams are identified up front.</li>
  <li><strong>Small enough for one sprint:</strong> Sized at 8 points or fewer on a <a class="link" href="/fibonacci-agile-estimation/">Fibonacci scale</a>.</li>
</ul>

<h2>How to split a 13- or 20-point story the right way</h2>
<p>Avoid splitting horizontally into "Backend ticket" and "Frontend ticket" — neither delivers testable user value on its own and integration bugs hide until the last day of the sprint. Instead, split <strong>vertically</strong>:</p>
<ul>
  <li><strong>By workflow step:</strong> Ship read-only session recap first (5 pts), then Slack/Teams image preview cards (3 pts).</li>
  <li><strong>By business rule:</strong> Support single-issue Jira save-back first (3 pts), then bulk session save and sprint move (5 pts).</li>
  <li><strong>By happy path vs. edge cases:</strong> Core CSV import in story one (3 pts), custom delimiter and malformed-row recovery in story two (2 pts).</li>
</ul>

<h2>Refining 50+ backlog items at once</h2>
<p>When a neglected backlog has dozens of unestimated items, ticket-by-ticket planning poker is too slow. Run a 15-minute <a class="link" href="/magic-estimation/">magic estimation</a> pass first: everyone drags tickets onto card columns in silence, tickets that move three times are flagged automatically, and only those disputed tickets go to a live vote. Once sized, feed the numbers straight into your <a class="link" href="/sprint-planning-tool/">sprint planning budget</a>.</p>
""",
            "faq": [
                ("How much time should a Scrum team spend on backlog refinement?", "Roughly 5% to 10% of sprint capacity — typically one 45-to-60-minute session per week — is enough to keep one to two sprints of ready work ahead of the team."),
                ("Should the whole team attend backlog refinement?", "Yes, whenever possible. Estimates come from the people who build and test the work, and hearing a QA engineer or frontend developer spot an edge case early saves days mid-sprint."),
                ("What do we do when everyone plays the '?' card during refinement?", "Do not guess a number. Mark the ticket as needing more information, assign one person or the Product Owner to answer the open question, and bring it back to the next session."),
                ("Can we run backlog refinement asynchronously?", "Yes. Have everyone cast secret async votes and leave questions on tickets before the meeting, then hold a 20-minute live call exclusively for split votes and story splitting."),
            ],
        },
        "sr": {
            "title": "Agilni backlog refinement: agenda, procena i podela tiketa",
            "metaTitle": "Backlog Refinement u Scrumu (Vodič) | Open Planning Poker",
            "nav": "Backlog refinement",
            "description": "Kako voditi backlog refinement za 45 minuta: razlika u odnosu na planiranje sprinta, Definition of Ready, vertikalna podela priča i brza procena.",
            "lead": "Planiranje sprinta traje satima kada tim prvi put vidi tikete tek na samom sastanku za planiranje. Fokusiran backlog refinement od 45 minuta razjašnjava, deli i procenjuje zadatke danima pre početka sprinta.",
            "body": f"""
<h2>Backlog refinement naspram planiranja sprinta</h2>
<p>Mnogi timovi spoje ova dva sastanka u jedan maratonski poziv. Kada odvojiš razumevanje posla od preuzimanja obaveze za sprint, oba sastanka postaju duplo kraća:</p>
<div class="table-wrap">
<table>
  <thead><tr><th scope="col">Fokus</th><th scope="col">Backlog refinement</th><th scope="col">Planiranje sprinta</th></tr></thead>
  <tbody>
    <tr><th scope="row">Kada se održava</th><td>Sredinom sprinta (45–60 minuta nedeljno).</td><td>Prvog dana novog sprinta.</td></tr>
    <tr><th scope="row">Glavno pitanje</th><td>„Da li razumemo ove tikete i koliko su veliki?“</td><td>„Uz naš kapacitet, koji spremni tiketi staju u cilj sprinta?“</td></tr>
    <tr><th scope="row">Rezultat</th><td>Jasni kriterijumi prihvatanja, podeljeni tiketi i story poeni.</td><td>Cilj sprinta, proveren budžet poena i dogovoren plan.</td></tr>
    <tr><th scope="row">Šta sa nejasnim tiketima</th><td>Označavaju se sa <em>treba više informacija</em> za Product Ownera.</td><td>Uopšte ne ulaze u razmatranje jer su filtrirani ranije.</td></tr>
  </tbody>
</table>
</div>

<h2>Agenda za efikasan refinement od 45 minuta</h2>
<ol>
  <li><strong>Pre sastanka (5 min asinhrono):</strong> Product Owner bira 8–12 kandidata za naredni sprint i uvozi ih iz <a class="link" href="/sr/planning-poker-for-jira/">Jire</a>, <a class="link" href="/sr/planning-poker-for-github/">GitHuba</a>, <a class="link" href="/sr/planning-poker-for-linear/">Lineara</a> ili <a class="link" href="/sr/planning-poker-for-azure-devops/">Azure DevOpsa</a>. Za remote timove uključi <a class="link" href="/sr/async-planning-poker/">asinhrono glasanje</a> dan ranije.</li>
  <li><strong>Minuti 0–10 — Brzi konsenzus:</strong> Otkrij unapred date glasove (ili pusti tajno glasanje od 45 sekundi) i odmah zatvori tikete gde se karte poklapaju.</li>
  <li><strong>Minuti 10–35 — Rasponi i skriveni rizici:</strong> Posveti 2–3 minuta uz tajmer tiketima gde su se glasovi razišli (npr. 3 i 13). Zapiši dopunjene kriterijume direktno u beleške.</li>
  <li><strong>Minuti 35–45 — Podela prevelikih priča:</strong> Svaki tiket od 13 ili 20+ poena podelite na manje vertikalne priče ili ga parkirajte za dodatne informacije.</li>
</ol>
{picture('voting', 'Tim procenjuje stavke backloga uz zajednički tajmer i skrivene karte')}

<h2>Lagani Definition of Ready (bez birokratije)</h2>
<p>Definition of Ready treba da štiti tim od nejasnih zahteva, a ne da koči rad papirologijom. Četiri kratke provere su dovoljne pre konačne procene:</p>
<ul>
  <li><strong>Zašto i za koga:</strong> Jedna jasna rečenica koji korisnički ili sistemski problem rešavamo.</li>
  <li><strong>Proverljivi kriterijumi prihvatanja:</strong> Dve do četiri tačke po kojima znamo da je zadatak gotov.</li>
  <li><strong>Poznate spoljne zavisnosti:</strong> Eksterni API-ji, dizajn ili drugi timovi su navedeni unapred.</li>
  <li><strong>Dovoljno malo za jedan sprint:</strong> Procenjeno na 8 poena ili manje na <a class="link" href="/sr/fibonacci-agile-estimation/">Fibonači skali</a>.</li>
</ul>

<h2>Kako pravilno podeliti priču od 13 ili 20 poena</h2>
<p>Izbegavaj horizontalnu podelu na „Backend tiket“ i „Frontend tiket“ — nijedan sam za sebe ne donosi proverljivu vrednost korisniku, a problemi integracije isplivaju poslednjeg dana sprinta. Deli <strong>vertikalno</strong>:</p>
<ul>
  <li><strong>Po koraku toka:</strong> Prvo read-only link za rezime sesije (5 poena), zatim bogate preview kartice za Slack i Teams (3 poena).</li>
  <li><strong>Po poslovnom pravilu:</strong> Prvo čuvanje jednog tiketa nazad u Jiru (3 poena), zatim masovno čuvanje i prebacivanje u sprint (5 poena).</li>
  <li><strong>Glavni tok pa granični slučajevi:</strong> Osnovni CSV uvoz u prvoj priči (3 poena), prilagođeni separatori i oporavak od loših redova u drugoj (2 poena).</li>
</ul>

<h2>Kako srediti zapušten backlog od 50+ tiketa</h2>
<p>Kada u backlogu čeka pedeset neprocenjenih stavki, klasičan planning poker tiket po tiket je prespor. Pokreni 15 minuta <a class="link" href="/sr/magic-estimation/">magične procene</a>: tim u tišini raspoređuje tikete po kolonama karata, sporni tiketi se automatski obeležavaju i samo o njima glasate uživo. Gotove brojke zatim direktno ulaze u <a class="link" href="/sr/sprint-planning-tool/">alat za planiranje sprinta</a>.</p>
""",
            "faq": [
                ("Koliko vremena Scrum tim treba da troši na backlog refinement?", "Oko 5% do 10% kapaciteta sprinta — najčešće jedan sastanak od 45 do 60 minuta nedeljno — sasvim je dovoljno da tim uvek ima spreman posao za jedan do dva naredna sprinta."),
                ("Da li ceo tim treba da učestvuje na refinementu?", "Da, kad god je izvodljivo. Procenu daju ljudi koji grade i testiraju softver, a kad QA ili frontend developer rano primeti granični slučaj, štede se dani usred sprinta."),
                ("Šta raditi kad više ljudi odigra kartu '?' na refinementu?", "Nemojte nagađati broj. Označite da tiket traži više informacija, zadužite jednu osobu ili Product Ownera za odgovor i vratite tiket na sledeću sesiju."),
                ("Može li backlog refinement da se radi asinhrono?", "Da. Neka svi pre sastanka daju tajne asinhrone glasove i ostave pitanja, pa održite kratak poziv od 20 minuta isključivo za podeljene glasove i deljenje velikih priča."),
            ],
        },
        "de": {
            "title": "Agiles Backlog Refinement: Agenda, Schätzung und Story-Splitting",
            "metaTitle": "Backlog Refinement in Scrum (Leitfaden) | Open Planning Poker",
            "nav": "Backlog Refinement",
            "description": "Agiles Backlog Refinement in 45 Minuten: Unterschied zum Sprint Planning, Definition of Ready, vertikales Story-Splitting und schnelles Schätzen.",
            "lead": "Sprint Planning zieht sich über Stunden, wenn das Team die Tickets erst im Planungs-Call zum ersten Mal sieht. Ein fokussiertes 45-Minuten-Refinement klärt, teilt und schätzt Aufgaben Tage vor Sprintbeginn.",
            "body": f"""
<h2>Backlog Refinement vs. Sprint Planning</h2>
<p>Werden beide Termine vermischt, entstehen zähe Marathon-Meetings. Trennt man inhaltliche Klärung und Sprint-Zusage sauber, werden beide Runden deutlich kürzer:</p>
<div class="table-wrap">
<table>
  <thead><tr><th scope="col">Aspekt</th><th scope="col">Backlog Refinement</th><th scope="col">Sprint Planning</th></tr></thead>
  <tbody>
    <tr><th scope="row">Zeitpunkt</th><td>Mitten im laufenden Sprint (45–60 Min. pro Woche).</td><td>Am ersten Tag des neuen Sprints.</td></tr>
    <tr><th scope="row">Kernfrage</th><td>„Verstehen wir diese Tickets und wie groß sind sie?“</td><td>„Welche geschätzten Tickets passen mit unserer Kapazität zum Sprint-Ziel?“</td></tr>
    <tr><th scope="row">Ergebnis</th><td>Klare Akzeptanzkriterien, geschnittene Stories und Story Points.</td><td>Sprint-Ziel, geprüftes Punkte-Budget und verbindlicher Plan.</td></tr>
    <tr><th scope="row">Unklare Tickets</th><td>Werden mit <em>braucht Infos</em> an den Product Owner zurückgegeben.</td><td>Kommen gar nicht erst auf den Tisch.</td></tr>
  </tbody>
</table>
</div>

<h2>Eine bewährte 45-Minuten-Agenda</h2>
<ol>
  <li><strong>Vor dem Termin (5 Min. asynchron):</strong> Der Product Owner wählt 8–12 Kandidaten für die nächsten Sprints und importiert sie aus <a class="link" href="/de/planning-poker-for-jira/">Jira</a>, <a class="link" href="/de/planning-poker-for-github/">GitHub</a>, <a class="link" href="/de/planning-poker-for-linear/">Linear</a> oder <a class="link" href="/de/planning-poker-for-azure-devops/">Azure DevOps</a>. Bei verteilten Teams startet einen Tag vorher das <a class="link" href="/de/async-planning-poker/">asynchrone Abstimmen</a>.</li>
  <li><strong>Minute 0–10 — Schneller Konsens-Durchlauf:</strong> Vorab abgegebene Stimmen aufdecken (oder 45 Sekunden geheim abstimmen) und eindeutige Tickets sofort abschließen.</li>
  <li><strong>Minute 10–35 — Ausreißer und Randfälle:</strong> 2–3 Minuten mit Timer für geteilte Abstimmungen (z. B. 3 gegen 13). Fehlende Kriterien direkt festhalten.</li>
  <li><strong>Minute 35–45 — Große Stories teilen &amp; Blocker parken:</strong> Alles ab 13 oder 20+ Punkten vertikal aufteilen oder als <em>braucht mehr Informationen</em> markieren.</li>
</ol>
{picture('voting', 'Team beim Backlog Refinement mit gemeinsamem Countdown-Timer und verdeckten Karten')}

<h2>Eine schlanke Definition of Ready (ohne Bürokratie)</h2>
<p>Vier kurze Prüfpunkte reichen völlig aus, bevor ein Ticket seine endgültige Schätzung bekommt:</p>
<ul>
  <li><strong>Warum und für wen:</strong> Ein klarer Satz zum Nutzer- oder Systemproblem.</li>
  <li><strong>Prüfbare Akzeptanzkriterien:</strong> Zwei bis vier Stichpunkte, woran das Team erkennt, dass die Story fertig ist.</li>
  <li><strong>Externe Abhängigkeiten benannt:</strong> Schnittstellen, Designs, Feature-Flags oder Nachbarteams sind bekannt.</li>
  <li><strong>Klein genug für einen Sprint:</strong> Maximal 8 Punkte auf der <a class="link" href="/de/fibonacci-agile-estimation/">Fibonacci-Skala</a>.</li>
</ul>

<h2>Wie man 13er- und 20er-Stories richtig teilt</h2>
<p>Vermeide horizontale Schnitte in „Backend-Ticket“ und „Frontend-Ticket“ — keines liefert allein testbaren Nutzen, und Integrationsfehler tauchen erst am letzten Sprint-Tag auf. Schneide stattdessen <strong>vertikal</strong>:</p>
<ul>
  <li><strong>Nach Prozessschritt:</strong> Zuerst den schreibgeschützten Rückblick-Link liefern (5 Punkte), danach Vorschaukarten für Slack und Teams (3 Punkte).</li>
  <li><strong>Nach Geschäftsregel:</strong> Erst einzelnes Jira-Zurückspeichern (3 Punkte), dann Sammelspeichern und Sprint-Verschiebung (5 Punkte).</li>
  <li><strong>Standardfall vor Sonderfällen:</strong> Basis-CSV-Import in Story eins (3 Punkte), Sonderzeichen und Fehlerzeilen in Story zwei (2 Punkte).</li>
</ul>

<h2>50+ Backlog-Einträge auf einmal vorsortieren</h2>
<p>Bei einem großen, ungeschätzten Backlog dauert Einzel-Voting zu lange. Starte mit 15 Minuten <a class="link" href="/de/magic-estimation/">Magic Estimation</a>: Alle ziehen Tickets still auf Kartenspalten, strittige Karten werden automatisch markiert und nur diese gehen ins reguläre Voting. Die fertigen Punkte fließen direkt in dein <a class="link" href="/de/sprint-planning-tool/">Sprint-Planungsbudget</a>.</p>
""",
            "faq": [
                ("Wie viel Zeit sollte ein Scrum-Team fürs Backlog Refinement einplanen?", "Rund 5 % bis 10 % der Sprint-Kapazität — meist ein 45- bis 60-Minuten-Termin pro Woche — genügen, um ein bis zwei Sprints an vorbereiteten Stories vorzuhalten."),
                ("Sollte das gesamte Entwicklerteam am Refinement teilnehmen?", "Ja. Schätzungen stammen von den Menschen, die entwickeln und testen. Wenn QA oder Frontend früh einen Randfall entdecken, spart das mitten im Sprint oft Tage."),
                ("Was tun, wenn mehrere Personen die Karte '?' legen?", "Keine Zahl raten. Ticket als 'braucht mehr Informationen' markieren, offene Frage klären lassen und beim nächsten Refinement erneut abstimmen."),
                ("Funktioniert Backlog Refinement auch asynchron?", "Ja. Alle stimmen vorab geheim ab und notieren Fragen; der anschließende Live-Call dauert dann oft nur noch 20 Minuten für Ausreißer und Story-Splitting."),
            ],
        },
    },
}

# Spisak izmena

Sve važne izmene u Open Planning Pokeru su zapisane u ovom fajlu. Ovo je prevod engleskog `CHANGELOG.md`; svako izdanje mora postojati u oba.

Format prati [Keep a Changelog](https://keepachangelog.com/sr/1.0.0/), a verzije [semantičko verzionisanje](https://semver.org/lang/sr/).

## [Neobjavljeno]

## [3.11.3] — 2026-12-23

Uvoz iz Azure DevOps-a za projekte sa Basic procesom.

### Ispravljeno
- **Azure DevOps**: projekti sa **Basic** procesom prikazuju svoje Issue stavke; ranije je uvoz uvek javljao da nema tiketa. Pronalaze se i prilagođeni tipovi stavki backloga

### Za programere
- Dokumentacija integracija navodi koje stavke vraća podrazumevani Azure DevOps upit i da se povezati može samo poslovnim ili školskim nalogom

## [3.11.2] — 2026-12-23

Svi izvori za uvoz na prvi pogled i pouzdanije povezivanje sa Azure DevOps-om.

### Ispravljeno
- Dijalog **Uvoz tiketa** prikazuje svih šest izvora odjednom; GitHub, Linear i Azure DevOps više nisu sakriveni iza bočnog skrolovanja
- Nazivi izvora se lakše čitaju, u svetloj i tamnoj temi
- **Azure DevOps**: kad jedna organizacija odbije pristup, projekti iz ostalih organizacija se i dalje prikazuju

### Za programere
- Neuspeli pozivi ka GitHub-u, Linear-u i Azure DevOps-u upisuju se u log sa hostom i statusom, nikad sa tokenom

## [3.11.1] — 2026-12-22

Mala ispravka Bitcrafta linkova i ažurirana uputstva za pokretanje.

### Ispravljeno
- **Bitcrafta** linkovi na sajtu i u aplikaciji ponovo otvaraju stranicu; ranije je Bitcraftin server na njih odgovarao greškom

### Za programere
- README i uputstva za pokretanje odgovaraju kodu. Backend se pokreće sa `docker compose up -d --build openplanningpoker.fusion.gateway`; `dotnet run` je za pojedinačan servis
- `launchSettings.json`: Game Engine na 9091, User Management na 9090, gateway na 10010; servisi koriste PostgreSQL i Redis na `localhost`
- Hot Chocolate paketi ažurirani na 16.8.3

## [3.11.0] — 2026-12-20

Microsoft Teams i Slack integracije koje rade ono što sajt kaže, GitHub, Linear i Azure DevOps uključeni pri svakom deployu i link „Razvija Bitcrafta”.

### Dodato
- **Microsoft Teams**: tab sa igrom prati Teams temu (tamna i tema visokog kontrasta u Teamsu daju tamnu temu aplikacije). U bočnom panelu sastanka **Share to stage** stavlja igru na glavni ekran sastanka za sve. Za deljenje na ekran sastanka treba paket koji vaša organizacija napravi sa svojim Microsoft Entra ID-jem; javni paket ima bočni panel i temu (vidi `docs/integrations.md`)
- **Slack**: `/poker help` (i `?`, `-h`, `--help`) prikazuje kako se koristi komanda, samo vama, i ne pravi igru
- **„Razvija Bitcrafta”** u podnožju sajta i aplikacije, sa linkom na Bitcraftinu studiju slučaja o Open Planning Pokeru

### Ispravljeno
- **GitHub, Linear i Azure DevOps** uvoz i čuvanje procene su u produkciji bili isključeni čak i sa postavljenim tajnama: Deploy OPP ih nije prosleđivao Game Engineu
- **Preuzimanje Teams paketa**: `open-planning-poker-teams.zip` se ponovo kači uz svako izdanje, pa link za preuzimanje na sajtu i u dokumentaciji radi
- **Rezimei sesija i retrospektiva za Microsoft Teams Workflows** webhookove šalju se kao Adaptive Card; ranije ih je Workflows primao pa odbacivao
- **Slack**: kad se aplikacija ukloni iz workspacea ili joj se opozove token, sačuvani bot token se briše. Dugme **Join** u Slacku više ne prikazuje upozorenje

### Za programere
- Smoke test integracija (`.github/scripts/integrations-smoke.sh`, workflow `integrations-smoke.yaml`): posle svakog deploya i izdanja, i jednom dnevno, proverava da svaka integracija koju sajt reklamira radi u produkciji. Greška otvara jedan issue sa labelom `integrations`. Svaka stranica `planning-poker-for-<slug>.html` mora imati proveru
- Slack: novi endpointi `POST /integrations/slack/events` i `/integrations/slack/interactions`; manifest dobija `event_subscriptions` i `interactivity`. **Posle deploya zalepite manifest u api.slack.com i sačuvajte ga**
- Teams: manifest 2.2.0; TeamsJS helper je u `src/app/shared/teams-sdk.ts`. `build-package.sh` dodaje `webApplicationInfo` i dozvole za ekran sastanka kad je postavljen `TEAMS_ENTRA_APP_ID`
- Uklonjeni ostaci Teams bota (`ChatProviders.Teams`, `ChatPost.ServiceUrl` u kodu; kolona ostaje)
- Node 24 LTS u Docker slikama i CI-ju; unit testovi aplikacije rade na Vitestu umesto Karme i pokreću se u CI-ju
- `OpenPlanningPoker.Shared` 1.3.0 na net10.0, koriste ga sva tri servisa; Hot Chocolate 16.8.2, Microsoft.* 10.0.16; MediatR ostaje na 12.x (poslednje Apache-2.0 izdanje)
- Zakrpljena npm bezbednosna upozorenja u aplikaciji, e2e testovima i promo videu

## [3.10.0] — 2026-12-18

Novi vodiči na sajtu o proceni, Slacku, Microsoft Teamsu i retrospektivama, feed bloga i ispravke koje pomažu pretraživačima da indeksiraju prave stranice.

### Dodato
- **Vodiči na sajtu**: story poeni naspram sati, procena Fibonačijevim nizom, refinement backloga, planning poker u Slacku (`/poker`) i u Microsoft Teamsu i šabloni za sprint retrospektivu, na engleskom, srpskom i nemačkom
- **Duže stranice** za Jiru (polja za story poene, primeri JQL-a, komentar koji se čuva uz procenu), GitHub, Linear, Azure DevOps, magic estimation, planiranje sprinta, Scrum procenu za početnike, planning poker na daljinu i poređenje alata, svaka sa kratkim pitanjima i odgovorima
- **„Više od glasanja”** na početnoj strani: integracije, Slack i Teams, magic estimation, kapacitet i retrospektive, organizacije i javni API na jednom mestu. Integracije i Blog su u zaglavlju
- **Feed bloga** u Atom formatu za svaki jezik: `/blog/feed.xml`, `/sr/blog/feed.xml` i `/de/blog/feed.xml`

### Ispravljeno
- Sobe za igru, sobe timova, retrospektive i rezimei sesija se više ne nude pretraživačima; nude se samo ulazne stranice aplikacije (`/`, `/game`, `/team`, `/org`), i one imaju ispravan canonical link
- Stranica 404 je imala dve suprotne robots oznake, a serveri su slali zaglavlje „index” i na stranicama 404; interni API i nadzor sada šalju „noindex”
- Nove stranice se posle svakog deploya prijavljuju Bingu i drugim IndexNow pretraživačima; ranije je fajl sa ključem nedostajao i prijave su odbijane
- Kraći naslovi i opisi stranica, pa ih rezultati pretrage više ne seku

### Za programere
- `Microsoft.Bcl.Cryptography` je fiksiran na 10.0.16 u Game Engineu, gatewayu i `OpenPlanningPoker.Shared` (GHSA-jhxf-6qff-p2jg, stiže preko JwtBearera). `OpenPlanningPoker.Shared` 1.2.1 ima ispravku; servisi ostaju na 1.1.0
- Deploy workflowi primaju opcioni secret `INDEX_NOW`; build sajta upisuje fajl sa ključem, a workflowi šalju URL-ove iz sitemapa na `api.indexnow.org`
- `/sitemap.xml` aplikacije (Game Engine) navodi `/`, `/game`, `/team` i `/org` i nema `lastmod`
- JSON-LD sajta: `@id` i `mainEntityOfPage` na svakom članku, `BlogPosting` za blog, bez `HowTo`; `WebApplication` aplikacije je povezan sa organizacijom sa sajta

## [3.9.0] — 2026-11-27

Vidi ko je šta promenio u sobi, sobi tima i organizaciji, uz aplikaciju na Angularu 22 i backend na Hot Chocolate 16.

### Dodato
- **Dnevnik aktivnosti** ([#20](https://github.com/bokunda/open-planning-poker/issues/20)): voditelji i suvoditelji vide ko je otkrio ili obrisao glasove, izmenio ili obrisao tikete, promenio špil ili opcije i uklonio ili unapredio igrače, u panelu „Aktivnosti” u sobi. Vlasnici timova vide članstvo, referentne tikete, API tokene i webhookove u sobi tima, a administratori organizacije članove, uloge i timove na stranici organizacije. Zapisi se čuvaju 90 dana; glasovi se nikad ne beleže

### Izmenjeno
- **Aplikacija na Angularu 22** (sa 21) sa Angular Materialom 22 i TypeScriptom 6.0. Za igrače se ništa ne menja

### Ispravljeno
- Emoji reakcije rade i igračima koji otvore sobu preko linka: tok reakcija se otvarao pre nego što su se pridružili, pa ga je server odbijao i nisu videli reakcije
- Ikonice koje su nedostajale u retrospektivi („Sprint u brojkama”, „Otkrij sve kartice”, „Pokreni glasanje tačkicama”, „Završi glasanje i prikaži rezultate”, meniji kartica) i na još par mesta prikazivale su se kao čudni znakovi; font ikonica ih sada ima
- U spisku članova sobe tima oznake „Vlasnik” i „Ti” više ne izlaze iz kartice kod dugih imena

### Za programere
- Game Engine upisuje tabelu `audits` (migracija `AddAuditLog` menja njen oblik): komande implementiraju `IAuditedRequest`, a `AuditBehavior` upisuje zapis posle uspešnog handlera; servisi pozivaju `IAuditLog`. Novi upit `activityLog(scope, scopeId, before, take)` sa proverom pristupa po opsegu. Vidi `docs/audit-logs.md`
- Za build aplikacije treba Node.js 22.22.3 ili 24.15 ili noviji (Angular CLI 22)
- Hot Chocolate 16.7.7 u oba podgrafa, u zajedničkom paketu i u gatewayu. Gateway prelazi na Fusion v2: služi `gateway.far` (sastavljen Nitro CLI-jem pomoću `backend/open-planning-poker-graphql-gateway/compose-gateway.sh`) umesto `gateway.fgp`, a ime i URL svakog podgrafa su u njegovom `schema-settings.json`
- Bajtovi izveštaja i izvoza retroa su tipa `[UnsignedByte!]!` (ranije `[Byte!]!`); vrednosti su iste
- `OpenPlanningPoker.Shared` 1.2.0 je izgrađen za Hot Chocolate 16; servisi ostaju na 1.1.0 dok se ne objavi

## [3.8.1] — 2026-11-26

Novi fontovi u aplikaciji, na sajtu i u PDF izveštajima, sa manjim fajlovima fontova.

### Izmenjeno
- **Novi fontovi**: Red Hat Display za naslove i brojeve na kartama, Red Hat Text za tekst i Red Hat Mono za ključeve tiketa, tajmer i kodove, u aplikaciji, na sajtu, u PDF izveštajima i na slici pregleda rezimea. Fajlovi fontova su manji nego ranije

## [3.8.0] — 2026-11-22

Gradi na procenama svog tima uz javni API, uporedi timove u organizaciji i uzmi opcionu AI pomoć koja nikad ne bira kartu.

### Dodato
- **Javni API i webhookovi**: vlasnici timova prave API tokene i čitaju sesije, tikete i procene tima na `https://ge.openplanningpoker.com/api/v1`. Potpisani webhookovi za `ticket.estimated` i `session.finished`, sa ponovnim pokušajima i poslednjih 20 isporuka u timskoj sobi. Dokumentacija na `/public-api/`
- **AI asistent** (opciono, isključen dok server nema API ključ i host ga ne uključi): provera jasnoće pre glasanja, ideje za podelu tiketa koji je tim ocenio kao prevelik i sažetak diskusije u jednoj rečenici za Jira komentar i PDF izveštaj. Nikad ne predlaže kartu
- **Organizacije**: više timskih soba jedne kompanije na jednom mestu, link za poziv, uloge administrator i član, i slaganje u prvom glasanju, ponovna glasanja i brzina svih timova jedno pored drugog uz CSV preuzimanje
- **Sajt**: kalkulator brzine i kapaciteta, skale story pointsa sa konverterom veličina majica, stranice za Jiru, GitHub, Linear i Azure DevOps, timove na daljinu, Scrum početnike, magičnu procenu i planiranje sprinta, pošteno poređenje alata za planning poker i blog
- Posete i sobe po stranici sajta, brojane bez kolačića, u Grafana izveštaju

### Ispravljeno
- Game engine ograničava zahteve javnog API-ja po tokenu i brojanje poseta po adresi

### Za programere
- Migracije `AddPublicApi`, `AddAiAssistant`, `AddOrganizations`
- Opciona tajna `ANTHROPIC_API_KEY` za deploy; Prometheus čuva 45 dana
- Mobilna Lighthouse provera svih stranica sajta u CI-ju

## [3.7.0] — 2026-11-21

Vodi retrospektivu sprinta u istoj timskoj sobi, uz brojke svog tima.

### Dodato
- **Retrospektive sprinta**: vlasnik tima pokreće retrospektivu sprinta iz timske sobe, sa šablonom Dobro / Za poboljšanje / Ideje, Počni / Prestani / Nastavi, Ljut / Tužan / Srećan ili 4L. Svi iz sobe sprinta ulaze preko linka, i gosti, i svi odmah vide svaku promenu
- **Pisanje u tišini**: svako vidi samo svoje kartice i broj kartica po koloni dok ih host ne otkrije. Imena ostaju skrivena osim ako ih host ne prikaže
- **Grupisanje i glasanje**: prevuci slične kartice jednu na drugu (ili preko menija kartice na telefonu) i imenuj grupu, pa rasporedi tačkice (podrazumevano po 3). Tačkice su skrivene do rezultata, a onda se kartice ređaju po broju tačkica
- **Akcije** sa zaduženom osobom, za karticu ili celu retrospektivu. Otvorene akcije se vraćaju na sledećoj retrospektivi i ostaju u timskoj sobi dok se ne završe
- **Sprint u brojkama**: procenjeni i planirani poeni, brzina poslednjih sprintova, tiketi koji su trajali mnogo duže ili kraće od svoje karte i tiketi u koje tim nije bio siguran. Svaka činjenica postaje kartica jednim klikom
- **Preuzimanje retrospektive** kao Markdown ili PDF i kratak sažetak na Slack ili Teams webhook tima

### Ispravljeno
- PDF izveštaj i slika za pregled rezimea nisu radili kad naziv igre ili tiketa sadrži emodži
- Jira table i sprintovi su tražili ponovno povezivanje odmah posle povezivanja: aplikacija sada traži od Jire dozvole za table i sprintove. Povezani igrači još jednom povezuju Jiru
- „Post the session summary” i „Save all estimates to the tracker” se prikazuju samo kad mogu nešto da urade

### Za programere
- Migracija `AddRetros`

## [3.6.0] — 2026-11-18

Podeli kako je sesija prošla i učini sobu da izgleda kao soba tvog tima.

### Dodato
- **Podeli rezime**: host iz menija sobe uključuje link koji može samo da se čita. Prikazuje tikete, konačne procene, ukupno poena, procenat konsenzusa i trajanje diskusije. Bez opisa, beleški i pojedinačnih glasova; imena samo ako ih host dozvoli. Kad se deljenje isključi, link prestaje da radi
- **Pregled linka**: link do rezimea u Slacku, Teams-u ili mailu prikazuje karticu sa imenom sobe i tri broja. Link poziva u igru prikazuje „Pridruži se „ime sobe” — planning poker” na jeziku posetioca
- **Konfete na konsenzus** kad svi izaberu istu kartu, uz „3 zaredom!” od trećeg puta. Poštuje smanjene animacije; host može da ih isključi
- **Izgled sobe**: šest tema stola koje svi u sobi vide, zimske poleđine karata od 1. decembra do 6. januara i emoji avatar koji svaki igrač bira
- **Pokreni ovo sa svojim timom**: posle sesije gost vidi karticu, najviše jednom nedeljno, koja otvara novu sobu sa istim špilom
- **Bedž** za README ili sajt, svetli i tamni, sa Markdown i HTML kodom na stranici za podršku

### Ispravljeno
- Promena opcije diskusije u meniju sobe (beleške, reakcije, tajmer) nije uspevala na serveru

### Za programere
- Migracija `AddRecapsAndRoomLook`
- `GET /recap/{token}/card.png` na game engine-u

## [3.5.0] — 2026-11-18

Rasporedi dugačak backlog za nekoliko minuta i isplaniraj šta staje u sprint na osnovu brojki svog tima.

### Dodato
- **Sortiraj backlog**: tabla sa po jednom kolonom za svaku kartu. Igrači bez razgovora prevlače tikete na kartu za koju misle da odgovara; na telefonu tiket se premešta preko njegovog ⋮ menija. Svi odmah vide svaki potez
- **Diskusija**: tiket pomeren tri puta, ili koji je drugi igrač premestio na drugu kartu, dobija oznaku za razgovor. Host može da pokrene glasanje o njemu ili da ukloni oznaku
- **Primeni procene**: host jednim potezom pretvara kolone u konačne procene. Tiketi sa oznakom se preskaču. Procene se računaju u velocity, PDF, CSV i istoriju referenci kao i one iz glasanja
- **Sačuvaj sve procene u alat**: svaki povezani tiket sa konačnom procenom čuva se redom u Jiru, GitHub, Linear ili Azure DevOps, uz prikaz napretka i ponovni pokušaj za neuspešne
- **Planiraj sprint** u timskoj sobi: dužina sprinta i dostupni dani svakog člana, budžet poena iz poslednjih sprintova (poeni po čovek-danu kada su dani poznati), tiketi izabrani za sprint sa trakom popunjenosti i kopija plana kao tekst
- **Premesti u Jira sprint**: planirani Jira issue-i idu u aktivan ili budući sprint table, preko Jira veze vlasnika

### Za programere
- Migracije `AddSortingBoard` i `AddSprintPlan`

## [3.4.0] — 2026-11-18

Bolje diskusije posle otkrivanja karata, referentni tiketi za timske sobe, još tri alata za tikete, statistika procena i sve što treba za objavljivanje u prodavnicama.

### Dodato
- **Pitaj krajnje glasove**: posle velikog raspona, najniži i najviši glas mogu da dodaju kratku belešku zašto su izabrali kartu. Svi je vide pored rezultata, a ide i u PDF izveštaj i u Jira komentar
- **Tajmer za diskusiju**: opcija sobe (2, 3 ili 5 minuta) koja kreće sa otkrivanjem karata, a onda pita „glasati ponovo ili dalje?”
- **Provera sigurnosti**: posle konačne procene igrači ocenjuju koliko su sigurni, od 1 do 5. Tiketi ispod 3 su označeni u listi tiketa, PDF-u i CSV-u
- **Reakcije**: 👍 🤔 ☕ 🎉 😂 👀 kratko lebde iznad stola. Ne čuvaju se i poštuju „smanji pokrete”
- **Karte „?” i pauza**: broje se odvojeno od brojeva. Kada pola sobe nije sigurno, host može da označi tiket sa „treba više informacija”; kada pola traži pauzu, host dobija predlog
- **Referentni tiketi u timskim sobama**: zakači procenjeni tiket kao primer za njegovu kartu (dva po karti, sa beleškom). Tokom glasanja panel Reference ih prikazuje uz do tri slična tiketa iz ranijih sprintova
- **Istorija procena**: pretraži sve procenjene tikete tima po nazivu, ključu ili opisu, filtriraj po karti i zakači iz rezultata
- **GitHub, Linear i Azure DevOps**: poveži jednom, uvezi issue-e iz repozitorijuma, tima ili projekta i sačuvaj dogovorenu procenu nazad posle otkrivanja. Svaki alat se pojavljuje kada ga server ima podešenog
- **Kako su prošle sesije**: po sprintu u timskoj sobi, udeo tiketa dogovorenih iz prvog glasanja, ponovna glasanja po tiketu, vreme diskusije i tiketi kojima treba više informacija. Samo brojke tima, nikad po igraču
- **Tačnost procena**: koliko su Jira tiketi svake karte zaista trajali, sa medijanom, rasponom i tiketima koje vredi pogledati na retrospektivi
- **Rezime sesije**: host može da objavi kratak rezime sesije u Slack thread igre, ili u Slack ili Teams kanal preko dolaznog webhooka tima
- **Procena Jira issue-a iz Jire**: aplikacija sa panelom u Jira issue-u otvara igru sa tim issue-om kao prvim tiketom, spremnu za „Save to KEY”
- **Stranice integracija, privatnosti, podrške i uslova korišćenja** na sajtu, na engleskom, srpskom i nemačkom

### Promenjeno
- Opcije sobe: nove opcije za diskusiju su u meniju Soba. Beleške krajnjih glasova i reakcije su podrazumevano uključene, a provera sigurnosti i tajmer za diskusiju isključeni
- Paket Teams aplikacije (2.1.0) vodi na novu politiku privatnosti i uslove korišćenja

### Za programere
- Migracije `AddFacilitation`, `AddTeamAnchors`, `AddTrackers` i `AddInsights`. Postojeće veze tiketa su označene kao Jira
- Novi secrets za alate za tikete: `GH_TRACKER_CLIENT_ID/SECRET`, `LINEAR_CLIENT_ID/SECRET`, `AZURE_DEVOPS_CLIENT_ID/SECRET` (vidi `docs/integrations.md`). Spiskovi za prijave u prodavnice su u `docs/integrations/marketplace.md`

## [3.3.0] — 2026-11-17

Microsoft Teams za svaku organizaciju: Open Planning Poker je sada tab u Teams-u.

### Dodato
- **Microsoft Teams tab**: dodaj Open Planning Poker na sastanak, u kanal ili chat. Pokreni novu igru u tabu (ti postaješ host) ili prikaži igru koju već imaš. Svi glasaju iz taba, u bočnom panelu ili na sceni sastanka, u sažetom prikazu bez zaglavlja i footera sajta
- **Za Teams administratore**: paket aplikacije `open-planning-poker-teams.zip` je priložen uz svako izdanje. Otpremi ga jednom u Teams admin centru; ne traži Azure podešavanja ni registraciju

### Izmenjeno
- Teams bot i njegovo proširenje za poruke zamenjeni su tabom. Tražili su Azure bota u našoj Microsoft 365 organizaciji, pa ih druge organizacije ne bi mogle da koriste

## [3.2.1] — 2026-11-17

### Ispravljeno
- **Špil**: kad napraviš igru sa špilom koji nije Fibonacci, ti kao host si i dalje video Fibonacci karte, a svi koji uđu špil koji si izabrao. Sad svi od početka dobijaju izabrani špil

## [3.2.0] — 2026-11-17

Open Planning Poker radi sa alatima koje tvoj tim već koristi: Jira, Slack i Microsoft Teams.

### Dodato
- **Jira Cloud**: poveži svoj Jira sajt jednom, iz dijaloga za uvoz. **Iz Jire** uvozi issue-e iz sprinta, boarda ili JQL upita (do 100, sa story pointovima; issue-i koji su već u igri se preskaču). Svaki tiket čuva ključ i link na issue. Posle otkrivanja, **Sačuvaj u KEY** upisuje dogovorenu procenu u story points issue-a, uz opcioni komentar sa glasovima
- **Slack**: `/poker Sprint 43` u bilo kom kanalu pravi sobu i objavljuje dugme **Join**. Samo onaj ko je pokrenuo komandu dobija link za vođenje igre, a rezultat svakog otkrivanja se objavljuje u threadu
- **Microsoft Teams**: pokreni sobu iz message extensiona i podeli je kao karticu, ili dodaj Open Planning Poker kao tab na sastanku. Rezultat svakog otkrivanja se objavljuje u četu

### Bezbednost
- Jira i Slack tokeni se čuvaju šifrovani na serveru i nikad ne stižu do browsera. Prekid veze sa Jirom ih briše
- Slack zahtevi se proveravaju Slackovim potpisom, a Teams zahtevi ključevima Bot Frameworka

### Za developere
- Podešavanje svake integracije je u `docs/integrations.md`; svaka ostaje isključena dok se ne postave njeni secreti
- Spike za Atlassian Forge panel, sa prototipom i preporukom: `docs/integrations/jira-forge-spike.md`


## [3.1.0] — 2026-11-17

Bezbednije i lakše za održavanje: noćni backup, alarm za greške na serveru i lozinka za Redis.

### Dodato
- **Noćni backup baze**: šifrovana kopija igara, tiketa i glasova svake noći, čuva se 14 dana na serveru i na posebnom Hetzner Storage Boxu. Svaki backup se proverava, a jednom mesečno se vraća u privremenu bazu da se dokaže da radi. Neuspeli backup otvara GitHub issue
- **Alarm za greške na serveru**: Grafana šalje email kad gateway, Game Engine ili User Management odgovori greškom na više od 2% zahteva tokom 5 minuta, uz linkove na metrike i logove

### Bezbednost
- Redis traži lozinku; servisi je dobijaju u toku rada iz secreta
- Deploy Redisa i PostgreSQL-a dolazi do privatnog servera samo preko javnog servera

### Izmenjeno
- Redis čuva podatke na volumeu, pa restart ili ažuriranje više ne briše korisnička imena, čet i tajmere
- Grafana je fiksirana na 11.5.2, a izvori podataka se podešavaju iz repozitorijuma


## [3.0.0] — 2026-11-13

Svaki deo Open Planning Pokera na aktuelnim, podržanim verzijama. Za igrače se ništa ne menja; za self-hosting trebaju nova okruženja.

### Izmenjeno
- **Backend na .NET 10 LTS**: svi servisi i Docker imidži, uz EF Core 10, Npgsql 10, Microsoft.Extensions 10, FluentValidation 12, OpenTelemetry 1.21, QuestPDF 2026.9 i Serilog 10
- **Aplikacija na Angularu 21** (sa 19) sa Angular Material 21, ugrađenim control flowom u svim šablonima, Apollo Client 4 uz apollo-angular 14, GraphQL 16, Express 5 za renderovanje na serveru i zone.js 0.16
- **Sajt na Tailwind CSS 4**; nekorišćeni paket Flowbite je uklonjen. Stranice izgledaju isto, a broj GitHub zvezdica sada ima razdelnu liniju

### Uklonjeno
- Nekorišćeni paketi: Duende.AccessTokenManagement, Entity Framework 6 i AutoMapper

### Za developere
- Za self-hosting treba .NET 10 runtime (Docker imidži ga sadrže) i Node.js 22.12 ili noviji za aplikaciju
- Namerno zadržano: **HotChocolate i Fusion 15** (Fusion 16 koristi nov format gatewaya i sastavljanja, to je posebna migracija), **Angular 22** (njegov CLI traži Node.js 22.22 / 24.15, to je sledeći korak), **MediatR 12** (novije verzije traže komercijalnu licencu), **xUnit 2** (xUnit v3 je nov model testova), **TypeScript 5.9** (Angular 21 ne podržava TypeScript 7) i deljeni NuGet paket na .NET 9 (servisi na .NET 10 ga koriste takav kakav je)

## [2.4.1] — 2026-11-13

Aplikacija staje na telefon, i dva nova vodiča o igri.

### Dodato
- **Novi vodiči**: „Kako se koristi Open Planning Poker”, obilazak cele igre (sobe, uloge, glasanje, otkrivanje, konačna procena, izveštaji, asinhrono glasanje i timske sobe), i „Asinhroni planning poker”, o proceni pre sastanka. Oba na engleskom, srpskom i nemačkom, i na početnoj strani

### Ispravljeno
- **Telefoni**: header više ne seče tvoje ime (ispod 420 px čip prikazuje inicijal), a linkovi u footeru prelaze u novi red umesto da izađu van ekrana. Nema skrolovanja u stranu na 360–390 px
- **Dijalog za novu igru**: dugme Napravi igru ostaje vidljivo pri dnu dok skroluješ kroz špilove


## [2.4.0] — 2026-11-13

Vodiči i spisak izmena na srpskom i nemačkom, i deploy bez lozinki.

### Dodato
- **Vodiči i spisak izmena na srpskom i nemačkom**: sva četiri vodiča i spisak izmena na `/sr/` i `/de/`, povezani preko `hreflang`. Izbor jezika u footeru ostaje na istoj stranici, a sitemap sadrži svaku stranicu na svakom jeziku
- **Poruke User Managementa na tvom jeziku**: greške za korisničko ime, previše zahteva i nepoznatog korisnika prate jezik aplikacije, kao i poruke Game Enginea

### Izmenjeno
- „Šta je novo” na srpskoj i nemačkoj početnoj strani dolazi iz prevedenog spiska izmena, sa datumom na jeziku stranice

### Ispravljeno
- Na `/sr/` i `/de/` link „English” u footeru je vodio na istu prevedenu stranicu

### Bezbednost
- Deploy se na servere prijavljuje posebnim SSH ključem umesto lozinkom; `appleboy/scp-action` 1.0.0

### Za developere
- Prevedeni spiskovi izmena su u `frontend/open-planning-poker-website/i18n/<lang>/CHANGELOG.md`: svako izdanje iz `CHANGELOG.md` mora da se doda i tu u istom PR-u, inače build sajta pada


## [2.3.1] — 2026-11-13

### Izmenjeno
- Footer sajta više ne vodi na vodiče „Šta je planning poker” i „Karte i skale”; i dalje su pod Vodičima u meniju i na početnoj strani

## [2.3.0] — 2026-11-13

Open Planning Poker na tvom jeziku, aplikacija koja se instalira na telefon i svaki pull request testiran od početka do kraja.

### Dodato
- **Srpski i nemački**: aplikacija je dostupna na engleskom, srpskom (latinica) i nemačkom. Prati jezik browsera, a možeš ga promeniti u meniju; izbor se pamti. Prevedeni su i datumi, CSV izvoz, poruke o greškama sa servera i PDF izveštaj
- **Sajt na srpskom i nemačkom**: početna strana na `/sr/` i `/de/`, povezana preko `hreflang` i navedena u sitemapu, sa izborom jezika u footeru
- **Aplikacija koja se instalira**: instaliraj Open Planning Poker na telefon ili računar. Aplikacija se otvara i bez interneta i prikazuje obaveštenje „Nisi na mreži” dok se veza ne vrati. Ponuda za instalaciju se pojavljuje najviše jednom nedeljno, a „Instaliraj aplikaciju” je u meniju
- **Ponuda za ponovno učitavanje** kad je spremna nova verzija aplikacije

### Izmenjeno
- Stranice se renderuju na serveru na jeziku svakog posetioca, umesto da se unapred generišu
- Meni sajta se prikazuje tek na širim ekranima, da bi duži nazivi stali

### Za developere
- Integracioni testovi za Game Engine nad pravim PostgreSQL-om i Redisom (Testcontainers): akcije koje sme samo host, skriveni glasovi, ponovno glasanje, tajmer, pristup četu, prevedene greške i PDF izveštaj
- Playwright end-to-end testovi nad celim sistemom (`docker-compose.e2e.yml`): pravljenje igre, ulazak drugog igrača, dodavanje i uvoz tiketa, glasanje, otkrivanje, ponovno glasanje, zajednički tajmer i PDF izvoz, uz axe provere pristupačnosti na računaru i telefonu
- CI workflow za svaki pull request: unit i integracioni testovi backenda, provera ranjivih paketa, build aplikacije i sajta, provera prevoda, end-to-end testovi i Lighthouse budžeti (performanse ≥ 90, pristupačnost 100, dobre prakse ≥ 95, SEO ≥ 92, uz posebnu proveru svakog SEO audita)

## [2.2.1] — 2026-11-13

### Bezbednost
- Bezbednosno ojačanje četa i WebSocket veze; čet se učitava posle ulaska u igru
- Bezbednosna ažuriranja zavisnosti: HotChocolate 15.1 u svim servisima, OpenTelemetry 1.19 u deljenom paketu

### Ispravljeno
- Prebacivanje igrača u posmatrača ili postavljanje za co-hosta padalo je sa greškom na serveru (igrači učitani iz baze gubili su id, pa izmena nije pogađala nijedan red)
- Renderovanje stranica igre na serveru više ne otvara WebSocket pretplate (Node 22 ima globalni `WebSocket`), što je moglo da sruši server aplikacije

### Izmenjeno
- Deljeni paket `OpenPlanningPoker.Shared` 1.1.0 više ne zavisi od prerelease paketa; uklonjeni su nekorišćeni Console, Prometheus i Zipkin exporteri, HTTP instrumentacija i metrike procesa

## [2.2.0] — 2026-11-13

Vodite sobu zajedno, procenjujte pre sastanka i čuvajte istoriju tima na jednom mestu.

### Dodato
- **Posmatrači**: uđi u igru samo da gledaš. Posmatrači nemaju karte, ne računaju se u „x/y glasalo” i ne mogu da glasaju ni na serveru. Menja se u meniju pored tvog imena
- **Co-hostovi i predaja igre**: host može da napravi igrače co-hostovima (dodaju tikete, otkrivaju karte, pokreću tajmer i menjaju opcije sobe) ili da nekog drugog postavi za hosta. Host i co-hostovi mogu da uklone igrača; njegovi glasovi ostaju na tiketima
- **Konačna procena**: posle otkrivanja host bira kartu oko koje se tim složio (najčešća karta je označena). Prikazuje se u listi tiketa i koristi u PDF izveštaju, CSV izvozu i velocity-ju tima
- **Automatsko otkrivanje**: opcija sobe koja okreće karte čim svi igrači (ne posmatrači) glasaju
- **Izmena, brisanje i redosled tiketa**: iz menija u listi tiketa, ili prevlačenjem tiketa. Opisi tiketa podržavaju mali deo Markdowna (podebljano, kurziv, kod, liste, linkovi)
- **CSV izvoz** rezultata, pored PDF izveštaja
- **Asinhrono glasanje**: host otvara period za glasanje (24 sata, 3 dana ili nedelju dana). Svako sam glasa za sve tikete; glasovi ostaju skriveni dok host na sastanku ne otkrije svaki tiket
- **Timske sobe** (`/team`): stalna soba za tim sa linkom za poziv, članovima, sesijama planiranja sprinta, istorijom sprintova i velocity grafikonom (poeni po sprintu, prosek poslednja tri sprinta, uz prikaz u tabeli)
- **Podrži projekat**: dugme „Buy me a coffee” (Ko-fi) u headeru i footeru aplikacije i na sajtu, i GitHub Sponsors u meniju aplikacije, About prozoru, delu sajta za podršku i README-u (`.github/FUNDING.yml`). Klikovi se broje kao GA4 događaj `donate_click` (platforma i mesto, bez ličnih podataka). About prozor i sajt predstavljaju autora

### Izmenjeno
- Igrači u sobi dobijaju izmene uživo kad neko promeni ulogu, postane co-host, izađe ili bude uklonjen, i kad se promene tiketi ili opcije sobe (`onGameChanged`)
- Brisanje igre sme samo host (ne i co-hostovi)
- Baza: nove kolone za hosta, uloge, redosled tiketa, konačnu procenu i opcije sobe, i tabele za timske sobe. Postojeće igre zadržavaju autora kao hosta, a tiketi svoj redosled

## [2.1.1] — 2026-11-13

Novi izgled PDF izveštaja, uz čiste CI runove i buildove.

### Izmenjeno
- **Novi izgled PDF izveštaja**, usklađen sa aplikacijom i sajtom: logo i ljubičasta boja brenda, fontovi Figtree i Bricolage Grotesque (pun skup znakova, pa se imena kao „Đorđe Čolić” ispravno štampaju), pločice sa sažetkom (tiketi, otkriveno, igrači, prosečna procena) i po jedna kartica za svaki tiket sa procenom, prosekom, medijanom, oznakom konsenzus / blizu / velika razlika, raspodelom glasova i ko je za šta glasao. Brojevi strana i link na openplanningpoker.com u footeru
- Procena na svakom tiketu je najčešća karta (kod nerešenog ide karta najbliža medijani), umesto običnog proseka
- QuestPDF 2025.1.7 → 2025.7.4 (zaobljeni uglovi)
- **GitHub Actions na Node 24**: `actions/checkout` v7.0.1 i `actions/setup-dotnet` v6.1.0 (stare verzije su radile na zastarelom Node 20)
- **Runneri fiksirani na `ubuntu-24.04`** umesto `ubuntu-latest`, da prelazak `ubuntu-latest` na Ubuntu 26 ne promeni build bez najave

### Ispravljeno
- **Glasovi na tiketu su mogli da padnu sa null referencom** kad bi upit za glasove vratio grešku; mapiranje sada vraća praznu listu
- **Upozorenja u buildu**: nullable upozorenja u GraphQL mapiranjima, nedostajuća XML dokumentacija za JWT podešavanje i dve verzije `Microsoft.EntityFrameworkCore.Relational` u Game Engineu (sada 9.0.3 svuda). Game Engine, User Management i Fusion gateway se builduju bez upozorenja
- **Kvačice na sajtu**: ikone u listi na vrhu strane („Bez registracije”, „Radi na telefonu”, ...) bile su 2px ispod teksta; sada su centrirane u redu pri svakoj veličini fonta

## [2.1.0] — 2026-11-12

Zajednički tajmer za ceo tim, brže prvo učitavanje i vodiči na sajtu.

### Najvažnije
- **Zajednički tajmer**: host ga pokreće, svi vide isto odbrojavanje, a karte se otkrivaju kad istekne
- **Brže**: oko 25% manje JavaScripta pri prvom učitavanju, fontovi sa našeg domena, soba za igru se učitava tek kad je igra otvorena
- **Akcije sobe su uvek vidljive**: kopiranje linka, PDF izvoz i izlazak su dugmad pored Pozovi, umesto menija
- **Vodiči na sajtu**: šta je planning poker, kako se vodi sesija, skale karata i self-hosting
- **Pretraga i AI agenti**: privatne sobe se više ne indeksiraju, prave 404 stranice i ARD manifest (`/.well-known/ard.json`) za AI agente

### Dodato
- **Zajednički tajmer za glasanje**: hostov tajmer sada radi na serveru, pa svaki igrač vidi isto odbrojavanje (i prsten na stolu), i oni koji uđu dok tajmer traje. Nove mutacije `startTimer` / `stopTimer` (samo host), upit `gameTimer` i pretplata `onTimerChanged`; stanje se čuva u Redisu. Kad dođe do nule, karte se otkrivaju, kao i ranije

### Izmenjeno
- **Kontrola tajmera**: jedna pilula sa vremenom, čipovi za trajanje (30s, 1m, 2m, 3m, 5m) i Start/Stop, umesto padajuće liste i tri dugmeta sa ikonama
- Veliko slovo samo na početku za preostale natpise: „Reveal cards”, „Vote again”, „New ticket”, „Chat”, „Paste a list”, „Upload a file”, „T-shirt sizes”
- **Header sobe**: „Kopiraj link”, „Izvezi PDF” i „Izađi” su uvek vidljivi pored „Pozovi” (na telefonu samo ikone); meni ⋮ je uklonjen
- **Opis tiketa** se podrazumevano prikazuje ispod naziva tiketa; dugme za info ga sakriva
- **„Modified Fibonacci” je sada „Fibonacci v2”**, uz objašnjenje u tooltipu
- **Putanja (breadcrumb)** je poravnata sa headerom na širokim ekranima

### Projekat
- **Izdanja**: kad verzija u `package.json` još nema tag, workflow pravi tag `vX.Y.Z` i objavljuje GitHub Release sa delom CHANGELOG-a za tu verziju
- **Dependabot**: nedeljna grupisana ažuriranja za npm (aplikacija, sajt), NuGet (svi servisi), Docker imidže i GitHub Actions
- **Provera dostupnosti** na svakih 15 minuta (sajt, changelog, aplikacija, ai-catalog, GraphQL gateway); kvar otvara GitHub issue sa oznakom `uptime`, a oporavak ga zatvara
- Build izlaz sajta (`dist/`) i četiri nekorišćene slike više nisu u repozitorijumu

### Performanse
- **Manje prvo učitavanje**: početni JavaScript 1148 → 857 KB (nekompresovano). Soba za igru je poseban deo koji se učitava kad se igra otvori (`@defer`); dijalozi (nova igra, ulazak, tiket, uvoz, poziv, korisničko ime, about) se učitavaju pri prvom otvaranju; engine za animacije se učitava posle pokretanja (`provideAnimationsAsync`)
- **Demo sto se hidrira kad je browser slobodan**: i dalje se renderuje na serveru, a njegov JS se učitava kad browser nema posla (inkrementalna hidracija)
- **Ikone**: preuzima se samo 25 Material Symbols ikona koje aplikacija koristi, umesto celog Material Icons fonta
- **Globalni CSS** 168 → 74 KB: Material teme samo za komponente koje aplikacija koristi
- **Analitika** (GA4, Clarity) se učitava posle stranice, kad je browser slobodan; skoro sva prinudna čitanja layouta na početnoj strani dolazila su od Clarity-ja
- **Fontovi sa našeg domena** (aplikacija i sajt): bez zahteva ka Google Fonts, latin + latin-ext podskupovi, Bricolage Grotesque fiksiran na optičku veličinu 48 (42 KB umesto 77 KB), unapred učitan
- **Aplikacija direktno poziva Fusion gateway**; YARP API gateway je uklonjen (jedan mrežni skok manje za svaki zahtev)
- **Keširanje sajta**: stylesheet ima hash sadržaja u imenu, pa novo izdanje nikad nije sakriveno iza keša od godinu dana; slike se keširaju nedelju dana

### SEO
- **Vodiči na sajtu**: četiri nove stranice (šta je planning poker, kako se vodi sesija, karte i skale, self-hosting) sa strukturiranim podacima Article, FAQ, HowTo i breadcrumb, povezane sa početne strane, iz headera i footera
- **Prave 404 stranice** na sajtu i u aplikaciji (obe su na nepoznate adrese odgovarale sa 200 i početnom stranom); 404 stranica sajta koristi dizajn sajta
- **Aplikacija**: sobe i tiketi su `noindex` (privatni su i kratko traju); `/game` kao canonical upućuje na `/`; naslov početne strane je `h1` stranice; novi opis i kartica za društvene mreže 1200×630
- Sitemap sa vodičima i snimcima ekrana; `robots.txt` bez `Crawl-delay`; `llms.txt` za sajt
- Zajednički head, header i footer delovi za svaku stranicu sajta
- **AI agenti**: ARD manifest se služi na `/.well-known/ard.json` (lokacija koju koriste aktuelna specifikacija i Lighthouse), najavljen sa `<link rel="ard">` i redom `Agentmap:` u `robots.txt`; `ai-catalog.json` ostaje za starije alate. Ranije je `/.well-known/ard.json` vraćao HTML stranicu, što je Lighthouse prijavljivao kao neispravan JSON
- **Brzina sajta**: stylesheet je ugrađen u stranicu (bez zahteva koji blokira renderovanje), snimci ekrana imaju veličine 480/800/1200 px za manje ekrane, a GitHub dugme za zvezdicu je običan link sa brojem preuzetim pri buildu, umesto skripte treće strane

## [2.0.0] — 2026-11-11

Novi izgled cele aplikacije, napravljen oko pravog pokerskog stola, uz bezbednosno i stabilnosno sređivanje backenda.

### Najvažnije
- **Pravi pokerski sto**: svaki igrač ima mesto, tvoja karta leti na sto, a pri otkrivanju se karte okreću jedna za drugom
- **Rezultati koji vode razgovor**: raspodela, prosek, medijana i sledeći korak kad su glasovi daleko jedan od drugog
- **Biraš špil kad praviš igru**, uz pregled karata
- **Podrška za tastaturu i čitače ekrana**: ukucaj vrednost karte da glasaš; WCAG AA kontrast u svetlom i tamnom režimu
- **Napravljeno za telefone**: tvoje karte su zalepljene za dno ekrana, a sto prikazuje sve
- **Bezbednije od starta**: uloga hosta i skriveni glasovi se proveravaju na serveru, uz ograničenja broja zahteva i strože GraphQL limite

### Završno doterivanje
- **Header**: svetla traka koja ostaje na vrhu, sa logom, nazivom u display fontu i tvojim imenom kao čipom sa inicijalom
- **Dijalozi**: jedan stil za svaki dijalog (nova igra, ulazak, novi tiket, uvoz, poziv, tvoje ime, about): zamućena pozadina, red koji kaže čemu dijalog služi, glavno dugme pune širine
- **Dijalog za novu igru**: izbor špila sa malim kartama, pregled uživo za sopstveni špil, opis nije obavezan, a Enter u polju za ime pravi igru
- **Verzija**: footer prikazuje verziju iz `package.json` (bila je zaglavljena na 1.2.1)
- **Otkrivanje za agente**: `/.well-known/ai-catalog.json` u aplikaciji i na sajtu, služen kao JSON (ranije je vraćao HTML stranicu)
- **Sajt**: novi snimci ekrana, fontovi i boje aplikacije, a „Šta je novo” i verzija se generišu iz ovog spiska izmena pri svakom deployu

### Ispravljeno
- Okvir fokusa tastature na karti u tvojoj ruci crtao se na ravnom dugmetu iza karte; sada prati zaobljene uglove karte i podiže je kao pri hoveru

### Redizajn — faza 4 (pristupačnost i doterivanje)
- **Tastatura**: ruka je jedan Tab korak; strelice, Home i End pomeraju između karata, a Enter/Space glasa. Kucanje vrednosti karte glasa za nju („5”, „13”, „0.5”, „?”) kad ne kucaš u polju
- **Čitači ekrana**: live region najavljuje ko je glasao („Ana je glasala. Glasalo 3 od 5.”), novu rundu i sledeći tiket; panel sa rezultatima najavljuje ishod
- **Kontrast (WCAG AA)**: tamniji prigušeni tekst, boje za konsenzus/razliku/opasnost u svetlom režimu; tamni tekst na svetloljubičastoj u tamnom režimu (zaglavlja panela, čipovi); svetlija ljubičasta za tekstualna dugmad u tamnom režimu
- **Struktura**: jedan `main` landmark sa naslovom stranice unutra; kontrola korisničkog imena u headeru je jedno dugme (bez dugmeta u dugmetu); zaglavlja panela više nemaju dugme u dugmetu i izlažu `aria-expanded`
- Kontrole tajmera se posle otkrivanja sakrivaju, umesto da budu posivljene
- axe-core (WCAG 2 A/AA + dobre prakse): 0 prekršaja na početnoj strani i u sobi za igru, u svetlom i tamnom režimu, pre i posle otkrivanja

### Redizajn — faza 3 (ostali ekrani)
- **Početna strana**: demo sto uživo sam igra runde pored opisa; „Uđi” prihvata nalepljen link ili kod igre direktno (bez dijaloga), uz jasnu grešku za sve ostalo
- **Header sobe**: naziv i opis igre kao tekst, dugme **Pozovi** sa natpisom (link i QR kod zajedno) i meni za kopiranje linka, PDF izvoz i izlazak
- **Lista tiketa** zamenjuje harmoniku sa istorijom: svaki tiket prikazuje otkrivene glasove, procenu i (za hosta) dugme „glasaj ponovo”
- **Prsten tajmera**: dok hostov tajmer radi, prsten se prazni oko brojača glasova na stolu i postaje narandžast u poslednjih 10 sekundi
- **Telefon**: tvoje karte su zalepljene za dno ekrana i skroluju se u stranu; panel sa igračima je sakriven (sto prikazuje sve), a čet počinje skupljen

### Ispravljeno
- Ponovno učitavanje igre sa više tiketa otvaralo je prvi tiket i brisalo tiket iz adrese; sada ostaje na tiketu iz adrese

### Redizajn — faza 2 (sto i otkrivanje)
- **Pokerski sto**: svaki igrač ima mesto na ivici stola od čoje, sa svojom kartom; trenutni korisnik sedi na dnu. Na sredini je prsten napretka („3/5 glasalo”) i, posle otkrivanja, prosek
- **Let karte**: izabrana karta leti iz tvoje ruke na tvoje mesto (FLIP preko Web Animations API-ja); karte drugih igrača padaju na njihova mesta
- **Otkrivanje redom**: karte se okreću jedna za drugom oko stola; najniža i najviša karta kod velike razlike dobijaju narandžasti prsten
- **Panel sa rezultatima**: trake raspodele, prosek, medijana, broj glasova i sledeći korak („Konsenzus”, „Blizu konsenzusa” ili „Zamoli X i Y da objasne, pa glasajte ponovo”)
- Posle otkrivanja ruka je zaključana; „Vote Again” briše tvoju izabranu kartu
- „Reveal Votes” koristi ljubičastu boju brenda umesto sivo-narandžastog stila; „(Avg: ?)” pored naslova tiketa je uklonjen (sto ga prikazuje)

### Ispravljeno
- Lica karata su se nakratko videla kroz poleđinu dok je karta padala (prozirnost na 3D elementu ga je spljoštila)

### Redizajn — faza 1 (osnova)
- **Nova vizuelna osnova**: neutralne boje sa ljubičastim tonom za obe teme, doterana ljubičasta brenda i nove uloge za raspored sa stolom koji dolazi (čoja, lice/poleđina karte, konsenzus, razlika) u `styles/_variables.scss`
- **Tipografija**: Bricolage Grotesque za naslove i brojeve na kartama, Figtree za tekst, JetBrains Mono za tastere i tajmer (Roboto uklonjen)
- **Komponenta pokerske karte** (`app-poker-card`): svetlo lice sa oznakama u uglovima, poleđina sa šarom, animacija okretanja (redom pri otkrivanju), prazno mesto i animacija pada kad stigne glas
- **Tvoje karte** se podižu na hover i ostaju podignute kad su izabrane; **lista igrača** prikazuje male karte (prazno mesto / licem nadole / otkrivena) umesto kutija sa „?”
- **Dugmad u obliku pilule** za sve varijante Material dugmadi; tokeni za pokret (trajanja, easing) i globalno pravilo za smanjen pokret
- **Kostur sobe** dok se igra učitava, umesto praznog ekrana

### Ispravljeno
- Otvaranje linka ka igri koja više ne postoji prikazivalo je praznu sobu i preusmeravalo na `/game/undefined`; sada piše da igra više ne postoji

### Bezbednost (P1)
- **Ograničenje broja zahteva koje zaista radi**: token bucket po IP adresi klijenta na Fusion gatewayu (YARP politika nikad nije bila povezana) plus ograničenja po akciji za registraciju, pravljenje igre, izveštaje, čet, tikete, glasove i ulazak
- **Portovi kontejnera vezani za 127.0.0.1**: svaki servis je bio dostupan i direktno preko običnog HTTP-a, mimo nginxa i TLS-a
- **GraphQL ograničenja**: najveća dubina 10, vremensko ograničenje izvršavanja, telo zahteva do 256 KB; introspekcija, Nitro IDE i detalji izuzetaka isključeni van Developmenta
- **Produkciono okruženje**: servisi rade sa `ASPNETCORE_ENVIRONMENT=Production`; `/_health` sakriven od javnog saobraćaja
- **Validacija se izvršava**: FluentValidation validatori su bili registrovani, ali se nikad nisu izvršavali za GraphQL zahteve; MediatR `ValidationBehavior` ih sada sprovodi. Podešavanja špila i glasovi se validiraju
- **AutoMapper uklonjen** (poznata ranjivost visokog nivoa u 14.0.0), zamenjen eksplicitnim kodom za mapiranje
- Jedna otporna Redis veza (`abortConnect=false`) umesto dve blokirajuće

### Ispravljeno (P1)
- `deleteTicket` je pri svakom pozivu vraćao grešku mapiranja; sada vraća `Boolean`
- Upiti `game`, `ticket` i `settings` vraćaju `GameNotFound` / `TicketNotFound` / `GameSettingsNotFound` umesto greške null mapiranja

### Bezbednost
- **Uloga hosta na serveru**: autor igre je host (`Game.hostId`); samo host može da pravi, menja i briše tikete, menja podešavanja, otkriva glasove i pokreće ponovno glasanje
- **Provera članstva**: samo igrači koji su ušli u igru mogu da glasaju, pišu u četu ili izvoze PDF izveštaj; anonimni zahtevi se odbijaju
- **Glasovi su skriveni na serveru** dok ih host ne otkrije (upiti, pretplate, proseci i PDF izveštaj); ponovno glasanje ih opet sakriva
- **JWT tajna uklonjena iz repozitorijuma**: čita se samo iz `Authentication__Secret`, najmanje 32 znaka, uz proveru issuera i audiencea
- **CORS na Fusion Gatewayu** ograničen na podešene origine (ranije: bilo koji origin sa kredencijalima); planovi upita isključeni
- **CI tajne u toku rada**: lozinka baze i JWT tajna se prosleđuju kao env promenljive kontejnera, umesto da se ugrađuju u imidže

### Dodato
- Mutacija `deleteGame` (samo host): briše igru sa tiketima, glasovima i igračima

### Ispravljeno
- **Ponovno glasanje počinje čistu rundu**: `reVoteTicket` na serveru briše prethodne glasove tiketa, pa se stari glasovi posle „Vote Again” više ne računaju
- **Stanje otkrivanja u interfejsu ne zavisi od redosleda**: zakasneli rezultat upita više ne može da sakrije već otkrivene glasove; sakriva ih samo ponovno glasanje
- **Deploy gatewaya koristi sveže sastavljenu šemu**: CI sada sastavlja `gateway.fgp` koji Docker imidž kopira (uz fiksiranu verziju Fusion CLI-ja), umesto nekorišćenog fajla
- Ulazak u igru preko linka pre nego što je identitet korisnika učitan više ne preskače ulazak
- `updateSettings` više ne može da prebaci podešavanja u drugu igru
- Poruke u četu ograničene na 1000 znakova

## [1.2.1] — 2026-07-16

### Dodato
- **Ponovno glasanje se sinhronizuje za sve igrače**: nova GraphQL mutacija `reVoteTicket` šalje ponovno aktiviranje tiketa svim povezanim klijentima preko pretplate `onTicketReVoted`; svi igrači vide tiket za ponovno glasanje, glasovi se resetuju, adresa se ažurira

### Izmenjeno
- **Vote Again objedinjen sa Re-vote**: oba dugmeta sada koriste istu logiku (ažuriranje adrese preko `replaceState`, reset glasova, ponovno povezivanje pretplata)
- Kontrole tajmera vidi samo host, uz podesivo trajanje (1–5 minuta)
- Pametnija poruka za čekanje: razlikuje „nema tiketa” od „host nije izabrao tiket”
- Strelice vraćaju pregledanje tiketa za sve igrače; Re-vote sme samo host

### Ispravljeno
- **Otkrivanje glasova** se sada sinhronizuje za sve igrače: automatski izabrani tiketi postavljaju pretplate na glasove
- **Ulazak u igru** izvlači ID igre iz punih adresa (npr. `/game/UUID` ili `https://...`) i podržava UUID-ove sa crticama
- **Adresa se sada ažurira** pri ulasku u igru (`/game/:id`) ili pravljenju tiketa (`/game/:id/ticket/:ticketId`)
- **Treperenje stranice uklonjeno**: `router.navigate` zamenjen sa `location.replaceState` za navigaciju u igri
- **Prazan igrač** više ne ulazi: `joinGame` je zaštićen proverom `currentUserId`
- **Automatski izbor tiketa** pri ulasku u igru sa postojećim tiketima (nema više „Čeka se host...” kad tiketi postoje)
- **Uvoz tiketa čuva redosled unosa**: tiketi se sada sortiraju po originalnom redosledu iz uvoza
- **Izbor trajanja tajmera** je onemogućen umesto sakriven dok tajmer radi
- **SSR padovi** ispravljeni: pristup `document` zaštićen u skrolovanju četa, WebSocket klijent se pravi samo u browseru
- **`--restart unless-stopped`** dodat za svih 8 Docker kontejnera u CI pipelineovima
- **Pretplate na glasove** se sada pravilno postavljaju na svim putanjama (host pravi, igrač ulazi, ponovno glasanje)
- **Strelice za navigaciju tiketa** vidljive su svim igračima za pregledanje; Re-vote u istoriji je ograničen na hosta

## [1.2.0] — 2026-07-15

### Arhitektura — prelazak na standalone komponente
- **Svih 26 komponenti prebačeno u standalone**: uklonjeno 9 NgModule fajlova (app, home, game, ticket, user, errors, shared, material, server)
- **Material importi po komponenti**: svaka komponenta uvozi samo Material module koje koristi (nema više zbirnog `MaterialModule` sa 17 modula)
- **`bootstrapApplication`** zamenjuje `platformBrowserDynamic`: moderno pokretanje Angulara
- **`provideAnimations()`** zamenjuje `BrowserAnimationsModule` u konfiguraciji aplikacije
- **Obrisan `AppServerModule`**: SSR sada koristi podrazumevani bootstrap export (`main.server.ts`)

### Performanse — SSR i optimizacije
- **SSR uključen u produkciji**: Node.js Express server zamenjuje nginx za statične fajlove
- **Unapred generisane 2 statične rute** (`/` i `/game`): skoro trenutni FCP preko unapred generisanog HTML-a
- **Ugrađivanje kritičnog CSS-a** (`inlineCritical: true`): Beasties izdvaja CSS za vidljivi deo stranice, bez stylesheeta koji blokira renderovanje
- **Font Awesome uklonjen**: zamenjen Material Icons i ugrađenim SVG-om za GitHub ikonu
- **CSS paket manji za 63%** (29 kB → 11 kB gzip)
- **Source mape isključene u produkciji** (ušteda od ~2–3 MB preuzimanja)
- **Pooštreni budžeti builda**: upozorenje na 1,5 MB, greška na 2,5 MB (bilo je 5/10 MB)
- **Google Tag Manager odložen** na `requestIdleCallback`: više nije na kritičnoj putanji
- **Preconnect nagoveštaji optimizovani**: uklonjeni nekorišćeni origini, ispravljeni `crossorigin` atributi
- **Uvedeni fajlovi okruženja** (`environment.ts` / `environment.prod.ts`) sa `fileReplacements`
- **Uklonjeno preuzimanje `config.json` u toku rada**: konfiguracija iz fajlova okruženja pri buildu uklanja mrežni poziv koji je blokirao pokretanje

### Performanse — renderovanje početne strane
- **Interfejs početne strane vidljiv odmah**: GameComponent se renderuje u SSR HTML-u bez čekanja na registraciju korisnika
- **`setupUser()` odložen** preko `afterNextRender`: radi u pozadini posle hidracije
- **ThemeService ojačan za SSR**: pristup `localStorage` zaštićen sa `isPlatformBrowser`
- **Svi pozivi `localStorage` zaštićeni** zbog SSR kompatibilnosti (GameComponent, HomeComponent, ThemeService)

### Ispravke
- **Dupli meta tagovi** uklonjeni iz `index.html` (charset, viewport, theme-color)
- **Učitavanje fontova**: Google Fonts i Material Icons se sada učitavaju asinhrono (`preload` + `onload`)
- **Microsoft Clarity** premešten na kraj `<head>` da ne blokira parsiranje
- **Dozvoljeni hostovi** podešeni u konstruktoru `CommonEngine` (SSR je padao nazad na CSR)
- **Neslaganje pri SSR hidraciji** ispravljeno: `afterNextRender` sprečava razlike između DOM-a klijenta i servera
- **Dockerfile ažuriran**: produkciona faza koristi `node:22-alpine` sa Express SSR serverom
- **CI pipeline**: ubacivanje adrese gatewaya preko `sed` zamenjeno Node.js skriptom (bezbedno radi sa znakovima u adresi), a zatim ubacivanjem preko `env:`

### Izmene koje lome kompatibilnost
- **Promenjen port Docker kontejnera**: aplikacija sada sluša na portu 4000 (bio je 80). Mapiranje portova u Docker Compose-u je ažurirano (`10000:4000`).
- **`public/assets/config.json` obrisan**: adrese gatewaya se sada podešavaju preko `environment.prod.ts`
- **Svi NgModule fajlovi obrisani**: spoljni importi tih modula moraju da se ažuriraju

### Izmenjeno
- **Novi izgled istorije glasanja**: naslov tiketa zauzima veći deo panela, AVG vrednost je mala i poravnata desno, bedž za aktivni čip
- **GitHub ikona** sada koristi registrovani SVG preko `MatIconRegistry` umesto Font Awesomea

## [1.1.0] — 2026-07-15

### Dodato
- **Uvoz tiketa**: dijalog za masovno lepljenje (jedan po redu) ili otpremanje fajla (CSV/JSON)
- **Footer komponenta** sa logom, linkovima, promenom teme, About dijalogom i brojem verzije
- **Strelice za navigaciju tiketa** (◀ ▶) za prelazak između tiketa bez ponovnog učitavanja stranice
- **Opis tiketa**: panel koji se širi ispod naziva tiketa (podržava više pasusa)
- **Ponovno glasanje za prethodne tikete** iz istorije glasanja, dugmetom `Re-vote this ticket`
- **Bedž aktivnog tiketa** u istoriji glasanja označava trenutni tiket
- **Prosečna vrednost glasanja** prikazana pored naslova tiketa (samo kad postoje glasovi)
- **Linkovi u četu**: adrese se automatski pretvaraju u linkove (`linkify`)
- **Glatki prelazi**: animacije fade/slide preko `@angular/animations`
- **Stranica sa izmenama na sajtu**: automatski generisana iz `CHANGELOG.md` uz `marked` (pri buildu)
- **Deo „Šta je novo” na sajtu**: pregled izmena na početnoj strani sa bedževima verzija
- **Build skripta za sve platforme** (`build.js`) za sajt
- **`llms.txt`** za AI agente koji pretražuju sajt
- **`MatMenuModule`, `MatTabsModule`, `MatDividerModule`** dodati u Material modul

### Izmenjeno
- **Novi header**: hamburger meni levo, manji naziv brenda, korisničko ime desno
- **Pozdrav/korisničko ime** premešteno iz posebnog reda u traku headera (štedi vertikalni prostor)
- **Promena teme** premeštena u meni headera (više nije zasebna ikona)
- **Početna strana** sada koristi istaknuti CTA stil kao „Create Ticket” (velika dugmad)
- **Sve akcije u igri** (New Ticket, Reveal Votes, Vote Again) objedinjene ispod karata za glasanje
- **Paneli Igrači i Čet** se sada skupljaju uz glatki prelaz
- **Tajmer** uvek vidljiv (onemogućen/prigušen posle otkrivanja glasova)
- **Poruke u četu**: sopstvene poruke desno sa ljubičastom pozadinom, ostale levo
- **Lista igrača**: trenutni korisnik podebljan, sa ljubičastom pozadinom
- **Istorija glasanja** vidljiva tek posle prvog napravljenog tiketa
- **Polje za ulazak u igru** prihvata punu adresu (automatski izvlači ID igre)
- **Izmena korisničkog imena**: klik na korisničko ime ili ikonu za izmenu otvara prozor za izmenu
- **Navigacija tiketa** koristi `Location.replaceState` umesto navigacije po rutama (bez treperenja)
- **Raspored početne strane** prebačen na flex (bez vertikalnog skrola na kratkim stranicama)
- **Novi izgled sajta**: glatko skrolovanje, fade-in animacije, podizanje na hover, ujednačena navigacija i footer
- **Kontrast teksta u footeru** poboljšan (`text-muted` → `text-secondary`) zbog pristupačnosti
- **Logo u footeru** zamenjen PNG-om 64x64 za retina ekrane
- **Navigacija sajta**: header sa backdrop-blur efektom, gradijentna gornja ivica na delu „Šta je novo”

### Ispravljeno
- Skupljanje četa prikazivalo je belu pozadinu (HostBinding + CSS ispravka)
- Poruke u četu se nisu skrolovale (ograničenje max-height + ispravke flex lanca)
- Tekst u četu nečitljiv u tamnom režimu (dodate tamne vrednosti za primary-50/100/200)
- Bočna traka na mobilnom preklapala je istoriju glasanja (ispravke responsive prelivanja)
- Broj glasova bio je pogrešan pri promeni tiketa (ispravka curenja podataka)
- 404 pri navigaciji na ponovno glasanje (nedostajao je deo putanje `/ticket/`)
- Prazan div za akcije igrača kad nema dugmadi za prikaz
- Dupla margina u footeru izazivala je vertikalni skrol
- Nizak kontrast izabranog stanja `mat-option` (globalna CSS izmena)
- Fiksne boje zamenjene dizajn tokenima u komponenti za pravljenje igre
- **Lighthouse optimizacije**: charset prvi u `<head>`, CSS koji ne blokira, dimenzije slika, preconnect
- **Odnos stranica glavne slike** ispravljen na prirodne dimenzije (1064×832)
- **Linkovima za društvene mreže** nedostajali su `aria-label` atributi (pristupačnost)
- **404 na stranici sa izmenama**: sada se builduje kao `/changelog/index.html` za statično služenje preko nginxa
- **CI build izmena**: kopira `CHANGELOG.md` u folder sajta pre Docker builda

## [1.0.0] — 2026-07-14

> Prvo stabilno izdanje. Aplikacija je ranije postojala kao **beta [0.0.1]**, koja je
> imala većinu istih funkcija, ali je bila nestabilna, sa nedoteranim interfejsom i
> bez pripreme za produkciju.

### Dodato
- **Mikroservisna arhitektura** sa GraphQL federacijom
  - API Gateway (YARP reverse proxy)
  - GraphQL Fusion Gateway (HotChocolate)
  - Game Engine (sobe za igru, tiketi, glasanje, PDF izveštaji)
  - User Management (anonimna korisnička imena, JWT autentifikacija, na Redisu)
- **Angular 19 web aplikacija** sa:
  - Glasanjem u realnom vremenu preko GraphQL WebSocket pretplata
  - Mehanizmom skrivenih glasova (glasovi su skriveni dok se ne klikne „Reveal”)
  - Renderovanjem na serveru (SSR) uz unapred generisanje za `/` i `/game`
  - PWA podrškom sa service workerom i manifestom za instalaciju
  - Apollo Angular GraphQL klijentom sa tipiziranim codegenom
  - Angular Material interfejsom sa azure-blue temom
- **Marketinški sajt** sa Tailwind CSS + Flowbite
- **SEO optimizacije:**
  - Potpuni meta tagovi (OG, Twitter, canonical, hreflang)
  - JSON-LD strukturirani podaci (WebSite, SoftwareApplication, FAQPage, WebApplication, BreadcrumbList)
  - robots.txt i sitemap.xml za oba domena
  - Dinamički naslovi i meta opisi po ruti
  - Semantički HTML landmarkovi i link za preskakanje na sadržaj
  - Dinamički sitemap endpoint na Game Engineu
- **CI/CD pipeline** (GitHub Actions):
  - Deploy workflow u više faza sa redosledom zavisnosti
  - Docker imidži koji se šalju u GitHub Container Registry (ghcr.io)
  - SSH deploy na produkcione servere
  - Posebni workflowovi za infrastrukturu (PostgreSQL, Redis, monitoring)
- **Monitoring** (OpenTelemetry, Prometheus, Loki, Grafana)
- **Ograničenje broja zahteva** na API Gatewayu (100 zahteva/min, fiksni prozor)
- **Bezbednosni headeri** u svim Nginx konfiguracijama (CSP, HSTS, X-Frame-Options itd.)
- **Nginx reverse proxy** sa SSL terminacijom (Let's Encrypt)
- Podela infrastrukture: javni aplikacioni server + privatni server baze
- Centralno upravljanje .NET paketima (`Directory.Packages.props`)
- Clean Architecture u svim backend servisima
- QuestPDF za generisanje PDF izveštaja igre
- EF Core sa PostgreSQL-om (code-first migracije)
- Redis keširanje (HybridCache + StackExchange.Redis)
- Deljeni NuGet paket (`OpenPlanningPoker.Shared`) objavljen na NuGet.org
- Health checkovi sa UI response writerom
- Preuzimanje PDF izveštaja igre
- Prilagođene 404 stranice
- Integracija Microsoft Clarity analitike (ID: `xmim6e317s`)
- Navigacija putanjom (breadcrumb) sa `BreadcrumbList` strukturiranim podacima
- Detaljna dokumentacija (`docs/`, `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`)

### Izmenjeno
- Node.js Docker imidži podignuti na 22 LTS (sa 23 koja nije LTS i 18 kojoj je istekla podrška)
- `apollo-client` v2 zamenjen sa `@apollo/client` v3
- BreadcrumbComponent izvezen iz GameModule za upotrebu u HomeComponent
- Putanja (breadcrumb) premeštena iznad imena igrača na početnoj strani
- Tailwind primarna paleta usklađena sa ljubičastom brenda (#7e3af2)

### Ispravljeno
- **KRITIČNO: `Database.Migrate()` je bio zakomentarisan**: baza se nikad nije pravila pri novom deployu
- Dupli COPY u Dockerfileu sajta (bezbednost: izvorni kod je kopiran u produkcioni imidž)
- Redosled CORS middlewarea (sada se izvršava pre GraphQL endpointa)
- Krhko parsiranje Bearer tokena u `HeaderPropagationHandler`
- Greška u kucanju `ApplicationErrorContants` → `ApplicationErrorConstants`
- FAQ strukturirani podaci nisu se slagali sa vidljivim HTML sadržajem
- `site.webmanifest` je imao prazna polja `name` i `short_name`
- Greška u kucanju na Twitter kartici: `@openplanninpoker` → `@openplanningpoker`
- Port za User Management u nginx proxyju (9091 → 9090)
- Godina u copyrightu u footeru ažurirana na 2026
- Dupli prikaz igrača na stolu (race condition u `getGamePlayers`)
- Neslaganje širine skrivene karte (dodat `box-sizing: border-box`)
- Taster Enter sada šalje formu za pravljenje igre
- Istorija glasanja sada poštuje stanje skrivenih glasova
- Ispravljene putanje u `generate-schema.ps1` u oba projekta
- Game Engine GraphQL projekat: dodat `Domain.Games` u GlobalUsings

## [0.0.1] — 2026-06 (Beta)

> Prvo beta izdanje. Aplikacija je radila od početka do kraja, ali je imala
> grube ivice u interfejsu, nedostatak doterivanja i probleme sa stabilnošću koji su rešeni u v1.0.0.

### Dodato
- Osnovno pravljenje sobe za igru i ulazak u nju
- Glasanje u realnom vremenu preko GraphQL pretplata
- Pravljenje i upravljanje tiketima
- Mehanizam otkrivanja glasova
- Generisanje PDF izveštaja igre
- Angular Material interfejs (pre redizajna)
- Početna mikroservisna postavka (Game Engine, User Management, API Gateway)
- Docker Compose za lokalni razvoj
- Osnovna nginx konfiguracija

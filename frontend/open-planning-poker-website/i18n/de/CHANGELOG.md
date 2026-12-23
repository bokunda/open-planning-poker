# Änderungsprotokoll

Alle wichtigen Änderungen an Open Planning Poker sind in dieser Datei festgehalten. Dies ist die Übersetzung der englischen `CHANGELOG.md`; jedes Release muss in beiden stehen.

Das Format basiert auf [Keep a Changelog](https://keepachangelog.com/de/1.0.0/), die Versionen folgen der [semantischen Versionierung](https://semver.org/lang/de/).

## [Unveröffentlicht]

## [3.11.3] — 2026-12-23

Azure-DevOps-Import für Projekte mit dem Basic-Prozess.

### Behoben
- **Azure DevOps**: Projekte mit dem **Basic**-Prozess zeigen ihre Issues an; vorher meldete der Import immer, dass es keine Tickets gibt. Auch eigene Backlog-Typen werden gefunden

### Für Entwickler
- Die Integrationsdokumentation nennt die Einträge, die die Standardabfrage für Azure DevOps liefert, und dass sich nur Geschäfts-, Schul- oder Unikonten verbinden können

## [3.11.2] — 2026-12-23

Alle Importquellen auf einen Blick und eine robustere Verbindung zu Azure DevOps.

### Behoben
- Der Dialog **Tickets importieren** zeigt alle sechs Quellen auf einmal; GitHub, Linear und Azure DevOps sind nicht mehr hinter seitlichem Scrollen versteckt
- Die Namen der Quellen sind besser lesbar, im hellen und im dunklen Design
- **Azure DevOps**: Wenn eine Organisation den Zugriff verweigert, werden die Projekte der anderen Organisationen weiterhin angezeigt

### Für Entwickler
- Fehlgeschlagene Aufrufe an GitHub, Linear und Azure DevOps werden mit Host und Status protokolliert, nie mit dem Token

## [3.11.1] — 2026-12-22

Eine kleine Korrektur der Bitcrafta-Links und eine aktuelle Einrichtungsanleitung.

### Behoben
- Die **Bitcrafta**-Links auf der Website und in der App öffnen die Seite wieder; vorher antwortete Bitcraftas Server darauf mit einem Fehler

### Für Entwickler
- README und Einrichtungsanleitung entsprechen dem Code. Das Backend startet mit `docker compose up -d --build openplanningpoker.fusion.gateway`; `dotnet run` ist für einen einzelnen Dienst
- `launchSettings.json`: Game Engine auf 9091, User Management auf 9090, das Gateway auf 10010; die Dienste nutzen PostgreSQL und Redis auf `localhost`
- Hot-Chocolate-Pakete auf 16.8.3 aktualisiert

## [3.11.0] — 2026-12-20

Microsoft-Teams- und Slack-Integrationen, die tun, was die Website verspricht, GitHub, Linear und Azure DevOps bei jedem Deploy aktiv, und ein Link „Entwickelt von Bitcrafta“.

### Hinzugefügt
- **Microsoft Teams**: Der Spiel-Tab folgt dem Teams-Design (das dunkle und das kontrastreiche Teams-Design zeigen das dunkle Design der App). Im Seitenbereich der Besprechung bringt **Share to stage** das Spiel für alle auf die Besprechungsbühne. Dafür braucht es ein Paket, das eure Organisation mit ihrer eigenen Microsoft-Entra-App-ID baut; das öffentliche Paket hat den Seitenbereich und das Design (siehe `docs/integrations.md`)
- **Slack**: `/poker help` (auch `?`, `-h`, `--help`) zeigt, wie der Befehl funktioniert, nur dir, und startet kein Spiel
- **„Entwickelt von Bitcrafta“** in der Fußzeile der Website und der App, mit Link zu Bitcraftas Fallstudie über Open Planning Poker

### Behoben
- **GitHub, Linear und Azure DevOps**: Import und Zurückschreiben waren in Produktion aus, auch mit gesetzten Secrets: Deploy OPP gab die Secrets nicht an die Game Engine weiter
- **Download des Teams-Pakets**: `open-planning-poker-teams.zip` hängt wieder an jedem Release, der Download-Link auf der Website und in der Doku funktioniert
- **Sitzungs- und Retro-Zusammenfassungen an Microsoft-Teams-Workflows**-Webhooks gehen als Adaptive Card raus; vorher nahm Workflows die Nachricht an und verwarf sie
- **Slack**: Wird die App aus einem Workspace entfernt oder ihr Token widerrufen, wird das gespeicherte Bot-Token gelöscht. Der **Join**-Button zeigt in Slack keine Warnung mehr

### Für Entwickler
- Smoke-Test der Integrationen (`.github/scripts/integrations-smoke.sh`, Workflow `integrations-smoke.yaml`): Nach jedem Deploy und Release und täglich prüft er, ob jede Integration, die die Website bewirbt, in Produktion funktioniert. Ein Fehler öffnet ein Issue mit dem Label `integrations`. Jede Seite `planning-poker-for-<slug>.html` braucht eine Prüfung
- Slack: neue Endpunkte `POST /integrations/slack/events` und `/integrations/slack/interactions`; das Manifest bekommt `event_subscriptions` und `interactivity`. **Nach dem Deploy das Manifest in api.slack.com einfügen und speichern**
- Teams: Manifest 2.2.0; der TeamsJS-Helper liegt in `src/app/shared/teams-sdk.ts`. `build-package.sh` fügt `webApplicationInfo` und die Bühnen-Berechtigungen hinzu, wenn `TEAMS_ENTRA_APP_ID` gesetzt ist
- Reste des Teams-Bots entfernt (`ChatProviders.Teams`, `ChatPost.ServiceUrl` im Code; die Spalte bleibt)
- Node 24 LTS in Docker-Images und CI; die Unit-Tests der App laufen mit Vitest statt Karma und laufen in der CI
- `OpenPlanningPoker.Shared` 1.3.0 auf net10.0, von allen drei Diensten genutzt; Hot Chocolate 16.8.2, Microsoft.* 10.0.16; MediatR bleibt auf 12.x (letztes Apache-2.0-Release)
- npm-Sicherheitswarnungen in App, E2E-Tests und Promo-Video behoben

## [3.10.0] — 2026-12-18

Neue Leitfäden auf der Website zu Schätzung, Slack, Microsoft Teams und Retros, ein Blog-Feed und Korrekturen, damit Suchmaschinen die richtigen Seiten indexieren.

### Hinzugefügt
- **Leitfäden auf der Website**: Story Points vs. Stunden, Schätzen mit Fibonacci, Backlog Refinement, Planning Poker in Slack (`/poker`) und in Microsoft Teams sowie Vorlagen für Sprint-Retrospektiven, auf Englisch, Serbisch und Deutsch
- **Ausführlichere Seiten** für Jira (Story-Point-Felder, JQL-Beispiele, der mit der Schätzung gespeicherte Kommentar), GitHub, Linear, Azure DevOps, Magic Estimation, Sprintplanung, Scrum-Schätzung für Einsteiger, Remote Planning Poker und den Tool-Vergleich, jeweils mit kurzen FAQ
- **„Mehr als abstimmen“** auf der Startseite: Integrationen, Slack und Teams, Magic Estimation, Kapazität und Retros, Organisationen und die öffentliche API auf einen Blick. Integrationen und Blog stehen in der Kopfzeile
- **Blog-Feed** im Atom-Format für jede Sprache: `/blog/feed.xml`, `/sr/blog/feed.xml` und `/de/blog/feed.xml`

### Behoben
- Spielräume, Teamräume, Retros und Sitzungsrückblicke werden Suchmaschinen nicht mehr angeboten; nur die Einstiegsseiten der App (`/`, `/game`, `/team`, `/org`), und die haben einen korrekten Canonical-Link
- Die 404-Seite hatte zwei widersprüchliche Robots-Tags, und die Server schickten auch auf 404-Seiten einen „index“-Header; die internen API- und Monitoring-Hosts schicken jetzt „noindex“
- Neue Seiten werden nach jedem Deploy an Bing und andere IndexNow-Suchmaschinen gemeldet; vorher fehlte die Schlüsseldatei und die Meldungen wurden abgelehnt
- Kürzere Seitentitel und Beschreibungen, damit Suchergebnisse sie nicht mehr abschneiden

### Für Entwickler
- `Microsoft.Bcl.Cryptography` ist in Game Engine, Gateway und `OpenPlanningPoker.Shared` auf 10.0.16 festgelegt (GHSA-jhxf-6qff-p2jg, kommt über JwtBearer). `OpenPlanningPoker.Shared` 1.2.1 enthält die Korrektur; die Dienste bleiben auf 1.1.0
- Die Deploy-Workflows nehmen das optionale Secret `INDEX_NOW`; der Website-Build schreibt die Schlüsseldatei, und die Workflows senden die Sitemap-URLs an `api.indexnow.org`
- Die `/sitemap.xml` der App (Game Engine) listet `/`, `/game`, `/team` und `/org` und hat kein `lastmod`
- JSON-LD der Website: `@id` und `mainEntityOfPage` in jedem Artikel, `BlogPosting` für Blogbeiträge, kein `HowTo`; die `WebApplication` der App verweist auf die Organisation der Website

## [3.9.0] — 2026-11-27

Sieh, wer was im Raum, im Teamraum und in der Organisation geändert hat, mit der App auf Angular 22 und dem Backend auf Hot Chocolate 16.

### Hinzugefügt
- **Aktivitätsprotokoll** ([#20](https://github.com/bokunda/open-planning-poker/issues/20)): Hosts und Co-Hosts sehen im Panel „Aktivität“ im Raum, wer die Stimmen aufgedeckt oder gelöscht, Tickets bearbeitet oder gelöscht, das Kartendeck oder die Optionen geändert und Spieler entfernt oder befördert hat. Team-Owner sehen Mitgliedschaft, Referenztickets, API-Tokens und Webhooks im Teamraum, Organisations-Admins Mitglieder, Rollen und Teams auf der Organisationsseite. Einträge bleiben 90 Tage gespeichert; Stimmen werden nie protokolliert

### Geändert
- **App auf Angular 22** (von 21) mit Angular Material 22 und TypeScript 6.0. Für Spieler ändert sich nichts

### Behoben
- Emoji-Reaktionen funktionieren auch für Spieler, die den Raum über einen Link öffnen: Der Reaktionsstrom startete, bevor sie beigetreten waren, deshalb lehnte der Server ihn ab und sie sahen keine Reaktionen
- Fehlende Icons in der Retro („Sprint in Zahlen“, „Alle Karten aufdecken“, „Punktabstimmung starten“, „Abstimmung beenden und Ergebnisse zeigen“, Kartenmenüs) und an einigen anderen Stellen erschienen als fremde Zeichen; die Icon-Schrift enthält sie jetzt
- In der Mitgliederliste des Teamraums ragen die Badges „Owner“ und „Du“ bei langen Namen nicht mehr aus der Karte

### Für Entwickler
- Die Game Engine schreibt die Tabelle `audits` (die Migration `AddAuditLog` formt sie um): Befehle implementieren `IAuditedRequest`, und `AuditBehavior` schreibt den Eintrag nach einem erfolgreichen Handler; Dienste rufen `IAuditLog` auf. Neue Abfrage `activityLog(scope, scopeId, before, take)` mit Zugriffsprüfung je Bereich. Siehe `docs/audit-logs.md`
- Für den Build der App braucht es Node.js 22.22.3 oder 24.15 oder neuer (Angular CLI 22)
- Hot Chocolate 16.7.7 in beiden Subgraphen, im gemeinsamen Paket und im Gateway. Das Gateway wechselt auf Fusion v2: Es liefert `gateway.far` aus (mit der Nitro CLI von `backend/open-planning-poker-graphql-gateway/compose-gateway.sh` zusammengesetzt) statt `gateway.fgp`, und Name und URL jedes Subgraphen stehen in seiner `schema-settings.json`
- Die Bytes des Berichts und des Retro-Exports haben den Typ `[UnsignedByte!]!` (vorher `[Byte!]!`); die Werte sind unverändert
- `OpenPlanningPoker.Shared` 1.2.0 ist gegen Hot Chocolate 16 gebaut; die Dienste bleiben bei 1.1.0, bis es veröffentlicht ist

## [3.8.1] — 2026-11-26

Neue Schriften in der App, auf der Website und in den PDF-Berichten, mit kleineren Schriftdateien.

### Geändert
- **Neue Schriften**: Red Hat Display für Überschriften und die Zahlen auf den Karten, Red Hat Text für Text und Red Hat Mono für Ticket-Schlüssel, den Timer und Codes, in der App, auf der Website, in den PDF-Berichten und im Vorschaubild der Zusammenfassung. Die Schriftdateien sind kleiner als vorher

## [3.8.0] — 2026-11-22

Mit der öffentlichen API auf den Schätzungen des Teams aufbauen, Teams in einer Organisation vergleichen und optionale KI-Hilfe nutzen, die nie eine Karte wählt.

### Hinzugefügt
- **Öffentliche API und Webhooks**: Team-Inhaber erstellen API-Tokens und lesen Sitzungen, Tickets und Schätzungen des Teams unter `https://ge.openplanningpoker.com/api/v1`. Signierte Webhooks für `ticket.estimated` und `session.finished`, mit Wiederholungen und den letzten 20 Zustellungen im Team-Raum. Dokumentation unter `/public-api/`
- **KI-Assistent** (optional, aus, bis der Server einen API-Schlüssel hat und der Host ihn einschaltet): eine Klarheitsprüfung vor dem Abstimmen, Ideen zum Aufteilen eines zu großen Tickets und eine Zusammenfassung der Diskussion in einem Satz für den Jira-Kommentar und den PDF-Bericht. Er schlägt nie eine Karte vor
- **Organisationen**: mehrere Team-Räume eines Unternehmens an einem Ort, Einladungslink, Rollen Admin und Mitglied, und die Einigkeit beim ersten Abstimmen, Neuabstimmungen und Velocity aller Teams nebeneinander mit CSV-Download
- **Website**: ein Rechner für Velocity und Kapazität, Story-Point-Skalen mit T-Shirt-Umrechner, Seiten zu Jira, GitHub, Linear und Azure DevOps, Remote-Teams, Scrum-Einsteigern, Magic Estimation und Sprint-Planung, ein fairer Vergleich von Planning-Poker-Tools und ein Blog
- Seitenaufrufe und Räume pro Website-Seite, ohne Cookies gezählt, in einem Grafana-Bericht

### Behoben
- Die Game Engine begrenzt Anfragen an die öffentliche API pro Token und die Zählung von Besuchen pro Adresse

### Für Entwickler
- Migrationen `AddPublicApi`, `AddAiAssistant`, `AddOrganizations`
- Optionales Secret `ANTHROPIC_API_KEY` für das Deployment; Prometheus behält 45 Tage
- Mobiler Lighthouse-Check über alle Website-Seiten in CI

## [3.7.0] — 2026-11-21

Die Sprint-Retro im selben Team-Raum, ausgehend von den Zahlen des Teams.

### Hinzugefügt
- **Sprint-Retros**: Der Inhaber des Teams startet im Team-Raum eine Retro für einen Sprint, mit Lief gut / Verbessern / Ideen, Beginnen / Aufhören / Weitermachen, Wütend / Traurig / Froh oder 4L. Alle aus dem Raum des Sprints machen über den Link mit, auch Gäste, und alle sehen jede Änderung sofort
- **Still schreiben**: Jede Person sieht nur ihre eigenen Karten und die Anzahl pro Spalte, bis der Host aufdeckt. Namen bleiben verborgen, außer der Host zeigt sie
- **Gruppieren und abstimmen**: Ähnliche Karten aufeinanderziehen (oder am Handy über das Kartenmenü) und die Gruppe benennen, dann Punkte verteilen (standardmäßig 3). Die Punkte bleiben bis zum Ergebnis verborgen, dann sortieren sich die Karten nach Punkten
- **Maßnahmen** mit Verantwortlichen, für eine Karte oder die ganze Retro. Offene Maßnahmen kommen in der nächsten Retro wieder und bleiben im Team-Raum, bis sie erledigt sind
- **Sprint in Zahlen**: geschätzte und geplante Punkte, die Velocity der letzten Sprints, Tickets, die viel länger oder kürzer als ihre Karte dauerten, und Tickets, bei denen das Team unsicher war. Jede Zahl wird mit einem Klick zur Karte
- **Retro herunterladen** als Markdown oder PDF und eine kurze Zusammenfassung an den Slack- oder Teams-Webhook des Teams

### Behoben
- PDF-Bericht und Vorschaubild des Rückblicks schlugen fehl, wenn ein Spiel- oder Ticketname ein Emoji enthielt
- Jira-Boards und -Sprints verlangten gleich nach dem Verbinden ein erneutes Verbinden: Die App fragt Jira jetzt nach den Rechten für Boards und Sprints. Verbundene Spieler verbinden Jira noch einmal
- „Post the session summary“ und „Save all estimates to the tracker“ erscheinen nur, wenn sie etwas tun können

### Für Entwickler
- Migration `AddRetros`

## [3.6.0] — 2026-11-18

Teilen, wie eine Sitzung gelaufen ist, und dem Raum den Look des eigenen Teams geben.

### Hinzugefügt
- **Rückblick teilen**: Der Host schaltet im Raum-Menü einen schreibgeschützten Link ein. Er zeigt die Tickets, die endgültigen Schätzungen, die Summe der Punkte, die Konsens-Quote und die Dauer der Diskussion. Keine Beschreibungen, Notizen oder einzelnen Stimmen; Namen nur, wenn der Host sie erlaubt. Wird das Teilen beendet, funktioniert der Link nicht mehr
- **Link-Vorschau**: Ein Rückblick-Link in Slack, Teams oder E-Mail zeigt eine Karte mit dem Raumnamen und drei Zahlen. Ein Einladungslink zeigt „„Raumname” beitreten — Planning Poker” in der Sprache des Besuchers
- **Konfetti bei Konsens**, wenn alle dieselbe Karte wählen, ab dem dritten Mal mit „3 in Folge!”. Beachtet reduzierte Bewegung; der Host kann es ausschalten
- **Raum-Look**: sechs Tisch-Themes, die alle im Raum sehen, Winter-Kartenrücken vom 1. Dezember bis 6. Januar und ein Emoji-Avatar, den jeder Spieler wählt
- **Mit dem eigenen Team spielen**: Nach einer Sitzung sieht ein Gast höchstens einmal pro Woche eine Karte, die einen neuen Raum mit demselben Deck öffnet
- **Badge** für README oder Website, hell und dunkel, mit Markdown und HTML auf der Support-Seite

### Behoben
- Das Ändern einer Diskussionsoption im Raum-Menü (Notizen, Reaktionen, Timer) schlug auf dem Server fehl

### Für Entwickler
- Migration `AddRecapsAndRoomLook`
- `GET /recap/{token}/card.png` in der Game Engine

## [3.5.0] — 2026-11-18

Ein langes Backlog in Minuten sortieren und mit den eigenen Zahlen des Teams planen, was in den Sprint passt.

### Hinzugefügt
- **Backlog sortieren**: ein Board mit einer Spalte pro Karte. Die Spieler ziehen Tickets ohne Absprache auf die Karte, die sie für passend halten; am Handy verschiebt das ⋮-Menü eines Tickets es. Alle sehen jeden Zug sofort
- **Besprechen**: Ein Ticket, das dreimal verschoben wurde oder das ein anderer Spieler auf eine andere Karte gezogen hat, wird für ein Gespräch markiert. Der Host kann darüber normal abstimmen lassen oder die Markierung entfernen
- **Schätzungen übernehmen**: Der Host macht die Spalten in einem Schritt zu endgültigen Schätzungen. Markierte Tickets werden übersprungen. Die Schätzungen zählen in Velocity, PDF, CSV und Referenz-Historie wie abgestimmte
- **Alle Schätzungen im Tracker speichern**: Jedes verknüpfte Ticket mit endgültiger Schätzung wird nacheinander in Jira, GitHub, Linear oder Azure DevOps gespeichert, mit Fortschritt und erneutem Versuch für fehlgeschlagene
- **Sprint planen** im Team-Raum: Sprint-Länge und verfügbare Tage jedes Mitglieds, ein Punkte-Budget aus den letzten Sprints (Punkte pro Personentag, wenn die Tage bekannt sind), die für den Sprint gewählten Tickets mit Füllbalken und eine Kopie des Plans als Text
- **In einen Jira-Sprint verschieben**: Die geplanten Jira-Issues kommen in einen aktiven oder zukünftigen Sprint eines Boards, über die Jira-Verbindung des Inhabers

### Für Entwickler
- Migrationen `AddSortingBoard` und `AddSprintPlan`


## [3.4.0] — 2026-11-18

Bessere Diskussionen nach dem Aufdecken, Referenz-Tickets für Team-Räume, drei weitere Issue-Tracker, Auswertungen der Schätzungen und alles, was die Store-Einträge brauchen.

### Hinzugefügt
- **Frag die Ausreißer**: Nach einer großen Streuung können die niedrigste und die höchste Stimme kurz notieren, warum sie ihre Karte gewählt haben. Alle sehen die Notiz neben den Ergebnissen, und sie kommt in den PDF-Bericht und den Jira-Kommentar
- **Diskussions-Timer**: eine Raum-Option (2, 3 oder 5 Minuten), die beim Aufdecken startet und dann fragt: „Noch einmal abstimmen oder weiter?“
- **Sicherheits-Check**: Nach der endgültigen Schätzung geben die Spieler an, wie sicher sie sind, von 1 bis 5. Tickets unter 3 werden in der Ticketliste, im PDF und in der CSV markiert
- **Reaktionen**: 👍 🤔 ☕ 🎉 😂 👀 schweben kurz über dem Tisch. Sie werden nicht gespeichert und beachten „Bewegung reduzieren“
- **„?“- und Pausen-Karten**: werden getrennt von den Zahlen gezählt. Ist die Hälfte des Raums unsicher, kann der Host das Ticket als „braucht mehr Informationen“ markieren; möchte die Hälfte eine Pause, bekommt der Host einen Hinweis
- **Referenz-Tickets in Team-Räumen**: Hefte ein geschätztes Ticket als Beispiel für seine Karte an (zwei pro Karte, mit Notiz). Beim Abstimmen zeigt ein Referenz-Panel sie zusammen mit bis zu drei ähnlichen Tickets aus früheren Sprints
- **Schätzungs-Historie**: Durchsuche alle geschätzten Tickets eines Teams nach Titel, Schlüssel oder Beschreibung, filtere nach Karte und hefte direkt aus den Ergebnissen an
- **GitHub, Linear und Azure DevOps**: einmal verbinden, Issues aus einem Repository, Team oder Projekt importieren und die vereinbarte Schätzung nach dem Aufdecken zurückspeichern. Jeder Tracker erscheint, sobald der Server ihn eingerichtet hat
- **Wie die Sitzungen liefen**: pro Sprint im Team-Raum der Anteil der Tickets, die in der ersten Runde einig waren, neue Runden pro Ticket, Diskussionszeit und Tickets, die mehr Informationen brauchen. Nur Zahlen für das Team, nie pro Spieler
- **Genauigkeit der Schätzungen**: wie lange die Jira-Tickets jeder Karte wirklich gedauert haben, mit Median, Spanne und den Tickets, die einen Blick in der Retro wert sind
- **Zusammenfassung der Sitzung**: Der Host kann eine kurze Zusammenfassung im Slack-Thread des Spiels posten oder über den Incoming Webhook des Teams in einem Slack- oder Teams-Kanal
- **Ein Jira-Issue direkt in Jira schätzen**: Die App mit dem Panel im Jira-Issue öffnet ein Spiel mit dem Issue als erstem Ticket, bereit für „Save to KEY“
- **Seiten zu Integrationen, Datenschutz, Support und Nutzungsbedingungen** auf der Website, auf Englisch, Serbisch und Deutsch

### Geändert
- Raum-Optionen: Die neuen Diskussions-Optionen sind im Menü Raum. Ausreißer-Notizen und Reaktionen sind standardmäßig an, Sicherheits-Check und Diskussions-Timer aus
- Das Teams-App-Paket (2.1.0) verlinkt die neue Datenschutzerklärung und die Nutzungsbedingungen

### Für Entwickler
- Migrationen `AddFacilitation`, `AddTeamAnchors`, `AddTrackers` und `AddInsights`. Bestehende Ticket-Verknüpfungen werden als Jira markiert
- Neue Secrets für die Tracker: `GH_TRACKER_CLIENT_ID/SECRET`, `LINEAR_CLIENT_ID/SECRET`, `AZURE_DEVOPS_CLIENT_ID/SECRET` (siehe `docs/integrations.md`). Die Checklisten für die Store-Einreichungen stehen in `docs/integrations/marketplace.md`
## [3.3.0] — 2026-11-17

Microsoft Teams für jede Organisation: Open Planning Poker ist jetzt ein Tab in Teams.

### Hinzugefügt
- **Microsoft-Teams-Tab**: Füge Open Planning Poker zu einem Meeting, Kanal oder Chat hinzu. Starte ein neues Spiel im Tab (du wirst Host) oder zeige ein Spiel, das du schon hast. Alle stimmen im Tab ab, im Seitenbereich oder auf der Meeting-Bühne, in einer kompakten Ansicht ohne Kopf- und Fußzeile der Website
- **Für Teams-Admins**: Das App-Paket `open-planning-poker-teams.zip` hängt an jedem Release. Lade es einmal im Teams Admin Center hoch; es braucht keine Azure-Einrichtung und keine Anmeldung

### Geändert
- Der Teams-Bot und seine Nachrichtenerweiterung werden durch den Tab ersetzt. Sie brauchten einen Azure-Bot in unserer eigenen Microsoft-365-Organisation, daher hätten andere Organisationen sie nicht nutzen können

## [3.2.1] — 2026-11-17

### Behoben
- **Kartensatz**: Wenn du ein Spiel mit einem anderen Kartensatz als Fibonacci erstellt hast, hast du als Host trotzdem die Fibonacci-Karten gesehen, alle anderen aber den gewählten Kartensatz. Jetzt bekommen alle von Anfang an den gewählten Kartensatz

## [3.2.0] — 2026-11-17

Open Planning Poker arbeitet mit den Tools, die dein Team schon nutzt: Jira, Slack und Microsoft Teams.

### Hinzugefügt
- **Jira Cloud**: Verbinde deine Jira-Site einmal im Import-Dialog. **Aus Jira** importiert die Issues eines Sprints, eines Boards oder einer JQL-Abfrage (bis zu 100, mit ihren Story Points; Issues, die schon im Spiel sind, werden übersprungen). Jedes Ticket behält seinen Schlüssel und einen Link zum Issue. Nach dem Aufdecken schreibt **In KEY speichern** die vereinbarte Schätzung in die Story Points des Issues, auf Wunsch mit einem Kommentar mit den Stimmen
- **Slack**: `/poker Sprint 43` in einem beliebigen Channel erstellt einen Raum und postet einen **Join**-Button. Nur wer den Befehl ausgeführt hat, erhält den Link zum Leiten des Spiels, und das Ergebnis jedes Aufdeckens wird im Thread gepostet
- **Microsoft Teams**: Starte einen Raum über die Messaging-Erweiterung und teile ihn als Karte, oder füge Open Planning Poker als Meeting-Tab hinzu. Das Ergebnis jedes Aufdeckens wird im Chat gepostet

### Sicherheit
- Jira- und Slack-Tokens werden verschlüsselt auf dem Server gespeichert und erreichen nie den Browser. Das Trennen von Jira löscht sie
- Slack-Anfragen werden mit Slacks Signatur geprüft, Teams-Anfragen mit den Schlüsseln des Bot Frameworks

### Für Entwickler
- Die Einrichtung jeder Integration steht in `docs/integrations.md`; jede bleibt aus, bis ihre Secrets gesetzt sind
- Spike zu einem Atlassian-Forge-Issue-Panel, mit Prototyp und Empfehlung: `docs/integrations/jira-forge-spike.md`


## [3.1.0] — 2026-11-17

Sicherer und leichter zu betreiben: nächtliche Backups, ein Alarm bei Serverfehlern und ein Passwort für Redis.

### Hinzugefügt
- **Nächtliche Datenbank-Backups**: jede Nacht eine verschlüsselte Kopie der Spiele, Tickets und Stimmen, 14 Tage auf dem Server und auf einer eigenen Hetzner Storage Box aufbewahrt. Jedes Backup wird geprüft, und einmal im Monat wird es in eine Wegwerf-Datenbank zurückgespielt, um zu zeigen, dass es funktioniert. Ein fehlgeschlagenes Backup öffnet ein GitHub-Issue
- **Alarm bei Serverfehlern**: Grafana schickt eine E-Mail, wenn das Gateway, die Game Engine oder das User Management 5 Minuten lang mehr als 2 % der Anfragen mit einem Fehler beantwortet, mit Links zu den Metriken und Logs

### Sicherheit
- Redis verlangt ein Passwort; die Dienste erhalten es zur Laufzeit aus einem Secret
- Die Deploys von Redis und PostgreSQL erreichen den privaten Server nur über den öffentlichen Server

### Geändert
- Redis speichert seine Daten auf einem Volume, ein Neustart oder Update löscht also keine Benutzernamen, Chats und Timer mehr
- Grafana ist auf 11.5.2 festgelegt, und die Datenquellen werden aus dem Repository eingerichtet


## [3.0.0] — 2026-11-13

Jeder Teil von Open Planning Poker auf aktuellen, unterstützten Versionen. Für Spieler ändert sich nichts; wer selbst hostet, braucht die neuen Laufzeitumgebungen.

### Geändert
- **Backend auf .NET 10 LTS**: alle Dienste und Docker-Images, mit EF Core 10, Npgsql 10, Microsoft.Extensions 10, FluentValidation 12, OpenTelemetry 1.21, QuestPDF 2026.9 und Serilog 10
- **App auf Angular 21** (von 19) mit Angular Material 21, dem eingebauten Control Flow in allen Templates, Apollo Client 4 mit apollo-angular 14, GraphQL 16, Express 5 für das serverseitige Rendern und zone.js 0.16
- **Website auf Tailwind CSS 4**; das ungenutzte Paket Flowbite ist entfernt. Die Seiten sehen gleich aus, und die Zahl der GitHub-Sterne hat jetzt ihre Trennlinie

### Entfernt
- Ungenutzte Pakete: Duende.AccessTokenManagement, Entity Framework 6 und AutoMapper

### Für Entwickler
- Selbsthosting braucht die .NET-10-Laufzeit (in den Docker-Images enthalten) und Node.js 22.12 oder neuer für die App
- Bewusst beibehalten: **HotChocolate und Fusion 15** (Fusion 16 nutzt ein neues Gateway-Format und eine neue Komposition, eine eigene Migration), **Angular 22** (seine CLI braucht Node.js 22.22 / 24.15, der nächste Schritt), **MediatR 12** (neuere Versionen brauchen eine kommerzielle Lizenz), **xUnit 2** (xUnit v3 ist ein neues Testmodell), **TypeScript 5.9** (Angular 21 unterstützt TypeScript 7 nicht) und das gemeinsame NuGet-Paket auf .NET 9 (Dienste auf .NET 10 nutzen es unverändert)

## [2.4.1] — 2026-11-13

Die App passt aufs Handy, und zwei neue Anleitungen zum Spiel.

### Hinzugefügt
- **Neue Anleitungen**: „So nutzt du Open Planning Poker“, ein Rundgang durch das ganze Spiel (Räume, Rollen, Abstimmen, Aufdecken, endgültige Schätzung, Berichte, asynchrones Abstimmen und Teamräume), und „Asynchrones Planning Poker“ zum Schätzen vor dem Meeting. Beide auf Englisch, Serbisch und Deutsch und auf der Startseite

### Behoben
- **Handys**: Der Header schneidet deinen Namen nicht mehr ab (unter 420 px zeigt der Chip deine Initiale), und die Links im Footer brechen um, statt über den Bildschirm hinauszulaufen. Kein seitliches Scrollen bei 360–390 px
- **Dialog „Neues Spiel“**: Der Button „Spiel erstellen“ bleibt unten sichtbar, während du durch die Decks scrollst


## [2.4.0] — 2026-11-13

Die Anleitungen und das Änderungsprotokoll auf Serbisch und Deutsch, und Deploys ohne Passwörter.

### Hinzugefügt
- **Anleitungen und Änderungsprotokoll auf Serbisch und Deutsch**: alle vier Anleitungen und das Änderungsprotokoll unter `/sr/` und `/de/`, verknüpft über `hreflang`. Die Sprachauswahl im Footer bleibt auf derselben Seite, und die Sitemap listet jede Seite in jeder Sprache
- **Meldungen des User Management in deiner Sprache**: Fehler zum Benutzernamen, zu vielen Anfragen und einem unbekannten Benutzer folgen der Sprache der App, wie die der Game Engine

### Geändert
- „Neuigkeiten“ auf der serbischen und deutschen Startseite kommen aus dem übersetzten Änderungsprotokoll, mit dem Datum in der Sprache der Seite

### Behoben
- Auf `/sr/` und `/de/` führte der Link „English“ im Footer auf dieselbe übersetzte Seite

### Sicherheit
- Deploys melden sich mit einem eigenen SSH-Schlüssel statt mit einem Passwort auf den Servern an; `appleboy/scp-action` 1.0.0

### Für Entwickler
- Die übersetzten Änderungsprotokolle liegen in `frontend/open-planning-poker-website/i18n/<lang>/CHANGELOG.md`: Jedes Release aus `CHANGELOG.md` muss im selben PR dort ergänzt werden, sonst schlägt der Build der Website fehl


## [2.3.1] — 2026-11-13

### Geändert
- Der Footer der Website verlinkt nicht mehr auf die Anleitungen „Was ist Planning Poker“ und „Karten und Skalen“; sie stehen weiterhin unter Anleitungen im Menü und auf der Startseite

## [2.3.0] — 2026-11-13

Open Planning Poker in deiner Sprache, als App auf dem Handy installierbar, und jeder Pull Request von Anfang bis Ende getestet.

### Hinzugefügt
- **Serbisch und Deutsch**: Die App gibt es auf Englisch, Serbisch (lateinische Schrift) und Deutsch. Sie folgt der Sprache des Browsers, du kannst sie im Menü ändern, und die Wahl wird gespeichert. Auch Datumsangaben, der CSV-Export, Fehlermeldungen des Servers und der PDF-Bericht sind übersetzt
- **Website auf Serbisch und Deutsch**: die Startseite unter `/sr/` und `/de/`, verknüpft über `hreflang` und in der Sitemap aufgeführt, mit einer Sprachauswahl im Footer
- **Installierbare App**: Installiere Open Planning Poker auf deinem Handy oder Computer. Die App öffnet sich auch offline und zeigt den Hinweis „Du bist offline“, bis die Verbindung wieder da ist. Das Installationsangebot erscheint höchstens einmal pro Woche, und „App installieren“ steht im Menü
- **Angebot zum Neuladen**, wenn eine neue Version der App bereit ist

### Geändert
- Seiten werden auf dem Server in der Sprache jedes Besuchers gerendert, statt vorab erzeugt zu werden
- Das Menü der Website erscheint erst auf breiteren Bildschirmen, damit längere Bezeichnungen passen

### Für Entwickler
- Integrationstests für die Game Engine mit echtem PostgreSQL und Redis (Testcontainers): Aktionen nur für den Host, verdeckte Stimmen, erneut abstimmen, der Timer, Zugriff auf den Chat, übersetzte Fehler und der PDF-Bericht
- Playwright-End-to-End-Tests über den ganzen Stack (`docker-compose.e2e.yml`): Spiel erstellen, ein zweiter Spieler tritt bei, Tickets hinzufügen und importieren, abstimmen, aufdecken, erneut abstimmen, der gemeinsame Timer und der PDF-Export, mit axe-Prüfungen der Barrierefreiheit auf Desktop und Handy
- Ein CI-Workflow für jeden Pull Request: Unit- und Integrationstests des Backends, eine Prüfung auf verwundbare Pakete, Builds von App und Website, die Übersetzungsprüfung, End-to-End-Tests und Lighthouse-Budgets (Leistung ≥ 90, Barrierefreiheit 100, Best Practices ≥ 95, SEO ≥ 92, wobei jedes SEO-Audit einzeln geprüft wird)

## [2.2.1] — 2026-11-13

### Sicherheit
- Sicherheitshärtung des Chats und der WebSocket-Verbindung; der Chat lädt nach dem Beitritt zum Spiel
- Sicherheitsupdates von Abhängigkeiten: HotChocolate 15.1 in allen Diensten, OpenTelemetry 1.19 im gemeinsamen Paket

### Behoben
- Einen Spieler zum Beobachter oder Co-Host zu machen, schlug mit einem Serverfehler fehl (aus der Datenbank geladene Spieler verloren ihre ID, sodass die Änderung keine Zeile traf)
- Das serverseitige Rendern von Spielseiten öffnet keine WebSocket-Subscriptions mehr (Node 22 hat ein globales `WebSocket`), was den App-Server zum Absturz bringen konnte

### Geändert
- Das gemeinsame Paket `OpenPlanningPoker.Shared` 1.1.0 hängt nicht mehr von Prerelease-Paketen ab; die ungenutzten Console-, Prometheus- und Zipkin-Exporter, die HTTP-Instrumentierung und die Prozessmetriken wurden entfernt

## [2.2.0] — 2026-11-13

Leitet den Raum gemeinsam, schätzt vor dem Meeting und behaltet die Geschichte eines Teams an einem Ort.

### Hinzugefügt
- **Beobachter**: Tritt einem Spiel nur zum Zuschauen bei. Beobachter haben keine Karten, zählen nicht bei „x/y abgestimmt“ und können auch auf dem Server nicht abstimmen. Umschalten im Menü neben deinem Namen
- **Co-Hosts und Übergabe des Spiels**: Der Host kann Spieler zu Co-Hosts machen (sie fügen Tickets hinzu, decken auf, steuern den Timer und die Raumoptionen) oder jemand anderen zum Host machen. Hosts und Co-Hosts können einen Spieler entfernen; seine Stimmen bleiben an den Tickets
- **Endgültige Schätzung**: Nach dem Aufdecken wählt der Host die Karte, auf die sich das Team geeinigt hat (die häufigste Karte ist markiert). Sie wird in der Ticketliste angezeigt und im PDF-Bericht, im CSV-Export und in der Velocity des Teams verwendet
- **Automatisches Aufdecken**: eine Raumoption, die die Karten umdreht, sobald jeder Spieler (keine Beobachter) abgestimmt hat
- **Tickets bearbeiten, löschen und sortieren**: über das Menü der Ticketliste oder per Drag-and-drop. Ticketbeschreibungen unterstützen eine kleine Markdown-Teilmenge (fett, kursiv, Code, Listen, Links)
- **CSV-Export** der Ergebnisse, neben dem PDF-Bericht
- **Asynchrones Abstimmen**: Der Host öffnet ein Abstimmungsfenster (24 Stunden, 3 Tage oder eine Woche). Alle stimmen selbstständig über alle Tickets ab; die Stimmen bleiben verdeckt, bis der Host jedes Ticket im Meeting aufdeckt
- **Teamräume** (`/team`): ein dauerhafter Raum pro Team mit Einladungslink, Mitgliedern, Sprintplanungen, der Sprint-Historie und einem Velocity-Diagramm (Punkte pro Sprint, Durchschnitt der letzten drei Sprints, mit Tabellenansicht)
- **Das Projekt unterstützen**: ein „Buy me a coffee“-Button (Ko-fi) im Header und Footer der App und auf der Website, und GitHub Sponsors im App-Menü, im Über-Dialog, im Unterstützungsbereich der Website und in der README (`.github/FUNDING.yml`). Klicks werden als GA4-Ereignis `donate_click` gezählt (Plattform und Platzierung, keine personenbezogenen Daten). Der Über-Dialog und die Website stellen den Entwickler vor

### Geändert
- Spieler in einem Raum erhalten Live-Updates, wenn jemand die Rolle wechselt, Co-Host wird, den Raum verlässt oder entfernt wird, und wenn sich Tickets oder Raumoptionen ändern (`onGameChanged`)
- Ein Spiel löschen darf nur der Host (keine Co-Hosts)
- Datenbank: neue Spalten für den Host, Rollen, die Ticketreihenfolge, die endgültige Schätzung und Raumoptionen sowie Tabellen für Teamräume. Bestehende Spiele behalten ihren Ersteller als Host, und ihre Tickets behalten ihre Reihenfolge

## [2.1.1] — 2026-11-13

Ein neu gestalteter PDF-Bericht, dazu saubere CI-Läufe und Builds.

### Geändert
- **PDF-Bericht neu gestaltet**, passend zu App und Website: das Logo und das Markenviolett, Figtree und Bricolage Grotesque (voller Zeichensatz, damit Namen wie „Đorđe Čolić“ richtig gedruckt werden), Übersichtskacheln (Tickets, aufgedeckt, Spieler, durchschnittliche Schätzung) und eine Karte pro Ticket mit Schätzung, Durchschnitt, Median, einer Kennzeichnung Konsens / fast Konsens / große Streuung, einer Stimmverteilung und wer was gewählt hat. Seitenzahlen und ein Link zu openplanningpoker.com im Footer
- Die Schätzung jedes Tickets ist die häufigste Karte (bei Gleichstand die Karte, die dem Median am nächsten liegt), statt eines einfachen Durchschnitts
- QuestPDF 2025.1.7 → 2025.7.4 (abgerundete Ecken)
- **GitHub Actions auf Node 24**: `actions/checkout` v7.0.1 und `actions/setup-dotnet` v6.1.0 (die alten Versionen liefen auf dem veralteten Node 20)
- **Runner auf `ubuntu-24.04` festgelegt** statt `ubuntu-latest`, damit der Wechsel von `ubuntu-latest` auf Ubuntu 26 den Build nicht unangekündigt ändert

### Behoben
- **Ticketstimmen konnten mit einer Null-Referenz fehlschlagen**, wenn die Stimmenabfrage einen Fehler zurückgab; das Mapping liefert jetzt eine leere Liste
- **Build-Warnungen**: Nullable-Warnungen in den GraphQL-Mappings, fehlende XML-Dokumentation beim JWT-Setup und zwei Versionen von `Microsoft.EntityFrameworkCore.Relational` in der Game Engine (jetzt überall 9.0.3). Game Engine, User Management und das Fusion-Gateway bauen ohne Warnungen
- **Häkchen auf der Website**: Die Symbole in der Liste oben („Ohne Anmeldung“, „Läuft auf dem Handy“, ...) saßen 2px unter dem Text; jetzt sind sie bei jeder Schriftgröße auf der Zeile zentriert

## [2.1.0] — 2026-11-12

Ein gemeinsamer Timer für das ganze Team, ein schnellerer erster Start und Anleitungen auf der Website.

### Highlights
- **Gemeinsamer Timer**: Der Host startet ihn, alle sehen denselben Countdown, und die Karten werden aufgedeckt, wenn er abläuft
- **Schneller**: etwa 25 % weniger JavaScript beim ersten Laden, Schriften von unserer eigenen Domain, der Spielraum lädt erst, wenn ein Spiel offen ist
- **Raumaktionen immer sichtbar**: Link kopieren, PDF exportieren und Verlassen sind Buttons neben Einladen statt eines Menüs
- **Anleitungen auf der Website**: was Planning Poker ist, wie man eine Sitzung leitet, Kartenskalen und Selbsthosting
- **Suche und KI-Agenten**: Private Räume werden nicht mehr indexiert, echte 404-Seiten und ein ARD-Manifest (`/.well-known/ard.json`) für KI-Agenten

### Hinzugefügt
- **Gemeinsamer Abstimmungs-Timer**: Der Timer des Hosts läuft jetzt auf dem Server, sodass jeder Spieler denselben Countdown sieht (und den Ring auf dem Tisch), auch wer beitritt, während er läuft. Neue Mutationen `startTimer` / `stopTimer` (nur Host), Abfrage `gameTimer` und Subscription `onTimerChanged`; der Zustand liegt in Redis. Bei null werden die Karten aufgedeckt, wie bisher

### Geändert
- **Timer-Steuerung**: eine Pille mit der Zeit, Chips für die Dauer (30s, 1m, 2m, 3m, 5m) und Start/Stop, statt eines Dropdowns und dreier Symbolbuttons
- Großschreibung nur am Satzanfang für die übrigen Beschriftungen: „Reveal cards“, „Vote again“, „New ticket“, „Chat“, „Paste a list“, „Upload a file“, „T-shirt sizes“
- **Raum-Header**: „Link kopieren“, „PDF exportieren“ und „Verlassen“ sind immer neben „Einladen“ sichtbar (auf Handys nur als Symbole); das ⋮-Menü ist weg
- **Ticketbeschreibung** wird standardmäßig unter dem Ticketnamen angezeigt; der Info-Button blendet sie aus
- **„Modified Fibonacci“ heißt jetzt „Fibonacci v2“**, mit einem erklärenden Tooltip
- **Brotkrümelnavigation** ist auf breiten Bildschirmen am Header ausgerichtet

### Projekt
- **Releases**: Hat die Version in `package.json` noch kein Tag, setzt ein Workflow das Tag `vX.Y.Z` und veröffentlicht ein GitHub-Release mit dem CHANGELOG-Abschnitt dieser Version
- **Dependabot**: wöchentliche, gruppierte Updates für npm (App, Website), NuGet (alle Dienste), Docker-Images und GitHub Actions
- **Verfügbarkeitsprüfung** alle 15 Minuten (Website, Changelog, App, ai-catalog, GraphQL-Gateway); ein Ausfall öffnet ein GitHub-Issue mit dem Label `uptime`, die Erholung schließt es
- Die Build-Ausgabe der Website (`dist/`) und vier ungenutzte Bilder sind nicht mehr im Repository

### Leistung
- **Kleinerer erster Start**: initiales JavaScript 1148 → 857 KB (unkomprimiert). Der Spielraum ist ein eigener Chunk, der geladen wird, sobald ein Spiel offen ist (`@defer`); Dialoge (neues Spiel, Beitreten, Ticket, Import, Einladen, Benutzername, Über) laden beim ersten Öffnen; die Animations-Engine lädt nach dem Start (`provideAnimationsAsync`)
- **Demo-Tisch hydriert im Leerlauf**: weiterhin auf dem Server gerendert, sein JS lädt, wenn der Browser nichts zu tun hat (inkrementelle Hydration)
- **Symbole**: Nur die 25 Material Symbols, die die App nutzt, werden geladen, statt der ganzen Material-Icons-Schrift
- **Globales CSS** 168 → 74 KB: Material-Themes nur für die Komponenten, die die App nutzt
- **Analytics** (GA4, Clarity) laden, nachdem die Seite geladen ist und der Browser im Leerlauf ist; fast alle erzwungenen Layout-Lesevorgänge auf der Startseite kamen von Clarity
- **Schriften von unserer eigenen Domain** (App und Website): keine Anfragen an Google Fonts, Teilmengen latin + latin-ext, Bricolage Grotesque fest auf optische Größe 48 (42 KB statt 77 KB), vorab geladen
- **Die App ruft das Fusion-Gateway direkt auf**; das YARP-API-Gateway ist entfernt (ein Netzwerk-Hop weniger bei jeder Anfrage)
- **Caching der Website**: Das Stylesheet hat einen Inhalts-Hash im Namen, sodass ein neues Release nie hinter einem einjährigen Cache verborgen bleibt; Bilder werden eine Woche gecacht

### SEO
- **Anleitungen auf der Website**: vier neue Seiten (was Planning Poker ist, wie man eine Sitzung leitet, Karten und Skalen, Selbsthosting) mit strukturierten Daten für Article, FAQ, HowTo und Brotkrümel, verlinkt von der Startseite, dem Header und dem Footer
- **Echte 404-Seiten** auf Website und App (beide beantworteten unbekannte URLs mit 200 und der Startseite); die 404-Seite der Website nutzt das Design der Website
- **App**: Spielräume und Tickets sind `noindex` (sie sind privat und kurzlebig); `/game` verweist per Canonical auf `/`; die Überschrift der Startseite ist das `h1` der Seite; neue Beschreibung und eine Social-Media-Karte in 1200×630
- Sitemap mit den Anleitungen und Screenshots; `robots.txt` ohne `Crawl-delay`; `llms.txt` für die Website
- Gemeinsame Head-, Header- und Footer-Teile für jede Seite der Website
- **KI-Agenten**: Das ARD-Manifest wird unter `/.well-known/ard.json` ausgeliefert (der Ort, den die aktuelle Spezifikation und Lighthouse verwenden), angekündigt mit `<link rel="ard">` und einer `Agentmap:`-Zeile in `robots.txt`; `ai-catalog.json` bleibt für ältere Tools. Vorher lieferte `/.well-known/ard.json` die HTML-Seite, was Lighthouse als ungültiges JSON meldete
- **Geschwindigkeit der Website**: Das Stylesheet ist eingebettet (keine render-blockierende Anfrage), Screenshots gibt es in 480/800/1200 px für kleinere Bildschirme, und der GitHub-Stern-Button ist ein einfacher Link mit der beim Build abgerufenen Zahl statt eines Drittanbieter-Skripts

## [2.0.0] — 2026-11-11

Ein neues Aussehen für die ganze App, rund um einen echten Pokertisch, dazu eine Runde Sicherheit und Zuverlässigkeit im Backend.

### Highlights
- **Ein echter Pokertisch**: Jeder Spieler hat einen Platz, deine Karte fliegt auf den Tisch, und beim Aufdecken drehen sich die Karten nacheinander um
- **Ergebnisse, die das Gespräch leiten**: Verteilung, Durchschnitt, Median und ein nächster Schritt, wenn die Stimmen weit auseinander liegen
- **Wähle dein Deck beim Erstellen eines Spiels**, mit einer Vorschau der Karten
- **Unterstützung für Tastatur und Screenreader**: Tippe den Wert einer Karte, um abzustimmen; WCAG-AA-Kontrast im hellen und dunklen Modus
- **Fürs Handy gemacht**: Deine Karten bleiben am unteren Bildschirmrand, und der Tisch zeigt alle
- **Sicherer von Anfang an**: Die Host-Rolle und verdeckte Stimmen werden auf dem Server durchgesetzt, mit Anfragelimits und strengeren GraphQL-Grenzen

### Letzter Schliff
- **Header**: helle Leiste, die oben bleibt, mit dem Logo, dem Markennamen in der Display-Schrift und deinem Namen als Chip mit Initiale
- **Dialoge**: ein Stil für jeden Dialog (neues Spiel, Beitreten, neues Ticket, Import, Einladen, dein Name, Über): verschwommener Hintergrund, eine Zeile, die sagt, wofür der Dialog da ist, ein Hauptbutton in voller Breite
- **Dialog für ein neues Spiel**: Deck-Auswahl mit Mini-Karten, eine Live-Vorschau für ein eigenes Deck, die Beschreibung ist optional, und Enter im Namensfeld erstellt das Spiel
- **Version**: Der Footer zeigt die Version aus `package.json` (sie hing bei 1.2.1 fest)
- **Erkennung durch Agenten**: `/.well-known/ai-catalog.json` in App und Website, als JSON ausgeliefert (vorher kam die HTML-Seite zurück)
- **Website**: neue Screenshots, die Schriften und Farben der App, und „Neuigkeiten“ sowie die Version werden bei jedem Deploy aus diesem Änderungsprotokoll erzeugt

### Behoben
- Der Tastaturfokus-Rahmen auf einer Karte in deiner Hand wurde auf den flachen Button hinter der Karte gezeichnet; jetzt folgt er den abgerundeten Ecken der Karte und hebt sie an wie beim Hovern

### Neugestaltung — Phase 4 (Barrierefreiheit und Schliff)
- **Tastatur**: Die Hand ist ein einziger Tab-Stopp; Pfeiltasten, Pos1 und Ende wechseln zwischen den Karten, Enter/Leertaste stimmt ab. Den Wert einer Karte zu tippen, stimmt für sie ab („5“, „13“, „0.5“, „?“), wenn du nicht in einem Feld schreibst
- **Screenreader**: Ein Live-Bereich kündigt an, wer abgestimmt hat („Ana hat abgestimmt. 3 von 5 haben abgestimmt.“), eine neue Runde und das nächste Ticket; das Ergebnisfeld kündigt das Ergebnis an
- **Kontrast (WCAG AA)**: dunklerer gedämpfter Text, Farben für Konsens/Streuung/Gefahr im hellen Modus; dunkler Text auf hellem Violett im dunklen Modus (Panel-Köpfe, Chips); helleres Violett für Text-Buttons im dunklen Modus
- **Struktur**: ein einziger `main`-Landmark mit der Seitenüberschrift darin; das Benutzernamen-Steuerelement im Header ist ein Button (kein Button im Button); Panel-Köpfe verschachteln keinen Button mehr in einem Button und stellen `aria-expanded` bereit
- Die Timer-Steuerung wird nach dem Aufdecken ausgeblendet, statt ausgegraut angezeigt
- axe-core (WCAG 2 A/AA + Best Practices): 0 Verstöße auf der Startseite und im Spielraum, hell und dunkel, vor und nach dem Aufdecken

### Neugestaltung — Phase 3 (übrige Ansichten)
- **Startseite**: Ein Live-Demotisch spielt neben dem Einführungstext selbstständig Runden; „Beitreten“ nimmt einen eingefügten Spiellink oder -code direkt an (ohne Dialog), mit einem klaren Fehler für alles andere
- **Raum-Header**: Spielname und Beschreibung als Text, ein beschrifteter **Einladen**-Button (Link und QR-Code zusammen) und ein Menü für Link kopieren, PDF-Export und Verlassen
- **Ticketliste** ersetzt das Verlaufs-Akkordeon: Jedes Ticket zeigt seine aufgedeckten Stimmen, die Schätzung und (für den Host) einen Button „erneut abstimmen“
- **Timer-Ring**: Während der Timer des Hosts läuft, leert sich ein Ring um den Stimmenzähler auf dem Tisch und wird in den letzten 10 Sekunden orange
- **Handy**: Deine Karten bleiben am unteren Bildschirmrand und scrollen seitlich; das Spielerfeld ist ausgeblendet (der Tisch zeigt alle), und der Chat startet eingeklappt

### Behoben
- Ein Spiel mit mehreren Tickets neu zu laden, öffnete das erste Ticket und entfernte das Ticket aus der URL; jetzt bleibt es beim Ticket in der URL

### Neugestaltung — Phase 2 (der Tisch und das Aufdecken)
- **Pokertisch**: Jeder Spieler hat einen Platz am Rand eines Filztischs mit seiner Karte; der aktuelle Benutzer sitzt unten. In der Mitte ist ein Fortschrittsring („3/5 abgestimmt“) und nach dem Aufdecken der Durchschnitt
- **Kartenflug**: Die gewählte Karte fliegt aus deiner Hand auf deinen Platz (FLIP mit der Web Animations API); die Karten anderer Spieler fallen auf ihre Plätze
- **Gestaffeltes Aufdecken**: Die Karten drehen sich nacheinander rund um den Tisch um; die niedrigste und höchste Karte einer großen Streuung bekommen einen orangen Ring
- **Ergebnisfeld**: Verteilungsbalken, Durchschnitt, Median, Anzahl der Stimmen und ein nächster Schritt („Konsens“, „Fast Konsens“ oder „Bitte X und Y um eine Erklärung, dann stimmt erneut ab“)
- Nach dem Aufdecken ist die Hand gesperrt; „Vote Again“ löscht deine gewählte Karte
- „Reveal Votes“ nutzt das Markenviolett statt des grau-orangen Stils; das „(Avg: ?)“ neben dem Tickettitel ist weg (der Tisch zeigt es)

### Behoben
- Die Kartenvorderseiten schienen kurz durch die Rückseite, während eine Karte einflog (Deckkraft auf einem 3D-Element hat es abgeflacht)

### Neugestaltung — Phase 1 (Grundlage)
- **Neue visuelle Grundlage**: violett getönte Neutraltöne für beide Themes, ein verfeinertes Markenviolett und neue Rollen für das kommende Tischlayout (Filz, Kartenvorder-/-rückseite, Konsens, Streuung) in `styles/_variables.scss`
- **Typografie**: Bricolage Grotesque für Überschriften und Kartenzahlen, Figtree für Text, JetBrains Mono für Tasten und den Timer (Roboto entfernt)
- **Pokerkarten-Komponente** (`app-poker-card`): helle Vorderseite mit Eckindizes, gemusterte Rückseite, Dreh-Animation (gestaffelt beim Aufdecken), leerer Platz und eine Einflug-Animation, wenn eine Stimme ankommt
- **Deine Karten** heben sich beim Hovern und bleiben angehoben, wenn sie gewählt sind; die **Spielerliste** zeigt kleine Karten (leerer Platz / verdeckt / aufgedeckt) statt „?“-Kästchen
- **Pillen-Buttons** für alle Varianten der Material-Buttons; Bewegungs-Tokens (Dauern, Easing) und eine globale Regel für reduzierte Bewegung
- **Raum-Skelett**, während ein Spiel lädt, statt eines leeren Bildschirms

### Behoben
- Ein Link zu einem Spiel, das es nicht mehr gibt, zeigte einen leeren Raum und leitete auf `/game/undefined` weiter; jetzt steht da, dass das Spiel nicht mehr existiert

### Sicherheit (P1)
- **Anfragelimits, die wirklich greifen**: Token-Bucket pro Client-IP am Fusion-Gateway (die YARP-Richtlinie war nie angebunden) plus Limits pro Aktion für Registrierung, Spielerstellung, Berichte, Chat, Tickets, Stimmen und Beitritte
- **Container-Ports an 127.0.0.1 gebunden**: Jeder Dienst war auch direkt über einfaches HTTP erreichbar, an nginx und TLS vorbei
- **GraphQL-Grenzen**: maximale Tiefe 10, Zeitlimit für die Ausführung, 256 KB Anfragekörper; Introspection, Nitro-IDE und Ausnahmedetails außerhalb von Development abgeschaltet
- **Produktionsumgebung**: Die Dienste laufen mit `ASPNETCORE_ENVIRONMENT=Production`; `/_health` ist vor öffentlichem Zugriff verborgen
- **Validierung läuft**: FluentValidation-Validatoren waren registriert, wurden aber nie für GraphQL-Anfragen ausgeführt; ein MediatR-`ValidationBehavior` setzt sie jetzt durch. Deck-Einstellungen und Stimmen werden validiert
- **AutoMapper entfernt** (bekannte Schwachstelle mit hohem Schweregrad in 14.0.0), ersetzt durch expliziten Mapping-Code
- Eine einzige ausfallsichere Redis-Verbindung (`abortConnect=false`) statt zwei blockierender

### Behoben (P1)
- `deleteTicket` gab bei jedem Aufruf einen Mapping-Fehler zurück; jetzt liefert es `Boolean`
- Die Abfragen `game`, `ticket` und `settings` liefern `GameNotFound` / `TicketNotFound` / `GameSettingsNotFound` statt eines Null-Mapping-Fehlers

### Sicherheit
- **Host-Rolle auf dem Server**: Der Ersteller des Spiels ist der Host (`Game.hostId`); nur der Host kann Tickets erstellen, ändern und löschen, Einstellungen ändern, Stimmen aufdecken und eine neue Abstimmung starten
- **Mitgliedschaftsprüfung**: Nur Spieler, die einem Spiel beigetreten sind, können abstimmen, chatten oder den PDF-Bericht exportieren; anonyme Anfragen werden abgelehnt
- **Stimmen bleiben auf dem Server verdeckt**, bis der Host sie aufdeckt (Abfragen, Subscriptions, Durchschnitte und PDF-Bericht); eine neue Abstimmung verdeckt sie wieder
- **JWT-Secret aus dem Repository entfernt**: Es wird nur aus `Authentication__Secret` gelesen, mindestens 32 Zeichen, Issuer und Audience werden geprüft
- **CORS am Fusion-Gateway** auf konfigurierte Origins beschränkt (vorher: jeder Origin mit Anmeldedaten); Query-Pläne abgeschaltet
- **CI-Secrets zur Laufzeit**: Datenbankpasswort und JWT-Secret werden als Umgebungsvariablen an die Container übergeben, statt in die Images eingebaut zu werden

### Hinzugefügt
- Mutation `deleteGame` (nur Host): löscht ein Spiel samt Tickets, Stimmen und Spielern

### Behoben
- **Eine neue Abstimmung beginnt eine saubere Runde**: `reVoteTicket` löscht die bisherigen Stimmen des Tickets auf dem Server, sodass alte Stimmen nach „Vote Again“ nicht mehr zählen
- **Der Aufdeck-Zustand in der Oberfläche hängt nicht von der Reihenfolge ab**: Ein verspätetes Abfrageergebnis kann bereits aufgedeckte Stimmen nicht mehr verdecken; das tut nur eine neue Abstimmung
- **Der Gateway-Deploy nutzt das frisch zusammengesetzte Schema**: Die CI setzt jetzt die `gateway.fgp` zusammen, die das Docker-Image kopiert (mit fest gewählter Fusion-CLI-Version), statt einer ungenutzten Datei
- Einem Spiel per Link beizutreten, bevor die Identität des Benutzers feststand, überspringt den Beitritt nicht mehr
- `updateSettings` kann Einstellungen nicht mehr in ein anderes Spiel verschieben
- Chatnachrichten auf 1000 Zeichen begrenzt

## [1.2.1] — 2026-07-16

### Hinzugefügt
- **Neue Abstimmung wird bei allen Spielern synchronisiert**: Die neue GraphQL-Mutation `reVoteTicket` sendet die Reaktivierung eines Tickets über die Subscription `onTicketReVoted` an alle verbundenen Clients; alle Spieler sehen das neu abzustimmende Ticket, die Stimmen werden zurückgesetzt, die URL aktualisiert

### Geändert
- **Vote Again mit Re-vote vereinheitlicht**: Beide Buttons nutzen jetzt dieselbe Logik (URL-Aktualisierung über `replaceState`, Zurücksetzen der Stimmen, neues Binden der Subscriptions)
- Die Timer-Steuerung sieht nur der Host, mit einstellbarer Dauer (1–5 Minuten)
- Klügere Wartemeldung: unterscheidet „keine Tickets“ von „Host hat kein Ticket gewählt“
- Pfeile ermöglichen allen Spielern wieder das Blättern durch Tickets; Re-vote darf nur der Host

### Behoben
- **Stimmen aufdecken** wird jetzt bei allen Spielern synchronisiert: automatisch gewählte Tickets richten Stimmen-Subscriptions ein
- **Spiel beitreten** liest die Spiel-ID aus vollständigen URLs (z. B. `/game/UUID` oder `https://...`) und unterstützt UUIDs mit Bindestrichen
- **Die URL wird jetzt aktualisiert** beim Beitritt zu einem Spiel (`/game/:id`) oder beim Erstellen eines Tickets (`/game/:id/ticket/:ticketId`)
- **Flackern der Seite beseitigt**: `router.navigate` wurde für die Navigation im Spiel durch `location.replaceState` ersetzt
- **Leerer Spieler** tritt nicht mehr bei: `joinGame` ist mit einer Prüfung von `currentUserId` abgesichert
- **Automatische Ticketauswahl** beim Beitritt zu einem Spiel mit vorhandenen Tickets (kein „Warte auf den Host...“ mehr, wenn es Tickets gibt)
- **Ticketimport behält die Eingabereihenfolge**: Tickets werden jetzt nach ihrer ursprünglichen Reihenfolge im Import sortiert
- **Auswahl der Timer-Dauer** ist deaktiviert statt ausgeblendet, während der Timer läuft
- **SSR-Abstürze** behoben: Zugriff auf `document` beim Chat-Scrollen abgesichert, WebSocket-Client wird nur im Browser erstellt
- **`--restart unless-stopped`** für alle 8 Docker-Container in den CI-Pipelines ergänzt
- **Stimmen-Subscriptions** werden jetzt auf allen Wegen richtig eingerichtet (Host erstellt, Spieler tritt bei, neue Abstimmung)
- **Pfeile zur Ticketnavigation** sind für alle Spieler zum Blättern sichtbar; Re-vote im Verlauf ist auf den Host beschränkt

## [1.2.0] — 2026-07-15

### Architektur — Umstieg auf Standalone-Komponenten
- **Alle 26 Komponenten auf Standalone umgestellt**: 9 NgModule-Dateien entfernt (app, home, game, ticket, user, errors, shared, material, server)
- **Material-Importe pro Komponente**: Jede Komponente importiert nur die Material-Module, die sie nutzt (kein Sammel-`MaterialModule` mit 17 Modulen mehr)
- **`bootstrapApplication`** ersetzt `platformBrowserDynamic`: moderner Start von Angular
- **`provideAnimations()`** ersetzt `BrowserAnimationsModule` in der App-Konfiguration
- **`AppServerModule` gelöscht**: SSR nutzt jetzt den Standard-Bootstrap-Export (`main.server.ts`)

### Leistung — SSR und Optimierungen
- **SSR in der Produktion aktiviert**: Ein Node.js-Express-Server ersetzt nginx für statische Dateien
- **2 statische Routen vorab gerendert** (`/` und `/game`): nahezu sofortiger FCP durch vorab gerendertes HTML
- **Kritisches CSS eingebettet** (`inlineCritical: true`): Beasties extrahiert das CSS für den sichtbaren Bereich, kein render-blockierendes Stylesheet
- **Font Awesome entfernt**: ersetzt durch Material Icons und eingebettetes SVG für das GitHub-Symbol
- **CSS-Bundle um 63 % kleiner** (29 kB → 11 kB gzip)
- **Source Maps in der Produktion deaktiviert** (spart ~2–3 MB Download)
- **Build-Budgets verschärft**: Warnung bei 1,5 MB, Fehler bei 2,5 MB (vorher 5/10 MB)
- **Google Tag Manager verzögert** auf `requestIdleCallback`: nicht mehr im kritischen Pfad
- **Preconnect-Hinweise optimiert**: ungenutzte Origins entfernt, `crossorigin`-Attribute korrigiert
- **Umgebungsdateien eingeführt** (`environment.ts` / `environment.prod.ts`) mit `fileReplacements`
- **Abruf von `config.json` zur Laufzeit entfernt**: Konfiguration aus Umgebungsdateien zur Build-Zeit beseitigt einen blockierenden Netzwerkaufruf beim Start

### Leistung — Rendern der Startseite
- **Oberfläche der Startseite sofort sichtbar**: GameComponent wird im SSR-HTML gerendert, ohne auf die Registrierung des Benutzers zu warten
- **`setupUser()` verzögert** über `afterNextRender`: läuft nach der Hydration im Hintergrund
- **ThemeService für SSR gehärtet**: Zugriff auf `localStorage` mit `isPlatformBrowser` abgesichert
- **Alle Aufrufe von `localStorage` abgesichert** für SSR-Kompatibilität (GameComponent, HomeComponent, ThemeService)

### Korrekturen
- **Doppelte Meta-Tags** aus `index.html` entfernt (charset, viewport, theme-color)
- **Laden der Schriften**: Google Fonts und Material Icons laden jetzt asynchron (`preload` + `onload`)
- **Microsoft Clarity** ans Ende von `<head>` verschoben, damit es das Parsen nicht blockiert
- **Erlaubte Hosts** im Konstruktor von `CommonEngine` konfiguriert (SSR fiel auf CSR zurück)
- **SSR-Hydration-Abweichung** behoben: `afterNextRender` verhindert Unterschiede zwischen Client- und Server-DOM
- **Dockerfile aktualisiert**: Die Produktionsstufe nutzt `node:22-alpine` mit dem Express-SSR-Server
- **CI-Pipeline**: Das Einsetzen der Gateway-URL per `sed` wurde durch ein Node.js-Skript ersetzt (sicher mit URL-Zeichen) und dann durch Einsetzen über `env:`

### Inkompatible Änderungen
- **Port des Docker-Containers geändert**: Die App lauscht jetzt auf Port 4000 (vorher 80). Das Port-Mapping in Docker Compose ist aktualisiert (`10000:4000`).
- **`public/assets/config.json` gelöscht**: Gateway-URLs werden jetzt über `environment.prod.ts` konfiguriert
- **Alle NgModule-Dateien gelöscht**: Externe Importe dieser Module müssen angepasst werden

### Geändert
- **Abstimmungsverlauf neu gestaltet**: Der Tickettitel nimmt den Großteil des Felds ein, der AVG-Wert ist klein und rechtsbündig, Badge für den aktiven Chip
- **GitHub-Symbol** nutzt jetzt ein registriertes SVG über `MatIconRegistry` statt Font Awesome

## [1.1.0] — 2026-07-15

### Hinzugefügt
- **Tickets importieren**: Dialog zum Einfügen in großer Menge (eines pro Zeile) oder Hochladen einer Datei (CSV/JSON)
- **Footer-Komponente** mit Logo, Links, Theme-Umschalter, Über-Dialog und Versionsnummer
- **Pfeile zur Ticketnavigation** (◀ ▶), um ohne Neuladen der Seite zwischen Tickets zu wechseln
- **Ticketbeschreibung**: aufklappbares Feld unter dem Ticketnamen (mit mehreren Absätzen)
- **Neue Abstimmung über frühere Tickets** aus dem Abstimmungsverlauf mit dem Button `Re-vote this ticket`
- **Badge für das aktive Ticket** im Abstimmungsverlauf zeigt das aktuelle Ticket
- **Durchschnittlicher Abstimmungswert** neben dem Tickettitel (nur wenn es Stimmen gibt)
- **Links im Chat**: URLs werden automatisch zu anklickbaren Links (`linkify`)
- **Flüssige Übergänge**: Fade-/Slide-Animationen mit `@angular/animations`
- **Changelog-Seite auf der Website**: automatisch aus `CHANGELOG.md` mit `marked` erzeugt (zur Build-Zeit)
- **Bereich „Neuigkeiten“ auf der Website**: Vorschau des Änderungsprotokolls auf der Startseite mit Versions-Badges
- **Plattformübergreifendes Build-Skript** (`build.js`) für die Website
- **`llms.txt`** für KI-Agenten, die die Website lesen
- **`MatMenuModule`, `MatTabsModule`, `MatDividerModule`** zum Material-Modul hinzugefügt

### Geändert
- **Header neu gestaltet**: Hamburger-Menü links, kleinerer Markenname, Benutzername rechts
- **Begrüßung/Benutzername** aus einer eigenen Zeile in die Header-Leiste verschoben (spart vertikalen Platz)
- **Theme-Umschalter** ins Header-Menü verschoben (kein eigenes Symbol mehr)
- **Startseite** nutzt jetzt den Hero-CTA-Stil wie „Create Ticket“ (große Buttons)
- **Alle Spielaktionen** (New Ticket, Reveal Votes, Vote Again) unter den Abstimmungskarten zusammengefasst
- **Spieler- und Chatfeld** lassen sich jetzt mit einem flüssigen Übergang einklappen
- **Timer** immer sichtbar (nach dem Aufdecken der Stimmen deaktiviert/abgedunkelt)
- **Chatnachrichten**: eigene Nachrichten rechtsbündig mit violettem Hintergrund, andere linksbündig
- **Spielerliste**: aktueller Benutzer fett mit violett hervorgehobenem Hintergrund
- **Abstimmungsverlauf** erst nach dem ersten erstellten Ticket sichtbar
- **Feld zum Beitreten** nimmt die vollständige URL an (liest die Spiel-ID automatisch aus)
- **Benutzernamen bearbeiten**: Ein Klick auf den Benutzernamen oder das Bearbeiten-Symbol öffnet den Dialog zum Ändern
- **Ticketnavigation** nutzt `Location.replaceState` statt Routen-Navigation (kein Flackern)
- **Layout der Startseite** auf Flex umgebaut (kein vertikales Scrollen auf kurzen Seiten)
- **Website neu gestaltet**: weiches Scrollen, Einblend-Animationen, Anheben beim Hovern, einheitliche Navigation und Footer
- **Textkontrast im Footer** verbessert (`text-muted` → `text-secondary`) für die Barrierefreiheit
- **Footer-Logo** auf ein PNG in 64x64 für Retina-Displays umgestellt
- **Navigation der Website**: Header mit Backdrop-Blur, Verlaufsrand oben am Bereich „Neuigkeiten“

### Behoben
- Eingeklappter Chat zeigte einen weißen Hintergrund (HostBinding- und CSS-Korrektur)
- Chatnachrichten scrollten nicht (max-height-Begrenzung und Korrekturen der Flex-Kette)
- Chattext im dunklen Modus unlesbar (dunkle Werte für primary-50/100/200 ergänzt)
- Mobile Seitenleiste überdeckte den Abstimmungsverlauf (Korrekturen beim responsiven Überlauf)
- Stimmenzahl zeigte beim Ticketwechsel falsche Werte (Datenleck behoben)
- 404 bei der Navigation zur neuen Abstimmung (fehlendes Pfadsegment `/ticket/`)
- Leeres div für Spieleraktionen, wenn keine Buttons angezeigt werden
- Doppelter Rand im Footer verursachte vertikales Scrollen
- Geringer Kontrast des ausgewählten Zustands von `mat-option` (globale CSS-Anpassung)
- Fest codierte Farben in der Komponente zum Erstellen eines Spiels durch Design-Tokens ersetzt
- **Lighthouse-Optimierungen**: charset zuerst in `<head>`, nicht blockierendes CSS, Bildabmessungen, Preconnects
- **Seitenverhältnis des Hero-Bilds** auf die natürlichen Maße korrigiert (1064×832)
- **Social-Media-Links** fehlten `aria-label`-Attribute (Barrierefreiheit)
- **404 auf der Changelog-Seite**: wird jetzt als `/changelog/index.html` für die statische Auslieferung über nginx gebaut
- **CI-Build des Changelogs**: kopiert `CHANGELOG.md` vor dem Docker-Build in das Verzeichnis der Website

## [1.0.0] — 2026-07-14

> Erstes stabiles Release. Vorher gab es die Anwendung als **Beta [0.0.1]**, die
> die meisten der gleichen Funktionen hatte, aber instabil war, eine unfertige Oberfläche hatte und
> nicht für die Produktion gehärtet war.

### Hinzugefügt
- **Microservice-Architektur** mit GraphQL-Föderation
  - API Gateway (YARP Reverse Proxy)
  - GraphQL Fusion Gateway (HotChocolate)
  - Game Engine (Spielräume, Tickets, Abstimmung, PDF-Berichte)
  - User Management (anonyme Benutzernamen, JWT-Authentifizierung, auf Redis)
- **Angular-19-Web-App** mit:
  - Abstimmung in Echtzeit über GraphQL-WebSocket-Subscriptions
  - Mechanismus für verdeckte Stimmen (Stimmen bleiben verborgen, bis „Reveal“ geklickt wird)
  - Serverseitigem Rendern (SSR) mit Vorab-Rendern für `/` und `/game`
  - PWA-Unterstützung mit Service Worker und installierbarem Manifest
  - Apollo-Angular-GraphQL-Client mit typisiertem Codegen
  - Angular-Material-Oberfläche mit dem Theme azure-blue
- **Marketing-Website** mit Tailwind CSS + Flowbite
- **SEO-Optimierungen:**
  - Vollständige Meta-Tags (OG, Twitter, canonical, hreflang)
  - Strukturierte JSON-LD-Daten (WebSite, SoftwareApplication, FAQPage, WebApplication, BreadcrumbList)
  - robots.txt und sitemap.xml für beide Domains
  - Dynamische Seitentitel und Meta-Beschreibungen pro Route
  - Semantische HTML-Landmarks und ein Link zum Überspringen zum Inhalt
  - Dynamischer Sitemap-Endpunkt in der Game Engine
- **CI/CD-Pipeline** (GitHub Actions):
  - Mehrstufiger Deploy-Workflow mit Reihenfolge der Abhängigkeiten
  - Docker-Images, die in die GitHub Container Registry (ghcr.io) gepusht werden
  - SSH-Deploy auf die Produktionsserver
  - Eigene Workflows für die Infrastruktur (PostgreSQL, Redis, Monitoring)
- **Monitoring-Stack** (OpenTelemetry, Prometheus, Loki, Grafana)
- **Anfragelimit** am API Gateway (100 Anfragen/Min., festes Fenster)
- **Sicherheits-Header** in allen Nginx-Konfigurationen (CSP, HSTS, X-Frame-Options usw.)
- **Nginx Reverse Proxy** mit SSL-Terminierung (Let's Encrypt)
- Aufgeteilte Infrastruktur: öffentlicher Anwendungsserver + privater Datenbankserver
- Zentrale .NET-Paketverwaltung (`Directory.Packages.props`)
- Clean Architecture in allen Backend-Diensten
- QuestPDF für die Erstellung von PDF-Spielberichten
- EF Core mit PostgreSQL (Code-First-Migrationen)
- Redis-Caching (HybridCache + StackExchange.Redis)
- Gemeinsames NuGet-Paket (`OpenPlanningPoker.Shared`), veröffentlicht auf NuGet.org
- Health Checks mit UI-Response-Writer
- Download des PDF-Spielberichts
- Eigene 404-Fehlerseiten
- Integration von Microsoft Clarity Analytics (ID: `xmim6e317s`)
- Brotkrümelnavigation mit strukturierten Daten `BreadcrumbList`
- Ausführliche Dokumentation (`docs/`, `CONTRIBUTING.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`)

### Geändert
- Node.js-Docker-Images auf 22 LTS aktualisiert (von 23 ohne LTS und 18 ohne Support)
- `apollo-client` v2 durch `@apollo/client` v3 ersetzt
- BreadcrumbComponent aus GameModule exportiert, zur Nutzung in HomeComponent
- Brotkrümelnavigation im Home-Layout über den Spielernamen verschoben
- Tailwind-Primärpalette an das Markenviolett angepasst (#7e3af2)

### Behoben
- **KRITISCH: `Database.Migrate()` war auskommentiert**: Die Datenbank wurde bei einem frischen Deploy nie angelegt
- Doppeltes COPY im Dockerfile der Website (Sicherheit: der Quellcode wurde ins Produktions-Image kopiert)
- Reihenfolge der CORS-Middleware (läuft jetzt vor dem GraphQL-Endpunkt)
- Fehleranfälliges Parsen des Bearer-Tokens in `HeaderPropagationHandler`
- Tippfehler `ApplicationErrorContants` → `ApplicationErrorConstants`
- Strukturierte FAQ-Daten passten nicht zum sichtbaren HTML-Inhalt
- `site.webmanifest` hatte leere Felder `name` und `short_name`
- Tippfehler in der Twitter-Karte: `@openplanninpoker` → `@openplanningpoker`
- Port des User Management im nginx-Proxy (9091 → 9090)
- Copyright-Jahr im Footer auf 2026 aktualisiert
- Doppelte Anzeige von Spielern am Tisch (Race Condition in `getGamePlayers`)
- Breite der verdeckten Karte stimmte nicht (`box-sizing: border-box` ergänzt)
- Die Eingabetaste sendet jetzt das Formular zum Erstellen eines Spiels
- Der Abstimmungsverlauf beachtet jetzt den Zustand der verdeckten Stimmen
- Pfade in `generate-schema.ps1` in beiden Projekten korrigiert
- GraphQL-Projekt der Game Engine: `Domain.Games` zu GlobalUsings hinzugefügt

## [0.0.1] — 2026-06 (Beta)

> Erstes Beta-Release. Die Anwendung funktionierte von Anfang bis Ende, hatte aber
> raue Kanten in der Oberfläche, fehlenden Schliff und Stabilitätsprobleme, die in v1.0.0 behoben wurden.

### Hinzugefügt
- Einfaches Erstellen von Spielräumen und Beitreten
- Abstimmung in Echtzeit mit GraphQL-Subscriptions
- Erstellen und Verwalten von Tickets
- Mechanismus zum Aufdecken der Stimmen
- Erstellung von PDF-Spielberichten
- Angular-Material-Oberfläche (vor der Neugestaltung)
- Erste Microservice-Einrichtung (Game Engine, User Management, API Gateway)
- Docker Compose für die lokale Entwicklung
- Einfache nginx-Konfiguration

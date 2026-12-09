# Stand 7.12.2026

Quellen der GM-Werkzeuge und Skripte. Im Workspace liegen sie unter /home/claude/kdm-gm und /home/claude/dh
(Pfade in den Skripten zeigen dorthin; bei Bedarf src/ dorthin zurückkopieren).
Bauen: `python3 kdm-gm/build.py`, `python3 dh/build.py`, dann `python3 deploy.py` und `python3 export_data.py`.
Bögen: `python3 kdm-gm/make_sheets.py de|en`, `python3 dh/sheets.py`.

Neue Inhalte liegen zweisprachig vor (jeder Text "Deutsch ¦ English"):
- KDM: kdm-gm/vg/*.json (slender, watcher, manhunter, flower, pariah), Loader vgload.py
- Daggerheart: dh/sc/*.json (ashgrove, saltmarrow), Loader dhload.py

## Erledigt
- 5 KDM-Vignetten: Slenderman, Watcher, Manhunter, Flower Knight, Pariah (DE/EN, Bögen)
- 2 Daggerheart-Szenarien: Die Gräber von Ashgrove, Salz und Laterne (DE/EN, Bögen)
- Daggerheart-Tool mit Szenario-Auswahl (?s=<id>), Mitgliederbereich kennt alle Szenarien
- Startseite im Grimdark-Stil, Bibliothek mit allen 11 Einträgen
- Supabase-Egress der Team-Website behoben (bcp-live), Live-Tracker entfernt
- Schriften und Supabase-Bibliothek selbst gehostet (keine Anfragen an Google/CDNs), Impressum + Datenschutz (DE/EN), Links in allen Footern
- Startseite mit Welten-Umschalter: KDM grimdark, Daggerheart arkane Fantasy (#kdm / #daggerheart)
- Admin-Bereich (app/#admin): Konten (Liste, Admin-Rechte, löschen) über RPCs admin_list_users/admin_set_admin/admin_delete_user;
  Vignetten in Tabelle public.vignettes (meta + content, content=null heißt Original aus src/): Reihenfolge, aus-/einblenden,
  duplizieren, löschen/wiederherstellen, Karte bearbeiten, Inhalt im Text- oder JSON-Modus mit Prüfung
- Alle Vignetten im zweisprachigen Format (auch Lion, Phoenix, Witch, Hollowmere; verlustfrei umgewandelt)
- assets/vg.js: Bibliothek aus der Datenbank, Werkzeuge übernehmen Änderungen (Cache + Hintergrund-Aktualisierung)
- GM-Werkzeuge im Stil ihrer Welt (KDM grimdark, Daggerheart arkane Nacht), Mitgliederbereich wechselt den Stil je nach Kampagne
- Vorschaubild für geteilte Links (assets/og.png), Favicon, App-Icons, Manifest; Kontraste geprüft (alle ≥ 4,5:1)
- RPG-Supabase in eigener Organisation, Admin gesetzt, Test-Konten gelöscht

## Offen
1. Erledigt: Karten mit Nebel (Kachelraster, Storage-RLS pro Kachel), Handouts, Rätsel mit Antworten (Stufe 3)

## Dezember 2026 (2)
- Fang im Schnee: Kind kann liegen gelassen werden (4. Antwort), Bündel im Werkzeug ablegbar (Klick auf aktiven Träger), Warnhinweise; Siegtext neutral.
- Entscheidungen mit Voraussetzung (`req: [Figur, Gegenstand]` an Frage oder Antwort): Manhunter (Münze), Pariah (Zahn), Watcher (Chronik), Flower Knight (Blüte).
- Fehlende Kartentexte ergänzt: Flower Addiction, Timeless Eye, Mighty Strike. Prüfskript: /home/claude/checks/sim.py (alle Entscheidungswege).
- Kartensammlung (Tabelle cards, Admin → Karten), Vorbereitungsliste (#c=<id>/prep, #prep=<id>), Spielhistorie (play_history), Spieleransicht für die Spielleitung.
- WIP-Schalter (vignettes.wip): Karte mit WIP-Maske, nicht klickbar, nicht für Kampagnen wählbar, in den Werkzeugen gesperrt (?wip=1 zum Testen).
- Szenario-Editor für alle (#mine, #edit=u-…): geführte Schritte, Autosave, Vorlagen, Prüfung, Vorschau im Werkzeug (?draft=<id>), Einreichen; Admin veröffentlicht oder gibt mit Notiz zurück. Spalten owner/status/review_note, Autoren-RLS, Trigger vignettes_guard. Quelltext: /home/claude/editor_snippet.js (in app/index.html zwischen EDITOR START/END).
- Daggerheart-Werkzeug: Finale wird gesucht (kind=final) statt fest Akt IV; beliebig viele Akte.

## Dezember 2026 (3)
- Bedingte Entscheidungen: `when: ["frage-id:antwort|antwort", "frage-id:!antwort"]` an Frage oder Antwort; Fragen/Antworten brauchen dafür `id`. Werkzeuge nehmen Folgen ungültig gewordener Entscheidungen automatisch zurück (cleanupAll), Bündelträger wird aus den aktuellen Entscheidungen berechnet.
- „Wahl der Gruppe“: Folgen mit `"?"` als Ziel (auch `["holder","?"]`); nach der Antwort wählt die Gruppe die Figur.
- „Etwas anderes …“ bei jeder Entscheidung (eigene Lösung, ohne feste Folgen).
- Fang im Schnee neu: verkettete Entscheidungen (Kind zurücklassen → weinen, Fluss → Eis, Sachen genommen → Streit, Kundschafter → Bericht, Zusatzantworten nach Köder/Begräbnis/Fieber).
- Spoilerfrei: Bibliothek ohne Monster/Showdown, Figurentexte neutral, PDF-Namen nach Titeln (kdm-fang-im-schnee-de.pdf …).
- Mitglieder dürfen Kampagnen für offene Szenarien starten (create_campaign, max. 20), Admins alles.
- Daggerheart: eigene Charaktere mitbringen (Mitgliederbereich-Formular, sheet.data.own; im Schirm „Mitgebrachten Charakter eintragen“), Szenarien ohne vorgegebene Figuren.
- Mitglieder sehen „Was bisher geschah“ (campaigns.progress) und wer das Bündel trägt.

## Dezember 2026 (4)
- Geheimnisse: `chars[].secret` (eigener Bogen, Mitgliederbereich nur für Besitzer und Spielleitung, PDF), Schalter „Geheimnis gelüftet“ (sv.rev).
- Epiloge: `epi: [{out: win|lose|big|any, when: [...], t}]` im Finalakt; Bedingungen zusätzlich `rev:Name`, `dead:Name`, `alive:Name` (mit `!`).
- Fang im Schnee: Geheimnisse für alle vier Figuren (Ilse sah die Spuren, Brann schickte die Mutter weg, Hedda kennt den Vater, Oskar erschlug das Junge), Löwin als Mutter, Epiloge je nach Geheimnissen/Toten/Entscheidungen.
- Oberfläche beider Werkzeuge: Szenario-Auswahlfeld (KDM), mitlaufende Aktleiste mit Zurück/Weiter, Sprungknöpfe am Handy, Impressum/Datenschutz in der Fußzeile.

## Dezember 2026 (5)
- KDM-Werkzeug: Karten mit Nebel pro Akt (`map`: nodes mit x/y, link, start, big, t, gm, fx). Die Spielleitung deckt Orte auf und markiert Besuche; ein Besuch wendet die `fx` an (z. B. Glut −1). Entscheidungen mit `loc` erscheinen erst, wenn der Ort besucht ist. Aufgedeckte Orte und Besuche gehen in `campaigns.progress.maps` und erscheinen bei den Mitgliedern unter „Was bisher geschah“ samt „Erkundet“-Liste.
- Nichtspielerfiguren (`npcs` auf Szenario-Ebene, `act.npcs` pro Akt) mit Geheimnis; Karte auch in der Charakteransicht.
- Tracker-Feld `empty` (Hinweis, wenn der Tracker leer ist) und Akt-Feld `alarm {trk, at, t}` (Banner bei Schwelle).
- Fang im Schnee überarbeitet: Marit (Schwester der Mutter, NSC, kennt die Vaterschaft); die Löwin hat die Mutter in der Nacht geholt; Heddas Geheimnis ist jetzt die verschlafene Wache. Akt II mit dunkler Wegkarte, Akt III „Die leere Siedlung“ mit 12 Orten, Ereignistabelle und Alarm bei Glut ≤ 1. Glut = Zeit (max 8).
- Prüfskript zieht Stichproben jetzt ohne Speicherexplosion.

## Dezember 2026 (6)
- Geheimnisse neu gedacht: Charakter-Felder `sw` (wann man es sagen darf), `sx` (Wirkung, Text) und `sfx` (Effekte). „Geheimnis gelüftet“ wendet `sfx` an (und nimmt sie beim Zurücknehmen zurück). Regel: vorher kein Wort, keine Andeutung, sonst verfällt die Wirkung.
- Fang im Schnee: Ilse hat den Streit zwischen Mutter und Marit belauscht (Öl unter der Wiege), Brann kennt seine Fallgrube, Hedda das Lied der Mutter, Oskar wirft der Löwin die Pfote hin. Showdown durchgehend „die Löwin“.
- Charakterbögen: Geheimnisse stehen auf einer eigenen Seite zum Ausschneiden und gefaltet Austeilen.
- Geheimnisse jetzt zweischneidig: großer Vorteil für die Gruppe, hoher Preis für die Figur (Ilse verliert Leader, Brann blutet und wird Secretive, Hedda Traumatized, Oskar wird Ziel der Witterung). Wer zu früh andeutet, verliert nur den Gruppenvorteil. Neue Effekte `-fa`/`-dis`/`-ab`; Zurücknehmen läuft in umgekehrter Reihenfolge.

## Dezember 2026 (7)
- Illustrierte Karten (src/make_maps.py → assets/maps/*.svg): Tinte auf Schwarz, Laternenlicht; Wegkarte und Siedlung für Fang im Schnee. `map.img` legt das Bild unter die Orte; Nebel als Maske, aufgedeckte Orte werden freigeschnitten (Spielleitung sieht durch den Nebel, Mitglieder nicht).
- Insanity gilt nicht mehr als Strafe: In Fang im Schnee kosten Schrecken jetzt Survival, Geheimnisse kosten Survival, Accuracy/Evasion, Fighting Arts und Disorders.

## Dezember 2026 (8)
- Bilder: `act.pic` (Kopfbild pro Akt) und `node.pic` (Bild pro Kartenort), Dateien unter assets/maps/<vignette>/. Werkzeug zeigt sie im Akt bzw. in der Ortskarte, Mitglieder unter „Was bisher geschah“.
- Fang im Schnee: Einstieg logisch (Brauch der Steingesichter, Mutter aus dem Lichtkreis geholt, Schleifspur), Ilse als Anführerin eingeführt; Holzstück mit „B R“. Jeder Dorf-Ort hat einen Fund (`f_<ort>`) mit echter Ausrüstung oder Bonus. Glut-/Finsternis-Regeln ausgeschrieben (Akt I, Tracker, Showdown).
- Persönliche Ziele aus allen KDM-Vignetten entfernt (Feld bleibt optional; Werkzeug, Bögen und Mitgliederbereich blenden es aus, wenn leer).
- Fang im Schnee: Jeder Survivor hat eine eigene Laterne, die Glut ist das gemeinsame Öl (Ilses Laternen-Regel und der Schalter im Werkzeug entfallen; Ilse hat jetzt freies Encourage). Marit: mit/gestützt → große Showdown-Hilfe; bleibt sie, ruft in Akt II jemand mit ihrer Stimme (`ruf`): zurückgehen = sie ist tot, nur Nachteil; weitergehen = Flüstern im Showdown, W10 gut oder schlecht.
- Bilder auf dem Spielerbildschirm: Knopf „Den Spielern zeigen“ an Akt- und Ortsbildern im Werkzeug; ein besuchter Ort mit Bild wird automatisch gezeigt. Sync über `progress.show {p, at}`; Mitglieder sehen es groß als Einblendung (einmal pro neuem Bild, Esc/Schließen) und oben unter „Was bisher geschah“ als „Gerade gezeigt“.
- Einladen per QR-Code: Knopf „QR-Code“ neben dem Einladungscode; zeigt den Beitrittslink (#join=CODE) als QR-Code (assets/qrcode.js, qrcode-generator 1.4.4, MIT, Kazuhiko Arase), lokal erzeugt, nichts geht an fremde Dienste.
- „Was bisher geschah“ zeigt nur Bilder, die die Spielleitung wirklich gezeigt hat (`progress.seen`), nicht mehr alle Bilder erreichter Akte und besuchter Orte.
- Spielerbildschirm: Gezeigte Bilder und Karten als Wischgalerie in der Reihenfolge des Zeigens (`progress.seen`, Einträge `map:<akt>` für Karten), statt Bilder untereinander. Karte per Knopf „Den Spielern zeigen“ einblendbar, sonst nicht sichtbar.
- Effekt `["go", knoten]`: Eine Entscheidung besucht einen Kartenort (und zeigt sein Bild). Fang im Schnee Akt II: Wegwahl führt auf der Karte zum gewählten Ort; kein Aktbild mehr in Akt II; eigene Ereignisse pro Weg (Gras: Flüstern + Kalb, Steine: umgestürztes Gesicht, Fluss: Eis); Texte wegneutral.
- Beenden: Im letzten Akt beider Werkzeuge ersetzt „Vignette/Szenario beenden“ den Weiter-Knopf (erst nach gewähltem Ende). Abschlusskarte mit Ergebnis, Gefallenen, Link zur Kampagne und „Doch weiterspielen“. Sync `progress.ended`; Mitglieder sehen „Die Vignette ist beendet: …“, das erreichte Ende ist im Ende-Eintrag vorausgewählt.
- KDM-Werkzeug übersichtlicher: entschiedene Fragen klappen zu einer Zeile zusammen (✓ Wahl, Effekte, „Ändern“); Gruppenwahl offen hält sie offen. „Für die Spielleitung“ einklappbar (Zustand pro Akt gemerkt), „Spielleiter-Optionen“ standardmäßig zu und unter den Entscheidungen. Überschrift „Entscheidungen“. Seitenleiste (Tracker, Survivors) bleibt am Desktop beim Scrollen sichtbar. Aktbilder niedriger.

## Dezember 2026 (9)
- Asche der Zeit (Phoenix) neu: Mechanik „Erinnerungen“. Jeder Veteran hat 3 benannte Erinnerungen (`chars[].mem`), Effekt `[wer,"mem",±n]` (auf Anzahl begrenzt). Zurückspulen kostet 1 Erinnerung statt Zeitspirale (ohne Erinnerung kein Zurück), Jugend annehmen löscht alle Erinnerungen (mit „Das Versprechen“ bleibt eine). Zeitspirale entfällt. Großer Sieg: alle leben, jeder ≥1 Erinnerung, keine Jugend. Geheimnisse mit Moment, Gruppenvorteil und Preis (meist Erinnerungen), NSC Sela (Chronistin), Entscheidungen mit ids und Bedingungen, Epiloge, kein Insanity mehr als Strafe. Bögen und Mitgliederbereich zeigen die Erinnerungen.
- Asche der Zeit, zweite Runde (alle Punkte aus Fang im Schnee): klarer Einstieg (warum jetzt, warum alle auf Aldo schauen); Tracker „Bis der Vogel zurückkehrt“ (8, Alarm bei 0, übrige Zeit → Survival im Showdown); Akt II mit dunkler Wegkarte und Wegwahl (Ascheseen / Glasfelder / Knochenpfad, je eigenes Ereignis); Akt III „Der Glasberg“ als Erkundungsakt mit 9 Orten, Funden (echte Gear-Karten + eigene Items), Ereignistabelle; Selas Schicksal wie Marit (mit → Hilfe, heimlich gefolgt → Hilfe, zurückgeschickt → Stimme mit W10); illustrierte Karten phoenix-route/phoenix-nest; neuer Klappentext.
- Asche der Zeit: Zeit-Tracker wieder entfernt (zu nah an der Glut des Löwen). Stattdessen Zeitschleife am Glasberg: Akt-Feld `loop {per, cost, t}` → Werkzeug zeigt „Tag N · Orte heute k / per“ und Knopf „Neuer Tag (Schleife)“ (wendet `cost` an, standardmäßig jeder −1 Erinnerung; Gefundenes bleibt). Effekt `["xday", n]` = heute n Orte mehr. Akt II kostet Lebensjahre/Erinnerungen statt Zeit.

## Dezember 2026 (10)
- Daggerheart-Screen: Moduswahl „Vorgefertigte Charaktere“ / „Eigene Charaktere“ (`S.mode`). Eigene: Name + Pronomen + Klasse aus den Vorlagen (`tpl`, Werte der Premades, eigener Name, Verbindungsfrage `connOwn`), fertig gebaute Charaktere weiter über das bestehende Formular. Neue Szenenfelder: `learn {h, say[], gm[]}` (Regelkasten zum Vorlesen), `rolls [{s,tr,d,ok,fear,fail}]` mit „In die Würfelhilfe“, `moves[]` (SL-Züge), `hooks {pre[],own[]}`, im Finale `prep[]` (Vorbereitungen abhaken). Showdown-Modifikatoren nur noch, wenn ein Szenario Entscheidungen hat. Beliebig viele Akte (dhload).
- Die stumme Glocke von Hollowmere neu als Einsteiger-Abenteuer in 5 Szenen, jede bringt eine Regel bei: Aktionswurf/Hope/Fear → Experiences/Helfen/Stress → Countdown/Reaktionswurf/Schaden/Rast → erster Kampf (Spotlight, Angriff, Evasion, Fear) → Finale. Keine Entscheidungs-Effekte mehr; Konsequenzen aus Würfen. Persönliche Ziele entfernt.
- Bögen: zusätzlich Vorlagen-PDFs ohne Namen und Hintergrund (daggerheart-<id>-vorlagen-de.pdf / -templates-en.pdf), verlinkt in Bibliothek und Vorbereitungsliste.
- Hollowmere Story-Check: Pell → Pip (wie die NSC-Liste) + Oren als Zeuge; Grund, warum die Glocke noch nicht geschmolzen ist (Esse muss drei Nächte heizen, Einschmelzen im Morgengrauen); Szene IV beginnt am Rand (auskundschaften), dann drei Wege hinein; Finale-Vorlesetext passt zu „unentdeckt“; Handel/Sieg-Widerspruch mit dem Karren behoben; Sprung-Ende erklärt, wie der Kampf endet; Esse-Werte vereinheitlicht (8, Umweg 6); kurze Rast nach Regeln (1W4+1); Fluss-Countdown-Text Szene III; „Wick“ aus dem Handel entfernt (eigene Charaktere).
- Hollowmere zweiter Durchgang (Verständlichkeit): Einführung unbekannter Begriffe dort, wo sie zuerst vorkommen (Stress voll → Vulnerable, Armor Slot, Fehlschlag im Countdown, Reichweiten, Waffenschaden, Karten kosten Hope/Stress, Advantage/Disadvantage/Hidden im Finale); kein Reaktionswurf vor Szene III; Dorf-Schicksal erklärt; Übergang Szene IV → Finale; Leitfaden auf eigene Charaktere und Szenen angepasst; Tobbs „Verrat“ und „Überraschung“ konkret; Atmosphäre-Sätze in den richtigen Szenen.
- Daggerheart-Screen: Bilder wie im KDM-Werkzeug. `act.pic` (Kopfbild) und `act.pics [{p,n}]` (Bilder zum Zeigen im passenden Moment), Knopf „Den Spielern zeigen“, Sync `progress.show/seen`, Mitglieder sehen sie in der Wischgalerie. Hollowmere: 13 Bilder unter assets/dh/hollowmere/ (Dorf, Turm, Pip & Oren, Briarwood, Tobb, Fluss, Steinbruch, Wachen, Ziegenpfad, Finale, Vessa, Glocke läutet, Heimkehr).

## Dezember 2026 (11)
- Zugangssperre vor den Spielleiter-Screens (kdm/, daggerheart/), eingefügt von deploy.py (GATE): ohne Anmeldung gesperrt; Admins dürfen alles (Abzeichen „Testmodus · Admin“, wenn ohne Kampagne); sonst nur mit ?c=<Kampagne>, wenn man dort Spielleitung ist (campaign_gm per RLS lesbar), oder ?draft=<id> für eigene Entwürfe. Startseite verlinkt nicht mehr direkt in die Screens, sondern in den Mitgliederbereich. Bewusst nur Sperre: Die Daten liegen weiterhin in öffentlichen Dateien und im öffentlichen Repo.
- Testlinks: Tabelle `test_links` (token, vignette, created_by, note, expires_at; RLS: Admin für alles, Autor für eigene Szenarien), RPCs `test_link_ok(token, vignette)` und `test_link_content(token)` (security definer, auch für Gäste). Panel „Testlinks“ im Admin-Szenario (#admin/vg=<id>) und im Editor (#edit=<id>): Notiz, Gültigkeit 1/7/14/30 Tage, kopieren, löschen. Die Sperre lässt ?t=<token> ohne Konto durch, aber nur für dieses eine Szenario (Szenariowahl ausgeblendet, Wechsel sperrt). Entwürfe werden über den Link aus der Datenbank geladen.
- Testlinks starten frisch: eigener Speicher pro Link (`window.RPG_TL`, Schlüssel `tl-<token>-…`), der beim Öffnen in einem neuen Tab gelöscht wird; Neuladen im selben Tab behält den Stand. Der normale Werkzeug-Stand (Admin/Kampagne) bleibt unberührt.

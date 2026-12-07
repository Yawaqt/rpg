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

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
- RPG-Supabase in eigener Organisation, Admin gesetzt, Test-Konten gelöscht

## Offen
1. Startseite: Umschalter KDM / Daggerheart mit eigenem Artstyle je Welt (KDM grimdark, Daggerheart arkane Fantasy)
2. Admin-Bereich: Konten verwalten (Liste, Admin-Rechte, löschen) über security-definer-RPCs;
   Vignetten in Supabase-Tabelle verschieben, bearbeiten/ausblenden/löschen; Bibliothek + Tools laden von dort
3. GM-Tools und Mitgliederbereich im Stil der jeweiligen Welt
4. Open-Graph-Bild, Favicon/Manifest, helleres Grau für Nebentexte
5. Später: Karten mit Nebel, Handouts, Rätsel (Stufe 3)

"""Leistungsnachweis – überarbeitete Texte (Stand 01.12.2026).

Anlass: Lagebesprechung der Teamleitungen mit Prof. Kampker am 01.12.2026 – Leitungsarbeit und
Aufgabenverteilung je Person sollen im Leistungsnachweis konkret sichtbar sein.
Quellen der Namen/Aufgaben: Wochen-Tabellen KW 42/43/45 (woche_kw42.py, woche_kw43.py, woche.py),
Gantt (gantt_team.py), Sprechzettel 10.11./17.11., Meilensteine 24.11. (Drive). Vor Ort wurde teils
spontan nach Anwesenheit verteilt – das steht so in den Einträgen.

ZEILEN: Zeile im Blatt 1 -> (Datum, Ort, Text, Arbeitszeit, Reisezeit). Arbeitszeiten unverändert,
neu nur 24.11. (Remote) und 01.12. (Krefeld + Remote).
Anwenden:  python ln_ueberarbeiten.py <xlsx> <backup.xlsx>
"""

ZEITRAUM = "Zeitraum: Sep.–Dez. 2026"

ZEILEN = {
    8: ("29.09.2026", "Krefeld",
        "Auftaktveranstaltung: Kennenlernen und Austausch mit anderen Studierenden über persönliche Stärken, Interessen und "
        "Potenziale als Grundlage für die spätere Rollen- und Aufgabenverteilung im Team. Gemeinsame Sammlung und Einordnung "
        "relevanter Themen und Methoden des Projektmanagements. Eigene Praxiserfahrungen aus der Arbeit bei IT.NRW eingebracht, "
        "insbesondere die Retrospektive als Methode zur Reflexion und kontinuierlichen Verbesserung der Zusammenarbeit und "
        "Projektorganisation.", 2, None),
    9: ("06.10.2026", "Krefeld",
        "Leitung von Team Software übernommen (Softwareleitung, P1): Verantwortung für Planung, Aufgabenverteilung, "
        "Integration der Software und die Abstimmung mit Prof. Kampker sowie mit den anderen Teams. Meilensteinplan und "
        "Aufgabenstruktur mit dem Team weiterentwickelt, Meilensteine am Board sortiert und Abhängigkeiten festgelegt. Mit "
        "Prof. Kampker die bestehende fischertechnik-Sortieranlage und die Zielarchitektur besprochen: Raspberry Pi als neue "
        "Steuerung, Python/Visual Studio Code für die Software, MQTT und Peakboard für Datenbereitstellung und Visualisierung. "
        "Aufbau des lokalen TP-Link-Anlagennetzes und Zugriff auf den Raspberry Pi erläutert bekommen, Netzwerkzugriff per "
        "ping und SSH nachvollzogen und ein Python-Testskript im Terminal ausgeführt. Beispielcode als Referenz für die "
        "Prozesslogik analysiert; Bestandsanlage, Raspberry Pi und Arbeitsschritte fotografisch dokumentiert.", 2, 0),
    10: ("13.10.2026", "Krefeld",
         "Teilnahme am wöchentlichen Regelmeeting von Team Software. Gesamtes Moodle-Kursmaterial (Projektauftrag, "
         "Peakboard-Folien, 9V-Handbuch mit I/O-Belegungsplan, Robo-Pro-Dateien) gesichert, ausgewertet und als gemeinsame "
         "Wissensbasis für das Team zusammengeführt (Anhang 9, Blatt KI-Kontext). Gemeinsam erarbeitet: Datenflussplan "
         "(Sensorik → Raspberry Pi/Python → Aktorik → MQTT → Peakboard), Schnittstellenmatrix mit I/O-Zuordnung, Netzwerkplan "
         "des TP-Link-Anlagennetzes (Anhang 7) und Kurzanleitung für den Raspberry Pi (Anhang 8).\n"
         "Als Leitung den Meilenstein M2 in vier Arbeitspakete zerlegt und je einem Teammitglied zugewiesen: Liste 2.1 Sensoren, "
         "Liste 2.2 Aktoren, Ablaufmodell 2.3, Liste 2.4 Datenpunkte – jeweils mit Schritt-für-Schritt-Anleitung, vorbefülltem "
         "Arbeitsblatt und Abgabetermin Regelmeeting 20.10. (Anhang 10); Team-Ordner in Google Drive als gemeinsame Ablage "
         "eingerichtet.\n"
         "Nachbereitung: Datenflussplan V2 (einmalige Laptop-Anbindung, danach autonomer Pi-Betrieb), Python-Grundgerüst der "
         "Steuerung mit Simulationsmodus, Zustandslogik, Timeouts und Fehlerfällen (Selbsttest bestanden; Aktorik bis zur "
         "Freigabe der I/O-Liste gesperrt). Verbindungstest an der Anlage: Raspberry Pi gefunden, SSH-Anmeldung, Code "
         "übertragen, Selbsttest auf dem Pi bestanden; offene Einrichtungspunkte dokumentiert (Anhang 7, Abschnitt D).", 2, 0),
    11: ("15.10.2026", "Remote",
         "Projektsteuerung: Projektstand analysiert und Aufgaben priorisiert – Pflichtaufgaben (J1–J16) von Messaufgaben "
         "getrennt, die erst an der realen Anlage möglich sind (T1–T10, Anhang 10). Gantt-Plan bis zur Abnahme am 02.02.2027 "
         "mit kritischem Pfad erstellt und als verbindliche Arbeitsgrundlage für das Team eingeführt.\n"
         "Team neu aufgestellt und jede Gantt-Aufgabe genau einer verantwortlichen Person zugeordnet (Leitung koordiniert ohne "
         "eigene Gantt-Aufgaben): Hassan (P5) neu aufgenommen für Testen, Dokumentation, Ablaufmodell 2.3 und Abnahme; Dogukan "
         "(P6) neu aufgenommen für Raspberry Pi, Netzwerk, Organisation und Leitung des Einspieltags; P2 Sensoren und "
         "Bildschirm-Texte, P3 Aktoren und fester Ansprechpartner zu Team Hardware (Bestellung, Netzteil, Anschlussplan – "
         "kritischer Pfad), P4 Daten und Peakboard-Board. Für jede Person Arbeitskarten mit Schritten, Fertig-Kriterium und "
         "No-Gos erstellt (Blatt „ARBEITSKARTEN“, PDF, Drive) sowie eine einfache Einführung für Einsteiger („LIES MICH“).\n"
         "Fachlich: Steuerungscode an die bestellte Hardware angepasst (Automation HAT Mini, Motor Driver HAT), MQTT-Versand "
         "ohne Blockieren, Entprellung des Impulstasters, Eingangs-Monitor; Startwerte aus dem Original-ROBO-Pro-Programm "
         "übernommen; Einrichtungsprogramm PI_EINRICHTEN vorbereitet. Hinweis von Prof. Kampker (Mosquitto auf dem Pi) "
         "aufgenommen und an das Team weitergegeben.", 1, 0),
    12: ("16.10.2026", "Remote",
         "Zugangsdaten von Prof. Kampker für den MQTT-Broker (Mosquitto) und die Peakboard Box entgegengenommen und als Leitung "
         "eine Regel fürs Team festgelegt: Zugangsdaten liegen nur zentral bei der Leitung (Konfigurationsdatei .env), werden "
         "persönlich weitergegeben und nie in Drive, Gruppe oder Dokumente geschrieben. Steuerung, MQTT-Test und "
         "Einrichtungsprogramme auf Anmeldung am Broker umgestellt und mit einem Probe-Broker getestet (Selbst- und Ersatztest "
         "bestanden). Peakboard-Anleitung und Arbeitskarten der Peakboard-Verantwortlichen (Datenquelle, Box-Anmeldung) "
         "angepasst.", 0.5, None),
    13: ("17.10.2026", "Remote",
         "Öffentliches GitHub-Repository als zentrale Wissensquelle für das Team eingerichtet (Programm, Skripte, Pläne, PDFs, "
         "Excel; Zugangsdaten bewusst ausgeschlossen) mit Startseite für Einsteiger. Rollen eindeutig festgelegt und "
         "bekanntgegeben: P2 Jan, P3 Marie, P4 Alhasane, P5 Hassan, P6 Dogukan. Aufgaben bis zum Regelmeeting am 20.10. je "
         "Person verteilt: Jan Liste 2.1 Sensoren und Bewertung der Bildschirm-Texte; P3 Liste 2.2 Aktoren und Anfrage an Team "
         "Hardware (Bestellung, Liefertermin, 9-V-Netzteil, Anschlussfragen); P4 Liste 2.4 Datenpunkte; Hassan Ablaufmodell "
         "2.3; Dogukan Mail an Prof. Kampker mit den offenen Freigaben (Ausgänge-Test, WLAN, Peakboard Box). Gemeinsame "
         "Abhak-Tabelle im Drive mit Status und Rückmeldefeld je Aufgabe eingeführt, damit der Fortschritt für die Leitung "
         "sichtbar ist; Gantt mit Namen bereitgestellt. Abgabefassung des Leistungsnachweises mit Wochenziel angelegt.", 1, None),
    14: ("19.10.2026", "Remote",
         "Rückfragen aus dem Team beantwortet und die Zuständigen gezielt unterstützt: Erklärung zum Ablaufmodell 2.3 für "
         "Hassan, zu den Bildschirm-Texten für Jan und zur Board-Prüfung für die Peakboard-Verantwortlichen; gemeinsame "
         "Durchsicht des Ablaufmodells im Regelmeeting am 20.10. eingeplant und den Stand in der Abhak-Tabelle nachgehalten. "
         "Für Team Netzwerk die Datenanforderungen für dessen Anforderungsliste und Datenflussplan zusammengestellt "
         "(übertragene Werte, MQTT, Broker auf dem Raspberry Pi).", 0.5, None),
    15: ("20.10.2026", "Remote",
         "Fortschrittskontrolle: Rückmeldungen aus der Abhak-Tabelle ausgewertet (Listen 2.1–2.4 erledigt, Team Hardware "
         "angeschrieben, Nachrichtenformat für Peakboard festgelegt). Den vom Team selbst vereinbarten Rollentausch übernommen "
         "(Alhasane jetzt P3 Aktoren + Team Hardware, Marie jetzt P4 Daten + Peakboard) und Gantt, Arbeitskarten und Listen "
         "angepasst. Projektstand für das Regelmeeting vorbereitet (Ampel, Hardware-Bedarf, Entscheidungen, Risiken).\n"
         "Team auf sieben Ausführende erweitert: Melih (P7) für Schnittstellen und Abstimmung mit Team QM/Netzwerk, Hamza (P8) "
         "als rechte Hand der Leitung für Kommunikation mit Prof. Kampker, Erinnerungen und Risikoliste; Dogukan (P6) "
         "zusätzlich zuständig für alles im Terminal und jede Datenübertragung zum Pi. Aufgaben der KW 43 je Person verteilt: "
         "Dogukan Pi-Einrichtung an der Anlage; Alhasane Antworten von Team Hardware (Ventilstrom, Spannungen, gemeinsame "
         "Masse, Termine); Jan Bildschirm-Texte und Messung der Eingänge; Marie Peakboard-Projekt und MQTT-Datenquelle (mit "
         "Jan); Melih Prüfung der Schnittstellenmatrix mit Team QM; Hassan Entscheidungen J7–J9 und Testkonzept; Hamza Mail "
         "an Prof. Kampker (Freigaben, Peakboard-Konto, Einspieltag). Dafür Wochen-Tabelle mit eigenem Reiter je Aufgabe im "
         "Drive angelegt. Drive-Ordner neu strukturiert, Unterlagen in Moodle („Teilprojekt SW“) bereitgestellt, "
         "Datenflussplan V3 von Team QM übernommen, GPIO-Übersicht von Team Hardware geprüft (passt zur Pin-Belegung im "
         "Programm).", 1.5, None),
    16: ("20.10.2026", "Krefeld",
         "Teilnahme am wöchentlichen Regelmeeting: Stand von Team Software vorgestellt (Ampel: Programm grün, Raspberry Pi "
         "gelb, Zusammenspiel rot, Dokumentation grün) und die Schnittstellen zu den anderen Teams geklärt – mit Team Hardware "
         "(Hardware fixiert, Verdrahtungsplan, I/O-Übersicht) und Team QM (Netzwerkplan, Schnittstellenmatrix erstellt Team "
         "QM). Ergebnis: Netzteil reicht, Peakboard Designer läuft auf dem Laptop der Leitung. Anschließend mit Dogukan (P6) an "
         "der Anlage die Einrichtung des Raspberry Pi begonnen und ihn dabei in seine Aufgabe eingearbeitet: Programm und "
         "MQTT-Zugang übertragen, SSH-Schlüssel eingerichtet, MQTT-Broker mit Anmeldung vom Laptop erfolgreich getestet. "
         "Letzter Schritt (I2C, Autostart) wegen Verbindungsabbrüchen des Pi offen.", 2, 0),
    17: ("03.11.2026", "Remote",
         "Vorbereitung des Regelmeetings: Stand seit dem 20.10. ausgewertet (Wochen-Tabelle KW 43 – keine Einträge des Teams, "
         "deshalb Nachhalten über Hamza eingeführt, Berichte der Pi-Tests, Mitteilungen von Prof. Kampker). Zeitplan mit "
         "kritischem Pfad neu gerechnet, weil an der Anlage nur dienstags 16–18 Uhr gearbeitet werden kann (Gantt auf "
         "Dienstags-Termine umgestellt). Aufgaben der KW 45 je Person verteilt: Alhasane begleitet die Verkabelung durch Team "
         "Hardware und klärt Ventilstrom, Masse und Netzteil (kritischer Pfad); Dogukan schließt den Pi per LAN-Kabel und "
         "eigenem Netzteil an; Jan bewertet die Bildschirm-Texte und bereitet die Messung der Eingänge vor; Marie richtet "
         "Peakboard-Projekt und MQTT-Datenquelle ein; Melih legt mit Team QM den Datenvertrag fest (Farbwörter, Topics, "
         "Broker) und schließt die Schnittstellenmatrix ab; Hassan trägt die Entscheidungen J7–J9 ein und prüft das "
         "Testkonzept; Hamza holt die Antworten von Prof. Kampker ein, pflegt die Risikoliste und erinnert das Team montags "
         "und donnerstags.", 1, 0),
    18: ("03.11.2026", "Krefeld",
         "Teilnahme am wöchentlichen Regelmeeting: Projektstand von Team Software vorgestellt (Ampel, Zeitplan mit kritischem "
         "Pfad, Raspberry Pi, MQTT) und mit Team Hardware den gemeinsamen Ablauf vereinbart: Verkabelung des Automation HAT "
         "Mini am 03.11. und 10.11., Einspielen der Software ab ca. 24.11., Abnahme am 02.02.2027 mit zwei Ersatz-Dienstagen "
         "als Puffer. Entschieden, dass Team Software die Einrichtung des Pi selbst übernimmt. Offene Fragen den Zuständigen "
         "zugeordnet: an Team Hardware über Alhasane, an Team QM über Melih, an Prof. Kampker über Hamza (u. a. Peakboard Box "
         "oder Peakboard Cloud/LINK). Raspberry Pi vor Ort eingerichtet: Programm, I2C, Uhrzeit, Autostart-Dienst und Tests "
         "erfolgreich; Anmeldung am MQTT-Broker bestätigt.", 2, 0),
    19: ("03.11.2026", "Krefeld",
         "An der Anlage im Anschluss an das Regelmeeting: Arbeit vor Ort nach Anwesenheit spontan aufgeteilt und koordiniert. "
         "Peakboard-Gruppe Marie und Jan angeleitet und aktiv unterstützt: Peakboard-Anmeldung eingerichtet, Anzeige über die "
         "vorhandene Peakboard Box empfohlen (im Projektauftrag gefordert, lokal ohne Internet und Lizenzkosten), fertige "
         "Board-Datei bereitgestellt und gemeinsam im Peakboard Designer mit Datenquelle, Topics und Broker-Anmeldung getestet "
         "(Screenshot im Drive); Heimtest-Fassung für das Weiterarbeiten ohne Anlage. Zweistündige Simulation auf dem Pi "
         "gestartet, damit die Gruppe mit echten Daten vom Broker arbeiten kann. Verkabelung durch Team Hardware mitverfolgt "
         "und gemeinsam geprüft; Sicherheitsregel festgelegt (Platinen nur bei ausgeschaltetem Pi). Datenflussplan V4 und "
         "Netzwerkplan V2 auf den Stand vor Ort gebracht und daraus die Schnittstellenmatrix (14 Schnittstellen) abgeleitet; "
         "Ergebnisse auf GitHub und im Drive abgelegt. Erster Eingangstest an der verkabelten Anlage: beide Platinen erkannt, "
         "Impulstaster in Ordnung, Lichtschranken und Farbsensor noch ohne gültige Werte – Fehlersuche (Versorgung, Masse, "
         "Beschaltung) an Team Hardware übergeben, Fortsetzung am 10.11.", 2.5, 0),
    20: ("10.11.2026", "Remote",
         "Vertretung im Regelmeeting organisiert: Dogukan (P6) vertritt die Leitung vor Ort; dafür Sprechzettel mit Ablauf, "
         "Rollen und Fragen erstellt und mit ihm abgestimmt. Ablauf an der Anlage je Person festgelegt: Dogukan trägt den "
         "Stand vor und bedient das Terminal, Marie zeigt den Peakboard-Live-Test, Alhasane begleitet die Fehlersuche von Team "
         "Hardware an Lichtschranken und Farbsensor, Jan notiert die Messwerte beim wiederholten Eingangstest; Hamza holt die "
         "Freigabe für den Ausgänge-Test bei Prof. Kampker ein, Melih klärt die Schnittstellenmatrix mit Team QM. Aufgaben bis "
         "17.11. je Person verteilt (u. a. Hassan Testkonzept und Doku-Gliederung). Mit Marie (P4) die Peakboard-Anzeige "
         "weiterbearbeitet und den Live-Test vorbereitet (Board zeigt die Daten des Raspberry Pi live). Zeitplan bestätigt: "
         "Übergabe 17.11., Einspielen 24.11., erster Sortierlauf 01.12.", 2, 0),
    21: ("17.11.2026", "Remote",
         "Vorbereitung des Regelmeetings (geplante Übergabe der Hardware): Ergebnisse vom 10.11. ausgewertet (Lichtschranken "
         "und Farbsensor ohne Signal, Neustarts des Pi wegen der Stromversorgung, Peakboard Box im Netz gefunden) und die "
         "Rückmeldungen des Teams nachgehalten – nur Jan (Bildschirm-Texte freigegeben) und Marie (Board mit Testdaten fertig) "
         "hatten eingetragen; die übrigen im Meeting direkt angesprochen. Sprechzettel mit Zeitplan je Person erstellt: "
         "Dogukan Stromversorgung des Pi, Team Hardware und Alhasane Fehlersuche mit dem Multimeter, Dogukan und Jan "
         "Eingangstest, Marie Board auf die Peakboard Box. Plan B berechnet, falls die Übergabe ausfällt (alles eine Woche "
         "später, nur noch ein Ersatz-Dienstag). Leistungsnachweis erweitert.", 1, 0),
    22: ("17.11.2026", "Krefeld",
         "Teilnahme am wöchentlichen Regelmeeting an der Anlage: Team Hardware bei der Verkabelung und den Anschlüssen der "
         "Platinen unterstützt. Wegen erneuter Probleme mit den Kabeln war die Übergabe der Hardware noch nicht möglich – mit "
         "Team Hardware auf den 24.11. verschoben und den Zeitplan entsprechend angepasst. Peakboard Box an den MQTT-Broker auf "
         "dem Raspberry Pi angeschlossen, Testskript auf dem Pi erneut erfolgreich ausgeführt. Aufgaben bis 24.11. vor Ort "
         "nach Anwesenheit verteilt und danach je Person festgehalten: Alhasane Fehlerursache und Übergabe mit Team Hardware, "
         "Fotos der Verkabelung; Dogukan feste Stromversorgung des Pi und Messdateien sichern; Jan Messprotokoll der Eingänge; "
         "Marie Board auf der Peakboard Box; Hassan Testkonzept und Doku-Gliederung; Melih Datenvertrag und "
         "Schnittstellenmatrix mit Team QM; Hamza Freigabe des Ausgänge-Tests bei Prof. Kampker.", 2, 0),
    23: ("24.11.2026", "Remote",
         "Meilensteinplan (Anhang 4) als Leitungsinstrument aktualisiert und als Live-Tabelle im Team-Ordner bereitgestellt: "
         "alle To-dos der Meilensteine M1–M6 mit verantwortlicher Person, Abhängigkeit, Status und Termin (M1 und M3 "
         "erledigt, M2 und M4 fast fertig, M5 Hardware-Einspielung als kritischer Pfad, M6 Test und Abnahme offen). Zeitplan "
         "nach der verschobenen Übergabe neu festgelegt: Übergabe der Hardware 24.11., Einspielen und Ausgänge-Test 01.12., "
         "erster Sortierlauf 08.12., Dauertest 15.12. und 05.01., Abnahme 02.02.2027.", 1, 0),
    24: ("01.12.2026", "Krefeld",
         "Teilnahme am wöchentlichen Regelmeeting mit Lagebesprechung der Teamleitungen bei Prof. Kampker: Projektstand und "
         "Leistungsnachweise der Teams besprochen, Präsentation von Prof. Kampker aufgenommen und die Hinweise zum "
         "Leistungsnachweis (Leitungsarbeit und Aufgabenverteilung je Person konkret darstellen) für Team Software "
         "übernommen.", 2, 0),
    25: ("01.12.2026", "Remote",
         "Nachbereitung der Lagebesprechung: Leistungsnachweis vollständig überarbeitet – für alle bisherigen Termine die "
         "Leitungsaufgaben (Planung, Priorisierung, Abstimmung mit Prof. Kampker und den anderen Teams, Fortschrittskontrolle) "
         "und die Verteilung der Aufgaben auf die einzelnen Teammitglieder konkret nachgetragen; dort, wo vor Ort spontan "
         "nach Anwesenheit verteilt wurde, ist das kenntlich gemacht. Stand in GitHub und Google Drive aktualisiert.", 1, 0),
}

ZIEL = ("Ziel bis Di 08.12.2026 – wenn alle ihre Aufgaben schaffen: Die Ausgänge sind einzeln getestet (Freigabe Prof. Kampker), "
        "Lichtschranken und Farbsensor liefern gültige Werte und der erste Sortierlauf mit drei Farben läuft; das Peakboard "
        "zeigt die echten Werte. Danach: Dauertest Di 15.12. + Di 05.01., Probeabnahme 19.01., Abnahme 02.02.2027.")

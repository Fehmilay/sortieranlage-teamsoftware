"""Meilensteine M1–M6 – EINE Quelle für
  - das Excel-Blatt „Anhang 4 - Meilensteine“ (sheet4.xml) und
  - die Live-Tabelle im Drive (CSV → Google-Tabelle).
Aufruf:  python meilensteine.py excel <xlsx> <backup>
         python meilensteine.py csv <ziel.csv>
Nach jedem Regelmeeting STAND/STATUS/TERMIN pflegen und beides neu erzeugen.
"""
import csv, os, re, shutil, sys, zipfile
from xml.sax.saxutils import escape

STAND = "24.11.2026"
TITEL = f"Anhang 4 – Meilensteine & To-Dos Team Software (Stand {STAND})"
UNTERTITEL = ("Status und Termine nach dem Zeitplan vom 24.11.2026: Übergabe der Hardware am 24.11., Einspielen + Ausgänge-Test 01.12., "
              "erster Sortierlauf 08.12., Abnahme 02.02.2027. Details und kritischer Pfad: Blatt „GANTT ab 15.10 (krit. Pfad)“.")

ROLLEN = [
    ("P1", "Kubilay", "Softwareleitung", "Koordination, Architektur, Integration, Kontakt zu Prof. Kampker"),
    ("P2", "Jan", "Sensorik / Inputs", "Sensoren, Farberkennung, Eingangssignale, Bildschirm-Texte"),
    ("P3", "Alhasane", "Aktorik / Outputs", "Förderband, Ventile, Kompressor; Draht zu Team Hardware"),
    ("P4", "Marie", "Daten / Peakboard", "MQTT-Datenpunkte, Peakboard-Board und Box"),
    ("P5", "Hassan", "Testing / Dokumentation", "Testkonzept, Fehlerfälle, Doku für das Folgeteam, Abnahme"),
    ("P6", "Dogukan", "Raspberry Pi / Netzwerk", "Terminal, Datenübertragung zum Pi, leitet den Einspieltag"),
    ("P7", "Melih", "Schnittstellen", "Schnittstellenmatrix, Abstimmung mit Team QM / Netzwerk"),
    ("P8", "Hamza", "Kommunikation", "Rechte Hand der Leitung: Fragen sammeln, Risikoliste"),
]

KOPF = ["Nr.", "To-Do", "Verantwortlich", "Ergebnis / fertig wenn …", "Abhängigkeit", "Status", f"Termin / Stand {STAND}"]

MEILENSTEINE = [
    ("M1 – Anforderungsanalyse (erledigt)", [
        ("1.1", "Projektauftrag und Anforderungen auswerten.", "Kubilay", "Ziele, Umfang, Abnahmekriterien und Rahmen (Budget, Laufzeit, Bauteile) sind dokumentiert.", "–", "Erledigt", "13.10.: Kursmaterial ausgewertet (Anhang 9, KI-Kontext)"),
        ("1.2", "Bestandsanlage und I/O-Belegung aufnehmen.", "Kubilay + Team", "Sensoren, Aktoren und Belegungsplan der Sortierstrecke sind erfasst.", "1.1", "Erledigt", "06.10./13.10.: 9-V-Handbuch, Fotos (Anhang 5)"),
        ("1.3", "Bestehenden Sortierprozess Schritt für Schritt dokumentieren.", "Kubilay", "Ablauf vom Erkennen bis zum Sortieren ist als Prozess beschrieben.", "1.1 + 1.2", "Erledigt", "15.10.: Original-Programm (ROBO Pro) ausgewertet, Startwerte übernommen"),
        ("1.4", "Zielarchitektur festlegen (Raspberry Pi, Python, MQTT, Peakboard).", "Kubilay", "Architektur und Datenweg sind beschrieben.", "1.1–1.3", "Erledigt", "13.10.: Datenfluss- und Netzwerkplan (heute V4 / V2)"),
        ("1.5", "Anforderungen mit Prof. Kampker abstimmen.", "Kubilay", "Vorgehen bestätigt, offene Fragen gesammelt.", "1.4", "Erledigt", "06.10./13.10. im Regelmeeting"),
    ]),
    ("M2 – Ein-/Ausgänge und Ablauf festlegen (fast fertig)", [
        ("2.1", "Input-Liste erstellen: Welcher Sensor liefert welches Signal und wann?", "Jan", "Jeder relevante Eingang ist mit Bedeutung und erwartetem Zustand beschrieben.", "M1", "Erledigt", "20.10.: Liste 2.1 fertig; Pin-Belegung von Team Hardware bestätigt"),
        ("2.2", "Output-Liste erstellen: Welcher Aktor soll wann wie angesteuert werden?", "Alhasane", "Jeder relevante Ausgang ist mit gewünschter Aktion beschrieben.", "M1", "Erledigt", "20.10.: Liste 2.2 fertig"),
        ("2.3", "Input → Verarbeitung → Output als Ablauf-/Logikmodell definieren.", "Hassan", "Für jeden Prozessschritt ist klar, welcher Code auf welchen Input reagieren muss.", "2.1 + 2.2", "Erledigt", "20.10.: im Regelmeeting gemeinsam durchgesehen"),
        ("2.4", "Datenpunkte für Anlagenzustand, Zykluszahl, Farbe und Fehler definieren.", "Marie", "Prozessdaten und Topics für die Übertragung sind festgelegt.", "2.3", "Erledigt", "20.10.: Nachrichtenformat (Einzelwerte für Peakboard) festgelegt"),
        ("2.5", "I/O- und Logikmodell gegen Anforderungen prüfen und dokumentieren.", "Hassan + Melih", "Keine ungeklärten Inputs/Outputs; offene Punkte sind markiert.", "2.1–2.4", "In Arbeit", "03.11.: Schnittstellenmatrix erstellt; Entscheidungen Quittierung/Ausgangsprüfung/2. Werkstück offen"),
    ]),
    ("M3 – Programmierung (fertig in der Simulation)", [
        ("3.1", "Prozesssteuerung / Zustandslogik programmieren.", "Kubilay", "Hauptablauf steuert die Prozessschritte modular und nachvollziehbar.", "M2", "Erledigt", "15.10.: Zustandslogik mit Timeouts und Fehlerfällen, Selbsttest bestanden"),
        ("3.2", "Sensor- und Input-Modul programmieren.", "Jan", "Sensorwerte können sauber eingelesen und an die Prozesslogik übergeben werden.", "M2", "Erledigt", "Treiber für Automation HAT Mini, Entprellung Zähltaster; Test an echten Sensoren 24.11."),
        ("3.3", "Aktor-/Output-Modul programmieren.", "Alhasane", "Förderband und Ventile können über definierte Funktionen angesteuert werden.", "M2", "Erledigt", "Motor- und Ventil-Funktionen fertig; Test an der Anlage ab 01.12."),
        ("3.4", "MQTT-/Datenmodul für Peakboard vorbereiten.", "Marie", "Prozessdaten werden aus Python heraus bereitgestellt.", "M2", "Erledigt", "03.11.: MQTT mit Anmeldung auf dem Pi bestätigt"),
        ("3.5", "Logging, Fehlerbehandlung und Teststruktur vorbereiten.", "Hassan", "Fehler, Timeouts und Testfälle werden nachvollziehbar erfasst.", "M2", "Erledigt", "Selbsttest + Ersatztest, Eingangs-Monitor"),
    ]),
    ("M4 – Peakboard-Anbindung (fast fertig)", [
        ("4.1", "Festlegen, welche Werte Peakboard zeigen soll.", "Marie", "Dashboard-Inhalte stehen fest: Zustand, Zykluszahl, Farbe, Fehler.", "M2", "Erledigt", "20.10.: inkl. Zähler je Farbe"),
        ("4.2", "Datenfluss Python → MQTT → Peakboard konzipieren.", "Kubilay + Marie", "Schnittstelle und Datenweg sind technisch beschrieben.", "4.1 + M3", "Erledigt", "03.11.: Datenflussplan V4"),
        ("4.3", "MQTT-Datenpunkte / Topics und Datenformat definieren.", "Marie", "Eindeutige Topics und Werteformate sind festgelegt.", "4.2", "Erledigt", "Topics sortieranlage/wert/… (Text, retain)"),
        ("4.4", "Testdaten aus Python senden und Empfang prüfen.", "Kubilay + Marie", "Peakboard erhält definierte Testwerte.", "4.3", "Erledigt", "03.11./10.11.: Testdaten vom Pi live im Board"),
        ("4.5", "Peakboard-Ansicht als Prozessvisualisierung aufbauen und dokumentieren.", "Marie + Jan", "Verständliche Ansicht mit den wichtigsten Prozessinformationen läuft auf der Box.", "4.4", "In Arbeit", "Board fertig, Texte freigegeben; Box seit 17.11. am MQTT; echte Werte ab 08.12."),
    ]),
    ("M5 – Hardware-Einspielung (läuft – kritischer Pfad)", [
        ("5.1", "Raspberry Pi, Stromversorgung und Anlage auf Anschlussmöglichkeiten prüfen.", "Dogukan", "Hardwarebasis und Anschlüsse sind geklärt, Pi läuft stabil.", "M1", "In Arbeit", "03.11.: Pi eingerichtet; Neustarts am 10.11. → Stromversorgung 24.11. prüfen"),
        ("5.2", "Geeignete I/O-/Treiberbausteine den Sensoren und Aktoren zuordnen.", "Alhasane + Team Hardware", "Für jeden Ein-/Ausgang ist eine sichere Schnittstelle vorgesehen.", "5.1 + M2", "Erledigt", "Automation HAT Mini + Motor Driver HAT; Belegung 20.10. bestätigt"),
        ("5.3", "Verdrahtungs-/Schnittstellenplan erstellen.", "Alhasane + Team Hardware", "Nachvollziehbarer Anschlussplan fischertechnik ↔ Raspberry Pi liegt vor.", "5.2", "Erledigt", "GPIO-Plan Team Hardware, Netzwerkplan V2, Schnittstellenmatrix (03.11.)"),
        ("5.4", "Hardwarezugriffe mit den Python-Modulen abstimmen.", "Dogukan + Jan + Alhasane", "Softwarefunktionen passen zu den realen Ein-/Ausgängen.", "M3 + 5.3", "In Arbeit", "Platinen erkannt; Lichtschranken/Farbsensor noch ohne Signal (Kabel) – Übergabe Hardware 24.11."),
        ("5.5", "Einzeltests für Sensoren und Aktoren dokumentieren.", "Hassan", "Für jede Hardwarekomponente ist ein Test mit Ergebnis dokumentiert.", "5.4", "In Arbeit", "Eingangstests 03.11./10.11. dokumentiert; Ausgänge-Test 01.12. (Freigabe Prof. Kampker)"),
    ]),
    ("M6 – Test, Optimierung und Abnahme", [
        ("6.1", "Normalen vollständigen Sortierzyklus testen.", "Dogukan + alle", "Ein Werkstück wird erkannt, transportiert und korrekt ausgeschleust.", "M3 + M5", "Offen", "Di 08.12.: erster Sortierlauf mit drei Farben"),
        ("6.2", "Sensor-/Input-Fehler und Grenzfälle testen.", "Jan", "Fehlende/falsche Sensordaten führen zu definiertem Verhalten.", "M5", "Offen", "Dauertest Di 15.12. + Di 05.01."),
        ("6.3", "Aktorik, Förderband und Ausschleuser unter realen Abläufen testen.", "Alhasane", "Aktoren reagieren zuverlässig und sicher auf die Softwarebefehle.", "M5", "Offen", "Ausgänge-Test 01.12., danach im Sortierlauf"),
        ("6.4", "MQTT-/Peakboard-Daten während realer Zyklen prüfen.", "Marie", "Zustände, Zyklen und Fehler werden korrekt übertragen und angezeigt.", "M4 + M5", "Offen", "Di 08.12. – 15.12."),
        ("6.5", "Fehler beheben, Code optimieren, Test- und Ergebnisdoku finalisieren.", "Hassan + alle", "Testfälle bestanden; Doku befähigt ein anderes Team zum Starten.", "6.1–6.4", "Offen", "Feinschliff 12.01., Probeabnahme 19.01., Ersatz 26.01., Abnahme 02.02.2027"),
    ]),
]

SCHLUSS = ("Projektmanagement (laufend, kein eigener Meilenstein): wöchentliches Regelmeeting dienstags 16–18 Uhr an der Anlage, "
           "Zeitplan mit kritischem Pfad (Blatt GANTT), Wochen-Aufgaben im Google Drive, Leistungsnachweis wöchentlich an Prof. Kampker.")

# ---------------------------------------------------------------- Excel
SP = "ABCDEFG"
def c(ref, s, txt=None):
    if txt is None or txt == "":
        return f'<c r="{ref}" s="{s}"/>'
    return f'<c r="{ref}" s="{s}" t="inlineStr"><is><t xml:space="preserve">{escape(txt)}</t></is></c>'

def blatt_xml(alt):
    rows, merges, dv = [], [], []
    def zeile(n, ht, zellen):
        h = f' ht="{ht}" customHeight="1"' if ht else ""
        rows.append(f'<row r="{n}"{h} s="224">' + "".join(zellen) + "</row>")
    def band(n, ht, s_a, txt, s_rest=43):
        zeile(n, ht, [c(f"A{n}", s_a, txt)] + [c(f"{x}{n}", s_rest) for x in SP[1:]])
        merges.append(f"A{n}:G{n}")
    n = 1
    band(n, 30, 447, TITEL); n += 1
    band(n, 34, 448, UNTERTITEL); n += 2
    band(n, 28, 449, "Rollen und Namen (Stand 24.11.2026)", 222); n += 1
    for i, (p, name, rolle, aufgabe) in enumerate(ROLLEN):
        a, m, e = (181, 182, 183) if i % 2 == 0 else (184, 185, 186)
        zeile(n, 32, [c(f"A{n}", a, p), c(f"B{n}", m, name), c(f"C{n}", m, rolle), c(f"D{n}", m, aufgabe),
                      c(f"E{n}", m), c(f"F{n}", m), c(f"G{n}", e)])
        merges.append(f"D{n}:G{n}"); n += 1
    n += 1
    for titel, todos in MEILENSTEINE:
        band(n, 24, 450, titel); n += 1
        zeile(n, None, [c(f"{SP[i]}{n}", 268 if i == 0 else (270 if i == 6 else 269), k) for i, k in enumerate(KOPF)]); n += 1
        erste = n
        for t in todos:
            zeile(n, 58, [c(f"A{n}", 236, t[0])] + [c(f"{SP[i]}{n}", 237, t[i]) for i in range(1, 5)]
                  + [c(f"F{n}", 237, t[5]), c(f"G{n}", 238, t[6])]); n += 1
        dv.append(f"F{erste}:F{n-1}")
        n += 1
    band(n, 44, 453, SCHLUSS, 222)
    letzte = n
    t = alt
    t = re.sub(r'<dimension ref="[^"]*"/>', f'<dimension ref="A1:G{letzte}"/>', t)
    t = re.sub(r"<cols>.*?</cols>", '<cols><col width="7" customWidth="1" style="224" min="1" max="1"/>'
               '<col width="40" customWidth="1" style="224" min="2" max="2"/><col width="18" customWidth="1" style="224" min="3" max="3"/>'
               '<col width="38" customWidth="1" style="224" min="4" max="4"/><col width="13" customWidth="1" style="224" min="5" max="5"/>'
               '<col width="11" customWidth="1" style="224" min="6" max="6"/><col width="38" customWidth="1" style="224" min="7" max="7"/></cols>', t, flags=re.S)
    t = re.sub(r"<sheetData>.*</sheetData>", "<sheetData>" + "".join(rows) + "</sheetData>", t, flags=re.S)
    t = re.sub(r"<mergeCells.*?</mergeCells>", f'<mergeCells count="{len(merges)}">' + "".join(f'<mergeCell ref="{m}"/>' for m in merges) + "</mergeCells>", t, flags=re.S)
    dvx = "".join(f'<dataValidation sqref="{r}" showDropDown="0" showInputMessage="0" showErrorMessage="0" allowBlank="0" type="list">'
                  '<formula1>"Offen,In Arbeit,Erledigt"</formula1></dataValidation>' for r in dv)
    t = re.sub(r"<dataValidations.*?</dataValidations>", f'<dataValidations count="{len(dv)}">{dvx}</dataValidations>', t, flags=re.S)
    if "<pageSetup" not in t:
        t = t.replace("</worksheet>", '<pageSetup orientation="landscape" paperSize="9" fitToHeight="0"/></worksheet>') if "<pageMargins" not in t else \
            re.sub(r"(<pageMargins[^>]*/>)", r'\1<pageSetup orientation="landscape" paperSize="9" fitToHeight="0"/>', t)
    t = t.replace("<pageSetUpPr/>", '<pageSetUpPr fitToPage="1"/>')
    return t

def excel(xlsx, backup):
    shutil.copy2(xlsx, backup)
    zin = zipfile.ZipFile(backup); tmp = xlsx + ".tmp"
    zout = zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED)
    for it in zin.infolist():
        d = zin.read(it.filename)
        if it.filename == "xl/worksheets/sheet4.xml":
            d = blatt_xml(d.decode("utf-8")).encode("utf-8")
        zout.writestr(zipfile.ZipInfo(it.filename, it.date_time), d, zipfile.ZIP_DEFLATED)
    zout.close(); zin.close(); os.replace(tmp, xlsx)
    print("Anhang 4 - Meilensteine ok")

def tabelle(ziel):
    with open(ziel, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([TITEL]); w.writerow([UNTERTITEL]); w.writerow([])
        for titel, todos in MEILENSTEINE:
            erledigt = sum(1 for t in todos if t[5] == "Erledigt")
            w.writerow([f"{titel}  –  {erledigt} von {len(todos)} erledigt"]); w.writerow(KOPF)
            for t in todos: w.writerow(t)
            w.writerow([])
        w.writerow(["Team"]); w.writerow(["Rolle", "Name", "Bereich", "Aufgaben"])
        for r in ROLLEN: w.writerow(r)
        w.writerow([]); w.writerow([SCHLUSS])
    print("CSV ok:", ziel)

if __name__ == "__main__":
    if sys.argv[1] == "excel": excel(sys.argv[2], sys.argv[3])
    else: tabelle(sys.argv[2])

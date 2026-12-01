# Sortieranlage starten – für Dummies

Stand: 01.12.2026 · Team Software HSNR · Ein Programm für alles: **`START_ANLAGE.exe`**

Du brauchst **kein** Technikwissen. Du drückst nur Zahlen und ENTER.

---

## Das brauchst du

- den **Windows-Laptop** mit dem Projektordner `projektmanagement` (von GitHub: grüner Knopf „Code“ → „Download ZIP“ → entpacken)
- die Anlage mit **Raspberry Pi**, **Peakboard Box** und **Bildschirm**
- beim allerersten Mal auf einem neuen Laptop: das **Pi-Passwort** und den **MQTT-Zugang** von Prof. Kampker

## In 5 Schritten zum Sortieren

### Schritt 1 – Strom an (in dieser Reihenfolge)
1. Router (TP-Link) einstecken.
2. Raspberry Pi einstecken (eigenes Netzteil). **2 Minuten warten.**
3. Peakboard Box und Bildschirm einschalten.
4. Das **9-V-Netzteil** für Band, Ventile und Kompressor erst einschalten, wenn du gleich sortieren willst.

### Schritt 2 – Laptop ins WLAN
WLAN **„TP-Link_25F4“** auswählen und verbinden.

### Schritt 3 – Doppelklick auf `START_ANLAGE.exe`
Die Datei liegt direkt im Ordner `projektmanagement`.
Falls Windows warnt („Der Computer wurde durch Windows geschützt“): **„Weitere Informationen“** → **„Trotzdem ausführen“**.
Geht die EXE gar nicht: Doppelklick auf **`START_ANLAGE.bat`** – macht genau dasselbe.

### Schritt 4 – Im Menü `1` und ENTER: Verbindung prüfen
Das Programm sucht den Pi selbst. Gut ist es, wenn überall **OK / erkannt / läuft** steht:

```
[OK]  Pi gefunden: ...
Programm vorhanden. Pin-Belegung: OK
Stromversorgung: OK
Platine Automation HAT (0x48): erkannt
Platine Motor Driver (0x40): erkannt
MQTT-Postamt (Mosquitto): läuft
```

### Schritt 5 – Starten
| Du willst … | Taste | Was passiert |
|---|---|---|
| nur den Bildschirm vorführen, ohne dass sich etwas bewegt | **2** | Simulation: das Peakboard zeigt Testdaten |
| **sortieren** (so hat es am 01.12. funktioniert) | **3** | erst Sicherheitsfragen, dann **JA** eintippen. Das Band läuft dauernd, das Ventil stößt nach einer eingestellten Zeit, Störungen gehen nach 5 s von selbst weg |
| sortieren mit Impulstaster (Normalbetrieb) | **4** | erst benutzen, wenn Team Hardware den Impulstaster repariert hat |

Dann einen Klotz (weiß, rot oder blau) vorne aufs Band legen. Er wird gemessen und in seine Rutsche geschoben.
Landet ein Klotz daneben: Menü **12** (Ventil-Zeiten ändern) – wirkt sofort beim nächsten Klotz.

**STOPPEN: `Strg` + `C` drücken.** Dann geht alles aus (Band, Ventile, Kompressor).

---

## Alle Menüpunkte

| Nr. | Name | Bewegt sich etwas? |
|---|---|---|
| 1 | Verbindung zum Pi prüfen | nein |
| 2 | Simulation starten | nein |
| 3 | SORTIEREN (Testbetrieb, empfohlen) | **ja** |
| 4 | Normalbetrieb mit Impulstaster | **ja** |
| 5 | Tests ausführen (Selbsttest + Ersatztest) | nein |
| 6 | Eingänge live ansehen (Lichtschranken, Taster, Farbsensor) | nein |
| 7 | Werte live ansehen (was das Peakboard bekommt) | nein |
| 8 | Programm vom Laptop auf den Pi kopieren (nach Änderungen) | nein |
| 9 | Ersteinrichtung des Pi (einmalig / neuer Laptop) | nein |
| 10 | **ALLES AUS** – Band, Ventile, Kompressor sofort aus | schaltet aus |
| 11 | Pi ausschalten | nein |
| 12 | Ventil-Zeiten ändern (Klotz landet daneben) | nein |
| 13 | Zähler auf 0 setzen (RESET) | nein |
| 14 | Sortierprotokoll ansehen (jeder Klotz, jede Störung – Kopie als Excel-Datei auf den Laptop) | nein |
| 0 | Beenden | – |

**Gut zu wissen:**
- **Immer der neueste Stand:** Bevor etwas startet, vergleicht das Menü das Programm auf dem Laptop mit dem auf dem Pi und spielt Änderungen automatisch auf. Die am Pi eingestellten Ventil-Zeiten und der Zählerstand bleiben dabei erhalten.
- **Zähler zählen weiter:** Nach einem Neustart (Programm oder Pi) zählt das Peakboard weiter und fängt nicht wieder bei 0 an. Auf 0 geht es nur mit **Reset**, entweder Menü **13** oder der Reset-Knopf am Peakboard, falls er im Board eingebaut ist.

## Ausschalten (in dieser Reihenfolge)
1. `Strg` + `C` (falls noch etwas läuft) – oder Menü **10**.
2. **9-V-Netzteil aus.**
3. Menü **11** → `JA` → Pi-Passwort eintippen (man sieht beim Tippen nichts, das ist normal).
4. 30 Sekunden warten, dann den Stecker vom Pi ziehen. **Nie einfach den Stecker ziehen, solange der Pi läuft** – sonst kann die Speicherkarte kaputtgehen.

## Sicherheit – immer
- Niemand hat beim Echtbetrieb die Hände am Band, an den Zahnrädern oder an den Ventilen.
- Eine verantwortliche Person steht an der Anlage.
- Im Notfall: `Strg` + `C`, Menü **10** – oder das 9-V-Netzteil ausstecken.
- Passwörter nie in die WhatsApp-Gruppe, ins Drive oder auf GitHub.

## Erstes Mal auf einem neuen Laptop
1. Ordner von GitHub laden und entpacken.
2. `START_ANLAGE.exe` → Menü **9** (Ersteinrichtung). Es öffnet sich ein zweites Fenster.
   Dort nach Aufforderung das **Pi-Passwort** und den **MQTT-Zugang** von Prof. Kampker eintippen.
3. Warten, bis **„EINRICHTUNG OK“** erscheint. Danach geht alles ohne Passwort.

## Wenn etwas nicht klappt

| Meldung | Was du tust |
|---|---|
| „Raspberry Pi nicht gefunden“ | WLAN „TP-Link_25F4“? Pi eingesteckt und 2 Minuten gewartet? Sonst Pi aus- und wieder einstecken, 2 Minuten warten, Menü **1**. |
| „Auf diesem Laptop fehlt der Schlüssel“ | Menü **9** (Ersteinrichtung). |
| „Platine … NICHT erkannt“ | Pi ausschalten (Menü 11), Platinen fest aufstecken, Pi wieder einschalten. Sonst Team Hardware. |
| „Stromversorgung: WARNUNG“ | anderes, stärkeres Netzteil für den Pi (5 V / 3 A). |
| Sofort „STÖRUNG: Band blockiert“ (Menü 4) | der Impulstaster liefert nichts → Menü **3** benutzen. |
| Klotz wird zu früh / zu spät ausgestoßen | Menü **12**: Zeit für diese Farbe größer (zu früh) oder kleiner (zu spät) machen. |
| Klotz landet in der Rutsche einer anderen Farbe | Farbe falsch gemessen → Menü **6** ansehen, `DOKUMENTATION_Start_und_Reproduktion.md`, Kapitel 9. |
| „Lichtschranke Auswurf nicht erreicht“ | Klotz hängt auf dem Band → Klotz lösen; nach 5 s geht es von selbst weiter. |
| Peakboard-Bildschirm zeigt nichts | Menü **7**: kommen Werte? Wenn ja, liegt es am Board (Adresse des Pi im Peakboard Designer eintragen). |

Mehr Technik: `DOKUMENTATION_Start_und_Reproduktion.md` · Für Team QM: `README_QM.md`

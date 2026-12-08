# Sortieranlage – Start, Betrieb und Nachbau (für Nachfolge-Teams)

Stand: **01.12.2026** · Team Software, Hochschule Niederrhein (Projektmanagement IoT und Digitalisierung, WS 26/27)
Softwareleitung: Kubilay Gönüleglendiren · Auftraggeber: Prof. Kampker
Repository: https://github.com/Fehmilay/sortieranlage-teamsoftware

Mit dieser Anleitung kann ein neues Team die Sortierstrecke **ohne Hilfe von uns** in Betrieb nehmen, weiterentwickeln
oder auf einer zweiten Anlage nachbauen. Kapitel 3–7 sind der Weg vom ausgeschalteten Gerät bis zum Sortieren.
Kennzeichnung: **BESTÄTIGT** = gemessen/getestet · **VORSCHLAG** = noch nicht an der Anlage geprüft · **OFFEN** = unbekannt.

---

## 1. Was die Anlage macht

Ein Klotz (weiß, rot oder blau) wird auf das Band gelegt und unterbricht die erste Lichtschranke → das Band läuft →
der Farbsensor misst beim Vorbeifahren → an der Lichtschranke vor dem Auswurf beginnt das Zählen der Impulse des
Zahnrad-Tasters → nach der für die Farbe passenden Zahl an Impulsen stoppt das Band, und das Ventil der Farbe schiebt den
Klotz mit Druckluft in seine Rutsche. Zustand, Anzahl und Störungen gehen per MQTT an die Peakboard Box und erscheinen auf
dem Bildschirm.

Bei jeder Störung (kein Impuls trotz laufendem Band, Farbe nicht erkannt, Auswurf nicht erreicht, Auswurf nicht frei)
schaltet das Programm sofort **alles aus** und meldet den Fehler.

## 2. Was man braucht

### Hardware

| Teil | Hinweis |
|---|---|
| fischertechnik Fabrik Simulation 9V – Sortierstrecke | vorhanden (Labor Prof. Kampker) |
| Raspberry Pi 4 Model B mit SD-Karte, **eigenes 5-V/3-A-Netzteil** | Hostname `hsnrpi1`, Benutzer `admin`, Debian 13, Python 3.13 |
| Pimoroni **Automation HAT Mini** | Eingänge, Analogeingänge, Ventilausgänge, Relais |
| Waveshare **Motor Driver HAT** (PCA9685 + TB6612FNG) | Förderband-Motor |
| 9-V-Netzteil für Motor, Ventile, Kompressor | gemeinsame Masse mit den Platinen |
| Kabel, WAGO-Klemmen | Bestellliste Team Hardware: `quellen/Bestellliste_Sortieranlage.pdf` (92,50 €) |
| TP-Link-Router (lokales WLAN, kein Internet nötig) | WLAN „TP-Link_25F4“ |
| Peakboard Box + Bildschirm (HDMI) | Board-Datei liegt in `peakboard/` |
| Windows-Laptop | OpenSSH und `tar` sind in Windows 10/11 enthalten; Python 3 nur für Testdaten/Peakboard |

**Keine eigene Elektronik, kein Löten. 9-V-Aktoren nie direkt an die Pins des Raspberry Pi** – nur über die beiden Platinen.

### Zugangsdaten
Pi-Passwort, MQTT-Benutzer/-Passwort und Box-Zugang vergibt **Prof. Kampker**. Sie stehen absichtlich in keinem Dokument und
nicht auf GitHub. Auf dem Laptop dürfen sie in einer Datei `.env` im Projektordner liegen (wird nie hochgeladen):

```
SORTIER_MQTT_USER=<von Prof. Kampker>
SORTIER_MQTT_PASS=<von Prof. Kampker>
```

### Software holen
GitHub-Seite öffnen → grüner Knopf **„Code“** → **„Download ZIP“** → entpacken (Rechtsklick → „Alle extrahieren“).
Alle weiteren Schritte laufen in diesem Ordner.

## 3. Verkabelung (BESTÄTIGT beim ersten Sortierbetrieb am 01.12.2026)

Quelle: `quellen/GPIO-Schnittstellenuebersicht_v2_TeamHardware_2026-12-01.pdf`, **an zwei Stellen an der Anlage korrigiert**:
das Band hängt an **Motor B** (nicht A), und die Ventile **weiß und rot sind vertauscht** (weiß = OUT2, rot = OUT1).
Diese Belegung steht in `sortieranlage/config.py` – **wer etwas umklemmt, ändert nur dort.**

| Bauteil | fischertechnik | Klemme | Pi | Signal |
|---|---|---|---|---|
| Lichtschranke vor Farbsensor | I1 | Automation HAT **IN2** | GPIO 20 | 1 = frei, 0 = Klotz |
| Lichtschranke Auswurf | I3 | **IN3** | GPIO 21 | 1 = frei, 0 = Klotz |
| Impulstaster Förderband | C1 | **A2** (analog) | I2C 0x48 | > 4,0 V = Impuls |
| Farbsensor | I2 | **A1** (analog) | I2C 0x48 | weiß ≈ 1,00 V · rot ≈ 1,95 V · blau ≈ 2,55 V |
| Förderband | M1 | Motor Driver HAT **MB1/MB2 (Motor B)** | I2C 0x40 | PWM Kanal 5, Richtung Kanal 3/4, `MOTOR_VORWAERTS = False` |
| Ventil weiß | O5 | **OUT2** | GPIO 12 | 9 V geschaltet |
| Ventil rot | O6 | **OUT1** | GPIO 5 | 9 V geschaltet |
| Ventil blau | O7 | **OUT3** | GPIO 6 | 9 V geschaltet |
| Kompressor | O8 | **RELAY** | GPIO 16 | Relais |

IN1 bleibt frei. Lagerstellen I6–I8 sind nicht im Umfang.
Platinen **nur bei ausgeschaltetem Pi** auf- oder abstecken.

## 4. Der einfachste Weg: `START_ANLAGE.exe`

Doppelklick auf **`START_ANLAGE.exe`** im Projektordner (Ersatz: `START_ANLAGE.bat`) öffnet ein Menü, das alle folgenden Schritte
erledigt: Pi finden, prüfen, Simulation, Sortieren, Eingänge ansehen, Ventil-Zeiten ändern, alles aus, Pi ausschalten.
Anleitung für Einsteiger: `STARTEN_FUER_DUMMIES.md`. Die Kapitel 5–7 beschreiben, was das Menü im Hintergrund tut.

## 5. Einmalige Einrichtung

**Schritt 1 – Laptop ins Anlagennetz.** Mit dem WLAN „TP-Link_25F4“ verbinden. Pi einschalten und 1–2 Minuten warten.

**Schritt 2 – Pi finden.** Doppelklick auf `piverbindungtest1.bat`. Das Programm sucht den Pi unter dem Namen `hsnrpi1`
(sonst im Netz), prüft Ping, SSH (Port 22) und MQTT (Port 1883) und schreibt einen Bericht nach `pi_berichte\`.
Die angezeigte IP-Adresse notieren (sie kann sich ändern, wenn der Router getauscht wird – je nach Router 192.168.0.x oder 192.168.1.x; am 01.12.2026: 192.168.1.180).

**Schritt 3 – SSH-Schlüssel (einmalig, ein Mensch tippt das Pi-Passwort).**
```
.\laptop\01_ssh_schluessel_einrichten.ps1 -PiHost <IP des Pi>
```
Danach meldet sich der Laptop ohne Passwort am Pi an.

**Schritt 4 – Programm aufspielen und Pi einrichten.** Doppelklick auf `PI_EINRICHTEN.bat`
(oder `PI_EINRICHTEN.ps1 -PiIP <IP des Pi>`). Es kopiert das Programm nach `~/sortieranlage`, legt den MQTT-Zugang
in `~/.sortieranlage_mqtt` an (wird abgefragt), stellt die Uhrzeit, aktiviert I2C, prüft Mosquitto, Treiber und Platinen,
führt die Tests aus und holt einen Bericht. Das sudo-Passwort tippt ein Mensch ein. **Es wird dabei nichts geschaltet.**
Erfolgreich, wenn am Ende „EINRICHTUNG OK“ steht. Nach einem Neustart des Pi ca. 1 Minute warten und
`piverbindungtest2.bat` ausführen (prüft Dienst, Broker und Platinen 0x48/0x40).

## 6. Prüfen, bevor sich etwas bewegt

Auf dem Pi anmelden (`ssh admin@<IP des Pi>`), dann `cd ~/sortieranlage`.

| Prüfung | Befehl | Erwartung |
|---|---|---|
| Programm in Ordnung | `python3 selbsttest.py` | „SELBSTTEST BESTANDEN“ |
| Treiber in Ordnung | `python3 hardware_ersatztest.py` | „HARDWARE-ERSATZTEST BESTANDEN“ |
| Platinen erkannt | `i2cdetect -y 1` | Adressen **48** (Analog) und **40** (Motor) |
| Strom in Ordnung | `vcgencmd get_throttled` | `throttled=0x0` |
| **Eingänge** (schaltet nichts) | `python3 io_monitor.py --csv messung.csv --dauer 120` | Hand in Lichtschranke → Wert wechselt auf 0; Band von Hand drehen → A2 springt über 4 V; Klotz unter den Farbsensor → A1 ≈ 1,0 / 1,95 / 2,55 V |

Erst wenn alle Eingänge richtig reagieren, die Ausgänge einzeln prüfen – **9 V an, niemand an Band oder Ventilen**,
`io_monitor.py` vorher beenden (sonst „GPIO busy“):

| Prüfung | Befehl | Erwartung |
|---|---|---|
| Kompressor + Ventile einzeln | `python3 ausgaenge_test.py` (oder `--nur relais`, `--nur 1` …) | Relais klickt, jedes Ventil zischt 0,5 s |
| Förderband | `python3 motor_test.py --dauer 2` | Band läuft 2 s in Förderrichtung |

Läuft das Band **falsch herum**: in `config.py` `MOTOR_VORWAERTS` umstellen (True ↔ False) und erneut testen.

## 7. Betrieb

| Was | Befehl auf dem Pi (`cd ~/sortieranlage`) |
|---|---|
| Simulation (gefahrlos, kein Bewegen) | `python3 main.py` |
| Simulation dauerhaft für das Peakboard | `python3 main.py --dauer --echtzeit` |
| **Sortieren – Testbetrieb (so lief es am 01.12.2026, über 20 Klötze sortiert)** | `bash start_testbetrieb.sh` |
| Normalbetrieb mit Impulstaster (erst wenn der Taster repariert ist) | `SORTIER_HARDWARE_FREIGEGEBEN=ja python3 main.py --modus hardware` |
| Beenden | `Strg + C` – alle Ausgänge gehen aus |
| Mitlesen, was ans Peakboard geht | `mosquitto_sub -h localhost -u <Benutzer> -P <Passwort> -t 'sortieranlage/#' -v` |
| Pi ausschalten | `sudo shutdown now` – **erst 9 V aus, dann den Pi herunterfahren, nicht einfach den Stecker ziehen** |

**Testbetrieb (`start_testbetrieb.sh`):** Das Band läuft dauernd, der Farbsensor misst, an der Lichtschranke Auswurf geht der
Kompressor an, und das Ventil der Farbe stößt nach einer festen **Zeit** (Datei `ventil_zeiten.txt`: weiß 3,9 s · rot 1,7 s ·
blau 6,7 s). Der Impulstaster wird dabei ignoriert, weil er am 01.12. dauerhaft 9,17 V lieferte. Hängt ein Klotz, fährt das Band
kurz rückwärts (nach 11 s und 13,5 s); Störungen werden nach 5 s automatisch quittiert. Bericht:
`pi_berichte/testbetrieb_2026-12-01_befund.md`.

**Zählerstand und Protokoll (Echtbetrieb):** Der Stand (sortiert gesamt, je Farbe, Störungen) wird nach jedem Klotz in
`zaehler.json` gespeichert und beim nächsten Start geladen – nach einem Neustart wird **weitergezählt**. Jedes Ereignis
steht zusätzlich in `sortierlog.csv` (Excel). Auf 0 setzen nur bewusst: `python3 main.py --zaehler-reset`, Startmenü Punkt 13
oder Reset-Knopf am Peakboard (MQTT-Topic `sortieranlage/befehl/reset`, siehe `peakboard/MQTT_Schnittstelle.md`).
Test ohne Anlage: `python3 zaehler_test.py`.

Ohne `SORTIER_HARDWARE_FREIGEGEBEN=ja` verweigert das Programm das Schalten der Aktoren (Schutz vor versehentlichem Start).
Nach einer Störung im Echtbetrieb das Programm beenden, den Klotz entnehmen und neu starten (eine Quittier-Taste ist noch
nicht umgesetzt).

**Autostart (optional):** `PI_EINRICHTEN.bat -Autostart` richtet den Dienst `sortieranlage` ein. Er startet zurzeit die
**Dauer-Simulation** (Testdaten fürs Peakboard). Für den Echtbetrieb in `pi/sortieranlage.service` die Zeile `ExecStart` auf
`--modus hardware` umstellen und `Environment=SORTIER_HARDWARE_FREIGEGEBEN=ja` ergänzen – erst wenn der Sortierlauf an der
Anlage zuverlässig funktioniert.

## 8. Peakboard

1. `peakboard/Sortieranlage_Board.pbmx` im Peakboard Designer öffnen.
2. Datenquelle MQTT: Broker = **IP des Pi**, Port 1883, Benutzer/Passwort von Prof. Kampker.
3. Testen ohne Anlage: `PEAKBOARD_TESTDATEN.bat` (an der Anlage → Broker auf dem Pi; zu Hause → öffentlicher Test-Broker).
4. Board auf die Peakboard Box hochladen (Box im selben WLAN, Box-Zugang von Prof. Kampker).

Welche Werte gesendet werden: `peakboard/MQTT_Schnittstelle.md` (Format A: `sortieranlage/wert/zustand`, `zyklen`,
`farbe_letzte`, `anzahl_weiss|rot|blau`, `fehler_aktiv`, `fehler_text`, `fehler_anzahl`, `modus`).

## 9. Einstellen und Kalibrieren (`sortieranlage/config.py`)

| Einstellung | Bedeutung | Stand |
|---|---|---|
| `FARB_BEREICHE` | Farbgrenzen (normiert, Spannung / 10 V): weiß < 0,148 ≤ rot < 0,225 ≤ blau | BESTÄTIGT (Messung Team Hardware 01.12.) |
| `IMPULS_SCHWELLE_V` | Spannung am Impulstaster, ab der ein Impuls zählt | 4,0 V, BESTÄTIGT |
| `ventil_zeiten.txt` (Testbetrieb) | Sekunden ab Lichtschranke Auswurf bis Ventil weiß/rot/blau – wird im laufenden Programm nachgelesen | 3,9 / 1,7 / 6,7 s (Stand 01.12. 17:37), BESTÄTIGT 01.12. (Menü 12 im Startprogramm) |
| `IMPULSE_BIS_VENTIL` | Impulse ab Lichtschranke Auswurf bis Ventil weiß/rot/blau (Normalbetrieb) | 5 / 15 / 26 aus dem Original-Programm, VORSCHLAG – erst mit repariertem Impulstaster prüfen |
| `MOTOR_VORWAERTS`, `MOTOR_GESCHWINDIGKEIT` | Drehrichtung, Tempo des Bandes | Motor B, `False`, 100 % – BESTÄTIGT 01.12. |
| `VENTIL_PULS_S`, `KOMPRESSOR_VORLAUF_S` | Ventil-Stoß, Druckaufbau | 0,5 s / 1,0 s (wie Original) |
| `TIMEOUT_IMPULS_S` | so lange ohne Impuls = „Band blockiert“ | 2,0 s |
| `HW_TAKT_S` | Abfrage-Takt an der Anlage | 2 ms (Impulse nicht verpassen) |

Wird der Klotz zu früh ausgeschleust: Impulse für diese Farbe erhöhen; zu spät: verringern. Nach jeder Änderung
`python3 selbsttest.py` ausführen und die Datei mit `PI_EINRICHTEN.bat` erneut aufspielen.

## 10. Fehlerbehebung (aus unserer Erfahrung)

| Problem | Ursache | Lösung |
|---|---|---|
| Pi nicht erreichbar | Laptop im falschen WLAN, Pi startet noch, Router getauscht | WLAN prüfen, 2 min warten, `piverbindungtest1.bat`; nach Routerwechsel Pi neu starten (holt neue Adresse) |
| SSH bricht ab, Pi startet neu | Stromversorgung zu schwach / Kabel locker | eigenes 5-V/3-A-Netzteil, `vcgencmd get_throttled` |
| Datei auf dem Pi beschädigt | SD-Karte nach Stromausfällen | Programm mit `PI_EINRICHTEN.bat` neu aufspielen; SD-Karte sichern |
| „GPIO busy“ / „already in use“ | zwei Programme greifen gleichzeitig auf die Platine zu | andere Programme beenden (`pkill -f io_monitor`) |
| MQTT „CONNACK 5“ / not authorised | Benutzer/Passwort fehlen oder falsch | `.env` (Laptop) bzw. `~/.sortieranlage_mqtt` (Pi) prüfen |
| Störung „Band blockiert“ sofort | keine Impulse am Taster (A2 unter 4 V) | mit `io_monitor.py` prüfen, ob A2 beim Drehen über 4 V springt; Verkabelung |
| Band startet ohne Klotz | Lichtschranke liefert dauerhaft 0 | Lampe/Kabel der Lichtschranke, gemeinsame Masse prüfen |
| Farbe falsch / „unbekannte Farbe“ | Grenzen passen nicht zur Beleuchtung | Werte mit `io_monitor.py` messen, `FARB_BEREICHE` anpassen |
| Peakboard zeigt nichts | falsche IP des Brokers im Board, Box im anderen Netz | IP des Pi im Board eintragen, Box im TP-Link-WLAN |

## 11. Nachbau ohne Anlage (Weiterentwickeln am eigenen Rechner)

Python 3 installieren, dann im Ordner `sortieranlage`:
```
python selbsttest.py                                         # alle Abläufe inkl. Fehlerfälle
python main.py --kein-mqtt                                   # einen Durchlauf weiß, rot, blau
python main.py --farben weiss,rot,blau --fehler band_blockiert --kein-mqtt
```
Keine Zusatzpakete nötig (nur Python-Standardbibliothek). Neue Funktionen immer zuerst in `simulation.py`/`selbsttest.py`
abbilden, dann an der Anlage testen.

## 12. Aufbau des Programms

| Datei | Aufgabe |
|---|---|
| `config.py` | Pin-Belegung, Grenzwerte, Zeiten, MQTT-Topics – **einzige Stelle für Einstellungen** |
| `main.py` | Start, Hauptschleife, Betriebsart |
| `process.py` | Ablauf als Zustände: BEREIT → FOERDERN → ZAEHLEN → AUSSCHLEUSEN → PRUEFEN, bei Störung FEHLER |
| `inputs.py`, `outputs.py` | Sensoren lesen, Aktoren schalten (Simulation oder Hardware, gleiche Schnittstelle) |
| `hat_mini.py`, `motor_hat.py` | Treiber für die beiden Platinen (ohne Internet-Installation) |
| `mqtt_client.py` | MQTT-Versand im Hintergrund (Steuerung läuft weiter, auch wenn das Netz ausfällt) |
| `simulation.py`, `selbsttest.py`, `hardware_ersatztest.py` | Tests ohne Anlage |
| `io_monitor.py`, `ausgaenge_test.py`, `motor_test.py`, `gesamt_test.py`, `ausgaenge_aus.py` | Hilfsprogramme für Tests an der Anlage |
| `pi/` | Einrichtung auf dem Pi (Installationsskript, Dienst, Mosquitto-Einstellung) |
| `laptop/` | SSH-Schlüssel, Einspielen, MQTT-Test vom Laptop |

## 13. Offener Stand bei Übergabe (01.12.2026)

- **Erster Sortierbetrieb geschafft (01.12.2026):** über 20 Klötze in allen drei Farben richtig sortiert – im Testbetrieb (Ventil nach Zeit).
- Impulstaster (A2) liefert dauerhaft 9,17 V → Team Hardware prüft den Anschluss; danach Normalbetrieb mit Impulsen einstellen und testen.
- Gelegentlich „Lichtschranke Auswurf nicht erreicht“ (Klotz hängt) – Freifahren hilft meist, Ursache an der Mechanik prüfen.
- Fehlerquittierung im Normalbetrieb (Taster oder Laptop) noch nicht umgesetzt (Testbetrieb quittiert nach 5 s selbst).
- Team Hardware informieren: Pin-Übersicht v2 korrigieren (Band Motor B, Ventile weiß/rot getauscht).

Weitere Unterlagen: `README_QM.md` (Prüfnachweise, Schnittstellen), `peakboard/MQTT_Schnittstelle.md`,
`Datenflussplan_V4_03-11-2026.pdf`, `Netzwerkplan_V2_03-11-2026.pdf`, `README.txt` (ausführlicher Ablauf Laptop ↔ Pi).

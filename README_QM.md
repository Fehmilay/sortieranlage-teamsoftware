# README für Team QM – Sortieranlage, Team Software

Stand: **01.12.2026** · Verantwortlich: Kubilay Gönüleglendiren (Softwareleitung) · Ansprechpartner für Team QM: **Melih (P7)**
Repository: https://github.com/Fehmilay/sortieranlage-teamsoftware

Dieses Dokument fasst für die Qualitätssicherung zusammen, **was** Team Software liefert, **wie** es geprüft wird und **wo** die
Nachweise liegen. Status-Kennzeichnung überall: **BESTÄTIGT** (belegt/gemessen) · **VORSCHLAG** (Team-Entwurf) · **OFFEN** (unbekannt).

---

## 1. Lieferumfang von Team Software

| Ergebnis | Datei / Ort | Status |
|---|---|---|
| Steuerungsprogramm (Python, nur Standardbibliothek) | `sortieranlage/` | BESTÄTIGT in Simulation; an der Anlage sortiert im Testbetrieb (01.12.2026) |
| Startprogramm für alle (ein Doppelklick) + Einsteiger-Anleitung | `START_ANLAGE.exe`, `STARTEN_FUER_DUMMIES.md` | neu 01.12.2026 |
| Einrichtung des Raspberry Pi per Doppelklick (offline) | `PI_EINRICHTEN.bat` + `pi/` | BESTÄTIGT (03.11.2026, „EINRICHTUNG OK“) |
| MQTT-Schnittstelle zur Peakboard Box | `peakboard/MQTT_Schnittstelle.md` | BESTÄTIGT (Broker mit Anmeldung) |
| Peakboard-Board | `peakboard/Sortieranlage_Board.pbmx` | BESTÄTIGT mit Testdaten, echte Werte OFFEN |
| Datenflussplan V4, Netzwerkplan V2 | `Datenflussplan_V4_03-11-2026.pdf`, `Netzwerkplan_V2_03-11-2026.pdf` | Stand 03.11. (Netz seit 24.11. geändert, siehe 4.) |
| Schnittstellenmatrix S01–S14 | `Schnittstellenmatrix_03-11-2026.pdf/.csv` | Stand 03.11. – Zeilen S05, S07–S09 durch Pin-Belegung v2 überholt (siehe 3.) |
| Start- und Reproduktionsanleitung für Nachfolger | `DOKUMENTATION_Start_und_Reproduktion.md` | neu 01.12.2026 |
| Meilensteinplan mit Verantwortlichen | Excel „Anhang 4 - Meilensteine“, Live-Tabelle im Team-Drive | Stand 24.11.2026 |

## 2. Systemüberblick

```
 Sensoren (Lichtschranken, Farbsensor, Impulstaster)          Aktoren (Band, 3 Ventile, Kompressor)
              │                                                              ▲
              ▼                                                              │
   Automation HAT Mini ──GPIO/I2C──►  Raspberry Pi 4  ──I2C──►  Waveshare Motor Driver HAT
                                       (Python: main.py)
                                              │ MQTT (TCP 1883, mit Login)
                                              ▼
                                   Mosquitto-Broker auf dem Pi ──► Peakboard Box ──HDMI──► Bildschirm
```

Programmaufbau (Hardwarezugriff und Prozesslogik getrennt):

| Modul | Aufgabe |
|---|---|
| `config.py` | einzige Stelle für Pin-Belegung, Schwellwerte, Zeiten, Topics |
| `inputs.py` / `outputs.py` | Sensoren lesen / Aktoren schalten (Simulation oder echte Hardware) |
| `hat_mini.py`, `motor_hat.py` | Treiber für Automation HAT Mini und Motor Driver HAT (ohne Internet-Installation) |
| `process.py` | Zustandsautomat BEREIT → FOERDERN → ZAEHLEN → AUSSCHLEUSEN → PRUEFEN, Fehlerzustand FEHLER |
| `mqtt_client.py` | MQTT 3.1.1 im Hintergrund-Thread (Steuerung wird bei Netzproblemen nie aufgehalten) |
| `main.py` | Start (Simulation oder Hardware) |
| `simulation.py` | simulierte Anlage für Tests ohne Hardware |

## 3. Schnittstellen der Anlage – aktueller Stand (Pin-Belegung v2, 01.12.2026)

Quelle: Team Hardware, `quellen/GPIO-Schnittstellenuebersicht_v2_TeamHardware_2026-12-01.pdf` – **BESTÄTIGT**, im Code übernommen.

| Signal | fischertechnik | Klemme | Pi | Auswertung im Programm |
|---|---|---|---|---|
| Lichtschranke vor Farbsensor | I1 | IN2 | GPIO 20 | 1 = frei, 0 = Werkstück |
| Lichtschranke Auswurf | I3 | IN3 | GPIO 21 | 1 = frei, 0 = Werkstück |
| Impulstaster Förderband | C1 | **A2 (analog)** | I2C 0x48 | > 4,0 V = Impuls, entprellt, beide Flanken |
| Farbsensor | I2 | A1 (analog) | I2C 0x48 | kleinster Wert der Durchfahrt: < 1,48 V weiß · < 2,25 V rot · sonst blau |
| Förderband | M1 | **Motor B (MB1/MB2)** – nicht A wie in v2 | I2C 0x40 | PWM Kanal 5, Richtung Kanal 3/4 |
| Ventil weiß | O5 | **OUT2** (weiß/rot gegenüber v2 getauscht) | GPIO 12 | Stoß 0,5 s |
| Ventil rot | O6 | **OUT1** | GPIO 5 | Stoß 0,5 s |
| Ventil blau | O7 | OUT3 | GPIO 6 | Stoß 0,5 s |
| Kompressor | O8 | Relais | GPIO 16 | an ab Lichtschranke Auswurf, mind. 1 s vor dem Ventil |

Band (Motor B) und Ventile weiß/rot wurden beim ersten Sortierbetrieb am 01.12.2026 an der Anlage ermittelt und weichen von der
v2-Übersicht ab – Team Hardware ist zu informieren. IN1 wird nicht mehr benutzt. **Gegenüber der Schnittstellenmatrix vom 03.11. geändert:** S05 (jetzt IN2/GPIO 20), S08 (jetzt
analog A2 statt GPIO 21), S09 (jetzt IN3/GPIO 21), S07 (Grenzen jetzt 1,48 V / 2,25 V statt 0,116 / 0,150 normiert).
→ Bitte in der Matrix-Version von Team QM nachziehen.

## 4. Netz und Datenvertrag (MQTT)

- Anlagennetz: TP-Link-WLAN „TP-Link_25F4“, je nach Router 192.168.0.0/24 oder 192.168.1.0/24 (am 01.12.2026: Pi 192.168.1.180).
  Adressen per DHCP – `START_ANLAGE.exe` bzw. `piverbindungtest1.bat` findet den Pi selbst; IP der Peakboard Box vor Ort prüfen.
- Broker: Mosquitto auf dem Pi, Port 1883, `allow_anonymous false` (Benutzer/Passwort von Prof. Kampker, nicht in den Unterlagen).
- Format A (für Peakboard, Text, retain): `sortieranlage/wert/zustand`, `zyklen`, `farbe_letzte`, `anzahl_weiss`, `anzahl_rot`,
  `anzahl_blau`, `fehler_aktiv`, `fehler_text`, `fehler_anzahl`, `modus`.
- Ereignis wie in den Kursfolien: `sortieranlage/event` → `{"event": "sorted"|"error", "color", "cycle_count", "timestamp", …}`.
- Vollständige Beschreibung: `peakboard/MQTT_Schnittstelle.md`.

## 5. Prüfungen und Nachweise

| Prüfung | Wie | Ergebnis |
|---|---|---|
| Selbsttest (Simulation) | `cd sortieranlage` · `python selbsttest.py` | **BESTANDEN** (01.12.2026): 3 Farben, 6 gemischt, Fehler „Band blockiert“, Fehler „unbekannte Farbe“, prellender Taster |
| Zähler-Test (Zählerstand nach Neustart, Protokoll, Reset per MQTT) | `python zaehler_test.py` | **BESTANDEN** (01.12.2026); Reset zusätzlich über den echten Broker auf dem Pi geprüft |
| Hardware-Ersatztest (Code ohne Hardware) | `python hardware_ersatztest.py` | **BESTANDEN** (01.12.2026, 20 Prüfpunkte inkl. Pin-Belegung v2, Aktorik-Sperre, Motorregister) |
| Pi-Einrichtung | `PI_EINRICHTEN.bat`, Bericht in `pi_berichte/` | BESTÄTIGT 03.11.2026 |
| MQTT mit Anmeldung | `laptop/mqtt_test_laptop.py` | BESTÄTIGT 03.11. und 10.11.2026 |
| Eingangstests an der Anlage | `io_monitor.py --csv …`, Messdateien in `pi_berichte/messungen_*` | 03.11., 10.11., 17.11., 24.11. – Sensoren erst nach Neuverkabelung (v2) gültig, **Wiederholung OFFEN** |
| Ausgänge einzeln | `ausgaenge_test.py`, `motor_test.py` | Kompressor, Band BESTÄTIGT; alle 3 Ventile BESTÄTIGT 01.12.2026 |
| Erster Live-Lauf (Hardware-Modus) | `main.py --modus hardware` | 24.11.2026: Band, Kompressor, Farbmessung, MQTT liefen; Fehlererkennung schaltete sicher ab (Sensoren damals noch fehlerhaft) |
| Sortierbetrieb mit 3 Farben (Testbetrieb) | `start_testbetrieb.sh`, Bericht `pi_berichte/testbetrieb_2026-12-01_befund.md` | **BESTÄTIGT 01.12.2026**: über 20 Klötze (weiß, rot, blau) mit gemessener Farbe richtig ausgeschleust; Weg zum Ventil nach Zeit, da Impulstaster defekt |
| Sortierbetrieb mit Impulstaster (Normalbetrieb) | Abnahmeszenario | **OFFEN** – Impulstaster liefert dauerhaft 9,17 V |
| Dauertest + Fehlerfall | Abnahmeszenario | **OFFEN** – geplant 15.12.2026 und 05.01.2027 |

## 6. Abnahmekriterien (Projektauftrag) und Stand

| Kriterium | Stand 01.12.2026 |
|---|---|
| Mehrere Sortierzyklen mit verschiedenen Farben | an der Anlage im Testbetrieb erfüllt (01.12.2026, > 20 Zyklen); mit Impulstaster OFFEN |
| Anzeige auf Peakboard | Board mit Testdaten erfüllt; mit echten Werten OFFEN |
| Mindestens ein Fehlerfall | in Simulation erfüllt (2 Fehlerfälle); an der Anlage am 24.11. „Band blockiert“ korrekt erkannt |
| Dokumentation befähigt ein anderes Team zum Starten | `DOKUMENTATION_Start_und_Reproduktion.md` (01.12.) – Probe durch ein fremdes Team OFFEN |

## 7. Bekannte offene Punkte und Risiken

| Punkt | Auswirkung | Maßnahme |
|---|---|---|
| Fehlerquittierung im Hardware-Modus fehlt (Entscheidung J7) | nach einer Störung muss das Programm neu gestartet werden | Entscheidung Taster/Laptop bis 08.12. (Hassan) |
| Impulstaster (A2) liefert dauerhaft 9,17 V | Normalbetrieb nicht möglich, Testbetrieb nach Zeit | Team Hardware prüft Anschluss; danach Impulse bis Ventil (5 / 15 / 26) kalibrieren |
| Ventil-Zeiten im Testbetrieb hängen vom Bandtempo ab | Klotz wird zu früh/spät ausgestoßen | im Startprogramm Menü 12 nachstellen (wirkt sofort) |
| Gelegentlich „Lichtschranke Auswurf nicht erreicht“ | Klotz hängt, Störung | Freifahren (Band kurz rückwärts) eingebaut; Mechanik prüfen |
| Mehrere Stromausfälle am Pi, eine Datei war beschädigt | SD-Karte evtl. angegriffen | festes Netzteil, sauber herunterfahren, Sicherung der SD-Karte |
| Netz/Router wechselt (192.168.0.x bzw. 192.168.1.x) | Pi/Box unter alter Adresse nicht erreichbar | Startprogramm findet den Pi selbst; Board-Datenquelle ggf. anpassen |
| Arbeit an der Anlage nur dienstags 16–18 Uhr | wenig Puffer bis 02.02.2027 | ein Ersatz-Dienstag (26.01.2027) |

## 8. Sicherheitsregeln (für jede Prüfung)

- 9-V-Aktoren nie direkt an den Pi, nur über die Platinen.
- Aktorik ist im Programm standardmäßig **gesperrt**; Freigabe nur bewusst pro Lauf (`SORTIER_HARDWARE_FREIGEGEBEN=ja`).
- Bei jedem Fehler schaltet das Programm Band, Ventile und Kompressor sofort aus.
- Zugangsdaten (Pi, MQTT, Peakboard Box) stehen in keinem Dokument und nicht auf GitHub.

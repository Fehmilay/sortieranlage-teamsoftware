# Erster Sortierbetrieb an der echten Anlage – 01.12.2026 (Befund, festgehalten auf Wunsch von Kubilay)

**Ergebnis:** Die Anlage sortiert im **Testbetrieb** weiße, rote und blaue Werkstücke mit **gemessener Farbe** und schleust sie
am richtigen Ventil aus. Zwischen ca. 16:50 und 17:08 Uhr wurden über 20 Werkstücke vollständig sortiert (alle drei Farben).
Start: `cd ~/sortieranlage && bash start_testbetrieb.sh` (Beenden: Strg+C → alles aus).

## Eingestellter Stand (BESTÄTIGT an der Anlage)

| Punkt | Einstellung | Quelle |
|---|---|---|
| Pi | 192.168.1.180 (WLAN „TP-Link_25F4“), Code = Laptop (sha256 geprüft) | Messung |
| Band | **Motor B** (MB1/MB2), Richtung `MOTOR_VORWAERTS = False`, 100 % | Kubilay 16:48 – Pinbelegung v2 sagt Motor A, das stimmt an der Anlage NICHT |
| Band-Betrieb | läuft die ganze Zeit (`SORTIER_DAUERLAUF=BAND`) | Kubilay |
| Kompressor | AN erst an der 2. Lichtschranke (Auswurf, IN3), AUS nach dem Ventil | Kubilay |
| Ventile | **weiß = OUT2, rot = OUT1** (getauscht), blau = OUT3 | Kubilay |
| Zeit Lichtschranke Auswurf → Ventil | **weiß 3,9 s · rot 1,7 s · blau 6,7 s** (Stand 17:37; um 17:21 gesichert mit blau 6,0 s) | schrittweise an der Anlage eingestellt (blau 6,8 → 6,7 → 6,5 → 6,0 → 6,5 → 6,7 s). Steht in `ventil_zeiten.txt` und wird **im laufenden Programm** nachgelesen – zum Nachstellen kein Neustart mehr nötig |
| Wartezeit bis Lichtschranke Auswurf | **16 s**, mit **Freifahren** (nach 11 s und 13,5 s je 0,5 s rückwärts) | neu ~17:15 – vorher 10 s, Fahrzeit meist 8,5–9,8 s → viele Fehlabbrüche |
| Ventil-Puls | 0,5 s, Kompressor-Vorlauf mind. 1,0 s | config.py |
| Lichtschranke Farbsensor | IN2 (GPIO 20), 1 = frei | funktioniert |
| Lichtschranke Auswurf | IN3 (GPIO 21), 1 = frei | funktioniert |
| Farbsensor | A1; gemessen weiß ≈ 1,0–1,1 V, rot ≈ 1,9 V, blau ≈ 2,6 V → Grenzen 1,48 / 2,25 V passen | Log |
| Fehler | werden nach 5 s automatisch quittiert (`SORTIER_AUTO_QUITTIEREN=5`) | Testbetrieb |
| MQTT | Werte gehen an den Broker auf dem Pi (Peakboard) | Log |

## Noch offen (für den Normalbetrieb)

1. **Impulstaster (A2)** liefert dauerhaft 9,17 V – deshalb wird er im Testbetrieb ignoriert und der Weg nach **Zeit** gemessen.
   Team Hardware: Anschluss prüfen (Schließer, Wechsel 9 V ↔ 0 V beim Drehen). Danach Impulse statt Zeiten einstellen.
2. **Gelegentlich `timeout_auswurf`**: Werkstück erreicht die Lichtschranke Auswurf nicht innerhalb von 10 s (hängt es fest?).
3. **Pinbelegung v2 korrigieren**: Band hängt an Motor B, Ventile weiß/rot getauscht – Team Hardware informieren.
4. Testbetrieb-Schalter sind nur für den Test; Abnahme sollte mit funktionierendem Impulstaster laufen.
5. Neustart des Programms unterbricht ein Werkstück, das gerade unterwegs ist – nur im Zustand BEREIT neu starten.

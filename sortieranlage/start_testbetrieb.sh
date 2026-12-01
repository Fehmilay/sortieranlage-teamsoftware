#!/bin/bash
# Startet die Sortieranlage im TESTBETRIEB - genau so, wie er am 01.12.2026 an der Anlage funktioniert hat
# (Kubilay: "halte das jetzt genau so fest").
#
#   Auf dem Pi:   cd ~/sortieranlage && bash start_testbetrieb.sh
#   Vom Laptop:   ssh -t -i C:\Users\apc-fehmikubi\.ssh\id_ed25519_hsnrpi admin@192.168.1.180 "cd ~/sortieranlage && bash start_testbetrieb.sh"
#   Beenden:      Strg+C  (danach ist ALLES aus: Band, Kompressor, Ventile)
#
# Was eingestellt ist (Details in config.py):
#   - Band (Motor B, MB1/MB2) laeuft die ganze Zeit                       SORTIER_DAUERLAUF=BAND
#   - Kompressor geht erst an der 2. Lichtschranke (Auswurf) an          (normaler Ablauf)
#   - Impulstaster wird ignoriert (lieferte dauerhaft 9,17 V),
#     Ventil schaltet nach Zeit: weiss 3,9 s / rot 1,7 s / blau 6,0 s     SORTIER_OHNE_IMPULS=ja, ventil_zeiten.txt
#     (ventil_zeiten.txt wird im laufenden Betrieb nachgelesen - Zeiten aendern ohne Neustart)
#   - Werkstueck haengt: nach 11 s und 13,5 s je 0,5 s rueckwaerts (Freifahren), Fehler erst nach 16 s
#   - Farbsensor misst (weiss < 1,48 V <= rot < 2,25 V <= blau)
#   - Ventile: weiss = OUT2, rot = OUT1, blau = OUT3 (weiss/rot getauscht)
#   - Fehler werden nach 5 s automatisch quittiert, Programm laeuft endlos   SORTIER_AUTO_QUITTIEREN=5
#   - Werte gehen per MQTT an die Peakboard Box (Broker auf dem Pi)
cd "$(dirname "$0")"
SORTIER_HARDWARE_FREIGEGEBEN=ja \
SORTIER_OHNE_IMPULS=ja \
SORTIER_AUTO_QUITTIEREN=5 \
SORTIER_DAUERLAUF=BAND \
exec python3 main.py --modus hardware "$@"

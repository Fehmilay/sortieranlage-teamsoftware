"""Einzeltest Relais (Kompressor O8): schaltet das Relais GENAU EINMAL für 1 Sekunde ein, danach alles AUS.

Auf dem Pi:  python3 relais_test.py
Vorher: io_monitor.py / ausgaenge_aus.py beenden (sonst "GPIO busy"). Niemand an Band oder Ventilen.
Erwartung: Relais klickt hörbar zweimal (an/aus), LED am HAT leuchtet 1 s. Mit 9 V läuft der Kompressor kurz.
"""
import sys
import time

from hat_mini import lade_hat


def main():
    dauer = 1.0
    hat = lade_hat()
    for k in ("one", "two", "three"):          # Ventile sicher AUS
        getattr(hat.output, k).off()
    rel = hat.relay.one
    try:
        print("Relais EIN für", dauer, "s ...", flush=True)
        rel.on()
        time.sleep(dauer)
    finally:
        rel.off()
        print("Relais AUS. Test beendet.", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

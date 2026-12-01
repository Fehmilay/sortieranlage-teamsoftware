"""Einzeltest Förderband-Motor M1 (Waveshare Motor Driver HAT, Motor A): läuft kurz und stoppt sicher.

Auf dem Pi:  python3 motor_test.py                       # 2 s vorwärts, Geschwindigkeit aus config.py
             python3 motor_test.py --dauer 3 --rueckwaerts --tempo 60
Niemand an Band, Zahnrädern oder Ventilen. Am Ende (auch bei Fehler/Strg+C) ist der Motor AUS.
Läuft das Band falsch herum: config.MOTOR_VORWAERTS umstellen.
"""
import argparse
import sys
import time

import config
from motor_hat import MotorHat


def main():
    p = argparse.ArgumentParser(description="Motor M1 kurz laufen lassen")
    p.add_argument("--dauer", type=float, default=2.0, help="Laufzeit in s (max. 60)")
    p.add_argument("--tempo", type=int, default=config.MOTOR_GESCHWINDIGKEIT, help="Geschwindigkeit in %% (10..100)")
    p.add_argument("--rueckwaerts", action="store_true", help="andere Drehrichtung")
    p.add_argument("--motor", choices=["A", "B"], nargs="+", default=[config.AUSGAENGE["BAND"]["kanal"][1]],
                   help="Motorausgang/-ausgänge am HAT (A = MA1/MA2, B = MB1/MB2); 'A B' = beide gleichzeitig")
    a = p.parse_args()
    dauer = max(0.2, min(a.dauer, 60.0))
    config.MOTOR_GESCHWINDIGKEIT = max(10, min(a.tempo, 100))
    if a.rueckwaerts:
        config.MOTOR_VORWAERTS = not config.MOTOR_VORWAERTS

    motoren = [MotorHat(n) for n in dict.fromkeys(a.motor)]
    namen = "+".join(dict.fromkeys(a.motor))
    try:
        richtung = "vorwärts" if config.MOTOR_VORWAERTS else "rückwärts"
        print(f"{time.strftime('%H:%M:%S')}  Motor {namen} EIN ({richtung}, {config.MOTOR_GESCHWINDIGKEIT} %) für {dauer} s ...", flush=True)
        for m in motoren:
            m.an()
        time.sleep(dauer)
    finally:
        for m in motoren:
            m.stopp()
        print(f"{time.strftime('%H:%M:%S')}  Motor {namen} AUS. Test beendet.", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())

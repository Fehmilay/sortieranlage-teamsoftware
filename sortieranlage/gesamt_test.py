"""Gesamt-Durchlauf aller Aktoren (OHNE Sensoren, feste Zeiten) – zum Vorführen/Prüfen der Verkabelung.

Ablauf: Kompressor (Relais) AN -> 3 s Druck aufbauen -> Band (Motor) läuft -> Band stopp
        -> Ventil weiß, rot, blau nacheinander -> Kompressor AUS.
Auf dem Pi:  python3 gesamt_test.py [--motor A|B] [--band 5] [--ventil 1] [--pause 2]
Vorher io_monitor.py beenden. Niemand an Band/Ventilen. Am Ende (auch bei Fehler/Strg+C) ist ALLES AUS.
Das ist KEIN Sortierzyklus – dafür müssen erst die Sensoren (Lichtschranken, Farbsensor) funktionieren.
"""
import argparse
import os
import sys
import time

import config
from hat_mini import lade_hat
from motor_hat import MotorHat


def log(text):
    print(f"{time.strftime('%H:%M:%S')}  {text}", flush=True)


def main():
    p = argparse.ArgumentParser(description="Alle Aktoren nacheinander")
    p.add_argument("--motor", choices=["A", "B"], default="B", help="Motorausgang am HAT (Test 17.11.: Band an B)")
    p.add_argument("--band", type=float, default=5.0, help="Bandlaufzeit in s (max. 10)")
    p.add_argument("--ventil", type=float, default=1.0, help="Ventil-Einschaltzeit in s (max. 3)")
    p.add_argument("--pause", type=float, default=2.0, help="Pause zwischen den Schritten in s (max. 10)")
    a = p.parse_args()
    band = max(0.5, min(a.band, 10.0))
    ventil = max(0.2, min(a.ventil, 3.0))
    pause = max(0.5, min(a.pause, 10.0))

    hat = lade_hat()
    relais = hat.relay.one
    ventile = [("Ventil weiß (O5)", hat.output.one), ("Ventil rot (O6)", hat.output.two), ("Ventil blau (O7)", hat.output.three)]
    motor = MotorHat(a.motor)

    def alles_aus():
        motor.stopp()
        for _, v in ventile:
            v.off()
        relais.off()

    alles_aus()
    try:
        log("Kompressor AN, 3 s Druck aufbauen ...")
        relais.on()
        time.sleep(3.0)
        log(f"Band (Motor {a.motor}) AN für {band} s ...")
        motor.an()
        time.sleep(band)
        motor.stopp()
        log("Band AUS")
        for name, v in ventile:
            time.sleep(pause)
            log(f"{name} AN für {ventil} s ...")
            v.on()
            time.sleep(ventil)
            v.off()
            log(f"{name} AUS")
        time.sleep(1.0)
    finally:
        alles_aus()
        log("Kompressor AUS – alles AUS. Durchlauf beendet.")
    sys.stdout.flush()
    os._exit(0)   # vermeidet die harmlose Absturzmeldung der GPIO-Bibliothek beim Beenden


if __name__ == "__main__":
    main()

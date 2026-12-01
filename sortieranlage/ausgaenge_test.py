"""Einzeltest der Ausgänge: Relais (O8 Kompressor) und die drei Ventil-Ausgänge (O5/O6/O7) NACHEINANDER kurz einschalten.

Auf dem Pi:  python3 ausgaenge_test.py            # Relais 1 s, dann Ausgang 1, 2, 3 je 0,5 s (2 s Pause dazwischen)
             python3 ausgaenge_test.py --nur relais|1|2|3
Vorher: io_monitor.py / ausgaenge_aus.py beenden (sonst "GPIO busy"). Niemand an Band oder Ventilen.
Zu jeder Zeit ist höchstens EIN Ausgang an; am Ende (auch bei Fehler/Strg+C) ist alles AUS.
Erwartung: Relais klickt, LEDs am HAT leuchten nacheinander; mit 9 V + Druckluft: Kompressor läuft kurz, Ventile zischen.
"""
import argparse
import os
import sys
import time

from hat_mini import lade_hat

NAMEN = {"relais": "Relais (O8 Kompressor)", "1": "Ausgang 1 (O5 Ventil weiß)",
         "2": "Ausgang 2 (O6 Ventil rot)", "3": "Ausgang 3 (O7 Ventil blau)"}


def main():
    p = argparse.ArgumentParser(description="Ausgänge einzeln kurz schalten")
    p.add_argument("--nur", choices=list(NAMEN), nargs="+", help="nur diese Ausgänge testen (in dieser Reihenfolge)")
    p.add_argument("--dauer", type=float, help="Einschaltdauer in s für alle Ausgänge (max. 5 s)")
    p.add_argument("--relais-an", action="store_true",
                   help="Relais (Kompressor) während des ganzen Tests AN lassen, 3 s Vorlauf für den Druck, am Ende AUS")
    p.add_argument("--pause", type=float, default=2.0, help="Pause zwischen den Ausgängen in s (max. 15)")
    a = p.parse_args()
    a.pause = max(0.5, min(a.pause, 15.0))
    if a.dauer is not None and not 0 < a.dauer <= 5:
        p.error("--dauer muss zwischen 0 und 5 s liegen")

    hat = lade_hat()
    kanal = {"relais": hat.relay.one, "1": hat.output.one, "2": hat.output.two, "3": hat.output.three}
    dauer = {"relais": 1.0, "1": 0.5, "2": 0.5, "3": 0.5}
    if a.dauer:
        dauer = {n: a.dauer for n in dauer}
    alle = list(kanal.values())
    reihenfolge = a.nur or ["relais", "1", "2", "3"]

    def alles_aus():
        for k in alle:
            k.off()

    alles_aus()
    try:
        if a.relais_an:
            reihenfolge = [n for n in reihenfolge if n != "relais"]
            print(f"{time.strftime('%H:%M:%S')}  {NAMEN['relais']} EIN (bleibt an), 3 s Vorlauf ...", flush=True)
            kanal["relais"].on()
            time.sleep(3.0)
        for n in reihenfolge:
            print(f"{time.strftime('%H:%M:%S')}  {NAMEN[n]} EIN für {dauer[n]} s ...", flush=True)
            kanal[n].on()
            time.sleep(dauer[n])
            if not (a.relais_an and n == "relais"):
                kanal[n].off()
            print(f"{time.strftime('%H:%M:%S')}  {NAMEN[n]} AUS", flush=True)
            if n != reihenfolge[-1]:
                time.sleep(a.pause)
    finally:
        alles_aus()
        print("Alle Ausgänge AUS. Test beendet.", flush=True)
    sys.stdout.flush()
    os._exit(0)   # vermeidet die harmlose Absturzmeldung der GPIO-Bibliothek beim Beenden


if __name__ == "__main__":
    main()

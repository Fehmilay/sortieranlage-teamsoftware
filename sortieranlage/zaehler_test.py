"""Test ohne Hardware: Zählerstand überlebt einen Neustart, Protokoll wird geschrieben, Reset setzt auf 0,
Reset-Befehl per MQTT wird erkannt (retain-Nachrichten nicht). Aufruf: python3 zaehler_test.py (Exitcode 0 = OK)"""
import os
import struct
import sys
import tempfile

import config
from inputs import SimEingaenge
from mqtt_client import MqttPublisher, _paket, _str
from outputs import SimAusgaenge
from process import Sortierprozess
from simulation import SimAnlage
from zaehler import Zaehlerstand

fehler = []


def pruefe(bedingung, text):
    print(("OK    " if bedingung else "FEHL  ") + text)
    if not bedingung:
        fehler.append(text)


def sortieren(farben, speicher):
    anlage = SimAnlage(farben)
    p = Sortierprozess(SimEingaenge(anlage), SimAusgaenge(anlage), speicher=speicher)
    jetzt = 0.0
    while (anlage.warteschlange or anlage.werkstueck is not None or p.zustand != "BEREIT") and jetzt < 300:
        jetzt += config.TAKT_S
        anlage.schritt(config.TAKT_S)
        p.schritt(jetzt)
    return p


def main():
    ordner = tempfile.mkdtemp()
    sp = Zaehlerstand(os.path.join(ordner, "zaehler.json"), os.path.join(ordner, "sortierlog.csv"))

    p1 = sortieren(["weiss", "rot", "blau"], sp)
    pruefe(p1.zyklen == 3, "Lauf 1: 3 Klötze sortiert")
    p2 = sortieren(["rot", "rot"], sp)                       # "Neustart": neues Programm, gleiche Datei
    pruefe(p2.zyklen == 5 and p2.anzahl == {"weiss": 1, "rot": 3, "blau": 1},
           f"Nach Neustart wird WEITERGEZÄHLT: {p2.zyklen} gesamt {p2.anzahl}")
    zeilen = open(sp.logdatei, encoding="utf-8").read().splitlines()
    sortiert = [z for z in zeilen if ";sortiert;" in z]
    pruefe(zeilen[0].startswith("zeit;ereignis") and len(sortiert) == 5,
           f"Protokoll sortierlog.csv: Kopfzeile + {len(sortiert)} Zeilen 'sortiert'")
    p2.zaehler_reset()
    pruefe(p2.zyklen == 0 and sum(p2.anzahl.values()) == 0, "Reset im laufenden Programm setzt auf 0")
    p3 = sortieren(["blau"], sp)
    pruefe(p3.zyklen == 1 and p3.anzahl["blau"] == 1, "Nach Reset + Neustart beginnt die Zählung bei 0")
    sp.zuruecksetzen()
    pruefe(sp.laden()["zyklen"] == 0, "main.py --zaehler-reset (ohne laufendes Programm) setzt die Datei auf 0")
    open(sp.datei, "w").write("kaputt{")
    pruefe(sortieren([], sp).zyklen == 0, "Beschädigte Zählerdatei -> Start bei 0 statt Absturz")
    pruefe(sortieren(["weiss"], None).zyklen == 1, "Simulation/Selbsttest ohne Speicher unverändert")

    pub = MqttPublisher(aktiv=False)
    topic = config.TOPICS["reset"]
    normal = _paket(0x30, _str(topic) + b"reset")
    gespeichert = _paket(0x31, _str(topic) + b"reset")      # retain-Flag
    pingresp = b"\xd0\x00"
    daten = pingresp + gespeichert + normal
    pub._empfangen(daten[:5])                                # Paket in Stücken (wie aus dem Netz)
    pub._empfangen(daten[5:])
    pruefe(pub.befehle() == [(topic, "reset")], "MQTT: Reset-Befehl erkannt, retain-Nachricht und PINGRESP ignoriert")
    pruefe(pub.befehle() == [], "MQTT: Befehl wird nur einmal geliefert")

    print("ZAEHLER-TEST", "BESTANDEN" if not fehler else "NICHT BESTANDEN")
    return 0 if not fehler else 1


if __name__ == "__main__":
    sys.exit(main())

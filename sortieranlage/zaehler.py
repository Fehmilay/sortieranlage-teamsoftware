"""Zählerstand dauerhaft speichern und jedes Ereignis protokollieren (nur Echtbetrieb).

- zaehler.json   : aktueller Stand (sortierte Klötze gesamt, je Farbe, Störungen, letzte Farbe).
                   Wird nach JEDEM Werkstück/Fehler gespeichert und beim Start wieder geladen ->
                   nach einem Neustart zählt die Anlage (und das Peakboard) WEITER statt bei 0 anzufangen.
- sortierlog.csv : eine Zeile je Ereignis (Start, sortiert, Fehler, Reset) – öffnet sich in Excel.
Auf 0 setzen nur bewusst: Peakboard-Knopf (MQTT-Topic <basis>/befehl/reset), Startmenü oder
python3 main.py --zaehler-reset.
Speichern ist so gebaut, dass ein Stromausfall die Datei nicht zerstört (erst Kopie schreiben, dann tauschen).
Fehler beim Schreiben halten die Steuerung NIE an – sie werden nur ins Log geschrieben.
"""
import csv
import json
import logging
import os
import time

import config

log = logging.getLogger("zaehler")

SPALTEN = ["zeit", "ereignis", "zyklus", "farbe", "messwert_v", "code", "text",
           "anzahl_weiss", "anzahl_rot", "anzahl_blau", "fehler_anzahl"]


def leerer_stand():
    return {"zyklen": 0, "anzahl": {f: 0 for f in config.FARBEN}, "fehler_anzahl": 0, "farbe_letzte": None}


class Zaehlerstand:
    def __init__(self, datei=None, logdatei=None):
        self.datei = datei or config.ZAEHLER_DATEI
        self.logdatei = logdatei or config.SORTIERLOG

    def laden(self):
        """Gespeicherten Stand lesen (None = noch keiner oder unlesbar)."""
        try:
            with open(self.datei, encoding="utf-8") as f:
                d = json.load(f)
            stand = leerer_stand()
            stand["zyklen"] = max(0, int(d.get("zyklen", 0)))
            stand["fehler_anzahl"] = max(0, int(d.get("fehler_anzahl", 0)))
            for farbe in config.FARBEN:
                stand["anzahl"][farbe] = max(0, int(d.get("anzahl", {}).get(farbe, 0)))
            if d.get("farbe_letzte") in config.FARBEN:
                stand["farbe_letzte"] = d["farbe_letzte"]
            return stand
        except FileNotFoundError:
            return None
        except (OSError, ValueError, TypeError, AttributeError) as e:
            log.warning("Zählerstand %s unlesbar (%s) – beginne bei 0", self.datei, e)
            return None

    def speichern(self, snap):
        d = {"zyklen": snap["zyklen"], "anzahl": dict(snap["anzahl"]), "fehler_anzahl": snap["fehler_anzahl"],
             "farbe_letzte": snap.get("farbe_letzte"), "gespeichert": time.strftime("%Y-%m-%d %H:%M:%S")}
        tmp = self.datei + ".tmp"
        try:
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, self.datei)
        except OSError as e:
            log.warning("Zählerstand konnte nicht gespeichert werden: %s", e)

    def protokoll(self, ereignis, snap, farbe=None, messwert=None, code=None, text=None):
        try:
            neu = not os.path.exists(self.logdatei)
            with open(self.logdatei, "a", newline="", encoding="utf-8") as f:
                w = csv.writer(f, delimiter=";")
                if neu:
                    w.writerow(SPALTEN)
                a = snap["anzahl"]
                volt = "" if messwert is None else ("%.2f" % (messwert * config.ANALOG_MAX_V)).replace(".", ",")
                w.writerow([time.strftime("%Y-%m-%d %H:%M:%S"), ereignis, snap["zyklen"], farbe or "", volt,
                            code or "", text or "", a.get("weiss", 0), a.get("rot", 0), a.get("blau", 0),
                            snap["fehler_anzahl"]])
        except OSError as e:
            log.warning("Protokoll %s nicht schreibbar: %s", self.logdatei, e)

    def zuruecksetzen(self, grund="reset"):
        """Stand auf 0 setzen (ohne laufendes Programm, z. B. main.py --zaehler-reset)."""
        stand = leerer_stand()
        self.speichern(stand)
        self.protokoll(grund, stand, text="Zähler auf 0 gesetzt")
        return stand

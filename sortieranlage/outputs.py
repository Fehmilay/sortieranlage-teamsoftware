"""Aktoren schalten. Einheitliche Schnittstelle: setze(name, an), alle_aus().

9-V-Aktoren werden NIE direkt an GPIOs geschaltet, sondern nur über HAT-Relais/-Ausgänge bzw.
den Motor Driver HAT.
"""
import logging

import config

log = logging.getLogger("outputs")
NAMEN = {1: "one", 2: "two", 3: "three"}     # Kanalnamen der automationhat-Bibliothek


class SimAusgaenge:
    def __init__(self, anlage):
        self.anlage = anlage
        self.zustand = {n: False for n in config.AUSGAENGE}

    def setze(self, name, an):
        if self.zustand[name] != an:
            log.debug("SIM %s (%s) -> %s", name, config.AUSGAENGE[name]["ft"], "AN" if an else "AUS")
        self.zustand[name] = an
        self.anlage.setze(name, an)

    def alle_aus(self):
        for n in self.zustand:
            self.setze(n, False)

    def band_umkehren(self, umgekehrt):
        log.debug("SIM BAND -> %s", "RUECKWAERTS (Freifahren)" if umgekehrt else "wieder VORWAERTS")


class HatAusgaenge:
    """Automation HAT (Mini) für Ventile/Kompressor, Waveshare Motor Driver HAT für das Band."""

    def __init__(self):
        if not config.HARDWARE_FREIGEGEBEN:
            raise RuntimeError("Aktorik gesperrt: config.HARDWARE_FREIGEGEBEN = False "
                               "(erst I/O-Liste und Verdrahtung bestätigen).")
        probleme = config.anschluss_pruefen()
        if probleme:
            raise RuntimeError("I/O-Zuordnung fehlerhaft: " + "; ".join(probleme))
        self.zustand = {n: False for n in config.AUSGAENGE}
        self.dauerlauf = set(config.DAUERLAUF)       # Testbetrieb: diese Ausgänge bleiben immer AN
        self.hat, self.motoren = None, {}
        for name, e in config.AUSGAENGE.items():
            art, nr = e["kanal"]
            if art == "motor":
                from motor_hat import MotorHat
                self.motoren[name] = MotorHat(nr)
            elif self.hat is None:
                from hat_mini import lade_hat   # Pimoroni-Bibliothek oder eingebauter Treiber
                self.hat = lade_hat()
        self.alle_aus()
        if self.dauerlauf:
            log.warning("Testbetrieb DAUERLAUF: %s bleiben AN, bis das Programm endet", ", ".join(sorted(self.dauerlauf)))

    def setze(self, name, an):
        if name in self.dauerlauf:
            an = True
        art, nr = config.AUSGAENGE[name]["kanal"]
        if art == "motor":
            m = self.motoren[name]
            m.an() if an else m.stopp()
        else:
            k = getattr({"relay": self.hat.relay, "output": self.hat.output}[art], NAMEN[nr])
            k.on() if an else k.off()
        if self.zustand.get(name) != an:
            log.info("HW %s (%s) -> %s", name, config.AUSGAENGE[name]["ft"], "AN" if an else "AUS")
        self.zustand[name] = an

    def alle_aus(self):
        for n in config.AUSGAENGE:
            try:
                self.setze(n, False)
            except Exception:  # beim Not-Aus nie abbrechen
                log.exception("Abschalten von %s fehlgeschlagen", n)

    def band_umkehren(self, umgekehrt):
        """Freifahren: Band kurz andersherum (True) bzw. wieder normal vorwärts (False). Gilt auch im Dauerlauf."""
        m = self.motoren.get("BAND")
        if m is None:
            return
        m.an(umgekehrt=umgekehrt)
        self.zustand["BAND"] = True
        log.info("HW BAND (M1) -> %s", "RUECKWAERTS (Freifahren)" if umgekehrt else "wieder VORWAERTS")

    def ende(self):
        """Programmende: wirklich ALLES aus – auch die Dauerlauf-Ausgänge."""
        self.dauerlauf = set()
        self.alle_aus()

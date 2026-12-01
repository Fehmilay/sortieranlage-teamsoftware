"""Zentrale Konfiguration der Sortierstrecke (I/O-Zuordnung, Schwellwerte, Timeouts, MQTT).

Status-Konvention: BESTÄTIGT (belegt) · VORSCHLAG (Team-Entwurf) · OFFEN (unbekannt).
Keine Zugangsdaten in dieser Datei.
"""
import os

# --- Betriebsart --------------------------------------------------------------
# "sim"      = Simulation ohne Hardware (Standard, immer gefahrlos)
# "hardware" = echte Ein-/Ausgänge über Pimoroni Automation HAT
MODUS = os.environ.get("SORTIER_MODUS", "sim")

# Sperre für Aktorik: erst auf True setzen, wenn I/O-Liste und Verdrahtung vom
# Hardware-Team bestätigt und die Kanäle unten eingetragen sind (CLAUDE.md-Regel).
HARDWARE_FREIGEGEBEN = False
# Einmalige Freigabe für einen Live-Lauf, ohne diese Datei zu ändern: SORTIER_HARDWARE_FREIGEGEBEN=ja python3 main.py --modus hardware
# (24.11.2026: erster Live-Lauf auf ausdrücklichen Wunsch von Kubilay; Standard bleibt gesperrt.)
if os.environ.get("SORTIER_HARDWARE_FREIGEGEBEN") == "ja":
    HARDWARE_FREIGEGEBEN = True

# --- Hardware (laut Bestellliste 15.10.2026) -------------------------------------
# Pimoroni Automation HAT MINI: 3 digitale Eingänge, 3 Analogeingänge (0–24 V), 3 Schaltausgänge
# (sinking, bis 500 mA), 1 Relais. Förderband-Motor über Waveshare Motor Driver HAT (I2C).
HAT_TYP = "mini"              # "mini" = 1 Relais, "voll" = Automation HAT PIM213 mit 3 Relais
# Eingebauter Treiber (hat_mini.py), falls die Pimoroni-Bibliothek fehlt. BCM-Pins laut Pimoroni-Bibliothek:
# BESTÄTIGT durch Team Hardware (GPIO-Schnittstellen.pdf, 20.10.2026: GPIO 26/20/21 Eingänge, 5/12/6 Ausgänge,
# 16 Relais) – am Testtag mit io_monitor.py prüfen (T1).
HAT_PINS = {"input": (26, 20, 21), "output": (5, 12, 6), "relay": (16,)}
ADS1015_ADRESSE = 0x48        # Analog-Digital-Wandler auf dem HAT
ANALOG_EINGANG_MAX_V = 25.85  # Messbereich der Analogeingänge (Spannungsteiler auf dem HAT)

# --- I/O-Zuordnung ------------------------------------------------------------
# Signale der Sortierstrecke: BESTÄTIGT (9V-Handbuch, Belegungsplan).
# Klemme am HAT: BESTÄTIGT durch Team Hardware (quellen/GPIO-Schnittstellen_TeamHardware_2026-10-20.pdf) –
# deckt sich mit unserem Vorschlag vom 15.10.; das Hardware-Team
# bestätigt oder ändert ihn beim Anschließen; Kontrolle am Testtag mit io_monitor.py (Aufgabe T1).
# Mögliche Werte: ("input", 1..3), ("analog", 1..3), ("output", 1..3), ("relay", 1 bzw. 1..3), ("motor", "A")
# NEU 01.12.2026 – BESTÄTIGT durch Team Hardware nach Neuverkabelung (quellen/GPIO-Schnittstellenuebersicht_v2_TeamHardware_2026-12-01.pdf):
#   IN1 wird NICHT mehr benutzt. Lichtschranke Farbsensor = IN2 (GPIO 20), Lichtschranke Auswurf = IN3 (GPIO 21),
#   Impulstaster = ANALOG A2 (Schwelle > 4,0 V = Impuls), Farbsensor = A1, Band = Motor A (MA1/MA2).
#   Ventile OUT1–3 + Kompressor-Relais unverändert; alle 3 Ventile laufen (Kubilay, 01.12.).
EINGAENGE = {
    "LS_FARBE":   {"ft": "I1", "text": "Lichtschranke vor Farbsensor",  "kanal": ("input", 2)},
    "LS_AUSWURF": {"ft": "I3", "text": "Lichtschranke Auswurf",         "kanal": ("input", 3)},
    "IMPULS":     {"ft": "C1", "text": "Impulstaster Förderband",       "kanal": ("analog", 2)},  # analog, siehe IMPULS_SCHWELLE_V
    "FARBSENSOR": {"ft": "I2", "text": "Farbsensor (analog)",           "kanal": ("analog", 1)},
}
AUSGAENGE = {
    "BAND":         {"ft": "M1", "text": "Förderband-Motor",    "kanal": ("motor", "B")},  # BESTÄTIGT 01.12. 16:48 (Kubilay, Test an der Anlage): Band läuft an MB1/MB2 – NICHT an A wie in Pinbelegung v2
    "VENTIL_WEISS": {"ft": "O5", "text": "Ventil Auswurf weiß", "kanal": ("output", 2)},  # 01.12. 16:5x: weiß/rot getauscht (Kubilay, Test an der Anlage)
    "VENTIL_ROT":   {"ft": "O6", "text": "Ventil Auswurf rot",  "kanal": ("output", 1)},  # 01.12. 16:5x: weiß/rot getauscht (Kubilay, Test an der Anlage)
    "VENTIL_BLAU":  {"ft": "O7", "text": "Ventil Auswurf blau", "kanal": ("output", 3)},  # BESTÄTIGT 01.12.: läuft
    "KOMPRESSOR":   {"ft": "O8", "text": "Kompressor",          "kanal": ("relay", 1)},  # Relais: höherer Strom
}
# Digitale Signale, die an einem ANALOG-Eingang hängen: Spannung über der Schwelle = 1 (BESTÄTIGT Team Hardware 01.12.).
IMPULS_SCHWELLE_V = 4.0
ANALOG_ALS_DIGITAL = {"IMPULS": IMPULS_SCHWELLE_V}

# Waveshare Motor Driver HAT (PCA9685 + TB6612FNG). 17./24.11. lief das Band an Motor B; nach der Neuverkabelung
# (v2, 01.12.) hängt es laut Team Hardware an MA1/MA2 = Motor A (PWMA Kanal 0, AIN1 Kanal 1, AIN2 Kanal 2).
# Drehrichtung: am 24.11. an Motor B musste MOTOR_VORWAERTS = False sein. Nach dem Umklemmen OFFEN – beim ersten
# Start prüfen; läuft das Band falsch herum, hier auf True stellen (oder MA1/MA2 tauschen). Geschwindigkeit OFFEN (T5).
MOTOR_I2C_BUS = 1
MOTOR_I2C_ADRESSE = 0x40
MOTOR_KANAELE = {"A": {"pwm": 0, "in1": 1, "in2": 2}, "B": {"pwm": 5, "in1": 3, "in2": 4}}
MOTOR_VORWAERTS = False       # BESTÄTIGT 24.11. + 01.12.: an Motor B so richtig herum
MOTOR_GESCHWINDIGKEIT = 100   # Prozent
# Lichtschranke aktiv = unterbrochen. Pegel am HAT BESTÄTIGT (Team Hardware 20.10.): 1 = Lichtstrahl frei, 0 = unterbrochen.
# Optional vorhanden: 0,96-Zoll-LCD des Automation HAT Mini (ST7735, SPI) – Team Hardware schlägt eine Live-Anzeige
# von Farbwert + Status vor (noch nicht umgesetzt).
LS_INVERTIERT = True

# --- Farberkennung -------------------------------------------------------------
# BESTÄTIGT 01.12.2026 (Hardware-Test Team Hardware, A1): weiß ≈ 1,00 V, rot ≈ 1,95 V, blau ≈ 2,55 V;
# empfohlene Grenzen für den kleinsten Wert der Durchfahrt: 1,48 V (weiß/rot) und 2,25 V (rot/blau).
# Normiert: Messwert = Spannung / ANALOG_MAX_V (10 V) -> Grenzen 0,148 und 0,225.
# (Vorher Startwerte aus dem ROBO-Pro-Original: 0,116 / 0,150.)
# Messwert außerhalb aller Bereiche = keine Farbe erkannt -> Fehler "unbekannte_farbe".
FARB_BEREICHE = {
    "weiss": (0.000, 0.148),
    "rot":   (0.148, 0.225),
    "blau":  (0.225, 0.950),
}
# Messrichtung: "min" = kleinster Wert der Durchfahrt zählt (so macht es auch das Original-Programm).
FARB_MESSUNG = "min"
FARBEN = ["weiss", "rot", "blau"]
# Normierung Analogeingang: Messwert = Spannung / ANALOG_MAX_V (Messbereich des TXT: 0–10 V).
ANALOG_MAX_V = 10.0
VENTIL_JE_FARBE = {"weiss": "VENTIL_WEISS", "rot": "VENTIL_ROT", "blau": "VENTIL_BLAU"}

# Impulse ab Lichtschranke Auswurf bis Ventil – aus dem Original-ROBO-Pro-Programm (Zähler C1,
# Drücken UND Loslassen zählen). VORSCHLAG – am Testtag prüfen (Aufgabe T5).
IMPULSE_BIS_VENTIL = {"weiss": 5, "rot": 15, "blau": 26}

# Impulstaster C1 (mechanisch): Entprellung – ein neuer Pegel zählt erst, wenn er so oft
# hintereinander gelesen wurde (2 x TAKT_S = 20 ms). Welche Flanken zählen: OFFEN (nach dem Testing):
# "beide" = jedes Drücken UND Loslassen zählt, "steigend" = nur Drücken zählt.
IMPULS_STABIL_ABTASTUNGEN = 2
IMPULS_ZAEHLT = "beide"

# --- Zeiten / Timeouts (VORSCHLAG) ----------------------------------------------
TAKT_S = 0.01                 # Abtastzeit der Hauptschleife (Simulation)
# An der echten Anlage kürzer: der Impulstaster hängt am Analogeingang (jede Messung ~2 ms über I2C), Team Hardware
# rät, die Schleife nicht unnötig zu bremsen, damit keine Zahnrad-Impulse verloren gehen (01.12.2026).
HW_TAKT_S = 0.002

# --- Testbetrieb an der Anlage (01.12.2026, Wunsch Kubilay: „laufen lassen, nicht stoppen“) ---------------
# SORTIER_OHNE_IMPULS=ja      -> Impulstaster wird ignoriert (er lieferte am 01.12. dauerhaft 9,17 V):
#                                kein Fehler „band_blockiert“, Weg bis zum Ventil nach ZEIT statt nach Impulsen
#                                (IMPULS_ERSATZ_S je Impuls – VORSCHLAG/OFFEN, Auswurfstelle kann daneben liegen).
#                                Sicherheit bleibt: TIMEOUT_BIS_AUSWURF_S stoppt das Band, wenn I3 nie erreicht wird.
# SORTIER_AUTO_QUITTIEREN=5   -> Fehler nach 5 s automatisch quittieren, Programm läuft endlos weiter.
IMPULS_UEBERWACHUNG = os.environ.get("SORTIER_OHNE_IMPULS") != "ja"
IMPULS_ERSATZ_S = 0.1
# Testbetrieb ohne Impulstaster: Zeit von Lichtschranke Auswurf (I3) bis zum Ventil je Farbe (überschreibt IMPULS_ERSATZ_S).
# BESTÄTIGT 01.12.2026 ~17:08 an der Anlage (Kubilay: „genau so festhalten“) – Band an Motor B, volle Geschwindigkeit,
# Band läuft dauerhaft (SORTIER_DAUERLAUF=BAND). Ändert sich Band/Geschwindigkeit, neu einstellen.
# Anpassbar ohne Code: SORTIER_ZEIT_BIS_VENTIL="weiss=3.9,rot=1.7,blau=6.8"
ZEIT_BIS_VENTIL_S = {"weiss": 3.9, "rot": 1.7, "blau": 6.7}   # blau 6,8 -> 6,7 -> 6,5 -> 6,0 -> 6,5 -> 6,7 s (Kubilay, 01.12. ~17:37)
for _p in os.environ.get("SORTIER_ZEIT_BIS_VENTIL", "").split(","):
    if "=" in _p:
        _f, _w = _p.split("=", 1)
        ZEIT_BIS_VENTIL_S[_f.strip()] = float(_w)
# Im LAUFENDEN Betrieb nachstellen ohne Neustart (01.12.): Datei ventil_zeiten.txt neben config.py, Zeilen wie
# "blau=6.5". Wird vor jedem Ausschleusen neu gelesen, wenn sie sich geändert hat; Fehler in der Datei -> Werte bleiben.
VENTIL_ZEITEN_DATEI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ventil_zeiten.txt")
_vz_stand = None


def zeit_bis_ventil(farbe):
    """Zeit Lichtschranke Auswurf -> Ventil für diese Farbe; liest ventil_zeiten.txt nach, falls geändert."""
    global _vz_stand
    try:
        stand = os.path.getmtime(VENTIL_ZEITEN_DATEI)
        if stand != _vz_stand:
            neu = dict(ZEIT_BIS_VENTIL_S)
            with open(VENTIL_ZEITEN_DATEI, encoding="utf-8") as f:
                for z in f:
                    z = z.split("#", 1)[0].strip()
                    if "=" in z:
                        k, w = z.split("=", 1)
                        neu[k.strip().lower().replace("ß", "ss")] = float(w.strip().replace(",", "."))
            ZEIT_BIS_VENTIL_S.update(neu)
            _vz_stand = stand
    except (OSError, ValueError):
        pass
    return ZEIT_BIS_VENTIL_S.get(farbe)
AUTO_QUITTIEREN_S = float(os.environ.get("SORTIER_AUTO_QUITTIEREN", "0") or 0)
# SORTIER_DAUERLAUF=ja (oder z. B. "BAND")  -> Band und Kompressor bleiben während des ganzen Programms AN
#                                              (Wunsch Kubilay 01.12.); erst beim Programmende geht alles aus.
# SORTIER_OHNE_FARBE=reihum (oder weiss/rot/blau) -> Farbsensor ignorieren (lieferte am 01.12. dauerhaft 2,79 V):
#                                                    Farbe reihum weiß→rot→blau bzw. immer die angegebene Farbe.
OHNE_FARBE = os.environ.get("SORTIER_OHNE_FARBE", "").strip().lower()
_dl = os.environ.get("SORTIER_DAUERLAUF", "").strip()
DAUERLAUF = ("BAND", "KOMPRESSOR") if _dl == "ja" else tuple(x.strip() for x in _dl.split(",") if x.strip())
KOMPRESSOR_VORLAUF_S = 1.0    # Druckaufbau vor dem Ausschleusen
VENTIL_PULS_S = 0.5           # Ventil-Öffnungszeit (wie im Original-ROBO-Pro-Programm)
TIMEOUT_BIS_AUSWURF_S = 16.0  # Farbsensor -> Lichtschranke Auswurf. 01.12.: Fahrzeit an der Anlage meist 8,5–9,8 s,
#                               mit 10 s brach die Software viele Läufe zu früh ab (19 „Hänger“ bei 36 Ankünften).
# Freifahren (01.12., Wunsch Kubilay: Band bleibt hin und wieder hängen): kommt das Werkstück nach FREIFAHREN_AB_S
# nicht an der Auswurf-Lichtschranke an, läuft das Band FREIFAHREN_RUECK_S rückwärts und dann wieder vorwärts –
# bis zu FREIFAHREN_VERSUCHE mal im Abstand FREIFAHREN_ABSTAND_S. Erst danach (TIMEOUT_BIS_AUSWURF_S) Fehler.
FREIFAHREN_AB_S = 11.0
FREIFAHREN_ABSTAND_S = 2.5
FREIFAHREN_RUECK_S = 0.5
FREIFAHREN_VERSUCHE = 2
TIMEOUT_IMPULS_S = 2.0        # kein Impuls trotz laufendem Band = Band blockiert
TIMEOUT_LEERLAUF_S = 30.0     # nach so langer Zeit ohne Werkstück: Status "bereit"

# --- MQTT (Topics VORSCHLAG, noch im Team abzustimmen) ----------------------------
MQTT_HOST = os.environ.get("SORTIER_MQTT_HOST", "localhost")  # Broker auf dem Pi (VORSCHLAG)
MQTT_PORT = int(os.environ.get("SORTIER_MQTT_PORT", "1883"))
MQTT_CLIENT_ID = "sortieranlage-pi"
MQTT_PUFFER = 1000            # max. wartende Nachrichten, wenn der Broker nicht erreichbar ist
TOPIC_BASIS = os.environ.get("SORTIER_TOPIC_BASIS", "sortieranlage")
# Broker-Anmeldung (Mosquitto auf dem Pi verlangt Benutzer/Passwort, BESTÄTIGT 16.10.2026).
# Zugangsdaten stehen NIE im Projektordner: Umgebungsvariablen SORTIER_MQTT_USER / SORTIER_MQTT_PASS
# oder Datei auf dem Pi (Zeile 1 Benutzer, Zeile 2 Passwort, nur für den Besitzer lesbar; legt PI_EINRICHTEN an).
MQTT_ZUGANG_DATEI = os.environ.get("SORTIER_MQTT_ZUGANG", os.path.expanduser("~/.sortieranlage_mqtt"))


def mqtt_zugang():
    """(benutzer, passwort) oder (None, None) für anonyme Verbindung."""
    benutzer, passwort = os.environ.get("SORTIER_MQTT_USER"), os.environ.get("SORTIER_MQTT_PASS")
    if not benutzer:
        try:
            with open(MQTT_ZUGANG_DATEI, encoding="utf-8") as f:
                zeilen = [z.strip() for z in f.read().splitlines() if z.strip()]
            benutzer = zeilen[0] if zeilen else None
            passwort = zeilen[1] if len(zeilen) > 1 else None
        except OSError:
            pass
    if not benutzer:                     # Laptop: .env im Projektordner (Testaufbau, siehe .env)
        try:
            with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, ".env"), encoding="utf-8") as f:
                werte = dict(z.split("=", 1) for z in (z.strip() for z in f) if "=" in z and not z.startswith("#"))
            benutzer, passwort = werte.get("SORTIER_MQTT_USER", "").strip(), werte.get("SORTIER_MQTT_PASS", "").strip()
        except OSError:
            pass
    return (benutzer or None), (passwort if benutzer else None)


def topics_setzen(basis):
    """JSON-Topics (VORSCHLAG Anhang 7 / peakboard/MQTT_Schnittstelle.md) + einfache Einzelwerte für Peakboard."""
    global TOPIC_BASIS, TOPICS
    TOPIC_BASIS = basis
    TOPICS = {
        "status":       basis + "/status",
        "zyklen":       basis + "/zyklen",
        "farbe_letzte": basis + "/farbe/letzte",
        "farbe_anzahl": basis + "/farbe/anzahl",
        "fehler":       basis + "/fehler",
        "wert":         basis + "/wert/",      # + Name, z. B. sortieranlage/wert/zyklen = "12" (ohne JSON)
        "event":        basis + "/event",      # Ereignis wie im Kursbeispiel (Moodle-Folien „HSNR MQTT Raspberry Peakboard“)
        "reset":        basis + "/befehl/reset",  # EINGANG: Peakboard-Knopf „Reset“ -> alle Zähler auf 0 (ohne retain senden)
    }


topics_setzen(TOPIC_BASIS)

LOGDATEI = os.environ.get("SORTIER_LOG", "log.txt")
# Echtbetrieb: Zählerstand übersteht einen Neustart (nur Reset setzt auf 0) + Protokoll jedes Werkstücks (01.12.2026, Kubilay).
_ORDNER = os.path.dirname(os.path.abspath(__file__))
ZAEHLER_DATEI = os.environ.get("SORTIER_ZAEHLER", os.path.join(_ORDNER, "zaehler.json"))
SORTIERLOG = os.environ.get("SORTIER_PROTOKOLL", os.path.join(_ORDNER, "sortierlog.csv"))


def fehlende_kanaele():
    """Liste der Signale ohne eingetragenen HAT-Kanal."""
    return [n for n, e in {**EINGAENGE, **AUSGAENGE}.items() if e["kanal"] is None]


def anschluss_pruefen():
    """Liste von Problemen in der I/O-Zuordnung (leer = in Ordnung)."""
    probleme = [f"{n}: Kanal fehlt" for n in fehlende_kanaele()]
    grenzen = {"input": 3, "analog": 3, "output": 3, "relay": 1 if HAT_TYP == "mini" else 3}
    belegt = {}
    for n, e in {**EINGAENGE, **AUSGAENGE}.items():
        k = e["kanal"]
        if k is None:
            continue
        art, nr = k
        if art == "motor":
            if nr not in MOTOR_KANAELE:
                probleme.append(f"{n}: Motorkanal {nr} unbekannt")
        elif art not in grenzen or not 1 <= nr <= grenzen[art]:
            probleme.append(f"{n}: {art} {nr} gibt es am HAT ({HAT_TYP}) nicht")
        if k in belegt:
            probleme.append(f"{n}: {art} {nr} schon belegt durch {belegt[k]}")
        belegt[k] = n
    return probleme

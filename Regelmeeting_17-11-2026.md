# Regelmeeting Di 17.11.2026, 16–18 Uhr – Sprechzettel Kubilay

**Heute laut Plan: Übergabe der Hardware an Team Software.** Übergabe nur, wenn der Eingangstest heute besteht – sonst verschiebt sich alles um eine Woche.

## 1. Das sagst du (ca. 2 Minuten)

> „Stand Team Software:
> – Der Raspberry Pi ist fertig eingerichtet, beide Platinen werden erkannt, das Postamt (MQTT) läuft mit Anmeldung.
> – Peakboard: Marie hat das Board gebaut, es zeigt Testdaten vom Pi. Die Peakboard Box haben wir im Netz gefunden (192.168.1.81). Heute wollen wir das Board auf die Box spielen.
> – Jan hat die Bildschirm-Texte freigegeben.
>
> Letzte Woche (10.11.) an der Anlage: Die Eingänge rauschen nicht mehr, aber beide Lichtschranken und der Farbsensor zeigen dauerhaft 0. Wahrscheinlich fehlen die 9 V an den Sensoren oder die gemeinsame Masse. Außerdem ist der Pi mindestens dreimal neu gestartet – das Stromkabel sitzt locker oder das Netzteil reicht nicht. Das Relais für den Kompressor wurde einmal kurz (3 × 1 s) getestet.
>
> Heute brauchen wir:
> 1. Team Hardware: 9 V und Masse an den Sensoren prüfen, Stromversorgung des Pi fest machen – dann messen wir sofort neu.
> 2. Die Entscheidung: Ist die Hardware heute übergeben – ja oder nein?
> 3. Herr Kampker: Freigabe, dass wir am 24.11. die Ausgänge (Band, Ventile, Kompressor) einzeln testen dürfen.“

## 2. Ablauf heute

| Uhrzeit | Was | Wer |
|---|---|---|
| 16:00 | Stand vortragen (Text oben) | Kubilay |
| 16:10 | **Stromversorgung Pi:** eigenes 5-V/3-A-Netzteil, Kabel fest, LAN-Kabel an gelbe TP-Link-Buchse. Pi darf nicht mehr neu starten. | Dogukan, Team Hardware |
| 16:20 | **Fehlersuche Sensoren** mit Multimeter: 9 V an den Lampen der Lichtschranken? 9 V am Farbsensor? Gemeinsame Masse (GND 9-V-Netzteil ↔ GND Automation HAT)? | Team Hardware, Alhasane |
| 16:50 | **Eingangstest wiederholen** (nur lesen, nichts bewegt sich): 10 s nichts tun · Hand je 5 s in beide Lichtschranken · Band von Hand drehen (Zähltaster) · weiß / rot / blau je 5 s unter den Farbsensor | Dogukan (Terminal), Jan (Werte aufschreiben) |
| 17:20 | **Peakboard Box:** Board von Marie auf die Box (192.168.1.81) spielen, Bildschirm zeigt die Werte | Marie |
| 17:40 | **Übergabe ja/nein** festhalten, Termine bestätigen, Aufgaben bis 24.11. verteilen | alle |

**Eingangstest bestanden, wenn:** beide Lichtschranken bei Hand 1, frei 0 · Zähltaster zählt beim Drehen · Farbsensor zeigt für weiß, rot, blau deutlich verschiedene Werte.

## 3. Sicherheit

- Relais, Ventile, Band **heute nicht** schalten – erst wenn der Pi stabil läuft und Herr Kampker freigegeben hat.
- Platinen nur bei **ausgeschaltetem** Pi auf- oder abstecken.
- Beim Aufhören: erst 9 V aus, dann den Eingangs-Monitor beenden, dann Pi sauber herunterfahren.
- Messdateien vom Pi auf den Laptop holen (vom 03.11. und 10.11. liegen noch welche dort).
- Passwörter nie in die Gruppe oder ins Drive.

## 4. Fragen, die heute beantwortet werden müssen

- **Team Hardware:** Woran lag es (9 V, Masse, Netzteil)? Übergabe heute – ja/nein? Wenn nein: was fehlt noch, wann fertig? Wer ist am 24.11. dabei?
- **Prof. Kampker:** Freigabe für den Ausgänge-Test am 24.11.? Peakboard Box oder Browser? Dürfen wir auch an anderen Tagen an die Anlage?
- **Team QM (Melih):** Schnittstellenmatrix abgestimmt?

## 5. Wenn die Übergabe heute NICHT klappt

Dann wird der 24.11. ein zweiter Hardware-Tag, alles rutscht eine Woche: Einspielen 01.12., erster Sortierlauf 08.12., Dauertest 15.12. + 05.01. Von den zwei Ersatz-Dienstagen im Januar bleibt dann nur noch einer. Die Abnahme am 02.02. ist weiter machbar, aber ohne weiteren Spielraum.

## 6. Aufgaben bis Di 24.11.

| Wer | Aufgabe | Ergebnis |
|---|---|---|
| Alhasane | Fehlerursache mit Team Hardware klären, Übergabe festhalten, Fotos der Verkabelung ins Drive (03 Bilder) | Reiter „Hardware-Antworten“ |
| Dogukan | Stromversorgung Pi fest, Eingangstest heute, Messdateien auf den Laptop | Reiter „Pi-Einrichtung“ + Foto |
| Jan | Werte beim Eingangstest aufschreiben (weiß/rot/blau) | Reiter „Messprotokoll Eingaenge“ |
| Marie | Board auf die Peakboard Box spielen, Foto vom Bildschirm | Reiter „Peakboard-Stand“ |
| Hassan | Testkonzept prüfen, Doku-Gliederung anfangen, Entscheidungen J7–J9 eintragen | M2-Tabelle |
| Melih | Datenvertrag + Schnittstellenmatrix mit Team QM abschließen | M2-Tabelle |
| Hamza | Freigabe Ausgänge-Test bei Prof. Kampker, Risikoliste prüfen | Reiter „Antworten Prof“ + M2 „Risiken“ |
| alle | Eigene Zeilen auf „erledigt“ setzen – bisher haben nur Jan und Marie eingetragen | Wochen-Tabelle |

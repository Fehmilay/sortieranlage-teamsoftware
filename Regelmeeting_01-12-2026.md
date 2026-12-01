# Regelmeeting Di 01.12.2026, 16–18 Uhr – Sprechzettel Kubilay

**Ziel heute:** Die drei Sensoren zum Laufen bringen. Dann kann am 08.12. (oder schon heute) der erste echte Sortierlauf kommen.

## 1. Das sagst du (ca. 2 Minuten)

> „Stand Team Software – letzte Woche (24.11.) ist viel passiert:
> – Das Förderband läuft an der Software (Motor B, Drehrichtung im Programm angepasst). Der Kompressor schaltet.
> – Wir hatten den **ersten Live-Lauf**: Software erkennt ‚Werkstück da‘, startet Band und Kompressor, misst eine Farbe und schickt alles per MQTT ans Peakboard. Nach 2 Sekunden kam der Fehler ‚Band blockiert‘, und Band und Kompressor gingen automatisch aus – so soll die Fehlererkennung arbeiten.
>
> Was noch nicht geht, sind die Sensoren:
> 1. Lichtschranke vorne (IN1) zeigt immer 0 – die Software glaubt, es liegt immer ein Werkstück da.
> 2. Impulstaster (IN3) steht immer auf 1 und zählt nicht, wenn das Band läuft.
> 3. Der Farbsensor zeigt immer 2,77 V, auch ohne Werkstück.
> Außerdem hat beim Test nur eines der drei Ventile reagiert.
>
> Heute brauchen wir Team Hardware für diese vier Punkte. Danach machen wir sofort den ersten Sortierlauf.“

## 2. Ablauf heute

| Uhrzeit | Was | Wer |
|---|---|---|
| 16:00 | Stand vortragen (Text oben) | Kubilay |
| 16:05 | **Netz:** Router ist neu (Netz jetzt 192.168.0.x). Pi einmal neu starten, damit er eine neue Adresse bekommt. Peakboard Box: neue Adresse des Pi im Board eintragen | Dogukan, Marie |
| 16:20 | **Sensoren mit Team Hardware:** IN1 Lichtschranke vorne (Lampe an? Kabel richtig?), IN3 Impulstaster (hängt dort wirklich der Taster?), Farbsensor (Lampe, Anschluss an A1) | Team Hardware, Alhasane |
| 16:50 | **Eingangstest** (nichts bewegt sich): Hand in beide Lichtschranken, Band von Hand drehen, weiß/rot/blau unter den Farbsensor | Dogukan (Terminal), Jan (Werte aufschreiben) |
| 17:10 | **Ventile:** jedes Ventil einzeln 0,5 s – welches reagiert, welches nicht? | Alhasane, Team Hardware daneben |
| 17:25 | **Nur wenn alle Sensoren gehen:** erster Sortierlauf mit je einem weißen, roten und blauen Werkstück. Peakboard-Bildschirm filmen | alle |
| 17:45 | Ergebnis festhalten, Aufgaben bis 08.12. verteilen | Kubilay |

**Eingangstest bestanden, wenn:** beide Lichtschranken bei Hand 1, frei 0 · Zähltaster zählt beim Drehen · Farbsensor zeigt ohne Werkstück einen anderen Wert als mit, und weiß/rot/blau sind deutlich verschieden.

## 3. Sicherheit

- Band, Ventile und Kompressor nur schalten, wenn Team Hardware daneben steht.
- Nach einem Fehler muss die Software im Moment neu gestartet werden (Quittieren fehlt noch, siehe Fragen).
- Platinen nur bei ausgeschaltetem Pi auf- oder abstecken. Beim Aufhören: erst 9 V aus, dann Pi sauber herunterfahren (`sudo shutdown now`) – nicht einfach den Stecker ziehen.
- **SD-Karte:** Eine Datei auf dem Pi war am 24.11. kaputt – vermutlich durch die vielen Stromausfälle. Heute eine Sicherung der Karte machen oder eine Ersatzkarte besorgen.
- Messdateien vom Pi auf den Laptop holen (03.11., 10.11., 24.11. – liegen noch auf dem Pi).

## 4. Fragen, die heute beantwortet werden müssen

- **Team Hardware:** Woran liegt es bei IN1, IN3 und dem Farbsensor? Welche Ventile sind angeschlossen? Wer ist am 08.12. dabei?
- **Prof. Kampker:** Sind die neuen Meilensteine so in Ordnung (Live-Tabelle im Drive – darf ich ihm den Link freigeben)? Finden die Regelmeetings am 22.12. und 29.12. statt? Soll der neue Router so bleiben (Netz 192.168.0.x)?
- **Team-Entscheidung (Hassan):** Wie wird ein Fehler quittiert – Taster an der Anlage oder Knopf/Befehl am Laptop? Ohne das kann die Software nach einem Fehler nicht weiterlaufen.

## 5. Zeitplan

| Termin | Was |
|---|---|
| **Di 01.12. (heute)** | Sensoren + Ventile, wenn möglich erster Sortierlauf |
| Di 08.12. | erster Sortierlauf mit drei Farben (spätestens) |
| Di 15.12. + Di 05.01. | Dauertest, Fehlerfall testen |
| Di 12.01. | Feinschliff + Doku |
| Di 19.01. | Probeabnahme |
| Di 26.01. | einziger Ersatz-Dienstag |
| Di 02.02. | Abnahme |

Wenn die Sensoren heute nicht gehen, wird es eng: Dann muss am 08.12. Sensoren + Sortierlauf an einem Tag klappen.

## 6. Aufgaben bis Di 08.12.

| Wer | Aufgabe | Ergebnis |
|---|---|---|
| Alhasane | Sensoren und Ventile mit Team Hardware klären, Fotos der Verkabelung ins Drive | Reiter „Hardware-Antworten“ |
| Dogukan | Pi neu starten (neue Adresse), Sicherung der SD-Karte, Messdateien auf den Laptop, Sortierlauf am 08.12. vorbereiten | Reiter „Pi-Einrichtung“ |
| Jan | Farbwerte weiß/rot/blau aufschreiben (für die Farbgrenzen im Programm) | Reiter „Messprotokoll Eingaenge“ |
| Marie | Board auf die neue Pi-Adresse umstellen, Video vom Bildschirm beim Sortierlauf | Reiter „Peakboard-Stand“ |
| Hassan | Entscheidung Quittieren eintragen, Testfälle für den Dauertest aufschreiben | M2-Tabelle „Entscheidungen“ + „Testkonzept“ |
| Melih | Neue Netzadressen (Router, Pi, Box) an Team QM / Netzwerk geben | M2-Tabelle |
| Hamza | Antworten von Prof. Kampker aufschreiben, Risiko „SD-Karte / Stromausfälle“ in die Risikoliste | Reiter „Antworten Prof“ + M2 „Risiken“ |

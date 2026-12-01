# Regelmeeting Di 24.11.2026, 16–18 Uhr – Sprechzettel Kubilay

**Heute: Übergabe der Hardware nachholen.** Letzte Woche ging es wegen der Kabel nicht. Heute muss die Übergabe klappen, sonst wird die Abnahme am 02.02. knapp.

## 1. Das sagst du (ca. 2 Minuten)

> „Stand Team Software:
> – Letzte Woche haben wir Team Hardware bei der Verkabelung geholfen. Wegen der Kabelprobleme gab es noch keine Übergabe.
> – Die Peakboard Box ist an das Postamt (MQTT) auf dem Pi angeschlossen, und das Testskript auf dem Pi läuft.
> – Das Programm ist fertig für den ersten Test: Wir warten nur noch auf die Hardware.
>
> Heute brauchen wir drei Dinge:
> 1. Team Hardware: Sind die Kabel jetzt in Ordnung? Dann machen wir sofort den Eingangstest und halten die Übergabe fest.
> 2. Herr Kampker: die Freigabe, dass wir die Ausgänge (Band, Ventile, Kompressor) einzeln testen dürfen – heute, wenn alles klappt, sonst am 01.12.
> 3. Eine Antwort: Dürfen wir auch an anderen Tagen an die Anlage? Unser Puffer ist fast aufgebraucht.“

## 2. Ablauf heute

| Uhrzeit | Was | Wer |
|---|---|---|
| 16:00 | Stand vortragen (Text oben) | Kubilay |
| 16:10 | **Kabel:** Was war letzte Woche kaputt, ist es behoben? 9 V an Lichtschranken und Farbsensor, gemeinsame Masse (9-V-Netzteil ↔ Automation HAT) | Team Hardware, Alhasane |
| 16:25 | **Pi-Strom:** eigenes 5-V/3-A-Netzteil, Kabel fest. Prüfen: `uptime` (läuft er schon lange?) und `vcgencmd get_throttled` (soll `0x0` sein) | Dogukan |
| 16:35 | **Eingangstest** (nur lesen, nichts bewegt sich): 10 s nichts tun · Hand je 5 s in beide Lichtschranken · Band von Hand drehen (Zähltaster) · weiß / rot / blau je 5 s unter den Farbsensor | Dogukan (Terminal), Jan (Werte aufschreiben) |
| 17:05 | **Übergabe ja/nein** festhalten (mit Team Hardware) | alle |
| 17:10 | **Nur wenn Übergabe JA + Freigabe Kampker + Pi stabil:** Ausgänge einzeln, mit Team Hardware daneben – Band 2 s, jedes Ventil 0,5 s, Kompressor 1 s. Sonst: am 01.12. | Alhasane, Dogukan |
| 17:30 | **Peakboard Box:** Bildschirm zeigt die Werte vom Pi (Simulation) – Foto machen | Marie |
| 17:45 | Termine bestätigen, Aufgaben bis 01.12. verteilen (Tabelle unten) | Kubilay |

**Eingangstest bestanden, wenn:** beide Lichtschranken bei Hand 1, frei 0 · Zähltaster zählt beim Drehen · Farbsensor zeigt für weiß, rot und blau deutlich verschiedene Werte.

## 3. Sicherheit

- Ausgänge (Band, Ventile, Kompressor) **nur** mit Freigabe von Herrn Kampker, mit Team Hardware daneben und wenn der Pi heute nicht neu gestartet ist.
- Platinen nur bei **ausgeschaltetem** Pi auf- oder abstecken.
- Beim Aufhören: erst 9 V aus, dann den Monitor beenden, dann den Pi sauber herunterfahren.
- Messdateien vom Pi auf den Laptop holen (vom 03.11. und 10.11. liegen noch welche dort).
- Passwörter nie in die Gruppe oder ins Drive.

## 4. Fragen, die heute beantwortet werden müssen

- **Team Hardware:** Was war das Kabelproblem, ist es behoben? Übergabe heute – ja oder nein? Wer ist am 01.12. dabei?
- **Prof. Kampker:** Freigabe für den Ausgänge-Test? Weitere Termine an der Anlage außer dienstags möglich? Board auf der Peakboard Box so in Ordnung? Regelmeetings am 22.12. und 29.12. – finden die statt?
- **Team QM (Melih):** Ist die Schnittstellenmatrix abgestimmt?

## 5. Zeitplan

**Wenn die Übergabe heute klappt:**

| Termin | Was |
|---|---|
| Di 01.12. | Einspielen + Ausgänge-Test (falls nicht schon heute) |
| Di 08.12. | erster Sortierlauf mit drei Farben |
| Di 15.12. + Di 05.01. | Dauertest (viele Durchläufe, Fehlerfall testen) |
| Di 12.01. | Feinschliff + Doku |
| Di 19.01. | Probeabnahme |
| Di 26.01. | einziger Ersatz-Dienstag |
| Di 02.02. | Abnahme |

**Wenn die Übergabe heute NICHT klappt:** Dann ist der Ersatz-Dienstag weg, und alles rutscht noch eine Woche. Das sofort mit Herrn Kampker besprechen: zusätzliche Termine an der Anlage oder weniger Testumfang.

## 6. Aufgaben bis Di 01.12.

| Wer | Aufgabe | Ergebnis |
|---|---|---|
| Alhasane | Übergabe festhalten (was geht, was nicht), Fotos der Verkabelung ins Drive (03 Bilder) | Reiter „Hardware-Antworten“ |
| Dogukan | Eingangstest heute, Messdateien auf den Laptop, Einspieltag 01.12. vorbereiten (Karte P6-6) | Reiter „Pi-Einrichtung“ |
| Jan | Werte beim Eingangstest aufschreiben (weiß/rot/blau) | Reiter „Messprotokoll Eingaenge“ |
| Marie | Foto vom Bildschirm der Peakboard Box mit Werten vom Pi | Reiter „Peakboard-Stand“ |
| Hassan | Testkonzept auf die neuen Termine bringen, Doku-Gliederung anfangen, Entscheidungen J7–J9 eintragen | M2-Tabelle |
| Melih | Schnittstellenmatrix mit Team QM abschließen | M2-Tabelle |
| Hamza | Antworten von Herrn Kampker aufschreiben (Freigabe, Zusatztermine, Dezember), Risikoliste prüfen | Reiter „Antworten Prof“ + M2 „Risiken“ |
| alle | Eigene Zeilen auf „erledigt“ setzen – seit dem 10.11. ist dort nichts Neues eingetragen | Wochen-Tabelle |

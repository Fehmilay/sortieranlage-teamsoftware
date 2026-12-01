"""Schreibt die überarbeiteten Leistungsnachweis-Texte (ln_texte_2026_12_01.py) in Blatt 1 der Gesamt-Excel.
Ersetzt Datum/Ort/Text/Zeiten der Zeilen 8–31 laut ZEILEN, passt die Zeilenhöhe an und setzt den Zeitraum.
Danach abgabe_blatt.py ausführen (Blatt 2 neu aus Blatt 1).

Aufruf (im Ordner werkzeuge/excel):  python ln_ueberarbeiten.py <xlsx> <backup.xlsx>
"""
import math
import re
import shutil
import sys
import zipfile
from xml.sax.saxutils import escape

from ln_texte_2026_12_01 import ZEILEN, ZEITRAUM


def hoehe(text):
    zeilen = sum(max(1, math.ceil(len(teil) / 100)) for teil in text.split("\n"))
    return max(30, zeilen * 13 + 6)


def zahl(v):
    if v is None:
        return ""
    return f"<v>{('%g' % v)}</v>"


def zeile(r, datum, ort, text, arbeit, reise):
    t = lambda s: f'<is><t xml:space="preserve">{escape(s)}</t></is>'
    e = f'<c r="E{r}" s="441">{zahl(arbeit)}</c>' if arbeit is not None else f'<c r="E{r}" s="441"/>'
    f = f'<c r="F{r}" s="442">{zahl(reise)}</c>' if reise is not None else f'<c r="F{r}" s="442"/>'
    return (f'<row r="{r}" ht="{hoehe(text)}" customHeight="1" s="224">'
            f'<c r="A{r}" s="438" t="inlineStr">{t(datum)}</c>'
            f'<c r="B{r}" s="439" t="inlineStr">{t(ort)}</c>'
            f'<c r="C{r}" s="440" t="inlineStr">{t(text)}</c>'
            f'<c r="D{r}" s="441"/>' + e + f + "</row>")


def main(src, bak):
    shutil.copy2(src, bak)
    zin = zipfile.ZipFile(bak)
    s = zin.read("xl/worksheets/sheet1.xml").decode("utf-8")
    for r, (datum, ort, text, arbeit, reise) in ZEILEN.items():
        assert 8 <= r <= 31, r
        neu = zeile(r, datum, ort, text, arbeit, reise)
        s, n = re.subn(rf'<row r="{r}"[^>]*?(?:/>|>.*?</row>)', lambda m: neu, s, count=1, flags=re.S)
        assert n == 1, f"Zeile {r} nicht gefunden"
    s, n = re.subn(r"Zeitraum: Sep\.&#8211;Nov\. 2026|Zeitraum: Sep\.–Nov\. 2026", escape(ZEITRAUM), s)
    print("Zeitraum ersetzt:", n)
    zout = zipfile.ZipFile(src, "w", zipfile.ZIP_DEFLATED)
    for it in zin.infolist():
        daten = s.encode("utf-8") if it.filename == "xl/worksheets/sheet1.xml" else zin.read(it.filename)
        zout.writestr(zipfile.ZipInfo(it.filename, it.date_time), daten, zipfile.ZIP_DEFLATED)
    zout.close()
    summe = sum(v[3] or 0 for v in ZEILEN.values())
    print("ok:", len(ZEILEN), "Zeilen geschrieben, Summe der geschriebenen Zeilen", summe)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

# Doku

Gesammelte Erkenntnisse zum Projekt, in der Reihenfolge, in der sie entstanden sind.

| Datei | Inhalt |
|---|---|
| [01-kettenglied-57518.md](01-kettenglied-57518.md) | Vermessung des LEGO-Kettenglieds 57518 aus der LDraw-Geometrie: Breite, Teilung, Innenkontur |
| [02-massstab-analyse.md](02-massstab-analyse.md) | Welches Fahrzeug passt in welchem Maßstab zur Kette — Kandidatenvergleich |
| [03-vorbild-m24-panther.md](03-vorbild-m24-panther.md) | M24-Vorbilddaten, Größenvergleich zum Panther, Filmhintergrund |
| [04-laufwerk-1zu11.md](04-laufwerk-1zu11.md) | Durchgerechnetes Laufwerk: Koordinaten, Kettenumlauf, Druckteil-Specs |
| [05-quellen.md](05-quellen.md) | Quellen, getrennt nach belegt und angenommen |
| [06-antrieb-elektronik.md](06-antrieb-elektronik.md) | Gewicht, Zugkraftbedarf, Motoren, Akku, Zweiganggetriebe, Turm, Funk und Failsafe |

## Konventionen

- Alle Maße in **mm**. „N" = LEGO-Noppe = 8 mm.
- Koordinatensystem im Laufwerk: Nullpunkt = **Mitte Laufrolle 1**, x nach hinten positiv,
  y nach oben ab **Bodenlinie**.
- „Gelenkachslinie" = die Linie durch die Kettengelenke. Sie ist die Bezugslinie für alle
  Umlaufrechnungen, nicht die Boden- oder Laufflächenkontur.

## Zahlen reproduzieren

```bash
python3 doku/scripts/kettenglied_analyse.py   # lädt 57518 aus der LDraw-Bibliothek und vermisst es
python3 doku/scripts/laufwerk.py              # Layout + Kettenumlauf
python3 doku/scripts/laufwerk_svg.py          # erzeugt assets/laufwerk_m24_1zu11.svg
python3 doku/scripts/antrieb.py               # Gewicht, Zugkraft, Fahrleistung, Strombudget
```

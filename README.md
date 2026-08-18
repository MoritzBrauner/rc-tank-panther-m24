# RC-Panzer: Film-Panther auf M24-Chaffee-Fahrwerk (1:11)

Selbstbau eines ferngesteuerten Panzers. **Alles wird selbst gedruckt** — Rahmen, Wanne, Turm,
Laufwerksräder, Aufbau. Zugekauft ist im Wesentlichen nur die Kette: das LEGO-Kettenglied **57518**.

Vorbild ist nicht ein echter Panther, sondern eine **Film-Attrappe**: in „Paris brûle-t-il?" /
„Is Paris Burning?" (1966) spielten optisch umgebaute M24 Chaffee die deutschen Panzer, dazu gab es
einen Panther-Nachbau. Der M24 trug schon im Dienst den Spitznamen *„Panther Pup"*, weil seine
Silhouette auf Distanz mit dem Panther verwechselt wurde.

## Warum dieses Vorbild

Die Kette bestimmt den Maßstab. Das Glied 57518 ist 38,4 mm breit bei 12,0 mm Teilung, Verhältnis
3,20:1. Ein echter Panther passt dazu nicht — er bräuchte gleichzeitig 1:17 (Breite) und 1:12,5
(Teilung). Die M24-Kette (T72: 406 mm breit, 139,7 mm Teilung, Verhältnis 2,91:1) passt bei
**1:11** in beiden Größen auf unter 6 %.

Der Trick: Fahrwerk = M24 (maßstäblich korrekt), Aufbau = Panther-Attrappe (darf unmaßstäblich
sein, war es beim Filmfahrzeug auch). Der Größenunterschied Panther/M24 steckt fast nur in der
Länge (+37 %), Breite (+9 %), Höhe (+8 %) und Turmring (+10 %) liegen fast gleich — genau deshalb
funktionierte der Filmumbau.

## Kerndaten

| | |
|---|---|
| Maßstab | **1:11** |
| Kette | LEGO 57518, 38,4 mm breit, 12,0 mm Teilung |
| Gliederbedarf | **79 je Seite, 158 gesamt** (170 bestellen) |
| Kettenumlauf | 948,0 mm = 79 × 12 mm |
| Laufwerk | 5 Laufrollenpaare (Ø 58,9 mm), 3 Stützrollen, Triebrad vorn (13 Z, Teilkreis Ø 50,14 mm), Leitrad hinten |
| Aufstandslänge | 256 mm (Rollenabstand 64 mm) |
| Wanne | 457 mm lang, 273 mm breit, ~252 mm hoch |
| Gesamtlänge mit Rohr | ~620 mm |
| Gewicht | erwartet 5,3 kg, ausgelegt auf 7,0 kg |

## Technik

| | |
|---|---|
| Akku | 3S Li-Ion, 21700, ~15 Ah |
| Fahrantrieb | 2× 37D-Getriebemotor 12 V 19:1 mit Encoder, Cytron MDD10A |
| Getriebe | zweistufig, 1,167:1 und 3,73:1, Klauenkupplung, ein Schaltservo für beide Seiten |
| Fahrleistung | hoher Gang 4,3 km/h (maßstäblich 47 km/h), niedriger Gang 1,3 km/h |
| Rechner | ESP32-S3, Turm-Slave ESP32-C3 über CAN |
| Funk | nRF24L01+PA+LNA, eigenes Protokoll (WLAN im Fahrbetrieb aus) |
| Turm | 360° über Hohlwellen-Schleifring, NEMA-17 + TMC2209, Zahnkranz 100 Z, AS5600 |
| Rohr | Höhenrichtung −8°/+20°, 6-mm-BB-Schussfunktion |

Details und Rechenwege: [doku/06-antrieb-elektronik.md](doku/06-antrieb-elektronik.md)

## Repo-Struktur

```
doku/          gesammelte Recherche und Berechnungen
  assets/      Zeichnungen (SVG, 1:1 im Modellmaßstab druckbar)
  scripts/     Python-Skripte, die die Zahlen der Doku erzeugen
```

Einstieg: [doku/README.md](doku/README.md)

## Status

- [x] Kettenteil ausgemessen und Maßstab bestimmt
- [x] Vorbild festgelegt
- [x] Laufwerk durchgerechnet, Bauschablone erzeugt
- [x] Antrieb und Elektronik ausgelegt
- [ ] Triebrad, Laufrolle, Leitrad, Stützrolle konstruieren und drucken
- [ ] Chassis-Längsträger, Drehstabfederung, Getriebegehäuse
- [ ] Antriebsstrang und Elektronik aufbauen, Failsafe implementieren
- [ ] Wanne und Panther-Aufbau
- [ ] Turm mit Schleifring, Höhenrichtung, BB-Einheit

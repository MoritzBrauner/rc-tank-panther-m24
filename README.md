# RC-Panzer: Film-Panther auf M24-Chaffee-Fahrwerk (1:11)

Selbstbau eines ferngesteuerten Panzers aus **LEGO Technic** (tragende Struktur, Antrieb) und
**3D-Druckteilen** (Laufwerksräder, Panther-Aufbau).

Vorbild ist nicht ein echter Panther, sondern eine **Film-Attrappe**: in „Paris brûle-t-il?" /
„Is Paris Burning?" (1966) spielten optisch umgebaute M24 Chaffee die deutschen Panzer, dazu gab es
einen Panther-Nachbau. Der M24 trug schon im Dienst den Spitznamen *„Panther Pup"*, weil seine
Silhouette auf Distanz mit dem Panther verwechselt wurde.

## Warum dieses Vorbild

Die Kette bestimmt den Maßstab. Verwendet wird das LEGO-Kettenglied **57518** (38,4 mm breit,
12,0 mm Teilung, Verhältnis 3,20:1). Ein echter Panther passt dazu nicht — er bräuchte
gleichzeitig 1:17 (Breite) und 1:12,5 (Teilung). Die M24-Kette (T72: 406 mm breit, 139,7 mm
Teilung, Verhältnis 2,91:1) passt bei **1:11** in beiden Größen auf unter 6 %.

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
| Aufstandslänge | 256 mm (Rollenabstand 64 mm = 8 Noppen) |
| Wanne | 457 mm lang, 273 mm breit, ~252 mm hoch |
| Gesamtlänge mit Rohr | ~620 mm |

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
- [ ] Triebrad, Laufrolle, Leitrad, Stützrolle konstruieren und drucken
- [ ] Wanne und Laufwerksrahmen in LEGO Technic
- [ ] Antriebsstrang und RC-Elektronik
- [ ] Panther-Aufbau als Druckteile

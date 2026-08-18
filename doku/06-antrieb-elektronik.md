# Antrieb und Elektronik

Zahlen erzeugt von [scripts/antrieb.py](scripts/antrieb.py). Bezugsgrößen aus dem Laufwerk
([04](04-laufwerk-1zu11.md)): wirksamer Triebradradius 25,07 mm, Fahrweg je Triebradumdrehung
156 mm, Aufstandslänge 256 mm, Kettenspurweite 234,6 mm.

## Gewicht

| Position | kg |
|---|---|
| Wanne + Rahmen gedruckt (PETG/ASA, ~2,5 mm Wand) | 1,30 |
| Turm + Blende + Rohr | 0,55 |
| 10 Laufräder + Trieb-/Leiträder + Stützrollen | 0,40 |
| Kette, 158 Glieder | 0,45 |
| Schürzen, Panels, Details | 0,40 |
| 2× Fahrmotor mit Getriebe | 0,60 |
| Turmantrieb + Höhenrichtung | 0,20 |
| BB-Einheit | 0,15 |
| Akku 3S Li-Ion | 0,55 |
| Elektronik, Kabel, Lautsprecher | 0,25 |
| Wellen, Lager, Schrauben, Federstahl | 0,45 |
| **Erwartet** | **5,30** |

**Auslegung auf 7,0 kg.** Bei gedruckten Wannen wächst die Wandstärke im Bauen fast immer, und
Zusatzmasse tief unten schadet einem Kettenfahrzeug nicht — sie bringt Traktion.

## Bedarf am Triebrad (je Seite, 7,0 kg)

Rollwiderstandsbeiwert 0,15, Querreibung beim Wenden 0,6.

| Fall | Zugkraft | Drehmoment |
|---|---|---|
| Ebene rollen | 5,2 N | 0,129 Nm |
| Steigung 30 % | 14,8 N | 0,371 Nm |
| Steigung 100 % (45°) | 27,9 N | 0,700 Nm |
| Wenden auf der Stelle | 16,4 N | 0,411 Nm |

Leistung ist nie das Problem (< 12 W mechanisch je Seite). Kritisch ist die Kombination aus
Steigung und Wunschgeschwindigkeit — dafür der zweite Gang.

## Architektur

| Baugruppe | Wahl | Begründung |
|---|---|---|
| **Akku** | 3S Li-Ion, 21700, 3P → ~15 Ah / 166 Wh, XT60, 20-A-Sicherung, Hauptschalter | 11,1 V passt direkt zu 12-V-Getriebemotoren, kein Wandler im Antriebsstrang. Li-Ion statt LiPo: im geschlossenen Druckgehäuse gutmütiger. |
| **Fahrmotoren** | 2× 37D-Klasse 12 V, **19:1**, 6-mm-Welle, mit 64-CPR-Encoder | 530 min⁻¹ Leerlauf, Stall 8,5 kg·cm (0,83 Nm) bei 5,5 A. Herstellergrenzen am Getriebeausgang: 10 kg·cm dauernd, 25 kg·cm kurzzeitig. Encoder für Geradeauslauf und Gangkontrolle. |
| **Motortreiber** | Cytron MDD10A, 2 Kanäle, 10 A dauernd, 5–30 V, Locked-Antiphase | Deckt Stall doppelt ab, sauberes Bremsen ohne Totzone. |
| **Rechner** | ESP32-S3 | CAN (TWAI) für den Turm-Slave, genug Timer, eigene Logik für Mischer, Schaltautomatik, Turm, Sound. |
| **Funk** | **nRF24L01+PA+LNA**, vorhandenes eigenes Protokoll | siehe eigenen Abschnitt unten |
| **Turm-Slave** | ESP32-C3 im Turm, per CAN | halbiert die nötigen Schleifringkreise |
| **Spannungsebenen** | 6 V/5 A UBEC für Servos, 5 V/3 A für Logik, getrennte Zuleitungen ab Akku | Servo-Stromspitzen dürfen nie über die Logikschiene laufen |

### Fahrleistung

| Gang | Übersetzung | v max | Ebene | 45°-Steigung |
|---|---|---|---|---|
| **hoch** | 1,167:1 | 1,18 m/s = 4,3 km/h (maßstäblich **47 km/h**) | 1,01 m/s bei 1,0 A je Motor | 0,23 m/s bei 4,5 A |
| **niedrig** | 3,73:1 | 0,37 m/s = 1,3 km/h (maßstäblich 15 km/h) | 0,35 m/s bei 0,4 A | 0,28 m/s bei **1,5 A** |

Das echte M24 fuhr 56 km/h — der hohe Gang liegt also fast maßstabsrichtig.

**Der zweite Gang ist nicht nötig, damit der Panzer klettert** (das geht im hohen Gang auch),
sondern damit er dabei kalt und dosierbar bleibt: 1,5 A statt 4,5 A. Im Gelände gewinnt man
zusätzlich Feinfühligkeit — 0,28 m/s bei fast Leerlaufstrom lässt sich sauber steuern, im hohen
Gang kriecht man am Rand des Blockierens.

### Strombudget

| | A |
|---|---|
| 2× Fahrmotor Stall | 11,0 |
| Turmantrieb | 1,5 |
| BB-Einheit | 3,0 |
| Servos | 2,0 |
| Elektronik/Sound | 1,0 |
| **Spitze** | **18,5 A = 205 W** |

Fahrbetrieb realistisch 2,1 A → mit 15 Ah rund **7 h**.

## Zweiganggetriebe

- Übersetzungen **1,167:1** und **3,73:1**, Spreizung 3,2.
- MOD 1, beide Zahnpaare mit **gleicher Zähnesumme 52** (Zwangsbedingung: gleicher Achsabstand
  26 mm) → hoch **24:28**, niedrig **11:41**.
- Klauenkupplung auf der Vorgelegewelle: ein Rad fest, eins lose, Schaltmuffe dazwischen.
- **Eine Schaltschiene quer über beide Getriebe, ein Servo** — beide Seiten schalten zwangsläufig
  gleichzeitig. Einfacher und funktional richtiger als zwei unabhängige Schaltungen.
- Schaltlogik: PWM ~150 ms auf null (Klauengetriebe brauchen eine Momentenpause), Servo umlegen,
  über die Encoder prüfen ob die Ausgangsdrehzahl plausibel springt, wieder Gas geben.
- Automatik über Strommessung (**INA226** je Motor): über ~3 A länger als 0,5 s → runterschalten;
  unter 1 A bei Vollgas → hochschalten.
- **Die tragenden Zahnräder nicht drucken.** MOD-1-Zahnräder aus Stahl oder POM von der Stange;
  gedruckt bleiben Gehäuse, Schaltgabel und Muffe. Ein gedrucktes 11-Zahn-Rad bei 3 Nm
  Abtriebsmoment ist Verschleißteil, kein Bauteil.

## Turm

Statt die Turmaktorik von unten zu versorgen, sitzt der **Rechner im Turm**. Über den Schleifring
gehen dann nur **Plus, Minus, CAN-H, CAN-L** plus zwei Reserveadern statt zehn Leitungen.

| Teil | Wahl |
|---|---|
| Schleifring | Hohlwellen-Kapselschleifring, 6–8 Kreise, ≥ 2 A. Im 150-mm-Turmring reichlich Platz. |
| Lager | Gedruckte 4-Punkt-Kugellaufbahn Ø ~120 mm mit 5-mm-Stahlkugeln, PTFE-Anlaufscheibe |
| Antrieb | Gedruckter Innenzahnkranz MOD 1,5, 100 Zähne (Ø 150 mm), Ritzel 15 Zähne → 6,67:1 |
| Motor | NEMA-17-Pancake + TMC2209: lautlos, hält die Position ohne Bremse, 0,017° je Mikroschritt am Turm. 20 min⁻¹ am Motor = 18°/s am Turm ≈ maßstäbliche Turmdrehgeschwindigkeit. |
| Rückmeldung | AS5600 auf der Turmachse → absolute Turmlage, ermöglicht „Turm auf 12 Uhr" und Stabilisierung per IMU |

**Höhenrichtung:** Panther-KwK-42-Bereich −8°/+20°. 25-kg·cm-HV-Servo (DS3225-Klasse) über kurzen
Hebel genügt für ein gedrucktes Rohr. Wenn das Servozittern unter Last stört: Schneckenantrieb an
der Wiege, selbsthemmend und dann ruhig.

## Schussfunktion

Fertige **1:16-BB-Einheit von Heng Long/Taigen** (Motor, Nocke, Feder, Kolben, Magazin ~50 BB,
Reichweite ~20 m). Für genau diesen Zweck gebaut und passt in einem 1:11-Turm mit viel Luft; ein
Airsoft-AEG-Getriebe wäre um Größenordnungen zu stark und zu groß. Ansteuerung über einen
MOSFET-Kanal am Turm-Slave, Nachladeerkennung per Endschalter an der Nocke.

Rahmenbedingungen: in Deutschland sind 6-mm-Softair-Geräte **bis 0,5 J** ab 18 frei; die
1:16-Einheiten liegen klar darunter, getunte Federn verlassen diesen Bereich. Unabhängig davon:
Augenschutz, nie auf Personen oder Tiere.

## Funkstrecke nRF24

Eigenes, bereits erprobtes Protokoll. Zu beachten:

| Punkt | Festlegung |
|---|---|
| **WLAN** | Im Fahrbetrieb **aus** (`esp_wifi_stop()`), nur im Pit-Modus bei stehendem Fahrzeug für Konfiguration und OTA. Der ESP32 sendet mit ~20 dBm im selben Band, der nRF24 hört bei −85 dBm — wenige Zentimeter daneben ist das Zudecken, kein Nebeneinander. |
| Modul | nRF24L01+PA+LNA mit SMA-Antenne, Chip mit echtem Nordic-Marking (Si24R1-Klone haben messbar schlechtere Empfindlichkeit) |
| Spannung | **Eigener 3,3-V-LDO ≥ 500 mA**, 100 µF Elko + 100 nF direkt an den Modulpins. PA/LNA zieht im Sendemoment > 100 mA; der LDO eines DevKits bricht dabei ein — das ist der klassische „Funk fällt nach 10 Minuten aus"-Fehler. |
| SPI | Eigener SPI-Host, nicht geteilt. IRQ-Pin verdrahten und nutzen, nicht pollen. |
| Datenrate | 250 kbps für Reichweite (~+3 dB Empfindlichkeit gegenüber 1 Mbps), 1 Mbps wenn Telemetrie per Ack-Payload mitläuft. Bei 2 Mbps mindestens 2 MHz Kanalabstand. |
| Kanäle | In die WLAN-Lücken: 2404, 2427, 2451, 2476 MHz |
| Telemetrie | Ack-Payload: Akkuspannung, Gang, Motorströme, Temperaturen reiten auf der Quittung mit |
| Antenne | Gedruckte Wanne ist HF-durchlässig, kein Antennenfenster nötig. Weit weg von Motorleitungen und DC-DC; Heck-Deck hinter einem Panther-Gitter ist ideal. Bei späteren Metallschürzen nach außen verlegen. |

### Failsafe (Fahrzeugseite)

Die Sicherheitssemantik hängt nicht am Protokoll, sondern am Fahrzeug. Bei 7 kg auf Ketten nicht
optional:

- **Herzschlag:** Steuerframe 50 Hz. Kein gültiger Frame für **250 ms** → Fahrmotoren auf null und
  bremsen, Turm anhalten, Gang unverändert lassen (nicht unter Last schalten), BB **entwaffnen**.
- **Sequenznummer** im Frame, alte und doppelte Frames verwerfen.
- **Arming:** Fahren und Schießen nur nach explizitem Arm-Kommando, nach Failsafe neu schärfen.
  Die BB-Einheit bekommt ein eigenes Freigabebit — ein Fahrzeug, das nach Funkabriss von allein
  schießt, wird nicht gebaut.
- **Unterspannung:** unter 9,0 V Leistung begrenzen, unter 8,4 V abschalten, Meldung per
  Ack-Payload.
- **Watchdog** im MCU. Treiber so verdrahten, dass ein Reset Stillstand bedeutet: Pulldown auf PWM,
  nicht Pullup.

## Elektrik-Details, die sonst später wehtun

- **3× 100 nF an jedem Motor** (Klemme–Klemme, je Klemme–Gehäuse), Motorleitungen verdrillt,
  Ferritkern. Bürstenfeuer plus nRF24 ist die Kombination, bei der man tagelang das Protokoll
  debuggt, obwohl das Problem am Motor sitzt.
- **470 µF Elko + TVS** direkt am Treibereingang gegen Rückspeisung beim Bremsen.
- Sternförmige Masse ab Akku-Minus; Logik und Leistung nicht in Reihe verdrahten.
- 14 AWG Hauptleitung, 18 AWG Motorleitungen, 20-A-Sicherung oder rücksetzbarer Automat.
- **Kühlung:** 40-mm-Lüfter im Motorraum, die Panther-Decksgitter funktional ausführen.

## Konstruktion und Werkstoffe

- **ASA oder PETG für alles Tragende, kein PLA.** Ein dunkler Panzer in der Sonne erreicht über
  60 °C, da verzieht sich PLA. Getriebegehäuse besser PC-CF oder PA-CF.
- **M3-Gewindeeinsätze** (heat-set) an allen Schraubstellen.
- **Echte Kugellager** an jedem Laufrad (2× 686ZZ, 6×13×5). 0,7 kg je Rad in gedruckten
  Gleitlagern sind nach einer Saison ausgeschlagen.
- **Rahmen und Hülle trennen:** Antriebskräfte über gedruckte Chassis-Längsträger, die Wanne
  darüber ist Verkleidung. Optik und Mechanik bleiben unabhängig überarbeitbar.
- Drehstabfederung: gedruckte Schwingarme mit 4-mm-Stahlstift im Drehpunkt, Federung über
  **Federstahldraht 2,5–3 mm** — näher am Original als Schraubenfedern und passt in den knappen
  Wannenboden.

## Upgrade-Pfad

Der nächste Schritt ist nicht ein größerer Bürstenmotor, sondern **brushless mit FOC**:
2216-Außenläufer plus 20:1-Planetengetriebe an VESC oder SimpleFOC. Bringt Stromregelung (echtes
Drehmomentkommando statt PWM-Ratespiel), lautlosen Lauf, keinen Bürstenverschleiß, Rekuperation;
kostet 4S–6S und Rechenaufwand. Deshalb die Motorbrücke im Chassis von Anfang an mit Platz für ein
**40 × 40 mm Motorgesicht und eine 8-mm-Abtriebswelle** auslegen.

## Bewusst nicht berücksichtigt

Die Belastungsgrenze der Kettenglieder und des gedruckten Triebrads ist **keine**
Auslegungsgrenze — auf Wunsch. Die Antriebsauslegung folgt der Fahrmechanik; wenn ein Kettenglied
oder ein Zahn nachgibt, wird das Teil ersetzt oder verstärkt.

## Offene Punkte

- Zahnpaare 24:28 und 11:41 mit einem Verzahnungsrechner gegenprüfen (11 Zähne MOD 1 hat leichten
  Unterschnitt; MOD 0,8 wäre die Alternative)
- Rollwiderstandsbeiwert 0,15 ist eine Annahme; am fertigen Laufwerk mit Federwaage messen und die
  Rechnung nachziehen
- Gewicht der 158 Kettenglieder aus dem Volumen geschätzt, nicht gewogen
- Antennenposition erst nach Festlegung der Deckstruktur endgültig

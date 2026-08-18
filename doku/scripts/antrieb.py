#!/usr/bin/env python3
"""Auslegung von Antrieb und Energieversorgung, erzeugt die Zahlen aus
doku/06-antrieb-elektronik.md.

Rechnet: Gewichtsschaetzung -> Zugkraft- und Drehmomentbedarf am Triebrad ->
Fahrleistung je Gang mit dem gewaehlten Motor -> Strombudget.

Bezugsgroessen kommen aus dem Laufwerk (siehe laufwerk.py): wirksamer
Triebradradius = Teilkreis/2, Fahrweg je Triebradumdrehung = 13 Zaehne x 12 mm.
"""
import math

G = 9.81

# --- Gewichtsschaetzung ------------------------------------------------------
WEIGHTS = [
    ("Wanne + Rahmen gedruckt (PETG/ASA, ~2,5 mm Wand)", 1.30),
    ("Turm + Blende + Rohr gedruckt", 0.55),
    ("10 Laufraeder + Trieb-/Leitraeder + Stuetzrollen", 0.40),
    ("Kette, 158 Glieder", 0.45),
    ("Schuerzen, Panels, Details", 0.40),
    ("2x Fahrmotor mit Getriebe", 0.60),
    ("Turmantrieb + Hoehenrichtung", 0.20),
    ("BB-Einheit", 0.15),
    ("Akku 3S Li-Ion", 0.55),
    ("Elektronik, Kabel, Lautsprecher", 0.25),
    ("Wellen, Lager, Schrauben, Federstahl", 0.45),
]
DESIGN_MASS = 7.0          # Auslegungsmasse mit Reserve

# --- Fahrzeug / Laufwerk -----------------------------------------------------
SPROCKET_R = 0.02507       # wirksamer Radius = Teilkreis/2 [m]
TRAVEL_PER_REV = 13 * 12 / 1000.0    # [m]
CONTACT_LEN = 0.256       # Aufstandslaenge [m]
TRACK_GAUGE = 0.2346      # Abstand der Kettenmitten [m]
F_ROLL = 0.15             # Rollwiderstandsbeiwert Kettenlaufwerk
MU_LAT = 0.6              # Querreibung beim Wenden auf der Stelle

# --- Motor: 37D-Klasse, 12 V, 19:1 (Pololu 37Dx52L) --------------------------
MOTOR_N0 = 530.0          # Leerlaufdrehzahl [1/min]
MOTOR_STALL = 0.83        # Stall-Moment [Nm] (8,5 kg*cm)
MOTOR_I_STALL = 5.5       # Stall-Strom [A]
MOTOR_I0 = 0.2            # Leerlaufstrom [A]
MOTOR_M_CONT = 0.98       # Herstellergrenze Dauerlast am Getriebeausgang [Nm]
ETA = 0.9                 # Wirkungsgrad Zweiganggetriebe

GEARS = [("hoch", 1.167), ("niedrig", 3.73)]

PEAK_LOADS = [("2x Fahrmotor Stall", 2 * MOTOR_I_STALL), ("Turmantrieb", 1.5),
              ("BB-Einheit", 3.0), ("Servos", 2.0), ("Elektronik/Sound", 1.0)]
PACK_V = 11.1
PACK_AH = 15.0
CRUISE_A = 2.1


def load_cases(mass):
    """Zugkraft je Seite [N] fuer die Auslegungsfaelle."""
    w = mass * G
    a30 = math.atan(0.30)
    return [
        ("Ebene rollen", F_ROLL * w / 2),
        ("Steigung 30 % (16,7 Grad)", (w * math.sin(a30) + F_ROLL * w * math.cos(a30)) / 2),
        ("Steigung 100 % (45 Grad)", (w * math.sin(math.pi / 4) + F_ROLL * w * math.cos(math.pi / 4)) / 2),
        ("Wenden auf der Stelle", MU_LAT * w * CONTACT_LEN / 4 / TRACK_GAUGE + F_ROLL * w / 2),
    ]


def main():
    print("== Gewichtsschaetzung ==")
    for name, kg in WEIGHTS:
        print("  %-50s %5.2f kg" % (name, kg))
    print("  %-50s %5.2f kg   -> Auslegung auf %.1f kg"
          % ("Summe", sum(kg for _, kg in WEIGHTS), DESIGN_MASS))

    print("\n== Bedarf am Triebrad, je Seite, %.1f kg ==" % DESIGN_MASS)
    cases = load_cases(DESIGN_MASS)
    for name, f in cases:
        print("  %-26s F = %5.1f N   M = %.3f Nm" % (name, f, f * SPROCKET_R))

    print("\n== Fahrleistung je Gang (Motor: %.0f 1/min, Stall %.2f Nm, %.1f A) =="
          % (MOTOR_N0, MOTOR_STALL, MOTOR_I_STALL))
    for name, ratio in GEARS:
        v_max = MOTOR_N0 / ratio * TRAVEL_PER_REV / 60
        print("  Gang %-8s (%.3f:1)  v_max = %.2f m/s = %.1f km/h "
              "(masztaeblich %.0f km/h), M_dauer = %.2f Nm"
              % (name, ratio, v_max, v_max * 3.6, v_max * 3.6 * 11, MOTOR_M_CONT * ratio * ETA))
        for case, f in cases:
            m_motor = f * SPROCKET_R / (ratio * ETA)
            if m_motor > MOTOR_STALL:
                print("      %-26s ueberlastet (%.3f Nm > Stall)" % (case, m_motor))
                continue
            rpm = MOTOR_N0 * (1 - m_motor / MOTOR_STALL)
            v = rpm / ratio * TRAVEL_PER_REV / 60
            amps = MOTOR_I0 + (MOTOR_I_STALL - MOTOR_I0) * m_motor / MOTOR_STALL
            watts = m_motor * 2 * math.pi * rpm / 60
            print("      %-26s v = %.2f m/s, %.1f A je Motor, %.1f W mech."
                  % (case, v, amps, watts))

    print("\n== Strombudget ==")
    for name, amps in PEAK_LOADS:
        print("  %-22s %5.1f A" % (name, amps))
    peak = sum(a for _, a in PEAK_LOADS)
    print("  %-22s %5.1f A  = %.0f W bei %.1f V" % ("Spitze gesamt", peak, peak * PACK_V, PACK_V))
    print("  Fahrbetrieb %.1f A -> mit %.0f Ah rund %.1f h" % (CRUISE_A, PACK_AH, PACK_AH / CRUISE_A))


if __name__ == "__main__":
    main()

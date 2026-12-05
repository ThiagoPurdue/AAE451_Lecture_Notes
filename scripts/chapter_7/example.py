"""The example of Chapter 7: the avionics and electronics of the survey aircraft, where they
sit, the servos, the two supplies and the wiring, with the equations of the chapter.

The aircraft is the invented survey aircraft of Chapters 1 to 5. Its geometry, its speeds
and its two centers of gravity come from chapter_5/example.py and chapter_2/example.py, its
takeoff mass and its time in the air from the values Chapter 3 prints
(chapter_3/values.json), its motor, propeller and battery from Chapter 6. Every position, every servo, the speed controller, the receiver, the
camera box, the structure, every limit and every mount of this module is invented for these
notes. None of it is a given of the course RFP and none is a value of an aircraft designed
for it.

Published data (the one set of real numbers in the chapter): the size, mass, supply voltage
and current of the flight controller, the power module, the GPS unit and the airspeed
sensor, from the manufacturer's pages (PUBLISHED below, with the address of each page), and
the wire gauge relation of ASTM B258 with the resistivity and density of annealed copper.

PROP holds every propulsion input of the chapter, and every one is read from Chapter 6:
the dict CH7 of chapter_6/example.py (the pack, its energy and its mass, the propeller
diameter, the peak current and power, the rating of the speed controller, the motor mass and
the maximum level speed) and, for the two values CH7 does not carry, what page 6.3 prints
(chapter_6/values.json: the battery current in the climb and the times of the warm-up and of
the takeoff at full throttle). The current at full throttle on a full pack at the maximum level
speed comes from the model of chapter_6/example.py (operate_pack). The servo
loads, the wiring, the rating of the battery leads and the power limit of the RFP are checked
at full throttle on a fully charged pack, the worst case of Chapter 6: its current, its power
and its maximum level speed. Chapter 6 gives no size for the motor or the pack: the two boxes
and their positions are invented here.

One datum for every position: x from the nose of the fuselage, positive aft; y from the
plane of symmetry, positive to the right of the pilot's view (the right wing); z from the
fuselage centerline, positive up. A position is the center of the item's box. Lengths in
meters, sizes in millimeters (length along x, width along y, height along z), masses in
grams, unless a name says otherwise.
"""
import json
import math
from pathlib import Path

import numpy as np

from figkit import fmt, fmt_dec
from chapter_2.example import EX
from chapter_5.example import GEO, SEC, B as B5, N as N5, num, chord, trim, tail_lift
from chapter_6 import example as E6
from chapter_6.example import CH7 as C6

G0 = EX["g"]
_C3 = json.loads((Path(__file__).resolve().parents[1] / "chapter_3" / "values.json").read_text(encoding="utf-8"))
C3 = _C3["takeoff-weight"]          # what page 3.3 prints: W0, kg-total
C3E = _C3["mission-energy"]         # what page 3.2 prints: T-air
C6P = json.loads((Path(__file__).resolve().parents[1] / "chapter_6" / "values.json").read_text(encoding="utf-8"))["matching"]
#                                     what page 6.3 prints: climb-IB, E-warmup-t, E-takeoff-t (not in CH7)


# ------------------------------------------------------------ propulsion inputs of this chapter
# Every value is read from Chapter 6. Nothing here is typed twice.
PROP = dict(
    cells=C6["cells"],                                    # cells in series
    V_cell_nom=E6.PACK["V_cell"], V_cell_full=E6.PACK["V_cell_full"],      # V, one lithium polymer cell
    U_nom=C6["pack_voltage_nominal_V"],                   # V, nominal pack voltage
    U_full=C6["pack_voltage_full_V"],                     # V, pack fully charged
    capacity_Ah=C6["pack_capacity_Ah"],
    E_Wh=C6["pack_energy_Wh"],                            # Wh, energy of the pack
    battery_g=1000.0 * C6["pack_mass_kg"],                # g, mass of the pack
    # the worst case of Chapter 6: full throttle on a fully charged pack. The wiring, the rating of
    # the battery leads and the power limit of the RFP are checked with these two.
    I_peak=C6["peak_battery_current_full_pack_A"],        # A
    P_el=C6["peak_electrical_power_full_pack_W"],         # W
    # the same point with the nominal voltage at the speed controller (not printed in Chapter 7)
    I_peak_nom=C6["peak_battery_current_A"], P_el_nom=C6["peak_electrical_power_W"],
    esc_A=C6["speed_controller_current_A"],               # A, rating of the speed controller
    motor_g=1000.0 * C6["motor_mass_kg"],                 # g
    D_prop=C6["propeller_diameter_m"],                    # m, propeller diameter
    # maximum level speed on a fully charged pack: the speed page 6.3 names for the loads of later chapters
    V_max=C6["max_level_speed_full_pack_m_s"],            # m/s
    V_max_nom=C6["max_level_speed_m_s"],                  # m/s, with the nominal voltage at the speed controller (not printed)
    t_warmup=num(C6P["E-warmup-t"]),                      # s, warm-up at full throttle on the ground (page 6.3)
    t_takeoff=num(C6P["E-takeoff-t"]),                    # s, takeoff at full throttle (page 6.3)
    I_climb=num(C6P["climb-IB"]),                         # A, BATTERY current in the climb (page 6.3)
    # A, battery current at full throttle on a full pack at the maximum level speed (the model of Chapter 6)
    I_full_at_Vmax=(lambda o: o["PB"] / o["Vb"])(E6.operate_pack(E6.v_max(Voc=E6.V_FULL))),
    # boxes of the two propulsion parts: Chapter 6 gives no sizes, so sizes and positions are INVENTED
    motor=dict(size=(45, 36, 36), pos=(0.035, 0.0, 0.0)),
    battery=dict(size=(138, 43, 30), pos=(0.154, 0.0, 0.015)),
)
assert PROP["U_full"] == PROP["cells"] * PROP["V_cell_full"] and abs(PROP["U_nom"] - PROP["cells"] * PROP["V_cell_nom"]) < 1e-9
assert abs(PROP["E_Wh"] - PROP["U_nom"] * PROP["capacity_Ah"]) < 0.006, "the energy page 6.3 prints is the pack of chapter_6.example"
assert PROP["I_peak_nom"] <= PROP["I_peak"] < PROP["esc_A"] and PROP["P_el_nom"] <= PROP["P_el"]
assert PROP["V_max_nom"] <= PROP["V_max"], "the servo loads use the higher of the two maximum level speeds"
assert abs(PROP["E_Wh"] - num(C6P["E-pack"])) < 0.006 and abs(PROP["battery_g"] - 1000.0 * num(C6P["m-pack"])) < 0.6, \
    "the pack of CH7 is the pack page 6.3 prints"

# --------------------------------------------------------------------------- published data
# Read from the manufacturer's pages (Holybro). size mm, mass g, supply range V, current A.
PUBLISHED = {
    "Flight controller": dict(model="Pixhawk 6C, plastic case", size=(84.8, 44.0, 12.4), mass=34.6, vmax=6.0,
                              url="https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification"),
    "Power module": dict(model="PM02 V3", size=(25.0, 25.0, 10.0), mass=20.0, out_V=5.2, out_A=3.0, cont_A=60.0,
                         lead_awg=12, lead_cont_A=30.0, lead_burst_A=60.0,
                         wire_url="https://docs.holybro.com/power-module-and-pdb/power-module/connector-and-wire-rating",
                         url="https://docs.holybro.com/power-module-and-pdb/power-module-comparison"),
    "GPS unit": dict(model="M9N", size=(50.0, 50.0, 14.4), mass=32.0, vmin=4.7, vmax=5.2, current=0.2,
                     cable_m=0.27, url="https://holybro.com/products/m9n-gps"),
    "Airspeed sensor": dict(model="MS5525DSO", size=(22.0, 20.0, 11.4), mass=2.6, vmin=4.75, vmax=5.25,
                            current=0.0014, tube_m=0.40,
                            url="https://holybro.com/products/digital-air-speed-sensor-ms5525dso"),
}
P = PUBLISHED

# ------------------------------------------------------------------- the register (invented)
# name: kind, mass g, size mm (L, W, H), position m (x, y, z), supply, current A (highest: the
# stall current for a servo), supply range V, inside the fuselage, source ("published" or "invented")
# case: the case alone (L, W, H); tabs_mm: its length over the two mounting tabs, the installed
# length; arm_mm: the distance a between the two screws; h_mm: the height of the output shaft above
# the strips the servo is screwed to. The stall current and the time for 60 degrees are datasheet
# values at the higher voltage, 6.0 V.
SERVO_SMALL = dict(mass=14.0, case=(23, 24, 12), tabs_mm=33, T=(2.6, 3.1), I_stall=0.7, t60=0.12, travel=60.0, arm_mm=28.0,
                   h_mm=8.0)
SERVO_LARGE = dict(mass=22.0, case=(30, 28, 13), tabs_mm=41, T=(5.0, 6.0), I_stall=0.9, t60=0.14, travel=60.0, arm_mm=36.0,
                   h_mm=10.0)
for _sv in (SERVO_SMALL, SERVO_LARGE):
    _sv["size"] = (_sv["tabs_mm"],) + _sv["case"][1:]
    assert _sv["case"][0] < _sv["arm_mm"] < _sv["tabs_mm"], "the screws are in the tabs, outside the case"
# what the register adds to a published case for what leaves it (invented): mm at EACH end, along x
ALLOW = {"Flight controller": 15.0, "Power module": 8.0}


def installed(name, case):
    """Installed size (mm): the case plus the allowance at each end along x."""
    a = ALLOW.get(name, 0.0)
    return (case[0] + 2.0 * a,) + tuple(case[1:])


def z_on_wing(y):
    """Height (m) of an item on the wing at spanwise station y: the wing root height plus the dihedral."""
    return GEO["z_wing"] + abs(y) * math.tan(math.radians(GEO["dihedral_deg"]))
SERVO_V = (4.8, 6.0)                       # V, the two voltages of the (invented) servo datasheet
KGF_CM = 100.0 / G0 / 100.0                # kgf cm per N cm:  1 kgf cm = 9.81 N cm
Y_AIL = 0.5 * (GEO["y_a"][0] + GEO["y_a"][1]) * N5("b") / 2.0      # middle of one aileron, m
Y_PITOT = 0.35                             # m from the centerline, on the right wing
X_SERVO_AIL = 0.350

ITEMS = [
    # name, mass, size, position, supply, current, (vmin, vmax), inside, source
    ("Speed controller", 48.0, (55, 27, 12), (0.092, 0.0, -0.034), "battery", None, None, True, "invented"),
    ("Power module", P["Power module"]["mass"], installed("Power module", P["Power module"]["size"]), (0.150, 0.0, -0.030),
     "battery", None, None, True, "published"),
    ("Flight controller", P["Flight controller"]["mass"], installed("Flight controller", P["Flight controller"]["size"]),
     (0.400, 0.0, 0.0),
     "controller", 0.5, (None, P["Flight controller"]["vmax"]), True, "published"),
    ("Receiver", 6.0, (30, 20, 8), (0.470, 0.0, -0.020), "controller", 0.1, (3.5, 10.0), True, "invented"),
    ("GPS unit", P["GPS unit"]["mass"], P["GPS unit"]["size"], (0.545, 0.0, 0.0672), "controller",
     P["GPS unit"]["current"], (P["GPS unit"]["vmin"], P["GPS unit"]["vmax"]), False, "published"),
    ("Airspeed sensor", P["Airspeed sensor"]["mass"], P["Airspeed sensor"]["size"], (0.330, Y_PITOT, z_on_wing(Y_PITOT)),
     "controller", P["Airspeed sensor"]["current"], (P["Airspeed sensor"]["vmin"], P["Airspeed sensor"]["vmax"]),
     False, "published"),
    ("Pitot probe", 9.0, (100, 6, 6), (0.215, Y_PITOT, z_on_wing(Y_PITOT)), "none", 0.0, None, False, "invented"),
    ("Right aileron servo", SERVO_SMALL["mass"], SERVO_SMALL["size"], (X_SERVO_AIL, Y_AIL, z_on_wing(Y_AIL)), "servo",
     SERVO_SMALL["I_stall"], SERVO_V, False, "invented"),
    ("Left aileron servo", SERVO_SMALL["mass"], SERVO_SMALL["size"], (X_SERVO_AIL, -Y_AIL, z_on_wing(Y_AIL)), "servo",
     SERVO_SMALL["I_stall"], SERVO_V, False, "invented"),
    ("Elevator servo", SERVO_SMALL["mass"], SERVO_SMALL["size"], (0.715, 0.022, 0.0), "servo",
     SERVO_SMALL["I_stall"], SERVO_V, True, "invented"),
    ("Rudder servo", SERVO_LARGE["mass"], SERVO_LARGE["size"], (0.760, -0.024, 0.0), "servo",
     SERVO_LARGE["I_stall"], SERVO_V, True, "invented"),
]
NAMES = [it[0] for it in ITEMS]
# the first place tried for the flight controller: on a shelf above the camera, at the station of
# the center of gravity
FC_FIRST = (0.308, 0.0, 0.016)
# what is not avionics but takes room: the two propulsion parts, the payload and the structure
CAMERA = dict(mass=1000.0 * 0.7, size=(90, 56, 56), pos=(0.277, 0.0, -0.015))
STRUCTURE = [
    # name, size mm, position m, blocks radio (metal or carbon)
    ("Wing spar", (10, 1000.0 * N5("b"), 10), (GEO["x_qc"], 0.0, 0.060), True),
    ("Wing mount", (70, 60, 14), (GEO["x_qc"], 0.0, 0.036), False),
]
LIMITS = dict(                    # the limits of the placement rules of the example (invented)
    slipstream=0.05,              # m, pitot probe outside the edge of the propeller disk by
    pitot_ahead=0.30,             # local chords, pitot tip ahead of the leading edge
    pitot_tip=0.10,               # m, pitot probe inboard of the wing tip by
    sky=0.0,                      # m, GPS unit behind the trailing edge of a wing above it
    hot=0.15,                     # m, GPS unit and receiver from the items on the battery supply
    radio=0.05,                   # m, GPS unit and receiver from metal or carbon structure
    fc_cg=0.10,                   # m, flight controller from the center-of-gravity range
    clearance=0.005,              # m, between any two boxes
)
WALL = 0.002                      # m, thickness of the fuselage shell

# ----------------------------------------------------------------------- mounts (invented)
MOUNT = dict(n=6.0, FS=1.5,       # load factor assumed for the mounts until Chapter 8, factor of safety
             shear=50.0)          # N, shear that one screw of a servo mount carries (invented)
MOUNTS = [
    # item, how it is held, capacity N in pull (from a datasheet or a pull test; invented here)
    ("Battery", "strap around the tray", 60.0),
    ("Flight controller", "four pads of foam tape on the tray", 12),
    ("Right aileron servo", "two screws into a plywood strip", 40.0),
    ("Rudder servo", "two screws into a hardwood block", 60.0),
]

# ------------------------------------------------------------- servos and linkages (invented)
LINK = dict(eta=0.90, K=1.5)       # linkage efficiency, design factor on the servo torque
RAIL = dict(servo_V=5.0, servo_A=4.0, linear=False, controller_V=P["Power module"]["out_V"],
            controller_A=P["Power module"]["out_A"])
# surface: servo, arm on the servo (mm), control horn on the surface (mm), number of servos
SURFACES = {
    "Aileron": dict(servo=SERVO_SMALL, r_s=10.0, r_h=16.0, n=1),
    "Elevator": dict(servo=SERVO_SMALL, r_s=10.0, r_h=19.0, n=1),
    "Rudder": dict(servo=SERVO_LARGE, r_s=10.0, r_h=19.0, n=1),
}
ELEVATOR_FIRST = dict(r_s=10.0, r_h=15.0)     # the first linkage of the elevator, which fails at the rail voltage
TRAVEL_RESERVE = 5.0                          # deg of servo travel kept in reserve at the largest surface angle (invented)
GUST = 5.0                                    # m/s, a side gust on the fin at the maximum level speed (invented)
CAMBER_AT = 0.40                              # chord position of the highest camber of the mean line used for the aileron

# ------------------------------------------------------------------------- wiring (invented)
WIRE = dict(rho=1.724e-8,          # ohm m, annealed copper at 20 deg C (the international standard value)
            density=8890.0,        # kg/m^3, annealed copper
            k_ins=1.6,             # mass of an insulated wire over the mass of its copper (course value)
            loop=0.05,             # m, service loop added to every run
            drop=0.03)             # largest voltage drop allowed in a run, share of its supply
AVG = dict(servo_A=0.15)           # A, average current of one servo in flight (invented)
# run, from, to, supply, cores, conductors that carry the current (2: out and back), current A,
# gauge AWG, supplied length m (None: made to length), undone at each assembly
RUNS = [
    ("R1", "Battery", "Power module", "battery", 2, None, 12, None, True),
    ("R2", "Power module", "Speed controller", "battery", 2, None, 12, None, False),
    ("R3", "Speed controller", "Motor", "battery", 3, None, 14, None, False),
    ("R4", "Power module", "Flight controller", "controller", 6, 0.8, 26, 0.35, False),
    ("R5", "Flight controller", "GPS unit", "controller", 10, 0.2, 28, P["GPS unit"]["cable_m"], False),
    ("R6", "Flight controller", "Airspeed sensor", "controller", 4, P["Airspeed sensor"]["current"], 28, 0.30, True),
    ("R7", "Flight controller", "Receiver", "controller", 3, 0.1, 28, 0.15, False),
    ("R8", "Speed controller", "Flight controller", "servo", 3, 3.0, 22, 0.40, False),
    ("R9", "Flight controller", "Right aileron servo", "servo", 3, 0.7, 26, 0.25, True),
    ("R10", "Flight controller", "Left aileron servo", "servo", 3, 0.7, 26, 0.25, True),
    ("R11", "Flight controller", "Elevator servo", "servo", 3, 0.7, 26, 0.25, False),
    ("R12", "Flight controller", "Rudder servo", "servo", 3, 0.9, 26, 0.25, False),
]
TUBE = ("T1", "Pitot probe", "Airspeed sensor", P["Airspeed sensor"]["tube_m"])   # two tubes, no copper
GAUGES = (10, 12, 14, 16, 18, 20, 22, 24, 26, 28)


# ============================================================================= geometry
def item(name):
    """dict of one box by name: an item of the register, "Motor", "Battery", "Camera" or a
    structural member."""
    for n, mass, size, pos, supply, cur, vr, inside, src in ITEMS:
        if n == name:
            return dict(name=n, mass=mass, size=size, pos=pos, supply=supply, current=cur, vrange=vr, inside=inside,
                        source=src)
    if name == "Motor":
        return dict(name=name, mass=PROP["motor_g"], size=PROP["motor"]["size"], pos=PROP["motor"]["pos"], supply="battery")
    if name == "Battery":
        return dict(name=name, mass=PROP["battery_g"], size=PROP["battery"]["size"], pos=PROP["battery"]["pos"],
                    supply="battery")
    if name == "Camera":
        return dict(name=name, mass=CAMERA["mass"], size=CAMERA["size"], pos=CAMERA["pos"], supply=None)
    for n, size, pos, blocks in STRUCTURE:
        if n == name:
            return dict(name=n, mass=None, size=size, pos=pos, supply=None, blocks=blocks)
    raise KeyError(name)


def gap(a, b):
    """Clearance (m) between two boxes: the largest of the three gaps along x, y and z. Negative
    when the boxes share space. a and b are dicts with pos (m) and size (mm)."""
    return max(abs(a["pos"][k] - b["pos"][k]) - (a["size"][k] + b["size"][k]) / 2000.0 for k in range(3))


def gaps(a, b):
    """The three gaps (m) along x, y and z."""
    return tuple(abs(a["pos"][k] - b["pos"][k]) - (a["size"][k] + b["size"][k]) / 2000.0 for k in range(3))


def x_le(y):
    """Station of the wing leading edge at spanwise station y (m)."""
    return GEO["x_qc"] - 0.25 * float(chord(y))


X_LEMAC = GEO["x_qc"] - 0.25 * N5("mac")
X_CG = tuple(X_LEMAC + c * N5("mac") for c in GEO["x_cg"])       # forward (camera on board), aft
X_TE_ROOT = GEO["x_qc"] + 0.75 * N5("cr")
# the camera is at the station that gives the two centers of gravity of Chapter 5
_m0 = GEO["W0"] / G0
assert abs((_m0 * X_CG[0] - CAMERA["mass"] / 1000.0 * CAMERA["pos"][0]) / (_m0 - CAMERA["mass"] / 1000.0) - X_CG[1]) < 5e-4, \
    "taking the camera out moves the center of gravity from the forward to the aft position of Chapter 5"
PARTS = NAMES + ["Motor", "Battery", "Camera"]                    # boxes that are parts, not structure
HOT = ["Motor", "Battery"] + [n for n in NAMES if item(n)["supply"] == "battery"]


def all_pairs():
    """Every pair of boxes except structure with structure: (gap, name, name), smallest first."""
    names = PARTS + [s[0] for s in STRUCTURE]
    out = []
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if a in PARTS or b in PARTS:
                out.append((gap(item(a), item(b)), a, b))
    return sorted(out)


def inner_radius(x):
    """Inner radius (m) of the fuselage at station x: a cylinder with rounded (hemispherical) ends."""
    R, L = GEO["d_f"] / 2.0, GEO["l_f"]
    d = max(R - x, x - (L - R), 0.0)
    return math.sqrt(max(R * R - d * d, 0.0)) - WALL


def room_inside(name):
    """Smallest distance (m) from a box inside the fuselage to the inner wall, at both ends of the box."""
    it = item(name)
    y = abs(it["pos"][1]) + it["size"][1] / 2000.0
    z = abs(it["pos"][2]) + it["size"][2] / 2000.0
    ends = (it["pos"][0] - it["size"][0] / 2000.0, it["pos"][0] + it["size"][0] / 2000.0)
    return min(inner_radius(x) for x in ends) - math.hypot(y, z)


INSIDE_BOXES = [n for n in NAMES if item(n)["inside"]] + ["Motor", "Battery", "Camera"]     # every box inside the fuselage


# ========================================================================== hinge moment
def _theta(E):
    return math.acos(2.0 * E - 1.0)


def ch_alpha(E):
    """Hinge-moment coefficient per rad of angle of attack: thin-airfoil theory, plain flap of
    chord fraction E, referred to q c_f^2 per unit span (closed form)."""
    t = _theta(E)
    I = math.cos(t) * (math.pi - t - math.sin(t)) + math.sin(t) - (math.pi - t) / 2.0 + math.sin(2.0 * t) / 4.0
    return -I / E ** 2


def ch_delta(E, n=40001):
    """Hinge-moment coefficient per rad of deflection (trailing edge down positive): thin-airfoil
    theory, plain flap of chord fraction E, referred to q c_f^2 per unit span. The load of
    the deflected flap is the closed form of its sine series, integrated over the flap."""
    t = _theta(E)
    th = np.linspace(t, math.pi, n)[1:-1]
    series = np.log(np.abs(np.sin((th + t) / 2.0) / np.sin((th - t) / 2.0))) / math.pi
    f = (math.cos(t) - np.cos(th)) * ((math.pi - t) / math.pi * (1.0 + np.cos(th)) + np.sin(th) * series)
    f = np.concatenate([[0.0], f, [0.0]])
    return -float(np.sum(0.5 * (f[1:] + f[:-1])) * (math.pi - t) / (n - 1)) / E ** 2


def _ch_delta_series(E, terms=4000, n=20001):
    """The same coefficient from the sine series itself (the check of ch_delta)."""
    t = _theta(E)
    th = np.linspace(t, math.pi, n)
    k = np.arange(1, terms + 1)[:, None]
    s = np.sum(2.0 / (k * math.pi) * np.sin(k * t) * np.sin(k * th[None, :]), axis=0)
    f = (math.cos(t) - np.cos(th)) * ((math.pi - t) / math.pi * (1.0 + np.cos(th)) + np.sin(th) * s)
    return -float(np.sum(0.5 * (f[1:] + f[:-1])) * (math.pi - t) / (n - 1)) / E ** 2


def _ch_alpha_numeric(E, n=20001):
    t = _theta(E)
    th = np.linspace(t, math.pi, n)
    f = (math.cos(t) - np.cos(th)) * (1.0 + np.cos(th))
    return -float(np.sum(0.5 * (f[1:] + f[:-1])) * (math.pi - t) / (n - 1)) / E ** 2


for _E in (0.25, 0.35):
    assert abs(ch_delta(_E) - _ch_delta_series(_E)) < 2e-3, "the two evaluations of the flap term agree"
    assert abs(ch_alpha(_E) - _ch_alpha_numeric(_E)) < 1e-6, "the closed form of the angle-of-attack term"


def _mean_line_slope(x, m, p):
    """Slope of the NACA four-digit mean line of highest camber m at chord position p."""
    return np.where(x < p, 2.0 * m / p ** 2 * (p - x), 2.0 * m / (1.0 - p) ** 2 * (p - x))


def _fourier(slope, nmax, n=40001):
    """Thin-airfoil coefficients A0 (at zero angle of attack) and A1..An of a mean line slope function."""
    th = np.linspace(0.0, math.pi, n)
    sl = slope(0.5 * (1.0 - np.cos(th)))
    w = np.full(n, math.pi / (n - 1)); w[0] = w[-1] = 0.5 * w[1]
    A0 = -float(np.sum(sl * w)) / math.pi
    An = np.array([2.0 / math.pi * float(np.sum(sl * np.cos(k * th) * w)) for k in range(1, nmax + 1)])
    return A0, An


def ch_camber(E, slope, nmax=200, n=20001):
    """Hinge-moment coefficient at zero angle and zero angle of attack from the camber of the section:
    thin-airfoil theory, the load of the mean line integrated over the flap of chord fraction E,
    referred to q c_f^2 (trailing edge down positive)."""
    A0, An = _fourier(slope, nmax)
    t = _theta(E)
    th = np.linspace(t, math.pi, n)
    k = np.arange(1, nmax + 1)[:, None]
    f = (A0 * (1.0 + np.cos(th)) + np.sin(th) * np.sum(An[:, None] * np.sin(k * th), axis=0)) * (math.cos(t) - np.cos(th))
    w = np.full(n, (math.pi - t) / (n - 1)); w[0] = w[-1] = 0.5 * w[1]
    return -float(np.sum(f * w)) / E ** 2


def cl_camber(slope):
    """Section lift coefficient at zero angle of attack of a mean line, from thin-airfoil theory."""
    A0, An = _fourier(slope, 1)
    return math.pi * (2.0 * A0 + An[0])


def wing_camber():
    """Highest camber of the NACA mean line, with its highest camber at CAMBER_AT, that gives the
    section lift coefficient at zero angle of attack of the wing airfoil of Chapter 5."""
    lo, hi = 0.0, 0.10
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if cl_camber(lambda x: _mean_line_slope(x, mid, CAMBER_AT)) < SEC["Cl0"] else (lo, mid)
    return 0.5 * (lo + hi)


# the camber machinery reproduces the angle-of-attack slope: a flat plate at alpha is a mean line of slope -alpha
assert abs(ch_camber(0.25, lambda x: -0.1 + 0.0 * x) - 0.1 * ch_alpha(0.25)) < 1e-4, "the camber term against the closed form"
M_CAMBER = wing_camber()
CH0_AIL = ch_camber(GEO["ca_c"], lambda x: _mean_line_slope(x, M_CAMBER, CAMBER_AT))
assert CH0_AIL < 0, "a cambered wing pushes its aileron up"


def surface_geometry():
    """Chord fraction, span (m), mean chord aft of the hinge (m) and travel limits (deg, trailing
    edge down or left positive) of the three control surfaces of the Chapter 5 example."""
    b = N5("b")
    y1, y2 = (f * b / 2.0 for f in GEO["y_a"])
    c_ail = float(np.mean(chord(np.linspace(y1, y2, 201))))
    return {     # c0: the camber term of the hinge moment coefficient (the two tails have symmetric sections)
        "Aileron": dict(E=GEO["ca_c"], span=y2 - y1, cf=GEO["ca_c"] * c_ail, lim=(-GEO["da"], GEO["da"]), c0=CH0_AIL),
        "Elevator": dict(E=GEO["E"], span=N5("bt"), cf=GEO["E"] * N5("ct_t"), lim=GEO["de_lim"], c0=0.0),
        "Rudder": dict(E=GEO["cr_cv"], span=N5("hv"), cf=GEO["cr_cv"] * N5("cv"), lim=(-GEO["dr_lim"], GEO["dr_lim"]),
                       c0=0.0),
    }


def local_alpha(V):
    """Angle of attack (rad) of the wing and of the horizontal tail in trimmed level flight at
    speed V (m/s), camera on board (the forward center of gravity). The vertical tail is at zero."""
    q = 0.5 * EX["rho"] * V ** 2
    CL = GEO["W0"] / (q * N5("S"))
    xcg = GEO["x_cg"][0]
    a_deg, _ = trim(CL, xcg)
    a = math.radians(float(a_deg))
    CLw = CL - GEO["St_S"] * float(tail_lift(CL, xcg))
    eps = GEO["kappa"] * CLw / (math.pi * EX["AR"])
    return dict(Aileron=a + math.radians(GEO["iw_deg"]), Elevator=a + math.radians(GEO["it_deg"]) - eps, Rudder=0.0)


def hinge_moment(name, V, geo=None, extra_alpha=0.0):
    """Largest hinge moment (N m) of the surface at speed V over its two travel limits, with the
    terms of the coefficient at the limit that gives it: (H, delta deg, Ch_delta*delta, Ch_alpha*alpha, Ch0).
    extra_alpha (rad) adds to the local angle of attack, of the same sign as the travel limit taken
    (a gust on the fin while the rudder is at full angle the same way)."""
    s = (geo or surface_geometry())[name]
    q = 0.5 * EX["rho"] * V ** 2
    a = local_alpha(V)[name]
    best = None
    for d in s["lim"]:
        t1 = ch_delta(s["E"]) * math.radians(d)
        t2 = ch_alpha(s["E"]) * (a + math.copysign(extra_alpha, d))
        H = abs(s["c0"] + t1 + t2) * q * s["span"] * s["cf"] ** 2
        if best is None or H > best[0]:
            best = (H, d, t1, t2, s["c0"])
    return best


def servo_angle(G, delta_deg):
    """Angle (deg) the servo turns for the surface angle delta, the pushrod square to both arms at
    neutral: r_s sin(theta) = r_h sin(delta). None when the servo arm cannot reach it."""
    s = G * math.sin(math.radians(abs(delta_deg)))
    return None if s > 1.0 else math.degrees(math.asin(s))


def servo_torque(servo, V_rail):
    """Torque (N cm) the servo gives at the rail voltage: a straight line between the two
    voltages of its datasheet (kgf cm), extended a little below the lower one if needed."""
    (v1, v2), (t1, t2) = SERVO_V, servo["T"]
    return (t1 + (t2 - t1) * (V_rail - v1) / (v2 - v1)) * G0


# ================================================================================ wiring
def awg_d(g):
    """Diameter (m) of a solid conductor of gauge g (ASTM B258)."""
    return 0.127e-3 * 92.0 ** ((36.0 - g) / 39.0)


def awg_area(g):
    return math.pi * awg_d(g) ** 2 / 4.0


def awg_r(g):
    """Resistance (ohm/m) of one conductor of gauge g."""
    return WIRE["rho"] / awg_area(g)


def run_length(a, b):
    """Length of a run between two items along the airframe: the three distances along x, y
    and z, plus the service loop."""
    pa, pb = item(a)["pos"], item(b)["pos"]
    return sum(abs(pa[k] - pb[k]) for k in range(3)) + WIRE["loop"]


def run_mass(cores, g, L):
    """Mass (kg) of a run: copper of every core, times the insulation factor."""
    return cores * awg_area(g) * L * WIRE["density"] * WIRE["k_ins"]


if __name__ == "__main__":
    print("PROP", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in PROP.items()})
    print("x_cg", X_CG, "x_lemac", X_LEMAC, "TE root", X_TE_ROOT)
    for g_, a, b in all_pairs()[:8]:
        print(f"  gap {1000 * g_:7.1f} mm  {a} / {b}")
    for n in NAMES:
        if item(n)["inside"]:
            print("  room", n, round(1000 * room_inside(n), 1))
    geo = surface_geometry()
    for name in geo:
        print(name, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in geo[name].items()},
              "Ch_d", round(ch_delta(geo[name]["E"]), 4), "Ch_a", round(ch_alpha(geo[name]["E"]), 4))
        for V in (EX["V_cr"], PROP["V_max"]):
            H, d, t1, t2, c0 = hinge_moment(name, V)
            s = SURFACES[name]
            G = s["r_h"] / s["r_s"]
            print(f"   V {V:5.1f} H {100 * H:6.2f} N cm at {d:+.0f} deg (terms {t1:+.4f} {t2:+.4f}); "
                  f"servo needs {100 * H / (G * LINK['eta']) * LINK['K']:6.2f} N cm, has "
                  f"{servo_torque(s['servo'], RAIL['servo_V']):6.2f}")
    for g in GAUGES:
        print(g, round(1000 * awg_d(g), 3), "mm", round(1000 * awg_r(g), 2), "mohm/m", round(1000 * awg_area(g) * WIRE["density"], 2), "g/m")

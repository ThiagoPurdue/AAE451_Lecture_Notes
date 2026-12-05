"""The example of Chapter 3 and the equations of the first weight estimate.

The example is the survey aircraft of Chapters 1 and 2, an invented aircraft for an invented
customer. Its speeds, its drag polar, its propeller efficiencies and its design point come
from chapter_2/example.py. Everything in SIZ is invented for these notes: the payload, the
mission distances, the battery numbers and the empty weight fraction. None of it is a given
of the course RFP and none is a value of an aircraft designed for it.

HIST is the one set of real data in the chapter: the empty weight fraction of 31 aircraft
built in four earlier classes of the course, digitized from the chart that the course gives
with Assignment A3 (good to about 0.3 N and 0.004). The classes are named A to D here, in
the order they were taught.

Weights are forces, in newtons. The energy a battery stores per unit of its WEIGHT is
rho_B, in J/N: the specific energy in J/kg divided by g.
"""
import math

from chapter_2.example import EX, k_of, load_factor, ws_stall, corner

SIZ = dict(
    # the design point of Chapter 2 (point C), as page 2.3 prints it
    WS=112.3,            # N/m^2, wing loading
    WP=0.0724,           # N/W, power loading (shaft power)
    # payload (invented)
    payload_kg=0.70,     # kg, the camera and its mount
    # the design mission (invented)
    h=100,               # m, height of the survey above the field
    d_transit=1500,      # m, from the track to the field, flown twice
    n_lines=10,          # survey lines
    line=750,            # m, length of one survey line
    # the battery (invented)
    e_B=150,             # Wh/kg, specific energy of the pack
    eta_use=0.80,        # share of the capacity that is used in a flight
    eta_temp=0.95,       # share of the capacity that is left on a cool morning
    # the remaining assumptions (invented)
    eta_survey=0.60,     # propeller efficiency on a survey line, at part throttle
    N_wu=10,             # the motor runs on the ground count as this many takeoffs
    WeW0=0.72,           # empty weight fraction, from aircraft like this one
    WeW0_lo=0.68,        # the lowest and the highest of those aircraft
    WeW0_hi=0.76,
)
SPACING = 2 * EX["R"]                         # m, two survey lines are one half turn apart
N_TURNS = SIZ["n_lines"] - 1                  # half turns between the lines
PHASES = ("warmup", "takeoff", "climb", "cruise", "survey", "turn")
PHASE_NAMES = dict(warmup="Warm-up", takeoff="Takeoff", climb="Climb", cruise="Cruise out and return",
                   survey="Survey lines", turn="Turns")


def rho_B(s=SIZ, x=EX):
    """Energy stored per unit of battery weight, J/N."""
    return s["e_B"] * 3600.0 / x["g"]


def lift_to_drag(V, s=SIZ, x=EX, n=1.0, gamma=0.0):
    """q, C_L, C_D and L/D at speed V and the wing loading of the design point, at load
    factor n (a level turn) or on a climb of angle gamma (deg)."""
    q = 0.5 * x["rho"] * V ** 2
    cl = n * math.cos(math.radians(gamma)) * s["WS"] / q
    cd = x["CD0"] + k_of(x) * cl ** 2
    return q, cl, cd, cl / cd


def distances(s=SIZ, x=EX):
    """Distance flown in each airborne phase, m."""
    return dict(cruise=2.0 * s["d_transit"], survey=s["n_lines"] * s["line"],
                turn=N_TURNS * math.pi * x["R"], climb=s["h"] / math.sin(math.radians(x["gamma"])))


def fractions(s=SIZ, x=EX, ld_factor=1.0):
    """Battery weight fraction of each phase, before the capacity factors. ld_factor scales
    every lift-to-drag ratio (for the sensitivity table)."""
    rb, em = rho_B(s, x), x["eta_motor"]
    d = distances(s, x)
    V_to = x["k_TO"] * x["V_s"]
    g = math.radians(x["gamma"])
    ld = dict(cruise=lift_to_drag(x["V_cr"], s, x)[3], survey=lift_to_drag(x["V_turn"], s, x)[3],
              turn=lift_to_drag(x["V_turn"], s, x, n=load_factor(x))[3],
              climb=lift_to_drag(V_to, s, x, gamma=x["gamma"])[3])
    ld = {k: v * ld_factor for k, v in ld.items()}
    f = {}
    f["takeoff"] = (2.0 * x["s_TO"] / V_to) / (em * s["WP"] * rb)
    f["warmup"] = s["N_wu"] * f["takeoff"]
    f["climb"] = d["climb"] * (math.cos(g) / ld["climb"] + math.sin(g)) / (x["eta_cl"] * em * rb)
    f["cruise"] = d["cruise"] / (ld["cruise"] * x["eta_cr"] * em * rb)
    f["survey"] = d["survey"] / (ld["survey"] * s["eta_survey"] * em * rb)
    f["turn"] = d["turn"] * load_factor(x) / (ld["turn"] * x["eta_tu"] * em * rb)
    return f


def battery_fraction(s=SIZ, x=EX, ld_factor=1.0):
    """W_B / W_0: the sum of the phase fractions over the two capacity factors."""
    return sum(fractions(s, x, ld_factor).values()) / (s["eta_use"] * s["eta_temp"])


def takeoff_weight(s=SIZ, x=EX, ld_factor=1.0):
    """W_0 (N) from W_0 = W_e + W_B + W_P with W_e and W_B as fractions of W_0."""
    left = 1.0 - s["WeW0"] - battery_fraction(s, x, ld_factor)
    assert left > 0.0, "the empty and battery weight fractions add up to 1 or more"
    return s["payload_kg"] * x["g"] / left


assert abs(SIZ["WS"] - ws_stall(EX) / EX["margin"]) < 0.05 and abs(SIZ["WP"] - corner(EX)[1] / EX["margin"]) < 5e-5, \
    "the design point is point C of page 2.3"
assert SIZ["WeW0_lo"] < SIZ["WeW0"] < SIZ["WeW0_hi"]

# ---------------------------------------------------------------- the data of earlier classes
# (takeoff weight in N, empty weight fraction); digitized, see the module docstring
HIST = {
    "A": [(41.68, 0.8409), (42.56, 0.8631), (68.32, 0.8113), (85.20, 0.8606)],
    "B": [(25.69, 0.6315), (26.75, 0.6094), (29.24, 0.7744), (32.44, 0.6537), (33.32, 0.7079),
          (37.23, 0.6438), (39.01, 0.6611), (42.56, 0.6069), (46.65, 0.7768)],
    "C": [(54.47, 0.5626), (55.36, 0.5576), (58.20, 0.5034), (63.53, 0.6241), (63.88, 0.5970),
          (67.97, 0.6488), (68.68, 0.4246)],
    "D": [(26.75, 0.7276), (34.57, 0.7596), (34.57, 0.7818), (34.75, 0.7448), (36.35, 0.7300),
          (41.14, 0.7867), (47.18, 0.8138), (49.67, 0.8039), (50.56, 0.7547), (54.11, 0.8113),
          (56.24, 0.8409)],
}
BAND = (0.60, 0.85)                           # the band the course chart marks


def hist_all():
    return [p for pts in HIST.values() for p in pts]


def pooled_fit():
    """Least-squares line through all the aircraft: slope (per N), intercept and R^2."""
    pts = hist_all()
    n = len(pts)
    mx = sum(p[0] for p in pts) / n
    my = sum(p[1] for p in pts) / n
    sxx = sum((p[0] - mx) ** 2 for p in pts)
    sxy = sum((p[0] - mx) * (p[1] - my) for p in pts)
    syy = sum((p[1] - my) ** 2 for p in pts)
    slope = sxy / sxx
    return slope, my - slope * mx, sxy ** 2 / (sxx * syy)


if __name__ == "__main__":
    f = fractions()
    for k in PHASES:
        print(f"{k:8s} {f[k]:.5f}")
    fb = battery_fraction()
    W0 = takeoff_weight()
    print("sum", sum(f.values()), "WB/W0", fb, "W0", W0, "N", W0 / EX["g"], "kg")
    print("distances", distances(), "rho_B", rho_B())
    for V, kw in ((24, {}), (16, {}), (16, dict(n=load_factor(EX))), (14.4, dict(gamma=6))):
        print(V, kw, lift_to_drag(V, **kw))
    for k, pts in HIST.items():
        ys = [p[1] for p in pts]
        print(k, len(pts), min(p[0] for p in pts), max(p[0] for p in pts), sum(ys) / len(ys), min(ys), max(ys))
    print("pooled", pooled_fit(), "in band", sum(BAND[0] <= p[1] <= BAND[1] for p in hist_all()), len(hist_all()))

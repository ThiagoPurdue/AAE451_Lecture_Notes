"""The example of Chapter 6 and the equations of the propeller, the motor and the battery.

The example is the survey aircraft of Chapters 1 to 5, an invented aircraft for an invented
customer. Its speeds and requirements come from chapter_2/example.py, its takeoff weight,
design point and battery assumptions from chapter_3/example.py, its wing area and its drag
polar from chapter_5/example.py.

Published data: the propeller coefficients and the blade geometry in chapter_6/propdata.py
(UIUC Propeller Data Site) and the speed rule of the propeller maker (APC Propellers, RPM
limits: 150,000 divided by the diameter in inches for the thin electric series).

Invented for these notes: the motor (MOTOR), the speed controller (ESC), the battery pack
(PACK) and the bench table of the motor (BENCH). None of them is a product, a given of the
course RFP or a value of an aircraft designed for it.

Symbols: P shaft power, P_B battery power, T thrust, Q torque, n rotation speed in rev/s,
omega in rad/s, D propeller diameter, J advance ratio, K_v speed constant (rpm/V), K_t torque
constant (N m/A), R drive resistance (ohm), I motor current, I_0 no-load current, V_B pack
voltage, delta_t throttle setting (the share of the pack voltage the speed controller applies).

CH7 holds the values Chapter 7 reads: the pack (cells, voltages, capacity, energy, mass), the
propeller diameter, the peak current and peak electrical power, and the maximum level speed.
"""
import math

import numpy as np

from figkit import fmt, fmt_dec
from chapter_2.example import EX, load_factor, v_liftoff
from chapter_3 import example as c3
from chapter_5.example import GEO, N as N5, cd_trim
from chapter_6 import propdata as PD

INCH = 0.0254                  # m

PROP = "APC 11x8.5E"           # the propeller of the example
PROP_LOW = "APC 11x5.5E"       # the same diameter with less pitch, for the comparison of page 6.1
SPEED_RULE = 150000            # rpm times inches: suggested speed limit of the maker, thin electric series

# The motor (invented): what its specification page would print
MOTOR = dict(
    Kv=760,              # rpm/V, speed constant, no load
    Kv_alt=820,          # rpm/V, another winding of the same motor
    I0=1.1,              # A, no-load current
    V_I0=10,             # V, voltage at which the no-load current is quoted
    Rw=0.042,            # ohm, winding resistance
    I_max=50,            # A, maximum continuous current
    P_max=750,           # W, maximum continuous electrical power on four cells
    mass=0.170,          # kg
)
# The speed controller (invented)
ESC = dict(I_max=60, margin=1.2)     # A, continuous; margin wanted over the highest motor current
# The battery pack (invented), lithium polymer
PACK = dict(
    cells=4,
    V_cell=3.7,          # V, nominal
    V_cell_full=4.2,     # V, fully charged, no load
    capacity=3.3,        # Ah
    C_max=30,            # 1/h, highest continuous discharge rate
    R=0.028,             # ohm, internal resistance of the pack with its wires and connector
)
V_NOM = PACK["cells"] * PACK["V_cell"]            # 14.8 V
V_FULL = PACK["cells"] * PACK["V_cell_full"]      # 16.8 V

# The bench table of the motor (invented, with the scatter a real table has): static runs at
# the nominal pack voltage, measured at the input of the speed controller.
# (propeller, voltage V, current A, rotation speed rpm, thrust g)
BENCH = [
    ("APC 10x5E", 14.8, 18.7, 10120, 1450),
    ("APC 10x7E", 14.8, 23.3, 9960, 1560),
    ("APC 11x5.5E", 14.8, 23.6, 9930, 1860),
    ("APC 11x8.5E", 14.8, 36.9, 9290, 1920),
    ("APC 11x10E", 14.8, 47.4, 8900, 1730),
]
HELD_OUT = 3                   # the row of the example's propeller: never used in the fit
SHOWN_ROW = 2                  # the row whose shaft power the page works out
THRUST_LINE = 0.04             # m, the thrust line above the center of gravity in the installation example (invented)


def num(t):
    """A printed string back to a number."""
    return float(str(t).replace(",", "").replace("−", "-"))


# ------------------------------------------------------------------ propeller curves
def data(name):
    """J, C_T, C_P of the published runs of a propeller, with its static point at J = 0."""
    rows = np.array(PD.DYNAMIC[name], dtype=float)
    _, ct0, cp0, _ = PD.STATIC[name]
    return np.r_[0.0, rows[:, 0]], np.r_[ct0, rows[:, 1]], np.r_[cp0, rows[:, 2]]


N_KNOTS = 5                    # interior knots of the smooth curves through the propeller data
_CURVES = {}


def _basis(J, knots):
    """Cubic spline basis (truncated powers): continuous slope and curvature at every knot."""
    J = np.asarray(J, dtype=float)
    return np.stack([np.ones_like(J), J, J ** 2, J ** 3] + [np.clip(J - k, 0.0, None) ** 3 for k in knots], axis=-1)


def curves(name):
    """Smooth C_T(J) and C_P(J): cubic splines with N_KNOTS evenly spaced interior knots, fitted
    by least squares to the published points. Returns (a_T, a_P, knots, J_max of the data)."""
    if name not in _CURVES:
        J, CT, CP = data(name)
        knots = np.linspace(0.0, float(J.max()), N_KNOTS + 2)[1:-1]
        A = _basis(J, knots)
        _CURVES[name] = (np.linalg.lstsq(A, CT, rcond=None)[0], np.linalg.lstsq(A, CP, rcond=None)[0],
                         knots, float(J.max()))
    return _CURVES[name]


D = PD.DIAMETER[PROP] * INCH
J_MAX = curves(PROP)[3]


def _spline(J, a, knots):
    """The smooth curve with coefficients a at J: a plain sum for one number (the operating point
    is solved many thousands of times), the matrix form for an array."""
    if isinstance(J, (float, int)):
        s = float(a[0]) + J * (float(a[1]) + J * (float(a[2]) + J * float(a[3])))
        for c, k in zip(a[4:], knots):
            if J > k:
                s += float(c) * (J - float(k)) ** 3
        return s
    return _basis(J, knots) @ a


def ct(J, name=None):
    a, _, knots, _ = curves(name or PROP)
    return _spline(J, a, knots)


def cp(J, name=None):
    _, b, knots, _ = curves(name or PROP)
    return _spline(J, b, knots)


def eta_prop(J, name=None):
    J = np.asarray(J, dtype=float)
    return J * ct(J, name) / cp(J, name)


def j_zero_thrust(name=None):
    """Advance ratio at which the fitted thrust coefficient reaches zero: the first sign change
    of the fitted curve, at most 0.05 past the last data point."""
    jmax = curves(name or PROP)[3]
    J = np.linspace(0.3, jmax + 0.05, 5000)
    c = ct(J, name)
    i = int(np.argmax(c <= 0.0))
    assert c[i] <= 0.0 < c[i - 1], "the fitted thrust curve reaches zero within 0.05 of the data"
    return float(J[i - 1] + (J[i] - J[i - 1]) * c[i - 1] / (c[i - 1] - c[i]))


def eta_peak(name=None):
    """(peak propeller efficiency, its advance ratio) on the fitted curves, inside the data."""
    jmax = curves(name or PROP)[3]
    J = np.linspace(0.02, jmax, 4000)
    e = eta_prop(J, name)
    i = int(np.argmax(e))
    return float(e[i]), float(J[i])


def thrust(V, rpm, name=None):
    """Thrust (N) of a propeller at airspeed V (m/s) and a given rotation speed, sea level."""
    n = rpm / 60.0
    d = PD.DIAMETER[name or PROP] * INCH
    return ct(V / (n * d), name) * EX["rho"] * n ** 2 * d ** 4


# ------------------------------------------------------------------ the motor fit
def fit_motor():
    """Least squares for [K_t, R] in V = K_t omega + I R over the bench rows, the held-out row
    excluded. Returns (K_t, R, rms residual in V, number of rows)."""
    rows = [r for i, r in enumerate(BENCH) if i != HELD_OUT]
    A = np.array([[r[3] * 2.0 * math.pi / 60.0, r[2]] for r in rows])
    b = np.array([r[1] for r in rows])
    x = np.linalg.lstsq(A, b, rcond=None)[0]
    return float(x[0]), float(x[1]), float(np.sqrt(np.mean((A @ x - b) ** 2))), len(rows)


_kt, _r, FIT_RMS, FIT_ROWS = fit_motor()
FIT_MAX = max(abs(r[1] - (_kt * r[3] * 2.0 * math.pi / 60.0 + r[2] * _r)) for i, r in enumerate(BENCH) if i != HELD_OUT)
KT = float(fmt(_kt, 4))        # N m/A, as printed: the model uses the printed digits
R = float(fmt(_r, 3))          # ohm, as printed
I0 = MOTOR["I0"]
KV_FIT = 60.0 / (2.0 * math.pi * KT)
KV_CHECK = max(MOTOR["Kv"], KV_FIT)      # the no-load speed check takes the higher of the published and the fitted value


# ------------------------------------------------------------------ the operating point
def motor_torque(omega, thr=1.0, Vb=V_NOM):
    return KT * ((thr * Vb - KT * omega) / R - I0)


def prop_torque(omega, V=0.0):
    n = omega / (2.0 * math.pi)
    return cp(V / (n * D)) * EX["rho"] * n ** 2 * D ** 5 / (2.0 * math.pi)


def operate(V, thr=1.0, Vb=V_NOM):
    """The operating point at airspeed V (m/s), throttle setting thr and pack voltage Vb: the
    rotation speed at which the motor torque equals the propeller torque, and what follows.
    Returns None when that point lies outside the propeller data (J above J_MAX)."""
    hi = thr * Vb / KT
    lo = max(2.0 * math.pi * V / (D * J_MAX), 1e-3 * hi)
    f = lambda w: motor_torque(w, thr, Vb) - prop_torque(w, V)      # noqa: E731
    if not (lo < hi and f(lo) > 0.0 and f(hi) < 0.0):
        return None
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) > 0.0 else (lo, mid)
    w = 0.5 * (lo + hi)
    n = w / (2.0 * math.pi)
    J = V / (n * D)
    P = float(cp(J)) * EX["rho"] * n ** 3 * D ** 5
    I = P / (KT * w) + I0
    T = float(ct(J)) * EX["rho"] * n ** 2 * D ** 4
    PB = thr * Vb * I
    return dict(rpm=60.0 * n, omega=w, J=J, T=T, Q=P / w, P=P, I=I, PB=PB, eta_p=T * V / P, eta_m=P / PB, thr=thr)


def throttle_for(V, T_req, Vb=V_NOM):
    """Throttle setting at which the thrust at airspeed V is T_req."""
    lo, hi = 0.15, 1.0
    top = operate(V, 1.0, Vb)
    assert top is not None and top["T"] >= T_req, "the thrust required is above the full-throttle thrust"
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        o = operate(V, mid, Vb)
        lo, hi = (mid, hi) if (o is None or o["T"] < T_req) else (lo, mid)
    return hi


# ------------------------------------------------------------------ the aircraft
W0 = GEO["W0"]
S = N5("S")
X_CG = GEO["x_cg"][0]          # the forward loading (camera on board): the higher trim drag


def polar(V, n=1.0, gamma=0.0):
    """q, C_L and trimmed C_D at speed V, load factor n, climb angle gamma (deg)."""
    q = 0.5 * EX["rho"] * V ** 2
    CL = n * math.cos(math.radians(gamma)) * W0 / (q * S)
    return q, CL, float(cd_trim(CL, X_CG))


def drag(V, n=1.0, gamma=0.0):
    q, _, CD = polar(V, n, gamma)
    return q * S * CD


_ROLLS = {}


def ground_roll(Vb=V_NOM, dt=0.001, Voc=None):
    """Ground roll at full throttle from rest to the liftoff speed, by integration of
    m dV/dt = T - D - mu (W - L). With Vb the voltage at the speed controller is held at Vb; with
    Voc the pack has that open-circuit voltage and the voltage at the speed controller is Voc
    less the current times the resistance of the pack (operate_pack). Returns distance, time,
    the mean thrust over the distance, the mean battery power over the time, and the distance
    and speed along the roll (every 0.02 s, with the end point) for a figure."""
    key = (Vb, dt, Voc)
    if key in _ROLLS:
        return _ROLLS[key]
    m = W0 / EX["g"]
    VTO = v_liftoff(EX)
    CDG = N5("CD0") + N5("K") * EX["CLG"] ** 2
    V = s = t = work = energy = 0.0
    path, i = [(0.0, 0.0)], 0
    while V < VTO:
        o = operate(V, 1.0, Vb) if Voc is None else operate_pack(V, Voc)
        q = 0.5 * EX["rho"] * V * V * S
        a = (o["T"] - q * CDG - EX["mu"] * (W0 - q * EX["CLG"])) / m
        ds = V * dt + 0.5 * a * dt * dt
        work += o["T"] * ds
        energy += o["PB"] * dt
        s += ds
        V += a * dt
        t += dt
        i += 1
        if i % 20 == 0:
            path.append((s, V))
    path.append((s, V))
    _ROLLS[key] = dict(s=s, t=t, T_mean=work / s, PB_mean=energy / t, path=np.array(path))
    return _ROLLS[key]


_VMAX = {}


def v_max(Vb=V_NOM, Voc=None):
    """Maximum level speed: where the full-throttle thrust equals the trimmed drag. With Voc the
    pack has that open-circuit voltage and sags under the current (operate_pack)."""
    if (Vb, Voc) in _VMAX:
        return _VMAX[(Vb, Voc)]
    lo, hi = EX["V_cr"], 45.0
    run = (lambda V: operate(V, 1.0, Vb)) if Voc is None else (lambda V: operate_pack(V, Voc))      # noqa: E731
    f = lambda V: (run(V) or dict(T=-1.0))["T"] - drag(V)      # noqa: E731
    assert f(lo) > 0.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) > 0.0 else (lo, mid)
    _VMAX[(Vb, Voc)] = 0.5 * (lo + hi)
    return _VMAX[(Vb, Voc)]


def full_throttle_peak(Vb=V_NOM):
    """Highest motor current and battery power at full throttle between rest and the maximum level speed."""
    Vs = np.linspace(0.0, v_max(Vb), 400)
    pts = [operate(float(V), 1.0, Vb) for V in Vs]
    i = int(np.argmax([p["I"] for p in pts]))
    return dict(I=pts[i]["I"], PB=max(p["PB"] for p in pts), V=float(Vs[i]))


def operate_pack(V, Voc=V_FULL):
    """Full throttle on a pack of open-circuit voltage Voc: the voltage at the speed controller is
    Voc less the current times the resistance of the pack, found by repeated substitution."""
    Vb = Voc
    for _ in range(60):
        o = operate(V, 1.0, Vb)
        if o is None:
            return None
        new = Voc - o["I"] * PACK["R"]
        done = abs(new - Vb) < 1e-10
        Vb = new
        if done:
            break
    o = operate(V, 1.0, Vb)
    o["Vb"] = Vb
    return o


def full_pack_peak():
    """Highest motor current and battery power at full throttle on a fully charged pack, between
    rest and the maximum level speed: the worst case for the current and power checks. rpm_max
    is the highest rotation speed with the propeller on over the same range."""
    Vs = np.linspace(0.0, v_max(Voc=V_FULL), 200)          # up to the maximum level speed on a full pack
    pts = [operate_pack(float(V)) for V in Vs]
    i = int(np.argmax([p["I"] for p in pts]))
    return dict(I=pts[i]["I"], PB=max(p["PB"] for p in pts), V=float(Vs[i]), Vb=pts[i]["Vb"], rpm=pts[i]["rpm"],
                rpm_max=max(p["rpm"] for p in pts))


CONDITIONS = ("climb", "turn", "survey", "cruise")          # the airborne segments of Chapter 3, in page order
COND_NAMES = dict(takeoff="Takeoff", climb="Climb", turn="Turns", survey="Survey lines", cruise="Cruise")   # the names of Chapter 3


def flight_points():
    """Thrust required and the operating point in each airborne segment of the mission."""
    VTO = v_liftoff(EX)
    spec = dict(climb=(VTO, 1.0, EX["gamma"]), turn=(EX["V_turn"], load_factor(EX), 0.0),
                survey=(EX["V_turn"], 1.0, 0.0), cruise=(EX["V_cr"], 1.0, 0.0))
    out = {}
    for k, (V, n, gam) in spec.items():
        q, CL, CD = polar(V, n, gam)
        out[k] = dict(V=V, n=n, gamma=gam, q=q, CL=CL, CD=CD)
    return out


_OPS = {}


def flight_ops():
    """The operating point of each airborne segment at the thrust it requires, with 14.8 V at the
    speed controller: the flight point, the thrust required, and what operate() returns."""
    if not _OPS:
        for k, p in flight_points().items():
            T = p["q"] * S * p["CD"] + W0 * math.sin(math.radians(p["gamma"]))
            _OPS[k] = dict(p, T_req=T, **operate(p["V"], throttle_for(p["V"], T)))
    return _OPS


# ------------------------------------------------------------------ shared printed values
def base():
    """The printed values that more than one page of the chapter uses, as strings."""
    x, v = EX, {}
    v["W0"] = fmt_dec(W0, 2)
    v["S"] = fmt_dec(S, 3)
    v["rho"] = fmt_dec(x["rho"], 3)
    v["D-in"] = fmt_dec(PD.DIAMETER[PROP], 0)
    v["pitch-in"] = fmt_dec(PD.PITCH[PROP], 1)
    v["D"] = fmt_dec(D, 4)
    assert abs(num(v["D-in"]) * INCH - num(v["D"])) < 1e-9
    v["V-nom"] = fmt_dec(V_NOM, 1)
    v["V-full"] = fmt_dec(V_FULL, 1)
    v["cells"] = str(PACK["cells"])
    v["capacity"] = fmt_dec(PACK["capacity"], 1)
    v["Kv"] = str(MOTOR["Kv"])
    v["I0"] = fmt_dec(I0, 1)
    v["Rw"] = fmt_dec(MOTOR["Rw"], 3)
    v["I-max"] = str(MOTOR["I_max"])
    v["P-max"] = str(MOTOR["P_max"])
    v["Kt"] = fmt(KT, 4)
    v["R"] = fmt_dec(R, 4)
    v["Kv-fit"] = fmt_dec(KV_FIT, 0)
    # the static operating point at full throttle
    o = operate(0.0)
    v["rpm-0"] = fmt_dec(o["rpm"], 0)
    v["T-0"] = fmt_dec(o["T"], 1)
    v["P-0"] = fmt_dec(o["P"], 0)
    v["I-0"] = fmt_dec(o["I"], 1)
    v["PB-0"] = fmt_dec(o["PB"], 0)
    # the worst point at full throttle
    pk = full_throttle_peak()
    v["I-peak"] = fmt_dec(pk["I"], 1)
    v["PB-peak"] = fmt_dec(pk["PB"], 0)
    v["V-peak"] = fmt_dec(pk["V"], 0)
    v["V-max"] = fmt_dec(v_max(), 1)
    # the worst case of the checks: full throttle on a fully charged pack
    fp = full_pack_peak()
    v["I-peak-full"] = fmt_dec(fp["I"], 1)
    v["PB-peak-full"] = fmt_dec(fp["PB"], 0)
    v["Vb-peak-full"] = fmt_dec(fp["Vb"], 1)
    v["V-max-full"] = fmt_dec(v_max(Voc=V_FULL), 1)
    # the pack whose voltage at the speed controller is 14.8 V at the static current
    v["R-pack"] = fmt_dec(PACK["R"], 3)
    v["Voc-0"] = fmt_dec(num(v["V-nom"]) + num(v["I-0"]) * num(v["R-pack"]), 2)
    v["V-cell-0"] = fmt_dec(num(v["Voc-0"]) / PACK["cells"], 2)
    # the pack: energy and mass
    v["E-pack"] = fmt_dec(num(v["V-nom"]) * num(v["capacity"]), 2)
    v["e-B"] = fmt_dec(c3.SIZ["e_B"], 0)
    v["m-pack"] = fmt_dec(num(v["E-pack"]) / num(v["e-B"]), 3)
    return v


B = base()


def N(key):
    """A shared printed value as a number."""
    return num(B[key])


# What Chapter 7 reads (numbers, as printed here). The two "peak" values are at full throttle
# with 14.8 V at the speed controller, the voltage of the performance numbers of the chapter;
# the two "full_pack" values are the worst case, on a fully charged pack, which the checks of
# page 6.3 use and which a wire or a fuse has to carry. At full throttle the motor current is
# the battery current. The maximum level speed is given at the same two pack states; the
# higher one, on a full pack, is the speed to use for loads.
CH7 = dict(
    cells=PACK["cells"],
    pack_voltage_nominal_V=V_NOM,
    pack_voltage_full_V=V_FULL,
    pack_capacity_Ah=PACK["capacity"],
    pack_energy_Wh=N("E-pack"),
    pack_mass_kg=N("m-pack"),
    peak_battery_current_A=N("I-peak"),
    peak_electrical_power_W=N("PB-peak"),
    peak_battery_current_full_pack_A=N("I-peak-full"),
    peak_electrical_power_full_pack_W=N("PB-peak-full"),
    speed_controller_current_A=ESC["I_max"],
    motor_mass_kg=MOTOR["mass"],
    propeller_diameter_m=N("D"),
    propeller_diameter_in=PD.DIAMETER[PROP],
    max_level_speed_m_s=N("V-max"),
    max_level_speed_full_pack_m_s=N("V-max-full"),
)

# ----------------------------------------------------------------- checks of the example
assert abs(KV_FIT / MOTOR["Kv"] - 1.0) < 0.10, "the fitted and the published speed constants agree within 10%"
assert R >= MOTOR["Rw"], "the drive resistance holds the winding, the speed controller and the wires"
assert KV_CHECK * V_FULL < SPEED_RULE / PD.DIAMETER[PROP] < MOTOR["Kv_alt"] * V_FULL, \
    "the winding of the example passes the propeller speed check on a full pack and the other winding fails it"
assert MOTOR["Kv_alt"] * V_NOM < SPEED_RULE / PD.DIAMETER[PROP], "the other winding passes at the nominal voltage"
assert N("I-peak") <= N("I-peak-full") < MOTOR["I_max"] and N("PB-peak-full") < MOTOR["P_max"]
assert N("I-peak-full") * ESC["margin"] < ESC["I_max"]
assert N("I-peak-full") / PACK["capacity"] < PACK["C_max"]
assert ground_roll()["s"] < EX["s_TO"], "the ground roll of the example is inside its requirement"
assert N("V-max-full") > N("V-max") > EX["V_cr"], "a full pack gives the higher maximum level speed"
assert V_NOM < N("Voc-0") < V_FULL, "14.8 V at the speed controller at rest is a pack between nominal and full"


if __name__ == "__main__":
    for k, val in B.items():
        print(f"{k:10s} {val}")
    print("fit", _kt, _r, FIT_RMS, FIT_ROWS, "Kv fit", KV_FIT)
    print("eta peak", eta_peak(), eta_peak(PROP_LOW), "J0", j_zero_thrust(), j_zero_thrust(PROP_LOW))
    print("roll", {k: x for k, x in ground_roll().items() if k != "path"})
    for k, p in flight_points().items():
        T = p["q"] * S * p["CD"] + W0 * math.sin(math.radians(p["gamma"]))
        o = operate(p["V"], throttle_for(p["V"], T))
        print(k, {a: round(b, 4) for a, b in p.items()}, "T", round(T, 3), {a: round(b, 4) for a, b in o.items()})
    print("CH7", CH7)

"""The example of Chapter 11: one flight of the survey aircraft, from the weighing to the
comparison with the predictions, and one accident.

EVERYTHING MEASURED HERE IS INVENTED. No aircraft was flown. The module makes a synthetic log and
then processes it with the steps the pages teach, so that a printed "measured" value is a result
of the processing and never a typed number:

  1. weighing()          the scale readings (typed, invented) and the center of gravity they give;
  2. TRUTH               the stated differences between the aircraft that flies and the aircraft of
                         Chapter 9: mass, center of gravity, air density, wind, rolling friction,
                         zero-lift drag, liftoff speed, and the scale error of the airspeed sensor;
  3. fly()               a point-mass simulation of the flight with the performance model of
                         Chapter 9 (chapter_9/example.py) and those differences;
  4. make_log()          the sensors: sample rates, noise, delay, vibration, and scale errors;
  5. process(log)        the steps of page 11.2, which see the log and nothing of TRUTH;
  6. compare()           the three columns of page 11.3: predicted, as built, measured;
  7. accident()          the invented accident of page 11.4: the elevator pushrod comes off its horn;
  8. change()            the change of the design review: larger wheels, carried through every discipline.

The model functions of Chapter 9 read the weight as an argument, and the center of gravity, the
drag and the rolling friction from their module. aircraft() exchanges these for the length of a
"with" block and always puts them back.

Conventions: SI units inside the functions. The log time is the time since power up, in seconds
(ArduPilot writes it in microseconds as TimeUS). Position: east and north from the start line, in
meters. Headings in degrees clockwise from north. Wind is the vector the air moves along.
"""
import contextlib
import math
from functools import lru_cache

import numpy as np

from chapter_5 import example as E5
from chapter_5.example import N as N5
from chapter_6 import example as E6
from chapter_8 import example as E8
from chapter_9 import example as X

G = X.G
S = X.S
RHO0 = X.RHO0
D2R = math.pi / 180.0

# ============================================================== the weighing (invented readings)
# scale readings, kg, with the tare (the block or the chock on the scale), and the station of each
# wheel from the nose, measured on the floor under the level aircraft, m
SCALES = [("Nose wheel", 0.937, 0.045, 0.050),
          ("Left main wheel", 1.486, 0.060, 0.402),
          ("Right main wheel", 1.462, 0.060, 0.402)]
# the three weighings, aircraft lifted off the scales between them: nose, left, right, net kg
WEIGHINGS = [(0.892, 1.426, 1.402), (0.889, 1.421, 1.411), (0.896, 1.414, 1.409)]
# parts weighed before assembly, g: the name in the table of page 8.6 and what the finished part weighs more
HEAVIER = {"Wing panels": 44.0, "Horizontal tail": 14.0, "Vertical tail": 10.0, "Fuselage, tailcone": 29.0,
           "Hardware and glue": 15.0, "Wiring": 17.0}


@lru_cache(None)
def weighing():
    rows = [dict(name=n, gross=g, tare=t, net=g - t, x=x, moment=(g - t) * x) for n, g, t, x in SCALES]
    M = sum(r["net"] for r in rows)
    x = sum(r["moment"] for r in rows) / M
    y = (rows[2]["net"] - rows[1]["net"]) * E8.GEAR["track"] / 2.0 / M          # to the right, positive
    xs = []
    for a in WEIGHINGS:
        m = sum(a)
        xs.append((m, (a[0] * rows[0]["x"] + (a[1] + a[2]) * rows[1]["x"]) / m))
    # the same aircraft from the weighed parts: the design table with the parts that came out heavier
    m0 = {r["name"]: r for r in X.MP["rows"]}
    dm = sum(HEAVIER.values()) / 1000.0
    dmx = sum(v * m0[k]["pos"][0] for k, v in HEAVIER.items()) / 1000.0
    M_parts = X.M + dm
    x_parts = (X.M * X.LOADED["cg"][0] + dmx) / M_parts
    return dict(rows=rows, M=M, W=M * G, x=x, y=y, moment=sum(r["moment"] for r in rows),
                mac=(x - E8.X_LEMAC) / E8.MAC, SM=N5("x_np") - (x - E8.X_LEMAC) / E8.MAC, repeats=xs,
                M_parts=M_parts, x_parts=x_parts, dm=dm, x_added=dmx / dm,
                x_added_scales=(M * x - X.M * X.LOADED["cg"][0]) / (M - X.M))


WB = weighing()

# ============================================================== the day of the flight (invented)
DAY = dict(p=98500.0, T_C=24.0)                    # Pa from the barometer, deg C from a thermometer in the shade
R_AIR = 287.05                                     # J/(kg K)
RHO = DAY["p"] / (R_AIR * (DAY["T_C"] + 273.15))
SIGMA = RHO / RHO0

# ============================================================== what is different in the aircraft that flies
TRUTH = dict(
    w=WB["W"], xcg=WB["mac"], rho=RHO,
    dcd0=0.0065,                # added zero-lift drag: gaps, tape, the camera window
    mu=0.115,                   # rolling friction: the grass is longer than the dry, short grass of page 2.3
    k_lo=1.25,                  # liftoff speed over the stall speed, as flown
    k_read=1.055,               # airspeed reading over equivalent airspeed: the sensor reads high
    wind_ground=2.4,            # m/s, wind near the ground
    wind_exp=0.14,              # power law of the wind with height
    wind_from=258.0,            # deg, the direction the wind comes from
    sink=0.55,                  # m/s, sink rate at touchdown
    zeta=0.10,                  # damping ratio of the gear
)
LOG_START = 118.0               # s, log time at which the throttle opens (the log starts at power up)
RUNWAY = 270.0                  # deg, heading of the takeoff and of the first line
H_LAP = X.H_SURVEY
READ_LAP = 16.0                 # m/s, the airspeed reading held on the laps
N_LAPS = 3
LAP = 2.0 * X.LINE + 2.0 * math.pi * X.R_TURN        # m, two survey lines and two half turns
SEED = 451

# open-circuit voltage of one cell against the charge used, share of the capacity (invented, a usual shape)
OCV_X = (0.0, 0.05, 0.15, 0.30, 0.50, 0.70, 0.85, 1.0)
OCV_V = (4.20, 4.12, 4.03, 3.93, 3.83, 3.75, 3.68, 3.40)


def ocv(used):
    return 4.0 * np.interp(used, OCV_X, OCV_V)


def wind_at(h):
    """Wind speed at height h (m): the power law from the wind measured at 2 m."""
    return TRUTH["wind_ground"] * (max(h, 2.0) / 2.0) ** TRUTH["wind_exp"]


def wind_vector(speed):
    """East and north components of the wind (the vector the air moves along)."""
    a = (TRUTH["wind_from"] + 180.0) * D2R
    return speed * math.sin(a), speed * math.cos(a)


# ============================================================== the model of Chapter 9 with other inputs
_CACHED = ("v_max", "sweep", "optima", "climb", "mission")


@contextlib.contextmanager
def aircraft(xcg=X.XCG, dcd0=0.0, mu=X.MU):
    """The model of Chapter 9 with another center of gravity, added zero-lift drag and rolling
    friction. The weight and the density are arguments of its functions."""
    keep = {k: getattr(X, k) for k in ("drag", "takeoff", "CD0", "XCG")}
    d0, t0 = X.drag, X.takeoff
    cl_g = E5.aircraft_coeffs(xcg)["CL0"]

    def drag(V, w=X.W, n=1.0, cos_g=1.0, rho=RHO0, xcg=xcg):
        D, CL = d0(V, w, n, cos_g, rho, xcg)
        return D + 0.5 * rho * V * V * S * dcd0, CL

    def takeoff(w=X.W, cl_g=cl_g, pack="ref", rho=RHO0, dt=X.DT_TAKEOFF, mu=mu, wind=0.0, k_lo=X.K_SPEED, keep=False):
        return t0(w, cl_g, pack, rho, dt, mu, wind, k_lo, keep)

    for k in _CACHED:
        getattr(X, k).cache_clear()
    X.drag, X.takeoff, X.CD0, X.XCG = drag, takeoff, X.CD0 + dcd0, xcg
    try:
        yield X
    finally:
        for k, v in keep.items():
            setattr(X, k, v)
        for k in _CACHED:
            getattr(X, k).cache_clear()


# ============================================================== the propulsion as a table, for the simulation
@lru_cache(None)
def _prop_table(rho):
    """Thrust and motor current against airspeed and motor voltage (throttle times supply voltage)."""
    V = np.arange(0.0, 34.01, 1.0)
    U = np.arange(1.0, 17.01, 0.5)
    T, I = np.zeros((V.size, U.size)), np.zeros((V.size, U.size))
    for i, v in enumerate(V):
        for j, u in enumerate(U):
            o = X.operate(float(v), 1.0, float(u), rho)
            if o is not None:
                T[i, j], I[i, j] = max(o["T"], 0.0), o["I"]
    return V, U, T, I


def _prop(V, U, tab):
    Vg, Ug, T, I = tab
    if U < Ug[0]:
        return 0.0, 0.0
    a, b = min(max(V, 0.0), 33.99), min(U, 16.99)
    i, j = int(a), int((b - 1.0) / 0.5)
    fa, fb = a - Vg[i], (b - Ug[j]) / 0.5
    w = ((1 - fa) * (1 - fb), fa * (1 - fb), (1 - fa) * fb, fa * fb)
    pick = lambda M: w[0] * M[i, j] + w[1] * M[i + 1, j] + w[2] * M[i, j + 1] + w[3] * M[i + 1, j + 1]    # noqa: E731
    return float(pick(T)), float(pick(I))


@lru_cache(None)
def _polar(xcg, dcd0):
    """The trimmed polar as a quadratic, C_D = a0 + a1 C_L + a2 C_L^2 (it is one: page 5.4)."""
    CL = np.linspace(0.0, 1.4, 15)
    cd = np.array([float(E5.cd_trim(c, xcg)) for c in CL])
    a2, a1, a0 = np.polyfit(CL, cd, 2)
    assert np.max(np.abs(np.polyval([a2, a1, a0], CL) - cd)) < 1e-9
    return a0 + dcd0, a1, a2


# ============================================================== the path over the ground
XE = X.LINE / 2.0                # half of a survey line
RT = X.R_TURN


def path(s):
    """Position (east, north), track (deg from north) and curvature (1/m, right positive) after s
    meters from the start line: west along the first line, a half turn to the right, east along the
    second line, a half turn to the right, and again west."""
    s = s % LAP
    if s < XE:
        return -s, 0.0, 270.0, 0.0
    s -= XE
    if s < math.pi * RT:
        a = s / RT
        return -XE - RT * math.sin(a), RT - RT * math.cos(a), 270.0 + a / D2R, 1.0 / RT
    s -= math.pi * RT
    if s < 2.0 * XE:
        return -XE + s, 2.0 * RT, 90.0, 0.0
    s -= 2.0 * XE
    if s < math.pi * RT:
        a = s / RT
        return XE + RT * math.sin(a), RT + RT * math.cos(a), 90.0 + a / D2R, 1.0 / RT
    s -= math.pi * RT
    return XE - s, 0.0, 270.0, 0.0


# ============================================================== the flight
@lru_cache(None)
def fly(dt=0.01):
    """The flight of the example, a point mass that follows path(): ground roll at full throttle,
    climb to 100 m, the rest of the first round, three laps at a constant airspeed reading, a
    descent during one more round, the landing over the start line, and the roll to a stop.
    Returns the histories, one row per time step."""
    p = TRUTH
    rng = np.random.default_rng(SEED)
    m, w, rho = p["w"] / G, p["w"], p["rho"]
    a0, a1, a2 = _polar(p["xcg"], p["dcd0"])
    clg = E5.aircraft_coeffs(p["xcg"])["CL0"]
    cdg = X.CD0 + p["dcd0"] + X.K_IND * clg ** 2
    tab = _prop_table(rho)
    Vs = X.stall_speed(w, rho)
    V_lo = p["k_lo"] * Vs
    V_lap = READ_LAP / p["k_read"] / math.sqrt(rho / RHO0)          # what the reading of 16 m/s really is
    V_climb, V_app = 1.55 * Vs, X.K_APP * Vs
    Q_Ah = E6.PACK["Ah"] if "Ah" in E6.PACK else 3.3
    t = LOG_START
    s = h = Vg = 0.0
    V = wind_at(2.0) * math.cos((p["wind_from"] - RUNWAY) * D2R)
    gam, phi, used, Ib, Vb = 0.0, 0.0, 0.0, 0.43, ocv(0.0)
    thr, integ = 0.0, 0.0
    phase = "roll"
    ou_u = ou_h = ou_n = 0.0
    psi_old = RUNWAY
    out, ev = [], {}
    n = 1.0
    while True:
        # slow random disturbances: the air is not perfectly still and nobody holds a height exactly
        ou_u += -ou_u / 2.0 * dt + 0.35 * math.sqrt(2.0 * dt / 2.0) * rng.standard_normal()
        ou_h += -ou_h / 12 * dt + 1.0 * math.sqrt(2.0 * dt / 12) * rng.standard_normal()
        ou_n += -ou_n / 0.25 * dt + 0.045 * math.sqrt(2.0 * dt / 0.25) * rng.standard_normal()
        x, y, chi, kap = path(s)
        wE, wN = wind_vector(wind_at(h))
        tE, tN = math.sin(chi * D2R), math.cos(chi * D2R)
        w_t, w_n = wE * tE + wN * tN, wE * tN - wN * tE             # along the track, and to its right
        air = phase not in ("roll", "rollout", "stop")
        # ---- throttle
        rounds = s / LAP
        if phase == "roll":
            thr = min(1.0, (t - LOG_START) / 0.6)
        elif phase == "climb":
            thr = 1.0
        elif phase in ("lap", "descent"):
            V_ref = V_lap if phase == "lap" else V_app
            e = V_ref - V
            integ = min(max(integ + 0.05 * e * dt, 0.0), 0.95)
            thr = min(max(integ + 0.14 * e, 0.0), 1.0)
        elif phase == "flare":
            thr = max(thr - 1.5 * dt, 0.0)
        else:
            thr = 0.0
        # ---- propulsion and pack
        T, Im = _prop(V, thr * Vb, tab)
        Ib = thr * Im + X.P_AVIONICS / Vb
        Vb = float(ocv(used)) - Ib * X.R_PACK
        used += Ib * dt / 3600.0 / Q_Ah
        q = 0.5 * rho * V * V * S
        if not air:
            L = q * clg
            D = q * cdg
            a = (T - D - p["mu"] * max(w - L, 0.0)) / m if (Vg > 0.0 or T > p["mu"] * w) else 0.0
            Vg = max(Vg + a * dt, 0.0)
            V = Vg - w_t if Vg > 0.0 or phase == "roll" else -w_t
            s += Vg * dt
            n, h, gam, phi = 1.0, 0.0, 0.0, 0.0
            psi = chi
            if phase == "roll" and V >= V_lo:
                phase = "climb"
                ev["liftoff"] = dict(t=t, s=s, V=V, Vg=Vg)
            if phase == "rollout" and Vg <= 0.02:
                phase = "stop"
                ev["stop"] = dict(t=t, s=s)
                t_stop = t
            if phase == "stop" and t > t_stop + 6.0:
                break
        else:
            # ---- flight path: a commanded angle, held by the load factor
            if phase == "climb":
                cmd = min(max(0.29 + 0.10 * (V - V_climb), 0.05), 0.42)
                cmd = min(cmd, (H_LAP + 3.0 - h) / (V * 1.0))
                if h > H_LAP + 0.5:
                    phase, integ = "lap", 0.52
                    ev["level"] = dict(t=t, s=s)
            elif phase == "lap":
                cmd = (H_LAP + ou_h - h) / (V * 4.0)
                if rounds >= 1.0 + N_LAPS:
                    phase = "descent"
                    ev["descent"] = dict(t=t, s=s)
            else:
                left = (2.0 + N_LAPS) * LAP - 25.0 - s                         # m over the ground to the aiming point
                if phase == "descent":
                    cmd = -math.atan2(h - 1.5, max(left, 30.0)) * Vg / V
                    if h < 2.2:
                        phase = "flare"
                if phase == "flare":
                    vz = -(p["sink"] + 0.5 * max(h - 0.4, 0.0))
                    cmd = vz / V
            top = 0.35 if s > ev["liftoff"]["s"] + 15.0 else 0.20            # the pilot rotates gently
            rate = min(max((cmd - gam) / (0.5 if phase != "flare" else 0.12), -top), top)
            gam += rate * dt
            Vh = V * math.cos(gam)
            Vg = w_t + math.sqrt(max(Vh * Vh - w_n * w_n, 0.0))
            crab = math.asin(max(min(w_n / Vh, 1.0), -1.0)) / D2R
            psi = chi - crab
            # bank for the turn rate of the heading, with a lag
            dpsi = kap * Vg
            phi += (math.atan(V * dpsi / G) - phi) / 0.35 * dt
            n = math.cos(gam) / math.cos(phi) + V * rate / G
            CL = n * w / q
            D = q * (a0 + a1 * CL + a2 * CL * CL)
            V += ((T - D) / m - G * math.sin(gam)) * dt
            h += V * math.sin(gam) * dt
            s += Vg * dt
            if h <= 0.0 and phase == "flare":
                ev["touchdown"] = dict(t=t, s=s, V=V, Vg=Vg, sink=-V * math.sin(gam))
                h, phase = 0.0, "rollout"
        out.append((t, s, x, y, h, V, Vg, chi, psi % 360.0, gam / D2R, phi / D2R, n + (ou_n if air else 0.0),
                    thr, Vb, Ib, T, D, V + (ou_u if h > 1.0 else 0.15 * ou_u), used))
        t += dt
        assert t < 1500.0
    cols = "t s x y h V Vg chi psi gam phi n thr Vb Ib T D Vsense used".split()
    a = np.array(out)
    H = {c: a[:, i] for i, c in enumerate(cols)}
    return H, ev


# ============================================================== the sensors
RATE = dict(XKF=10.0, GPS=5.0, ARSP=10.0, BARO=10.0, BAT=10.0, ATT=10.0, IMU=50.0, ACC=400.0)
RATIO_OLD = 2.0                  # the ratio set in the flight controller before the flight
GPS_DELAY = 0.22                 # s, age of a GPS velocity when it is logged
K_STATIC = 0.05                  # share of the dynamic pressure that raises the pressure at the board: the height reads low
V_BAT0 = float(ocv(0.0))
GEAR_K = E8.gear()["sel"]["k"]   # N/m, one main leg (page 8.3)
OMEGA_G = math.sqrt(E8.GEAR["legs"] * GEAR_K / WB["M"])


@lru_cache(None)
def make_log():
    """The synthetic log: a dict of messages, each a dict of columns, with the field names of
    ArduPilot. The time column "t" is TimeUS in seconds. East and north positions stand for the
    latitude and the longitude, in meters from the start line."""
    H, ev = fly()
    rng = np.random.default_rng(SEED + 1)
    p, t0, t1 = TRUTH, 0.0, float(H["t"][-1])
    at = lambda key, t: np.interp(t, H["t"], H[key])                        # noqa: E731
    vE = H["Vg"] * np.sin(H["chi"] * D2R)
    vN = H["Vg"] * np.cos(H["chi"] * D2R)
    vZ = np.where(H["h"] > 0.0, H["V"] * np.sin(H["gam"] * D2R), 0.0)
    vZ[(H["t"] >= ev["touchdown"]["t"]) & (H["t"] < ev["touchdown"]["t"] + 0.03)] = -ev["touchdown"]["sink"]
    f = lambda y, t: np.interp(t, H["t"], y)                                # noqa: E731
    log = {}

    def times(name, jitter=0.0):
        t = np.arange(t0, t1, 1.0 / RATE[name])
        return t + (rng.uniform(0, jitter, t.size) if jitter else 0.0)

    def drift(t, sigma, tau):
        dt = float(np.median(np.diff(t)))
        z = np.zeros(t.size)
        a = math.exp(-dt / tau)
        r = rng.standard_normal(t.size) * sigma * math.sqrt(1 - a * a)
        for i in range(1, t.size):
            z[i] = a * z[i - 1] + r[i]
        return z

    # XKF1, the estimator: velocities and positions with the delay of the GPS taken out. Its height comes from
    # the barometer, as with the default EK3_SRC1_POSZ of ArduPilot, so it carries the pressure error of the board
    low = lambda t: K_STATIC * at("V", t) ** 2 / (2.0 * G)                    # noqa: E731
    t = times("XKF")
    log["XKF1"] = dict(t=t, VE=f(vE, t) + drift(t, 0.05, 0.5), VN=f(vN, t) + drift(t, 0.05, 0.5),
                       VD=-f(vZ, t) + drift(t, 0.05, 0.4), PE=at("x", t) + drift(t, 0.35, 20.0),
                       PN=at("y", t) + drift(t, 0.35, 20.0), PD=-(at("h", t) - low(t)) + drift(t, 0.25, 15.0))
    # GPS
    t = times("GPS", 0.02)
    e = f(vE, t - GPS_DELAY) + drift(t, 0.09, 0.4)
    q = f(vN, t - GPS_DELAY) + drift(t, 0.09, 0.4)
    log["GPS"] = dict(t=t, Spd=np.hypot(e, q), GCrs=np.degrees(np.arctan2(e, q)) % 360.0,
                      E=at("x", t - GPS_DELAY) + drift(t, 0.8, 30.0), N=at("y", t - GPS_DELAY) + drift(t, 0.8, 30.0),
                      Alt=at("h", t - GPS_DELAY) + drift(t, 1.3, 40.0))
    # ARSP: the probe passes on a share of the dynamic pressure; the ratio turns it into a speed
    t = times("ARSP", 0.01)
    share = p["k_read"] ** 2 * 2.0 / RHO0 / RATIO_OLD
    dp = share * 0.5 * p["rho"] * at("Vsense", t) ** 2 + 1.6 * rng.standard_normal(t.size)
    log["ARSP"] = dict(t=t, DiffPress=dp, Airspeed=np.sqrt(RATIO_OLD * np.maximum(dp, 0.0)))
    # BARO: the static pressure at the board changes with the speed, so the height reads low in the roll
    t = times("BARO", 0.01)
    log["BARO"] = dict(t=t, Alt=at("h", t) - low(t) + drift(t, 0.25, 25.0) + 0.10 * rng.standard_normal(t.size),
                       Press=DAY["p"] - p["rho"] * G * at("h", t) + 2.0 * rng.standard_normal(t.size))
    # BAT: before the throttle opens only the avionics draw current
    t = times("BAT", 0.01)
    idle = X.P_AVIONICS / V_BAT0
    volt = np.where(t < LOG_START, V_BAT0 - idle * X.R_PACK, at("Vb", t))
    curr = np.where(t < LOG_START, idle, at("Ib", t))
    log["BAT"] = dict(t=t, Volt=volt + 0.015 * rng.standard_normal(t.size),
                      Curr=np.maximum(curr * (1.0 + 0.012 * rng.standard_normal(t.size)) + 0.05 * rng.standard_normal(t.size), 0.0))
    # CTUN, throttle command; ATT, attitude
    log["CTUN"] = dict(t=log["BAT"]["t"], ThO=100.0 * np.where(t < LOG_START, 0.0, at("thr", t)))
    t = times("ATT", 0.01)
    c = E5.aircraft_coeffs(p["xcg"])
    CL = np.where(at("h", t) > 0.1, at("n", t) * p["w"] / np.maximum(0.5 * p["rho"] * at("V", t) ** 2 * S, 1.0), c["CL0"])
    de = -(c["CM0"] * c["CLa"] + c["CMa"] * (CL - c["CL0"])) / (c["CLa"] * c["CMde"] - c["CLde"] * c["CMa"])
    al = np.degrees((CL - c["CL0"] - c["CLde"] * de) / c["CLa"])
    log["ATT"] = dict(t=t, Roll=at("phi", t) + drift(t, 0.8, 1.0), Pitch=np.where(at("h", t) > 0.1, at("gam", t) + al, 0.0) + drift(t, 0.4, 1.0),
                      Yaw=(np.interp(t, H["t"], np.unwrap(H["psi"], period=360.0)) + 1.5 + drift(t, 0.7, 3.0)) % 360.0,
                      de=np.degrees(de))
    # the accelerometers: the raw samples, and the slower IMU message made of every eighth of them
    t = times("ACC")
    nz = at("n", t)
    td = ev["touchdown"]["t"]
    tau = t - td
    half = math.pi / OMEGA_G
    wave = ev["touchdown"]["sink"] * OMEGA_G / G * np.exp(-p["zeta"] * OMEGA_G * np.maximum(tau, 0.0)) * np.sin(OMEGA_G * np.maximum(tau, 0.0))
    nz = nz + np.where((tau > 0) & (tau < 1.0), np.where(tau < half, wave, 0.35 * wave), 0.0)
    ground = (at("h", t) <= 0.0) & (t > LOG_START)
    sig = np.where(ground, 0.40 + 0.22 * at("Vg", t), np.where(t > LOG_START, 0.40 + 0.50 * at("thr", t), 0.03))
    sig = np.where((tau > 0) & (tau < half), 0.6, sig)
    az = -G * nz + sig * rng.standard_normal(t.size)
    log["ACC"] = dict(t=t, AccZ=az)
    log["IMU"] = dict(t=t[3::8], AccZ=az[3::8])
    log["truth"] = ev                                                   # used by the checks only, never by process()
    return log


# ============================================================== the steps of page 11.2
def moving(t, y, width, how="mean"):
    """Mean or standard deviation of the samples from t to t + width. The value belongs to the middle of
    the window: every use adds 0.5 width to the time, so that the window is centered on it."""
    j = np.searchsorted(t, t + width, side="left")
    c1, c2 = np.r_[0.0, np.cumsum(y)], np.r_[0.0, np.cumsum(y * y)]
    i = np.arange(t.size)
    n = np.maximum(j - i, 1)
    m = (c1[j] - c1[i]) / n
    return m if how == "mean" else np.sqrt(np.maximum((c2[j] - c2[i]) / n - m * m, 0.0))


def integral(t, y, a, b):
    """Trapezoidal integral of y dt from a to b, with the ends interpolated."""
    k = (t > a) & (t < b)
    tt = np.r_[a, t[k], b]
    yy = np.r_[np.interp(a, t, y), y[k], np.interp(b, t, y)]
    return float(np.sum(0.5 * (yy[1:] + yy[:-1]) * np.diff(tt)))


def mean_over(t, y, a, b):
    return integral(t, y, a, b) / (b - a)


def first_true(t, cond, hold, after=0.0):
    """The first time after `after` from which cond stays true for hold seconds."""
    ok = np.asarray(cond, bool)
    start = None
    for ti, c in zip(t, ok):
        if ti < after or not c:
            start = None
            continue
        if start is None:
            start = ti
        if ti - start >= hold - 1e-9:
            return float(start)
    raise AssertionError("the condition never holds")


ROLL = dict(v0=0.5, window=0.4, hold=0.4, vz=0.5, vz_hold=0.5, baro=1.0)


@lru_cache(None)
def process():
    """Every measured value of the chapter, from the log alone."""
    log = make_log()
    K, A, B, I, R, Gp, Ba, At = (log[k] for k in ("XKF1", "ARSP", "BAT", "IMU", "ACC", "GPS", "BARO", "ATT"))
    out = {}
    Vg = np.hypot(K["VE"], K["VN"])
    tK = K["t"]
    P = B["Volt"] * B["Curr"]
    # -- the flight: the time the ground speed is above 5 m/s
    fast = tK[Vg > 5.0]
    # -- start of the roll: the last sample below v0 before the flight
    t_open = float(B["t"][np.argmax(B["Curr"] > 5.0)])
    k0 = np.nonzero((tK < fast[0]) & (Vg < ROLL["v0"]))[0][-1]
    t0 = float(tK[k0])
    # -- liftoff from three signals: the first one is the vibration, the standard deviation of the vertical
    #    acceleration in a window centered on each sample; the wheels are on the ground above the level halfway
    #    between its highest value in the roll and its value in the climb
    sd = moving(I["t"], I["AccZ"], ROLL["window"], "sd")
    tc = I["t"] + 0.5 * ROLL["window"]
    k = (tc > t0) & (tc < t0 + 15.0)
    ts, ss = tc[k], sd[k]
    ip = int(np.argmax(np.where(ts < t0 + 6.0, ss, 0.0)))
    level = float(ss[ip])
    level_air = float(np.median(ss[(ts > ts[ip] + 1.5) & (ts < ts[ip] + 4.5)]))
    half_level = 0.5 * (level + level_air)
    t_acc = first_true(ts, ss < half_level, ROLL["hold"], after=ts[ip])
    t_vz = first_true(tK, -K["VD"] > ROLL["vz"], ROLL["vz_hold"], after=t0 + 0.5)
    base = float(np.mean(Ba["Alt"][(Ba["t"] > t0 - 20.0) & (Ba["t"] < t0 - 1.0)]))
    t_ba = first_true(Ba["t"], Ba["Alt"] - base > ROLL["baro"], 0.5, after=t0)
    t_lo = t_acc
    roll = {n: integral(tK, Vg, t0, b) for n, b in (("acc", t_acc), ("vz", t_vz), ("baro", t_ba))}
    k1 = (Ba["t"] > t_lo - 0.6) & (Ba["t"] < t_lo)
    gps_start = float(Gp["t"][np.nonzero((Gp["t"] < fast[0] + 1.0) & (Gp["Spd"] < ROLL["v0"]))[0][-1]])
    roll["gps"] = integral(Gp["t"], Gp["Spd"], t0, t_lo)
    out.update(t_open=t_open, t0=t0, t_acc=t_acc, t_vz=t_vz, t_baro=t_ba, t_lo=t_lo, sd_roll=level, sd_air=level_air, sd_half=half_level, roll=roll, s_roll=roll["acc"],
               t_roll=t_lo - t0, baro_dip=float(np.mean(Ba["Alt"][k1])) - base, gps_start=gps_start,
               Vg_lo=float(np.interp(t_lo, tK, Vg)), read_lo=mean_over(A["t"], A["Airspeed"], t_lo - 0.3, t_lo + 0.3), sd=(ts, ss), base=base)
    # -- the climb: height from the estimator, zero at the start
    h = -K["PD"] - float(np.mean(-K["PD"][(tK > t0 - 5) & (tK < t0)]))
    ih = int(np.argmax((h >= X.H_SURVEY) & (tK > t_lo)))
    t_h = float(np.interp(X.H_SURVEY, h[ih - 1:ih + 1], tK[ih - 1:ih + 1]))
    kc = (tK > t_lo) & (h > 20.0) & (h < 80.0) & (tK < t_h)
    slope = np.polyfit(tK[kc], h[kc], 1)
    out.update(t_h=t_h, t_climb=t_h - t_lo, roc=X.H_SURVEY / (t_h - t_lo), roc_fit=float(slope[0]), h=h, tK=tK, Vg=Vg)
    # -- the laps: the start line crossed on the way west
    E_, N_ = K["PE"], K["PN"]
    cross = []
    for i in range(1, tK.size):
        if E_[i - 1] > 0.0 >= E_[i] and abs(N_[i]) < X.R_TURN and tK[i] > t_h:
            cross.append(float(tK[i - 1] + (tK[i] - tK[i - 1]) * E_[i - 1] / (E_[i - 1] - E_[i])))
    laps = []
    for a, b in zip(cross[:N_LAPS], cross[1:N_LAPS + 1]):
        laps.append(dict(a=a, b=b, t=b - a, d=integral(tK, Vg, a, b), E=integral(B["t"], P, a, b) / 3600.0,
                         read=mean_over(A["t"], A["Airspeed"], a, b), h=mean_over(tK, h, a, b), P=mean_over(B["t"], P, a, b)))
    a, b = cross[0], cross[N_LAPS]
    gps_h = Gp["Alt"] - float(np.mean(Gp["Alt"][(Gp["t"] > t0 - 60.0) & (Gp["t"] < t0)]))         # zero before the takeoff
    out.update(h3_gps=mean_over(Gp["t"], gps_h, a, b), h_gps_off=float(np.max(np.abs(gps_h - np.interp(Gp["t"], tK, h))[(Gp["t"] > a) & (Gp["t"] < b)])))
    out.update(cross=cross, laps=laps, E3=integral(B["t"], P, a, b) / 3600.0, d3=integral(tK, Vg, a, b), T3=b - a,
               read3=mean_over(A["t"], A["Airspeed"], a, b), h3=mean_over(tK, h, a, b), Vg3=mean_over(tK, Vg, a, b))
    # -- the wind and the true airspeed: a circle through the GPS velocities of the three laps
    k = (Gp["t"] > a) & (Gp["t"] < b)
    vE, vN = Gp["Spd"][k] * np.sin(Gp["GCrs"][k] * D2R), Gp["Spd"][k] * np.cos(Gp["GCrs"][k] * D2R)
    M_ = np.column_stack([2.0 * vE, 2.0 * vN, np.ones(vE.size)])
    sol, *_ = np.linalg.lstsq(M_, vE ** 2 + vN ** 2, rcond=None)
    wE, wN = float(sol[0]), float(sol[1])
    Vt = math.sqrt(sol[2] + wE * wE + wN * wN)
    out.update(vE=vE, vN=vN, wE=wE, wN=wN, w=math.hypot(wE, wN), w_from=(math.degrees(math.atan2(wE, wN)) + 180.0) % 360.0, V_true=Vt,
               off=np.hypot(vE - wE, vN - wN) - Vt)
    # -- the same from two opposite legs: the straight parts of every lap
    k = (tK > a) & (tK < b)
    kw = k & (np.abs(E_) < 0.8 * XE) & (N_ < X.R_TURN)
    ke = k & (np.abs(E_) < 0.8 * XE) & (N_ > X.R_TURN)
    out.update(leg_w=float(np.mean(Vg[kw])), leg_e=float(np.mean(Vg[ke])))
    out["V_legs"], out["w_legs"] = 0.5 * (out["leg_w"] + out["leg_e"]), 0.5 * (out["leg_e"] - out["leg_w"])
    # -- the correction of the airspeed sensor
    V_E = Vt * math.sqrt(SIGMA)
    kread = out["read3"] / V_E
    out.update(V_E=V_E, k_read=kread, ratio_new=RATIO_OLD / kread ** 2)
    tas = lambda r: r / kread / math.sqrt(SIGMA)                             # noqa: E731
    out["tas"] = tas
    out["V_lo"] = tas(out["read_lo"])
    tc = tK[kc]
    out["V_climb"] = tas(mean_over(A["t"], A["Airspeed"], float(tc[0]), float(tc[-1])))
    # -- the power on the straight lines, and the highest power
    kb = np.zeros(B["t"].size, bool)
    eB, nB, hB = np.interp(B["t"], tK, E_), np.interp(B["t"], tK, N_), np.interp(B["t"], tK, h)
    kb = (B["t"] > a) & (B["t"] < b) & (np.abs(eB) < 0.8 * XE)
    out.update(P_line=float(np.mean(P[kb])), P_max=float(P.max()), t_Pmax=float(B["t"][np.argmax(P)]), P=P,
               V_atP=float(B["Volt"][np.argmax(P)]), I_atP=float(B["Curr"][np.argmax(P)]),
               P_idle=float(np.mean(P[(B["t"] > 60.0) & (B["t"] < t0 - 5.0)])), V_start=float(np.mean(B["Volt"][(B["t"] > 60) & (B["t"] < t0 - 5)])))
    turnk = (At["t"] > a) & (At["t"] < b) & (np.abs(np.interp(At["t"], tK, E_)) > XE + 0.5 * X.R_TURN)
    nI = -I["AccZ"] / G
    turnI = (I["t"] > a) & (I["t"] < b) & (np.abs(np.interp(I["t"], tK, E_)) > XE + 0.5 * X.R_TURN)
    out.update(n_turn=float(np.mean(nI[turnI])), roll_turn=float(np.mean(np.abs(At["Roll"][turnk]))),
               n_line=float(np.mean(nI[(I["t"] > a) & (I["t"] < b) & (np.abs(np.interp(I["t"], tK, E_)) < 0.8 * XE)])),
               de_line=float(np.mean(At["de"][(At["t"] > a) & (At["t"] < b) & (np.abs(np.interp(At["t"], tK, E_)) < 0.8 * XE)])),
               thr_line=float(np.mean(log["CTUN"]["ThO"][kb])))
    # -- the landing: the largest acceleration after the descent began, in the raw samples
    kl = R["t"] > cross[N_LAPS] + 60.0
    nR = -R["AccZ"] / G
    i = int(np.argmax(np.where(kl, nR, 0.0)))
    t_pk = float(R["t"][i])
    quiet = np.nonzero((R["t"] > t_pk - 0.3) & (R["t"] < t_pk) & (nR < 1.4))[0][-1]
    t_td = float(R["t"][quiet])
    kI = (I["t"] > t_pk - 0.3) & (I["t"] < t_pk + 0.3)
    w25 = (R["t"] > t_pk - 0.3) & (R["t"] < t_pk + 0.3)
    t25, n25 = I["t"][::2], nI[::2]                                       # what a 25 Hz log would hold
    k25 = (t25 > t_pk - 0.3) & (t25 < t_pk + 0.3)
    t10 = np.arange(math.floor(t_pk) - 1.0, t_pk + 1.0, 0.1)              # the 10 Hz grid of the other signals
    n10 = np.interp(t10, I["t"], nI)
    av = moving(R["t"], nR, 0.2)
    out.update(t_td=t_td, t_pk=t_pk, n_td=float(nR[i]), n_td50=float(nI[kI].max()), n_td25=float(n25[k25].max()), n_td10=float(n10[(t10 > t_pk - 0.3) & (t10 < t_pk + 0.3)].max()),
               t25=t25, n25=n25, C3=integral(B["t"], B["Curr"], a, b) / 3600.0, C_all=integral(B["t"], B["Curr"], 0.0, float(B["t"][-1])) / 3600.0,
               E_all=integral(B["t"], P, 0.0, float(B["t"][-1])) / 3600.0, V3=mean_over(B["t"], B["Volt"], a, b),
               n_td_av=float(av[w25].max()), Vg_td=float(np.interp(t_td, tK, Vg)), read_td=mean_over(A["t"], A["Airspeed"], t_td - 0.5, t_td),
               sink=mean_over(tK, K["VD"], t_td - 0.4, t_td))
    out["V_td"] = tas(out["read_td"])
    # -- the rolling friction from the roll to a stop, between two ground speeds
    t_a = first_true(tK, Vg < 8.0, 0.2, after=t_td)
    t_b = first_true(tK, Vg < 1.0, 0.2, after=t_a)
    kr = (tK >= t_a) & (tK <= t_b)
    dec = -float(np.polyfit(tK[kr], Vg[kr], 1)[0])
    out.update(ro_a=t_a, ro_b=t_b, dec=dec, Vg_ro=float(np.mean(Vg[kr])), t_stop=float(tK[(tK > t_td) & (Vg < 0.3)][0]),
               s_ro=integral(tK, Vg, t_td, float(tK[(tK > t_td) & (Vg < 0.3)][0])))
    return out


# ============================================================== the comparison of page 11.3
ANEMOMETER = dict(w=2.4, from_deg=258.0)          # the handheld reading beside the start line (invented)
K_TOUCH = 1.15                                    # touchdown speed over the stall speed, assumed for the prediction
SINK_DESIGN = E8.GEAR["sink"]


def _terminal(o):
    """Power at the battery terminals, what the power module measures: the speed controller and the avionics."""
    return o["PB"] + X.P_AVIONICS


def _laps(A, w, rho, V, along=0.0, across=0.0):
    """Three laps at true airspeed V in a steady wind with one part along the lines and one across them:
    time, energy at the terminals, line power. The part across the lines is held by a crab angle."""
    ln, tn = A.level(V, w, rho), A.turn(V, X.R_TURN, w, rho)
    Vx, wind = math.sqrt(V * V - across * across), math.hypot(along, across)
    t_line = X.LINE / (Vx - along) + X.LINE / (Vx + along)
    # over the ground the two half turns are a full circle, so only the size of the wind matters; the
    # heading turns at the rate Vg / R
    a = np.linspace(0.0, math.pi, 2001)
    Vg = wind * np.cos(a) + np.sqrt(np.maximum(V * V - (wind * np.sin(a)) ** 2, 0.0))
    t_turn = 2.0 * X.R_TURN * float(np.sum(0.5 * (1.0 / Vg[1:] + 1.0 / Vg[:-1]) * np.diff(a)))
    P_l, P_t = _terminal(ln["op"]), _terminal(tn["op"])
    return dict(t=N_LAPS * (t_line + t_turn), E=N_LAPS * (P_l * t_line + P_t * t_turn) / 3600.0, P=P_l, Pt=P_t, t_line=t_line,
                t_turn=t_turn, thr=ln["op"]["thr"], CL=ln["CL"])


def gear_load(W_N, sink=SINK_DESIGN):
    return E8.strut(1000.0 * E8.WIRE_D, sink=sink, W_N=W_N)["nL"]


def area(mission):
    """Area photographed, ha: whole survey lines only, as on page 9.4."""
    return math.floor(mission["lines_possible"]) * X.LINE * X.SPACING / 1.0e4


def model(w, xcg, rho, dcd0=0.0, mu=X.MU):
    """The predictions of Chapter 9 for one set of inputs, in the conditions of page 9.4: calm air,
    the ground roll on a pack at its nominal voltage, the power limits on a full pack."""
    with aircraft(xcg, dcd0, mu) as A:
        roll = A.takeoff(w, pack="nominal", rho=rho)
        cl = A.climb(w, rho=rho)
        lap = _laps(A, w, rho, X.V_TURN)
        Vs = A.stall_speed(w, rho)
        cr = A.level(X.V_CR, w, rho)
        mis, mw = A.mission(w, 0.0, rho), A.mission(w, X.HEADWIND, rho)
        return dict(Vs=Vs, V_lo=roll["V_lo"], s=roll["s"], t_climb=cl["t"], roc=cl["y"]["roc"], gamma=A.climb_at(X.K_SPEED * Vs, w, "nominal", rho)["gamma"],
                    T3=lap["t"], E3=lap["E"], P=lap["P"], Pt=lap["Pt"], thr=lap["thr"], P_cr=_terminal(cr["op"]),
                    P_max=max(_terminal(A.full(v, "full", rho)) for v in np.linspace(0.0, 12, 13)),
                    V_app=X.K_APP * Vs, V_td=K_TOUCH * Vs, nL=gear_load(w), SM=N5("x_np") - xcg,
                    V_max=A.v_max("nominal", w, rho),
                    de=float(E5.trim(w / (0.5 * rho * X.V_TURN ** 2 * S), xcg)[1]),
                    area=area(mis), area_w=area(mw),
                    E_mission=mis["E"])


@lru_cache(None)
def compare():
    """Predicted, as built, measured; and the steps from one to the next."""
    r = process()
    pred = model(X.W, X.XCG, RHO0)
    built = model(WB["W"], WB["mac"], RHO)
    W_b, xb = WB["W"], WB["mac"]
    head = ANEMOMETER["w"] * math.cos((ANEMOMETER["from_deg"] - RUNWAY) * D2R)
    k_lo = r["V_lo"] / built["Vs"]
    # rolling friction from the roll to a stop: mu = (m a - D) / (W - L) at the mean airspeed of the window
    cl_g = E5.aircraft_coeffs(xb)["CL0"]
    V_ro = r["Vg_ro"] + head
    q = 0.5 * RHO * V_ro ** 2 * S
    D_ro, L_ro = q * (X.CD0 + X.K_IND * cl_g ** 2), q * cl_g
    mu = (WB["M"] * r["dec"] - D_ro) / (W_b - L_ro)
    roll = []
    with aircraft(X.XCG) as A:
        roll.append(("mass", A.takeoff(W_b, pack="nominal")["s"]))
    with aircraft(xb) as A:
        roll.append(("density", A.takeoff(W_b, pack="nominal", rho=RHO)["s"]))
        roll.append(("wind", A.takeoff(W_b, pack="nominal", rho=RHO, wind=head)["s"]))
        roll.append(("pack", A.takeoff(W_b, pack="full", rho=RHO, wind=head)["s"]))
        roll.append(("liftoff speed", A.takeoff(W_b, pack="full", rho=RHO, wind=head, k_lo=k_lo)["s"]))
        roll.append(("grass", A.takeoff(W_b, pack="full", rho=RHO, wind=head, k_lo=k_lo, mu=mu)["s"]))
        s_ref = dict(day=A.takeoff(W_b, pack="nominal", rho=RHO, mu=mu)["s"],                      # calm, nominal pack, the grass of the field
                     grass=A.takeoff(W_b, pack="nominal", mu=mu)["s"],                              # and at sea level
                     req=A.takeoff(W_b, pack="nominal")["s"])                                       # the conditions of the requirement
        s_calm = A.takeoff(W_b, pack="full", rho=RHO, wind=0.0, k_lo=k_lo, mu=mu)["s"]
    # the three laps: speed, wind, and the drag that is left
    V = r["V_true"]
    with aircraft(xb) as A:
        lap_V = _laps(A, W_b, RHO, V)
        lap_w = _laps(A, W_b, RHO, V, r["wE"], r["wN"])                  # the lines run east and west
        ln = A.level(V, W_b, RHO)
        D_air = ln["D"]
        # drag that gives the measured power on the straight lines, at the same efficiency of the propulsion
    lo, hi = -0.01, 0.03
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        with aircraft(xb, mid) as A:
            P = _terminal(A.level(V, W_b, RHO)["op"])
        lo, hi = (mid, hi) if P < r["P_line"] else (lo, mid)
    dcd0 = 0.5 * (lo + hi)
    q = 0.5 * RHO * V * V * S
    flown = model(W_b, xb, RHO, dcd0, mu)
    return dict(pred=pred, built=built, flown=flown, meas=r, head=head, k_lo=k_lo, mu=mu, V_ro=V_ro, D_ro=D_ro, L_ro=L_ro, cl_g=cl_g,
                roll=roll, s_ref=s_ref, s_calm=s_calm, lap_V=lap_V, lap_w=lap_w, dcd0=dcd0, D_air=D_air, q=q, D_meas=D_air + q * dcd0,
                P_model=_terminal(ln["op"]), nL_sink=gear_load(W_b, r["sink"]), corr=s_ref["day"] / roll[-1][1])


# ============================================================== five takeoffs, raw and corrected
@lru_cache(None)
def takeoffs():
    """The ground rolls of five takeoffs on one afternoon (invented: the model with the true friction,
    the wind and the pack of each takeoff, and small random changes of the grass and of the pilot),
    each corrected to calm air, a nominal pack and a liftoff at 1.2 times the stall speed."""
    rng = np.random.default_rng(SEED + 7)
    c = compare()
    rows = [dict(wind=c["head"], Voc=V_BAT0, k_lo=c["k_lo"], s=c["meas"]["s_roll"])]
    cases = [(3.4, 1.23), (1.1, 1.22), (0.2, 1.27), (2.0, 1.21)]
    with aircraft(WB["mac"], 0.0, TRUTH["mu"]) as A:
        for wd, k_lo in cases:
            mu = TRUTH["mu"] * (1.0 + 0.05 * rng.standard_normal())
            s = A.takeoff(WB["W"], pack="full", rho=RHO, wind=wd, k_lo=k_lo, mu=mu)["s"] * (1.0 + 0.02 * rng.standard_normal())
            rows.append(dict(wind=wd, Voc=V_BAT0, k_lo=k_lo, s=s))
    with aircraft(WB["mac"], 0.0, c["mu"]) as A:
        ref = A.takeoff(WB["W"], pack="nominal", rho=RHO)["s"]
        for q in rows:
            q["model"] = A.takeoff(WB["W"], pack="full", rho=RHO, wind=q["wind"], k_lo=q["k_lo"])["s"]
            q["corr"] = q["s"] * ref / q["model"]
    return dict(rows=rows, ref=ref)


# ============================================================== the accident of page 11.4 (invented)
CRASH = dict(
    t_rel=342.60,           # s, log time at which the pushrod leaves the elevator horn (the truth; the page finds it)
    h0=X.H_CIRCUIT,         # m, height of the circuit
    V0=16.8,                # m/s, true airspeed on the downwind leg
    react=0.75,             # s, from the release to the full back stick of the pilot
    cut=1.90,               # s, from the release to the closed throttle
    stick_deg=20.0,         # deg, pitch angle that the full back stick asks for in the stabilized mode
    up=25.0, down=15.0,     # deg, elevator throws of page 7.2
    sync_log=191.40,        # s, log time of the first motor start
    sync_video=14.20,       # s, the same sound in the video
    fps=30.0,               # frames per second of the video
)


def _pitch_sim(linked, t_end=8.0, dt=0.001):
    """Pitch, path and speed of the as-built aircraft on the circuit (three degrees of freedom), from
    4 s before the release. linked=False: the elevator follows its servo until the release and then
    floats to neutral. linked=True: the elevator follows its servo all the time."""
    p, w, m = CRASH, WB["W"], WB["M"]
    c = E5.aircraft_coeffs(WB["mac"])
    Iyy = float(X.LOADED["Iyy"])
    a0, a1, a2 = _polar(WB["mac"], TRUTH["dcd0"])
    lt = E8.X_T - WB["x"]
    Cmq = -2.0 * N5("aT") * N5("VH") * lt / E8.MAC
    tab = _prop_table(RHO)
    V, gam, h, t = p["V0"], 0.0, p["h0"], -4.0
    q0 = 0.5 * RHO * V * V * S
    al, de = (float(v) for v in E5.trim_solve(w / q0, c))
    th0 = al
    th, Q, trim = al, 0.0, de
    D0 = q0 * (a0 + a1 * w / q0 + a2 * (w / q0) ** 2)
    lo, hi = 1.0, 17.0
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if _prop(V, mid, tab)[0] < D0 else (lo, mid)
    U0 = U = 0.5 * (lo + hi)
    Vb = 15.35
    surf = de
    out = []
    integ = 0.0
    while t < t_end and h > 0.0:
        pilot = p["stick_deg"] * D2R if t >= p["react"] else 0.0            # pitch demand above the trimmed one
        des = th0 + pilot
        err = des - th
        cmd = trim - 1.1 * err + 0.18 * Q - 0.6 * integ                     # up elevator is negative
        cmd_l = min(max(cmd, -p["up"] * D2R), p["down"] * D2R)
        if cmd == cmd_l:
            integ += err * dt
        surf_t = cmd_l if (linked or t < 0.0) else 0.0
        surf += (surf_t - surf) / 0.05 * dt
        if t >= p["cut"]:
            U = max(U - 25.0 * dt, 0.0)
        T, Im = _prop(V, U, tab)
        Ib = (U / Vb * Im if U > 0 else 0.0) + X.P_AVIONICS / Vb
        q = 0.5 * RHO * V * V * S
        al = th - gam
        CL = c["CL0"] + c["CLa"] * al + c["CLde"] * surf
        CL = min(max(CL, -0.8), X.CLMAX)
        L, D = q * CL, q * (a0 + a1 * CL + a2 * CL * CL)
        CM = c["CM0"] + c["CMa"] * al + c["CMde"] * surf + Cmq * Q * E8.MAC / (2.0 * V)
        out.append((t, V, gam / D2R, h, th / D2R, des / D2R, L / w, cmd_l / D2R, surf / D2R, Ib, pilot / D2R, U / Vb))
        gd = G / V * (L / w - math.cos(gam))
        V += ((T - D) / m - G * math.sin(gam)) * dt
        gam += gd * dt
        Q += q * E8.MAC * CM / Iyy * dt
        th += Q * dt
        h += V * math.sin(gam) * dt
        t += dt
    a = np.array(out)
    return {k: a[:, i] for i, k in enumerate("t V gam h th des n cmd surf Ib pilot thr".split())}


@lru_cache(None)
def accident():
    """The log of the accident flight around the event, and the timeline found in it."""
    p = CRASH
    H, L = _pitch_sim(False), _pitch_sim(True)
    rng = np.random.default_rng(SEED + 11)
    t_imp = float(H["t"][-1])
    log = {}

    def sample(rate, end=t_imp):
        return np.arange(-4.0, end, 1.0 / rate)

    f = lambda key, t: np.interp(t, H["t"], H[key])                         # noqa: E731
    t = sample(25.0)
    log["ATT"] = dict(t=t, Pitch=f("th", t) + 0.25 * rng.standard_normal(t.size), DesPitch=f("des", t))
    log["RCOU"] = dict(t=t, elev=f("cmd", t), stick=100.0 * f("pilot", t) / p["stick_deg"])
    log["IMU"] = dict(t=t, n=f("n", t) + 0.05 * rng.standard_normal(t.size))
    t = sample(10.0)
    log["ARSP"] = dict(t=t, V=f("V", t) + 0.25 * rng.standard_normal(t.size))
    log["XKF1"] = dict(t=t, h=f("h", t) + 0.08 * rng.standard_normal(t.size))
    Ib = f("Ib", t) * (1 + 0.012 * rng.standard_normal(t.size))
    log["BAT"] = dict(t=t, Curr=Ib, Volt=15.55 - Ib * X.R_PACK + 0.015 * rng.standard_normal(t.size))
    log["POWR"] = dict(t=t, VServo=5.02 + 0.012 * rng.standard_normal(t.size))
    log["RSSI"] = dict(t=t, RXLQ=np.clip(99.0 + 0.8 * rng.standard_normal(t.size), 90, 100).round())
    A, R = log["ATT"], log["RCOU"]
    # -- the timeline, from the log
    ev = {}
    th0 = float(np.mean(A["Pitch"][A["t"] < -0.2]))
    ev["drop"] = first_true(A["t"], th0 - A["Pitch"] > 1.5, 0.2)
    ev["diverge"] = first_true(A["t"], np.abs(A["DesPitch"] - A["Pitch"]) > 3.0, 0.2)
    ev["limit"] = first_true(R["t"], R["elev"] < -(p["up"] - 0.5), 0.1)
    ev["stick"] = first_true(R["t"], R["stick"] > 95.0, 0.2)
    thr = log["BAT"]["Curr"]
    ev["cut"] = first_true(t, thr < 1.0, 0.2)
    ev["impact"] = t_imp
    i0 = int(np.argmin(np.where(log["IMU"]["t"] > 0, log["IMU"]["n"], 9.0)))
    before = log["ARSP"]["t"] < -0.2
    imp_video = p["sync_video"] + (p["t_rel"] + t_imp - p["sync_log"])
    imp_video = round(imp_video * p["fps"] + 2.0) / p["fps"]                # read two frames late: the check of the synchronization
    # what the same commands do when the elevator is connected
    n_link = float(np.interp(ev["stick"] + 0.5, L["t"], L["n"]))
    n_log = float(np.mean(log["IMU"]["n"][np.abs(log["IMU"]["t"] - ev["stick"] - 0.5) < 0.1]))
    return dict(log=log, H=H, L=L, ev=ev, t0=p["t_rel"], n_min=float(log["IMU"]["n"][i0]),
                V_before=float(np.mean(log["ARSP"]["V"][before])), n_before=float(np.mean(log["IMU"]["n"][log["IMU"]["t"] < -0.2])),
                th_before=float(np.mean(A["Pitch"][A["t"] < -0.2])), V_imp=float(H["V"][-1]), th_imp=float(H["th"][-1]), gam_imp=float(H["gam"][-1]),
                imp_video=imp_video, n_link=n_link, n_log=n_log, h_link=float(L["h"].min()), t_imp=t_imp,
                V_stall=X.stall_speed(WB["W"], RHO), LQ_min=float(log["RSSI"]["RXLQ"].min()), VS_min=float(log["POWR"]["VServo"].min()),
                Volt_min=float(log["BAT"]["Volt"].min()), I_before=float(np.mean(log["BAT"]["Curr"][t < -0.2])))


# ============================================================== the change of the design review, page 11.4 (invented)
WHEEL_OLD = dict(D=E8.WHEEL_D, m=E8.GEAR["wheel_g"] / 1000.0)      # m, kg: the wheels of pages 5.2 and 8.3
WHEEL_NEW = dict(D=0.100, m=0.030)                                 # m, kg: the larger wheels, same width
WHEEL_W, WHEEL_K = [(g[4], g[2]) for g in E5.GEO["gear"] if g[0] == "Wheels"][0]
PULL = dict(old=4.3, new=3.1)                                      # N, spring scale readings, aircraft pulled slowly over the grass
X_MAIN_NEW = 0.407                                                 # m, station of the main gear with the larger wheels
X_MAIN_MOVED = 0.419                                               # m, where the gear on its old legs would have to stand without the camera
SHORTER = 0.5 * (WHEEL_NEW["D"] - WHEEL_OLD["D"])                  # m, taken off every leg, so that the aircraft stands at its old height


def _empty_cg(M, x):
    """The aircraft without its camera."""
    cam = [r for r in X.MP["rows"] if r["name"] == "Camera"][0]
    mc = cam["m"] / 1000.0
    return M - mc, (M * x - mc * cam["pos"][0]) / (M - mc)


def gear_criteria(M, x_cg, x_m, track, drop):
    """The placement criteria of page 8.3 in both loadings, for an aircraft that stands higher by drop."""
    z = -E8.Z_GROUND + drop                                         # m, from the ground to the fuselage axis
    tail_h = z - E8.RF
    a_td = math.degrees(math.atan(tail_h / (E8.GEAR["tail_x"] - x_m)))
    z_cg = X.LOADED["cg"][2]
    out = dict(alpha_td=a_td, prop=z - E8.R_PROP)
    for name, (m, x) in dict(loaded=(M, x_cg), empty=_empty_cg(M, x_cg)).items():
        h = z + (z_cg if name == "loaded" else X.EMPTY["cg"][2])
        ax, ay = x_m - E8.GEAR["x_n"], track / 2.0
        d = ay * (x - E8.GEAR["x_n"]) / math.hypot(ax, ay)
        out[name] = dict(tipback=math.degrees(math.atan((x_m - x) / h)), overturn=math.degrees(math.atan(h / d)), nose=(x_m - x) / ax, h=h, x=x)
    return out


def _rotation(M, x_cg, x_m, drop, mu, rho, loading="loaded"):
    """Rotation speed of page 8.3 for another gear: the same moments about the main contact."""
    keep = (E8.Z_GROUND, E8.GEAR["x_m"], E8.EX["mu"], E8.RHO, E8.mass_properties)
    mp = dict(keep[4]())
    mp["Loaded"] = dict(mp["Loaded"], W=M * G, cg=(x_cg, 0.0, (X.LOADED if loading == "loaded" else X.EMPTY)["cg"][2]))
    try:
        E8.Z_GROUND = keep[0] - drop
        E8.EX["mu"], E8.RHO = mu, rho
        E8.mass_properties = lambda: mp
        return E8.rotation_speed(x_m)
    finally:
        E8.Z_GROUND, E8.GEAR["x_m"], E8.EX["mu"], E8.RHO, E8.mass_properties = keep


@lru_cache(None)
def change():
    """Larger wheels on the aircraft as built, with the friction and the drag found in flight, first
    alone and then with what the other disciplines ask for."""
    c = compare()
    M0, x0 = WB["M"], WB["x"]
    mu_new = PULL["new"] / (WB["W"])
    dA = 3.0 * (WHEEL_NEW["D"] - WHEEL_OLD["D"]) * WHEEL_W          # m^2, frontal area added by three wheels
    dcd = WHEEL_K * dA / S
    dm = WHEEL_NEW["m"] - WHEEL_OLD["m"]
    xm0, xn = SCALES[1][3], SCALES[0][3]

    def state(name, x_m, new, shorter=0.0):
        track = E8.GEAR["track"]
        drop = (0.5 * (WHEEL_NEW["D"] - WHEEL_OLD["D"]) if new else 0.0) - shorter
        leg0 = E8.main_leg()
        leg = dict(leg0, h=leg0["h"] - shorter, ell=math.hypot(leg0["a_y"], leg0["h"] - shorter))
        rho_w = E8.MAT["music wire"]["rho"] * E8.tube(1000.0 * E8.WIRE_D, 0.0)["A"]
        dw = 2.0 * rho_w * (leg["ell"] - leg0["ell"])               # kg, the shorter wire of the two main legs
        m_main = 2.0 * WHEEL_OLD["m"] + 2.0 * rho_w * leg0["ell"] + E8.GEAR["fittings_main_g"] / 1000.0
        M = M0 + (3.0 * dm if new else 0.0) + dw
        mom = M0 * x0 + m_main * (x_m - xm0) + ((dm * xn + 2.0 * dm * x_m) if new else 0.0) + dw * x_m
        x = mom / M
        mac = (x - E8.X_LEMAC) / E8.MAC
        mu = mu_new if new else c["mu"]
        r = model(M * G, mac, RHO, c["dcd0"] + (dcd if new else 0.0), mu)
        s = E8.strut(1000.0 * E8.WIRE_D, W_N=M * G, leg=leg)
        both = {"loaded": (M, x), "empty": _empty_cg(M, x)}
        VR = {q: _rotation(m, xc, x_m, drop, mu, RHO, q) for q, (m, xc) in both.items()}
        return dict(name=name, M=M, x=x, mac=mac, r=r, crit=gear_criteria(M, x, x_m, track, drop), strut=s, x_m=x_m, leg=leg, mu=mu,
                    VR=VR["loaded"], VR_empty=VR["empty"], dw=dw)

    def both_hold(x_m, shorter):
        """Tip-back without the camera, and the nose lifting before the liftoff speed with it."""
        s = state("trial", x_m, True, shorter)
        return s["crit"]["empty"]["tipback"] >= s["crit"]["alpha_td"] + 2.0, s["VR"] <= s["r"]["V_lo"]

    stations = [0.400 + 0.001 * i for i in range(26)]
    old_legs = [both_hold(x, 0.0) for x in stations]
    light = model(X.W, X.XCG, RHO, c["dcd0"], c["mu"])
    clean = model(WB["W"], WB["mac"], RHO, 0.5 * c["dcd0"], c["mu"])
    both = model(X.W + dm * 3.0 * G, X.XCG, RHO, c["dcd0"] + dcd, mu_new)          # the designed mass and the larger wheels
    return dict(light=light, clean=clean, both=both, base=state("as built", xm0, False), only=state("wheels only", xm0, True),
                moved=state("wheels, gear moved aft", X_MAIN_MOVED, True), full=state("wheels, shorter legs", X_MAIN_NEW, True, SHORTER), dcd=dcd, dm=3.0 * dm, dA=dA, mu_new=mu_new, mu_pull=PULL["old"] / WB["W"],
                old_legs_ok=[x for x, h in zip(stations, old_legs) if all(h)], first_tipback=min(x for x, h in zip(stations, old_legs) if h[0]))


if __name__ == "__main__":
    import time
    a = time.time()
    H, ev = fly()
    print("fly", time.time() - a, {k: {q: round(float(z), 3) for q, z in v.items()} for k, v in ev.items()})
    log = make_log()
    print("log", time.time() - a)
    r = process()
    print("process", time.time() - a)
    for k, v in r.items():
        if not isinstance(v, (np.ndarray, tuple)) and not callable(v):
            print(k, v)
    c = compare()
    print("compare", time.time() - a)
    for k, v in c.items():
        if k != "meas":
            print(k, v)
    for q in takeoffs()["rows"]:
        print({k: round(float(v), 3) for k, v in q.items()})
    z = accident()
    print("accident", time.time() - a, {k: v for k, v in z.items() if k not in ("log", "H", "L")})
    for k in np.arange(-1.0, z["t_imp"], 0.25):
        print(round(k, 2), {q: round(float(np.interp(k, z["H"]["t"], z["H"][q])), 2) for q in "V gam h th des n cmd surf Ib".split()},
              "| linked", {q: round(float(np.interp(k, z["L"]["t"], z["L"][q])), 2) for q in "V h th n surf".split()})
    q = change()
    print("change", time.time() - a, {k: q[k] for k in ("dcd", "dm", "dA", "mu_new", "mu_pull")})
    for n in ("light", "clean"):
        print(n, {k: round(float(v), 3) for k, v in q[n].items()})
    for n in ("base", "only", "moved", "full"):
        w = q[n]
        print(n, {k: w[k] for k in ("M", "x", "mac", "x_m", "VR", "VR_empty")}, w["crit"], {k: w["strut"][k] for k in ("nL", "ms", "defl_share")})
        print("   ", {k: round(float(v), 3) for k, v in w["r"].items()})

"""The example of Chapter 9: the performance of the survey aircraft as it was built up in
Chapter 8.

The aircraft is the invented survey aircraft of Chapters 1 to 8. Nothing about it is retyped
here; the analysis reads it from the earlier chapters:
  - weight and center of gravity: the weight build-up of page 8.6 (chapter_8.mass_properties),
    camera on board, and without the camera for the payload sweep;
  - drag: the trimmed drag polar of page 5.4 (chapter_5.cd_trim) at that center of gravity;
  - propulsion: the torque balance of the motor and the propeller of page 6.3 (chapter_6), here
    with the air density as an argument; at sea level it is asserted equal to chapter_6.operate;
  - battery: the pack of page 6.2 (four cells, 3.3 Ah, 0.028 ohm), the two capacity factors of
    page 3.2, and the average avionics power of page 7.3;
  - mission: the survey mission of page 3.2; requirements: Chapters 1 and 2.

Invented for this chapter (none of it a given of the course RFP or a value of an aircraft
designed for it): the descent and the approach circuit that close the mission, the hot day at
the field, the headwind of the range example, and the airspeed and GPS readings of page 9.4.

Conventions. SI units inside the functions. "Battery power" is the power drawn from the cells:
the input of the speed controller, plus the avionics, plus the heat in the pack resistance.
The reference battery state is 14.8 V at the speed controller, the state of the performance
numbers of Chapter 6; the takeoff is also judged on a pack at its nominal open-circuit voltage,
the rule of page 6.3. Every speed the chapter quotes keeps the stall margin K_SPEED: at least
1.2 times the stall speed, so the lift coefficient is at most C_Lmax / 1.44.

The module does the analysis once; the page modules p91 to p94 draw and print from it.
"""
import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np

from chapter_2.example import EX, load_factor
from chapter_3 import example as C3
from chapter_5 import example as E5
from chapter_5.example import GEO as G5, N as N5, cd_trim, aircraft_coeffs
from chapter_6 import example as E6
from chapter_8 import example as E8
from chapter_1.p13_requirements import COMPLIANCE

_HERE = Path(__file__).resolve().parent
_C7 = json.loads((_HERE.parent / "chapter_7" / "values.json").read_text(encoding="utf-8"))["power-and-wiring"]
_C3 = json.loads((_HERE.parent / "chapter_3" / "values.json").read_text(encoding="utf-8"))["mission-energy"]


def num(t):
    """A printed number back to a float (thousands commas, true minus)."""
    return float(str(t).replace(",", "").replace("−", "-"))


# ------------------------------------------------------------------ carried from earlier chapters
G = EX["g"]
RHO0 = EX["rho"]                       # kg/m^3, sea level, standard atmosphere
S = N5("S")                            # m^2
B_SPAN = N5("b")                       # m
CLMAX = EX["CLmax"]
CD0, K_IND = N5("CD0"), N5("K")        # the clean polar of page 5.2
MU = EX["mu"]                          # rolling friction on dry, short grass
K_SPEED = EX["k_TO"]                   # 1.2: the stall margin on every quoted speed
CL_LIMIT = CLMAX / K_SPEED ** 2        # the highest lift coefficient the chapter allows in flight
V_CR, V_TURN, R_TURN = EX["V_cr"], EX["V_turn"], EX["R"]
GAMMA_REQ = EX["gamma"]                # deg, climb angle after takeoff, at least
S_TO_REQ = EX["s_TO"]                  # m, ground roll, at most
V_S_REQ = EX["V_s"]                    # m/s, stall speed, at most
K_APP = G5["k_app"]                    # approach speed over stall speed (page 5.5)

MP = E8.mass_properties()
LOADED, EMPTY = MP["Loaded"], MP["Without payload"]
W = LOADED["W"]                        # N, the loaded weight of the build-up
M = LOADED["M"]                        # kg
XCG = LOADED["cg_mac"]                 # the loaded center of gravity, fraction of the MAC
M_EMPTY = EMPTY["M"]                   # kg, the aircraft without its payload (battery on board)
M_PAYLOAD = M - M_EMPTY                # kg, the camera of page 3.3
N_LIMIT = E8.vn()["npos"]              # positive limit load factor of page 8.1

PACK = E6.PACK
V_NOM, V_FULL = E6.V_NOM, E6.V_FULL
R_PACK = PACK["R"]
E_PACK = E6.N("E-pack")                # Wh, stored
ETA_USE, ETA_TEMP = C3.SIZ["eta_use"], C3.SIZ["eta_temp"]
E_USABLE = ETA_USE * ETA_TEMP * E_PACK          # Wh
P_AVIONICS = num(_C7["P-avg"])         # W, average avionics power (page 7.3)
E_SPECIFIC = C3.SIZ["e_B"]             # Wh/kg, specific energy of the pack
BURST_S = 60.0                         # s, longest full-throttle burst the power module leads take (page 7.3)

# the survey mission of page 3.2
H_SURVEY = C3.SIZ["h"]
D_TRANSIT = C3.SIZ["d_transit"]
N_LINES = C3.SIZ["n_lines"]
LINE = C3.SIZ["line"]
SPACING = C3.SPACING
N_WU = C3.SIZ["N_wu"]
T_WU = num(_C3["T-wu"])                # s, the ground running of page 3.2: N_WU takeoffs of page 3.2, held as a
                                       # time (the ground checks do not shorten when the computed roll does)
assert abs(T_WU - N_WU * num(_C3["T-to"])) < 0.06

# ------------------------------------------------------------------ invented for this chapter
H_CIRCUIT = 30.0                       # m, the height of the circuit flown before the landing
APPROACH_LENGTH = 600.0                # m, the circuit, flown level at the approach speed
FIELD = dict(elev=500.0, T_C=35.0)     # a hot afternoon at a field 500 m above sea level: elevation m, temperature deg C
HEADWIND = COMPLIANCE[4][2]            # m/s, the wind threshold of the requirement of page 1.3
DT_TAKEOFF = 0.002                     # s, the time step of the ground roll
DT_STUDY = (0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.002, 0.001)
TAKEOFF_HEADWIND = 3.0                 # m/s, a light breeze along the runway, for the sensitivity chart
# airspeed and GPS readings of page 9.4 (invented): the pitot reading held on two opposite legs,
# and the ground speeds the GPS logged on them
PITOT_EAS = 16.0
GPS_LEGS = (20.3, 13.1)


# ================================================================== the atmosphere
def isa_density(h, T_C=None):
    """Air density (kg/m^3) at geometric height h (m): the standard-atmosphere pressure at h with
    the air temperature T_C (deg C) if given, else the standard temperature."""
    T0, p0, lapse, R = 288.15, 101325.0, 0.0065, 287.05287
    p = p0 * (1.0 - lapse * h / T0) ** (G / (R * lapse))
    T = (T_C + 273.15) if T_C is not None else T0 - lapse * h
    return p / (R * T), p, T


RHO_FIELD = isa_density(FIELD["elev"], FIELD["T_C"])[0]


# ================================================================== the propulsion, with the density
def _prop_torque(omega, V, rho):
    n = omega / (2.0 * math.pi)
    return E6.cp(V / (n * E6.D)) * rho * n ** 2 * E6.D ** 5 / (2.0 * math.pi)


def operate(V, thr=1.0, Vb=V_NOM, rho=RHO0):
    """chapter_6.operate with the air density as an argument: the operating point at airspeed V,
    throttle thr, voltage Vb at the speed controller. None outside the propeller data."""
    hi = thr * Vb / E6.KT
    lo = max(2.0 * math.pi * V / (E6.D * E6.J_MAX), 1e-3 * hi)
    f = lambda w: E6.motor_torque(w, thr, Vb) - _prop_torque(w, V, rho)      # noqa: E731
    if not (lo < hi and f(lo) > 0.0 and f(hi) < 0.0):
        return None
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) > 0.0 else (lo, mid)
    w = 0.5 * (lo + hi)
    n = w / (2.0 * math.pi)
    J = V / (n * E6.D)
    P = float(E6.cp(J)) * rho * n ** 3 * E6.D ** 5
    I = P / (E6.KT * w) + E6.I0
    T = float(E6.ct(J)) * rho * n ** 2 * E6.D ** 4
    PB = thr * Vb * I
    return dict(rpm=60.0 * n, omega=w, J=J, T=T, Q=P / w, P=P, I=I, PB=PB, eta_p=T * V / P, eta_m=P / PB, thr=thr, Vb=Vb)


def operate_pack(V, Voc, rho=RHO0):
    """Full throttle on a pack of open-circuit voltage Voc, the voltage at the speed controller
    sagging by the current times the pack resistance (chapter_6.operate_pack, with the density)."""
    Vb = Voc
    for _ in range(60):
        o = operate(V, 1.0, Vb, rho)
        if o is None:
            return None
        new = Voc - o["I"] * R_PACK
        done = abs(new - Vb) < 1e-10
        Vb = new
        if done:
            break
    return operate(V, 1.0, Vb, rho)


def cells_power(PB, Vb):
    """Power drawn from the cells: the speed controller input PB at voltage Vb, the avionics, and
    the heat of the battery current in the pack resistance."""
    I_B = (PB + P_AVIONICS) / Vb
    return PB + P_AVIONICS + I_B ** 2 * R_PACK


def full(V, pack="ref", rho=RHO0):
    """Full throttle at airspeed V: pack "ref" (14.8 V held at the speed controller), "full"
    (16.8 V open circuit, with sag) or "nominal" (14.8 V open circuit, with sag)."""
    if pack == "ref":
        o = operate(V, 1.0, V_NOM, rho)
    else:
        o = operate_pack(V, V_FULL if pack == "full" else V_NOM, rho)
    if o is not None:
        o["Pc"] = cells_power(o["PB"], o["Vb"])
    return o


def throttle_for(V, T_req, rho=RHO0, Vb=V_NOM):
    """The operating point at airspeed V that gives the thrust T_req, with Vb at the speed
    controller. None if T_req is more than full throttle gives: a condition outside the model,
    which has no answer (the throttle is never clamped)."""
    top = operate(V, 1.0, Vb, rho)
    if top is None or top["T"] < T_req:
        return None
    lo, hi = 0.15, 1.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        o = operate(V, mid, Vb, rho)
        lo, hi = (mid, hi) if (o is None or o["T"] < T_req) else (lo, mid)
    o = operate(V, hi, Vb, rho)
    o["Pc"] = cells_power(o["PB"], Vb)
    return o


# ================================================================== the airframe
def stall_speed(w=W, rho=RHO0):
    return math.sqrt(2.0 * w / (rho * S * CLMAX))


def drag(V, w=W, n=1.0, cos_g=1.0, rho=RHO0, xcg=XCG):
    """Drag (N) and lift coefficient at airspeed V, load factor n, climb angle with cosine cos_g:
    the trimmed polar of page 5.4 at the center of gravity xcg."""
    q = 0.5 * rho * V * V
    CL = n * cos_g * w / (q * S)
    return q * S * float(cd_trim(CL, xcg)), CL


def drag_parts(V, w=W, rho=RHO0, xcg=XCG):
    """Level-flight drag split into its parasite part (C_D0) and the rest (induced drag of the wing
    and of the tail, and the tail force tilted by the downwash), N."""
    q = 0.5 * rho * V * V
    total, CL = drag(V, w, rho=rho, xcg=xcg)
    return q * S * CD0, total - q * S * CD0, total


def level(V, w=W, rho=RHO0, xcg=XCG):
    """Steady level flight at V: drag, lift coefficient, power at the airframe D V and the
    operating point that supplies the drag (None if the thrust is not available)."""
    D, CL = drag(V, w, rho=rho, xcg=xcg)
    o = throttle_for(V, D, rho)
    return dict(V=V, D=D, CL=CL, P_air=D * V, op=o, Pc=None if o is None else o["Pc"])


def _golden(f, a, b, tol=1e-4):
    """The minimum of f on [a, b] by golden-section search."""
    r = (math.sqrt(5.0) - 1.0) / 2.0
    c, d = b - r * (b - a), a + r * (b - a)
    fc, fd = f(c), f(d)
    while b - a > tol:
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - r * (b - a)
            fc = f(c)
        else:
            a, c, fc = c, d, fd
            d = a + r * (b - a)
            fd = f(d)
    return 0.5 * (a + b)


@lru_cache(None)
def v_max(pack="ref", w=W, rho=RHO0):
    """Maximum level speed: full-throttle thrust equals the trimmed drag."""
    f = lambda V: (full(V, pack, rho) or dict(T=-1.0))["T"] - drag(V, w, rho=rho)[0]      # noqa: E731
    lo, hi = V_CR, 45.0
    assert f(lo) > 0.0 > f(hi)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) > 0.0 else (lo, mid)
    return 0.5 * (lo + hi)


@lru_cache(None)
def sweep(w=W, rho=RHO0, step=0.25):
    """Level flight from the stall speed to the maximum level speed: arrays of V, D, the parasite
    part of D, C_L, D V, battery power required, battery power available at full throttle, thrust
    available, the efficiencies and the throttle."""
    Vs, Vm = stall_speed(w, rho), v_max("ref", w, rho)
    V = np.r_[Vs, np.arange(math.ceil(Vs / step) * step, Vm, step), Vm]
    out = {k: np.full(V.size, np.nan) for k in ("D", "Dp", "CL", "Pair", "Pc", "Pc_av", "T_av", "eta_p", "eta_m", "eta", "thr")}
    for i, v in enumerate(V):
        lv = level(float(v), w, rho)
        Dp, _, D = drag_parts(float(v), w, rho)
        out["D"][i], out["Dp"][i], out["CL"][i], out["Pair"][i] = D, Dp, lv["CL"], lv["P_air"]
        top = full(float(v), "ref", rho)
        out["Pc_av"][i], out["T_av"][i] = top["Pc"], top["T"]
        o = lv["op"]
        if o is not None:
            out["Pc"][i], out["eta_p"][i], out["eta_m"][i], out["thr"][i] = o["Pc"], o["eta_p"], o["eta_m"], o["thr"]
            out["eta"][i] = D * float(v) / o["Pc"]
    out["V"] = V
    return out


@lru_cache(None)
def optima(w=W, rho=RHO0):
    """The best speeds of level flight, each searched on the exact curve, with the stall margin
    (V >= 1.2 V_s) and without it: endurance at the airframe (least D V) and at the battery (least
    battery power); range at the airframe (least drag) and at the battery (most V per battery
    power), and the range speed in a headwind HEADWIND (most (V - w) per battery power)."""
    Vs = stall_speed(w, rho)
    Vfloor = K_SPEED * Vs
    Vm = v_max("ref", w, rho)
    fns = dict(end_air=lambda V: drag(V, w, rho=rho)[0] * V,
               end_bat=lambda V: level(V, w, rho)["Pc"],
               rng_air=lambda V: drag(V, w, rho=rho)[0],
               rng_bat=lambda V: level(V, w, rho)["Pc"] / V,
               rng_wind=lambda V: level(V, w, rho)["Pc"] / (V - HEADWIND))
    out = dict(Vs=Vs, Vfloor=Vfloor)
    for k, f in fns.items():
        lo = max(Vs, HEADWIND + 1.0) if k == "rng_wind" else Vs
        Vf = _golden(f, lo + 1e-6, 0.8 * Vm)
        out[k + "_free"] = Vf
        out[k] = max(Vf, Vfloor)
    return out


def closed_form(w=W, rho=RHO0):
    """Speeds of least drag and least power of the parabolic clean polar of page 5.2."""
    Vmd = math.sqrt(2.0 * w / (rho * S)) * (K_IND / CD0) ** 0.25
    return dict(Vmd=Vmd, Vmp=Vmd * 3.0 ** -0.25)


def endurance_range(w=W, rho=RHO0):
    """Endurance (min) at the battery best-endurance speed and range (km) at the battery best-range
    speed, on the usable energy; with the stall margin."""
    o = optima(w, rho)
    Pe = level(o["end_bat"], w, rho)["Pc"]
    Pr = level(o["rng_bat"], w, rho)["Pc"]
    return dict(t_min=60.0 * E_USABLE / Pe, R_km=3.6 * E_USABLE * o["rng_bat"] / Pr, Pe=Pe, Pr=Pr)


# ================================================================== the takeoff
def cl_ground():
    """Lift coefficient of the aircraft during the ground roll: the fuselage is level on its gear
    (theta_g = 0, page 8.3), the wing incidence is 0 (page 5.4), the elevator neutral; so the lift
    coefficient is the C_L0 of the aircraft at the loaded center of gravity (page 5.4)."""
    return aircraft_coeffs(XCG)["CL0"]


CL_G = cl_ground()
CL_G_OPT = MU / (2.0 * K_IND)          # the ground lift coefficient of the least drag plus friction


@lru_cache(None)
def _thrust_table(pack, rho, vmax=20.0, step=0.02):
    """Full-throttle thrust and battery power against airspeed, for the ground roll."""
    V = np.arange(0.0, vmax + step / 2, step)
    T, Pc = np.empty(V.size), np.empty(V.size)
    for i, v in enumerate(V):
        o = full(float(v), pack, rho)
        T[i], Pc[i] = o["T"], o["Pc"]
    return V, T, Pc


def takeoff(w=W, cl_g=None, pack="ref", rho=RHO0, dt=DT_TAKEOFF, mu=MU, wind=0.0, k_lo=K_SPEED, keep=False):
    """The ground roll at full throttle from rest to the liftoff speed k_lo V_s:
    m dV/dt = T(V) - D - mu (W - L), with D and L from the clean polar at the ground lift
    coefficient. V is the airspeed; in a headwind the aircraft starts at V = wind and the distance
    is counted over the ground. The last step is cut at the liftoff speed. Returns None when the
    aircraft stops accelerating before liftoff. keep=True adds the time history."""
    cl_g = CL_G if cl_g is None else cl_g
    V_lo = k_lo * stall_speed(w, rho)
    Vt, Tt, Pt = _thrust_table(pack, rho)
    m = w / G
    cdg = CD0 + K_IND * cl_g ** 2
    V, x, t, E, work = float(wind), 0.0, 0.0, 0.0, 0.0
    hist = [(0.0, V, 0.0)]
    while True:
        q = 0.5 * rho * V * V * S
        T = float(np.interp(V, Vt, Tt))
        a = (T - q * cdg - mu * max(w - q * cl_g, 0.0)) / m
        if not a > 0.0:
            return None
        if V + a * dt >= V_lo:                     # the last step, cut at the liftoff speed
            h = (V_lo - V) / a
            gs = V - wind
            x += gs * h + 0.5 * a * h * h
            work += T * (gs * h + 0.5 * a * h * h)
            E += float(np.interp(V, Vt, Pt)) * h
            t += h
            V = V_lo
            hist.append((t, V, x))
            break
        gs = V - wind
        ds = gs * dt + 0.5 * a * dt * dt
        x += ds
        work += T * ds
        E += float(np.interp(V, Vt, Pt)) * dt
        V += a * dt
        t += dt
        if keep:
            hist.append((t, V, x))
    out = dict(s=x, t=t, V_lo=V_lo, T_mean=work / x, E_Wh=E / 3600.0, cl_g=cl_g)
    if keep:
        out["hist"] = np.array(hist)
    return out


# ================================================================== the climb
def climb_at(V, w=W, pack="ref", rho=RHO0):
    """Steady climb at airspeed V at full throttle, exact: T - D(L = W cos gamma) - W sin gamma = 0.
    Returns gamma (deg), the rate of climb and the small-angle rate of climb (T - D_level) V / W."""
    o = full(V, pack, rho)
    T = o["T"]
    f = lambda g: T - drag(V, w, cos_g=math.cos(g), rho=rho)[0] - w * math.sin(g)      # noqa: E731
    if f(0.0) <= 0.0:
        return None
    lo, hi = 0.0, math.radians(89.0)
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) > 0.0 else (lo, mid)
    g = 0.5 * (lo + hi)
    approx = (T - drag(V, w, rho=rho)[0]) * V / w
    return dict(V=V, gamma=math.degrees(g), roc=V * math.sin(g), roc_small=approx, T=T, Pc=o["Pc"])


@lru_cache(None)
def climb(w=W, pack="ref", rho=RHO0):
    """Best rate (V_y) and best angle (V_x) of climb at full throttle, from 1.2 V_s up; the time and
    the horizontal distance to the survey height at V_y; the climb angle at the liftoff speed."""
    Vfloor = K_SPEED * stall_speed(w, rho)
    Vm = v_max(pack, w, rho) if pack == "ref" else v_max("ref", w, rho)
    Vy = _golden(lambda V: -climb_at(V, w, pack, rho)["roc"], Vfloor, 0.9 * Vm)
    Vx = _golden(lambda V: -climb_at(V, w, pack, rho)["gamma"], Vfloor, 0.9 * Vm)
    Vy, Vx = max(Vy, Vfloor), max(Vx, Vfloor)
    cy = climb_at(Vy, w, pack, rho)
    t = H_SURVEY / cy["roc"]
    return dict(Vy=Vy, Vx=Vx, y=cy, x=climb_at(Vx, w, pack, rho), lo=climb_at(Vfloor, w, pack, rho),
                t=t, dist=Vy * math.cos(math.radians(cy["gamma"])) * t, Vfloor=Vfloor)


# ================================================================== the turn
def turn(V=V_TURN, R=R_TURN, w=W, rho=RHO0):
    """A level turn of radius R at airspeed V: load factor, bank angle, lift coefficient, drag and
    the battery power required and available."""
    n = math.sqrt(1.0 + (V * V / (R * G)) ** 2)
    D, CL = drag(V, w, n=n, rho=rho)
    o = throttle_for(V, D, rho)
    top = full(V, "ref", rho)
    return dict(V=V, R=R, n=n, phi=math.degrees(math.acos(1.0 / n)), CL=CL, D=D, op=o, Pc=None if o is None else o["Pc"],
                Pc_av=top["Pc"], T_av=top["T"], Pc_level=level(V, w, rho)["Pc"])


def n_limits(V, w=W, rho=RHO0):
    """The three load factors that limit a sustained level turn at airspeed V: the stall margin
    (C_L = C_Lmax / 1.44), the thrust at full throttle (T = D at load factor n), and the positive
    limit load factor of page 8.1."""
    q = 0.5 * rho * V * V
    n_cl = q * S * CL_LIMIT / w
    T = full(V, "ref", rho)["T"]
    f = lambda n: T - drag(V, w, n=n, rho=rho)[0]      # noqa: E731
    if f(1.0) <= 0.0:
        n_t = float("nan")
    else:
        lo, hi = 1.0, 20.0
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if f(mid) > 0.0 else (lo, mid)
        n_t = 0.5 * (lo + hi)
    return dict(cl=n_cl, thrust=n_t, structure=N_LIMIT)


def radius(V, n):
    return V * V / (G * math.sqrt(n * n - 1.0)) if n > 1.0 else float("inf")


# ================================================================== the mission
def _segment(name, dt, Pc, h0, h1, V, x=0.0):
    return dict(name=name, t=dt, Pc=Pc, E=Pc * dt / 3600.0, h0=h0, h1=h1, V=V, x=x)


@lru_cache(None)
def mission(w=W, wind=0.0, rho=RHO0):
    """The survey mission of page 3.2 flown segment by segment at constant speed in each segment
    (accelerations between segments are not modeled), the turns at their own load factor:
    warm-up (the ground running time of page 3.2 at the static full-throttle power), ground
    roll, climb at V_y at full throttle, cruise out, survey lines and turns,
    cruise back, descent with the throttle closed at the best-glide speed to the circuit height,
    the circuit flown level at the approach speed, and the final glide with the throttle closed
    at the approach speed. The propeller adds no drag with the throttle closed (not modeled).
    wind (m/s) blows along the transit (a headwind on the way out) and along the survey lines
    (a headwind on every other line). Returns the segments, and the energy, the time and the
    battery power of one survey line and one turn. None if a segment cannot be flown (the
    aircraft does not lift off, cannot climb, or lacks the thrust for a segment)."""
    roll = takeoff(w, rho=rho)
    if roll is None or climb_at(K_SPEED * stall_speed(w, rho), w, "ref", rho) is None:
        return None
    cl = climb(w, rho=rho)
    if any(level(V, w, rho)["op"] is None for V in (V_CR, V_TURN, K_APP * stall_speed(w, rho))) \
            or turn(V_TURN, R_TURN, w, rho)["op"] is None:
        return None
    static = full(0.0, "ref", rho)["Pc"]
    segs = [_segment("Warm-up", T_WU, static, 0.0, 0.0, 0.0),
            _segment("Ground roll", roll["t"], roll["E_Wh"] * 3600.0 / roll["t"], 0.0, 0.0, roll["V_lo"], roll["s"]),
            _segment("Climb", cl["t"], cl["y"]["Pc"], 0.0, H_SURVEY, cl["Vy"], cl["dist"])]
    cr = level(V_CR, w, rho)
    segs.append(_segment("Cruise out", D_TRANSIT / (V_CR - wind), cr["Pc"], H_SURVEY, H_SURVEY, V_CR, D_TRANSIT))
    ln = level(V_TURN, w, rho)
    tn = turn(V_TURN, R_TURN, w, rho)
    t_turn = math.pi * R_TURN / V_TURN
    for i in range(N_LINES):
        gs = V_TURN - wind if i % 2 == 0 else V_TURN + wind
        segs.append(_segment(f"Line {i + 1}", LINE / gs, ln["Pc"], H_SURVEY, H_SURVEY, V_TURN, LINE))
        if i < N_LINES - 1:
            segs.append(_segment(f"Turn {i + 1}", t_turn, tn["Pc"], H_SURVEY, H_SURVEY, V_TURN, math.pi * R_TURN))
    segs.append(_segment("Cruise back", D_TRANSIT / (V_CR + wind), cr["Pc"], H_SURVEY, H_SURVEY, V_CR, D_TRANSIT))
    ld, cl_bg = E5.ld_max_trim(XCG)
    V_bg = math.sqrt(2.0 * w / (rho * S * cl_bg))
    sink = V_bg * math.sin(math.atan(1.0 / ld))
    idle = cells_power(0.0, V_NOM)
    segs.append(_segment("Descent", (H_SURVEY - H_CIRCUIT) / sink, idle, H_SURVEY, H_CIRCUIT, V_bg,
                         (H_SURVEY - H_CIRCUIT) * ld))
    V_app = K_APP * stall_speed(w, rho)
    ap = level(V_app, w, rho)
    segs.append(_segment("Circuit", APPROACH_LENGTH / V_app, ap["Pc"], H_CIRCUIT, H_CIRCUIT, V_app, APPROACH_LENGTH))
    ld_app = ap["CL"] * 0.5 * rho * V_app ** 2 * S / ap["D"]
    sink_app = V_app * math.sin(math.atan(1.0 / ld_app))
    segs.append(_segment("Final glide", H_CIRCUIT / sink_app, idle, H_CIRCUIT, 0.0, V_app, H_CIRCUIT * ld_app))
    E = sum(s["E"] for s in segs)
    T = sum(s["t"] for s in segs)
    # one more line and turn: the line time is the mean of an upwind and a downwind line
    t_line = 0.5 * LINE * (1.0 / (V_TURN - wind) + 1.0 / (V_TURN + wind))
    pair_E = t_line * ln["Pc"] / 3600.0 + t_turn * tn["Pc"] / 3600.0
    return dict(segs=segs, E=E, T=T, left=E_USABLE - E, ld=ld, V_bg=V_bg, sink=sink, V_app=V_app,
                ld_app=ld_app, sink_app=sink_app,
                line_Pc=ln["Pc"], turn_Pc=tn["Pc"], cruise_Pc=cr["Pc"], pair_E=pair_E, t_turn=t_turn,
                lines_possible=N_LINES + (E_USABLE - E) / pair_E, burst=T_WU + roll["t"] + cl["t"], static_Pc=static)


def history(w=W, wind=0.0, dt=0.5):
    """Time history of the mission for a figure: time s, height m, battery power W, energy used Wh,
    state of charge (share of the stored energy)."""
    m = mission(w, wind)
    t, rows = 0.0, []
    E = 0.0
    for s in m["segs"]:
        n = max(2, int(math.ceil(s["t"] / dt)) + 1)
        ts = np.linspace(0.0, s["t"], n)
        for k, tau in enumerate(ts):
            if k == 0 and rows:
                continue
            h = s["h0"] + (s["h1"] - s["h0"]) * tau / s["t"]
            e = E + s["Pc"] * tau / 3600.0
            rows.append((t + tau, h, s["Pc"], e, 1.0 - e / E_PACK))
        t += s["t"]
        E += s["E"]
    return np.array(rows)


# ================================================================== the payload
def payload_point(m_payload, rho=RHO0):
    """Every weight-dependent result at the payload m_payload (kg), the center of gravity held at
    the loaded one: stall speed, ground roll on the nominal pack, climb angle at 1.2 V_s, lift
    coefficient of the survey turn, survey lines the usable energy allows, and the mass. The
    ground roll and the climb are judged on a pack at its nominal voltage (page 6.3)."""
    m = M_EMPTY + m_payload
    w = m * G
    roll = takeoff(w, pack="nominal", rho=rho)
    cl = climb_at(K_SPEED * stall_speed(w, rho), w, "nominal", rho)
    q = 0.5 * rho * V_TURN ** 2
    mis = mission(w)
    return dict(m_payload=m_payload, m=m, w=w, Vs=stall_speed(w, rho), s=None if roll is None else roll["s"],
                gamma=None if cl is None else cl["gamma"], CL_turn=load_factor(EX) * w / (q * S),
                lines=mis["lines_possible"])


def payload_limits():
    """The payload at which each limit is reached. Stall speed, mass and the turn lift coefficient
    are solved directly; the ground roll, the climb angle, the mission in calm air and the mission
    in the wind of the requirement (energy left at least zero) are found by bisection."""
    out = {}
    out["stall"] = RHO0 * S * CLMAX * V_S_REQ ** 2 / (2.0 * G) - M_EMPTY
    out["mass"] = COMPLIANCE[3][2] - M_EMPTY
    out["turn"] = CL_LIMIT * 0.5 * RHO0 * V_TURN ** 2 * S / (load_factor(EX) * G) - M_EMPTY

    def solve(f, lo=0.0, hi=4.0):
        assert f(lo) > 0.0 and f(hi) < 0.0
        for _ in range(40):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if f(mid) > 0.0 else (lo, mid)
        return 0.5 * (lo + hi)

    def roll_margin(p):
        r = takeoff((M_EMPTY + p) * G, pack="nominal")
        return -1.0 if r is None else S_TO_REQ - r["s"]

    def climb_margin(p):
        w = (M_EMPTY + p) * G
        c = climb_at(K_SPEED * stall_speed(w), w, "nominal")
        return -1.0 if c is None else c["gamma"] - GAMMA_REQ

    def lines_margin(p):
        m = mission((M_EMPTY + p) * G)
        return -1.0 if m is None else m["lines_possible"] - N_LINES

    def wind_margin(p):
        m = mission((M_EMPTY + p) * G, HEADWIND)
        return -1.0 if m is None else m["left"]

    out["takeoff"] = solve(roll_margin)
    out["climb"] = solve(climb_margin, hi=8.0)
    out["lines"] = solve(lines_margin, hi=3.0)
    out["wind"] = solve(wind_margin, hi=3.0)          # the survey in the wind of the requirement of page 1.3
    return out


# ================================================================== the field
def density_altitude(rho):
    """Height (m) in the standard atmosphere at which the density is rho."""
    lo, hi = -2000.0, 11000.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if isa_density(mid)[0] > rho else (lo, mid)
    return 0.5 * (lo + hi)


@lru_cache(None)
def rho_takeoff_limit(pack="nominal", s_max=S_TO_REQ):
    """The air density at which the ground roll on the pack reaches s_max."""
    lo, hi = 0.8, RHO0
    assert takeoff(pack=pack, rho=hi)["s"] < s_max < takeoff(pack=pack, rho=lo)["s"]
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        lo, hi = (lo, mid) if takeoff(pack=pack, rho=mid)["s"] < s_max else (mid, hi)
    return 0.5 * (lo + hi)


# ================================================================== airspeed
def tas_from_eas(eas, rho):
    return eas * math.sqrt(RHO0 / rho)


# ----------------------------------------------------------------- checks of the example
_o0, _o6 = operate(0.0), E6.operate(0.0)
assert abs(_o0["T"] - _o6["T"]) < 1e-9 and abs(operate(24.0, 0.75)["PB"] - E6.operate(24.0, 0.75)["PB"]) < 1e-9, \
    "the operating point with the density as an argument is chapter_6.operate at sea level"
assert abs(MP["W_ch3"] - E6.W0) < 1e-9
assert abs(isa_density(0.0)[0] - RHO0) < 1e-6, "the standard atmosphere at sea level is the density of Chapter 2"
assert stall_speed() < V_S_REQ, "the built-up aircraft meets its stall speed requirement"
assert 0.0 < CL_G < CL_G_OPT < CL_LIMIT, "the ground lift coefficient is below the best one, which is below liftoff"
assert abs(takeoff(w=E6.W0, cl_g=EX["CLG"], k_lo=E6.v_liftoff(EX) / stall_speed(E6.W0), dt=0.001)["s"]
           - E6.ground_roll()["s"]) < 0.01, "with the inputs of Chapter 6 the ground roll is the roll of page 6.3"


if __name__ == "__main__":
    import time
    t0 = time.time()
    print("W", W, "M", M, "XCG", XCG, "M_EMPTY", M_EMPTY, "payload", M_PAYLOAD, "N_LIMIT", N_LIMIT)
    print("Vs", stall_speed(), "Vfloor", K_SPEED * stall_speed(), "CL_LIMIT", CL_LIMIT, "E_usable", E_USABLE, "P_av", P_AVIONICS)
    print("Vmax ref", v_max(), "full", v_max("full"), "nominal", v_max("nominal"))
    print("closed form", closed_form())
    print("optima", optima())
    print("end/range", endurance_range())
    print("CL_G", CL_G, "opt", CL_G_OPT)
    for pk in ("ref", "full", "nominal"):
        r = takeoff(pack=pk)
        print("takeoff", pk, {k: round(v, 4) for k, v in r.items() if k != "hist"})
    print("hot day rho", RHO_FIELD, takeoff(pack="nominal", rho=RHO_FIELD)["s"], "headwind", takeoff(wind=TAKEOFF_HEADWIND)["s"])
    print("assumed CLG 0.5", takeoff(cl_g=EX["CLG"])["s"], "opt", takeoff(cl_g=CL_G_OPT)["s"])
    print("Ch6 inputs", takeoff(w=E6.W0, cl_g=EX["CLG"], k_lo=E6.v_liftoff(EX) / stall_speed(E6.W0), dt=0.001)["s"])
    for dt in DT_STUDY:
        print("dt", dt, round(takeoff(dt=dt)["s"], 4))
    c = climb()
    print("climb", {k: (round(v, 3) if isinstance(v, float) else v) for k, v in c.items()})
    tn = turn()
    print("turn", {k: (round(v, 3) if isinstance(v, float) else None) for k, v in tn.items()})
    for V in (12, 14, 16, 20, 24, 28):
        nl = n_limits(V)
        print("nlim", V, {k: round(v, 3) for k, v in nl.items()}, "R", round(radius(V, min(nl.values())), 2))
    m = mission()
    for s in m["segs"]:
        if not s["name"].startswith(("Line", "Turn")) or s["name"] in ("Line 1", "Turn 1"):
            print(f"  {s['name']:12s} t {s['t']:8.2f} Pc {s['Pc']:7.2f} E {s['E']:6.3f}")
    print("mission E", m["E"], "T", m["T"], "left", m["left"], "lines possible", m["lines_possible"], "burst", m["burst"],
          "Vbg", m["V_bg"], "sink", m["sink"], "LD", m["ld"])
    mw = mission(wind=HEADWIND)
    print("wind mission E", mw["E"], "T", mw["T"], "left", mw["left"])
    print("payload limits", payload_limits())
    print("field", isa_density(FIELD["elev"], FIELD["T_C"]), "TAS", tas_from_eas(PITOT_EAS, RHO_FIELD))
    print("time", time.time() - t0)

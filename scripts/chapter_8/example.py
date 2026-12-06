"""The example of Chapter 8: the loads, the structure, the landing gear and the mass properties
of the survey aircraft.

The aircraft is the invented survey aircraft of Chapters 1 to 7. Its weight and wing loading
come from page 3.3, its geometry, airfoil, tail and control surfaces from Chapter 5
(chapter_5/example.py), its motor, battery and maximum level speed from Chapter 6, and its
avionics, their positions and the wiring from Chapter 7. Everything defined in this module
(materials, sections, structure masses, landing gear, gusts, sink rate, allowables) is
invented for these notes. None of it is a given of the course RFP and none is a value of an
aircraft designed for it.

One datum for every position, the one of Chapter 7: x from the nose of the fuselage, positive
aft; y from the plane of symmetry, positive toward the right wing; z from the fuselage
centerline, positive up. Lengths in meters and masses in grams unless a name says otherwise;
sizes of the mass items in millimeters (length along x, width along y, height along z).
Forces in newtons, moments in newton meters, stresses in pascals inside the functions.

The module does the analysis once; the page modules p81 to p86 draw and print from it.
Page 8.5 (the built-up wing box) keeps its own analysis in p85, because nothing else in the
chapter depends on it.
"""
import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np

from figkit import fmt, fmt_dec
from chapter_2.example import EX
from chapter_5 import example as E5
from chapter_5.example import GEO, SEC, N as N5, chord, tau
from chapter_6 import example as E6
from chapter_6.example import CH7 as C6
from chapter_7 import example as E7

G0 = EX["g"]
RHO = EX["rho"]
_HERE = Path(__file__).resolve().parent
_C7 = json.loads((_HERE.parent / "chapter_7" / "values.json").read_text(encoding="utf-8"))["power-and-wiring"]


def num(t):
    """A printed number back to a float (thousands commas, true minus)."""
    return float(str(t).replace(",", "").replace("−", "-"))


# ------------------------------------------------------------------ carried from earlier chapters
W = GEO["W0"]                  # N, takeoff weight of page 3.3: the design weight of the loads
WS = GEO["WS"]                 # N/m^2
S = N5("S")
B = N5("b")
SEMI = B / 2.0
CR, CT, MAC = N5("cr"), N5("ct"), N5("mac")
X_QC = GEO["x_qc"]             # m, wing quarter-chord line (straight), the wing aerodynamic center
X_LEMAC = E7.X_LEMAC
X_AC = X_QC                    # aerodynamic center of the wing at the quarter chord of the mean chord
X_T = X_QC + GEO["l_t"]        # m, quarter chord of the horizontal tail
X_V = X_QC + GEO["l_v"]        # m, quarter chord of the vertical tail
ST, BT, CTT = N5("St"), N5("bt"), N5("ct_t")
SV, HV, CV = N5("Sv"), N5("hv"), N5("cv")
LF, DF = GEO["l_f"], GEO["d_f"]
RF = DF / 2.0
CM0 = SEC["Cm0"]               # section pitching moment about the quarter chord (SD7062), used for the wing
AW, AT, AV = N5("aW"), N5("aT"), N5("aV")      # per radian
TAU_E = tau(GEO["E"])                          # elevator effectiveness, with the viscous factor of Chapter 5
TAU_R = tau(GEO["cr_cv"])                      # rudder effectiveness
DE_UP = -GEO["de_lim"][0]                      # deg, full trailing-edge-up elevator (25)
DR = GEO["dr_lim"]                             # deg, full rudder
V_CRUISE = EX["V_cr"]                          # m/s, cruise speed of Chapter 2: the design cruise speed V_C
V_MAX = C6["max_level_speed_full_pack_m_s"]    # m/s, maximum level speed on a full pack (page 6.3)
V_TO = E6.v_liftoff(EX)                        # m/s, liftoff speed of Chapters 2 and 6
WHEEL_D = {g[0]: g for g in GEO["gear"]}["Wheels"][3]          # m, wheel diameter of page 5.2
NOSE_H = {g[0]: g for g in GEO["gear"]}["Nose strut"][3]       # m, nose strut length of page 5.2
MAIN_H = {g[0]: g for g in GEO["gear"]}["Main struts"][3]      # m, height of a main strut of page 5.2
WIRE_D = {g[0]: g for g in GEO["gear"]}["Main struts"][4]      # m, the struts are round wire of this diameter
R_PROP = C6["propeller_diameter_m"] / 2.0

# ------------------------------------------------------------------------------ the V-n diagram
VN = dict(
    CLmin=-0.7,          # inverted maximum lift coefficient (invented)
    FS=1.5,              # ultimate factor: ultimate load = 1.5 x limit load
    n_lo=2.5, n_hi=3.8,  # the bracket of the positive limit load factor (lecture, certification form)
    neg=0.4,             # negative limit = -0.4 x positive limit
    VD_factor=1.25,      # V_D = 1.25 x the higher of V_C and V_max
    VNE_factor=0.9,      # V_NE = 0.9 x V_D
    U_cert=(15.24, 7.62),   # m/s, certification gusts at V_C and V_D (50 and 25 ft/s)
    U_site=(4.5, 2.25),     # m/s, operational gusts at the flying field, at V_C and V_D (invented)
)
LB = 4.448222        # N per pound force


def n_far(W_N=W):
    """Positive limit load factor from the certification weight formula (W in pounds)."""
    W_lb = W_N / LB
    raw = 2.1 + 24000.0 / (W_lb + 10000.0)
    return raw, min(max(raw, VN["n_lo"]), VN["n_hi"])


def stall_speed(CL, n=1.0, ws=WS):
    return math.sqrt(2.0 * n * ws / (RHO * abs(CL)))


def n_stall(V, CL=None, ws=WS):
    """Load factor at which the wing stalls at equivalent airspeed V (positive or inverted)."""
    CL = EX["CLmax"] if CL is None else CL
    return 0.5 * RHO * np.asarray(V, float) ** 2 * CL / ws


def gust_mass_ratio(ws=WS, a=AW, c=MAC):
    return 2.0 * ws / (RHO * c * a * G0)


def k_gust(mu=None):
    mu = gust_mass_ratio() if mu is None else mu
    return 0.88 * mu / (5.3 + mu)


def n_gust(V, U, ws=WS, a=AW):
    """Gust load factor 1 + K_g U V a rho / (2 W/S), V and U equivalent airspeeds."""
    return 1.0 + k_gust() * U * np.asarray(V, float) * a * RHO / (2.0 * ws)


@lru_cache(None)
def vn():
    raw, npos = n_far()
    nneg = -VN["neg"] * npos
    VS = stall_speed(EX["CLmax"])
    VSn = stall_speed(VN["CLmin"])
    VA = VS * math.sqrt(npos)
    VAn = VSn * math.sqrt(-nneg)
    VC = V_CRUISE
    VD = VN["VD_factor"] * max(VC, V_MAX)
    VNE = VN["VNE_factor"] * VD
    slope_site = (n_gust(VC, VN["U_site"][0]) - 1.0) / VC
    VNO = (npos - 1.0) / slope_site
    out = dict(n_raw=raw, npos=npos, nneg=nneg, VS=VS, VSn=VSn, VA=VA, VAn=VAn, VC=VC, VD=VD, VNE=VNE, VNO=VNO,
               mu=gust_mass_ratio(), Kg=k_gust(), slope_site=slope_site,
               ng_cert_C=float(n_gust(VC, VN["U_cert"][0])), ng_cert_D=float(n_gust(VD, VN["U_cert"][1])),
               ng_site_C=float(n_gust(VC, VN["U_site"][0])), ng_site_D=float(n_gust(VD, VN["U_site"][1])),
               nstall_C=float(n_stall(VC)), Vmax=V_MAX, qA=0.5 * RHO * VA ** 2, qC=0.5 * RHO * VC ** 2,
               qD=0.5 * RHO * VD ** 2)
    out["ng_cert_C_capped"] = min(out["ng_cert_C"], out["nstall_C"])
    assert VS < VA < VC < V_MAX < VNE < VD, "the speeds in the order of the diagram"
    assert V_MAX < VNO < VNE, "the operational gust of the example meets the positive limit between V_max and V_NE"
    assert out["ng_site_C"] < npos and out["ng_site_D"] < npos, "the operational gusts stay inside the maneuver envelope"
    assert out["ng_cert_C"] > out["nstall_C"] > npos, "the certification gust at cruise is past the stall line"
    return out


# ------------------------------------------------------------------------------- materials
# Representative values for first sizing, round numbers on the low side of what handbooks give
# (invented for the example; a design takes its values from its supplier or a handbook).
# E modulus Pa, allowable direct stress Pa, allowable shear Pa (None: not used), density kg/m^3.
# Wood and carbon are checked in direct stress and in shear separately; von Mises is for the metals.
MAT = {
    "spruce":           dict(E=9e9,   sig=40e6,   tau=5e6,  rho=450.0),
    "birch plywood":    dict(E=9e9,   sig=30e6,   tau=4e6,  rho=680.0),
    "balsa":            dict(E=3.5e9, sig=8e6,    tau=1e6,  rho=160.0),
    "aluminum 6061-T6": dict(E=69e9,  sig=240e6,  tau=None, rho=2700.0),
    "carbon tube":      dict(E=110e9, sig=600e6,  tau=60e6, rho=1600.0),
    "music wire":       dict(E=200e9, sig=1500e6, tau=None, rho=7850.0),
}


def tube(do_mm, di_mm):
    """Round tube (di = 0: a rod), dimensions in mm: area m^2, I m^4, Z m^3, J m^4, outer radius m."""
    do, di = do_mm / 1000.0, di_mm / 1000.0
    I = math.pi * (do ** 4 - di ** 4) / 64.0
    return dict(A=math.pi * (do ** 2 - di ** 2) / 4.0, I=I, Z=2.0 * I / do, J=2.0 * I, r=do / 2.0)


def rect(b_mm, h_mm):
    """Solid rectangle b wide, h deep, bent about the axis across b."""
    b, h = b_mm / 1000.0, h_mm / 1000.0
    I = b * h ** 3 / 12
    return dict(A=b * h, I=I, Z=2.0 * I / h)


def margin(allow, stress):
    """Margin of safety at ultimate: allowable / (ultimate stress) - 1."""
    return allow / stress - 1.0


# ---------------------------------------------------------------------------------- the wing
STRUCT = dict(
    spar_material="carbon tube",
    spar_x=0.25,                 # chord fraction: the spar on the quarter-chord line (Chapter 7 draws it there)
    spar_candidates=[(8, 6), (10, 8), (10, 6), (12, 10)],      # mm, outside and inside diameter
    tip_limit=0.12,              # tip deflection at the limit load, at most this share of the semi-span (invented)
    tail_material="carbon tube",
    tail_candidates=[(4, 0), (6, 4), (5, 0), (8, 6)],          # mm: two rods and two tubes
    eta_t=0.90,                  # tail efficiency, dynamic pressure at the tail over free stream
    CLmax_t=1.0,                 # largest lift coefficient of a tail surface with its control deflected (invented)
    keel_material="spruce",
    keel_candidates=[(20, 12), (24, 12), (30, 12), (12, 20)],   # mm, width x depth
    keel_x=(0.062, 0.95),        # m, the keel runs from the firewall to the tail
    shell_material="balsa",
    shell_t=0.002,               # m, wall of the fuselage shell (Chapter 7)
    tailcone_x=X_QC + 0.75 * CR,     # m, station of the tailcone check: the wing trailing edge at the root
)
N_Y = 2001

# The keel is let into the bottom of the shell: the shell is cut along the bottom centerline and the
# strip's flat underside forms the bottom of the fuselage, its two lower edges on the outer skin. Its
# top must stay under the camera tray, so the room for it depends on the strip's width.
TRAY = dict(x=0.277, z=-0.044, size=(110.0, 64.0, 2.0))     # m, m, mm: plywood tray under the camera (invented)


def keel_edge(b_mm):
    """Depth below the fuselage axis of the two lower edges of a keel strip of width b_mm (m)."""
    return math.sqrt(RF ** 2 - (b_mm / 2000.0) ** 2)


def keel_room(b_mm):
    """Depth available to a keel strip of width b_mm: from its lower edges up to the underside of the tray (mm)."""
    return 1000.0 * (keel_edge(b_mm) - (-TRAY["z"] + TRAY["size"][2] / 2000.0))


def y_grid():
    return np.linspace(0.0, SEMI, N_Y)


def chord_y(y):
    return CR * (1.0 - (1.0 - GEO["taper"]) * np.asarray(y, float) / SEMI)


def schrenk(y):
    """Chord of Schrenk's approximation: the mean of the planform chord and the elliptical chord of
    the same area and span. Its integral over the semi-span is S/2."""
    y = np.asarray(y, float)
    c_ell = 4.0 * S / (math.pi * B) * np.sqrt(np.clip(1.0 - (2.0 * y / B) ** 2, 0.0, None))
    return 0.5 * (chord_y(y) + c_ell), c_ell


def _trapz(f, x):
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(x)))


def tip_integral(f, y):
    """F(y) = integral from y to the tip of f, for a sampled f (the cantilever, from the tip)."""
    seg = 0.5 * (f[1:] + f[:-1]) * np.diff(y)
    out = np.zeros_like(f)
    out[:-1] = np.cumsum(seg[::-1])[::-1]
    return out


def balance_load(n, q, x_cg=None, Wt=W):
    """Tail load that trims the aircraft at load factor n and dynamic pressure q, up positive: moments
    about the CG with the wing lift n W - L_t acting at the aerodynamic center, so the arm is x_t - x_ac.
    The CG is the loaded one of page 8.6, the forward CG, which needs the larger download."""
    x_cg = mass_properties()["Loaded"]["cg"][0] if x_cg is None else x_cg
    return (n * Wt * (x_cg - X_AC) + q * S * MAC * CM0) / (X_T - X_AC)


def wing_loads(n, q, Lt=0.0):
    """Running load, shear, bending moment and torque along the semi-span at load factor n and
    dynamic pressure q. The wing lift n W - Lt (Lt the tail load, up positive) is shared equally by
    the two sides; the torque is the lift offset w e plus the section pitching moment q c^2 Cm0,
    nose-up positive (with the spar on the quarter chord e = 0)."""
    y = y_grid()
    cs, cell = schrenk(y)
    k = (n * W - Lt) / 2.0 / _trapz(cs, y)
    w = k * cs
    Vs = tip_integral(w, y)
    M = tip_integral(Vs, y)
    e = (STRUCT["spar_x"] - 0.25) * chord_y(y)        # arm from the lift line (quarter chord) to the spar, m
    t = w * e + q * chord_y(y) ** 2 * CM0             # running torque, nose-up positive
    T = tip_integral(t, y)
    return dict(y=y, c=chord_y(y), cs=cs, cell=cell, k=k, w=w, V=Vs, M=M, t=t, T=T)


def deflection(M, EI, y):
    """Deflection of the cantilever: v'' = M/EI from the root, v(0) = v'(0) = 0."""
    slope = np.concatenate([[0.0], np.cumsum(0.5 * (M[1:] + M[:-1]) / EI * np.diff(y))])
    return np.concatenate([[0.0], np.cumsum(0.5 * (slope[1:] + slope[:-1]) * np.diff(y))])


def wing_points():
    """The five points of the envelope the wing loads are compared at."""
    v = vn()
    return [("Corner at V_A", v["npos"], v["VA"]), ("Cruise, 1 g", 1.0, v["VC"]),
            ("Positive limit at V_C", v["npos"], v["VC"]), ("Positive limit at V_D", v["npos"], v["VD"]),
            ("Negative limit at V_C", v["nneg"], v["VC"])]


@lru_cache(None)
def wing():
    v = vn()
    mat = MAT[STRUCT["spar_material"]]
    cases = []
    for name, n, V in wing_points():
        q = 0.5 * RHO * V * V
        Lt = balance_load(n, q)
        L = wing_loads(n, q, Lt)
        cases.append(dict(name=name, n=n, V=V, q=q, Lt=Lt, Lw=n * W - Lt, L=L, M0=float(L["M"][0]),
                          V0=float(L["V"][0]), T0=float(L["T"][0])))
    defl_case = max(cases, key=lambda c: abs(c["M0"]))
    rows = []
    for do, di in STRUCT["spar_candidates"]:
        s = tube(do, di)
        worst_b = worst_s = None
        for c in cases:
            sb = VN["FS"] * abs(c["M0"]) / s["Z"]
            tt = VN["FS"] * abs(c["T0"]) * s["r"] / s["J"]
            tv = VN["FS"] * 2.0 * abs(c["V0"]) / s["A"]          # transverse shear of a thin tube, 2V/A
            if worst_b is None or sb > worst_b["sb"]:
                worst_b = dict(case_b=c["name"], sb=sb)
            if worst_s is None or tt + tv > worst_s["ts"]:
                worst_s = dict(case_s=c["name"], tt=tt, tv=tv, ts=tt + tv)
        tip = float(deflection(defl_case["L"]["M"], mat["E"] * s["I"], defl_case["L"]["y"])[-1])
        mass_g = 1000.0 * mat["rho"] * s["A"] * B
        ms_b, ms_s = margin(mat["sig"], worst_b["sb"]), margin(mat["tau"], worst_s["ts"])
        ms = min(ms_b, ms_s)
        rows.append(dict(do=do, di=di, sec=s, mass_g=mass_g, ms=ms, ms_b=ms_b, ms_s=ms_s, tip=tip,
                         tip_share=tip / SEMI, strong=ms >= 0.0, stiff=tip / SEMI <= STRUCT["tip_limit"],
                         mode="bending" if ms_b <= ms_s else "shear",
                         case=worst_b["case_b"] if ms_b <= ms_s else worst_s["case_s"], **worst_b, **worst_s))
    ok = [r for r in rows if r["strong"] and r["stiff"]]
    sel = min(ok, key=lambda r: r["mass_g"])
    assert (sel["do"], sel["di"]) == (10, 8), "the example installs the 10 mm tube Chapter 7 drew"
    assert not rows[0]["strong"], "the lightest candidate fails in strength"
    for c in cases:            # closure at the tip and the lift of one side
        assert abs(c["L"]["V"][-1]) < 1e-12 and abs(c["L"]["M"][-1]) < 1e-12
        assert abs(c["V0"] - c["Lw"] / 2.0) < 1e-6 * W
    return dict(cases=cases, rows=rows, sel=sel, governing=sel["case"], defl_case=defl_case["name"],
                k=cases[0]["L"]["k"])


# ---------------------------------------------------------------------------------- the tail
def elliptic_root_moment(F_panel, s):
    """Root bending moment of a panel of span s carrying F_panel with an elliptical spanwise load."""
    return 4.0 * F_panel * s / (3.0 * math.pi)


@lru_cache(None)
def tail():
    v = vn()
    x_cg = mass_properties()["Loaded"]["cg"][0]      # the forward loading: the larger download
    mat = MAT[STRUCT["tail_material"]]
    eta, clm = STRUCT["eta_t"], STRUCT["CLmax_t"]
    sym = []
    for name, V in (("V_A", v["VA"]), ("V_C", v["VC"]), ("V_D", v["VD"])):
        q = 0.5 * RHO * V * V
        # full nose-up elevator from level flight (1 g, as 14 CFR 23.423 pairs it) or at n+: the larger download
        bal_1, bal_n = balance_load(1.0, q, x_cg), balance_load(v["npos"], q, x_cg)
        inc = -q * ST * eta * AT * TAU_E * math.radians(DE_UP)
        n_used, bal = (1.0, bal_1) if abs(bal_1 + inc) >= abs(bal_n + inc) else (v["npos"], bal_n)
        lin = bal + inc
        cap = q * ST * eta * clm
        Lh = -min(abs(lin), cap) if lin < 0 else min(lin, cap)
        sym.append(dict(name=name, V=V, q=q, n=n_used, bal=bal, bal_1=bal_1, bal_n=bal_n, inc=inc, lin=lin,
                        lin_1=bal_1 + inc, lin_n=bal_n + inc, cap=cap, Lh=Lh, capped=abs(lin) > cap))
    design = max(sym, key=lambda r: abs(r["Lh"]))
    s_h = BT / 2.0
    M_h = elliptic_root_moment(abs(design["Lh"]) / 2.0, s_h)
    # asymmetric case: full rudder at V_D
    qD = v["qD"]
    Y_lin = qD * SV * eta * AV * TAU_R * math.radians(DR)
    Y_cap = qD * SV * eta * clm
    Yv = min(Y_lin, Y_cap)
    M_v = elliptic_root_moment(Yv, HV)
    z_cp = RF + 4.0 * HV / (3.0 * math.pi)
    T_tc = Yv * z_cp
    l_tc = X_V - STRUCT["tailcone_x"]
    M_l = Yv * l_tc

    def pick(M):
        rows = []
        for do, di in STRUCT["tail_candidates"]:
            sec = tube(do, di)
            sig = VN["FS"] * M / sec["Z"]
            rows.append(dict(do=do, di=di, sec=sec, sig=sig, ms=margin(mat["sig"], sig), mass_g_per_m=1000.0 * mat["rho"] * sec["A"]))
        sel = min((r for r in rows if r["ms"] >= 0.0), key=lambda r: r["mass_g_per_m"])
        return rows, sel

    rows_h, sel_h = pick(M_h)
    rows_v, sel_v = pick(M_v)
    # the tailcone: a closed thin-wall circle (the balsa shell) in torsion and lateral bending
    t = STRUCT["shell_t"]
    Rm = RF - t / 2.0
    Am = math.pi * Rm ** 2
    Zs = math.pi * Rm ** 2 * t
    A_ring = 2.0 * math.pi * Rm * t
    tau_tc = VN["FS"] * T_tc / (2.0 * t * Am)
    tau_v = VN["FS"] * 2.0 * Yv / A_ring               # transverse shear of the side load, top and bottom
    sig_tc = VN["FS"] * M_l / Zs
    sh = MAT[STRUCT["shell_material"]]
    ms_tc_b, ms_tc_s = margin(sh["sig"], sig_tc), margin(sh["tau"], tau_tc + tau_v)
    return dict(sym=sym, design=design, s_h=s_h, M_h=M_h, rows_h=rows_h, sel_h=sel_h,
                Y_lin=Y_lin, Y_cap=Y_cap, Yv=Yv, M_v=M_v, rows_v=rows_v, sel_v=sel_v,
                z_cp=z_cp, T_tc=T_tc, l_tc=l_tc, M_l=M_l, Am=Am, Zs=Zs, A_ring=A_ring, tau_tc=tau_tc,
                tau_v=tau_v, sig_tc=sig_tc, ms_tc_b=ms_tc_b, ms_tc_s=ms_tc_s, ms_tc=min(ms_tc_b, ms_tc_s),
                x_cg=x_cg)


# ---------------------------------------------------------------------------- the landing gear
GEAR = dict(
    x_prop=-0.020,       # m, plane of the propeller disk, ahead of the nose (invented)
    c_prop=0.020,        # m, nose wheel behind the disk plane by at least (invented)
    x_n=0.050,           # m, nose wheel station
    rake=0.020,          # m, the nose axle trails the strut line by (invented)
    x_m=0.400,           # m, main wheel station
    track=0.38,          # m, between the main wheels
    z_root_m=-0.030,     # m, root of a main leg on the side of the fuselage (invented)
    sink=0.6,            # m/s, design sink rate at touchdown (invented)
    legs=2,              # legs that take the touchdown: the two mains
    drag=0.25,           # spin-up drag at the axle, share of the vertical load (invented)
    defl_share=0.25,     # deflection at the limit landing load, at most this share of the leg height (invented)
    wheel_g=18.0,        # g, one wheel with its collar (invented)
    fittings_nose_g=14.0,    # g, steering arm and block
    fittings_main_g=20.0,    # g, two plywood plates (one per leg, at its root on the side of the fuselage) and their bolts
    nose_bend=0.050,     # m, wire of the nose leg beyond its 130 mm: the rake bend and the part in the block
    tipback_min=15.0, td_margin=2.0, overturn_max=63.0, nose_band=(0.08, 0.30),
    prop_clear_min=0.050,    # m, propeller tip above the ground, at least (invented)
    tail_x=LF - RF,      # m, where the rounded aft end of the fuselage starts: its lowest aft point
    wire_candidates=(4, 5, 6),   # mm
)
Z_GROUND = -RF - NOSE_H - WHEEL_D / 2.0          # m, the ground under level wheels
Y_ROOT_M = math.sqrt(RF ** 2 - GEAR["z_root_m"] ** 2)


def main_leg(track=None):
    track = GEAR["track"] if track is None else track
    a_y = track / 2.0 - Y_ROOT_M                  # lateral arm, root to wheel
    h = (Z_GROUND + WHEEL_D / 2.0) - GEAR["z_root_m"]
    h = -h                                        # vertical height root to axle
    return dict(a_y=a_y, h=h, ell=math.hypot(a_y, h))


def strut(d_mm, sink=None, W_N=None, leg=None):
    """A main leg of music wire of diameter d_mm: stiffness, landing load factor, loads and margin."""
    sink = GEAR["sink"] if sink is None else sink
    W_N = mass_properties()["Loaded"]["W"] if W_N is None else W_N
    leg = main_leg() if leg is None else leg
    mat = MAT["music wire"]
    sec = tube(d_mm, 0.0)
    EI = mat["E"] * sec["I"]
    k = 3.0 * EI / (leg["ell"] * leg["a_y"] ** 2)          # vertical stiffness at the wheel of an inclined cantilever
    k_simple = 3.0 * EI / leg["ell"] ** 3                  # the cantilever loaded across its length
    m = W_N / G0
    nL = 1.0 + sink / G0 * math.sqrt(GEAR["legs"] * k / m)
    Fv = nL * W_N / GEAR["legs"]
    Fd = GEAR["drag"] * Fv
    M_vert = Fv * leg["a_y"]
    M = math.sqrt((Fv * leg["a_y"]) ** 2 + (Fd * leg["ell"]) ** 2)
    sig = VN["FS"] * M / sec["Z"]
    delta = Fv / k
    mass_leg = 1000.0 * mat["rho"] * sec["A"] * leg["ell"]
    return dict(d=d_mm, sec=sec, EI=EI, k=k, k_simple=k_simple, nL=nL, Fv=Fv, Fd=Fd, M_vert=M_vert, M=M, sig=sig,
                ms=margin(mat["sig"], sig), delta=delta, defl_share=delta / leg["h"], mass_leg_g=mass_leg,
                ok=margin(mat["sig"], sig) >= 0.0 and delta / leg["h"] <= GEAR["defl_share"])


def ground_frame():
    """Contact points, CG heights above the ground and the angles of the placement criteria."""
    mp = mass_properties()
    out = {}
    for name in ("Loaded", "Without payload"):
        x, y, z = mp[name]["cg"]
        out[name] = dict(x=x, h=z - Z_GROUND)
    return out


def criteria(x_m=None, track=None):
    x_m = GEAR["x_m"] if x_m is None else x_m
    track = GEAR["track"] if track is None else track
    x_n = GEAR["x_n"]
    gf = ground_frame()
    tail_h = -RF - Z_GROUND
    a_td = math.degrees(math.atan(tail_h / (GEAR["tail_x"] - x_m)))
    res = dict(alpha_td=a_td, tail_h=tail_h)
    for name, c in gf.items():
        tb = math.degrees(math.atan((x_m - c["x"]) / c["h"]))
        nose = (x_m - c["x"]) / (x_m - x_n)
        ax, ay = x_m - x_n, track / 2.0
        d = ay * (c["x"] - x_n) / math.hypot(ax, ay)
        phi = math.degrees(math.atan(c["h"] / d))
        res[name] = dict(tipback=tb, nose=nose, d=d, overturn=phi, h=c["h"], x=c["x"])
    return res


def rotation_moment(V, x_m=None, loading="Loaded"):
    """Pitching moment about the main contact at speed V on the ground at full throttle with full
    nose-up elevator, nose-up positive, and its terms. The tail force is the tail lift coefficient
    available for nose-up control (Chapter 5) on the tail area."""
    x_m = GEAR["x_m"] if x_m is None else x_m
    mp = mass_properties()[loading]
    Wt, (x_cg, _, z_cg) = mp["W"], mp["cg"]
    h_cg = z_cg - Z_GROUND
    h_T = 0.0 - Z_GROUND                                   # thrust line on the fuselage axis (Chapter 7)
    q = 0.5 * RHO * V * V
    Lw = q * S * EX["CLG"]
    Mac = q * S * MAC * CM0
    Lt = q * ST * GEO["CLt_up"]                            # negative: a download
    D = q * S * (N5("CD0") + N5("K") * EX["CLG"] ** 2)
    T = E6.operate(V, 1.0, E6.V_NOM)["T"]
    m = Wt / G0
    a = (T - D - EX["mu"] * (Wt - Lw - Lt)) / m
    terms = dict(weight=-Wt * (x_m - x_cg), lift=Lw * (x_m - X_AC), pitching=Mac, tail=-Lt * (X_T - x_m),
                 thrust=-T * h_T, inertia=(D + m * a) * h_cg)
    return sum(terms.values()), dict(terms=terms, q=q, Lw=Lw, Lt=Lt, D=D, T=T, a=a, h_cg=h_cg, h_T=h_T, Mac=Mac)


def rotation_speed(x_m=None, loading="Loaded"):
    lo, hi = 2.0, 30.0
    f = lambda V: rotation_moment(V, x_m, loading)[0]      # noqa: E731
    assert f(lo) < 0.0 < f(hi)
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        lo, hi = (lo, mid) if f(mid) >= 0.0 else (mid, hi)
    return hi


def aft_most_main():
    """Aft-most main wheel station that still rotates at the liftoff speed (loaded, the forward CG)."""
    lo, hi = GEAR["x_m"], 0.60
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if rotation_speed(mid) <= V_TO else (lo, mid)
    return lo


@lru_cache(None)
def gear():
    leg = main_leg()
    rows = [strut(d) for d in GEAR["wire_candidates"]]
    sel = min((r for r in rows if r["ok"]), key=lambda r: r["mass_leg_g"])
    assert sel["d"] * 1e-3 == WIRE_D, "the selected main leg is the 5 mm wire of page 5.2"
    assert not rows[0]["ok"], "the thinner wire fails"
    nL = sel["nL"]
    mp = mass_properties()["Loaded"]
    Wt, x_cg = mp["W"], mp["cg"][0]
    R = nL * Wt
    b = GEAR["x_m"] - GEAR["x_n"]
    F_main = R * (x_cg - GEAR["x_n"]) / b
    F_nose = R * (GEAR["x_m"] - x_cg) / b
    # the nose leg: a vertical wire with a trailing axle; bending from the rake and from the spin-up drag
    # at the axle (both in the plane of symmetry, same sense), and an Euler column
    sec = tube(WIRE_D * 1000.0, 0.0)
    mw = MAT["music wire"]
    Fd_nose = GEAR["drag"] * F_nose
    M_nose = F_nose * GEAR["rake"] + Fd_nose * NOSE_H
    sig_n = VN["FS"] * (M_nose / sec["Z"] + F_nose / sec["A"])
    P_cr = math.pi ** 2 * mw["E"] * sec["I"] / (4.0 * NOSE_H ** 2)       # fixed at the block, free at the axle
    crit = criteria()
    VR = rotation_speed()
    out = dict(leg=leg, rows=rows, sel=sel, nL=nL, R=R, F_main=F_main, F_nose=F_nose, b=b,
               Fd_nose=Fd_nose, M_nose=M_nose, M_nose_rake=F_nose * GEAR["rake"], M_nose_drag=Fd_nose * NOSE_H,
               sig_nose=sig_n, ms_nose=margin(mw["sig"], sig_n), P_cr=P_cr, ms_euler=P_cr / (VN["FS"] * F_nose) - 1.0,
               crit=crit, VR=VR, VR_parts=rotation_moment(VR)[1], x_m_max=aft_most_main(),
               x_n_min=GEAR["x_prop"] + WHEEL_D / 2.0 + GEAR["c_prop"],
               prop_clear=(0.0 - Z_GROUND) - R_PROP)
    c = crit
    for name in ("Loaded", "Without payload"):
        assert c[name]["tipback"] >= GEAR["tipback_min"] and c[name]["tipback"] >= c["alpha_td"] + GEAR["td_margin"]
        assert c[name]["overturn"] <= GEAR["overturn_max"]
        assert GEAR["nose_band"][0] <= c[name]["nose"] <= GEAR["nose_band"][1]
    assert VR <= V_TO and GEAR["x_n"] >= out["x_n_min"] and out["prop_clear"] >= GEAR["prop_clear_min"]
    return out


# ------------------------------------------------------------------------- the mass properties
def _wing_cg():
    f = 0.40                                                     # center of mass at 40 % of the mean chord (invented)
    z = GEO["z_wing"] + N5("y_mac") * math.tan(math.radians(GEO["dihedral_deg"])) + 0.5 * GEO["tc"] * MAC * 0.5
    return (X_LEMAC + f * MAC, 0.0, z)


def _items_structure():
    """The structure, sized in this chapter or invented: (name, group, mass g, position m, size mm, source)."""
    sp = STRUCT
    keel_len = sp["keel_x"][1] - sp["keel_x"][0]
    return [
        ("Wing panels", "structure", 760.0, _wing_cg(), (1000.0 * MAC, 1000.0 * B, 1000.0 * GEO["tc"] * MAC), "invented"),
        ("Wing spar", "structure", None, (X_QC, 0.0, 0.060), (10.0, 1000.0 * B, 10.0), "page 8.2"),
        ("Wing mount", "structure", 25.0, (X_QC, 0.0, 0.036), (70.0, 60.0, 14.0), "invented"),
        ("Horizontal tail", "structure", 50.0, (X_T + 0.15 * CTT, 0.0, 0.0), (1000.0 * CTT, 1000.0 * BT, 8.0), "invented"),
        ("Vertical tail", "structure", 40.0, (X_V + 0.15 * CV, 0.0, RF + HV / 2.0), (1000.0 * CV, 8.0, 1000.0 * HV), "invented"),
        # the shell is heavier ahead of the wing trailing edge: formers, the floor of the bays, the hatch frame
        ("Fuselage, front", "structure", 430.0, (0.25, 0.0, 0.0), (500.0, 1000.0 * DF, 1000.0 * DF), "invented"),
        ("Fuselage, tailcone", "structure", 160.0, (0.775, 0.0, 0.0), (550.0, 1000.0 * DF, 1000.0 * DF), "invented"),
        ("Keel", "structure", None, (0.5 * sum(sp["keel_x"]), 0.0, sp["keel_z"]), (1000.0 * keel_len, None, None), "page 8.4"),
        ("Firewall and motor mount", "structure", 45.0, (0.062, 0.0, 0.0), (6.0, 110.0, 110.0), "invented"),
        ("Battery tray and strap", "structure", 25.0, (0.154, 0.0, -0.005), (150.0, 60.0, 4.0), "invented"),
        ("Hatch", "structure", 40.0, (0.250, 0.0, 0.058), (250.0, 90.0, 4.0), "invented"),
        ("Camera tray", "structure", 25.0, (TRAY["x"], 0.0, TRAY["z"]), TRAY["size"], "invented"),
        ("Hardware and glue", "structure", 100.0, (0.300, 0.0, 0.0), (600.0, 100.0, 100.0), "invented"),
        ("Nose gear", "landing gear", None, (GEAR["x_n"], 0.0, -RF - NOSE_H / 2.0), (40.0, 30.0, 1000.0 * NOSE_H), "page 8.3"),
        ("Main gear", "landing gear", None, (GEAR["x_m"], 0.0, None), (40.0, None, None), "page 8.3"),
    ]


def _items_other():
    pr = E7.PROP
    out = [("Motor", "propulsion", pr["motor_g"], pr["motor"]["pos"], pr["motor"]["size"], "Chapter 6"),
           ("Propeller", "propulsion", 30.0, (GEAR["x_prop"] + 0.010, 0.0, 0.0), (10.0, 1000.0 * 2.0 * R_PROP, 20.0), "invented"),
           ("Battery", "battery", pr["battery_g"], pr["battery"]["pos"], pr["battery"]["size"], "Chapter 6"),
           ("Camera", "payload", E7.CAMERA["mass"], E7.CAMERA["pos"], E7.CAMERA["size"], "page 3.3")]
    for it in E7.ITEMS:
        out.append((it[0], "avionics", float(it[1]), tuple(it[3]), tuple(it[2]), "Chapter 7"))
    out.append(("Wiring", "avionics", num(_C7["m-wire"]), (num(_C7["x-wire"]), 0.0, 0.0), (0.0, 0.0, 0.0), "Chapter 7"))
    return out


def _gear_masses():
    """Masses and positions of the two gear items, from the selected wires (no recursion into the loads)."""
    leg = main_leg()
    sec = tube(WIRE_D * 1000.0, 0.0)
    rho = MAT["music wire"]["rho"]
    leg_g = 1000.0 * rho * sec["A"] * leg["ell"]
    nose_g = 1000.0 * rho * sec["A"] * (NOSE_H + GEAR["nose_bend"]) + GEAR["wheel_g"] + GEAR["fittings_nose_g"]
    main_g = 2.0 * leg_g + 2.0 * GEAR["wheel_g"] + GEAR["fittings_main_g"]
    z_main = (GEAR["z_root_m"] + (Z_GROUND + WHEEL_D / 2.0)) / 2.0
    return nose_g, main_g, z_main, leg_g


def spar_mass():
    s = tube(10, 8)
    return 1000.0 * MAT[STRUCT["spar_material"]]["rho"] * s["A"] * B


KEEL = (30, 12)         # mm, the installed keel (checked against its candidates on page 8.4)
STRUCT["keel_z"] = -keel_edge(KEEL[0]) + KEEL[1] / 2000.0     # m, center of the installed keel


def keel_mass():
    r = rect(*KEEL)
    return 1000.0 * MAT[STRUCT["keel_material"]]["rho"] * r["A"] * (STRUCT["keel_x"][1] - STRUCT["keel_x"][0])


@lru_cache(None)
def mass_table():
    """Every item: name, group, mass g, position (x, y, z) m, size (L, W, H) mm, source."""
    nose_g, main_g, z_main, _ = _gear_masses()
    rows = []
    for name, grp, m, pos, size, src in _items_structure():
        if name == "Wing spar":
            m = spar_mass()
        elif name == "Keel":
            m = keel_mass()
            size = (size[0], float(KEEL[0]), float(KEEL[1]))
        elif name == "Nose gear":
            m = nose_g
        elif name == "Main gear":
            m = main_g
            pos = (pos[0], 0.0, z_main)
            size = (40.0, 1000.0 * GEAR["track"], 1000.0 * main_leg()["h"])
        rows.append(dict(name=name, group=grp, m=m, pos=tuple(float(p) for p in pos), size=tuple(float(s) for s in size), source=src))
    for name, grp, m, pos, size, src in _items_other():
        rows.append(dict(name=name, group=grp, m=float(m), pos=tuple(float(p) for p in pos), size=tuple(float(s) for s in size), source=src))
    return rows


def _properties(rows):
    m = np.array([r["m"] for r in rows]) / 1000.0
    r = np.array([r["pos"] for r in rows])
    sz = np.array([r["size"] for r in rows]) / 1000.0
    M = float(m.sum())
    cg = (m[:, None] * r).sum(axis=0) / M
    d = (r - cg) * np.array([-1.0, 1.0, -1.0])           # offsets from the CG in body axes: x forward, y right, z down
    point = np.sum(m * np.sum(d * d, axis=1)) * np.eye(3) - (d.T * m) @ d
    own_d = m[:, None] / 12 * np.column_stack([sz[:, 1] ** 2 + sz[:, 2] ** 2, sz[:, 0] ** 2 + sz[:, 2] ** 2,
                                                 sz[:, 0] ** 2 + sz[:, 1] ** 2])
    own = np.diag(own_d.sum(axis=0))
    I = point + own
    eig = np.sort(np.linalg.eigvalsh(I))
    return dict(M=M, W=M * G0, cg=tuple(float(c) for c in cg), cg_mac=(cg[0] - X_LEMAC) / MAC, I=I, I_point=point,
                I_own=own, own_items=own_d, Ixx=I[0, 0], Iyy=I[1, 1], Izz=I[2, 2], Ixy=-I[0, 1], Ixz=-I[0, 2],
                Iyz=-I[1, 2], k=np.sqrt(np.diag(I) / M), eig=eig, own_share_xx=own[0, 0] / I[0, 0])


@lru_cache(None)
def mass_properties():
    rows = mass_table()
    out = {"Loaded": _properties(rows),
           "Without payload": _properties([r for r in rows if r["group"] != "payload"])}
    out["rows"] = rows
    np_mac = N5("x_np")
    for name in ("Loaded", "Without payload"):
        p = out[name]
        p["SM"] = np_mac - p["cg_mac"]
        assert p["eig"][0] > 0.0 and p["eig"][0] + p["eig"][1] >= p["eig"][2], "a physically possible tensor"
    fwd, aft = out["Loaded"]["cg_mac"], out["Without payload"]["cg_mac"]
    band = GEO["SM_band"]
    for p in (out["Loaded"], out["Without payload"]):
        assert band[0] <= p["SM"] <= band[1], "both loadings inside the static margin band of Chapter 5"
    assert fwd < aft, "removing the camera moves the CG aft"
    out["W_ch3"] = W
    out["groups"] = {}
    for r in rows:
        out["groups"][r["group"]] = out["groups"].get(r["group"], 0.0) + r["m"]
    return out


# ------------------------------------------------------------------------------- the fuselage
N_SPLIT = 41


def _point_loads(n):
    """Inertia loads -n m g of every item; an item longer than 0.3 m is spread along its length."""
    pts = []
    for r in mass_table():
        x = r["pos"][0]
        L = r["size"][0] / 1000.0
        F = -n * r["m"] / 1000.0 * G0
        if L > 0.3:
            xs = np.linspace(x - L / 2.0, x + L / 2.0, N_SPLIT)
            pts += [(float(xi), F / N_SPLIT, r["name"]) for xi in xs]
        else:
            pts.append((x, F, r["name"]))
    return pts


def beam(forces, couples, x):
    """Shear and bending moment of the free-free beam at stations x, summed from the nose:
    V(x) = sum of the forces ahead of x (up positive); M(x) = sum F (x - x_i) + sum of the couples
    ahead of x (nose-up positive)."""
    x = np.asarray(x, float)
    V = np.zeros_like(x)
    M = np.zeros_like(x)
    for xi, F in forces:
        on = x >= xi
        V += np.where(on, F, 0.0)
        M += np.where(on, F * (x - xi), 0.0)
    for xj, C in couples:
        M += np.where(x >= xj, C, 0.0)
    return V, M


@lru_cache(None)
def fuselage():
    v = vn()
    mp = mass_properties()["Loaded"]
    Wt, x_cg = mp["W"], mp["cg"][0]
    n = v["npos"]
    inertia = _point_loads(n)
    unit = _point_loads(1.0)                                   # -m g of every point
    m_pts = np.array([-p[1] / G0 for p in unit])
    x_pts = np.array([p[0] for p in unit])
    Iyy_pts = float(np.sum(m_pts * (x_pts - x_cg) ** 2))       # pitch inertia of the same points
    stations = sorted(set(x_pts) | {X_AC, X_T, GEAR["x_n"], GEAR["x_m"]})
    x = np.union1d(np.linspace(-0.03, LF + 0.01, 4001), [s + d for s in stations for d in (-1e-9, 1e-9)])
    flight = []
    for name, q in (("V_A", v["qA"]), ("V_D", v["qD"])):
        Mac = q * S * MAC * CM0
        Lt = balance_load(n, q, x_cg, Wt)
        Lw = n * Wt - Lt
        man_f = [(p[0], p[1]) for p in inertia] + [(X_AC, Lw), (X_T, Lt)]
        Vf, Mf = beam(man_f, [(X_AC, Mac)], x)
        assert abs(Vf[-1]) < 1e-9 * Wt and abs(Mf[-1]) < 1e-9 * Wt, "a free-free beam closes at the tail"
        flight.append(dict(name=name, kind="pull-up", n=n, q=q, Mac=Mac, Lt=Lt, Lw=Lw, alpha=0.0, V=Vf, M=Mf,
                           Mmax=float(np.max(np.abs(Mf)))))
    # the checked pitch maneuver: level flight at V_D, full nose-up elevator
    q = v["qD"]
    Mac = q * S * MAC * CM0
    bal1 = balance_load(1.0, q, x_cg, Wt)
    inc = -q * ST * STRUCT["eta_t"] * AT * TAU_E * math.radians(DE_UP)
    cap = q * ST * STRUCT["eta_t"] * STRUCT["CLmax_t"]
    Lt = max(bal1 + inc, -cap)                                 # a download, capped by the stall of the tail
    Lw = Wt - Lt
    M_cg = Lw * (x_cg - X_AC) + Mac + Lt * (x_cg - X_T)        # unbalanced pitching moment, nose-up positive
    alpha = M_cg / Iyy_pts                                     # rad/s^2, nose-up
    chk_f = [(xi, -mi * G0 + mi * alpha * (xi - x_cg)) for xi, mi in zip(x_pts, m_pts)] + [(X_AC, Lw), (X_T, Lt)]
    Vf, Mf = beam(chk_f, [(X_AC, Mac)], x)
    assert abs(Vf[-1]) < 1e-9 * Wt and abs(Mf[-1]) < 1e-9 * Wt, "the checked maneuver closes at the tail"
    assert alpha > 0.0 and Lt == -cap, "full nose-up elevator at V_D: the tail stalls and the nose pitches up"
    flight.append(dict(name="V_D, full elevator", kind="checked", n=1.0, q=q, Mac=Mac, Lt=Lt, Lw=Lw, alpha=alpha,
                       bal=bal1, inc=inc, cap=cap, M_cg=M_cg, Iyy=Iyy_pts, V=Vf, M=Mf, Mmax=float(np.max(np.abs(Mf)))))
    worst = max(flight, key=lambda f: f["Mmax"])
    q, Mac, Lt, Lw, Vm, Mm = worst["q"], worst["Mac"], worst["Lt"], worst["Lw"], worst["V"], worst["M"]
    g = gear()
    nL = g["nL"]
    # the hard landing on three wheels: the two reactions of page 8.3
    land_f = [(p[0], p[1] * nL / n) for p in inertia] + [(GEAR["x_n"], g["F_nose"]), (GEAR["x_m"], g["F_main"])]
    Vl, Ml = beam(land_f, [], x)
    # the hard landing with the nose wheel clear: the whole reaction n_L W at the mains; its moment about
    # the CG is taken by a nose-down pitch acceleration of the same points
    z_cg = mp["cg"][2]
    R = nL * Wt
    M_cg_c = R * (x_cg - GEAR["x_m"])
    alpha_c = M_cg_c / Iyy_pts
    nc_f = [(xi, -nL * mi * G0 + mi * alpha_c * (xi - x_cg)) for xi, mi in zip(x_pts, m_pts)] + [(GEAR["x_m"], R)]
    Vc, Mc = beam(nc_f, [], x)
    # the same with the spin-up drag at the main wheels (a side check: the beam carries vertical loads). The
    # drag acts at the ground; moved to the fuselage axis it is an aft force (the keel's tension, neglected)
    # and a nose-down couple; the deceleration of each item, at its own height, gives a couple too.
    Fd = GEAR["drag"] * R
    M_cg_d = M_cg_c - Fd * (z_cg - Z_GROUND)
    alpha_d = M_cg_d / Iyy_pts
    z_of = {r["name"]: r["pos"][2] for r in mass_table()}
    z_pts = np.array([z_of[p[2]] for p in unit])
    a_x = Fd / (Wt / G0)
    nd_f = [(xi, -nL * mi * G0 + mi * alpha_d * (xi - x_cg)) for xi, mi in zip(x_pts, m_pts)] + [(GEAR["x_m"], R)]
    nd_c = [(GEAR["x_m"], Fd * Z_GROUND)] + [(xi, -mi * a_x * zi) for xi, mi, zi in zip(x_pts, m_pts, z_pts)]
    Vd, Md = beam(nd_f, nd_c, x)
    for Vv, Mv in ((Vm, Mm), (Vl, Ml), (Vc, Mc), (Vd, Md)):
        assert abs(Vv[-1]) < 1e-9 * Wt and abs(Mv[-1]) < 1e-9 * Wt, "a free-free beam closes at the tail"
    assert alpha_c < 0.0 and alpha_d < alpha_c, "the mains are aft of the CG: the nose pitches down, more with drag"
    landing = [dict(name="hard landing, three wheels", V=Vl, M=Ml, Mmax=float(np.max(np.abs(Ml))),
                    Vmax=float(np.max(np.abs(Vl)))),
               dict(name="hard landing, nose wheel clear", V=Vc, M=Mc, R=R, M_cg=M_cg_c, alpha=alpha_c,
                    Mmax=float(np.max(np.abs(Mc))), Vmax=float(np.max(np.abs(Vc))),
                    Fd=Fd, M_cg_drag=M_cg_d, alpha_drag=alpha_d, V_drag=Vd, M_drag=Md,
                    Mmax_drag=float(np.max(np.abs(Md))), Vmax_drag=float(np.max(np.abs(Vd))))]
    rows = []
    mat = MAT[STRUCT["keel_material"]]
    fname = {"pull-up": f"pull-up at {worst['name']}", "checked": "full elevator at V_D"}[worst["kind"]]
    env = [(fname, Mm, Vm)] + [(c["name"], c["M"], c["V"]) for c in landing] + \
          [("hard landing, nose wheel clear, with drag", Md, Vd)]
    Mmax = max(float(np.max(np.abs(M_))) for _, M_, _ in env)
    Vmax = max(float(np.max(np.abs(V_))) for _, _, V_ in env)
    case_M = max(env, key=lambda e: np.max(np.abs(e[1])))[0]
    case_V = max(env, key=lambda e: np.max(np.abs(e[2])))[0]
    assert case_M == fname and case_V == "hard landing, nose wheel clear", \
        "the full-elevator case sizes the keel in bending, the nose-clear landing in shear"
    # the camera tray fits inside the shell, carries the camera, and is as wide as it
    Ri = RF - STRUCT["shell_t"]
    z_bot = TRAY["z"] - TRAY["size"][2] / 2000.0
    assert TRAY["size"][1] / 2000.0 <= math.sqrt(Ri ** 2 - z_bot ** 2), "the camera tray fits inside the shell"
    assert abs(TRAY["z"] + TRAY["size"][2] / 2000.0 - (E7.CAMERA["pos"][2] - E7.CAMERA["size"][2] / 2000.0)) < 1e-12, \
        "the camera sits on the tray"
    assert E7.CAMERA["size"][1] <= TRAY["size"][1], "the tray is as wide as the camera"
    for b_, h_ in STRUCT["keel_candidates"]:
        sec = rect(b_, h_)
        sig = VN["FS"] * Mmax / sec["Z"]
        tau_ = VN["FS"] * 1.5 * Vmax / sec["A"]
        rows.append(dict(b=b_, h=h_, sec=sec, sig=sig, tau=tau_, ms_b=margin(mat["sig"], sig), ms_s=margin(mat["tau"], tau_),
                         room=keel_room(b_), fits=h_ <= keel_room(b_),
                         mass_g=1000.0 * mat["rho"] * sec["A"] * (STRUCT["keel_x"][1] - STRUCT["keel_x"][0])))
    ok = [r for r in rows if r["ms_b"] >= 0.0 and r["ms_s"] >= 0.0 and r["fits"]]
    sel = min(ok, key=lambda r: r["mass_g"])
    assert (sel["b"], sel["h"]) == KEEL, "the installed keel is the lightest that passes and fits"
    deep = [r for r in rows if not r["fits"]]
    assert deep and deep[0]["ms_b"] >= 0.0 and deep[0]["mass_g"] < sel["mass_g"], \
        "a deeper strip would be lighter, but it does not fit under the camera"
    return dict(n=n, q=q, Mac=Mac, Lt=Lt, Lw=Lw, x=x, Vm=Vm, Mm=Mm, Vl=Vl, Ml=Ml, Vc=Vc, Mc=Mc, landing=landing,
                nL=nL, Mmax=Mmax, Vmax=Vmax, Iyy_pts=Iyy_pts,
                case_M=case_M, case_V=case_V, rows=rows, sel=sel, W=Wt, x_cg=x_cg, inertia=inertia,
                flight=flight, flight_case=worst["name"])


# ---------------------------------------------------------------------------- the attachments
ATTACH = dict(
    wing_bolts=2, wing_bolt_pull=900.0,      # N, tensile load one nylon M6 bolt carries (invented, from a pull test)
    wing_bolt_spacing=0.100,                  # m, front bolt to rear bolt, centered on the quarter chord (invented)
    tail_bond_area=0.131 * 0.020 * 2.0,       # m^2, the two glue lines where the horizontal tail passes through the tailcone (invented)
    tail_bond_tau=1.0e6,                      # Pa, the bond fails in the balsa: its shear allowable
    gear_bolts=2, gear_bolt_spacing=0.040,    # each main leg's plate, at its root: two M3 bolts across the leg (invented)
    gear_bolt_pull=1500.0,                    # N, pull-out of one M3 bolt with a blind nut in 3 mm plywood (invented)
)


@lru_cache(None)
def attachments():
    v, f, t, g = vn(), fuselage(), tail(), gear()
    mp = mass_properties()["Loaded"]
    wing_g = sum(r["m"] for r in mass_table() if r["name"] in ("Wing panels", "Wing spar")) / 1000.0
    bolts = []
    for fc in f["flight"]:            # the fuselage hangs from the wing: the wing lift less the wing's own weight
        hang = fc["Lw"] - fc["n"] * wing_g * G0
        P = VN["FS"] * (hang / ATTACH["wing_bolts"] + abs(fc["Mac"]) / ATTACH["wing_bolt_spacing"])
        name = f"pull-up at {fc['name']}" if fc["kind"] == "pull-up" else "full elevator at V_D"
        bolts.append(dict(case=name, hang=hang, Mac=fc["Mac"], P=P))
    wb = max(bolts, key=lambda b: b["P"])
    rows = [dict(name="Wing to fuselage, nylon bolts in tension", case=wb["case"], load=wb["P"],
                 allow=ATTACH["wing_bolt_pull"], ms=ATTACH["wing_bolt_pull"] / wb["P"] - 1.0, cases=bolts)]
    tau_b = VN["FS"] * abs(t["design"]["Lh"]) / ATTACH["tail_bond_area"]
    rows.append(dict(name="Horizontal tail to fuselage, glue lines in shear", case="full elevator at V_D", load=tau_b,
                     allow=ATTACH["tail_bond_tau"], ms=ATTACH["tail_bond_tau"] / tau_b - 1.0))
    sel = g["sel"]
    M_root = math.sqrt(sel["M_vert"] ** 2 + (sel["Fd"] * g["leg"]["ell"]) ** 2)
    P_gear = VN["FS"] * M_root / ATTACH["gear_bolt_spacing"]
    rows.append(dict(name="Main leg to fuselage, plate bolts in tension", case="hard landing with spin-up drag", load=P_gear,
                     allow=ATTACH["gear_bolt_pull"], ms=ATTACH["gear_bolt_pull"] / P_gear - 1.0))
    return rows


# -------------------------------------------------------------------------------- the margins
@lru_cache(None)
def margins():
    w, t, g, f = wing(), tail(), gear(), fuselage()
    rows = [
        ("Wing spar", "carbon tube 10 x 8 mm", w["sel"]["case_b"], "bending", w["sel"]["ms_b"]),
        ("Wing spar", "carbon tube 10 x 8 mm", w["sel"]["case_s"], "torsion with transverse shear", w["sel"]["ms_s"]),
        ("Horizontal tail spar", f"carbon {_sec_name(t['sel_h'])}", "full elevator at V_D", "bending", t["sel_h"]["ms"]),
        ("Fin spar", f"carbon {_sec_name(t['sel_v'])}", "full rudder at V_D", "bending", t["sel_v"]["ms"]),
        ("Tailcone shell", "balsa, 2 mm", "full rudder at V_D", "torsion with transverse shear", t["ms_tc_s"]),
        ("Tailcone shell", "balsa, 2 mm", "full rudder at V_D", "lateral bending", t["ms_tc_b"]),
        ("Keel", f"spruce {KEEL[0]} x {KEEL[1]} mm", f["case_M"], "bending", f["sel"]["ms_b"]),
        ("Keel", f"spruce {KEEL[0]} x {KEEL[1]} mm", f["case_V"], "transverse shear", f["sel"]["ms_s"]),
        ("Main leg", "music wire 5 mm", "hard landing with spin-up drag", "bending, yield", g["sel"]["ms"]),
        ("Nose leg", "music wire 5 mm", "hard landing with spin-up drag", "bending, yield", g["ms_nose"]),
        ("Nose leg", "music wire 5 mm", "hard landing", "column buckling", g["ms_euler"]),
    ]
    for a in attachments():
        rows.append((a["name"].split(",")[0], a["name"].split(", ")[1], a["case"], "joint", a["ms"]))
    rows.sort(key=lambda r: r[4])
    assert rows[0][4] >= 0.0, "every margin clears zero"
    return rows


def _sec_name(r):
    return f"rod {r['do']} mm" if r["di"] == 0 else f"tube {r['do']} x {r['di']} mm"


def summary():
    """Print the numbers of the example (for the author; the pages print through their modules)."""
    v = vn()
    print("V-n:", {k: round(val, 4) if isinstance(val, float) else val for k, val in v.items()})
    w = wing()
    for c in w["cases"]:
        print(f"  wing {c['name']:24s} n {c['n']:+.2f} V {c['V']:.2f} q {c['q']:.1f} V0 {c['V0']:.2f} M0 {c['M0']:.3f} T0 {c['T0']:.3f}")
    for r in w["rows"]:
        print(f"  spar {r['do']}x{r['di']}: mass {r['mass_g']:.1f} g sb {r['sb']/1e6:.1f} ts {r['ts']/1e6:.2f} (tt {r['tt']/1e6:.2f} tv {r['tv']/1e6:.2f}) MPa ms_b {r['ms_b']:+.3f} ms_s {r['ms_s']:+.3f} ({r['mode']}, {r['case']}) tip {1000*r['tip']:.1f} mm {100*r['tip_share']:.2f}%")
    print("  governing", w["governing"], "k", round(w["k"], 2))
    mp = mass_properties()
    for name in ("Loaded", "Without payload"):
        p = mp[name]
        print(f"mass {name}: {p['M']:.4f} kg cg {tuple(round(c, 4) for c in p['cg'])} {100*p['cg_mac']:.2f}% MAC SM {p['SM']:.3f}")
        print(f"   Ixx {p['Ixx']:.4f} Iyy {p['Iyy']:.4f} Izz {p['Izz']:.4f} Ixz {p['Ixz']:.5f} Ixy {p['Ixy']:.5f} Iyz {p['Iyz']:.5f} own share {p['own_share_xx']:.3f} k {p['k']}")
    print("groups", {k: round(val, 1) for k, val in mp["groups"].items()}, "W ch3", W, "W table", mp["Loaded"]["W"])
    t = tail()
    for r in t["sym"]:
        print(f"  tail {r['name']}: bal {r['bal']:.2f} inc {r['inc']:.2f} lin {r['lin']:.2f} cap {r['cap']:.2f} Lh {r['Lh']:.2f}")
    print(f"  M_h {t['M_h']:.3f} sel {_sec_name(t['sel_h'])} ms {t['sel_h']['ms']:.3f}; Yv {t['Yv']:.2f} (lin {t['Y_lin']:.2f} cap {t['Y_cap']:.2f}) M_v {t['M_v']:.3f} sel {_sec_name(t['sel_v'])} ms {t['sel_v']['ms']:.3f}")
    print(f"  tailcone T {t['T_tc']:.3f} M_l {t['M_l']:.3f} tau {t['tau_tc']/1e6:.3f} + {t['tau_v']/1e6:.3f} sig {t['sig_tc']/1e6:.3f} ms_b {t['ms_tc_b']:.2f} ms_s {t['ms_tc_s']:.2f}")
    for r in t["rows_h"]:
        print(f"    h {_sec_name(r)} ms {r['ms']:+.3f} g/m {r['mass_g_per_m']:.1f}")
    g = gear()
    print("gear leg", {k: round(val, 4) for k, val in g["leg"].items()})
    for r in g["rows"]:
        print(f"  wire {r['d']} mm: k {r['k']:.0f} (simple {r['k_simple']:.0f}) nL {r['nL']:.2f} Fv {r['Fv']:.1f} sig {r['sig']/1e6:.0f} ms {r['ms']:+.3f} delta {1000*r['delta']:.1f} mm ({100*r['defl_share']:.1f}%) leg {r['mass_leg_g']:.1f} g")
    print(f"  R {g['R']:.1f} F_main {g['F_main']:.1f} F_nose {g['F_nose']:.1f} nose ms {g['ms_nose']:.2f} euler {g['ms_euler']:.1f}")
    print("  crit", {k: (round(val, 2) if isinstance(val, float) else {kk: round(vv, 3) for kk, vv in val.items()}) for k, val in g["crit"].items()})
    print(f"  VR {g['VR']:.2f} (V_TO {V_TO:.2f}) x_m max {g['x_m_max']:.3f} x_n min {g['x_n_min']:.3f} prop clear {g['prop_clear']:.4f}")
    print("  rotation terms", {k: round(val, 3) for k, val in g["VR_parts"]["terms"].items()})
    f = fuselage()
    for fc in f["flight"]:
        print(f"fuselage {fc['name']}: n {fc['n']:.2f} Lt {fc['Lt']:.2f} Lw {fc['Lw']:.2f} Mac {fc['Mac']:.3f} alpha {fc['alpha']:.1f} max|M| {fc['Mmax']:.3f} at {f['x'][np.argmax(np.abs(fc['M']))]:.3f}")
    print(f"fuselage Mmax {f['Mmax']:.3f} ({f['case_M']}) Vmax {f['Vmax']:.2f} ({f['case_V']})")
    for c in f["landing"]:
        print(f"  {c['name']}: max|M| {c['Mmax']:.3f} max|V| {c['Vmax']:.2f}" +
              (f" alpha {c['alpha']:.1f}; with drag alpha {c['alpha_drag']:.1f} max|M| {c['Mmax_drag']:.3f} max|V| {c['Vmax_drag']:.2f}"
               if "alpha" in c else ""))
    print("  keel room:", {f"{r['b']}x{r['h']}": round(r["room"], 3) for r in f["rows"]})
    print(f"  man |M| {np.max(np.abs(f['Mm'])):.3f} at {f['x'][np.argmax(np.abs(f['Mm']))]:.3f}; land |M| {np.max(np.abs(f['Ml'])):.3f} at {f['x'][np.argmax(np.abs(f['Ml']))]:.3f}")
    for r in f["rows"]:
        print(f"  keel {r['b']}x{r['h']}: ms_b {r['ms_b']:+.3f} ms_s {r['ms_s']:+.3f} mass {r['mass_g']:.1f}")
    for a in attachments():
        print("  attach", a["name"], round(a["load"], 2), round(a["ms"], 2))
    for r in margins():
        print("  M.S.", r)


if __name__ == "__main__":
    summary()

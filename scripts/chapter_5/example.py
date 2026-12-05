"""The example of Chapter 5 and the equations of the wing, the drag build-up, the tail, the
trim and the control surfaces.

The example is the survey aircraft of Chapters 1 to 3, an invented aircraft for an invented
customer. Its speeds, its aspect ratio and its maximum lift coefficient come from
chapter_2/example.py, its takeoff weight and wing loading from Chapter 3. Everything in GEO
is invented for these notes. None of it is a given of the course RFP and none is a value of
an aircraft designed for it.

AIRFOILS is the one set of published data in the chapter: section coefficients predicted by
XFOIL at a Reynolds number of 200,000 (Ncrit = 9), from the polars of Airfoil Tools
(airfoiltools.com), as tabulated in the brief of Assignment A5.

Notation: a superscript W, T or V marks a coefficient of the wing, the horizontal tail or
the vertical tail, on its own area; no marker is the whole aircraft; lowercase is a section.
Positions along the mean aerodynamic chord are fractions of it, from its leading edge.
Angles are in radians inside the functions unless the name ends in _deg.
"""
import math

import numpy as np

from figkit import fmt, fmt_dec
from chapter_2.example import EX

# ------------------------------------------------------------------ published section data
# name: (Cl0, Cm0, Cl_alpha per rad, Cl_max, stall angle deg, (L/D)max, Cd_min, thickness ratio)
AIRFOILS = {
    "Selig S1223": (1.19, -0.271, 7.31, 2.29, 13.0, 73.6, 0.0176),
    "Eppler E423": (1.11, -0.241, 5.85, 2.00, 12.5, 73.7, 0.0192),
    "Selig S1210": (1.05, -0.245, 6.50, 1.96, 14.5, 86.3, 0.0123),
    "Eppler 205":  (0.36, -0.066, 6.08, 1.20, 13.5, 75.6, 0.0094),
    "NACA 2412":   (0.29, -0.061, 6.54, 1.33, 14.2, 66.6, 0.0098),
    "SD7062":      (0.43, -0.080, 6.29, 1.59, 15.8, 70.0, 0.0113),
    "Clark Y":     (0.44, -0.095, 6.10, 1.40, 12.5, 73.2, 0.0101),
    "MH 32":       (0.33, -0.073, 6.13, 1.16, 10.5, 72.3, 0.0090),
}
AIRFOIL_COLS = ("Cl0", "Cm0", "Cla", "Clmax", "stall", "LDmax", "Cdmin")
AIRFOIL_RE = 200000

GEO = dict(
    # carried from Chapters 2 and 3, as page 3.3 prints them
    W0=35.26,            # N, takeoff weight
    WS=112.3,            # N/m^2, wing loading
    nu=1.46e-5,          # m^2/s, kinematic viscosity of air at sea level, standard atmosphere
    # wing (invented)
    airfoil="SD7062",
    tc=0.14,             # thickness ratio of that airfoil
    taper=0.6,           # tip chord over root chord
    dihedral_deg=2.0,
    iw_deg=0.0,          # wing incidence, chord line to the fuselage reference line
    z_wing=0.055,        # m, wing root above the fuselage centerline (a high wing)
    x_qc=0.30,           # m, station of the wing quarter-chord line, from the nose
    # fuselage (invented): a cylinder with rounded ends
    l_f=1.05,            # m
    d_f=0.12,            # m
    # drag build-up (factors of the method)
    xc_m=0.30,           # chordwise position of the maximum thickness
    Q_wing=1.0, Q_tail=1.05, Q_fuse=1.0,
    misc=0.05,           # leakage and protuberance drag, share of the component sum
    # landing gear in the airflow (invented): (name, number, D/q per frontal area, height m, width m).
    # The struts are 5 mm round wire. At 24 m/s their Reynolds number is about 8,000, below the
    # critical value of a cylinder, so they take the drag coefficient of a cylinder at that
    # Reynolds number (about 1.1), and not the 0.30 of the full-size table.
    gear=[("Wheels", 3, 0.25, 0.070, 0.024),
          ("Main struts", 2, 1.10, 0.160, 0.005),
          ("Nose strut", 1, 1.10, 0.130, 0.005)],
    cd_wire=1.10,        # round wire below the critical Reynolds number
    # horizontal tail (invented)
    St_S=0.22,           # tail area over wing area
    AR_t=4.0,
    l_t=0.55,            # m, wing quarter chord to tail quarter chord
    tc_t=0.09,
    cla_t=2.0 * math.pi, # section lift-curve slope of the symmetric tail airfoil
    it_deg=0.0,          # tail incidence
    e_t=0.75,            # Oswald efficiency of the tail
    kappa=2.0,           # downwash factor
    # centers of gravity (invented): with the camera and without it
    x_ac=0.25,
    x_cg=(0.27, 0.30),   # forward (camera on board) and aft (camera removed)
    SM_band=(0.10, 0.20),
    # scissor plot (values in the ranges the method gives)
    CLt_up=-0.65,        # tail lift coefficient available for nose-up control
    CM_rot=0.10,         # pitching moment coefficient needed to rotate
    # elevator (invented)
    E=0.30,              # elevator chord over tail chord
    de_lim=(-25.0, 15.0),
    tau_visc=0.85,
    # vertical tail and rudder (invented)
    V_V=0.07,
    V_V_first=0.05,      # the first choice, which page 5.5 shows to be too small
    AR_v=1.5,
    l_v=0.55,
    tc_v=0.09,
    cla_v=2.0 * math.pi,
    sweep_qc_deg=0.0,    # sweep of the wing quarter-chord line
    cr_cv=0.35,          # rudder chord over fin chord
    dr_lim=25.0,
    crosswind=0.3,       # crosswind speed over the speed along the runway
    # ailerons (invented)
    ca_c=0.25,
    y_a=(0.55, 0.95),    # inboard and outboard end, fractions of the half span
    da=20.0,             # deg, each side
    p_req=120.0,         # deg/s at the approach speed
    k_app=1.3,           # approach speed over stall speed
)
SEC = dict(zip(AIRFOIL_COLS, AIRFOILS[GEO["airfoil"]]))




def num(t):
    """A printed number back as a float: num("368,000") -> 368000.0"""
    return float(str(t).replace(",", "").replace("−", "-"))


# ================================================================ equations of the chapter
def slope_lifting_line(cla, AR, e):
    """Lift-curve slope of a wing of high aspect ratio, per rad."""
    return cla / (1.0 + cla / (math.pi * e * AR))


def slope_helmbold(cla, AR):
    """Lift-curve slope of a wing of any aspect ratio, per rad."""
    return math.pi * AR / (1.0 + math.sqrt(1.0 + (math.pi * AR / cla) ** 2))


def cf_turbulent(Re):
    return 0.455 / math.log10(Re) ** 2.58


def cf_laminar(Re):
    return 1.328 / math.sqrt(Re)


def ff_surface(tc, xc_m):
    return 1.0 + 0.6 / xc_m * tc + 100.0 * tc ** 4


def fuselage_wetted(l, d):
    f = l / d
    return math.pi * d * l * (1.0 - 2.0 / f) ** (2.0 / 3.0) * (1.0 + 1.0 / f ** 2)


def ff_fuselage(l, d):
    f = l / d
    return 1.0 + 60.0 / f ** 3 + f / 400.0


def sidewash_factor(Sv_S, g=None, x=None):
    """eta_v (1 + d sigma / d beta) of the vertical tail: the relation Nelson (1998) gives from
    the USAF DATCOM. z_w is the height of the wing root BELOW the fuselage centerline, so a high
    wing lowers the factor."""
    g = GEO if g is None else g
    x = EX if x is None else x
    return (0.724 + 3.06 * Sv_S / (1.0 + math.cos(math.radians(g["sweep_qc_deg"])))
            + 0.4 * (-g["z_wing"]) / g["d_f"] + 0.009 * x["AR"])


def tau(cf, visc=None):
    """Control effectiveness of a surface of chord fraction cf, with the viscous factor."""
    visc = GEO["tau_visc"] if visc is None else visc
    th = math.acos(2.0 * cf - 1.0)
    return visc * (1.0 - (th - math.sin(th)) / math.pi)


# ==================================================== the numbers the four pages share, as printed
def base(g=GEO, x=EX):
    """The values of the example that more than one page prints, as strings, each computed
    from the printed digits before it: the planform, the tails, the drag build-up, the clean
    polar, the lift-curve slopes, the tail volume and the neutral point. A page module adds
    the values only it prints. B = base() is computed once below; N("key") gives the number.
    """
    v = {}
    # ---- planform (page 5.1); S and b are the ones page 3.3 prints
    v["W0"] = fmt(g["W0"], 4); v["WS"] = fmt(g["WS"], 4)
    v["S"] = fmt_dec(g["W0"] / g["WS"], 3)
    v["AR"] = fmt_dec(x["AR"], 1)
    v["b"] = fmt_dec(math.sqrt(x["AR"] * num(v["S"])), 2)
    v["taper"] = fmt_dec(g["taper"], 2)
    S, b, lam = num(v["S"]), num(v["b"]), g["taper"]
    v["cr"] = fmt_dec(2.0 * S / (b * (1.0 + lam)), 3)
    cr = num(v["cr"])
    v["ct"] = fmt_dec(lam * cr, 3)
    v["mac"] = fmt_dec(2.0 / 3.0 * cr * (1.0 + lam + lam ** 2) / (1.0 + lam), 3)
    v["y_mac"] = fmt_dec(b / 6.0 * (1.0 + 2.0 * lam) / (1.0 + lam), 3)
    mac = num(v["mac"])
    # ---- tails (sized on pages 5.3 and 5.4, used by the build-up of page 5.2)
    v["St_S"] = fmt_dec(g["St_S"], 2); v["AR_t"] = fmt_dec(g["AR_t"], 0); v["l_t"] = fmt_dec(g["l_t"], 2)
    v["St"] = fmt_dec(g["St_S"] * S, 4)
    v["bt"] = fmt_dec(math.sqrt(g["AR_t"] * num(v["St"])), 3)
    v["ct_t"] = fmt_dec(num(v["St"]) / num(v["bt"]), 3)
    v["V_V"] = fmt_dec(g["V_V"], 2); v["AR_v"] = fmt_dec(g["AR_v"], 1); v["l_v"] = fmt_dec(g["l_v"], 2)
    v["Sv"] = fmt_dec(g["V_V"] * S * b / g["l_v"], 4)
    v["hv"] = fmt_dec(math.sqrt(g["AR_v"] * num(v["Sv"])), 3)
    v["cv"] = fmt_dec(num(v["Sv"]) / num(v["hv"]), 3)
    v["sidewash"] = fmt_dec(sidewash_factor(num(v["Sv"]) / S, g, x), 3)
    # ---- drag build-up at the cruise speed (page 5.2)
    v["l_f"] = fmt_dec(g["l_f"], 2); v["d_f"] = fmt_dec(g["d_f"], 2)
    v["V_cr"] = str(x["V_cr"]); v["nu"] = "1.46"
    fin = g["l_f"] / g["d_f"]
    v["fineness"] = fmt_dec(fin, 2)
    comps = [("wing", mac, ff_surface(g["tc"], g["xc_m"]), g["Q_wing"], 2.0 * 1.02 * (S - g["d_f"] * cr)),
             ("htail", num(v["ct_t"]), ff_surface(g["tc_t"], g["xc_m"]), g["Q_tail"], 2.0 * 1.02 * num(v["St"])),
             ("vtail", num(v["cv"]), ff_surface(g["tc_v"], g["xc_m"]), g["Q_tail"], 2.0 * 1.02 * num(v["Sv"])),
             ("fuse", g["l_f"], ff_fuselage(g["l_f"], g["d_f"]), g["Q_fuse"], fuselage_wetted(g["l_f"], g["d_f"]))]
    total = 0.0
    for key, length, ff, Q, swet in comps:
        v[f"len-{key}"] = fmt_dec(length, 3) if key != "fuse" else fmt_dec(length, 2)
        v[f"Re-{key}"] = fmt_dec(float(f"{x['V_cr'] * length / g['nu']:.3g}"), 0)
        v[f"Cf-{key}"] = fmt_dec(cf_turbulent(num(v[f"Re-{key}"])), 5)
        v[f"FF-{key}"] = fmt_dec(ff, 3)
        v[f"Q-{key}"] = fmt_dec(Q, 2)
        v[f"Swet-{key}"] = fmt_dec(swet, 4)
        v[f"CD0-{key}"] = fmt_dec(num(v[f"Cf-{key}"]) * num(v[f"FF-{key}"]) * Q * num(v[f"Swet-{key}"]) / S, 5)
        total += num(v[f"CD0-{key}"])
    v["CD0-comp"] = fmt_dec(total, 5)
    fe = 0.0
    for i, (name, n, k, h, w) in enumerate(g["gear"]):
        area = n * h * w * 1e6                       # mm^2
        v[f"gear-A-{i}"] = fmt(area, 4).split(".")[0]
        v[f"gear-k-{i}"] = fmt_dec(k, 2)
        v[f"gear-fe-{i}"] = fmt_dec(k * area, 0)
        fe += num(v[f"gear-fe-{i}"])
    v["gear-fe"] = fmt_dec(fe, 0)
    v["CD0-gear"] = fmt_dec(fe * 1e-6 / S, 5)
    v["misc"] = fmt_dec(g["misc"], 2)
    v["CD0-misc"] = fmt_dec(g["misc"] * total, 5)
    v["CD0"] = fmt_dec(total + num(v["CD0-gear"]) + num(v["CD0-misc"]), 4)
    CD0 = num(v["CD0"])
    # ---- Oswald efficiency and the clean polar (page 5.2)
    v["e"] = fmt_dec(0.98 * (1.0 - (g["d_f"] / b) ** 2), 3)
    e = num(v["e"])
    v["K"] = fmt_dec(1.0 / (math.pi * e * x["AR"]), 4)
    K = num(v["K"])
    v["LDmax"] = fmt_dec(1.0 / (2.0 * math.sqrt(K * CD0)), 2)
    v["CL_LDmax"] = fmt_dec(math.sqrt(CD0 / K), 2)
    v["q_cr"] = fmt_dec(0.5 * x["rho"] * x["V_cr"] ** 2, 1)
    v["CL_cr"] = fmt_dec(g["WS"] / num(v["q_cr"]), 3)
    CLc = num(v["CL_cr"])
    v["CD_cr"] = fmt_dec(CD0 + K * CLc ** 2, 4)
    v["LD_cr"] = fmt_dec(CLc / num(v["CD_cr"]), 1)
    # ---- lift-curve slopes, downwash, tail volume, neutral point (page 5.3)
    v["cla"] = fmt_dec(SEC["Cla"], 2)
    v["aW"] = fmt_dec(slope_lifting_line(SEC["Cla"], x["AR"], e), 2)
    v["aT"] = fmt_dec(slope_helmbold(g["cla_t"], g["AR_t"]), 2)
    v["aV"] = fmt_dec(slope_helmbold(g["cla_v"], g["AR_v"]), 2)
    aW, aT = num(v["aW"]), num(v["aT"])
    v["kappa"] = fmt_dec(g["kappa"], 0)
    v["dw"] = fmt_dec(g["kappa"] * aW / (math.pi * x["AR"]), 3)
    dw = num(v["dw"])
    v["arm"] = fmt_dec(g["l_t"] / mac, 2)
    v["VH"] = fmt_dec(g["St_S"] * num(v["arm"]), 3)
    v["x_ac"] = fmt_dec(g["x_ac"], 2)
    k = aT * (1.0 - dw)
    v["aT-eff"] = fmt_dec(k, 3)
    k = num(v["aT-eff"])
    v["x_np"] = fmt_dec(g["x_ac"] + k * num(v["VH"]) / (aW + g["St_S"] * k), 3)
    for name, xc in zip(("fwd", "aft"), g["x_cg"]):
        v[f"xcg-{name}"] = fmt_dec(xc, 2)
        v[f"SM-{name}"] = fmt_dec(num(v["x_np"]) - xc, 3)
    return v


B = base()


def N(key):
    """A shared printed value of the example as a number."""
    return num(B[key])


def chord(y):
    """Chord (m) at spanwise station y (m from the centerline) of the straight-tapered wing."""
    return N("cr") * (1.0 - (1.0 - GEO["taper"]) * 2.0 * np.abs(y) / N("b"))


# ====================================================================== static stability
def neutral_point(r=None, g=GEO):
    """Neutral point as a fraction of the mean aerodynamic chord at tail area ratio r."""
    r = g["St_S"] if r is None else r
    k = N("aT-eff")
    return g["x_ac"] + k * r * N("arm") / (N("aW") + r * k)


def cl_rotation(x=EX):
    """Lift coefficient at the liftoff speed."""
    return x["CLmax"] / x["k_TO"] ** 2


def scissor(xcg, SM=None, g=GEO, x=EX):
    """Tail area ratio that each of the three requirements needs with the center of gravity at
    xcg (array): stability at static margin SM, stall recovery, takeoff rotation."""
    xcg = np.asarray(xcg, float)
    SM = g["SM_band"][0] if SM is None else SM
    f, xac = N("arm"), g["x_ac"]
    stability = N("aW") * (xcg - xac + SM) / (N("aT-eff") * (f - xcg + xac - SM))
    cl_down = N("aT") * math.radians(SEC["stall"])
    cm_rec = -x["CLmax"] * SM + SEC["Cm0"]
    stall = (SEC["Cm0"] + x["CLmax"] * (xcg - xac) - cm_rec) / (cl_down * (f - xcg + xac))
    rotation = (SEC["Cm0"] + cl_rotation(x) * (xcg - xac) - g["CM_rot"]) / (g["CLt_up"] * (f - xcg + xac))
    return dict(stability=stability, stall=stall, rotation=rotation)


def cg_limits(r=None, SM=None, g=GEO, x=EX):
    """Center-of-gravity position at which each requirement needs exactly the tail area ratio r
    (default: the example's), and the forward and aft limits that follow."""
    r = g["St_S"] if r is None else r
    xs = np.linspace(-0.3, 0.9, 120001)
    sc = scissor(xs, SM, g, x)
    out = {name: float(xs[int(np.argmin(np.abs(sc[name] - r)))]) for name in sc}
    aft = min(("stability", "stall"), key=lambda n: out[n])
    return dict(fwd=out["rotation"], aft=out[aft], aft_name=aft, all=out)


def smallest_tail(SM=None, g=GEO, x=EX):
    """Where the takeoff rotation curve crosses the stability curve: (xcg, S_t/S), the smallest
    tail that meets both."""
    xs = np.linspace(-0.3, 0.9, 120001)
    sc = scissor(xs, SM, g, x)
    i = int(np.argmin(np.abs(sc["rotation"] - sc["stability"])))
    return float(xs[i]), float(sc["stability"][i])


# ================================================================================== trim
def aircraft_coeffs(xcg, g=GEO, x=EX):
    """Lift and pitching moment of the whole aircraft about a center of gravity at xcg: the
    value at zero fuselage angle, the slope and the elevator derivative of each. From the
    shared printed values; a page that prints these rounds them itself."""
    aW, aT, r, VH, xac = N("aW"), N("aT"), g["St_S"], N("VH"), g["x_ac"]
    k = N("aT-eff")
    te = tau(g["E"])
    CL0w = aW * (math.radians(g["iw_deg"]) + SEC["Cl0"] / SEC["Cla"])
    CL0t = aT * (math.radians(g["it_deg"]) - g["kappa"] * CL0w / (math.pi * x["AR"]))
    CLa = aW + r * k
    return dict(tau_e=te, CL0w=CL0w, CL0t=CL0t,
                CL0=CL0w + r * CL0t, CLa=CLa, CLde=r * aT * te,
                CM0=SEC["Cm0"] + (CL0w + r * CL0t) * (xcg - xac) - CL0t * VH,
                CMa=CLa * (xcg - xac) - k * VH,
                CMde=aT * te * (r * (xcg - xac) - VH))


def trim_solve(CL, c):
    """Angle of attack and elevator deflection (rad) that give CM = 0 at lift coefficient CL, for
    the coefficients c (a dict with CL0, CLa, CLde, CM0, CMa, CMde)."""
    den = c["CLa"] * c["CMde"] - c["CLde"] * c["CMa"]
    CL = np.asarray(CL, float)
    alpha = (c["CM0"] * c["CLde"] + c["CMde"] * (CL - c["CL0"])) / den
    de = -(c["CM0"] * c["CLa"] + c["CMa"] * (CL - c["CL0"])) / den
    return alpha, de


def trim(CL, xcg, g=GEO, x=EX):
    """Angle of attack and elevator deflection (deg) that trim the aircraft at lift coefficient CL."""
    a, d = trim_solve(CL, aircraft_coeffs(xcg, g, x))
    return np.degrees(a), np.degrees(d)


def cm_line(CL, de_deg, xcg, g=GEO, x=EX):
    """Pitching moment coefficient about the center of gravity against lift coefficient, with the
    elevator held at de_deg."""
    c = aircraft_coeffs(xcg, g, x)
    d = math.radians(de_deg)
    CL = np.asarray(CL, float)
    alpha = (CL - c["CL0"] - c["CLde"] * d) / c["CLa"]
    return c["CM0"] + c["CMa"] * alpha + c["CMde"] * d


def cg_elevator_stop(reserve_deg=0.0, g=GEO, x=EX):
    """Center of gravity (fraction of the mean aerodynamic chord) at which trim at the maximum
    lift coefficient takes the whole up travel of the elevator, less reserve_deg: a forward
    limit that the scissor plot of page 5.3 does not show."""
    xs = np.linspace(-0.2, 0.4, 6001)
    de = np.array([float(trim(x["CLmax"], xc, g, x)[1]) for xc in xs])
    return float(xs[int(np.argmin(np.abs(de - (g["de_lim"][0] + reserve_deg))))])


def tail_lift(CL, xcg, g=GEO):
    """Tail lift coefficient (on the tail area) that balances the aircraft at lift coefficient CL."""
    return (SEC["Cm0"] + np.asarray(CL, float) * (xcg - g["x_ac"])) / N("VH")


def cd_clean(CL):
    return N("CD0") + N("K") * np.asarray(CL, float) ** 2


def cd_trim(CL, xcg, g=GEO):
    """Trimmed drag coefficient at lift coefficient CL: the induced drag of the wing at the lift it
    carries, the induced drag of the tail, and the tail force tilted back by the downwash it
    sits in (a forward force when the tail pushes down)."""
    r = g["St_S"]
    clt = tail_lift(CL, xcg, g)
    CLw = np.asarray(CL, float) - r * clt
    eps = g["kappa"] * CLw / (math.pi * EX["AR"])      # downwash angle at the tail, rad
    return (N("CD0") + N("K") * CLw ** 2 + r * clt ** 2 / (math.pi * g["e_t"] * g["AR_t"])
            + r * clt * eps)


def ld_max_trim(xcg, g=GEO, x=EX):
    CL = np.linspace(0.05, x["CLmax"], 27001)
    ld = CL / cd_trim(CL, xcg, g)
    i = int(np.argmax(ld))
    return float(ld[i]), float(CL[i])


# ============================================================== lateral: fin, rudder, ailerons
def fuselage_volume(g=GEO):
    """Volume of a cylinder with rounded (hemispherical) ends."""
    return math.pi * g["d_f"] ** 2 * (g["l_f"] / 4 - g["d_f"] / 12)


def aileron_integral(y1, y2, n=20001):
    """Integral of c(y) y dy from y1 to y2 (m^3), trapezoids."""
    ys = np.linspace(y1, y2, n)
    f = chord(ys) * ys
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(ys)))


def lateral(g=GEO, x=EX):
    """Yaw stiffness, rudder power and rudder in the crosswind; roll damping, aileron power and
    roll rate at the approach speed; roll due to sideslip. From the shared printed values; a
    page that prints these rounds them itself."""
    S, b, lam, aV, aW = N("S"), N("b"), g["taper"], N("aV"), N("aW")
    tr, ta = tau(g["cr_cv"]), tau(g["ca_c"])
    cn_fin = N("sidewash") * g["V_V"] * aV
    cn_fus = -2.0 * fuselage_volume(g) / (S * b)
    cn_beta = cn_fin + cn_fus
    cn_dr = -g["V_V"] * aV * tr                       # eta_v = 1: the sidewash acts in sideslip only
    beta = math.degrees(math.atan(g["crosswind"]))
    aR = SEC["Cla"] / (1.0 + 2.0 * SEC["Cla"] / (math.pi * x["AR"]))
    clp = -aR / 12 * (1.0 + 3.0 * lam) / (1.0 + lam)
    y1, y2 = (f * b / 2.0 for f in g["y_a"])
    integral = aileron_integral(y1, y2)
    cl_da = 2.0 * aR * ta * integral / (S * b)
    V_app = g["k_app"] * x["V_s"]
    helix = -cl_da / clp * math.radians(g["da"])
    p_deg = math.degrees(helix * 2.0 * V_app / b)
    cl_da_req = math.radians(g["p_req"]) * b / (2.0 * V_app) * (-clp) / math.radians(g["da"])
    # each half wing gains lift a_W beta Gamma on the area S/2, at the arm y_mac from the centerline
    clb_dih = -aW * math.radians(g["dihedral_deg"]) * N("y_mac") / b
    clb_pos = -1.2 * math.sqrt(x["AR"]) * (g["z_wing"] / b) * (2.0 * g["d_f"] / b)
    return dict(tau_r=tr, tau_a=ta, cn_fin=cn_fin, cn_fus=cn_fus, cn_beta=cn_beta, cn_dr=cn_dr, beta=beta,
                dr=-cn_beta / cn_dr * beta, aR=aR, clp=clp, integral=integral, cl_da=cl_da, V_app=V_app,
                helix=helix, p=p_deg, cl_da_req=cl_da_req, clb_dih=clb_dih, clb_pos=clb_pos,
                clb=clb_dih + clb_pos, y1=y1, y2=y2,
                da_slip=-(clb_dih + clb_pos) * beta / cl_da)


def rate_derivatives(g=GEO):
    """Pitch damping, downwash lag and yaw damping."""
    f = N("arm")
    return dict(CMq=-2.0 * N("VH") * f * N("aT"), CMadot=-2.0 * N("VH") * f * N("aT") * N("dw"),
                Cnr=-2.0 * g["V_V"] * g["l_v"] / N("b") * N("aV"))


# ----------------------------------------------------------------- checks of the example
assert abs(N("S") - 0.314) < 1e-9 and abs(N("b") - 1.43) < 1e-9, "the wing area and span page 3.3 prints"
assert N("b") * 100.0 < 150.0
assert GEO["SM_band"][0] <= N("SM-aft") < N("SM-fwd") <= GEO["SM_band"][1], "both loadings inside the band"
_lim = cg_limits()
assert _lim["fwd"] < GEO["x_cg"][0] < GEO["x_cg"][1] < _lim["aft"], "both loadings inside the scissor limits"
assert abs(neutral_point() - N("x_np")) < 0.001


if __name__ == "__main__":
    for k, val in B.items():
        print(f"{k:14s} {val}")
    print("limits", cg_limits(), "smallest tail", smallest_tail())
    for c in GEO["x_cg"]:
        ac = aircraft_coeffs(c)
        print("xcg", c, {k: round(v, 4) for k, v in ac.items()})
        for CL in (N("CL_cr"), 0.0, cl_rotation(), EX["CLmax"]):
            a, d = trim(CL, c)
            print("   CL", round(CL, 3), "alpha", round(float(a), 2), "de", round(float(d), 2),
                  "CLt", round(float(tail_lift(CL, c)), 3), "CDclean", round(float(cd_clean(CL)), 5),
                  "CDtrim", round(float(cd_trim(CL, c)), 5))
        print("   LDmax trim", ld_max_trim(c))
    print("lateral", {k: round(v, 4) for k, v in lateral().items()})
    print("rates", rate_derivatives())

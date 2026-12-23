"""Figures and values of 7.2 Servos and linkages (notes/chapter-7/servos-and-linkages.md).

Five figures: the hinge moment of a control surface (a schematic), the two hinge moment
coefficients of thin-airfoil theory against the chord fraction, the linkage between a servo
and its surface (a schematic), the torque of the two servos of the example against the
supply voltage, and the torque each servo must give against the airspeed. The numbers are
the hinge moments of the three surfaces of the example and the check of their servos, from
chapter_7/example.py.
"""
import math
import os

import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle

from chapter_7.style import *
from chapter_7 import example as X
from chapter_7.example import PROP, LINK, RAIL, SURFACES, SERVO_SMALL, SERVO_LARGE, SERVO_V, ch_alpha, ch_delta
from chapter_5.example import GEO, N as N5, num
from chapter_2.example import EX
from chapter_2.drawing2 import naca4
from chapter_7.drawing7 import servo, break_line

TAG = "p72"
SURF = ("Aileron", "Elevator", "Rudder")
KEY = {"Aileron": "a", "Elevator": "e", "Rudder": "r"}
SERVO_NAME = {id(SERVO_SMALL): "small", id(SERVO_LARGE): "large"}
V_AXIS = (25.0, 48.0)               # m/s, the speed axis of the torque plot: the page uses no torque below it
CH_D_LABEL = r"angle of the surface, $-C_{h_\delta}$"       # the symbols of the page
CH_A_LABEL = r"angle of attack, $-C_{h_\alpha}$"
E_AXIS = (0.10, 0.50)               # the chord fraction axis of the coefficient plot
E_TABLE = (0.15, 0.20, 0.25, 0.30, 0.35, 0.40)


def _required(name, V, G):
    """Torque (N cm) the servo of the surface must give at speed V with linkage ratio G."""
    return 100.0 * X.hinge_moment(name, V)[0] / (G * LINK["eta"]) * LINK["K"]


def _speed_out(name, G, T_av):
    """Speed (m/s) where the torque the servo must give reaches the torque it has."""
    lo, hi = EX["V_cr"], 120.0
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if _required(name, mid, G) < T_av else (lo, mid)
    return 0.5 * (lo + hi)


def _printed():
    v = {}
    geo = X.surface_geometry()
    v["rho"] = fmt_dec(EX["rho"], 3)
    v["V_max"] = fmt_dec(PROP["V_max"], 1)
    v["V_cr"] = fmt_dec(EX["V_cr"], 0)
    v["q"] = fmt(0.5 * num(v["rho"]) * num(v["V_max"]) ** 2, 4)
    v["W0"] = fmt_dec(GEO["W0"], 2)
    v["S"] = fmt_dec(N5("S"), 3)
    v["CL"] = fmt_dec(num(v["W0"]) / (num(v["q"]) * num(v["S"])), 3)
    a_loc = X.local_alpha(PROP["V_max"])
    v["eta"], v["K"] = fmt_dec(LINK["eta"], 2), fmt_dec(LINK["K"], 1)
    v["rail-V"] = fmt_dec(RAIL["servo_V"], 1)
    v["V-lo"], v["V-hi"] = fmt_dec(SERVO_V[0], 1), fmt_dec(SERVO_V[1], 1)
    v["kgf"] = fmt_dec(X.G0, 2)
    # ---- the two servos of the example (invented datasheets)
    for sv, k in ((SERVO_SMALL, "small"), (SERVO_LARGE, "large")):
        v[f"{k}-m"] = fmt_dec(sv["mass"], 0)
        v[f"{k}-T-lo"], v[f"{k}-T-hi"] = fmt_dec(sv["T"][0], 1), fmt_dec(sv["T"][1], 1)
        v[f"{k}-I"] = fmt_dec(sv["I_stall"], 1)
        v[f"{k}-t60"] = fmt_dec(sv["t60"], 2)
        v[f"{k}-travel"] = fmt_dec(sv["travel"], 0)
        v[f"{k}-rate"] = fmt_dec(60.0 / num(v[f"{k}-t60"]), 0)
        t = num(v[f"{k}-T-lo"]) + (num(v[f"{k}-T-hi"]) - num(v[f"{k}-T-lo"])) * (num(v["rail-V"]) - num(v["V-lo"])) \
            / (num(v["V-hi"]) - num(v["V-lo"]))
        v[f"{k}-T-rail-kgf"] = fmt_dec(t, 2)
        v[f"{k}-T-rail"] = fmt_dec(num(v[f"{k}-T-rail-kgf"]) * X.G0, 1)
        v[f"{k}-T-hi-Ncm"] = fmt_dec(num(v[f"{k}-T-hi"]) * X.G0, 1)
        v[f"{k}-T-lo-Ncm"] = fmt_dec(num(v[f"{k}-T-lo"]) * X.G0, 1)
        v[f"{k}-drop"] = fmt_dec(100.0 * (1.0 - num(v[f"{k}-T-rail"]) / num(v[f"{k}-T-hi-Ncm"])), 0)
        close_to(num(v[f"{k}-T-rail"]), X.servo_torque(sv, RAIL["servo_V"]), 0.06, "the printed torque at the rail voltage")
    # ---- the three surfaces
    for name in SURF:
        k, s, L = KEY[name], geo[name], SURFACES[name]
        v[f"E-{k}"] = fmt_dec(s["E"], 2)
        v[f"b-{k}"] = fmt_dec(s["span"], 3)
        v[f"cf-{k}"] = fmt_dec(s["cf"], 4)
        v[f"cf-mm-{k}"] = fmt_dec(1000.0 * s["cf"], 1)
        v[f"lim-up-{k}"], v[f"lim-dn-{k}"] = fmt_dec(abs(s["lim"][0]), 0), fmt_dec(abs(s["lim"][1]), 0)
        v[f"Chd-{k}"] = fmt_dec(ch_delta(s["E"]), 3, minus="−")
        v[f"Cha-{k}"] = fmt_dec(ch_alpha(s["E"]), 3, minus="−")
        v[f"Ch0-{k}"] = "0" if s["c0"] == 0.0 else fmt_dec(s["c0"], 3, minus="−")
        H, d, t1, t2, c0 = X.hinge_moment(name, PROP["V_max"])
        v[f"d-{k}"] = fmt_dec(d, 0, minus="−")
        v[f"d-rad-{k}"] = fmt_dec(math.radians(d), 4, minus="−")
        v[f"alpha-{k}"] = fmt_dec(math.degrees(a_loc[name]), 2, minus="−")
        v[f"alpha-rad-{k}"] = fmt_dec(a_loc[name], 4, minus="−")
        ch = num(v[f"Ch0-{k}"]) + num(v[f"Chd-{k}"]) * num(v[f"d-rad-{k}"]) + num(v[f"Cha-{k}"]) * num(v[f"alpha-rad-{k}"])
        v[f"Ch-{k}"] = fmt_dec(ch, 4, minus="−")
        v[f"Ch-abs-{k}"] = fmt_dec(abs(ch), 4)
        Hp = abs(num(v[f"Ch-{k}"])) * num(v["q"]) * num(v[f"b-{k}"]) * num(v[f"cf-{k}"]) ** 2
        v[f"H-{k}"] = fmt_dec(100.0 * Hp, 1)
        close_to(num(v[f"H-{k}"]), 100.0 * H, 0.012, f"the printed hinge moment of the {name}", rel=True)
        v[f"H-cr-{k}"] = fmt_dec(100.0 * X.hinge_moment(name, EX["V_cr"])[0], 1)
        assert 0.45 < num(v[f"H-cr-{k}"]) / num(v[f"H-{k}"]) < 0.55, "the page says: about half at the cruise speed"
        # the linkage and the check
        sv = L["servo"]
        sk = SERVO_NAME[id(sv)]
        v[f"rs-{k}"], v[f"rh-{k}"] = fmt_dec(L["r_s"], 0), fmt_dec(L["r_h"], 0)
        G = L["r_h"] / L["r_s"]
        v[f"G-{k}"] = fmt_dec(G, 1)
        close_to(num(v[f"G-{k}"]), G, 1e-9, "the linkage ratio has one decimal")
        Treq = num(v[f"H-{k}"]) * num(v["K"]) / (num(v[f"G-{k}"]) * num(v["eta"]))
        v[f"Treq-{k}"] = fmt_dec(Treq, 1)
        v[f"Tav-{k}"] = v[f"{sk}-T-rail"]
        v[f"MS-{k}"] = fmt_dec(100.0 * (num(v[f"Tav-{k}"]) / num(v[f"Treq-{k}"]) - 1.0), 0)
        assert num(v[f"MS-{k}"]) > 0, f"the servo of the {name} passes at the maximum level speed"
        dmax = max(abs(x) for x in s["lim"])
        th_up, th_dn = X.servo_angle(G, s["lim"][0]), X.servo_angle(G, s["lim"][1])
        v[f"travel-{k}"] = fmt_dec(max(th_up, th_dn), 1)
        assert max(th_up, th_dn) <= sv["travel"] - X.TRAVEL_RESERVE, "the servo keeps its reserve of travel"
        v[f"th-up-{k}"], v[f"th-dn-{k}"] = fmt_dec(th_up, 1), fmt_dec(th_dn, 1)
        Vout = _speed_out(name, G, X.servo_torque(sv, RAIL["servo_V"]))
        v[f"Vout-{k}"] = fmt_dec(Vout, 1)
        v[f"Vout-ratio-{k}"] = fmt_dec(Vout / PROP["V_max"], 2)
        # time to cross the whole travel without load
        v[f"turn-{k}"] = fmt_dec(num(v[f"th-up-{k}"]) + num(v[f"th-dn-{k}"]), 1)
        v[f"cross-{k}"] = fmt_dec(num(v[f"turn-{k}"]) / num(v[f"{sk}-rate"]), 2)
        v[f"rate-{k}"] = fmt_dec(num(v[f"{sk}-rate"]) / num(v[f"G-{k}"]), 0)
    v["Sf-e"] = fmt_dec(num(v["b-e"]) * num(v["cf-e"]), 4)
    v["Sf-r"] = fmt_dec(num(v["b-r"]) * num(v["cf-r"]), 4)
    v["H-Nm-e"] = fmt_dec(num(v["Ch-e"]) * num(v["q"]) * num(v["b-e"]) * num(v["cf-e"]) ** 2, 3)
    # ---- the camber term of the aileron
    v["Cl0"] = fmt_dec(X.SEC["Cl0"], 2)
    v["camber-pct"] = fmt_dec(100.0 * X.M_CAMBER, 1)
    v["camber-at"] = fmt_dec(100.0 * X.CAMBER_AT, 0)
    v["Ch0-a-share"] = fmt_dec(100.0 * abs(X.CH0_AIL) / abs(num(v["Ch-a"])), 0)
    H0 = X.hinge_moment("Aileron", PROP["V_max"], geo={**geo, "Aileron": dict(geo["Aileron"], c0=0.0)})[0]
    v["H-a-nocamber"] = fmt_dec(100.0 * H0, 1)
    v["H-a-camber-pct"] = fmt_dec(100.0 * (num(v["H-a"]) / num(v["H-a-nocamber"]) - 1.0), 0)
    assert num(v["d-a"]) > 0, "with the camber term the aileron going down gives the larger moment"
    v["cf-ratio-r-e"] = fmt_dec(num(v["cf-mm-r"]) / num(v["cf-mm-e"]), 2)
    v["H-ratio-r-e"] = fmt_dec(num(v["H-r"]) / num(v["H-e"]), 1)
    # the two coefficients at round chord fractions, for the table of the page
    for e in E_TABLE:
        v[f"tab-E-{e:.2f}"] = fmt_dec(e, 2)
        v[f"tab-Chd-{e:.2f}"] = fmt_dec(ch_delta(e), 3, minus="−")
        v[f"tab-Cha-{e:.2f}"] = fmt_dec(ch_alpha(e), 3, minus="−")
    # ---- the first linkage of the elevator: passes at 6.0 V, fails at the rail
    F = X.ELEVATOR_FIRST
    v["rh-e1"] = fmt_dec(F["r_h"], 0)
    v["G-e1"] = fmt_dec(F["r_h"] / F["r_s"], 1)
    v["Treq-e1"] = fmt_dec(num(v["H-e"]) * num(v["K"]) / (num(v["G-e1"]) * num(v["eta"])), 1)
    v["MS-e1-hi"] = fmt_dec(100.0 * (num(v["small-T-hi-Ncm"]) / num(v["Treq-e1"]) - 1.0), 0)
    v["MS-e1"] = fmt_dec(100.0 * (num(v["small-T-rail"]) / num(v["Treq-e1"]) - 1.0), 0, minus="−")
    assert num(v["MS-e1-hi"]) > 0 > num(v["MS-e1"]), "the first linkage passes at 6.0 V and fails at the rail voltage"
    de_max = max(abs(x) for x in geo["Elevator"]["lim"])
    v["G-max-e"] = fmt_dec(math.sin(math.radians(SERVO_SMALL["travel"])) / math.sin(math.radians(de_max)), 2)
    v["travel-res"] = fmt_dec(SERVO_SMALL["travel"] - X.TRAVEL_RESERVE, 0)
    v["reserve"] = fmt_dec(X.TRAVEL_RESERVE, 0)
    v["G-res-e"] = fmt_dec(math.sin(math.radians(SERVO_SMALL["travel"] - X.TRAVEL_RESERVE)) / math.sin(math.radians(de_max)), 2)
    v["G-small-e"] = fmt_dec(SERVO_SMALL["travel"] / de_max, 1)           # the small-angle ratio limit, too high
    assert num(v["G-e"]) <= num(v["G-res-e"]) < num(v["G-max-e"]) < num(v["G-small-e"])
    v["th-e1"] = fmt_dec(X.servo_angle(F["r_h"] / F["r_s"], de_max), 1)
    # ---- the limits of the check: dive, full elevator at speed, a gust on the fin
    v["n-CLmax"] = fmt_dec(num(v["q"]) * N5("S") * EX["CLmax"] / GEO["W0"], 1)
    v["CLmax"] = fmt_dec(EX["CLmax"], 1)
    v["gust"] = fmt_dec(X.GUST, 0)
    beta = math.atan(X.GUST / PROP["V_max"])
    v["beta-gust"] = fmt_dec(math.degrees(beta), 1)
    Hg, dg, t1g, t2g, _ = X.hinge_moment("Rudder", PROP["V_max"], extra_alpha=beta)
    v["Ch-gust-r"] = fmt_dec(abs(t1g + t2g), 3)
    Treq_g = 100.0 * Hg * LINK["K"] / (num(v["G-r"]) * LINK["eta"])
    v["Treq-gust-r"] = fmt_dec(Treq_g, 1)
    v["MS-gust-r"] = fmt_dec(100.0 * (num(v["Tav-r"]) / Treq_g - 1.0), 0)
    assert num(v["MS-gust-r"]) > 0, "the rudder servo keeps a margin in the gust"
    # ---- what the page says about the three surfaces
    assert num(v["H-r"]) > num(v["H-e"]) > num(v["H-a"]), "the rudder has the largest hinge moment, the aileron the smallest"
    v["H-ratio-r-a"] = fmt_dec(num(v["H-r"]) / num(v["H-a"]), 1)
    v["cf-ratio-r-a"] = fmt_dec(num(v["cf-r"]) / num(v["cf-a"]), 2)
    v["Vout-min"] = min((v[f"Vout-{KEY[n]}"] for n in SURF), key=num)
    v["Vout-ratio-min"] = min((v[f"Vout-ratio-{KEY[n]}"] for n in SURF), key=num)
    ratios = [num(v[f"Vout-ratio-{KEY[n]}"]) for n in SURF]
    v["Vout-pct-lo"], v["Vout-pct-hi"] = fmt_dec(100.0 * (min(ratios) - 1.0), 0), fmt_dec(100.0 * (max(ratios) - 1.0), 0)
    assert v["Vout-ratio-min"] == v["Vout-ratio-e"], "the elevator is the first to run out"
    v["K-speed"] = fmt_dec(math.sqrt(LINK["K"]), 2)
    v["V-stall-e"] = fmt_dec(num(v["K-speed"]) * num(v["Vout-e"]), 1)    # about where the elevator servo stalls
    # one doubling: the hinge moment at twice the speed and at twice the flap chord
    v["x-speed"], v["x-chord"] = "4", "4"
    # numbers the alt texts print
    v["alt-Chd-lo"], v["alt-Chd-hi"] = fmt_dec(-ch_delta(E_AXIS[0]), 2), fmt_dec(-ch_delta(E_AXIS[1]), 2)
    v["alt-Cha-lo"], v["alt-Cha-hi"] = fmt_dec(-ch_alpha(E_AXIS[0]), 2), fmt_dec(-ch_alpha(E_AXIS[1]), 2)
    v["alt-V-lo"], v["alt-V-hi"] = fmt_dec(V_AXIS[0], 0), fmt_dec(V_AXIS[1], 0)
    v["alt-E-lo"], v["alt-E-hi"] = fmt_dec(E_AXIS[0], 2), fmt_dec(E_AXIS[1], 2)
    return v


# ================================================================================ figures
def _rot(xy, c, deg):
    a = math.radians(deg)
    d = np.asarray(xy, float) - np.asarray(c, float)
    return np.column_stack([d[:, 0] * math.cos(a) - d[:, 1] * math.sin(a), d[:, 0] * math.sin(a) + d[:, 1] * math.cos(a)]) + c


def hinge_geometry():
    """A section with a plain flap deflected trailing edge down, and the hinge moment of the air load."""
    c, E, delta = 4.6, 0.30, 22.0
    fig, ax = canvas(6.6, 4.6)
    x0, y0 = 1.15, 2.95
    sec = naca4("0009", n=80) * c + np.array([x0, y0])
    xh = x0 + (1.0 - E) * c
    hinge = np.array([xh, y0])
    fixed = np.array([p for p in sec if p[0] <= xh + 1e-9])
    flap0 = np.array([p for p in sec if p[0] >= xh - 1e-9])
    h = float(np.max(np.abs(flap0[:, 1] - y0)))                # half thickness at the hinge
    flap = _rot(flap0, hinge, -delta)
    # the surface: its rounded nose turns about the hinge behind the end of the fixed part
    k = next(
        i for i in range(len(flap) - 1) if np.hypot(*(flap[i + 1] - flap[i])) > 1.5 * h)
    arc = np.radians(np.linspace(90.0 - delta, 270.0 - delta, 25)[1:-1])
    nose = np.column_stack([xh + h * np.cos(arc), y0 + h * np.sin(arc)])
    flap = np.vstack([flap[:k + 1], nose, flap[k + 1:]])
    # the neutral position of the surface: a thin dashed outline, which the two chords are measured to
    ax.add_patch(Polygon(flap0, closed=True, fc="none", ec=INK, lw=LW_FINE, ls=(0, (4, 2.5)), joinstyle="round", zorder=2.6))
    ax.add_patch(opaque(Polygon(flap, closed=True, fc=SURFACE_FILL, ec=INK, lw=LW_OUTLINE, hatch=HATCH_SURFACE,
                                joinstyle="round", zorder=3.1)))
    ax.add_patch(opaque(Polygon(fixed, closed=True, fc=PART_FILL, ec=INK, lw=LW_OUTLINE, joinstyle="round", zorder=4)))
    ax.add_patch(opaque(Circle(hinge, pt(ax, 3.2), fc="white", ec=INK, lw=1.2, zorder=6)))
    te0 = np.array([x0 + c, y0])
    te = _rot(te0[None, :], hinge, -delta)[0]
    y_cf, y_c = y0 - 1.62, y0 - 2.16
    # the hinge line: dash-dot, through the hinge and down to the dimension of the chord of the surface
    ax.plot([xh, xh], [y0 + h + 0.42, y0 + pt(ax, 3.2)], color=INK, lw=LW_FINE, ls=(0, (9, 3, 2, 3)), zorder=5)
    ax.plot([xh, xh], [y0 - pt(ax, 3.2), y_cf - 0.08], color=INK, lw=LW_FINE, ls=(0, (9, 3, 2, 3)), zorder=5)
    text(ax, (xh, y0 + h + 0.42), "hinge line", direction=90, dist=3, fs=FS_SMALL, backing=False)
    # the angle of the surface and the positive sense of the angle and of the hinge moment
    angle_arc(ax, hinge, 1.05, -1.5, -delta + 1.5, r"$\delta$", dist=5)
    th = np.radians(np.linspace(10.0, -delta - 10.0, 60))
    rr = 1.75
    xs_, ys_ = xh + rr * np.cos(th), y0 + rr * np.sin(th)
    conv = ax.plot(xs_, ys_, color=INK, lw=LW_THIN, zorder=5, solid_capstyle="butt")[0]
    rides_on(arrow(ax, (xs_[-3], ys_[-3]), (xs_[-1], ys_[-1]), lw=LW_THIN, head="small", zorder=5), conv)
    text(ax, (xs_[0], ys_[0]), "positive sense of\n$\\delta$ and of $H$", direction=60, dist=5, fs=FS_SMALL, backing=False)
    # the air and the air load on the surface
    flow_arrow(ax, (0.08, y0), (0.80, y0), label=None)
    text(ax, (0.44, y0), "air, speed $V$", direction=90, dist=11, fs=FS_SMALL, backing=False, ha="left", offset=(-26, 0))
    at = hinge + (1.0 / 3.0) * (te - hinge)
    n = np.array([math.sin(math.radians(delta)), math.cos(math.radians(delta))])
    kind_arrow(ax, at + 0.14 * n, at + 1.10 * n, "force", "air load on\nthe surface", fs=FS_SMALL)
    moment_arrow(ax, hinge, 0.70, 218, 322, label="moment of the air load\nabout the hinge line\n(here $H$ is negative)",
                 label_at=222, dist=6, fs=FS_SMALL)
    # dimensions, measured along the chord of the section, to the neutral trailing edge
    dimension(ax, (xh, y_cf), (x0 + c, y_cf), None)
    text(ax, (xh, y_cf), "chord of the surface, $c_f$", direction=180, dist=9, fs=FS_LABEL, backing=False)
    dimension(ax, (x0, y_c), (x0 + c, y_c), "chord of the section, $c$", label_side=-1, fs=FS_LABEL)
    ax.plot([x0 + c, x0 + c], [y_c - 0.06, y0 - 0.08], color=INK, lw=0.7, zorder=2)
    ax.plot([x0, x0], [y_c - 0.06, y0 - 0.10], color=INK, lw=0.7, zorder=2)
    close_to((x0 + c - xh) / c, E, 1e-9, "the surface is drawn with its chord fraction")
    close_to(np.hypot(*(at - hinge)) / np.hypot(*(te - hinge)), 1.0 / 3.0, 1e-9, "the air load acts a third of the chord behind the hinge line")
    assert te[1] < y0, "the surface is drawn trailing edge down"
    assert ys_[-1] < ys_[0], "the positive sense is drawn trailing edge down"
    assert xs_.min() > x0 + c + 0.05, "the arc of the positive sense is clear of the extension line at the trailing edge"
    trim_canvas(fig)
    save_figure(fig, "p72-hinge-geometry")


def hinge_coefficients():
    """The two hinge moment coefficients of thin airfoil theory against the chord fraction."""
    v = _printed()
    E = np.linspace(E_AXIS[0], E_AXIS[1], 81)
    cd = np.array([-ch_delta(e, n=4001) for e in E])
    ca = np.array([-ch_alpha(e) for e in E])
    fig, ax = data_axes(6.5, 4.0)
    fig.subplots_adjust(left=0.105, right=0.975, bottom=0.14, top=0.965)
    ax.set_xlim(*E_AXIS); ax.set_ylim(0.0, 1.2)
    ax.set_xticks(np.arange(0.10, 0.501, 0.05))
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: f"{t:.2f}"))
    ax.set_yticks(np.arange(0.0, 1.21, 0.2))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: "0" if t == 0 else f"{t:.1f}"))
    ax.set_xlabel("Chord of the surface over the chord of the section, $c_f/c$")
    ax.set_ylabel("Coefficient per radian, sign changed")
    # the two curves are not control surfaces: steel gray, solid and dashed
    ax.plot(E, cd, zorder=4, **plain_kw("first"))
    ax.plot(E, ca, zorder=4, **plain_kw("second"))
    geo = X.surface_geometry()
    for name in SURF:
        e, role, mk = geo[name]["E"], SURFACE_ROLE[name], SURFACE_MARK[name]
        col = line_kw(role)["color"]
        for y in (-ch_delta(e), -ch_alpha(e)):
            ax.plot([e], [y], mk, ms=MS_POINT + 1, color=col, zorder=8)
        text(ax, (e, -ch_alpha(e)), name.lower(), direction=-90, dist=9, fs=FS_SMALL, color=text_color(role))
    text(ax, (0.105, 1.02), CH_D_LABEL, direction=0, dist=4, fs=FS_SMALL, color=STEEL, backing=False)
    text(ax, (0.494, 0.655), CH_A_LABEL, direction=180, dist=2, fs=FS_SMALL, color=STEEL, backing=False)
    assert np.all(np.diff(cd) > 0) and np.all(np.diff(ca) > 0), "both coefficients grow with the chord fraction"
    assert np.all(cd > ca), "the term of the angle of the surface is the larger of the two at every chord fraction"
    close_to(cd[0], num(v["alt-Chd-lo"]), 0.006, "the left end of the curve of the angle of the surface")
    close_to(ca[-1], num(v["alt-Cha-hi"]), 0.006, "the right end of the angle of attack curve")
    save_figure(fig, "p72-hinge-coefficients")


def linkage():
    """A servo arm, a pushrod and a control horn: the linkage ratio is the ratio of the two radii."""
    fig, ax = canvas(5.4, 3.9)
    rs = 0.62                                   # servo arm; the control horn is drawn with the ratio of the elevator
    rh = rs * SURFACES["Elevator"]["r_h"] / SURFACES["Elevator"]["r_s"]
    t = 0.16                                    # half thickness of the wing or tail at the hinge
    xh, yh = 3.45, 1.30                         # the hinge line
    xs, ys = 1.35, yh + rh - rs                 # the output shaft: the pushrod is square to both arms
    Lf, Ls = 1.00, 1.25                         # length drawn of the fixed part and of the surface
    sv = servo(ax, (xs, ys), w=1.40, h=0.95, shaft_at=0.75, arm=rs, tab=0.25, boss=0.12)
    # the fixed part ends at the hinge and is cut short with a break line; the surface runs aft of it
    ax.add_patch(opaque(Rectangle((xh - Lf, yh - t), Lf, 2 * t, fc=PART_FILL, ec="none", zorder=3)))
    for y in (yh - t, yh + t):
        ax.plot([xh - Lf, xh], [y, y], color=INK, lw=LW_OUTLINE, zorder=3.1, solid_capstyle="butt")
    ax.plot([xh, xh], [yh - t, yh + t], color=INK, lw=LW_OUTLINE, zorder=3.1, solid_capstyle="butt")
    break_line(ax, (xh - Lf, yh - t - 0.06), (xh - Lf, yh + t + 0.06), at=(0.5,), zorder=3.2)
    top_ = lambda x: yh + t * (1.0 - (x - xh) / Ls)           # noqa: E731  upper side of the surface
    ax.add_patch(opaque(Polygon([(xh, yh + t), (xh + Ls, yh), (xh, yh - t)], closed=True, fc=SURFACE_FILL, ec=INK,
                                lw=LW_OUTLINE, hatch=HATCH_SURFACE, joinstyle="round", zorder=3)))
    # the control horn stands on the surface only; its hole is on the line through the hinge, square to the surface
    hole = (xh, yh + rh)
    xa, xb = xh + 0.07, xh + 0.48
    ax.add_patch(opaque(Polygon([(xa, top_(xa)), (xh - 0.065, hole[1] + 0.10), (xh + 0.065, hole[1] + 0.10), (xb, top_(xb))],
                                closed=True, fc=PART_FILL, ec=INK, lw=LW_DETAIL, joinstyle="round", zorder=4)))
    ax.add_patch(opaque(Circle((xh, yh), pt(ax, 3.2), fc="white", ec=INK, lw=1.2, zorder=6)))
    # the pushrod, between the two holes
    p0, p1 = sv["hole"], hole
    ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=INK, lw=2.2, zorder=5, solid_capstyle="round")
    for p in (p0, p1):
        ax.add_patch(opaque(Circle(p, 0.045, fc="white", ec=INK, lw=1.0, zorder=6)))
    # the force on each end of the pushrod, the hinge moment and the torque of the servo
    yf = p0[1] + 0.17
    kind_arrow(ax, (p0[0] + 0.14, yf), (p0[0] + 0.60, yf), "force")
    kind_arrow(ax, (p1[0] - 0.14, yf), (p1[0] - 0.60, yf), "force")
    text(ax, (p0[0] + 0.37, yf), "$F$", direction=90, dist=6, backing=False)
    text(ax, (p1[0] - 0.37, yf), "$F$", direction=90, dist=6, backing=False)
    text(ax, (0.5 * (p0[0] + p1[0]), p0[1]), "pushrod", direction=90, dist=5, fs=FS_SMALL, backing=False)
    moment_arrow(ax, (xh, yh), 0.60, 283, 346, label="hinge\nmoment, $H$", label_at=322, dist=4, fs=FS_SMALL)
    moment_arrow(ax, sv["shaft"], 0.34, 62, 4, label="servo torque", label_at=38, dist=7, fs=FS_SMALL)
    # the two radii: each from its axis to its hole
    xd = xs - 0.40
    dimension(ax, (xd, ys), (xd, ys + rs), "$r_s$", label_side=1, extension=False)
    for y in (ys, ys + rs):
        ax.plot([xd - 0.06, xs - 0.14], [y, y], color=INK, lw=0.7, zorder=2)
    xe = xh + Ls + 0.22
    ax.plot([xh + pt(ax, 3.2), xe + 0.06], [yh, yh], color=INK, lw=LW_FINE, ls=(0, (9, 3, 2, 3)), zorder=3.5)
    ax.plot([xh + 0.11, xe + 0.06], [hole[1], hole[1]], color=INK, lw=0.7, zorder=2)
    dimension(ax, (xe, yh), (xe, hole[1]), "$r_h$", label_side=-1, extension=False)
    text(ax, (sv["x0"] + 0.40 * 1.40, sv["bottom"] + 0.30), "servo", fs=FS_LABEL, backing=False)
    text(ax, (xs - 0.10, ys + rs + 0.20), "servo arm", direction=180, dist=3, fs=FS_SMALL, backing=False)
    y_lab = yh + 0.93                            # the label starts at the rear edge of the control horn at this height
    x_edge = xb + (xh + 0.065 - xb) * (y_lab - top_(xb)) / (hole[1] + 0.10 - top_(xb))
    text(ax, (x_edge, y_lab), "control horn", direction=0, dist=4, fs=FS_SMALL, backing=False)
    text(ax, (xh + 0.92, yh + 0.36), "control\nsurface", fs=FS_SMALL, backing=False)
    text(ax, (xh - 0.5 * Lf - 0.05, yh - t), "wing or tail", direction=-90, dist=5, fs=FS_SMALL, backing=False)
    vlabel(ax, (xh, yh - pt(ax, 3.2)), "hinge line", yh - t - 0.62)
    close_to(rh / rs, SURFACES["Elevator"]["r_h"] / SURFACES["Elevator"]["r_s"], 1e-9,
             "the control horn is drawn with the linkage ratio of the elevator of the example")
    close_to(p0[1], p1[1], 1e-9, "the pushrod is square to the servo arm and to the control horn")
    close_to(hole[0], xh, 1e-9, "the hole of the control horn is on the line through the hinge, square to the surface")
    assert xa > xh, "the control horn stands on the surface only"
    trim_canvas(fig)
    save_figure(fig, "p72-linkage")


def servo_voltage():
    """Torque of the two servos of the example against the supply voltage."""
    v = _printed()
    fig, ax = data_axes(6.5, 3.5)
    fig.subplots_adjust(left=0.105, right=0.975, bottom=0.16, top=0.96)
    ax.set_xlim(4.5, 6.3); ax.set_ylim(0.0, 60.0)
    ax.set_xticks(np.arange(4.6, 6.21, 0.2))
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: f"{t:.1f}"))
    ax.set_xlabel("Supply voltage, V")
    ax.set_ylabel("Stall torque, N·cm")
    Vr = RAIL["servo_V"]
    ax.plot([Vr, Vr], [0.0, 60.0], zorder=2, **line_kw("boundary"))
    text(ax, (Vr, 4.0), f"servo rail, {v['rail-V']} V", direction=0, dist=6, fs=FS_SMALL, color=text_color("boundary"))
    for sv, k in ((SERVO_LARGE, "large"), (SERVO_SMALL, "small")):
        mk = PLAIN[k]["marker"]
        T = [t * X.G0 for t in sv["T"]]
        ax.plot(SERVO_V, T, zorder=4, **plain_kw(k))
        ax.plot(SERVO_V, T, mk, ms=MS_POINT, color=STEEL, zorder=8, ls="none")
        Tr = X.servo_torque(sv, Vr)
        ax.plot([Vr], [Tr], mk, ms=MS_POINT + 1, mfc="white", mec=STEEL, mew=1.6, zorder=9)
        text(ax, (SERVO_V[0], T[0]), v[f"{k}-T-lo-Ncm"], direction=180, dist=8, fs=FS_SMALL)
        text(ax, (SERVO_V[1], T[1]), v[f"{k}-T-hi-Ncm"], direction=0, dist=8, fs=FS_SMALL)
        text(ax, (Vr, Tr), f"{v[f'{k}-T-rail']}: {v[f'{k}-drop']}% less than at {v['V-hi']} V", direction=-90, dist=9,
             fs=FS_SMALL, ha="left", offset=(5, 0))
        text(ax, (5.62, np.interp(5.62, SERVO_V, T)), f"{k} servo", direction=90, dist=7, fs=FS_SMALL, color=STEEL)
        close_to(Tr, num(v[f"{k}-T-rail"]), 0.06, "the open marker is at the printed torque")
    assert X.servo_torque(SERVO_SMALL, Vr) < SERVO_SMALL["T"][1] * X.G0, "the rail value is below the 6.0 V value"
    save_figure(fig, "p72-servo-voltage")


def torque_speed():
    """Torque each servo must give against the airspeed, and the torque it has at the rail voltage."""
    v = _printed()
    V = np.linspace(V_AXIS[0], V_AXIS[1], 161)
    fig, ax = data_axes(6.5, 4.5)
    fig.subplots_adjust(left=0.105, right=0.975, bottom=0.125, top=0.97)
    ax.set_xlim(*V_AXIS); ax.set_ylim(0.0, 75.0)
    ax.set_xticks(np.arange(V_AXIS[0], V_AXIS[1] + 0.1, 5.0))
    ax.set_xlabel("Airspeed, m/s")
    ax.set_ylabel("Torque at the servo, N·cm")
    Vm = PROP["V_max"]
    ax.plot([Vm, Vm], [0.0, 75.0], zorder=2, **line_kw("boundary"))
    text(ax, (Vm, 70.0), f"maximum level\nspeed, {v['V_max']} m/s", direction=180, dist=6, fs=FS_SMALL,
         color=text_color("boundary"))
    # the torque the two servos have: not control surfaces, so steel gray
    users = {"small": [], "large": []}
    for name in SURF:
        users[SERVO_NAME[id(SURFACES[name]["servo"])]].append(name.lower())
    for sv, k in ((SERVO_SMALL, "small"), (SERVO_LARGE, "large")):
        T = X.servo_torque(sv, RAIL["servo_V"])
        ax.plot(V_AXIS, [T, T], zorder=3, **plain_kw(k))
        if k == "large":                      # on the left, above its line; the small servo on the right, below its line
            text(ax, (V_AXIS[0], T), f"{k} servo at {v['rail-V']} V,\n{v[f'{k}-T-rail']} N·cm: {', '.join(users[k])}",
                 direction=90, dist=4, fs=FS_SMALL, color=STEEL, ha="left", offset=(6, 0), backing=False)
        else:
            text(ax, (V_AXIS[1], T), f"{k} servo at {v['rail-V']} V,\n{v[f'{k}-T-rail']} N·cm:\n{', '.join(users[k])}",
                 direction=-90, dist=9, fs=FS_SMALL, color=STEEL, ha="right", offset=(-4, 0), backing=False)
    curves = {}
    side_ = {"Rudder": (150, 10), "Elevator": (172, 24), "Aileron": (-35, 11)}
    for name in ("Rudder", "Elevator", "Aileron"):
        role, mk = SURFACE_ROLE[name], SURFACE_MARK[name]
        G = SURFACES[name]["r_h"] / SURFACES[name]["r_s"]
        T = np.array([_required(name, x, G) for x in V])
        curves[name] = T
        col = line_kw(role)["color"]
        ax.plot(V, T, zorder=4 + role, **line_kw(role))
        Tm = _required(name, Vm, G)
        ax.plot([Vm], [Tm], mk, ms=MS_POINT + 1, color=col, zorder=9)
        text(ax, (Vm, Tm), v[f"Treq-{KEY[name]}"], direction=side_[name][0], dist=side_[name][1], fs=FS_SMALL,
             color=text_color(role))
        Tav = X.servo_torque(SURFACES[name]["servo"], RAIL["servo_V"])
        Vo = _speed_out(name, G, Tav)
        ax.plot([Vo], [Tav], mk, ms=MS_POINT + 1, mfc="white", mec=col, mew=1.6, zorder=9)
        close_to(Vo, num(v[f"Vout-{KEY[name]}"]), 0.06, f"the open marker of the {name} is at the printed speed")
        close_to(Tm, num(v[f"Treq-{KEY[name]}"]), 0.012, f"the torque of the {name} at the maximum speed", rel=True)
        assert V_AXIS[0] < Vm < Vo < V_AXIS[1], "both markers of the curve are inside the axis"
    label_curve(ax, V, curves["Rudder"], 44.0, "rudder", 2, offset=(-26, 8), fs=FS_SMALL)
    label_curve(ax, V, curves["Elevator"], 43.0, "elevator", 1, offset=(-28, 13), fs=FS_SMALL)
    label_curve(ax, V, curves["Aileron"], 28.0, "aileron", 0, offset=(14, -12), fs=FS_SMALL)
    k = int(np.argmin(abs(V - Vm)))
    assert curves["Rudder"][k] > curves["Elevator"][k] > curves["Aileron"][k], "the order of the curves at the maximum speed"
    for name in SURF:
        assert np.all(np.diff(curves[name], 2) > -1e-9), f"the curve of the {name} has no corner on the axis"
    save_figure(fig, "p72-torque-speed")


def make_all():
    hinge_geometry()
    hinge_coefficients()
    linkage()
    servo_voltage()
    torque_speed()


# ===================================================================== printed values
E_NARROW, E_WIDE = 0.15, 0.35                # chord fractions of the two other ailerons


def _narrow_wide():
    """Three ailerons of the same roll control power that end at the same station near the tip: the chord
    fraction is chosen, the inboard end moves until tau times the integral of c y dy is the one of
    the example, and the hinge moment follows at the maximum level speed."""
    from chapter_5.example import tau, aileron_integral, chord
    v, half = {}, N5("b") / 2.0
    y1, y2 = (f * half for f in GEO["y_a"])
    power = tau(GEO["ca_c"]) * aileron_integral(y1, y2)
    out = {}
    for name, E in (("narrow", E_NARROW), ("now", GEO["ca_c"]), ("wide", E_WIDE)):
        lo, hi = 0.0, y2
        for _ in range(60):
            m = 0.5 * (lo + hi)
            lo, hi = (m, hi) if tau(E) * aileron_integral(m, y2) > power else (lo, m)
        span, cf = y2 - lo, E * float(chord(0.5 * (lo + y2)))
        c0 = X.ch_camber(E, lambda x: X._mean_line_slope(x, X.M_CAMBER, X.CAMBER_AT))
        geo = dict(Aileron=dict(E=E, span=span, cf=cf, lim=(-GEO["da"], GEO["da"]), c0=c0))
        H = 100.0 * X.hinge_moment("Aileron", PROP["V_max"], geo)[0]
        out[name] = H
        v[f"nw-E-{name}"] = fmt_dec(E, 2)
        v[f"nw-tau-{name}"] = fmt_dec(tau(E), 2)
        v[f"nw-b-{name}"] = fmt_dec(span, 2)
        v[f"nw-c-{name}"] = fmt_dec(1000.0 * cf, 0)
        v[f"nw-H-{name}"] = fmt_dec(H, 1)
    v["nw-ratio-narrow"] = fmt_dec(out["narrow"] / out["now"], 2)
    v["nw-ratio-wide"] = fmt_dec(out["wide"] / out["now"], 1)
    return v


def values():
    """Every number page 7.2 prints."""
    v = {**_printed(), **_narrow_wide()}
    skip = {"d-rad-r", "alpha-rad-r", "alpha-r", "cf-a", "cf-r", "rate-a", "rate-e", "rate-r",
            "Vout-min", "Vout-ratio-min", "H-ratio-r-a", "cf-ratio-r-a", "CL",
            "turn-a", "turn-e", "turn-r"}                                                        # computed, not printed
    for k, val in v.items():
        if k not in skip:
            record(TAG, k, val)
    if os.environ.get("TABLES"):
        for e in E_TABLE:
            print(f"| {v[f'tab-E-{e:.2f}']} | {v[f'tab-Chd-{e:.2f}']} | {v[f'tab-Cha-{e:.2f}']} |")
        for name in SURF:
            k = KEY[name]
            print(name, {key: val for key, val in v.items() if key.endswith(f"-{k}")})
        print({key: val for key, val in v.items() if not key.endswith(("-a", "-e", "-r"))})

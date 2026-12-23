"""Figures and values of 8.3 Landing gear placement and sizing (notes/chapter-8/landing-gear.md).

Seven figures: the two gear layouts (a schematic, the example aircraft drawn both ways), the
example from the side with the tip-back and tail-down angles, the overturn angle in plan and
seen along the tip-over axis, the free body at takeoff rotation, the window of main wheel
stations allowed by three criteria, a main leg seen from behind, and the landing load factor
and the margin of the main leg against the sink rate. The numbers are the placement criteria,
the rotation speed, the landing load factor and the struts of the example, from
chapter_8/example.py.
"""
import math
import os

import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle
from matplotlib.transforms import Affine2D

from chapter_8.style import *
from chapter_8 import example as X
from chapter_8.example import GEAR, MAT, VN, num
from chapter_2.example import EX
from chapter_2.drawing2 import cg_mark, ground
from chapter_5.example import GEO, N as N5
from chapter_7.drawing7 import side, wing_root_side, FIN_STUB, LW as LW_SIDE
from diagrams import ARROW_KIND
from figkit import HEAD

TAG = "p83"
LOAD = ("Loaded", "Without payload")
KEY = {"Loaded": "on", "Without payload": "off"}
XM_AXIS = (0.36, 0.45)          # m, main wheel stations of the trade figure
VS_AXIS = (0.2, 1.2)            # m/s, sink rates of the sink-rate figure
G0 = EX["g"]


def _ang(x, nd=1):
    return fmt_dec(x, nd)


def _atan(a, b):
    return math.degrees(math.atan(a / b))


def _tipback_floor(x_m):
    """The tip-back floor at main station x_m: the larger of the fixed floor and tail-down plus 2 degrees."""
    c = X.criteria(x_m=x_m)
    return max(GEAR["tipback_min"], c["alpha_td"] + GEAR["td_margin"])


def _bisect(f, lo, hi, n=60):
    """The root of f between lo and hi (f changes sign once)."""
    flo = f(lo)
    for _ in range(n):
        mid = 0.5 * (lo + hi)
        if (f(mid) > 0.0) == (flo > 0.0):
            lo, flo = mid, f(mid)
        else:
            hi = mid
    return 0.5 * (lo + hi)


def window():
    """The main wheel stations allowed by tip-back (camera removed), the nose load band (camera on
    board) and the rotation speed (camera on board): (x_min, x_nose, x_rot)."""
    x_min = _bisect(lambda x: X.criteria(x_m=x)["Without payload"]["tipback"] - _tipback_floor(x), 0.36, 0.42)
    x_nose = _bisect(lambda x: X.criteria(x_m=x)["Loaded"]["nose"] - GEAR["nose_band"][1], 0.38, 0.45)
    x_rot = X.gear()["x_m_max"]
    return x_min, x_nose, x_rot


def _sink_zero(d):
    """Sink rate at which the main leg of wire diameter d reaches zero margin."""
    return _bisect(lambda s: X.strut(d, sink=s)["ms"], 0.05, 2.0)


def nose_axle_drop(F):
    """Vertical deflection of the nose axle under the vertical load F: the rake bends the wire."""
    sec = X.tube(X.WIRE_D * 1000.0, 0.0)
    EI = MAT["music wire"]["E"] * sec["I"]
    e = GEAR["rake"]
    return F * e * e * X.NOSE_H / EI


def _printed():
    """Every number page 8.3 prints, formatted from the exact values of chapter_8/example.py.
    The page's worked steps print their operands with enough digits to reproduce each result
    (check_chains.py checks them)."""
    v = {}
    g = X.gear()
    mp = X.mass_properties()
    crit = g["crit"]
    # ---------------------------------------------------------------- geometry of the gear
    v["r-fus"] = fmt_dec(X.RF, 3)
    v["wheel-d"] = fmt_dec(1000.0 * X.WHEEL_D, 0)
    v["r-t"] = fmt_dec(1000.0 * X.WHEEL_D / 2.0, 0)
    v["r-t-m"] = fmt_dec(X.WHEEL_D / 2.0, 3)
    v["nose-h"] = fmt_dec(1000.0 * X.NOSE_H, 0)
    v["main-h"] = fmt_dec(1000.0 * g["leg"]["h"], 0)
    close_to(g["leg"]["h"], X.MAIN_H, 1e-12, "the main leg drawn on page 5.2 is the one sized here")
    v["z-axle"] = fmt_dec(-(X.Z_GROUND + X.WHEEL_D / 2.0), 3)
    v["z-ground"] = fmt_dec(-X.Z_GROUND, 3)
    v["z-root"] = fmt_dec(-GEAR["z_root_m"], 3)
    v["x-n"] = fmt_dec(GEAR["x_n"], 3)
    v["x-m"] = fmt_dec(GEAR["x_m"], 3)
    v["track"] = fmt_dec(GEAR["track"], 2)
    v["half-track"] = fmt_dec(GEAR["track"] / 2.0, 3)
    v["base"] = fmt_dec(GEAR["x_m"] - GEAR["x_n"], 3)
    v["rake"] = fmt_dec(1000.0 * GEAR["rake"], 0)
    v["wire"] = fmt_dec(1000.0 * X.WIRE_D, 0)
    # ---------------------------------------------------------------- the two loadings
    for name in LOAD:
        k = KEY[name]
        c = crit[name]
        v[f"x-cg-{k}"] = fmt_dec(c["x"], 5)
        v[f"z-cg-{k}"] = fmt_dec(mp[name]["cg"][2], 5)
        v[f"h-cg-{k}"] = fmt_dec(c["h"], 5)
        v[f"h-cg-{k}-3"] = fmt_dec(c["h"], 3)
        v[f"x-cg-{k}-3"] = fmt_dec(c["x"], 3)
        v[f"mass-{k}"] = fmt_dec(mp[name]["M"], 3)
        v[f"W-{k}"] = fmt_dec(mp[name]["W"], 2)
        v[f"tb-{k}"] = _ang(c["tipback"])
        v[f"tb-arm-{k}"] = fmt_dec(GEAR["x_m"] - c["x"], 5)
        v[f"cg-n-{k}"] = fmt_dec(c["x"] - GEAR["x_n"], 5)
        v[f"nose-{k}"] = fmt_dec(c["nose"], 3)
        v[f"nose-pct-{k}"] = fmt_dec(100.0 * c["nose"], 1)
        v[f"d-{k}"] = fmt_dec(c["d"], 4)
        v[f"phi-{k}"] = _ang(c["overturn"])
        assert c["overturn"] < GEAR["overturn_max"], "the overturn angle passes"
    v["axis-len"] = fmt_dec(math.hypot(GEAR["x_m"] - GEAR["x_n"], GEAR["track"] / 2.0), 4)
    # tail-down
    v["tail-x"] = fmt_dec(GEAR["tail_x"], 3)
    v["tail-h"] = fmt_dec(crit["tail_h"], 3)
    v["tail-arm"] = fmt_dec(GEAR["tail_x"] - GEAR["x_m"], 3)
    v["td"] = _ang(crit["alpha_td"], 2)                  # two decimals: one decimal reads as an unrelated published value
    v["td-plus"] = _ang(crit["alpha_td"] + GEAR["td_margin"], 2)
    v["td-margin"] = fmt_dec(GEAR["td_margin"], 0)
    v["tb-min"] = fmt_dec(GEAR["tipback_min"], 0)
    v["phi-max"] = fmt_dec(GEAR["overturn_max"], 0)
    v["band-lo"], v["band-hi"] = fmt_dec(100.0 * GEAR["nose_band"][0], 0), fmt_dec(100.0 * GEAR["nose_band"][1], 0)
    assert crit["Without payload"]["tipback"] < crit["Loaded"]["tipback"], "the camera removed, the aft CG, governs tip-back"
    assert crit["Without payload"]["tipback"] >= crit["alpha_td"] + GEAR["td_margin"], "tip-back clears tail-down plus 2"
    # the 15 percent guideline is out of reach: 15 degrees of tip-back alone puts the mains this far behind the aft CG
    v["gl-lo"], v["gl-hi"] = "8", "15"
    arm15 = crit["Without payload"]["h"] * math.tan(math.radians(GEAR["tipback_min"]))
    v["gl-arm"] = fmt_dec(arm15, 4)
    x15 = crit["Without payload"]["x"] + arm15                 # the main wheel station of 15 degrees of tip-back
    b15 = x15 - GEAR["x_n"]                                    # and the wheelbase there
    v["gl-xm"], v["gl-base"] = fmt_dec(x15, 3), fmt_dec(b15, 3)
    v["gl-pct"] = fmt_dec(100.0 * arm15 / b15, 1)
    v["gl-frac"] = fmt_dec(arm15 / b15, 3)
    close_to(X.criteria(x_m=x15)["Without payload"]["tipback"], GEAR["tipback_min"], 1e-9, "15 degrees at x15")
    close_to(X.criteria(x_m=x15)["Without payload"]["nose"], arm15 / b15, 1e-12, "the nose share at x15")
    assert arm15 / b15 > 0.15, "the guideline is out of reach on the example"
    # overturn: the camera on board, the forward and lower center of gravity, governs; the narrowest track that passes
    assert crit["Loaded"]["overturn"] > crit["Without payload"]["overturn"], "the camera on board governs overturn"
    tmin = _bisect(lambda t: X.criteria(track=t)["Loaded"]["overturn"] - GEAR["overturn_max"], 0.25, 0.60)
    assert tmin > _bisect(lambda t: X.criteria(track=t)["Without payload"]["overturn"] - GEAR["overturn_max"], 0.25, 0.60)
    v["track-min"] = fmt_dec(tmin, 3)
    v["track-spare"] = fmt_dec(1000.0 * (GEAR["track"] - tmin), 0)
    assert 0.0 < GEAR["track"] - tmin < 0.02, "the track passes, by no more than about a centimeter"
    # ---------------------------------------------------------------- takeoff rotation
    P = g["VR_parts"]
    t = P["terms"]
    Mo = mp["Loaded"]["M"]
    Nr = mp["Loaded"]["W"] - P["Lw"] - P["Lt"]
    v["VR"] = fmt_dec(g["VR"], 2)
    v["VTO"] = fmt_dec(X.V_TO, 1)
    v["q-R"] = fmt_dec(P["q"], 2)
    v["CLG"] = fmt_dec(EX["CLG"], 1)
    v["CLt-up"] = fmt_dec(GEO["CLt_up"], 2, minus="−")
    v["Cm0"] = fmt_dec(X.CM0, 2, minus="−")
    v["mu"] = fmt_dec(EX["mu"], 2)
    v["Lw-R"] = fmt_dec(P["Lw"], 2)
    v["Lt-R"] = fmt_dec(P["Lt"], 3, minus="−")
    v["T-R"] = fmt_dec(P["T"], 2)
    v["Dma-R"] = fmt_dec(P["D"] + P["a"] * Mo, 2)
    v["D-R"] = fmt_dec(P["D"], 2)
    v["ma-R"] = fmt_dec(P["a"] * Mo, 2)
    v["N-R"] = fmt_dec(Nr, 1)
    v["muN-R"] = fmt_dec(EX["mu"] * Nr, 2)
    v["h-T"] = fmt_dec(P["h_T"], 3)
    v["S"], v["mac"], v["St"] = fmt_dec(X.S, 3), fmt_dec(X.MAC, 3), fmt_dec(X.ST, 4)
    v["m-net"] = fmt_dec(abs(sum(t.values())), 3)
    v["x-ac"] = fmt_dec(X.X_AC, 3)
    v["x-t"] = fmt_dec(X.X_T, 3)
    v["arm-L"] = fmt_dec(GEAR["x_m"] - X.X_AC, 3)
    v["arm-T"] = fmt_dec(X.X_T - GEAR["x_m"], 3)
    names = dict(weight="m-W", lift="m-L", pitching="m-Mac", tail="m-tail", thrust="m-T", inertia="m-I")
    for key, k in names.items():
        v[k] = fmt_dec(t[key], 3, minus="−")
    assert abs(sum(t.values())) < 5e-4, "the net moment is zero at the rotation speed"
    v["m-TI"] = fmt_dec(t["thrust"] + t["inertia"], 2, minus="−")
    v["Mac-share"] = fmt_dec(100.0 * abs(t["pitching"]) / abs(t["weight"]), 0)
    # the window of main wheel stations
    x_min, x_nose, x_rot = window()
    v["xm-min"], v["xm-nose"], v["xm-max"] = fmt_dec(x_min, 3), fmt_dec(x_nose, 3), fmt_dec(x_rot, 3)
    v["window"] = fmt_dec(1000.0 * (x_nose - x_min), 0)
    assert x_min < GEAR["x_m"] < x_nose < x_rot, "the installed mains sit inside the window, and the nose band closes it first"
    # ---------------------------------------------------------------- clearances
    v["x-prop"] = fmt_dec(GEAR["x_prop"], 3, minus="−")
    v["c-prop"] = fmt_dec(GEAR["c_prop"], 3)
    v["x-n-min"] = fmt_dec(g["x_n_min"], 3)
    v["prop-D"] = fmt_dec(1000.0 * 2.0 * X.R_PROP, 0)
    v["R-prop"] = fmt_dec(1000.0 * X.R_PROP, 1)
    v["z-ground-mm"] = fmt_dec(-1000.0 * X.Z_GROUND, 0)
    v["prop-clear"] = fmt_dec(1000.0 * g["prop_clear"], 1)
    v["prop-clear-min"] = fmt_dec(1000.0 * GEAR["prop_clear_min"], 0)
    v["nose-drop"] = fmt_dec(1000.0 * nose_axle_drop(g["F_nose"]), 1)
    v["grass-cm"] = fmt_dec(RFP["grass_max_cm"], 0)
    assert g["prop_clear"] < RFP["grass_max_cm"] / 100.0, "in the soft field's tallest grass the tip is in the grass"
    # N4: the static sag of the legs, camera on board, which tilts the ground frame (neglected)
    c_on = crit["Loaded"]
    sag_m = mp["Loaded"]["W"] * (1.0 - c_on["nose"]) / GEAR["legs"] / g["sel"]["k"]
    sag_n = nose_axle_drop(mp["Loaded"]["W"] * c_on["nose"])
    v["sag"] = fmt_dec(1000.0 * sag_m, 1)
    v["sag-deg"] = fmt_dec(math.degrees(math.atan((sag_m - sag_n) / (GEAR["x_m"] - GEAR["x_n"]))), 2)
    assert 0.0 < sag_n < sag_m, "the mains sag more than the nose: the aircraft tilts nose-up"
    assert nose_axle_drop(g["F_nose"]) < 0.001, "the nose leg barely deflects"
    # ---------------------------------------------------------------- landing load factor
    sel = g["sel"]
    leg = g["leg"]
    v["sink"] = fmt_dec(GEAR["sink"], 1)
    v["g"] = fmt_dec(G0, 2)
    v["legs"] = fmt_dec(GEAR["legs"], 0)
    v["E-wire"] = fmt_dec(MAT["music wire"]["E"] / 1e9, 0)
    v["sig-wire"] = fmt(MAT["music wire"]["sig"] / 1e6, 4)
    v["a-y"] = fmt_dec(1000.0 * leg["a_y"], 1)
    v["ell"] = fmt_dec(1000.0 * leg["ell"], 1)
    v["y-root"] = fmt_dec(1000.0 * X.Y_ROOT_M, 1)
    v["EI"] = fmt_dec(sel["EI"], 3)                                          # N m^2
    v["k"] = fmt(sel["k"], 4)                                                # N/m
    v["k-simple"] = fmt(sel["k_simple"], 4)
    v["k-ratio"] = fmt_dec((leg["ell"] / leg["a_y"]) ** 2, 2)
    v["root"] = fmt_dec(math.sqrt(GEAR["legs"] * sel["k"] / Mo), 2)
    v["nL"] = fmt_dec(sel["nL"], 3)
    nL1 = 1.0 + GEAR["sink"] / G0 * math.sqrt(GEAR["legs"] * sel["k_simple"] / Mo)
    v["nL-simple"] = fmt_dec(nL1, 2)
    v["nL-low-pct"] = fmt_dec(100.0 * (1.0 - nL1 / sel["nL"]), 0)
    # the ground reaction F of the legs (springs of total stiffness K) at the end of the stroke, from the energy
    # balance 1/2 m V^2 + (W - L) delta = 1/2 K delta^2 with the wing lift L constant through the touchdown
    Wt = mp["Loaded"]["W"]
    KmV2 = GEAR["legs"] * sel["k"] * Mo * GEAR["sink"] ** 2
    react = lambda L: (Wt - L) + math.sqrt((Wt - L) ** 2 + KmV2)          # noqa: E731
    close_to(1.0 + react(Wt) / Wt, sel["nL"], 1e-12, "lift = W gives the page's n_L")
    R23, R0 = react(2.0 * Wt / 3.0) / Wt, react(0.0) / Wt
    v["R-23"] = fmt_dec(R23, 2)                                  # the rules' largest lift, two thirds of W
    v["nL-23"] = fmt_dec(2.0 / 3.0 + R23, 3)                     # and its inertia load factor
    v["R-nolift"] = fmt_dec(R0, 2)
    v["nolift-pct"] = fmt_dec(100.0 * (1.0 - sel["nL"] / R0), 0)
    assert R23 < sel["nL"] < R0, "n_L W is conservative against the rules, low against a landing with no lift"
    # without the camera the aircraft lands at a larger n_L but with a smaller reaction, on every leg
    lt = X.strut(sel["d"], W_N=mp["Without payload"]["W"])
    R_np = GEAR["legs"] * lt["Fv"]
    close_to(R_np, lt["nL"] * mp["Without payload"]["W"], 1e-9, "the reaction is n_L W")
    assert lt["nL"] > sel["nL"] and R_np < g["R"] and lt["ms"] > sel["ms"], "the camera on board governs the main legs"
    assert R_np * crit["Without payload"]["nose"] < g["F_nose"], "and the nose leg"
    v["nL-np"] = fmt_dec(lt["nL"], 3)
    v["R-np"] = fmt_dec(R_np, 1)
    # reactions
    v["R"] = fmt_dec(g["R"], 1)
    v["F-main"], v["F-nose"] = fmt_dec(g["F_main"], 1), fmt_dec(g["F_nose"], 1)
    v["F-nose-2"] = fmt_dec(g["F_nose"], 2)
    v["Fv"] = fmt_dec(sel["Fv"], 2)
    close_to(sel["Fv"], g["R"] / 2.0, 1e-9, "the vertical load on one main wheel, nose wheel clear")
    v["drag-pct"] = fmt_dec(100.0 * GEAR["drag"], 0)
    v["Fd"] = fmt_dec(sel["Fd"], 2)
    v["M-vert"] = fmt_dec(sel["M_vert"], 4)                 # four decimals, so that the root sum rounds to M-root
    v["M-drag"] = fmt_dec(sel["Fd"] * leg["ell"], 4)
    v["M-root"] = fmt_dec(sel["M"], 3)
    v["Z-wire"] = fmt_dec(sel["sec"]["Z"] * 1e9, 2)                        # mm^3
    v["sig"] = fmt(sel["sig"] / 1e6, 4)
    v["FS"] = fmt_dec(VN["FS"], 1)
    v["ms"] = fmt_dec(sel["ms"], 3)
    v["ms-2"] = fmt_dec(sel["ms"], 2)
    v["delta"] = fmt_dec(1000.0 * sel["delta"], 2)
    v["delta-m"] = fmt_dec(sel["delta"], 4)
    v["delta-pct"] = fmt_dec(100.0 * sel["defl_share"], 1)
    v["defl-pct"] = fmt_dec(100.0 * GEAR["defl_share"], 0)
    v["defl-lim"] = fmt_dec(GEAR["defl_share"] * 1000.0 * leg["h"], 0)
    # the three candidates
    for r in g["rows"]:
        d = r["d"]
        v[f"c-k-{d}"] = fmt(r["k"], 4)
        v[f"c-nL-{d}"] = fmt_dec(r["nL"], 3)
        v[f"c-sig-{d}"] = fmt(r["sig"] / 1e6, 4)
        v[f"c-ms-{d}"] = fmt_dec(r["ms"], 3, minus="−")
        v[f"c-delta-{d}"] = fmt_dec(1000.0 * r["delta"], 2)
        v[f"c-mass-{d}"] = fmt_dec(r["mass_leg_g"], 1)
        v[f"c-zero-{d}"] = fmt_dec(_sink_zero(d), 2)
    assert v["c-k-5"] == v["k"] and v["c-nL-5"] == v["nL"] and v["c-ms-5"] == v["ms"], "table and text agree"
    v["sink-zero-pct"] = fmt_dec(100.0 * (_sink_zero(5) / GEAR["sink"] - 1.0), 0)
    # the nose leg
    sec = X.tube(X.WIRE_D * 1000.0, 0.0)
    v["A-wire"] = fmt_dec(sec["A"] * 1e6, 2)
    v["Fd-nose"] = fmt_dec(g["Fd_nose"], 2)
    close_to(g["Fd_nose"], GEAR["drag"] * g["F_nose"], 1e-12, "a quarter of the nose wheel load")
    v["M-nose-rake"], v["M-nose-drag"] = fmt_dec(g["M_nose_rake"], 3), fmt_dec(g["M_nose_drag"], 3)
    v["sig-nose"] = fmt_dec(g["sig_nose"] / 1e6, 1)
    v["ms-nose"] = fmt_dec(g["ms_nose"], 2)
    chain = VN["FS"] * ((num(v["F-nose-2"]) * num(v["rake"]) + num(v["Fd-nose"]) * num(v["nose-h"])) / num(v["Z-wire"])
                        + num(v["F-nose-2"]) / num(v["A-wire"]))
    assert fmt_dec(chain, 1) == v["sig-nose"], "the nose leg's worked step"
    assert fmt_dec(MAT["music wire"]["sig"] / 1e6 / num(v["sig-nose"]) - 1.0, 2) == v["ms-nose"]
    assert g["M_nose_drag"] > g["M_nose_rake"], "the drag bends the nose leg more than the rake"
    v["Pcr"] = fmt(g["P_cr"], 3)
    v["ms-euler"] = fmt_dec(g["ms_euler"], 1)
    # wheels
    v["wheel-g"] = fmt_dec(GEAR["wheel_g"], 0)
    nose_g, main_g = (r["m"] for r in X.mass_table() if r["name"] in ("Nose gear", "Main gear"))
    v["gear-g"] = fmt_dec(nose_g + main_g, 0)
    v["wheels-pct"] = fmt_dec(100.0 * 3.0 * GEAR["wheel_g"] / (nose_g + main_g), 0)
    # published numbers the page quotes: 14 CFR 23.473 and the tail-dragger guidelines
    FT = 0.3048
    v["far-v-lo"], v["far-v-hi"] = "7", "10"
    v["far-v-lo-ms"], v["far-v-hi-ms"] = fmt_dec(7 * FT, 1), fmt_dec(10 * FT, 1)
    v["far-n-min"] = "2.67"
    v["tf-lo"], v["tf-hi"] = "16", "25"
    v["tw-hi"] = "15"
    v["to-margin"] = "5"
    # the invented tail-dragger of the schematic of the two layouts
    v["td-xm"] = fmt_dec(TD["x_m"], 3)
    # axis numbers the alt texts print
    v["alt-vs-lo"], v["alt-vs-hi"] = fmt_dec(VS_AXIS[0], 1), fmt_dec(VS_AXIS[1], 1)
    v["alt-xm-lo"], v["alt-xm-hi"] = fmt_dec(XM_AXIS[0], 2), fmt_dec(XM_AXIS[1], 2)
    return v


# ================================================================================ figures
def vlabel(ax, xy, s, y, fs=None, ha="center", gap=3.0, shift=0.0, zorder=9.0, **kw):
    """A name on a vertical leader: a thin line from xy straight up or down to height y, the text beyond its end."""
    up = y > xy[1]
    ax.plot([xy[0], xy[0]], [xy[1], y], color=INK, lw=0.7, zorder=zorder, solid_capstyle="butt")
    return text(ax, (xy[0], y), s, direction=90.0 if up else -90.0, dist=gap, offset=(shift, 0.0), fs=fs or FS_SMALL,
                ha=ha, backing=False, zorder=zorder + 1, **kw)


def _nose_bottom(x):
    """z of the underside of the rounded nose at station x (the nose is a half circle of radius R_F)."""
    r = X.RF
    return -math.sqrt(max(r * r - (r - x) ** 2, 0.0)) if x < r else -r


def draw_gear(ax, x_n=None, x_m=None, lw=1.6, zorder=3.5, nose=True):
    """The tricycle gear of the example from the left side: the nose leg with its trailing axle,
    one main leg (the two lie in one plane across the aircraft), the wheels. Returns the contacts."""
    x_n = GEAR["x_n"] if x_n is None else x_n
    x_m = GEAR["x_m"] if x_m is None else x_m
    r_t = X.WHEEL_D / 2.0
    z_ax = X.Z_GROUND + r_t
    out = {}
    if nose:
        xs = x_n - GEAR["rake"]
        ax.plot([xs, xs, x_n], [_nose_bottom(xs), z_ax, z_ax], color=INK, lw=lw, zorder=zorder, solid_capstyle="butt",
                solid_joinstyle="miter")
        ax.add_patch(opaque(Circle((x_n, z_ax), r_t, fc=PART_FILL, ec=INK, lw=1.2, zorder=zorder + 0.2)))
        ax.add_patch(Circle((x_n, z_ax), 0.006, fc=INK, ec="none", zorder=zorder + 0.3))
        out["nose"] = (x_n, X.Z_GROUND)
    ax.plot([x_m, x_m], [GEAR["z_root_m"], z_ax], color=INK, lw=lw, zorder=zorder, solid_capstyle="butt")
    ax.add_patch(opaque(Circle((x_m, z_ax), r_t, fc=PART_FILL, ec=INK, lw=1.2, zorder=zorder + 0.2)))
    ax.add_patch(Circle((x_m, z_ax), 0.006, fc=INK, ec="none", zorder=zorder + 0.3))
    out["main"] = (x_m, X.Z_GROUND)
    return out


def head_depth(kind):
    """How far, in points, the stroked head of an arrow of `kind` reaches back from the arrow's end: matplotlib
    pulls the head's path back by the mitre of its stroke, so that the stroked point lands on the end."""
    hl, hw = HEAD[ARROW_KIND[kind]["head"]]
    h = 0.5 * ARROW_KIND[kind]["lw"]
    return hl + h / math.sin(math.atan2(hw, hl)) + h


def _seam(ax, zorder=3.35):
    """The top line of the fuselage behind the point where the wing root's upper surface drops below
    it. side() hides that line under the whole root chord, to just past the trailing edge, which
    dips below the line, so the line is drawn again there, over the wing. Returns the Line2D."""
    w = wing_root_side()
    x0 = float(w[w[:, 1] > X.RF][:, 0].max())          # the last point of the root section above the line
    i_te = int(np.argmax(w[:, 0]))
    close_to(GEO["d_f"] / 2.0, X.RF, 1e-12, "side() draws the fuselage of this radius")
    assert x0 < w[i_te, 0] and w[i_te, 1] < X.RF, "the trailing edge of the root dips below the fuselage top"
    return ax.plot([x0, float(w[i_te, 0]) + 0.002], [X.RF, X.RF], color=INK, lw=LW_SIDE, zorder=zorder,
                   solid_capstyle="butt")[0]


def _prop(ax, x=None, lw=1.26, zorder=3.6):
    """The propeller disk seen edge on, at its plane x_prop."""
    x = GEAR["x_prop"] if x is None else x
    R = X.R_PROP
    ax.add_patch(opaque(Rectangle((x - 0.003, -R), 0.006, 2.0 * R, fc=PART_FILL, ec=INK, lw=lw, zorder=zorder)))
    # the spinner and shaft between the disk and the nose
    ax.plot([x + 0.003, 0.0], [0.0, 0.0], color=INK, lw=2.0, zorder=zorder - 0.1, solid_capstyle="butt")


def _rot(p, c, deg):
    a = math.radians(deg)
    d = np.asarray(p, float) - np.asarray(c, float)
    return np.array([d[0] * math.cos(a) - d[1] * math.sin(a), d[0] * math.sin(a) + d[1] * math.cos(a)]) + c


# A tail-dragger version of the example for the schematic of the two layouts: the same body, legs
# and wheels, the mains moved ahead of the center of gravity and a tail wheel added (drawn only).
TD = dict(x_m=0.232, x_tw=0.950, tw_r=0.015, tw_leg=0.020)
# The station line of the center of gravity down to the ground, as on page 8.6 (a reference line).
CG_LINE = dict(color=INK, lw=0.8, ls=(0, (6.0, 2.0, 1.4, 2.0)), zorder=2.4)


def configurations():
    """The example drawn as a tricycle (as built) and as a tail-dragger, each standing on its wheels."""
    mp = X.mass_properties()
    xcg, zcg = mp["Without payload"]["cg"][0], mp["Without payload"]["cg"][2]
    D = 2.0 * X.R_PROP
    off = -0.60                                   # m, the tail-dragger is drawn this far below the tricycle
    xl, yl = (-0.07, 1.10), (off - 0.27, 0.27)
    fig, ax = canvas(6.5, xlim=xl, ylim=yl)
    r_t = X.WHEEL_D / 2.0
    zg = X.Z_GROUND
    # ---- the tricycle, on top: level on its three wheels
    side(ax, D, parts=("fin", "fuselage", "htail", "wing"), fin_top=X.RF + FIN_STUB)
    _seam(ax)
    _prop(ax)
    draw_gear(ax)
    ground(ax, -0.06, 1.08, zg)
    cg_mark(ax, (xcg, zcg))
    ax.plot([xcg, xcg], [zcg - pt(ax, 4.5), zg], **CG_LINE)
    text(ax, (0.44, 0.215), "Tricycle: center of gravity ahead of the main wheels", fs=FS_LABEL, backing=False)
    text(ax, (GEAR["x_n"] + r_t, zg + r_t), "nose wheel", direction=0, dist=4, fs=FS_SMALL, backing=False)
    text(ax, (GEAR["x_m"] + r_t, zg + r_t), "main wheels", direction=0, dist=4, fs=FS_SMALL, backing=False)
    text(ax, (xcg, -0.13), "center of\ngravity", direction=180, dist=5, fs=FS_SMALL, backing=False)
    # ---- the tail-dragger, below: mains ahead of the CG, sitting on the tail wheel
    n_p, n_l = len(ax.patches), len(ax.lines)
    side(ax, D, parts=("fin", "fuselage", "htail", "wing"), fin_top=X.RF + FIN_STUB)
    seam = _seam(ax)
    _prop(ax)
    draw_gear(ax, x_m=TD["x_m"], nose=False)
    # the tail wheel on a short leg under the aft fuselage
    xt, rt = TD["x_tw"], TD["tw_r"]
    zt = -X.RF - TD["tw_leg"]
    ax.plot([xt - 0.01, xt], [-X.RF, zt], color=INK, lw=1.4, zorder=3.5, solid_capstyle="butt")
    ax.add_patch(opaque(Circle((xt, zt), rt, fc=PART_FILL, ec=INK, lw=1.0, zorder=3.7)))
    # the attitude on three wheels: rotate the drawing about the main contact until the tail wheel touches
    # (nose up is clockwise on the page, with the nose to the left), then move it down by `off`
    main_c = np.array([TD["x_m"], zg])
    tail_c = np.array([xt, zt - rt])
    theta3 = _atan(tail_c[1] - main_c[1], tail_c[0] - main_c[0])        # the tail contact is above the main one
    tr = Affine2D().rotate_deg_around(main_c[0], main_c[1], -theta3).translate(0.0, off) + ax.transData
    for p in ax.patches[n_p:]:
        p.set_transform(tr)
    for ln in ax.lines[n_l:]:
        ln.set_transform(tr)
    ground(ax, -0.06, 1.08, zg + off)
    shift = np.array([0.0, off])
    cg2 = _rot((xcg, zcg), main_c, -theta3) + shift
    cg_mark(ax, cg2)
    ax.plot([cg2[0], cg2[0]], [cg2[1] - pt(ax, 4.5), zg + off], **CG_LINE)
    text(ax, (0.44, off + 0.245), "Tail-dragger: center of gravity behind the main wheels", fs=FS_LABEL, backing=False)
    mw = _rot((TD["x_m"], zg + r_t), main_c, -theta3) + shift
    text(ax, (mw[0] - r_t, mw[1]), "main wheels", direction=180, dist=4, fs=FS_SMALL, backing=False)
    tw = _rot((xt, zt), main_c, -theta3) + shift
    text(ax, (tw[0] - rt, zg + off + 0.022), "tail wheel", direction=180, dist=5, fs=FS_SMALL, backing=False)
    text(ax, (cg2[0], zg + off + 0.05), "center of\ngravity", direction=0, dist=5, fs=FS_SMALL, backing=False)
    tc = _rot(tail_c, main_c, -theta3)
    close_to(tc[1], zg, 1e-9, "the tail wheel touches the ground")
    assert seam.get_transform() is tr, "the seam of the wing root turns with the tail-dragger"
    assert xcg > TD["x_m"] and xcg < GEAR["x_m"], "the CG is behind the tail-dragger mains and ahead of the tricycle mains"
    assert 8.0 < theta3 < 14.0, "the tail-dragger sits at a three-point attitude of about 10 degrees"
    trim_canvas(fig)
    save_figure(fig, "p83-configurations")


def tipback():
    """The example from the left side, to scale, standing on its gear: the tip-back angle at the
    aft CG (camera removed), the tail-down angle and the CG height."""
    v = _printed()
    g = X.gear()
    mp = X.mass_properties()
    xcg, zcg = mp["Without payload"]["cg"][0], mp["Without payload"]["cg"][2]
    D = 2.0 * X.R_PROP
    zg = X.Z_GROUND
    fig, ax = canvas(6.8, xlim=(-0.05, 1.10), ylim=(-0.30, 0.24))
    side(ax, D, parts=("fin", "fuselage", "htail", "wing"), fin_top=X.RF + FIN_STUB)
    _seam(ax)
    _prop(ax)
    draw_gear(ax)
    xm = GEAR["x_m"]
    xh = xm + 0.22                                 # the CG height is dimensioned aft of the main wheel
    ground(ax, -0.04, 1.08, zg, clear=[(xh - 0.012, xh + 0.012)])
    gline = ax.lines[-1]
    cg_mark(ax, (xcg, zcg))
    # the main contact, the vertical through it (the main leg) and the line to the CG: the tip-back angle,
    # its arc on the leg between the wheel and the fuselage, and its name beside it, right of the leg
    mc = np.array([xm, zg])
    r_tb = 0.12
    ax.plot([xm, xcg], [zg, zcg], color=INK, lw=LW_THIN, zorder=5.5)
    tb = math.degrees(math.atan2(xm - xcg, zcg - zg))
    angle_arc(ax, mc, r_tb, 90.0, 90.0 + tb, None, color=INK, zorder=5)
    text(ax, (xm + 0.010, zg + r_tb), f"tip-back angle,\n$\\alpha_{{tb}}$ = {v['tb-off']}°", fs=FS_SMALL,
         ha="left", va="center", backing=False, zorder=12)
    assert X.Z_GROUND + X.WHEEL_D < zg + r_tb < GEAR["z_root_m"] < 0.0, "the arc is on the leg, between wheel and root"
    # the line to the lowest aft point of the fuselage: the tail-down angle
    tp = (GEAR["tail_x"], -X.RF)
    ax.plot([xm, tp[0]], [zg, tp[1]], color=INK, lw=LW_THIN, zorder=2.3)
    td = math.degrees(math.atan2(tp[1] - zg, tp[0] - xm))
    angle_arc(ax, mc, 0.27, 0.0, td, None, color=INK)
    text(ax, (xm + 0.27, zg + 0.026), f"tail-down angle, $\\alpha_{{td}}$ = {v['td']}°", direction=0, dist=6,
         fs=FS_SMALL)
    ax.add_patch(Circle(tp, pt(ax, 2.2), fc=INK, ec="none", zorder=6))        # a point, not a check: filled
    text(ax, tp, "lowest aft point\nof the fuselage", direction=-60, dist=6, fs=FS_SMALL, backing=False, ha="left")
    text(ax, mc, "main wheel contact", direction=-90, dist=7, fs=FS_SMALL, backing=False)
    # the height of the CG above the ground, aft of the main wheel, with its extension line from the CG
    ax.plot([xcg + pt(ax, 6), xh + 0.01], [zcg, zcg], color=INK, lw=0.7, zorder=5)
    rides_on(arrow(ax, (xh, zg), (xh, zcg), lw=LW_THIN, head="small", both=True, zorder=5), gline)
    text(ax, (xh, -0.031), f"$h_{{cg}}$ = {v['h-cg-off-3']} m", direction=0, dist=5, fs=FS_SMALL)
    text(ax, (xcg, zcg), "center of gravity,\ncamera removed", direction=-160, dist=8, fs=FS_SMALL, backing=False)
    close_to(tb, g["crit"]["Without payload"]["tipback"], 1e-9, "the drawn tip-back angle")
    close_to(td, g["crit"]["alpha_td"], 1e-9, "the drawn tail-down angle")
    trim_canvas(fig)
    save_figure(fig, "p83-tipback")


def overturn():
    """The overturn angle, camera removed: the wheel triangle seen from above, and the aircraft
    seen along the tip-over axis, the line through the nose wheel and one main wheel."""
    v = _printed()
    c = X.criteria()["Without payload"]
    xn, xm, ht = GEAR["x_n"], GEAR["x_m"], GEAR["track"] / 2.0
    xcg, h, d = c["x"], c["h"], c["d"]
    fig, ax = canvas(6.8, xlim=(-0.08, 1.22), ylim=(-0.40, 0.32))
    # ---- seen from above, the nose to the left and the right wing up the page
    N, Mr, Ml, G = (np.array(p, float) for p in ((xn, 0.0), (xm, ht), (xm, -ht), (xcg, 0.0)))
    u = (Mr - N) / np.hypot(*(Mr - N))
    F = N + np.dot(G - N, u) * u                       # the foot of the perpendicular from the CG to the axis
    nrm = (G - F) / np.hypot(*(G - F))
    close_to(np.hypot(*(G - F)), d, 1e-12, "the drawn distance d")
    ax.plot([xn, xm], [0.0, 0.0], color=GRAY, lw=LW_FINE, zorder=2)                 # the centerline, thin gray
    a0, a1 = N - 0.02 * u, Mr + 0.08 * u
    ax.plot([a0[0], a1[0]], [a0[1], a1[1]], color=INK, lw=1.6, zorder=3, solid_capstyle="butt")
    for p in (N, Mr, Ml):
        ax.add_patch(Rectangle((p[0] - X.WHEEL_D / 2.0, p[1] - 0.0125), X.WHEEL_D, 0.025, fc=PART_FILL, ec=INK, lw=1.2,
                               zorder=2.6))
    ax.plot([G[0], F[0]], [G[1], F[1]], color=INK, lw=LW_THIN, zorder=3)
    s = 0.014
    sq = np.array([F + s * u, F + s * u + s * nrm, F + s * nrm])
    ax.plot(sq[:, 0], sq[:, 1], color=INK, lw=LW_FINE, zorder=3)
    cg_mark(ax, G)
    text(ax, 0.5 * (G + F), "$d$", direction=math.degrees(math.atan2(u[1], u[0])), dist=5, fs=FS_LABEL)
    text(ax, (xn - X.WHEEL_D / 2.0, 0.0), "nose wheel", direction=180, dist=4, fs=FS_SMALL, backing=False)
    text(ax, (xm - X.WHEEL_D / 2.0, ht + 0.0125), "right main wheel", direction=160, dist=4, fs=FS_SMALL,
         backing=False)
    text(ax, (xm + X.WHEEL_D / 2.0, -ht), "left main wheel", direction=0, dist=4, fs=FS_SMALL, backing=False)
    text(ax, a1, "tip-over axis", direction=25, dist=4, fs=FS_SMALL, backing=False)
    text(ax, G, "center of gravity,\ncamera removed", direction=-35, dist=9, fs=FS_SMALL, backing=False)
    dimension(ax, (xm + 0.045, 0.0), (xm + 0.045, ht), f"half track,\n$t/2$ = {v['half-track']} m", label_side=-1,
              extension=False, fs=FS_SMALL)
    for y in (0.0, ht):
        ax.plot([xm + X.WHEEL_D / 2.0 + 0.004 if y else xm + 0.004, xm + 0.052], [y, y], color=INK, lw=0.7, zorder=2.5)
    yb, yc = -ht - 0.075, -ht - 0.15
    for x, y0, y1 in ((xn, -0.0125 - 0.004, yc - 0.002), (xm, -ht - 0.0125 - 0.004, yc - 0.002),
                      (xcg, -pt(ax, 6.0), yb - 0.008)):
        ax.plot([x, x], [y0, y1], color=INK, lw=0.7, zorder=2.5)
    dimension(ax, (xn, yb), (xcg, yb), "$x_{cg} - x_n$", label_side=1, extension=False)
    dimension(ax, (xn, yc), (xm, yc), f"wheelbase,\n$b$ = {v['base']} m", label_side=-1, extension=False, fs=FS_SMALL)
    text(ax, (0.20, 0.30), "Seen from above", fs=FS_LABEL, backing=False)
    # ---- seen along the tip-over axis: the axis is a point on the ground
    A = np.array([1.08, -0.20])
    C = A + np.array([-d, h])
    ground(ax, 0.71, 1.16, A[1])
    ax.plot([A[0], C[0]], [A[1], C[1]], color=INK, lw=LW_THIN, zorder=3)
    ax.add_patch(Circle(A, pt(ax, 3.0), fc=INK, ec="none", zorder=6))
    cg_mark(ax, C)
    phi = math.degrees(math.atan2(C[1] - A[1], C[0] - A[0]))
    close_to(180.0 - phi, c["overturn"], 1e-9, "the drawn overturn angle")
    angle_arc(ax, A, 0.085, phi, 180.0, f"$\\phi$ = {v['phi-off']}°", dist=5, fs=FS_SMALL)
    text(ax, A, "tip-over axis,\nseen end-on", direction=-90, dist=12, fs=FS_SMALL, backing=False)
    xh = C[0] - 0.13
    ax.plot([C[0] - pt(ax, 6.0), xh - 0.008], [C[1], C[1]], color=INK, lw=0.7, zorder=2.5)
    dimension(ax, (xh, A[1]), (xh, C[1]), "$h_{cg}$", label_side=1, extension=False)
    yd = C[1] + 0.06
    for x, y0 in ((C[0], C[1] + pt(ax, 6.0)), (A[0], A[1] + pt(ax, 5.0))):
        ax.plot([x, x], [y0, yd + 0.002], color=INK, lw=0.7, zorder=2.5)
    dimension(ax, (C[0], yd), (A[0], yd), None, extension=False)
    text(ax, (0.5 * (C[0] + A[0]), yd), f"$d$ = {v['d-off']} m", direction=90, dist=11, fs=FS_SMALL, backing=False)
    text(ax, (0.95, 0.30), "Seen along the tip-over axis", fs=FS_LABEL, backing=False)
    trim_canvas(fig)
    save_figure(fig, "p83-overturn")


# The wing's pitching moment in every free body of the chapter (page 8.4 imports these): a nose-down couple
# about x_ac, on the side free of other loads, this sweep and this radius in points
MAC_ARC = 140.0           # deg
MAC_R_PT = 21.0           # pt
ROT_SCALE = 0.0055        # m of arrow per newton in the rotation free body
ROT_MIN = 0.075           # m, the shortest force arrow drawn (the tail force and the rolling friction are drawn at least this long)


def rotation_fbd():
    """The free body at the rotation speed, camera on board: the forces and the pitching moment
    in symbols, the main wheel contact as the moment center, the arms as dimensions."""
    g = X.gear()
    P = g["VR_parts"]
    mp = X.mass_properties()["Loaded"]
    xcg, zcg = mp["cg"][0], mp["cg"][2]
    xm, xn, zg = GEAR["x_m"], GEAR["x_n"], X.Z_GROUND
    xac, xt = X.X_AC, X.X_T
    Nr = mp["W"] - P["Lw"] - P["Lt"]
    L = lambda F: max(ROT_SCALE * abs(F), ROT_MIN)
    fig, ax = canvas(6.8, xlim=(-0.24, 1.10), ylim=(-0.48, 0.36))
    side(ax, 2.0 * X.R_PROP, parts=("fin", "fuselage", "htail", "wing"), fin_top=X.RF + FIN_STUB)
    _seam(ax)
    _prop(ax)
    draw_gear(ax)
    ground(ax, -0.20, 1.08, zg, clear=[(xm - 0.012, xm + 0.012)])
    gline = ax.lines[-1]
    cg_mark(ax, (xcg, zcg))
    # the weight, the wing lift, the moment of the wing, the tail force. The moment is a nose-down couple
    # (counterclockwise, nose on the left) drawn as on page 8.4: about x_ac, around the lift, above the wing
    kind_arrow(ax, (xcg, zcg), (xcg, zcg - L(mp["W"])), "force", "$W$", label_dir=180)
    zw = 0.0847
    kind_arrow(ax, (xac, zw), (xac, zw + L(P["Lw"])), "force", "$L_w$", label_dir=0)
    # its top passes 3 pt under the drawn head of the lift (whose stroked point ends on the arrow's end)
    rm = pt(ax, MAC_R_PT)
    zc = zw + L(P["Lw"]) - pt(ax, head_depth("force") + 3.0 + 0.5 * ARROW_KIND["moment"]["lw"]) - rm
    moment_arrow(ax, (xac, zc), rm, 90.0 - MAC_ARC / 2.0, 90.0 + MAC_ARC / 2.0, None)
    a = math.radians(90.0 + MAC_ARC / 2.0)
    text(ax, (xac + rm * math.cos(a), zc + rm * math.sin(a)), "$M_{ac}$,\nnose-down", direction=180, dist=6,
         fs=FS_LABEL, va="bottom")
    assert P["Mac"] < 0.0 and zw - 0.02 < zc < zw, "a nose-down couple, centered at x_ac in the wing"
    zt = -0.004
    Lt_tip = zt - L(P["Lt"]) - 0.035
    kind_arrow(ax, (xt, zt), (xt, Lt_tip), "force", "$L_t$", label_dir=0)
    # thrust on the propeller axis, drag and the inertia force at the CG
    xTt = GEAR["x_prop"] - 0.004 - L(P["T"])
    kind_arrow(ax, (GEAR["x_prop"] - 0.004, 0.0), (xTt, 0.0), "force", "$T$", label_dir=90)
    Dma = P["D"] + P["a"] * mp["M"]
    kind_arrow(ax, (xcg + pt(ax, 4.5), zcg), (xcg + L(Dma), zcg), "force", "$D + ma$", label_dir=0, zorder=7.5)
    # the main wheel reaction and the rolling friction; the nose wheel carries nothing at rotation
    kind_arrow(ax, (xm, zg - L(Nr)), (xm, zg), "force")
    text(ax, (xm, zg - 0.72 * L(Nr)), "$N$", direction=180, dist=6, fs=FS_LABEL)
    rides_on(kind_arrow(ax, (xm, zg), (xm + L(EX["mu"] * Nr), zg), "force", "$\\mu N$", label_dir=30), gline)
    text(ax, (xn, zg), "$N_n = 0$", direction=-90, dist=8, fs=FS_LABEL)
    # the arms
    yd = zg - 0.205
    for x, y0 in ((xcg, zg - 0.012), (xm, zg - L(Nr) - 0.008), (xt, Lt_tip - 0.006)):
        ax.plot([x, x], [y0, yd - 0.010], color=INK, lw=0.7, zorder=2.5)
    dimension(ax, (xcg, yd), (xm, yd), None, extension=False)
    text(ax, (xcg, yd), "$x_m - x_{cg}$", direction=180, dist=9, fs=FS_LABEL)
    dimension(ax, (xm, yd), (xt, yd), None, extension=False)
    # the label in two pieces: one math text with two single-letter subscripts of one style would be set,
    # and read by the subscript check, as the one subscript "tm"
    xa = 0.5 * (xm + xt)
    text(ax, (xa, yd), "$x_t$ −", direction=-90, dist=7, ha="right", fs=FS_LABEL, offset=(-1.5, 0.0))
    text(ax, (xa, yd), "$x_m$", direction=-90, dist=7, ha="left", fs=FS_LABEL, offset=(1.5, 0.0))
    ya = zw + L(P["Lw"]) + 0.05
    for x, y0 in ((xac, zw + L(P["Lw"]) + 0.006), (xm, 0.083)):          # from above the wing at x_m
        ax.plot([x, x], [y0, ya + 0.010], color=INK, lw=0.7, zorder=2.5)
    dimension(ax, (xac, ya), (xm, ya), None, extension=False)
    text(ax, (xm, ya), "$x_m - x_{ac}$", direction=0, dist=9, fs=FS_LABEL)
    xh = 0.20
    ax.plot([xcg - pt(ax, 6.0), xh - 0.010], [zcg, zcg], color=INK, lw=0.7, zorder=5)
    dimension(ax, (xh, zg), (xh, zcg), "$h_{cg}$", label_side=1, extension=False, zorder=5)
    xT = xTt - 0.035
    ax.plot([xTt - 0.006, xT - 0.010], [0.0, 0.0], color=INK, lw=0.7, zorder=2.5)
    dimension(ax, (xT, zg), (xT, 0.0), "$h_T$", label_side=1, extension=False)
    assert ROT_SCALE * abs(P["Lt"]) < ROT_MIN and ROT_SCALE * EX["mu"] * Nr < ROT_MIN, "the two short forces are drawn longer"
    assert min(ROT_SCALE * F for F in (mp["W"], P["Lw"], P["T"], Dma, Nr)) > ROT_MIN, "the others are to scale"
    trim_canvas(fig)
    save_figure(fig, "p83-rotation-fbd")


def station_trade():
    """The window of main wheel stations: the tip-back angle with the camera removed against its
    floors, the nose wheel share with the camera on board against the band, and the rotation
    speed with the camera on board against the takeoff speed."""
    v = _printed()
    x_min, x_nose, x_rot = window()
    xs = np.linspace(XM_AXIS[0], XM_AXIS[1], 91)
    tb = np.array([X.criteria(x_m=x)["Without payload"]["tipback"] for x in xs])
    td2 = np.array([X.criteria(x_m=x)["alpha_td"] + GEAR["td_margin"] for x in xs])
    nose = np.array([100.0 * X.criteria(x_m=x)["Loaded"]["nose"] for x in xs])
    vr = np.array([X.rotation_speed(x_m=x) for x in xs])
    xm = GEAR["x_m"]
    fig, axs = data_axes(6.5, 7.4, nrows=3, sharex=True, grid=False)      # no grid: the labels sit in the plot
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.075, top=0.985, hspace=0.14)
    for ax in axs:
        ax.axvspan(x_min, x_nose, fc=HIGHLIGHT, ec="none", zorder=0.5)
        ax.set_xlim(*XM_AXIS)
    axs[-1].set_xticks(np.arange(XM_AXIS[0], XM_AXIS[1] + 1e-9, 0.01))
    axs[-1].set_xlabel("Main wheel station $x_m$, m")
    # ---- tip-back, camera removed
    ax = axs[0]
    ax.set_ylim(8.0, 32.0)
    ax.set_yticks(np.arange(10, 31, 5))
    ax.set_ylabel("Tip-back angle, °")
    ax.plot(XM_AXIS, [GEAR["tipback_min"]] * 2, zorder=2, **LIMIT_KW)
    ax.plot(xs, td2, zorder=2, **LIMIT_KW)
    ax.plot(xs, tb, zorder=4, **line_kw(0))
    text(ax, (0.448, GEAR["tipback_min"]), f"{v['tb-min']}° floor", direction=-90, dist=4, fs=FS_SMALL, ha="right",
         color=STEEL, backing=False)
    text(ax, (0.448, td2[-3]), "tail-down angle + 2°", direction=90, dist=5, fs=FS_SMALL, ha="right", color=STEEL,
         backing=False)
    text(ax, (0.362, 30.0), "camera removed", fs=FS_SMALL, ha="left", va="center", backing=False)
    t_min = X.criteria(x_m=x_min)["Without payload"]["tipback"]
    ax.plot([x_min], [t_min], "o", ms=MS_POINT, color=INK, zorder=6)
    text(ax, (x_min, t_min), v["xm-min"], direction=125, dist=10, fs=FS_SMALL, backing=False)
    t_in = X.criteria()["Without payload"]["tipback"]
    ax.plot([xm], [t_in], "o", ms=MS_POINT, color=INK, zorder=6)
    text(ax, (xm, t_in), f"{v['tb-off']}°", direction=90, dist=9, fs=FS_SMALL, backing=False)
    # ---- nose wheel share, camera on board
    ax = axs[1]
    ax.set_ylim(0.0, 40.0)
    ax.set_yticks(np.arange(0, 41, 10))
    ax.set_ylabel("Nose wheel load, %")
    for f in GEAR["nose_band"]:
        ax.plot(XM_AXIS, [100.0 * f] * 2, zorder=2, **LIMIT_KW)
    ax.plot(xs, nose, zorder=4, **line_kw(0))
    text(ax, (0.362, 100.0 * GEAR["nose_band"][1]), f"{v['band-hi']}%, upper end of the band", direction=90, dist=4,
         fs=FS_SMALL, ha="left", color=STEEL, backing=False)
    text(ax, (0.448, 100.0 * GEAR["nose_band"][0]), f"{v['band-lo']}%, lower end", direction=90, dist=4, fs=FS_SMALL,
         ha="right", color=STEEL, backing=False)
    text(ax, (0.362, 36.0), "camera on board", fs=FS_SMALL, ha="left", va="center", backing=False)
    ax.plot([x_nose], [100.0 * GEAR["nose_band"][1]], "o", ms=MS_POINT, color=INK, zorder=6)
    text(ax, (x_nose, 100.0 * GEAR["nose_band"][1]), v["xm-nose"], direction=-50, dist=10, fs=FS_SMALL, backing=False)
    n_in = 100.0 * X.criteria()["Loaded"]["nose"]
    ax.plot([xm], [n_in], "o", ms=MS_POINT, color=INK, zorder=6)
    text(ax, (xm, n_in), f"{v['nose-pct-on']}%", direction=-50, dist=10, fs=FS_SMALL, backing=False)
    # ---- rotation speed, camera on board
    ax = axs[2]
    ax.set_ylim(11.0, 16.0)
    ax.set_yticks(np.arange(11, 16.1, 1.0))
    ax.set_ylabel("Rotation speed, m/s")
    ax.plot(XM_AXIS, [X.V_TO] * 2, zorder=2, **LIMIT_KW)
    ax.plot(xs, vr, zorder=4, **line_kw(0))
    text(ax, (0.362, X.V_TO), f"takeoff speed, {v['VTO']} m/s", direction=90, dist=4, fs=FS_SMALL, ha="left",
         color=STEEL, backing=False)
    text(ax, (0.362, 15.5), "camera on board", fs=FS_SMALL, ha="left", va="center", backing=False)
    ax.plot([x_rot], [X.V_TO], "o", ms=MS_POINT, color=INK, zorder=6)
    text(ax, (x_rot, X.V_TO), v["xm-max"], direction=-30, dist=9, fs=FS_SMALL, backing=False)
    v_in = X.rotation_speed()
    ax.plot([xm], [v_in], "o", ms=MS_POINT, color=INK, zorder=6)
    text(ax, (xm, v_in), f"{v['VR']} m/s", direction=-50, dist=10, fs=FS_SMALL, backing=False)
    text(ax, (0.5 * (x_min + x_nose), 11.45), "window", fs=FS_SMALL, backing=False)
    close_to(np.interp(x_min, xs, tb - np.maximum(td2, GEAR["tipback_min"])), 0.0, 0.02, "the tip-back curve meets its floor at x_min")
    close_to(np.interp(x_nose, xs, nose), 100.0 * GEAR["nose_band"][1], 0.02, "the nose share meets 30% at x_nose")
    close_to(np.interp(x_rot, xs, vr), X.V_TO, 0.01, "the rotation speed meets the takeoff speed at x_rot")
    assert np.all(np.diff(tb) > 0) and np.all(np.diff(nose) > 0) and np.all(np.diff(vr) > 0), "all three rise with x_m"
    save_figure(fig, "p83-station-trade")


def main_leg_view():
    """The two main legs seen from behind: one bent wire per side, the root at the fuselage, the
    arms a_y and h, the leg length, the two loads at the axle and the deflected leg."""
    g = X.gear()
    leg, sel = g["leg"], g["sel"]
    a_y, h, ell = leg["a_y"], leg["h"], leg["ell"]
    zr, zg, r_t = GEAR["z_root_m"], X.Z_GROUND, X.WHEEL_D / 2.0
    yr = X.Y_ROOT_M
    za = zg + r_t
    ww = 0.024                                           # m, the width of a wheel seen from behind (drawn only)
    fig, ax = canvas(6.5, xlim=(-0.32, 0.36), ylim=(-0.34, 0.10))
    ax.add_patch(opaque(Circle((0.0, 0.0), X.RF, fc=PART_FILL, ec=INK, lw=LW_OUTLINE, zorder=3)))
    ground(ax, -0.27, 0.28, zg, clear=[(yr + a_y - 0.012, yr + a_y + 0.012), (-yr - 0.004, -yr + 0.004),
                                        (-(yr + a_y) - 0.004, -(yr + a_y) + 0.004)])
    for s in (-1.0, 1.0):
        ax.plot([s * yr, s * (yr + a_y)], [zr, za], color=INK, lw=2.0, zorder=3.5, solid_capstyle="butt")
        ax.add_patch(opaque(Rectangle((s * (yr + a_y) - ww / 2.0, za - r_t), ww, 2.0 * r_t, fc=PART_FILL, ec=INK, lw=1.2,
                                      zorder=3.7)))
    close_to(math.hypot(yr, zr), X.RF, 1e-9, "the root of the leg is on the fuselage skin")
    # the deflected leg: a cantilever under the end load, its end moved by delta_v upward (true scale)
    dv = sel["delta"]
    dn = dv * ell / a_y                                  # the end moves across the leg; its vertical part is delta_v
    u = np.array([a_y, -h]) / ell
    n = np.array([h, a_y]) / ell                         # across the leg, up and outboard
    sv = np.linspace(0.0, 1.0, 40)
    w = dn * sv * sv * (3.0 - sv) / 2.0
    pts = np.array([yr, zr]) + np.outer(sv * ell, u) + np.outer(w, n)
    ax.plot(pts[:, 0], pts[:, 1], color=INK, lw=1.2, ls=(0, (4, 2.5)), zorder=3.4)
    close_to(pts[-1, 1] - za, dv, 1e-9, "the drawn end of the deflected leg moves up by delta")
    # the wheel at the deflected axle, dashed as the leg under load
    Ad = pts[-1]
    ax.add_patch(Rectangle((Ad[0] - ww / 2.0, Ad[1] - r_t), ww, 2.0 * r_t, fc="none", ec=INK, lw=1.0,
                           ls=(0, (4, 2.5)), zorder=3.75))
    assert Ad[0] > yr + a_y and Ad[1] > za, "under load the axle moves up and outboard"
    text(ax, tuple(pts[int(0.55 * (len(sv) - 1))]), "leg under load", direction=35, dist=10, fs=FS_SMALL, backing=False)
    # the two loads on the right leg: F_v up through the axle and the contact, F_d aft at the axle (toward the viewer)
    A = np.array([yr + a_y, za])
    kind_arrow(ax, (A[0], zg - 0.085), (A[0], zg), "force")
    text(ax, (A[0], zg - 0.055), "$F_v$", direction=0, dist=7, fs=FS_LABEL)
    ax.add_patch(Circle(A, pt(ax, 5.0), fc="white", ec=INK, lw=1.4, zorder=6))
    ax.add_patch(Circle(A, pt(ax, 1.6), fc=INK, ec="none", zorder=6.1))
    text(ax, (Ad[0] + ww / 2.0, za + 0.004), "$F_d$, aft,\ntoward you", direction=0, dist=6, fs=FS_SMALL,
         backing=False)
    text(ax, (yr, zr), "root", direction=15, dist=8, fs=FS_SMALL, backing=False)
    # the arms, on the left leg
    B = np.array([-(yr + a_y), za])
    yh = B[0] - ww / 2.0 - 0.05
    for y0, z in ((-yr - 0.006, zr), (B[0] - ww / 2.0 - 0.004, za)):
        ax.plot([y0, yh - 0.010], [z, z], color=INK, lw=0.7, zorder=2.5)
    dimension(ax, (yh, za), (yh, zr), "$h$", label_side=1, extension=False)
    zy = zg - 0.055
    for y, z0 in ((-yr, zr - 0.006), (B[0], zg - 0.006)):
        ax.plot([y, y], [z0, zy - 0.010], color=INK, lw=0.7, zorder=2.5)
    dimension(ax, (B[0], zy), (-yr, zy), "$a_y$", label_side=-1, extension=False)
    # the leg length is named on the left leg itself, root to axle
    text(ax, (-yr - 0.5 * a_y, zr - 0.5 * h), "$\\ell$", direction=90.0 + math.degrees(math.atan2(h, a_y)),
         dist=7, fs=FS_LABEL)
    text(ax, (0.0, X.RF), "Seen from behind", direction=90, dist=8, fs=FS_LABEL, backing=False)
    trim_canvas(fig)
    save_figure(fig, "p83-main-leg")


# The three wires as data series (never the limit look): the selected 5 mm wire black and heavier.
WIRE_KW = {4: series_kw(1), 5: series_kw(0, linewidth=SELECTED_LW + 0.2), 6: series_kw(2)}
WIRE_TEXT = {4: series_text(1), 5: series_text(0), 6: series_text(2)}
WIRE_MK = {4: "s", 5: "o", 6: "^"}           # the marker of each series, filled: a value read off the curve


def sink_rate():
    """The landing load factor and the margin of safety of the main leg against the sink rate,
    for the three wire diameters: a stiffer leg is stronger and takes a larger load factor."""
    v = _printed()
    vs = np.linspace(VS_AXIS[0], VS_AXIS[1], 101)
    fig, axs = data_axes(6.5, 7.2, nrows=2, sharex=True, grid=False, gridspec_kw=dict(height_ratios=[1.25, 1.0]))
    fig.subplots_adjust(left=0.115, right=0.905, bottom=0.085, top=0.985, hspace=0.12)
    ax_n, ax_m = axs
    ax_n.set_xlim(*VS_AXIS)
    ax_n.set_ylim(1.0, 10.0)
    ax_n.set_yticks(np.arange(2, 10.1, 2.0))
    ax_n.set_ylabel("Landing load factor $n_L$")
    ax_m.set_ylim(-0.6, 1.0)
    ax_m.set_yticks(np.arange(-0.6, 1.01, 0.2))
    ax_m.set_ylabel("Margin of safety of the leg")
    ax_m.set_xlabel("Sink rate at touchdown $V_\\mathrm{sink}$, m/s")
    ax_m.set_xticks(np.arange(VS_AXIS[0], VS_AXIS[1] + 1e-9, 0.2))
    for ax in axs:          # a design condition, not a limit: the thin gray reference line of the chapter
        ax.plot([GEAR["sink"]] * 2, ax.get_ylim(), color=GRAY, lw=LW_THIN, ls=(0, (2.0, 2.0)), zorder=2)
    text(ax_n, (GEAR["sink"], 9.5), f"design sink rate, {v['sink']} m/s", direction=0, dist=6, fs=FS_SMALL,
         color=STEEL, ha="left", backing=False)
    ax_m.plot(VS_AXIS, [0.0, 0.0], zorder=2.5, **LIMIT_KW)           # the limit, labeled on the line, as on page 8.2
    text(ax_m, (VS_AXIS[0] + 0.01, 0.0), "M.S. = 0", direction=-90, dist=4, ha="left", fs=FS_SMALL, color=STEEL,
         backing=False)
    place = {6: (0.80, 135), 5: (0.90, -45), 4: (0.95, -45)}          # where each curve is named in the upper plot
    for d in GEAR["wire_candidates"]:
        rows = [X.strut(d, sink=s) for s in vs]
        nL = np.array([r["nL"] for r in rows])
        ms = np.array([r["ms"] for r in rows])
        kw = WIRE_KW[d]
        lbl = f"{d} mm wire" + (", selected" if d == 5 else "")
        ax_n.plot(vs, nL, zorder=4 if d == 5 else 3, **kw)
        ax_m.plot(vs, ms, zorder=4 if d == 5 else 3, **kw)
        x_at, ang = place[d]
        if d == 5:      # between the 5 and 4 mm curves, where they are furthest apart
            text(ax_n, (1.09, 5.5), "5 mm wire,\nselected", fs=FS_SMALL, color=WIRE_TEXT[d], backing=False)
        else:
            text(ax_n, (x_at, float(np.interp(x_at, vs, nL))), lbl, direction=ang, dist=6, fs=FS_SMALL,
                 color=WIRE_TEXT[d], backing=False)
        # in the lower plot each curve is named at its right end, beside the plot, where the three are apart
        text(ax_m, (VS_AXIS[1], float(ms[-1])), f"{d} mm", direction=0, dist=5, fs=FS_SMALL, color=WIRE_TEXT[d],
             ha="left", backing=False)
        z = _sink_zero(d)
        ax_m.plot([z], [0.0], WIRE_MK[d], ms=MS_POINT, color=kw["color"], zorder=6)
        text(ax_m, (z, 0.0), v[f"c-zero-{d}"], direction=45, dist=8, fs=FS_SMALL, backing=False)
    sel = X.gear()["sel"]
    ax_n.plot([GEAR["sink"]], [sel["nL"]], "o", ms=MS_POINT, color=INK, zorder=6)
    text(ax_n, (GEAR["sink"], sel["nL"]), v["nL"], direction=-30, dist=8, fs=FS_SMALL, backing=False)
    ax_m.plot([GEAR["sink"]], [sel["ms"]], "o", ms=MS_POINT, color=INK, zorder=6)
    text(ax_m, (GEAR["sink"], sel["ms"]), v["ms"], direction=30, dist=9, fs=FS_SMALL, backing=False)
    for d in GEAR["wire_candidates"]:
        close_to(X.strut(d, sink=_sink_zero(d))["ms"], 0.0, 1e-9, f"the {d} mm leg reaches zero margin at its marker")
    assert _sink_zero(4) < GEAR["sink"] < _sink_zero(5) < _sink_zero(6) < VS_AXIS[1], "the order of the crossings"
    save_figure(fig, "p83-sink-rate")


def make_all():
    configurations()
    tipback()
    overturn()
    rotation_fbd()
    station_trade()
    main_leg_view()
    sink_rate()


# ===================================================================== printed values
SKIP = {"r-t", "h-cg-on-3", "x-cg-on-3", "x-cg-off-3", "cg-n-on", "nose-off", "x-ac", "x-t", "R-prop",
        "alt-vs-lo", "alt-vs-hi", "alt-xm-lo", "alt-xm-hi"}   # computed, not printed


def _attitudes():
    """The attitude of the fuselage at the liftoff speed and at the largest lift coefficient (page 5.4), against
    the tail-down angle, and the product of the spring deflection and the load factor increment."""
    from chapter_5.example import trim
    v, xcg = {}, X.mass_properties()["Loaded"]["cg_mac"]
    a_lo = float(trim(EX["CLmax"] / EX["k_TO"] ** 2, xcg)[0])
    a_max = float(trim(EX["CLmax"], xcg)[0])
    td = X.gear()["crit"]["alpha_td"]
    v["at-CL"] = fmt_dec(EX["CLmax"] / EX["k_TO"] ** 2, 3)
    v["at-lo"], v["at-max"] = fmt_dec(a_lo, 1), fmt_dec(a_max, 1)
    v["at-room"] = fmt_dec(td - num(v["at-lo"]), 1)
    v["at-room-max"] = fmt_dec(td - num(v["at-max"]), 1)
    assert num(v["at-room-max"]) > 0.0
    sink = X.GEAR["sink"] if "sink" in X.GEAR else 0.6
    v["stiff-Vsink"] = fmt_dec(sink, 1)
    v["stiff-product"] = fmt_dec(1000.0 * sink ** 2 / 9.81, 1)
    for i, n in enumerate((3.0, 2.0)):
        v[f"stiff-dn-{i}"] = fmt_dec(n, 0)
        v[f"stiff-d-{i}"] = fmt_dec(num(v["stiff-product"]) / n, 0)
    return v


def values():
    """Every number page 8.3 prints."""
    for k, val in _attitudes().items():
        record(TAG, k, val)
    for k, val in _printed().items():
        if k not in SKIP:
            record(TAG, k, val)

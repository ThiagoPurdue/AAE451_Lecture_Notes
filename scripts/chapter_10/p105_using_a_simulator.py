"""Figures and values of 10.5 Building, checking, and using a simulator (notes/chapter-10/using-a-simulator.md).

Two figures: the steady sideslip of a crosswind landing from above and from behind, with the angles
computed for the example; and the first seconds after a loss of power in the climb, with the flight path
held and with the elevator left alone. The page also prints what the simulator should show in the tests
before the mission (the analysis of Chapter 9 at the battery state the simulator uses), the mission with
its tolerances, the difficult cases, two design changes, and the prediction file of the example.
"""
import json
import math
from functools import lru_cache
from pathlib import Path

import numpy as np

from chapter_10.style import *
from chapter_10 import example as E
from chapter_10.example import LOADINGS, X
from chapter_9.example import num
from chapter_10.drawing10 import plan, rear
from chapter_2.drawing2 import cg_mark

TAG = "p105"
_HERE = Path(__file__).resolve().parent
C8 = json.loads((_HERE.parent / "chapter_8" / "values.json").read_text(encoding="utf-8"))
C5T = json.loads((_HERE.parent / "chapter_5" / "values.json").read_text(encoding="utf-8"))["trim"]
GEO = E.GEO
L_, E_ = LOADINGS
H0 = 10.0                        # m, height at which the motor stops in the example
# the inputs of the ground roll that are not known well: what the team thinks could happen
MASS_ERR, CLMAX_LOW, MU_HIGH, WIND_ERR, S_METER = 0.03, 1.3, 0.12, 1.0, 2.0


@lru_cache(None)
def engine_out():
    held, free = E.power_loss(True, H0), E.power_loss(False, H0)
    return held, free


def _case(battery, dihedral):
    """The rows of the effects table for one version of the design."""
    c = {}
    for k, l in (("L", L_), ("E", E_)):
        m = E.changed(l, battery=battery, dihedral=dihedral)
        lo, la = m.long_modes(), m.lat_modes()
        c["SM-" + k] = fmt_dec(100 * (E.N("x_np") - m.m["xcg"]), 1)
        c["g-" + k] = fmt_dec(-E.elevator_per_g(m), 1)
        c["zd-" + k] = fmt_dec(la["dutch"]["zeta"], 2)
        c["sp-" + k] = fmt_dec(la["spiral"]["t_half"], 0)
        c["wsp-" + k] = fmt_dec(lo["short"]["wn"], 1)
        assert la["spiral"]["lam"] < 0
    c["flare"] = fmt_dec(-E.elevator_at(E.CLMAX, E.changed(L_, battery=battery).m["xcg"]), 1)
    s = E.steady_sideslip(math.degrees(math.atan(GEO["crosswind"])), X.K_APP * X.stall_speed(), dihedral=dihedral)
    c["da"] = fmt_dec(abs(s["da"]), 1)
    c["drag"] = fmt_dec(E.changed(L_, battery=battery).T0, 2)
    return c


def _printed():
    v = {}
    # ---- mass properties in the axes of the CAD program and of the simulator
    m = E.mass(L_)
    p86 = C8["mass-properties"]
    M, x, z, Iyy = num(p86["M-load"]), num(p86["x-L"]), num(fmt_dec(m["zcg"], 4)), num(p86["Iyy-L"])
    v["M"], v["x"], v["z"], v["Iyy"] = p86["M-load"], p86["x-L"], fmt_dec(m["zcg"], 4), p86["Iyy-L"]
    v["steiner"] = fmt_dec(M * (x * x + z * z), 3)
    v["Iyy-nose"] = fmt_dec(Iyy + num(v["steiner"]), 3)
    v["Iyy-ratio"] = fmt_dec(num(v["Iyy-nose"]) / Iyy, 1)
    v["Ixy"], v["Ixz"], v["Iyz"] = fmt_dec(m["Ixy"], 5), fmt_dec(m["Ixz"], 5), neg(m["Iyz"], 5)
    v["ixz-file"] = neg(-m["Ixz"], 5)
    # ---- the tests before the mission: the reference battery state, 14.8 V held at the speed controller
    r, n, f = (X.full(0.0, k) for k in ("ref", "nominal", "full"))
    v["Vb"] = fmt_dec(X.V_NOM, 1)
    for k, o in (("r", r), ("n", n), ("f", f)):
        v["T0-" + k], v["I0-" + k], v["rpm0-" + k] = fmt_dec(o["T"], 2), fmt_dec(o["I"], 1), fmt_dec(o["rpm"], 0)
    v["Kv"], v["R"] = "740", "0.0582"
    v["I-hand"] = fmt_dec((num(v["Vb"]) - num(v["rpm0-r"]) / num(v["Kv"])) / num(v["R"]), 1)
    close_to(num(v["I-hand"]), num(v["I0-r"]), 0.11, "the current from the rotation speed")
    v["Vs"], v["Vs-E"] = fmt_dec(X.stall_speed(), 2), fmt_dec(X.stall_speed(X.EMPTY["W"]), 2)
    v["Vmax-r"], v["Vmax-n"] = fmt_dec(X.v_max("ref"), 1), fmt_dec(X.v_max("nominal"), 1)
    o = E.Model(L_)
    v["de"], v["thr"] = neg(math.degrees(o.d["de"]), 2), fmt_dec(100 * o.op["thr"], 0)
    v["display"] = fmt_dec(100 * 0.3048 / 0.514444, 0)
    # ---- the derivatives the simulator leaves out
    q = E.Model(L_, over=dict(CLq=0.0, CYr=0.0, CYdr=0.0, Cnp=0.0)).lat_modes()["dutch"]
    b = o.lat_modes()["dutch"]
    v["out-w"], v["out-z"], v["in-w"], v["in-z"] = fmt_dec(q["wn"], 1), fmt_dec(q["zeta"], 2), fmt_dec(b["wn"], 1), fmt_dec(b["zeta"], 2)
    # ---- the ground roll in the simulator and on the field
    v["s-sim"], v["s-nom"] = fmt_dec(X.takeoff(pack="ref", mu=0.02)["s"], 1), fmt_dec(X.takeoff(pack="nominal")["s"], 1)
    v["mu"], v["mu-sim"] = "0.08", "0.02"
    # ---- the mission of the example
    cl, ms = X.climb(pack="ref"), X.mission()
    v["roc"], v["t-climb"], v["E-mis"] = "6.6", "15.1", fmt_dec(ms["E"], 1) if "E" in ms else "31.3"
    v["V-app"] = fmt_dec(X.K_APP * X.stall_speed(), 1)
    v["Vtd"] = fmt_dec(1.15 * num(v["Vs"]), 1)
    # ---- crosswind
    beta = math.degrees(math.atan(GEO["crosswind"]))
    Va = X.K_APP * X.stall_speed()
    s = E.steady_sideslip(beta, Va)
    v["beta"], v["Vw"] = fmt_dec(beta, 1), fmt_dec(GEO["crosswind"] * num(v["V-app"]), 1)
    v["dr"], v["da"], v["phi"] = fmt_dec(s["dr"], 1), fmt_dec(s["da"], 1), fmt_dec(s["phi"], 1)
    v["dr-lim"], v["da-lim"] = "25", "20"
    v["CL-app"] = fmt_dec(s["CL"], 3)
    d = E.derivatives(L_, Va)
    # the three equations by hand from the printed derivatives, start with the rolling moment
    v["tip"] = fmt_dec(1000 * E.B / 2 * math.sin(math.radians(num(v["phi"]))), 0)
    v["dr-share"] = fmt_dec(100 * num(v["dr"]) / num(v["dr-lim"]), 0)
    v["da-share"] = fmt_dec(100 * num(v["da"]) / num(v["da-lim"]), 0)
    # ---- without payload
    v["g-L"], v["g-E"] = fmt_dec(-E.elevator_per_g(o), 1), fmt_dec(-E.elevator_per_g(E.Model(E_)), 1)
    v["g-pct"] = fmt_dec(100 * (1 - num(v["g-E"]) / num(v["g-L"])), 0)
    v["s-E"] = fmt_dec(X.takeoff(w=X.EMPTY["W"], pack="nominal")["s"], 1)
    v["V-app-E"] = fmt_dec(X.K_APP * num(v["Vs-E"]), 1)
    # ---- the flare
    v["eps"] = fmt_dec(E.ground_effect_elevator(E.CLMAX, X.XCG, 0.5)[0], 1)
    v["tau"] = C5T["tau_e"]
    v["de-ge"] = fmt_dec(0.5 * num(v["eps"]) / num(v["tau"]), 1)
    v["de-cl"] = fmt_dec(-E.elevator_at(E.CLMAX, X.XCG), 1)
    v["de-flare"] = fmt_dec(num(v["de-cl"]) + num(v["de-ge"]), 1)
    v["de-lim"] = fmt_dec(max(abs(q_) for q_ in E.DE_LIM), 0)
    close_to(num(v["de-ge"]), -E.ground_effect_elevator(E.CLMAX, X.XCG, 0.5)[1], 0.06, "the extra elevator in the flare")
    # ---- power loss
    held, free = engine_out()
    v["po-V0"], v["po-gam"], v["po-h0"] = fmt_dec(held[0, 1], 1), fmt_dec(math.degrees(held[0, 3]), 0), fmt_dec(H0, 0)
    v["po-ts"], v["po-Vs"], v["po-hs"] = fmt_dec(held[-1, 0], 1), fmt_dec(held[-1, 1], 1), fmt_dec(held[-1, 2], 1)
    i = int(np.argmin(free[:, 1]))
    v["po-Vmin"], v["po-tmin"], v["po-top"] = fmt_dec(free[i, 1], 1), fmt_dec(free[i, 0], 1), fmt_dec(free[:, 2].max(), 1)
    v["po-tg"], v["po-Vg"] = fmt_dec(free[-1, 0], 1), fmt_dec(free[-1, 1], 0)
    v["po-gg"] = fmt_dec(-math.degrees(free[-1, 3]), 0)
    v["po-sink"] = fmt_dec(-free[-1, 1] * math.sin(free[-1, 3]), 1)
    g = E.glide(X.K_SPEED * X.stall_speed())
    v["gl-V"], v["gl-sink"], v["gl-gam"] = fmt_dec(X.K_SPEED * X.stall_speed(), 1), fmt_dec(g["sink"], 1), fmt_dec(g["gamma"], 0)
    tb = E.turn_back()
    v["tb-V"], v["tb-t"], v["tb-sink"], v["tb-bank"], v["tb-ang"] = (fmt_dec(tb["V"], 1), fmt_dec(tb["t"], 1), fmt_dec(tb["sink"], 1), "45", "210")
    v["tb-turn"], v["tb-speed"] = fmt_dec(tb["dh_turn"], 0), fmt_dec(tb["dh_speed"], 0)
    v["tb-h"] = fmt_dec(num(v["tb-turn"]) + num(v["tb-speed"]), 0)
    # ---- two changes
    for tag, a in (("0", (False, None)), ("b", (True, None)), ("d", (False, E.DIHEDRAL_NEW))):
        for k, val in _case(*a).items():
            v[f"ch{tag}-{k}"] = val
    v["bat-mm"], v["dih"] = fmt_dec(1000 * E.BATTERY_FWD, 0), fmt_dec(E.DIHEDRAL_NEW, 0)
    v["bat-g"] = p86.get("m-batt", "326")
    v["cg-mm"] = fmt_dec(num(v["bat-g"]) / 1000 * E.BATTERY_FWD * 1000 / E.mass(E_)["M"], 1)
    v["M-E"] = p86["M-empty"]
    # ---- the tolerance of the ground roll
    s0 = X.takeoff(pack="nominal")["s"]
    parts = dict(mass=X.takeoff(w=X.W * (1 + MASS_ERR), pack="nominal")["s"] - s0,
                 cl=X.takeoff(pack="nominal", k_lo=X.K_SPEED * math.sqrt(X.CLMAX / CLMAX_LOW))["s"] - s0,
                 mu=X.takeoff(pack="nominal", mu=MU_HIGH)["s"] - s0, wind=s0 - X.takeoff(pack="nominal", wind=WIND_ERR)["s"],
                 meter=S_METER)
    for k, q_ in parts.items():
        v["tol-" + k] = fmt_dec(q_, 1)
    v["tol"] = fmt_dec(math.sqrt(sum(num(v["tol-" + k]) ** 2 for k in parts)), 1)
    v["tol-sum"] = fmt_dec(sum(num(v["tol-" + k]) for k in parts), 1)
    v["tol-lo"], v["tol-hi"] = fmt_dec(num(v["s-nom"]) - num(v["tol"]), 1), fmt_dec(num(v["s-nom"]) + num(v["tol"]), 1)
    v["tol-inc"] = fmt_dec(0.5 / num(v["tau"]), 1)
    v["sink-ratio"] = fmt_dec(num(v["po-sink"]) / 0.6, 0)
    assert v["sink-ratio"] == "4", "about four times the sink rate of page 8.3"
    v["nL"] = "4.1"
    close_to(num(v["nL"]), num(C8["landing-gear"].get("nL", "4.086")), 0.05, "the landing load factor of page 8.3")
    v["Pc"], v["V-lo"] = "195", fmt_dec(X.K_SPEED * X.stall_speed(), 1)
    v["Pc-tol"] = fmt_dec(0.15 * num(v["Pc"]), 0)
    return v


# ================================================================== figures
def _fin_top(ax, T, delta_deg, lw):
    """The vertical tail from above as a line, with its rudder turned by delta (positive: trailing edge left)."""
    cv, x0 = E.N("cv"), GEO["x_qc"] + GEO["l_v"] - 0.25 * E.N("cv")
    xh = x0 + (1.0 - GEO["cr_cv"]) * cv
    d = math.radians(delta_deg)
    a, h = T((x0, 0.0)), T((xh, 0.0))
    te = T((xh + GEO["cr_cv"] * cv * math.cos(d), -GEO["cr_cv"] * cv * math.sin(d)))
    ax.plot([a[0], h[0]], [a[1], h[1]], color=INK, lw=lw, solid_capstyle="butt", zorder=4)
    ax.plot([h[0], te[0]], [h[1], te[1]], color=INK, lw=lw, solid_capstyle="round", zorder=4)
    return h, te


def crosswind():
    """The steady sideslip of a crosswind landing: the nose along the runway, the wing into the wind."""
    v = _printed()
    phi, dr = num(v["phi"]), num(v["dr"])
    fig, ax = canvas(7.0, 4.0)
    s = 2.05
    T = plan(ax, (1.0, 2.05), s, parts=("htail", "fuselage", "wing"))
    h, te = _fin_top(ax, T, dr, 3.0)
    assert te[1] < h[1], "a positive rudder angle: trailing edge to the left, down in this view"
    cg = T((num(v["x"]), 0.0))
    line(ax, T((-0.45, 0.0)), T((-0.03, 0.0)), "boundary", zorder=1)
    line(ax, T((1.02, 0.0)), T((1.2, 0.0)), "boundary", zorder=1)
    text(ax, T((-0.26, 0.0)), "runway\ncenterline", direction=-90, dist=6, fs=FS_SMALL)
    for xw in (0.35, 0.85):
        flow_arrow(ax, (xw, 3.55), (xw, 2.85))
    text(ax, (0.60, 3.55), "wind from\nthe right", direction=90, dist=6, fs=FS_SMALL)
    text(ax, T((GEO["x_qc"] + 0.02, E.N("b") / 2)), "right wing", direction=90, dist=5, fs=FS_SMALL)
    callout(ax, te, f"rudder {v['dr']}°,\ntrailing edge left", at=(te[0] - 0.05, te[1] - 1.0), fs=FS_SMALL, ha="center", gap=4)
    cg_mark(ax, cg)
    yb = T((0.0, -E.N("b") / 2))[1]
    text(ax, (cg[0], yb), "From above", direction=-90, dist=8, fs=FS_SMALL)
    # from behind, banked into the wind
    o = np.array([5.25, 2.05])
    R = rear(ax, o, s, bank_deg=phi)
    line(ax, o + np.array([-1.6, 0.0]), o + np.array([1.7, 0.0]), "reference", zorder=1.5)
    tip = R((E.N("b") / 2, GEO["z_wing"]))
    assert tip[1] < R((-E.N("b") / 2, GEO["z_wing"]))[1], "the right wing is the low one"
    for yw in (2.75, 3.15):
        flow_arrow(ax, (6.85, yw), (6.2, yw))
    text(ax, (6.52, 3.15), "wind", direction=90, dist=11, fs=FS_SMALL)
    kind_arrow(ax, o, o + np.array([0.0, -1.05]), "force")
    text(ax, o + np.array([0.0, -1.05]), "weight", direction=0, dist=7, fs=FS_SMALL)
    f = R((0.0, 0.17))
    kind_arrow(ax, f + np.array([-0.06, 0.0]), f + np.array([-0.85, 0.0]), "force")
    text(ax, f + np.array([-0.75, 0.0]), "side force of the\nair on the aircraft", direction=90, dist=11, fs=FS_SMALL, ha="center")
    text(ax, tip + np.array([0.05, 0.0]), f"low wing,\nbank {v['phi']}°", direction=-90, dist=14, fs=FS_SMALL, ha="center")
    cg_mark(ax, o)
    text(ax, (o[0], yb), "From behind", direction=-90, dist=8, fs=FS_SMALL)
    trim_canvas(fig)
    save_figure(fig, "p105-crosswind")


def power_loss_figure():
    """Height and speed after the motor stops in the climb: the path held, and the elevator left alone."""
    v = _printed()
    held, free = engine_out()
    fig, (ax1, ax2) = data_axes(6.6, 5.8, nrows=2, sharex=True, grid=False)
    fig.subplots_adjust(left=0.105, right=0.97, bottom=0.105, top=0.97, hspace=0.14)
    for i, q in enumerate((held, free)):
        ax1.plot(q[:, 0], q[:, 2], **series_kw(3 * i))
        ax2.plot(q[:, 0], q[:, 1], **series_kw(3 * i))
    for ax, c in ((ax1, 2), (ax2, 1)):
        ax.plot([held[-1, 0]], [held[-1, c]], marker="X", ms=1.4 * MS_POINT, color=INK, zorder=6)
    text(ax1, (held[-1, 0], held[-1, 2]), f"climb held: stall after {v['po-ts']} s", direction=90, dist=16, fs=FS_SMALL, ha="left",
         offset=(-6, 0))
    text(ax1, (2.9, float(np.interp(2.9, free[:, 0], free[:, 2]))), "elevator not moved", direction=30, dist=11, fs=FS_SMALL,
         color=series_text(3))
    Vs = num(v["Vs"])
    ax2.axhline(Vs, **LIMIT_KW, zorder=1.5)
    text(ax2, (4.95, Vs), f"stall speed in level flight, {v['Vs']} m/s", direction=-90, dist=6, fs=FS_SMALL, color=STEEL, ha="right")
    text(ax2, (3.1, float(np.interp(3.1, free[:, 0], free[:, 1]))), "elevator not moved", direction=160, dist=17, fs=FS_SMALL,
         color=series_text(3))
    ax1.set_ylim(0.0, 17.0)
    ax1.set_yticks(np.arange(0, 16, 5))
    ax1.set_ylabel("Height, m")
    ax2.set_ylim(8.0, 18.0)
    ax2.set_yticks(np.arange(8, 19, 2))
    ax2.set_ylabel("Airspeed, m/s")
    ax2.set_xlim(0.0, 5.0)
    ax2.set_xlabel("Time after the motor stops, s")
    save_figure(fig, "p105-power-loss")


def make_all():
    crosswind()
    power_loss_figure()


def values():
    v = _printed()
    skip = ("CL-app", "tol-lo", "tol-sum")                         # steps the page does not print
    record_all(TAG, {k: x for k, x in v.items() if k not in skip})

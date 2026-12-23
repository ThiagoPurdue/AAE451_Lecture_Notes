"""Figures and values of 11.3 Comparing and deciding (notes/chapter-11/comparing-and-learning.md).

Two figures: the ground roll from the predicted to the measured value, one cause at a time, and five
takeoffs before and after the correction to one condition. The numbers are example.compare() and
takeoffs() of chapter_11/example.py: the model of Chapter 9 with the weighed mass, center of gravity
and the density of the day, and the values the steps of page 11.2 took from the synthetic log.
"""
import math
import os

import numpy as np

from chapter_11.style import *
from chapter_11 import example as M
from chapter_11 import p112_from_log_to_value as P112
from chapter_9 import example as X
from chapter_9.example import num

TAG = "p113"
MINUS = "−"
SETUP = (11.2, 9.8, 9.4)               # min, three timed assemblies (invented)
# the tolerance of each prediction, stated before the flight on page 11.1, percent of the as-built value
ROWS = (("s", 1, 20), ("V_lo", 1, 10), ("t_climb", 1, 15), ("T3", 0, 5), ("P", 1, 15), ("E3", 2, 15), ("P_max", 0, 10), ("V_td", 1, 10),
        ("nL", 2, None), ("thr", 2, None))
MEAS = dict(s="s_roll", V_lo="V_lo", t_climb="t_climb", T3="T3", P="P_line", E3="E3", P_max="P_max", V_td="V_td", nL="n_td")
_CACHE = {}


def sgn(x, nd):
    s = fmt_dec(x, nd, MINUS)
    return ("+" + s) if num(s) > 0 else s


def _printed():
    if _CACHE:
        return _CACHE
    v = {}
    c = M.compare()
    r, pr, bu, fl = c["meas"], c["pred"], c["built"], c["flown"]
    q2 = P112._printed()
    # ---- the three columns
    for k, nd, tol in ROWS:
        v[f"p-{k}"], v[f"b-{k}"] = fmt_dec(pr[k], nd), fmt_dec(bu[k], nd)
        v[f"m-{k}"] = fmt_dec(r[MEAS[k]] if k in MEAS else r["thr_line"] / 100.0, nd)
        v[f"d1-{k}"] = sgn(100.0 * (num(v[f"b-{k}"]) - num(v[f"p-{k}"])) / num(v[f"p-{k}"]), 0)
        v[f"d2-{k}"] = sgn(100.0 * (num(v[f"m-{k}"]) - num(v[f"b-{k}"])) / num(v[f"b-{k}"]), 0)
        if tol:                                   # the difference before rounding decides, not the printed whole percent
            v[f"in-{k}"] = "yes" if abs(100.0 * (r[MEAS[k]] / bu[k] - 1.0)) <= tol else "no"
    v["d2-E3"] = sgn(100.0 * (num(v["m-E3"]) - num(v["b-E3"])) / num(v["b-E3"]), 1)      # so close to its 15% that it needs a decimal
    assert v["in-E3"] == "no" and v["in-P"] == "yes" and num(v["d2-E3"]) > 15.0
    for a, b in (("m-s", "s-roll"), ("m-V_lo", "V-lo"), ("m-t_climb", "t-climb"), ("m-E3", "E3"), ("m-P_max", "Pmax"), ("m-V_td", "V-td"), ("m-nL", "n-td"), ("m-P", "P-line")):
        assert v[a] == q2[b], f"page 11.3 repeats page 11.2: {a} {v[a]} against {q2[b]}"
    v["M"], v["M0"] = fmt_dec(M.WB["M"], 3), fmt_dec(X.M, 3)
    v["rho"] = fmt_dec(M.RHO, 3)
    # ---- theory first: how four results should change with the mass and with the air density
    v["rm"] = fmt_dec(num(v["M"]) / num(v["M0"]), 3)
    v["sig"] = fmt_dec(num(v["rho"]) / X.RHO0, 3)
    rm, sig = num(v["rm"]), num(v["sig"])
    up = lambda x: sgn(100.0 * (x - 1.0), 1)                                 # noqa: E731
    # the drag on a line of the lap, split into its two parts at 16 m/s
    q16 = 0.5 * X.RHO0 * X.V_TURN ** 2 * X.S
    v["Dp"], v["Di"] = fmt_dec(q16 * X.CD0, 2), fmt_dec(q16 * X.K_IND * (X.W / q16) ** 2, 2)
    Dp, Di = num(v["Dp"]), num(v["Di"])
    # thrust and drag at the best rate of climb
    y = X.climb()
    v["Tc"], v["Dc"] = fmt_dec(y["y"]["T"], 1), fmt_dec(X.drag(y["Vy"])[0], 1)
    Tc, Dc = num(v["Tc"]), num(v["Dc"])
    th = dict(Vs=(math.sqrt(rm), 1.0 / math.sqrt(sig)), s=(rm ** 2, 1.0 / sig ** 2),
              P=((Dp + Di * rm ** 2) / (Dp + Di), (Dp * sig + Di / sig) / (Dp + Di)),
              rc=(1.0 / rm, (Tc * sig - Dc) / (Tc - Dc)))
    v["vs0"], v["vs1"] = fmt_dec(pr["Vs"], 2), fmt_dec(bu["Vs"], 2)
    v["rc0"], v["rc1"] = fmt_dec(100.0 / num(v["p-t_climb"]), 2), fmt_dec(100.0 / num(v["b-t_climb"]), 2)
    code = dict(Vs=(v["vs0"], v["vs1"]), s=(v["p-s"], v["b-s"]), P=(v["p-P"], v["b-P"]), rc=(v["rc0"], v["rc1"]))
    # both changes in the relation at once; the product of the two columns, except for the two terms of the drag
    both = {key: fm * fr for key, (fm, fr) in th.items()}
    both["P"] = (Dp * sig + Di * rm ** 2 / sig) / (Dp + Di)
    for key, (fm, fr) in th.items():
        v[f"th-{key}-m"], v[f"th-{key}-r"], v[f"th-{key}-b"] = up(fm), up(fr), up(both[key])
        v[f"th-{key}-c"] = up(num(code[key][1]) / num(code[key][0]))
    v["rm2"], v["sig2"] = fmt_dec(rm ** 2, 3), fmt_dec(1.0 / sig ** 2, 3)
    v["th-s-f"] = fmt_dec(num(v["rm2"]) * num(v["sig2"]), 2)
    with M.aircraft(M.WB["mac"]) as A:
        T1 = A.full(y["Vy"], "ref", M.RHO)["T"]
    v["T-drop"] = fmt_dec(100.0 * (1.0 - T1 / y["y"]["T"]), 0)
    v["rho-drop"] = fmt_dec(100.0 * (1.0 - sig), 0)
    # ---- the ground roll, step by step
    steps = dict(c["roll"])
    prev = num(v["p-s"])
    order = [("mass", "mass"), ("density", "rho"), ("wind", "wind"), ("pack", "pack"), ("liftoff speed", "vlo"), ("grass", "mu")]
    for name, key in order:
        v[f"s-{key}"] = fmt_dec(steps[name], 1)
        v[f"ds-{key}"] = sgn(num(v[f"s-{key}"]) - prev, 1)
        prev = num(v[f"s-{key}"])
    assert v["s-rho"] == v["b-s"]
    v["ds-left"] = sgn(num(v["m-s"]) - prev, 1)
    v["head"] = q2["head"]
    v["k-lo"] = fmt_dec(c["k_lo"], 2)
    v["V-lo-m"] = v["m-V_lo"]
    # ---- the rolling friction from the roll to a stop
    v["dec"], v["Vg-ro"] = fmt_dec(r["dec"], 2), fmt_dec(r["Vg_ro"], 1)
    v["V-ro"] = fmt_dec(num(v["Vg-ro"]) + num(v["head"]), 1)
    v["S"] = fmt_dec(X.S, 3)
    v["qS"] = fmt_dec(0.5 * num(v["rho"]) * num(v["V-ro"]) ** 2 * num(v["S"]), 2)
    v["clg"] = fmt_dec(c["cl_g"], 3)
    v["cdg"] = fmt_dec(X.CD0 + X.K_IND * c["cl_g"] ** 2, 4)
    v["L-ro"], v["D-ro"] = fmt_dec(num(v["qS"]) * num(v["clg"]), 2), fmt_dec(num(v["qS"]) * num(v["cdg"]), 2)
    v["W"] = fmt_dec(num(v["M"]) * X.G, 2)
    v["mu"] = fmt_dec((num(v["M"]) * num(v["dec"]) - num(v["D-ro"])) / (num(v["W"]) - num(v["L-ro"])), 3)
    close_to(num(v["mu"]), c["mu"], 0.0011, "the printed rolling friction")
    v["pull"] = fmt_dec(M.PULL["old"], 1)
    v["mu-pull"] = fmt_dec(num(v["pull"]) / num(v["W"]), 3)
    # ---- the energy of three laps, step by step
    v["E-V"], v["E-w"] = fmt_dec(c["lap_V"]["E"], 2), fmt_dec(c["lap_w"]["E"], 2)
    v["dE-b"] = sgn(num(v["b-E3"]) - num(v["p-E3"]), 2)
    v["dE-V"] = sgn(num(v["E-V"]) - num(v["b-E3"]), 2)
    v["dE-w"] = sgn(num(v["E-w"]) - num(v["E-V"]), 2)
    v["dE-left"] = sgn(num(v["m-E3"]) - num(v["E-w"]), 2)
    v["dE-left-pct"] = fmt_dec(100.0 * (num(v["m-E3"]) - num(v["E-w"])) / num(v["E-w"]), 0)
    v["T-w"] = fmt_dec(c["lap_w"]["t"], 0)
    v["V"], v["w"] = q2["V"], q2["w"]
    v["line"] = fmt_dec(X.LINE, 0)
    v["leg-w"], v["leg-e"] = q2["leg-w"], q2["leg-e"]                 # the ground speeds measured on the lines
    v["t-up"] = fmt_dec(num(v["line"]) / num(v["leg-w"]), 1)
    v["t-dn"] = fmt_dec(num(v["line"]) / num(v["leg-e"]), 1)
    v["t-calm"] = fmt_dec(2.0 * num(v["line"]) / num(v["V"]), 1)
    v["t-two"] = fmt_dec(num(v["t-up"]) + num(v["t-dn"]), 1)
    v["t-pct"] = fmt_dec(100.0 * (num(v["t-two"]) - num(v["t-calm"])) / num(v["t-calm"]), 0)
    v["Pmod"], v["Pav"] = fmt_dec(c["P_model"], 1), fmt_dec(X.P_AVIONICS, 1)
    v["Dmod"] = fmt_dec(c["D_air"], 2)
    v["P-pct"] = fmt_dec(100.0 * (num(v["m-P"]) - num(v["Pmod"])) / num(v["Pmod"]), 0)
    v["Dmeas"] = fmt_dec(num(v["Dmod"]) * (num(v["m-P"]) - num(v["Pav"])) / (num(v["Pmod"]) - num(v["Pav"])), 2)
    v["q-line"] = fmt_dec(0.5 * num(v["rho"]) * num(v["V"]) ** 2 * num(v["S"]), 1)
    v["dcd0"] = fmt_dec((num(v["Dmeas"]) - num(v["Dmod"])) / num(v["q-line"]), 4)
    close_to(num(v["dcd0"]), c["dcd0"], 0.0004, "the added drag from the printed ratio of the powers")
    v["cd0"] = fmt_dec(X.CD0, 4)
    v["cd0-new"] = fmt_dec(num(v["cd0"]) + num(v["dcd0"]), 4)
    v["cd0-pct"] = fmt_dec(100.0 * num(v["dcd0"]) / num(v["cd0"]), 0)
    v["dcd0-code"] = fmt_dec(c["dcd0"], 4)
    # ---- the correction to one condition, and the five takeoffs
    v["s-test"] = v["s-mu"]
    v["s-day"] = fmt_dec(c["s_ref"]["day"], 1)
    v["s-corr"] = fmt_dec(num(v["m-s"]) * num(v["s-day"]) / num(v["s-test"]), 1)
    v["s-sl"] = fmt_dec(c["s_ref"]["grass"], 1)
    v["s-corr-sl"] = fmt_dec(num(v["m-s"]) * num(v["s-sl"]) / num(v["s-test"]), 1)
    v["s-req"] = fmt_dec(c["s_ref"]["req"], 1)
    v["s-corr-req"] = fmt_dec(num(v["m-s"]) * num(v["s-req"]) / num(v["s-test"]), 1)
    V_lo, w = num(v["m-V_lo"]), num(v["head"])
    v["s-hand"] = fmt_dec(num(v["m-s"]) * (V_lo / (V_lo - w)) ** 2, 1)
    v["s-calm"] = fmt_dec(c["s_calm"], 1)
    v["s-calm-corr"] = fmt_dec(num(v["m-s"]) * num(v["s-calm"]) / num(v["s-test"]), 1)
    tk = M.takeoffs()
    v["ref5"] = fmt_dec(tk["ref"], 1)
    for i, q in enumerate(tk["rows"]):
        v[f"to-w-{i}"], v[f"to-k-{i}"] = fmt_dec(q["wind"], 1), fmt_dec(q["k_lo"], 2)
        v[f"to-s-{i}"], v[f"to-m-{i}"] = fmt_dec(q["s"], 1), fmt_dec(q["model"], 1)
        v[f"to-c-{i}"] = fmt_dec(num(v[f"to-s-{i}"]) * num(v["ref5"]) / num(v[f"to-m-{i}"]), 1)
    raw = [num(v[f"to-s-{i}"]) for i in range(5)]
    cor = [num(v[f"to-c-{i}"]) for i in range(5)]
    v["raw-lo"], v["raw-hi"], v["cor-lo"], v["cor-hi"] = (fmt_dec(z, 1) for z in (min(raw), max(raw), min(cor), max(cor)))
    v["raw-mean"], v["cor-mean"] = fmt_dec(np.mean(raw), 1), fmt_dec(np.mean(cor), 1)
    v["raw-span"] = fmt_dec(num(v["raw-hi"]) - num(v["raw-lo"]), 1)
    v["cor-span"] = fmt_dec(num(v["cor-hi"]) - num(v["cor-lo"]), 1)
    assert v["ref5"] == v["s-day"]
    # the mean of the five at sea level, on the grass of the field and on the short grass of page 2.3
    v["mean-sl"] = fmt_dec(num(v["cor-mean"]) * num(v["s-sl"]) / num(v["ref5"]), 1)
    v["mean-req"] = fmt_dec(num(v["cor-mean"]) * num(v["s-req"]) / num(v["ref5"]), 1)
    # ---- the requirements
    v["vs-sl"] = fmt_dec(X.stall_speed(M.WB["W"]), 1)
    v["vs-13"] = fmt_dec(X.stall_speed(M.WB["W"]) * math.sqrt(1.4 / 1.3), 1)
    v["roc-fit"] = q2["roc-fit"]
    v["V-climb"] = fmt_dec(r["V_climb"], 1)
    v["gam"] = fmt_dec(math.degrees(math.asin(num(v["roc-fit"]) / num(v["V-climb"]))), 0)
    v["area"], v["area-w"] = fmt_dec(fl["area"], 0), fmt_dec(fl["area_w"], 0)
    v["area-b"], v["line-ha"] = fmt_dec(bu["area"], 0), fmt_dec(X.LINE * X.SPACING / 1.0e4, 0)
    v["lines"], v["lines-w"] = (fmt_dec(num(v[k]) / num(v["line-ha"]), 0) for k in ("area", "area-w"))
    v["Vmax"] = fmt_dec(fl["V_max"], 1)
    for i, s in enumerate(SETUP):
        v[f"setup-{i}"] = fmt_dec(s, 1)
    if os.environ.get("TABLES"):
        for k in sorted(v):
            print(f"{k:28s} {v[k]}")
    _CACHE.update(v)
    return v


# ================================================================================ figures
def roll_steps():
    """The ground roll from the predicted to the measured value: one cause at a time, as floating bars."""
    v = _printed()
    c = M.compare()
    names = [("Predicted", None), ("Mass", "mass"), ("Air density", "rho"), ("As built", None), ("Headwind", "wind"), ("Full pack", "pack"),
             ("Liftoff speed", "vlo"), ("Longer grass", "mu"), ("Not explained", "left"), ("Measured", None)]
    vals = {"Predicted": num(v["p-s"]), "As built": num(v["b-s"]), "Measured": num(v["m-s"])}
    fig, ax = data_axes(6.5, 5.0, grid=False)
    fig.subplots_adjust(left=0.245, right=0.965, bottom=0.115, top=0.985)
    level = 0.0
    n = len(names)
    ends = []
    for i, (name, key) in enumerate(names):
        y = n - 1 - i
        if key is None:
            ax.barh([y], [vals[name]], height=0.62, color=PASS_FILL, edgecolor=INK, lw=1.2, zorder=3)
            level = vals[name]
            text(ax, (level, y), f"{fmt_dec(level, 1)} m", direction=0, dist=5, backing=False)
        else:
            d = num(v[f"ds-{key}"])
            ax.barh([y], [abs(d)], left=min(level, level + d), height=0.62, color=_steel(), edgecolor=INK, lw=0.9, zorder=3)
            x = max(level, level + d)
            text(ax, (x, y), f"{v[f'ds-{key}']} m", direction=0, dist=5, backing=False)
            level += d
        ends.append(level)
        if i < n - 1:
            ax.plot([level, level], [y - 0.31, y - 0.69], color=INK, lw=0.8, zorder=2)
    ax.set_yticks(range(n - 1, -1, -1), [a for a, _ in names])
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0.0, 35.0)
    ax.set_ylim(-0.6, n - 0.4)
    ax.set_xlabel("Ground roll, m")
    close_to(ends[3], num(v["b-s"]), 0.051, "the first steps end at the aircraft as built")
    close_to(ends[-2], num(v["m-s"]), 0.051, "the steps end at the measured value")
    close_to(c["roll"][-1][1], num(v["s-mu"]), 0.051, "the model in the conditions of the flight")
    save_figure(fig, "p113-roll-steps")


def _steel():
    import matplotlib.colors as mc
    return mc.to_rgba(STEEL, 0.35)


def takeoffs_fig():
    """Five takeoffs, as measured and corrected to calm air, a nominal pack and one liftoff speed."""
    v = _printed()
    fig, ax = data_axes(6.5, 3.9, grid=False)
    fig.subplots_adjust(left=0.10, right=0.975, bottom=0.15, top=0.975)
    x = np.arange(5) + 1
    raw = np.array([num(v[f"to-s-{i}"]) for i in range(5)])
    cor = np.array([num(v[f"to-c-{i}"]) for i in range(5)])
    ax.plot([0.5, 6.1], [X.S_TO_REQ] * 2, zorder=2, **LIMIT_KW)
    text(ax, (6.05, X.S_TO_REQ), "limit, 30 m", direction=-90, dist=4, ha="right", color=STEEL, backing=False)
    for xi, a, b in zip(x, raw, cor):
        arrow(ax, (xi, a + 0.9), (xi, b - 0.9), color=STEEL, lw=0.9, head="small", zorder=3)
    ax.plot(x, raw, "o", ms=8, color=INK, zorder=5)
    ax.plot(x, cor, "s", ms=8, mfc="white", mec=INK, mew=1.6, color=INK, zorder=5)
    for i in range(5):
        text(ax, (x[i], raw[i]), f"wind {v[f'to-w-{i}']}", direction=-90, dist=8, backing=False)
    text(ax, (5.15, raw[4]), "measured", direction=0, dist=4, backing=False, ha="left")
    text(ax, (5.15, cor[4]), "corrected", direction=0, dist=4, backing=False, ha="left")
    ax.set_xlim(0.5, 6.1)
    ax.set_ylim(0.0, 40.0)
    ax.set_xticks(x)
    ax.set_xlabel("Takeoff (wind along the runway in m/s)")
    ax.set_ylabel("Ground roll, m")
    assert np.ptp(cor) < 0.35 * np.ptp(raw), "the correction removes most of the spread"
    save_figure(fig, "p113-takeoffs")


def make_all():
    roll_steps()
    takeoffs_fig()


# steps between two printed values: checked here, not printed on the page
UNPRINTED = {"dcd0-code", "S"}


def values():
    record_all(TAG, {k: s for k, s in _printed().items() if k not in UNPRINTED})

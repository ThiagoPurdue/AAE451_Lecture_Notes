"""Figures and values of 11.1 Before the flight (notes/chapter-11/before-the-flight.md).

Three figures: the way from a requirement to an outcome (a flow chart), the finished aircraft on
three scales (to scale, from the side), and the share of a touchdown peak that a log can miss
against its sample rate. The numbers are the weighing, the air of the day, the predictions and the
checks of chapter_11/example.py. The scale readings, the day and the bench readings are invented.
"""
import math
import os

import numpy as np
from matplotlib.patches import Rectangle

from chapter_11.style import *
from chapter_11 import example as M
from chapter_9 import example as X
from chapter_9 import p94_validation as P94
from chapter_9.example import num
from chapter_8 import example as E8
from chapter_8.p83_landing_gear import _prop, _seam, draw_gear
from chapter_7.drawing7 import side, FIN_STUB
from chapter_2.drawing2 import cg_mark

TAG = "p111"
MINUS = "−"
RATES = (10.0, 25.0, 50.0, 400.0)                   # Hz, the sample rates of the table
# invented bench readings of the current check: the clamp meter, the log, and the scale set before it
BENCH = dict(meter=10.2, log=9.6, scale=24.0, volt_meter=16.12, volt_log=16.05)


def missed(rate):
    """The largest share of a half-sine peak that samples at `rate` can miss: the two samples nearest
    the peak are each half an interval away from it. One, when an interval is longer than the pulse."""
    a = M.OMEGA_G / (2.0 * rate)
    return 1.0 - math.cos(a) if a < 0.5 * math.pi else 1.0


def stop_distance(w, rho, V, mu):
    """Distance over the ground from the speed V to rest with the throttle closed, calm air, m."""
    cd = X.CD0 + X.K_IND * X.CL_G ** 2
    m, x, dt = w / X.G, 0.0, 0.002
    while V > 0.0:
        q = 0.5 * rho * V * V * X.S
        a = (q * cd + mu * max(w - q * X.CL_G, 0.0)) / m
        x += V * dt
        V -= a * dt
    return x


_CACHE = {}


def _printed():
    if _CACHE:
        return _CACHE
    v = {}
    wb, c = M.WB, M.compare()
    # ---- the weighing
    for i, r in enumerate(wb["rows"]):
        v[f"gross-{i}"], v[f"tare-{i}"] = fmt_dec(r["gross"], 3), fmt_dec(r["tare"], 3)
        v[f"net-{i}"] = fmt_dec(num(v[f"gross-{i}"]) - num(v[f"tare-{i}"]), 3)
        v[f"x-{i}"] = fmt_dec(r["x"], 3)
        v[f"mom-{i}"] = fmt_dec(num(v[f"net-{i}"]) * num(v[f"x-{i}"]), 4)
    v["M"] = fmt_dec(sum(num(v[f"net-{i}"]) for i in range(3)), 3)
    v["mom"] = fmt_dec(sum(num(v[f"mom-{i}"]) for i in range(3)), 4)
    v["xcg"] = fmt_dec(num(v["mom"]) / num(v["M"]), 4)
    close_to(num(v["xcg"]), wb["x"], 6e-5, "the printed center of gravity")
    v["lemac"], v["mac"] = fmt_dec(E8.X_LEMAC, 3), fmt_dec(E8.MAC, 3)
    v["mac-pct"] = fmt_dec(100.0 * (num(v["xcg"]) - num(v["lemac"])) / num(v["mac"]), 1)
    close_to(num(v["mac-pct"]), 100.0 * wb["mac"], 0.06, "percent of the mean chord")
    v["np"] = fmt_dec(X.E8.N5("x_np"), 3)
    v["sm"] = fmt_dec(num(v["np"]) - num(v["mac-pct"]) / 100.0, 3)
    v["frac"] = fmt_dec(num(v["mac-pct"]) / 100.0, 3)
    close_to(num(v["sm"]), wb["SM"], 6e-4, "static margin of the weighed aircraft")
    v["half"] = fmt_dec(E8.GEAR["track"] / 2.0, 2)
    v["dlat"] = fmt_dec(num(v["net-2"]) - num(v["net-1"]), 3)
    v["x-drawn"], v["x-off-mm"] = fmt_dec(E8.GEAR["x_m"], 3), fmt_dec(1000.0 * (num(v["x-1"]) - E8.GEAR["x_m"]), 0)
    v["y-mm"] = fmt_dec(1000.0 * num(v["dlat"]) * num(v["half"]) / num(v["M"]), 1)
    for i, (m, x) in enumerate(wb["repeats"]):
        v[f"rep-M-{i}"], v[f"rep-x-{i}"] = fmt_dec(m, 3), fmt_dec(x, 4)
    v["rep-spread"] = fmt_dec(1000.0 * (max(num(v[f"rep-x-{i}"]) for i in range(3)) - min(num(v[f"rep-x-{i}"]) for i in range(3))), 1)
    v["M0"], v["x0"] = fmt_dec(X.M, 3), fmt_dec(X.LOADED["cg"][0], 4)
    v["dM-g"] = fmt_dec(1000.0 * (num(v["M"]) - num(v["M0"])), 0)
    v["dM-pct"] = fmt_dec(100.0 * (num(v["M"]) - num(v["M0"])) / num(v["M0"]), 1)
    v["mom0"] = fmt_dec(num(v["M0"]) * num(v["x0"]), 4)
    v["x-added"] = fmt_dec((num(v["mom"]) - num(v["mom0"])) / (num(v["dM-g"]) / 1000.0), 2)
    v["pct0"] = fmt_dec(100.0 * X.XCG, 1)
    v["sm0"] = fmt_dec(X.LOADED["SM"], 3)
    v["dx-mm"] = fmt_dec(1000.0 * (num(v["xcg"]) - num(v["x0"])), 1)
    v["M-parts"], v["x-parts"] = fmt_dec(wb["M_parts"], 3), fmt_dec(wb["x_parts"], 4)
    v["x-gap-mm"] = fmt_dec(1000.0 * (num(v["xcg"]) - num(v["x-parts"])), 1)
    base = {r["name"]: r["m"] for r in X.MP["rows"]}
    for k, d in M.HEAVIER.items():
        key = k.lower().replace(",", "").replace(" ", "-")
        v[f"part0-{key}"], v[f"part-{key}"] = fmt_dec(base[k], 0), fmt_dec(num(fmt_dec(base[k], 0)) + d, 0)
        v[f"partd-{key}"] = fmt_dec(d, 0)
    v["parts-sum"] = fmt_dec(sum(M.HEAVIER.values()), 0)
    assert v["parts-sum"] == v["dM-g"], "the heavier parts add up to the difference of the two masses"
    # ---- the air of the day
    v["p"], v["T"] = fmt_dec(M.DAY["p"], 0), fmt_dec(M.DAY["T_C"], 0)
    v["T-K"] = fmt_dec(M.DAY["T_C"] + 273.15, 2)
    v["R"] = fmt_dec(M.R_AIR, 2)
    v["rho"] = fmt_dec(num(v["p"]) / (num(v["R"]) * num(v["T-K"])), 3)
    v["sigma"] = fmt_dec(num(v["rho"]) / X.RHO0, 3)
    # ---- the predictions, and the tolerance the team states for each
    p = c["pred"]
    v["pr-s"], v["pr-vlo"] = fmt_dec(p["s"], 1), fmt_dec(p["V_lo"], 1)
    v["pr-tc"], v["pr-T3"] = fmt_dec(p["t_climb"], 1), fmt_dec(p["T3"], 0)
    v["pr-P"], v["pr-E3"] = fmt_dec(p["P"], 1), fmt_dec(p["E3"], 2)
    v["pr-Pmax"], v["pr-Vtd"] = fmt_dec(p["P_max"], 0), fmt_dec(p["V_td"], 1)
    v["k-touch"] = fmt_dec(M.K_TOUCH, 2)
    v["pr-nL"], v["pr-thr"] = fmt_dec(p["nL"], 2), fmt_dec(p["thr"], 2)
    v["pr-de"] = fmt_dec(p["de"], 1, MINUS)
    v["pr-worst"] = fmt_dec(P94.worst("s_mu")["s_mu"], 1)
    v["tol-roll"] = fmt_dec(100.0 * (num(v["pr-worst"]) - num(v["pr-s"])) / num(v["pr-s"]), 0)
    # ---- the sample rate that keeps a touchdown peak
    v["k"], v["f-gear"] = fmt_dec(M.GEAR_K, 0), fmt_dec(M.OMEGA_G / (2.0 * math.pi), 1)
    v["om"] = fmt_dec(math.sqrt(2.0 * num(v["k"]) / num(v["M"])), 1)
    close_to(num(v["om"]), M.OMEGA_G, 0.06, "the frequency of the aircraft on its gear")
    v["half-ms"] = fmt_dec(1000.0 * math.pi / num(v["om"]), 0)
    for r in RATES:
        k = f"{r:.0f}"
        v[f"dt-{k}"] = fmt_dec(1000.0 / r, 0 if r < 400 else 1)
        v[f"per-{k}"] = fmt_dec(math.pi / M.OMEGA_G * r, 1 if r < 400 else 0)
        v[f"miss-{k}"] = fmt_dec(100.0 * missed(r), 0 if r < 400 else 1)
    v["ang-25"] = fmt_dec(math.degrees(num(v["om"]) / (2.0 * 25.0)), 1)
    v["cos-25"] = fmt_dec(1.0 - math.cos(math.radians(num(v["ang-25"]))), 2)
    # ---- the current and the voltage readings
    v["I-meter"], v["I-log"], v["A-old"] = fmt_dec(BENCH["meter"], 1), fmt_dec(BENCH["log"], 1), fmt_dec(BENCH["scale"], 1)
    v["A-new"] = fmt_dec(num(v["A-old"]) * num(v["I-meter"]) / num(v["I-log"]), 1)
    v["I-err"] = fmt_dec(100.0 * (num(v["I-meter"]) - num(v["I-log"])) / num(v["I-meter"]), 0)
    v["Vm"], v["Vl"] = fmt_dec(BENCH["volt_meter"], 2), fmt_dec(BENCH["volt_log"], 2)
    # ---- go or no-go
    b = c["built"]
    v["V-app"] = fmt_dec(b["V_app"], 1)
    v["xwind"] = fmt_dec(0.3 * num(v["V-app"]), 1)
    v["x-fwd"], v["x-aft"] = fmt_dec(E8.X_LEMAC + (E8.N5("x_np") - 0.20) * E8.MAC, 4), fmt_dec(E8.X_LEMAC + (E8.N5("x_np") - 0.10) * E8.MAC, 4)
    v["s-built"] = fmt_dec(b["s"], 1)
    stop = stop_distance(M.WB["W"], M.RHO, b["V_lo"], X.MU)
    v["s-stop"] = fmt_dec(stop, 0)
    v["s-field"] = fmt_dec(num(v["s-built"]) + num(v["s-stop"]), 0)
    v["V-lo-b"] = fmt_dec(b["V_lo"], 1)
    P_flight = b["Pt"]
    v["E-use"] = fmt_dec(X.E_USABLE, 1)
    v["P-turn-b"] = fmt_dec(P_flight, 0)
    v["E-half"] = fmt_dec(0.5 * num(v["E-use"]), 1)
    v["t-limit"] = fmt_dec(60.0 * num(v["E-half"]) / num(v["P-turn-b"]), 1)
    if os.environ.get("TABLES"):
        for k in sorted(v):
            print(f"{k:28s} {v[k]}")
    _CACHE.update(v)
    return v


# ================================================================================ figures
def chain():
    """From a requirement to an outcome, one step for each box, with the takeoff of the example."""
    fig, ax = canvas(6.5, height=4.9, xlim=(0, 100), ylim=(-2, 75))
    steps = [("Requirement", "Takeoff in at most 30 m"),
             ("Quantity", "Ground roll, start line to liftoff"),
             ("Test point", "Full throttle, short grass, calm air"),
             ("Test card", "Speeds, limits, calls, abort rule"),
             ("Log", "Velocity and vertical acceleration"),
             ("Measured value", "Corrected to the stated conditions"),
             ("Outcome", "Verified, failed, or open")]
    v = _printed()
    assert float(X.S_TO_REQ) == 30.0
    top, h, gap = 73.0, 8.2, 2.4
    y = top
    boxes = []
    for i, (a, b) in enumerate(steps):
        bx = box(ax, (17.0, y - h / 2), a, w=30.0, h=h, bold=True, fill=PASS_FILL if i in (0, 6) else BOX_FILL)
        text(ax, (36.0, y - h / 2), b, ha="left", backing=False)
        boxes.append(bx)
        if i:
            y0 = y + gap
            arrow(ax, (17.0, y0 - 0.1), (17.0, y + 0.15), lw=LW_ARROW, head="small")
        y -= h + gap
    assert len(steps) == 7
    trim_canvas(fig)
    save_figure(fig, "p111-chain")


def weighing_fig():
    """The finished aircraft on three scales, level, from the left side and to scale."""
    v = _printed()
    wb = M.WB
    xn, xm = wb["rows"][0]["x"], wb["rows"][1]["x"]
    zg = E8.Z_GROUND
    fig, ax = canvas(6.8, xlim=(-0.05, 1.10), ylim=(-0.50, 0.30))
    side(ax, 2.0 * E8.R_PROP, parts=("fin", "fuselage", "htail", "wing"), fin_top=E8.RF + FIN_STUB)
    _seam(ax)
    _prop(ax)
    draw_gear(ax, x_n=xn, x_m=xm)
    cg_mark(ax, (wb["x"], X.LOADED["cg"][2]))
    hs = 0.032
    for x in (xn, xm):
        ax.add_patch(Rectangle((x - 0.055, zg - hs), 0.110, hs, fc=PART_FILL, ec=INK, lw=1.1, zorder=3))
    floor = zg - hs
    ax.plot([-0.04, 1.08], [floor, floor], color=INK, lw=1.2, zorder=2.5)
    # the stations on the floor, from the nose
    x_dat = 0.0
    lev = [floor - 0.055, floor - 0.110, floor - 0.165]
    ax.plot([x_dat, x_dat], [floor - 0.005, lev[2] - 0.015], color=INK, lw=0.7, zorder=2)
    for x, y, lab in ((xn, lev[0], f"{v['x-0']} m"), (xm, lev[1], f"{v['x-1']} m"), (wb["x"], lev[2], f"$x_\\mathrm{{cg}}$ = {v['xcg']} m")):
        ax.plot([x, x], [floor - 0.005, y - 0.012], color=INK, lw=0.7, zorder=2)
        ln = ax.plot([x_dat, x], [y, y], color=INK, lw=LW_THIN, zorder=2.5)[0]
        rides_on(arrow(ax, (x - min(0.04, 0.8 * x), y), (x, y), lw=LW_THIN, head="small", zorder=2.6), ln)
        text(ax, (x, y), lab, direction=0, dist=6, backing=False)
    text(ax, (x_dat, lev[2] - 0.015), "nose, station 0", direction=-90, dist=4, backing=False, ha="left")
    text(ax, (xn + 0.040, zg + 0.045), f"nose scale\n{v['net-0']} kg", direction=0, dist=5, backing=False)
    text(ax, (xm + 0.040, zg + 0.045), f"main scales, left and right\n{v['net-1']} kg and {v['net-2']} kg", direction=0, dist=5, backing=False)
    close_to(wb["x"], num(v["xcg"]), 6e-5, "the drawn center of gravity")
    close_to(sum(r["net"] * (r["x"] - wb["x"]) for r in wb["rows"]), 0.0, 1e-12, "the moments balance about it")
    trim_canvas(fig)
    save_figure(fig, "p111-weighing")


def sampling():
    """The largest share of a touchdown peak that a log can miss, against its sample rate."""
    v = _printed()
    fig, ax = data_axes(6.5, 3.6)
    fig.subplots_adjust(left=0.12, right=0.975, bottom=0.16, top=0.97)
    f0 = M.OMEGA_G / math.pi                             # Hz: one interval equals the length of the pulse
    r = np.geomspace(f0, 400.0, 300)
    y = np.array([100.0 * missed(x) for x in r])
    ax.plot(np.r_[8.0, f0, r], np.r_[100.0, 100.0, y], **series_kw(0))
    ax.set_xscale("log")
    ax.set_xlim(8.0, 520.0)
    ax.set_ylim(0.0, 108.0)
    ax.set_xticks([10, 25, 50, 100, 200, 400], ["10", "25", "50", "100", "200", "400"])
    ax.xaxis.set_minor_locator(mticker.NullLocator())
    ax.set_xlabel("Sample rate, Hz")
    ax.set_ylabel("Peak missed, at most, %")
    for q in RATES:
        m = 100.0 * missed(q)
        ax.plot([q], [m], "o", ms=MS_POINT, color=INK, zorder=6)
        lab = f"{v[f'miss-{q:.0f}']}%"
        text(ax, (q, m), lab, direction=(35 if q < 400 else 90), dist=8, backing=False)
    assert missed(10.0) == 1.0 and missed(25.0) > 0.4 and missed(400.0) < 0.005
    save_figure(fig, "p111-sampling")


def make_all():
    chain()
    weighing_fig()
    sampling()


# steps between two printed values: checked here, not printed on the page
UNPRINTED = {"mac-pct", "pct0"}


def values():
    record_all(TAG, {k: s for k, s in _printed().items() if k not in UNPRINTED})

"""Figures and values of 11.2 From the log to a measured value (notes/chapter-11/from-log-to-value.md).

Five figures: the whole flight as height, speed and power against time; the ground track of the
laps; the liftoff seen by four signals; the circle through the GPS velocities, which gives the wind
and the true airspeed; and the touchdown as three sample rates record it. The log is the synthetic
log of chapter_11/example.py; every measured value comes from example.process(), which sees the
log alone.
"""
import math
import os

import numpy as np
from matplotlib.patches import Circle

from chapter_11.style import *
from chapter_11 import example as M
from chapter_9 import example as X
from chapter_9.example import num

TAG = "p112"
MINUS = "−"
STEP = 0.6                                            # s, the coarse step of the printed ground-roll table
CHARGER_mAh = 1100                                    # mAh the charger put back after the flight (invented)
_CACHE = {}


def _printed():
    if _CACHE:
        return _CACHE
    v = {}
    r = M.process()
    log = M.make_log()
    # ---- the differences given to the simulated aircraft that are printed (the rest is only found)
    v["w-hand"], v["from-hand"] = fmt_dec(M.ANEMOMETER["w"], 1), fmt_dec(M.ANEMOMETER["from_deg"], 0)
    v["M"] = fmt_dec(M.WB["M"], 3)
    # ---- the events, log time in seconds
    for k, t in dict(start=r["t0"], lo=r["t_lo"], h=r["t_h"], l0=r["cross"][0], l1=r["cross"][1], l2=r["cross"][2], l3=r["cross"][3],
                     td=r["t_td"], stop=r["t_stop"], vz=r["t_vz"], ba=r["t_baro"], pmax=r["t_Pmax"]).items():
        v[f"t-{k}"] = fmt_dec(t, 1)
    v["t-lo-2"], v["t-vz-2"], v["t-ba-2"] = fmt_dec(r["t_lo"], 2), fmt_dec(r["t_vz"], 2), fmt_dec(r["t_baro"], 2)
    # ---- the ground roll: the samples of the ground speed every STEP seconds, and the sum
    K = log["XKF1"]
    Vg = np.hypot(K["VE"], K["VN"])
    ts = list(np.arange(r["t0"], r["t_lo"], STEP)) + [r["t_lo"]]
    total = 0.0
    for i, t in enumerate(ts):
        v[f"roll-t-{i}"] = fmt_dec(t - r["t0"], 2)
        v[f"roll-V-{i}"] = fmt_dec(float(np.interp(t, K["t"], Vg)), 2)
        if i:
            step = 0.5 * (num(v[f"roll-V-{i}"]) + num(v[f"roll-V-{i-1}"])) * (num(v[f"roll-t-{i}"]) - num(v[f"roll-t-{i-1}"]))
            v[f"roll-d-{i}"] = fmt_dec(step, 2)
            total += num(v[f"roll-d-{i}"])
            v[f"roll-s-{i}"] = fmt_dec(total, 2)
    v["s-coarse"] = fmt_dec(total, 1)
    v["s-roll"], v["s-vz"], v["s-ba"], v["s-gps"] = (fmt_dec(r["roll"][k], 1) for k in ("acc", "vz", "baro", "gps"))
    assert abs(num(v["s-coarse"]) - num(v["s-roll"])) < 0.35
    v["dt-roll"] = fmt_dec(r["t_lo"] - r["t0"], 2)
    v["Vg-lo"] = fmt_dec(r["Vg_lo"], 1)
    v["per-tenth"] = fmt_dec(0.1 * num(v["Vg-lo"]), 2)
    v["sd-roll"], v["sd-air"] = fmt_dec(r["sd_roll"], 2), fmt_dec(r["sd_air"], 2)
    v["sd-half"] = fmt_dec(0.5 * (num(v["sd-roll"]) + num(v["sd-air"])), 2)
    v["dip"] = fmt_dec(-r["baro_dip"], 1)
    v["delay"] = fmt_dec(M.GPS_DELAY, 2)
    v["s-delay"] = fmt_dec(num(v["Vg-lo"]) * num(v["delay"]), 1)
    v["e-gps"] = fmt_dec(100.0 * (num(v["s-gps"]) - num(v["s-roll"])) / num(v["s-roll"]), 0, MINUS)
    v["e-ba"] = fmt_dec(100.0 * (num(v["s-ba"]) - num(v["s-roll"])) / num(v["s-roll"]), 0)
    # ---- the climb
    v["t-h-2"] = fmt_dec(r["t_h"], 2)
    v["t-climb"] = fmt_dec(num(v["t-h-2"]) - num(v["t-lo-2"]), 1)
    close_to(num(v["t-climb"]), r["t_climb"], 0.06, "the time to 100 m from the printed times")
    v["roc"] = fmt_dec(100.0 / num(v["t-climb"]), 2)
    v["roc-fit"] = fmt_dec(r["roc_fit"], 2)
    # ---- the laps
    v["lap"] = fmt_dec(M.LAP, 0)
    for i, q in enumerate(r["laps"]):
        v[f"lap-t-{i}"], v[f"lap-d-{i}"], v[f"lap-h-{i}"] = fmt_dec(q["t"], 1), fmt_dec(q["d"], 0), fmt_dec(q["h"], 1)
        v[f"lap-r-{i}"], v[f"lap-P-{i}"], v[f"lap-E-{i}"] = fmt_dec(q["read"], 2), fmt_dec(q["P"], 1), fmt_dec(q["E"], 2)
        v[f"lap-V-{i}"] = fmt_dec(num(v[f"lap-d-{i}"]) / num(v[f"lap-t-{i}"]), 2)
    v["T3"] = fmt_dec(sum(num(v[f"lap-t-{i}"]) for i in range(3)), 1)
    v["d3"] = fmt_dec(sum(num(v[f"lap-d-{i}"]) for i in range(3)), 0)
    v["h3"], v["h3-gps"], v["gps-off"] = fmt_dec(r["h3"], 1), fmt_dec(r["h3_gps"], 1), fmt_dec(r["h_gps_off"], 0)
    close_to(num(v["T3"]), r["T3"], 0.11, "the three lap times add up")
    close_to(num(v["d3"]), r["d3"], 1.6, "the three lap distances add up")
    v["Vg3"] = fmt_dec(num(v["d3"]) / num(v["T3"]), 2)
    v["E3"] = fmt_dec(r["E3"], 2)
    v["P3"] = fmt_dec(3600.0 * num(v["E3"]) / num(v["T3"]), 1)
    close_to(num(v["P3"]), 3600.0 * r["E3"] / r["T3"], 0.08, "energy over time is the mean power")
    close_to(sum(num(v[f"lap-E-{i}"]) for i in range(3)), num(v["E3"]), 0.011, "the laps add up")
    # ---- the electrical side
    v["Pmax"], v["Vp"], v["Ip"] = fmt_dec(r["P_max"], 0), fmt_dec(r["V_atP"], 2), fmt_dec(r["I_atP"], 1)
    close_to(num(v["Vp"]) * num(v["Ip"]), num(v["Pmax"]), 1.0, "volts times amperes")
    v["P-line"], v["P-idle"] = fmt_dec(r["P_line"], 1), fmt_dec(r["P_idle"], 1)
    v["C3"], v["V3"] = fmt_dec(r["C3"], 3), fmt_dec(r["V3"], 2)
    v["E3-nom"] = fmt_dec(num(v["C3"]) * X.V_NOM, 2)
    v["e-nom"] = fmt_dec(100.0 * (num(v["E3-nom"]) - num(v["E3"])) / num(v["E3"]), 0, MINUS)
    v["C-all"], v["C-charger"] = fmt_dec(1000.0 * r["C_all"], 0), fmt_dec(CHARGER_mAh, 0)
    v["C-ratio"] = fmt_dec(100.0 * (num(v["C-charger"]) - num(v["C-all"])) / num(v["C-all"]), 1)
    assert 0.0 < num(v["C-ratio"]) < 5.0
    # ---- the wind and the true airspeed
    v["wE"], v["wN"] = fmt_dec(r["wE"], 2), fmt_dec(r["wN"], 2)
    v["w"] = fmt_dec(math.hypot(num(v["wE"]), num(v["wN"])), 2)
    v["w-to"] = fmt_dec(math.degrees(math.atan2(num(v["wE"]), num(v["wN"]))), 0)
    v["w-from"] = fmt_dec(num(v["w-to"]) + 180.0, 0)
    V2 = r["V_true"] ** 2 - r["w"] ** 2
    v["c0"] = fmt_dec(V2, 1)
    v["V"] = fmt_dec(math.sqrt(num(v["c0"]) + num(v["wE"]) ** 2 + num(v["wN"]) ** 2), 2)
    close_to(num(v["V"]), r["V_true"], 0.006, "the true airspeed from the printed constants")
    v["n-gps"] = f"{len(r['vE']):,}"
    v["off"] = fmt_dec(float(np.max(np.abs(r["off"]))), 1)
    v["leg-w"], v["leg-e"] = fmt_dec(r["leg_w"], 2), fmt_dec(r["leg_e"], 2)
    v["V-legs"] = fmt_dec(0.5 * (num(v["leg-w"]) + num(v["leg-e"])), 2)
    v["w-legs"] = fmt_dec(0.5 * (num(v["leg-e"]) - num(v["leg-w"])), 2)
    v["bias-120"] = fmt_dec(num(v["w"]) ** 2 / (4.0 * num(v["V"])), 2)
    # ---- the density and the correction of the sensor
    v["rho"] = fmt_dec(M.RHO, 3)
    v["VE"] = fmt_dec(num(v["V"]) * math.sqrt(num(v["rho"]) / X.RHO0), 2)
    v["read"] = fmt_dec(r["read3"], 2)
    v["k"] = fmt_dec(num(v["read"]) / num(v["VE"]), 3)
    v["k-pct"] = fmt_dec(100.0 * (num(v["k"]) - 1.0), 0)
    v["ratio-old"] = fmt_dec(M.RATIO_OLD, 1)
    v["ratio-new"] = fmt_dec(num(v["ratio-old"]) / num(v["k"]) ** 2, 2)
    v["sig-rt"] = fmt_dec(math.sqrt(num(v["rho"]) / X.RHO0), 3)
    v["read-lo"], v["read-td"] = fmt_dec(r["read_lo"], 2), fmt_dec(r["read_td"], 2)
    v["V-lo"] = fmt_dec(num(v["read-lo"]) / (num(v["k"]) * num(v["sig-rt"])), 1)
    v["V-td"] = fmt_dec(num(v["read-td"]) / (num(v["k"]) * num(v["sig-rt"])), 1)
    v["Vg-td"] = fmt_dec(r["Vg_td"], 1)
    close_to(num(v["V-lo"]), r["V_lo"], 0.051, "the airspeed at liftoff")
    head = M.compare()["head"]
    v["head"] = fmt_dec(head, 1)
    v["V-lo-chk"] = fmt_dec(num(v["Vg-lo"]) + num(v["head"]), 1)
    v["V-td-chk"] = fmt_dec(num(v["Vg-td"]) + num(v["head"]), 1)
    v["Vs-b"] = fmt_dec(X.stall_speed(M.WB["W"], M.RHO), 1)
    v["k-td"] = fmt_dec(num(v["V-td"]) / num(v["Vs-b"]), 2)
    v["e-vg"] = fmt_dec(100.0 * (num(v["Vg-lo"]) - num(v["V-lo"])) / num(v["V-lo"]), 0, MINUS)
    # ---- the load factor
    v["n-turn"], v["phi"] = fmt_dec(r["n_turn"], 2), fmt_dec(r["roll_turn"], 1)
    v["n-phi"] = fmt_dec(1.0 / math.cos(math.radians(num(v["phi"]))), 2)
    v["n-line"] = fmt_dec(r["n_line"], 2)
    v["n-td"], v["n-50"], v["n-25"], v["n-10"], v["n-av"] = (fmt_dec(r[k], 2) for k in ("n_td", "n_td50", "n_td25", "n_td10", "n_td_av"))
    v["az-td"] = fmt_dec(num(v["n-td"]) * X.G, 2)
    v["sink"] = fmt_dec(r["sink"], 2)
    v["om"] = fmt_dec(M.OMEGA_G, 1)
    v["n-form"] = fmt_dec(1.0 + num(v["sink"]) * num(v["om"]) / X.G, 2)
    # the same formula with the sink rate that was put in
    v["n-form-in"] = fmt_dec(1.0 + num(fmt_dec(log["truth"]["touchdown"]["sink"], 2)) * num(v["om"]) / X.G, 2)
    v["e-sink"] = fmt_dec(100.0 * (num(v["sink"]) / num(fmt_dec(log["truth"]["touchdown"]["sink"], 2)) - 1.0), 0)
    v["e-25"] = fmt_dec(100.0 * (num(v["n-25"]) - num(v["n-td"])) / num(v["n-td"]), 0, MINUS)
    v["e-gs"] = fmt_dec(100.0 * (num(v["read"]) - num(v["V"])) / num(v["V"]), 0)
    v["n-design"] = fmt_dec(M.compare()["pred"]["nL"], 2)
    # ---- the values that went into the synthetic flight, and what the steps found
    ev, p = log["truth"], M.TRUTH
    c = M.compare()
    v["tr-s"], v["tr-t"] = fmt_dec(ev["liftoff"]["s"], 1), fmt_dec(ev["liftoff"]["t"], 1)
    v["tr-V"], v["tr-w"] = fmt_dec(M.READ_LAP / p["k_read"] / math.sqrt(M.SIGMA), 2), fmt_dec(M.wind_at(M.H_LAP), 2)
    v["tr-k"], v["tr-mu"], v["mu"] = fmt_dec(p["k_read"], 3), fmt_dec(p["mu"], 3), fmt_dec(c["mu"], 3)
    v["tr-sink"] = fmt_dec(ev["touchdown"]["sink"], 2)
    v["tr-Vlo"] = fmt_dec(ev["liftoff"]["V"], 1)
    if os.environ.get("TABLES"):
        for k in sorted(v):
            print(f"{k:28s} {v[k]}")
    _CACHE.update(v)
    return v


# ================================================================================ figures
def _vline(ax, x, y0=None, y1=None, **kw):
    lo, hi = ax.get_ylim()
    return ax.plot([x, x], [lo if y0 is None else y0, hi if y1 is None else y1], zorder=2.2, **{**EVENT_KW, **kw})[0]


def overview():
    """The whole flight: height, true airspeed with ground speed, and electrical power against the log time."""
    v = _printed()
    r, log = M.process(), M.make_log()
    A, B = log["ARSP"], log["BAT"]
    fig, axs = data_axes(6.5, 7.4, nrows=3, sharex=True, grid=False)
    fig.subplots_adjust(left=0.13, right=0.985, bottom=0.075, top=0.955, hspace=0.12)
    x0, x1 = 100.0, 760.0
    k = (r["tK"] > x0) & (r["tK"] < x1)
    ax = axs[0]
    ax.plot(r["tK"][k], r["h"][k], zorder=4, **series_kw(0, linewidth=1.4))
    ax.set_xlim(x0, x1)
    ax.set_ylim(0.0, 124.0)
    ax.set_yticks(range(0, 101, 25))
    ax.set_ylabel("Height, m")
    ax = axs[1]
    tA = A["t"] + 0.5                                     # the middle of the window of 1 s
    kA = (tA > x0) & (tA < x1)
    tas = r["tas"](M.moving(A["t"], A["Airspeed"], 1.0))
    ax.plot(r["tK"][k], r["Vg"][k], zorder=3, **series_kw(1, linewidth=1.4))
    ax.plot(tA[kA], tas[kA], zorder=4, **series_kw(0, linewidth=1.4))
    ax.set_ylim(0.0, 27.0)
    ax.set_yticks(range(0, 26, 5))
    ax.set_ylabel("Speed, m/s")
    ax = axs[2]
    kB = (B["t"] > x0) & (B["t"] < x1)
    ax.plot(B["t"][kB], r["P"][kB], zorder=4, **series_kw(0, linewidth=1.2))
    ax.set_ylim(0.0, 700.0)
    ax.set_yticks(range(0, 701, 100))
    ax.set_ylabel("Electrical power, W")
    ax.set_xlabel("Log time, s")
    marks = [r["t_lo"], r["t_h"]] + list(r["cross"][:4]) + [r["t_td"]]
    for a, hi in zip(axs, (None, 21.5, 560.0)):
        for m in marks:
            _vline(a, m, y1=hi)
    top = axs[0].get_ylim()[1]
    names = [(0.5 * (r["cross"][i] + r["cross"][i + 1]), f"lap {i + 1}") for i in range(3)]
    names += [(0.5 * (r["t_h"] + r["cross"][0]) + 8.0, "joining"), (0.45 * r["cross"][3] + 0.55 * r["t_td"] - 24.0, "descent")]
    for x, s in names:
        text(axs[0], (x, top), s, direction=90, dist=4, backing=False)
    text(axs[0], (r["t_lo"] - 4.0, top), "climb", direction=90, dist=4, backing=False)
    text(axs[0], (r["t_td"], top), "landing", direction=90, dist=4, backing=False)
    text(axs[1], (330.0, 24.4), "true airspeed (solid)", backing=False)
    text(axs[1], (530.0, 24.4), "ground speed (dashed)", color=series_text(1), backing=False)
    text(axs[2], (r["t_h"] + 6.0, 625.0), f"highest power, {v['Pmax']} W", ha="left", backing=False)
    close_to(float(r["P"].max()), r["P_max"], 1e-9, "the drawn peak")
    save_figure(fig, "p112-overview")


def track():
    """The ground track of the three laps seen from above, with the start line and the wind."""
    r, log = M.process(), M.make_log()
    K = log["XKF1"]
    fig, ax = canvas(6.6, xlim=(-450, 450), ylim=(-70, 175))
    a, b = r["cross"][0], r["cross"][3]
    k = (K["t"] > a) & (K["t"] < b)
    ln = ax.plot(K["PE"][k], K["PN"][k], color=INK, lw=1.4, zorder=4)[0]
    ax.plot([0, 0], [-34, 18], color=STEEL, lw=2.4, zorder=3)
    text(ax, (0, -34), "start line", direction=-90, dist=4, backing=False, color=STEEL)
    for x, y, d in ((-190, 0, -1), (190, 0, -1), (-190, 2 * X.R_TURN, 1), (190, 2 * X.R_TURN, 1)):
        rides_on(arrow(ax, (x - 14 * d, y), (x + 14 * d, y), lw=1.4, head="normal", zorder=5), ln)
    text(ax, (0, 46), f"two lines of {fmt_dec(X.LINE, 0)} m and two half turns of {fmt_dec(X.R_TURN, 0)} m radius", backing=False)
    s = 16.0
    p0 = np.array([-60.0, 138.0])
    arrow(ax, tuple(p0), (p0[0] + s * r["wE"], p0[1] + s * r["wN"]), color=text_color(2), lw=2.0, head="large")
    text(ax, tuple(p0), "wind", direction=180, dist=5, color=text_color(2), backing=False)
    text(ax, (-416, -52), "west", backing=False, ha="left")
    text(ax, (416, -52), "east", backing=False, ha="right")
    assert np.ptp(K["PE"][k]) < 2 * (M.XE + X.R_TURN) + 6.0
    trim_canvas(fig)
    save_figure(fig, "p112-track")


def liftoff():
    """The takeoff seen by four signals, with the start of the roll and three readings of the liftoff."""
    v = _printed()
    r, log = M.process(), M.make_log()
    I, Ba = log["IMU"], log["BARO"]
    x0, x1 = 117.0, 124.0
    fig, axs = data_axes(6.5, 7.6, nrows=4, sharex=True, grid=False)
    fig.subplots_adjust(left=0.13, right=0.985, bottom=0.07, top=0.955, hspace=0.14)
    ax = axs[0]
    k = (r["tK"] >= x0) & (r["tK"] <= x1)
    ax.plot(r["tK"][k], r["Vg"][k], zorder=4, **series_kw(0))
    ax.set_xlim(x0, x1)
    ax.set_ylim(0.0, 20.0)
    ax.set_yticks(range(0, 21, 5))
    ax.set_ylabel("Ground\nspeed, m/s")
    ax = axs[1]
    k = (I["t"] >= x0) & (I["t"] <= x1)
    ax.plot(I["t"][k], -I["AccZ"][k], zorder=4, **series_kw(0, linewidth=1.0))
    ax.set_ylim(-6.0, 27.0)
    ax.set_yticks(range(0, 21, 10))
    ax.set_ylabel("Minus AccZ,\nm/s²")
    ax = axs[2]
    ts, ss = r["sd"]
    k = (ts >= x0) & (ts <= x1)
    tc = I["t"] + 0.5 * M.ROLL["window"]
    sd = M.moving(I["t"], I["AccZ"], M.ROLL["window"], "sd")
    kk = (tc >= x0) & (tc <= x1)
    ax.plot(tc[kk], sd[kk], zorder=4, **series_kw(0))
    ax.set_ylim(0.0, 4.0)
    ax.set_yticks(range(0, 5, 1))
    ax.set_ylabel("Vibration,\nm/s²")
    ax.plot([x0, x1], [r["sd_half"]] * 2, zorder=2, **LIMIT_KW)
    text(ax, (x0 + 0.1, r["sd_half"]), f"halfway, {v['sd-half']}", direction=90, dist=3, ha="left", color=STEEL, backing=False)
    ax = axs[3]
    # one height: the barometer. The estimator takes its height from it, so -PD shows the same error
    k = (Ba["t"] >= x0) & (Ba["t"] <= x1)
    ax.plot(Ba["t"][k], Ba["Alt"][k] - r["base"], zorder=4, **series_kw(0))
    tt = np.linspace(x0, x1, 200)
    assert np.max(np.abs(np.interp(tt, r["tK"], r["h"]) - np.interp(tt, Ba["t"], Ba["Alt"] - r["base"]))) < 0.7, "the estimator follows the barometer"
    ax.set_ylim(-1.5, 9.0)
    ax.set_yticks(range(0, 9, 2))
    ax.set_ylabel("Height from the\nbarometer, m")
    ax.set_xlabel("Log time, s")
    for a in axs:
        for t in (r["t0"], r["t_lo"], r["t_baro"]):
            _vline(a, t)
    top = axs[0].get_ylim()[1]
    text(axs[0], (r["t0"], top), "roll starts", direction=90, dist=4, backing=False)
    text(axs[0], (r["t_lo"], top), "liftoff", direction=90, dist=4, backing=False)
    text(axs[0], (r["t_baro"], top), "1 m on the barometer", direction=90, dist=4, backing=False, offset=(14, 0))
    assert r["t0"] < r["t_lo"] < r["t_vz"] < r["t_baro"]
    save_figure(fig, "p112-liftoff")


def circle():
    """The GPS velocities of the three laps, east against north: a circle whose center is the wind."""
    v = _printed()
    r = M.process()
    fig, ax = data_axes(5.6, 5.4, grid=True)
    ax.set_aspect("equal")
    fig.subplots_adjust(left=0.13, right=0.98, bottom=0.11, top=0.98)
    ax.set_xlim(-17.0, 25.0)
    ax.set_ylim(-21.0, 21.0)
    ax.set_xticks(range(-15, 26, 5))
    ax.set_yticks(range(-20, 21, 5))
    ax.set_xlabel("Velocity to the east, m/s")
    ax.set_ylabel("Velocity to the north, m/s")
    a = np.linspace(0.0, 2.0 * math.pi, 361)
    ax.plot(r["wE"] + r["V_true"] * np.cos(a), r["wN"] + r["V_true"] * np.sin(a), zorder=3, **series_kw(1))
    ax.plot(r["vE"], r["vN"], "o", ms=2.6, color=INK, mec="none", zorder=5)
    c = (r["wE"], r["wN"])
    arrow(ax, (0.0, 0.0), c, color=text_color(2), lw=2.2, head="large")
    text(ax, (0.3, 0.2), f"wind, {v['w']} m/s", direction=-90, dist=9, color=text_color(2), backing=False)
    e = math.radians(125.0)
    tip = (c[0] + r["V_true"] * math.cos(e), c[1] + r["V_true"] * math.sin(e))
    arrow(ax, c, tip, color=INK, lw=LW_THIN, head="small", zorder=4)
    text(ax, (0.5 * (c[0] + tip[0]), 0.5 * (c[1] + tip[1])), f"true airspeed,\n{v['V']} m/s", direction=35, dist=6, backing=False, ha="left")
    close_to(float(np.mean(np.hypot(r["vE"] - c[0], r["vN"] - c[1]))), r["V_true"], 0.02, "the points lie on the circle")
    save_figure(fig, "p112-circle")


def touchdown():
    """The load factor at touchdown: the raw samples, a 25 Hz log, and a moving average of 0.2 s."""
    v = _printed()
    r, log = M.process(), M.make_log()
    R = log["ACC"]
    t0 = r["t_td"]
    x0, x1 = -0.10, 0.40
    n = -R["AccZ"] / X.G
    fig, ax = data_axes(6.5, 4.0, grid=False)
    fig.subplots_adjust(left=0.10, right=0.98, bottom=0.15, top=0.97)
    k = (R["t"] - t0 >= x0) & (R["t"] - t0 <= x1)
    ax.plot(R["t"][k] - t0, n[k], zorder=4, **series_kw(0, linewidth=1.5))
    k = (r["t25"] - t0 >= x0) & (r["t25"] - t0 <= x1)
    ax.plot(r["t25"][k] - t0, r["n25"][k], marker="s", ms=6, zorder=5, **series_kw(1, linewidth=1.5))
    av = M.moving(R["t"], n, 0.2)
    tc = R["t"] + 0.1 - t0
    k = (tc >= x0) & (tc <= x1)
    ax.plot(tc[k], av[k], zorder=3, **series_kw(2))
    ax.set_xlim(x0, x1)
    ax.set_ylim(0.0, 4.2)
    ax.set_yticks(range(0, 5))
    ax.set_xlabel("Time from touchdown, s")
    ax.set_ylabel("Load factor")
    text(ax, (0.085, 3.35), f"raw samples, 400 Hz: {v['n-td']}", ha="left", backing=False)
    text(ax, (0.085, 2.85), f"25 Hz (squares): {v['n-25']}", ha="left", color=series_text(1), backing=False)
    text(ax, (0.085, 2.35), f"average over 0.2 s (dotted): {v['n-av']}", ha="left", color=series_text(2), backing=False)
    assert r["n_td"] > r["n_td25"] > r["n_td_av"] > 1.0
    save_figure(fig, "p112-touchdown")


def make_all():
    overview()
    track()
    liftoff()
    circle()
    touchdown()


# steps between two printed values: checked here, not printed on the page
UNPRINTED = {"M", "t-vz"}


def values():
    record_all(TAG, {k: s for k, s in _printed().items() if k not in UNPRINTED})

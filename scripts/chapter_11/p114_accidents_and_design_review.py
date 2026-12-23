"""Figures and values of 11.4 Accidents and the design review
(notes/chapter-11/accidents-and-design-review.md).

Two figures: the log of the invented accident, and three candidates for the change of the design
review, with their ground roll and the area they photograph. The numbers are example.accident() and
change() of chapter_11/example.py, and values of page 11.3 that this page uses again (AGAIN).
"""
import os

import numpy as np

from chapter_11.style import *
from chapter_11 import example as M
from chapter_11 import p113_comparing_and_learning as P113
from chapter_9 import example as X
from chapter_9.example import num
from chapter_8 import example as E8

TAG = "p114"
MINUS = "−"
# values of page 11.3 printed again here
AGAIN = ("M", "W", "S", "mu", "b-s", "m-s", "s-test", "b-V_lo", "m-V_lo", "b-t_climb", "m-t_climb", "cor-mean", "area-w", "line-ha")
_CACHE = {}


def _printed():
    if _CACHE:
        return _CACHE
    q3 = P113._printed()
    v = {k: q3[k] for k in AGAIN}
    v["M0"] = q3["M0"]
    # ---- the accident
    a = M.accident()
    ev, t0 = a["ev"], a["t0"]
    for k, t in ev.items():
        v[f"a-{k}"] = fmt_dec(t0 + t, 1)
        v[f"a-{k}-rel"] = fmt_dec(num(fmt_dec(t0 + t, 1)) - num(fmt_dec(t0 + ev["drop"], 1)), 1)
    v["a-normal"] = fmt_dec(t0 - 1.0, 1)
    C = M.CRASH
    v["sync-log"], v["sync-video"] = fmt_dec(C["sync_log"], 1), fmt_dec(C["sync_video"], 1)
    v["offset"] = fmt_dec(num(v["sync-log"]) - num(v["sync-video"]), 1)
    v["imp-video"] = fmt_dec(a["imp_video"], 1)
    v["imp-check"] = fmt_dec(num(v["imp-video"]) + num(v["offset"]), 1)
    assert abs(num(v["imp-check"]) - num(v["a-impact"])) <= 0.11
    v["a-V"], v["a-n"], v["a-th"] = fmt_dec(a["V_before"], 1), fmt_dec(a["n_before"], 2), fmt_dec(a["th_before"], 1)
    v["a-h"] = fmt_dec(C["h0"], 0)
    v["a-Vs"] = fmt_dec(a["V_stall"], 1)
    v["a-kV"] = fmt_dec(num(v["a-V"]) / num(v["a-Vs"]), 2)
    v["a-nmin"] = fmt_dec(a["n_min"], 2)
    v["a-Vimp"] = fmt_dec(a["V_imp"], 1)
    v["a-thimp"] = fmt_dec(-a["th_imp"], 0)
    v["a-nlink"], v["a-nlog"] = fmt_dec(a["n_link"], 1), fmt_dec(a["n_log"], 1)
    v["a-LQ"], v["a-VS"], v["a-Volt"], v["a-I"] = str(int(a["LQ_min"])), fmt_dec(a["VS_min"], 2), fmt_dec(a["Volt_min"], 1), fmt_dec(a["I_before"], 1)
    v["up"] = fmt_dec(C["up"], 0)
    v["a-dur"] = fmt_dec(num(v["a-impact"]) - num(v["a-drop"]), 1)
    # ---- the change of the design review
    g = M.change()
    v["wheel-pull"], v["wheel-mu"] = fmt_dec(M.PULL["new"], 1), fmt_dec(g["mu_new"], 3)
    v["D0"], v["D1"] = fmt_dec(1000.0 * M.WHEEL_OLD["D"], 0), fmt_dec(1000.0 * M.WHEEL_NEW["D"], 0)
    v["dm"], v["dcd"] = fmt_dec(1000.0 * g["dm"], 0), fmt_dec(g["dcd"], 4)
    v["wheel-w"], v["wheel-k"] = fmt_dec(1000.0 * M.WHEEL_W, 0), fmt_dec(M.WHEEL_K, 2)
    v["dA"] = fmt_dec(3.0 * (num(v["D1"]) - num(v["D0"])) * num(v["wheel-w"]), 0)
    close_to(num(v["wheel-k"]) * num(v["dA"]) * 1e-6 / num(v["S"]), num(v["dcd"]), 6e-5, "the drag of the larger wheels")
    for tag, q in (("g0", g["base"]), ("g1", g["only"]), ("gm", g["moved"]), ("g2", g["full"])):
        rr, cr = q["r"], q["crit"]
        v[f"{tag}-M"], v[f"{tag}-cg"] = fmt_dec(q["M"], 3), fmt_dec(100.0 * q["mac"], 1)
        v[f"{tag}-SM"] = fmt_dec(rr["SM"], 3)
        v[f"{tag}-s"], v[f"{tag}-P"] = fmt_dec(rr["s"], 1), fmt_dec(rr["P"], 1)
        v[f"{tag}-area"], v[f"{tag}-areaw"] = fmt_dec(rr["area"], 0), fmt_dec(rr["area_w"], 0)
        v[f"{tag}-td"], v[f"{tag}-tb"], v[f"{tag}-ov"] = fmt_dec(cr["alpha_td"], 1), fmt_dec(cr["loaded"]["tipback"], 1), fmt_dec(cr["loaded"]["overturn"], 1)
        v[f"{tag}-tbe"] = fmt_dec(cr["empty"]["tipback"], 1)
        v[f"{tag}-need"] = fmt_dec(num(v[f"{tag}-td"]) + 2.0, 1)
        v[f"{tag}-prop"] = fmt_dec(1000.0 * cr["prop"], 0)
        v[f"{tag}-ms"], v[f"{tag}-VR"], v[f"{tag}-Vlo"] = fmt_dec(q["strut"]["ms"], 2), fmt_dec(q["VR"], 1), fmt_dec(rr["V_lo"], 1)
        v[f"{tag}-xm"] = fmt_dec(q["x_m"], 3)
    assert num(v["g1-tb"]) < num(v["g1-need"]) and num(v["g1-ov"]) > 63.0, "the wheels alone break two gear criteria"
    assert not g["old_legs_ok"], "on the old legs no station holds in both loadings"
    close_to(g["first_tipback"], num(v["gm-xm"]), 1e-9, "the first station with enough tip-back without the camera")
    assert num(v["gm-tbe"]) >= num(v["gm-need"]) and num(v["gm-VR"]) > num(v["gm-Vlo"]), "there the nose lifts too late"
    for q in ("loaded", "empty"):
        c2 = g["full"]["crit"]
        assert c2[q]["tipback"] >= max(c2["alpha_td"] + 2.0, 15.0) and c2[q]["overturn"] <= 63.0 and 0.08 <= c2[q]["nose"] <= 0.30, "shorter legs: " + q
        assert g["full"]["VR" if q == "loaded" else "VR_empty"] < g["full"]["r"]["V_lo"], "the nose lifts in time: " + q
    assert g["full"]["strut"]["ok"] and c2["prop"] >= 0.05, "the shorter leg and the propeller clearance"
    v["shorter"] = fmt_dec(1000.0 * M.SHORTER, 0)
    e = g["base"]["crit"]["empty"]
    v["e-tb"] = fmt_dec(e["tipback"], 1)
    assert num(v["e-tb"]) < num(v["g0-need"]), "without the camera the aircraft as built misses the tip-back criterion"
    v["e-tb0"] = fmt_dec(E8.gear()["crit"]["Without payload"]["tipback"], 1)
    v["e-need0"] = fmt_dec(num(fmt_dec(E8.gear()["crit"]["alpha_td"], 1)) + 2.0, 1)
    v["e-m0"] = fmt_dec(num(v["e-tb0"]) - num(v["e-need0"]), 1)
    v["e-m"] = fmt_dec(num(v["g0-need"]) - num(v["e-tb"]), 1)
    v["dx"] = fmt_dec(1000.0 * (M.WB["x"] - X.LOADED["cg"][0]), 0)
    v["ds-wheel"] = fmt_dec(num(v["g0-s"]) - num(v["g2-s"]), 1)
    v["dP-wheel"] = fmt_dec(num(v["g2-P"]) - num(v["g0-P"]), 1)
    line = num(v["line-ha"])                      # ha photographed in one survey line; every area is a whole number of them
    assert num(v["g0-area"]) - num(v["g2-area"]) == line == num(v["g0-areaw"]) - num(v["g2-areaw"]), "the wheels cost one line"
    for tag, q in (("gl", g["light"]), ("gc", g["clean"])):
        v[f"{tag}-s"], v[f"{tag}-P"], v[f"{tag}-SM"] = fmt_dec(q["s"], 1), fmt_dec(q["P"], 1), fmt_dec(q["SM"], 3)
        v[f"{tag}-area"], v[f"{tag}-areaw"] = fmt_dec(q["area"], 0), fmt_dec(q["area_w"], 0)
    v["gw-s"], v["gw-area"] = fmt_dec(g["both"]["s"], 0), fmt_dec(g["both"]["area"], 0)
    assert v["gl-area"] == v["g0-area"] == v["gw-area"] and num(v["gc-area"]) == num(v["g0-area"]) + line
    assert num(v["gw-s"]) < X.S_TO_REQ, "with the designed mass and the larger wheels the takeoff meets the limit on the field"
    v["dM-g"] = fmt_dec(1000.0 * (num(v["M"]) - num(v["M0"])), 0)
    if os.environ.get("TABLES"):
        for k in sorted(v):
            print(f"{k:28s} {v[k]}")
    _CACHE.update(v)
    return v


# ================================================================================ figures
def accident_fig():
    """The log of the accident: pitch demanded and flown, elevator command, load factor, airspeed and height."""
    v = _printed()
    a = M.accident()
    L, ev, t0 = a["log"], a["ev"], a["t0"]
    x0, x1 = -1.6, 5.9
    fig, axs = data_axes(6.5, 8.6, nrows=5, sharex=True, grid=False)
    fig.subplots_adjust(left=0.135, right=0.985, bottom=0.06, top=0.965, hspace=0.15)
    k = lambda t: t >= x0                                                  # noqa: E731
    A, R, I = L["ATT"], L["RCOU"], L["IMU"]
    ax = axs[0]
    ax.plot(A["t"][k(A["t"])] + t0, A["DesPitch"][k(A["t"])], zorder=3, **series_kw(1))
    ax.plot(A["t"][k(A["t"])] + t0, A["Pitch"][k(A["t"])], zorder=4, **series_kw(0))
    ax.set_xlim(t0 + x0, t0 + x1)
    ax.set_ylim(-32.0, 34.0)
    ax.set_yticks([-20, 0, 20])
    ax.set_ylabel("Pitch, deg")
    text(ax, (t0 + 3.4, 14.0), "demanded (dashed)", color=series_text(1), backing=False)
    text(ax, (t0 + 3.4, -8.5), "flown", backing=False)
    ax = axs[1]
    ax.plot(R["t"][k(R["t"])] + t0, -R["elev"][k(R["t"])], zorder=4, **series_kw(0))
    ax.set_ylim(-3.0, 32.0)
    ax.set_yticks([0, 10, 20])
    ax.set_ylabel("Up elevator\ncommand, deg")
    text(ax, (t0 + 3.4, 17.5), "at the stop: full up elevator", backing=False)
    ax = axs[2]
    H = a["L"]
    ax.plot(I["t"][k(I["t"])] + t0, I["n"][k(I["t"])], zorder=4, **series_kw(0))
    kk = (H["t"] > 0.0) & (H["t"] < 2.6)
    ax.plot(H["t"][kk] + t0, H["n"][kk], zorder=3, **series_kw(1))
    ax.set_ylim(0.0, 2.6)
    ax.set_yticks([0, 1, 2])
    ax.set_ylabel("Load factor")
    text(ax, (t0 + 2.12, 2.05), "simulator with the elevator\nconnected (dashed)", color=series_text(1), backing=False, ha="left")
    ax = axs[3]
    S_ = L["ARSP"]
    ax.plot(S_["t"][k(S_["t"])] + t0, S_["V"][k(S_["t"])], zorder=4, **series_kw(0))
    ax.plot([t0 + x0, t0 + x1], [a["V_stall"]] * 2, zorder=2, **LIMIT_KW)
    text(ax, (t0 + 3.75, a["V_stall"]), f"stall speed at 1 g, {v['a-Vs']} m/s", direction=90, dist=3, ha="center", color=STEEL, backing=False)
    ax.set_ylim(8.0, 29.0)
    ax.set_yticks([10, 15, 20, 25])
    ax.set_ylabel("True airspeed,\nm/s")
    ax = axs[4]
    B = L["BAT"]
    Z = L["XKF1"]
    ax.plot(Z["t"][k(Z["t"])] + t0, Z["h"][k(Z["t"])], zorder=4, **series_kw(0))
    ax.set_ylim(0.0, 36.0)
    ax.set_yticks([0, 10, 20, 30])
    ax.set_ylabel("Height, m")
    ax.set_xlabel("Log time, s")
    marks = [("drop", 1), ("stick", 2), ("cut", 3), ("impact", 4)]
    for one in axs:
        lo, hi = one.get_ylim()
        for key, _ in marks:
            one.plot([t0 + ev[key]] * 2, [lo, hi], zorder=2.1, **EVENT_KW)
    for key, i in marks:
        text(axs[0], (t0 + ev[key], axs[0].get_ylim()[1]), str(i), direction=90, dist=4, backing=False, weight="bold")
    assert ev["drop"] < ev["stick"] < ev["cut"] < ev["impact"] and a["n_link"] > 1.4 > a["n_log"]
    save_figure(fig, "p114-accident")


def candidates_fig():
    """Four versions of the aircraft: the ground roll on the grass of the field against the area photographed."""
    v = _printed()
    line = num(v["line-ha"])
    # name, tag, direction of the label from the point
    pts = [("as built", "g0", 0), ("larger wheels", "g2", -90), (f"{v['dM-g']} g lighter", "gl", 90), ("half the added drag", "gc", 90)]
    fig, ax = data_axes(6.0, 4.0)
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.15, top=0.975)
    y0, y1 = 10 * line, 14 * line
    ax.set_xlim(28.0, 36.0)
    ax.set_ylim(y0, y1)
    ax.set_yticks(np.arange(y0, y1 + 1.0, line))                  # one grid line for each whole survey line
    ax.set_xlabel("Ground roll on the grass of the field, m")
    ax.set_ylabel("Area photographed, calm air, ha")
    base = (num(v["g0-s"]), num(v["g0-area"]))
    ax.plot([X.S_TO_REQ] * 2, [y0, y1], zorder=2, **LIMIT_KW)
    text(ax, (X.S_TO_REQ, y0 + 1.6), "30 m", direction=180, dist=5, color=STEEL, backing=False)
    for name, tag, side in pts:
        p = (num(v[f"{tag}-s"]), num(v[f"{tag}-area"]))
        if tag != "g0":
            d = np.array([p[0] - base[0], (p[1] - base[1])])
            arrow(ax, tuple(np.array(base) + 0.10 * d), tuple(np.array(base) + 0.90 * d), color=STEEL, lw=1.0, head="small", zorder=3)
        ax.plot([p[0]], [p[1]], "o", ms=8, color=INK, mfc=(INK if tag == "g0" else "white"), mew=1.6, zorder=5)
        text(ax, p, name, direction=side, dist=8, backing=False)
    assert num(v["g2-s"]) < base[0] and num(v["g2-area"]) < base[1] and num(v["gc-area"]) > base[1]
    save_figure(fig, "p114-candidates")


def make_all():
    accident_fig()
    candidates_fig()


# steps between two printed values: checked here, not printed on the page
UNPRINTED = {"M0", "a-cut-rel", "g1-cg", "wheel-w", "e-need0", "g0-VR", "g1-VR", "g2-VR", "a-diverge-rel", "a-drop-rel", "g1-M", "g1-P", "g1-SM", "g1-s", "gc-P", "gc-areaw", "gl-P", "gl-areaw",
             "g0-xm", "g1-area", "g1-areaw", "g1-ms", "g1-xm", "g2-td", "gm-M", "gm-SM", "gm-area", "gm-areaw", "gm-cg", "gm-ms", "gm-need", "gm-ov", "gm-tb", "gm-tbe", "gm-td"}


def values():
    record_all(TAG, {k: s for k, s in _printed().items() if k not in UNPRINTED})

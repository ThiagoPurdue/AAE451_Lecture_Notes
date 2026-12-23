"""Figures and values of 10.1 The linear aerodynamic model (notes/chapter-10/aerodynamic-model.md).

Two figures: the body axes, rates and moments on three views of the example aircraft; and the
pitching moment against the lift coefficient for three centers of gravity, which all meet at zero
lift. The numbers move the pitching-moment coefficients of page 5.4 (centers of gravity assumed in
Chapter 5) to the centers of gravity of page 8.6.
"""
import json
import math
from pathlib import Path

import numpy as np

from chapter_10.style import *
from chapter_10 import example as E
from chapter_10.example import GEO, N
from chapter_9.example import num
from chapter_10.drawing10 import plan, side, rear
from chapter_2.drawing2 import cg_mark

TAG = "p101"
_HERE = Path(__file__).resolve().parent
C5 = json.loads((_HERE.parent / "chapter_5" / "values.json").read_text(encoding="utf-8"))
C8 = json.loads((_HERE.parent / "chapter_8" / "values.json").read_text(encoding="utf-8"))["mass-properties"]
C5T, C5S, C5C = C5["trim"], C5["static-stability"], C5["control-surfaces"]


def _printed():
    v = {}
    dL, dE = E.derivatives("Loaded"), E.derivatives("Without payload")
    mL, mE = E.mass("Loaded"), E.mass("Without payload")
    v["x5-L"], v["x5-E"] = C5S["xcg-fwd"], C5S["xcg-aft"]
    v["xL"], v["xE"] = fmt_dec(mL["xcg"], 4), fmt_dec(mE["xcg"], 4)
    assert fmt_dec(num(v["xL"]), 3) == C8["f-L"] and fmt_dec(num(v["xE"]), 3) == C8["f-E"], "page 8.6's fractions"
    v["dxL"], v["dxE"] = (fmt_dec(num(v["xL"]) - num(v["x5-L"]), 4), fmt_dec(num(v["xE"]) - num(v["x5-E"]), 4))
    # the coefficients page 5.4 prints (each from its own printed steps): the chain starts from them
    v["CLa"], v["CL0"], v["CLde"] = C5S["CLa"], C5T["CL0"], C5T["CLde"]
    for k in ("CLa", "CL0", "CLde"):
        close_to(num(v[k]), dL[k], 0.0011, "page 5.4's printed value is the model's " + k)
    # pitch stiffness, zero-angle moment and elevator power moved to the new center of gravity
    cma5L, cma5E = C5S["CMa-fwd"], C5S["CMa-aft"]                  # printed as magnitudes on page 5.3
    v["CMa5-L"], v["CMa5-E"] = cma5L, cma5E
    v["CMa-L"] = fmt_dec(-num(cma5L) + num(v["CLa"]) * num(v["dxL"]), 3)
    v["CMa-E"] = fmt_dec(-num(cma5E) + num(v["CLa"]) * num(v["dxE"]), 3)
    close_to(num(v["CMa-L"]), dL["CMa"], 0.0006, "the moved pitch stiffness is the build-up's")
    close_to(num(v["CMa-E"]), dE["CMa"], 0.0006, "the moved pitch stiffness is the build-up's")
    v["CM05"] = C5T["CM0"]
    v["CM0-L"] = fmt_dec(num(v["CM05"]) + num(v["CL0"]) * num(v["dxL"]), 4)
    close_to(num(v["CM0-L"]), dL["CM0"], 0.00006, "the moved zero-angle moment is the build-up's")
    v["CM0-E"] = fmt_dec(dE["CM0"], 4)
    v["CMde5"] = C5T["CMde"]
    v["CMde-L"] = fmt_dec(num(v["CMde5"]) + num(v["CLde"]) * num(v["dxL"]), 2)
    close_to(num(v["CMde-L"]), dL["CMde"], 0.0051, "the moved elevator power is the build-up's")
    v["CMde-E"] = neg(dE["CMde"], 2)
    v["SM-L"] = fmt_dec(-num(v["CMa-L"]) / num(v["CLa"]), 3)
    v["SM-E"] = fmt_dec(-num(v["CMa-E"]) / num(v["CLa"]), 3)
    assert v["SM-L"] == C8["SM-L"] and v["SM-E"] == C8["SM-E"], "page 8.6's static margins"
    v["loss-E"] = fmt_dec(100.0 * (1.0 - num(v["CMa-E"]) / num(v["CMa-L"])), 0)
    # the moment at zero lift does not depend on the center of gravity
    v["CMzl"] = fmt_dec(num(v["CM0-L"]) - num(v["CMa-L"]) * num(v["CL0"]) / num(v["CLa"]), 3)
    close_to(num(v["CMzl"]), dE["CM0"] - dE["CMa"] * dE["CL0"] / dE["CLa"], 0.0006, "the same at the other loading")
    assert v["CMzl"] == C5S["CM-zero-lift"], "page 5.3's value"
    # yaw stiffness: the same transfer with the side force, over the span
    v["CYb"] = fmt_dec(dL["CYb"], 3)
    v["mac"], v["b"] = C8["mac"], C8["b"]
    v["dx-LE"] = fmt_dec(num(v["xE"]) - num(v["xL"]), 4)
    v["dCnb"] = fmt_dec(num(v["CYb"]) * num(v["dx-LE"]) * num(v["mac"]) / num(v["b"]), 4)
    v["Cnb"] = C5C["cn-beta"]
    v["dCnb-pct"] = fmt_dec(-100.0 * num(v["dCnb"]) / num(v["Cnb"]), 1)
    # nondimensional rates of a brisk maneuver in cruise
    v["V"] = fmt_dec(E.V_CR, 0)
    v["q-deg"] = "60"
    v["q-rad"] = fmt_dec(math.radians(num(v["q-deg"])), 3)
    v["qhat"] = fmt_dec(num(v["q-rad"]) * num(v["mac"]) / (2.0 * num(v["V"])), 4)
    v["CMq"] = C5C["CMq"]
    v["CM-q"] = fmt_dec(-num(v["CMq"]) * num(v["qhat"]), 4)
    v["de-q"] = fmt_dec(math.degrees(num(v["CM-q"]) / num(v["CMde-L"])), 1)
    v["x-np"] = C5S["x_np"]
    return v


# ================================================================== figures
def axes_figure():
    """Body axes, rates and moments on three views of the example aircraft."""
    s = 1.75
    fig, ax = canvas(6.9, 6.0)
    xcg, zcg = GEO["x_qc"] + (E.mass("Loaded")["xcg"] - 0.25) * N("mac"), E.mass("Loaded")["zcg"]
    close_to(xcg, num(C8["x-L"]), 0.0002, "the center of gravity of page 8.6")
    ra = 1.05                                                      # radius of the two arrows ahead of the nose
    # ---- from above
    T = plan(ax, (1.5, 4.35), s)
    cg = T((xcg, 0.0))
    kind_arrow(ax, cg, cg + np.array([-1.7, 0.0]), "axis")
    text(ax, cg + np.array([-1.7, 0.0]), "$x$, forward", direction=125, dist=8, fs=FS_SMALL)
    kind_arrow(ax, cg, cg + np.array([0.0, 1.5]), "axis", "$y$, right", label_dir=90, dist=1)
    yaw = (222.0, 138.0)
    moment_arrow(ax, cg, ra, *yaw)
    lab = cg + ra * np.array([math.cos(math.radians(yaw[0])), math.sin(math.radians(yaw[0]))])
    text(ax, lab, "yaw: moment $N$,\nrate $r$", direction=250, dist=8, fs=FS_SMALL, ha="center")
    # ---- from behind
    R = rear(ax, (5.15, 4.35), s)
    cr = R((0.0, zcg))
    kind_arrow(ax, cr, cr + np.array([1.5, 0.0]), "axis", "$y$, right", label_dir=-90, dist=6)
    kind_arrow(ax, cr, cr + np.array([0.0, -0.9]), "axis", "$z$, down", label_dir=-90, dist=1)
    roll = (62.0, 20.0)
    moment_arrow(ax, cr, 0.95, *roll)
    a = math.radians(50.0)
    text(ax, cr + 0.95 * np.array([math.cos(a), math.sin(a)]), "roll: moment $L$,\nrate $p$", direction=62, dist=8,
         fs=FS_SMALL, ha="left")
    # ---- from the left
    Q = side(ax, (1.5, 1.35), s)
    cs = Q((xcg, zcg))
    kind_arrow(ax, cs, cs + np.array([-1.7, 0.0]), "axis")
    text(ax, cs + np.array([-1.7, 0.0]), "$x$, forward", direction=125, dist=8, fs=FS_SMALL)
    kind_arrow(ax, cs, cs + np.array([0.0, -0.9]), "axis", "$z$, down", label_dir=0, dist=5)
    pitch = (222.0, 138.0)
    moment_arrow(ax, cs, ra, *pitch)
    lab = cs + ra * np.array([math.cos(math.radians(pitch[0])), math.sin(math.radians(pitch[0]))])
    text(ax, lab, "pitch: moment $M$,\nrate $q$", direction=250, dist=8, fs=FS_SMALL, ha="center")
    for p in (cg, cr, cs):
        cg_mark(ax, p)
    # ---- the names of the views, and how to read the arrows
    text(ax, T((0.55, -N("b") / 2.0)), "From above", direction=-90, dist=8, fs=FS_SMALL)
    text(ax, R((0.0, 0.0)) + np.array([0.0, -1.2]), "From behind", direction=-90, dist=8, fs=FS_SMALL)
    text(ax, Q((0.55, -0.14)), "From the left", direction=-90, dist=8, fs=FS_SMALL, ha="left")
    text(ax, (5.15, 1.55), "Each curved arrow shows the\npositive direction of a moment\nand of its rate: nose right,\n"
         "right wing down, nose up.", fs=FS_SMALL)
    assert yaw[1] < yaw[0], "clockwise from above with the nose to the left: the nose moves to the right wing, positive"
    assert pitch[1] < pitch[0], "clockwise from the left with the nose to the left: the nose rises, positive"
    assert roll[1] < roll[0], "clockwise from behind: the right wing goes down, positive"
    trim_canvas(fig)
    save_figure(fig, "p101-axes")


def cg_shift():
    """Pitching moment against the lift coefficient, elevator neutral, at three centers of gravity."""
    v = _printed()
    fig, ax = data_axes(6.5, 4.2, grid=False)
    fig.subplots_adjust(left=0.125, right=0.965, bottom=0.135, top=0.97)
    CL = np.linspace(0.0, 1.0, 101)
    zl = num(v["CMzl"])
    lines = (("Loaded", num(v["SM-L"]), 1, "camera on board,\n$\\bar{x}_{\\mathrm{cg}}$ = " + C8["f-L"]),
             ("Without payload", num(v["SM-E"]), 2, "camera removed,\n$\\bar{x}_{\\mathrm{cg}}$ = " + C8["f-E"]))
    ax.axhline(0.0, color=GRAY, lw=LW_THIN, zorder=1.5)
    for name, sm, k, lab in lines:
        ax.plot(CL, zl - sm * CL, zorder=4, **line_kw(k))
        x = 0.80 if k == 2 else 0.60
        text(ax, (x, zl - sm * x), lab, direction=60 if k == 2 else 240, dist=26, fs=FS_SMALL, color=text_color(k),
             backing=False, ha="center")
    ax.plot(CL, zl + 0.0 * CL, zorder=4, **line_kw(0, linewidth=1.6))
    text(ax, (0.62, zl), "center of gravity at the neutral point, $\\bar{x}_{\\mathrm{np}}$ = " + v["x-np"], direction=90, dist=6,
         fs=FS_SMALL, backing=False)
    ax.plot([0.0], [zl], "o", ms=MS_POINT, color=INK, zorder=6, clip_on=False)
    callout(ax, (0.0, zl), "moment at zero lift, " + v["CMzl"] + ":\nthe same for every center of gravity", at=(0.03, 0.092), fs=FS_SMALL,
            ha="left", gap=6, backing=False)
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(-0.15, 0.10)
    ax.set_xticks(np.arange(0, 1.01, 0.2))
    ax.set_yticks(np.arange(-0.15, 0.101, 0.05))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: neg(x, 2) if abs(x) > 1e-9 else "0"))
    ax.set_xlabel("Lift coefficient $C_L$")
    ax.set_ylabel("Pitching moment coefficient $C_M$")
    for name, sm, k, lab in lines:
        d = E.derivatives(name)
        for cl in (0.2, 0.8):                      # the line is the model of the page: C_M0 + C_Ma alpha at this C_L
            al = (cl - d["CL0"]) / d["CLa"]
            close_to(zl - sm * cl, d["CM0"] + d["CMa"] * al, 0.0015, "the drawn line is the linear model")
    save_figure(fig, "p101-cg-shift")


def make_all():
    axes_figure()
    cg_shift()


def values():
    record_all(TAG, _printed())

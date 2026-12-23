"""Figures and values of 10.2 Estimating the derivatives (notes/chapter-10/estimating-derivatives.md).

Three figures: the tail in a pitch rate; the vertical tail in a yaw rate, from above and from
behind, which gives the signs of the three fin terms; and every derivative that has a usual range
against that range, with the published values of a full-size light airplane, the Navion (Teper, 1969,
Tables X-B and X-C). The derivatives are those of chapter_10/example.py; each is computed again
here from the printed digits.
"""
import json
import math
from pathlib import Path

import numpy as np

from chapter_10.style import *
from chapter_10 import example as E
from chapter_10.example import GEO, N, LOADINGS
from chapter_9.example import num
from chapter_10.drawing10 import plan, side, rear
from chapter_2.drawing2 import cg_mark

TAG = "p102"
_HERE = Path(__file__).resolve().parent
C5 = json.loads((_HERE.parent / "chapter_5" / "values.json").read_text(encoding="utf-8"))
C8 = json.loads((_HERE.parent / "chapter_8" / "values.json").read_text(encoding="utf-8"))["mass-properties"]
C5S, C5C, C5T = C5["static-stability"], C5["control-surfaces"], C5["trim"]

# Usual ranges for a light conventional aircraft with a tail: the course's screening values, the ones
# the course code prints beside each derivative (aeroDerivatives.m). Per radian.
RANGES = [("CLa", 4.0, 6.0), ("CMa", -1.6, -0.3), ("CMq", -25.0, -5.0), ("CMad", -8.0, -1.0), ("CMde", -1.6, -0.5),
          ("CYb", -1.0, -0.2), ("Clb", -0.15, -0.05), ("Clp", -0.60, -0.30), ("Clr", 0.05, 0.25), ("Clda", 0.10, 0.30),
          ("Cnb", 0.05, 0.15), ("Cnr", -0.25, -0.05), ("Cnda", -0.030, -0.003), ("Cndr", -0.12, -0.04)]
# Teper (1969), NASA CR-96008, Tables X-B and X-C: Navion, sea level, 176 ft/s, stability axes, per radian
NAVION = dict(CLa=4.44, CLde=0.355, CMa=-0.683, CMq=-9.96, CMad=-4.36, CYb=-0.564, CYdr=0.157, Clb=-0.074, Clp=-0.410,
              Clr=0.107, Clda=0.1342, Cldr=0.0118, Cnb=0.0701, Cnp=-0.0575, Cnr=-0.125, Cnda=-0.00346, Cndr=-0.0717)
NAVION_CL = 0.41
SYMBOL = dict(CLa="$C_{L_\\alpha}$", CMa="$C_{M_\\alpha}$", CMq="$C_{M_q}$", CMad="$C_{M_{\\dot\\alpha}}$",
              CMde="$C_{M_{\\delta_e}}$", CYb="$C_{Y_\\beta}$", Clb="$C_{l_\\beta}$", Clp="$C_{l_p}$", Clr="$C_{l_r}$",
              Clda="$C_{l_{\\delta_a}}$", Cnb="$C_{n_\\beta}$", Cnr="$C_{n_r}$", Cnda="$C_{n_{\\delta_a}}$",
              Cndr="$C_{n_{\\delta_r}}$")
# how the derivatives are printed in the table: decimals
ND = dict(CLa=2, CLq=2, CLde=2, CMa=3, CMq=2, CMad=2, CMde=2, CDa=2, CYb=3, CYr=3, CYdr=3, Clb=3, Clp=3, Clr=3, Clda=3,
          Cldr=3, Cnb=4, Cnp=3, Cnr=4, Cnda=3, Cndr=4)


def _signed(x, nd):
    return neg(x, nd)


def _printed():
    v = {}
    d = {l: E.derivatives(l) for l in LOADINGS}
    dL, dE = d["Loaded"], d["Without payload"]
    v["CL-L"], v["CL-E"] = fmt_dec(dL["CL"], 3), fmt_dec(dE["CL"], 3)
    # ---- the building blocks, as Chapters 5, 8 and 9 print them
    v["aW"], v["aT"], v["aV"], v["a-roll"] = C5S["aW"], C5S["aT"], C5C["aV"], C5C["a-roll"]
    v["dw"], v["VH"], v["arm"], v["VV"] = C5S["dw"], C5S["VH"], C5S["arm"], C5C["V_V"]
    v["sw"] = C5C["sidewash"]
    v["tau-e"], v["tau-r"], v["tau-a"] = C5T["tau_e"], C5C["tau-r"], C5C["tau-a"]
    v["K"] = C5T["K"]
    v["Sv"], v["S"], v["lv"], v["b"], v["hv"], v["df"] = C5C["Sv"], C5C["S"], C5C["l_v"], C5C["b"], C5C["hv"], C5C["d_f"]
    v["lf"] = C5C["l_f"]
    v["SvS"] = fmt_dec(num(v["Sv"]) / num(v["S"]), 4)
    v["lvb"] = fmt_dec(num(v["lv"]) / num(v["b"]), 4)
    v["fin"] = fmt_dec(num(v["SvS"]) * num(v["aV"]), 3)
    # height of the aerodynamic center of the fin above the center of gravity
    for k, l in (("L", "Loaded"), ("E", "Without payload")):
        v["zcg-" + k] = fmt_dec(E.mass(l)["zcg"], 4)
        v["zv-" + k] = fmt_dec(num(v["df"]) / 2 + num(v["hv"]) / 2 - num(v["zcg-" + k]), 4)
        v["zvb-" + k] = fmt_dec(num(v["zv-" + k]) / num(v["b"]), 4)
        close_to(num(v["zv-" + k]), d[l]["zv"], 0.00015, "the height of the fin")
    v["half-df"], v["half-hv"] = fmt_dec(num(v["df"]) / 2, 3), fmt_dec(num(v["hv"]) / 2, 4)
    # ---- longitudinal
    v["CLq"] = fmt_dec(2 * num(v["VH"]) * num(v["aT"]), 2)
    v["CMq"], v["CMad"] = C5C["CMq"], C5C["CMadot"]
    v["dCDdCL-L"], v["dCDdCL-E"] = fmt_dec(dL["CDCL"], 4), fmt_dec(dE["CDCL"], 4)
    v["CLa"] = C5S["CLa"]
    v["CDa-L"] = fmt_dec(num(v["dCDdCL-L"]) * num(v["CLa"]), 2)
    v["CDa-E"] = fmt_dec(num(v["dCDdCL-E"]) * num(v["CLa"]), 2)
    # ---- the fin
    v["CYb-fin"] = fmt_dec(-num(v["fin"]) * num(v["sw"]), 4)
    v["Clb-fin-L"] = fmt_dec(num(v["CYb-fin"]) * num(v["zvb-L"]), 4)
    v["Clb-fin-E"] = fmt_dec(num(v["CYb-fin"]) * num(v["zvb-E"]), 4)
    v["CYr"] = fmt_dec(2 * num(v["lvb"]) * num(v["fin"]), 3)
    v["Clr-fin-L"] = fmt_dec(num(v["CYr"]) * num(v["zvb-L"]), 4)
    v["Clr-fin-E"] = fmt_dec(num(v["CYr"]) * num(v["zvb-E"]), 4)
    v["Cnr"] = C5C["Cnr"]
    close_to(num(v["CYr"]) * num(v["lvb"]), num(v["Cnr"]), 0.0004, "the yaw damping is page 5.5's")
    v["CYdr"] = fmt_dec(num(v["fin"]) * num(v["tau-r"]), 3)
    v["Cldr-L"] = fmt_dec(num(v["CYdr"]) * num(v["zvb-L"]), 3)
    v["Cldr-E"] = fmt_dec(num(v["CYdr"]) * num(v["zvb-E"]), 3)
    v["Cndr"] = C5C["cn-dr"]
    # ---- fuselage side force
    v["k-side"] = fmt_dec(E.K_SIDE, 2)
    v["side-A"] = fmt_dec(num(v["df"]) * (num(v["lf"]) - num(v["df"])) + math.pi * num(v["df"]) ** 2 / 4, 4)
    close_to(num(v["side-A"]), E.side_area(), 0.0001, "the side area")
    v["CYb-fus"] = fmt_dec(-num(v["k-side"]) * num(v["side-A"]) / num(v["S"]), 3)
    v["CYb"] = fmt_dec(num(v["CYb-fin"]) + num(v["CYb-fus"]), 3)
    # ---- dihedral effect with the fin
    v["Clb-wing"] = "-" + C5C["clb"]
    v["Clb-L"] = fmt_dec(num(v["Clb-wing"]) + num(v["Clb-fin-L"]), 3)
    v["Clb-E"] = fmt_dec(num(v["Clb-wing"]) + num(v["Clb-fin-E"]), 3)
    v["Clb-share"] = fmt_dec(100 * num(v["Clb-fin-L"]) / num(v["Clb-L"]), 0)
    # ---- wing rate terms
    for k in ("L", "E"):
        v["Clr-wing-" + k] = fmt_dec(num(v["CL-" + k]) / 4, 4)
        v["Clr-" + k] = fmt_dec(num(v["Clr-wing-" + k]) + num(v["Clr-fin-" + k]), 3)
        v["Cnp-" + k] = fmt_dec(-num(v["CL-" + k]) / 8, 3)
        v["Cnda-" + k] = fmt_dec(-2 * num(v["K"]) * num(v["CL-" + k]) * num(C5C["cl-da"]), 3)
    v["clda"] = C5C["cl-da"]
    # what the wing term of C_n_p leaves out: the fin's own term, (8 / 3 pi)(h_v / b) V_V a_V (Caughey, 2011)
    v["hvb"] = fmt_dec(num(v["hv"]) / num(v["b"]), 3)
    v["Cnp-fin"] = fmt_dec(8 / (3 * math.pi) * num(v["hvb"]) * num(v["VV"]) * num(v["aV"]), 3)
    # ---- the hand check against the code's value
    for k, key, val in (("Clb-L", "Clb", dL), ("Clb-E", "Clb", dE), ("Clr-L", "Clr", dL), ("Clr-E", "Clr", dE),
                        ("CYb", "CYb", dL), ("CYr", "CYr", dL), ("CYdr", "CYdr", dL), ("Cldr-L", "Cldr", dL),
                        ("Cldr-E", "Cldr", dE), ("Cnp-L", "Cnp", dL), ("Cnp-E", "Cnp", dE), ("Cnda-L", "Cnda", dL),
                        ("Cnda-E", "Cnda", dE)):
        close_to(num(v[k]), val[key], 0.00065, f"{k}: from the printed digits and from the model")
    # ---- the table: every derivative in both loadings
    for key, nd in ND.items():
        for k, dd in (("L", dL), ("E", dE)):
            v[f"t-{key}-{k}"] = neg(dd[key], nd)
    for k in ("L", "E"):                   # page 5.5 prints the roll damping from its own printed steps
        assert abs(num(v["t-Clp-" + k]) + num(C5C["clp"])) < 0.0011
        v["t-Clp-" + k] = MINUS + C5C["clp"]
    for key, x in NAVION.items():
        v[f"nav-{key}"] = {"Clda": "0.134", "Cnda": MINUS + "0.0035"}.get(key, str(x).replace("-", MINUS)
                                                                          if key not in ("Clp", "CYb") else neg(x, 3))
    v["nav-Clp"], v["nav-Clda"] = neg(NAVION["Clp"], 3), "0.134"
    v["nav-CL"] = fmt_dec(NAVION_CL, 2)
    return v


# ================================================================== figures
def pitch_rate():
    """The horizontal tail in a pitch rate: it moves down, so the air meets it from below."""
    v = _printed()
    fig, ax = canvas(6.9, 4.0)
    s = 3.4
    Q = side(ax, (1.35, 1.75), s, highlight=("htail",))
    xcg = num(C8["x-L"])
    cg, tail = Q((xcg, E.mass("Loaded")["zcg"])), Q((GEO["x_qc"] + GEO["l_t"], 0.0))
    moment_arrow(ax, cg, 1.55, 222, 150)
    text(ax, cg + 1.55 * np.array([math.cos(math.radians(222)), math.sin(math.radians(222))]), "pitch rate, $q$,\nnose up",
         direction=-90, dist=6, fs=FS_SMALL)
    # the tail moves down at q l_t, so relative to the tail the air comes up at q l_t
    dn = 0.75
    kind_arrow(ax, tail + np.array([0.0, -0.05]), tail + np.array([0.0, -0.05 - dn]), "velocity")
    text(ax, tail + np.array([0.0, -0.05 - dn]), "the tail moves down\nat the speed $q\\,l_t$", direction=-90, dist=7, fs=FS_SMALL,
         color=text_color(1))
    kind_arrow(ax, tail + np.array([0.16, 0.06]), tail + np.array([0.16, 0.95]), "force")
    text(ax, (Q((1.03, 0.0))[0], tail[1] + 0.95), "extra lift:\nnose down, against\nthe rotation", direction=0, dist=4,
         fs=FS_SMALL, ha="left")
    y = Q((0.0, 0.44))[1]
    dimension(ax, (Q((GEO["x_qc"], 0.0))[0], y), (tail[0], y), "tail arm, $l_t$", label_side=1)
    ax.plot([Q((GEO["x_qc"], 0.0))[0]] * 2, [Q((0, 0.09))[1], y + 0.07], color=INK, lw=0.7, zorder=2)
    ax.plot([tail[0]] * 2, [Q((0, 0.36))[1], y + 0.07], color=INK, lw=0.7, zorder=2)
    cg_mark(ax, cg)
    text(ax, cg, "center of\ngravity", direction=-90, dist=24, fs=FS_SMALL)
    assert tail[0] > cg[0], "the tail is aft, so with the nose rising it goes down"
    trim_canvas(fig)
    save_figure(fig, "p102-pitch-rate")


def yaw_rate():
    """The vertical tail in a yaw rate: from above, the side force; from behind, its two arms."""
    fig, ax = canvas(7.0, 3.9)
    s = 2.35
    T = plan(ax, (0.62, 1.95), s)
    xcg = num(C8["x-L"])
    cg, fin = T((xcg, 0.0)), T((GEO["x_qc"] + GEO["l_v"], 0.0))
    moment_arrow(ax, cg, 0.98, 218, 142)
    a = math.radians(142)
    text(ax, cg + 0.98 * np.array([math.cos(a), math.sin(a)]), "yaw rate, $r$,\nnose right", direction=100, dist=5, fs=FS_SMALL,
         ha="right")
    kind_arrow(ax, fin + np.array([0.13, -0.05]), fin + np.array([0.13, -0.50]), "velocity")
    text(ax, fin + np.array([0.08, -0.66]), "the fin moves\nleft at $r\\,l_v$", direction=-90, dist=6, fs=FS_SMALL,
         color=text_color(1))
    kind_arrow(ax, fin + np.array([0.02, 0.05]), fin + np.array([0.02, 0.88]), "force")
    text(ax, fin + np.array([0.02, 0.88]), "side force\nto the right", direction=90, dist=6, fs=FS_SMALL)
    cg_mark(ax, cg)
    text(ax, T((GEO["x_qc"] + 0.02, N("b") / 2)), "right wing", direction=90, dist=5, fs=FS_SMALL)
    text(ax, T((GEO["x_qc"] + 0.02, -N("b") / 2)), "From above", direction=-90, dist=8, fs=FS_SMALL)
    # from behind: the same force at the height z_v above the center of gravity
    s2 = 2.0
    o = np.array([5.55, 1.95])
    R = rear(ax, o, s2, highlight=("fin",))
    zcg, zv = E.mass("Loaded")["zcg"], E.fin_height("Loaded")
    cr, f = R((0.0, zcg)), R((0.0, zcg + zv))
    kind_arrow(ax, f + np.array([0.05, 0.0]), f + np.array([0.85, 0.0]), "force")
    text(ax, f + np.array([0.45, 0.0]), "side force\nto the right", direction=90, dist=8, fs=FS_SMALL, ha="left")
    xd = -1.62                                                     # outside the wing tip
    dimension(ax, cr + np.array([xd, 0.0]), f + np.array([xd, 0.0]), None, ticks=True, extension=False, zorder=5)
    line(ax, f + np.array([xd - 0.1, 0.0]), f, "reference", zorder=2.4)
    line(ax, cr + np.array([xd - 0.1, 0.0]), cr, "reference", zorder=2.4)
    text(ax, f + np.array([xd, 0.0]), "height of\nthe fin, $z_v$", direction=90, dist=8, fs=FS_SMALL, ha="center")
    moment_arrow(ax, cr, 0.72, -25, -80)
    a = math.radians(-52)
    text(ax, cr + 0.72 * np.array([math.cos(a), math.sin(a)]), "rolling moment:\nright wing down", direction=-45, dist=8,
         fs=FS_SMALL, ha="left")
    cg_mark(ax, cr)
    text(ax, (o[0], T((0.0, -N("b") / 2))[1]), "From behind", direction=-90, dist=8, fs=FS_SMALL)
    # signs: force to the right, behind and above the center of gravity
    Y, xf, zf = 1.0, -(fin[0] - cg[0]), -(f[1] - cr[1])          # body axes: x forward, z down
    assert xf * Y < 0, "yawing moment x Y: a force to the right behind the center of gravity turns the nose left"
    assert -zf * Y > 0, "rolling moment - z Y: a force to the right above the center of gravity lowers the right wing"
    trim_canvas(fig)
    save_figure(fig, "p102-yaw-rate")


def ranges():
    """Each derivative against its usual range: 0 at the low end and 1 at the high end."""
    d = {l: E.derivatives(l) for l in LOADINGS}
    fig, ax = data_axes(6.8, 6.0, grid=False)
    fig.subplots_adjust(left=0.29, right=0.95, bottom=0.165, top=0.985)
    n = len(RANGES)
    for i, (key, lo, hi) in enumerate(RANGES):
        y = n - 1 - i
        ax.barh(y, 1.0, left=0.0, height=0.62, zorder=1, edgecolor="none", **BAND_FILL)
        pos = lambda x: (x - lo) / (hi - lo)          # noqa: E731
        for l in LOADINGS:
            x = pos(d[l][key])
            assert 0.0 <= x <= 1.0, f"{key} is inside its usual range in the loading {l}"
            kw = line_kw(LOADING_SERIES[l])
            ax.plot([x], [y], ls="none", marker="s" if l == "Loaded" else "^", ms=8.0 if l == "Loaded" else 6.5,
                    color=kw["color"], zorder=4 if l == "Loaded" else 5)
        if key in NAVION:
            ax.plot([pos(NAVION[key])], [y], ls="none", marker="o", ms=8.0, mfc="white", mec=INK, mew=1.4, zorder=3)
            assert -0.05 <= pos(NAVION[key]) <= 1.05, f"{key}: the Navion"
    ax.set_yticks(range(n))
    names = [f"{SYMBOL[k]}   {neg_g(lo)} to {neg_g(hi)}" for k, lo, hi in RANGES]
    ax.set_yticklabels(names[::-1])
    ax.set_ylim(-0.6, n - 0.4)
    ax.set_xlim(-0.03, 1.03)
    ax.set_xticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xlabel("Position in the usual range: 0 low end, 1 high end")
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    # the key, under the axis
    for x, mk, ms, fc, ec, lab in ((0.00, "s", 8.0, line_kw(1)["color"], line_kw(1)["color"], "camera on board"),
                                   (0.36, "^", 7.0, line_kw(2)["color"], line_kw(2)["color"], "camera removed"),
                                   (0.71, "o", 8.0, "white", INK, "Navion, full size")):
        ax.plot([x], [-2.75], ls="none", marker=mk, ms=ms, mfc=fc, mec=ec, mew=1.4, clip_on=False, zorder=5)
        text(ax, (x, -2.75), lab, direction=0, dist=9, fs=FS_SMALL)
    save_figure(fig, "p102-ranges")


def neg_g(x):
    """A range end as the page prints it: the digits typed above, with the true minus."""
    s = f"{x:g}"
    return s.replace("-", MINUS)


def make_all():
    pitch_rate()
    yaw_rate()
    ranges()


def values():
    v = _printed()
    v["Cnda-E"] = v["Cnda-E"].replace("-", MINUS)                  # printed in the text, not in math
    record_all(TAG, {k: x for k, x in v.items() if k not in ("hv", "hvb")})     # steps the page does not print

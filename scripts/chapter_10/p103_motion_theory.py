"""Figures and values of 10.3 The theory of the motion (notes/chapter-10/motion-theory.md).

Two figures: the pitching aircraft beside a mass on a spring with a damper; and the load factor after a
step of the elevator for the example and for three changes (center of gravity aft, longer tail arm,
more pitch inertia), from the two equations of the short period. The page computes the approximate
modes of the example by hand in both loadings; every step here starts from the printed digits, and the
result is compared with chapter_10/example.py and with the full matrices.
"""
import json
import math
from pathlib import Path

import numpy as np
from matplotlib.patches import Rectangle

from chapter_10.style import *
from chapter_10 import example as E
from chapter_10.example import LOADINGS
from chapter_9.example import num
from chapter_10.drawing10 import side
from chapter_2.drawing2 import cg_mark

TAG = "p103"
_HERE = Path(__file__).resolve().parent
C5 = json.loads((_HERE.parent / "chapter_5" / "values.json").read_text(encoding="utf-8"))
C8 = json.loads((_HERE.parent / "chapter_8" / "values.json").read_text(encoding="utf-8"))["mass-properties"]
C5S, C5C, C5B = C5["static-stability"], C5["control-surfaces"], C5["drag-buildup"]
# the three changes of the example, one at a time: center of gravity aft (fraction of the MAC), tail arm, inertia
DX, ARM, INERTIA = 0.05, 1.2, 1.2
CASES = (("base", dict(), "as designed"), ("cg", dict(dx=DX), "center of gravity\n11 mm aft"),
         ("arm", dict(arm=ARM), "tail arm 20% longer"), ("in", dict(inertia=INERTIA), "pitch inertia\n20% larger"))


def _printed():
    v = {}
    v["V"], v["g"], v["qbar"] = fmt_dec(E.V_CR, 0), fmt_dec(E.G, 2), C5B["q_cr"]
    v["S"], v["mac"], v["b"] = C5C["S"], C8["mac"], C8["b"]
    v["qS"] = fmt_dec(num(v["qbar"]) * num(v["S"]), 1)
    V, qS, c, b, g = num(v["V"]), num(v["qS"]), num(v["mac"]), num(v["b"]), num(v["g"])
    v["CMq"], v["CMad"] = C5C["CMq"], C5C["CMadot"]
    v["CMdamp"] = fmt_dec(num(v["CMq"]) + num(v["CMad"]), 2)
    v["CLa"] = C5S["CLa"]
    v["Clp"], v["Cnb"], v["Cnr"] = C5C["clp"], C5C["cn-beta"], C5C["Cnr"]
    for k, l in (("L", "Loaded"), ("E", "Without payload")):
        d, o = E.derivatives(l), E.Model(l)
        a, la, po = o.long_approx(), o.lat_approx(), E.pitch_only(o)
        full, fl = o.long_modes(), o.lat_modes()
        v["M-" + k] = C8["M-load"] if k == "L" else C8["M-empty"]
        v["Iyy-" + k], v["Ixx-" + k], v["Izz-" + k] = C8["Iyy-" + k], C8["Ixx-" + k], C8["Izz-" + k]
        M, Iyy, Ixx, Izz = (num(v[x + k]) for x in ("M-", "Iyy-", "Ixx-", "Izz-"))
        v["CMa-" + k] = fmt_dec(-d["CMa"], 3)
        v["CD-" + k] = fmt_dec(d["CD"], 4)
        v["CYb"] = fmt_dec(-d["CYb"], 3)
        # ---- the pitching motion as a spring: spring and damper divided by the inertia
        v["Ma-" + k] = fmt_dec(qS * c * num(v["CMa-" + k]) / Iyy, 1)
        v["Mq-" + k] = fmt_dec(qS * c * c * num(v["CMq"]) / (2 * V * Iyy), 2)
        v["Mdamp-" + k] = fmt_dec(qS * c * c * num(v["CMdamp"]) / (2 * V * Iyy), 2)
        v["w1-" + k] = fmt_dec(math.sqrt(num(v["Ma-" + k])), 2)
        v["z1-" + k] = fmt_dec(num(v["Mdamp-" + k]) / (2 * num(v["w1-" + k])), 2)
        close_to(num(v["w1-" + k]), po["wn"], 0.011, "pitching alone: the frequency")
        close_to(num(v["z1-" + k]), po["zeta"], 0.006, "pitching alone: the damping")
        # ---- the short period with the lift of the wing
        v["CLaCD-" + k] = fmt_dec(num(v["CLa"]) + num(v["CD-" + k]), 3)
        v["ZaV-" + k] = fmt_dec(qS * num(v["CLaCD-" + k]) / (M * V), 2)
        v["w2sq-" + k] = fmt_dec(num(v["Ma-" + k]) + num(v["Mq-" + k]) * num(v["ZaV-" + k]), 1)
        v["w2-" + k] = fmt_dec(math.sqrt(num(v["w2sq-" + k])), 2)
        v["z2-" + k] = fmt_dec((num(v["Mdamp-" + k]) + num(v["ZaV-" + k])) / (2 * num(v["w2-" + k])), 3)
        v["T2-" + k] = fmt_dec(2 * math.pi / (num(v["w2-" + k]) * math.sqrt(1 - num(v["z2-" + k]) ** 2)), 2)
        close_to(num(v["w2-" + k]), a["short"]["wn"], 0.011, "short period: the frequency")
        close_to(num(v["z2-" + k]), a["short"]["zeta"], 0.0016, "short period: the damping")
        close_to(num(v["T2-" + k]), a["short"]["T"], 0.006, "short period: the period")
        v["w2f-" + k], v["z2f-" + k] = fmt_dec(full["short"]["wn"], 2), fmt_dec(full["short"]["zeta"], 3)
        v["T2f-" + k] = fmt_dec(full["short"]["T"], 2)
        # ---- the phugoid
        v["wphc-" + k] = fmt_dec(math.sqrt(2) * g / V * num(v["w1-" + k]) / num(v["w2-" + k]), 3)
        close_to(num(v["wphc-" + k]), a["phugoid"]["wn"], 0.0011, "the slowed phugoid")
        v["D-" + k] = fmt_dec(o.T0, 2)
        v["dT-" + k] = fmt_dec(-o.dTdV, 3)
        v["Xu-" + k] = fmt_dec((2 * num(v["D-" + k]) / V + num(v["dT-" + k])) / M, 3)
        close_to(num(v["Xu-" + k]), -o.Xu, 0.0011, "the speed damping")
        v["zph-" + k] = fmt_dec(num(v["Xu-" + k]) / (2 * num(v["wphc-" + k])), 2)
        v["Tph-" + k] = fmt_dec(2 * math.pi / (num(v["wphc-" + k]) * math.sqrt(1 - num(v["zph-" + k]) ** 2)), 1)
        close_to(num(v["Tph-" + k]), a["phugoid"]["T"], 0.11, "the phugoid period")
        v["Tphf-" + k], v["zphf-" + k] = fmt_dec(full["phugoid"]["T"], 1), fmt_dec(full["phugoid"]["zeta"], 2)
        # ---- roll and Dutch roll
        v["Lp-" + k] = fmt_dec(qS * b * b * num(v["Clp"]) / (2 * V * Ixx), 1)
        v["tau-" + k] = fmt_dec(1 / num(v["Lp-" + k]), 3)
        close_to(num(v["tau-" + k]), la["roll"]["tau"], 0.0007, "the roll time constant")
        v["tauf-" + k] = fmt_dec(fl["roll"]["tau"], 3)
        v["Nb-" + k] = fmt_dec(qS * b * num(v["Cnb"]) / Izz, 1)
        v["Nr-" + k] = fmt_dec(qS * b * b * num(v["Cnr"]) / (2 * V * Izz), 2)
        v["YbV-" + k] = fmt_dec(qS * num(v["CYb"]) / (M * V), 2)
        v["wd-" + k] = fmt_dec(math.sqrt(num(v["Nb-" + k]) + num(v["Nr-" + k]) * num(v["YbV-" + k])), 2)
        v["zd-" + k] = fmt_dec((num(v["Nr-" + k]) + num(v["YbV-" + k])) / (2 * num(v["wd-" + k])), 2)
        v["Td-" + k] = fmt_dec(2 * math.pi / (num(v["wd-" + k]) * math.sqrt(1 - num(v["zd-" + k]) ** 2)), 2)
        close_to(num(v["wd-" + k]), la["dutch"]["wn"], 0.011, "the Dutch roll frequency")
        close_to(num(v["zd-" + k]), la["dutch"]["zeta"], 0.006, "the Dutch roll damping")
        v["wdf-" + k], v["zdf-" + k] = fmt_dec(fl["dutch"]["wn"], 2), fmt_dec(fl["dutch"]["zeta"], 2)
        v["Tdf-" + k] = fmt_dec(fl["dutch"]["T"], 2)
        # ---- the spiral test: C_lb C_nr against C_nb C_lr
        v["Clb-" + k], v["Clr-" + k] = fmt_dec(-d["Clb"], 3), fmt_dec(d["Clr"], 3)
        v["sp1-" + k] = fmt_dec(num(v["Clb-" + k]) * num(v["Cnr"]), 4)
        v["sp2-" + k] = fmt_dec(num(v["Cnb"]) * num(v["Clr-" + k]), 4)
        assert num(v["sp1-" + k]) > num(v["sp2-" + k]) and fl["spiral"]["lam"] < 0, "the spiral is stable"
        # ---- trim
        v["al-" + k] = neg(math.degrees(d["alpha"]), 2)
        v["de-" + k] = neg(math.degrees(d["de"]), 2)
        v["thr-" + k] = fmt_dec(100 * o.op["thr"], 0)
        v["CL-" + k] = fmt_dec(d["CL"], 3)
    v["Clb-wing"] = C5C["clb"]
    v["sp1-nofin"] = fmt_dec(num(v["Clb-wing"]) * num(v["Cnr"]), 4)
    assert num(v["sp1-nofin"]) < num(v["sp2-L"]), "with the wing term alone the spiral would be unstable"
    v["TL"] = fmt_dec(math.sqrt(2) * math.pi * V / g, 1)
    v["wL"] = fmt_dec(math.sqrt(2) * g / V, 3)
    v["zL-L"] = fmt_dec(E.Model("Loaded").long_approx()["lanchester"]["zeta"], 2)
    # ---- elevator for one more g
    o = E.Model("Loaded")
    v["Mde-L"] = fmt_dec(qS * c * num(fmt_dec(-E.derivatives("Loaded")["CMde"], 2)) / num(v["Iyy-L"]), 0)
    v["CMde-L"] = fmt_dec(-E.derivatives("Loaded")["CMde"], 2)
    v["deg-L"] = fmt_dec(math.degrees(g / num(v["Mde-L"]) * (num(v["Ma-L"]) / (num(v["ZaV-L"]) * V) + num(v["Mq-L"]) / V)), 1)
    close_to(num(v["deg-L"]), -E.elevator_per_g(o), 0.06, "the elevator for one more g")
    # ---- the three changes
    v["dx-pct"], v["dx-mm"] = fmt_dec(100 * DX, 0), fmt_dec(1000 * DX * num(v["mac"]), 0)
    v["arm-pct"], v["in-pct"] = fmt_dec(100 * (ARM - 1), 0), fmt_dec(100 * (INERTIA - 1), 0)
    v["arm-mm"] = fmt_dec(1000 * (ARM - 1) * num(C5C["l_v"]), 0)
    for key, kw, _ in CASES:
        m = E.short_period_case("Loaded", **kw)
        a = m.long_approx()["short"]
        v[f"c-{key}-CMa"] = neg(m.d["CMa"], 3)
        v[f"c-{key}-CMq"] = neg(m.d["CMq"], 1)
        v[f"c-{key}-w"], v[f"c-{key}-z"] = fmt_dec(a["wn"], 1), fmt_dec(a["zeta"], 2)
        v[f"c-{key}-T"] = fmt_dec(a["T"], 2)
        v[f"c-{key}-deg"] = fmt_dec(-E.elevator_per_g(m), 1)
    # two 100 g items 0.40 m ahead of and behind the center of gravity add the fifth of the inertia
    v["item-g"], v["item-arm"] = "100", "0.40"
    v["item-I"] = fmt_dec(2 * num(v["item-g"]) / 1000 * num(v["item-arm"]) ** 2, 3)
    close_to(num(v["item-I"]) / num(v["Iyy-L"]), INERTIA - 1, 0.01, "about 20% of the pitch inertia")
    return v


# ================================================================== figures
def _spring(ax, p0, p1, n=6, amp=0.10, lw=1.4):
    """A coil spring, drawn as a zigzag, from p0 to p1 (vertical)."""
    y0, y1 = p0[1], p1[1]
    end = 0.16 * (y1 - y0)
    ys = np.linspace(y0 + end, y1 - end, 2 * n + 1)
    xs = p0[0] + amp * np.array([0.0] + [(-1) ** i for i in range(2 * n - 1)] + [0.0])
    ax.plot([p0[0], *xs, p1[0]], [y0, *ys, y1], color=INK, lw=lw, zorder=3, solid_joinstyle="round")


def _damper(ax, p0, p1, w=0.13, lw=1.4):
    """A dashpot from p0 (cylinder side) to p1 (rod side), vertical."""
    x, y0, y1 = p0[0], p0[1], p1[1]
    h = y1 - y0
    a, b_ = y0 + 0.28 * h, y0 + 0.66 * h
    ax.plot([x, x], [y0, a], color=INK, lw=lw, zorder=3)
    ax.plot([x - w, x - w, x + w, x + w], [b_, a, a, b_], color=INK, lw=lw, zorder=3, solid_joinstyle="miter")
    ax.plot([x - 0.8 * w, x + 0.8 * w], [y0 + 0.5 * h] * 2, color=INK, lw=2.0 * lw, zorder=3, solid_capstyle="butt")
    ax.plot([x, x], [y0 + 0.5 * h, y1], color=INK, lw=lw, zorder=3)


def mass_spring():
    """The mass on a spring with a damper beside the pitching aircraft: the same equation."""
    fig, ax = canvas(7.0, 3.9)
    # ---- the mass, hanging from a wall at the top
    xc, yw = 1.25, 3.55
    ax.plot([xc - 0.75, xc + 0.75], [yw, yw], color=INK, lw=1.8, zorder=3)
    for x in np.arange(xc - 0.70, xc + 0.76, 0.14):
        ax.plot([x, x + 0.09], [yw, yw + 0.10], color=INK, lw=0.7, zorder=2.9)
    block = (xc - 0.55, 1.55, 1.1, 0.55)
    ax.add_patch(opaque(Rectangle(block[:2], block[2], block[3], fc=HIGHLIGHT, ec=INK, lw=1.4, zorder=3.2)))
    text(ax, (xc, block[1] + 0.5 * block[3]), "mass, $m$", fs=FS_SMALL, backing=False)
    yb = block[1] + block[3]
    _spring(ax, (xc - 0.33, yb), (xc - 0.33, yw))
    _damper(ax, (xc + 0.33, yb), (xc + 0.33, yw))
    text(ax, (xc - 0.45, 0.5 * (yb + yw)), "spring, $k$", direction=180, dist=6, fs=FS_SMALL)
    text(ax, (xc + 0.46, 0.5 * (yb + yw)), "damper, $c$", direction=0, dist=6, fs=FS_SMALL)
    kind_arrow(ax, (xc, block[1]), (xc, block[1] - 0.5), "velocity", "displacement, $x$", label_dir=-90, dist=2)
    # the equations in words: an accent over a letter moves in the SVG text of a browser
    text(ax, (xc, 0.12), "$m$ × acceleration\n+ $c$ × speed\n+ $k$ × displacement\n= force", fs=FS_SMALL)
    # ---- the aircraft, nose up by alpha about its center of gravity
    s, pitch = 2.3, 14.0
    xcg, zcg = num(C8["x-L"]), E.mass("Loaded")["zcg"]
    o = np.array([4.30, 2.55])
    T = side(ax, o, s, pitch_deg=pitch, about=(xcg, zcg))
    cg = T((xcg, zcg))
    line(ax, cg + np.array([-1.75, 0.0]), cg + np.array([1.9, 0.0]), "boundary", zorder=2)
    t = math.radians(pitch)
    u = np.array([-math.cos(t), math.sin(t)])                      # along the nose
    line(ax, cg + 0.82 * u, cg + 1.75 * u, "reference", zorder=2)
    angle_arc(ax, cg, 1.45, 180.0 - pitch, 180.0, None)
    text(ax, cg + np.array([-1.60, 0.0]), "angle of attack, $\\alpha$,\nfrom the flight path", direction=-90, dist=6, fs=FS_SMALL,
         ha="center")
    moment_arrow(ax, cg, 1.15, 150.0, 118.0)
    a = math.radians(134.0)
    text(ax, cg + 1.15 * np.array([math.cos(a), math.sin(a)]), "disturbance", direction=125, dist=5, fs=FS_SMALL, ha="right")
    moment_arrow(ax, cg, 0.62, 215.0, 260.0)
    a = math.radians(262.0)
    text(ax, cg + 0.62 * np.array([math.cos(a), math.sin(a)]), "moments of the spring and\nof the damper, nose down",
         direction=-90, dist=7, fs=FS_SMALL, ha="left")
    cg_mark(ax, cg)
    text(ax, (cg[0] + 0.15, 0.12), "$I_{yy}$ × angular acceleration\n+ $c$ × angular speed\n+ $k$ × angle of attack\n= moment of the elevator", fs=FS_SMALL)
    nose = T((0.0, 0.0))
    assert nose[1] > cg[1], "the nose is up: a positive angle of attack"
    trim_canvas(fig)
    save_figure(fig, "p103-mass-spring")


def _step(mod, t, de_deg):
    """Load factor change after a step of the elevator from the two equations of the short period (speed
    held, the lift of the elevator and of the pitch rate left out): alpha, q."""
    A = np.array([[mod.Za / mod.V, 1.0], [mod.Ma + mod.Mad * mod.Za / mod.V, mod.Mq + mod.Mad]])
    B = np.array([[0.0], [mod.Mde]])
    x = E.linear_response(A, B, np.zeros(2), t, lambda _t: math.radians(de_deg))
    return -mod.Za * x[:, 0] / E.G


def step_cases():
    """The load factor after one degree of up elevator, for the example and for each change."""
    v = _printed()
    t = np.arange(0.0, 1.0001, 0.002)
    fig, ax = data_axes(6.6, 4.3, grid=False)
    fig.subplots_adjust(left=0.115, right=0.70, bottom=0.135, top=0.97)
    ends = {}
    for i, (key, kw, name) in enumerate(CASES):
        m = E.short_period_case("Loaded", **kw)
        n = _step(m, t, -1.0)
        ax.plot(t, n, zorder=4 + 0.1 * i, **series_kw(i))
        ss = 1.0 / -E.elevator_per_g(m)
        close_to(_step(m, np.arange(0.0, 6.0, 0.004), -1.0)[-1], ss, 1e-3, "the response settles at one g over the elevator per g")
        a = m.long_approx()["short"]
        over = math.exp(-math.pi * a["zeta"] / math.sqrt(1 - a["zeta"] ** 2))
        close_to(n.max() / ss - 1.0, over, 0.004, "the overshoot of a second-order response")
        ends[key] = (n[-1], n.max(), t[int(np.argmax(n))], over)
        if key == "in":
            callout(ax, (0.10, float(np.interp(0.10, t, n))), name.replace("\n", " "), at=(0.27, 0.085), fs=FS_SMALL,
                    color=series_text(i), ha="left", gap=3, backing=False)
        else:
            text(ax, (1.0, n[-1]), name, direction=0, dist=8, fs=FS_SMALL, color=series_text(i), ha="left", backing=False)
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 0.40)
    ax.set_xticks(np.arange(0.0, 1.01, 0.2))
    ax.set_yticks(np.arange(0.0, 0.41, 0.1))
    ax.set_xlabel("Time after the elevator step, s")
    ax.set_ylabel("Change of load factor, g")
    assert ends["cg"][0] > ends["base"][0] > ends["arm"][0], "an aft center of gravity gives more g per degree"
    assert ends["in"][3] > ends["base"][3], "more inertia: more overshoot"
    save_figure(fig, "p103-step-cases")


def make_all():
    mass_spring()
    step_cases()


def values():
    v = _printed()
    skip = ("CLaCD-E", "CMde-L", "w2sq-E", "wL")                   # steps the page does not print
    record_all(TAG, {k: x for k, x in v.items() if k not in skip})

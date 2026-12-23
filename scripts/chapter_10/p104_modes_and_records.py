"""Figures and values of 10.4 The five modes and how to measure them (notes/chapter-10/modes-and-records.md).

Four figures, all time simulations of the six equations of motion of chapter_10/example.py with small
control inputs in cruise: the angle of attack and the airspeed after an elevator doublet; the yaw rate after
a rudder doublet; the roll rate after an aileron step; the bank angle after a small disturbance, with and
without the fin term of the dihedral effect. The page reads period, damping and time constants from these
records the way a student reads them from a log, at the printed digits, and compares the results with the
eigenvalues of the matrices.
"""
import math
from functools import lru_cache

import numpy as np

from chapter_10.style import *
from chapter_10 import example as E
from chapter_10.example import LOADINGS
from chapter_10.p103_motion_theory import _printed as theory
from chapter_9.example import num

TAG = "p104"
L_ = LOADINGS[0]
# the inputs flown in the example, deg
DE_STEP, DE_DOUBLET, DE_HALF, DR_DOUBLET, DR_HALF, DA_STEP, PHI0 = 0.5, 2.0, 1.0, 3.0, 0.34, 3.0, 5.0
FIN_BIGGER, DIH_NEW = 1.2, 4.0
KEYS = (("L", LOADINGS[0]), ("E", LOADINGS[1]))


def with_fin(loading, k):
    """The Model with the area of the vertical tail times k: every fin term grows by k, the fuselage and wing
    terms stay."""
    lat = E.E5.lateral()
    d = E.derivatives(loading)
    o = {n: d[n] * k for n in ("CYr", "CYdr", "Cldr", "Cnr", "Cndr")}
    o["CYb"] = d["CYb_fin"] * k + d["CYb_fus"]
    o["Clb"] = d["Clb_wing"] + k * d["Clb_fin"]
    o["Clr"] = d["Clr_wing"] + k * d["Clr_fin"]
    o["Cnb"] = lat["cn_fin"] * k + lat["cn_fus"]
    close_to(lat["cn_fin"] + lat["cn_fus"], d["Cnb"], 1e-9, "the two parts of the yaw stiffness")
    return E.Model(loading, over=o)


# ================================================================== the records
@lru_cache(None)
def fly(kind, size, t_end, dt, model="base"):
    """A record of the six equations: time and the states. kind: elevator (a step), pitch (an elevator doublet
    that starts with up elevator), doublet (of the rudder), aileron (a step), bank."""
    mod = E.Model(L_) if model == "base" else E.Model(L_, over=dict(Clb=E.derivatives(L_)["Clb_wing"]))
    f, x0 = E.nonlinear(mod), E.x_trim(mod)
    t = np.arange(0.0, t_end + 0.5 * dt, dt)
    s = math.radians(size)
    ctl = {"elevator": lambda _t: (s, 0.0, 0.0), "aileron": lambda _t: (0.0, s, 0.0),
           "pitch": lambda _t: (E.doublet(-s, DE_HALF)(_t), 0.0, 0.0),
           "doublet": lambda _t: (0.0, 0.0, E.doublet(s, DR_HALF)(_t)), "bank": lambda _t: (0.0, 0.0, 0.0)}[kind]
    if kind == "bank":
        x0 = x0.copy()
        x0[6] = s
    return t, E.rk4(f, x0, t, ctl)


def speed(y):
    return np.linalg.norm(y[:, :3], axis=1)


def alpha_deg(y):
    return np.degrees(np.arctan2(y[:, 2], y[:, 0]))


def step_record(sign):
    """The airspeed after an elevator step that stays: the aircraft swings about a new speed."""
    t, y = fly("elevator", sign * DE_STEP, 60.0, 0.01)
    return (t, speed(y), *E.peaks(t, speed(y)))


def pitch_record():
    """The elevator doublet: time, angle of attack, pitch rate, airspeed, and the three extremes of the
    airspeed that follow the input."""
    t, y = fly("pitch", DE_DOUBLET, 50.0, 0.002)
    tp, vp = E.peaks(t, speed(y))
    free = tp > 2.0 * DE_HALF + 0.5
    return t, alpha_deg(y), np.degrees(y[:, 4]), speed(y), tp[free][:3], vp[free][:3]


def first_half():
    """The first half of the elevator doublet, which is a step: time, angle of attack, and its first two extremes."""
    t, a = pitch_record()[:2]
    k = t < DE_HALF
    return (t[k], a[k], *E.peaks(t[k], a[k]))


def dutch_record():
    t, y = fly("doublet", DR_DOUBLET, 5.0, 0.002)
    r = np.degrees(y[:, 5])
    tp, rp = E.peaks(t, r)
    free = tp > 2.0 * DR_HALF + 0.2                                # after the end of the input
    return t, r, tp[free], rp[free], np.degrees(np.arcsin(y[:, 1] / speed(y)))


def roll_record():
    t, y = fly("aileron", DA_STEP, 1.0, 0.0005)
    return t, np.degrees(y[:, 3]), np.degrees(y[:, 6])


def spiral_record(model):
    t, y = fly("bank", PHI0, 60.0, 0.01, model)
    return t, np.degrees(y[:, 6])


def _printed():
    v = {}
    v["V"], v["g"] = fmt_dec(E.V_CR, 0), fmt_dec(E.G, 2)
    # ---- the matrices of the first loading
    m = E.Model(L_)
    A, B = m.long()
    Q, _ = m.lat()
    ndA = ((2, 2, 0, 2), (3, 2, 3, 0), (3, 1, 1, 0))               # decimals of the printed matrices
    ndQ = ((2, 0, 3, 3), (1, 2, 2, 0), (2, 2, 2, 0))
    for name, X, nd in (("A", A, ndA), ("Q", Q, ndQ)):
        for i in range(3):
            for j in range(4):
                if nd[i][j]:
                    v[f"{name}-{i}{j}"] = fmt_dec(X[i, j], nd[i][j])
                else:
                    assert X[i, j] == 0.0, "the entries printed as zero are zero"
    # ---- the modes from the eigenvalues
    for k, l in KEYS:
        lo, la = E.Model(l).long_modes(), E.Model(l).lat_modes()
        for name, o in (("ph", lo["phugoid"]), ("sp", lo["short"]), ("dr", la["dutch"])):
            nr = 3 if name == "ph" else 2
            v[f"{name}-re-{k}"], v[f"{name}-im-{k}"] = neg(o["lam"].real, nr), fmt_dec(abs(o["lam"].imag), nr)
            v[f"{name}-w-{k}"] = fmt_dec(o["wn"], 2)
            v[f"{name}-z-{k}"] = fmt_dec(o["zeta"], 3 if name == "sp" else 2)
            v[f"{name}-T-{k}"] = fmt_dec(o["T"], 1 if name == "ph" else 2)
            v[f"{name}-half-{k}"] = fmt_dec(o["t_half"], 1 if name == "ph" else 2)
        v["roll-re-" + k], v["roll-tau-" + k] = neg(la["roll"]["lam"], 1), fmt_dec(la["roll"]["tau"], 3)
        v["roll-half-" + k] = fmt_dec(la["roll"]["t_half"], 3)
        v["spi-re-" + k], v["spi-half-" + k] = neg(la["spiral"]["lam"], 3), fmt_dec(la["spiral"]["t_half"], 0)
        v["spi-tau-" + k] = fmt_dec(la["spiral"]["tau"], 0)
        v["zw-" + k] = fmt_dec(la["dutch"]["wn"] * la["dutch"]["zeta"], 1)
    # one eigenvalue by hand
    re, im = abs(num(v["sp-re-L"])), num(v["sp-im-L"])
    v["ex-w"] = fmt_dec(math.hypot(re, im), 1)
    v["ex-z"] = fmt_dec(re / num(v["ex-w"]), 2)
    v["ex-T"] = fmt_dec(2 * math.pi / im, 2)
    v["ex-half"] = fmt_dec(math.log(2) / re, 2)
    close_to(num(v["ex-w"]), num(v["sp-w-L"]), 0.051, "the frequency by hand")
    assert v["ex-T"] == v["sp-T-L"] and v["ex-half"] == v["sp-half-L"]
    # ---- Navion, for the scale of time
    v["nav-b"], v["nav-Td"] = "10.2", fmt_dec(2 * math.pi / (2.385 * math.sqrt(1 - 0.204 ** 2)), 1)
    v["scale"] = fmt_dec(math.sqrt(num(v["nav-b"]) / 1.43), 1)
    v["scaled-Td"] = fmt_dec(num(v["dr-T-L"]) * num(v["scale"]), 1)
    # ---- the derivatives 30% off
    for name, key, what in (("CMa", "CMa", lambda o: o.long_modes()["short"]["wn"]), ("CMq", "CMq", lambda o: o.long_modes()["short"]["zeta"]),
                            ("Cnb", "Cnb", lambda o: o.lat_modes()["dutch"]["wn"]), ("Cnr", "Cnr", lambda o: o.lat_modes()["dutch"]["zeta"]),
                            ("Clp", "Clp", lambda o: o.lat_modes()["roll"]["tau"]),
                            ("Clb", "Clb", lambda o: o.lat_modes()["spiral"]["lam"]), ("Cnb-s", "Cnb", lambda o: o.lat_modes()["spiral"]["lam"])):
        for tag, k in (("lo", 0.7), ("mid", 1.0), ("hi", 1.3)):
            o = E.Model(L_, over={key: k * E.derivatives(L_)[key]})
            x = what(o)
            if name in ("Clb", "Cnb-s"):
                v[f"s-{name}-{tag}"] = ("halves" if x < 0 else "doubles") + " in " + fmt_dec(math.log(2) / abs(x), 0) + " s"
            else:
                v[f"s-{name}-{tag}"] = fmt_dec(x, 3 if name == "Clp" else (1 if name in ("CMa", "Cnb") else 2))
    # ---- fin and dihedral
    for tag, o in (("base", m), ("dih", E.Model(L_, dihedral=DIH_NEW)), ("fin", with_fin(L_, FIN_BIGGER))):
        la = o.lat_modes()
        v[f"c-{tag}-w"], v[f"c-{tag}-z"] = fmt_dec(la["dutch"]["wn"], 1), fmt_dec(la["dutch"]["zeta"], 2)
        v[f"c-{tag}-half"], v[f"c-{tag}-s"] = fmt_dec(la["dutch"]["t_half"], 2), fmt_dec(la["spiral"]["t_half"], 0)
        assert la["spiral"]["lam"] < 0
    # ---- the best doublet: the spectrum of a doublet of half width h peaks where tan x = 2 x, x = w h / 2
    x = 1.1
    for _ in range(60):
        x = math.atan(2 * x)
    v["dbl"] = fmt_dec(2 * x / (2 * math.pi), 2)                  # half width over the period
    assert v["dbl"] == "0.37"
    v["h-dr"] = fmt_dec(num(v["dbl"]) * num(v["dr-T-L"]), 2)
    v["h-sp"] = fmt_dec(num(v["dbl"]) * num(v["sp-T-L"]), 2)
    v["fs-need"] = fmt_dec(20 / num(v["sp-T-L"]), 0)
    v["fs-att"], v["fs-imu"], v["fs-fg"] = "25", "50", "2"
    # ---- reading the Dutch roll: three extremes on the same side
    t, r, tp, rp, be = dutch_record()
    for i, k in enumerate((0, 2, 4)):
        v[f"rd-t{i}"], v[f"rd-r{i}"] = fmt_dec(tp[k], 2), fmt_dec(abs(rp[k]), 1)
    v["rd-beta"] = fmt_dec(np.max(np.abs(be)), 0)
    v["rd-T"] = fmt_dec((num(v["rd-t2"]) - num(v["rd-t0"])) / 2, 2)
    v["rd-d"] = fmt_dec(math.log(num(v["rd-r0"]) / num(v["rd-r1"])), 2)
    v["rd-d2"] = fmt_dec(math.log(num(v["rd-r0"]) / num(v["rd-r2"])) / 2, 2)
    d = num(v["rd-d"])
    v["rd-z"] = fmt_dec(d / math.sqrt(4 * math.pi ** 2 + d * d), 2)
    v["rd-z-short"] = fmt_dec(d / (2 * math.pi), 2)
    v["rd-w"] = fmt_dec(2 * math.pi / (num(v["rd-T"]) * math.sqrt(1 - num(v["rd-z"]) ** 2)), 1)
    close_to(num(v["rd-T"]), E.Model(L_).lat_modes()["dutch"]["T"], 0.01, "the period of the Dutch roll on the record")
    close_to(num(v["rd-z"]), E.Model(L_).lat_modes()["dutch"]["zeta"], 0.006, "the damping of the Dutch roll on the record")
    # ---- reading the phugoid: the swings between the extremes of the airspeed after the elevator doublet
    t, al, q, V, tp, vp = pitch_record()
    for i in range(3):
        v[f"ph-t{i}"], v[f"ph-V{i}"] = fmt_dec(tp[i], 2), fmt_dec(vp[i], 2)
    a, b, c = (num(v[f"ph-V{i}"]) for i in range(3))
    v["ph-s1"], v["ph-s2"] = fmt_dec(abs(b - a), 2), fmt_dec(abs(c - b), 2)
    v["ph-T"] = fmt_dec(num(v["ph-t2"]) - num(v["ph-t0"]), 1)
    v["ph-d"] = fmt_dec(2 * math.log(num(v["ph-s1"]) / num(v["ph-s2"])), 2)
    d = num(v["ph-d"])
    v["ph-z"] = fmt_dec(d / math.sqrt(4 * math.pi ** 2 + d * d), 2)
    v["ph-dip"] = fmt_dec(E.V_CR - V.min(), 1)
    lo = E.Model(L_).long_modes()
    close_to(num(v["ph-T"]), lo["phugoid"]["T"], 0.1, "the phugoid period on the record")
    close_to(num(v["ph-z"]), lo["phugoid"]["zeta"], 0.006, "the phugoid damping on the record")
    v["al-max"] = fmt_dec(np.abs(al).max(), 0)
    # a step that stays: another speed, and with it another period
    for s, sign in (("up", -1), ("dn", 1)):
        t, V, tp, vp = step_record(sign)
        v[f"ph-{s}-Vend"] = fmt_dec(V[-1], 1)
        close_to(tp[2] - tp[0], lo["phugoid"]["T"] + sign * 1.1, 0.2, "the period after a step, about a second off")
    # ---- the short period: overshoot and settling time from the eigenvalue, then from the record
    z, w = num(v["sp-z-L"]), num(v["sp-w-L"])
    v["os-c"] = fmt_dec(math.exp(-math.pi * z / math.sqrt(1 - z * z)), 3)
    v["ts-c"] = fmt_dec(3 / (z * w), 2)
    v["os-c-pct"] = fmt_dec(100 * num(v["os-c"]), 0)
    t, a, tp, ap = first_half()
    v["sh-ts"] = fmt_dec(t[(np.abs(a - ap[1]) > 0.05 * ap[1]) & (t < tp[1])][-1], 2)
    close_to(num(v["sh-ts"]), num(v["ts-c"]), 0.025, "the settling time of the short period on the record")
    kq = pitch_record()[2][: len(t)]
    v["q-peak"], v["q-level"] = fmt_dec(kq.max(), 0), fmt_dec(E.peaks(t, kq)[1][1], 0)
    v["sh-tp"], v["sh-peak"], v["sh-end"] = fmt_dec(tp[0], 2), fmt_dec(ap[0], 2), fmt_dec(ap[1], 2)
    v["sh-over"] = fmt_dec((num(v["sh-peak"]) - num(v["sh-end"])) / num(v["sh-end"]), 3)
    o = -math.log(num(v["sh-over"]))
    v["sh-ln"], v["sh-pct"] = fmt_dec(o, 2), fmt_dec(100 * num(v["sh-over"]), 0)
    v["sh-second"] = fmt_dec(100 * math.exp(-2 * math.pi * num(v["sp-z-L"]) / math.sqrt(1 - num(v["sp-z-L"]) ** 2)), 1)
    v["sh-z"] = fmt_dec(num(v["sh-ln"]) / math.sqrt(math.pi ** 2 + num(v["sh-ln"]) ** 2), 2)
    v["sh-T"] = fmt_dec(2 * num(v["sh-tp"]), 2)
    v["sh-w"] = fmt_dec(math.pi / (num(v["sh-tp"]) * math.sqrt(1 - num(v["sh-z"]) ** 2)), 1)
    close_to(num(v["sh-z"]), lo["short"]["zeta"], 0.02, "the damping of the short period on the record")
    close_to(num(v["sh-w"]), lo["short"]["wn"], 0.45, "the frequency of the short period on the record")
    # ---- reading the roll: 63% of the level part
    t, p, phi = roll_record()
    v["ro-level"] = fmt_dec(p.max(), 0)
    v["ro-63"] = fmt_dec(0.63 * num(v["ro-level"]), 0)
    v["ro-tau"] = fmt_dec(float(np.interp(num(v["ro-63"]), p[:300], t[:300])), 2)
    v["ro-phi"] = fmt_dec(phi[-1], 0)
    close_to(num(v["ro-tau"]), E.Model(L_).lat_modes()["roll"]["tau"], 0.0125, "the roll time constant on the record")
    d = E.derivatives(L_)
    v["Clda"], v["Clp"], v["b"] = fmt_dec(d["Clda"], 3), "0.567", "1.43"         # the digits of page 5.5
    close_to(num(v["Clp"]), abs(d["Clp"]), 0.0011, "the roll damping of page 5.5")
    v["ro-calc"] = fmt_dec(2 * E.V_CR / num(v["b"]) * num(v["Clda"]) / num(v["Clp"]) * DA_STEP, 0)
    v["ro-less"] = fmt_dec(100 * (1 - num(v["ro-level"]) / num(v["ro-calc"])), 0)
    # ---- reading the spiral
    t, ph = spiral_record("base")
    v["sr-a"], v["sr-b"] = fmt_dec(ph[2000], 2), fmt_dec(ph[5000], 2)
    v["sr-half"] = fmt_dec(30 * math.log(2) / math.log(num(v["sr-a"]) / num(v["sr-b"])), 0)
    close_to(num(v["sr-half"]), E.Model(L_).lat_modes()["spiral"]["t_half"], 1.6, "the spiral on the record")
    t, ph = spiral_record("nofin")
    v["sr-un"] = fmt_dec(ph[-1], 0)
    v["sr-un-dbl"] = fmt_dec(E.Model(L_, over=dict(Clb=E.derivatives(L_)["Clb_wing"])).lat_modes()["spiral"]["t_half"], 0)
    # ---- the formulas of page 10.3, for the comparison
    th = theory()
    for key in ("w2-L", "z2-L", "Tph-L", "zph-L", "tau-L", "wd-L", "zd-L"):
        v["th-" + key] = th[key]
    z, w = num(th["z2-L"]), num(th["w2-L"])
    v["th-os"] = fmt_dec(100 * math.exp(-math.pi * z / math.sqrt(1 - z * z)), 0)
    v["th-ts"] = fmt_dec(3 / (z * w), 2)
    return v


# ================================================================== figures
def elevator_doublet():
    """Two time scales in one record: the elevator and the angle of attack in the first seconds, the airspeed
    in the first minute."""
    v = _printed()
    fig, (ax0, ax1, ax2) = data_axes(6.6, 7.0, nrows=3, grid=False, height_ratios=[0.75, 2.0, 2.2])
    fig.subplots_adjust(left=0.125, right=0.97, bottom=0.085, top=0.975, hspace=0.52)
    p0, p1 = ax0.get_position(), ax1.get_position()                # the elevator close above the curve it drives
    ax0.set_position([p0.x0, p1.y1 + 0.03, p0.width, p0.height])
    t, a, _, V, tp, vp = pitch_record()
    h, d = DE_HALF, DE_DOUBLET
    ax0.plot([0, 0, h, h, 2 * h, 2 * h, 4.0], [0, -d, -d, d, d, 0, 0], **series_kw(0))
    ax0.set_ylim(-3.2, 3.2)
    ax0.set_yticks([-2, 0, 2])
    ax0.yaxis.set_major_formatter(lambda x, _: neg(x, 0))
    ax0.set_ylabel("Elevator,\ndegrees")
    text(ax0, (2 * h, 0.0), "controls held still", direction=60, dist=6, fs=FS_SMALL, offset=(18, 0))
    _, _, t1, a1 = first_half()
    k = t <= 4.0
    ax1.plot(t[k], a[k], **series_kw(0))
    ax1.plot([0.0, h], [a1[1], a1[1]], **LIMIT_KW, zorder=1.5)
    text(ax1, (h, a1[1]), f"settles at {v['sh-end']}°", direction=0, dist=8, fs=FS_SMALL, color=STEEL)
    ax1.plot([t1[0]], [a1[0]], marker="o", ms=MS_POINT, color=INK, zorder=6)
    text(ax1, (t1[0], a1[0]), f"first peak, {v['sh-peak']}° at {v['sh-tp']} s", direction=90, dist=8, fs=FS_SMALL, ha="left")
    ax1.set_ylim(-2.6, 3.2)
    ax1.set_yticks([-2, -1, 0, 1, 2, 3])
    ax1.yaxis.set_major_formatter(lambda x, _: neg(x, 0))
    ax1.set_ylabel("Change of angle\nof attack, degrees")
    for ax in (ax0, ax1):
        ax.set_xlim(0.0, 4.0)
        ax.set_xticks(np.arange(0.0, 4.1, 0.5))
    ax0.tick_params(labelbottom=False)
    ax1.set_xlabel("Time, s: the first four seconds")
    ax2.plot(t, V, **series_kw(0))
    ax2.plot([0.0, 50.0], [E.V_CR, E.V_CR], **LIMIT_KW, zorder=1.5)
    ax2.plot(tp, vp, marker="o", ms=MS_POINT, ls="none", color=INK, zorder=6)
    for i in range(3):
        text(ax2, (tp[i], vp[i]), f"{i + 1}: {v[f'ph-V{i}']} at {v[f'ph-t{i}']} s", direction=90 if vp[i] > E.V_CR else -90, dist=8, fs=FS_SMALL)
    ax2.set_xlim(0.0, 50.0)
    ax2.set_ylim(22.0, 25.6)
    ax2.set_xticks(np.arange(0, 51, 10))
    ax2.set_yticks([22, 23, 24, 25])
    ax2.set_xlabel("Time, s: the first fifty seconds")
    ax2.set_ylabel("Airspeed, m/s")
    save_figure(fig, "p104-elevator-doublet")


def rudder_doublet():
    """The Dutch roll after a rudder doublet, with the envelope and the extremes read from the record."""
    v = _printed()
    fig, (ax1, ax2) = data_axes(6.6, 5.4, nrows=2, sharex=True, grid=False, height_ratios=[1.0, 2.6])
    fig.subplots_adjust(left=0.125, right=0.97, bottom=0.11, top=0.97, hspace=0.16)
    h = DR_HALF
    ax1.plot([0, 0, h, h, 2 * h, 2 * h, 5.0], [0, DR_DOUBLET, DR_DOUBLET, -DR_DOUBLET, -DR_DOUBLET, 0, 0], **series_kw(0))
    ax1.set_ylim(-4.2, 4.2)
    ax1.set_yticks([-3, 0, 3])
    ax1.yaxis.set_major_formatter(lambda x, _: neg(x, 0))
    ax1.set_ylabel("Rudder,\ndegrees")
    text(ax1, (2 * h, 0.0), "controls held still", direction=60, dist=6, fs=FS_SMALL, offset=(18, 0))
    t, r, tp, rp, _ = dutch_record()
    ax2.plot(t, r, **series_kw(0))
    lam = E.Model(L_).lat_modes()["dutch"]["lam"].real
    tt = np.linspace(tp[0], 5.0, 200)
    env = abs(rp[0]) * np.exp(lam * (tt - tp[0]))
    for s in (1, -1):
        ax2.plot(tt, s * env, **LIMIT_KW, zorder=1.8)
    text(ax2, (tt[70], env[70]), "envelope", direction=60, dist=5, fs=FS_SMALL, color=STEEL)
    for i, k in enumerate((0, 2, 4)):
        ax2.plot([tp[k]], [rp[k]], marker="o", ms=MS_POINT, color=INK, zorder=6)
        text(ax2, (tp[k], rp[k]), f"{MINUS}{v[f'rd-r{i}']}\n{v[f'rd-t{i}']} s", direction=-90, dist=8, fs=FS_SMALL,
             offset=((0, 0), (20, 2), (12, 0))[i])
    ax2.set_xlim(0.0, 5.0)
    ax2.set_ylim(-56.0, 46.0)
    ax2.set_yticks(np.arange(-40, 41, 20))
    ax2.yaxis.set_major_formatter(lambda x, _: neg(x, 0))
    ax2.set_xlabel("Time, s")
    ax2.set_ylabel("Yaw rate, degrees per second")
    save_figure(fig, "p104-rudder-doublet")


def roll_step():
    """The roll rate after an aileron step, with the 63% mark."""
    v = _printed()
    t, p, phi = roll_record()
    fig, ax = data_axes(6.4, 4.0, grid=False)
    fig.subplots_adjust(left=0.125, right=0.97, bottom=0.15, top=0.97)
    ax.plot(t, p, **series_kw(0))
    lv, m63, tau = num(v["ro-level"]), num(v["ro-63"]), float(np.interp(num(v["ro-63"]), p[:300], t[:300]))
    ax.plot([0.0, 0.42], [lv, lv], **LIMIT_KW, zorder=1.5)
    text(ax, (0.42, lv), f"levels off at {v['ro-level']}", direction=0, dist=6, fs=FS_SMALL, color=STEEL)
    ax.plot([0.0, tau, tau], [m63, m63, 0.0], color=INK, lw=0.9, zorder=2)
    ax.plot([tau], [m63], marker="o", ms=MS_POINT, color=INK, zorder=6)
    text(ax, (tau, m63), f"63%: {v['ro-63']} after {v['ro-tau']} s", direction=0, dist=9, fs=FS_SMALL)
    callout(ax, (0.62, float(np.interp(0.62, t, p))), "the Dutch roll starts and\nchanges the roll rate", at=(0.62, 20.0), fs=FS_SMALL,
            ha="center", backing=False)
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 50.0)
    ax.set_xticks(np.arange(0.0, 1.01, 0.2))
    ax.set_yticks(np.arange(0, 51, 10))
    ax.set_xlabel("Time after a step of 3° of aileron, s")
    ax.set_ylabel("Roll rate, degrees per second")
    save_figure(fig, "p104-roll-step")


def spiral():
    """The bank angle left alone: stable with the whole dihedral effect, unstable without the fin term."""
    fig, ax = data_axes(6.4, 3.9, grid=False)
    fig.subplots_adjust(left=0.105, right=0.97, bottom=0.15, top=0.97)
    for i, (model, name, up) in enumerate((("base", "all terms of $C_{l_\\beta}$: stable", -1),
                                           ("nofin", "without the fin term: unstable", 1))):
        t, ph = spiral_record(model)
        ax.plot(t, ph, **series_kw(3 * i))
        text(ax, (33.0, float(np.interp(33.0, t, ph))), name, direction=90 + 45 * up if up > 0 else -120, dist=9, fs=FS_SMALL,
             color=series_text(3 * i), ha="right")
    ax.set_xlim(0.0, 60.0)
    ax.set_ylim(0.0, 16.0)
    ax.set_xticks(np.arange(0, 61, 10))
    ax.set_yticks(np.arange(0, 17, 4))
    ax.set_xlabel("Time with the controls centered, s")
    ax.set_ylabel("Bank angle, degrees")
    save_figure(fig, "p104-spiral")


def make_all():
    elevator_doublet()
    rudder_doublet()
    roll_step()
    spiral()


def values():
    v = _printed()
    skip = ("spi-tau-L", "spi-tau-E", "g", "roll-tau-E", "s-Cnb-s-lo", "s-Cnb-s-mid", "s-Cnb-s-hi", "rd-z-short", "sh-T", "sh-second",
            "ro-phi", "sr-un-dbl", "rd-d2", "sh-pct", "h-sp")        # steps the page does not print
    record_all(TAG, {k: x for k, x in v.items() if k not in skip})

"""Figures and values of 9.5 Sensitivity and the day of the flight (notes/chapter-9/sensitivity.md).

How the stall speed, the ground roll, the rate of climb and the endurance of the invented survey
aircraft change with its weight, wing area, zero-lift drag and the air density; one input
changed at a time, from five disciplines, against the margins the aircraft has; and a bad day
at the field. Every number is computed with the model of chapter_9/example.py, whose inputs are
changed inside change() and put back. The sizes of the changes and the conditions of the bad day
are invented for these notes.

Not modeled in a change: the drag of trimming keeps the center of gravity of the example.
"""
import math
import types
from contextlib import contextmanager
from functools import lru_cache

import numpy as np

from chapter_9.style import *
from chapter_9 import example as X
from chapter_9 import p92_takeoff_climb_turn as P2
from chapter_9.example import E5, E6, E8, G, W, XCG, M, num
from chapter_5.example import B as B5, GEO as G5, N as N5

TAG = "p95"
WIND = 8.0                                      # m/s, the wind of the survey requirement (page 1.3)
CACHES = ("v_max", "sweep", "optima", "climb", "mission", "rho_takeoff_limit", "_thrust_table")


def _clear():
    for name in CACHES:
        getattr(X, name).cache_clear()


@contextmanager
def change(S=1.0, cd0=None, clmax=None, thrust=1.0, r_pack=1.0, energy=1.0, avionics=1.0, voc=None):
    """The example with some inputs changed: factors on the wing area, on the thrust at the same shaft
    power, on the pack resistance, on the usable energy and on the average avionics power, and new
    values of the zero-lift drag and of the maximum lift coefficient. voc is the open-circuit voltage
    of the pack called nominal; inside such a block only that pack is used."""
    vnom = X.V_NOM
    keep = (X.S, X.CD0, X.CLMAX, X.R_PACK, X.E_USABLE, X.P_AVIONICS, X.cd_trim, X.E5)
    ct0 = E6.ct
    d = 0.0 if cd0 is None else cd0 - X.CD0
    old_trim = X.cd_trim

    def cd(CL, xcg, *a, **k):
        return old_trim(CL, xcg, *a, **k) + d

    def ld(xcg):
        CL = np.linspace(0.05, X.CLMAX, 27001)
        r = CL / cd(CL, xcg)
        i = int(np.argmax(r))
        return float(r[i]), float(CL[i])

    _clear()
    X.S *= S
    X.CD0 += d
    X.CLMAX = X.CLMAX if clmax is None else clmax
    X.R_PACK *= r_pack
    X.E_USABLE *= energy
    X.P_AVIONICS *= avionics
    X.cd_trim, X.E5 = cd, types.SimpleNamespace(ld_max_trim=ld)
    if voc is not None:
        X.V_NOM = voc
    if thrust != 1.0:
        E6.ct = lambda J, name=None: ct0(J, name) * thrust
    try:
        yield
    finally:
        X.S, X.CD0, X.CLMAX, X.R_PACK, X.E_USABLE, X.P_AVIONICS, X.cd_trim, X.E5 = keep
        E6.ct, X.V_NOM = ct0, vnom
        _clear()


def results(w=W, sm=None, rho=X.RHO0, wind=0.0, mu=X.MU):
    """The results the page compares: the ground roll on a nominal pack, the best rate of climb and the
    stall speed, the energy left after the mission in calm air and in the wind of the requirement, and the static margin with the camera."""
    t = X.takeoff(w, pack="nominal", rho=rho, wind=wind, mu=mu)
    c = X.climb(w, rho=rho)
    m = X.mission(w, rho=rho)
    mw = X.mission(w, wind=WIND, rho=rho)
    return dict(left_w=mw["left"], s=None if t is None else t["s"], roc=c["y"]["roc"], gamma=c["lo"]["gamma"],
                Vs=X.stall_speed(w, rho), left=m["left"], share=100.0 * m["left"] / X.E_USABLE,
                t=X.endurance_range(w, rho)["t_min"], sm=sm)


# ============================================================ one input at a time
SM0 = N5("x_np") - XCG                          # static margin with the camera on board
F_STRUCT, F_S, F_CD0, CL_LOW, F_T, F_E, F_AV, DX_CAM = 1.10, 0.90, 1.20, 1.3, 0.90, 0.80, 1.50, 0.020


def _wing_smaller():
    """Zero-lift drag coefficient and static margin of the example with F_S times the wing area, the
    aspect ratio, the tail and the fuselage unchanged, the quarter chord and the center of gravity
    where they are."""
    wing = N5("CD0-wing") * (1.0 + G5["misc"])
    cd0 = wing + (N5("CD0") - wing) / F_S
    mac = math.sqrt(F_S)                        # chord over the chord of the example
    r = G5["St_S"] / F_S
    VH = r * N5("arm") / mac
    xn = G5["x_ac"] + N5("aT-eff") * VH / (N5("aW") + r * N5("aT-eff"))
    xc = G5["x_ac"] + (XCG - G5["x_ac"]) / mac
    return cd0, xn - xc


@lru_cache(None)
def cases():
    """The rows of the sensitivity table: name, discipline, results."""
    rows = E8.mass_properties()["rows"]
    st = [r for r in rows if r["group"] == "structure"]
    m_st = sum(r["m"] for r in st) / 1000.0
    x_st = sum(r["m"] * r["x"] for r in st) / 1000.0 / m_st if "x" in st[0] else 0.376
    dm = (F_STRUCT - 1.0) * m_st
    x_cg = X.LOADED["cg"][0]
    sm_st = SM0 - dm * (x_st - x_cg) / (M + dm) / N5("mac")
    sm_cam = SM0 - X.M_PAYLOAD * DX_CAM / M / N5("mac")
    cd0_s, sm_s = _wing_smaller()
    out = [("base", results(sm=SM0))]
    out.append(("struct", results(w=W + dm * G, sm=sm_st)))
    with change(S=F_S, cd0=cd0_s):
        out.append(("area", results(sm=sm_s)))
    with change(cd0=F_CD0 * X.CD0):
        out.append(("cd0", results(sm=SM0)))
    with change(clmax=CL_LOW):
        out.append(("clmax", results(sm=SM0)))
    with change(thrust=F_T):
        out.append(("thrust", results(sm=SM0)))
    with change(energy=F_E):
        out.append(("energy", results(sm=SM0)))
    with change(avionics=F_AV):
        out.append(("avionics", results(sm=SM0)))
    out.append(("camera", results(sm=sm_cam)))
    r = results(sm=SM0)
    for k in ("s", "roc", "Vs", "left"):
        close_to(r[k], out[0][1][k], 1e-12, "the example is put back as it was")
    return dict(out), dict(dm=dm)


# ==================================================================== the bad day
WIND_T, MU_BAD, F_R, F_C = P2.TAILWIND, P2.MU_HIGH, 2.0, 0.80


@lru_cache(None)
def bad_day():
    """The roll on a nominal pack, the climb angle after liftoff on the same pack and the energy left
    for each condition of the bad day, alone and together."""
    def one(rho=X.RHO0, wind=0.0, mu=X.MU, weak=False, left=True):
        with change(r_pack=F_R if weak else 1.0, energy=F_C if weak else 1.0):
            t = X.takeoff(pack="nominal", rho=rho, wind=wind, mu=mu)
            c = X.climb_at(X.K_SPEED * X.stall_speed(W, rho), W, "nominal", rho)
            return dict(s=t["s"], gamma=c["gamma"], left=X.mission(rho=rho)["left"])
    hot = X.RHO_FIELD
    return dict(ref=one(), tail=one(wind=-WIND_T), mu=one(mu=MU_BAD), weak=one(weak=True), hot=one(rho=hot),
                all=one(rho=hot, wind=-WIND_T, mu=MU_BAD, weak=True))


# ============================================================ the limits of the flight test card
FIELD_H, T_LIM, V_LIM, TAIL_LIM = 200.0, 30.0, 16.0, 1.0     # m, deg C, V at rest, m/s (invented)


@lru_cache(None)
def card():
    """The roll with every limit of the card reached at the same time, the roll when the pack is the
    nominal one and there is no wind, and the time after which a used pack is at its floor."""
    p = 101325.0 * (1.0 - 0.0065 * FIELD_H / 288.15) ** (G / (287.05 * 0.0065))
    rho = p / (287.05 * (T_LIM + 273.15))
    with change(voc=V_LIM):
        s = X.takeoff(pack="nominal", rho=rho, wind=-TAIL_LIM, mu=MU_BAD)["s"]
    s_nom = X.takeoff(pack="nominal", rho=rho, mu=MU_BAD)["s"]
    m = X.mission()
    warm = m["segs"][0]["E"]
    t = (m["T"] - X.T_WU) * (F_C * X.E_USABLE - warm) / (m["E"] - warm) / 60.0
    return dict(rho=rho, da=X.density_altitude(rho), s=s, s_nom=s_nom, t=t)


# ============================================================================== printed values
ROWS = ("struct", "area", "cd0", "clmax", "thrust", "energy", "avionics", "camera")
MINUS = "\u2212"


def _pct(new, old):
    """A change in percent with its sign, one decimal."""
    x = 100.0 * (new / old - 1.0)
    return ("+" if x > 0 else MINUS) + fmt_dec(abs(x), 1)


@lru_cache(None)
def _printed():
    """Every number page 9.5 prints, each from the printed digits before it."""
    v = {}
    c, extra = cases()
    base = c["base"]
    # ---- the theory
    v["k2"] = fmt_dec(X.K_SPEED ** 2, 2)
    y = X.climb()
    v["T-y"], v["D-y"] = fmt_dec(y["y"]["T"], 2), fmt_dec(y["y"]["T"] - W * math.sin(math.radians(y["y"]["gamma"])), 2)
    v["DT-share"] = fmt_dec(100.0 * num(v["D-y"]) / num(v["T-y"]), 0)
    v["CL-limit"] = fmt_dec(X.CL_LIMIT, 3)
    v["CD0"], v["K"] = fmt_dec(X.CD0, 4), fmt_dec(X.K_IND, 4)
    v["CDi-limit"] = fmt_dec(num(v["K"]) * num(v["CL-limit"]) ** 2, 4)
    v["cd0-exp"] = fmt_dec(num(v["CD0"]) / (num(v["CD0"]) + num(v["CDi-limit"])), 2)
    # ---- the heavier structure: predicted with the exponents, and computed
    v["m-st"] = fmt_dec(10.0 * 1000.0 * extra["dm"], 1)
    v["dm"] = fmt_dec(0.1 * num(v["m-st"]), 0)
    v["M-g"] = fmt_dec(1000.0 * M, 0)
    r = 1.0 + num(v["dm"]) / num(v["M-g"])
    v["dW-pct"] = fmt_dec(100.0 * (r - 1.0), 1)
    for key, expo, name in (("Vs", 0.5, "Vs"), ("s", 2.0, "s"), ("roc", -1.0, "roc"), ("t", -1.5, "t")):
        v[f"pred-{key}"] = _pct(r ** expo, 1.0)
        v[f"comp-{key}"] = _pct(c["struct"][name], base[name])
    v["P-av"] = fmt_dec(X.P_AVIONICS, 1)
    # ---- one input at a time
    for k in ("base",) + ROWS:
        q = c[k]
        v[f"{k}-Vs"] = fmt_dec(q["Vs"], 2)
        v[f"{k}-s"] = fmt_dec(q["s"], 2)
        v[f"{k}-roc"] = fmt_dec(q["roc"], 2)
        v[f"{k}-left"] = fmt_dec(q["left_w"], 2, minus=MINUS)
        v[f"{k}-sm"] = fmt_dec(q["sm"], 3)
    v["Vs-req"], v["s-req"] = fmt_dec(X.V_S_REQ, 0), fmt_dec(X.S_TO_REQ, 0)
    v["wind"] = fmt_dec(WIND, 0)
    v["s-room"] = fmt_dec(num(v["s-req"]) - num(v["base-s"]), 2)
    v["left-pct"] = fmt_dec(100.0 * num(v["base-left"]) / X.E_USABLE, 0)
    v["struct-ds"] = fmt_dec(num(v["struct-s"]) - num(v["base-s"]), 2)
    v["struct-s-share"] = fmt_dec(100.0 * num(v["struct-ds"]) / num(v["s-room"]), 0)
    v["struct-dE"] = fmt_dec(num(v["base-left"]) - num(v["struct-left"]), 2)
    v["struct-E-share"] = fmt_dec(100.0 * num(v["struct-dE"]) / num(v["base-left"]), 0)
    assert all(num(v[f"{k}-s"]) < num(v["s-req"]) for k in ROWS), "no single change breaks the ground roll"
    assert [k for k in ROWS if num(v[f"{k}-left"]) < 0.0] == ["cd0", "thrust", "energy"]
    assert [k for k in ROWS if num(v[f"{k}-Vs"]) > num(v["Vs-req"])] == ["area"]
    assert [k for k in ROWS if not 0.10 <= num(v[f"{k}-sm"]) <= 0.20] == ["area"]
    # ---- the bad day
    b = bad_day()
    for k in ("ref", "tail", "mu", "weak", "hot", "all"):
        v[f"day-{k}-s"] = fmt_dec(b[k]["s"], 2)
        v[f"day-{k}-gam"] = fmt_dec(b[k]["gamma"], 1)
        v[f"day-{k}-left"] = fmt_dec(b[k]["left"], 2, minus=MINUS)
    f = 1.0
    for k in ("tail", "mu", "weak", "hot"):
        v[f"f-{k}"] = fmt_dec(num(v[f"day-{k}-s"]) / num(v["day-ref-s"]), 3)
        f *= num(v[f"f-{k}"])
    v["f-all"] = fmt_dec(f, 3)
    v["s-mult"] = fmt_dec(num(v["f-all"]) * num(v["day-ref-s"]), 1)
    v["s-add"] = fmt_dec(num(v["day-ref-s"]) + sum(num(v[f"day-{k}-s"]) - num(v["day-ref-s"]) for k in ("tail", "mu", "weak", "hot")), 1)
    v["s-mu-weak"] = fmt_dec(num(v["f-mu"]) * num(v["f-weak"]) * num(v["day-ref-s"]), 1)
    assert num(v["s-mu-weak"]) > num(v["s-req"]) > num(v["day-weak-s"]) > num(v["day-mu-s"])
    assert num(v["day-tail-s"]) > num(v["s-req"]) and num(v["day-hot-s"]) > num(v["s-req"])
    v["w-tail"], v["mu-bad"], v["mu"] = fmt_dec(WIND_T, 0), fmt_dec(MU_BAD, 2), fmt_dec(X.MU, 2)
    v["gam-req"] = fmt_dec(X.GAMMA_REQ, 0)
    # ---- the card
    k = card()
    v["h-field"], v["T-lim"] = fmt_dec(FIELD_H, 0), fmt_dec(T_LIM, 0)
    v["V-lim"], v["tail-lim"] = fmt_dec(V_LIM, 1), fmt_dec(TAIL_LIM, 0)
    v["V-cell-lim"] = fmt_dec(num(v["V-lim"]) / X.PACK["cells"], 1)
    v["da-lim"] = fmt_dec(k["da"], 0)
    v["s-card"] = fmt_dec(k["s"], 1)
    v["s-card-nom"] = fmt_dec(k["s_nom"], 1)
    v["V-nom"] = fmt_dec(X.V_NOM, 1)
    assert num(v["s-card"]) < num(v["s-req"]) < num(v["s-card-nom"])
    v["t-card"] = fmt_dec(k["t"], 1)
    return v


# ===================================================================================== figure
NAMES = {"base": "Present design", "struct": "Structure\n10% heavier", "area": "Wing area\n10% smaller",
         "cd0": "Zero-lift drag\n20% higher", "clmax": "Maximum lift\n1.3, not 1.4", "thrust": "Propeller thrust\n10% lower",
         "energy": "Battery energy\n20% lower", "avionics": "Avionics power\n50% higher"}


def sensitivity():
    """Two bar panels with one list of changes: the ground roll against its limit and the energy left
    after the survey in the wind of the requirement."""
    v = _printed()
    fig, (ax1, ax2) = data_axes(6.5, 5.0, ncols=2, grid=False)
    ax1.set_position([0.235, 0.115, 0.355, 0.82])
    ax2.set_position([0.625, 0.115, 0.355, 0.82])
    order = sorted((k for k in NAMES if k != "base"), key=lambda k: num(v[f"{k}-left"]))
    order = ["base"] + order
    y = np.arange(len(order))[::-1]
    req = num(v["s-req"])
    for yi, k in zip(y, order):
        s, e = num(v[f"{k}-s"]), num(v[f"{k}-left"])
        for ax, val, txt, ok in ((ax1, s, v[f"{k}-s"], s <= req), (ax2, e, v[f"{k}-left"], e >= 0.0)):
            ax.barh(yi, val, height=0.62, color=PASS_FILL if ok else FAIL_FILL, edgecolor=INK, lw=1.2,
                    hatch=None if ok else FAIL_HATCH, zorder=3)
        text(ax1, (s, yi), v[f"{k}-s"], direction=180, dist=5, fs=FS_SMALL, backing=PASS_FILL)
        text(ax2, (max(e, 0.0), yi), v[f"{k}-left"], direction=0, dist=5, fs=FS_SMALL, backing=False)
    ax1.set_yticks(y, [NAMES[k] for k in order])
    ax2.set_yticks(y, [""] * len(order))
    for ax in (ax1, ax2):
        ax.set_ylim(-0.6, len(order) - 0.4)
    ax1.set_xlim(0.0, 35.0)
    ax1.set_xticks(np.arange(0, 31, 10))
    ax1.set_xlabel("Ground roll, m")
    ax2.set_xlim(-7.0, 4.0)
    ax2.set_xticks(np.arange(-6, 4, 2))
    ax2.xaxis.set_major_formatter(mticker.FuncFormatter(lambda u, _: f"{u:.0f}".replace("-", MINUS)))
    ax2.set_xlabel("Energy left, Wh")
    top = len(order) - 0.4
    ax1.plot([req, req], [-0.6, top], zorder=4, **LIMIT_KW)
    ax2.plot([0.0, 0.0], [-0.6, top], zorder=4, **LIMIT_KW)
    text(ax1, (req, top), f"at most {v['s-req']} m", direction=90, dist=2, fs=FS_SMALL, color=STEEL, backing=False)
    text(ax2, (0.0, top), "at least 0", direction=90, dist=2, fs=FS_SMALL, color=STEEL, backing=False)
    save_figure(fig, "p95-sensitivity")


def make_all():
    sensitivity()


def values():
    """Every number page 9.5 prints."""
    record_all(TAG, _printed())


if __name__ == "__main__":
    pass

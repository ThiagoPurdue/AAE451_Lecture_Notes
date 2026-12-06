"""Figures and values of 9.4 Validation and verification (notes/chapter-9/validation.md).

Two figures: the error of every assumption of Chapters 2 to 8 that this chapter can test, and of
every earlier prediction, grouped, with filled markers for errors on the safe side; and the true
airspeed and the wind found from the ground speeds of two opposite legs. The hot-field takeoff
is page 9.2's figure; this page links to it. The numbers are the performance model of
chapter_9/example.py and the printed values of Chapters 2, 3, 5, 6 and 8.

The sensitivity to the Oswald efficiency raises the induced drag factor k = 1/(pi e AR) of the
model for a lower e and flies the mission again: the example's drag functions are swapped for
the run and put back, with every cached result cleared before and after (oswald()). The
sensitivity to the maximum lift coefficient swaps it the same way (clmax()). The low-rpm penalty
of page 6.1 raises the propeller's power coefficient by the share page 6.1 prints, on the survey
lines and turns only (low_rpm()).

The outcome rule of the requirements table: an analysis row is Verified when the requirement
holds over the plausible range of every assumed input it rests on (corners()); the table prints
the prediction and the worst value over the ranges.
"""
import json
import math
import os
import types
from contextlib import contextmanager
from functools import lru_cache
from pathlib import Path

import numpy as np

from chapter_9.style import *
from chapter_9 import example as X
from chapter_9.example import num, EX
from chapter_5 import example as E5
from chapter_3 import example as C3
from chapter_6 import example as E6
from chapter_9.p93_mission_and_payload import lines_possible, max_wind, split, fmt_floor

TAG = "p94"
MINUS = "−"                    # the minus sign of numbers printed outside math (tables, prose)
_HERE = Path(__file__).resolve().parent
C3V = json.loads((_HERE.parent / "chapter_3" / "values.json").read_text(encoding="utf-8"))["takeoff-weight"]
C5M = json.loads((_HERE.parent / "chapter_5" / "values.json").read_text(encoding="utf-8"))
C5V, C51 = C5M["drag-buildup"], C5M["wing-design"]
C6M = json.loads((_HERE.parent / "chapter_6" / "values.json").read_text(encoding="utf-8"))
C6V, C62, C61 = C6M["matching"], C6M["motor-and-battery"], C6M["propellers"]
C7V = json.loads((_HERE.parent / "chapter_7" / "values.json").read_text(encoding="utf-8"))["power-and-wiring"]
C23 = json.loads((_HERE.parent / "chapter_2" / "values.json").read_text(encoding="utf-8"))["design-point"]
MU_HI = num(C23["alt-mu"])     # the high end of the rolling friction: the value page 2.3's sensitivity table tries
assert MU_HI > X.MU == num(C23["mu"])
N5e = E5.N("e")                                      # the Oswald efficiency of page 5.2
E_LO = num(C5V["e-lo"])                                # 0.70, the bottom of the typical range of page 5.2
E_LIST = (N5e, 0.85, EX["e"], E_LO)                    # the Oswald efficiencies of the sensitivity table
CLMAX_LOW = 1.3                # the low end of the range: an allowance below the wing estimate of page 5.1
CLMAX_RANGE = (CLMAX_LOW, EX["CLmax"])                 # the plausible range of the maximum lift coefficient
E_RANGE = (E_LO, N5e)                                  # the plausible range of the Oswald efficiency
# page 6.1: near 5,000 rpm the propeller needs this share (percent) more shaft power for the same thrust
# power than near 6,000 rpm, the speed of its data; the survey lines and turns run near 5,400 rpm
SHARE_PCT = C61["run-power-more"]
DRAG_CACHES = ("v_max", "sweep", "optima", "climb", "mission", "rho_takeoff_limit")
assert X.E6 is E6, "one propeller model"


# ================================================================ the Oswald efficiency
def _clear():
    for name in DRAG_CACHES:
        getattr(X, name).cache_clear()


@contextmanager
def oswald(e):
    """The example flown with the Oswald efficiency e in place of the computed one: the induced
    drag factor of the wing raised by 1/(pi e AR) - 1/(pi e_computed AR), applied to the lift
    coefficient of the aircraft in the trimmed polar, the ground roll and the best glide."""
    dK = 1.0 / (math.pi * EX["AR"] * e) - 1.0 / (math.pi * EX["AR"] * N5e)
    cd0, K0, E50 = X.cd_trim, X.K_IND, X.E5

    def cd(CL, xcg, *a, **k):
        return cd0(CL, xcg, *a, **k) + dK * np.asarray(CL) ** 2

    def ld(xcg):
        CL = np.linspace(0.05, EX["CLmax"], 27001)
        r = CL / cd(CL, xcg)
        i = int(np.argmax(r))
        return float(r[i]), float(CL[i])

    _clear()
    X.cd_trim, X.K_IND, X.E5 = cd, K0 + dK, types.SimpleNamespace(ld_max_trim=ld)
    try:
        yield
    finally:
        X.cd_trim, X.K_IND, X.E5 = cd0, K0, E50
        _clear()


@contextmanager
def clmax(c):
    """The example with the maximum lift coefficient c in place of the assumed one: the stall
    speed, and with it the liftoff speed of the ground roll, move; nothing else is changed."""
    c0 = X.CLMAX
    _clear()
    X.CLMAX = c
    try:
        yield
    finally:
        X.CLMAX = c0
        _clear()


@lru_cache(None)
def sensitivity():
    """Mission energy, survey lines possible in calm air and in the wind of the wind requirement,
    and endurance, for each Oswald efficiency of E_LIST."""
    base = X.mission()["E"]
    out = []
    for e in E_LIST:
        with oswald(e):
            m, mw = X.mission(), X.mission(wind=X.HEADWIND)
            out.append(dict(e=e, E=m["E"], lines=m["lines_possible"], lines_w=lines_possible(mw, X.HEADWIND),
                            t=X.endurance_range()["t_min"]))
    close_to(X.mission()["E"], base, 1e-12, "the example is put back as it was")
    close_to(out[0]["E"], base, 1e-12, "with the computed e the sensitivity run is the mission")
    return out


@contextmanager
def low_rpm(share):
    """The propeller with `share` more shaft power for the same thrust: its power coefficient raised
    by that share at every advance ratio, its thrust coefficient unchanged (page 6.1). Used only
    for the survey lines and turns, which run below the rotation speed of the data."""
    cp0 = E6.cp
    E6.cp = lambda J, name=None: cp0(J, name) * (1.0 + share)
    try:
        yield
    finally:
        E6.cp = cp0


def rpm_penalty(wind=None):
    """Battery power of a survey line and a turn, plain and with the low-rpm share of page 6.1, and
    the extra energy of the lines and turns of the mission in the wind (the example as it stands,
    so inside oswald() it is the penalty at that e)."""
    wind = X.HEADWIND if wind is None else wind
    share = num(SHARE_PCT) / 100.0
    ln0, tn0 = X.level(X.V_TURN), X.turn()
    with low_rpm(share):
        ln1, tn1 = X.level(X.V_TURN), X.turn()
    close_to(ln1["op"]["rpm"], ln0["op"]["rpm"], 1e-6, "the same thrust at the same speed: the same rotation speed")
    close_to(ln1["op"]["P"] / ln0["op"]["P"], 1.0 + share, 1e-9, "the shaft power rises by the share")
    m = X.mission(wind=wind)
    t_l = sum(s["t"] for s in m["segs"] if s["name"].startswith("Line"))
    t_t = sum(s["t"] for s in m["segs"] if s["name"].startswith("Turn"))
    dE = ((ln1["Pc"] - ln0["Pc"]) * t_l + (tn1["Pc"] - tn0["Pc"]) * t_t) / 3600.0
    return dict(Pl0=ln0["Pc"], Pl1=ln1["Pc"], Pt0=tn0["Pc"], Pt1=tn1["Pc"], dE=dE, left=m["left"],
                rpm_l=ln0["op"]["rpm"], rpm_t=tn0["op"]["rpm"],
                # at the pack terminals (what a power module there logs): speed controller + avionics
                Pterm0=ln0["op"]["PB"] + X.P_AVIONICS, Pterm1=ln1["op"]["PB"] + X.P_AVIONICS)


@lru_cache(None)
def e_wind(penalty=False):
    """The Oswald efficiency at which the mission in the wind of the wind requirement leaves exactly
    the ten survey lines; with penalty=True, with the low-rpm share of page 6.1 on the lines and
    turns."""
    def f(e):
        with oswald(e):
            m = X.mission(wind=X.HEADWIND)
            if m is None:
                return -1.0
            return m["left"] - (rpm_penalty()["dE"] if penalty else 0.0)
    lo, hi = E_LO, N5e
    assert f(lo) < 0.0 < f(hi)
    for _ in range(24):
        mid = 0.5 * (lo + hi)
        lo, hi = (lo, mid) if f(mid) > 0.0 else (mid, hi)
    return 0.5 * (lo + hi)


def _max_wind():
    """The highest wind (m/s) in which the ten survey lines can be flown on the usable energy, for
    the example as it stands (inside oswald() and clmax())."""
    ok = lambda w: (lambda m: m is not None and m["left"] >= 0.0)(X.mission(X.W, w))      # noqa: E731
    lo, hi = 0.0, X.V_TURN - 0.1
    assert ok(lo) and not ok(hi)
    for _ in range(30):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    return lo


@lru_cache(None)
def corners():
    """Every analysis row of the requirements table at the four corners of the plausible ranges of
    the inputs it rests on: the maximum lift coefficient from 1.3 to 1.4, and the Oswald efficiency
    from 0.70 to the computed value. The rolling friction, 0.08 to the 0.12 of page 2.3's
    sensitivity table, acts on the ground roll only, and the roll grows with it: s_mu is the roll
    at the high end."""
    out = []
    for c in CLMAX_RANGE:
        for e in E_RANGE:
            with clmax(c), oswald(e):
                Vs = X.stall_speed()
                tn = X.turn()
                m, mw = X.mission(), X.mission(wind=X.HEADWIND)
                s, s_mu = X.takeoff(pack="nominal")["s"], X.takeoff(pack="nominal", mu=MU_HI)["s"]
                assert s_mu > s, "the roll grows with the rolling friction"
                out.append(dict(c=c, e=e, Vs=Vs, s=s, s_mu=s_mu,
                                gamma=X.climb_at(X.K_SPEED * Vs, X.W, "nominal")["gamma"],
                                CL=tn["CL"], CL_lim=c / X.K_SPEED ** 2, D=tn["D"],
                                T=X.full(X.V_TURN, "nominal")["T"], vmax=X.v_max("nominal"),
                                lines=m["lines_possible"], lines_w=mw["lines_possible"], wind=_max_wind()))
    base = [r for r in out if r["c"] == EX["CLmax"] and r["e"] == N5e][0]
    close_to(base["s"], X.takeoff(pack="nominal")["s"], 1e-9, "the corner at the computed inputs is the example")
    close_to(base["wind"], max_wind(), 1e-6, "and its highest wind is page 9.3's")
    assert X.CLMAX == EX["CLmax"], "the example is put back as it was"
    close_to(X.mission()["E"], sensitivity()[0]["E"], 1e-12, "the example is put back as it was")
    return out


def worst(key, low=False):
    """The worst corner of corners() for the quantity `key`: the largest, or the smallest if low."""
    rows = corners()
    return (min if low else max)(rows, key=lambda r: r[key])


@lru_cache(None)
def low_clmax():
    """Stall speed, the payload at the stall speed limit, the payload at the 30 m roll on a nominal
    pack and the payload at the wind limit, with the maximum lift coefficient CLMAX_LOW."""
    def solve(f, lo=0.0, hi=4.0):
        assert f(lo) > 0.0 > f(hi)
        for _ in range(40):
            mid = 0.5 * (lo + hi)
            lo, hi = (mid, hi) if f(mid) > 0.0 else (lo, mid)
        return 0.5 * (lo + hi)

    def roll_margin(p):
        r = X.takeoff((X.M_EMPTY + p) * X.G, pack="nominal")
        return -1.0 if r is None else X.S_TO_REQ - r["s"]

    def wind_margin(p):
        m = X.mission((X.M_EMPTY + p) * X.G, X.HEADWIND)
        return -1.0 if m is None else m["left"]
    with clmax(CLMAX_LOW):
        Vs = X.stall_speed()
        p_stall = X.RHO0 * X.S * X.CLMAX * X.V_S_REQ ** 2 / (2.0 * X.G) - X.M_EMPTY
        p_roll = solve(roll_margin)
        p_wind = solve(wind_margin, hi=3.0)
    close_to(X.CLMAX, EX["CLmax"], 0.0, "the example is put back as it was")
    return dict(Vs=Vs, p_stall=p_stall, p_roll=p_roll, p_wind=p_wind)


@lru_cache(None)
def mu_limit():
    """The rolling friction at which the roll on a nominal pack reaches the 30 m of the requirement,
    at the worst corner of the other two ranges (maximum lift coefficient 1.3, Oswald efficiency 0.70)."""
    def s(mu):
        with clmax(CLMAX_LOW), oswald(E_LO):
            return X.takeoff(pack="nominal", mu=mu)["s"]
    lo, hi = MU_HI, 0.3
    assert s(lo) < X.S_TO_REQ < s(hi)
    for _ in range(22):                     # 0.18 / 2^22: far below the third decimal printed
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if s(mid) < X.S_TO_REQ else (lo, mid)
    close_to(X.CLMAX, EX["CLmax"], 0.0, "the example is put back as it was")
    return lo


@lru_cache(None)
def clmax_cross():
    """The maximum lift coefficient below which the stall speed limit, and not the wind limit, sets
    the maximum payload (at the computed Oswald efficiency)."""
    def gap(c):
        with clmax(c):
            lim = X.payload_limits()
            return lim["stall"] - lim["wind"]
    lo, hi = CLMAX_LOW, EX["CLmax"]
    assert gap(lo) < 0.0 < gap(hi)
    for _ in range(14):                     # 0.1 / 2^14: far below the second decimal printed
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if gap(mid) < 0.0 else (lo, mid)
    close_to(X.CLMAX, EX["CLmax"], 0.0, "the example is put back as it was")
    return lo


def fmt_ceil(x, nd):
    """x rounded up to nd decimals: the least value an input needs never rounds below what is needed."""
    k = 10 ** nd
    return fmt_dec(math.ceil(x * k - 1e-9) / k, nd)


# ================================================================ the assumptions
def _err(assumed, computed):
    """Error of the assumption in whole percent, from the printed assumed value and the UNROUNDED
    computed value: the assumed values carry two or three figures, so a tenth of a percent would
    claim a precision they do not have, and a computed value rounded first can move the error by a
    point."""
    e = 100.0 * (computed / num(assumed) - 1.0)
    return "0" if abs(e) < 0.5 else fmt_dec(e, 0, MINUS)


def _signed(s):
    return s if (s.startswith(MINUS) or s == "0") else "+" + s


# Each row: (key, quantity, where assumed, assumed, computed, what it changes, safe, group, unrounded
# computed value). safe: +1 if a computed value larger than the assumed one is on the safe side, -1
# if smaller. The efficiencies are printed to three decimals, so that the error checks from the
# printed digits too.
GROUPS = ("Aerodynamics", "Constraints, full throttle", "Mission segments", "Center of gravity",
          "Earlier predictions")
NOT_COMPUTED = "not computed"


@lru_cache(None)
def assumptions():
    """The assumptions of Chapters 2 to 8 that this chapter tests. The assumed and computed values
    are printed strings."""
    m = X.mission()
    lv24, lv16 = X.level(X.V_CR)["op"], X.level(X.V_TURN)["op"]
    tn = X.turn()["op"]
    cl = X.climb()
    top24 = X.full(X.V_CR)
    V_cl2 = X.K_SPEED * X.V_S_REQ                       # page 2.3's climb constraint speed, 14.4 m/s
    mp = X.MP
    # the roll is longer at the computed ground lift coefficient than at the assumed one
    assert X.takeoff(cl_g=EX["CLG"])["s"] < X.takeoff()["s"], "the computed ground lift coefficient: a longer roll"
    c = dict(CD0=X.CD0, e=N5e, Vs=X.stall_speed(), VLO=X.K_SPEED * X.stall_speed(), CLG=X.CL_G,
             cl_ft=X.full(V_cl2)["eta_p"], tu_ft=X.full(X.V_TURN)["eta_p"], Phi=lv24["P"] / top24["P"],
             cl=X.full(cl["Vy"])["eta_p"], tu=tn["eta_p"], sv=lv16["eta_p"], cr=lv24["eta_p"], m=lv24["eta_m"],
             cgL=mp["Loaded"]["cg_mac"], cgE=mp["Without payload"]["cg_mac"])
    close_to(num(C5V["CD0"]), c["CD0"], 5e-5, "the zero-lift drag coefficient of page 5.2")
    rows = [
        ("CD0", "Zero-lift drag coefficient", "page 2.3", fmt_dec(EX["CD0"], 3), C5V["CD0"],
         "power and energy in every segment; this chapter uses the computed value", -1, 0, c["CD0"]),
        ("e", "Oswald efficiency", "page 2.3", fmt_dec(EX["e"], 2), fmt_dec(N5e, 3),
         "induced drag; the computed value is optimistic, see the sensitivity below", +1, 0, c["e"]),
        ("CLmax", "Maximum lift coefficient", "page 2.3", fmt_dec(X.CLMAX, 1), NOT_COMPUTED,
         "stall speed and every speed set by the stall margin; a stall test decides", 0, 0, None),
        ("Vs", "Stall speed, m/s", "page 2.3", fmt_dec(X.V_S_REQ, 0), fmt_dec(c["Vs"], 2),
         "liftoff and approach speeds; computed on the assumed maximum lift coefficient", -1, 0, c["Vs"]),
        ("VLO", "Liftoff speed, m/s", "page 2.3", fmt_dec(V_cl2, 1), fmt_dec(c["VLO"], 2),
         "ground roll; computed in this chapter", -1, 0, c["VLO"]),
        ("CLG", "Ground lift coefficient", "page 2.3", fmt_dec(EX["CLG"], 1), fmt_dec(c["CLG"], 2),
         "ground roll, longer by about 1%; nothing to redo", +1, 0, c["CLG"]),
        ("eta-cl-ft", f"Propeller efficiency, climb constraint at {fmt_dec(V_cl2, 1)} m/s, full throttle", "page 2.3",
         fmt_dec(EX["eta_cl"], 2), fmt_dec(c["cl_ft"], 3),
         "installed power of the constraint diagram; nothing to redo (page 6.3)", +1, 1, c["cl_ft"]),
        ("eta-tu-ft", f"Propeller efficiency, turn constraint at {fmt_dec(X.V_TURN, 0)} m/s, full throttle", "page 2.3",
         fmt_dec(EX["eta_tu"], 2), fmt_dec(c["tu_ft"], 3),
         "installed power of the constraint diagram; nothing to redo (page 6.3)", +1, 1, c["tu_ft"]),
        ("Phi", "Share of full-throttle power used in cruise, an upper bound", "page 2.3", fmt_dec(0.75, 2),
         fmt_dec(c["Phi"], 2), "cruise constraint; not the active one, nothing to redo (page 6.3)", -1, 1, c["Phi"]),
        ("eta-cl", "Propeller efficiency, climb segment", "page 3.2", fmt_dec(C3.EX["eta_cl"], 2),
         fmt_dec(c["cl"], 3), f"climb energy; the aircraft now climbs at full throttle at "
         f"{fmt_dec(cl['Vy'], 2)} m/s", +1, 2, c["cl"]),
        ("eta-tu", "Propeller efficiency, turns", "page 3.2", fmt_dec(C3.EX["eta_tu"], 2), fmt_dec(c["tu"], 3),
         "turn energy; this chapter uses the operating point", +1, 2, c["tu"]),
        ("eta-sv", "Propeller efficiency, survey lines", "page 3.2", fmt_dec(C3.SIZ["eta_survey"], 2),
         fmt_dec(c["sv"], 3), "survey energy; this chapter uses the operating point", +1, 2, c["sv"]),
        ("eta-cr", "Propeller efficiency, cruise", "page 3.2", fmt_dec(C3.EX["eta_cr"], 2), fmt_dec(c["cr"], 3),
         "cruise energy; this chapter uses the operating point", +1, 2, c["cr"]),
        ("eta-m", "Motor and speed controller efficiency, cruise", "page 3.2", fmt_dec(C3.EX["eta_motor"], 2),
         fmt_dec(c["m"], 3), "every segment; this chapter uses the operating point", +1, 2, c["m"]),
        ("cg-L", "Center of gravity with the camera, fraction of the mean aerodynamic chord", "page 5.4",
         fmt_dec(E5.GEO["x_cg"][0], 2), fmt_dec(c["cgL"], 3), "trim drag and static margin; page 8.6 checked the band",
         -1, 3, c["cgL"]),
        ("cg-E", "Center of gravity without the camera, fraction of the mean aerodynamic chord", "page 5.4",
         fmt_dec(E5.GEO["x_cg"][1], 2), fmt_dec(c["cgE"], 3), "trim drag and static margin; page 8.6 checked the band",
         -1, 3, c["cgE"]),
    ]
    for r in rows:
        if r[8] is not None:
            assert _err(r[3], r[8]) == _err(r[3], num(r[4])), f"{r[0]}: the printed digits give the same error"
    assert EX["eta_cl"] == EX["eta_to"], "Chapter 2 assumed one efficiency for the roll and the climb"
    assert X.full(V_cl2)["eta_p"] < X.full(cl["Vy"])["eta_p"] < tn["eta_p"], "full throttle at 14.4 m/s is the lowest"
    for k in ("eta_cl", "eta_tu", "eta_cr", "eta_motor"):
        assert C3.EX[k] == EX[k], "page 3.2 takes these efficiencies from page 2.3"
    return rows


@lru_cache(None)
def predictions():
    """The predictions of Chapters 3 and 6 that this chapter recomputes, as assumptions()."""
    m = X.mission()
    T_mean, s_nom, Vmax = X.takeoff()["T_mean"], X.takeoff(pack="nominal")["s"], X.v_max("full")
    # the mean thrust: page 6.3's prediction for the same battery state (14.8 V held), not the mean
    # thrust page 6.2 required
    return [
        ("mass", "Mass ready for flight, kg", "page 3.3", fmt_dec(num(C3V["W0"]) / X.G, 3), fmt_dec(X.M, 3),
         "every weight-dependent result; nothing to redo", -1, 4, X.M),
        ("LD", "Maximum lift-to-drag ratio", "page 3.2", C5V["ch2-LDmax"], fmt_dec(m["ld"], 2),
         "glide and cruise; this chapter uses the trimmed polar", +1, 4, m["ld"]),
        ("T", "Mean thrust in the ground roll, N", "page 6.3", C6V["T-mean"], fmt_dec(T_mean, 2),
         "ground roll; this chapter integrates it to the lower liftoff speed", +1, 4, T_mean),
        ("sTO", "Ground roll on a nominal pack, m", "page 6.3", C6V["s-roll-nom"],
         fmt_dec(s_nom, 1), "margin on the 30 m requirement; nothing to redo", -1, 4, s_nom),
        ("Vmax", "Maximum level speed on a full pack, m/s", "page 6.3", C6V["V-max-full"], fmt_dec(Vmax, 2),
         "dive speed and every load of Chapter 8; nothing to redo", -1, 4, Vmax),
        ("Emis3", "Energy of the survey mission, Wh", "page 3.3", C3V["E-flight"], fmt_dec(m["E"], 2),
         "battery size; the pack sized on the larger number carries the reserve the wind uses", -1, 4, m["E"]),
        ("Emis6", "Energy of the survey mission, Wh", "page 6.3", C6V["E-mission"], fmt_dec(m["E"], 2),
         "the reserve for wind is smaller than page 6.3 showed (page 9.3)", -1, 4, m["E"]),
    ]


def is_safe(row, err):
    """True if the error of the row is on the safe side, or rounds to zero."""
    sign = 0.0 if err == "0" else num(err.replace(MINUS, "-"))
    return sign * row[6] >= 0.0


# ================================================================ the field and the airspeed
def field():
    rho, p, T = X.isa_density(X.FIELD["elev"], X.FIELD["T_C"])
    return dict(rho=rho, p=p, T=T, da=X.density_altitude(rho))


@lru_cache(None)
def _printed():
    v = {}
    # ---- the assumptions and the earlier predictions
    for tbl, rows in (("arow", assumptions()), ("prow", predictions())):
        for i, (k, q, where, a, c, cons, safe, grp, cval) in enumerate(rows):
            err = "unknown" if c == NOT_COMPUTED else _signed(_err(a, cval))
            v[f"a-{k}"], v[f"c-{k}"], v[f"err-{k}"] = a, c, err
            v[f"{tbl}{i}"] = f"| {q} | {a} ({where}) | {c} | {err} | {cons} |"
    v["n-assume"] = str(len(assumptions()))
    v["n-predict"] = str(len(predictions()))
    v["mass-pct"] = fmt_dec(abs(100.0 * (num(v["c-mass"]) / num(v["a-mass"]) - 1.0)), 1)
    unsafe = [r[0] for r in assumptions() + predictions() if r[4] != NOT_COMPUTED and not is_safe(r, v[f"err-{r[0]}"])]
    assert unsafe == ["CD0", "CLG", "cg-L", "cg-E", "Emis6"], unsafe
    v["V-cl2"] = fmt_dec(X.K_SPEED * X.V_S_REQ, 1)
    v["Vy"] = fmt_dec(X.climb()["Vy"], 2)
    # ---- the Oswald efficiency
    for i, r in enumerate(sensitivity()):
        e_txt = fmt_dec(r["e"], 3) if i == 0 else fmt_dec(r["e"], 2)
        v[f"erow{i}"] = (f"| {e_txt} | {fmt_dec(r['E'], 2)} | {fmt_dec(r['lines'], 2)} | {fmt_dec(r['lines_w'], 2)} | "
                         f"{fmt_dec(r['t'], 1)} |")
    s = sensitivity()
    v["E-e0"], v["E-e70"] = fmt_dec(s[0]["E"], 2), fmt_dec(s[-1]["E"], 2)
    v["lines-e70"], v["lines-w-e70"] = fmt_dec(s[-1]["lines"], 2), fmt_dec(s[-1]["lines_w"], 2)
    v["lines-w-e85"] = fmt_dec(s[1]["lines_w"], 2)
    v["t-e0"], v["t-e70"] = fmt_dec(s[0]["t"], 1), fmt_dec(s[-1]["t"], 1)
    assert min(r["lines"] for r in s) > X.N_LINES and s[1]["lines_w"] < X.N_LINES, "calm air passes; 0.85 in wind fails"
    # "needs e of at least": rounded UP, so that the printed threshold never claims the requirement
    # met at an e that fails it
    v["e-wind"] = fmt_ceil(e_wind(), 3)
    v["e-lo"], v["e-hi"] = C5V["e-lo"], C5V["e-hi"]
    assert num(v["e-hi"]) < e_wind() < N5e, "the wind requirement fails at every typical e: reported, not tuned"
    assert e_wind() - num(v["e-hi"]) < 0.01, "about the top of the typical range"
    # ---- the low-rpm penalty of page 6.1 on the survey lines and turns, in the 8 m/s wind
    pen = rpm_penalty()
    v["share"] = SHARE_PCT
    v["rpm-data"] = C61["read-rpm"]
    v["rpm-near"] = C61["run-rpm-5"]
    v["rpm-line"] = fmt_dec(round(pen["rpm_l"], -1), 0)
    v["rpm-turn"] = fmt_dec(round(pen["rpm_t"], -1), 0)
    assert num(v["rpm-near"]) < pen["rpm_l"] < pen["rpm_t"] < num(v["rpm-data"]), "below the speed of the data"
    v["Pc-line"], v["Pc-line-pen"] = fmt_dec(pen["Pl0"], 2), fmt_dec(pen["Pl1"], 2)
    v["Pc-turn"], v["Pc-turn-pen"] = fmt_dec(pen["Pt0"], 2), fmt_dec(pen["Pt1"], 2)
    # what a power module at the pack terminals logs on a survey line: speed controller + avionics
    v["Pterm-line"], v["Pterm-line-pen"] = fmt_dec(pen["Pterm0"], 2), fmt_dec(pen["Pterm1"], 2)
    assert pen["Pterm0"] < pen["Pl0"] and pen["Pterm1"] < pen["Pl1"], "the heat in the pack is not at the terminals"
    # three decimals, so that the printed chain and the unrounded difference agree
    v["dE-pen"] = fmt_dec(pen["dE"], 3)
    v["left-wind"] = fmt_dec(pen["left"], 3)
    v["left-pen"] = fmt_dec(num(v["left-wind"]) - num(v["dE-pen"]), 3)         # the page's chain
    assert v["left-pen"] == fmt_dec(pen["left"] - pen["dE"], 3), "the chain and the unrounded value agree"
    assert 0.0 < pen["left"] - pen["dE"] < pen["left"]
    v["e-wind-pen"] = fmt_ceil(e_wind(True), 3)
    assert num(v["e-hi"]) < e_wind() < e_wind(True) < N5e, "the penalty raises the threshold, above the typical range"
    v["e-comp"] = fmt_dec(N5e, 3)
    v["AR"] = fmt_dec(EX["AR"], 1)
    v["k-078"] = fmt_dec(1.0 / (math.pi * EX["AR"] * EX["e"]), 4)
    v["k-0973"] = fmt_dec(E5.N("K"), 4)
    v["dk"] = fmt_dec(num(v["k-078"]) - num(v["k-0973"]), 4)
    v["e-078"] = fmt_dec(EX["e"], 2)
    v["CLmax"] = fmt_dec(X.CLMAX, 1)
    v["wind"] = fmt_dec(X.HEADWIND, 0)
    v["n-lines"] = str(X.N_LINES)
    # ---- the maximum lift coefficient, if the stall test finds less
    lc = low_clmax()
    v["CLmax-low"] = fmt_dec(CLMAX_LOW, 1)
    v["Vs"] = fmt_dec(X.stall_speed(), 2)
    Vs_low = num(v["Vs"]) * math.sqrt(num(v["CLmax"]) / num(v["CLmax-low"]))        # the page's chain
    v["Vs-low"] = fmt_dec(Vs_low, 2)
    close_to(Vs_low, lc["Vs"], 0.006, "the stall speed with the lower maximum lift coefficient")
    v["rho"], v["S"], v["g"] = fmt_dec(X.RHO0, 3), fmt_dec(X.S, 3), fmt_dec(X.G, 2)
    v["Vs-req"] = fmt_dec(X.V_S_REQ, 0)
    v["M-empty4"] = fmt_dec(X.M_EMPTY, 4)
    # page 9.3's two steps: the largest mass the wing holds at 12 m/s, then less the aircraft without
    # payload; four decimals, and the payload limit rounded down, as page 9.3 prints its limits
    v["m-stall-low"] = fmt_dec(num(v["rho"]) * num(v["S"]) * num(v["CLmax-low"]) * num(v["Vs-req"]) ** 2
                               / (2 * num(v["g"])), 4)
    v["p-stall-low4"] = fmt_dec(num(v["m-stall-low"]) - num(v["M-empty4"]), 4)
    close_to(num(v["p-stall-low4"]), lc["p_stall"], 2e-4, "the stall limit with the lower maximum lift coefficient")
    v["p-stall-low"] = fmt_floor(lc["p_stall"], 3)
    assert fmt_floor(num(v["p-stall-low4"]), 3) == v["p-stall-low"], "the printed chain rounds down to the same payload"
    v["p-roll-low"] = fmt_floor(lc["p_roll"], 3)
    v["p-wind-low"] = fmt_floor(lc["p_wind"], 3)
    lim = X.payload_limits()
    v["p-wind"], v["p-takeoff"] = fmt_floor(lim["wind"], 3), fmt_floor(lim["takeoff"], 3)
    assert lc["p_stall"] < lc["p_roll"] < lc["p_wind"] and lc["p_roll"] < lim["takeoff"], \
        "with 1.3 the stall speed sets the payload, the roll second, the wind third"
    v["cam"] = fmt_dec(X.M_PAYLOAD, 2)
    v["p-margin-low"] = fmt_dec(num(v["p-stall-low"]) - num(v["cam"]), 3)
    assert lc["Vs"] < X.V_S_REQ, "with 1.3 the stall speed requirement is still met"
    # the stall speed requirement holds for any maximum lift coefficient above this: printed from the
    # printed operands, and the bound quoted rounded UP, so that it never claims more than computed
    cl_fail = num(v["CLmax"]) * (num(v["Vs"]) / num(v["Vs-req"])) ** 2
    v["CLmax-fail"] = fmt_dec(cl_fail, 3)
    v["CLmax-ok"] = fmt_dec(math.ceil(cl_fail * 100.0) / 100.0, 2)
    assert X.CLMAX * (X.stall_speed() / X.V_S_REQ) ** 2 < num(v["CLmax-ok"]) < CLMAX_LOW
    v["CLmax-wing"] = C51["CLmax-wing"]
    assert CLMAX_LOW < EX["CLmax"] < num(v["CLmax-wing"]), "1.3: an allowance below the wing estimate of page 5.1"
    v["mu"] = fmt_dec(X.MU, 2)
    v["mu-hi"] = fmt_dec(MU_HI, 2)
    assert v["mu-hi"] == C23["alt-mu"], "page 2.3's value, as it prints it"
    v["mu-lim"] = fmt_floor(mu_limit(), 3)               # a largest value allowed: rounded down
    # the maximum lift coefficient below which the stall speed limit sets the payload: rounded down,
    # so that "below about" never names a value at which the wind limit already governs
    v["CLmax-cross"] = fmt_floor(clmax_cross(), 2)
    assert CLMAX_LOW < clmax_cross() < EX["CLmax"]
    # ---- the outcome rule: every analysis row at the worst corner of its ranges
    v["e-lo-rng"] = fmt_dec(E_LO, 2)
    w_Vs, w_s, w_g = worst("Vs"), worst("s_mu"), worst("gamma", low=True)
    w_D, w_vm = worst("D"), worst("vmax", low=True)
    w_l, w_lw, w_wind = worst("lines", low=True), worst("lines_w", low=True), worst("wind", low=True)
    v["Vs-worst"] = fmt_dec(w_Vs["Vs"], 2)
    close_to(num(v["Vs-worst"]), Vs_low, 0.006, "the worst stall speed is the one at 1.3")
    v["s-worst"] = fmt_dec(w_s["s_mu"], 1)
    assert mu_limit() > MU_HI and w_s["s_mu"] < X.S_TO_REQ, "the roll holds over the friction range"
    v["gamma-worst"] = fmt_dec(w_g["gamma"], 2)   # two decimals, like the other worst values
    v["CL-lim-low"] = fmt_dec(CLMAX_LOW / X.K_SPEED ** 2, 3)
    v["D-worst"] = fmt_dec(w_D["D"], 2)
    v["Vmax-worst"] = fmt_dec(w_vm["vmax"], 2)
    assert (w_s["c"], w_s["e"]) == (CLMAX_LOW, E_LO) and (w_g["c"], w_g["e"]) == (CLMAX_LOW, E_LO)
    assert w_D["e"] == E_LO and w_vm["e"] == E_LO and w_Vs["c"] == CLMAX_LOW
    v["lines-worst"], v["lines-w-worst"] = str(int(math.floor(w_l["lines"]))), str(int(math.floor(w_lw["lines_w"])))
    v["area-worst"] = fmt_dec(int(math.floor(w_l["lines"])) * X.LINE * X.SPACING / 1e4, 0)
    v["area-w-worst"] = fmt_dec(int(math.floor(w_lw["lines_w"])) * X.LINE * X.SPACING / 1e4, 0)
    v["wind-worst"] = fmt_floor(w_wind["wind"], 2)
    assert (w_wind["c"], w_wind["e"]) == (CLMAX_LOW, E_LO) and w_wind["wind"] < X.HEADWIND
    # the rule, applied: Verified if the requirement holds at the worst corner
    holds = dict(stall=w_Vs["Vs"] <= X.V_S_REQ, cruise=w_vm["vmax"] >= X.V_CR, climb=w_g["gamma"] >= X.GAMMA_REQ,
                 turn=all(r["CL"] <= r["CL_lim"] and r["D"] < r["T"] for r in corners()), roll=w_s["s_mu"] <= X.S_TO_REQ,
                 area=num(v["area-w-worst"]) >= X.COMPLIANCE[0][2], wind=w_wind["wind"] >= X.HEADWIND)
    assert holds == dict(stall=True, cruise=True, climb=True, turn=True, roll=True, area=True, wind=False), holds
    # ---- the parts and their limits: page 6.3 holds, and the checks do not depend on the weight
    for k in ("rpm-full", "rpm-limit", "I-peak-full", "PB-peak-full", "I-esc-need", "I-esc", "rpm-loaded-full",
              "share-rpm"):
        v[k] = C6V[k]
    v["I-max"], v["P-max"] = str(E6.MOTOR["I_max"]), str(E6.MOTOR["P_max"])
    v["Kv"], v["Kv-fit"] = C62["Kv"], C62["Kv-fit"]
    assert num(v["Kv"]) > num(v["Kv-fit"]), "the published constant gives the higher no-load speed"
    segs = {sg["name"]: sg for sg in X.mission()["segs"]}
    v["IB-roll"] = fmt_dec(split(segs["Ground roll"]["Pc"])[2], 1)
    v["lead-cont"], v["lead-burst"] = C7V["lead-cont"], C7V["lead-burst"]
    assert float(v["lead-cont"]) < num(v["IB-roll"]) < float(v["lead-burst"]), "above the continuous rating: a burst"
    # ---- the airspeed
    f = field()
    v["elev"] = fmt_dec(X.FIELD["elev"], 0)
    v["T-C"] = fmt_dec(X.FIELD["T_C"], 0)
    v["rho-field"] = fmt_dec(f["rho"], 4)
    v["rho0"] = fmt_dec(X.RHO0, 3)
    v["sigma"] = fmt_dec(num(v["rho-field"]) / num(v["rho0"]), 3)
    v["da-field"] = fmt_dec(f["da"], 0)
    v["eas"] = fmt_dec(X.PITOT_EAS, 1)
    tas = num(v["eas"]) * math.sqrt(num(v["rho0"]) / num(v["rho-field"]))
    v["tas"] = fmt_dec(tas, 2)
    close_to(tas, X.tas_from_eas(X.PITOT_EAS, f["rho"]), 6e-3, "the true airspeed")
    g1, g2 = X.GPS_LEGS
    v["gs1"], v["gs2"] = fmt_dec(g1, 1), fmt_dec(g2, 1)
    v["tas-gps"] = fmt_dec((num(v["gs1"]) + num(v["gs2"])) / 2.0, 2)
    v["w-gps"] = fmt_dec((num(v["gs1"]) - num(v["gs2"])) / 2.0, 2)
    v["tas-err"] = fmt_dec(num(v["tas"]) - num(v["tas-gps"]), 2)
    v["tas-err-pct"] = fmt_dec(100.0 * num(v["tas-err"]) / num(v["tas-gps"]), 1)
    v["cas"] = fmt_dec(num(v["tas-gps"]) * math.sqrt(num(v["rho-field"]) / num(v["rho0"])), 2)
    v["cas-err"] = fmt_dec(num(v["eas"]) - num(v["cas"]), 2)
    assert 0.0 < num(v["tas-err"]) < 0.5, "a small calibration error, reading high"
    # a crosswind held on track: both ground speeds sqrt(V^2 - w^2), the mean low by about w^2/(2V)
    xb = num(v["w-gps"]) ** 2 / (2.0 * num(v["tas-gps"]))
    v["xw-bias"] = fmt_dec(xb, 2)
    V_, w_ = num(v["tas-gps"]), num(v["w-gps"])
    close_to(V_ - math.sqrt(V_ * V_ - w_ * w_), xb, 0.01, "the small-wind form of the crosswind bias")
    assert xb > num(v["cas-err"]), "as large as the error it would hide"
    v["V-turn"] = fmt_dec(X.V_TURN, 0)
    v["eas-turn"] = fmt_dec(X.V_TURN * math.sqrt(num(v["rho-field"]) / num(v["rho0"])), 2)
    # ---- the requirements
    nom = "nominal"
    Vs = X.stall_speed()
    v["Vmax-nom"] = fmt_dec(X.v_max(nom), 2)
    v["V-cr"] = fmt_dec(X.V_CR, 0)
    c_nom = X.climb_at(X.K_SPEED * Vs, X.W, nom)
    v["gamma-nom"] = fmt_dec(c_nom["gamma"], 1)
    v["gamma-req"] = fmt_dec(X.GAMMA_REQ, 0)
    tn = X.turn()
    top = X.full(X.V_TURN, nom)
    v["CL-turn"] = fmt_dec(tn["CL"], 3)
    v["CL-lim"] = fmt_dec(X.CL_LIMIT, 3)
    v["D-turn"] = fmt_dec(tn["D"], 2)
    v["T-av-nom"] = fmt_dec(top["T"], 2)
    assert tn["CL"] < X.CL_LIMIT and tn["D"] < top["T"], "the turn: lift coefficient and thrust, one battery state"
    s_nom = X.takeoff(pack=nom)["s"]
    v["s-nom"] = fmt_dec(s_nom, 1)
    v["s-req"] = fmt_dec(X.S_TO_REQ, 0)
    m = X.mission()
    mw = X.mission(wind=X.HEADWIND)
    lines = int(math.floor(m["lines_possible"]))
    lines_w = int(math.floor(mw["lines_possible"]))
    assert lines_w == X.N_LINES, "in the wind the ten lines, and no more"
    v["lines-whole"], v["lines-whole-w"] = str(lines), str(lines_w)
    v["area-line"] = fmt_dec(X.LINE * X.SPACING / 1e4, 0)
    v["area"] = fmt_dec(lines * X.LINE * X.SPACING / 1e4, 0)
    v["area-w"] = fmt_dec(lines_w * X.LINE * X.SPACING / 1e4, 0)
    v["spacing"] = fmt_dec(X.SPACING, 0)
    v["line"] = fmt_dec(X.LINE, 0)
    v["M"] = fmt_dec(X.M, 3)
    v["V-wind-max"] = fmt_floor(max_wind(), 2)            # rounded down, as page 9.3 prints it
    C = X.COMPLIANCE
    for i, r in enumerate(C):
        v[f"thr{i}"] = fmt_dec(r[2], 1) if isinstance(r[2], float) else str(r[2])
        v[f"tgt{i}"] = fmt_dec(r[3], 1) if isinstance(r[3], float) else str(r[3])
    v["setup"] = str(C[2][4])
    pred = [num(v["area-w"]), s_nom, C[2][4], X.M, max_wind()]
    status = []
    for r, x in zip(C, pred):
        ok_t = x >= r[3] if r[5] else x <= r[3]
        ok_h = x >= r[2] if r[5] else x <= r[2]
        status.append("Meets target" if ok_t else ("Meets threshold" if ok_h else "Does not meet threshold"))
    assert status == ["Meets target", "Meets threshold", "Meets threshold", "Meets threshold", "Meets threshold"]
    CL_ = "$C_{L_\\text{max}}$"
    lo_e, lo_c = f"$e$ = {v['e-lo-rng']}", f"{CL_} = {v['CLmax-low']}"
    both = f"{CL_} = {v['CLmax-low']} and $e$ = {v['e-lo-rng']}"
    req = [
        (f"Stall speed, at most {v['Vs-req']} m/s", "page 2.3", "Analysis", f"{v['Vs']} m/s",
         f"{v['Vs-worst']} m/s at {lo_c}", "Verified"),
        (f"Cruise at {v['V-cr']} m/s", "page 2.3", "Analysis", f"maximum level speed {v['Vmax-nom']} m/s",
         f"{v['Vmax-worst']} m/s at {lo_e}", "Verified"),
        (f"Climb angle after takeoff, at least {v['gamma-req']}°", "page 2.3", "Analysis", f"{v['gamma-nom']}° at 1.2 $V_s$",
         f"{v['gamma-worst']}° at {both}", "Verified"),
        (f"Turn of {fmt_dec(X.R_TURN, 0)} m radius at {v['V-turn']} m/s", "page 2.3", "Analysis",
         f"$C_L$ {v['CL-turn']} of {v['CL-lim']}; drag {v['D-turn']} N of {v['T-av-nom']} N",
         f"$C_L$ {v['CL-turn']} of {v['CL-lim-low']} at {lo_c}; drag {v['D-worst']} N at {lo_e}", "Verified"),
        (f"Ground roll, at most {v['s-req']} m", "page 2.3", "Analysis", f"{v['s-nom']} m",
         f"{v['s-worst']} m at {CL_} = {v['CLmax-low']}, $e$ = {v['e-lo-rng']}, and $\\mu$ = {v['mu-hi']}", "Verified"),
        (f"{C[0][0]}, at least {v['thr0']} ha (target {v['tgt0']})", "page 1.3", "Test",
         f"{v['area']} ha in calm air, {v['area-w']} ha in an {v['wind']} m/s wind, on the reference battery state; "
         f"{status[0].lower()}", f"{v['area-worst']} ha and {v['area-w-worst']} ha at {lo_e}; meets threshold", "Open"),
        (f"{C[1][0]}, at most {v['thr1']} m (target {v['tgt1']})", "page 1.3", "Test",
         f"ground roll {v['s-nom']} m, {status[1].lower()}", f"{v['s-worst']} m, meets threshold", "Open"),
        (f"{C[2][0]}, at most {v['thr2']} min (target {v['tgt2']})", "page 1.3", "Demonstration",
         f"{v['setup']} min (page 1.3), {status[2].lower()}", "no range", "Open"),
        (f"{C[3][0]}, at most {v['thr3']} kg (target {v['tgt3']})", "page 1.3", "Inspection",
         f"{v['M']} kg (page 8.6), {status[3].lower()}", "no range", "Open"),
        (f"{C[4][0]}, at least {v['thr4']} m/s (target {v['tgt4']})", "page 1.3", "Test",
         f"{v['V-wind-max']} m/s at the computed $e$, on the reference battery state; {status[4].lower()}",
         f"{v['wind-worst']} m/s at {both}; does not meet threshold", "Open"),
    ]
    for i, (r, src, meth, pr, wst, out) in enumerate(req):
        v[f"rrow{i}"] = f"| {r} | {src} | {meth} | {pr} | {wst} | {out} |"
    assert [r[5] for r in req[:5]] == ["Verified"] * 5 and all(holds[k] for k in ("stall", "cruise", "climb", "turn",
                                                                                   "roll")), "the rule, applied"
    assert C[1][0] == "Takeoff distance from a farm track" and C[4][0] == "Wind in which the survey can be flown"
    # ---- the hot field of page 9.2, quoted at page 9.2's precision
    v["s-field"] = fmt_dec(X.takeoff(pack=nom, rho=f["rho"])["s"], 2)
    assert X.takeoff(pack=nom, rho=f["rho"])["s"] > X.S_TO_REQ, "the hot afternoon fails the 30 m"
    v["da-lim"] = fmt_dec(X.density_altitude(X.rho_takeoff_limit()), 0)
    v["s-full-field"] = fmt_dec(X.takeoff(pack="full", rho=f["rho"])["s"], 2)
    return v


# ================================================================================ figures
SHORT = {"CD0": "Zero-lift drag coefficient", "e": "Oswald efficiency", "CLmax": "Maximum lift coefficient",
         "Vs": "Stall speed", "VLO": "Liftoff speed", "CLG": "Ground lift coefficient",
         "eta-cl-ft": "Propeller, climb at 14.4 m/s", "eta-tu-ft": "Propeller, turn at 16 m/s",
         "Phi": "Share of power in cruise", "eta-cl": "Propeller, climb", "eta-tu": "Propeller, turns",
         "eta-sv": "Propeller, survey lines", "eta-cr": "Propeller, cruise", "eta-m": "Motor and speed controller",
         "cg-L": "With the camera", "cg-E": "Without the camera", "mass": "Mass ready for flight",
         "LD": "Maximum lift-to-drag ratio", "T": "Mean thrust in the roll", "sTO": "Ground roll, nominal pack",
         "Vmax": "Maximum level speed", "Emis3": "Mission energy, page 3.3", "Emis6": "Mission energy, page 6.3"}


def assumption_chart():
    """The error of each assumption and earlier prediction, computed against assumed, in percent,
    in the groups of GROUPS. Filled marker: the error is on the safe side (or rounds to zero);
    open marker: on the unsafe side. The maximum lift coefficient has no computed value."""
    v = _printed()
    rows = assumptions() + predictions()
    assert SHORT["eta-cl-ft"].endswith(f"{v['V-cl2']} m/s") and SHORT["eta-tu-ft"].endswith(f"{v['V-turn']} m/s")
    y, ys, labels, heads, marks = 0.0, [], [], [], []
    fig, ax = data_axes(6.5, 8.2, grid=False)
    fig.subplots_adjust(left=0.40, right=0.97, bottom=0.07, top=0.995)
    for g, title in enumerate(GROUPS):
        ys.append(y)
        labels.append(title)
        heads.append(len(labels) - 1)
        y -= 1.0
        for r in [r for r in rows if r[7] == g]:
            k = r[0]
            ys.append(y)
            labels.append(SHORT[k])
            if r[4] == NOT_COMPUTED:
                text(ax, (0.0, y), NOT_COMPUTED, direction=0, dist=6, fs=FS_SMALL, color=STEEL, backing=False)
            else:
                e = 0.0 if v[f"err-{k}"] == "0" else num(v[f"err-{k}"].replace(MINUS, "-"))
                safe = is_safe(r, v[f"err-{k}"])
                ax.plot([0.0, e], [y, y], color=INK, lw=1.4, zorder=3, solid_capstyle="butt")
                mk = ax.plot([e], [y], "o", ms=MS_POINT, mfc=INK if safe else "white", mec=INK, mew=1.4, zorder=5)[0]
                marks.append((mk, safe, e, k))
                text(ax, (e, y), v[f"err-{k}"] + "%", direction=(0 if e >= 0 else 180), dist=7, fs=FS_SMALL,
                     backing=False)
            y -= 1.0
        y -= 0.4
    ax.set_xlim(-76.0, 48.0)
    ax.set_xticks(np.arange(-60, 41, 20))
    ax.xaxis.set_major_formatter(lambda x, pos=None: fmt_dec(x, 0, MINUS) if x <= 0 else "+" + fmt_dec(x, 0))
    ax.set_ylim(y + 0.9, 1.9)
    ax.plot([0.0, 0.0], [y + 0.9, 0.6], color=INK, lw=LW_THIN, zorder=2)
    ax.set_yticks(ys, labels)
    for i in heads:
        ax.get_yticklabels()[i].set_fontweight("bold")
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("(computed − assumed)/assumed, %")
    # the key on a line of its own above the first group, clear of every data row and of the zero
    # line, so that the figure stands without its caption
    yk = 1.2
    for xk, filled, s in ((-72.0, True, "safe side or zero"), (-8.0, False, "unsafe side")):
        ax.plot([xk], [yk], "o", ms=MS_POINT, mfc=INK if filled else "white", mec=INK, mew=1.4, zorder=5)
        ax.annotate(s, xy=(xk, yk), xytext=(8, 0), textcoords="offset points",
                    ha="left", va="center", fontsize=FS_SMALL, color=INK)
    assert yk > 0.6 + 0.4, "the key sits above the top of the zero line and the first heading"
    # what was drawn
    assert len(marks) == len(rows) - 1, "a marker for every row with a computed value"
    for mk, safe, e, k in marks:
        assert (mk.get_markerfacecolor() == INK) == safe, f"{k}: filled is safe, open is unsafe"
        close_to(float(mk.get_xdata()[0]), e, 0.0, f"{k}: the marker sits at its printed error")
    assert [k for _, s_, _, k in marks if not s_] == ["CD0", "CLG", "cg-L", "cg-E", "Emis6"]
    save_figure(fig, "p94-assumptions")


def wind_legs():
    """Schematic: two opposite legs at the same pitot reading, ground speed = true airspeed +/- wind,
    in the Purdue palette (ink, aged gold, steel), the arrows to scale."""
    v = _printed()
    tas, w = num(v["tas-gps"]), num(v["w-gps"])
    g1, g2 = num(v["gs1"]), num(v["gs2"])
    fig, ax = canvas(6.5, xlim=(-1, 26), ylim=(-1, 7.2))
    drawn = {}

    def row(y, sign, label):
        # three arrows per leg: the true airspeed on top, the wind from its tip, the ground speed below
        arrow(ax, (0.0, y + 1.3), (tas, y + 1.3), color=INK, lw=LW_ARROW)
        text(ax, (0.5 * tas, y + 1.3), f"true airspeed {v['tas-gps']} m/s", direction=90, dist=5, fs=FS_SMALL)
        xw1 = tas + sign * w
        arrow(ax, (tas, y + 0.65), (xw1, y + 0.65), color=AGED, lw=LW_ARROW)
        text(ax, (max(tas, xw1), y + 0.65), f"wind {v['w-gps']} m/s", direction=0, dist=6, fs=FS_SMALL, color=AGED)
        gs = tas + sign * w
        arrow(ax, (0.0, y), (gs, y), color=STEEL, lw=LW_ARROW)
        text(ax, (0.5 * gs, y), f"ground speed {fmt_dec(gs, 1)} m/s", direction=-90, dist=5, fs=FS_SMALL, color=STEEL)
        text(ax, (-0.3, y + 0.65), label, direction=180, dist=2, fs=FS_SMALL)
        drawn[label] = gs

    row(4.3, 1, "Downwind")                   # the row names are category labels: sentence case
    row(0.4, -1, "Upwind")
    close_to(drawn["Downwind"], g1, 0.051, "the downwind leg adds the wind")
    close_to(drawn["Upwind"], g2, 0.051, "the upwind leg subtracts it")
    save_figure(fig, "p94-wind-legs")


def make_all():
    assumption_chart()
    wind_legs()


# ===================================================================== printed values
def values():
    """Every number page 9.4 prints."""
    v = _printed()
    for k, val in v.items():
        record(TAG, k, val)
    if os.environ.get("TABLES"):
        for k, val in v.items():
            print(f"{k:16s} {val}")

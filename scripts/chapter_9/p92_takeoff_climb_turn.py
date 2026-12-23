"""Figures and values of 9.2 Takeoff, climb, and turns (notes/chapter-9/takeoff-climb-turn.md).

Five figures of the example aircraft as it was built up in Chapter 8 (chapter_9/example.py):
the ground roll in time (speed and distance), the ground lift coefficient (the forces along the
roll, and the roll against the coefficient), the conditions that move the roll (battery state,
a hot field, a headwind, and the roll against density altitude), the climb (rate and angle, the
exact solution against the small-angle form), and the turn (the three load factors that limit a
sustained turn, and the smallest radius they allow).

Every printed number is recomputed here from the digits the page prints before it. The figure
roles of the chapter hold (style.py); a chart of one quantity under several conditions takes the
conditions through series_kw(i), the reference condition first. Flight-speed axes run from 0 to
35 m/s with the 1.2 V_s band; the ground-roll charts stop at the liftoff speed.
"""
import math
import os
from functools import lru_cache

import numpy as np

from chapter_9.style import *
from chapter_9 import example as E
from chapter_9.example import num
from chapter_9.p91_level_flight import margin_fill, speed_axis, _c6
from chapter_1.p13_requirements import COMPLIANCE
from chapter_6 import example as E6
from chapter_9.p91_level_flight import _c7

TAG = "p92"
FIG_W = 6.5
DA_GRID = np.arange(0.0, 3001.0, 250.0)          # m, density altitudes of the takeoff chart
CLG_GRID = np.r_[np.round(np.arange(0.0, 0.951, 0.05), 2), 0.97]
TAILWIND = 2.0                                   # m/s, invented for the example
MU_HIGH = 0.12                                   # the high end of the range of page 9.4
# Published rolling friction: Marchman (2004), Table 7.1 (M), and Wetmore (1937), NACA Report 583 (W)
FRICTION = {"M-paved": (0.02, 0.05), "M-hard": (0.04, 0.05), "M-long": (0.07, 0.10), "M-soft": (0.10, 0.30),
            "W-paved": (0.009, 0.035), "W-firm": (0.023, 0.054), "W-soft": (0.064, 0.077)}
PACKS = (("ref", "reference battery state"), ("full", "full pack"), ("nominal", "nominal pack"))


# ================================================================================ model pieces
def resistance(V, cl, w=E.W, rho=E.RHO0):
    """Drag plus rolling friction during the ground roll at airspeed V, ground lift coefficient cl."""
    qS = 0.5 * rho * V * V * E.S
    return qS * (E.CD0 + E.K_IND * cl * cl) + E.MU * max(w - qS * cl, 0.0)


@lru_cache(None)
def _roll_vs_da(pack):
    """Ground roll against density altitude on one pack state."""
    return np.array([E.takeoff(pack=pack, rho=E.isa_density(float(h))[0])["s"] for h in DA_GRID])


@lru_cache(None)
def _roll_vs_clg():
    return np.array([E.takeoff(cl_g=float(c))["s"] for c in CLG_GRID])


@lru_cache(None)
def _climb_curves():
    """Rate and angle of climb at full throttle from 1.2 V_s to near V_max, exact and small-angle
    (the chart draws the exact solution; the small-angle error is in the text)."""
    lo = E.K_SPEED * E.stall_speed()
    V = np.r_[lo, np.arange(math.ceil(lo * 2) / 2, E.v_max() - 0.05, 0.5), E.v_max() - 0.05]
    out = {k: [] for k in ("roc", "roc_s", "gam", "gam_s")}
    for x in V:
        c = E.climb_at(float(x))
        Dl = E.drag(float(x))[0]
        out["roc"].append(c["roc"])
        out["roc_s"].append(c["roc_small"])
        out["gam"].append(c["gamma"])
        out["gam_s"].append(math.degrees(math.asin((c["T"] - Dl) / E.W)))
    return V, {k: np.array(x) for k, x in out.items()}


@lru_cache(None)
def _climb_below_margin():
    """The exact rate and angle of climb from V_s to 1.2 V_s, drawn inside the band as the curves of
    page 9.1 are: the angle still rises toward the stall speed, so the best angle would lie below the
    stall margin."""
    V = np.linspace(E.stall_speed(), E.K_SPEED * E.stall_speed(), 12)
    c = [E.climb_at(float(x)) for x in V]
    return V, np.array([x["roc"] for x in c]), np.array([x["gamma"] for x in c])


@lru_cache(None)
def _turn_curves():
    """The three load factors that limit a sustained level turn, and the smallest radius, against
    airspeed from 1.2 V_s to V_max. Points crowd just above 1.2 V_s, where n = 1 and the radius
    comes down from infinity."""
    lo = E.K_SPEED * E.stall_speed()
    near = lo * (1.0 + np.array([1e-5, 1e-4, 4e-4, 1e-3, 2.5e-3, 5e-3, 1e-2]))
    V = np.r_[lo, near, np.arange(math.ceil(near[-1] * 4) / 4, E.v_max(), 0.25), E.v_max()]
    ncl, nt = [], []
    for x in V:
        nl = E.n_limits(float(x))
        ncl.append(nl["cl"])
        nt.append(nl["thrust"])
    ncl, nt = np.array(ncl), np.array(nt)
    n = np.minimum(np.minimum(ncl, nt), E.N_LIMIT)
    R = np.array([E.radius(float(a), float(b)) for a, b in zip(V, n)])
    return V, ncl, nt, n, R


@lru_cache(None)
def _tightest():
    """The tightest sustained turn: where the stall-margin and thrust limits cross."""
    f = lambda V: (lambda nl: nl["cl"] - nl["thrust"])(E.n_limits(V))      # noqa: E731
    lo, hi = 24.0, 28.0
    assert f(lo) < 0.0 < f(hi)
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) < 0.0 else (lo, mid)
    V = 0.5 * (lo + hi)
    n = E.n_limits(V)["cl"]
    return V, n, E.radius(V, n)


# ================================================================================ values
@lru_cache(None)
def _printed():
    """Every number page 9.2 prints, each from the printed digits before it."""
    v = {}
    # ---- the givens of the roll
    v["W"] = fmt_dec(E.W, 2)
    v["M"] = fmt_dec(E.M, 3)
    v["rho"] = fmt_dec(E.RHO0, 3)
    v["S"] = fmt_dec(E.S, 3)
    v["CLmax"] = fmt_dec(E.CLMAX, 1)
    v["mu"] = fmt_dec(E.MU, 2)
    v["CD0"] = fmt_dec(E.CD0, 4)
    v["K"] = fmt_dec(E.K_IND, 4)
    v["Vs"] = fmt_dec(E.stall_speed(), 2)
    v["k-speed"] = fmt_dec(E.K_SPEED, 1)
    v["VLO"] = fmt_dec(num(v["k-speed"]) * num(v["Vs"]), 2)
    close_to(num(v["VLO"]), E.K_SPEED * E.stall_speed(), 0.006, "the liftoff speed")
    v["Vs-req"] = fmt_dec(E.V_S_REQ, 0)
    v["VLO-ch2"] = fmt_dec(num(v["k-speed"]) * num(v["Vs-req"]), 1)
    close_to(num(v["VLO-ch2"]), E6.v_liftoff(E.EX), 1e-9, "the liftoff speed of Chapters 2 and 6")
    v["CLG"] = fmt_dec(E.CL_G, 2)
    v["CLG-ch2"] = fmt_dec(E.EX["CLG"], 1)
    v["CLG-opt"] = fmt_dec(num(v["mu"]) / (2.0 * num(v["K"])), 3)
    close_to(num(v["CLG-opt"]), E.CL_G_OPT, 5e-4, "the best ground lift coefficient")
    v["dt-ms"] = fmt_dec(1000.0 * E.DT_TAKEOFF, 0)
    v["s-req"] = fmt_dec(COMPLIANCE[1][2], 0)
    v["s-target"] = fmt_dec(COMPLIANCE[1][3], 0)
    assert COMPLIANCE[1][2] == E.S_TO_REQ
    # ---- the reference roll and its pack states
    r = E.takeoff()
    v["s-ref"] = fmt_dec(r["s"], 2)
    v["t-ref"] = fmt_dec(r["t"], 2)
    v["T-mean"] = fmt_dec(r["T_mean"], 2)
    v["TW"] = fmt_dec(num(v["T-mean"]) / num(v["W"]), 2)
    v["E-roll"] = fmt_dec(r["E_Wh"], 2)
    for pk, key in (("full", "full"), ("nominal", "nom")):
        rr = E.takeoff(pack=pk)
        v[f"s-{key}"] = fmt_dec(rr["s"], 2)
        v[f"t-{key}"] = fmt_dec(rr["t"], 2)
    assert num(v["s-full"]) < num(v["s-ref"]) < num(v["s-nom"]) < num(v["s-req"]), "every pack state passes"
    v["s-nom-room"] = fmt_dec(num(v["s-req"]) - num(v["s-nom"]), 2)
    c6 = _c6()
    v["s-ch6"] = c6["s-roll"]
    v["s-ch6-full"] = c6["s-roll-full"]
    v["s-ch6-nom"] = c6["s-roll-nom"]
    assert v["VLO-ch2"] == c6["V-TO"], "the liftoff speed of page 6.3"
    v["VLO-ratio"] = fmt_dec((num(v["VLO"]) / num(v["VLO-ch2"])) ** 2, 3)
    v["s-scaled"] = fmt_dec(num(v["VLO-ratio"]) * num(v["s-ch6"]), 1)
    close_to(num(v["s-scaled"]), E.takeoff(cl_g=E.EX["CLG"])["s"], 0.3,
             "the roll goes about with the square of the liftoff speed")
    close_to(E.takeoff(w=E6.W0, cl_g=E.EX["CLG"], k_lo=E6.v_liftoff(E.EX) / E.stall_speed(E6.W0), dt=0.001)["s"],
             num(v["s-ch6"]), 0.05, "the inputs of Chapter 6 give the roll of page 6.3")
    # ---- the time step
    for i, dt in enumerate(E.DT_STUDY):
        v[f"step-{i}"] = f"{dt:g}"
        v[f"dt-{dt:g}"] = fmt_dec(E.takeoff(dt=dt)["s"], 3)
    d1 = num(v["dt-0.002"]) - num(v["dt-0.005"])
    v["dt-last"] = fmt_dec(1000.0 * (num(v["dt-0.001"]) - num(v["dt-0.002"])), 0)
    assert 0.0 < num(v["dt-last"]) <= 1.0 and d1 > 0.0, "the roll converges from below as the step shrinks"
    v["dt-first"] = fmt_dec(num(v["dt-0.1"]) - num(v["dt-0.2"]), 3)
    v["dt-second"] = fmt_dec(num(v["dt-0.05"]) - num(v["dt-0.1"]), 3)
    # ---- the ground lift coefficient
    v["s-CLG-ch2"] = fmt_dec(E.takeoff(cl_g=E.EX["CLG"])["s"], 2)
    v["s-CLG-opt"] = fmt_dec(E.takeoff(cl_g=E.CL_G_OPT)["s"], 2)
    v["s-CLG-0"] = fmt_dec(E.takeoff(cl_g=0.0)["s"], 2)
    v["s-CLG-diff"] = fmt_dec(num(v["s-ref"]) - num(v["s-CLG-ch2"]), 2)
    v["s-CLG-spread"] = fmt_dec(num(v["s-CLG-0"]) - num(v["s-CLG-opt"]), 2)
    v["s-CLG-pct"] = fmt_dec(100.0 * num(v["s-CLG-spread"]) / num(v["s-ref"]), 0)
    T0 = E.full(0.0)["T"]
    v["T0"] = fmt_dec(T0, 2)
    v["muW"] = fmt_dec(num(v["mu"]) * num(v["W"]), 2)
    TL = E.full(E.K_SPEED * E.stall_speed())["T"]
    v["T-LO"] = fmt_dec(TL, 2)
    VLO = E.K_SPEED * E.stall_speed()
    v["R-LO"] = fmt_dec(resistance(VLO, E.CL_G), 2)
    v["R-LO-opt"] = fmt_dec(resistance(VLO, E.CL_G_OPT), 2)
    v["R-LO-diff"] = fmt_dec(num(v["R-LO"]) - num(v["R-LO-opt"]), 2)
    v["F-net-0"] = fmt_dec(num(v["T0"]) - num(v["muW"]), 2)
    F_lo = num(v["T-LO"]) - num(v["R-LO"])
    assert 0.14 < 1.0 - F_lo / num(v["F-net-0"]) < 0.19, "the net force falls by about a sixth along the roll"
    v["q-LO"] = fmt_dec(0.5 * num(v["rho"]) * num(v["VLO"]) ** 2, 1)
    v["qS-LO"] = fmt_dec(num(v["q-LO"]) * num(v["S"]), 2)
    for cl, key in ((v["CLG"], ""), (v["CLG-opt"], "-opt")):
        v[f"D-LO{key}"] = fmt_dec(num(v["qS-LO"]) * (num(v["CD0"]) + num(v["K"]) * num(cl) ** 2), 2)
        v[f"Ff-LO{key}"] = fmt_dec(num(v["mu"]) * (num(v["W"]) - num(v["qS-LO"]) * num(cl)), 2)
    close_to(num(v["D-LO"]) + num(v["Ff-LO"]), num(v["R-LO"]), 0.011, "drag plus friction at liftoff")
    close_to(num(v["D-LO-opt"]) + num(v["Ff-LO-opt"]), num(v["R-LO-opt"]), 0.011, "drag plus friction at liftoff, best C_LG")
    v["Ff-saved"] = fmt_dec(num(v["Ff-LO"]) - num(v["Ff-LO-opt"]), 2)
    v["D-added"] = fmt_dec(num(v["D-LO-opt"]) - num(v["D-LO"]), 2)
    # ---- conditions that move the roll
    elev, TC = E.FIELD["elev"], E.FIELD["T_C"]
    v["h-field"] = fmt_dec(elev, 0)
    v["T-field"] = fmt_dec(TC, 0)
    v["T-field-K"] = fmt_dec(TC + 273.15, 2)
    v["p0"] = fmt(101325.0, 6)
    v["lapse"] = fmt_dec(0.0065, 4)
    v["T0-K"] = fmt_dec(288.15, 2)
    v["R-air"] = fmt_dec(287.05, 2)
    v["exp"] = fmt_dec(E.G / (287.05 * 0.0065), 3)
    p = num(v["p0"]) * (1.0 - num(v["lapse"]) * num(v["h-field"]) / num(v["T0-K"])) ** num(v["exp"])
    v["p-field"] = fmt(p, 5)
    close_to(num(v["p-field"]), E.isa_density(elev, TC)[1], 2.0, "the pressure at the field")
    v["rho-field"] = fmt_dec(num(v["p-field"]) / (num(v["R-air"]) * num(v["T-field-K"])), 4)
    close_to(num(v["rho-field"]), E.RHO_FIELD, 1e-4, "the density at the field")
    v["sigma-field"] = fmt_dec(num(v["rho-field"]) / num(v["rho"]), 3)
    v["DA-field"] = fmt(E.density_altitude(E.RHO_FIELD), 4)
    for pk, key in (("ref", "ref"), ("full", "full"), ("nominal", "nom")):
        v[f"s-field-{key}"] = fmt_dec(E.takeoff(pack=pk, rho=E.RHO_FIELD)["s"], 2)
    assert num(v["s-field-nom"]) > num(v["s-req"]) > num(v["s-field-ref"]), "the hot field fails on the nominal pack only"
    rl = E.rho_takeoff_limit()
    v["rho-lim"] = fmt_dec(rl, 4)
    v["DA-lim"] = fmt(E.density_altitude(rl), 3)
    assert 0.0 < E.density_altitude(rl) < E.density_altitude(E.RHO_FIELD)
    # the same limit on the fresher battery states
    for pk, key in (("ref", "ref"), ("full", "full")):
        r_ = E.rho_takeoff_limit(pk)
        v[f"rho-lim-{key}"] = fmt_dec(r_, 4)
        v[f"DA-lim-{key}"] = fmt(E.density_altitude(r_), 3)
    assert num(v["DA-lim"]) < num(v["DA-field"]) < num(v["DA-lim-ref"]) < num(v["DA-lim-full"]) < DA_GRID[-1]
    # the burst: the roll and the climb at full throttle (page 9.1, check 1)
    v["w-TO"] = fmt_dec(E.TAKEOFF_HEADWIND, 0)
    v["s-wind-ref"] = fmt_dec(E.takeoff(wind=E.TAKEOFF_HEADWIND)["s"], 2)
    v["s-wind-nom"] = fmt_dec(E.takeoff(pack="nominal", wind=E.TAKEOFF_HEADWIND)["s"], 2)
    v["wind-ratio"] = fmt_dec(((num(v["VLO"]) - num(v["w-TO"])) / num(v["VLO"])) ** 2, 3)
    v["s-wind-est"] = fmt_dec(num(v["wind-ratio"]) * num(v["s-ref"]), 1)
    close_to(num(v["s-wind-est"]), num(v["s-wind-ref"]), 0.4, "the square of the ground speed to gain")
    # a tailwind, and a surface with more friction (page 9.5 combines them)
    v["w-tail"] = fmt_dec(TAILWIND, 0)
    v["s-tail"] = fmt_dec(E.takeoff(pack="nominal", wind=-TAILWIND)["s"], 2)
    assert num(v["s-tail"]) > num(v["s-req"]), "the tailwind breaks the takeoff requirement"
    v["mu-high"] = fmt_dec(MU_HIGH, 2)
    v["s-mu"] = fmt_dec(E.takeoff(pack="nominal", mu=MU_HIGH)["s"], 2)
    for key, (lo_mu, hi_mu) in FRICTION.items():
        v[f"mu-{key}"] = f"{lo_mu:.2f} to {hi_mu:.2f}" if key.startswith("M") else f"{lo_mu:g} to {hi_mu:g}"
    # ---- the climb
    c = E.climb()
    v["Vy"] = fmt_dec(c["Vy"], 2)
    v["gam-y"] = fmt_dec(c["y"]["gamma"], 1)
    v["roc-y"] = fmt_dec(c["y"]["roc"], 2)
    v["roc-y-s"] = fmt_dec(c["y"]["roc_small"], 2)
    v["roc-y-pct"] = fmt_dec(100.0 * (num(v["roc-y"]) / num(v["roc-y-s"]) - 1.0), 1)
    # the exact climb at V_y, from the printed thrust and drag (the drag with the lift W cos gamma)
    v["T-y"] = fmt_dec(c["y"]["T"], 3)
    v["D-y"] = fmt_dec(E.drag(c["Vy"], cos_g=math.cos(math.radians(c["y"]["gamma"])))[0], 3)
    v["sin-y"] = fmt_dec((num(v["T-y"]) - num(v["D-y"])) / num(v["W"]), 4)
    assert fmt_dec(math.degrees(math.asin(num(v["sin-y"]))), 1) == v["gam-y"], "the printed sine gives the angle"
    assert fmt_dec(num(v["Vy"]) * num(v["sin-y"]), 2) == v["roc-y"], "the printed sine gives the rate of climb"
    v["D-y-level"] = fmt_dec(E.drag(c["Vy"])[0], 3)
    assert num(v["D-y-level"]) > num(v["D-y"]), "the climb carries less induced drag than level flight"
    v["I-y"] = fmt_dec(E.full(c["Vy"])["I"], 1)
    v["V-floor"] = v["VLO"]
    lo = c["lo"]
    v["gam-lo"] = fmt_dec(lo["gamma"], 2)
    v["roc-lo"] = fmt_dec(lo["roc"], 2)
    v["roc-lo-s"] = fmt_dec(lo["roc_small"], 2)
    v["gam-lo-s"] = fmt_dec(math.degrees(math.asin((lo["T"] - E.drag(lo["V"])[0]) / E.W)), 2)
    v["roc-lo-pct"] = fmt_dec(100.0 * (num(v["roc-lo"]) / num(v["roc-lo-s"]) - 1.0), 1)
    assert abs(c["Vx"] - c["Vfloor"]) < 1e-3, "the best climb angle is on the stall margin"
    # without the margin the best angle would be at the stall speed itself: the angle keeps rising
    Vs = E.stall_speed()
    assert E.climb_at(Vs)["gamma"] > E.climb_at(0.5 * (Vs + E.K_SPEED * Vs))["gamma"] > lo["gamma"]
    v["gam-req"] = fmt_dec(E.GAMMA_REQ, 0)
    # the highest speed at which the 6 deg requirement still holds
    f = lambda V: E.climb_at(V)["gamma"] - E.GAMMA_REQ      # noqa: E731
    a_, b_ = 24.0, E.v_max() - 0.1
    assert f(a_) > 0.0 > f(b_)
    for _ in range(40):
        m_ = 0.5 * (a_ + b_)
        a_, b_ = (m_, b_) if f(m_) > 0.0 else (a_, m_)
    v["V-gam-req"] = fmt_dec(0.5 * (a_ + b_), 1)
    v["h"] = fmt_dec(E.H_SURVEY, 0)
    v["t-climb"] = fmt_dec(num(v["h"]) / num(v["roc-y"]), 1)
    # the horizontal distance h / tan(gamma), from the printed sine (not from the rounded time)
    v["x-climb"] = fmt(num(v["h"]) * math.sqrt(1.0 - num(v["sin-y"]) ** 2) / num(v["sin-y"]), 3)
    close_to(num(v["x-climb"]), c["dist"], 3.0, "the horizontal distance of the climb")
    v["Pc-climb"] = fmt_dec(c["y"]["Pc"], 0)
    v["lead-cont"] = _c7()["lead-cont"]
    assert num(v["I-y"]) > num(v["lead-cont"]), "the full-throttle climb is a burst"
    v["t-burst"] = fmt_dec(num(v["t-ref"]) + num(v["t-climb"]), 0)
    assert num(v["t-burst"]) < E.BURST_S
    # ---- the survey turn
    tn = E.turn()
    v["V-turn"] = fmt_dec(E.V_TURN, 0)
    v["R-turn"] = fmt_dec(E.R_TURN, 0)
    v["g"] = fmt_dec(E.G, 2)
    v["n-turn"] = fmt_dec(math.sqrt(1.0 + (num(v["V-turn"]) ** 2 / (num(v["g"]) * num(v["R-turn"]))) ** 2), 3)
    close_to(num(v["n-turn"]), tn["n"], 6e-4, "the load factor of the survey turn")
    v["n-turn-2"] = fmt_dec(num(v["n-turn"]), 2)     # the figure label
    v["phi-turn"] = fmt_dec(math.degrees(math.acos(1.0 / num(v["n-turn"]))), 1)
    v["q-turn"] = fmt_dec(0.5 * num(v["rho"]) * num(v["V-turn"]) ** 2, 1)
    v["CL-turn"] = fmt_dec(num(v["n-turn"]) * num(v["W"]) / (num(v["q-turn"]) * num(v["S"])), 3)
    close_to(num(v["CL-turn"]), tn["CL"], 6e-4, "the lift coefficient of the survey turn")
    v["k-speed-2"] = fmt_dec(num(v["k-speed"]) ** 2, 2)
    v["CL-limit"] = fmt_dec(num(v["CLmax"]) / num(v["k-speed-2"]), 3)
    assert num(v["CL-turn"]) < num(v["CL-limit"])
    v["D-turn"] = fmt_dec(tn["D"], 2)
    v["D-level"] = fmt_dec(E.drag(E.V_TURN)[0], 2)
    v["Pc-turn"] = fmt_dec(tn["Pc"], 1)
    v["Pc-level"] = fmt_dec(tn["Pc_level"], 1)
    v["Pc-turn-pct"] = fmt_dec(100.0 * (num(v["Pc-turn"]) / num(v["Pc-level"]) - 1.0), 0)
    v["Pc-av-turn"] = fmt_dec(tn["Pc_av"], 0)
    # ---- the tightest sustained turn
    Vt, nt, Rt = _tightest()
    v["V-tight"] = fmt_dec(Vt, 2)
    v["n-tight"] = fmt_dec(nt, 3)
    v["n-tight-2"] = fmt_dec(nt, 2)                  # the figure labels
    v["sq-tight"] = fmt_dec(math.sqrt(num(v["n-tight"]) ** 2 - 1.0), 3)
    v["R-tight"] = fmt_dec(num(v["V-tight"]) ** 2 / (num(v["g"]) * num(v["sq-tight"])), 1)
    close_to(num(v["R-tight"]), Rt, 0.06, "the tightest radius from the printed digits")
    v["I-tight"] = fmt_dec(E.full(Vt)["I"], 1)
    assert num(v["I-tight"]) > num(v["lead-cont"]), "the thrust-limited turn is a burst"
    v["n-lim"] = fmt_dec(E.N_LIMIT, 1)
    # the thrust limit means something only where its lift coefficient stays below C_Lmax:
    # n_thrust <= (V / V_s)^2
    Vs_ = E.stall_speed()
    g_ = lambda V: E.n_limits(V)["thrust"] - (V / Vs_) ** 2      # noqa: E731
    lo_, hi_ = E.K_SPEED * Vs_ + 0.01, Vt
    assert g_(lo_) > 0.0 > g_(hi_)
    for _ in range(50):
        m_ = 0.5 * (lo_ + hi_)
        lo_, hi_ = (m_, hi_) if g_(m_) > 0.0 else (lo_, m_)
    v["V-nt-stall"] = fmt_dec(0.5 * (lo_ + hi_), 1)
    assert num(v["n-tight"]) < num(v["n-lim"]), "the structure never limits a sustained turn"
    Vg, ncl_g, nt_g, n_g, R_g = _turn_curves()
    assert float(np.nanmin(R_g)) >= Rt - 0.05, "the crossing is the tightest turn"
    v["n-cl-16"] = fmt_dec((num(v["V-turn"]) / num(v["VLO"])) ** 2, 3)
    close_to(num(v["n-cl-16"]), E.n_limits(E.V_TURN)["cl"], 2e-3, "the stall-margin load factor at 16 m/s")
    v["sq-16"] = fmt_dec(math.sqrt(num(v["n-cl-16"]) ** 2 - 1.0), 4)
    v["R-min-16"] = fmt_dec(num(v["V-turn"]) ** 2 / (num(v["g"]) * num(v["sq-16"])), 1)
    assert num(v["R-min-16"]) < num(v["R-turn"])
    v["V-cl-lim"] = fmt_dec(num(v["VLO"]) * math.sqrt(num(v["n-lim"])), 1)
    assert num(v["V-cl-lim"]) > num(v["V-tight"]), "thrust limits the turn before the structure"
    # the ground lift coefficient cannot pass the lift coefficient of liftoff, the stall-margin limit
    assert E.CL_G_OPT < num(v["CL-limit"]) and CLG_GRID[-1] < num(v["CL-limit"])
    return v


# ================================================================================ figures
def takeoff_history():
    """Airspeed and distance against time during the ground roll at the reference state, liftoff
    marked on both."""
    v = _printed()
    r = E.takeoff(keep=True)
    h = r["hist"]
    t, V, x = h[:, 0], h[:, 1], h[:, 2]
    fig, (ax1, ax2) = data_axes(FIG_W, 5.6, nrows=2, sharex=True, grid=False)
    fig.subplots_adjust(left=0.115, right=0.96, bottom=0.10, top=0.975, hspace=0.12)
    ax1.set_xlim(0.0, 3.6)
    ax1.set_ylim(0.0, 16.0)
    ax1.set_yticks(np.arange(0, 17, 4))
    ax2.set_ylim(0.0, 34.0)
    ax2.set_yticks(np.arange(0, 35, 10))
    ax2.set_xticks(np.arange(0.0, 3.61, 0.5))
    ax2.xaxis.set_major_formatter(mticker.FuncFormatter(lambda u, _: f"{u:.1f}"))
    ax1.set_ylabel("Airspeed $V$, m/s")
    ax2.set_ylabel("Distance $x$, m")
    ax2.set_xlabel("Time $t$, s")
    ax1.plot(t, V, zorder=4, **series_kw(0))
    ax2.plot(t, x, zorder=4, **series_kw(0))
    VLO, sLO, tLO = num(v["VLO"]), num(v["s-ref"]), num(v["t-ref"])
    ax1.plot([0.0, 3.6], [VLO, VLO], zorder=3, **LIMIT_KW)
    text(ax1, (0.55, VLO), f"liftoff speed, 1.2$V_s$ = {v['VLO']} m/s", direction=90, dist=4, fs=FS_SMALL,
         color=STEEL, ha="left", backing=False)
    ax2.plot([0.0, 3.6], [num(v["s-req"])] * 2, zorder=3, **LIMIT_KW)
    text(ax2, (0.1, num(v["s-req"])), f"at most {v['s-req']} m", direction=-90, dist=4, fs=FS_SMALL,
         color=STEEL, ha="left", backing=False)
    for ax, y in ((ax1, VLO), (ax2, sLO)):
        ax.plot([tLO], [y], "o", ms=MS_POINT, color=INK, zorder=6)
    # one curve per panel, named by its axis: no curve labels; the liftoff points named below them
    callout(ax1, (tLO, VLO), f"liftoff,\n{v['t-ref']} s", at=(3.33, 8.0), fs=FS_SMALL, ha="center", gap=6,
            backing=False)
    callout(ax2, (tLO, sLO), f"ground roll,\n{v['s-ref']} m", at=(3.25, 11.0), fs=FS_SMALL, ha="center", gap=6,
            backing=False)
    close_to(float(V[-1]), VLO, 0.006, "the drawn roll ends at the liftoff speed")
    close_to(float(x[-1]), sLO, 0.006, "the drawn roll ends at the printed distance")
    save_figure(fig, "p92-takeoff")


def ground_lift():
    """Left: thrust, drag and rolling friction along the roll at the computed ground lift
    coefficient. Right: the ground roll against the ground lift coefficient."""
    v = _printed()
    VLO = E.K_SPEED * E.stall_speed()
    Vr = np.linspace(0.0, VLO, 80)
    fig, (ax1, ax2) = data_axes(FIG_W, 3.9, ncols=2, grid=False)
    fig.subplots_adjust(left=0.10, right=0.975, bottom=0.17, top=0.96, wspace=0.40)
    ax1.set_xlim(0.0, 16.0)
    ax1.set_ylim(0.0, 22.0)
    ax1.set_xticks(np.arange(0, 16, 5))
    ax1.set_yticks(np.arange(0, 21, 5))
    ax1.set_xlabel("Airspeed $V$, m/s")
    ax1.set_ylabel("Force along the roll, N")
    qS = 0.5 * E.RHO0 * Vr * Vr * E.S
    T = np.array([E.full(float(x))["T"] for x in Vr])
    D = qS * (E.CD0 + E.K_IND * E.CL_G ** 2)
    F = E.MU * (E.W - qS * E.CL_G)
    ax1.plot(Vr, T, zorder=4, **role_kw("available"))
    ax1.plot(Vr, D, zorder=4, **role_kw("airframe"))
    ax1.plot(Vr, F, zorder=4, **role_kw("other"))
    text(ax1, (6.0, float(np.interp(6.0, Vr, T))), "thrust, full throttle", direction=90, dist=5, fs=FS_SMALL,
         backing=False)
    text(ax1, (3.0, float(np.interp(3.0, Vr, F))), "rolling friction", direction=90, dist=5, fs=FS_SMALL,
         color=role_text("other"), ha="left", backing=False)
    # the drag sits too close to the axis for a label below it: a short leader from the gap above
    callout(ax1, (8.5, float(np.interp(8.5, Vr, D))), "drag", at=(6.2, 1.45), fs=FS_SMALL, ha="center", gap=3,
            color=role_text("airframe"), backing=False)
    text(ax1, (8.0, 10.0), f"at $C_{{L_G}}$ = {v['CLG']}", fs=FS_SMALL, backing=False)
    close_to(float(F[0]), num(v["muW"]), 0.006, "at rest the friction is mu W")
    close_to(float(D[-1] + F[-1]), num(v["R-LO"]), 0.006, "drag plus friction at liftoff")
    # right: the roll against the ground lift coefficient
    s = _roll_vs_clg()
    ax2.set_xlim(0.0, 1.05)
    ax2.set_ylim(20.0, 22.5)
    ax2.set_xticks(np.arange(0.0, 1.01, 0.2))
    ax2.set_yticks(np.arange(20.0, 22.51, 0.5))
    ax2.xaxis.set_major_formatter(mticker.FuncFormatter(lambda u, _: f"{u:.1f}"))
    ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda u, _: f"{u:.1f}"))
    ax2.set_xlabel("Ground lift coefficient $C_{L_G}$")
    ax2.set_ylabel("Ground roll, m")
    ax2.plot(CLG_GRID, s, zorder=4, **series_kw(0))
    pts = ((E.CL_G, v["s-ref"], "computed", (0.22, 20.75)), (E.EX["CLG"], v["s-CLG-ch2"], "Chapter 2", (0.50, 20.3)),
           (E.CL_G_OPT, v["s-CLG-opt"], "least", (0.79, 20.62)))
    for cl, sv, lab, at in pts:
        ax2.plot([cl], [num(sv)], "o", ms=MS_POINT, color=INK, zorder=6)
        callout(ax2, (cl, num(sv)), f"{lab},\n{sv} m", at=at, fs=FS_SMALL, ha="center", gap=5, backing=False)
    # the ground lift coefficient cannot pass the lift coefficient at liftoff, the stall-margin limit
    cll = num(v["CL-limit"])
    ax2.plot([cll, cll], [20.0, 22.5], zorder=3, **LIMIT_KW)
    text(ax2, (cll, 22.5), f"$C_L$ at liftoff, {v['CL-limit']}", direction=-135, dist=4, fs=FS_SMALL, color=STEEL,
         ha="right", va="top", backing=False)
    # the whole effect: from zero lift to the best coefficient
    s0, sb = num(v["s-CLG-0"]), num(v["s-CLG-opt"])
    xd = 0.90
    for xa, ya in ((0.0, s0), (E.CL_G_OPT, sb)):
        ax2.plot([xa, xd + 0.03], [ya, ya], color=STEEL, lw=0.7, zorder=2.4)
    dimension(ax2, (xd, s0), (xd, sb), f"{v['s-CLG-spread']} m,\n{v['s-CLG-pct']}% of\nthe roll", label_side=-1,
              fs=FS_SMALL, ticks=False, extension=False)
    close_to(float(np.interp(E.CL_G, CLG_GRID, s)), num(v["s-ref"]), 0.01, "the drawn roll at the computed C_LG")
    save_figure(fig, "p92-ground-lift")


def takeoff_cases():
    """Top: the ground roll under five conditions against the threshold. Bottom: the roll against
    density altitude on three battery states, with the threshold crossing of each and the hot field
    at its density altitude."""
    v = _printed()
    fig, (ax1, ax2) = data_axes(FIG_W, 6.6, nrows=2, grid=False)
    left, width = 0.30, 0.675                      # the two panels share their left spine
    ax1.set_position([left, 0.665, width, 0.30])
    ax2.set_position([left, 0.075, width, 0.48])
    # category names in sentence case, as every category axis of the chapter
    cases = [("Reference battery state", v["s-ref"]), ("Full pack", v["s-full"]), ("Nominal pack", v["s-nom"]),
             ("Hot field,\nnominal pack", v["s-field-nom"]),
             (f"{v['w-TO']} m/s headwind,\nreference battery state", v["s-wind-ref"])]
    req = num(v["s-req"])
    y = np.arange(len(cases))[::-1]
    for yi, (name, sv) in zip(y, cases):
        ok = num(sv) <= req
        ax1.barh(yi, num(sv), height=0.62, color=PASS_FILL if ok else FAIL_FILL, edgecolor=INK, lw=1.2,
                 hatch=None if ok else FAIL_HATCH, zorder=3)
        text(ax1, (num(sv), yi), sv, direction=180 if ok else 0, dist=5, fs=FS_SMALL,
             backing=PASS_FILL if ok else False)
    ax1.set_yticks(y, [c[0] for c in cases])
    ax1.set_xlim(0.0, 40.0)
    ax1.set_ylim(-0.6, len(cases) - 0.4)
    ax1.set_xticks(np.arange(0, 41, 10))
    ax1.set_xlabel("Ground roll, m")
    ax1.plot([req, req], [-0.6, len(cases) - 0.4], zorder=4, **LIMIT_KW)
    text(ax1, (req, len(cases) - 0.4), f"at most {v['s-req']} m", direction=90, dist=2, fs=FS_SMALL,
         color=STEEL, backing=False)
    # bottom: against density altitude; the curves are named in a gutter at their right ends
    ax2.set_position([left, 0.075, 0.515, 0.48])
    ax2.set_xlim(0.0, 3000.0)
    ax2.set_ylim(15.0, 45.0)
    ax2.set_xticks(np.arange(0, 3001, 500))
    ax2.xaxis.set_major_formatter(mticker.FuncFormatter(lambda u, _: f"{u:,.0f}"))
    ax2.set_yticks(np.arange(15, 46, 5))
    ax2.set_xlabel("Density altitude, m")
    ax2.set_ylabel("Ground roll, m")
    ax2.plot([0.0, 3000.0], [req, req], zorder=3, **LIMIT_KW)
    text(ax2, (3000.0, req), f"at most\n{v['s-req']} m", direction=0, dist=6, fs=FS_SMALL, color=STEEL,
         ha="left", backing=False)
    # the hot field at its density altitude: a thin steel line that carries a circle on each curve
    da_f = E.density_altitude(E.RHO_FIELD)
    assert fmt(da_f, 4) == v["DA-field"]
    top_f = 37.5
    ax2.plot([da_f, da_f], [15.0, top_f], color=STEEL, lw=1.0, zorder=2.8)
    lim_key = {"ref": "DA-lim-ref", "full": "DA-lim-full", "nominal": "DA-lim"}
    gutter = {"ref": "reference\nbattery state", "full": "full pack", "nominal": "nominal pack"}
    field_key = {"ref": "s-field-ref", "full": "s-field-full", "nominal": "s-field-nom"}
    for i, (pk, name) in enumerate(PACKS):
        s = _roll_vs_da(pk)
        ax2.plot(DA_GRID, s, zorder=4, **series_kw(i))
        text(ax2, (3000.0, min(float(s[-1]), 45.0)), gutter[pk], direction=0, dist=6, fs=FS_SMALL,
             color=series_text(i), ha="left", backing=False)
        # where the roll reaches the threshold: a marker, a drop line to the axis, the value beside it
        da_l = num(v[lim_key[pk]])
        close_to(float(np.interp(da_l, DA_GRID, s)), req, 0.2, f"the {name} curve crosses at its limit")
        ax2.plot([da_l, da_l], [15.0, req], color=series_text(i), lw=0.7, zorder=2.6)
        ax2.plot([da_l], [req], "o", ms=MS_POINT, color=series_text(i), zorder=6)
        # the value at the foot of the drop line, on the side away from the hot-field line
        left = da_l < da_f
        text(ax2, (da_l, 16.2), f"{v[lim_key[pk]]} m", direction=180 if left else 0, dist=4, fs=FS_SMALL,
             color=series_text(i), backing=False)
        # the hot field at its density altitude: filled passes, open fails
        sf = float(np.interp(da_f, DA_GRID, s))
        close_to(sf, num(v[field_key[pk]]), 0.05, "the curve passes the hot-field roll at its density altitude")
        okf = sf <= req
        ax2.plot([da_f], [sf], "o", ms=MS_POINT, mfc=series_text(i) if okf else "white", mec=series_text(i),
                 mew=1.6, zorder=6)
    callout(ax2, (da_f, top_f),
            f"hot field, {v['h-field']} m at {v['T-field']} °C:\ndensity altitude {v['DA-field']} m",
            at=(120.0, 41.5), fs=FS_SMALL, ha="left", gap=4, backing=False)
    save_figure(fig, "p92-takeoff-cases")


def climb_chart():
    """Rate of climb (left) and climb angle (right) at full throttle against airspeed, the exact
    solution, with the best rate, the best angle on the stall margin, and the 6 degree threshold.
    The small-angle form differs by 1 to 2 % and is compared in the text, not drawn."""
    v = _printed()
    V, c = _climb_curves()
    fig, (ax1, ax2) = data_axes(FIG_W, 3.9, ncols=2, grid=False)
    fig.subplots_adjust(left=0.09, right=0.975, bottom=0.17, top=0.96, wspace=0.32)
    for ax in (ax1, ax2):
        speed_axis(ax)
    ax1.set_ylim(0.0, 8.0)
    ax1.set_yticks(np.arange(0, 9, 2))
    ax1.set_ylabel("Rate of climb, m/s")
    ax2.set_ylim(0.0, 30.0)
    ax2.set_yticks(np.arange(0, 31, 10))
    ax2.set_ylabel("Climb angle $\\gamma$, °")
    margin_fill(ax1, 0.0, 8.0, at=(6.6, 1.2))
    margin_fill(ax2, 0.0, 30.0, at=(6.6, 14.0))
    ax1.plot(V, c["roc"], zorder=4.2, **series_kw(0))
    ax2.plot(V, c["gam"], zorder=4.2, **series_kw(0))
    # inside the band down to the stall speed, as on page 9.1: the angle is still rising there
    Vb, rb, gb = _climb_below_margin()
    ax1.plot(Vb, rb, zorder=4.1, **series_kw(0))
    ax2.plot(Vb, gb, zorder=4.1, **series_kw(0))
    assert gb[0] > gb[-1] and abs(gb[-1] - c["gam"][0]) < 1e-9, "the angle rises from 1.2 V_s down to V_s"
    Vy, ry = num(v["Vy"]), num(v["roc-y"])
    ax1.plot([Vy], [ry], "o", ms=MS_POINT, color=INK, zorder=6)
    text(ax1, (Vy, ry), f"best rate, {v['roc-y']} m/s,\nat $V_y$ = {v['Vy']} m/s", direction=90, dist=7,
         fs=FS_SMALL, backing=False)
    req = num(v["gam-req"])
    ax2.plot([0.0, 35.0], [req, req], zorder=3, **LIMIT_KW)
    text(ax2, (2.0, req), f"at least {v['gam-req']}°", direction=90, dist=3, fs=FS_SMALL, color=STEEL,
         ha="left", backing=False)
    Vx, gx = num(v["V-floor"]), num(v["gam-lo"])
    ax2.plot([Vx], [gx], "o", ms=MS_POINT, color=INK, zorder=6)
    callout(ax2, (Vx, gx), f"$V_x$ = {v['V-floor']} m/s,\nset by 1.2$V_s$:\n{v['gam-lo']}°", at=(26, 27),
            fs=FS_SMALL, ha="center", gap=6, backing=False)
    Vq = num(v["V-gam-req"])
    ax2.plot([Vq], [req], "o", ms=MS_POINT, color=INK, zorder=6)
    callout(ax2, (Vq, req), f"{v['gam-req']}° up to\n{v['V-gam-req']} m/s", at=(21.0, 2.9), fs=FS_SMALL,
            ha="center", gap=6, backing=False)
    assert float(np.min(c["roc"] - c["roc_s"])) > -1e-9, "the exact rate is never below the small-angle rate"
    assert float(np.max(c["roc"] / c["roc_s"] - 1.0)) < 0.025, "the small-angle error stays near 2 %: not drawn"
    close_to(float(np.interp(Vy, V, c["roc"])), ry, 0.01, "the drawn best rate of climb")
    close_to(float(np.interp(Vq, V, c["gam"])), req, 0.1, "the drawn angle crosses the requirement at V-gam-req")
    save_figure(fig, "p92-climb")


def turn_radius():
    """Top: the load factors that limit a sustained level turn against airspeed (stall margin,
    thrust, structure) and the one that governs. Bottom: the smallest sustained turn radius, from
    infinity at 1.2 V_s, with the tightest turn and the survey turn. An "other" chart (style.py):
    the limits take series_kw(i) and are named on the line; the governing load factor is a wide,
    light under-stroke beneath them, so both limits stay visible over their whole length. The
    thrust limit is drawn only where its lift coefficient stays below C_Lmax (from 23.0 m/s);
    below that speed the aircraft would stall first."""
    v = _printed()
    V, ncl, nt, n, R = _turn_curves()
    fig, (ax1, ax2) = data_axes(FIG_W, 6.2, nrows=2, sharex=True, grid=False)
    fig.subplots_adjust(left=0.10, right=0.975, bottom=0.085, top=0.98, hspace=0.10)
    for ax in (ax1, ax2):
        speed_axis(ax)
    ax1.set_xlabel("")
    ax1.set_ylim(0.4, 5.0)
    ax1.set_yticks(np.arange(1, 6, 1))
    ax1.set_ylabel("Load factor $n$")
    margin_fill(ax1, 0.4, 5.0, at=(6.6, 1.25))
    vis = nt <= (V / E.stall_speed()) ** 2                 # C_L below C_Lmax: the thrust limit means something
    assert V[vis].min() > num(v["V-nt-stall"]) - 0.3 and np.all(vis[V > num(v["V-nt-stall"]) + 0.3])
    # the governing load factor: a wide light band under the two limits
    ax1.plot(V, n, color=INK, alpha=0.16, lw=9.0, solid_capstyle="butt", zorder=3.4)
    ax1.plot([0.0, 35.0], [E.N_LIMIT] * 2, zorder=3.6, **LIMIT_KW)
    ax1.plot(V, ncl, zorder=5, **series_kw(1, linewidth=1.6))
    ax1.plot(V[vis], nt[vis], zorder=5, **series_kw(2, linewidth=1.6))
    text(ax1, (0.8, E.N_LIMIT), f"limit load factor, at most {v['n-lim']}", direction=90, dist=3, fs=FS_SMALL,
         color=STEEL, ha="left", backing=False)
    # each limit named where it runs alone; the band named beside its thrust-limited end
    text(ax1, (24.6, 4.45), "stall margin", fs=FS_SMALL, color=series_text(1), backing=False)
    text(ax1, (30.3, float(np.interp(30.3, V[vis], nt[vis]))), "thrust", direction=30, dist=8, fs=FS_SMALL,
         color=series_text(2), ha="left", backing=False)
    text(ax1, (30.6, 1.2), "sustained", fs=FS_SMALL, ha="right", backing=False)
    Vt, nt_, Rt = num(v["V-tight"]), num(v["n-tight"]), num(v["R-tight"])
    ax1.plot([Vt], [nt_], "o", ms=MS_POINT, color=INK, zorder=6)
    # the tightest turn, labeled from the free wedge below the crossing of the two limits
    callout(ax1, (Vt, nt_), f"tightest,\n$n$ = {v['n-tight-2']} < {v['n-lim']}", at=(26.4, 2.03), fs=FS_SMALL,
            ha="center", gap=9, backing=False)
    ax1.plot([E.V_TURN], [num(v["n-turn"])], "o", ms=MS_POINT, color=INK, zorder=6)
    text(ax1, (E.V_TURN, num(v["n-turn"])), f"survey turn,\n$n$ = {v['n-turn-2']}", direction=-45, dist=6,
         fs=FS_SMALL, ha="left", va="top", backing=False)
    # bottom: the smallest radius, from infinity at 1.2 V_s
    ax2.set_ylim(0.0, 100.0)
    ax2.set_yticks(np.arange(0, 101, 20))
    ax2.set_ylabel("Smallest turn radius, m")
    margin_fill(ax2, 0.0, 100.0, at=(6.6, 14.0))
    ok = np.isfinite(R)
    assert float(np.max(R[ok])) > 1000.0, "the radius comes down from infinity at 1.2 V_s"
    ax2.plot(V[ok], R[ok], zorder=4, **series_kw(0))
    ax2.plot([Vt], [Rt], "o", ms=MS_POINT, color=INK, zorder=6)
    text(ax2, (Vt, Rt), f"tightest, {v['R-tight']} m, $n$ = {v['n-tight-2']},\nat {v['V-tight']} m/s",
         direction=-90, dist=6, fs=FS_SMALL, backing=False)
    ax2.plot([E.V_TURN], [E.R_TURN], "o", ms=MS_POINT, color=INK, zorder=6)
    text(ax2, (E.V_TURN, E.R_TURN), f"survey turn, {v['R-turn']} m", direction=45, dist=8, fs=FS_SMALL,
         ha="left", backing=False)
    close_to(float(np.interp(E.V_TURN, V, R)), num(v["R-min-16"]), 0.3, "the drawn smallest radius at 16 m/s")
    assert num(v["R-turn"]) > float(np.interp(E.V_TURN, V, R)), "the survey turn is wider than the smallest"
    save_figure(fig, "p92-turn-radius")


def make_all():
    takeoff_history()
    ground_lift()
    takeoff_cases()
    climb_chart()
    turn_radius()


# ===================================================================== printed values
def values():
    """Every number page 9.2 prints."""
    v = _printed()
    for k, val in v.items():
        record(TAG, k, val)
    if os.environ.get("TABLES"):
        for k, val in v.items():
            print(f"{k:16s} {val}")

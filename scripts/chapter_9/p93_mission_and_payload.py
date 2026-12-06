"""Figures and values of 9.3 Mission and payload (notes/chapter-9/mission-and-payload.md).

Four figures: the survey mission of page 3.2 flown segment by segment, as height, battery power
and state of charge against time; the same mission in calm air and in the 8 m/s wind of the
wind requirement of page 1.3; the change in the energy of each segment from page 6.3 to this
page; and the seven limits of the payload sweep in six panels (the survey lines in calm air and
in the wind share one). The numbers are the performance model of chapter_9/example.py, at the
weight and center of gravity with the camera of the weight build-up of page 8.6.

A payload or a wind printed as the limit of a requirement is rounded down (fmt_floor), so that
the printed value still meets the requirement.
"""
import json
import math
import os
from functools import lru_cache
from pathlib import Path

import matplotlib.colors as _mcolors
import numpy as np

from chapter_9.style import *
from chapter_9 import example as X
from chapter_9.example import num
from chapter_8 import example as E8
from chapter_5 import example as E5
from chapter_3 import example as C3

TAG = "p93"
MINUS = "−"                    # the minus sign of numbers printed outside math (tables, prose)
_HERE = Path(__file__).resolve().parent
_C3ALL = json.loads((_HERE.parent / "chapter_3" / "values.json").read_text(encoding="utf-8"))
C3V, C3M = _C3ALL["takeoff-weight"], _C3ALL["mission-energy"]
C6V = json.loads((_HERE.parent / "chapter_6" / "values.json").read_text(encoding="utf-8"))["matching"]
C7V = json.loads((_HERE.parent / "chapter_7" / "values.json").read_text(encoding="utf-8"))["power-and-wiring"]

# The segments of the mission, grouped as the tables of Chapter 3 and page 6.3 group them
GROUPS = (("Warm-up", "warmup"), ("Ground roll", "takeoff"), ("Climb", "climb"), ("Cruise out and back", "cruise"),
          ("Survey lines", "survey"), ("Turns", "turn"), ("Descent to landing", None))
PAYLOADS = tuple(round(0.1 * k, 1) for k in range(14))           # kg, the sweep: 0 to 1.3 kg in 0.1 kg steps


def fmt_floor(x, nd):
    """x rounded down to nd decimals: a limit printed for a requirement never rounds across it."""
    k = 10 ** nd
    return fmt_dec(math.floor(x * k + 1e-9) / k, nd)


def group_of(name):
    for label, key in GROUPS:
        if name == label or (key == "cruise" and name.startswith("Cruise")) \
                or (key == "survey" and name.startswith("Line")) or (key == "turn" and name.startswith("Turn")) \
                or (key is None and name in ("Descent", "Circuit", "Final glide")):
            return label
    raise KeyError(name)


def split(Pc, Vb=X.V_NOM):
    """Battery power Pc (at the cells) split into the speed controller input, the avionics and the
    heat in the pack, for the voltage Vb at the speed controller: Pc = Vb I_B + I_B^2 R_pack."""
    R = X.R_PACK
    IB = (-Vb + math.sqrt(Vb * Vb + 4.0 * R * Pc)) / (2.0 * R)
    PB = Vb * IB - X.P_AVIONICS
    assert PB > -1e-9, "the speed controller draws no negative power"
    close_to(X.cells_power(max(PB, 0.0), Vb), Pc, 1e-9, "the split adds back up to the battery power")
    return max(PB, 0.0), R * IB * IB, IB


@lru_cache(None)
def mission(wind=0.0):
    return X.mission(X.W, wind)


@lru_cache(None)
def grouped(wind=0.0):
    """Time, energy at the cells, energy at the speed controller, avionics energy and heat of each
    group of segments (Wh, s)."""
    out = {label: dict(t=0.0, E=0.0, E_esc=0.0, E_av=0.0, E_heat=0.0) for label, _ in GROUPS}
    for s in mission(wind)["segs"]:
        g = out[group_of(s["name"])]
        PB, H, _ = split(s["Pc"])
        g["t"] += s["t"]
        g["E"] += s["E"]
        g["E_esc"] += PB * s["t"] / 3600.0
        g["E_av"] += X.P_AVIONICS * s["t"] / 3600.0
        g["E_heat"] += H * s["t"] / 3600.0
    for g in out.values():
        close_to(g["E_esc"] + g["E_av"] + g["E_heat"], g["E"], 1e-9, "the three parts add up to the energy")
    close_to(sum(g["E"] for g in out.values()), mission(wind)["E"], 1e-9, "the groups add up to the mission")
    return out


def soc_after(name, wind=0.0):
    """State of charge (share of the stored energy) at the end of the segment `name`."""
    E = 0.0
    for s in mission(wind)["segs"]:
        E += s["E"]
        if s["name"] == name:
            return 1.0 - E / X.E_PACK
    raise KeyError(name)


def lines_possible(m, wind=0.0):
    """Survey lines the usable energy allows: the ten lines of the mission, and the energy left spent
    on more lines and turns, each line at the mean of its upwind and downwind times (the wind blows
    along the lines). The count of example.mission(), asserted equal in _printed()."""
    t_line = 0.5 * (X.LINE / (X.V_TURN - wind) + X.LINE / (X.V_TURN + wind))
    pair = (t_line * m["line_Pc"] + m["t_turn"] * m["turn_Pc"]) / 3600.0
    return X.N_LINES + m["left"] / pair


@lru_cache(None)
def max_wind():
    """The highest wind in which the ten survey lines can be flown on the usable energy (m/s)."""
    lo, hi = X.HEADWIND, X.V_TURN - 0.1
    ok = lambda w: (lambda m: m is not None and m["left"] >= 0.0)(X.mission(X.W, w))      # noqa: E731
    assert ok(lo) and not ok(hi)
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    return 0.5 * (lo + hi)


def gamma_nominal(m_payload):
    """Climb angle (deg) at 1.2 V_s at full throttle on a nominal pack, the pack state of the ground
    roll: the angle of example.payload_point(), asserted equal in sweep()."""
    w = (X.M_EMPTY + m_payload) * X.G
    c = X.climb_at(X.K_SPEED * X.stall_speed(w), w, "nominal")
    return None if c is None else c["gamma"]


@lru_cache(None)
def climb_limit():
    """The payload (kg) at which the climb angle at 1.2 V_s on a nominal pack falls to the 6 deg."""
    f = lambda p: (lambda g: -1.0 if g is None else g - X.GAMMA_REQ)(gamma_nominal(p))      # noqa: E731
    lo, hi = 0.0, 8.0
    assert f(lo) > 0.0 > f(hi)
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) > 0.0 else (lo, mid)
    return 0.5 * (lo + hi)


@lru_cache(None)
def payload_limits():
    """The payload at each limit: example.payload_limits(), whose climb limit is on a nominal pack
    and whose wind limit is the payload at which the mission in the 8 m/s wind leaves no usable
    energy, the ten survey lines and no more."""
    lim = dict(X.payload_limits())
    assert abs(lim["climb"] - climb_limit()) < 1e-6, "the climb limit of example.py is on a nominal pack"
    assert abs(lim["takeoff"] - roll_limit("nominal")) < 1e-6, "the roll limit of example.py is on a nominal pack"
    mw = X.mission((X.M_EMPTY + lim["wind"]) * X.G, X.HEADWIND)
    assert abs(mw["left"]) < 1e-6 and abs(lines_possible(mw, X.HEADWIND) - X.N_LINES) < 1e-6, \
        "the wind limit: the ten lines in the wind on the usable energy, none left"
    return lim


@lru_cache(None)
def roll_limit(pack):
    """The payload (kg) at which the ground roll on the battery state `pack` reaches the 30 m."""
    def f(p):
        r = X.takeoff((X.M_EMPTY + p) * X.G, pack=pack)
        return -1.0 if r is None else X.S_TO_REQ - r["s"]
    lo, hi = 0.0, 4.0
    assert f(lo) > 0.0 > f(hi)
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) > 0.0 else (lo, mid)
    return 0.5 * (lo + hi)


@lru_cache(None)
def sweep():
    """Every weight-dependent result at each payload of PAYLOADS, the center of gravity held."""
    rows = []
    for p in PAYLOADS:
        pt = X.payload_point(p)
        w = pt["w"]
        c = X.climb(w)
        assert abs(pt["gamma"] - gamma_nominal(p)) < 1e-9, "example.payload_point() climbs on a nominal pack"
        g_ref = X.climb_at(X.K_SPEED * X.stall_speed(w), w)["gamma"]          # 14.8 V held, as page 9.2
        mw = X.mission(w, X.HEADWIND)                                         # the survey in the 8 m/s wind
        pt.update(roc=c["y"]["roc"], t_climb=c["t"], gamma_ref=g_ref, gamma=gamma_nominal(p),
                  lines_w=lines_possible(mw, X.HEADWIND), left_w=mw["left"])
        rows.append(pt)
    return rows


FULL_THROTTLE = ("Warm-up", "Ground roll", "Climb")


def burst_power():
    """Mean battery power (W) of the full-throttle part of the mission: the warm-up, the ground roll
    and the climb. Their powers differ by less than 1%, a step of a few watts that the time history
    draws as one step at this mean."""
    ss = [s for s in mission()["segs"] if s["name"] in FULL_THROTTLE]
    P = [s["Pc"] for s in ss]
    mean = sum(s["E"] for s in ss) * 3600.0 / sum(s["t"] for s in ss)
    assert (max(P) - min(P)) / mean < 0.01, "one step at the scale of the chart"
    return mean


def cg_at(m_payload):
    """Center of gravity (fraction of the MAC) with the payload m_payload at the camera station."""
    mp = E8.mass_properties()
    L = mp["Loaded"]
    cam = [r for r in mp["rows"] if r["group"] == "payload"]
    assert len(cam) == 1
    dm = m_payload - cam[0]["m"] / 1000.0
    x = (L["M"] * L["cg"][0] + dm * cam[0]["pos"][0]) / (L["M"] + dm)
    return (x - E8.X_LEMAC) / E8.MAC, cam[0]["pos"][0], L["cg"][0]


@lru_cache(None)
def _printed():
    v = {}
    m = mission()
    segs = {s["name"]: s for s in m["segs"]}
    # ---- the aircraft and the battery
    v["M"] = fmt_dec(X.M, 3)
    v["M-empty"] = fmt_dec(X.M_EMPTY, 3)
    v["cam"] = fmt_dec(X.M_PAYLOAD, 2)
    v["E-pack"] = fmt_dec(X.E_PACK, 2)
    v["E-usable"] = fmt_dec(X.E_USABLE, 2)
    close_to(num(v["E-usable"]), num(C6V["E-usable"]), 1e-9, "the usable energy of page 6.3")
    v["eta-use"], v["eta-temp"] = fmt_dec(X.ETA_USE, 2), fmt_dec(X.ETA_TEMP, 2)
    v["P-av"] = fmt_dec(X.P_AVIONICS, 1)
    assert v["P-av"] == C7V["P-avg"]
    v["R-pack"] = fmt_dec(X.R_PACK, 3)
    v["V-nom"] = fmt_dec(X.V_NOM, 1)
    v["N-wu"] = str(X.N_WU)
    v["h"] = fmt_dec(X.H_SURVEY, 0)
    v["d-tr"] = fmt_dec(X.D_TRANSIT, 0)
    v["n-lines"] = str(X.N_LINES)
    v["n-turns"] = str(X.N_LINES - 1)
    v["line"] = fmt_dec(X.LINE, 0)
    v["R-turn"] = fmt_dec(X.R_TURN, 0)
    v["V-turn"] = fmt_dec(X.V_TURN, 0)
    v["V-cr"] = fmt_dec(X.V_CR, 0)
    v["h-circ"] = fmt_dec(X.H_CIRCUIT, 0)
    v["L-circ"] = fmt_dec(X.APPROACH_LENGTH, 0)
    v["k-app"] = fmt_dec(X.K_APP, 1)
    v["Vs"] = fmt_dec(X.stall_speed(), 2)
    v["V-app"] = fmt_dec(m["V_app"], 2)
    close_to(num(v["k-app"]) * num(v["Vs"]), m["V_app"], 0.006, "the approach speed from the printed operands")
    # ---- the mission, segment by segment
    roll = X.takeoff()
    cl = X.climb()
    v["t-roll"] = fmt_dec(roll["t"], 3)
    v["t-roll2"] = fmt_dec(roll["t"], 2)
    v["V-lo"] = fmt_dec(roll["V_lo"], 2)
    v["s-roll"] = fmt_dec(roll["s"], 1)
    v["Vy"] = fmt_dec(cl["Vy"], 2)
    v["gamma-y"] = fmt_dec(cl["y"]["gamma"], 1)
    v["roc"] = fmt_dec(cl["y"]["roc"], 2)
    v["t-climb"] = fmt_dec(cl["t"], 2)
    v["n-turn"] = fmt_dec(X.turn()["n"], 3)
    v["V-bg"] = fmt_dec(m["V_bg"], 2)
    v["LD"] = fmt_dec(m["ld"], 2)
    sink = num(v["V-bg"]) / math.sqrt(1.0 + num(v["LD"]) ** 2)           # the page's chain
    v["sink"] = fmt_dec(sink, 3)
    close_to(sink, m["sink"], 6e-4, "the sink rate from the printed operands")
    v["dh-desc"] = fmt_dec(X.H_SURVEY - X.H_CIRCUIT, 0)
    v["t-desc"] = fmt_dec(num(v["dh-desc"]) / num(v["sink"]), 1)
    close_to(num(v["t-desc"]), segs["Descent"]["t"], 0.06, "the descent time")
    v["ld-app"] = fmt_dec(m["ld_app"], 2)
    # one survey line and one turn, worked
    ln, tn = segs["Line 1"], segs["Turn 1"]
    v["t-line"] = fmt_dec(X.LINE / X.V_TURN, 2)
    v["Pc-line"] = fmt_dec(ln["Pc"], 2)
    v["E-line"] = fmt_dec(num(v["Pc-line"]) * num(v["t-line"]) / 3600.0, 3)
    close_to(num(v["E-line"]), ln["E"], 6e-4, "the energy of one line")
    PB, H, IB = split(ln["Pc"])
    v["PB-line"] = fmt_dec(PB, 2)
    v["IB-line"] = fmt_dec((num(v["PB-line"]) + num(v["P-av"])) / num(v["V-nom"]), 3)
    v["H-line"] = fmt_dec(num(v["IB-line"]) ** 2 * num(v["R-pack"]), 3)
    close_to(num(v["PB-line"]) + num(v["P-av"]) + num(v["H-line"]), num(v["Pc-line"]), 0.006, "the cells power chain")
    v["t-turn"] = fmt_dec(math.pi * X.R_TURN / X.V_TURN, 3)
    v["Pc-turn"] = fmt_dec(tn["Pc"], 2)
    v["E-turn"] = fmt_dec(num(v["Pc-turn"]) * num(v["t-turn"]) / 3600.0, 4)
    close_to(num(v["E-turn"]), tn["E"], 6e-5, "the energy of one turn")
    v["turn-up"] = fmt_dec(100.0 * (num(v["Pc-turn"]) / num(v["Pc-line"]) - 1.0), 0)
    # the segment table: one row per group of segments
    v["t-wu"] = fmt_dec(X.T_WU, 1)
    v["t-to3"] = C3M["T-to"]
    close_to(X.N_WU * num(v["t-to3"]), num(v["t-wu"]), 0.006, "page 3.2: ten takeoffs of 4.17 s")
    v["Pc-static"] = fmt_dec(m["static_Pc"], 1)
    close_to(segs["Warm-up"]["Pc"], m["static_Pc"], 1e-12, "the warm-up runs at the static power")
    v["PB-static"] = fmt_dec(split(m["static_Pc"])[0], 1)
    v["PB-static6"] = C6V["E-warmup-PB"]
    rows = [("Warm-up", "0", "full throttle, at rest", [segs["Warm-up"]]),
            ("Ground roll", f"0 to {v['V-lo']}", "full throttle", [segs["Ground roll"]]),
            (f"Climb to {v['h']} m", v["Vy"], "full throttle", [segs["Climb"]]),
            (f"Cruise out, {v['d-tr']} m", v["V-cr"], "thrust equals drag", [segs["Cruise out"]]),
            (f"Survey lines, {v['n-lines']} of {v['line']} m", v["V-turn"], "thrust equals drag",
             [s for s in m["segs"] if s["name"].startswith("Line")]),
            (f"Turns, {v['n-turns']} half turns of {v['R-turn']} m", v["V-turn"],
             f"thrust equals drag at $n$ = {v['n-turn']}", [s for s in m["segs"] if s["name"].startswith("Turn")]),
            (f"Cruise back, {v['d-tr']} m", v["V-cr"], "thrust equals drag", [segs["Cruise back"]]),
            (f"Descent to {v['h-circ']} m", v["V-bg"], "throttle closed", [segs["Descent"]]),
            (f"Circuit, {v['L-circ']} m", v["V-app"], "thrust equals drag", [segs["Circuit"]]),
            ("Final glide", v["V-app"], "throttle closed", [segs["Final glide"]])]
    for i, (name, V, rule, ss) in enumerate(rows):
        t = sum(s["t"] for s in ss)
        E = sum(s["E"] for s in ss)
        Ps = sorted({round(s["Pc"], 6) for s in ss})
        assert len(Ps) == 1, "one battery power in each row"
        v[f"seg{i}"] = f"| {name} | {V} | {rule} | {fmt(t, 3)} | {fmt_dec(Ps[0], 1)} | {fmt_dec(E, 2)} |"
    assert sum(len(r[3]) for r in rows) == len(m["segs"]), "every segment is in the table"
    v["E-mis"] = fmt_dec(m["E"], 2)
    # the ground segments and the climb: energy from the printed rows, and their share
    eg = [fmt_dec(segs[k]["E"], 2) for k in ("Warm-up", "Ground roll", "Climb")]
    v["E-wu"], v["E-roll"], v["E-climb"] = eg
    v["E-ground"] = fmt_dec(sum(num(e) for e in eg), 2)
    v["share-ground"] = fmt_dec(100.0 * num(v["E-ground"]) / num(v["E-mis"]), 0)
    v["T-mis-s"] = fmt_dec(m["T"], 1)
    v["T-mis"] = fmt_dec(m["T"] / 60.0, 1)
    v["E-left"] = fmt_dec(num(v["E-usable"]) - num(v["E-mis"]), 2)
    close_to(num(v["E-left"]), m["left"], 0.006, "the energy left")
    # ---- the state of charge
    v["soc-lines"] = fmt_dec(100.0 * soc_after("Line 10"), 1)
    v["soc-end"] = fmt_dec(100.0 * (1.0 - num(v["E-mis"]) / num(v["E-pack"])), 1)
    close_to(num(v["soc-end"]), 100.0 * soc_after("Final glide"), 0.06, "the state of charge at the end")
    v["soc-floor"] = fmt_dec(100.0 * (1.0 - num(v["eta-use"]) * num(v["eta-temp"])), 0)
    # the same state on the usable energy: 100% at the start, 0 at the floor
    v["soc-use-end"] = fmt_dec(100.0 * num(v["E-left"]) / num(v["E-usable"]), 1)
    close_to(num(v["soc-use-end"]), 100.0 * (num(v["soc-end"]) - num(v["soc-floor"])) / (100.0 - num(v["soc-floor"])),
             0.1, "the two definitions describe one state")
    # ---- the energy left: lines possible, the battery mass it is worth
    v["pair-E"] = fmt_dec(num(v["E-line"]) + num(v["E-turn"]), 3)
    close_to(num(v["pair-E"]), m["pair_E"], 6e-4, "a line and a turn")
    lp = num(v["n-lines"]) + num(v["E-left"]) / num(v["pair-E"])
    v["lines-pos"] = fmt_dec(lp, 2)
    close_to(lp, m["lines_possible"], 0.01, "the survey lines possible")
    v["lines-whole"] = str(int(math.floor(m["lines_possible"])))
    v["m-pack"] = fmt_dec(1000.0 * X.E_PACK / X.E_SPECIFIC, 0)
    assert v["m-pack"] == fmt_dec(1000.0 * num(C6V["E-pack"]) / C3.SIZ["e_B"], 0)
    v["e-B"] = fmt_dec(X.E_SPECIFIC, 0)
    v["m-left"] = fmt_dec(num(v["E-left"]) / num(v["E-usable"]) * num(v["m-pack"]), 0)
    # ---- energy by segment: Chapter 3, page 6.3, this page (at the speed controller, avionics and heat apart)
    G = grouped()
    keys = dict(warmup="Warm-up", takeoff="Ground roll", climb="Climb", cruise="Cruise out and back",
                survey="Survey lines", turn="Turns")
    for k, label in keys.items():
        v[f"E3-{k}"] = C3V[f"E-{k}"]
        v[f"E6-{k}"] = C6V[f"E-{k}"]
        v[f"E9-{k}"] = fmt_dec(G[label]["E_esc"], 2)
    v["E9-land"] = fmt_dec(G["Descent to landing"]["E_esc"], 2)
    v["E9-av"] = fmt_dec(sum(g["E_av"] for g in G.values()), 2)
    v["E9-heat"] = fmt_dec(sum(g["E_heat"] for g in G.values()), 2)
    v["E6-heat"] = C6V["E-heat"]
    v["E3-mis"], v["E6-mis"] = C3V["E-flight"], C6V["E-mission"]
    v["av-chain-t"] = fmt_dec(m["T"], 1)
    close_to(num(v["P-av"]) * num(v["av-chain-t"]) / 3600.0, num(v["E9-av"]), 0.006, "the avionics energy")
    # page 7.3 estimated the avionics energy over the airborne time of Chapter 3; page 6.3 did not carry it
    v["E7-av"], v["t7-air"] = C7V["E-avionics"], C7V["T-air"]
    assert num(v["E7-av"]) < num(v["E9-av"]), "the whole flight, ground time included, draws more"
    v["t-roll3"] = C6V["E-takeoff-t"]
    v["t-climb3"] = C6V["E-climb-t"]
    v["t-wu3"] = C6V["E-warmup-t"]
    v["dE-36"] = fmt_dec(num(v["E3-mis"]) - num(v["E-mis"]), 2)
    v["dE-96"] = fmt_dec(num(v["E-mis"]) - num(v["E6-mis"]), 2)
    assert num(v["dE-96"]) > 0.0, "this page needs more energy than page 6.3"
    assert v["E9-warmup"] == v["E6-warmup"], "the warm-up: the same time at the same static power as page 6.3"
    # what the shorter roll and the faster climb save against page 6.3, what the new rows and the heat add
    v["dE-save"] = fmt_dec(sum(num(v[f"E6-{k}"]) - num(v[f"E9-{k}"]) for k in ("takeoff", "climb")), 2)
    v["dE-add"] = fmt_dec(num(v["E9-land"]) + num(v["E9-av"]), 2)
    v["dE-heat"] = fmt_dec(num(v["E9-heat"]) - num(v["E6-heat"]), 2)
    for k in ("warmup", "takeoff", "climb", "cruise", "survey", "turn", "land", "av", "heat"):
        e6 = num(v[f"E6-{k}"]) if f"E6-{k}" in v else 0.0
        v[f"d-{k}"] = fmt_dec(abs(num(v[f"E9-{k}"]) - e6), 2)          # the bars of the figure, for its alt text
    v["V-lo-ch2"] = fmt_dec(X.K_SPEED * X.V_S_REQ, 1)
    rest = sum(num(v[f"E9-{k}"]) - num(v[f"E6-{k}"]) for k in ("cruise", "survey", "turn"))
    assert -0.06 < rest <= 0.0, "cruise, survey and turns agree with page 6.3 within a few hundredths"
    close_to(-num(v["dE-save"]) + num(v["dE-add"]) + num(v["dE-heat"]) + rest, num(v["dE-96"]), 0.011,
             "the parts add up to the change of the total, to the rounding of the table")
    v["PE"] = fmt_dec(X.W * X.H_SURVEY / 3600.0, 2)          # Wh, the potential energy of the climb
    v["W"] = fmt_dec(X.W, 2)
    close_to(num(v["W"]) * num(v["h"]) / 3600.0, num(v["PE"]), 0.006, "the potential energy chain")
    # ---- the full-throttle burst
    v["burst"] = fmt_dec(num(v["t-wu"]) + num(v["t-roll2"]) + num(v["t-climb"]), 1)
    close_to(num(v["burst"]), m["burst"], 0.06, "the burst")
    _, _, IBr = split(segs["Ground roll"]["Pc"])
    _, _, IBc = split(segs["Climb"]["Pc"])
    v["IB-roll"] = fmt_dec(IBr, 1)
    v["IB-climb"] = fmt_dec(IBc, 1)
    v["lead-cont"], v["lead-burst"], v["t-full7"] = C7V["lead-cont"], C7V["lead-burst"], C7V["t-full"]
    assert min(IBr, IBc) > num(v["lead-cont"]) and max(IBr, IBc) < 2 * num(v["lead-cont"]), "full throttle: a burst"
    assert m["burst"] < X.BURST_S == float(C7V["lead-burst"]), "inside the minute of page 7.3"
    v["t-burst-lim"] = fmt_dec(X.BURST_S, 0)
    v["burst-left"] = fmt_dec(X.BURST_S - num(v["burst"]), 1)
    assert num(v["burst-left"]) < 1.0, "no usable margin: said so on the page, nothing tuned"
    # the climb that fits inside the minute after the warm-up and the roll, and after the roll alone
    h_max = (X.BURST_S - num(v["t-wu"]) - num(v["t-roll2"])) * num(v["roc"])
    v["h-burst"] = fmt_dec(h_max, 0)
    close_to(h_max, (X.BURST_S - X.T_WU - roll["t"]) * cl["y"]["roc"], 0.6, "the height inside the minute")
    assert h_max > X.H_SURVEY
    v["burst-air"] = fmt_dec(num(v["t-roll2"]) + num(v["t-climb"]), 1)
    h_air = (X.BURST_S - num(v["t-roll2"])) * num(v["roc"])
    v["h-burst-air"] = fmt_dec(h_air, 0)
    close_to(h_air, (X.BURST_S - roll["t"]) * cl["y"]["roc"], 0.6, "the height with a pause before the takeoff")
    # ---- the mission in wind
    mw = mission(X.HEADWIND)
    v["wind"] = fmt_dec(X.HEADWIND, 0)
    v["E-wind"] = fmt_dec(mw["E"], 2)
    v["T-wind"] = fmt_dec(mw["T"] / 60.0, 1)
    v["left-wind"] = fmt_dec(num(v["E-usable"]) - num(v["E-wind"]), 2)
    close_to(num(v["left-wind"]), mw["left"], 0.006, "the energy left in wind")
    close_to(lines_possible(m), m["lines_possible"], 1e-12, "in calm air the two counts agree")
    v["t-line-wind"] = fmt_dec(0.5 * (X.LINE / (X.V_TURN - X.HEADWIND) + X.LINE / (X.V_TURN + X.HEADWIND)), 2)
    v["E-line-wind"] = fmt_dec(num(v["t-line-wind"]) * num(v["Pc-line"]) / 3600.0, 3)
    v["pair-E-wind"] = fmt_dec(num(v["E-line-wind"]) + num(v["E-turn"]), 3)
    lw = num(v["n-lines"]) + num(v["left-wind"]) / num(v["pair-E-wind"])
    close_to(lw, lines_possible(mw, X.HEADWIND), 0.01, "the lines possible in wind from the printed operands")
    close_to(lines_possible(mw, X.HEADWIND), mw["lines_possible"], 1e-12, "the count of example.mission() in wind")
    v["lines-wind"] = fmt_dec(lw, 2)
    v["soc-wind"] = fmt_dec(100.0 * (1.0 - num(v["E-wind"]) / num(v["E-pack"])), 1)
    v["soc-use-wind"] = fmt_dec(100.0 * num(v["left-wind"]) / num(v["E-usable"]), 1)
    v["gs-up"] = fmt_dec(X.V_TURN - X.HEADWIND, 0)
    v["gs-dn"] = fmt_dec(X.V_TURN + X.HEADWIND, 0)
    v["t-up"] = fmt_dec(X.LINE / (X.V_TURN - X.HEADWIND), 2)
    v["t-dn"] = fmt_dec(X.LINE / (X.V_TURN + X.HEADWIND), 2)
    v["t-pair-wind"] = fmt_dec(num(v["t-up"]) + num(v["t-dn"]), 2)
    v["t-pair"] = fmt_dec(2.0 * X.LINE / X.V_TURN, 2)
    v["spent-wind"] = fmt_dec(num(v["E-wind"]) - num(v["E-mis"]), 2)
    v["V-wind-max"] = fmt_floor(max_wind(), 2)             # rounded down: never past the computed highest wind
    assert num(v["V-wind-max"]) <= max_wind()
    v["V-wind-target"] = fmt_dec(X.COMPLIANCE[4][3], 0)
    assert X.HEADWIND <= max_wind() < X.COMPLIANCE[4][3], "meets the wind threshold, not the target"
    # the transit in the 8 m/s wind of the requirement: at 24 m/s, at the calm-air best-range speed of
    # page 9.1 both ways, and at the best speed of each leg (the tangent from +w out, from -w back)
    o = X.optima()
    w8, Dtr = X.HEADWIND, X.D_TRANSIT
    v["V-rng"] = fmt_dec(o["rng_bat"], 2)
    v["V-rng-wind"] = fmt_dec(o["rng_wind"], 2)
    Pcl = lambda V: X.level(V)["Pc"]                                                 # noqa: E731
    Vfloor = X.K_SPEED * X.stall_speed()
    V_back = X._golden(lambda V: Pcl(V) / (V + w8), Vfloor, 25.0)                  # with the wind
    V_out = X._golden(lambda V: Pcl(V) / (V - w8), Vfloor, 30.0)                   # into the wind
    close_to(V_out, o["rng_wind"], 1e-3, "into the wind: the best-range speed of page 9.1")
    assert V_back > Vfloor + 0.05, "with the wind the tangent point is above the stall margin"
    t24 = Dtr / (X.V_CR - w8) + Dtr / (X.V_CR + w8)
    trs = {"24": (t24, t24 * m["cruise_Pc"] / 3600.0),
           "rng": (Dtr / (o["rng_bat"] - w8) + Dtr / (o["rng_bat"] + w8),
                   (Dtr / (o["rng_bat"] - w8) + Dtr / (o["rng_bat"] + w8)) * Pcl(o["rng_bat"]) / 3600.0),
           "best": (Dtr / (V_out - w8) + Dtr / (V_back + w8),
                    (Dtr / (V_out - w8) * Pcl(V_out) + Dtr / (V_back + w8) * Pcl(V_back)) / 3600.0)}
    close_to(trs["24"][1], sum(s["E"] for s in mw["segs"] if s["name"].startswith("Cruise")), 1e-9,
             "the transit of the wind mission")
    v["V-back"] = fmt_dec(V_back, 2)
    v["V-lo-tr"] = fmt_dec(Vfloor, 2)
    for k, (t_, E_) in trs.items():
        v[f"t-tr-{k}"], v[f"E-tr-{k}"] = fmt_dec(t_, 1), fmt_dec(E_, 2)
    for k in ("rng", "best"):
        v[f"dE-tr-{k}"] = fmt_dec(num(v["E-tr-24"]) - num(v[f"E-tr-{k}"]), 2)
        assert num(v[f"dE-tr-{k}"]) > num(v["left-wind"]), "the slower transit saves more than the wind leaves"
    close_to(num(v["dE-tr-best"]), trs["24"][1] - trs["best"][1], 0.006, "the saving at the best speeds")
    v["lines-tr"] = fmt_dec(num(v["dE-tr-best"]) / num(v["pair-E-wind"]), 2)
    assert num(v["lines-tr"]) < 1.0
    # ---- the payload sweep
    lim = payload_limits()
    # a limit printed for a requirement never rounds across it: every payload limit is rounded down
    for k in ("wind", "takeoff", "stall", "mass", "turn"):
        v[f"p-{k}"] = fmt_floor(lim[k], 3)
    v["p-lines"] = fmt_floor(lim["lines"], 2)
    v["p-climb"] = fmt_floor(lim["climb"], 1)
    lim = dict(lim)
    assert min(lim, key=lim.get) == "wind", "the survey in the wind of the requirement sets the payload"
    assert sorted(lim, key=lim.get) == ["wind", "takeoff", "stall", "mass", "turn", "lines", "climb"]
    v["p-margin"] = fmt_dec(num(v["p-wind"]) - num(v["cam"]), 3)
    v["p-next"] = fmt_dec(num(v["p-takeoff"]) - num(v["p-wind"]), 3)
    v["p-next2"] = fmt_dec(num(v["p-stall"]) - num(v["p-takeoff"]), 3)
    v["p-spread"] = fmt_dec(num(v["p-mass"]) - num(v["p-wind"]), 3)          # four limits within this
    v["e-comp"] = fmt_dec(E5.N("e"), 3)                                         # the wind limit rests on it
    # the roll limit on the other battery states: there the stall speed limit comes second
    v["p-takeoff-ref"], v["p-takeoff-full"] = fmt_floor(roll_limit("ref"), 2), fmt_floor(roll_limit("full"), 2)
    assert lim["wind"] < lim["takeoff"] < lim["stall"] < roll_limit("ref") < roll_limit("full"), \
        "on the other battery states the stall speed comes second"
    # the stall speed and mass limits, solved directly from the printed operands; four decimals, so
    # that the payload rounded down from the printed chain is the payload rounded down from the model
    v["M-empty4"] = fmt_dec(X.M_EMPTY, 4)
    v["rho"] = fmt_dec(X.RHO0, 3)
    v["S"] = fmt_dec(X.S, 3)
    v["CLmax"] = fmt_dec(X.CLMAX, 1)
    v["Vs-req"] = fmt_dec(X.V_S_REQ, 0)
    v["g"] = fmt_dec(X.G, 2)
    m_lim = num(v["rho"]) * num(v["S"]) * num(v["CLmax"]) * num(v["Vs-req"]) ** 2 / (2 * num(v["g"]))
    v["m-stall"] = fmt_dec(m_lim, 4)
    v["p-stall4"] = fmt_dec(num(v["m-stall"]) - num(v["M-empty4"]), 4)
    close_to(num(v["p-stall4"]), lim["stall"], 2e-4, "the stall limit from the printed operands")
    assert fmt_floor(num(v["p-stall4"]), 3) == v["p-stall"]
    v["m-max"] = fmt_dec(X.COMPLIANCE[3][2], 1)
    v["p-mass4"] = fmt_dec(num(v["m-max"]) - num(v["M-empty4"]), 4)
    close_to(num(v["p-mass4"]), lim["mass"], 1e-4, "the mass limit")
    assert fmt_floor(num(v["p-mass4"]), 3) == v["p-mass"]
    v["CL-lim"] = fmt_dec(X.CL_LIMIT, 3)
    v["s-req"] = fmt_dec(X.S_TO_REQ, 0)
    v["gamma-req"] = fmt_dec(X.GAMMA_REQ, 0)
    # the two limits beyond the sweep, found by bisection; the climb limit lies far past the mass limit
    assert lim["lines"] > PAYLOADS[-1] and lim["climb"] > PAYLOADS[-1]
    v["m-climb-lim"] = fmt_dec(math.floor(X.M_EMPTY + lim["climb"]), 0)
    assert num(v["m-climb-lim"]) > X.COMPLIANCE[3][2], "past the mass limit"
    # the limits table, in the order the limits are reached
    rows = [("wind", f"Survey lines in the {v['wind']} m/s wind, at least {v['n-lines']}", v["p-wind"]),
            ("takeoff", f"Ground roll on a nominal pack, at most {v['s-req']} m", v["p-takeoff"]),
            ("stall", f"Stall speed, at most {v['Vs-req']} m/s", v["p-stall"]),
            ("mass", f"Mass ready for flight, at most {v['m-max']} kg", v["p-mass"]),
            ("turn", f"Lift coefficient in the survey turn, at most {v['CL-lim']}", v["p-turn"]),
            ("lines", f"Survey lines in calm air, at least {v['n-lines']}", v["p-lines"]),
            ("climb", f"Climb angle at 1.2 $V_s$ on a nominal pack, at least {v['gamma-req']}°", v["p-climb"])]
    assert [r[0] for r in rows] == sorted(lim, key=lim.get), "the table lists the limits in the order reached"
    for i, (k, req, p) in enumerate(rows):
        v[f"lim{i}"] = f"| {req} | {p} |"
    # results at the camera payload and at the maximum payload
    sw = sweep()
    at = {round(r["m_payload"], 1): r for r in sw}
    p0, pc = at[0.0], at[0.7]
    v["s-0"], v["s-cam"] = fmt_dec(p0["s"], 1), fmt_dec(pc["s"], 1)
    close_to(pc["s"], X.takeoff(pack="nominal")["s"], 1e-9, "the sweep at the camera is the aircraft with the camera")
    close_to(pc["lines_w"], mw["lines_possible"], 1e-9, "and in the wind")
    v["roc-0"], v["roc-cam"] = fmt_dec(p0["roc"], 2), fmt_dec(pc["roc"], 2)
    v["gamma-cam"] = fmt_dec(pc["gamma"], 1)
    v["gamma-cam-ref"] = fmt_dec(pc["gamma_ref"], 2)          # as page 9.2 prints it
    wlim = (X.M_EMPTY + lim["wind"]) * X.G
    clim = X.climb(wlim)
    v["roc-lim"] = fmt_dec(clim["y"]["roc"], 2)
    v["t-climb-lim"] = fmt_dec(num(v["h"]) / num(v["roc-lim"]), 1)           # the page's chain
    close_to(num(v["t-climb-lim"]), clim["t"], 0.06, "the climb time at the maximum payload")
    v["s-lim"] = fmt_dec(X.takeoff(wlim, pack="nominal")["s"], 2)   # two decimals: the one-decimal form matches a value the leak check holds
    v["n-sweep"] = str(len(PAYLOADS))
    v["p-sweep-max"] = fmt_dec(PAYLOADS[-1], 1)
    # the center of gravity the sweep holds fixed
    f_new, x_cam, x_cg = cg_at(lim["wind"])
    v["x-cam"] = fmt_dec(x_cam, 3)
    v["x-cg"] = fmt_dec(x_cg, 3)
    v["cg-L"] = fmt_dec(100.0 * X.XCG, 1)
    v["cg-shift"] = fmt_dec(100.0 * (X.XCG - f_new), 1)
    CLl = wlim / (0.5 * X.RHO0 * X.V_TURN ** 2 * X.S)
    dcd = 100.0 * (float(E5.cd_trim(CLl, f_new)) / float(E5.cd_trim(CLl, X.XCG)) - 1.0)
    assert 0.0 < dcd < 0.5, "forward: a little more trim drag"
    v["dcd"] = fmt_dec(dcd, 1)
    v["SM-lim"] = fmt_dec(E5.N("x_np") - f_new, 3)
    band = E5.GEO["SM_band"]
    assert band[0] <= E5.N("x_np") - f_new <= band[1], "still inside the band of Chapter 5"
    v["band-lo"], v["band-hi"] = fmt_dec(band[0], 2), fmt_dec(band[1], 2)
    # the ends of the curves of the payload figure, for its alt text
    for key, f, nd in (("s", lambda r: r["s"], 1), ("Vs", lambda r: r["Vs"], 2), ("m", lambda r: r["m"], 3),
                       ("CL", lambda r: r["CL_turn"], 3), ("lines", lambda r: r["lines"], 0),
                       ("lines-w", lambda r: r["lines_w"], 0), ("gamma", lambda r: r["gamma"], 0)):
        v[f"{key}-p0"], v[f"{key}-p13"] = fmt_dec(f(sw[0]), nd), fmt_dec(f(sw[-1]), nd)
    # the end of each part of the mission (min), for the alt text of the time history
    tt = _times()
    for key, seg in (("roll", "Ground roll"), ("climb", "Climb"), ("out", "Cruise out"), ("lines", "Line 10"),
                     ("back", "Cruise back"), ("desc", "Descent"), ("circ", "Circuit")):
        v[f"tm-{key}"] = fmt_dec(tt[seg][1] / 60.0, 2)
    # the full-throttle part of the time history, drawn as one step at its mean power
    v["Pc-burst"] = fmt_dec(burst_power(), 0)
    # the peak power and current do not depend on the weight (page 6.3)
    v["PB-peak"], v["P-max"] = C6V["PB-peak-full"], str(X.E6.MOTOR["P_max"])
    return v


# ================================================================================ figures
SEG_LABELS = (("climb", "Climb"), ("cruise out", "Cruise out"), ("survey lines and turns", "Line 5"),
              ("cruise back", "Cruise back"), ("descent to landing", "Circuit"))


def _times(wind=0.0):
    """Start and end time (s) of each segment."""
    t, out = 0.0, {}
    for s in mission(wind)["segs"]:
        out[s["name"]] = (t, t + s["t"])
        t += s["t"]
    return out


def mission_history():
    """Height, battery power and state of charge against time, calm air. A time history: its
    curves take series_kw(0) (style.py), the limit line LIMIT_KW."""
    v = _printed()
    h = X.history(X.W, 0.0, dt=0.25)
    t = h[:, 0] / 60.0
    tt = _times()
    fig, axs = data_axes(6.5, 7.2, nrows=3, sharex=True, grid=False)
    fig.subplots_adjust(left=0.13, right=0.975, bottom=0.075, top=0.985, hspace=0.16)
    T_end = mission()["T"] / 60.0
    for ax in axs:
        ax.set_xlim(0.0, 15.0)
    axs[-1].set_xticks(np.arange(0, 15, 2))
    axs[-1].set_xlabel("Time from the start of the warm-up, min")
    # ---- height
    ax = axs[0]
    hl = ax.plot(t, h[:, 1], zorder=4, **series_kw(0))[0]
    ax.set_ylim(0.0, 130.0)
    ax.set_yticks(np.arange(0, 121, 20))
    ax.set_ylabel("Height, m")
    for s, key in SEG_LABELS:
        a, b = tt[key]
        tm = 0.5 * (a + b) / 60.0
        if key == "Line 5":
            tm = 0.5 * (tt["Line 1"][0] + tt["Line 10"][1]) / 60.0
        if key == "Circuit":
            a, b = tt["Descent"]
            text(ax, (0.5 * (a + b) / 60.0, 0.5 * (X.H_SURVEY + X.H_CIRCUIT)), s, direction=180, dist=9, fs=FS_SMALL,
                 backing=False)
            continue
        if key == "Climb":
            text(ax, (0.5 * (a + b) / 60.0, 0.5 * X.H_SURVEY), s, direction=0, dist=9, fs=FS_SMALL, backing=False)
            continue
        text(ax, (tm, X.H_SURVEY), s, direction=90, dist=5, fs=FS_SMALL, backing=False)
    # ---- battery power: one curve, solid; the full-throttle part as one step at its mean power
    ax = axs[1]
    t_burst = tt["Climb"][1]
    P = np.where(h[:, 0] <= t_burst + 1e-9, burst_power(), h[:, 2])
    pl = ax.plot(t, P, zorder=4, **series_kw(0))[0]
    ax.set_ylim(0.0, 700.0)
    ax.set_yticks(np.arange(0, 701, 100))
    ax.set_ylabel("Battery power, W")
    text(ax, (t_burst / 60.0, burst_power()), f"full throttle, {v['Pc-burst']} W, {v['burst']} s", direction=0,
         dist=6, fs=FS_SMALL, backing=False)
    a, b = tt["Cruise back"]
    text(ax, (0.5 * (a + b) / 60.0, mission()["cruise_Pc"]), f"cruise, {fmt_dec(mission()['cruise_Pc'], 0)} W",
         direction=90, dist=5, fs=FS_SMALL, backing=False)
    tm = 0.5 * (tt["Line 1"][0] + tt["Line 10"][1]) / 60.0 + 0.6
    text(ax, (tm, mission()["turn_Pc"]), f"lines {fmt_dec(mission()['line_Pc'], 0)} W, turns {fmt_dec(mission()['turn_Pc'], 0)} W",
         direction=90, dist=6, fs=FS_SMALL, backing=False)
    a, b = tt["Final glide"]
    callout(ax, (0.5 * (a + b) / 60.0, X.P_AVIONICS + 6.0), "throttle closed", at=(14.9, 330.0), fs=FS_SMALL,
            ha="right", gap=4, backing=False)
    # ---- state of charge
    ax = axs[2]
    floor = 100.0 * (1.0 - X.ETA_USE * X.ETA_TEMP)
    ax.plot([0.0, 15.0], [floor, floor], zorder=2, **LIMIT_KW)
    sl_ = ax.plot(t, 100.0 * h[:, 4], zorder=4, **series_kw(0))[0]
    ax.set_ylim(0.0, 100.0)
    ax.set_yticks(np.arange(0, 101, 20))
    ax.set_ylabel("State of charge, %")
    text(ax, (0.3, floor), f"usable energy spent, {v['soc-floor']}%", direction=-90, dist=4, fs=FS_SMALL, ha="left",
         color=STEEL, backing=False)
    tl = tt["Line 10"][1] / 60.0
    sl = 100.0 * soc_after("Line 10")
    ax.plot([tl], [sl], "o", ms=MS_POINT, color=INK, zorder=6)
    text(ax, (tl, sl), f"tenth line done, {v['soc-lines']}%", direction=-150, dist=8, fs=FS_SMALL, backing=False)
    se = 100.0 * soc_after("Final glide")
    ax.plot([T_end], [se], "o", ms=MS_POINT, color=INK, zorder=6)
    callout(ax, (T_end, se), f"landed, {v['soc-end']}%", at=(12.6, 64.0), fs=FS_SMALL, ha="center", gap=4,
            backing=False)
    # what was drawn
    close_to(float(h[-1, 4]), soc_after("Final glide"), 1e-9, "the history ends at the state of charge of the table")
    close_to(float(h[-1, 0]), mission()["T"], 1e-9, "and at the mission time")
    close_to(float(np.max(pl.get_ydata())), burst_power(), 1e-9, "the peak power is the full-throttle step")
    close_to(t_burst, mission()["burst"], 1e-9, "the step ends with the climb, at the end of the burst")
    assert all(ln.get_linestyle() == "-" for ln in (hl, pl, sl_)), "one solid curve in each panel"
    assert T_end < 15.0 and se > floor + 5.0, "the flight ends inside the chart, above the floor"
    save_figure(fig, "p93-mission")


def wind_history():
    """State of charge against time in calm air and in the wind of the wind requirement."""
    v = _printed()
    fig, ax = data_axes(6.5, 4.0, grid=False)
    fig.subplots_adjust(left=0.11, right=0.975, bottom=0.14, top=0.97)
    floor = 100.0 * (1.0 - X.ETA_USE * X.ETA_TEMP)
    T_MAX = 20.0                    # min: the wind mission ends at 16.9 min; its label sits to the right
    ax.set_xlim(0.0, T_MAX)
    ax.set_ylim(0.0, 100.0)
    ax.set_xticks(np.arange(0, T_MAX + 1, 2))
    ax.set_yticks(np.arange(0, 101, 20))
    ax.set_xlabel("Time from the start of the warm-up, min")
    ax.set_ylabel("State of charge, %")
    ax.plot([0.0, T_MAX], [floor, floor], zorder=2, **LIMIT_KW)
    text(ax, (0.3, floor), f"usable energy spent, {v['soc-floor']}%", direction=-90, dist=4, fs=FS_SMALL, ha="left",
         color=STEEL, backing=False)
    ends = []
    for i, (w, name, key) in enumerate(((0.0, "calm air", "soc-end"), (X.HEADWIND, f"{v['wind']} m/s wind", "soc-wind"))):
        h = X.history(X.W, w, dt=0.25)
        ax.plot(h[:, 0] / 60.0, 100.0 * h[:, 4], zorder=4 - i, **series_kw(i))
        te, se = h[-1, 0] / 60.0, 100.0 * h[-1, 4]
        ends.append((te, se))
        ax.plot([te], [se], "o", ms=MS_POINT, color=series_kw(i)["color"], zorder=6)
        text(ax, (te, se), f"{name},\n{v[key]}%", direction=(60 if i == 0 else 30), dist=7, fs=FS_SMALL,
             color=series_text(i), backing=False, linespacing=1.15)
        close_to(se, 100.0 * (1.0 - mission(w)["E"] / X.E_PACK), 1e-9, "the end of the curve is the mission energy")
    close_to(ends[1][0], num(v["T-wind"]), 0.051, "the wind mission ends at the time the page quotes")
    assert ends[1][0] < T_MAX - 2.5, "room for the end label"
    assert ends[1][0] > ends[0][0] and ends[1][1] < ends[0][1] and ends[1][1] > floor, "longer, lower, above the floor"
    save_figure(fig, "p93-wind")


SEG_FILL = _mcolors.to_rgba(STEEL, 0.35)      # steel at 35%: the segment rows; the net row is solid ink
ENERGY_ROWS = (("Warm-up", "warmup"), ("Ground roll", "takeoff"), ("Climb", "climb"),
               ("Cruise out and back", "cruise"), ("Survey lines", "survey"), ("Turns", "turn"),
               ("Descent to landing, new", "land"), ("Avionics, new", "av"), ("Heat in the pack", "heat"))


def energy_changes():
    """(label, change in Wh) of each row of the energy table, this page minus page 6.3, from the
    printed values; a row page 6.3 did not count changes by its whole value."""
    v = _printed()
    out = []
    for lab, k in ENERGY_ROWS:
        e6 = num(v[f"E6-{k}"]) if f"E6-{k}" in v else 0.0
        out.append((lab, round(num(v[f"E9-{k}"]) - e6, 2)))
    return out


def energy_bars():
    """Change in the energy of each segment from page 6.3 to this page: a diverging bar chart, one
    neutral fill (the side of the zero line carries the sign), the net change at the bottom."""
    v = _printed()
    rows = energy_changes()
    net = num(v["dE-96"])
    n = len(rows)
    fig, ax = data_axes(6.5, 4.9, grid=False)
    fig.subplots_adjust(left=0.30, right=0.97, bottom=0.12, top=0.985)
    ys = [n + 0.6 - i for i in range(n)] + [0.0]
    drawn = []
    for y, (lab, d) in zip(ys, rows + [("Whole mission", net)]):
        last = lab == "Whole mission"
        bar = ax.barh([y], [d], height=0.62, color=INK if last else SEG_FILL, edgecolor=INK, lw=0.8, zorder=3)[0]
        drawn.append(bar.get_width())
        txt = ("+" if d > 0 else "") + fmt_dec(d, 2, MINUS)
        text(ax, (max(d, 0.0) if d >= 0 else d, y), txt, direction=(0 if d >= 0 else 180), dist=5, fs=FS_SMALL,
             backing=False)
    ax.axvline(0.0, color=INK, lw=LW_THIN, zorder=4)
    ax.plot([-1.2, 2.2], [0.8, 0.8], color=STEEL, lw=LW_THIN, zorder=2)
    ax.set_yticks(ys, [r[0] for r in rows] + ["Whole mission"])
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.set_xlim(-1.2, 2.2)
    ax.set_ylim(-0.6, n + 1.2)
    ax.set_xticks(np.arange(-1.0, 2.01, 0.5))
    ax.xaxis.set_major_formatter(_SignedFmt(1))
    ax.set_xlabel("This page minus page 6.3, Wh")
    # what was drawn
    close_to(float(np.max(np.abs(np.array(drawn) - np.array([d for _, d in rows] + [net])))), 0.0, 1e-12,
             "each bar is its printed change")
    close_to(sum(d for _, d in rows), net, 0.011, "the rows add up to the net change, to the rounding of the table")
    assert net > 0.0 and min(d for _, d in rows) < 0.0, "savings and additions, a net addition"
    save_figure(fig, "p93-energy")


class _SignedFmt:
    """Tick labels with a sign and a fixed number of decimals."""

    def __init__(self, nd):
        self.nd = nd

    def __call__(self, x, pos=None):
        s = fmt_dec(x, self.nd, MINUS)
        return "+" + s if x > 1e-12 else ("0" if abs(x) < 1e-12 else s)


def payload_limits_fig():
    """The seven weight-dependent results against the payload, each with its limit, in six panels:
    the survey lines possible in calm air and in the 8 m/s wind share one, in the order the page
    lists them (series_kw(0) calm air, series_kw(1) the wind), each curve named on the line."""
    v = _printed()
    sw = sweep()
    lim = payload_limits()
    p = np.array([r["m_payload"] for r in sw])
    col = lambda key: np.array([r[key] for r in sw])           # noqa: E731
    # (limit key, y label, [(curve, name, limit key of the curve)], limit, (y0, y1, dy), limit label,
    #  (x, direction) of the limit label, label of the point where the curve meets its limit)
    panels = [("wind", "Survey lines possible", [(col("lines"), "calm air", "lines"),
                                                 (col("lines_w"), f"{v['wind']} m/s wind", "wind")],
               X.N_LINES, (8, 20, 4), f"at least {v['n-lines']}", (1.29, 90), f"maximum, {v['p-wind']} kg"),
              ("takeoff", "Ground roll on a\nnominal pack, m", [(col("s"), None, "takeoff")], X.S_TO_REQ, (10, 40, 10),
               f"at most {v['s-req']} m", (0.03, -90), f"ground roll, {v['p-takeoff']} kg"),
              ("stall", "Stall speed, m/s", [(col("Vs"), None, "stall")], X.V_S_REQ, (10, 13, 1),
               f"at most {v['Vs-req']} m/s", (0.03, -90), f"stall speed, {v['p-stall']} kg"),
              ("mass", "Mass ready for flight, kg", [(col("m"), None, "mass")], X.COMPLIANCE[3][2], (2.5, 4.5, 0.5),
               f"at most {v['m-max']} kg", (0.03, -90), f"mass, {v['p-mass']} kg"),
              ("turn", "Lift coefficient in the turn", [(col("CL_turn"), None, "turn")], X.CL_LIMIT, (0.6, 1.1, 0.1),
               f"at most {v['CL-lim']}", (0.03, -90), f"turn, {v['p-turn']} kg"),
              ("climb", "Climb angle at 1.2$V_s$\non a nominal pack, °", [(col("gamma"), None, "climb")], X.GAMMA_REQ,
               (0, 40, 10), f"at least {v['gamma-req']}°", (0.03, 90), None)]
    fig, axs = data_axes(6.5, 7.6, nrows=3, ncols=2, sharex=True, grid=False)
    fig.subplots_adjust(left=0.11, right=0.98, bottom=0.075, top=0.985, hspace=0.20, wspace=0.36)
    pmax = lim["wind"]
    cam = X.M_PAYLOAD
    marked = []
    for ax, (k, ylab, curves, L, (y0, y1, dy), ltxt, (lx, ldir), pname) in zip(axs.flat, panels):
        ax.set_xlim(0.0, 1.3)
        ax.set_ylim(y0, y1)
        ax.set_yticks(np.arange(y0, y1 + 1e-9, dy))
        if dy < 1:
            ax.yaxis.set_major_formatter(_DecimalFmt(1))
        ax.set_ylabel(ylab)
        ax.axvspan(cam, pmax, fc=HIGHLIGHT, ec="none", zorder=0.5)
        ax.plot([0.0, 1.3], [L, L], zorder=2, **LIMIT_KW)
        # the wind panel: the label sits right of the maximum, where the dashed wind curve is already below
        # the limit, and a little higher, clear of that curve where it crosses the limit
        text(ax, (lx, L), ltxt, direction=ldir, dist=(7 if k == "wind" else 4), fs=FS_SMALL,
             ha="left" if lx < 0.5 else "right",
             color=STEEL, backing=False)
        assert ltxt.startswith(("at most", "at least")), "every limit says its direction"
        for i, (y, name, kk) in enumerate(curves):
            ax.plot(p, y, zorder=4 - i, **series_kw(i))
            close_to(float(np.interp(cam, p, y)), float(y[list(np.round(p, 1)).index(0.7)]), 1e-12,
                     "the camera is a sweep point")
            if name is not None:
                x_at = 0.2                    # above its own curve, which falls to the right
                y_at = float(np.interp(x_at, p, y))
                text(ax, (x_at, y_at), name, direction=60, dist=4, fs=FS_SMALL, color=series_text(i), backing=False)
            if lim[kk] <= 1.3:
                close_to(float(np.interp(lim[kk], p, y)), L, 0.02 * abs(L), "the curve meets its limit at the payload found")
                ax.plot([lim[kk]], [L], "o", ms=MS_POINT, color=INK, zorder=6)
                text(ax, (lim[kk], L), pname, direction=(-140 if kk == "wind" else 140), dist=7, fs=FS_SMALL,
                     backing=False)
                marked.append(kk)
    # the camera: the left edge of the band, named once, in the first panel
    ax = axs.flat[0]
    text(ax, (cam, 19.0), f"camera, {v['cam']} kg", direction=180, dist=3, fs=FS_SMALL, backing=False)
    fig.align_ylabels(axs[:, 0])
    fig.align_ylabels(axs[:, 1])
    for ax in axs[-1]:
        ax.set_xticks(np.arange(0, 1.21, 0.2))
        ax.xaxis.set_major_formatter(_DecimalFmt(1))
        ax.set_xlabel("Payload, kg")
    assert marked == ["wind", "takeoff", "stall", "mass", "turn"], marked
    assert min(lim, key=lim.get) == "wind" and abs(pmax - num(v["p-wind"])) < 1e-3, "the band ends at the maximum"
    save_figure(fig, "p93-payload")


class _DecimalFmt:
    """Tick labels with a fixed number of decimals."""

    def __init__(self, nd):
        self.nd = nd

    def __call__(self, x, pos=None):
        return fmt_dec(x, self.nd, MINUS)


def make_all():
    mission_history()
    wind_history()
    energy_bars()
    payload_limits_fig()


# ===================================================================== printed values
def values():
    """Every number page 9.3 prints."""
    v = _printed()
    for k, val in v.items():
        record(TAG, k, val)
    if os.environ.get("TABLES"):
        for k, val in v.items():
            print(f"{k:16s} {val}")

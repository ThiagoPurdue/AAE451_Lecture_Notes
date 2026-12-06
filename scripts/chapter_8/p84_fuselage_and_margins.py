"""Figures and values of 8.4 The fuselage, the joints, and the margins
(notes/chapter-8/fuselage-and-margins.md).

Four figures: the fuselage as a free-free beam in the pull-up at the dive speed, with full elevator
at the dive speed and in the hard landing on three wheels, with the inertia loads summed over short
bins and drawn as block arrows to the scale of the reactions; the shear and bending moment along
the fuselage for the four cases the keel is checked in, closing at the tail; the cross section of
the fuselage at the camera, with the keel let into the bottom of the shell under the camera tray
and every keel candidate at the same scale against the room it has; and three joints in schematic,
the wing bolts, the tail slot and the plate of one main leg. The numbers are the fuselage loads,
the keel selection, the attachments and the margin table of the example, from
chapter_8/example.py.

Every sentence of the page that names a governing case, the selected keel or the tightest
margins is pinned here by an assertion, so a change in chapter_8/example.py that changes the
answer stops the run until the page is read again.
"""
import math

import numpy as np
from matplotlib.patches import Polygon, Rectangle, Wedge

from chapter_8.style import *
from chapter_8 import example as X
from chapter_8.example import ATTACH, GEAR, MAT, STRUCT, TRAY, VN, num
from chapter_2.example import EX
from chapter_2.drawing2 import cg_mark
from diagrams import ARROW_KIND
from figkit import HEAD
import inspect
from chapter_7.drawing7 import wing_root_side
from chapter_8.p83_landing_gear import head_depth, MAC_ARC as ARC, MAC_R_PT     # the couple as page 8.3 draws it

TAG = "p84"
MINUS = "−"                    # the minus sign of numbers printed outside math (tables, prose)
G0 = EX["g"]
N_TOP = 9                      # the heaviest items listed one by one in the mass-station table
SPLIT_L = 0.3                  # m, items longer than this are spread along their length (checked below)
BIN = 0.05                     # m, width of the bins of the loads figure (drawn only)
EX_RESIDUAL = 2                # N, the closure residual of a discussion question (invented)
KT = 0.514444                  # m/s per knot, for the pitch acceleration of 14 CFR 23.423(b)
SPEED_KEY = {"V_A": "A", "V_D": "D"}
INSET = 10                     # the aft inertia loads of full elevator are drawn this many times larger
LAND = ("three wheels", "nose wheel clear")


def _m(x, nd):
    return fmt_dec(x, nd, minus=MINUS)


def _ms(x):
    """A margin of safety as the chapter prints it: three decimals below 1, two below 10, one above."""
    a = abs(x)
    return _m(x, 3 if a < 1.0 else (2 if a < 10.0 else 1))


def _one(name):
    """The one row of the mass table with this name."""
    rows = [r for r in X.mass_table() if r["name"] == name]
    assert len(rows) == 1, f"one mass item named {name!r}"
    return rows[0]


def _tray_depth():
    """Depth of the underside of the camera tray below the fuselage axis (m)."""
    tray = _one("Camera tray")
    close_to(tray["pos"][2], TRAY["z"], 1e-12, "the tray of the mass table is the tray of the room")
    return -(tray["pos"][2] - tray["size"][2] / 2000.0)


def _spread():
    """Names of the items the beam spreads along their length."""
    count = {}
    for p in X.fuselage()["inertia"]:
        count[p[2]] = count.get(p[2], 0) + 1
    return {k for k, c in count.items() if c > 1}


def _flight():
    """The flight cases of the fuselage: the pull-up at n+ at V_A ("A") and at V_D ("D"), and full
    elevator at V_D ("E")."""
    out = {}
    for fc in X.fuselage()["flight"]:
        if fc["kind"] == "pull-up":
            out[SPEED_KEY[fc["name"]]] = fc
        else:
            assert fc["kind"] == "checked" and fc["name"] == "V_D, full elevator"
            out["E"] = fc
    assert set(out) == {"A", "D", "E"}
    return out


def _landing():
    """The two hard landings of the fuselage: on three wheels ("L") and with the nose wheel clear ("C")."""
    f = X.fuselage()
    names = [c["name"] for c in f["landing"]]
    assert names == [f"hard landing, {n}" for n in LAND], "the two landing attitudes of page 8.3"
    L, C = f["landing"]
    close_to(float(np.max(np.abs(L["M"] - f["Ml"]))), 0.0, 1e-12, "the three-wheel beam")
    close_to(float(np.max(np.abs(C["M"] - f["Mc"]))), 0.0, 1e-12, "the nose-clear beam")
    return {"L": L, "C": C}


def _points():
    """The beam's own point masses (x_i, m_i), from its n+ inertia loads -n m_i g."""
    f = X.fuselage()
    return [(xi, -F / (f["n"] * G0)) for xi, F, _ in f["inertia"]]


def _n_local(xi):
    """The local load factor of full elevator at V_D at station xi: n_i = 1 - thdd (x_i - x_cg)/g."""
    f = X.fuselage()
    return 1.0 - _flight()["E"]["alpha"] * (xi - f["x_cg"]) / G0


def _checked_points():
    """The inertia loads of full elevator at V_D at the beam's points, -m_i g n_i, from the
    n+ loads -n m_i g of the same points."""
    f = X.fuselage()
    return [(xi, F / f["n"] * _n_local(xi), name) for xi, F, name in f["inertia"]]


def _nose_clear_points():
    """The inertia loads of the nose-clear landing at the beam's points, -n_L m_i g + m_i thdd (x_i - x_cg)."""
    f = X.fuselage()
    th = _landing()["C"]["alpha"]
    return [(xi, -f["nL"] * m * G0 + m * th * (xi - f["x_cg"])) for xi, m in _points()]


def _ext(x, y, kind):
    i = int(np.argmin(y) if kind == "min" else np.argmax(y))
    return float(y[i]), float(x[i])


def _at(x, y, xs):
    """The value of a beam curve at the grid station closest to xs (the grid holds every load
    station plus and minus 1e-9 m, so xs -/+ 1e-9 reads just ahead of / just behind a load)."""
    i = int(np.argmin(np.abs(x - xs)))
    assert abs(x[i] - xs) < 1e-12, "the grid holds the station"
    return float(y[i])


# The load cases as the margin table prints them. A gear case names its attitude: the main leg and
# its plate are sized with the nose wheel clear, the nose leg in the three-wheel landing.
DISPLAY_CASE = {"Positive limit at V_D": "pull-up at $V_D$", "pull-up at V_D": "pull-up at $V_D$",
                "pull-up at V_A": "pull-up at $V_A$", "full elevator at V_D": "full elevator at $V_D$",
                "full rudder at V_D": "full rudder at $V_D$",
                "hard landing, nose wheel clear": "hard landing, nose wheel clear",
                "hard landing, three wheels": "hard landing, three wheels"}
GEAR_CASE = {("Main leg", "hard landing with spin-up drag"): "hard landing, nose wheel clear, with spin-up drag",
             ("Main leg to fuselage", "hard landing with spin-up drag"):
                 "hard landing, nose wheel clear, with spin-up drag",
             ("Nose leg", "hard landing with spin-up drag"): "hard landing, three wheels, with spin-up drag",
             ("Nose leg", "hard landing"): "hard landing, three wheels"}
DISPLAY_JOINT = {"nylon bolts in tension": ("nylon bolts", "tension"),
                 "glue lines in shear": ("glue lines", "shear"),
                 "plate bolts in tension": ("plate bolts", "tension")}


def margin_rows():
    """The example's margin table as the page prints it: member, section, load case, failure mode, M.S."""
    out = []
    for member, section, case, mode, ms in X.margins():
        shown = GEAR_CASE.get((member, case), DISPLAY_CASE.get(case))
        assert shown is not None, f"a display name for the load case {case!r} of {member!r}"
        if mode == "joint":
            assert section in DISPLAY_JOINT, f"a display name for the joint {section!r}"
            section, mode = DISPLAY_JOINT[section]
        out.append((member, section.replace(" x ", " × "), shown, mode, float(ms)))
    return out


def _chain(value, printed, nd):
    """A worked step: the value computed from the printed operands rounds to the printed result."""
    got = fmt_dec(value, nd, minus=MINUS)
    assert got in (printed, printed.replace(MINUS, "")) or (num(printed) == 0.0 and num(got) == 0.0), \
        f"worked step gives {value!r}, printed {printed!r}"


def _first_instant():
    """Full elevator at V_D just after the elevator moves: the wing lift still at its trimmed 1 g value,
    the tail stalled. Returns the load factor at the CG and the largest bending moment of that beam."""
    f = X.fuselage()
    E = _flight()["E"]
    Lw0 = f["W"] - E["bal"]
    n0 = (Lw0 + E["Lt"]) / f["W"]
    Mcg0 = Lw0 * (f["x_cg"] - X.X_AC) + E["Mac"] + E["Lt"] * (f["x_cg"] - X.X_T)
    th0 = Mcg0 / E["Iyy"]
    forces = [(xi, -n0 * m * G0 + m * th0 * (xi - f["x_cg"])) for xi, m in _points()] + \
             [(X.X_AC, Lw0), (X.X_T, E["Lt"])]
    V0, M0 = X.beam(forces, [(X.X_AC, E["Mac"])], f["x"])
    assert abs(V0[-1]) < 1e-9 * f["W"] and abs(M0[-1]) < 1e-9 * f["W"], "the first-instant beam closes"
    return n0, th0, float(np.max(np.abs(M0)))


def _with_own_inertia():
    """Full elevator at V_D with the pitch inertia of page 8.6 (item heights and each item's inertia
    about its own center): the beam's point loads at the smaller acceleration plus, at each item, the
    couple of its inertia beyond the beam's points. Returns the acceleration and the largest moment."""
    f = X.fuselage()
    E = _flight()["E"]
    mp = X.mass_properties()["Loaded"]
    rows = X.mass_table()
    th = E["M_cg"] / mp["Iyy"]
    pts_of = {}
    for (xi, F, name) in f["inertia"]:
        pts_of.setdefault(name, []).append((xi, -F / (f["n"] * G0)))
    couples = []
    zc = mp["cg"][2]
    for r, own in zip(rows, mp["own_items"][:, 1]):
        m = r["m"] / 1000.0
        share = m * ((r["pos"][0] - f["x_cg"]) ** 2 + (r["pos"][2] - zc) ** 2) + own
        on_beam = sum(mi * (xi - f["x_cg"]) ** 2 for xi, mi in pts_of[r["name"]])
        couples.append((r["pos"][0], -th * (share - on_beam)))
    forces = [(xi, -m * G0 + m * th * (xi - f["x_cg"])) for xi, m in _points()] + [(X.X_AC, E["Lw"]), (X.X_T, E["Lt"])]
    V6, M6 = X.beam(forces, [(X.X_AC, E["Mac"])] + couples, f["x"])
    assert abs(V6[-1]) < 1e-9 * f["W"] and abs(M6[-1]) < 1e-9 * f["W"], "the beam with own inertia closes"
    return th, float(np.max(np.abs(M6)))


def _printed():
    """Every number page 8.4 prints, formatted from the exact values of chapter_8/example.py.
    The page's worked steps print their operands with enough digits to reproduce each result
    (check_chains.py checks them; _chain() checks them here first)."""
    v = {}
    f = X.fuselage()
    vn = X.vn()
    g = X.gear()
    mp = X.mass_properties()["Loaded"]
    rows = X.mass_table()
    x = f["x"]
    fl = _flight()
    ld = _landing()
    # ---------------------------------------------------------------- the load cases
    v["n-pos"] = fmt_dec(f["n"], 1)
    v["n-E"] = fmt_dec(fl["E"]["n"], 1)
    assert fl["E"]["n"] == 1.0, "full elevator at V_D is checked at n = 1 at the CG (14 CFR 23.423(b))"
    v["VA"], v["VD"] = fmt_dec(vn["VA"], 2), fmt_dec(vn["VD"], 3)
    v["qA"], v["qD"] = fmt_dec(vn["qA"], 2), fmt_dec(vn["qD"], 2)        # as page 8.2 prints them
    v["nL"] = fmt_dec(f["nL"], 3)
    v["sink"] = fmt_dec(GEAR["sink"], 1)
    v["mass"] = fmt_dec(mp["M"], 3)
    v["W"] = fmt_dec(f["W"], 3)                     # three decimals, so that 3.8 W rounds to nW
    v["W0"] = fmt_dec(X.W, 2)
    v["W-diff"] = fmt_dec(100.0 * (X.W - f["W"]) / f["W"], 1)
    v["x-cg"] = fmt_dec(f["x_cg"], 5)
    close_to(f["x_cg"], mp["cg"][0], 1e-12, "the beam uses the center of gravity of the loaded aircraft")
    v["x-ac"] = fmt_dec(X.X_AC, 3)
    v["x-t"] = fmt_dec(X.X_T, 3)
    v["x-n"] = fmt_dec(GEAR["x_n"], 3)
    v["x-m"] = fmt_dec(GEAR["x_m"], 3)
    v["S"] = fmt_dec(X.S, 3)
    v["mac"] = fmt_dec(X.MAC, 3)
    v["Cm0"] = _m(X.CM0, 2)
    spread = _spread()
    assert spread == {r["name"] for r in rows if r["size"][0] / 1000.0 > SPLIT_L}, "items longer than SPLIT_L are spread"
    v["split-L"] = fmt_dec(SPLIT_L, 1)
    v["bin-mm"] = fmt_dec(1000.0 * BIN, 0)
    v["n-split"] = str(X.N_SPLIT)
    v["inset"] = str(INSET)
    # ---------------------------------------------------------------- the mass-station table
    top = sorted(rows, key=lambda r: -r["m"])[:N_TOP]
    rest = [r for r in rows if r not in top]
    v["n-top"] = str(N_TOP)
    v["n-rest"] = str(len(rest))
    for i, r in enumerate(top):
        v[f"mt{i}-m"] = fmt_dec(r["m"], 1)
        xc, L = r["pos"][0], r["size"][0] / 1000.0
        if r["name"] in spread:
            v[f"mt{i}-x0"], v[f"mt{i}-x1"] = fmt_dec(xc - L / 2.0, 3), fmt_dec(xc + L / 2.0, 3)
        else:
            v[f"mt{i}-x"] = fmt_dec(xc, 3)
        v[f"mt{i}-Fn"] = _m(-f["n"] * r["m"] / 1000.0 * G0, 2)
        v[f"mt{i}-FE"] = _m(-r["m"] / 1000.0 * G0 * _n_local(xc), 2)     # linear in x: a spread item at its center
        v[f"mt{i}-FL"] = _m(-f["nL"] * r["m"] / 1000.0 * G0, 2)
    m_rest = sum(r["m"] for r in rest)
    x_rest = sum(r["m"] * r["pos"][0] for r in rest) / m_rest
    assert not any(r["name"] in spread for r in rest), "the lumped items are all short"
    v["mt-rest-m"] = fmt_dec(m_rest, 1)
    v["mt-rest-x"] = fmt_dec(x_rest, 3)
    v["mt-rest-Fn"] = _m(-f["n"] * m_rest / 1000.0 * G0, 2)
    v["mt-rest-FE"] = _m(-m_rest / 1000.0 * G0 * _n_local(x_rest), 2)
    v["mt-rest-FL"] = _m(-f["nL"] * m_rest / 1000.0 * G0, 2)
    v["mt-all-m"] = fmt_dec(sum(r["m"] for r in rows), 1)
    v["mt-all-Fn"] = _m(-f["n"] * f["W"], 2)
    v["mt-all-FE"] = _m(-f["W"], 2)
    v["mt-all-FL"] = _m(-f["nL"] * f["W"], 2)
    close_to(sum(p[1] for p in f["inertia"]), -f["n"] * f["W"], 1e-9, "the inertia loads sum to -nW")
    chk = _checked_points()
    close_to(sum(p[1] for p in chk), -f["W"], 1e-9, "the full-elevator inertia loads sum to -W: the thdd terms cancel")
    close_to(sum(-r["m"] / 1000.0 * G0 * _n_local(r["pos"][0]) for r in rows), -f["W"], 1e-9,
             "the full-elevator column of the mass table sums to -W")
    # ---------------------------------------------------------------- the pull-up at V_A and V_D
    v["nW"] = fmt_dec(f["n"] * f["W"], 2)
    _chain(f["n"] * num(v["W"]), v["nW"], 2)
    v["arm-w"] = fmt_dec(f["x_cg"] - X.X_AC, 5)
    v["arm-t"] = fmt_dec(X.X_T - f["x_cg"], 5)
    for k, fc in fl.items():
        v[f"Mac-{k}"] = _m(fc["Mac"], 3)
        Mmin, xM = _ext(x, fc["M"], "min")
        v[f"M-{k}"] = _m(Mmin, 3)
        assert fmt_dec(xM, 3) == v["x-ac"] and xM > X.X_AC, "the flight moment peaks just behind the wing"
        close_to(abs(Mmin), fc["Mmax"], 1e-12, "the flight moment is largest in magnitude at its minimum")
        v[f"V-{k}-ahead"] = _m(_at(x, fc["V"], X.X_AC - 1e-9), 2)
        v[f"V-{k}-behind"] = _m(_at(x, fc["V"], X.X_AC + 1e-9), 2)
        assert fc["Lt"] < 0.0, "the tail load is a download"
    for k in ("A", "D"):
        fc = fl[k]
        _chain(num(v[f"q{k}"]) * X.S * X.MAC * X.CM0, v[f"Mac-{k}"], 3)
        v[f"Lt-{k}"] = _m(fc["Lt"], 2)                    # two decimals, as page 8.2 prints the balance load
        if k == "D":                                       # the worked steps are printed at V_D only
            _chain((num(v["nW"]) * (num(v["x-cg"]) - X.X_AC) + num(v[f"Mac-{k}"])) / (X.X_T - X.X_AC), v[f"Lt-{k}"], 2)
        v[f"Lw-{k}"] = fmt_dec(fc["Lw"], 2)
        assert fc["alpha"] == 0.0, "a pull-up is in pitch equilibrium"
    v["th-pull"] = fmt_dec(fl["D"]["alpha"], 0)                 # the table's pitch acceleration of the pull-ups
    _chain(num(v["nW"]) - num(v["Lt-D"]), v["Lw-D"], 2)
    res = num(v["Lw-D"]) * num(v["arm-w"]) - num(v["Lt-D"]) * num(v["arm-t"]) + num(v["Mac-D"])
    v["res-cg"] = fmt_dec(abs(res), 2)
    _chain(res, v["res-cg"], 2)
    assert fl["D"]["Mmax"] > fl["A"]["Mmax"]
    v["M-ratio"] = fmt_dec(fl["D"]["Mmax"] / fl["A"]["Mmax"], 2)
    v["M-E-A-ratio"] = fmt_dec(fl["E"]["Mmax"] / fl["A"]["Mmax"], 2)
    assert 0.6 < fl["A"]["Mmax"] / fl["D"]["Mmax"] < 0.75 and 0.45 < fl["A"]["Mmax"] / fl["E"]["Mmax"] < 0.6, \
        "checked only at V_A, the fuselage carries about two thirds of the pull-up at V_D and about half of full elevator"
    v["Lt-ratio"] = fmt_dec(fl["D"]["Lt"] / fl["A"]["Lt"], 1)
    v["q-ratio"] = fmt_dec(vn["qD"] / vn["qA"], 2)
    # ---------------------------------------------------------------- full elevator at V_D
    E = fl["E"]
    assert f["flight_case"] == "V_D, full elevator" and f["case_M"] == "full elevator at V_D", \
        "full elevator at V_D governs the bending of the fuselage"
    assert E["Mmax"] > fl["D"]["Mmax"] > fl["A"]["Mmax"]
    close_to(E["q"], vn["qD"], 1e-12, "full elevator is checked at V_D")
    close_to(E["Mac"], fl["D"]["Mac"], 1e-12, "the same wing pitching moment as the pull-up at V_D")
    v["bal-E"] = _m(E["bal"], 2)
    assert abs(E["bal"]) > abs(fl["D"]["Lt"]), "at 1 g the balance load is a larger download than at n+"
    # page 8.2 prints the same balance load with the Chapter 3 weight; the CG is the same
    bal82 = [r for r in X.tail()["sym"] if r["name"] == "V_D"]
    assert len(bal82) == 1
    close_to(bal82[0]["bal"], X.balance_load(1.0, vn["qD"], f["x_cg"], X.W), 1e-12,
             "page 8.2's balance load: the same CG, the Chapter 3 weight")
    v["bal-E-82"] = _m(bal82[0]["bal"], 2)
    assert v["bal-E-82"] != v["bal-E"], "the two pages print different balance loads at V_D"
    v["cap"] = fmt_dec(E["cap"], 2)
    assert E["bal"] + E["inc"] < -E["cap"] and E["Lt"] == -E["cap"], "the tail stalls: its load is capped"
    close_to(E["Lt"], X.tail()["design"]["Lh"], 1e-12, "the design load of the horizontal tail on page 8.2")
    v["Lt-E"] = _m(E["Lt"], 2)
    v["Lw-E"] = fmt_dec(E["Lw"], 2)
    _chain(num(v["W"]) - num(v["Lt-E"]), v["Lw-E"], 2)
    v["Mcg-E"] = fmt_dec(E["M_cg"], 2)
    _chain(num(v["Lw-E"]) * num(v["arm-w"]) - num(v["Lt-E"]) * num(v["arm-t"]) + num(v["Mac-E"]), v["Mcg-E"], 2)
    v["Iyy"] = fmt_dec(E["Iyy"], 5)
    pts = _points()
    close_to(sum(m * (xi - f["x_cg"]) ** 2 for xi, m in pts), E["Iyy"], 1e-12, "I_yy of the beam's own points")
    close_to(E["Iyy"], f["Iyy_pts"], 1e-12, "one I_yy for both pitch accelerations")
    close_to(sum(m * (xi - f["x_cg"]) for xi, m in pts), 0.0, 1e-12, "the points have their center at x_cg")
    v["th"] = fmt_dec(E["alpha"], 1)
    _chain(num(v["Mcg-E"]) / num(v["Iyy"]), v["th"], 1)
    assert E["alpha"] > 0.0, "nose up"
    # the I_yy of page 8.6 is larger: with it the acceleration is smaller and the fuselage moment too
    v["Iyy-86"] = fmt_dec(mp["Iyy"], 4)
    v["Iyy-pct"] = fmt_dec(100.0 * (mp["Iyy"] / E["Iyy"] - 1.0), 0)
    th6, M6 = _with_own_inertia()
    assert th6 < E["alpha"] and M6 < E["Mmax"], "the beam's own I_yy is the conservative one"
    # the first instant, wing lift still trimmed: a smaller load factor and a smaller moment
    n0, th0, M0 = _first_instant()
    assert n0 < E["n"] and M0 < E["Mmax"], "n = 1 is the conservative pairing: the first instant loads the fuselage less"
    v["x0"] = fmt_dec(f["x_cg"] + G0 / E["alpha"], 3)
    _chain(num(v["x-cg"]) + G0 / num(v["th"]), v["x0"], 3)
    v["g"] = fmt_dec(G0, 2)
    mot, ht = _one("Motor"), _one("Horizontal tail")
    v["x-motor"], v["x-ht"] = fmt_dec(mot["pos"][0], 3), fmt_dec(ht["pos"][0], 5)
    v["m-ht"] = fmt_dec(ht["m"], 0)
    v["n-motor"] = fmt_dec(_n_local(mot["pos"][0]), 2)
    v["n-ht"] = _m(_n_local(ht["pos"][0]), 2)
    _chain(1.0 - num(v["th"]) * (num(v["x-motor"]) - num(v["x-cg"])) / G0, v["n-motor"], 2)
    _chain(1.0 - num(v["th"]) * (num(v["x-ht"]) - num(v["x-cg"])) / G0, v["n-ht"], 2)
    v["F-ht"] = fmt_dec(-ht["m"] / 1000.0 * G0 * _n_local(ht["pos"][0]), 1)
    assert _n_local(mot["pos"][0]) > f["n"] and _n_local(ht["pos"][0]) < 0.0, \
        "the motor is loaded beyond n+, the horizontal tail upward"
    v["M-E-ratio"] = fmt_dec(E["Mmax"] / fl["D"]["Mmax"], 2)
    v["V-E-tail"] = _m(_at(x, E["V"], X.X_T - 1e-9), 2)
    Vt, xVt = _ext(x, E["V"], "max")
    close_to(Vt, _at(x, E["V"], X.X_T - 1e-9), 1e-9, "the full-elevator shear is largest just ahead of the tail")
    assert X.X_T - 0.05 < xVt < X.X_T
    # the pitch acceleration of the rule, 14 CFR 23.423(b), nose-up pitching: 39 n_m / V (n_m - 1.5), V in knots
    a_rule = 39.0 * f["n"] / (vn["VD"] / KT) * (f["n"] - 1.5)
    v["th-rule"] = fmt_dec(a_rule, 1)
    v["th-ratio"] = fmt_dec(E["alpha"] / a_rule, 0)
    # check that the beam of the page's points is the beam of example.py
    Vc, Mc = X.beam([(p[0], p[1]) for p in chk] + [(X.X_AC, E["Lw"]), (X.X_T, E["Lt"])], [(X.X_AC, E["Mac"])], x)
    close_to(float(np.max(np.abs(Mc - E["M"]))), 0.0, 1e-9, "the full-elevator points rebuild the example's beam")
    close_to(float(np.max(np.abs(Vc - E["V"]))), 0.0, 1e-9, "the full-elevator points rebuild the example's shear")
    # ---------------------------------------------------------------- the hard landing, three wheels
    L, C = ld["L"], ld["C"]
    v["R"] = fmt_dec(f["nL"] * f["W"], 2)
    v["F-main"] = fmt_dec(g["F_main"], 1)
    v["F-nose"] = fmt_dec(g["F_nose"], 1)
    b = GEAR["x_m"] - GEAR["x_n"]
    _chain(num(v["R"]) * (num(v["x-cg"]) - GEAR["x_n"]) / b, v["F-main"], 1)
    _chain(num(v["R"]) * (GEAR["x_m"] - num(v["x-cg"])) / b, v["F-nose"], 1)
    close_to(g["F_main"] + g["F_nose"], f["nL"] * f["W"], 1e-9, "the gear reactions carry n_L W")
    Ml, xMl = _ext(x, L["M"], "min")
    Mlh, xMlh = _ext(x, L["M"], "max")
    Vl, xVl = _ext(x, L["V"], "min")
    v["M-L"], v["x-M-L"] = _m(Ml, 3), fmt_dec(xMl, 3)
    v["M-L-hi"], v["x-M-L-hi"] = _m(Mlh, 3), fmt_dec(xMlh, 2)
    v["V-L"] = _m(Vl, 2)
    assert v["x-M-L"] == v["x-m"], "the landing moment peaks at the main gear"
    assert GEAR["x_n"] < xMlh < GEAR["x_m"] and Mlh > 0.0, "the landing sags between the gears"
    assert GEAR["x_m"] - 0.01 < xVl < GEAR["x_m"], "the three-wheel shear is largest just ahead of the main gear"
    # ---------------------------------------------------------------- the hard landing, nose wheel clear
    close_to(C["R"], f["nL"] * f["W"], 1e-9, "the whole reaction at the main wheels")
    v["Mcg-C"] = _m(C["M_cg"], 2)
    _chain(num(v["R"]) * (num(v["x-cg"]) - GEAR["x_m"]), v["Mcg-C"], 2)
    v["th-C"] = _m(C["alpha"], 1)
    _chain(num(v["Mcg-C"]) / num(v["Iyy"]), v["th-C"], 1)
    assert C["alpha"] < 0.0, "nose down"
    ncp = _nose_clear_points()
    Vn, Mn = X.beam([(xi, F) for xi, F in ncp] + [(GEAR["x_m"], C["R"])], [], x)
    close_to(float(np.max(np.abs(Mn - C["M"]))), 0.0, 1e-9, "the nose-clear points rebuild the example's beam")
    Vcm, xVc = _ext(x, C["V"], "min")
    Mcm, xMc = _ext(x, C["M"], "min")
    v["V-C"], v["M-C"] = _m(Vcm, 2), _m(Mcm, 3)
    assert GEAR["x_m"] - 0.01 < xVc < GEAR["x_m"] and fmt_dec(xMc, 3) == v["x-m"], \
        "the nose-clear shear is largest just ahead of the main gear, the moment at it"
    close_to(abs(Vcm), C["Vmax"], 1e-12, "the largest shear of the nose-clear landing")
    close_to(abs(Mcm), C["Mmax"], 1e-12, "the largest moment of the nose-clear landing")
    assert C["Mmax"] > L["Mmax"] and C["Vmax"] > L["Vmax"], "the nose-clear landing loads the fuselage more"
    # the side check with the spin-up drag at the main wheels
    v["drag-pct"] = fmt_dec(100.0 * GEAR["drag"], 0)
    v["Fd-C"] = fmt_dec(C["Fd"], 2)
    close_to(C["Fd"], GEAR["drag"] * C["R"], 1e-12, "a quarter of the reaction")
    v["th-C-drag"] = _m(C["alpha_drag"], 1)
    Mdm, xMd = _ext(x, C["M_drag"], "min")
    close_to(abs(Mdm), C["Mmax_drag"], 1e-12, "the largest moment with the spin-up drag is a hogging one")
    assert fmt_dec(xMd, 3) == v["x-m"], "at the main wheels"
    v["M-C-drag"] = _m(Mdm, 2)
    assert C["alpha_drag"] < C["alpha"] and C["Mmax"] < C["Mmax_drag"] < E["Mmax"], \
        "the spin-up drag raises the landing moment, still under full elevator at V_D"
    assert C["Vmax_drag"] < C["Vmax"], "the spin-up drag does not raise the largest shear"
    # ---------------------------------------------------------------- the governing cases of the keel
    assert f["case_V"] == "hard landing, nose wheel clear", "the nose-clear landing gives the largest shear"
    close_to(abs(Vcm), f["Vmax"], 1e-12, "the largest shear")
    close_to(abs(E["M"]).max(), f["Mmax"], 1e-12, "the largest moment")
    assert all(np.abs(fc["V"]).max() < f["Vmax"] for fc in fl.values()), "no flight case has a larger shear"
    worst = max(max(abs(fc["V"][-1]), abs(fc["M"][-1])) for fc in fl.values())
    worst = max(worst, max(max(abs(c["V"][-1]), abs(c["M"][-1])) for c in ld.values()))
    v["closure"] = fmt_dec(worst, 3)
    assert v["closure"] == "0.000"
    # ---------------------------------------------------------------- the keel
    mat = MAT[STRUCT["keel_material"]]
    v["keel-sig-allow"] = fmt_dec(mat["sig"] / 1e6, 0)
    v["keel-tau-allow"] = fmt_dec(mat["tau"] / 1e6, 0)
    v["FS"] = fmt_dec(VN["FS"], 1)
    v["keel-x0"], v["keel-x1"] = fmt_dec(STRUCT["keel_x"][0], 3), fmt_dec(STRUCT["keel_x"][1], 3)
    v["keel-L"] = fmt_dec(STRUCT["keel_x"][1] - STRUCT["keel_x"][0], 3)
    close_to(STRUCT["keel_x"][0], _one("Firewall and motor mount")["pos"][0], 1e-12, "the keel starts at the firewall")
    v["shell-t"] = fmt_dec(1000.0 * STRUCT["shell_t"], 0)
    v["R-mm"] = fmt_dec(1000.0 * X.RF, 0)
    d_tray = _tray_depth()
    v["tray-d"] = fmt_dec(1000.0 * d_tray, 0)
    for r in f["rows"]:
        room = 1000.0 * (math.sqrt(X.RF ** 2 - (r["b"] / 2000.0) ** 2) - d_tray)
        close_to(r["room"], room, 1e-9, "the room under the tray: the strip's lower edges on the outer skin")
        assert r["fits"] == (r["h"] <= r["room"]), "a strip fits when its depth is at most the room"
        k = f"{r['b']}x{r['h']}"
        v[f"k{k}-m"] = fmt_dec(r["mass_g"], 1)
        v[f"k{k}-sig"] = fmt_dec(r["sig"] / 1e6, 2)
        v[f"k{k}-msb"] = _ms(r["ms_b"])
        v[f"k{k}-tau"] = fmt_dec(r["tau"] / 1e6, 3)
        v[f"k{k}-mss"] = _ms(r["ms_s"])
        v[f"k{k}-room"] = fmt_dec(r["room"], 1)
    rooms = sorted(r["room"] for r in f["rows"])
    assert [r["room"] for r in sorted(f["rows"], key=lambda r: r["b"])] == rooms[::-1], "a wider strip has less room"
    sel = f["sel"]
    ks = f"{sel['b']}x{sel['h']}"
    v["sel-b"], v["sel-h"] = str(sel["b"]), str(sel["h"])
    v["sel-half"] = fmt_dec(sel["b"] / 2.0, 0)
    _chain(math.sqrt(num(v["R-mm"]) ** 2 - num(v["sel-half"]) ** 2) - num(v["tray-d"]), v[f"k{ks}-room"], 1)
    close_to(STRUCT["keel_z"], -X.keel_edge(sel["b"]) + sel["h"] / 2000.0, 1e-12, "the installed keel is let into the shell")
    v["sel-gap"] = fmt_dec(sel["room"] - sel["h"], 1)
    v["Mmax"] = fmt_dec(f["Mmax"], 3)
    v["Vmax"] = fmt_dec(f["Vmax"], 2)
    assert v["Mmax"] == v["M-E"].replace(MINUS, ""), "the keel's moment is full elevator's"
    assert v["Vmax"] == v["V-C"].replace(MINUS, ""), "the keel's shear is the nose-clear landing's"
    v["sel-Z"] = fmt_dec(sel["sec"]["Z"] * 1e9, 0)
    _chain(sel["b"] * sel["h"] ** 2 / 6.0, v["sel-Z"], 0)
    _chain(VN["FS"] * num(v["Mmax"]) * 1000.0 / num(v["sel-Z"]), v[f"k{ks}-sig"], 2)
    _chain(mat["sig"] / 1e6 / num(v[f"k{ks}-sig"]) - 1.0, v[f"k{ks}-msb"], 3)
    _chain(VN["FS"] * 1.5 * num(v["Vmax"]) / (sel["b"] * sel["h"]), v[f"k{ks}-tau"], 3)
    deep = [r for r in f["rows"] if not r["fits"]]
    assert len(deep) == 1, "one candidate does not fit"
    d = deep[0]
    kd = f"{d['b']}x{d['h']}"
    v["deep-b"], v["deep-h"] = str(d["b"]), str(d["h"])
    Zd = d["sec"]["Z"] * 1e9
    nd_Z = 0 if abs(Zd - round(Zd)) < 1e-6 else 1
    v["deep-Z"] = fmt_dec(Zd, nd_Z)
    _chain(d["b"] * d["h"] ** 2 / 6.0, v["deep-Z"], nd_Z)
    _chain(VN["FS"] * num(v["Mmax"]) * 1000.0 / num(v["deep-Z"]), v[f"k{kd}-sig"], 2)
    v["deep-saving"] = fmt_dec(num(v[f"k{ks}-m"]) - num(v[f"k{kd}-m"]), 1)
    assert d["ms_b"] > sel["ms_b"] and d["mass_g"] < sel["mass_g"], "the deeper strip is lighter and stronger in bending"
    weak = [r for r in f["rows"] if r["fits"] and r["mass_g"] < sel["mass_g"]]
    assert weak and all(r["ms_b"] < 0.0 for r in weak), "every lighter strip that fits fails in bending"
    assert all(r["ms_s"] > 0.0 for r in f["rows"]), "every candidate passes in shear"
    v["n-weak"] = str(len(weak))
    # ---------------------------------------------------------------- the attachments
    att = X.attachments()
    key = {"pull-up at V_A": "A", "pull-up at V_D": "D", "full elevator at V_D": "E"}
    wb = {key[c["case"]]: c for c in att[0]["cases"]}
    assert set(wb) == {"A", "D", "E"}
    assert att[0]["case"] == "pull-up at V_D" and wb["D"]["P"] > max(wb["A"]["P"], wb["E"]["P"]), \
        "the pull-up at V_D governs the wing bolts"
    wing_g = sum(r["m"] for r in rows if r["name"] in ("Wing panels", "Wing spar"))
    v["wing-g"] = fmt_dec(wing_g, 1)
    v["W-wing"] = fmt_dec(wing_g / 1000.0 * G0, 3)
    v["n-bolts"] = str(ATTACH["wing_bolts"])
    v["s-wing"] = fmt_dec(ATTACH["wing_bolt_spacing"], 3)
    v["s-wing-mm"] = fmt_dec(1000.0 * ATTACH["wing_bolt_spacing"], 0)
    v["hang-D"] = fmt_dec(wb["D"]["hang"], 2)
    _chain(num(v["Lw-D"]) - f["n"] * num(v["W-wing"]), v["hang-D"], 2)
    v["P-wing"] = fmt_dec(att[0]["load"], 1)
    v["P-wing-A"] = fmt_dec(wb["A"]["P"], 1)
    v["P-wing-E"] = fmt_dec(wb["E"]["P"], 1)
    _chain(VN["FS"] * (num(v["hang-D"]) / ATTACH["wing_bolts"] + abs(num(v["Mac-D"])) / ATTACH["wing_bolt_spacing"]),
           v["P-wing"], 1)
    v["wing-allow"] = fmt_dec(ATTACH["wing_bolt_pull"], 0)
    v["ms-wing"] = _ms(att[0]["ms"])
    _chain(ATTACH["wing_bolt_pull"] / num(v["P-wing"]) - 1.0, v["ms-wing"], 2)
    wing_x = sum(r["m"] * r["pos"][0] for r in rows if r["name"] in ("Wing panels", "Wing spar")) / wing_g
    assert wing_x > X.X_QC, "the wing's own weight acts behind the bolts' midpoint: leaving it out is conservative"
    t = X.tail()
    v["Lh"] = fmt_dec(abs(t["design"]["Lh"]), 2)
    assert v["Lh"] == v["cap"]
    v["chord-t"] = fmt_dec(1000.0 * X.CTT, 0)
    h_glue = ATTACH["tail_bond_area"] / (2.0 * X.CTT)
    v["glue-h"] = fmt_dec(1000.0 * h_glue, 0)
    close_to(1000.0 * h_glue, 20.0, 1e-9, "glue lines 20 mm high along the tail root chord")
    v["tau-glue"] = fmt_dec(att[1]["load"] / 1e6, 4)
    _chain(VN["FS"] * num(v["Lh"]) / (2.0 * num(v["chord-t"]) * num(v["glue-h"])), v["tau-glue"], 4)
    v["glue-allow"] = fmt_dec(ATTACH["tail_bond_tau"] / 1e6, 0)
    v["ms-glue"] = _ms(att[1]["ms"])
    _chain(ATTACH["tail_bond_tau"] / 1e6 / num(v["tau-glue"]) - 1.0, v["ms-glue"], 1)
    sel_g = g["sel"]
    M_root = math.hypot(sel_g["M_vert"], sel_g["Fd"] * g["leg"]["ell"])
    v["M-root"] = fmt_dec(M_root, 3)
    v["z-root-mm"] = fmt_dec(-1000.0 * GEAR["z_root_m"], 0)
    v["y-root-mm"] = fmt_dec(1000.0 * X.Y_ROOT_M, 0)
    v["s-gear"] = fmt_dec(ATTACH["gear_bolt_spacing"], 3)
    v["s-gear-mm"] = fmt_dec(1000.0 * ATTACH["gear_bolt_spacing"], 0)
    v["P-gear"] = fmt_dec(att[2]["load"], 0)
    _chain(VN["FS"] * num(v["M-root"]) / ATTACH["gear_bolt_spacing"], v["P-gear"], 0)
    v["gear-allow"] = fmt(ATTACH["gear_bolt_pull"], 4)
    v["ms-gear"] = _ms(att[2]["ms"])
    _chain(ATTACH["gear_bolt_pull"] / num(v["P-gear"]) - 1.0, v["ms-gear"], 2)
    # ---------------------------------------------------------------- the margin table
    mr = margin_rows()
    for i, r in enumerate(mr):
        v[f"mr{i}"] = _ms(r[4])
        v[f"mr{i}-sec"] = r[1]
    v["n-margins"] = str(len(mr))
    assert (mr[0][0], mr[0][3]) == ("Wing spar", "bending") and (mr[1][0], mr[1][3]) == ("Keel", "bending"), \
        "the page names the wing spar and the keel in bending as the two tightest margins"
    assert mr[0][2] == DISPLAY_CASE["pull-up at V_D"] and mr[1][2] == DISPLAY_CASE["full elevator at V_D"], \
        "the spar at the pull-up at V_D, the keel with full elevator at V_D"
    assert mr[2][0] == "Main leg", "the main leg is the third tightest"
    assert [r[0] for r in mr if r[2] == DISPLAY_CASE["full elevator at V_D"]] == \
        ["Keel", "Horizontal tail spar", "Horizontal tail to fuselage"], "the rows set by full elevator at V_D"
    assert len([r for r in mr if r[0] == "Tailcone shell"]) == 2, "the two tailcone rows of page 8.2"
    assert [r[3] for r in mr if r[0] == "Keel"] == ["bending", "transverse shear"]
    assert [r[2] for r in mr if r[0] == "Keel"][1] == "hard landing, nose wheel clear"
    v["ex-residual"] = str(EX_RESIDUAL)
    return v


# ===================================================================== figures
SCALE = 0.0016               # m of drawing per newton, the loads figure
BEAM_H = 0.012               # m, the beam drawn as a bar of this depth
L_TAIL = 0.09                # m, the tail load of the pull-up is drawn this long, longer than its scale (asserted)
SCALE_BAR = 100.0            # N, the scale bar of the loads figure
R_THETA = 0.10               # m, radius of the pitch-acceleration arrow (drawn only)
TIP = 0.016                  # m, length of the point of a block arrow (drawn only)
CG_CLEAR = 2.0               # pt, the lift arrow stops this short of the CG mark, where the two meet
INSET_TOP = 0.085            # m, the inset of full elevator starts this far under the beam, clear of the couple
KW = {"E": case_kw("elevator", linewidth=2.6), "C": case_kw("nose clear", linewidth=2.6),
      "D": case_kw("maneuver", linewidth=1.6), "L": case_kw("landing", linewidth=1.6)}
MK = {"E": MARKERS[CASE_ROLE["elevator"]], "C": MARKERS[CASE_ROLE["nose clear"]],
      "D": MARKERS[CASE_ROLE["maneuver"]], "L": MARKERS[CASE_ROLE["landing"]]}
NAME = {"E": CASE_NAME["elevator"], "C": CASE_NAME["nose clear"], "D": CASE_NAME["maneuver"], "L": CASE_NAME["landing"]}


def _seg_dist(p, a, b):
    """Distance from point p to the segment a-b (2-vectors)."""
    ab = b - a
    t = min(1.0, max(0.0, float(np.dot(p - a, ab) / np.dot(ab, ab))))
    return float(np.hypot(*(p - a - t * ab)))


def _bins(points):
    """Point loads (x, F, ...) summed over bins BIN wide, centered on multiples of BIN."""
    out = {}
    for p in points:
        kk = int(math.floor((p[0] + BIN / 2.0) / BIN + 1e-9))
        out[kk] = out.get(kk, 0.0) + p[1]
    return {kk * BIN: FF for kk, FF in sorted(out.items())}


def _block(ax, xc, face, F, s):
    """One inertia load as a block arrow 0.84 BIN wide, its length |F| s and its point on the beam face:
    a downward load stands on the top face (face = top), an upward load hangs under the bottom face
    (face = bottom) and points up. Returns the signed force the block stands for (up positive)."""
    Lb = abs(F) * s
    w = 0.42 * BIN
    sgn = 1.0 if F < 0.0 else -1.0                 # the block lies above the face for a downward load
    t = min(TIP, Lb)
    far, neck = face + sgn * Lb, face + sgn * t
    ax.add_patch(Polygon([(xc - w, far), (xc + w, far), (xc + w, neck), (xc, face), (xc - w, neck)], closed=True,
                         fc=PART_FILL, ec=INK, lw=LW_FINE, zorder=3, joinstyle="miter"))
    return -sgn * Lb / s


def loads():
    """The fuselage as a free-free beam in the pull-up at n+ and V_D, with full elevator at V_D and in
    the hard landing on three wheels: the inertia loads summed over BIN, drawn as block arrows on the
    beam (a downward load stands on it, an upward load pushes on it from below), the aft loads of full
    elevator also drawn INSET times larger, and the reactions as arrows, all to one scale except the
    tail load of the pull-up."""
    v = _printed()
    f = X.fuselage()
    g = X.gear()
    fl = _flight()
    D, E = fl["D"], fl["E"]
    s = SCALE
    k_land = f["nL"] / f["n"]
    pts = {"pull-up": f["inertia"], "checked": _checked_points(),
           "landing": [(p[0], p[1] * k_land) for p in f["inertia"]]}
    bins = {k: _bins(p) for k, p in pts.items()}
    up = {k: max([-F for F in b.values() if F < 0.0] + [0.0]) * s for k, b in bins.items()}     # drawn above
    x0 = num(v["x0"])
    aft = {xc: F for xc, F in bins["checked"].items() if xc > x0}
    assert all(F > 0.0 for F in aft.values()), "behind x0 every inertia load of full elevator is upward"
    assert all(F < 0.0 for xc, F in bins["checked"].items() if xc < x0), "ahead of x0 every one is downward"
    ins_h = max(aft.values()) * s * INSET                                      # the tallest block of the inset
    above = {"pull-up": max(up["pull-up"], L_TAIL + 0.035),
             "checked": max(up["checked"], abs(E["Lt"]) * s + 0.035, R_THETA + 0.03),
             "landing": up["landing"]}
    ins_frame = 0.024 + BEAM_H + ins_h + 0.03                                 # height of the inset frame
    # with full elevator the CG mark sits on the beam just behind x_ac: the lift arrow there stops CG_CLEAR short
    # of the mark (its length, to scale, unchanged), measured from the head, which is stroked lw/2 wide
    XL, W_IN = (-0.20, 1.24), 6.5
    m_pt = (XL[1] - XL[0]) / (W_IN * 72.0)                                    # m per point on this canvas
    r_cg = inspect.signature(cg_mark).parameters["r"].default                  # pt, the kit's CG mark
    dx = f["x_cg"] - X.X_AC
    r_need = (r_cg + CG_CLEAR + 0.5 * ARROW_KIND["force"]["lw"]) * m_pt
    stop = max(0.0, math.sqrt(r_need ** 2 - dx ** 2) - BEAM_H / 2.0)          # m below the beam's lower face
    hl, hw = HEAD[ARROW_KIND["force"]["head"]]
    c_pt, tip = np.array([dx / m_pt, 0.0]), np.array([0.0, -(BEAM_H / 2.0 + stop) / m_pt])
    head = [tip, tip + np.array([hw, -hl]), tip + np.array([-hw, -hl])]
    close_to(min(_seg_dist(c_pt, head[i], head[(i + 1) % 3]) for i in range(3)),
             r_cg + CG_CLEAR + 0.5 * ARROW_KIND["force"]["lw"], 1e-9, "the head of the lift clears the CG mark")
    below = {"pull-up": D["Lw"] * s + 0.035, "checked": max(E["Lw"] * s + 0.035 + stop, INSET_TOP + ins_frame),
             "landing": g["F_main"] * s + 0.035}
    gap = 0.10                                  # below the lowest label of one panel to the title of the next
    y = {"pull-up": 0.0}
    y["checked"] = y["pull-up"] - below["pull-up"] - gap - BEAM_H - above["checked"] - 0.04
    y["landing"] = y["checked"] - below["checked"] - gap - BEAM_H - above["landing"] - 0.04
    fig, ax = canvas(W_IN, xlim=XL, ylim=(y["landing"] - below["landing"] - 0.06, BEAM_H + above["pull-up"] + 0.07))
    close_to(pt(ax, 1.0), m_pt, 1e-9, "the points of the layout are the canvas's")
    titles = {"pull-up": f"Pull-up at $V_D$, $n$ = {v['n-pos']}",
              "checked": f"Full elevator at $V_D$, $n$ = {v['n-E']}, pitching up",
              "landing": f"Hard landing on three wheels, $n_L$ = {v['nL']}"}
    drawn = {}
    for case in ("pull-up", "checked", "landing"):
        y0 = y[case]
        yc = y0 + BEAM_H / 2.0
        ax.add_patch(opaque(Rectangle((-0.01, y0), X.LF + 0.01, BEAM_H, fc=PART_FILL, ec=INK, lw=LW_OUTLINE,
                                      zorder=4)))
        drawn[case] = sum(_block(ax, xc, y0 + BEAM_H if F < 0.0 else y0, F, s) for xc, F in bins[case].items())
        text(ax, (-0.01, yc), "nose", direction=180, dist=6, fs=FS_SMALL, backing=False)
        text(ax, (X.LF, yc), "tail", direction=0, dist=14, fs=FS_SMALL, backing=False)
        text(ax, (0.52, y0 + BEAM_H + above[case]), titles[case], direction=90, dist=12, fs=FS_LABEL, backing=False)
        if case in ("pull-up", "checked"):
            fc = D if case == "pull-up" else E
            kk = "D" if case == "pull-up" else "E"
            sl = stop if case == "checked" else 0.0
            kind_arrow(ax, (X.X_AC, y0 - sl - fc["Lw"] * s), (X.X_AC, y0 - sl), "force")
            text(ax, (X.X_AC, y0 - sl - fc["Lw"] * s), f"$L_w$ = {v['Lw-' + kk]} N", direction=180, dist=6,
                 fs=FS_LABEL)
            # the wing's pitching moment about x_ac, a nose-down couple (counterclockwise, nose on the left), on
            # the side of the beam free of other loads: under it, centered on the end of the lift, around its head
            rm, cy = pt(ax, MAC_R_PT), y0 - sl
            moment_arrow(ax, (X.X_AC, cy), rm, 270.0 - ARC / 2.0, 270.0 + ARC / 2.0, None)
            text(ax, (X.X_AC - rm, cy - 0.07), f"$M_{{ac}}$ = {v['Mac-' + kk].replace(MINUS, '')} N·m,\nnose-down",
                 direction=180, dist=4, fs=FS_LABEL)
            hw_ = HEAD[ARROW_KIND["force"]["head"]][1] + 0.5 * ARROW_KIND["force"]["lw"]
            assert math.sqrt(MAC_R_PT ** 2 - hw_ ** 2) - 0.5 * ARROW_KIND["moment"]["lw"] > \
                head_depth("force") + 3.0, "the arc passes 3 pt under the head of the lift"
            # the tail load, a download, pushing on the top of the beam
            Lt_len = L_TAIL if case == "pull-up" else abs(fc["Lt"]) * s
            if case == "pull-up":
                assert abs(D["Lt"]) * s < L_TAIL, "the tail load of the pull-up is drawn longer than its scale"
            face = y0 + BEAM_H + max(0.0, -bins[case].get(round(X.X_T / BIN) * BIN, 0.0) * s)
            kind_arrow(ax, (X.X_T, face + Lt_len), (X.X_T, face), "force")
            text(ax, (X.X_T, face + Lt_len), f"$L_t$ = {v['Lt-' + kk].replace(MINUS, '')} N,\ndownload", direction=0,
                 dist=6, fs=FS_LABEL, va="center", offset=(0.0, 6.0))
        if case == "pull-up":
            text(ax, (0.60, y0 - 0.06), "inertia loads, summed over 50 mm", direction=0, dist=0, fs=FS_SMALL,
                 ha="left", backing=False)
        elif case == "checked":
            assert not any(F < 0.0 for xc, F in bins[case].items() if abs(xc - X.X_T) < BIN), \
                "nothing stands on the beam at the tail, where the tail load pushes down"
            # the pitch acceleration, nose up: clockwise with the nose on the left, about the center of gravity
            moment_arrow(ax, (f["x_cg"], yc), R_THETA, 150.0, 30.0, None, kind="velocity")
            a = math.radians(30.0)
            text(ax, (f["x_cg"] + R_THETA * math.cos(a), yc + R_THETA * math.sin(a)),
                 f"pitch acceleration,\n$\\ddot{{\\theta}}$ = {v['th']} rad/s²", direction=30, dist=4, fs=FS_LABEL,
                 color=TEXT_KIND["velocity"])
            assert up["checked"] < R_THETA * math.sin(math.radians(30.0)) - BEAM_H / 2.0, \
                "the pitch arrow passes over the blocks"
            cg_mark(ax, (f["x_cg"], yc))
            # the aft loads, INSET times larger, under the beam behind x0
            yt = y0 - INSET_TOP                                  # top of the inset frame
            yb_ = yt - ins_frame
            xl, xr = x0, X.LF + 0.06
            ax.add_patch(Rectangle((xl, yb_), xr - xl, yt - yb_, fc="none", ec=GRAY, lw=LW_THIN, zorder=2))
            yi = yt - 0.012 - BEAM_H                             # the inset's beam
            ax.add_patch(opaque(Rectangle((xl + 0.012, yi), X.LF - xl - 0.012, BEAM_H, fc=PART_FILL, ec=INK,
                                          lw=LW_OUTLINE, zorder=4)))
            ins = sum(_block(ax, xc, yi, F, s * INSET) for xc, F in aft.items())
            close_to(ins, sum(aft.values()), 1e-9, "the inset blocks add up to the aft loads")
            text(ax, (xl + 0.012, yb_ + 0.006), f"behind $x$ = {v['x0']} m,\ndrawn {INSET} times larger",
                 direction=90, dist=2, fs=FS_SMALL, ha="left", backing=False)
        else:
            for xg, F, lab in ((GEAR["x_n"], g["F_nose"], f"$F_n$ = {v['F-nose']} N"),
                               (GEAR["x_m"], g["F_main"], f"$F_\\mathrm{{main}}$ = {v['F-main']} N")):
                kind_arrow(ax, (xg, y0 - F * s), (xg, y0), "force")
                text(ax, (xg, y0 - F * s), lab, direction=-90, dist=4, fs=FS_LABEL)
    xs = 1.10
    yb = y["landing"] - below["landing"] + 0.035
    dimension(ax, (xs, yb), (xs, yb + SCALE_BAR * s), f"{SCALE_BAR:.0f} N", label_side=1, extension=False, ticks=False)
    close_to(drawn["pull-up"], -f["n"] * f["W"], 1e-9, "the drawn blocks of the pull-up add up to -nW")
    close_to(drawn["checked"], -f["W"], 1e-9, "the drawn blocks of full elevator add up to -W")
    close_to(drawn["landing"], -(g["F_main"] + g["F_nose"]), 1e-9, "the drawn landing blocks balance the gear")
    trim_canvas(fig)
    save_figure(fig, "p84-loads")


def shear_moment():
    """Shear and bending moment along the fuselage in the four cases the keel is checked in: full
    elevator at V_D, the hard landing with the nose wheel clear, the pull-up at V_D and the hard
    landing on three wheels; all four close at the tail."""
    v = _printed()
    f = X.fuselage()
    fl = _flight()
    ld = _landing()
    x = f["x"]
    fig, axs = data_axes(6.5, 7.6, nrows=2, sharex=True, grid=False,      # no grid: values are written on the curves
                         gridspec_kw={"height_ratios": (1.0, 1.3)})
    fig.subplots_adjust(left=0.13, right=0.975, bottom=0.155, top=0.94, hspace=0.12)
    ax_v, ax_m = axs
    ax_v.set_xlim(-0.05, 1.10)
    ax_v.set_ylim(-110.0, 80.0)
    ax_v.set_yticks(np.arange(-100, 81, 20))
    ax_v.set_ylabel("Shear $V$, N")
    ax_m.set_ylim(-20.0, 4.0)
    ax_m.set_yticks(np.arange(-20, 4.1, 4))
    ax_m.set_ylabel("Bending moment $M$, N·m")
    ax_m.set_xlabel("Station $x$ from the nose, m")
    ax_m.set_xticks(np.arange(0.0, 1.01, 0.2))
    for ax in axs:
        ax.plot([-0.05, 1.10], [0.0, 0.0], color=INK, lw=LW_THIN, zorder=2.5)
    stations = ((GEAR["x_n"], "nose\ngear"), (X.X_AC, "wing"), (GEAR["x_m"], "main\ngear"), (X.X_T, "tail"))
    for xs, name in stations:
        for ax in axs:
            ax.plot([xs, xs], ax.get_ylim(), color=GRAY, lw=LW_THIN, ls=(0, (2.0, 2.0)), zorder=1.5)
        text(ax_v, (xs, 80.0), name, direction=90, dist=3, fs=FS_SMALL, color=STEEL, backing=False)
    curves = {"E": (fl["E"]["V"], fl["E"]["M"], 4.6), "C": (ld["C"]["V"], ld["C"]["M"], 4.4),
              "D": (fl["D"]["V"], fl["D"]["M"], 4.0), "L": (ld["L"]["V"], ld["L"]["M"], 4.2)}
    h = []
    for k, (V, M, z) in curves.items():
        h.append(ax_v.plot(x, V, zorder=z, label=NAME[k], **KW[k])[0])
        ax_m.plot(x, M, zorder=z, **KW[k])
    assert len({(KW[k]["color"], str(KW[k]["linestyle"])) for k in curves}) == 4, "four distinct line styles"
    assert KW["E"]["color"] == INK and KW["E"]["linestyle"] == "-", "the governing case is black solid"
    assert min(KW["E"]["linewidth"], KW["C"]["linewidth"]) > max(KW["D"]["linewidth"], KW["L"]["linewidth"]), \
        "the governing cases are drawn heaviest"
    fig.legend(handles=h, loc="lower center", ncol=2, fontsize=FS_SMALL, handlelength=3.4, frameon=False,
               bbox_to_anchor=(0.55, 0.0))
    # the quoted values: filled markers of their series
    pts = [(ax_m, "E", fl["E"]["M"], v["M-E"], "min", 180),
           (ax_m, "D", fl["D"]["M"], v["M-D"], "min", 180),
           (ax_v, "C", ld["C"]["V"], v["V-C"], "min", 0),
           (ax_v, "L", ld["L"]["V"], v["V-L"], "min", 0),
           (ax_v, "E", fl["E"]["V"], v["V-E-tail"], "max", 135)]
    for ax, k, yv, lab, kind, ang in pts:
        val, xs = _ext(x, yv, kind)
        mk_ = ax.plot([xs], [val], ls="none", marker=MK[k], ms=MS_POINT, color=KW[k]["color"], zorder=6)[0]
        text(ax, (xs, val), lab, direction=ang, dist=8, fs=FS_SMALL, backing=False)
        nd = len(lab.split(".")[1]) if "." in lab else 0
        close_to(float(mk_.get_ydata()[0]), num(lab), 0.5 * 10.0 ** -nd + 1e-12,
                 "the marker is drawn at the value it is labeled with")
    for ax in axs:
        ax.plot([x[-1]], [0.0], ls="none", marker="o", ms=MS_POINT - 1.0, color=INK, zorder=6)
    text(ax_m, (x[-1], 0.0), "all close\nto zero\nat the tail", direction=90, dist=8, fs=FS_SMALL, ha="right",
         backing=False)
    save_figure(fig, "p84-shear-moment")


def _shell(ax, cx, R, t, a0, a1, notch, zorder=3, **kw):
    """A piece of the shell seen from behind, between the angles a0 and a1 (deg, counterclockwise from
    a0), centered at (cx, 0): a ring of outer radius R and wall t. An end at the bottom of the
    fuselage (notch = +1 at the a0 end, -1 at the a1 end) is cut along a vertical line at the edge of
    the keel instead of along a radius; `notch` is the keel's half width, signed: +h at a0, -h at a1."""
    def ang(r, y):
        return math.degrees(math.atan2(-math.sqrt(r * r - y * y), y)) % 360.0
    s0 = ang(R, notch[0]) if notch[0] is not None else a0
    s1 = ang(R, notch[1]) if notch[1] is not None else a1
    i0 = ang(R - t, notch[0]) if notch[0] is not None else a0
    i1 = ang(R - t, notch[1]) if notch[1] is not None else a1
    if s1 < s0:
        s1 += 360.0
    if i1 < i0:
        i1 += 360.0
    to = np.radians(np.linspace(s0, s1, 120))
    ti = np.radians(np.linspace(i1, i0, 120))
    P = np.vstack([np.column_stack([cx + R * np.cos(to), R * np.sin(to)]),
                   np.column_stack([cx + (R - t) * np.cos(ti), (R - t) * np.sin(ti)])])
    return ax.add_patch(Polygon(P, closed=True, zorder=zorder, **kw))


def _dim_out(ax, xd, z0, z1, label, label_x):
    """A dimension of the short distance z0..z1 (from the face z0 up to the line z1) at xd: two
    arrows outside it, pointing in, and the label at label_x, level with the middle."""
    grp = "grp:keelroom"
    arrow(ax, (xd, z0 - 8.0), (xd, z0), lw=LW_THIN, head="small", zorder=6, gid=grp)
    arrow(ax, (xd, z1 + 8.0), (xd, z1), lw=LW_THIN, head="small", zorder=6, gid=grp)
    text(ax, (label_x, 0.5 * (z0 + z1)), label, direction=0, dist=0, fs=FS_SMALL, ha="left", backing=False)


def keel_section():
    """The fuselage cut at the camera, seen from behind: the shell, the hatch, the camera on its tray
    and the keel let into the bottom of the shell under the tray; beside it, every keel candidate at
    the same scale in its own cut of the shell, lightest first, against the underside of the tray."""
    v = _printed()
    f = X.fuselage()
    cam, tray, hatch = _one("Camera"), _one("Camera tray"), _one("Hatch")
    R = 1000.0 * X.RF
    t = 1000.0 * STRUCT["shell_t"]
    zt = -1000.0 * _tray_depth()                      # the underside of the tray
    sel = f["sel"]
    cands = sorted(f["rows"], key=lambda r: (r["mass_g"], r["h"]))      # lightest first: the selected one last
    assert cands[-1] is sel, "the selected strip is the heaviest candidate, drawn last"
    pitch = 76.0
    x0 = R + 58.0
    xe = x0 + pitch * (len(cands) - 1)
    fig, ax = canvas(6.5, xlim=(-R - 4.0, xe + 75.0), ylim=(-R - 40.0, R + 34.0))
    half = math.degrees(math.asin(hatch["size"][1] / 2.0 / R))
    a0, a1 = 90.0 - half, 90.0 + half
    hb = sel["b"] / 2.0
    # the shell in two pieces, from the hatch down to the keel on each side, and the hatch
    _shell(ax, 0.0, R, t, a1, 270.0, (None, -hb), fc=INK, ec=INK, lw=0.6)
    _shell(ax, 0.0, R, t, 270.0, a0 + 360.0, (hb, None), fc=INK, ec=INK, lw=0.6)
    ax.add_patch(Wedge((0.0, 0.0), R, a0, a1, width=t, fc="white", ec=INK, lw=1.0, ls=(0, (3.0, 2.0)), zorder=3))
    cz0 = 1000.0 * (cam["pos"][2] - cam["size"][2] / 2000.0)
    cw, ch = cam["size"][1], cam["size"][2]
    ax.add_patch(opaque(Rectangle((-cw / 2.0, cz0), cw, ch, fc=PART_FILL, ec=INK, lw=1.2, zorder=4)))
    tw, th = tray["size"][1], tray["size"][2]
    ax.add_patch(opaque(Rectangle((-tw / 2.0, zt), tw, th, fc=PART_FILL, ec=INK, lw=1.2, zorder=4)))
    close_to(zt + th, cz0, 1e-9, "the camera sits on its tray")
    assert math.hypot(tw / 2.0, zt) < R - t, "the tray's lower corners are inside the shell"
    ze = -1000.0 * X.keel_edge(sel["b"])
    keel = ax.add_patch(opaque(Rectangle((-hb, ze), sel["b"], sel["h"], fc=PASS_FILL, ec=INK, lw=SELECTED_LW, zorder=5)))
    close_to(math.hypot(hb, ze), R, 1e-9, "the keel's lower edges are on the outer skin")
    close_to(1000.0 * STRUCT["keel_z"] - sel["h"] / 2.0, ze, 1e-9, "the keel of the example sits in the shell")
    assert keel.get_y() + keel.get_height() < zt, "the drawn keel is under the tray"
    text(ax, (0.0, cz0 + ch / 2.0), "camera", fs=FS_LABEL, backing=False)
    text(ax, (0.0, R), "hatch, removable", direction=90, dist=5, fs=FS_SMALL, backing=False)
    text(ax, (0.0, R + 22.0), "Seen from behind, at the camera", direction=90, dist=5, fs=FS_LABEL, backing=False)
    a = math.radians(40.0)
    callout(ax, (R * math.cos(a), R * math.sin(a)), f"balsa shell, {v['shell-t']} mm", at=(R + 10.0, R - 4.0),
            fs=FS_SMALL, ha="left", backing=False)
    ax.plot([0.0, 0.0], [ze - 1, ze - 12], color=INK, lw=0.7, zorder=2.5)
    text(ax, (0.0, ze - 12), f"keel, {sel['b']} × {sel['h']} mm", direction=-90, dist=3, fs=FS_SMALL, backing=False)
    # the candidates, each in its own cut of the shell, against the underside of the tray
    hs = max(r["b"] for r in cands) / 2.0                # the line ends just past the widest strip
    ax.plot([x0 - 46.0, xe + hs + 3.0], [zt, zt], **LIMIT_KW, zorder=2.6)
    text(ax, (x0 - 46.0, zt), "underside of the\ncamera tray", direction=90, dist=5, fs=FS_SMALL, ha="left",
         color=STEEL, backing=False)
    text(ax, (x0 + 1.5 * pitch + 20.0, zt + 30.0), "Keel candidates, lightest first", direction=90, dist=0,
         fs=FS_LABEL, backing=False)
    drawn = {}
    for i, r in enumerate(cands):
        xc = x0 + i * pitch
        hb_ = r["b"] / 2.0
        span = 18.0
        _shell(ax, xc, R, t, 270.0 - span, 270.0, (None, -hb_), fc=INK, ec=INK, lw=0.6)
        _shell(ax, xc, R, t, 270.0, 270.0 + span, (hb_, None), fc=INK, ec=INK, lw=0.6)
        ok = r["fits"] and r["ms_b"] >= 0.0 and r["ms_s"] >= 0.0
        chosen = r is sel
        ze_ = -1000.0 * X.keel_edge(r["b"])
        rect = ax.add_patch(Rectangle((xc - hb_, ze_), r["b"], r["h"], fc=PASS_FILL if ok else FAIL_FILL,
                                      hatch=None if ok else FAIL_HATCH, ec=INK if ok else STEEL,
                                      lw=SELECTED_LW if chosen else 1.2, zorder=5))
        drawn[(r["b"], r["h"])] = (rect.get_y() + rect.get_height() > zt)
        why = "selected" if chosen else ("passes" if ok else ("too deep" if not r["fits"] else "too weak"))
        text(ax, (xc, -R), f"{r['b']} × {r['h']} mm\n{why}", direction=-90, dist=12, fs=FS_SMALL, backing=False)
    assert list(drawn.values()).count(True) == 1, "one drawn strip rises above the tray"
    assert [r["fits"] for r in cands].count(False) == 1
    # the room of the selected strip: from its lower edges to the underside of the tray
    xs = x0 + pitch * (len(cands) - 1)
    ze_s = -1000.0 * X.keel_edge(sel["b"])
    _dim_out(ax, xs, ze_s, zt, f"{v[f'k{sel['b']}x{sel['h']}-room']} mm room", label_x=xs + hs + 9.0)
    trim_canvas(fig)
    save_figure(fig, "p84-keel-section")


def joints():
    """Three joints in schematic, each to its own scale: the wing bolts in tension with the wing's
    couple (from the left side), the tail slot with its two vertical glue lines in shear (from
    behind), and the plate of each main leg on the side of the fuselage, at the leg's root, with its
    bolt pair (from behind)."""
    v = _printed()
    fig, ax = canvas(6.5, xlim=(0.0, 660.0), ylim=(-48.0, 250.0))
    # ---------------------------------------------------------------- the wing bolts, from the left side
    sw = ATTACH["wing_bolt_spacing"] * 1000.0
    root = wing_root_side() * 1000.0
    le = float(root[:, 0].min())
    c = float(root[:, 0].max()) - le
    kw_ = 150.0 / c                                        # drawing units per mm, this panel
    ux = lambda xm: 15.0 + kw_ * (xm - le)
    uz = lambda zm: 120.0 + kw_ * (zm - 1000.0 * X.RF)    # the fuselage top line at 120
    P = np.column_stack([ux(root[:, 0]), uz(root[:, 1])])
    ax.add_patch(opaque(Polygon(P, closed=True, fc=PART_FILL, ec=INK, lw=LW_OUTLINE, zorder=4)))
    zbot = float(P[:, 1].min())
    ztop = float(P[:, 1].max())
    xq = ux(1000.0 * X.X_QC)
    ax.plot([3.0, 188.0], [120.0, 120.0], color=INK, lw=LW_OUTLINE, zorder=3)     # hidden behind the wing root
    pw = kw_ * (sw + 30.0)
    ax.add_patch(opaque(Rectangle((xq - pw / 2.0, zbot - 9.0), pw, 6.0, fc=PART_FILL, ec=INK, lw=1.2, zorder=4)))
    bx = [xq - kw_ * sw / 2.0, xq + kw_ * sw / 2.0]
    for b in bx:
        ax.plot([b, b], [zbot - 12, ztop + 3.0], color=INK, lw=2.4, zorder=6, solid_capstyle="butt")
        ax.add_patch(Rectangle((b - 5.0, ztop + 3.0), 10.0, 3.5, fc=INK, ec=INK, lw=0.6, zorder=6))
    close_to((bx[1] - bx[0]) / kw_, sw, 1e-9, "the drawn bolts are s apart")
    kind_arrow(ax, (xq, zbot - 14.0), (xq, zbot - 62.0), "force")
    text(ax, (xq, zbot - 62.0), "fuselage,\n$L_w - n W_\\mathrm{wing}$", direction=-90, dist=4,
         fs=FS_SMALL)                                     # the hang load of eq-fm-bolt
    # the wing's nose-down couple lifts the trailing edge: the aft bolt is the worse one
    kind_arrow(ax, (bx[1], zbot - 14.0), (bx[1], zbot - 44.0), "force", "$P$", label_dir=0)
    # the bolt spacing just over the bolt heads, its value to the right, over the aft part of the wing
    zd = ztop + 14.0
    dimension(ax, (bx[0], zd), (bx[1], zd), None, extension=False, ticks=False)
    text(ax, (bx[1], zd), f"{v['s-wing-mm']} mm", direction=0, dist=6, fs=FS_LABEL, backing=False)
    # the wing's pitching moment about x_ac, the quarter chord midway between the bolts: a nose-down couple
    # (counterclockwise, nose on the left), on the side of the wing free of other loads, above the spacing
    rm = pt(ax, MAC_R_PT)
    zc = zd + 6.0
    moment_arrow(ax, (xq, zc), rm, 90.0 - ARC / 2.0, 90.0 + ARC / 2.0, None)
    text(ax, (xq, zc + rm), "$M_{ac}$,\nnose-down", direction=90, dist=6, fs=FS_SMALL)
    close_to(xq, 0.5 * (bx[0] + bx[1]), 1e-9, "the couple is centered at x_ac, between the bolts")
    assert zc + rm * math.sin(math.radians(90.0 - ARC / 2.0)) > zd + pt(ax, 9.0), "the arc's ends clear the spacing"
    text(ax, (95.0, -30.0), "Wing bolts,\nfrom the left", fs=FS_LABEL, backing=False)
    # ---------------------------------------------------------------- the tail slot, from behind
    cx, cz = 318.0, 85.0
    kt = 1.6                                               # drawing units per mm, this panel
    Rt = 36.0 * kt                                         # the tailcone drawn about 72 mm across (schematic)
    tt = max(2.5, kt * STRUCT["shell_t"])
    ax.add_patch(opaque(Wedge((cx, cz), Rt, 0.0, 360.0, width=tt, fc=INK, ec=INK, lw=0.6, zorder=3)))
    gh = kt * num(v["glue-h"])
    dt = 5.0                                               # the doubler, drawn only
    ts = 8.0                                               # the stabilizer, drawn only
    sx = Rt + 52.0                                         # the stabilizer drawn this far out on each side
    ax.add_patch(opaque(Rectangle((cx - sx, cz - ts / 2.0), 2.0 * sx, ts, fc=PART_FILL, ec=INK,
                                  lw=LW_OUTLINE, zorder=5)))
    glue = []
    for sgn in (-1.0, 1.0):
        xw = cx + sgn * (Rt - tt)
        ax.add_patch(opaque(Rectangle((xw - (dt if sgn > 0 else 0.0), cz - gh / 2.0), dt, gh, fc=PART_FILL, ec=INK,
                                      lw=1.0, zorder=5.5)))
        glue.append(ax.plot([xw, xw], [cz - gh / 2.0, cz + gh / 2.0], color=INK, lw=3.4, zorder=6,
                            solid_capstyle="butt")[0])
        # the tail load, shared by the two halves of the stabilizer: a download on each
        xa = cx + sgn * (Rt + 30.0)
        kind_arrow(ax, (xa, cz + ts / 2.0 + 46.0), (xa, cz + ts / 2.0), "force")
        text(ax, (xa, cz + ts / 2.0 + 46.0), "$L_t/2$", direction=90, dist=5, fs=FS_LABEL)
    close_to(np.ptp(glue[0].get_ydata()) / kt, num(v["glue-h"]), 1e-9, "the glue lines are drawn 20 mm high")
    callout(ax, (cx - Rt + tt + 1.5, cz - gh / 2.0), "glue line", at=(cx + 2.0, cz - 26), fs=FS_SMALL,
            ha="center", backing=False)
    text(ax, (cx - sx + 8.0, cz - ts / 2.0), "stabilizer", direction=-90, dist=5, fs=FS_SMALL, backing=False)
    text(ax, (cx, -30.0), "Tail slot,\nfrom behind", fs=FS_LABEL, backing=False)
    # ---------------------------------------------------------------- the main leg plates, from behind
    kg = 1.3                                               # drawing units per mm, this panel
    gx, gz = 545.0, 110.0                                  # the fuselage axis
    Rf = kg * 1000.0 * X.RF
    ax.add_patch(opaque(Wedge((gx, gz), Rf, 0.0, 360.0, width=max(2.5, kg * 1000.0 * STRUCT["shell_t"]), fc=INK,
                              ec=INK, lw=0.6, zorder=3)))
    yr, zr = X.Y_ROOT_M * 1000.0, GEAR["z_root_m"] * 1000.0
    close_to(math.hypot(yr, zr), 1000.0 * X.RF, 1e-9, "the root of the leg is on the skin, as on page 8.3")
    nrm = np.array([yr, zr]) / math.hypot(yr, zr)          # out of the skin at the root, right side
    sg = num(v["s-gear-mm"])
    leg = X.main_leg()
    L_p, w_p, stub_len = kg * (sg + 24.0), 5.0, 46.0
    for side in (-1.0, 1.0):                               # a plate on each side, at its leg's root
        rt = np.array([gx + side * kg * yr, gz + kg * zr])
        n_s = np.array([side * nrm[0], nrm[1]])
        t_s = np.array([-side * nrm[1], nrm[0]])                      # along the skin, upward on both sides
        assert t_s[1] > 0.0
        corners = [rt - t_s * L_p / 2.0, rt + t_s * L_p / 2.0, rt + t_s * L_p / 2.0 + n_s * w_p,
                   rt - t_s * L_p / 2.0 + n_s * w_p]
        ax.add_patch(opaque(Polygon(corners, closed=True, fc=PART_FILL, ec=INK, lw=1.2, zorder=4)))
        bolts = []
        for e in (-1.0, 1.0):
            pb = rt + e * t_s * kg * sg / 2.0
            ax.plot([pb[0] - 8.0 * n_s[0], pb[0] + (w_p + 3.0) * n_s[0]],
                    [pb[1] - 8.0 * n_s[1], pb[1] + (w_p + 3.0) * n_s[1]], color=INK, lw=2.4, zorder=6,
                    solid_capstyle="butt")
            bolts.append(pb)
        u = np.array([side * leg["a_y"], -leg["h"]]) / leg["ell"]
        st = rt + n_s * w_p
        stub = st + u * stub_len
        ax.plot([st[0], stub[0]], [st[1], stub[1]], color=INK, lw=3.0, zorder=5, solid_capstyle="butt")
        if side < 0:
            text(ax, tuple(stub), "main leg", direction=180, dist=6, fs=FS_SMALL, backing=False)
        else:
            root_r, n_r, gb = rt, n_s, bolts
    close_to(np.hypot(*(gb[1] - gb[0])) / kg, sg, 1e-9, "the drawn plate bolts are s apart")
    # the root moment of the right leg: counterclockwise from behind (the wheel is pushed up), so the plate's
    # upper end bears on the skin and its lower bolt pulls out
    tin = math.degrees(math.atan2(-n_r[1], -n_r[0]))       # the inward normal
    r_m = 26
    moment_arrow(ax, tuple(root_r), r_m, -30.0, 35.0, None)
    a = math.radians(-22.0)
    text(ax, (root_r[0] + r_m * math.cos(a), root_r[1] + r_m * math.sin(a)), "$M$", direction=-22.0, dist=5,
         fs=FS_LABEL)
    low = gb[0] if gb[0][1] < gb[1][1] else gb[1]
    kind_arrow(ax, tuple(low + n_r * 9.0), tuple(low + n_r * 34.0), "force", "$P$", label_dir=-120)
    dimension(ax, tuple(gb[0]), tuple(gb[1]), None, offset=34.0, extension=True, ticks=False)
    text(ax, tuple(0.5 * (gb[0] + gb[1]) - n_r * 34.0), f"{v['s-gear-mm']} mm", direction=tin, dist=5,
         fs=FS_LABEL, backing=False)
    text(ax, (gx, -30.0), "Main leg plates,\nfrom behind", fs=FS_LABEL, backing=False)
    trim_canvas(fig)
    save_figure(fig, "p84-joints")


def make_all():
    loads()
    shear_moment()
    keel_section()
    joints()


# ===================================================================== printed values
SKIP = set()                    # computed, not printed


def values():
    """Every number page 8.4 prints."""
    for k, val in _printed().items():
        if k not in SKIP:
            record(TAG, k, val)

"""Figures and values of 8.2 The wing and the tail as beams (notes/chapter-8/wing-and-tail.md).

Six figures: Schrenk's approximation of the spanwise lift of the example wing, the five points
of the V-n diagram the wing is checked at, the running load, shear, bending moment and torque
along the semi-span, the selection of the wing spar (bending, shear and stiffness), the lift
coefficient full elevator and full rudder demand from their tails against the stall of the
surface, and the side load of the fin in a rear view. The wing loads and the spar candidates are
computed in chapter_8/example.py (balance_load(), wing(), tail()); every number of a worked step
is recomputed here from the digits the page prints before it, so a student who repeats the step
gets the printed result.
"""
import math
import os

import numpy as np
from matplotlib.patches import Polygon, Circle, Rectangle

from chapter_8.style import *
from chapter_8 import example as X
from chapter_8.example import VN, MAT, STRUCT, num
from chapter_8 import p81_loads_and_vn_diagram as P81
from chapter_2.example import EX

TAG = "p82"
PAGE_MATERIALS = ("spruce", "birch plywood", "balsa", "aluminum 6061-T6", "carbon tube", "music wire")
# The two curves of the spanwise plots: black solid, point 4 (the governing point); blue dashed,
# point 5. Never the limit look (steel dash-dot), which marks an allowable.
GOV_KW = series_kw(0, linewidth=2.0)
OTHER_KW = series_kw(1, linewidth=1.8)
BAND_FILL = "#E8E8E8"          # light gray: the band beyond the stall of a tail surface


def _elliptic_tip(F, s, EI):
    """Tip deflection of a cantilever of span s carrying F with an elliptical spanwise load."""
    y = np.linspace(0.0, s, 4001)
    w = np.sqrt(np.clip(1.0 - (y / s) ** 2, 0.0, None))
    w *= F / float(np.trapezoid(w, y))
    M = X.tip_integral(X.tip_integral(w, y), y)
    return float(X.deflection(M, EI, y)[-1])


# ================================================================================ values
def _printed():
    """Every number page 8.2 prints, each from the printed digits before it."""
    v = {}
    w, t = X.wing(), X.tail()
    mp = X.mass_properties()
    p1 = P81._printed()
    for k in ("W0", "npos", "nneg", "VA", "VC", "VD", "qA", "qC", "qD", "FS", "g"):
        v[k] = p1[k]
    v["S"] = fmt_dec(X.S, 3)
    v["b"] = fmt_dec(X.B, 2)
    v["s"] = fmt_dec(X.SEMI, 3)
    v["cr"], v["ct"] = fmt_dec(X.CR, 3), fmt_dec(X.CT, 3)
    v["lam"] = fmt_dec(X.GEO["taper"], 2)
    v["Cm0"] = fmt_dec(X.CM0, 2, minus="−")
    v["mac"] = fmt_dec(X.MAC, 3)
    v["xac"] = fmt_dec(X.X_AC, 1)
    v["lt"] = fmt_dec(X.X_T - X.X_AC, 2)
    close_to(num(v["xac"]), X.X_AC, 1e-12, "x_ac has one decimal")
    cases = w["cases"]
    assert [c["name"] for c in cases] == ["Corner at V_A", "Cruise, 1 g", "Positive limit at V_C",
                                          "Positive limit at V_D", "Negative limit at V_C"]
    assert w["governing"] == w["defl_case"] == "Positive limit at V_D"
    # ---- the balance load at point 4 and the wing lift nW - L_t (the loaded CG of page 8.6)
    x_cg = mp["Loaded"]["cg"][0]
    close_to(x_cg, t["x_cg"], 1e-12, "the tail and the wing use the same CG")
    v["xcg"] = fmt_dec(x_cg, 6)
    v["nW"] = fmt_dec(num(v["npos"]) * num(v["W0"]), 3)
    v["nW-arm"] = fmt_dec(num(v["nW"]) * (num(v["xcg"]) - num(v["xac"])), 4)
    v["W-arm"] = fmt_dec(num(v["W0"]) * (num(v["xcg"]) - num(v["xac"])), 4)    # level flight, n = 1
    for key, q in (("A", "qA"), ("C", "qC"), ("D", "qD")):
        v[f"Mac-{key}"] = fmt_dec(num(v[q]) * num(v["S"]) * num(v["mac"]) * num(v["Cm0"]), 4, minus="−")
    v["Lt-D"] = fmt_dec((num(v["nW-arm"]) + num(v["Mac-D"])) / num(v["lt"]), 2, minus="−")
    c4 = cases[3]
    close_to(num(v["Lt-D"]), c4["Lt"], 0.006, "the tail load at point 4")
    assert c4["Lt"] < 0.0, "a download"
    v["Lw-D"] = fmt_dec(num(v["nW"]) - num(v["Lt-D"]), 3)
    close_to(num(v["Lw-D"]), c4["Lw"], 0.0015, "the wing lift at point 4")
    v["Lw-pct"] = fmt_dec(100.0 * (num(v["Lw-D"]) / num(v["nW"]) - 1.0), 1)
    # ---- the running load and the root shear at point 4
    # the planform of the printed root chord, taper and semi-span has 0.17 % less area than S, the
    # ellipse has S: twice the integral of the Schrenk chord is their mean, and k = L_w / that
    v["Sp"] = fmt_dec(num(v["cr"]) * (1.0 + num(v["lam"])) * num(v["s"]), 6)
    v["S2cs"] = fmt_dec(0.5 * (num(v["Sp"]) + num(v["S"])), 6)
    y_ = X.y_grid()
    close_to(num(v["S2cs"]), 2.0 * X._trapz(X.schrenk(y_)[0], y_), 1e-6, "twice the integral of c_s")
    v["k"] = fmt_dec(num(v["Lw-D"]) / num(v["S2cs"]), 2)
    close_to(num(v["k"]), w["cases"][3]["L"]["k"], 0.006, "k, as the code uses it")
    v["V0"] = fmt_dec(num(v["Lw-D"]) / 2.0, 2)
    close_to(num(v["V0"]), c4["V0"], 0.006, "root shear at point 4")
    # ---- the root bending moment by hand: the centroid of the Schrenk load
    s, lam = num(v["s"]), num(v["lam"])
    v["yt"] = fmt_dec(s * (1.0 + 2.0 * lam) / (3.0 * (1.0 + lam)), 4)
    v["ye"] = fmt_dec(4.0 * s / (3.0 * math.pi), 4)
    v["ybar"] = fmt_dec(0.5 * (num(v["yt"]) + num(v["ye"])), 4)
    v["M0-hand"] = fmt_dec(num(v["V0"]) * num(v["ybar"]), 2)
    close_to(num(v["M0-hand"]), c4["M0"], 0.006, "the hand root moment")
    # ---- the inertia relief left out: the wing panels and the spar of page 8.6, spread like the chord
    mt = {r["name"]: r for r in X.mass_table()}
    v["m-panels"] = fmt_dec(mt["Wing panels"]["m"] / 1000.0, 3)
    v["m-spar"] = fmt_dec(mt["Wing spar"]["m"] / 1000.0, 4)
    v["mw"] = fmt_dec(num(v["m-panels"]) + num(v["m-spar"]), 3)
    v["dM"] = fmt_dec(num(v["npos"]) * num(v["mw"]) * num(v["g"]) / 2.0 * num(v["yt"]), 2)
    v["dM-pct"] = fmt_dec(100.0 * num(v["dM"]) / num(v["M0-hand"]), 0)
    # ---- the torque: q Cm0 times the integral of c^2
    v["c2"] = fmt_dec(s * num(v["cr"]) ** 2 * (1.0 + lam + lam ** 2) / 3.0, 5)
    for key, q, i in (("T0-A", "qA", 0), ("T0-C", "qC", 2), ("T0-D", "qD", 3)):
        v[key] = fmt_dec(num(v[q]) * num(v["Cm0"]) * num(v["c2"]), 3, minus="−")
        close_to(num(v[key]), cases[i]["T0"], 6e-4, f"torque {key}")
    # ---- the table of the five points, from the integration
    for i, c in enumerate(cases):
        v[f"Lt-{i + 1}"] = fmt_dec(c["Lt"], 2, minus="−")
        v[f"V0-{i + 1}"] = fmt_dec(c["V0"], 2, minus="−")
        v[f"M0-{i + 1}"] = fmt_dec(c["M0"], 3, minus="−")
        v[f"T0-{i + 1}"] = fmt_dec(c["T0"], 3, minus="−")
    assert v["V0-4"] == v["V0"] and v["Lt-4"] == fmt_dec(num(v["Lt-D"]), 2, minus="−")
    assert max(abs(c["M0"]) for c in cases) == abs(c4["M0"]), "point 4 also bends the wing most"
    # ---- the section of the selected tube and its stresses at point 4
    sel = w["sel"]
    do, di = sel["do"], sel["di"]
    assert sel["mode"] == "bending" and sel["case_b"] == sel["case_s"] == "Positive limit at V_D"
    v["do"], v["di"] = str(do), str(di)
    v["A"] = fmt_dec(math.pi / 4.0 * (do ** 2 - di ** 2), 2)
    v["I"] = fmt_dec(math.pi / 64.0 * (do ** 4 - di ** 4), 2)
    v["Z"] = fmt_dec(2.0 * num(v["I"]) / do, 3)
    v["J"] = fmt_dec(2.0 * num(v["I"]), 2)
    v["r"] = fmt_dec(do / 2.0, 0)
    close_to(num(v["Z"]) * 1e-9, sel["sec"]["Z"], 1e-11, "Z")
    mat = MAT[STRUCT["spar_material"]]
    v["sig-cf"] = fmt_dec(mat["sig"] / 1e6, 0)
    v["tau-cf"] = fmt_dec(mat["tau"] / 1e6, 0)
    v["sb"] = fmt_dec(num(v["FS"]) * num(v["M0-4"]) * 1000.0 / num(v["Z"]), 1)
    v["ms-b"] = fmt_dec(num(v["sig-cf"]) / num(v["sb"]) - 1.0, 3)
    close_to(num(v["sb"]), sel["sb"] / 1e6, 0.06, "bending stress")
    close_to(num(v["ms-b"]), sel["ms_b"], 6e-4, "bending margin of the selected spar")
    v["tt"] = fmt_dec(num(v["FS"]) * abs(num(v["T0-D"])) * 1000.0 * num(v["r"]) / num(v["J"]), 2)
    v["tv"] = fmt_dec(2.0 * num(v["FS"]) * num(v["V0"]) / num(v["A"]), 2)
    v["ts"] = fmt_dec(num(v["tt"]) + num(v["tv"]), 2)
    v["ms-s"] = fmt_dec(num(v["tau-cf"]) / num(v["ts"]) - 1.0, 3)
    close_to(num(v["tt"]), sel["tt"] / 1e6, 0.006, "torsional shear")
    close_to(num(v["tv"]), sel["tv"] / 1e6, 0.006, "transverse shear")
    close_to(num(v["ms-s"]), sel["ms_s"], 6e-4, "shear margin of the selected spar")
    assert num(v["ms-b"]) < num(v["ms-s"]), "bending governs"
    v["rho-cf"] = fmt_dec(mat["rho"], 0)
    v["E-cf"] = fmt_dec(mat["E"] / 1e9, 0)
    v["mass-kg"] = fmt_dec(num(v["rho-cf"]) * num(v["A"]) * 1e-6 * num(v["b"]), 4)
    close_to(num(v["mass-kg"]) * 1000.0, sel["mass_g"], 0.06, "spar mass")
    assert v["mass-kg"] == v["m-spar"], "the spar of the mass table is this tube"
    v["EI"] = fmt_dec(num(v["E-cf"]) * 1e9 * num(v["I"]) * 1e-12, 2)
    v["tip-lim"] = fmt_dec(STRUCT["tip_limit"], 2)
    v["tip-lim-pct"] = fmt_dec(100.0 * STRUCT["tip_limit"], 0)
    v["tip-lim-mm"] = fmt_dec(num(v["tip-lim"]) * num(v["s"]) * 1000.0, 1)
    v["tip"] = fmt_dec(1000.0 * sel["tip"], 1)
    v["tip-pct"] = fmt_dec(100.0 * sel["tip_share"], 2)
    assert num(v["tip"]) < num(v["tip-lim-mm"])
    # ---- the candidate table, in order of mass
    order = sorted(range(len(w["rows"])), key=lambda i: w["rows"][i]["mass_g"])
    for j, i in enumerate(order):
        r = w["rows"][i]
        v[f"c{j}-name"] = f"{r['do']} × {r['di']}"
        v[f"c{j}-m"] = fmt_dec(r["mass_g"], 1)
        v[f"c{j}-sb"] = fmt_dec(r["sb"] / 1e6, 1)
        v[f"c{j}-msb"] = fmt_dec(r["ms_b"], 3, minus="−")
        v[f"c{j}-ts"] = fmt_dec(r["ts"] / 1e6, 2)
        v[f"c{j}-mss"] = fmt_dec(r["ms_s"], 3, minus="−")
        v[f"c{j}-tip-pct"] = fmt_dec(100.0 * r["tip_share"], 2)
        if (r["do"], r["di"]) == (do, di):
            assert v[f"c{j}-msb"] == v["ms-b"] and v[f"c{j}-mss"] == v["ms-s"] and v[f"c{j}-tip-pct"] == v["tip-pct"]
            assert v[f"c{j}-m"] == fmt_dec(num(v["mass-kg"]) * 1000.0, 1) and v[f"c{j}-sb"] == v["sb"]
    # ---- the horizontal tail, symmetric
    v["St"], v["Sv"] = fmt_dec(X.ST, 4), fmt_dec(X.SV, 4)
    v["eta"] = fmt_dec(STRUCT["eta_t"], 2)
    v["aT"], v["aV"] = fmt_dec(X.AT, 2), fmt_dec(X.AV, 2)
    v["tau-e"], v["tau-r"] = fmt_dec(X.TAU_E, 3), fmt_dec(X.TAU_R, 3)
    v["de"], v["dr"] = fmt_dec(X.DE_UP, 0), fmt_dec(X.DR, 0)
    v["de-rad"] = fmt_dec(math.radians(num(v["de"])), 4)
    v["dr-rad"] = fmt_dec(math.radians(num(v["dr"])), 4)
    v["CLt"] = fmt_dec(STRUCT["CLmax_t"], 1)
    v["el"] = fmt_dec(num(v["aT"]) * num(v["tau-e"]) * num(v["de-rad"]), 3)
    v["ru"] = fmt_dec(num(v["aV"]) * num(v["tau-r"]) * num(v["dr-rad"]), 3)
    for key, q, row in (("A", "qA", 0), ("C", "qC", 1), ("D", "qD", 2)):
        qq = num(v[q])
        # full nose-up elevator from level flight (14 CFR 23.423(b) pairs it with n = 1) and at n+:
        # the larger download governs, and with the CG aft of the aerodynamic center it is level flight
        v[f"bal-{key}"] = fmt_dec((num(v["W-arm"]) + num(v[f"Mac-{key}"])) / num(v["lt"]), 2, minus="−")
        v[f"inc-{key}"] = fmt_dec(-qq * num(v["St"]) * num(v["eta"]) * num(v["el"]), 2, minus="−")
        v[f"lin-{key}"] = fmt_dec(num(v[f"bal-{key}"]) + num(v[f"inc-{key}"]), 2, minus="−")
        v[f"cap-{key}"] = fmt_dec(qq * num(v["St"]) * num(v["eta"]) * num(v["CLt"]), 2)
        r = t["sym"][row]
        assert r["n"] == 1.0 and abs(r["lin_1"]) > abs(r["lin_n"]), f"level flight gives the larger download at {key}"
        assert r["capped"] == (abs(num(v[f"lin-{key}"])) > num(v[f"cap-{key}"])), f"the cap at {key}"
        v[f"des-{key}"] = fmt_dec(-num(v[f"cap-{key}"]), 2, minus="−") if r["capped"] else v[f"lin-{key}"]
        close_to(num(v[f"des-{key}"]), r["Lh"], 0.03, f"design load at {key}")
        close_to(num(v[f"bal-{key}"]), r["bal"], 0.006, f"balance load at {key}")
        close_to(num(v[f"inc-{key}"]), r["inc"], 0.03, f"elevator increment at {key} (tau_e printed to 3 digits)")
        close_to(num(v[f"cap-{key}"]), r["cap"], 0.006, f"tail cap at {key}")
    assert v["Lt-4"] == fmt_dec(t["sym"][2]["bal_n"], 2, minus="−"), "the wing and the n+ pairing use one balance load"
    assert num(v["bal-D"]) < num(v["Lt-D"]) < 0.0, "level flight needs the larger download"
    v["CLh-A"] = fmt_dec(abs(num(v["lin-A"])) / num(v["cap-A"]) * num(v["CLt"]), 2)
    v["CLh-D"] = fmt_dec(abs(num(v["lin-D"])) / num(v["cap-D"]) * num(v["CLt"]), 2)
    v["sh"] = fmt_dec(X.BT / 2.0, 3)
    v["bt"] = fmt_dec(X.BT, 3)
    v["Mh"] = fmt_dec(4.0 / (3.0 * math.pi) * num(v["cap-D"]) / 2.0 * num(v["sh"]), 3)
    close_to(num(v["Mh"]), t["M_h"], 6e-4, "root moment of the horizontal tail")
    # ---- the fin, full rudder at V_D
    v["Ylin"] = fmt_dec(num(v["qD"]) * num(v["Sv"]) * num(v["eta"]) * num(v["ru"]), 2)
    v["Ycap"] = fmt_dec(num(v["qD"]) * num(v["Sv"]) * num(v["eta"]) * num(v["CLt"]), 2)
    close_to(num(v["Ylin"]), t["Y_lin"], 0.02, "fin side load")
    close_to(num(v["Ycap"]), t["Y_cap"], 0.006, "fin cap")
    assert num(v["Ylin"]) < num(v["Ycap"])
    v["hv"] = fmt_dec(X.HV, 3)
    v["Mv"] = fmt_dec(4.0 / (3.0 * math.pi) * num(v["Ylin"]) * num(v["hv"]), 3)
    close_to(num(v["Mv"]), t["M_v"], 0.003, "fin root moment")
    # ---- tail spar candidates, from the printed moments
    rows = []
    for do_, di_ in STRUCT["tail_candidates"]:
        Zt = fmt_dec(2.0 * (math.pi / 64.0 * (do_ ** 4 - di_ ** 4)) / do_, 3)
        sh_ = fmt_dec(num(v["FS"]) * num(v["Mh"]) * 1000.0 / num(Zt), 1)
        sv_ = fmt_dec(num(v["FS"]) * num(v["Mv"]) * 1000.0 / num(Zt), 1)
        msh = fmt_dec(num(v["sig-cf"]) / num(sh_) - 1.0, 3, minus="−")
        msv = fmt_dec(num(v["sig-cf"]) / num(sv_) - 1.0, 3, minus="−")
        mpm = fmt_dec(1000.0 * MAT["carbon tube"]["rho"] * math.pi / 4.0 * (do_ ** 2 - di_ ** 2) * 1e-6, 2)
        rows.append((do_, di_, Zt, sh_, msh, sv_, msv, mpm))
    for i, (do_, di_, Zt, sh_, msh, sv_, msv, mpm) in enumerate(rows):
        v[f"t{i}-name"] = f"rod {do_}" if di_ == 0 else f"tube {do_} × {di_}"
        v[f"t{i}-Z"], v[f"t{i}-sh"], v[f"t{i}-msh"] = Zt, sh_, msh
        v[f"t{i}-sv"], v[f"t{i}-msv"], v[f"t{i}-m"] = sv_, msv, mpm
        close_to(num(msh), t["rows_h"][i]["ms"], 0.0015, "tail candidate margin")
        close_to(num(msv), t["rows_v"][i]["ms"], 0.0015, "fin candidate margin")
    ok = [r for r in rows if num(r[4]) >= 0.0 and num(r[6]) >= 0.0]
    best = min(ok, key=lambda r: num(r[7]))
    assert (best[0], best[1]) == (t["sel_h"]["do"], t["sel_h"]["di"]) == (t["sel_v"]["do"], t["sel_v"]["di"])
    v["tsel"] = f"{best[0]} × {best[1]}"
    # the tail spars at limit load: tip deflection of the selected tube against the wing's 12 % limit
    EIt = mat["E"] * t["sel_h"]["sec"]["I"]
    tip_h = _elliptic_tip(abs(t["design"]["Lh"]) / 2.0, t["s_h"], EIt)
    tip_v = _elliptic_tip(t["Yv"], X.HV, EIt)
    v["tip-h"], v["tip-v"] = fmt_dec(1000.0 * tip_h, 1), fmt_dec(1000.0 * tip_v, 1)
    v["tip-h-pct"] = fmt_dec(100.0 * tip_h / t["s_h"], 1)
    v["tip-v-pct"] = fmt_dec(100.0 * tip_v / X.HV, 1)
    assert max(tip_h / t["s_h"], tip_v / X.HV) < STRUCT["tip_limit"], "the tail spars pass the stiffness limit"
    # ---- the tailcone: torsion with the transverse shear of the side load, and lateral bending
    v["rf"] = fmt_dec(X.RF, 2)
    v["zcp"] = fmt_dec(num(v["rf"]) + 4.0 * num(v["hv"]) / (3.0 * math.pi), 4)
    close_to(num(v["zcp"]), t["z_cp"], 6e-5, "z_cp")
    v["T"] = fmt_dec(num(v["Ylin"]) * num(v["zcp"]), 3)
    v["xv"] = fmt_dec(X.X_V, 2)
    v["xtc"] = fmt_dec(num(v["xac"]) + 0.75 * num(v["cr"]), 4)
    close_to(num(v["xtc"]), STRUCT["tailcone_x"], 1e-9, "tailcone station")
    v["ltc"] = fmt_dec(num(v["xv"]) - num(v["xtc"]), 4)
    v["Ml"] = fmt_dec(num(v["Ylin"]) * num(v["ltc"]), 2)
    # (the fin load printed from printed digits is 0.04 % above the code's: the same share here)
    close_to(num(v["T"]), t["T_tc"], 0.01, "tailcone torque")
    close_to(num(v["Ml"]), t["M_l"], 0.015, "tailcone bending")
    v["t-mm"] = fmt_dec(1000.0 * STRUCT["shell_t"], 0)
    v["rf-mm"] = fmt_dec(1000.0 * X.RF, 0)
    v["Rm"] = fmt_dec(num(v["rf-mm"]) - num(v["t-mm"]) / 2.0, 0)
    v["Am"] = fmt_dec(math.pi * num(v["Rm"]) ** 2, 0)
    v["Zs"] = fmt_dec(math.pi * num(v["Rm"]) ** 2 * num(v["t-mm"]), 0)
    v["Aring"] = fmt_dec(2.0 * math.pi * num(v["Rm"]) * num(v["t-mm"]), 1)
    v["tau-tc"] = fmt_dec(num(v["FS"]) * num(v["T"]) * 1000.0 / (2.0 * num(v["t-mm"]) * num(v["Am"])), 3)
    v["tau-v"] = fmt_dec(2.0 * num(v["FS"]) * num(v["Ylin"]) / num(v["Aring"]), 3)
    v["tau-sum"] = fmt_dec(num(v["tau-tc"]) + num(v["tau-v"]), 3)
    v["sig-tc"] = fmt_dec(num(v["FS"]) * num(v["Ml"]) * 1000.0 / num(v["Zs"]), 3)
    bal = MAT[STRUCT["shell_material"]]
    v["sig-ba"], v["tau-ba"] = fmt_dec(bal["sig"] / 1e6, 0), fmt_dec(bal["tau"] / 1e6, 0)
    v["ms-tc-b"] = fmt_dec(num(v["sig-ba"]) / num(v["sig-tc"]) - 1.0, 1)
    v["ms-tc-s"] = fmt_dec(num(v["tau-ba"]) / num(v["tau-sum"]) - 1.0, 2)
    close_to(num(v["tau-v"]), t["tau_v"] / 1e6, 6e-4, "transverse shear in the tailcone")
    close_to(num(v["ms-tc-s"]), t["ms_tc_s"], 0.006, "tailcone shear margin")
    close_to(num(v["ms-tc-b"]), t["ms_tc_b"], 0.06, "tailcone bending margin")
    assert num(v["ms-tc-s"]) < num(v["ms-tc-b"]), "shear governs the tailcone"
    # ---- the materials table (invented, round values): the materials the chapter uses, and one
    # aluminum alloy a team is likely to try
    for i, name in enumerate(PAGE_MATERIALS):
        m = MAT[name]
        v[f"m{i}-E"] = fmt_dec(m["E"] / 1e9, 1 if m["E"] % 1e9 else 0)
        v[f"m{i}-sig"] = fmt_dec(m["sig"] / 1e6, 0)
        v[f"m{i}-tau"] = "not used" if m["tau"] is None else fmt_dec(m["tau"] / 1e6, 0)
        v[f"m{i}-rho"] = fmt_dec(m["rho"], 0)
    assert v[f"m{PAGE_MATERIALS.index('carbon tube')}-tau"] == v["tau-cf"]
    return v


# ================================================================================ figures
def schrenk_figure():
    """The planform chord, the ellipse of the same area, and their mean along the semi-span."""
    y = X.y_grid()
    cs, ce = X.schrenk(y)
    c = X.chord_y(y)
    fig, ax = data_axes(6.7, 3.9, grid=False)
    fig.subplots_adjust(left=0.11, right=0.97, bottom=0.15, top=0.97)
    l_c = ax.plot(y, c, zorder=3, **series_kw(1, linewidth=1.6))[0]
    l_e = ax.plot(y, ce, zorder=3, **series_kw(2, linewidth=1.8))[0]
    l_s = ax.plot(y, cs, zorder=4, **series_kw(0, linewidth=2.4))[0]
    ax.set_xlim(0.0, 0.93)
    ax.set_ylim(0.0, 0.36)
    ax.set_yticks([0.0, 0.1, 0.2, 0.3])
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: f"{t:.1f}"))
    ax.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8])
    ax.set_xlabel("Distance from the centerline $y$, m")
    ax.set_ylabel("Chord, m")
    # near the root the ellipse is the top curve: its name above it; the three tip ends named at the tip
    text(ax, (0.30, 0.302), "ellipse of the same area", fs=FS_SMALL, color=series_text(2), backing=False)
    s_ = X.SEMI
    text(ax, (s_, float(c[-1])), "planform chord", direction=0, dist=6, fs=FS_SMALL, color=series_text(1),
         backing=False)
    text(ax, (s_, float(cs[-1])), "$c_s$: half the\ntip chord", direction=0, dist=6, fs=FS_SMALL, backing=False)
    close_to(2.0 * float(np.sum(0.5 * (ce[1:] + ce[:-1]) * np.diff(y))), X.S, 2e-4, "the ellipse has the wing area")
    # measured from the drawing: the Schrenk curve ends at half the tip chord, the ellipse at zero
    close_to(float(l_s.get_ydata()[-1]), 0.5 * float(l_c.get_ydata()[-1]), 1e-9, "c_s at the tip")
    close_to(float(l_e.get_ydata()[-1]), 0.0, 1e-9, "the ellipse at the tip")
    save_figure(fig, "p82-schrenk")


def _on_outline(P, pt, tol=1e-9):
    """Distance from pt to the closed polyline P is below tol."""
    a, b = P, np.roll(P, -1, axis=0)
    ab = b - a
    t = np.clip(np.einsum("ij,ij->i", pt - a, ab) / np.maximum(np.einsum("ij,ij->i", ab, ab), 1e-30), 0.0, 1.0)
    d = np.hypot(*(a + t[:, None] * ab - pt).T)
    return float(d.min()) < tol


def five_points():
    """The five points of the envelope where the wing loads are compared, on the axes of page 8.1."""
    vn = X.vn()
    fig, ax = data_axes(6.7, 5.0, grid=False)
    fig.subplots_adjust(left=0.085, right=0.975, bottom=0.11, top=0.98)
    P81._vn_axes(ax)
    P81.envelope(ax)
    pts = [(n_, V_) for _, n_, V_ in X.wing_points()]
    names = ["1 corner", "2 cruise, 1 g", "3 $n^+$ at $V_C$", "4 $n^+$ at $V_D$", "5 $n^-$ at $V_C$"]
    where = [(160, 8), (0, 9), (70, 9), (110, 9), (-35, 10)]
    for k, ((n_, V_), name, (d, dist)) in enumerate(zip(pts, names, where)):
        ax.plot([V_], [n_], "o", ms=MS_POINT + 1.0, mfc=INK, mec=INK, mew=1.2, zorder=7)
        text(ax, (V_, n_), name, direction=d, dist=dist, fs=FS_LABEL, backing=HIGHLIGHT if k == 1 else False)
    P81._speed_names(ax, vn, [("$V_A$", vn["VA"], vn["nneg"], "l"), ("$V_C$", vn["VC"], vn["nneg"], "r"),
                              ("$V_D$", vn["VD"], vn["nneg"], "c")])
    # measured: points 1, 3, 4 and 5 lie on the envelope's boundary; point 2 inside it
    P = P81.envelope_outline()
    on = [_on_outline(P, np.array([V_, n_]), 1e-6) for n_, V_ in pts]
    assert on == [True, False, True, True, True], on
    save_figure(fig, "p82-five-points")


def wing_loads_figure():
    """Running load, shear, bending moment and torque along the semi-span, at the governing point 4
    and at point 5, with the root values of point 4 that the page checks by hand marked."""
    v = _printed()
    w = X.wing()
    c4, c5 = w["cases"][3], w["cases"][4]
    fig, axs = data_axes(6.7, 8.6, nrows=4, grid=False, sharex=True)
    fig.subplots_adjust(left=0.13, right=0.975, bottom=0.065, top=0.985, hspace=0.16)
    rows = [("w", "Running load\n$w$, N/m"), ("V", "Shear $V$, N"), ("M", "Bending\nmoment $M$, N·m"),
            ("T", "Torque $T$, N·m")]
    for ax, (key, lab) in zip(axs, rows):
        ax.plot(c4["L"]["y"], c4["L"][key], zorder=4, **GOV_KW)
        ax.plot(c5["L"]["y"], c5["L"][key], zorder=3.5, **OTHER_KW)
        ax.axhline(0.0, color=INK, lw=0.8, zorder=1.5)
        ax.set_ylabel(lab, fontsize=FS_LABEL)
        ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: f"{t:,.0f}".replace("-", "−")))
    axs[-1].set_xlim(0.0, 0.76)
    axs[-1].set_xlabel("Distance from the centerline $y$, m")
    # the curves named in every panel, each label in clear space beside its own curve
    for ax, (x4, y4), (x5, y5), n4, n5 in (
            (axs[0], (0.42, 140.0), (0.42, -64.0), "point 4: $n^+$ at $V_D$", "point 5: $n^-$ at $V_C$"),
            (axs[1], (0.47, 47.0), (0.47, -23.0), "point 4: $n^+$ at $V_D$", "point 5: $n^-$ at $V_C$"),
            (axs[2], (0.47, 14.0), (0.47, -8.0), "point 4: $n^+$ at $V_D$", "point 5: $n^-$ at $V_C$"),
            (axs[3], (0.30, -2.4), (0.11, -1.45), "point 4: $n^+$ at $V_D$", "point 5: $n^-$ at $V_C$")):
        text(ax, (x4, y4), n4, fs=FS_SMALL, backing=False)
        text(ax, (x5, y5), n5, fs=FS_SMALL, color=series_text(1), backing=False)
    # the root values of point 4 the page checks: filled markers of the series, with their values
    marks = []
    for ax, key, s_, unit in ((axs[1], "V", v["V0"], "N"), (axs[2], "M", v["M0-4"], "N·m"),
                              (axs[3], "T", v["T0-D"], "N·m")):
        y0 = float(c4["L"][key][0])
        marks.append(ax.plot([0.0], [y0], "o", ms=MS_POINT, mfc=INK, mec=INK, zorder=7, clip_on=False)[0])
        text(ax, (0.0, y0), f"{s_} {unit}", direction=35 if key != "T" else -35, dist=8, fs=FS_SMALL,
             backing=False)
    for ax, lim, ticks in zip(axs, ((-98.0, 170.0), (-40.0, 95.0), (-13.0, 31.0), (-4.25, 0.6)),
                              ((-50, 0, 50, 100, 150), (-25, 0, 25, 50, 75), (-10, 0, 10, 20), (-3, -2, -1, 0))):
        ax.set_ylim(*lim)
        ax.set_yticks(ticks)
    for key in ("V", "M", "T"):
        assert abs(c4["L"][key][-1]) < 1e-9, "closure at the tip"
    for m, s_ in zip(marks, (v["V0"], v["M0-4"], v["T0-D"])):
        close_to(float(m.get_ydata()[0]), num(s_), 0.006, "a marked root value")
    save_figure(fig, "p82-wing-loads")


SEL_GAP = 2.0                  # pt, white gap between a selected bar and its outline


def _outside_outline(ax, bar, lw, gap=SEL_GAP):
    """A heavy outline drawn outside a bar, with a white gap of `gap` points between the bar's edge
    and the inner edge of the outline, so that a short bar reads as a bar inside a frame and not as
    a solid black block. Call after the limits of the axes are set."""
    fig, pos = ax.figure, ax.get_position()
    (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim()
    off = lw / 2.0 + gap
    dx = off / 72.0 / (fig.get_figwidth() * pos.width) * (x1 - x0)
    dy = off / 72.0 / (fig.get_figheight() * pos.height) * (y1 - y0)
    bx, bw = (bar.get_x(), bar.get_width()) if bar.get_width() >= 0 else (bar.get_x() + bar.get_width(), -bar.get_width())
    return ax.add_patch(Rectangle((bx - dx, bar.get_y() - dy), bw + 2.0 * dx, bar.get_height() + 2.0 * dy, fill=False,
                                  ec=INK, lw=lw, joinstyle="miter", zorder=3.5))


def spar_selection():
    """Margin of safety at ultimate in bending and in shear, and tip deflection at limit, of the
    four spar candidates, lightest first."""
    v = _printed()
    w = X.wing()
    rows = w["rows"]
    order = sorted(range(len(rows)), key=lambda i: rows[i]["mass_g"])
    fig, axs = data_axes(6.7, 4.2, ncols=3, grid=False, sharey=True,
                         gridspec_kw=dict(width_ratios=(1.0, 1.0, 1.15)))
    fig.subplots_adjust(left=0.205, right=0.98, bottom=0.15, top=0.91, wspace=0.12)
    pos = np.arange(len(order))[::-1].astype(float)
    sel = (w["sel"]["do"], w["sel"]["di"])
    names = []
    for i in order:
        r = rows[i]
        tag = ", selected" if (r["do"], r["di"]) == sel else ""
        names.append(f"{r['do']} × {r['di']} mm{tag}\n{fmt_dec(r['mass_g'], 1)} g")
    panels = ((axs[0], "ms_b", "Bending, M.S.", 0.0, (-0.5, 1.12), 0.75, "M.S. = 0"),
              (axs[1], "ms_s", "Shear, M.S.", 0.0, (-0.5, 1.12), 0.75, "M.S. = 0"),
              (axs[2], "tip_share", "Tip deflection, %", 100.0 * STRUCT["tip_limit"], (0.0, 31.5), 5.0,
               f"limit {v['tip-lim-pct']}%"))
    bars, sel_bars = {}, []
    for ax, key, title, lim, xl, inside_from, limname in panels:
        for p, i in zip(pos, order):
            r = rows[i]
            val = r[key] * (100.0 if key == "tip_share" else 1.0)
            ok = (r[key] >= 0.0) if key != "tip_share" else r["stiff"]
            is_sel = (r["do"], r["di"]) == sel
            b = ax.barh(p, val, height=0.56, color=PASS_FILL if ok else FAIL_FILL, hatch=None if ok else FAIL_HATCH,
                        edgecolor=INK if ok else STEEL, lw=1.0, zorder=3)[0]
            bars[(key, i)] = b
            if is_sel:
                sel_bars.append((ax, b))
            s_ = fmt_dec(val, 1) if key == "tip_share" else fmt_dec(val, 3, minus="−")
            if val < 0.0:              # a failing margin: its value right of the zero line
                text(ax, (0.0, p), s_, direction=0, dist=5, fs=FS_SMALL, backing=False)
            elif ok and val >= inside_from:
                text(ax, (val, p), s_, direction=180, dist=4, fs=FS_SMALL, backing=PASS_FILL)
            else:                      # outside the bar: clear of the outline of the selected tube
                text(ax, (val, p), s_, direction=0, dist=4 + (SELECTED_LW + SEL_GAP if is_sel else 0.0),
                     fs=FS_SMALL, backing=False)
        ax.axvline(lim, zorder=2.5, **LIMIT_KW)
        ax.set_xlim(*xl)
        ax.set_ylim(-0.55, len(order) - 0.45 + 0.75)
        ax.set_title(title, fontsize=FS_LABEL, loc="left", pad=6)
        ax.tick_params(axis="y", length=0)
        text(ax, (lim, len(order) - 0.45 + 0.38), limname, direction=0, dist=4, fs=FS_SMALL, color=STEEL,
             backing=False)
    # the selected tube: a heavy outline with a white gap outside each of its bars, so the short
    # bending bar reads as a bar in a frame, not as a solid black block
    outlines = [_outside_outline(ax, b, SELECTED_LW) for ax, b in sel_bars]
    axs[0].set_yticks(pos, names)
    for ax in axs[:2]:
        ax.set_xticks([0.0, 0.5, 1.0])
        ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: f"{t:.1f}".replace("-", "−")))
    axs[2].set_xticks([0, 10, 20, 30])
    # measured: each bar is drawn at its value; the selected tube is the lightest that passes all three
    for (key, i), b in bars.items():
        close_to(b.get_width(), rows[i][key] * (100.0 if key == "tip_share" else 1.0), 1e-12, "bar length")
    passing = [i for i in order if all(bars[(k, i)].get_hatch() is None for k in ("ms_b", "ms_s", "tip_share"))]
    assert len(outlines) == 3 and all(o.get_width() > b.get_width() for o, (_, b) in zip(outlines, sel_bars)), "outlines outside"
    assert (rows[passing[0]]["do"], rows[passing[0]]["di"]) == sel
    save_figure(fig, "p82-spar-selection")


def tail_cap():
    """Tail lift coefficient demanded by full elevator and by full rudder, against the stall of
    the surface, from V_A to V_D."""
    v = _printed()
    vn, t = X.vn(), X.tail()
    V = np.linspace(vn["VA"], vn["VD"], 60)
    q = 0.5 * EX["rho"] * V ** 2
    inc = -q * X.ST * STRUCT["eta_t"] * X.AT * X.TAU_E * math.radians(X.DE_UP)
    lin_1, lin_n = X.balance_load(1.0, q) + inc, X.balance_load(vn["npos"], q) + inc
    assert np.all(np.abs(lin_1) > np.abs(lin_n)), "level flight governs at every speed"
    CLh = np.maximum(np.abs(lin_1), np.abs(lin_n)) / (q * X.ST * STRUCT["eta_t"])
    CLv = np.full_like(V, X.AV * X.TAU_R * math.radians(X.DR))
    fig, ax = data_axes(6.7, 3.9, grid=False)
    fig.subplots_adjust(left=0.11, right=0.975, bottom=0.15, top=0.97)
    ax.fill_between([20.0, 45.0], 1.0, 1.3, color=BAND_FILL, lw=0, zorder=1)
    lh = ax.plot(V, CLh, zorder=4, **series_kw(0, linewidth=2.0))[0]
    ax.plot(V, CLv, zorder=4, **series_kw(1, linewidth=1.8))
    ax.axhline(STRUCT["CLmax_t"], zorder=3, **LIMIT_KW)
    ax.set_xlim(20.0, 45.0)
    ax.set_ylim(0.4, 1.3)
    ax.set_xlabel("Equivalent airspeed, m/s")
    ax.set_ylabel("Tail lift coefficient\ndemanded, magnitude")
    label_curve(ax, V, CLh, 33.0, "full elevator from level flight, trailing-edge up", 0, offset=(0, 15), backing=BAND_FILL)
    label_curve(ax, V, CLv, 33.0, f"full rudder: {v['ru']}", 1, offset=(0, 11), color=series_text(1))
    text(ax, (35.5, STRUCT["CLmax_t"]), f"stall of the surface, {v['CLt']}", direction=-90, dist=5, fs=FS_SMALL,
         color=STEEL, backing=False)
    text(ax, (31.0, 1.265), "beyond the stall of the surface: the load is capped", fs=FS_SMALL, backing=BAND_FILL)
    # the demand at V_A and V_D the page quotes: filled markers on the curve
    for Vx, key, d in ((vn["VA"], "CLh-A", 120), (vn["VD"], "CLh-D", -150)):
        yx = float(np.interp(Vx, V, CLh))
        ax.plot([Vx], [yx], "o", ms=MS_POINT, mfc=INK, mec=INK, zorder=7, clip_on=False)
        text(ax, (Vx, yx), v[key], direction=d, dist=7, fs=FS_SMALL, backing=False)
        close_to(yx, num(v[key]), 0.006, "a marked demand")
    # the speeds as in the V-n figures: thin dotted verticals, named at the bottom
    for name, Vx, side_ in (("$V_A$", vn["VA"], "r"), ("$V_C$", vn["VC"], "r"), ("$V_D$", vn["VD"], "l")):
        ax.plot([Vx, Vx], [0.49, 0.98], zorder=2, **P81.SPEED_KW)
        text(ax, (Vx, 0.44), name, fs=FS_SMALL, ha={"l": "right", "r": "left"}[side_],
             offset=({"l": 2, "r": -2}[side_], 0), backing=False)
    # measured: the demand passes the stall of the tail at every speed, as the table says
    assert all(r["capped"] for r in t["sym"])
    assert CLh.min() > STRUCT["CLmax_t"] > CLv.max()
    close_to(float(lh.get_ydata()[-1]), CLh[-1], 1e-12, "the elevator curve as drawn")
    save_figure(fig, "p82-tail-cap")


def tail_asym():
    """Rear view: the side load of the fin, elliptical along its height, its resultant at z_cp
    above the fuselage axis (drawn from the fin, in the direction of the load), and the torque it
    puts into the tailcone, clockwise in this view. The shell wall is drawn thicker than its 2 mm."""
    v = _printed()
    t = X.tail()
    r, hv = X.RF, X.HV
    fig, ax = canvas(6.2, xlim=(-0.34, 0.34), ylim=(-0.10, 0.40))
    # the fuselage section and the horizontal tail on the centerline, seen from behind
    shell = ax.add_patch(opaque(Circle((0.0, 0.0), r, fc="white", ec=INK, lw=1.4, zorder=3)))
    ax.add_patch(Circle((0.0, 0.0), r - 0.006, fc="none", ec=INK, lw=0.8, zorder=3.1))
    ht = [ax.plot([-X.BT / 2.0, -r], [0.0, 0.0], color=INK, lw=2.2, zorder=2.5, solid_capstyle="butt")[0],
          ax.plot([r, X.BT / 2.0], [0.0, 0.0], color=INK, lw=2.2, zorder=2.5, solid_capstyle="butt")[0]]
    # the fin, a thin plate from the top of the fuselage
    fin = ax.add_patch(opaque(Polygon([(-0.004, r - 0.002), (0.004, r - 0.002), (0.003, r + hv), (-0.003, r + hv)],
                                      closed=True, fc=HIGHLIGHT, ec=INK, lw=1.2, zorder=4)))
    # the elliptical side load: arrows toward the fin, proportional to the local load
    zs = r + hv * np.array([0.08, 0.24, 0.40, 0.56, 0.72, 0.88])
    amp = 0.13
    xe = -0.012 - amp * np.sqrt(1.0 - ((zs - r) / hv) ** 2)
    zz = np.linspace(r, r + hv, 80)
    ax.plot(-0.012 - amp * np.sqrt(np.clip(1.0 - ((zz - r) / hv) ** 2, 0, None)), zz, color=STEEL, lw=1.0,
            ls=(0, (3.0, 2.0)), zorder=3)
    for x0, z in zip(xe, zs):
        arrow(ax, (x0, z), (-0.008, z), color=STEEL, lw=1.0, head="small", zorder=5)
    # the resultant at z_cp, on the other side for clarity
    zc = t["z_cp"]
    arrow(ax, (0.006, zc), (0.20, zc), color=INK, lw=2.0, head="normal", zorder=6)
    text(ax, (0.105, zc), f"resultant side load,\n$Y_v$ = {v['Ylin']} N", direction=90, dist=5, fs=FS_SMALL,
         backing=False)
    dimension(ax, (0.215, 0.0), (0.215, zc - 0.004), f"$z_{{cp}}$ = {v['zcp']} m", label_side=1, fs=FS_SMALL,
              extension=False)
    # the torque in the tailcone
    moment_arrow(ax, (0.0, 0.0), r + 0.032, 330, 210, f"$T$ = {v['T']} N·m", label_at=270, fs=FS_SMALL)
    z_lab = r + 0.62 * hv
    text(ax, (-0.012 - amp * math.sqrt(1.0 - 0.62 ** 2), z_lab), "elliptical\nside load", direction=180, dist=12,
         fs=FS_SMALL, color=STEEL, backing=False)
    text(ax, (0.0, r + hv), "fin", direction=90, dist=4, fs=FS_SMALL, backing=False)
    text(ax, (-X.BT / 2.0, 0.0), "horizontal tail", direction=90, dist=5, fs=FS_SMALL, ha="left", backing=False)
    close_to(zc, r + 4.0 * hv / (3.0 * math.pi), 1e-12, "z_cp of an elliptical load above the root")
    # measured: the horizontal tail lies on the centerline, its span as drawn
    assert all(abs(h.get_ydata()).max() < 1e-12 for h in ht), "the horizontal tail on the centerline"
    close_to(ht[1].get_xdata()[1] - ht[0].get_xdata()[0], X.BT, 1e-12, "the tail span as drawn")
    assert shell is not None and fin is not None
    trim_canvas(fig)
    save_figure(fig, "p82-tail-asym")


def make_all():
    schrenk_figure()
    five_points()
    wing_loads_figure()
    spar_selection()
    tail_cap()
    tail_asym()


# ===================================================================== printed values
CAP = dict(b=8.0, t=6.0, web=4.0, depth=34.0)       # mm: spruce caps and balsa web of the one-spar concept, depth at the root (invented)
BOX = dict(cap_b=6.0, cap_t=3.0, web=3.0, stringer=4.0, depth=(35.0, 25.4), Iyy=22782.0, ms="0.11")    # the box of page 8.5


def _concepts():
    """Three structures for the same wing loads at point 4: the tube of the page, one spruce and balsa spar
    whose depth follows the chord, and the two-spar box of page 8.5. Mass over the span, margin of the
    direct stress at the root at ultimate load, tip deflection at limit load."""
    import json
    w, v = X.wing(), {}
    c = next(k for k in w["cases"] if k["name"] == "Positive limit at V_D")
    M = c["M"] if "M" in c else X.wing_loads(X.vn()["npos"], X.vn()["qD"], c["Lt"])["M"]
    y = X.y_grid()
    ratio = X.chord_y(y) / X.CR                      # the depth of a built-up spar follows the chord
    mean = float(np.sum(0.5 * (ratio[1:] + ratio[:-1]) * np.diff(y))) / X.SEMI
    sp, ba = X.MAT["spruce"], X.MAT["balsa"]
    span = X.B
    # one spar: two caps and a web between them
    h = CAP["depth"] * ratio                         # mm
    d = h - CAP["t"]                                 # mm, between the centroids of the caps
    I = 2.0 * CAP["b"] * CAP["t"] * (d / 2.0) ** 2 + 2.0 * CAP["b"] * CAP["t"] ** 3 / 12     # mm^4, caps only
    sig = 1.5 * M * 1000.0 * (h / 2.0) / I           # MPa
    V0 = 71.49
    v["cc-A"] = fmt_dec(1.5 * M[0] * 1000.0 / (40.0 * d[0]), 1)
    v["cc-d"] = fmt_dec(d[0], 0)
    v["cc-I"] = fmt_dec(I[0], 0)
    v["cc-sig"] = fmt_dec(sig[0], 1)
    assert sig.max() <= sig[0] * 1.0001, "the root governs"
    v["cc-ms"] = fmt_dec(sp["sig"] / 1e6 / num(v["cc-sig"]) - 1.0, 2)
    v["cc-tau"] = fmt_dec(1.5 * V0 / (d[0] * CAP["web"]), 2)
    assert num(v["cc-tau"]) < 1.0
    m = 2.0 * CAP["b"] * CAP["t"] * 1e-6 * span * sp["rho"] + CAP["web"] * (CAP["depth"] * mean - 2 * CAP["t"]) * 1e-6 * span * ba["rho"]
    v["cc-m"] = fmt_dec(1000.0 * m, 0)
    v["cc-tip"] = fmt_dec(100.0 * float(X.deflection(M / (sp["E"] * I * 1e-12), 1.0, y)[-1]) / X.SEMI, 1)
    # the box of page 8.5
    p85 = json.loads((Path(X.__file__).parent / "values.json").read_text())["shear-flow"]
    assert num(p85["Iyy"]) == BOX["Iyy"], "the second moment page 8.5 prints"
    a_wood = 4 * BOX["cap_b"] * BOX["cap_t"] + 2 * BOX["stringer"] ** 2
    a_web = sum(BOX["web"] * (k * mean - 2 * BOX["cap_t"]) for k in BOX["depth"])
    v["cb-m"] = fmt_dec(1e-3 * span * (a_wood * sp["rho"] + a_web * ba["rho"]), 0)
    v["cb-ms"] = BOX["ms"]
    v["cb-tip"] = fmt_dec(100.0 * float(X.deflection(M / (sp["E"] * BOX["Iyy"] * ratio ** 2 * 1e-12), 1.0, y)[-1]) / X.SEMI, 1)
    # a thin tube of the same strength: wall and mass of three diameters
    Mu, sg, rho = 1.5 * num(_printed()["M0-4"] if "M0-4" in _printed() else "22.560"), 600e6, X.MAT["carbon tube"]["rho"]
    for i, dm in enumerate((9.0, 14.0, 20.0)):
        t = 4.0 * Mu / (math.pi * sg * (dm / 1000.0) ** 2)
        v[f"ct-d-{i}"] = fmt_dec(dm, 0)
        v[f"ct-t-{i}"] = fmt_dec(1000.0 * t, 2)
        v[f"ct-m-{i}"] = fmt_dec(1000.0 * rho * math.pi * dm / 1000.0 * t * span, 0)
    return v


def values():
    """Every number page 8.2 prints."""
    v = {**_printed(), **_concepts()}
    skip = {"Mac-A", "Mac-C"}          # intermediate steps of the table rows at V_A and V_C
    for k, val in v.items():
        if k not in skip:
            record(TAG, k, val)
    if os.environ.get("TABLES"):
        for k, val in v.items():
            print(f"{k:16s} {val}")

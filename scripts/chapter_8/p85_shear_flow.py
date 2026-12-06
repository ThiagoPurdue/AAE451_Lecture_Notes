"""Figures and values of 8.5 Built-up structure: boom idealization and shear flow
(notes/chapter-8/shear-flow.md).

Eight figures: the ten steps of the method; the root section of an alternative, built-up wing
box as built and as idealized into booms and panels; its open-section and closed-cell shear
flows; its top stringer as a column against the rib pitch; the margin of every component of the
box; and the ring frame that passes the wing reaction into the covering of a film-covered
fuselage, with the bending moment along the frame. The analysis is in chapter_8/wingbox.py,
where every size and material property of the box and the frame is invented for the notes.

A printed calculation on the page (check_chains.py) gives its printed result from its printed
operands, so each such result is computed here from the printed strings (num()), and checked
against the exact value of wingbox.py.
"""
import math

import numpy as np
from matplotlib.patches import Circle, Polygon, Rectangle

from chapter_8.style import *
from chapter_8 import wingbox as WB
from chapter_8.example import num

TAG = "p85"
MINUS = "−"                       # the minus sign of numbers printed outside math (tables, prose)


def _ms(x):
    return fmt_dec(x, 2, MINUS)


def _same(a, b, what):
    assert a == b, f"{what}: {a} printed from the printed operands, {b} from the exact value"


# =========================================================================== printed values
def _printed():
    b, f = WB.box(), WB.frame()
    s, geo, pn = b["s"], b["geo"], b["pn"]
    c = geo["c"]
    v = {}
    # ---- the loads at the root (page 8.2), limit
    v["n"] = fmt_dec(b["case"]["n"], 1)
    v["Vz"] = fmt_dec(b["Vz"], 3)                     # as page 8.2 prints them
    v["M"] = fmt_dec(b["M"] / 1000.0, 3)
    v["My"] = fmt_dec(b["My"], 0)
    v["Tcm"] = fmt_dec(b["Tcm"], 0)
    v["Tcm-Nm"] = fmt_dec(b["Tcm"] / 1000.0, 3, MINUS)
    v["w"] = fmt_dec(b["rib"]["w"], 1)
    v["FS"] = fmt_dec(WB.FS, 1)
    close_to(num(v["My"]), -1000.0 * num(v["M"]), 0.5, "M_y is the bending moment in N mm, with its sign")
    # ---- the box (invented)
    B = WB.BOX
    v["c"] = fmt_dec(c, 0)
    v["xfs-pct"], v["xrs-pct"] = fmt_dec(100 * B["x_fs"], 0), fmt_dec(100 * B["x_rs"], 0)
    v["xst-pct"] = fmt_dec(100 * B["x_st"], 1)
    v["Xfs"], v["Xrs"] = fmt_dec(c * B["x_fs"], 1), fmt_dec(c * B["x_rs"], 1)
    v["h-fs"], v["h-rs"] = fmt_dec(geo["depth"][B["x_fs"]], 1), fmt_dec(geo["depth"][B["x_rs"]], 1)
    v["cap-w"], v["cap-d"] = fmt_dec(B["cap"][0], 0), fmt_dec(B["cap"][1], 0)
    v["A-cap"] = fmt_dec(B["cap"][0] * B["cap"][1], 0)
    v["a-st"] = fmt_dec(B["a_st"], 0)
    v["A-st"] = fmt_dec(B["a_st"] ** 2, 0)
    v["t-web"], v["t-rib"] = fmt_dec(B["t_web"], 0), fmt_dec(B["t_rib"], 0)
    v["t-film"] = fmt_dec(WB.FILM["t"], 3)
    v["E-film"] = fmt_dec(WB.FILM["E"], 0)
    v["sig-film"] = fmt_dec(WB.FILM["sig"], 0)
    v["G-film"] = fmt_dec(WB.FILM["G"], 0)
    v["G-balsa"] = fmt_dec(WB.BALSA_G, 0)
    v["E-st"] = fmt_dec(WB.E_ST, 0)
    v["sig-st"] = fmt_dec(WB.SIG_ST, 0)
    v["tau-balsa"] = fmt_dec(WB.TAU_BALSA, 1)
    v["Eratio"] = fmt_dec(WB.FILM["E"] / WB.E_ST, 3)
    # ---- the boom areas
    for i in range(6):
        v[f"B{i + 1}"] = fmt_dec(b["B"][i], 2)
    v["b5"] = fmt_dec(pn["b"][4], 2)
    v["sr56"] = fmt_dec(b["sig"][4] / b["sig"][5], 4)
    B6 = num(v["A-cap"]) + num(v["t-film"]) * num(v["b5"]) / 6.0 * (2.0 + num(v["sr56"])) * num(v["Eratio"])
    _same(fmt_dec(B6, 2), v["B6"], "boom 6 from the rule")
    v["Zb1"], v["Zb"] = fmt_dec(b["hist"][0]["Zb"], 2), fmt_dec(s["Zb"], 2)
    # ---- the section and the direct stress
    v["Xb"] = fmt_dec(s["Xb"], 2)
    v["Xb-c"] = fmt_dec(s["Xb"] / c, 3)
    v["Iyy"], v["Izz"], v["Iyz"] = (fmt_dec(s[k], 0) for k in ("Iyy", "Izz", "Iyz"))
    for i in range(6):
        v[f"y{i + 1}"] = fmt_dec(s["y"][i], 2, MINUS)
        v[f"z{i + 1}"] = fmt_dec(s["z"][i], 2, MINUS)
        v[f"s{i + 1}"] = fmt_dec(b["sig"][i], 2, MINUS)
        v[f"su{i + 1}"] = fmt_dec(b["sig_u"][i], 2, MINUS)
    sym = num(v["My"]) * num(v["z1"]) / num(v["Iyy"])
    v["sig1-sym"] = fmt_dec(sym, 2)
    close_to(sym, num(v["My"]) * s["z"][0] / s["Iyy"], 0.006, "the symmetric form of boom 1")
    v["sym-err"] = fmt_dec(100.0 * (1.0 - sym / b["sig"][0]), 0)
    # ---- the open section
    for k in range(6):
        v[f"qb{k + 1}"] = fmt_dec(b["qb"][k], 3, MINUS)
        v[f"A2_{k + 1}"] = fmt_dec(pn["two_A"][k], 1)
        v[f"q{k + 1}"] = fmt_dec(b["q"][k], 3, MINUS)
        v[f"bl{k + 1}"] = fmt_dec(pn["b"][k], 2)
    v["A2"] = fmt_dec(b["A2"], 1)
    close_to(sum(num(v[f"A2_{k + 1}"]) for k in range(6)), num(v["A2"]), 1e-9, "the six areas add up to 2A")
    v["sum-qb"] = fmt_dec(-float(np.sum(b["qb"] * pn["two_A"])), 0)
    v["qs0V"] = fmt_dec(num(v["sum-qb"]) / num(v["A2"]), 3)
    _same(v["qs0V"], fmt_dec(b["qs0_V"], 3), "the closing flow")
    # ---- the moment of the loads about the centroid
    v["xac"] = fmt_dec(0.25 * c, 2)
    v["e-cent"] = fmt_dec(num(v["Xb"]) - num(v["xac"]), 2)
    _same(v["e-cent"], fmt_dec(s["Xb"] - 0.25 * c, 2), "the arm from the lift line to the centroid")
    T_O = num(v["Vz"]) * num(v["e-cent"]) + num(v["Tcm"])
    v["T_O"] = fmt_dec(T_O, 0)
    _same(v["T_O"], fmt_dec(b["T_O"], 0), "the moment of the loads about the centroid")
    v["qT"] = fmt_dec(num(v["T_O"]) / num(v["A2"]), 3)
    _same(v["qT"], fmt_dec(b["q_T"], 3), "the torsion flow")
    # the three checks: the two webs carry most of V_z, the sloping skins the rest
    fw = num(v["q6"]) * num(v["bl6"])
    rw = -num(v["q3"]) * num(v["bl3"])
    v["Fw6"], v["Fw3"] = fmt_dec(fw, 2), fmt_dec(rw, 2)
    v["Fwebs"] = fmt_dec(num(v["Fw6"]) + num(v["Fw3"]), 2)
    v["Fskins"] = fmt_dec(num(v["Vz"]) - num(v["Fwebs"]), 2)
    close_to(num(v["Fwebs"]), b["q"][5] * pn["d"][5, 1] + b["q"][2] * pn["d"][2, 1], 0.05, "the webs' share (flows printed to 0.001 N/mm)")
    # ---- the shear center
    v["Gt-film"] = fmt_dec(WB.FILM["G"] * WB.FILM["t"], 1)
    v["Gt-web"] = fmt_dec(WB.BALSA_G * B["t_web"], 0)
    v["Xsc"] = fmt_dec(b["X_sc"], 2)
    v["Xsc-c"] = fmt_dec(b["X_sc"] / c, 3)
    v["sc-ahead"] = fmt_dec(s["Xb"] - b["X_sc"], 1)
    v["e-sc"] = fmt_dec(num(v["Xsc"]) - num(v["xac"]), 2)
    _same(v["e-sc"], fmt_dec(b["X_sc"] - 0.25 * c, 2), "the arm from the lift line to the shear center")
    T_sc = num(v["Vz"]) * num(v["e-sc"]) + num(v["Tcm"])
    v["T_sc"] = fmt_dec(T_sc, 0)
    close_to(T_sc, b["T_sc"], 1.0, "the torque about the shear center, from the printed operands")
    # ---- panel checks at ultimate, from the printed flows
    q3 = abs(num(v["q3"]))
    v["q3-abs"] = fmt_dec(q3, 3)
    v["qu3"] = fmt_dec(num(v["FS"]) * q3, 3)
    v["tau3"] = fmt_dec(num(v["qu3"]) / num(v["t-web"]), 3)
    v["ms3"] = fmt_dec(num(v["tau-balsa"]) / num(v["tau3"]) - 1.0, 2)
    q2 = abs(num(v["q2"]))
    v["q2-abs"] = fmt_dec(q2, 3)
    v["sf2"] = fmt_dec(2.0 * num(v["FS"]) * q2 / num(v["t-film"]), 1)
    v["ms2"] = fmt_dec(num(v["sig-film"]) / num(v["sf2"]) - 1.0, 2)
    # ---- the film's pull on the top stringer, at ultimate (panels 1 and 2 beside it, taken in line)
    q1 = abs(num(v["q1"]))
    v["q1-abs"] = fmt_dec(q1, 3)
    v["w2"] = fmt_dec(num(v["FS"]) * (q2 - q1), 3)
    close_to(num(v["w2"]), b["film_w"][1], 0.0011, "the net pull on the top stringer")
    v["dP2"] = fmt_dec(num(v["FS"]) * (q1 * num(v["bl1"]) + q2 * num(v["bl2"])) / 2.0, 2)
    close_to(num(v["dP2"]), b["film_dP"][1], 0.011, "the film's compression in the top stringer")
    v["dsig2"] = fmt_dec(num(v["dP2"]) / num(v["A-st"]), 2)
    v["sig2u-abs"] = fmt_dec(abs(b["sig_u"][1]), 2)
    v["sax2"] = fmt_dec(num(v["sig2u-abs"]) + num(v["dsig2"]), 2)
    close_to(num(v["sax2"]), -b["em"][1]["sax"], 0.011, "the stringer's direct stress with the film's compression")
    # ---- the stringer as a column, then as a beam-column; the pitches tried
    pitches = [t["L"] for t in b["trials"]]
    assert pitches == [80.0, 60.0, 40.0, 30.0] and b["L"] == 30.0
    v["pitch1"], v["pitch-built"] = fmt_dec(pitches[0], 0), fmt_dec(b["L"], 0)
    v["pitch-fail"], v["pitch2"] = fmt_dec(pitches[-2], 0), fmt_dec(pitches[1], 0)
    for L, k in ((80.0, "80"), (60.0, "60"), (30.0, "30")):
        scr = math.pi ** 2 * num(v["E-st"]) * num(v["a-st"]) ** 2 / (12 * L ** 2)
        v[f"scr{k}"] = fmt_dec(scr, 2)
        _same(v[f"scr{k}"], fmt_dec(WB.column_stress(L), 2), "the Euler stress")
    v["ms80"] = fmt_dec(num(v["scr80"]) / num(v["sax2"]) - 1.0, 2)
    v["ms60-col"] = fmt_dec(num(v["scr60"]) / num(v["sax2"]) - 1.0, 2)
    v["ms30-col"] = fmt_dec(min(num(v["scr30"]), num(v["sig-st"])) / num(v["sax2"]) - 1.0, 2)
    assert num(v["ms80"]) < 0.0 <= num(v["ms60-col"])
    v["Lcol"] = fmt_dec(math.sqrt(math.pi ** 2 * num(v["E-st"]) * num(v["a-st"]) ** 2 / (12 * num(v["sax2"]))), 1)
    _same(v["Lcol"], fmt_dec(b["L_col"], 1), "the pitch of zero margin of the column")
    v["Z-st"] = fmt_dec(num(v["a-st"]) ** 3 / 6.0, 2)
    for L, k in ((60.0, "60"), (30.0, "30")):
        v[f"sb{k}"] = fmt_dec(num(v["w2"]) * L ** 2 / (12 * num(v["Z-st"])), 2)
        v[f"r{k}"] = fmt_dec(num(v["sax2"]) / num(v[f"scr{k}"]), 3)
        v[f"comb{k}"] = fmt_dec(num(v["sax2"]) + num(v[f"sb{k}"]) / (1.0 - num(v[f"r{k}"])), 1 if k == "60" else 2)
    t60 = b["trials"][1]["em"][1]
    close_to(num(v["comb60"]), t60["comb"], 0.02 * t60["comb"], "the beam-column at 60 mm, from the printed operands")
    v["ms30"] = fmt_dec(num(v["sig-st"]) / num(v["comb30"]) - 1.0, 2)
    close_to(num(v["comb30"]), b["em"][1]["comb"], 0.06, "the beam-column at the built pitch, from the printed operands")
    close_to(num(v["ms30"]), b["em"][1]["ms"], 0.011, "its margin")
    v["comb40"] = fmt(b["trials"][2]["em"][1]["comb"], 3)
    v["Lzero"] = fmt_dec(b["L_zero"], 1)
    v["scr-cap30"] = fmt_dec(WB.column_stress(30.0, a=WB.BOX["cap"][0]), 1)
    assert all(e["ms"] < 0.0 for e in b["trials"][1]["em"] if e["i"] in (2, 4)), "at 60 mm the rear top cap and the bottom stringer fail too"
    # ---- what the idealization leaves out, and what the film adds to a boom
    v["film-area"] = fmt_dec(b["film_area"], 0)
    v["A-half"] = fmt_dec(b["A2"] / 2.0, 0)
    v["film-area-pct"] = fmt_dec(100.0 * (b["film_area"] / (b["A2"] / 2.0) - 1.0), 1)
    v["film-max-pct"] = fmt_dec(float(np.max(b["film_pct"])), 1)
    # ---- one rib, at the built pitch, with the bay's share of the section pitching moment
    rib = b["rib"]
    v["pitch-m"] = fmt_dec(b["L"] / 1000.0, 3)
    v["dL"] = fmt_dec(num(v["w"]) * num(v["pitch-m"]), 2)
    close_to(num(v["dL"]), rib["dL"], 0.006, "the bay load")
    v["half"] = fmt_dec(num(v["dL"]) / 2.0, 2)
    v["xfs"], v["xrs"] = fmt_dec(B["x_fs"], 2), fmt_dec(B["x_rs"], 2)
    v["share"] = fmt_dec((num(v["xrs"]) - 0.25) / (num(v["xrs"]) - num(v["xfs"])), 4)
    v["Rf-pct"] = fmt_dec(100.0 * rib["share_f"], 0)
    v["qD"] = fmt_dec(b["case"]["q"], 2)
    v["cr-m"] = fmt_dec(WB.X.CR, 3)
    v["Cm0"] = fmt_dec(WB.X.CM0, 2)
    v["Mbay"] = fmt_dec(num(v["qD"]) * num(v["cr-m"]) ** 2 * num(v["Cm0"]) * b["L"], 1)
    close_to(num(v["Mbay"]), rib["M_bay"], 0.06, "the bay's pitching moment")
    v["arm-ac"] = fmt_dec((num(v["xrs"]) - 0.25) * c, 2)
    v["arm"] = fmt_dec((num(v["xrs"]) - num(v["xfs"])) * c, 2)
    v["Rf"] = fmt_dec((num(v["dL"]) * num(v["arm-ac"]) + num(v["Mbay"])) / num(v["arm"]), 2)
    close_to(num(v["Rf"]), rib["R_f"], 0.011, "the front spar's share")
    v["Rr"] = fmt_dec(num(v["dL"]) - num(v["Rf"]), 2)
    v["Rr-pct"] = fmt_dec(100.0 * num(v["Rr"]) / num(v["dL"]), 0)
    assert rib["gov"]["spar"] == "rear"
    v["q-rib"] = fmt_dec(num(v["Rr"]) / num(v["bl3"]), 3)
    v["tau-rib"] = fmt_dec(num(v["FS"]) * num(v["q-rib"]) / num(v["t-rib"]), 4)
    v["ms-rib"] = fmt_dec(num(v["tau-balsa"]) / num(v["tau-rib"]) - 1.0, 2)
    close_to(num(v["ms-rib"]), rib["gov"]["ms"], 0.15, "the rib margin from the printed operands")
    # ---- the ring frame
    v["W"], v["W-wing"] = fmt_dec(f["W"], 2), fmt_dec(f["W_wing"], 2)
    v["Lt"] = fmt_dec(f["Lt"], 2)                     # in math: the balance load at V_D, down negative
    v["Lt-abs"] = fmt_dec(-f["Lt"], 2)
    assert f["case"] == "V_D", "the larger tail download is at V_D"
    v["P"] = fmt_dec(num(v["n"]) * (num(v["W"]) - num(v["W-wing"])) - num(v["Lt"]), 2)
    close_to(num(v["P"]), f["P"], 0.011, "the wing reaction into the frame")
    v["P-chk"] = fmt_dec(f["P_checked"], 2)
    assert f["P_checked"] < f["P"]
    v["R"] = fmt_dec(f["R"], 0)
    v["Rc"] = fmt_dec(f["R_c"], 0)
    v["qmax"] = fmt_dec(num(v["P"]) / (math.pi * num(v["R"])), 3)
    close_to(num(v["qmax"]), f["q_max"], 6e-4, "the largest diffusion flow")
    v["k"] = fmt_dec(f["k"], 3)
    v["k4"] = fmt_dec(f["k"], 4)
    v["fb"], v["fh"] = fmt_dec(WB.FRAME["b"], 0), fmt_dec(WB.FRAME["h"], 0)
    v["Z"] = fmt_dec(num(v["fb"]) * num(v["fh"]) ** 2 / 6.0, 0)
    v["A-frame"] = fmt_dec(num(v["fb"]) * num(v["fh"]), 0)
    v["Mmax"] = fmt_dec(num(v["k"]) * num(v["P"]) * num(v["R"]), 0)
    v["ntop"] = fmt_dec(f["n_top"], 3)
    v["N"] = fmt_dec(num(v["ntop"]) * num(v["P"]), 1)
    v["sig-frame"] = fmt_dec(num(v["FS"]) * (num(v["Mmax"]) / num(v["Z"]) + num(v["N"]) / num(v["A-frame"])), 2)
    close_to(num(v["sig-frame"]), f["sig_u"], 0.05, "the frame stress with the hoop force")
    v["sig-ply"] = fmt_dec(WB.PLY["sig"] / 1e6, 0)
    v["ms-frame"] = fmt_dec(num(v["sig-ply"]) / num(v["sig-frame"]) - 1.0, 2)
    close_to(num(v["ms-frame"]), f["ms"], 0.011, "the frame margin, from the printed operands")
    v["sf-side"] = fmt_dec(2.0 * num(v["FS"]) * num(v["qmax"]) / num(v["t-film"]), 1)
    v["ms-side"] = fmt_dec(num(v["sig-film"]) / num(v["sf-side"]) - 1.0, 2)
    close_to(num(v["ms-side"]), f["ms_film"], 0.011, "the film margin at the sides, from the printed operands")
    phi, m = f["phi"], -f["m"]                      # the wing pulls the frame outward: M = -m of ring_moment
    half = phi <= math.pi
    i = int(np.argmin(m[half]))
    v["Mside"] = fmt_dec(m[half][i], 3, MINUS)
    v["Mside-deg"] = fmt_dec(math.degrees(phi[half][i]), 0)
    v["M180"] = fmt_dec(np.interp(math.pi, phi, m), 3)
    assert m[half][i] < 0.0 < np.interp(math.pi, phi, m) and abs(m[half][i]) < f["k"]
    # ---- the margins table
    for n_, r in enumerate(margin_rows(v)):
        v[f"mt{n_}-s"] = r["s_txt"]
        v[f"mt{n_}-a"] = r["a_txt"]
        v[f"mt{n_}-ms"] = r["ms_txt"]
    return v


def margin_rows(v):
    """The rows of the margin table and chart: every boom as a beam-column at the built rib pitch,
    every panel, the top stringer as a column at the built pitch, the top stringer at the next
    coarser pitch (the row that set the pitch), and the governing rib web. Stress and allowable at
    three significant figures, the margin at two decimals; the rows the page works by hand print
    the values of that work."""
    b = WB.box()
    out = []
    names = ["Boom 1, front cap, top", "Boom 2, stringer, top", "Boom 3, rear cap, top", "Boom 4, rear cap, bottom",
             "Boom 5, stringer, bottom", "Boom 6, front cap, bottom", "Panel 1, top skin, front",
             "Panel 2, top skin, rear", "Panel 3, rear web", "Panel 4, bottom skin, rear", "Panel 5, bottom skin, front",
             "Panel 6, front web"]
    mode = {"film": "film in tension field", "web": "web in shear"}
    for name, r in zip(names, b["rows"]):
        out.append(dict(name=name, mode=f"{r['mode']} and bending" if r["kind"] == "boom" else mode[r["kind"]],
                        s=r["stress"], a=r["allow"], ms=r["ms"]))
    col, bc, rib = b["margins"][-3:]
    L, Lf = b["L"], b["trials"][-2]["L"]
    out.append(dict(name=f"Stringer, top, ribs {L:.0f} mm apart", mode="column buckling", s=col["stress"], a=col["allow"],
                    ms=col["ms"]))
    out.append(dict(name=f"Stringer, top, ribs {Lf:.0f} mm apart", mode="compression and bending", s=bc["stress"],
                    a=bc["allow"], ms=bc["ms"]))
    out.append(dict(name="Rib web at the rear spar", mode="web in shear", s=rib["stress"], a=rib["allow"], ms=rib["ms"]))
    # the rows the page works by hand show the values of that work, from its printed operands
    hand = {"Boom 2, stringer, top": ("comb30", "ms30"), "Panel 3, rear web": ("tau3", "ms3"),
            "Panel 2, top skin, rear": ("sf2", "ms2"), f"Stringer, top, ribs {L:.0f} mm apart": ("sax2", "ms30-col"),
            "Rib web at the rear spar": ("tau-rib", "ms-rib")}
    for r in out:
        if r["name"] in hand:
            ks, km = hand[r["name"]]
            close_to(num(v[ks]), r["s"], 0.03 * r["s"], "the hand value of the row")
            close_to(num(v[km]), r["ms"], 0.15 if "Rib" in r["name"] else 0.011, "the hand margin of the row")
            r["s"], r["ms"] = num(v[ks]), num(v[km])
            r["hand"] = v[ks]                  # the stress as the text prints it
    for r in out:
        r["s_txt"], r["a_txt"], r["ms_txt"] = r.get("hand", fmt(r["s"], 3)), fmt(r["a"], 3), _ms(r["ms"])
    return out


def _check_table_against_text(v):
    """The rows the page works by hand show in the table the values of that work."""
    rows = margin_rows(v)
    by = {r["name"]: r for r in rows}
    assert by["Panel 3, rear web"]["s_txt"] == v["tau3"] and by["Panel 3, rear web"]["ms_txt"] == v["ms3"]
    assert by["Panel 2, top skin, rear"]["s_txt"] == v["sf2"] and by["Panel 2, top skin, rear"]["ms_txt"] == v["ms2"]
    assert by["Boom 2, stringer, top"]["ms_txt"] == v["ms30"] and by["Boom 2, stringer, top"]["s_txt"] == v["comb30"]
    assert by[f"Stringer, top, ribs {v['pitch-built']} mm apart"]["s_txt"] == v["sax2"]
    assert by[f"Stringer, top, ribs {v['pitch-fail']} mm apart"]["s_txt"] == v["comb40"]
    assert by["Rib web at the rear spar"]["s_txt"] == v["tau-rib"]
    assert [r["ms"] < 0 for r in rows].count(True) == 1 and by[f"Stringer, top, ribs {v['pitch-fail']} mm apart"]["ms"] < 0


# ================================================================================ figures
STEPS = ["Loads $V$, $M$, $T$ at the station", "Idealize the section into booms and panels",
         "Boom areas: stiffener and film share", "Centroid and second moments of the booms",
         "Direct stress in each boom", "Cut and walk: the open-section flow $q_b$",
         "Close the cell: $q_{s,\\!0}$ and $T/2A$", "Panels in shear, stiffeners as columns",
         "Ribs collect, frames diffuse", "One margin per component"]


def workflow():
    """The ten steps in two columns of five, read down the left column and then the right. The
    input (step 1) and the result (step 10) are shaded, as the caption says."""
    fig, ax = canvas(6.5, 3.75)
    w = 2.55
    left = column(ax, STEPS[:5], 1.62, 3.62, w, gap=22.0, fills=[BOX_FILL_START, None, None, None, None])
    right = column(ax, STEPS[5:], 4.82, 3.62, w, gap=22.0, fills=[None, None, None, None, BOX_FILL_START])
    for a, b_ in zip(left[:-1], left[1:]):
        route(ax, a, "bottom", b_, "top")
    for a, b_ in zip(right[:-1], right[1:]):
        route(ax, a, "bottom", b_, "top")
    xm = 0.5 * (left[0].cx + left[0].w / 2 + right[0].cx - right[0].w / 2)
    route(ax, left[-1], "right", right[0], "left", via=[("x", xm)])
    for k, bx in enumerate(left + right, 1):
        x0, y1 = bx.side("top", 0.0)
        step_marker(ax, (x0 - pt(ax, 2.0), y1 + pt(ax, 3.0)), k, r=10.5)
    assert len(left + right) == 10
    assert all(b_.cy < a.cy for a, b_ in zip(left[:-1], left[1:])), "each column reads down"
    trim_canvas(fig)
    save_figure(fig, "p85-workflow")


def _airfoil(c):
    """The SD7062 outline at chord c (mm), through the points of its coordinate file."""
    return c * np.asarray(WB.SD7062, float)


SPRUCE_FILL, BALSA_FILL = GOLD, HIGHLIGHT


def section():
    """The root section of the alternative box as built: the airfoil, two spruce-capped spars with
    balsa webs, a spruce stringer top and bottom, and the covering film."""
    v = _printed()
    b = WB.box()
    geo = b["geo"]
    c = geo["c"]
    B = WB.BOX
    up, lo = geo["up"], geo["lo"]
    fig, ax = canvas(6.5, xlim=(-12, 286.0), ylim=(-62.0, 66.0))
    ax.add_patch(Polygon(_airfoil(c), closed=True, fc="white", ec=INK, lw=LW_OUTLINE, zorder=3))
    cw, cd = B["cap"]
    a = B["a_st"]
    tw = B["t_web"]
    caps, webs = {}, {}
    for xf in (B["x_fs"], B["x_rs"]):
        X = c * xf
        zt, zb = c * up(xf), c * lo(xf)
        caps[xf, 1] = ax.add_patch(Rectangle((X - cw / 2, zt - cd), cw, cd, fc=SPRUCE_FILL, ec=INK, lw=0.8, zorder=5))
        caps[xf, -1] = ax.add_patch(Rectangle((X - cw / 2, zb), cw, cd, fc=SPRUCE_FILL, ec=INK, lw=0.8, zorder=5))
        webs[xf] = ax.add_patch(Rectangle((X - tw / 2, zb + cd), tw, zt - zb - 2 * cd, fc=BALSA_FILL, ec=INK, lw=0.8,
                                          zorder=4))
    X = c * B["x_st"]
    zt, zb = c * up(B["x_st"]), c * lo(B["x_st"])
    ax.add_patch(Rectangle((X - a / 2, zt - a), a, a, fc=SPRUCE_FILL, ec=INK, lw=0.8, zorder=5))
    ax.add_patch(Rectangle((X - a / 2, zb), a, a, fc=SPRUCE_FILL, ec=INK, lw=0.8, zorder=5))
    xfs, xrs = c * B["x_fs"], c * B["x_rs"]
    callout(ax, (xfs, c * up(B["x_fs"])), f"spar cap, spruce, {v['cap-w']} × {v['cap-d']} mm", at=(-8.0, 54.0),
            fs=FS_SMALL, backing=False, gap=3.0, ha="left")
    callout(ax, (X, zt), f"stringer, spruce, {v['a-st']} × {v['a-st']} mm", at=(113, 54), fs=FS_SMALL,
            backing=False, gap=3.0, ha="left")
    zw = 0.5 * (c * up(B["x_rs"]) + c * lo(B["x_rs"]))
    callout(ax, (xrs - tw / 2, zw), f"spar web, balsa, {v['t-web']} mm,\ngrain vertical", at=(xrs - 13.0, 14.0),
            fs=FS_SMALL, backing=False, gap=2.0, ha="right")
    xfilm = 0.80
    callout(ax, (c * xfilm, c * lo(xfilm)), f"covering film, {v['t-film']} mm", at=(196.0, -24.0), fs=FS_SMALL,
            backing=False, gap=3.0, ha="left")
    # the chord and the two spars
    zd = -46.0
    dimension(ax, (0.0, zd), (c, zd), f"chord, {v['c']} mm", label_side=-1, fs=FS_SMALL, extension=False)
    for xx, s_ in ((xfs, f"front spar, {v['xfs-pct']}%"), (xrs, f"rear spar, {v['xrs-pct']}%")):
        ax.plot([xx, xx], [c * lo(xx / c) - 3.0, zd + 4.0], color=GRAY, lw=LW_THIN, zorder=2, ls=(0, (3, 2)))
        text(ax, (xx, zd + 8.0), s_, direction=0, dist=4, fs=FS_SMALL, backing=False)
    # what was drawn: the webs at their stations, the spars to their depths
    for xf in (B["x_fs"], B["x_rs"]):
        close_to(webs[xf].get_x() + webs[xf].get_width() / 2.0, c * xf, 1e-9, "the web at its spar station")
        top, bot = caps[xf, 1], caps[xf, -1]
        close_to(top.get_y() + top.get_height() - bot.get_y(), geo["depth"][xf], 1e-9, "the spar to its depth")
    close_to(caps[B["x_fs"], 1].get_y() + cd - caps[B["x_fs"], -1].get_y(), num(v["h-fs"]), 0.05, "the printed depth")
    trim_canvas(fig)
    save_figure(fig, "p85-section")


def _box_points(b, dz=0.0):
    """Boom positions (X, Z) in mm, chord axes, optionally shifted up by dz."""
    r = b["geo"]["r"].copy()
    r[:, 1] += dz
    return r


HEAD_AT = (0.62, 0.62, 0.62, 0.62, 0.40, 0.88)    # the walk's arrowhead on each panel (panel 6: its lower half)
NUM_AT = (0.30, 0.30, 0.30, 0.30, 0.72, 0.25)     # where each panel's number sits along it
SC_LINE = dict(color=INK, lw=LW_THIN, ls=(0, (6.0, 2.0, 1.4, 2.0)))   # a reference line, not a limit


def _outward(p0, p1):
    """Unit vector to the left of the walk from p0 to p1: outside the cell."""
    d = (p1 - p0) / np.hypot(*(p1 - p0))
    return np.array([-d[1], d[0]])


def _panel_number(ax, xy, k, direction):
    """Panel number k in a small square box, beside the panel at xy."""
    an = text(ax, xy, str(k), direction=direction, dist=11, fs=FS_SMALL)
    an.set_bbox(dict(boxstyle="square,pad=0.22", fc="white", ec=INK, lw=0.7))
    return an


def idealized():
    """The same section as six booms joined by six panels: the cut in the front web, the walk,
    the centroid with the section axes, the shear center and the lift line. Boom numbers are
    plain, panel numbers boxed."""
    v = _printed()
    b = WB.box()
    s = b["s"]
    r = _box_points(b)
    c = b["geo"]["c"]
    fig, ax = canvas(6.5, xlim=(-8.0, 236.0), ylim=(-52.0, 62.0))
    for k in range(6):
        p0, p1 = r[k], r[(k + 1) % 6]
        web = WB.KIND[k] == "web"
        if k == 5:                                   # the front web, cut at its middle
            mid = 0.5 * (p0 + p1)
            gap = 3.0
            ln = ax.plot([p0[0], p0[0]], [p0[1], mid[1] - gap], color=INK, lw=2.6, zorder=4, solid_capstyle="butt")[0]
            ax.plot([p0[0], p0[0]], [mid[1] + gap, p1[1]], color=INK, lw=2.6, zorder=4, solid_capstyle="butt")
            for zz in (mid[1] - gap, mid[1] + gap):
                ax.plot([p0[0] - 3.0, p0[0] + 3.0], [zz, zz], color=INK, lw=0.9, zorder=4)
            motion_heads(ax, [p0[0], p0[0]], [p0[1], mid[1] - gap], (HEAD_AT[k],), line=ln, zorder=5)
            text(ax, (p0[0] - 3.0, mid[1]), "cut", direction=180, dist=3, fs=FS_SMALL, backing=False)
        else:
            ln = ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=INK, lw=2.6 if web else LW_DETAIL, zorder=4,
                         solid_capstyle="butt")[0]
            motion_heads(ax, [p0[0], p1[0]], [p0[1], p1[1]], (HEAD_AT[k],), line=ln, zorder=5)
        at = p0 + NUM_AT[k] * (p1 - p0)
        nrm = _outward(p0, p1)
        _panel_number(ax, at, k + 1, math.degrees(math.atan2(nrm[1], nrm[0])))
    rmax = max(b["B"])
    for i in range(6):
        rr = pt(ax, 6.0) * math.sqrt(b["B"][i] / rmax)
        ax.add_patch(Circle(tuple(r[i]), rr, fc=GOLD, ec=INK, lw=0.9, zorder=6))
        top = i < 3
        text(ax, tuple(r[i]), str(i + 1), direction=90 if top else -90, dist=8, fs=FS_SMALL, backing=False)
    # the centroid and the section axes
    o = (s["Xb"], s["Zb"])
    kind_arrow(ax, o, (o[0] + 22.0, o[1]), "axis")
    kind_arrow(ax, o, (o[0], o[1] + 11.0), "axis")
    text(ax, (o[0] + 22.0, o[1]), "$y$", direction=0, dist=3, fs=FS_SMALL, backing=False)
    text(ax, (o[0], o[1] + 11.0), "$z$", direction=180, dist=7, fs=FS_SMALL, backing=False)
    ax.plot([o[0]], [o[1]], "o", ms=5.0, mfc="white", mec=INK, mew=1.2, zorder=7)
    text(ax, (o[0] + 3.0, o[1] - 6.5), "centroid", direction=0, dist=0, fs=FS_SMALL, backing=False, va="center")
    # the shear center line and the lift line
    zb_ = min(r[:, 1]) - 12
    zt_ = max(r[:, 1]) + 14.0
    xs = b["X_sc"]
    sc = ax.plot([xs, xs], [zb_ + 4.0, zt_ - 2.0], zorder=3, **SC_LINE)[0]
    text(ax, (xs, zt_ - 2.0), f"shear center, {v['Xsc-c']}$c$", direction=90, dist=3, fs=FS_SMALL, backing=False)
    xa = 0.25 * c
    lift = kind_arrow(ax, (xa, zb_ - 6.0), (xa, zb_ + 10.0), "force")
    text(ax, (xa, zb_ - 6.0), "$V_z$ on the lift line,\nthe quarter chord", direction=-90, dist=3, fs=FS_SMALL,
         backing=False)
    # the walk, and the two kinds of panel
    text(ax, (64.0, 9.0), "walk,\nclockwise", fs=FS_SMALL, backing=False)      # inside the loop it names
    pw = r[2] + 0.80 * (r[3] - r[2])
    callout(ax, pw, "web: shear,\nno direct stress", at=(192.0, 18.0), fs=FS_SMALL, backing=False, gap=4.0)
    pf = r[3] + 0.78 * (r[4] - r[3])
    callout(ax, pf, "film: shear only", at=(150.0, -30.0), fs=FS_SMALL, backing=False, gap=4.0, ha="center")
    # what was drawn: the shear center and the lift line at their chord stations
    close_to(sc.get_xdata()[0] / c, num(v["Xsc-c"]), 6e-4, "the shear-center line at its printed station")
    (xa0, _), (xa1, _) = lift._posA_posB                # the ends the arrow patch holds
    close_to(0.5 * (xa0 + xa1), num(v["xac"]), 0.005, "the drawn lift arrow on the quarter chord")
    assert abs(xa - xs) > pt(ax, 12), "the lift line and the shear-center line are drawn apart"
    trim_canvas(fig)
    save_figure(fig, "p85-idealized")


Q_SCALE = 5.0        # mm of strip per N/mm of shear flow


def _flows(ax, r, q, labels, cut=False):
    """Strips of width proportional to |q| on the outside of each panel, an arrowhead on the
    panel for the direction the flow runs, and the value (a magnitude) beside each strip. With
    cut, the front web is drawn with the gap and ticks of the cut, carrying nothing."""
    widths = []
    for k in range(6):
        p0, p1 = r[k], r[(k + 1) % 6]
        nrm = _outward(p0, p1)
        web = WB.KIND[k] == "web"
        if cut and k == 5:
            mid = 0.5 * (p0 + p1)
            gap = 3.0
            for a0, a1 in ((p0[1], mid[1] - gap), (mid[1] + gap, p1[1])):
                ax.plot([p0[0], p0[0]], [a0, a1], color=INK, lw=2.6, zorder=4, solid_capstyle="butt")
            for zz in (mid[1] - gap, mid[1] + gap):
                ax.plot([p0[0] - 3.0, p0[0] + 3.0], [zz, zz], color=INK, lw=0.9, zorder=4)
            text(ax, mid, "cut, $q_b$ = 0", direction=180, dist=11, fs=FS_SMALL, backing=False)
            widths.append(0.0)
            continue
        ln = ax.plot([p0[0], p1[0]], [p0[1], p1[1]], color=INK, lw=2.6 if web else LW_DETAIL, zorder=4,
                     solid_capstyle="butt")[0]
        w = Q_SCALE * abs(q[k])
        g = pt(ax, 5.0)
        poly = np.array([p0 + g * nrm, p1 + g * nrm, p1 + (g + w) * nrm, p0 + (g + w) * nrm])
        ax.add_patch(Polygon(poly, closed=True, fc=HIGHLIGHT, ec=INK, lw=0.7, zorder=3))
        widths.append(float(np.hypot(*(poly[2] - poly[1]))))
        xs, zs = ([p0[0], p1[0]], [p0[1], p1[1]]) if q[k] > 0 else ([p1[0], p0[0]], [p1[1], p0[1]])
        motion_heads(ax, xs, zs, (0.5,), line=ln, zorder=5)
        ang = math.degrees(math.atan2(nrm[1], nrm[0]))
        text(ax, 0.5 * (p0 + p1) + (g + w) * nrm, labels[k], direction=ang, dist=3, fs=FS_SMALL, backing=False)
    for i in range(6):
        ax.add_patch(Circle(tuple(r[i]), pt(ax, 3.2), fc=GOLD, ec=INK, lw=0.8, zorder=6))
    return np.array(widths)


def shear_flow():
    """The open-section flow q_b (cut in the front web) above, the total flow q of the closed cell
    below, at one scale."""
    v = _printed()
    b = WB.box()
    dz = 82.0
    fig, ax = canvas(6.5, xlim=(8.0, 214.0), ylim=(-36.0, dz + 40.0))
    r_top = _box_points(b, dz)
    r_bot = _box_points(b, 0.0)
    w_top = _flows(ax, r_top, b["qb"], [v[f"qb{k + 1}"].replace(MINUS, "") for k in range(6)], cut=True)
    w_bot = _flows(ax, r_bot, b["q"], [v[f"q{k + 1}"].replace(MINUS, "") for k in range(6)])
    for rr, s_ in ((r_top, "Open section, $q_b$, N/mm"), (r_bot, "Closed cell, total $q$, N/mm")):
        text(ax, (rr[5, 0] - 30.0, rr[0, 1] + 18.0), s_, direction=0, dist=0, fs=FS_LABEL, backing=False)
    close_to(np.sum(b["q"] * b["pn"]["d"][:, 1]), b["Vz"], 1e-9, "the drawn flows carry V_z")
    close_to(float(np.max(np.abs(w_bot / Q_SCALE - np.abs(b["q"])))), 0.0, 1e-9, "each strip is as wide as its flow")
    assert w_top[5] == 0.0 and w_top[2] == max(w_top), "the cut carries nothing; the rear web the most"
    trim_canvas(fig)
    save_figure(fig, "p85-shear-flow")


def stringer_column():
    """Margin of safety of the top stringer against the rib pitch: as a column (its direct stress with
    the film's compression against the Euler stress, or the allowable where that is lower), and as a
    beam-column under the film's pull (the bending between ribs added, amplified by the compression).
    The pitches the page quotes are points on their curves (filled passes, open fails); labels
    give the two pitches of zero margin where the curves cross zero."""
    v = _printed()
    b = WB.box()
    fig, ax = data_axes(6.5, 3.6, grid=False)
    fig.subplots_adjust(left=0.12, right=0.97, bottom=0.16, top=0.97)
    L = np.linspace(20.0, 80.0, 601)
    sax = -b["em"][1]["sax"]
    col = np.array([min(WB.column_stress(x), WB.SIG_ST) / sax - 1.0 for x in L])
    bc = np.array([WB.edge_members(b, x)[1]["ms"] for x in L])
    shown = bc > -0.67
    c_line = ax.plot(L, col, **series_kw(0))[0]
    b_line = ax.plot(L[shown], bc[shown], **series_kw(1))[0]
    ax.axhline(0.0, zorder=3, **LIMIT_KW)
    ax.set_xlim(20, 80)
    ax.set_ylim(-0.65, 0.55)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: f"{t + 0.0:.1f}".replace("-", "−")))
    ax.set_xlabel("Rib pitch $L$, the column length, mm")
    ms0 = text(ax, (80.0, 0.0), "M.S. = 0", direction=90, dist=3, fs=FS_SMALL, color=STEEL, ha="right", backing=False)
    ax.set_ylabel("Margin of safety, top stringer")
    text(ax, (25.0, float(col[0])), "column", direction=90, dist=3, fs=FS_SMALL, backing=False)
    x_end = float(L[shown][-1])
    bc_lab = text(ax, (x_end, float(bc[shown][-1])), "beam-column, with the film's pull", direction=0, dist=6,
                  offset=(0.0, 12), fs=FS_SMALL, color=series_text(1), backing=False)
    pts = []
    for Lp, ms, ok, lab, d in ((b["L"], b["em"][1]["ms"], True, f"{v['pitch-built']} mm, passes", 45),
                               (b["trials"][-2]["L"], b["trials"][-2]["em"][1]["ms"], False, f"{v['pitch-fail']} mm, fails", -150),
                               (60.0, float(np.interp(60.0, L, col)), True, f"{v['pitch2']} mm, column passes", 45),
                               (80.0, float(col[-1]), False, f"{v['pitch1']} mm, column fails", -150)):
        pts.append((ax.plot([Lp], [ms], "o", ms=MS_POINT + 1, mfc=INK if ok else "white", mec=INK, mew=1.4, zorder=6,
                            clip_on=False)[0], ms, ok))
        text(ax, (Lp, ms), lab, direction=d, dist=7, fs=FS_SMALL, backing=False)
    for Lz, lab in ((b["L_zero"], v["Lzero"]), (b["L_col"], v["Lcol"])):
        text(ax, (Lz, 0.0), f"{lab} mm", direction=40, dist=5, fs=FS_SMALL, backing=False)
    # what was drawn
    close_to(float(np.interp(b["L_col"], *c_line.get_data())), 0.0, 0.002, "the column curve crosses zero at L_col")
    close_to(float(np.interp(b["L_zero"], *b_line.get_data())), 0.0, 0.002, "the beam-column crosses zero at L_zero")
    for mk, ms, ok in pts:
        assert (mk.get_markerfacecolor() == INK) == ok == (ms >= 0.0), "filled passes, open fails"
    assert bc_lab.get_color() == series_text(1) and ms0.get_text() == "M.S. = 0", "the labels match their lines"
    assert all("0" != t.get_text() for t in ax.get_yticklabels()), "one decimal on every tick"
    save_figure(fig, "p85-stringer-column")


MS_CUT = 2.0
GROUP_GAP = 0.6       # rows of space between the booms, the panels, and the stringer and rib


def margins_chart():
    """Margin of safety of every row: bars from zero in three groups (booms, panels, stringer and
    rib), the failing row hatched as in page 8.2's spar selection, long bars cut at MS_CUT with
    their value written."""
    rows = margin_rows(_printed())
    n = len(rows)
    group = [0] * 6 + [1] * 6 + [2] * (n - 12)
    ys = np.array([-(i + GROUP_GAP * g) for i, g in enumerate(group)], float)
    fig, ax = data_axes(6.5, 5.8, grid=False)
    fig.subplots_adjust(left=0.42, right=0.96, bottom=0.10, top=0.955)
    drawn = []
    for y, r in zip(ys, rows):
        ms = r["ms"]
        end = min(ms, MS_CUT)
        fail = ms < 0.0
        bar = ax.add_patch(Rectangle((min(0.0, end), y - 0.32), abs(end), 0.64, fc=FAIL_FILL if fail else PASS_FILL,
                                     hatch=FAIL_HATCH if fail else None, ec=STEEL if fail else INK, lw=1.0, zorder=3))
        drawn.append(bar.get_x() + (0.0 if fail else bar.get_width()))
        if ms > MS_CUT:
            ax.plot([MS_CUT - 0.05, MS_CUT + 0.05], [y - 0.42, y + 0.42], color=INK, lw=1.0, zorder=4)
        text(ax, (end, y), r["ms_txt"], direction=180 if fail else 0, dist=5, fs=FS_SMALL, backing=False)
    ax.axvline(0.0, zorder=4, **LIMIT_KW)
    ax.set_yticks(ys, [r["name"] for r in rows])
    ax.tick_params(axis="y", length=0)
    ax.set_ylim(ys[-1] - 0.7, 0.7)
    ax.set_xlim(-0.9, 2.5)
    ax.set_xticks(np.arange(-0.5, 2.01, 0.5))
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: f"{t + 0.0:.1f}".replace("-", "−")))
    ax.set_xlabel("Margin of safety at ultimate")
    ms0 = text(ax, (0.0, 0.7), "M.S. = 0", direction=90, dist=3, fs=FS_SMALL, color=STEEL, backing=False)
    assert sum(r["ms"] < 0 for r in rows) == 1, "one failing row: the top stringer at the next coarser pitch"
    assert ms0.get_text() == "M.S. = 0" and ms0.xy[0] == 0.0, "the zero line is labeled at its own x"
    close_to(float(np.max(np.abs(np.array(drawn) - np.minimum([r["ms"] for r in rows], MS_CUT)))), 0.0, 1e-12,
             "each bar ends at its margin")
    save_figure(fig, "p85-margins")


def ring_frame():
    """A ring frame pulled up at the top by the wing, held by the shear flow of the covering,
    q = P sin(theta) / (pi R): a strip of width proportional to q outside the ring."""
    v = _printed()
    R = 1.0
    fig, ax = canvas(4.2, xlim=(-1.95, 1.95), ylim=(-1.55, 1.85))
    th = np.linspace(0.0, 2.0 * math.pi, 361)
    ax.plot(R * np.sin(th), R * np.cos(th), color=INK, lw=LW_OUTLINE, zorder=4)
    k = 0.38                                       # drawn strip width at q_max
    strips = []
    for sgn in (1, -1):
        t = np.linspace(0.0, math.pi, 181)
        w = k * np.sin(t)
        outer = np.column_stack([sgn * (R + w) * np.sin(t), (R + w) * np.cos(t)])
        inner = np.column_stack([sgn * R * np.sin(t), R * np.cos(t)])[::-1]
        strips.append(ax.add_patch(Polygon(np.vstack([outer, inner]), closed=True, fc=HIGHLIGHT, ec=INK, lw=0.7,
                                           zorder=3)))
        for t0 in (0.30 * math.pi, 0.5 * math.pi, 0.70 * math.pi):
            tt = np.array([t0 - 0.06, t0 + 0.06])
            rm = R + 0.5 * k * np.sin(tt)
            xs, zs = sgn * rm * np.sin(tt), rm * np.cos(tt)
            ln = ax.plot(xs, zs, lw=0.0)[0]
            motion_heads(ax, xs, zs, (1.0,), line=ln, zorder=6)
    kind_arrow(ax, (0.0, R), (0.0, R + 0.62), "force")
    text(ax, (0.0, R + 0.62), f"$P$ = {v['P']} N, the wing", direction=90, dist=3, fs=FS_SMALL, backing=False)
    text(ax, (R + k, 0.0), f"$q$ = {v['qmax']} N/mm", direction=0, dist=4, fs=FS_SMALL, backing=False)
    t1 = math.radians(50.0)
    ax.plot([0.0, 0.0], [0.0, R], color=GRAY, lw=LW_THIN, ls=(0, (3, 2)), zorder=2)
    ax.plot([0.0, R * math.sin(t1)], [0.0, R * math.cos(t1)], color=INK, lw=LW_THIN, zorder=2)
    text(ax, (0.5 * R * math.sin(t1), 0.5 * R * math.cos(t1)), "$R$", direction=-40, dist=4, fs=FS_SMALL, backing=False)
    angle_arc(ax, (0.0, 0.0), 0.32, 40.0, 90.0, "$\\theta$")
    ax.plot([0.0], [0.0], "o", ms=3.0, color=INK, zorder=5)
    text(ax, (0.0, -0.42), "frame", fs=FS_SMALL, backing=False)
    text(ax, (0.0, -R), "skin flow, $q = P\\sin\\theta/(\\pi R)$", direction=-90, dist=10, fs=FS_SMALL, backing=False)
    # what was drawn: each strip is widest at the sides, theta = 90 deg, and closes at the top and bottom
    for sp in strips:
        xy = sp.get_xy()
        rad = np.hypot(xy[:, 0], xy[:, 1])
        i = int(np.argmax(rad))
        close_to(abs(math.degrees(math.atan2(xy[i, 0], xy[i, 1]))), 90.0, 1.01, "the strip is widest at the side")
        close_to(rad.max() - R, k, 1e-9, "the widest strip is q_max")
    trim_canvas(fig)
    save_figure(fig, "p85-ring-frame")


def ring_moment():
    """Bending moment along the ring frame over P R, positive with the outer face in tension. The
    quoted values are filled markers on the curve."""
    v = _printed()
    f = WB.frame()
    phi, m = np.degrees(f["phi"]), -f["m"]
    fig, ax = data_axes(6.5, 3.2, grid=False)
    fig.subplots_adjust(left=0.14, right=0.97, bottom=0.18, top=0.95)
    curve = ax.plot(phi, m, **series_kw(0))[0]
    ax.axhline(0.0, color=INK, lw=0.9, zorder=2)
    ax.set_xlim(0, 360)
    ax.set_xticks(np.arange(0, 361, 45))
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: f"{t:.0f}°"))
    ax.set_ylim(-0.17, 0.30)
    ax.set_xlabel("Angle $\\theta$ from the load, around the frame")
    ax.set_ylabel("Moment, $M/(PR)$")
    th_ = num(v["Mside-deg"])
    pts = [(0.0, f["k"]), (360.0, f["k"]), (180.0, float(np.interp(180.0, phi, m))), (th_, num(v["Mside"])),
           (360.0 - th_, num(v["Mside"]))]
    ax.plot([p[0] for p in pts], [p[1] for p in pts], "o", ms=MS_POINT, color=INK, zorder=5, clip_on=False, lw=0)
    text(ax, (0.0, f["k"]), f"{v['k']} at the load", direction=0, dist=9, fs=FS_SMALL)
    text(ax, (180.0, pts[2][1]), f"{v['M180']}, bottom", direction=90, dist=7, fs=FS_SMALL)
    text(ax, (th_, num(v["Mside"])), f"{v['Mside']} at {v['Mside-deg']}°", direction=-90, dist=6, fs=FS_SMALL)
    x, y = curve.get_data()
    close_to(float(np.max(y)), num(v["k4"]), 6e-5, "the drawn maximum is the printed coefficient")
    i = int(np.argmin(y))
    close_to(float(y[i]), num(v["Mside"]), 6e-4, "the drawn minimum is the printed one")
    close_to(min(x[i], 360.0 - x[i]), th_, 0.6, "at the printed angle")
    assert not any(g.get_visible() for g in ax.get_xgridlines() + ax.get_ygridlines()), "no grid"
    assert "deg" not in ax.get_xlabel(), "the unit once, on the ticks"
    save_figure(fig, "p85-ring-moment")


def make_all():
    workflow()
    section()
    idealized()
    shear_flow()
    stringer_column()
    margins_chart()
    ring_frame()
    ring_moment()


def values():
    """Every number page 8.5 prints."""
    v = _printed()
    _check_table_against_text(v)
    for k, val in v.items():
        record(TAG, k, val)

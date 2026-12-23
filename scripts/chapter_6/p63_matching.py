"""Figures and values of 6.3 Matching the motor and the propeller (notes/chapter-6/matching.md).

The operating point (motor torque and propeller torque against rotation speed), the thrust
at three throttle settings against the trimmed drag, the forces of the ground roll and the
speed against the distance along the runway for three states of the pack, the checks of the
parts as shares of their limits, the two sets of efficiencies (at the thrust required, for
the energy of Chapter 3, and at full throttle, for the constraint diagram of Chapter 2)
against the assumed ones, and the installation (the thrust line, and the front view of the
propeller disk with the fuselage behind it and the ground below). The looks of the lines,
markers and bars are the roles of chapter_6/style.py. The propeller data are published (chapter_6/propdata.py); the motor, the
pack and the aircraft are invented for these notes. Nothing here is a given of the course
RFP or a value of an aircraft designed for it.

values() records each printed step. A later step uses the digits printed before it
(scripts/check_chains.py checks this on the page).
"""
from matplotlib.patches import Circle, Rectangle

from chapter_6.style import *
from chapter_6 import example as E
from chapter_6.example import (B, N, num, EX, MOTOR, ESC, PACK, KT, R, I0, V_NOM, V_FULL, D, CONDITIONS, COND_NAMES,
                               THRUST_LINE)
from chapter_2.example import v_liftoff, load_factor, wp_cruise
from chapter_2.drawing2 import aircraft_side, cg_mark
from chapter_3 import example as c3
from chapter_5.example import GEO, N as N5
import json as _json

C3V = _json.loads((SCRIPTS / "chapter_3" / "values.json").read_text())["takeoff-weight"]     # as page 3.3 prints them

TAG = "p63"
RPM = 60.0 / (2.0 * math.pi)
THROTTLES = (1.0, 0.75, 0.5)
TRIAL_RPM = (8000, 9000, 10000)        # trial rotation speeds of the table of the operating point
SEGMENTS = ("takeoff",) + CONDITIONS
ASSUMED = dict(takeoff="eta_to", climb="eta_cl", turn="eta_tu", cruise="eta_cr")
FULL = ("takeoff", "climb", "turn", "cruise")          # the constraints of Chapter 2 that set a power, in the order of this page
FULL_NAMES = dict(takeoff="Takeoff", climb="Climb", turn="Turn", cruise="Cruise")
UNPRINTED = {"CM-thrust", "D-in", "E3-store", "V-cell-0", "climb-CD", "climb-CL", "m3-pack", "speed-rule", "survey-CD",
             "survey-CL", "t-flight", "turn-CD", "turn-CL", "z-T-mm"}     # computed here, not printed on the page
_CACHE = {}


def _points():
    """Thrust required and the operating point of each airborne segment (exact numbers)."""
    return E.flight_ops()


def _printed():
    """The printed chain of the page."""
    if "v" not in _CACHE:
        _CACHE["v"] = _chain()
    return dict(_CACHE["v"])


def _chain():
    v = {k: B[k] for k in ("W0", "S", "rho", "D", "D-in", "V-nom", "V-full", "capacity", "Kv", "I0", "I-max", "P-max", "Kt",
                           "R", "rpm-0", "T-0", "P-0", "I-0", "PB-0", "I-peak", "PB-peak", "V-peak", "V-max", "I-peak-full",
                           "PB-peak-full", "Vb-peak-full", "V-max-full", "Voc-0", "V-cell-0", "R-pack", "E-pack", "e-B",
                           "m-pack")}
    rho = N("rho")
    # ---- the operating point at rest, full throttle
    o = E.operate(0.0)
    rpm0 = N("rpm-0")
    v["n-0"] = fmt(rpm0 / 60.0, 5)
    assert abs(num(v["n-0"]) * 60.0 - rpm0) < 1e-9, "the printed rev/s is exact"
    v["omega-0"] = fmt_dec(2.0 * math.pi * rpm0 / 60.0, 1)
    v["I-0-chain"] = fmt_dec((N("V-nom") - N("Kt") * num(v["omega-0"])) / N("R"), 1)
    assert v["I-0-chain"] == v["I-0"], "the current of the printed chain is the current of the model"
    v["Qm-0"] = fmt_dec(N("Kt") * (N("I-0") - N("I0")), 3)
    v["CP-0"] = fmt_dec(float(E.cp(0.0)), 4)
    v["CT-0"] = fmt_dec(float(E.ct(0.0)), 4)
    v["D4"] = fmt(N("D") ** 4, 4)
    v["D5"] = fmt(N("D") ** 5, 4)
    v["Qp-0"] = fmt_dec(num(v["CP-0"]) * rho * num(v["n-0"]) ** 2 * num(v["D5"]) / (2.0 * math.pi), 3)
    assert v["Qp-0"] == v["Qm-0"], "the two printed torques agree at the operating point"
    close_to(o["Q"], num(v["Qm-0"]), 0.0006, "the printed torque is the torque of the model")
    v["P-0-chain"] = fmt_dec(num(v["Qm-0"]) * num(v["omega-0"]), 0)
    assert v["P-0-chain"] == v["P-0"]
    v["T-0-chain"] = fmt_dec(num(v["CT-0"]) * rho * num(v["n-0"]) ** 2 * num(v["D4"]), 1)
    assert v["T-0-chain"] == v["T-0"]
    v["PB-0-chain"] = fmt_dec(N("V-nom") * N("I-0"), 0)
    assert v["PB-0-chain"] == v["PB-0"]
    v["eta-m-0"] = fmt_dec(N("P-0") / N("PB-0"), 2)
    v["TW-0"] = fmt_dec(N("T-0") / N("W0"), 2)
    # the predicted static point against the bench row of the same propeller, which was kept out of the fit
    _, _, Ih, rpmh, gh = E.BENCH[E.HELD_OUT]
    v["b-rpm"] = fmt_dec(rpmh, 0)
    v["b-I"] = fmt_dec(Ih, 1)
    v["b-g"] = fmt_dec(gh, 0)
    v["b-kg"] = fmt_dec(gh / 1000.0, 3)
    v["g"] = fmt_dec(EX["g"], 2)
    v["b-T"] = fmt_dec(num(v["b-kg"]) * num(v["g"]), 1)
    v["b-rpm-err"] = fmt_dec(100.0 * (rpm0 / rpmh - 1.0), 1)
    v["b-I-err"] = fmt_dec(100.0 * abs(N("I-0") / Ih - 1.0), 1)
    v["b-T-err"] = fmt_dec(100.0 * (N("T-0") / num(v["b-T"]) - 1.0), 1)
    assert N("I-0") < Ih and rpm0 > rpmh and N("T-0") > num(v["b-T"]), "the model turns faster, draws less and pulls more than the bench row"
    # trial speeds: the two torques on each side of the operating point
    for rpm in TRIAL_RPM:
        w = rpm / RPM
        v[f"trial-{rpm}"] = fmt_dec(rpm, 0)
        v[f"Qm-{rpm}"] = fmt_dec(float(E.motor_torque(w)), 3)
        v[f"Qp-{rpm}"] = fmt_dec(float(E.prop_torque(w)), 3)
    assert num(v["Qm-9000"]) > num(v["Qp-9000"]) and num(v["Qm-10000"]) < num(v["Qp-10000"])
    # what assuming the speed costs
    v["rpm-KvV"] = fmt_dec(N("Kv") * N("V-nom"), 0)
    v["rpm-ratio"] = fmt_dec(num(v["rpm-KvV"]) / rpm0, 2)
    v["rpm-over"] = fmt_dec(100.0 * (num(v["rpm-ratio"]) - 1.0), 0)
    v["T-factor"] = fmt_dec(num(v["rpm-ratio"]) ** 2, 2)
    v["P-factor"] = fmt_dec(num(v["rpm-ratio"]) ** 3, 2)
    # ---- the flight points
    pts = _points()
    for k, p in pts.items():
        v[f"{k}-V"] = fmt_dec(p["V"], 1) if abs(p["V"] - round(p["V"])) > 1e-9 else fmt_dec(p["V"], 0)
        v[f"{k}-CL"] = fmt_dec(p["CL"], 3)
        v[f"{k}-CD"] = fmt_dec(p["CD"], 4)
        v[f"{k}-T"] = fmt_dec(p["T_req"], 2)
        v[f"{k}-thr"] = fmt_dec(p["thr"], 2)
        v[f"{k}-rpm"] = fmt_dec(p["rpm"], 0)
        v[f"{k}-J"] = fmt_dec(p["J"], 2)
        v[f"{k}-P"] = fmt_dec(p["P"], 1)
        v[f"{k}-I"] = fmt_dec(p["I"], 1)
        v[f"{k}-PB"] = fmt_dec(p["PB"], 1)
        v[f"{k}-IB"] = fmt_dec(num(v[f"{k}-PB"]) / N("V-nom"), 1)
        close_to(p["thr"] * p["I"], num(v[f"{k}-IB"]), 0.06, f"{k}: battery current = throttle setting times motor current")
        v[f"{k}-eta-p"] = fmt_dec(num(v[f"{k}-T"]) * p["V"] / num(v[f"{k}-P"]), 2)
        v[f"{k}-eta-m"] = fmt_dec(num(v[f"{k}-P"]) / num(v[f"{k}-PB"]), 2)
        close_to(p["eta_p"], num(v[f"{k}-eta-p"]), 0.006, f"{k}: propeller efficiency")
        close_to(p["eta_m"], num(v[f"{k}-eta-m"]), 0.006, f"{k}: motor efficiency")
    v["cruise-Q"] = fmt_dec(pts["cruise"]["Q"], 3)
    # the cruise row, worked out
    v["q-cr"] = fmt_dec(0.5 * rho * EX["V_cr"] ** 2, 1)
    v["CL-cr-chain"] = fmt_dec(N("W0") / (num(v["q-cr"]) * N("S")), 3)
    assert v["CL-cr-chain"] == v["cruise-CL"]
    v["D-cr-chain"] = fmt_dec(num(v["q-cr"]) * N("S") * num(v["cruise-CD"]), 2)
    assert v["D-cr-chain"] == v["cruise-T"]
    v["cruise-J-chain"] = fmt_dec(EX["V_cr"] / (num(v["cruise-rpm"]) / 60.0 * N("D")), 2)
    assert v["cruise-J-chain"] == v["cruise-J"]
    v["gamma"] = fmt_dec(EX["gamma"], 0)
    v["n-turn"] = fmt_dec(load_factor(EX), 3)
    full_cr = E.operate(EX["V_cr"])
    v["P-full-cr"] = fmt_dec(full_cr["P"], 0)
    v["T-full-cr"] = fmt_dec(full_cr["T"], 1)
    v["Phi"] = fmt_dec(EX["Phi"], 2)
    v["Phi-computed"] = fmt_dec(num(v["cruise-P"]) / num(v["P-full-cr"]), 2)
    # the share of the design power that the cruise line of Chapter 2 needed at the design point, with its own numbers
    v["Phi-ch2"] = fmt_dec(EX["Phi"] * c3.SIZ["WP"] / float(wp_cruise(c3.SIZ["WS"], EX)), 2)
    assert num(v["Phi-ch2"]) < num(v["Phi"]), "the cruise line of Chapter 2 was not the one that set the power"
    # full throttle at the speed of each constraint of Chapter 2 that sets a power
    for k, V in (("climb", v_liftoff(EX)), ("turn", EX["V_turn"]), ("cruise", EX["V_cr"])):
        o = E.operate(V)
        v[f"ft-{k}-V"] = fmt_dec(V, 1) if abs(V - round(V)) > 1e-9 else fmt_dec(V, 0)
        v[f"ft-{k}-T"] = fmt_dec(o["T"], 2)
        v[f"ft-{k}-P"] = fmt_dec(o["P"], 1)
        v[f"ft-{k}-eta"] = fmt_dec(num(v[f"ft-{k}-T"]) * V / num(v[f"ft-{k}-P"]), 2)
        close_to(o["eta_p"], num(v[f"ft-{k}-eta"]), 0.006, f"{k}: propeller efficiency at full throttle")
        v[f"ft-{k}-assumed"] = fmt_dec(EX[ASSUMED[k]], 2)
    # ---- the checks, on a fully charged pack
    v["speed-rule"] = fmt_dec(E.SPEED_RULE, 0)
    v["rpm-limit"] = fmt_dec(E.SPEED_RULE / num(B["D-in"]), 0)
    v["Kv-check"] = fmt_dec(E.KV_CHECK, 0)
    v["rpm-full"] = fmt_dec(num(v["Kv-check"]) * N("V-full"), 0)
    v["esc-margin"] = fmt_dec(ESC["margin"], 1)
    v["I-esc-need"] = fmt_dec(ESC["margin"] * N("I-peak-full"), 1)
    v["I-esc"] = str(ESC["I_max"])
    v["C-peak"] = fmt_dec(N("I-peak-full") / N("capacity"), 1)
    v["C-max"] = str(PACK["C_max"])
    fp = E.full_pack_peak()
    v["rpm-loaded-full"] = fmt_dec(round(fp["rpm_max"], -2), 0)
    close_to(fp["rpm_max"], E.operate_pack(E.v_max(Voc=V_FULL))["rpm"], 1.0,
             "with the propeller on, the rotation speed is highest at the maximum level speed")
    assert num(v["rpm-loaded-full"]) < num(v["rpm-full"]) < num(v["rpm-limit"]), "the loaded speed is below the no-load speed"
    # ---- the takeoff
    g = E.ground_roll()
    v["s-roll"] = fmt_dec(g["s"], 1)
    v["t-roll"] = fmt_dec(g["t"], 1)
    v["s-TO"] = fmt_dec(EX["s_TO"], 0)
    v["V-TO"] = fmt_dec(v_liftoff(EX), 1)
    v["T-mean"] = fmt_dec(g["T_mean"], 1)
    v["T-TO"] = fmt_dec(E.operate(v_liftoff(EX))["T"], 1)
    # the same roll with the pack model: a full pack, and a pack at its nominal voltage with no load
    gf, gn = E.ground_roll(Voc=V_FULL), E.ground_roll(Voc=V_NOM)
    v["s-roll-full"] = fmt_dec(gf["s"], 1)
    v["s-roll-nom"] = fmt_dec(gn["s"], 1)
    v["s-room-nom"] = fmt_dec(num(v["s-TO"]) - num(v["s-roll-nom"]), 1)
    v["s-roll-spread"] = fmt_dec(num(v["s-roll-nom"]) - num(v["s-roll-full"]), 1)
    assert num(v["s-roll-full"]) < num(v["s-roll"]) < num(v["s-roll-nom"]) < num(v["s-TO"]), \
        "a higher pack voltage gives a shorter ground roll, and all three are inside the requirement"
    v["eta-to"] = fmt_dec(num(v["T-mean"]) * num(v["V-TO"]) / N("P-0"), 2)
    v["takeoff-eta-p"] = v["eta-to"]
    v["takeoff-eta-m"] = v["eta-m-0"]
    v["ft-takeoff-eta"] = v["eta-to"]
    v["ft-takeoff-assumed"] = fmt_dec(EX["eta_to"], 2)
    # what the takeoff equation of Chapter 2 needs at its assumed efficiency, without the margin of the design point
    v["T-mean-req"] = fmt_dec(_first_estimate(), 2)
    v["margin2"] = fmt_dec(EX["margin"], 1)
    v["P-req"] = fmt_dec(N("W0") / c3.SIZ["WP"], 0)
    v["P-to-need"] = fmt_dec(num(v["T-mean-req"]) * num(v["V-TO"]) / num(v["ft-takeoff-assumed"]), 0)
    assert num(v["P-to-need"]) < N("P-0") < num(v["P-req"]), "the system gives more than the takeoff needs at 0.50 and less than the design point"
    # the checks as shares of their limits (the figure prints them)
    shares = dict(rpm=(num(v["rpm-full"]), num(v["rpm-limit"])), I=(N("I-peak-full"), MOTOR["I_max"]),
                  PB=(N("PB-peak-full"), MOTOR["P_max"]), esc=(num(v["I-esc-need"]), ESC["I_max"]),
                  C=(num(v["C-peak"]), PACK["C_max"]), roll=(num(v["s-roll-nom"]), EX["s_TO"]))
    for k, (val, lim) in shares.items():
        v[f"share-{k}"] = fmt_dec(100.0 * val / lim, 0)
        assert val < lim, f"{k}: inside its limit"
    # ---- efficiencies: assumed and computed
    v["eta-m-assumed"] = fmt_dec(EX["eta_motor"], 2)
    for k in SEGMENTS:
        a = c3.SIZ["eta_survey"] if k == "survey" else EX[ASSUMED[k]]
        v[f"{k}-eta-p-assumed"] = fmt_dec(a, 2)
        v[f"{k}-overall-assumed"] = fmt_dec(num(v[f"{k}-eta-p-assumed"]) * num(v["eta-m-assumed"]), 2)
    v["takeoff-overall"] = fmt_dec(num(v["T-mean"]) * num(v["V-TO"]) / N("PB-0"), 2)
    assert num(v["takeoff-overall"]) >= num(v["takeoff-overall-assumed"])
    for k in CONDITIONS:          # from the battery to the thrust power: the thrust power over the battery power
        v[f"{k}-overall"] = fmt_dec(num(v[f"{k}-T"]) * pts[k]["V"] / num(v[f"{k}-PB"]), 2)
        close_to(pts[k]["eta_p"] * pts[k]["eta_m"], num(v[f"{k}-overall"]), 0.006, f"{k}: overall efficiency")
        assert num(v[f"{k}-overall"]) >= num(v[f"{k}-overall-assumed"]), "computed at or above assumed in every segment"
    v["climb-gap"] = fmt_dec(num(v["climb-overall"]) - num(v["climb-overall-assumed"]), 2)
    v["ft-climb-gap"] = fmt_dec(num(v["ft-climb-eta"]) - num(v["ft-climb-assumed"]), 2)
    # numbers of the alt texts of the thrust and ground-roll figures
    v["T0-75"] = fmt_dec(E.operate(0.0, THROTTLES[1])["T"], 0)       # whole newtons: these two are only in the alt text
    v["T0-50"] = fmt_dec(E.operate(0.0, THROTTLES[2])["T"], 0)
    v["Q-at-max"] = fmt_dec(KT * (MOTOR["I_max"] - I0), 2)
    v["V-s"] = fmt_dec(EX["V_s"], 0)
    v["V-max-nom"] = fmt_dec(E.v_max(Voc=V_NOM), 1)
    assert num(v["V-max-nom"]) < N("V-max") < N("V-max-full"), "a lower pack voltage gives a lower maximum level speed"
    Vd = np.linspace(EX["V_s"], 30.0, 721)
    v["V-min-drag"] = fmt_dec(float(Vd[int(np.argmin([E.drag(float(x)) for x in Vd]))]), 0)
    CDG = N5("CD0") + N5("K") * EX["CLG"] ** 2
    qS = 0.5 * rho * v_liftoff(EX) ** 2 * E.S
    v["R-0"] = fmt_dec(EX["mu"] * E.W0, 1)
    v["R-TO"] = fmt_dec(qS * CDG + EX["mu"] * (E.W0 - qS * EX["CLG"]), 1)
    # ---- the energy of the mission with the computed operating points
    d = c3.distances()
    t_to = 2.0 * EX["s_TO"] / v_liftoff(EX)
    rows = [("warmup", c3.SIZ["N_wu"] * t_to, N("PB-0")), ("takeoff", t_to, N("PB-peak")),
            ("climb", d["climb"] / pts["climb"]["V"], num(v["climb-PB"])),
            ("cruise", d["cruise"] / pts["cruise"]["V"], num(v["cruise-PB"])),
            ("survey", d["survey"] / pts["survey"]["V"], num(v["survey-PB"])),
            ("turn", d["turn"] / pts["turn"]["V"], num(v["turn-PB"]))]
    total = heat = 0.0
    for k, t, pb in rows:
        v[f"E-{k}-t"] = fmt_dec(t, 1)
        v[f"E-{k}-PB"] = fmt_dec(pb, 0) if pb >= 200.0 else fmt_dec(pb, 1)
        v[f"E-{k}"] = fmt_dec(num(v[f"E-{k}-t"]) * pb / 3600.0, 2)
        v[f"E3-{k}"] = C3V[f"E-{k}"]
        total += num(v[f"E-{k}"])
        heat += (pb / N("V-nom")) ** 2 * PACK["R"] * num(v[f"E-{k}-t"]) / 3600.0      # battery current squared times the pack resistance
    v["E-at-esc"] = fmt_dec(total, 2)
    v["E-heat"] = fmt_dec(heat, 2)
    v["E-heat-pct"] = fmt_dec(100.0 * num(v["E-heat"]) / num(v["E-at-esc"]), 1)
    v["E-mission"] = fmt_dec(num(v["E-at-esc"]) + num(v["E-heat"]), 2)
    v["E3-mission"] = C3V["E-flight"]
    close_to(sum(c3.fractions().values()) * N("W0") * c3.rho_B() / 3600.0, num(v["E3-mission"]), 0.02,
             "the mission energy of Chapter 3 as its page prints it")
    v["eta-use"] = fmt_dec(c3.SIZ["eta_use"], 2)
    v["eta-temp"] = fmt_dec(c3.SIZ["eta_temp"], 2)
    v["E-store"] = fmt_dec(num(v["E-mission"]) / (num(v["eta-use"]) * num(v["eta-temp"])), 1)
    v["E3-store"] = C3V["E-B"]
    v["m3-pack"] = C3V["m-B"]
    v["margin3"] = C3V["E-ratio"]
    v["margin"] = fmt_dec(num(v["E-pack"]) / num(v["E-mission"]), 2)
    v["margin-ch3"] = fmt_dec(num(v["E-pack"]) / num(v["E3-mission"]), 2)
    v["E-usable"] = fmt_dec(num(v["eta-use"]) * num(v["eta-temp"]) * num(v["E-pack"]), 2)
    v["usable-ratio"] = fmt_dec(num(v["E-usable"]) / num(v["E-mission"]), 2)
    assert num(v["usable-ratio"]) > 1.0, "the usable energy of the chosen pack covers the mission"
    v["m-need"] = fmt_dec(num(v["E-store"]) / num(v["e-B"]), 3)
    v["Ah-need"] = fmt_dec(num(v["E-store"]) / N("V-nom"), 2)
    v["t-flight"] = fmt_dec(sum(num(v[f"E-{k}-t"]) for k in ("climb", "cruise", "survey", "turn")) / 60.0, 1)
    # ---- installation
    v["d-f"] = fmt_dec(GEO["d_f"], 2)
    v["blockage"] = fmt_dec((num(v["d-f"]) / N("D")) ** 2, 3)
    v["blockage-pct"] = fmt_dec(100.0 * num(v["blockage"]), 0)
    v["z-T"] = fmt_dec(THRUST_LINE, 2)
    v["z-T-mm"] = fmt_dec(1000.0 * THRUST_LINE, 0)
    v["q-TO"] = fmt_dec(0.5 * rho * num(v["V-TO"]) ** 2, 1)
    v["mac"] = fmt_dec(N5("mac"), 3)
    v["M-thrust"] = fmt_dec(num(v["T-TO"]) * num(v["z-T"]), 2)
    v["CM-thrust"] = fmt_dec(-num(v["T-TO"]) * num(v["z-T"]) / (num(v["q-TO"]) * N("S") * num(v["mac"])), 3, minus="−")
    v["CM-thrust-abs"] = v["CM-thrust"].lstrip("−")
    v["CM-rot"] = fmt_dec(GEO["CM_rot"], 2)
    assert num(v["CM-thrust"]) < 0.0 and abs(num(v["CM-thrust"])) < num(v["CM-rot"]), \
        "nose down, and smaller than the nose-up moment page 5.3 uses for the rotation"
    # the front view: the nose gear of page 5.2 under a shaft on the axis of the fuselage (the axle at the lower end of the strut)
    gear = {g[0]: g for g in GEO["gear"]}
    v["strut-nose"] = fmt_dec(gear["Nose strut"][3], 2)
    v["wheel-d"] = fmt_dec(gear["Wheels"][3], 2)
    v["R-tip"] = fmt_dec(N("D") / 2.0, 4)
    v["shaft-height"] = fmt_dec(num(v["strut-nose"]) + num(v["wheel-d"]) / 2.0 + num(v["d-f"]) / 2.0, 3)
    v["tip-clearance"] = fmt_dec(num(v["shaft-height"]) - num(v["R-tip"]), 3)
    v["tip-clearance-mm"] = fmt_dec(1000.0 * num(v["tip-clearance"]), 0)
    assert num(v["tip-clearance"]) > 0.0, "the blade tips clear the ground"
    return v


def _first_estimate():
    """The mean thrust of the first estimate of page 6.2, as that page prints it."""
    from chapter_6 import p62_motor_battery as P62
    return num(P62._printed()["T-mean-req"])


# ============================================================================== figures
def operating_point():
    """Motor torque and propeller torque against rotation speed, at rest with full throttle and
    in cruise: each operating point is where the two curves of its condition cross."""
    v = _printed()
    pts = _points()
    fig, ax = torque_axes("Torque, $Q$, N·m")
    w = np.linspace(1.0, 12000.0 / RPM, 500)
    c, o = pts["cruise"], E.operate(0.0)
    assert abs(c["thr"] - THROTTLES[1]) < 0.005, "the cruise is flown at the throttle setting of the blue dashed role"
    q_max = KT * (MOTOR["I_max"] - I0)
    ax.axhline(q_max, zorder=3, **line_kw("boundary"))
    text(ax, (150.0, q_max), f"torque at the maximum\ncontinuous current, {v['I-max']} A", direction=90, dist=4,
         fs=FS_NOTE, ha="left", color=STEEL)
    # what the motor gives (supply), by throttle setting
    qm = E.motor_torque(w, 1.0)
    qm2 = E.motor_torque(w, c["thr"])
    ax.plot(w[qm >= 0] * RPM, qm[qm >= 0], zorder=5, **line_kw("full"))
    ax.plot(w[qm2 >= 0] * RPM, qm2[qm2 >= 0], zorder=5, **line_kw("t75"))
    # what the propeller needs (demand), at rest and at the cruise speed
    qp = np.array([float(E.prop_torque(x, 0.0)) for x in w])
    wmin = 2.0 * math.pi * c["V"] / (D * E.J_MAX)
    w2 = w[w >= wmin]
    qp2 = np.array([float(E.prop_torque(x, c["V"])) for x in w2])
    ax.plot(w * RPM, qp, zorder=4, **line_kw("demand"))
    ax.plot(w2 * RPM, qp2, zorder=4, **line_kw("demand2"))
    mark(ax, (o["rpm"], o["Q"]), "rest")
    mark(ax, (c["rpm"], c["Q"]), "cruise")
    label_curve(ax, w * RPM, qm, 8500.0, "motor,\nfull throttle", "full", offset=(52, 2), fs=FS_NOTE)
    label_curve(ax, w * RPM, qm2, 6500.0, f"motor,\nthrottle {v['cruise-thr']}", "t75", offset=(-48, 0), fs=FS_NOTE)
    label_curve(ax, w * RPM, qp, 4400.0, "propeller\nat rest", "demand", offset=(-36, 24), fs=FS_NOTE)
    text(ax, (w2[0] * RPM, qp2[0]), f"at {v['cruise-V']} m/s", direction=180, dist=7, fs=FS_NOTE, ha="right",
         color=text_color("demand2"))
    callout(ax, (o["rpm"], o["Q"]), f"at rest:\n{v['rpm-0']} rpm,\n{v['Qm-0']} N·m", at=(10380.0, 0.36), ha="left", fs=FS_NOTE)
    callout(ax, (c["rpm"], c["Q"]), f"cruise:\n{v['cruise-rpm']} rpm,\n{v['cruise-Q']} N·m", at=(8340.0, 0.085), ha="left",
            fs=FS_NOTE)
    close_to(float(E.motor_torque(o["omega"])), float(E.prop_torque(o["omega"])), 1e-6, "the two torques are equal at rest")
    close_to(float(E.motor_torque(c["omega"], c["thr"])), float(E.prop_torque(c["omega"], c["V"])), 1e-6,
             "the two torques are equal in cruise")
    assert o["Q"] < q_max and c["Q"] < q_max, "both operating points are below the torque at the maximum continuous current"
    save_figure(fig, "p63-operating-point")


def thrust_map():
    """Thrust at three throttle settings and the trimmed drag in level flight, against flight
    speed, on the axes of the thrust figure of page 6.1."""
    v = _printed()
    fig, ax = thrust_axes("Thrust and drag, N")
    Vs = np.linspace(0.0, 40.0, 201)
    place = {1.0: (5.0, (0, -15)), 0.75: (5.0, (0, 14)), 0.5: (3.6, (0, 14))}
    for thr in THROTTLES:
        role = THROTTLE_ROLE[thr]
        T = []
        for V in Vs:
            o = E.operate(float(V), thr)
            T.append(o["T"] if o is not None and o["T"] > 0.0 else np.nan)
        T = np.array(T)
        m = ~np.isnan(T)
        ax.plot(Vs[m], T[m], zorder=5, **line_kw(role))
        x_at, off = place[thr]
        label_curve(ax, Vs[m], T[m], x_at, THROTTLE_NAME[thr], role, offset=off, fs=FS_NOTE)
    Vd = np.linspace(EX["V_s"], 40.0, 200)
    Dd = np.array([E.drag(float(V)) for V in Vd])
    ax.plot(Vd, Dd, zorder=4, **line_kw("demand"))
    label_curve(ax, Vd, Dd, 37.2, "drag in\nlevel flight", "demand", offset=(-10, 34), fs=FS_NOTE)
    ax.plot([EX["V_s"], EX["V_s"]], [0.0, 20.0], zorder=3, **line_kw("boundary"))
    text(ax, (EX["V_s"], 1.3), f"stall speed, {v['V-s']} m/s", direction=180, dist=6, fs=FS_NOTE, ha="right",
         color=STEEL)
    vmax = E.v_max()
    mark(ax, (vmax, E.drag(vmax)), "vmax")
    callout(ax, (vmax, E.drag(vmax)), f"maximum level speed,\n{v['V-max']} m/s", at=(28.0, 17.4), ha="center", fs=FS_NOTE)
    mark(ax, (EX["V_cr"], num(v["cruise-T"])), "cruise")
    callout(ax, (EX["V_cr"], num(v["cruise-T"])), f"cruise,\n{v['cruise-V']} m/s", at=(24.6, 8.9), ha="center", fs=FS_NOTE)
    close_to(E.operate(vmax)["T"], E.drag(vmax), 1e-4, "thrust equals drag at the maximum level speed")
    close_to(E.operate(EX["V_cr"], THROTTLES[1])["T"], num(v["cruise-T"]), 0.03,
             "the cruise point lies on the line of throttle 0.75")
    save_figure(fig, "p63-thrust-map")


def _resistance(V):
    """Drag plus rolling friction during the ground roll at the speed V (N)."""
    q = 0.5 * EX["rho"] * V ** 2 * E.S
    return q * (N5("CD0") + N5("K") * EX["CLG"] ** 2) + EX["mu"] * (E.W0 - q * EX["CLG"])


def ground_roll():
    """Thrust at full throttle and the resistance of the ground roll against speed, with the
    mean thrust the first estimate of page 6.2 needs."""
    v = _printed()
    VTO = v_liftoff(EX)
    fig, ax = plot_axes(6.5, 4.0, "Speed along the runway, m/s", "Force, N", (0.0, 16.0), (0.0, 20.0), [0, 4, 8, 12, 16],
                        [0, 5, 10, 15, 20], left=0.095, right=0.975, bottom=0.14, top=0.955)
    Vs = np.linspace(0.0, VTO, 120)
    T = np.array([E.operate(float(V))["T"] for V in Vs])
    Rr = _resistance(Vs)
    ax.fill_between(Vs, Rr, T, color=HIGHLIGHT, zorder=1, lw=0)
    ax.plot(Vs, T, zorder=5, **line_kw("full"))
    ax.plot(Vs, Rr, zorder=5, **line_kw("demand"))
    ax.plot([VTO, VTO], [0.0, 20.0], zorder=3, **line_kw("boundary"))
    text(ax, (VTO, 7.2), f"liftoff,\n{v['V-TO']} m/s", direction=180, dist=6, fs=FS_NOTE, ha="right", color=STEEL,
         backing=HIGHLIGHT)
    Tm = num(v["T-mean-req"])
    ax.plot([0.0, VTO], [Tm, Tm], zorder=4, **line_kw("reference"))
    text(ax, (0.35, Tm), f"mean thrust the first estimate needs, {v['T-mean-req']} N (page 6.2)", direction=-90, dist=4,
         fs=FS_NOTE, ha="left", color=STEEL, backing=HIGHLIGHT)
    label_curve(ax, Vs, T, 7.0, f"thrust at full throttle, mean {v['T-mean']} N", "full", offset=(0, -19), fs=FS_NOTE,
                backing=HIGHLIGHT)
    text(ax, (0.0, T[0]), f"{v['T-0']} N", direction=-58, dist=9, fs=FS_NOTE, ha="left", backing=HIGHLIGHT)
    text(ax, (VTO, T[-1]), f"{v['T-TO']} N", direction=-122, dist=9, fs=FS_NOTE, ha="right", backing=HIGHLIGHT)
    label_curve(ax, Vs, Rr, 5.4, f"drag and rolling friction, {v['R-0']} N to {v['R-TO']} N", "demand", offset=(0, -14),
                fs=FS_NOTE)
    text(ax, (6.2, 10.0), "net force that\naccelerates the aircraft", fs=FS_NOTE, backing=HIGHLIGHT)
    assert np.all(T > Rr), "the thrust is above the resistance over the whole roll"
    assert T.min() > Tm, "the thrust is above the mean thrust of the first estimate over the whole roll"
    close_to(T[0], N("T-0"), 0.06, "the left end of the thrust curve is the static thrust")
    close_to(Rr[0], num(v["R-0"]), 0.06, "the left end of the resistance")
    save_figure(fig, "p63-ground-roll")


ROLLS = (("full", dict(Voc=V_FULL), "s-roll-full"), ("held", dict(), "s-roll"), ("nom", dict(Voc=V_NOM), "s-roll-nom"))


def takeoff_distance():
    """Speed against the distance along the runway at full throttle for three states of the
    pack: a full pack, the pack voltage of the chapter held at the speed controller, and a pack
    at its nominal voltage with no load."""
    v = _printed()
    VTO = v_liftoff(EX)
    fig, ax = plot_axes(6.5, 4.2, "Distance along the runway, m", "Speed along the runway, m/s", (0.0, 32.0), (0.0, 20.0),
                        [0, 4, 8, 12, 16, 20, 24, 28, 32], [0, 4, 8, 12, 16, 20], left=0.095, right=0.975, bottom=0.135,
                        top=0.955)
    ax.axhline(VTO, zorder=3, **line_kw("boundary"))
    text(ax, (0.5, VTO), f"liftoff speed, {v['V-TO']} m/s", direction=-90, dist=4, fs=FS_NOTE, ha="left", color=STEEL)
    ax.plot([EX["s_TO"], EX["s_TO"]], [0.0, 20.0], zorder=3, **line_kw("boundary"))
    text(ax, (EX["s_TO"], 3.0), f"takeoff distance\nof the requirement,\n{v['s-TO']} m", direction=180, dist=6, fs=FS_NOTE,
         ha="right", color=STEEL)
    names = dict(full=f"full pack, {v['V-full']} V with no load: ", held=f"{v['V-nom']} V held at the speed controller: ",
                 nom=f"pack at its nominal voltage, {v['V-nom']} V with no load: ")
    height = dict(full=15.75, held=17.3, nom=18.85)
    ends = []
    for key, kw, sk in ROLLS:
        g = E.ground_roll(**kw)
        path = g["path"]
        ax.plot(path[:, 0], path[:, 1], zorder=5, **line_kw("full"))
        ax.plot([g["s"]], [VTO], "+", ms=11, mew=1.6, color=INK, zorder=7)
        callout_end(ax, (g["s"], VTO), names[key] + f"{v[sk]} m", at=(g["s"] - 1.5, height[key]), ha="right", fs=FS_NOTE)
        close_to(g["s"], num(v[sk]), 0.06, "the end of the curve is the printed ground roll")
        close_to(path[-1, 1], VTO, 0.02, "the curve ends at the liftoff speed")
        ends.append(g["s"])
    assert ends[0] < ends[1] < ends[2] < EX["s_TO"], "the three rolls end in the order full pack, held, nominal, all inside the requirement"
    save_figure(fig, "p63-takeoff-distance")


def checks():
    """Each check of the parts as a share of its limit, row for row with the table of the page."""
    v = _printed()
    full, nom = f"full pack ({v['V-full']} V)", f"nominal pack ({v['V-nom']} V)"
    rows = [("rpm", "Rotation speed with no load", full, f"{v['rpm-full']} of {v['rpm-limit']} rpm"),
            ("I", "Motor current", full, f"{v['I-peak-full']} of {v['I-max']} A"),
            ("PB", "Electrical power", full, f"{v['PB-peak-full']} of {v['P-max']} W"),
            ("esc", f"Speed controller current × {v['esc-margin']}", full, f"{v['I-esc-need']} of {v['I-esc']} A"),
            ("C", "Pack discharge rate", full, f"{v['C-peak']} of {v['C-max']} per hour"),
            ("roll", "Ground roll", nom, f"{v['s-roll-nom']} of {v['s-TO']} m")]
    fig, ax = plot_axes(6.5, 4.3, "Share of the limit, %", "", (0.0, 100.0), (5.5, -0.95), [0, 25, 50, 75, 100],
                        range(len(rows)), grid=False, left=0.385, right=0.735, bottom=0.14, top=0.985)
    fig.set_size_inches(6.5, 4.3)
    for i, (k, name, pack, s) in enumerate(rows):
        share = num(v[f"share-{k}"])
        assert share < 100.0, f"{name}: inside its limit"
        ax.barh([i], [share], height=0.56, zorder=3, **BAR)
        text(ax, (share, i), f"{v[f'share-{k}']}%", direction=180, dist=6, fs=FS_NOTE, ha="right", backing=False)
        text(ax, (100.0, i), s, direction=0, dist=10, fs=FS_NOTE, ha="left", backing=False)
    ax.set_yticks(range(len(rows)), [f"{r[1]}\n{r[2]}" for r in rows], fontsize=FS_NOTE)
    ax.tick_params(axis="y", length=0)
    ax.xaxis.grid(True, color=GRID, lw=0.6)
    ax.plot([100.0, 100.0], [5.5, -0.5], zorder=4, clip_on=False, **line_kw("boundary"))
    text(ax, (100.0, -0.5), "limit", direction=90, dist=3, fs=FS_NOTE, color=STEEL)
    assert max(num(v[f"share-{r[0]}"]) for r in rows) == num(v["share-rpm"]), "the rotation speed is the check closest to its limit"
    save_figure(fig, "p63-checks")


def efficiencies():
    """The two sets of efficiencies, assumed and computed: from the battery to the thrust power
    at the thrust required in each segment (the energy of Chapter 3), and of the propeller at
    full throttle at the speed of each constraint (the constraint diagram of Chapter 2)."""
    v = _printed()
    sets = (("At the thrust required, for the energy of Chapter 3", SEGMENTS,
             lambda k: (v[f"{k}-overall-assumed"], v[f"{k}-overall"]), COND_NAMES),
            ("At full throttle, for the constraint diagram of Chapter 2", FULL,
             lambda k: (v[f"ft-{k}-assumed"], v[f"ft-{k}-eta"]), FULL_NAMES))
    fig, axs = data_axes(6.5, 5.9, nrows=2, grid=False, gridspec_kw=dict(height_ratios=[len(SEGMENTS) + 0.9, len(FULL) + 0.9]))
    fig.subplots_adjust(left=0.20, right=0.97, bottom=0.10, top=0.93, hspace=0.26)
    for ax, (title, keys, get, names) in zip(axs, sets):
        for i, k in enumerate(keys):
            sa, sc = get(k)
            a, c = num(sa), num(sc)
            assert c >= a, "the computed efficiency of the example is at or above the assumed one in every row"
            ax.plot([a, c], [i, i], color=GRAY, lw=LW_THIN, zorder=3)
            ax.plot([a], [i], "s", ms=MS_POINT + 1, mfc="white", mec=INK, mew=1.5, zorder=6)
            ax.plot([c], [i], "s", ms=MS_POINT + 1, mfc=INK, mec=INK, mew=1.5, zorder=7)
            if c - a >= 0.005:
                text(ax, (a, i), sa, direction=180, dist=9, fs=FS_NOTE, ha="right", backing=False)
                text(ax, (c, i), sc, direction=0, dist=9, fs=FS_NOTE, ha="left", backing=False)
            else:
                text(ax, (c, i), f"assumed and computed: {sc}", direction=180, dist=9, fs=FS_NOTE, ha="right", backing=False)
        ax.set_yticks(range(len(keys)), [names[k] for k in keys], fontsize=FS_NOTE)
        ax.set_ylim(len(keys) - 0.5, -1.4)
        ax.set_xlim(0.0, 1.0)
        ax.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
        ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f"))
        ax.tick_params(labelsize=FS_NOTE)
        ax.xaxis.grid(True, color=GRID, lw=0.6)
        ax.tick_params(axis="y", length=0)
        text(ax, (0.0, -0.95), title, direction=0, dist=9, fs=FS_NOTE, ha="left")
    axs[0].set_xlabel("Efficiency from the battery to the thrust power", fontsize=FS_NOTE)
    axs[1].set_xlabel("Propeller efficiency, $\\eta_p$", fontsize=FS_NOTE)
    # the key, above the first panel
    ax = axs[0]
    for x, face, s in ((0.02, "white", "assumed in Chapters 2 and 3"), (0.56, INK, "computed on this page")):
        ax.plot([x], [-2.05], "s", ms=MS_POINT + 1, mfc=face, mec=INK, mew=1.5, zorder=6, clip_on=False)
        text(ax, (x, -2.05), s, direction=0, dist=9, fs=FS_NOTE, ha="left", backing=False)
    save_figure(fig, "p63-efficiencies")


def thrust_line():
    """A thrust line above the center of gravity: the thrust gives a nose-down moment. The
    offset is drawn larger than in the example so that it can be read."""
    v = _printed()
    L = 4.8
    fig, ax = canvas(5.3, xlim=(-1.75, 6.75), ylim=(-1.9, 2.1))
    a = aircraft_side(ax, (0.36 * L, 0.0), L)
    nose, tail = a["nose"], a["tail"]
    zT = 0.030 * L                                        # drawn offset (schematic, not to scale)
    cg = np.array([a["cg"][0], nose[1] - zT])
    x_d = tail[0] + 1.42                                   # where the offset is dimensioned, aft of the tail
    ax.plot([nose[0], x_d + 0.04], [nose[1], nose[1]], zorder=6, **line_kw("boundary"))
    text(ax, (tail[0] + 0.70, nose[1]), "thrust line", direction=90, dist=5, fs=FS_NOTE, color=STEEL)
    ax.plot([cg[0], x_d + 0.04], [cg[1], cg[1]], zorder=6, **line_kw("reference"))
    dim_outside(ax, x_d, cg[1], nose[1], "$z_T$", side=1, dist=9.0, fs=FS_NOTE)
    kind_arrow(ax, (nose[0] - 0.22, nose[1]), (nose[0] - 1.20, nose[1]), "force")
    text(ax, (nose[0] - 0.36, nose[1]), "thrust, $T$", direction=90, dist=12, fs=FS_NOTE, ha="right")
    cg_mark(ax, cg, r=3.8)
    callout_end(ax, cg, "center of gravity", at=(cg[0] + 0.30, -1.45), end=(0.0, 0.5), ha="left", fs=FS_NOTE, gap=7.0)
    moment_arrow(ax, (cg[0], nose[1]), 1.42, 62.0, 118.0)
    text(ax, (cg[0], nose[1] + 1.42), "nose-down moment, $T z_T$", direction=90, dist=9, fs=FS_NOTE)
    assert cg[1] < nose[1], "the center of gravity is drawn below the thrust line"
    assert zT > 0.02 * L and zT < 0.062 * L - 0.02 * L, "the mark of the center of gravity is clear of the lower skin"
    trim_canvas(fig)
    save_figure(fig, "p63-thrust-line")


def installation():
    """Front view at the nose, to scale: the propeller disk, the fuselage section behind it, the
    nose gear of page 5.2 and the ground."""
    from chapter_2.drawing2 import ground
    v = _printed()
    Rt, df, hs = num(v["R-tip"]), num(v["d-f"]), num(v["shaft-height"])
    gear = {g[0]: g for g in GEO["gear"]}
    dw, ww = gear["Wheels"][3], gear["Wheels"][4]
    ls, ws = gear["Nose strut"][3], gear["Nose strut"][4]
    fig, ax = canvas(5.2, xlim=(-0.37, 0.33), ylim=(-0.045, 0.40))
    ground(ax, -0.30, 0.30, 0.0)
    ax.add_patch(Circle((0.0, hs), Rt, fc="none", ec=INK, lw=LW_MAIN, ls=(0, (5.0, 3.0)), zorder=5))
    ax.add_patch(opaque(Rectangle((-ws / 2.0, dw / 2.0), ws, ls, fc=PART_FILL, ec=INK, lw=1.0, zorder=3)))
    ax.add_patch(opaque(Rectangle((-ww / 2.0, 0.0), ww, dw, fc=PART_FILL, ec=INK, lw=1.0, zorder=3.5, joinstyle="round")))
    ax.add_patch(opaque(Circle((0.0, hs), df / 2.0, fc=HIGHLIGHT, ec=INK, lw=1.2, zorder=4)))
    ax.plot([0.0], [hs], "+", ms=8, mew=1.0, color=INK, zorder=6)
    callout(ax, (Rt * math.cos(math.radians(40.0)), hs + Rt * math.sin(math.radians(40.0))),
            f"propeller disk,\ndiameter {v['D']} m", at=(0.150, hs + 0.150), ha="left", fs=FS_NOTE)
    callout(ax, (0.045, hs + 0.012), f"fuselage section,\ndiameter {v['d-f']} m,\n{v['blockage-pct']}% of the disk area",
            at=(0.185, hs + 0.012), ha="left", fs=FS_NOTE)
    callout(ax, (-ws / 2.0, 0.068), "nose strut", at=(-0.055, 0.068), ha="right", fs=FS_NOTE)
    callout(ax, (-ww / 2.0, 0.022), "nose wheel", at=(-0.055, 0.022), ha="right", fs=FS_NOTE)
    x_c = 0.115
    ax.plot([0.0, x_c + 0.02], [hs - Rt, hs - Rt], zorder=2, **line_kw("reference"))
    dimension(ax, (x_c, 0.0), (x_c, hs - Rt), None, ticks=False, extension=False)
    text(ax, (x_c, 0.5 * (hs - Rt)), f"tip clearance,\n{v['tip-clearance-mm']} mm", direction=0, dist=10, fs=FS_NOTE, ha="left")
    x_s = -0.215
    ax.plot([x_s - 0.012, -df / 2.0 - 0.012], [hs, hs], zorder=2, **line_kw("reference"))
    dimension(ax, (x_s, 0.0), (x_s, hs), None, ticks=False, extension=False)
    text(ax, (x_s, 0.5 * hs), f"shaft height,\n{v['shaft-height']} m", direction=180, dist=10, fs=FS_NOTE, ha="right")
    close_to((df / (2.0 * Rt)) ** 2, num(v["blockage"]), 0.0006, "the fuselage section covers the printed share of the disk")
    close_to(hs - Rt, num(v["tip-clearance"]), 0.0006, "the drawn clearance is the printed one")
    close_to(dw / 2.0 + ls, hs - df / 2.0, 1e-9, "the strut ends on the lower surface of the fuselage")
    assert hs - Rt > 0.0, "the disk is drawn above the ground"
    trim_canvas(fig)
    save_figure(fig, "p63-installation")


def make_all():
    operating_point()
    thrust_map()
    ground_roll()
    takeoff_distance()
    checks()
    efficiencies()
    thrust_line()
    installation()


# ===================================================================== printed values
def _static_with(D_in):
    """The operating point at rest and full throttle with a propeller of another diameter (inches) and
    the coefficients of the example's propeller."""
    d0 = E.D
    E.D = D_in * E.INCH
    try:
        return E.operate(0.0)
    finally:
        E.D = d0


V_LOWER = 13.3               # V at the speed controller: about 10% below the nominal voltage
D_ONE_MORE = 12              # inches


def _moves():
    """The operating point at full throttle after one change at a time."""
    v = {"mv-V": fmt_dec(EX["V_cr"], 0), "mv-Vb": fmt_dec(V_LOWER, 1), "mv-D": str(D_ONE_MORE)}
    pts = dict(ref=E.operate(0.0), air=E.operate(EX["V_cr"]), volt=E.operate(0.0, 1.0, V_LOWER), diam=_static_with(D_ONE_MORE))
    for k, o in pts.items():
        for name, nd in (("rpm", 0), ("Q", 3), ("I", 1), ("T", 1)):
            v[f"mv-{name}-{k}"] = fmt_dec(o[name], nd)
    a, b = pts["ref"], pts["diam"]
    assert b["rpm"] < a["rpm"] and b["I"] > a["I"] and b["T"] > a["T"]
    v["mv-dT"] = fmt_dec(100.0 * (num(v["mv-T-diam"]) / num(v["mv-T-ref"]) - 1.0), 0)
    v["mv-dI"] = fmt_dec(100.0 * (num(v["mv-I-diam"]) / num(v["mv-I-ref"]) - 1.0), 0)
    return v


def values():
    """Every number page 6.3 prints."""
    v = {**_printed(), **_moves()}
    for k, val in v.items():
        if k not in UNPRINTED:
            record(TAG, k, val)
    print("  ", {k: v[k] for k in v if not k.startswith(("climb", "turn", "survey", "cruise", "takeoff", "E"))})
    for k in SEGMENTS:
        print("  ", k, {a: b for a, b in v.items() if a.startswith(k)})
    print("  ", {k: v[k] for k in v if k.startswith("E")})

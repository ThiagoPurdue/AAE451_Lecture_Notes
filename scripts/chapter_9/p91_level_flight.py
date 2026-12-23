"""Figures and values of 9.1 Level flight (notes/chapter-9/level-flight.md).

Four figures, all of steady level flight of the example aircraft as it was built up in Chapter 8
(chapter_9/example.py): thrust required and available, with the drag split into its parasite
part and the rest; power required at the airframe and at the battery against the power
available; the propeller, motor and overall efficiencies; and the battery power curve with the
endurance point and the two range tangents, from the origin and from a headwind.

Every printed number is recomputed here from the digits the page prints before it, so a student
who repeats a step gets the printed result. The thrust and power charts use the chapter's line
roles (style.py): available at full throttle black solid, required at the battery blue dashed,
required at the airframe vermilion dotted. The efficiency chart takes series_kw(i) in page order.
Every flight-speed axis runs from 0 to 35 m/s, and the region below 1.2 V_s is a light steel fill.
"""
import json
import math
import os
from functools import lru_cache

import numpy as np

from chapter_9.style import *
from chapter_9 import example as E
from chapter_9.example import num
from chapter_6 import example as E6

TAG = "p91"
FIG_W = 6.5


def _c6(page="matching"):
    return json.loads((SCRIPTS / "chapter_6" / "values.json").read_text(encoding="utf-8"))[page]


def _c7():
    return json.loads((SCRIPTS / "chapter_7" / "values.json").read_text(encoding="utf-8"))["power-and-wiring"]


def _bisect(f, lo, hi, n=60):
    """The root of f on [lo, hi], f(lo) > 0 > f(hi)."""
    assert f(lo) > 0.0 > f(hi)
    for _ in range(n):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) > 0.0 else (lo, mid)
    return 0.5 * (lo + hi)


@lru_cache(None)
def best_range_by_basis():
    """The best-range speed (least power over speed) with the power counted at each station of the
    chain: the airframe D V, the motor shaft, the speed controller input, that plus the avionics,
    and the cells (that plus the pack heat). Golden-section search on the trimmed polar."""
    o = E.optima()

    def per_speed(key):
        def f(V):
            op = E.level(V)["op"]
            return dict(shaft=op["P"], esc=op["PB"], av=op["PB"] + E.P_AVIONICS)[key] / V
        return f
    out = dict(air=o["rng_air"], cells=o["rng_bat"])
    for key in ("shaft", "esc", "av"):
        out[key] = E._golden(per_speed(key), 13.0, 17.5, tol=1e-5)
    return out


# ================================================================================ values
@lru_cache(None)
def _printed():
    """Every number page 9.1 prints, each from the printed digits before it."""
    v = {}
    c6 = _c6()
    # ---- the analyzed state
    v["M"] = fmt_dec(E.M, 3)
    v["W"] = fmt_dec(E.W, 2)
    v["xcg"] = fmt_dec(E.XCG, 3)
    v["xcg-pct"] = fmt_dec(100.0 * E.XCG, 1)
    v["S"] = fmt_dec(E.S, 3)
    v["CLmax"] = fmt_dec(E.CLMAX, 1)
    v["rho"] = fmt_dec(E.RHO0, 3)
    v["g"] = fmt_dec(E.G, 2)
    v["CD0"] = fmt_dec(E.CD0, 4)
    v["K"] = fmt_dec(E.K_IND, 4)
    v["D-in"] = fmt_dec(E6.PD.DIAMETER[E6.PROP], 0)
    v["pitch-in"] = fmt_dec(E6.PD.PITCH[E6.PROP], 1)
    v["Kv"] = str(E6.MOTOR["Kv"])
    # the motor as fitted to the bench of page 6.2 (the model uses the fit; 760 rpm/V is the datasheet)
    mb = _c6("motor-and-battery")
    v["Kt"], v["Kv-fit"], v["R-m"], v["I0"] = mb["Kt"], mb["Kv-fit"], mb["R"], mb["I0"]
    assert mb["Kv"] == v["Kv"], "the published speed constant of page 6.2"
    close_to(num(v["Kt"]), E6.KT, 5e-6, "the fitted torque constant")
    close_to(num(v["R-m"]), E6.R, 5e-5, "the fitted drive resistance")
    close_to(num(v["I0"]), E6.I0, 5e-3, "the no-load current")
    close_to(60.0 / (2.0 * math.pi * E6.KT), num(v["Kv-fit"]), 0.5, "the speed constant of the fitted K_t")
    v["cells"] = str(E.PACK["cells"])
    v["capacity"] = fmt_dec(E.PACK["capacity"], 1)
    v["R-pack"] = fmt_dec(E.R_PACK, 3)
    v["V-nom"] = fmt_dec(E.V_NOM, 1)
    v["V-full"] = fmt_dec(E.V_FULL, 1)
    v["V-cell-nom"] = fmt_dec(num(v["V-nom"]) / num(v["cells"]), 1)
    v["E-pack"] = c6["E-pack"]
    close_to(num(v["E-pack"]), E.E_PACK, 1e-9, "the stored energy of page 6.3")
    v["eta-use"] = fmt_dec(E.ETA_USE, 2)
    v["eta-temp"] = fmt_dec(E.ETA_TEMP, 2)
    v["E-usable"] = fmt_dec(num(v["eta-use"]) * num(v["eta-temp"]) * num(v["E-pack"]), 2)
    close_to(num(v["E-usable"]), E.E_USABLE, 0.005, "the usable energy")
    assert v["E-usable"] == c6["E-usable"], "the usable energy of page 6.3"
    v["P-av"] = fmt_dec(E.P_AVIONICS, 1)
    v["k-speed"] = fmt_dec(E.K_SPEED, 1)
    v["k-speed-2"] = fmt_dec(num(v["k-speed"]) ** 2, 2)
    v["CL-limit"] = fmt_dec(num(v["CLmax"]) / num(v["k-speed-2"]), 3)
    close_to(num(v["CL-limit"]), E.CL_LIMIT, 5e-4, "the highest lift coefficient in flight")
    v["Vs"] = fmt_dec(math.sqrt(2.0 * num(v["W"]) / (num(v["rho"]) * num(v["S"]) * num(v["CLmax"]))), 2)
    close_to(num(v["Vs"]), E.stall_speed(), 0.005, "the stall speed at the build-up weight")
    v["Vfloor"] = fmt_dec(num(v["k-speed"]) * num(v["Vs"]), 2)
    close_to(num(v["Vfloor"]), E.K_SPEED * E.stall_speed(), 0.006, "1.2 V_S")
    v["Vs-req"] = fmt_dec(E.V_S_REQ, 0)
    assert num(v["Vs"]) < num(v["Vs-req"]), "the stall speed requirement holds"
    # ---- the three checks
    v["PB-peak-full"] = c6["PB-peak-full"]
    v["I-peak-full"] = c6["I-peak-full"]
    v["P-max"] = c6["P-max"]
    v["I-max"] = c6["I-max"]
    v["P-rfp"] = fmt(RFP["power_max_W"], 4)
    assert num(v["PB-peak-full"]) < num(v["P-max"]) < num(v["P-rfp"]) and num(v["I-peak-full"]) < num(v["I-max"])
    v["J-max"] = fmt_dec(E6.J_MAX, 3)
    # the other two edges of the data (check 3): the propeller data of page 6.1, taken near 6,000
    # rpm, against this chapter's own rpm span; and the motor fit of page 6.2, made at full throttle
    # only, between 8,900 and 10,120 rpm. Page 6.1's low-rpm statement is quoted in its own words.
    pr, mb = _c6("propellers"), _c6("motor-and-battery")
    v["rpm-data"] = pr["read-rpm"]
    v["rpm-power-more"], v["rpm-near"] = pr["run-power-more"], pr["run-rpm-5"]
    v["rpm-bench-low"], v["rpm-bench-high"] = mb["rpm-bench-low"], mb["rpm-bench-high"]
    hundreds = lambda x: fmt_dec(100.0 * round(x / 100.0), 0)      # noqa: E731
    rpm_end = E.level(E.K_SPEED * E.stall_speed())["op"]["rpm"]
    rpm_vmax = E.full(E.v_max("ref"))["rpm"]
    rpm_vmax_full = E.full(E.v_max("full"), "full")["rpm"]
    v["rpm-end"], v["rpm-vmax"], v["rpm-vmax-full"] = hundreds(rpm_end), hundreds(rpm_vmax), hundreds(rpm_vmax_full)
    assert v["rpm-vmax-full"] == _c6("matching")["rpm-loaded-full"], "page 6.3's loaded full-pack speed"
    assert rpm_end < num(v["rpm-near"]) < num(v["rpm-data"]) < rpm_vmax, "the span brackets the propeller data"
    assert rpm_end <= min(E.level(float(x))["op"]["rpm"]
                          for x in np.arange(E.K_SPEED * E.stall_speed(), E.v_max("ref"), 1.0)), \
        "the endurance speed is the slowest-turning quoted point"
    assert num(v["rpm-bench-low"]) < rpm_vmax < num(v["rpm-bench-high"]) < rpm_vmax_full, \
        "V_max held at 14.8 V is inside the bench rpm; the full-pack V_max is above it"
    assert E.level(E.V_CR)["op"]["rpm"] < num(v["rpm-bench-low"]), "cruise is outside the bench rpm: extrapolated"
    # the fourth limit: the power-module leads of page 7.3 (30 A continuous, 60 A under one minute).
    # At full throttle the speed controller input current equals the motor current.
    c7 = _c7()
    v["lead-cont"], v["lead-burst"] = c7["lead-cont"], c7["lead-burst"]
    v["I-Vmax-full"] = c7["I-Vmax"]
    Ic = num(v["lead-cont"])
    assert num(v["I-peak-full"]) < num(v["lead-burst"]) and num(v["I-Vmax-full"]) > Ic
    assert E.full(E.v_max("full") - 1e-6, "full")["I"] > Ic, "on a full pack, above 30 A at every level-flight speed"
    V30 = _bisect(lambda V: E.full(V)["I"] - Ic, 15.0, E.v_max("ref") - 1e-6)
    v["V-cont"] = fmt_dec(V30, 0)
    v["I-Vmax-ref"] = fmt_dec(E.full(E.v_max("ref"))["I"], 1)
    assert num(v["I-Vmax-ref"]) < Ic < E.full(E.V_CR)["I"], "V_max at the reference state is inside the continuous rating"
    # ---- level flight at the cruise speed: the drag and its parts
    Vc = E.V_CR
    v["Vcr"] = fmt_dec(Vc, 0)
    v["q-cr"] = fmt_dec(0.5 * num(v["rho"]) * num(v["Vcr"]) ** 2, 1)
    v["CL-cr"] = fmt_dec(num(v["W"]) / (num(v["q-cr"]) * num(v["S"])), 3)
    Dp, _, D = E.drag_parts(Vc)
    close_to(num(v["CL-cr"]), E.drag(Vc)[1], 6e-4, "the lift coefficient at the cruise speed")
    v["Dp-cr"] = fmt_dec(num(v["q-cr"]) * num(v["S"]) * num(v["CD0"]), 3)
    close_to(num(v["Dp-cr"]), Dp, 2e-3, "the parasite drag at cruise")
    v["D-cr"] = fmt_dec(D, 3)
    v["Di-cr"] = fmt_dec(num(v["D-cr"]) - num(v["Dp-cr"]), 3)
    v["Di-share"] = fmt_dec(100.0 * num(v["Di-cr"]) / num(v["D-cr"]), 0)
    top = E.full(Vc)
    v["T-cr"] = fmt_dec(top["T"], 2)
    lv = E.level(Vc)
    v["thr-cr"] = fmt_dec(lv["op"]["thr"], 2)
    # ---- the speeds of least drag and least power
    o = E.optima()
    cf = E.closed_form()
    v["Vmd-cf"] = fmt_dec(math.sqrt(2.0 * num(v["W"]) / (num(v["rho"]) * num(v["S"])))
                          * (num(v["K"]) / num(v["CD0"])) ** 0.25, 2)
    close_to(num(v["Vmd-cf"]), cf["Vmd"], 0.006, "the closed-form speed of least drag")
    v["Vmp-cf"] = fmt_dec(3.0 ** -0.25 * num(v["Vmd-cf"]), 2)
    close_to(num(v["Vmp-cf"]), cf["Vmp"], 0.006, "the closed-form speed of least power")
    v["CL-range"] = fmt_dec(math.sqrt(num(v["CD0"]) / num(v["K"])), 3)
    v["CL-end"] = fmt_dec(math.sqrt(3.0) * num(v["CL-range"]), 2)
    assert num(v["CL-end"]) > num(v["CLmax"]), "the wing stalls before the speed of least power"
    # the same flight with fuel: the logarithm against the share of the weight
    v["m-pack"] = fmt_dec(1000.0 * E.E_PACK / E.E_SPECIFIC, 0)
    v["M-g"] = fmt_dec(1000.0 * E.M, 0)
    v["f-pack"] = fmt_dec(num(v["m-pack"]) / num(v["M-g"]), 3)
    v["ln-pack"] = fmt_dec(math.log(1.0 / (1.0 - num(v["f-pack"]))), 3)
    v["fuel-more"] = fmt_dec(100.0 * (math.log(1.0 / (1.0 - E.E_PACK / E.E_SPECIFIC / E.M)) / (E.E_PACK / E.E_SPECIFIC / E.M) - 1.0), 0)
    v["f-high"] = fmt_dec(0.40, 2)
    v["fuel-more-high"] = fmt_dec(100.0 * (math.log(1.0 / (1.0 - num(v["f-high"]))) / num(v["f-high"]) - 1.0), 0)
    assert num(v["Vmp-cf"]) < num(v["Vs"]), "the closed-form speed of least power is below the stall speed"
    v["Vmd"] = fmt_dec(o["rng_air"], 2)
    Dmd = E.drag(o["rng_air"])[0]
    v["D-md"] = fmt_dec(Dmd, 3)
    v["LD-max"] = fmt_dec(num(v["W"]) / num(v["D-md"]), 2)
    close_to(num(v["LD-max"]), E5_ld_max(), 0.006, "the trimmed L/D max of page 5.4 at this CG")
    v["Vmd-diff"] = fmt_dec(num(v["Vmd-cf"]) - num(v["Vmd"]), 2)
    assert 0.0 < num(v["Vmd-diff"]) < 0.1
    # the airframe power is least at the stall speed itself; at the battery, between V_s and 1.2 V_s
    assert abs(o["end_air_free"] - o["Vs"]) < 1e-3, "the least D V of the trimmed polar is at the stall speed"
    v["Vend-free"] = fmt_dec(o["end_bat_free"], 2)
    assert num(v["Vs"]) < num(v["Vend-free"]) < num(v["Vfloor"]), "the battery minimum is below the stall margin"
    v["P-air-Vs"] = fmt_dec(E.drag(o["Vs"])[0] * o["Vs"], 1)
    v["Pc-Vs"] = fmt_dec(E.level(o["Vs"])["Pc"], 1)
    v["Pc-end-free"] = fmt_dec(E.level(o["end_bat_free"])["Pc"], 1)
    # the battery-to-airframe power ratio at the stall speed (the p91-power caption), from the
    # printed powers; at cruise it is Pc-ratio-cr below
    v["Pc-ratio-Vs"] = fmt_dec(num(v["Pc-Vs"]) / num(v["P-air-Vs"]), 2)
    # ---- power at the cruise speed, airframe to battery
    v["Pair-cr"] = fmt_dec(num(v["D-cr"]) * num(v["Vcr"]), 1)
    op = lv["op"]
    v["P-shaft-cr"] = fmt_dec(op["P"], 1)
    v["PB-cr"] = fmt_dec(op["PB"], 1)
    v["eta-p-cr"] = fmt_dec(num(v["Pair-cr"]) / num(v["P-shaft-cr"]), 3)
    close_to(num(v["eta-p-cr"]), op["eta_p"], 0.0015, "the propeller efficiency at cruise")
    v["eta-m-cr"] = fmt_dec(num(v["P-shaft-cr"]) / num(v["PB-cr"]), 3)
    close_to(num(v["eta-m-cr"]), op["eta_m"], 0.0015, "the motor efficiency at cruise")
    # the pack current is (P_B + P_av) / V; printed only inside the heat expression
    v["heat-cr"] = fmt_dec(((num(v["PB-cr"]) + num(v["P-av"])) / num(v["V-nom"])) ** 2 * num(v["R-pack"]), 2)
    v["Pc-cr"] = fmt_dec(num(v["PB-cr"]) + num(v["P-av"]) + num(v["heat-cr"]), 1)
    close_to(num(v["Pc-cr"]), lv["Pc"], 0.06, "the battery power at cruise")
    v["eta-cr"] = fmt_dec(num(v["Pair-cr"]) / num(v["Pc-cr"]), 3)
    v["Pc-ratio-cr"] = fmt_dec(num(v["Pc-cr"]) / num(v["Pair-cr"]), 2)
    assert num(v["Pc-ratio-Vs"]) > num(v["Pc-ratio-cr"]), "as a ratio, the losses count most at the slow end"
    # ---- the efficiencies over the speed range
    sw = E.sweep()
    ok = np.isfinite(sw["eta_p"])
    v["eta-p-lo"] = fmt_dec(float(np.nanmin(sw["eta_p"][ok])), 2)
    v["eta-p-hi"] = fmt_dec(float(np.nanmax(sw["eta_p"][ok])), 2)
    v["eta-m-lo"] = fmt_dec(float(sw["eta_m"][ok][0]), 2)
    v["eta-m-hi"] = fmt_dec(float(np.nanmax(sw["eta_m"][ok])), 2)
    v["eta-lo"] = fmt_dec(float(sw["eta"][ok][0]), 2)
    v["eta-hi"] = fmt_dec(float(np.nanmax(sw["eta"][ok])), 2)
    v["thr-lo"] = fmt_dec(float(sw["thr"][ok][0]), 2)
    assert float(sw["eta_m"][ok][0]) < float(sw["eta_m"][ok][-1]), "the motor is more efficient at higher throttle"
    # the avionics share of the battery power at the endurance speed
    # ---- endurance and range
    er = E.endurance_range()
    v["Vend"] = v["Vfloor"]
    v["Pc-end"] = fmt_dec(er["Pe"], 2)
    v["av-share"] = fmt_dec(100.0 * num(v["P-av"]) / num(v["Pc-end"]), 0)
    v["t-end"] = fmt_dec(60.0 * num(v["E-usable"]) / num(v["Pc-end"]), 1)
    close_to(num(v["t-end"]), er["t_min"], 0.06, "the endurance")
    v["Vrng"] = fmt_dec(o["rng_bat"], 2)
    v["Pc-rng"] = fmt_dec(er["Pr"], 2)
    v["R-km"] = fmt_dec(3.6 * num(v["E-usable"]) * num(v["Vrng"]) / num(v["Pc-rng"]), 1)
    close_to(num(v["R-km"]), er["R_km"], 0.06, "the range")
    v["Vrng-shift"] = fmt_dec(num(v["Vrng"]) - num(v["Vmd"]), 2)
    # the shift of the best-range speed, one station of the power chain at a time
    br = best_range_by_basis()
    assert abs(br["air"] - o["rng_air"]) < 1e-9 and abs(br["cells"] - o["rng_bat"]) < 1e-9
    v["Vr-shaft"] = fmt_dec(br["shaft"], 2)
    v["Vr-esc"] = fmt_dec(br["esc"], 2)
    v["Vr-av"] = fmt_dec(br["av"], 2)
    v["dVr-prop"] = fmt_dec(num(v["Vr-shaft"]) - num(v["Vmd"]), 2)
    v["dVr-motor"] = fmt_dec(num(v["Vr-esc"]) - num(v["Vr-shaft"]), 2)
    v["dVr-av"] = fmt_dec(num(v["Vr-av"]) - num(v["Vr-esc"]), 2)
    v["dVr-heat"] = fmt_dec(num(v["Vr-av"]) - num(v["Vrng"]), 2)
    assert num(v["dVr-av"]) > num(v["dVr-motor"]) > num(v["dVr-prop"]) >= 0.0 < num(v["dVr-heat"]), \
        "the avionics move the best-range speed most; the pack heat moves it back a little"
    close_to(num(v["dVr-prop"]) + num(v["dVr-motor"]) + num(v["dVr-av"]) - num(v["dVr-heat"]),
             num(v["Vrng-shift"]), 1e-9, "the four steps add up to the shift")
    v["Pc-md"] = fmt_dec(E.level(o["rng_air"])["Pc"], 2)
    v["R-km-md"] = fmt_dec(3.6 * num(v["E-usable"]) * num(v["Vmd"]) / num(v["Pc-md"]), 2)
    v["R-km-2"] = fmt_dec(3.6 * num(v["E-usable"]) * num(v["Vrng"]) / num(v["Pc-rng"]), 2)
    assert num(v["R-km-md"]) < num(v["R-km-2"]), "the battery optimum gives the longer range"
    # the range equation of Hepperle (2012), at the battery best-range speed
    v["E-J"] = fmt(num(v["E-usable"]) * 3600.0, 6)
    D_r = E.drag(o["rng_bat"])[0]
    v["D-rng"] = fmt_dec(D_r, 3)
    v["LD-rng"] = fmt_dec(num(v["W"]) / num(v["D-rng"]), 2)
    v["eta-rng"] = fmt_dec(num(v["D-rng"]) * num(v["Vrng"]) / num(v["Pc-rng"]), 3)
    v["R-m-eq"] = fmt(num(v["E-J"]) * num(v["eta-rng"]) * num(v["LD-rng"]) / num(v["W"]), 5)
    close_to(num(v["R-m-eq"]) / 1000.0, er["R_km"], 0.02, "the range equation gives the searched range")
    v["eta-md"] = fmt_dec(Dmd * o["rng_air"] / E.level(o["rng_air"])["Pc"], 3)
    v["etaLD-md"] = fmt_dec(num(v["eta-md"]) * num(v["LD-max"]), 2)
    v["etaLD-rng"] = fmt_dec(num(v["eta-rng"]) * num(v["LD-rng"]), 2)
    assert num(v["etaLD-md"]) < num(v["etaLD-rng"]), "eta L/D is larger at the battery optimum"
    # ---- range in a headwind
    w = E.HEADWIND
    v["w"] = fmt_dec(w, 0)
    v["Vrng-w"] = fmt_dec(o["rng_wind"], 2)
    v["Pc-rng-w"] = fmt_dec(E.level(o["rng_wind"])["Pc"], 2)
    v["R-km-w"] = fmt_dec(3.6 * num(v["E-usable"]) * (num(v["Vrng-w"]) - num(v["w"])) / num(v["Pc-rng-w"]), 1)
    v["R-km-w-still"] = fmt_dec(3.6 * num(v["E-usable"]) * (num(v["Vrng"]) - num(v["w"])) / num(v["Pc-rng"]), 1)
    assert num(v["R-km-w-still"]) < num(v["R-km-w"]), "flying faster into the wind goes farther"
    v["Vrng-w-shift"] = fmt_dec(num(v["Vrng-w"]) - num(v["Vrng"]), 1)
    # ---- the maximum level speed on three pack states
    v["Vmax"] = fmt_dec(E.v_max("ref"), 2)
    v["Vmax-1"] = fmt_dec(E.v_max("ref"), 1)
    v["Vmax-full"] = fmt_dec(E.v_max("full"), 1)
    v["Vmax-nom"] = fmt_dec(E.v_max("nominal"), 1)
    for k, key in (("Vmax-1", "V-max"), ("Vmax-full", "V-max-full"), ("Vmax-nom", "V-max-nom")):
        assert v[k] == c6[key], f"{k}: the build-up weight leaves page 6.3's speed unchanged to 0.1 m/s"
    v["T-Vmax"] = fmt_dec(E.drag(E.v_max("ref"))[0], 2)
    v["Pc-Vmax"] = fmt_dec(E.full(E.v_max("ref"))["Pc"], 0)
    # the climb rate is the excess THRUST times the speed over the weight, not the battery power gap
    Vc = E.V_CR
    gap = E.full(Vc)["Pc"] - E.level(Vc)["Pc"]
    roc_thrust = (E.full(Vc)["T"] - E.drag(Vc)[0]) * Vc / E.W
    assert gap / E.W > 1.5 * roc_thrust, "the battery power gap overstates the climb rate"
    return v


def E5_ld_max():
    from chapter_5 import example as E5
    return E5.ld_max_trim(E.XCG)[0]


# ================================================================================ figures
V_AXIS = (0.0, 35.0)          # every flight-speed axis of the chapter, ticks every 5 m/s


def speed_axis(ax):
    """The chapter's flight-speed axis: 0 to 35 m/s, ticks every 5."""
    ax.set_xlim(*V_AXIS)
    ax.set_xticks(np.arange(0, 36, 5))
    ax.set_xlabel("Airspeed $V$, m/s")


def margin_fill(ax, y0, y1, label=True, at=None, fs=FS_SMALL):
    """The region below 1.2 V_s: a light steel fill from x = 0, labeled inside."""
    vf = E.K_SPEED * E.stall_speed()
    ax.fill_between([0.0, vf], y0, y1, zorder=0.5, **MARGIN_FILL)
    if label:
        x, y = at if at is not None else (0.5 * vf, y0 + 0.06 * (y1 - y0))
        text(ax, (x, y), "below\n1.2$V_s$", fs=fs, color=STEEL, backing=False)
    return vf


def _speeds(lo, hi, step=0.25):
    return np.r_[lo, np.arange(math.ceil(lo / step) * step, hi, step), hi]


@lru_cache(None)
def _available(vmax=35.0, step=0.25):
    """Full-throttle thrust and battery power at 14.8 V from rest to vmax."""
    V = np.arange(0.0, vmax + step / 2, step)
    T, P = [], []
    for x in V:
        o = E.full(float(x))
        T.append(np.nan if o is None else o["T"])
        P.append(np.nan if o is None else o["Pc"])
    return V, np.array(T), np.array(P)


@lru_cache(None)
def _required(vhi=35.0):
    """Level flight from V_S to vhi: drag, its parasite part, D V, and the battery power (NaN
    where the thrust is not available: outside the model)."""
    V = _speeds(E.stall_speed(), vhi)
    D = np.array([E.drag(float(x))[0] for x in V])
    Dp = np.array([E.drag_parts(float(x))[0] for x in V])
    Pc = []
    for x in V:
        lv = E.level(float(x))
        Pc.append(np.nan if lv["Pc"] is None else lv["Pc"])
    return V, D, Dp, D * V, np.array(Pc)


def thrust():
    """Thrust available at full throttle and thrust required in level flight, with the drag split
    into its parasite part and the rest (induced drag and trim)."""
    v = _printed()
    Va, Ta, _ = _available()
    V, D, Dp, _, _ = _required()
    fig, ax = data_axes(FIG_W, 4.4, grid=False)
    fig.subplots_adjust(left=0.105, right=0.975, bottom=0.13, top=0.975)
    speed_axis(ax)
    ax.set_ylim(0.0, 22.0)
    ax.set_yticks(np.arange(0, 22, 4))
    ax.set_ylabel("Thrust or drag, N")
    margin_fill(ax, 0.0, 22.0, at=(5.0, 7.0))
    ax.plot(Va, Ta, zorder=4, **role_kw("available"))
    ax.plot(V, D, zorder=4.2, **role_kw("airframe"))
    ax.plot(V, Dp, zorder=3.8, **series_kw(3, linewidth=1.6))
    ax.plot(V, D - Dp, zorder=3.6, color=GRAY, lw=1.3)
    text(ax, (17.0, float(np.interp(17.0, Va, Ta))), "thrust available, full throttle", direction=60, dist=4,
         fs=FS_SMALL, backing=False)
    text(ax, (27.0, float(np.interp(27.0, V, D))), "thrust required, drag $D$", direction=135, dist=6,
         fs=FS_SMALL, color=role_text("airframe"), ha="right", backing=False)
    text(ax, (24.0, float(np.interp(24.0, V, Dp))), "parasite part, $qSC_{D_0}$", direction=-40, dist=6,
         fs=FS_SMALL, color=series_text(3), ha="left", va="top", backing=False)
    text(ax, (30.5, float(np.interp(30.5, V, D - Dp))), "induced and trim", direction=90, dist=5,
         fs=FS_SMALL, color=STEEL, backing=False)
    # the quoted points: least drag, and the maximum level speed where the curves cross
    Vmd, Dmd = num(v["Vmd"]), E.drag(num(v["Vmd"]))[0]
    ax.plot([Vmd], [Dmd], "o", ms=MS_POINT, color=role_kw("airframe")["color"], zorder=6)
    text(ax, (Vmd, Dmd), f"least drag,\n{v['Vmd']} m/s", direction=95, dist=9, fs=FS_SMALL, backing=False)
    Vm = E.v_max("ref")
    Tm = E.drag(Vm)[0]
    ax.plot([Vm], [Tm], "o", ms=MS_POINT, color=INK, zorder=6)
    callout(ax, (Vm, Tm), f"maximum level\nspeed, {v['Vmax-1']} m/s", at=(31.0, 13.6), fs=FS_SMALL, ha="center",
            gap=6, backing=False)
    close_to(float(np.interp(Vm, Va, Ta)), Tm, 0.03, "the curves cross at V_max")
    save_figure(fig, "p91-thrust")


def power():
    """Battery power available at full throttle and power required at the battery and at the
    airframe, from the stall speed to past the maximum level speed."""
    v = _printed()
    Va, _, Pa = _available()
    V, _, _, Pair, Pc = _required()
    fig, ax = data_axes(FIG_W, 4.4, grid=False)
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.13, top=0.975)
    speed_axis(ax)
    ax.set_ylim(0.0, 700.0)
    ax.set_yticks(np.arange(0, 701, 100))
    ax.set_ylabel("Power, W")
    margin_fill(ax, 0.0, 700.0, at=(5.0, 250.0))
    ax.plot(Va, Pa, zorder=4, **role_kw("available"))
    ax.plot(V, Pc, zorder=4.2, **role_kw("battery"))
    ax.plot(V, Pair, zorder=4.1, **role_kw("airframe"))
    text(ax, (16.0, 645.0), "available at the battery, full throttle", fs=FS_SMALL, backing=False)
    text(ax, (28.0, float(np.interp(28.0, V, Pc))), "required at the battery", direction=165, dist=8,
         fs=FS_SMALL, color=role_text("battery"), ha="right", backing=False)
    text(ax, (25.5, 32.0), "required at the airframe, $DV$", fs=FS_SMALL, color=role_text("airframe"),
         backing=False)
    # the cruise point, quoted on the page at both ends of the chain
    Vc = num(v["Vcr"])
    for y, kw in ((num(v["Pc-cr"]), role_kw("battery")), (num(v["Pair-cr"]), role_kw("airframe"))):
        ax.plot([Vc], [y], "o", ms=MS_POINT, color=kw["color"], zorder=6)
    text(ax, (Vc, num(v["Pc-cr"])), f"cruise, {v['Pc-cr']} W", direction=135, dist=7, fs=FS_SMALL, ha="right",
         backing=False)
    text(ax, (Vc, num(v["Pair-cr"])), f"cruise, {v['Pair-cr']} W", direction=-60, dist=7, fs=FS_SMALL, backing=False)
    # where the battery curve ends: the maximum level speed; past it there is no answer
    Vm = E.v_max("ref")
    Pm = E.full(Vm)["Pc"]
    ax.plot([Vm], [Pm], "o", ms=MS_POINT, color=INK, zorder=6)
    callout(ax, (Vm, Pm), f"maximum level speed, {v['Vmax-1']} m/s:\nno level flight past it", at=(19.5, 455.0),
            fs=FS_SMALL, ha="center", gap=6, backing=False)
    good = np.isfinite(Pc)
    assert V[good].max() <= Vm + 1e-6 < V.max(), "the battery curve stops at V_max (outside the model)"
    close_to(float(np.interp(Vc, V, Pc)), num(v["Pc-cr"]), 0.6, "the drawn battery power at cruise")
    save_figure(fig, "p91-power")


def efficiency():
    """Propeller efficiency, motor efficiency, their product, and the overall efficiency counted
    at the battery, from the stall speed to the maximum level speed."""
    v = _printed()
    sw = E.sweep()
    V = sw["V"]
    ok = np.isfinite(sw["eta_p"])
    fig, ax = data_axes(FIG_W, 4.2, grid=False)
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.135, top=0.975)
    speed_axis(ax)
    ax.set_ylim(0.4, 0.9)
    ax.set_yticks(np.arange(0.4, 0.91, 0.1))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: f"{t:.1f}"))
    ax.set_ylabel("Efficiency")
    margin_fill(ax, 0.4, 0.9, at=(6.0, 0.47))
    etap, etam = sw["eta_p"][ok], sw["eta_m"][ok]
    Vk = V[ok]
    eta_b = sw["eta"][ok]
    # not a chart of thrust or power: the curves take series_kw(i) in the order the page lists them
    ax.plot(Vk, etap, zorder=4, **series_kw(0))
    ax.plot(Vk, etam, zorder=4, **series_kw(1))
    ax.plot(Vk, etap * etam, zorder=4, **series_kw(2))
    ax.plot(Vk, eta_b, zorder=4.2, **series_kw(3))
    text(ax, (24.5, 0.795), "motor and speed controller, $\\eta_m$", fs=FS_SMALL, color=series_text(1),
         backing=False)
    text(ax, (21.0, float(np.interp(21.0, Vk, etap))), "propeller, $\\eta_p$", direction=-90, dist=7,
         fs=FS_SMALL, backing=False)
    text(ax, (25.0, float(np.interp(25.0, Vk, etap * etam))), "propeller × motor", direction=90, dist=6,
         fs=FS_SMALL, color=series_text(2), backing=False)
    text(ax, (22.0, 0.50), "overall, $DV$ over battery power", fs=FS_SMALL, color=series_text(3), backing=False)
    assert float(np.min(etap * etam - eta_b)) > 0.0, "the avionics and the pack heat lower the overall efficiency"
    close_to(float(np.interp(num(v["Vcr"]), Vk, eta_b)), num(v["eta-cr"]), 0.003, "the drawn overall efficiency at cruise")
    save_figure(fig, "p91-efficiency")


def range_chart():
    """Battery power required against airspeed, with the endurance points and the two range
    tangents (steel construction lines, labeled along the line, a ring at each tangent point):
    from the origin in still air and from the headwind speed on the axis."""
    v = _printed()
    V, _, _, _, Pc = _required()
    o = E.optima()
    fig, ax = data_axes(FIG_W, 4.6, grid=False)
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.13, top=0.975)
    speed_axis(ax)
    ax.set_ylim(0.0, 250.0)
    ax.set_yticks(np.arange(0, 251, 50))
    ax.set_ylabel("Battery power, W")
    margin_fill(ax, 0.0, 250.0, at=(5.0, 228.0))
    ax.plot(V, Pc, zorder=4.2, **role_kw("battery"))
    text(ax, (26.9, 236.0), "required at the battery", fs=FS_SMALL, color=role_text("battery"), ha="left",
         backing=False)
    # the tangents: from (0, 0) and from (w, 0), construction lines in steel
    w = num(v["w"])
    Vr, Pr = num(v["Vrng"]), num(v["Pc-rng"])
    Vw, Pw = num(v["Vrng-w"]), num(v["Pc-rng-w"])
    # each tangent runs about 2 m/s past its tangent point and is drawn above the curve (under the
    # markers), so the reader sees where it touches
    for x0, (xt, yt), xend in ((0.0, (Vr, Pr), 17.5), (w, (Vw, Pw), 20.5)):
        s_ = yt / (xt - x0)
        ax.plot([x0, xend], [0.0, s_ * (xend - x0)], color=STEEL, lw=LW_THIN, zorder=5.5, clip_on=False)
        # the tangent touches the curve: it lies below it everywhere else
        Vg = np.linspace(xt - 3, xt + 3, 61)
        assert np.all(s_ * (Vg - x0) <= np.interp(Vg, V, Pc) + 0.05), "a tangent, not a secant"
        # a ring around the tangent point
        ax.plot([xt], [yt], "o", ms=1.8 * MS_POINT, mfc="none", mec=STEEL, mew=1.0, zorder=5.8)
    # each line labeled beside its foot, in the steel of the line
    text(ax, (6.0, 6.0 * Pr / Vr), "tangent,\nstill air", direction=150, dist=4, fs=FS_SMALL, color=STEEL,
         backing=False)
    ax.plot([w], [0.0], "o", ms=MS_POINT, color=INK, zorder=6, clip_on=False)
    callout(ax, (w, 0.0), f"tangent from the\nheadwind, {v['w']} m/s", at=(12.6, 22.0), fs=FS_SMALL, ha="left",
            gap=6, color=STEEL, backing=False)
    # the quoted points
    bk = role_kw("battery")["color"]
    Ve, Pe = num(v["Vend"]), num(v["Pc-end"])
    Vf, Pf = num(v["Vend-free"]), num(v["Pc-end-free"])
    for x, y in ((Vf, Pf), (Ve, Pe), (Vr, Pr), (Vw, Pw)):
        ax.plot([x], [y], "o", ms=MS_POINT, color=bk, zorder=6)
    callout(ax, (Vf, Pf), f"least power,\n{v['Vend-free']} m/s", at=(8.0, 100.0), fs=FS_SMALL, ha="center", gap=6,
            backing=False)
    callout(ax, (Ve, Pe), f"endurance,\n{v['Vend']} m/s", at=(11.6, 132.0), fs=FS_SMALL, ha="center", gap=6,
            backing=False)
    callout(ax, (Vr, Pr), f"best range,\n{v['Vrng']} m/s", at=(17.7, 168.0), fs=FS_SMALL, ha="center", gap=8,
            backing=False)
    callout(ax, (Vw, Pw), f"best range into\nthe wind, {v['Vrng-w']} m/s", at=(25.0, 95.0), fs=FS_SMALL,
            ha="center", gap=10, backing=False)
    close_to(float(np.interp(Ve, V, Pc)), Pe, 0.05, "the endurance point on the curve")
    assert o["end_bat"] == o["Vfloor"], "the stall margin sets the endurance speed"
    save_figure(fig, "p91-range")


def make_all():
    thrust()
    power()
    efficiency()
    range_chart()


# ===================================================================== printed values
def values():
    """Every number page 9.1 prints."""
    v = _printed()
    for k, val in v.items():
        record(TAG, k, val)
    if os.environ.get("TABLES"):
        for k, val in v.items():
            print(f"{k:16s} {val}")

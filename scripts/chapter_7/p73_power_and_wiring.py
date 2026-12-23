"""Figures and values of 7.3 Power and wiring (notes/chapter-7/power-and-wiring.md).

Six figures: the supplies and the two rails (a block diagram), the wiring diagram of the example
in three columns, the runs on the top view of the aircraft, the voltage drop of three runs
against the wire gauge, the avionics weight build-up with the wiring, and the load of each
supply against its rating. The
numbers are the power budget, the wire table and the run schedule of the example, from
chapter_7/example.py.
"""
import math
import os

import numpy as np

from chapter_7.style import *
from chapter_7 import example as X
from chapter_7 import p72_servos_and_linkages as P72
from chapter_7.example import PROP, NAMES, RAIL, WIRE, AVG, RUNS, TUBE, Y_AIL, item, awg_d, awg_area, awg_r, run_length, run_mass
from chapter_7.drawing7 import top_outline, ruler, draw_box, XLIM, W_VIEW
from chapter_5.example import GEO, num
from matplotlib.patches import FancyBboxPatch, Rectangle

TAG = "p73"
GAUGE_TABLE = (12, 14, 20, 22, 24, 26, 28)
DROP_GAUGES = (20, 22, 24, 26, 28)
DROP_RUNS = ("R9", "R12", "R8")                 # the three runs of the voltage drop plot
SUPPLY_V = {"battery": PROP["U_nom"], "servo": RAIL["servo_V"], "controller": RAIL["controller_V"]}
SUPPLY_WORD = {"battery": "battery supply", "servo": "servo rail", "controller": "controller rail"}
PORTS = {                                       # run: port at each end (an example assignment of the outputs)
    "R1": ("main cable", "input"), "R2": ("output", "battery wires"), "R3": ("motor wires", "three wires"),
    "R4": ("six-pin cable", "power port 1"), "R5": ("GPS port 1", "ten-pin cable"), "R6": ("I2C port", "four-pin cable"),
    "R7": ("receiver input", "signal cable"), "R8": ("throttle cable with the BEC", "servo output 3"),
    "R9": ("servo output 1", "servo cable"), "R10": ("servo output 5", "servo cable"),
    "R11": ("servo output 2", "servo cable"), "R12": ("servo output 4", "servo cable"),
}
FC_PORT_LIMIT_A = 1.5                           # A, the current limiter of the ports of the flight controller (published)
FC_ASSUMED_A = item("Flight controller")["current"]


def _run(r):
    """dict of one run of the schedule with its length, drop and mass (full precision)."""
    name, a, b, supply, cores, cur, g, supplied, undone = r
    L = run_length(a, b)
    I = PROP["I_peak"] if cur is None else cur
    dV = None if name == "R3" else I * awg_r(g) * 2.0 * L
    return dict(name=name, a=a, b=b, supply=supply, cores=cores, I=I, g=g, L=L, supplied=supplied, undone=undone,
                dV=dV, drop=None if dV is None else dV / SUPPLY_V[supply], m=1000.0 * run_mass(cores, g, L),
                x=_route_x(a, b, L), short=supplied is not None and supplied < L)


def _route_x(a, b, L):
    """Station (m) of the center of gravity of a run of length L from item a to item b, routed as
    in eq-pw-length: along x first, so that stretch has its center at its middle, then across, up
    and the service loop, all at the station of b."""
    xa, xb = item(a)["pos"][0], item(b)["pos"][0]
    Lx = abs(xb - xa)
    return (Lx * 0.5 * (xa + xb) + (L - Lx) * xb) / L


def _printed():
    v = {}
    # ---- the battery and the mission currents
    v["cells"] = str(PROP["cells"])
    v["V-cell-full"], v["V-cell-nom"] = fmt_dec(PROP["V_cell_full"], 1), fmt_dec(PROP["V_cell_nom"], 1)
    v["U-nom"], v["U-full"] = fmt_dec(PROP["U_nom"], 1), fmt_dec(PROP["cells"] * num(fmt_dec(PROP["V_cell_full"], 1)), 1)
    # the worst case of Chapter 6: full throttle on a full pack. The wiring, the rating of the
    # leads and the power limit of the RFP are all checked against it.
    v["P-el"] = fmt_dec(PROP["P_el"], 0)
    v["I-peak"] = fmt_dec(PROP["I_peak"], 1)
    v["I-climb"] = fmt_dec(PROP["I_climb"], 1)              # the battery current in the climb of Chapter 6
    v["t-warmup"], v["t-takeoff"] = fmt_dec(PROP["t_warmup"], 1), fmt_dec(PROP["t_takeoff"], 1)     # s, page 6.3
    v["t-full"] = fmt_dec(num(v["t-warmup"]) + num(v["t-takeoff"]), 1)
    v["I-Vmax"] = fmt_dec(PROP["I_full_at_Vmax"], 1)        # full throttle in level flight, full battery
    v["V_max"] = fmt_dec(PROP["V_max"], 1)
    assert PROP["I_peak"] >= PROP["I_peak_nom"] and PROP["P_el"] >= PROP["P_el_nom"], "the full pack is the worst case"
    pm = X.PUBLISHED["Power module"]
    v["lead-awg"], v["lead-cont"], v["lead-burst"] = str(pm["lead_awg"]), fmt_dec(pm["lead_cont_A"], 0), fmt_dec(pm["lead_burst_A"], 0)
    assert num(v["I-climb"]) < pm["lead_cont_A"] < num(v["I-peak"]) < pm["lead_burst_A"], "the two currents against the two ratings"
    assert num(v["t-full"]) < 60.0, "the warm-up and the takeoff are shorter than the one minute of the short rating"
    assert PROP["I_full_at_Vmax"] > pm["lead_cont_A"], "full throttle in level flight is above the continuous rating"
    # ---- the servo rail
    servos = [n for n in NAMES if item(n)["supply"] == "servo"]
    v["n-servos"] = str(len(servos))
    v["servo-V"], v["bec-A"] = fmt_dec(RAIL["servo_V"], 1), fmt_dec(RAIL["servo_A"], 1)
    v["I-small"], v["I-large"] = fmt_dec(X.SERVO_SMALL["I_stall"], 1), fmt_dec(X.SERVO_LARGE["I_stall"], 1)
    n_small = sum(1 for n in servos if item(n)["current"] == X.SERVO_SMALL["I_stall"])
    v["n-small"] = str(n_small)
    v["servo-stall"] = fmt_dec(n_small * num(v["I-small"]) + (len(servos) - n_small) * num(v["I-large"]), 1)
    close_to(num(v["servo-stall"]), sum(item(n)["current"] for n in servos), 1e-9, "the sum of the stall currents")
    v["servo-share"] = fmt_dec(100.0 * num(v["servo-stall"]) / num(v["bec-A"]), 0)
    v["servo-margin"] = fmt_dec(num(v["bec-A"]) / num(v["servo-stall"]) - 1.0, 2)
    v["servo-V-lo"], v["servo-V-hi"] = fmt_dec(X.SERVO_V[0], 1), fmt_dec(X.SERVO_V[1], 1)
    v["I-avg-servo"] = fmt_dec(AVG["servo_A"], 2)
    v["servo-avg"] = fmt_dec(len(servos) * num(v["I-avg-servo"]), 1)
    v["bec-heat"] = fmt_dec((num(v["U-full"]) - num(v["servo-V"])) * num(v["servo-stall"]), 1)
    v["bec-heat-avg"] = fmt_dec((num(v["U-full"]) - num(v["servo-V"])) * num(v["servo-avg"]), 1)
    # ---- the controller rail
    v["ctrl-V"], v["pm-A"] = fmt_dec(RAIL["controller_V"], 1), fmt_dec(RAIL["controller_A"], 1)
    v["I-fc"] = fmt_dec(FC_ASSUMED_A, 1)
    v["I-rx"] = fmt_dec(item("Receiver")["current"], 1)
    v["I-gps"] = fmt_dec(item("GPS unit")["current"], 1)
    v["I-asp"] = fmt_dec(item("Airspeed sensor")["current"], 4)
    v["I-asp-mA"] = fmt_dec(1000.0 * item("Airspeed sensor")["current"], 1)
    v["I-gps-mA"] = fmt_dec(1000.0 * item("GPS unit")["current"], 0)
    tot = num(v["I-fc"]) + num(v["I-rx"]) + num(v["I-gps"]) + num(v["I-asp"])
    v["ctrl-sum"] = fmt_dec(tot, 2)
    v["ctrl-share"] = fmt_dec(100.0 * num(v["ctrl-sum"]) / num(v["pm-A"]), 0)
    v["ports-sum"] = fmt_dec(num(v["I-rx"]) + num(v["I-gps"]) + num(v["I-asp"]), 2)
    v["ports-limit"] = fmt_dec(FC_PORT_LIMIT_A, 1)
    v["ports-share"] = fmt_dec(100.0 * num(v["ports-sum"]) / FC_PORT_LIMIT_A, 0)
    v["fc-Vmax"] = fmt_dec(item("Flight controller")["vrange"][1], 0)
    for n, k in (("GPS unit", "gps"), ("Airspeed sensor", "asp"), ("Receiver", "rx")):
        lo, hi = item(n)["vrange"]
        v[f"{k}-V-lo"], v[f"{k}-V-hi"] = fmt_dec(lo, 2 if k == "asp" else 1), fmt_dec(hi, 2 if k == "asp" else (0 if k == "rx" else 1))
        assert lo <= RAIL["controller_V"] <= hi, f"the controller rail is inside the range of the {n}"
    assert X.SERVO_V[0] <= RAIL["servo_V"] <= X.SERVO_V[1] and RAIL["controller_V"] <= item("Flight controller")["vrange"][1]
    close_to(item("GPS unit")["vrange"][1], RAIL["controller_V"], 1e-9, "the rail is at the upper limit of the GPS unit")
    # ---- the totals: peak power, average power, energy
    v["P-servo"] = fmt_dec(num(v["servo-V"]) * num(v["servo-stall"]), 1)
    v["P-ctrl"] = fmt_dec(num(v["ctrl-V"]) * num(v["ctrl-sum"]), 1)
    v["P-total"] = fmt_dec(num(v["P-el"]) + num(v["P-servo"]) + num(v["P-ctrl"]), 0)
    v["power_max_W"] = "1,000"
    assert RFP["power_max_W"] == 1000
    v["P-share"] = fmt_dec(100.0 * num(v["P-total"]) / RFP["power_max_W"], 0)
    v["P-avg-servo"] = fmt_dec(num(v["servo-V"]) * num(v["servo-avg"]), 1)
    v["P-avg"] = fmt_dec(num(v["P-avg-servo"]) + num(v["P-ctrl"]), 1)
    v["T-air"] = X.C3E["T-air"]
    v["E-avionics"] = fmt_dec(num(v["P-avg"]) * num(v["T-air"]) / 3600.0, 2)
    v["E-B"] = fmt_dec(PROP["E_Wh"], 2)                     # the pack of Chapter 6
    v["E-share"] = fmt_dec(100.0 * num(v["E-avionics"]) / num(v["E-B"]), 1)
    # ---- the wire table
    v["rho-cu"] = "1.724"                      # 1.724e-8 ohm m
    v["dens-cu"] = fmt_dec(WIRE["density"], 0)
    assert abs(WIRE["rho"] - 1.724e-8) < 1e-15
    v["k-ins"], v["loop"] = fmt_dec(WIRE["k_ins"], 1), fmt_dec(WIRE["loop"], 2)
    v["drop-limit"] = fmt_dec(100.0 * WIRE["drop"], 0)
    for g in GAUGE_TABLE:
        v[f"d-{g}"] = fmt_dec(1000.0 * awg_d(g), 3)
        v[f"A-{g}"] = fmt_dec(1e6 * awg_area(g), 3 if g > 16 else 2)
        v[f"R-{g}"] = fmt_dec(awg_r(g), 5 if g < 16 else 4)      # ohm per meter, the unit of the worked steps
        v[f"gm-{g}"] = fmt_dec(1000.0 * awg_area(g) * WIRE["density"], 2)
    v["d12-exp"] = fmt_dec((36 - 12) / 39.0, 4)
    v["d12"] = fmt_dec(0.127 * 92.0 ** num(v["d12-exp"]), 3)
    close_to(num(v["d12"]), 1000.0 * awg_d(12), 6e-4, "the worked diameter of 12 AWG")
    # ---- the schedule
    runs = [_run(r) for r in RUNS]
    total = 0.0
    for r in runs:
        k = r["name"]
        v[f"L-{k}"] = fmt_dec(r["L"], 3)
        v[f"cores-{k}"], v[f"g-{k}"] = str(r["cores"]), str(r["g"])
        v[f"I-{k}"] = fmt_dec(r["I"], 1 if r["I"] >= 0.1 else 4)
        if r["drop"] is not None:
            v[f"drop-{k}"] = fmt_dec(100.0 * r["drop"], 1)
            assert r["drop"] <= WIRE["drop"], f"run {k} keeps the voltage drop of the example"
        if r["supplied"] is not None:
            v[f"sup-{k}"] = fmt_dec(r["supplied"], 2)
        v[f"m-{k}"] = fmt_dec(r["m"], 1)
        total += num(v[f"m-{k}"])
    m_wire = sum(r["m"] for r in runs)
    v["m-wire"] = fmt_dec(m_wire, 1)
    close_to(total, m_wire, 0.3, "the printed masses add up to the mass of the wiring")
    short = [r["name"] for r in runs if r["short"]]
    assert short == ["R6", "R9", "R10", "R11", "R12"], "the airspeed sensor cable and the four servo cables are too short"
    assert not next(r for r in runs if r["name"] == "R5")["short"], "the cable of the GPS unit is long enough"
    v["n-short"] = str(len(short))
    v["n-undone"] = str(sum(1 for r in runs if r["undone"]))
    assert v["n-short"] == "5" and v["n-undone"] == "4", "the page writes these two counts as words: five and four"
    v["n-runs"] = str(len(runs))
    x_wire = sum(r["m"] * r["x"] for r in runs) / m_wire
    v["x-wire"] = fmt_dec(x_wire, 3)
    v["xcg-fwd"] = fmt_dec(X.X_CG[0], 3)
    # the tubing
    v["L-T1"] = fmt_dec(run_length(TUBE[1], TUBE[2]), 3)
    v["sup-T1"] = fmt_dec(TUBE[3], 2)
    assert TUBE[3] > run_length(TUBE[1], TUBE[2])
    # ---- one run, worked: the right aileron servo
    r9 = next(r for r in runs if r["name"] == "R9")
    a, b = item(r9["a"])["pos"], item(r9["b"])["pos"]
    for i, c in enumerate("xyz"):
        v[f"r9-d{c}"] = fmt_dec(abs(a[i] - b[i]), 3)
    close_to(sum(num(v[f"r9-d{c}"]) for c in "xyz") + WIRE["loop"], num(v["L-R9"]), 6e-4, "the worked length of run R9")
    v["r9-R"] = fmt_dec(awg_r(r9["g"]), 4)
    v["r9-dV"] = fmt_dec(num(v["I-R9"]) * num(v["r9-R"]) * 2.0 * num(v["L-R9"]), 3)
    v["r9-drop"] = fmt_dec(100.0 * num(v["r9-dV"]) / num(v["servo-V"]), 1)
    assert v["r9-drop"] == v["drop-R9"]
    v["r9-A"] = v[f"A-{r9['g']}"]
    v["r9-m"] = fmt_dec(r9["cores"] * num(v["r9-A"]) * 1e-6 * num(v["L-R9"]) * WIRE["density"] * WIRE["k_ins"] * 1000.0, 1)
    assert v["r9-m"] == v["m-R9"]
    # a thinner wire on the same run, and the path from the speed controller to the servo
    v["r9-drop-28"] = fmt_dec(100.0 * r9["I"] * awg_r(28) * 2.0 * r9["L"] / RAIL["servo_V"], 1)
    assert num(v["r9-drop-28"]) > 100.0 * WIRE["drop"]
    r8 = next(r for r in runs if r["name"] == "R8")
    v["r8-dV"] = fmt_dec(r8["dV"], 3)
    v["path-dV"] = fmt_dec(num(v["r8-dV"]) + num(v["r9-dV"]), 3)
    v["path-V"] = fmt_dec(num(v["servo-V"]) - num(v["path-dV"]), 2)
    assert num(v["path-V"]) < X.SERVO_V[0], "with every servo stalled the aileron servo is below the lowest datasheet voltage"
    v72 = P72._printed()
    SURF_OF = {"Right aileron servo": "Aileron", "Left aileron servo": "Aileron", "Elevator servo": "Elevator",
               "Rudder servo": "Rudder"}
    for r in runs:
        if r["supply"] != "servo" or r["name"] == "R8":
            continue
        k, surf = r["name"], SURF_OF[r["b"]]
        Vt = RAIL["servo_V"] - r8["dV"] - r["dV"]                    # V, at the servo, every servo stalled
        sv = X.SURFACES[surf]["servo"]
        v[f"pv-dV-{k}"] = fmt_dec(r["dV"], 3)
        v[f"pv-V-{k}"] = fmt_dec(Vt, 2)
        v[f"pv-T-{k}"] = fmt_dec(X.servo_torque(sv, Vt), 1)
        v[f"pv-Treq-{k}"] = v72[f"Treq-{P72.KEY[surf]}"]
        v[f"pv-MS-{k}"] = fmt_dec(100.0 * (num(v[f"pv-T-{k}"]) / num(v[f"pv-Treq-{k}"]) - 1.0), 0)
        assert 0 < num(v[f"pv-MS-{k}"]) < num(v72[f"MS-{P72.KEY[surf]}"]), f"the servo of {k} keeps a smaller, positive margin"
    assert v["pv-V-R9"] == v["path-V"], "the worked path is the row of R9"
    lo = min((num(v[f"pv-MS-{k}"]), k) for k in ("R9", "R10", "R11", "R12"))
    assert lo[1] == "R11", "the elevator servo keeps the smallest margin at its end"
    v["pv-ms-min"] = v["pv-MS-R11"]
    v["pv-MS-gust"] = fmt_dec(100.0 * (num(v["pv-T-R12"]) / num(v72["Treq-gust-r"]) - 1.0), 0)
    v["pv-Treq-gust"], v["pv-gust"] = v72["Treq-gust-r"], v72["gust"]
    assert 0 < num(v["pv-MS-gust"]) < num(v72["MS-gust-r"]), "the rudder servo keeps a margin in the gust at its end"
    v["r8-drop-24"] = fmt_dec(100.0 * r8["I"] * awg_r(24) * 2.0 * r8["L"] / RAIL["servo_V"], 1)
    assert num(v["r8-drop-24"]) > 100.0 * WIRE["drop"]
    r1 = next(r for r in runs if r["name"] == "R1")
    v["r1-heat"] = fmt_dec(PROP["I_peak"] ** 2 * awg_r(12), 1)
    v["R-12-ohm"] = fmt_dec(awg_r(12), 5)       # the resistance of 12 AWG in ohm per meter, as the worked heat prints it
    close_to(num(v["I-peak"]) ** 2 * num(v["R-12-ohm"]), num(v["r1-heat"]), 0.05, "the worked heat of the battery wire")
    v["r1-heat-20"] = fmt_dec(PROP["I_peak"] ** 2 * awg_r(20), 0)
    v["r1-drop-20"] = fmt_dec(100.0 * PROP["I_peak"] * awg_r(20) * 2.0 * r1["L"] / PROP["U_nom"], 1)
    assert num(v["r1-drop-20"]) < 100.0 * WIRE["drop"], "a thin battery wire would still pass the voltage drop"
    # ---- the build-up
    items = sum(item(n)["mass"] for n in NAMES)
    v["m-items"] = fmt_dec(items, 1)
    v["m-avionics"] = fmt_dec(num(v["m-items"]) + num(v["m-wire"]), 1)
    v["kg-total"] = X.C3["kg-total"]
    v["m-share"] = fmt_dec(100.0 * num(v["m-avionics"]) / (1000.0 * num(v["kg-total"])), 1)
    v["wire-share"] = fmt_dec(100.0 * num(v["m-wire"]) / num(v["m-avionics"]), 0)
    v["m-servos"] = fmt_dec(sum(item(n)["mass"] for n in servos), 0)
    v["m-fc"], v["m-gps"] = fmt_dec(item("Flight controller")["mass"], 1), fmt_dec(item("GPS unit")["mass"], 0)
    assert num(v["m-wire"]) > num(v["m-fc"]) and num(v["m-wire"]) > num(v["m-gps"]), "the wiring is heavier than the controller"
    x_items = sum(item(n)["mass"] * item(n)["pos"][0] for n in NAMES) / items
    v["x-items"] = fmt_dec(x_items, 3)
    v["x-avionics"] = fmt_dec((items * x_items + m_wire * x_wire) / (items + m_wire), 3)
    # the other bars of the build-up figure, for its text alternative
    for n, k in (("Speed controller", "esc"), ("Power module", "pm"), ("Pitot probe", "pitot"), ("Receiver", "rx"),
                 ("Airspeed sensor", "asp")):
        m = item(n)["mass"]
        v[f"m-{k}"] = fmt_dec(m, 0) if abs(m - round(m)) < 1e-9 else fmt_dec(m, 1)
    # the density of copper in the units of the worked mass, and the ends of the curves of the voltage-drop figure
    v["dens-cu-gcc"] = fmt_dec(WIRE["density"] / 1000.0, 2)
    for k in DROP_RUNS:
        r = next(q for q in runs if q["name"] == k)
        for g in (DROP_GAUGES[0], DROP_GAUGES[-1]):
            v[f"fig-{k}-{g}"] = fmt_dec(100.0 * r["I"] * awg_r(g) * 2.0 * r["L"] / RAIL["servo_V"], 1)
    return v


# ================================================================================ figures
NO = {name: i + 1 for i, name in enumerate(NAMES)}          # the number of an item in the register
W_DIAGRAM = 5.34                                            # in: with the margins, 400 pt, the width of the two schematics
DISC_R = 9.5                                                # pt, a disc that holds two digits (as on page 7.1)
DARK_LW = 5.0                                               # pt, the dark band of a box on the battery supply


def _wire(ax, src, s_side, dst, d_side, supply, head=False, label=None, **kw):
    """A run between two boxes in the look of its supply. head=True puts an arrowhead on its end
    (the direction of the supply current); a diagram of runs has none. Returns the Line2D."""
    n0 = len(ax.patches)
    ln = route(ax, src, s_side, dst, d_side, label=label, **kw)
    st = SUPPLY[supply]
    ln.set_color(st["color"]); ln.set_linewidth(st["lw"]); ln.set_linestyle(st["ls"])
    for pa in list(ax.patches[n0:]):
        pa.remove()
    ln._head_len = 0.0
    if head:
        P = ln.get_xydata()
        hl, hw = (12.5, 4.6) if supply == "battery" else (9.5, 3.6)        # the head is at least 3 line widths wide
        u = (P[-1] - P[-2]) / np.hypot(*(P[-1] - P[-2]))
        pa = arrow(ax, P[-1] - u * pt(ax, hl + 1.0), P[-1], color=st["color"], lw=st["lw"], head=(hl, hw),
                   zorder=ln.get_zorder() + 0.1)
        rides_on(pa, ln)
        ln._head_len = hl
    return ln


def _item_box(ax, xy, name, w, h, label=None, number=True, supply=None):
    """A box of a schematic, filled by its supply (dark: battery supply, light gold: fed from a
    rail, white: no supply), with the number of the register in a disc. Returns the Box."""
    sup = supply if supply is not None else item(name)["supply"]
    dark = supply_fill(sup) == FILL_BATTERY
    # an item on the battery supply is a dark box with a white panel for its name: the text of a
    # diagram stays dark on light, and the box still reads as the dark box of the drawings
    b = box(ax, xy, " ", w=w, h=h, fill=supply_fill(sup), name=name, keep_breaks=True)
    b.text.remove()
    pad, panel = 5.0, b.patch
    if dark:
        d = pt(ax, DARK_LW)
        panel = ax.add_patch(opaque(FancyBboxPatch((xy[0] - w / 2 + d, xy[1] - h / 2 + d), w - 2 * d, h - 2 * d,
                                                   boxstyle=f"round,pad=0,rounding_size={pt(ax, 2.0)}", fc="white", ec="none",
                                                   zorder=4.3)))
        pad += DARK_LW - 1.0
    x0, x1 = xy[0] - w / 2 + pt(ax, pad), xy[0] + w / 2 - pt(ax, pad)
    if number and name in NO:
        key_disc(ax, (x0 + pt(ax, DISC_R + 1.0), xy[1]), NO[name], r=DISC_R, zorder=6)
        x0 += pt(ax, 2.0 * DISC_R + 5.0)
    s = wrap(ax, label or name, x1 - x0, FS_LABEL)
    t = ax.text(0.5 * (x0 + x1), xy[1], s, ha="center", va="center", fontsize=FS_LABEL, color=INK, zorder=5,
                linespacing=1.15)
    t._in_box = panel
    b.text = t
    return b


def _fc_box(ax, cx, y_top, y_div, y_bot, w, v, number=False):
    """The flight controller: one box with a thin divider and two zones. The ports are at the
    voltage of the controller rail and the servo pins at the voltage of the servo rail."""
    b = box(ax, (cx, 0.5 * (y_top + y_bot)), " ", w=w, h=y_top - y_bot, fill=FILL_RAIL, name="Flight controller",
            keep_breaks=True)
    b.text.remove()
    ax.plot([cx - w / 2, cx + w / 2], [y_div, y_div], color=INK, lw=LW_THIN, zorder=4.6, solid_capstyle="butt")
    for yc, s in ((0.5 * (y_top + y_div), f"Flight controller:\nports, {v['ctrl-V']} V"),
                  (0.5 * (y_div + y_bot), f"Flight controller:\nservo pins, {v['servo-V']} V")):
        t = ax.text(cx, yc, s, ha="center", va="center", fontsize=FS_LABEL, color=INK, zorder=5, linespacing=1.15)
        t._in_box = b.patch
        if number and yc > y_div:
            key_disc(ax, (cx, yc + pt(ax, 32.0)), NO["Flight controller"], r=DISC_R, zorder=6)
    return b


def _key(ax, x, y, entries, cols=2, dx=2.62, dy=0.27, length=0.50):
    """The key of the line styles: entries of (supply or "tube" or "undone", words), in rows of `cols`."""
    for i, (kind, word) in enumerate(entries):
        xk, yk = x + (i % cols) * dx, y - (i // cols) * dy
        if kind == "tube":
            for d in (-0.030, 0.030):
                ax.plot([xk, xk + length], [yk + d, yk + d], color=INK, lw=1.0, zorder=3, solid_capstyle="butt")
        else:
            st = SUPPLY[kind]
            ax.plot([xk, xk + length], [yk, yk], color=st["color"], lw=st["lw"], ls=st["ls"], zorder=3,
                    solid_capstyle="butt")
        text(ax, (xk + length, yk), word, direction=0, dist=5, fs=FS_SMALL, backing=False)


def supplies():
    """The supplies of the avionics, in the arrangement of the wiring diagram: the battery
    supply in the left column, the flight controller in the middle, what the two rails feed on
    the right. An arrow shows the direction of the supply current."""
    v = _printed()
    W = W_DIAGRAM
    fig, ax = canvas(W, 5.4)
    m, wl, wm, wr = 0.06, 1.48, 1.50, 1.42
    xl, xr = m + wl / 2, W - m - wr / 2
    xm = 0.5 * ((xl + wl / 2) + (xr - wr / 2))
    hl, hr, q = 0.58, 0.42, 0.60                 # heights of the boxes, pitch of the right column
    zone = 3 * q
    y_top = 5.05
    y_div, y_bot = y_top - zone, y_top - 2 * zone
    fc = _fc_box(ax, xm, y_top, y_div, y_bot, wm, v)
    f = lambda y: (y - y_bot) / (y_top - y_bot)                 # noqa: E731
    loads = ["GPS unit", "Airspeed sensor", "Receiver"]
    rb = {n: _item_box(ax, (xr, y_top - (i + 0.5) * q), n, wr, hr, number=False) for i, n in enumerate(loads)}
    sv = _item_box(ax, (xr, 0.5 * (y_div + y_bot)), "Four servos", wr, hr, number=False, supply="servo")
    # the battery supply: four boxes at one pitch, the power module beside the ports and the
    # speed controller beside the servo pins
    p = (zone - hl / 2) / 1.5
    names = [("Battery", f"Battery, {v['U-nom']} V"), ("Power module", None), ("Speed controller", "Speed controller with its BEC"),
             ("Motor", None)]
    lb = {n: _item_box(ax, (xl, y_div + (1.5 - i) * p), n, wl, hl, label=s, number=False) for i, (n, s) in enumerate(names)}
    for a, b in (("Battery", "Power module"), ("Power module", "Speed controller"), ("Speed controller", "Motor")):
        _wire(ax, lb[a], "bottom", lb[b], "top", "battery", head=True)
    _wire(ax, lb["Power module"], "right", fc, "left", "controller", head=True, dst_f=f(lb["Power module"].cy))
    _wire(ax, lb["Speed controller"], "right", fc, "left", "servo", head=True, dst_f=f(lb["Speed controller"].cy))
    for n in loads:
        _wire(ax, fc, "right", rb[n], "left", "controller", head=True, src_f=f(rb[n].cy))
    _wire(ax, fc, "right", sv, "left", "servo", head=True, src_f=f(sv.cy))
    _key(ax, m + 0.02, lb["Motor"].cy - hl / 2 - 0.42,
         [("battery", "battery supply"), ("servo", f"servo rail, {v['servo-V']} V"),
          ("controller", f"controller rail, {v['ctrl-V']} V")])
    assert lb["Power module"].cy > y_div > lb["Speed controller"].cy, "each source is beside the zone it feeds"
    assert min(b.cy for b in rb.values()) > y_div > sv.cy, "the ports feed three items and the servo pins feed the servos"
    assert abs(lb["Battery"].cy - lb["Power module"].cy - p) < 1e-9, "the left column has one pitch"
    trim_canvas(fig)
    save_figure(fig, "p73-supplies")


def rail_loads():
    """The load of each supply at its worst case, as a share of its rating."""
    v = _printed()
    rows = [(f"Servo rail:\n{v['servo-stall']} A of {v['bec-A']} A", num(v["servo-share"])),
            (f"Controller rail:\n{v['ctrl-sum']} A of {v['pm-A']} A", num(v["ctrl-share"])),
            (f"Ports of the flight controller:\n{v['ports-sum']} A of {v['ports-limit']} A", num(v["ports-share"])),
            (f"Electrical power:\n{v['P-total']} W of {v['power_max_W']} W", num(v["P-share"]))]
    fig, ax = data_axes(6.5, 3.7)
    fig.subplots_adjust(left=0.355, right=0.965, bottom=0.155, top=0.97)
    cont = bars(ax, [r[0] for r in rows], [r[1] for r in rows], styles=[0] * len(rows),
                value_text=[f"{r[1]:.0f}%" for r in rows], horizontal=True, fs=FS_SMALL)
    for bar in cont.patches:
        bar.set_hatch(None)
        bar.set_facecolor(FILL_RAIL)
    ax.set_ylim(len(rows) - 0.45, -1.05)
    ax.set_xlim(0.0, 112.0)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xlabel("Load at the worst case, percent of the rating or the limit")
    ax.plot([100.0, 100.0], [-1.05, len(rows) - 0.45], zorder=2, **line_kw("boundary"))
    text(ax, (100.0, -0.74), "rating or limit, 100%", direction=180, dist=6, fs=FS_SMALL, color=text_color("boundary"))
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0)
    assert all(r[1] < 100.0 for r in rows), "every load is below its rating"
    assert rows[0][1] == max(r[1] for r in rows), "the servo rail is the supply closest to its rating"
    close_to(rows[0][1], 100.0 * num(v["servo-stall"]) / num(v["bec-A"]), 0.5, "the bar of the servo rail")
    save_figure(fig, "p73-rail-loads")


def wiring_diagram():
    """The wiring diagram of the example: the battery supply on the left, the flight controller
    as the only hub in the middle, what it connects to on the right. No arrowheads: a run is a
    connection, not a direction."""
    v = _printed()
    W = W_DIAGRAM
    fig, ax = canvas(W, 7.4)
    m, wl, wm, wr = 0.06, 1.30, 1.50, 1.58
    xl, xr = m + wl / 2, W - m - wr / 2
    xm = 0.5 * ((xl + wl / 2) + (xr - wr / 2))
    hb, q = 0.54, 0.72                           # height of a box, pitch of the right column
    right = ["GPS unit", "Airspeed sensor", "Pitot probe", "Receiver", "Right aileron servo", "Left aileron servo",
             "Elevator servo", "Rudder servo"]
    y0 = 7.10                                    # top of the first row
    row = lambda i: y0 - (i + 0.5) * q           # noqa: E731
    rb = {n: _item_box(ax, (xr, row(i)), n, wr, hb) for i, n in enumerate(right)}
    y_top, y_bot, y_div = row(0) + hb / 2, row(len(right) - 1) - hb / 2, y0 - 4 * q
    fc = _fc_box(ax, xm, y_top, y_div, y_bot, wm, v, number=True)
    f = lambda y: (y - y_bot) / (y_top - y_bot)                 # noqa: E731
    left = ["Battery", "Power module", "Speed controller", "Motor"]
    pl = (row(0) - row(len(right) - 1)) / (len(left) - 1)       # one pitch from the first row to the last
    lb = {n: _item_box(ax, (xl, row(0) - i * pl), n, wl, hb) for i, n in enumerate(left)}
    drawn = {}
    for name, a, b, supply, *_ in RUNS:
        if a in lb and b in lb:
            drawn[name] = _wire(ax, lb[a], "bottom", lb[b], "top", supply, label=name, label_at=0.5, label_side=1)
        elif b == "Flight controller":
            drawn[name] = _wire(ax, lb[a], "right", fc, "left", supply, dst_f=f(lb[a].cy), label=name, label_at=0.5,
                                label_side=1)
        else:
            drawn[name] = _wire(ax, fc, "right", rb[b], "left", supply, src_f=f(rb[b].cy), label=name, label_at=0.5,
                                label_side=1)
    # the pitot tubing: two tubes, no copper
    a, b = rb[TUBE[2]], rb[TUBE[1]]
    for dx in (-0.030, 0.030):
        ax.plot([a.cx + dx, a.cx + dx], [a.cy - a.h / 2, b.cy + b.h / 2], color=INK, lw=1.0, zorder=3, solid_capstyle="butt")
    _key(ax, m + 0.02, y_bot - 0.42,
         [("battery", "battery supply"), ("servo", f"servo rail, {v['servo-V']} V"),
          ("controller", f"controller rail, {v['ctrl-V']} V"), ("tube", f"tubing {TUBE[0]}, two tubes")])
    assert len(drawn) == len(RUNS) == int(v["n-runs"]), "every run of the schedule is in the diagram"
    for name, a_, b_, supply, *_ in RUNS:
        assert supply == "battery" or "Flight controller" in (a_, b_), "every run off the battery supply ends at the flight controller"
        if a_ == "Flight controller":
            assert (rb[b_].cy > y_div) == (supply == "controller"), "the ports are above the divider, the servo pins below"
    assert lb["Power module"].cy > y_div > lb["Speed controller"].cy, "R4 meets the ports and R8 meets the servo pins"
    assert rb["GPS unit"].cy > rb["Airspeed sensor"].cy > rb["Pitot probe"].cy > rb["Receiver"].cy, "R5, R6, R7 from the top"
    trim_canvas(fig)
    save_figure(fig, "p73-wiring-diagram")


def voltage_drop():
    """Voltage drop of three runs of the servo rail against the wire gauge."""
    v = _printed()
    runs = {r[0]: _run(r) for r in RUNS}
    look = {"R9": dict(kw=line_kw(SURFACE_ROLE["Aileron"]), mark=SURFACE_MARK["Aileron"], text=text_color(SURFACE_ROLE["Aileron"]),
                       name="aileron servo, R9"),
            "R12": dict(kw=line_kw(SURFACE_ROLE["Rudder"]), mark=SURFACE_MARK["Rudder"], text=text_color(SURFACE_ROLE["Rudder"]),
                        name="rudder servo, R12"),
            "R8": dict(kw=plain_kw("supply"), mark=PLAIN["supply"]["marker"], text=STEEL, name="supply of the servo rail, R8")}
    fig, ax = data_axes(6.5, 4.2)
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.14, top=0.965)
    xs = np.arange(len(DROP_GAUGES))
    ax.set_xlim(-0.35, len(DROP_GAUGES) + 0.45); ax.set_ylim(0.0, 11.0)
    ax.set_xticks(xs); ax.set_xticklabels([str(g) for g in DROP_GAUGES])
    ax.set_yticks(np.arange(0.0, 11.1, 2.0))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: f"{t:.0f}"))
    ax.set_xlabel("Wire gauge, AWG (thinner wire to the right)")
    ax.set_ylabel("Voltage drop, percent of the rail voltage")
    lim = 100.0 * WIRE["drop"]
    ax.plot([-0.35, len(DROP_GAUGES) + 0.45], [lim, lim], zorder=2, **line_kw("boundary"))
    text(ax, (len(DROP_GAUGES) + 0.40, lim), f"limit, {v['drop-limit']}%", direction=90, dist=4, fs=FS_SMALL,
         color=text_color("boundary"), ha="right")
    curves = {}
    for i, k in enumerate(("R8", "R12", "R9")):
        r, lk = runs[k], look[k]
        y = np.array([100.0 * r["I"] * awg_r(g) * 2.0 * r["L"] / RAIL["servo_V"] for g in DROP_GAUGES])
        curves[k] = y
        ax.plot(xs, y, zorder=4 + i, **lk["kw"])
        col = lk["kw"]["color"]
        for x, yy, g in zip(xs, y, DROP_GAUGES):
            chosen = g == r["g"]
            ax.plot([x], [yy], lk["mark"], ms=MS_POINT + 1.5 if chosen else 4.6, mfc=col if chosen else "white", mec=col,
                    mew=1.4, zorder=8 + i)
        j = DROP_GAUGES.index(r["g"])
        close_to(y[j], num(v[f"drop-{k}"]), 0.06, f"the filled marker of {k} is at the printed drop")
        assert y[j] <= lim and (j == len(y) - 1 or y[j + 1] > lim or k == "R12"), "the chosen gauge keeps the limit"
    text(ax, (xs[-1], curves["R8"][-1]), look["R8"]["name"], direction=180, dist=11, fs=FS_SMALL, color=look["R8"]["text"])
    text(ax, (xs[-1], curves["R9"][-1]), look["R9"]["name"], direction=0, dist=10, fs=FS_SMALL, color=look["R9"]["text"])
    text(ax, (xs[-1], curves["R12"][-1]), look["R12"]["name"], direction=-62, dist=17, fs=FS_SMALL, color=look["R12"]["text"])
    j9 = DROP_GAUGES.index(runs["R12"]["g"])
    text(ax, (xs[j9], curves["R12"][j9]), "filled marker:\ngauge of the schedule", direction=-90, dist=13, fs=FS_SMALL,
         ha="left", offset=(6, 0))
    assert runs["R9"]["g"] - runs["R8"]["g"] == 4, "the supply run is two gauge sizes (four numbers) thicker than a branch"
    save_figure(fig, "p73-voltage-drop")


def buildup():
    """The avionics weight build-up of the example with the wiring, largest first."""
    v = _printed()
    groups = [(f"Servos ({v['n-servos']})", num(v["m-servos"])), ("Wiring", num(v["m-wire"])),
              ("Speed controller", item("Speed controller")["mass"]), ("Flight controller", item("Flight controller")["mass"]),
              ("GPS unit", item("GPS unit")["mass"]), ("Power module", item("Power module")["mass"]),
              ("Pitot probe", item("Pitot probe")["mass"]), ("Receiver", item("Receiver")["mass"]),
              ("Airspeed sensor", item("Airspeed sensor")["mass"])]
    vals = [g[1] for g in groups]
    assert vals == sorted(vals, reverse=True), "the bars are in order, largest first"
    fig, ax = data_axes(6.5, 3.9)
    fig.subplots_adjust(left=0.235, right=0.965, bottom=0.15, top=0.97)
    lab = [fmt_dec(x, 0) if abs(x - round(x)) < 1e-9 else fmt_dec(x, 1) for x in vals]
    cont = bars(ax, [g[0] for g in groups], vals, styles=[0] * len(groups), value_text=[f"{s} g" for s in lab],
                horizontal=True, fs=FS_SMALL)
    for bar, g in zip(cont.patches, groups):
        bar.set_hatch("////" if g[0] == "Wiring" else None)
        bar.set_facecolor(FILL_RAIL)
    ax.invert_yaxis()
    ax.set_xlim(0.0, 80.0)
    ax.set_xticks([0, 20, 40, 60, 80])
    ax.set_xlabel("Mass, g")
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0)
    close_to(sum(vals), num(v["m-avionics"]), 0.06, "the bars add up to the printed mass of the avionics and wiring")
    save_figure(fig, "p73-buildup")


# The runs on the top view. A run inside the fuselage is drawn along the fuselage at a small
# distance from the centerline (m, positive toward the right wing), so that runs that share a
# stretch lie side by side. A run into the wing leaves the side of the flight controller.
LANE = {"R2": 0.0, "R3": 0.0, "R4": 0.008, "R8": -0.008, "R5": 0.020, "R11": 0.004, "R12": -0.004, "R7": -0.020}
WING_RUN = {"R9": (0.400, 0.100), "R6": (0.378, 0.080), "R10": (0.400, 0.100)}   # where it leaves, where it turns (m)


def _casing(ax, p0, p1, lw, x_max, zorder):
    """A white strip under one straight stretch of a run, forward of x_max, so that the run
    also shows on the dark boxes of the battery supply."""
    hw = pt(ax, 0.5 * lw + 1.3)
    x0, x1 = sorted((p0[0], p1[0])); y0, y1 = sorted((p0[1], p1[1]))
    x1 = min(x1, x_max)
    if x1 > x0:
        ax.add_patch(Rectangle((x0, y0 - hw), x1 - x0, y1 - y0 + 2 * hw, fc="white", ec="none", zorder=zorder))


def routing():
    """The runs of the schedule on the top view of the example, each in the line style of its
    supply, with the legs of run R9, the connections undone at each assembly and the two centers
    of gravity."""
    v = _printed()
    cut = -0.190
    s = 1.0                                       # screen ordinate = +y: seen from above, the right wing is at the top
    fig, ax = canvas(W_VIEW, xlim=XLIM, ylim=(-0.415, 0.760))
    rf = GEO["d_f"] / 2.0
    top_outline(ax, PROP["D_prop"], cut, s)
    shown = ["Motor", "Battery", "Speed controller", "Power module", "Flight controller", "Receiver", "GPS unit",
             "Airspeed sensor", "Pitot probe", "Right aileron servo", "Elevator servo", "Rudder servo"]
    for name in shown:
        draw_box(ax, item(name), view="top", s=s, fc=supply_fill(item(name).get("supply")), zorder=5.0)
    xy = lambda n: (item(n)["pos"][0], s * item(n)["pos"][1])          # noqa: E731
    half = lambda n: 0.5 * item(n)["size"][1] / 1000.0                 # noqa: E731
    paths = {}
    for name, a, b, supply, *_ in RUNS:
        (xa, ya), (xb, yb) = xy(a), xy(b)
        if name == "R1":
            continue                              # the battery cable goes down to the power module: a point in this view
        if name in WING_RUN:
            x0, yt = WING_RUN[name]
            sg = 1.0 if yb > 0 else -1.0
            P = [(x0, sg * half(a)), (x0, sg * yt), (xb, sg * yt), (xb, yb if sg > 0 else cut)]
        else:
            y = LANE[name]
            P = [(xa, y), (xb, y)]
            if abs(yb - y) > half(b) - 0.002:     # the lane misses the item: a short leg to its edge or its center
                P.append((xb, yb - math.copysign(half(b), yb - y) if abs(yb) < 1e-9 else yb))
        paths[name] = (np.array(P), supply)
    x_dark = max(item(n)["pos"][0] + 0.5 * item(n)["size"][0] / 1000.0 for n in X.HOT)
    for name, (P, supply) in paths.items():
        for p0, p1 in zip(P[:-1], P[1:]):
            _casing(ax, p0, p1, SUPPLY[supply]["lw"], x_dark, 6.0)
    for name, (P, supply) in paths.items():
        st = SUPPLY[supply]
        ax.plot(P[:, 0], P[:, 1], color=st["color"], lw=st["lw"], ls=st["ls"], zorder=6.5, solid_capstyle="butt",
                solid_joinstyle="miter")
    # names of the runs: on a vertical leader beside the fuselage, or on the run itself in the wing
    yl = rf + 0.030
    for name, x, up in (("R3", 0.064, True), ("R2", 0.121, True), ("R4", 0.196, True), ("R8", 0.196, False),
                        ("R5", 0.516, True), ("R11", 0.640, True), ("R12", 0.640, False), ("R7", 0.4635, False)):
        vlabel(ax, (x, LANE[name]), name, yl if up else -yl, zorder=7.0, ha="left" if name == "R5" else "center",
               shift=-3.0 if name == "R5" else 0.0)
    for name, yy in (("R6", 0.215), ("R9", 0.300), ("R10", -0.146)):
        text(ax, (paths[name][0][-1][0], yy), name, fs=FS_SMALL, rotation=90, gid="on-line", zorder=8)
    # the connections undone at each assembly: at the wing joint and at the battery
    undone = [r[0] for r in RUNS if r[8]]
    marks = {"R1": xy("Battery")}
    for name in undone:
        if name != "R1":
            P = paths[name][0]
            marks[name] = (P[0][0], math.copysign(rf, P[1][1]))
    for name in undone:
        ax.plot(*marks[name], "s", ms=6.5, mfc="white", mec=INK, mew=1.3, zorder=9)
    # the legs of run R9 and the key, in the open corner behind the wing
    x0, y0, dy = 0.560, 0.715, 0.035
    note = ["Run R9, from the flight controller", "to the right aileron servo:", f"{v['r9-dx']} m along the fuselage",
            f"{v['r9-dy']} m along the wing", f"{v['r9-dz']} m up", f"{v['loop']} m of service loop",
            f"together {v['L-R9']} m"]
    for i, line in enumerate(note):
        text(ax, (x0 + (0.0 if i < 2 else 0.018), y0 - dy * i), line, direction=0, dist=0, fs=FS_SMALL, backing=False)
    yk = y0 - dy * len(note) - 0.025
    for i, (kind, word) in enumerate((("battery", "battery supply"), ("servo", f"servo rail, {v['servo-V']} V"),
                                      ("controller", f"controller rail, {v['ctrl-V']} V"))):
        st = SUPPLY[kind]
        ax.plot([x0, x0 + 0.085], [yk - dy * i] * 2, color=st["color"], lw=st["lw"], ls=st["ls"], zorder=3,
                solid_capstyle="butt")
        text(ax, (x0 + 0.085, yk - dy * i), word, direction=0, dist=5, fs=FS_SMALL, backing=False)
    ym = yk - dy * 3
    ax.plot([x0 + 0.0425], [ym], "s", ms=6.5, mfc="white", mec=INK, mew=1.3, zorder=9)
    text(ax, (x0 + 0.085, ym), "connection undone at each\nassembly (R1 is at the battery)", direction=0, dist=5, fs=FS_SMALL,
         va="top", offset=(0, 7), backing=False)
    # names of the parts that the runs reach in the wing, and of the propeller
    text(ax, (item("Pitot probe")["pos"][0] - 0.05, X.Y_PITOT), "pitot probe and\nairspeed sensor", direction=180, dist=5,
         fs=FS_SMALL, backing=False)
    text(ax, (-0.070, 0.0), "propeller", fs=FS_SMALL, backing=False)
    # the position axis, with the center of gravity of the wiring and of the items
    za = -0.300
    ruler(ax, za, fs=FS_SMALL)
    text(ax, (0.525, za), "Position $x$ from the nose, m", direction=-90, dist=26, fs=FS_LABEL, backing=False)
    for key, word, side_ in (("x-wire", "wiring", 180), ("x-items", "items", 0)):
        x = num(v[key])
        ax.plot([x], [za + 0.013], "v", ms=8, mfc=INK, mec=INK, zorder=6)
        text(ax, (x, za + 0.047), f"center of gravity of\nthe {word}, {v[key]} m", direction=side_, dist=8, fs=FS_SMALL,
             backing=False)
    # the drawing agrees with the schedule
    assert set(paths) | {"R1"} == {r[0] for r in RUNS}, "every run of the schedule is drawn"
    assert undone == ["R1", "R6", "R9", "R10"], "the four connections of the page"
    P9 = paths["R9"][0]
    close_to(abs(P9[2][0] - P9[1][0]), num(v["r9-dx"]), 6e-4, "the leg of R9 along the fuselage")
    close_to(abs(P9[-1][1]), num(v["r9-dy"]), 6e-4, "the leg of R9 along the wing ends at the servo")
    close_to(P9[0][0], item("Flight controller")["pos"][0], 1e-9, "R9 leaves at the position of the flight controller")
    assert num(v["x-wire"]) < num(v["x-items"]), "the wiring is farther forward than the items"
    save_figure(fig, "p73-routing")


def make_all():
    supplies()
    wiring_diagram()
    routing()
    voltage_drop()
    buildup()
    rail_loads()


# ===================================================================== printed values
V_CUT_CELL = 3.0          # V per cell: the cutoff setting of the speed controller of the example (invented)
FAR = 0.10                # m, the extra distance between the battery and the speed controller in the text


def _extra():
    """The area and the mass of a wire from the voltage drop, and the cutoff of the speed controller."""
    p, v = _printed(), {}
    L, I, Vr = num(p["L-R9"]), num(p["I-R9"]), num(fmt_dec(RAIL["servo_V"], 1))
    v["wm-dV"] = fmt_dec(0.03 * Vr, 2)
    v["wm-A"] = fmt_dec(2.0 * WIRE["rho"] * L * I / num(v["wm-dV"]) * 1e6, 3)
    assert 1e6 * awg_area(28) < num(v["wm-A"]) < 1e6 * awg_area(26), "the next standard gauge is 26 AWG"
    v["wm-A-twice"] = fmt_dec(2.0 * num(v["wm-A"]), 3)
    v["wm-far"] = fmt_dec(1000.0 * FAR, 0)
    v["wm-far-g"] = fmt_dec(1000.0 * run_mass(2, 12, FAR), 1)
    # the low-voltage cutoff: the resting voltage of the pack at which full throttle reaches it
    from chapter_6 import example as E6
    v["cut-cell"] = fmt_dec(V_CUT_CELL, 1)
    v["cut-V"] = fmt_dec(V_CUT_CELL * PROP["cells"], 1)
    v["cut-I"] = fmt_dec(E6.operate(0.0, 1.0, num(v["cut-V"]))["I"], 0)
    v["cut-R"] = fmt_dec(E6.PACK["R"], 3)
    v["cut-sag"] = fmt_dec(num(v["cut-I"]) * num(v["cut-R"]), 1)
    v["cut-rest"] = fmt_dec(num(v["cut-V"]) + num(v["cut-sag"]), 1)
    v["cut-rest-cell"] = fmt_dec(num(v["cut-rest"]) / PROP["cells"], 1)
    return v


def values():
    """Every number page 7.3 prints."""
    v = {**_printed(), **_extra()}
    # computed for a check or for a figure, and not printed on the page
    skip = {"d12-exp", "d12", "dens-cu", "I-asp-mA", "I-gps-mA", "servo-margin", "xcg-fwd", "n-short", "n-undone"}
    for k, val in v.items():
        if k not in skip:
            record(TAG, k, val)
    if os.environ.get("TABLES"):
        for r in RUNS:
            k = r[0]
            pa, pb = PORTS[k]
            print(f"| {k} | {r[1]}, {pa} | {r[2]}, {pb} | {SUPPLY_WORD[r[3]]} | {v[f'cores-{k}']} | {v[f'g-{k}']} | {v[f'I-{k}']} | "
                  f"{v[f'L-{k}']} | {v.get(f'sup-{k}', 'wires of the module' if k in ('R1', 'R2') else 'made to length')} | {v.get(f'drop-{k}', '')} | {v[f'm-{k}']} |")
        for g in GAUGE_TABLE:
            print(f"| {g} | {v[f'd-{g}']} | {v[f'A-{g}']} | {v[f'R-{g}']} | {v[f'gm-{g}']} |")
        print({k: val for k, val in v.items() if not k[:2] in ("L-", "g-", "I-R", "m-R", "d-", "A-", "R-") and
               not k.startswith(("cores-", "drop-R", "sup-R", "gm-", "I-R", "m-R"))})

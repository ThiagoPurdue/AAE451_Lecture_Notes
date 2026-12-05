"""Figures and values of 6.2 The motor, the battery, and the speed controller
(notes/chapter-6/motor-and-battery.md).

The pack, the speed controller and the motor as a circuit, the torque of the motor against
rotation speed at three throttle settings, the bench table with the line fitted to it, where
the electrical power of one bench row goes, the efficiency of the motor and its speed
controller against current, the voltage at the speed controller against the battery current,
and the propeller speed check of two windings. The looks of the lines, markers and bars are
the roles of chapter_6/style.py. The motor, the speed controller, the battery pack and the bench
table are invented for these notes (chapter_6/example.py); the propeller coefficients are
published (chapter_6/propdata.py). Nothing here is a given of the course RFP or a value of
an aircraft designed for it.

values() records each printed step. A later step uses the digits printed before it
(scripts/check_chains.py checks this on the page).
"""
from matplotlib.patches import Circle, Rectangle

from chapter_6.style import *
from chapter_6 import propdata as PD
from chapter_6 import example as E
from chapter_6.example import B, N, num, EX, MOTOR, ESC, PACK, BENCH, HELD_OUT, SHOWN_ROW, KT, R, I0, V_NOM, V_FULL
from chapter_2.example import v_liftoff
from chapter_3.example import SIZ
from chapter_5.example import N as N5
import json as _json

C3V = _json.loads((SCRIPTS / "chapter_3" / "values.json").read_text())["takeoff-weight"]     # as page 3.3 prints them

TAG = "p62"
THROTTLES = (1.0, 0.75, 0.5)           # the throttle settings of the torque figure
THR_LOW = 0.75                         # the part-throttle setting of the efficiency figure
RPM = 60.0 / (2.0 * math.pi)           # rad/s to rpm
UNPRINTED = {"D", "I-stall", "V-low", "q-mean"}       # computed here, not printed on the page
_CACHE = {}


def _printed():
    """The printed chain of the page."""
    if "v" not in _CACHE:
        _CACHE["v"] = _chain()
    return dict(_CACHE["v"])


def _chain():
    v = {k: B[k] for k in ("W0", "S", "rho", "D-in", "D", "V-nom", "V-full", "cells", "capacity", "Kv", "I0", "Rw",
                           "I-max", "P-max", "Kt", "R", "Kv-fit", "I-0", "Voc-0", "V-cell-0", "E-pack", "e-B", "m-pack",
                           "R-pack")}
    # ---- what the design point asks for
    v["WP"] = fmt_dec(SIZ["WP"], 4)
    v["P-req"] = fmt_dec(N("W0") / num(v["WP"]), 0)
    v["eta-m"] = fmt_dec(EX["eta_motor"], 2)
    v["PB-req"] = fmt_dec(num(v["P-req"]) / num(v["eta-m"]), 0)
    v["V-cell"] = fmt_dec(PACK["V_cell"], 1)
    v["V-cell-full"] = fmt_dec(PACK["V_cell_full"], 1)
    close_to(PACK["cells"] * num(v["V-cell"]), N("V-nom"), 1e-9, "cells times the nominal cell voltage")
    close_to(PACK["cells"] * num(v["V-cell-full"]), N("V-full"), 1e-9, "cells times the full cell voltage")
    v["I-req"] = fmt_dec(num(v["PB-req"]) / N("V-nom"), 1)
    # ---- the thrust for the takeoff, as a mean over the ground roll
    VTO = v_liftoff(EX)
    v["V-s"] = fmt_dec(EX["V_s"], 0)
    v["k-TO"] = fmt_dec(EX["k_TO"], 1)
    v["V-TO"] = fmt_dec(VTO, 1)
    v["s-TO"] = fmt_dec(EX["s_TO"], 0)
    v["g"] = fmt_dec(EX["g"], 2)
    v["mu"] = fmt_dec(EX["mu"], 2)
    v["CLG"] = fmt_dec(EX["CLG"], 1)
    v["CD0"] = fmt(N5("CD0"), 3)
    v["K"] = fmt(N5("K"), 3)
    v["CDG"] = fmt_dec(num(v["CD0"]) + num(v["K"]) * num(v["CLG"]) ** 2, 4)
    v["T-acc"] = fmt_dec(N("W0") * num(v["V-TO"]) ** 2 / (2.0 * num(v["g"]) * num(v["s-TO"])), 2)
    v["q-mean"] = fmt_dec(0.5 * N("rho") * num(v["V-TO"]) ** 2 / 2.0, 1)
    v["qS-mean"] = fmt_dec(num(v["q-mean"]) * N("S"), 2)
    v["L-mean"] = fmt_dec(num(v["CLG"]) * num(v["qS-mean"]), 2)
    v["D-mean"] = fmt_dec(num(v["CDG"]) * num(v["qS-mean"]), 3)
    v["F-mean"] = fmt_dec(num(v["mu"]) * (N("W0") - num(v["L-mean"])), 3)
    v["T-mean-req"] = fmt_dec(num(v["T-acc"]) + num(v["D-mean"]) + num(v["F-mean"]), 2)
    v["TW-req"] = fmt_dec(num(v["T-mean-req"]) / N("W0"), 2)
    # ---- the specification page of the motor
    v["Kv-alt"] = str(MOTOR["Kv_alt"])
    v["V-I0"] = str(MOTOR["V_I0"])
    v["mass-g"] = fmt_dec(1000.0 * MOTOR["mass"], 0)
    v["Kt-spec"] = fmt(60.0 / (2.0 * math.pi * MOTOR["Kv"]), 4)
    # ---- the bench table
    for i, (name, V, I, rpm, g_) in enumerate(BENCH):
        v[f"b{i}-prop"] = name.replace("APC ", "").replace("x", " × ").rstrip("E")   # the page leaves the maker's E out
        v[f"b{i}-V"] = fmt_dec(V, 1)
        v[f"b{i}-I"] = fmt_dec(I, 1)
        v[f"b{i}-W"] = fmt_dec(V * I, 0)
        v[f"b{i}-rpm"] = fmt_dec(rpm, 0)
        v[f"b{i}-g"] = fmt_dec(g_, 0)
        v[f"b{i}-gW"] = fmt_dec(g_ / num(v[f"b{i}-W"]), 2)
    v["rpm-drop"] = fmt_dec(BENCH[0][3] - BENCH[-1][3], 0)
    v["n-rows"] = str(len(BENCH))
    v["n-fit"] = str(E.FIT_ROWS)
    v["fit-rms"] = fmt_dec(E.FIT_RMS, 2)
    v["fit-max"] = fmt_dec(E.FIT_MAX, 2)
    assert E.FIT_RMS <= E.FIT_MAX
    v["Kv-drop"] = fmt_dec(100.0 * abs(1.0 - N("Kv-fit") / MOTOR["Kv"]), 1)
    v["Kv-check"] = fmt_dec(max(MOTOR["Kv"], N("Kv-fit")), 0)
    assert num(v["Kv-check"]) == round(E.KV_CHECK), "the speed check takes the higher of the two speed constants"
    close_to(60.0 / (2.0 * math.pi * N("Kt")), N("Kv-fit"), 0.5, "the fitted speed constant from the printed torque constant")
    v["R-ratio"] = fmt_dec(N("R") / N("Rw"), 1)
    # the row held out of the fit: predicted against measured rotation speed
    _, Vh, Ih, rpmh, gh = BENCH[HELD_OUT]
    v["h-drop"] = fmt_dec(Ih * N("R"), 2)
    v["h-back"] = fmt_dec(Vh - num(v["h-drop"]), 2)
    v["h-omega"] = fmt_dec(num(v["h-back"]) / N("Kt"), 1)
    v["h-rpm"] = fmt_dec(num(v["h-omega"]) * RPM, 0)
    v["h-rpm-meas"] = fmt_dec(rpmh, 0)
    v["h-err"] = fmt_dec(100.0 * (num(v["h-rpm"]) / rpmh - 1.0), 1)
    # the same row the other way: the current of the model at the measured rotation speed
    v["h-omega-meas"] = fmt_dec(rpmh / RPM, 1)
    v["h-back-meas"] = fmt_dec(N("Kt") * num(v["h-omega-meas"]), 2)
    v["h-I-model"] = fmt_dec((Vh - num(v["h-back-meas"])) / N("R"), 1)
    v["h-I-err"] = fmt_dec(100.0 * (num(v["h-I-model"]) / Ih - 1.0), 1)
    v["h-rpm-spec"] = fmt_dec((Vh - Ih * N("Rw")) * MOTOR["Kv"], 0)
    v["h-err-spec"] = fmt_dec(100.0 * (num(v["h-rpm-spec"]) / rpmh - 1.0), 0)
    # the ends of the fitted line at the nominal voltage
    v["I-stall"] = fmt_dec(N("V-nom") / N("R"), 0)
    v["rpm-noload-fit"] = fmt_dec(round(N("V-nom") / N("Kt") * RPM, -1), 0)
    v["rpm-noload-spec"] = fmt_dec(MOTOR["Kv"] * N("V-nom"), 0)
    # the motor lines: the slope, the no-load ends and the torque at the rated current (figure and alt text)
    v["slope-Q"] = fmt_dec(N("Kt") ** 2 / N("R") * 1000.0 / RPM, 2)
    v["slope-I"] = fmt_dec(N("Kt") / N("R") * 1000.0 / RPM, 0)
    for key, thr in zip(("full", "75", "50"), THROTTLES):
        v[f"rpm0-{key}"] = fmt_dec(round((thr * N("V-nom") - N("I0") * N("R")) / N("Kt") * RPM, -2), 0)
    v["Q-at-max"] = fmt_dec(N("Kt") * (MOTOR["I_max"] - N("I0")), 2)
    gap = lambda I: (N("V-nom") - I * N("Rw")) * MOTOR["Kv"] - (N("V-nom") - I * N("R")) / N("Kt") * RPM      # noqa: E731
    v["gap-0"] = fmt_dec(round(gap(0.0), -1), 0)
    v["gap-60"] = fmt_dec(round(gap(60.0), -1), 0)
    v["acc-share"] = fmt_dec(100.0 * num(v["T-acc"]) / num(v["T-mean-req"]), 0)
    # ---- where the power of one bench row goes, and the coefficients it gives
    name, Vs, Is, rpms, gs = BENCH[SHOWN_ROW]
    k = f"b{SHOWN_ROW}"
    v["s-prop"] = v[f"{k}-prop"]
    v["s-omega"] = fmt_dec(rpms / RPM, 1)
    v["s-n"] = fmt_dec(rpms / 60.0, 1)
    v["s-PB"] = fmt_dec(Vs * Is, 1)
    v["s-loss-R"] = fmt_dec(Is ** 2 * N("R"), 1)
    v["s-loss-0"] = fmt_dec(N("I0") * N("Kt") * num(v["s-omega"]), 1)
    v["s-P"] = fmt_dec(num(v["s-PB"]) - num(v["s-loss-R"]) - num(v["s-loss-0"]), 1)
    close_to(N("Kt") * num(v["s-omega"]) * (Is - N("I0")), num(v["s-P"]), 0.6, "shaft power two ways")
    v["s-eta"] = fmt_dec(num(v["s-P"]) / num(v["s-PB"]), 3)
    for key in ("P", "loss-R", "loss-0"):
        v[f"s-{key}-pct"] = fmt_dec(100.0 * num(v[f"s-{key}"]) / num(v["s-PB"]), 1)
    close_to(sum(num(v[f"s-{key}-pct"]) for key in ("P", "loss-R", "loss-0")), 100.0, 0.11, "the three shares add up to 100%")
    v["s-kg"] = fmt_dec(gs / 1000.0, 3)
    v["s-T"] = fmt_dec(gs / 1000.0 * num(v["g"]), 2)
    d = PD.DIAMETER[name] * E.INCH
    assert abs(d - N("D")) < 1e-9, "the shown row has the diameter of the propeller of the example"
    v["D4"] = fmt(N("D") ** 4, 4)
    v["D5"] = fmt(N("D") ** 5, 4)
    v["s-CT"] = fmt_dec(num(v["s-T"]) / (N("rho") * num(v["s-n"]) ** 2 * num(v["D4"])), 4)
    v["s-CP"] = fmt_dec(num(v["s-P"]) / (N("rho") * num(v["s-n"]) ** 3 * num(v["D5"])), 4)
    _, ct0, cp0, _ = PD.STATIC[name]
    v["s-CT-pub"] = fmt_dec(ct0, 4)
    v["s-CP-pub"] = fmt_dec(cp0, 4)
    v["s-CT-err"] = fmt_dec(100.0 * abs(num(v["s-CT"]) / ct0 - 1.0), 1)
    v["s-CP-err"] = fmt_dec(100.0 * abs(num(v["s-CP"]) / cp0 - 1.0), 1)
    # ---- the efficiency of the motor and its speed controller
    v["I-best"] = fmt_dec(math.sqrt(N("I0") * N("V-nom") / N("R")), 1)
    v["eta-best"] = fmt_dec(_eta_m(num(v["I-best"]), 1.0), 2)
    v["thr-low"] = fmt_dec(THR_LOW, 2)
    v["V-low"] = fmt_dec(THR_LOW * N("V-nom"), 2)
    v["I-best-low"] = fmt_dec(math.sqrt(N("I0") * num(v["V-low"]) / N("R")), 1)
    v["eta-best-low"] = fmt_dec(_eta_m(num(v["I-best-low"]), THR_LOW), 2)
    v["eta-at-max"] = fmt_dec(_eta_m(MOTOR["I_max"], 1.0), 2)
    v["eta-at-4"] = fmt_dec(_eta_m(4.0, 1.0), 2)
    v["eta-low-at-max"] = fmt_dec(_eta_m(MOTOR["I_max"], THR_LOW), 2)
    # ---- the battery pack
    close_to(N("V-nom") * N("capacity"), num(v["E-pack"]), 0.006, "the energy of the pack")
    close_to(num(v["E-pack"]) / SIZ["e_B"], num(v["m-pack"]), 0.0006, "the mass of the pack")
    v["E3-store"] = C3V["E-B"]
    v["m3-pack"] = C3V["m-B"]
    v["Ah3"] = C3V["pack-C"]
    v["C-max"] = str(PACK["C_max"])
    v["I-pack-max"] = fmt_dec(PACK["C_max"] * N("capacity"), 0)
    v["C-req"] = fmt_dec(num(v["I-req"]) / N("capacity"), 1)
    v["sag"] = fmt_dec(num(v["I-req"]) * num(v["R-pack"]), 2)
    v["V-full-load"] = fmt_dec(N("V-full") - num(v["sag"]), 2)
    v["V-nom-load"] = fmt_dec(N("V-nom") - num(v["sag"]), 2)
    # the pack that gives 14.8 V at the speed controller at the static current of page 6.3
    v["sag-0"] = fmt_dec(N("I-0") * num(v["R-pack"]), 2)
    v["I-bench-low"] = fmt_dec(min(r[2] for r in E.BENCH), 1)
    v["I-bench-high"] = fmt_dec(max(r[2] for r in E.BENCH), 1)
    v["rpm-bench-low"] = fmt_dec(min(r[3] for r in E.BENCH), 0)
    v["rpm-bench-high"] = fmt_dec(max(r[3] for r in E.BENCH), 0)
    close_to(N("V-nom") + num(v["sag-0"]), N("Voc-0"), 1e-9, "open-circuit voltage = voltage at the speed controller + I R")
    v["V-cell-full"] = fmt_dec(PACK["V_cell_full"], 1)
    # ---- the speed controller
    v["esc-margin"] = fmt_dec(ESC["margin"], 1)
    v["I-esc-req"] = fmt_dec(ESC["margin"] * num(v["I-req"]), 1)
    v["I-esc"] = str(ESC["I_max"])
    # ---- the propeller speed check
    v["speed-rule"] = fmt_dec(E.SPEED_RULE, 0)
    v["rpm-limit"] = fmt_dec(E.SPEED_RULE / N("D-in"), 0)
    for key, kv in (("", num(v["Kv-check"])), ("-alt", MOTOR["Kv_alt"])):
        v[f"rpm-nom{key}"] = fmt_dec(kv * N("V-nom"), 0)
        v[f"rpm-full{key}"] = fmt_dec(kv * N("V-full"), 0)
    v["full-over-nom"] = fmt_dec(100.0 * (N("V-full") / N("V-nom") - 1.0), 1)
    assert num(v["rpm-full"]) < num(v["rpm-limit"]) < num(v["rpm-full-alt"]) and num(v["rpm-nom-alt"]) < num(v["rpm-limit"])
    return v


def _eta_m(I, thr):
    """Efficiency of the motor and its speed controller at motor current I and a throttle setting."""
    V = thr * V_NOM
    return (1.0 - I0 / I) * (1.0 - I * R / V)


# ============================================================================== figures
def _resistor(ax, x, y0, y1, n=5, amp=0.11):
    """A resistor drawn down a vertical wire at x, from y0 down to y1."""
    ys = np.linspace(y0, y1, 2 * n + 1)
    xs = x + amp * np.array([0.0] + [(-1) ** i for i in range(2 * n - 1)] + [0.0])
    return ax.plot(xs, ys, color=INK, lw=LW_OUTLINE * 0.8, solid_joinstyle="miter", zorder=4)[0]


def _wire_arrow(ax, x, y, wire):
    """The arrowhead of a current, drawn on its vertical wire, pointing down, tip at (x, y)."""
    return rides_on(arrow(ax, (x, y + pt(ax, 12.5)), (x, y), color=INK, lw=LW_OUTLINE * 0.8, head="normal", zorder=5), wire)


def motor_circuit():
    """The pack, the speed controller and the motor as two loops, drawn from the top down: the
    pack with its resistance feeds the speed controller, which applies the share delta_t of the
    pack voltage to the motor; in the motor loop the applied voltage is the back voltage plus
    the voltage lost in the drive resistance. The shaft leaves the motor."""
    fig, ax = canvas(5.0, xlim=(-2.3, 4.3), ylim=(-1.75, 6.6))
    xl, xr, r = 0.0, 1.7, 0.33                             # the two wires and the radius of the motor symbol
    xc = 0.5 * (xl + xr)
    yp, ye1, ye0, ym = 5.7, 3.55, 2.55, 0.35               # the pack, the top and bottom of the speed controller, the motor
    wire = dict(color=INK, lw=LW_OUTLINE * 0.8, zorder=3, solid_capstyle="butt")
    # the pack on the top wire: two cells, the long plate is the positive one, toward the left wire
    for k, xx in enumerate((xc - 0.24, xc - 0.08, xc + 0.08, xc + 0.24)):
        half, lw = (0.22, LW_OUTLINE * 0.8) if k % 2 == 0 else (0.12, LW_OUTLINE * 1.6)
        ax.plot([xx, xx], [yp - half, yp + half], color=INK, lw=lw, zorder=4, solid_capstyle="butt")
    ax.plot([xl, xc - 0.24], [yp, yp], **wire)
    ax.plot([xc + 0.24, xr], [yp, yp], **wire)
    ax.text(xc - 0.40, yp + 0.24, "+", ha="center", va="center", fontsize=FS_LABEL, color=INK, zorder=6)
    text(ax, (xc, yp + 0.22), "pack", direction=90, dist=6, fs=FS_NOTE)
    # the pack loop: its resistance and its current on the left wire, into the speed controller
    yq0, yq1 = 5.15, 4.55
    ax.plot([xl, xl], [yp, yq0], **wire)
    _resistor(ax, xl, yq0, yq1)
    left_top = ax.plot([xl, xl], [yq1, ye1], **wire)[0]
    ax.plot([xr, xr], [yp, ye1], **wire)
    _wire_arrow(ax, xl, 3.82, left_top)
    box(ax, (xc, 0.5 * (ye0 + ye1)), "speed controller:\nthrottle setting $\\delta_t$", w=xr - xl + 0.75, h=ye1 - ye0,
        fs=FS_NOTE, fill=HIGHLIGHT, keep_breaks=True)
    # the motor loop: its current and the drive resistance on the left wire, the back voltage below
    yr0, yr1 = 1.75, 1.15
    left_bot = ax.plot([xl, xl], [ye0, yr0], **wire)[0]
    _resistor(ax, xl, yr0, yr1)
    ax.plot([xl, xl], [yr1, ym], **wire)
    ax.plot([xr, xr], [ye0, ym], **wire)
    ax.plot([xl, xc - r], [ym, ym], **wire)
    ax.plot([xc + r, xr], [ym, ym], **wire)
    motor = ax.add_patch(opaque(Circle((xc, ym), r, fc="white", ec=INK, lw=LW_OUTLINE, zorder=4)))
    ax.text(xc - 0.15, ym, "+", ha="center", va="center", fontsize=FS_LABEL, color=INK, zorder=6)
    ax.text(xc + 0.15, ym, "−", ha="center", va="center", fontsize=FS_LABEL, color=INK, zorder=6)
    _wire_arrow(ax, xl, 2.08, left_bot)
    # the names: on the left of the left wire, between the wires, and on the right
    text(ax, (xl - 0.11, 0.5 * (yq0 + yq1)), "pack\nresistance", direction=180, dist=7, fs=FS_NOTE, ha="right")
    text(ax, (xl, 3.92), "battery\ncurrent", direction=180, dist=9, fs=FS_NOTE, ha="right")
    text(ax, (xl, 2.18), "motor\ncurrent, $I$", direction=180, dist=9, fs=FS_NOTE, ha="right")
    text(ax, (xl - 0.11, 0.5 * (yr0 + yr1)), "drive\nresistance, $R$", direction=180, dist=7, fs=FS_NOTE, ha="right")
    ax.text(xl + 0.30, yr0 - 0.02, "+", ha="center", va="center", fontsize=FS_LABEL, color=INK, zorder=6)
    ax.text(xl + 0.30, yr1 + 0.02, "−", ha="center", va="center", fontsize=FS_LABEL, color=INK, zorder=6)
    text(ax, (xl + 0.30, 0.5 * (yr0 + yr1)), "$IR$", fs=FS_NOTE)
    text(ax, (xr, 4.45), "pack\nvoltage, $V_B$", direction=0, dist=9, fs=FS_NOTE, ha="left")
    text(ax, (xr, 1.62), "applied\nvoltage, $V_m$", direction=0, dist=9, fs=FS_NOTE, ha="left")
    text(ax, (xr, ym + 0.05), "back voltage of the\nturning motor, $K_t\\omega$", direction=0, dist=9, fs=FS_NOTE, ha="left")
    # the shaft, attached to the motor, and its torque
    ys0, ys1 = ym - r, ym - r - 0.62
    shaft = ax.plot([xc, xc], [ys0, ys1], color=INK, lw=LW_OUTLINE * 1.6, zorder=3, solid_capstyle="butt")[0]
    moment_arrow(ax, (xc, ys1 - 0.05), 0.27, 160.0, 380.0)
    text(ax, (xc + 0.27, ys1 - 0.05), "shaft torque, $Q_m$", direction=0, dist=8, fs=FS_NOTE, ha="left")
    sx, sy = shaft.get_xdata(), shaft.get_ydata()
    assert abs(sy[0] - (motor.center[1] - motor.radius)) < 1e-9 and abs(sx[0] - motor.center[0]) < 1e-9, \
        "the shaft starts on the edge of the motor, below its center"
    assert yp > yq0 > yq1 > ye1 > ye0 > yr0 > yr1 > ym, "pack, pack resistance, speed controller, drive resistance, motor: top to bottom"
    trim_canvas(fig)
    save_figure(fig, "p62-motor-circuit")


def motor_lines():
    """Torque of the motor of the example against rotation speed at three throttle settings."""
    v = _printed()
    fig, ax = torque_axes("Motor torque, $Q_m$, N·m")
    q_max = KT * (MOTOR["I_max"] - I0)
    ax.axhline(q_max, zorder=3, **line_kw("boundary"))
    text(ax, (150.0, q_max), f"torque at\nthe maximum\ncontinuous\ncurrent, {v['I-max']} A", direction=-90, dist=4,
         fs=FS_NOTE, ha="left", color=STEEL)
    names = {1.0: "full\nthrottle", 0.75: "throttle\n0.75", 0.5: "throttle\n0.5"}
    for thr, key in zip(THROTTLES, ("full", "75", "50")):
        role = THROTTLE_ROLE[thr]
        w = np.linspace(0.0, thr * V_NOM / KT, 400)
        q = E.motor_torque(w, thr)
        m = q >= 0.0
        ax.plot(w[m] * RPM, q[m], zorder=5, **line_kw(role))
        w0 = (thr * V_NOM - I0 * R) / KT                 # zero torque: the no-load speed
        mark(ax, (w0 * RPM, 0.0), "rest", clip_on=False)
        text(ax, (w0 * RPM, 0.0), v[f"rpm0-{key}"], direction=58, dist=9, fs=FS_NOTE, ha="left")
        w_at = w0 - 0.71 * R / KT / KT                   # where the line passes 0.71 N·m
        text(ax, (w_at * RPM, 0.71), names[thr], direction=0, dist=9, fs=FS_NOTE, ha="left", color=text_color(role))
        close_to(float(E.motor_torque(w_at, thr)), 0.71, 1e-9, "the label sits beside its own line")
    # the slope of every line, marked on the line of throttle 0.5 where there is room: 1,000 rpm
    # slower, so much more torque and current
    thr = THROTTLES[2]
    wa = (thr * V_NOM - I0 * R) / KT - 0.40 * R / KT / KT
    qa = float(E.motor_torque(wa, thr))
    ra = wa * RPM
    dq = num(v["slope-Q"])
    ax.plot([ra, ra, ra + 1000.0], [qa, qa - dq, qa - dq], color=INK, lw=LW_THIN, zorder=4)
    text(ax, (ra, qa - 0.5 * dq), f"1,000 rpm slower:\n{v['slope-Q']} N·m and\n{v['slope-I']} A more", direction=180, dist=6,
         fs=FS_NOTE, ha="right")
    close_to(float(E.motor_torque(wa + 1000.0 / RPM, thr)), qa - KT ** 2 / R * 1000.0 / RPM, 1e-9,
             "the far corner of the slope triangle lies on the line")
    slope = (E.motor_torque(900.0, 1.0) - E.motor_torque(800.0, 1.0)) / 100.0
    close_to(slope, -KT ** 2 / R, 1e-12, "the slope of the motor line is -K_t^2/R")
    save_figure(fig, "p62-motor-lines")


def bench_fit():
    """The bench rows of the motor: rotation speed against current, with the fitted line."""
    v = _printed()
    fig, ax = plot_axes(6.5, 4.0, "Current, $I$, A", "Rotation speed, rpm", (0.0, 60.0), (8000.0, 12000.0),
                        [0, 10, 20, 30, 40, 50, 60], [8000, 9000, 10000, 11000, 12000],
                        left=0.125, right=0.975, bottom=0.14, top=0.955)
    axis_break(ax)
    I = np.linspace(0.0, 60.0, 50)
    fit = (V_NOM - I * R) / KT * RPM
    spec = (V_NOM - I * MOTOR["Rw"]) * MOTOR["Kv"]
    ax.plot(I, fit, zorder=4, **line_kw("full"))
    ax.plot(I, spec, zorder=4, color=GRAY, lw=1.3, ls="-")
    place = {0: (-26, -14), 1: (-10, -26), 2: (36, 6), 4: (-26, -18)}
    for i, r in enumerate(BENCH):
        if i == HELD_OUT:
            mark(ax, (r[2], r[3]), "left-out")
        else:
            ax.plot([r[2]], [r[3]], "o", ms=5.5, mfc=INK, mec="white", mew=0.8, zorder=7)
        if i == HELD_OUT:
            callout(ax, (r[2], r[3]), v[f"b{i}-prop"] + ":\nleft out of the fit", at=(34.0, 8650.0), ha="right", fs=FS_NOTE,
                    gap=7.0)
        else:
            text(ax, (r[2], r[3]), v[f"b{i}-prop"], offset=place[i], fs=FS_NOTE)
    label_curve(ax, I, spec, 40.0, "specification sheet:\n$K_v$ and winding resistance", 0, offset=(60, 26), fs=FS_NOTE,
                color=STEEL)
    label_curve(ax, I, fit, 55.0, "fitted line", "full", offset=(0, 26), fs=FS_NOTE)
    close_to(float(fit[0]), num(v["rpm-noload-fit"]), 6.0, "the no-load end of the fitted line")
    h = BENCH[HELD_OUT]
    pred = (V_NOM - h[2] * R) / KT * RPM
    assert abs(pred / h[3] - 1.0) < 0.015, "the fitted line passes within 1.5% of the row left out"
    rows = [r for i, r in enumerate(BENCH) if i != HELD_OUT]
    assert all(abs((V_NOM - r[2] * R) / KT * RPM / r[3] - 1.0) < 0.005 for r in rows), "the line fits its rows within 0.5%"
    save_figure(fig, "p62-bench-fit")


def power_split():
    """Where the battery power of one bench row goes: one bar, three parts, the total as a dimension."""
    v = _printed()
    fig, ax = canvas(6.2, xlim=(-13.0, 371.0), ylim=(-98.0, 78.0))
    keys = ("s-P", "s-loss-R", "s-loss-0")
    vals = [num(v[k]) for k in keys]
    tot = num(v["s-PB"])
    close_to(sum(vals), tot, 0.11, "the three parts add up to the battery power")
    y0, h = 0.0, 34.0
    x = 0.0
    edges = []
    for val in vals:
        ax.add_patch(opaque(Rectangle((x, y0), val, h, fc=BAR["color"], ec=BAR["edgecolor"], lw=BAR["lw"], zorder=3)))
        edges.append((x, x + val))
        x += val
    close_to(x, tot, 0.11, "the bar ends at the battery power")
    dimension(ax, (0.0, y0 + h), (tot, y0 + h), f"battery power, {v['s-PB']} W", offset=20.0, fs=FS_NOTE)
    a, b = edges[0]
    text(ax, (0.5 * (a + b), y0 + 0.5 * h), f"shaft power, {v['s-P']} W, {v['s-P-pct']}%", fs=FS_NOTE, backing=False)
    a, b = edges[1]
    callout(ax, (0.5 * (a + b), y0), f"heat in the drive resistance, $I^{{2}}R$:\n{v['s-loss-R']} W, {v['s-loss-R-pct']}%",
            at=(0.5 * (a + b) - 18.0, y0 - 40.0), ha="right", fs=FS_NOTE, gap=1.0)
    a, b = edges[2]
    callout(ax, (0.5 * (a + b), y0), f"no-load loss, $I_0 K_t\\omega$:\n{v['s-loss-0']} W, {v['s-loss-0-pct']}%",
            at=(0.5 * (a + b) - 8.0, y0 - 78.0), ha="right", fs=FS_NOTE, gap=1.0)
    trim_canvas(fig)
    save_figure(fig, "p62-power-split")


def motor_efficiency():
    """Efficiency of the motor and its speed controller against current at two throttle settings."""
    v = _printed()
    fig, ax = plot_axes(6.5, 4.0, "Motor current, $I$, A", "Efficiency of motor and speed controller, $\\eta_m$",
                        (0.0, 60.0), (0.0, 1.0), [0, 10, 20, 30, 40, 50, 60], [0.0, 0.2, 0.4, 0.6, 0.8, 1.0], yfmt="%.1f",
                        left=0.105, right=0.975, bottom=0.14, top=0.955)
    I = np.linspace(I0, 60.0, 600)
    ax.plot([MOTOR["I_max"]] * 2, [0.0, 0.62], zorder=3, **line_kw("boundary"))
    text(ax, (MOTOR["I_max"], 0.30), f"maximum\ncontinuous\ncurrent, {v['I-max']} A", direction=180, dist=6, fs=FS_NOTE,
         ha="right", color=STEEL)
    for thr, key, off in ((1.0, "", (70, 30)), (THR_LOW, "-low", (62, -56))):
        role = THROTTLE_ROLE[thr]
        e = _eta_m(I, thr)
        ax.plot(I, e, zorder=5, **line_kw(role))
        ib = num(v[f"I-best{key}"])
        ax.plot([ib], [_eta_m(ib, thr)], "+", ms=11, mew=1.6, color=INK, zorder=7)
        name = "full throttle" if thr == 1.0 else f"throttle {v['thr-low']}"
        text(ax, (ib, _eta_m(ib, thr)), f"{name}:\npeak {v[f'eta-best{key}']} at {v[f'I-best{key}']} A", offset=off,
             fs=FS_NOTE, color=text_color(role))
        j = int(np.argmax(e))
        close_to(float(I[j]), ib, 0.15, "the printed current of the best efficiency")
    for cur, key, at, ha in ((MOTOR["I_max"], "eta-at-max", (54.5, 0.93), "center"), (4.0, "eta-at-4", (9.5, 0.50), "left")):
        ax.plot([cur], [_eta_m(cur, 1.0)], "+", ms=11, mew=1.6, color=INK, zorder=7)
        callout(ax, (cur, _eta_m(cur, 1.0)), f"{v[key]} at {fmt_dec(cur, 0)} A", at=at, ha=ha, fs=FS_NOTE, gap=7.0)
        close_to(_eta_m(cur, 1.0), num(v[key]), 0.006, "the printed efficiency at this current")
    assert np.all(_eta_m(I[I > 3.0], THR_LOW) < _eta_m(I[I > 3.0], 1.0)), "at part throttle the whole curve is lower"
    save_figure(fig, "p62-motor-efficiency")


def pack_voltage():
    """Voltage at the speed controller against battery current for a full pack and for a pack at
    its nominal voltage, with the two points the page computes and the point of the performance
    numbers of the chapter."""
    v = _printed()
    fig, ax = plot_axes(6.5, 3.9, "Battery current, A", "Voltage at the speed controller, $V_B$, V", (0.0, 60.0), (0.0, 18.0),
                        [0, 10, 20, 30, 40, 50, 60], [0, 3, 6, 9, 12, 15, 18], left=0.095, right=0.975, bottom=0.145,
                        top=0.955)
    I = np.linspace(0.0, 60.0, 50)
    for Voc, name, x_at, off in ((V_FULL, f"full pack, {v['V-full']} V with no load", 14.0, (0, 14)),
                                 (V_NOM, f"pack at its nominal voltage, {v['V-nom']} V with no load", 20.0, (0, -15))):
        ax.plot(I, Voc - PACK["R"] * I, zorder=5, **line_kw("full"))
        label_curve(ax, I, Voc - PACK["R"] * I, x_at, name, "full", offset=off, fs=FS_NOTE)
    Ir = num(v["I-req"])
    for key, d, s in (("V-full-load", 60, 1), ("V-nom-load", -60, -1)):
        ax.plot([Ir], [num(v[key])], "+", ms=11, mew=1.6, color=INK, zorder=7)
        text(ax, (Ir, num(v[key])), f"{v[key]} V at {v['I-req']} A", direction=d, dist=11, fs=FS_NOTE, ha="left")
        close_to(num(v[key]), (V_FULL if s > 0 else V_NOM) - PACK["R"] * Ir, 0.006, "the printed voltage lies on its line")
    mark(ax, (N("I-0"), N("V-nom")), "rest")
    text(ax, (N("I-0"), N("V-nom")), f"{v['V-nom']} V at {v['I-0']} A, page 6.3", direction=164, dist=12,
         fs=FS_NOTE, ha="right")
    assert V_NOM - PACK["R"] * N("I-0") < N("V-nom") < V_FULL - PACK["R"] * N("I-0"), \
        "the point of the performance numbers lies between the two lines"
    save_figure(fig, "p62-pack-voltage")


def speed_check():
    """No-load rotation speed of two windings at the nominal and the full pack voltage, against
    the speed limit of the propeller."""
    v = _printed()
    fig, ax = plot_axes(6.5, 3.0, "Rotation speed with no load, rpm", "", (0.0, 15000.0), (3.5, -1.25),
                        [0, 3000, 6000, 9000, 12000, 15000], [0, 1, 2, 3], grid=False,
                        left=0.355, right=0.80, bottom=0.20, top=0.93)
    keys = ("rpm-nom", "rpm-full", "rpm-nom-alt", "rpm-full-alt")
    labels = [f"{v['Kv-check']} rpm/V, nominal pack ({v['V-nom']} V)", f"{v['Kv-check']} rpm/V, full pack ({v['V-full']} V)",
              f"{v['Kv-alt']} rpm/V, nominal pack ({v['V-nom']} V)", f"{v['Kv-alt']} rpm/V, full pack ({v['V-full']} V)"]
    vals = [num(v[k]) for k in keys]
    lim = num(v["rpm-limit"])
    for i, x in enumerate(vals):
        over = x > lim
        ax.barh([i], [x], height=0.6, color=BAR["color"], edgecolor=BAR["edgecolor"], lw=2.6 if over else BAR["lw"], zorder=3)
        text(ax, (15000.0, i), v[keys[i]] + (" rpm,\nover the limit" if over else " rpm"), direction=0, dist=10,
             fs=FS_NOTE, ha="left", backing=False)
    ax.set_yticks(range(4), labels, fontsize=FS_NOTE)
    ax.tick_params(axis="y", length=0)
    ax.xaxis.grid(True, color=GRID, lw=0.6)
    ax.plot([lim, lim], [3.5, -0.55], zorder=4, **line_kw("boundary"))
    text(ax, (lim, -0.55), f"limit of the {v['D-in']} inch\npropeller: {v['rpm-limit']} rpm", direction=90, dist=3, fs=FS_NOTE,
         color=STEEL, ha="right")
    assert sum(x > lim for x in vals) == 1 and vals[-1] > lim, "one of the four cases is over the limit: the other winding on a full pack"
    save_figure(fig, "p62-speed-check")


def make_all():
    motor_circuit()
    motor_lines()
    bench_fit()
    power_split()
    motor_efficiency()
    pack_voltage()
    speed_check()


# ===================================================================== printed values
def values():
    """Every number page 6.2 prints."""
    v = _printed()
    for k, val in v.items():
        if k not in UNPRINTED:
            record(TAG, k, val)
    show = ("P-req", "PB-req", "I-req", "CDG", "T-acc", "q-mean", "qS-mean", "L-mean", "D-mean", "F-mean", "T-mean-req",
            "TW-req", "Kt-spec", "Kt", "R", "Kv-fit", "Kv-drop", "R-ratio", "fit-rms", "h-drop", "h-back", "h-omega",
            "h-rpm", "h-err", "h-rpm-spec", "h-err-spec", "I-stall", "rpm-noload-fit", "rpm-noload-spec")
    print("  ", {k: v[k] for k in show})
    print("  ", {k: v[k] for k in v if k.startswith(("s-", "I-best", "eta-", "E-pack", "m-pack", "C-", "sag", "V-full-l",
                                                     "V-nom-l", "I-esc", "rpm-", "I-pack", "full-over"))})
    print("  ", {k: v[k] for k in v if k.startswith("b")})

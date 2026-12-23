"""Figures and values of 3.3 The takeoff weight (notes/chapter-3/takeoff-weight.md).

The takeoff weight of the invented survey aircraft, its weight budget, the energy of its
battery, its first wing area and power, and what happens to the weight when one assumption
changes. Every number is invented for these notes (chapter_3/example.py); none is a given
of the course RFP or a value of an aircraft designed for it. The battery weight fraction is
the one page 3.2 prints (p32_mission_energy._printed).

values() records each printed step. A later step uses the digits printed before it, so a
reader who redoes the step with the printed numbers gets the printed result
(scripts/check_chains.py checks this on the page).
"""
from chapter_3.style import *
from chapter_3.example import EX, SIZ, PHASES, PHASE_NAMES, rho_B, battery_fraction, takeoff_weight, hist_all
from chapter_3.p32_mission_energy import _printed as _p32

TAG = "p33"
M_THRESHOLD, M_TARGET, M_GUESS = 4.0, 3.5, 3.8     # kg, the invented requirement and the estimate of Chapters 1 and 2
CH2 = dict(W="37.28", S="0.332", P="515", Pel="644")     # what page 2.3 prints for the 3.8 kg estimate
GROUPS = ("empty", "battery", "payload")
CASES = [                                          # (key, row label of the table, change to SIZ, lift-to-drag factor)
    ("base", "None", {}, 1.0),
    ("we-lo", "Empty weight fraction of 0.68", dict(WeW0=SIZ["WeW0_lo"]), 1.0),
    ("we-hi", "Empty weight fraction of 0.76", dict(WeW0=SIZ["WeW0_hi"]), 1.0),
    ("eB", "Specific energy of 130 Wh/kg", dict(e_B=130), 1.0),
    ("LD", "Every lift-to-drag ratio 20% lower", {}, 0.8),
    ("temp", "Cold day, 0.80 of the capacity left", dict(eta_temp=0.80), 1.0),
    ("wu", "Warm-up of 20 takeoffs", dict(N_wu=20), 1.0),
    ("pay", "Payload of 0.80 kg", dict(payload_kg=0.80), 1.0),
]


def _printed():
    """The printed chain of the page: every value as a string, each from the printed digits before it."""
    x, s, v = EX, SIZ, {}
    p32 = _p32()
    g = x["g"]
    v["m-P"] = fmt_dec(s["payload_kg"], 2)
    v["W-P"] = fmt(s["payload_kg"] * g, 4)
    v["WeW0"] = fmt_dec(s["WeW0"], 2)
    v["WBW0"] = p32["WBW0"]
    v["left"] = fmt_dec(1.0 - s["WeW0"] - num(v["WBW0"]), 5)
    v["W0"] = fmt(num(v["W-P"]) / num(v["left"]), 4)
    W0 = num(v["W0"])
    v["m0"] = fmt(W0 / g, 4)
    v["W-e"] = fmt(s["WeW0"] * W0, 4)
    v["W-B"] = fmt(num(v["WBW0"]) * W0, 4)
    # the budget table: newtons to one decimal, kilograms to three, shares in percent
    W = dict(empty=num(v["W-e"]), battery=num(v["W-B"]), payload=num(v["W-P"]))
    share = dict(empty=100.0 * s["WeW0"], battery=100.0 * num(v["WBW0"]))
    share["payload"] = 100.0 - share["empty"] - share["battery"]
    for k in GROUPS:
        v[f"N-{k}"] = fmt_dec(W[k], 1)
        v[f"kg-{k}"] = fmt_dec(W[k] / g, 3)
        v[f"pct-{k}"] = fmt_dec(share[k], 1)
    v["N-total"] = fmt_dec(W0, 1)
    v["kg-total"] = fmt_dec(W0 / g, 3)
    # what one more newton of payload costs
    v["growth"] = fmt(1.0 / num(v["left"]), 3)
    v["growth-100g"] = fmt_dec(0.1 * num(v["growth"]), 3)
    # requirement of Chapter 1 and the estimate the constraint diagram used
    v["m-threshold"] = fmt_dec(M_THRESHOLD, 1); v["m-target"] = fmt_dec(M_TARGET, 1); v["m-guess"] = fmt_dec(M_GUESS, 1)
    v["m-over-target"] = fmt_dec(num(v["m0"]) - M_TARGET, 2)
    v["m-margin"] = fmt_dec(M_THRESHOLD - num(v["m0"]), 2)
    v["W-min"] = "26"; v["W-max"] = "85"          # the range of the data of page 3.1 (checked in values())
    # the energy of the battery, in watt hours
    rb = num(p32["rho_B"])
    v["rho_B"] = p32["rho_B"]
    per_f = W0 * rb / 3600.0                      # Wh for a battery weight fraction of 1, from the printed digits
    for p in PHASES:
        v[f"E-{p}"] = fmt_dec(num(p32[f"f-{p}"]) * per_f, 2)
    v["f-sum"] = p32["f-sum"]
    v["E-flight"] = fmt_dec(sum(num(v[f"E-{p}"]) for p in PHASES), 2)
    v["eta_use"] = p32["eta_use"]; v["eta_temp"] = p32["eta_temp"]
    v["E-B"] = fmt_dec(num(v["E-flight"]) / (s["eta_use"] * s["eta_temp"]), 2)
    v["E-cool"] = fmt_dec(num(v["E-B"]) * s["eta_temp"], 2)
    v["E-lost"] = fmt_dec(num(v["E-B"]) - num(v["E-cool"]), 2)
    v["E-reserve"] = fmt_dec(num(v["E-cool"]) - num(v["E-flight"]), 2)
    v["E-ratio"] = fmt_dec(num(v["E-B"]) / num(v["E-flight"]), 2)
    v["e_B"] = str(s["e_B"])
    v["m-B"] = fmt_dec(num(v["E-B"]) / s["e_B"], 3)
    v["pack-U"] = "14.8"
    v["pack-C"] = fmt_dec(num(v["E-B"]) / 14.8, 2)
    # the first size of the wing and of the motor
    v["WS"] = p32["WS"]; v["WP"] = p32["WP"]
    v["AR"] = fmt_dec(x["AR"], 1)
    v["S"] = fmt_dec(W0 / s["WS"], 3)
    v["b"] = fmt_dec(math.sqrt(x["AR"] * num(v["S"])), 2)
    v["P"] = fmt_dec(W0 / s["WP"], 0)
    v["eta_m"] = p32["eta_m"]
    v["P-el"] = fmt_dec(num(v["P"]) / x["eta_motor"], 0)
    for k, val in CH2.items():
        v[f"ch2-{k}"] = val
    # the empty weight fraction at which the takeoff mass reaches the threshold
    v["W-threshold"] = fmt(M_THRESHOLD * g, 4)
    v["pay-share-crit"] = fmt_dec(num(v["W-P"]) / num(v["W-threshold"]), 4)
    v["WeW0-crit"] = fmt_dec(1.0 - num(v["WBW0"]) - num(v["pay-share-crit"]), 3)
    return v


# The empty weight as a budget with one line for each owner: (key, line, owner, share of the empty mass
# in percent). Invented shares; page 8.6 compares each line with the build-up of the same aircraft.
BUDGET = [
    ("wing", "Wing, spar and mount included", "Structures", 31.0),
    ("tail", "Horizontal and vertical tail", "Stability and control", 3.5),
    ("fuselage", "Fuselage, keel, trays, and hatches", "Structures", 33.0),
    ("gear", "Landing gear", "Structures", 6.0),
    ("propulsion", "Motor, mount excluded, and propeller", "Propulsion", 8.0),
    ("avionics", "Avionics, servos, and speed controller", "Avionics", 8.0),
    ("wiring", "Cables and connectors", "Avionics", 2.0),
    ("hardware", "Screws, glue, and tape", "Manufacturing", 3.5),
    ("reserve", "Reserve", "Weight and balance", 5.0),
]
RATE, RATE_LOW = 30, 10        # 1/h, discharge rate of the pack of Chapter 6, and of a pack with a low rate


def budget():
    """Mass in grams of each line of BUDGET, rounded to the gram, for the printed empty mass."""
    m_e = 1000.0 * num(_printed()["kg-empty"])
    out = {k: float(fmt_dec(0.01 * pct * m_e, 0).replace(",", "")) for k, _, _, pct in BUDGET}
    assert abs(sum(p for *_, p in BUDGET) - 100.0) < 1e-9 and sum(out.values()) == m_e, "the budget adds up"
    return out


def energy_or_current():
    """The smallest pack that delivers the full-throttle current, beside the pack of the mission; each
    step from the printed digits before it."""
    v = _printed()
    w = dict(I=fmt_dec(num(v["P-el"]) / 14.8, 1), rate=str(RATE), rate_low=str(RATE_LOW))
    w["C-min"] = fmt_dec(num(w["I"]) / RATE, 2)
    w["rate-need"] = fmt_dec(num(v["P-el"]) / num(v["E-B"]), 1)
    w["C-low"] = fmt_dec(num(w["I"]) / RATE_LOW, 2)
    w["E-low"] = fmt_dec(num(w["C-low"]) * 14.8, 1)
    w["m-low"] = fmt_dec(num(w["E-low"]) / SIZ["e_B"], 3)
    w["f-low"] = fmt_dec(num(w["m-low"]) / num(v["m0"]), 3)
    w["W0-low"] = fmt_dec(num(v["W-P"]) / (1.0 - SIZ["WeW0"] - num(w["f-low"])), 1)
    w["W0-low-pct"] = fmt_dec(100.0 * (num(w["W0-low"]) / num(v["W0"]) - 1.0), 0)
    assert num(w["C-min"]) < num(v["pack-C"]) < num(w["C-low"]), "energy sizes the first pack, current the second"
    assert RATE_LOW < num(w["rate-need"]) < RATE
    return w


CELLS = (3, 4, 6)              # packs compared in "How many cells"


def cells():
    """Packs of the same stored energy with a different number of cells: voltage, capacity, current at full
    throttle, and heat in the same cables and speed constant relative to four cells."""
    v, w = _printed(), {}
    for n in CELLS:
        U = fmt_dec(3.7 * n, 1)
        w[f"U-{n}"] = U
        w[f"C-{n}"] = fmt_dec(num(v["E-B"]) / num(U), 2)
        w[f"I-{n}"] = fmt_dec(num(v["P-el"]) / num(U), 1)
        w[f"heat-{n}"] = fmt_dec((4.0 / n) ** 2, 2)
        w[f"Kv-{n}"] = fmt_dec(4.0 / n, 2)
    assert w["C-4"] == v["pack-C"] and w["I-4"] == energy_or_current()["I"], "four cells are the pack of the page"
    w["ratio"] = fmt_dec(6.0 / 4.0, 1)
    w["power"] = fmt_dec(num(w["ratio"]) ** 3, 1)
    return w


def _case(change, ld_factor):
    """Battery weight fraction, takeoff mass and battery mass of the example with one change."""
    s = dict(SIZ, **change)
    fb = battery_fraction(s, EX, ld_factor)
    m0 = takeoff_weight(s, EX, ld_factor) / EX["g"]
    return fb, m0, fb * m0


def _cases():
    """The rows of the sensitivity table, as printed."""
    base = _case({}, 1.0)[1]
    out = {}
    for key, _, change, ldf in CASES:
        fb, m0, mb = _case(change, ldf)
        out[key] = dict(fB=fmt_dec(fb, 3), m0=fmt(m0, 3), mB=fmt_dec(mb, 2),
                        d=("0" if key == "base" else f"{100.0 * (m0 / base - 1.0):+.0f}".replace("-", "−")))
    return out


def closure():
    """The weight left for the battery and the payload, and the weight they need, against takeoff weight."""
    v = _printed()
    a, b, WP, W0 = 1.0 - SIZ["WeW0"], num(v["WBW0"]), num(v["W-P"]), num(v["W0"])
    fig, ax = data_axes(6.5, 4.2)
    fig.subplots_adjust(left=0.105, right=0.975, bottom=0.13, top=0.97)
    xs = np.array([0.0, 50.0])
    ax.set_xlim(0.0, 50.0); ax.set_ylim(0.0, 16.0)
    ax.set_xticks([0, 10, 20, 30, 40, 50]); ax.set_yticks([0, 4, 8, 12, 16])
    ax.set_xlabel("Takeoff weight, $W_0$, N")
    ax.set_ylabel("Weight, N")
    ax.plot(xs, a * xs, zorder=4, **line_kw(0))
    ax.plot(xs, b * xs + WP, zorder=4, **line_kw(1))
    y0 = a * W0
    ax.plot([W0, W0], [0.0, y0], color=GRAY, lw=LW_THIN, ls=(0, (4, 3)), zorder=2)
    ax.plot([W0], [y0], "o", ms=7.5, color=INK, zorder=8)
    text(ax, (45.0, a * 45.0), "left after the\nempty weight,\n$W_0 - W_e$", direction=135, dist=12, fs=FS_SMALL,
         color=text_color(0), ha="right", va="bottom")
    text(ax, (11.0, b * 11.0 + WP), "battery plus payload", direction=90, dist=13, fs=FS_SMALL, color=text_color(1))
    text(ax, (W0, y0), f"the weights add up\nat $W_0$ = {v['W0']} N", direction=115, dist=34, fs=FS_SMALL, ha="right")
    text(ax, (43.0, 8.2), "heavier than this,\nweight is left over", fs=FS_SMALL)
    text(ax, (25.5, 2.6), "lighter than this, the battery\nand the payload do not fit", fs=FS_SMALL)
    text(ax, (0.0, WP), f"$W_P$ = {v['W-P']} N", direction=0, dist=6, offset=(0, -9), fs=FS_SMALL, ha="left", va="top")
    close_to(b * W0 + WP, y0, 0.01, "the two lines meet at the printed takeoff weight")
    assert a > b, "the left-over line is the steeper one, so the lines meet once"
    save_figure(fig, "p33-closure")


def weight_budget():
    """The takeoff weight of the example as one bar divided into its three groups."""
    v = _printed()
    fig, ax = data_axes(6.8, 2.5, grid=False)
    fig.subplots_adjust(left=0.035, right=0.965, bottom=0.26, top=0.69)
    left = 0.0
    for k in GROUPS:
        st = GROUP_STYLE[k]
        w = num(v[{"empty": "W-e", "battery": "W-B", "payload": "W-P"}[k]])
        ax.barh([0], [w], left=[left], height=0.6, color="white", edgecolor=st["color"], hatch=st["hatch"], lw=1.5, zorder=3)
        text(ax, (left + 0.5 * w, 0.3), f"{st['name']}\n{v['N-' + k]} N\n{v['pct-' + k]}%", direction=90, dist=5,
             fs=FS_SMALL, color=st["text"], backing=False)
        left += w
    close_to(left, num(v["W0"]), 0.006, "the three groups add up to the takeoff weight")
    ax.set_xlim(0.0, 36.0); ax.set_ylim(-0.34, 0.34)
    ax.set_xticks([0, 5, 10, 15, 20, 25, 30, 35]); ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("Weight, N")
    save_figure(fig, "p33-weight-budget")


def sensitivity():
    """Takeoff mass of the example against the assumed empty weight fraction."""
    v = _printed()
    b, mP = battery_fraction(), SIZ["payload_kg"]
    fig, ax = data_axes(6.5, 4.3)
    fig.subplots_adjust(left=0.10, right=0.975, bottom=0.13, top=0.97)
    f = np.linspace(0.60, 0.80, 200)
    m = mP / (1.0 - f - b)
    ax.set_xlim(0.60, 0.80); ax.set_ylim(0.0, 7.0)
    ax.set_xticks([0.60, 0.65, 0.70, 0.75, 0.80]); ax.set_yticks([0, 1, 2, 3, 4, 5, 6, 7])
    ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f"))
    ax.set_xlabel("Empty weight fraction, $W_e/W_0$")
    ax.set_ylabel("Takeoff mass, kg")
    ax.plot(f, m, zorder=4, **line_kw(0))
    ax.plot([0.60, 0.80], [M_THRESHOLD, M_THRESHOLD], color=GRAY, lw=LW_THIN, ls=(0, (4, 3)), zorder=2)
    text(ax, (0.612, M_THRESHOLD), f"requirement: {v['m-threshold']} kg or less", direction=90, dist=5, fs=FS_SMALL, ha="left")
    c = _cases()
    for key, fr, d, dist in (("we-lo", SIZ["WeW0_lo"], -60, 9), ("base", SIZ["WeW0"], -60, 9), ("we-hi", SIZ["WeW0_hi"], 150, 9)):
        y = mP / (1.0 - fr - b)
        ax.plot([fr], [y], "o", ms=7.5, color=INK if key == "base" else "white", mec=INK, mew=1.6, zorder=8)
        text(ax, (fr, y), f"{c[key]['m0']} kg", direction=d, dist=dist, fs=FS_SMALL)
    fc = num(v["WeW0-crit"])
    close_to(mP / (1.0 - fc - b), M_THRESHOLD, 0.02, "the printed critical fraction gives the threshold mass")
    assert SIZ["WeW0"] < fc < SIZ["WeW0_hi"], "the threshold is crossed between the middle and the high fraction"
    assert all(np.diff(m) > 0), "a higher empty weight fraction gives a heavier aircraft"
    save_figure(fig, "p33-sensitivity")


def make_all():
    closure()
    weight_budget()
    sensitivity()


def values():
    """Every number page 3.3 prints, and checks of the printed chain against the equations at full precision."""
    v = _printed()
    for key, val in v.items():
        record(TAG, key, val)
    g = EX["g"]
    close_to(num(v["W0"]), takeoff_weight(), 0.001, "printed takeoff weight against its equation", rel=True)
    close_to(num(v["W-e"]) + num(v["W-B"]) + num(v["W-P"]), num(v["W0"]), 0.006, "the printed weights add up")
    assert abs(sum(num(v[f"N-{k}"]) for k in GROUPS) - num(v["N-total"])) < 1e-9, "the newton column adds up"
    assert abs(sum(num(v[f"kg-{k}"]) for k in GROUPS) - num(v["kg-total"])) < 1e-9, "the kilogram column adds up"
    assert abs(sum(num(v[f"pct-{k}"]) for k in GROUPS) - 100.0) < 1e-9, "the shares add up to 100"
    assert v["kg-payload"] == fmt_dec(SIZ["payload_kg"], 3)
    close_to(num(v["E-flight"]), num(v["f-sum"]) * num(v["W0"]) * num(v["rho_B"]) / 3600.0, 0.005,
             "the phase energies add up to the flight energy")
    close_to(num(v["E-B"]), num(v["W-B"]) * num(v["rho_B"]) / 3600.0, 0.02, "battery energy from its weight")
    close_to(num(v["E-B"]), num(v["E-flight"]) + num(v["E-lost"]) + num(v["E-reserve"]), 1e-9, "the energy split adds up")
    close_to(num(v["E-cool"]) * SIZ["eta_use"], num(v["E-flight"]), 0.006, "the used share of what is left is the flight energy")
    close_to(num(v["m-B"]), num(v["kg-battery"]), 0.0006, "battery mass from the energy and from the weight")
    close_to(num(v["m0"]), num(v["kg-total"]), 0.0006, "takeoff mass in the text and in the table")
    assert M_TARGET < num(v["m0"]) < M_GUESS < M_THRESHOLD, "between the target and the threshold, below the first estimate"
    close_to(num(v["ch2-W"]), M_GUESS * g, 0.005, "the weight page 2.3 used")
    close_to(num(v["ch2-S"]), num(v["ch2-W"]) / SIZ["WS"], 0.0006, "the wing area page 2.3 prints")
    close_to(num(v["ch2-P"]), num(v["ch2-W"]) / SIZ["WP"], 0.6, "the shaft power page 2.3 prints")
    assert num(v["S"]) < num(v["ch2-S"]) and num(v["P"]) < num(v["ch2-P"])
    assert num(v["b"]) < RFP["span_max_cm"] / 100.0 and num(v["P-el"]) < RFP["power_max_W"]
    # the sensitivity table
    c_pay = _cases()["pay"]["d"]
    ws = [p[0] for p in hist_all()]
    assert v["W-min"] == fmt_dec(min(ws), 0) and v["W-max"] == fmt_dec(max(ws), 0) and min(ws) < num(v["W0"]) < max(ws)
    close_to(num(v["E-ratio"]), 1.0 / (SIZ["eta_use"] * SIZ["eta_temp"]), 0.005, "the energy margin is the two capacity factors")
    assert c_pay == f"+{100.0 * 0.1 / SIZ['payload_kg']:.0f}", "the takeoff mass grows by the same share as the payload"
    c = _cases()
    for key, _, _, _ in CASES:
        for col, val in c[key].items():
            record(TAG, f"case-{key}-{col}", val)
    assert c["base"]["fB"] == fmt_dec(num(v["WBW0"]), 3) and c["base"]["m0"] == fmt(num(v["m0"]), 3)
    assert c["base"]["mB"] == fmt_dec(num(v["kg-battery"]), 2), "the first row of the table is the worked example"
    m = {k: num(c[k]["m0"]) for k in c}
    assert m["we-lo"] < m["base"] < m["we-hi"] and m["we-hi"] > M_THRESHOLD, "the high fraction misses the requirement"
    assert m["we-hi"] == max(m.values()), "the empty weight fraction moves the weight the most"
    for key in ("mtow_max_kg", "span_max_cm", "power_max_W"):
        record(TAG, key, str(RFP[key]))
    # the budget of the empty mass and the battery sized by the current
    for k, g_ in budget().items():
        record(TAG, f"budget-{k}", fmt_dec(g_, 0))
    for k, _, _, pct in BUDGET:
        record(TAG, f"budget-pct-{k}", fmt_dec(pct, 1))
    record(TAG, "budget-total", fmt_dec(sum(budget().values()), 0))
    for k, val in energy_or_current().items():
        record(TAG, f"current-{k}", val)
    for k, val in cells().items():
        record(TAG, f"cells-{k}", val)

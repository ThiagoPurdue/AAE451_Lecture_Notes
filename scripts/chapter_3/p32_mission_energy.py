"""Figures and values of 3.2 The energy of the mission (notes/chapter-3/mission-energy.md).

The battery weight fraction of the invented survey aircraft, phase by phase. Every number
is invented for these notes (chapter_3/example.py, with the speeds, the drag polar, the
efficiencies and the design point of chapter_2/example.py); none is a given of the course
RFP or a value of an aircraft designed for it.

values() records each printed step. A later step uses the digits printed before it, so a
reader who redoes the step with the printed numbers gets the printed result
(scripts/check_chains.py checks this on the page).
"""
from chapter_3.style import *
from chapter_3.example import (EX, SIZ, SPACING, N_TURNS, PHASES, PHASE_NAMES, rho_B, lift_to_drag, distances,
                               fractions, battery_fraction, load_factor, k_of)

TAG = "p32"
PACK = dict(U=14.8, C=3.0, m=0.296)          # an invented pack label: volts, ampere hours, kilograms
ALT = 1.5
PROFILE = [
    ("warm-up\nand takeoff", 1.5, 0.0, 0.5),
    ("climb", 1.1, ALT, 0.45),
    ("cruise out", 1.8, ALT, 0.5),
    ("survey lines\nand turns", 2.2, ALT, 0.5),
    ("return", 1.8, ALT, 0.5),
    ("descent", 1.1, 0.0, 0.55),
    ("landing", 1.0, 0.0, 0.5),
]
CHAIN_NAMES = ["Stored in the pack", "Available on a cool morning", "Used in the mission", "At the motor shaft",
               "Thrust work in cruise"]


def _chain():
    """Energy left at each stage, per 100 Wh stored, as printed (each from the printed value before)."""
    out = ["100"]
    for eta, nd in ((SIZ["eta_temp"], 0), (SIZ["eta_use"], 0), (EX["eta_motor"], 1), (EX["eta_cr"], 0)):
        out.append(fmt_dec(num(out[-1]) * eta, nd))
    return out


def energy_chain():
    """Of 100 Wh stored in the pack, what is left at each stage down to the thrust work in cruise."""
    vals = _chain()
    fig, ax = data_axes(6.5, 3.0, grid=False)
    fig.subplots_adjust(left=0.385, right=0.965, bottom=0.185, top=0.97)
    bars(ax, CHAIN_NAMES, [num(v) for v in vals], styles=[1] * len(vals), value_text=vals, horizontal=True,
         fs=FS_SMALL)
    ax.set_xlim(0.0, 112.0); ax.set_ylim(len(vals) - 0.45, -0.55)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_xlabel("Energy, Wh, of each 100 Wh stored")
    ax.tick_params(axis="y", length=0)
    nums = [num(v) for v in vals]
    assert nums == sorted(nums, reverse=True) and nums[-1] < 50.0, "each stage has less, and less than half arrives"
    save_figure(fig, "p32-energy-chain")


def mission_phases():
    """The mission profile of the survey aircraft with the phases that the estimate charges."""
    L = sum(s[1] for s in PROFILE)
    fig, ax = canvas(7.0, xlim=(-1.0, L + 2.0), ylim=(-1.45, ALT + 0.75))
    ndir = [90, 135, 90, 90, 90, 90, 45, 90]
    xs, ys, ln = mission_profile(ax, PROFILE, ndir, ground=(-0.45, 1.75), axes_names=True, thin=(5, 6), distance_below=46.0)
    assert len(xs) == len(PROFILE) + 1 and ys[0] == 0.0 and ys[-1] == 0.0, "the mission starts and ends on the ground"
    assert list(ys[2:6]) == [ALT] * 4, "cruise out, survey and cruise back are level"
    trim_canvas(fig)
    save_figure(fig, "p32-mission-phases")


def survey_pattern():
    """The survey seen from above, to scale: parallel lines joined by half turns."""
    n, Lline, R = SIZ["n_lines"], float(SIZ["line"]), float(EX["R"])
    width = n * SPACING
    fig, ax = canvas(5.6, xlim=(-230.0, Lline + 120.0), ylim=(-150.0, width + 60.0))
    ax.add_patch(Polygon([(0, 0), (Lline, 0), (Lline, width), (0, width)], closed=True, fc=HIGHLIGHT, ec=GRAY,
                         lw=LW_THIN, zorder=1))
    px, py = [-110.0], [R]
    th = np.linspace(-90.0, 90.0, 40)
    for i in range(n):
        y = R + i * SPACING
        east = i % 2 == 0
        px += [0.0, Lline] if east else [Lline, 0.0]
        py += [y, y]
        if i < n - 1:
            cx = Lline if east else 0.0
            sgn = 1.0 if east else -1.0
            px += list(cx + sgn * R * np.cos(np.radians(th)))
            py += list(y + R + R * np.sin(np.radians(th)))
    px.append(-110.0); py.append(py[-1])
    px, py = np.array(px), np.array(py)
    path = ax.plot(px, py, color=INK, lw=LW_MAIN, zorder=4, solid_joinstyle="round")[0]
    s = np.r_[0.0, np.cumsum(np.hypot(np.diff(px), np.diff(py)))]
    # a motion head at the middle of the first, the second and the last line
    at = []
    for i in (0, 1, n - 1):
        k = 1 + i * (2 + len(th))                      # index of the start of line i in the path
        at.append((s[k] + 0.5 * Lline) / s[-1])
        assert abs(py[k] - (R + i * SPACING)) < 1e-9 and abs(py[k + 1] - py[k]) < 1e-9, "the head sits on line i"
    motion_heads(ax, px, py, at=at, line=path)
    dimension(ax, (0.0, 0.0), (Lline, 0.0), f"{SIZ['line']} m", offset=-70.0)
    text(ax, (-110.0, R), "in", direction=180, dist=4, fs=FS_SMALL)
    text(ax, (-110.0, py[-1]), "out", direction=180, dist=4, fs=FS_SMALL)
    text(ax, (0.5 * Lline, width), f"{n} lines {SPACING} m apart, {N_TURNS} half turns of radius {EX['R']} m", direction=90, dist=8,
         fs=FS_SMALL)
    close_to(n * Lline * SPACING, 600000.0, 1e-9, "the field of the example is 60 ha")
    assert SPACING == 2 * EX["R"], "a half turn joins two neighboring lines"
    trim_canvas(fig)
    save_figure(fig, "p32-survey-pattern")


def _printed():
    """The printed chain of the page: every value as a string, each from the printed digits before it."""
    x, s, v = EX, SIZ, {}
    g = x["g"]
    v["pack-U"] = fmt_dec(PACK["U"], 1); v["pack-C"] = fmt_dec(PACK["C"], 1); v["pack-m"] = fmt_dec(PACK["m"], 3)
    v["pack-E"] = fmt(PACK["U"] * PACK["C"], 3)
    v["pack-e"] = fmt(num(v["pack-E"]) / PACK["m"], 3)
    v["e_B"] = str(s["e_B"])
    v["e_B-J"] = fmt(s["e_B"] * 3600.0, 6)
    v["rho_B"] = fmt(num(v["e_B-J"]) / g, 5)
    rb = num(v["rho_B"])
    v["eta_use"] = fmt_dec(s["eta_use"], 2); v["eta_temp"] = fmt_dec(s["eta_temp"], 2)
    v["eta_m"] = fmt_dec(x["eta_motor"], 2)
    for key, val in zip(("chain-temp", "chain-use", "chain-shaft", "chain-thrust"), _chain()[1:]):
        v[key] = val
    # the mission
    v["h"] = str(s["h"]); v["d-transit"] = fmt(s["d_transit"], 4); v["n-lines"] = str(s["n_lines"])
    v["line"] = str(s["line"]); v["spacing"] = str(SPACING); v["n-turns"] = str(N_TURNS); v["R"] = str(x["R"])
    v["area-m2"] = fmt(s["n_lines"] * s["line"] * SPACING, 6)
    v["area-ha"] = fmt_dec(s["n_lines"] * s["line"] * SPACING / 1e4, 0)
    v["d-cruise"] = fmt(2 * s["d_transit"], 4)
    v["d-survey"] = fmt(s["n_lines"] * s["line"], 4)
    v["d-turn"] = fmt(N_TURNS * math.pi * x["R"], 4)
    V_to = x["k_TO"] * x["V_s"]
    v["V-cr"] = str(x["V_cr"]); v["V-sv"] = str(x["V_turn"]); v["V-cl"] = fmt_dec(V_to, 1)
    v["gamma"] = str(x["gamma"]); v["s_TO"] = str(x["s_TO"]); v["N_wu"] = str(s["N_wu"])
    v["WS"] = fmt_dec(s["WS"], 1); v["WP"] = fmt_dec(s["WP"], 4)
    v["CD0"] = fmt_dec(x["CD0"], 3); v["k"] = fmt(k_of(x), 4)
    v["n"] = fmt(load_factor(x), 4)
    v["eta-cr"] = fmt_dec(x["eta_cr"], 2); v["eta-sv"] = fmt_dec(s["eta_survey"], 2)
    v["eta-tu"] = fmt_dec(x["eta_tu"], 2); v["eta-cl"] = fmt_dec(x["eta_cl"], 2)
    # the lift-to-drag ratio of each flight condition
    k, cd0, WS = num(v["k"]), x["CD0"], s["WS"]
    cosg, sing = math.cos(math.radians(x["gamma"])), math.sin(math.radians(x["gamma"]))
    for tag, V, mult in (("cr", x["V_cr"], 1.0), ("sv", x["V_turn"], 1.0), ("tu", x["V_turn"], num(v["n"])),
                         ("cl", V_to, cosg)):
        q = num(v.setdefault(f"q-{tag}", fmt(0.5 * x["rho"] * V ** 2, 4)))
        cl = num(v.setdefault(f"CL-{tag}", fmt(mult * WS / q, 4)))
        cd = num(v.setdefault(f"CD-{tag}", fmt(cd0 + k * cl ** 2, 4)))
        v[f"LD-{tag}"] = fmt(cl / cd, 4)
    v["rho"] = fmt_dec(x["rho"], 3)
    v["V-LDmax"] = fmt(math.sqrt(2.0 * s["WS"] / x["rho"] * math.sqrt(k / cd0)), 4)   # speed of the maximum L/D
    v["LD-ratio"] = fmt_dec(num(v["LD-cr"]) / num(v["LD-sv"]), 2)      # cruise against the survey lines
    v["rho_B-km"] = fmt_dec(rb / 1000.0, 0)                            # J/N is a height, in km
    em = x["eta_motor"]
    # level flight, turn
    v["f-cruise"] = fmt(num(v["d-cruise"]) / (num(v["LD-cr"]) * x["eta_cr"] * em * rb), 3)
    v["f-survey"] = fmt(num(v["d-survey"]) / (num(v["LD-sv"]) * s["eta_survey"] * em * rb), 3)
    v["f-turn"] = fmt(num(v["d-turn"]) * num(v["n"]) / (num(v["LD-tu"]) * x["eta_tu"] * em * rb), 3)
    # climb
    v["T-cl"] = fmt(s["h"] / (V_to * sing), 3)
    v["f-climb"] = fmt(V_to * num(v["T-cl"]) / (x["eta_cl"] * em * rb) * (cosg / num(v["LD-cl"]) + sing), 3)
    # takeoff and warm-up
    v["T-to"] = fmt(2.0 * x["s_TO"] / V_to, 3)
    v["f-takeoff"] = fmt(num(v["T-to"]) / (em * s["WP"] * rb), 3)
    v["f-warmup"] = fmt(s["N_wu"] * num(v["f-takeoff"]), 3)
    v["T-wu"] = fmt(s["N_wu"] * num(v["T-to"]), 3)
    # times in the air
    v["T-cruise"] = fmt_dec(num(v["d-cruise"]) / x["V_cr"], 0)
    v["T-survey"] = fmt_dec(num(v["d-survey"]) / x["V_turn"], 0)
    v["T-turn"] = fmt_dec(num(v["d-turn"]) / x["V_turn"], 0)
    v["T-cl-0"] = fmt_dec(num(v["T-cl"]), 0)
    v["T-air"] = fmt_dec(sum(num(v[kk]) for kk in ("T-cruise", "T-survey", "T-turn", "T-cl-0")), 0)
    v["T-air-min"] = fmt_dec(num(v["T-air"]) / 60.0, 0)
    # the sum and the battery weight fraction
    total = sum(num(v[f"f-{p}"]) for p in PHASES)
    v["f-sum"] = fmt_dec(total, 5)
    v["WBW0"] = fmt(num(v["f-sum"]) / (s["eta_use"] * s["eta_temp"]), 4)
    shares = {p: 100.0 * num(v[f"f-{p}"]) / total for p in PHASES}
    for p in PHASES:
        v[f"share-{p}"] = fmt_dec(shares[p], 0)
    return v


def phase_fractions():
    """The battery weight fraction of each phase of the example, as the page prints them."""
    v = _printed()
    vals = [v[f"f-{p}"] for p in PHASES]
    fig, ax = data_axes(6.5, 3.3, grid=False)
    fig.subplots_adjust(left=0.30, right=0.965, bottom=0.17, top=0.97)
    bars(ax, [PHASE_NAMES[p] for p in PHASES], [num(s) for s in vals], styles=[1] * len(vals), value_text=vals,
         horizontal=True, fs=FS_SMALL)
    ax.set_xlim(0.0, 0.030); ax.set_ylim(len(vals) - 0.45, -0.55)
    ax.set_xticks([0.0, 0.01, 0.02, 0.03])
    ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f"))
    ax.set_xlabel("Segment fraction, $f$")
    ax.tick_params(axis="y", length=0)
    f = {p: num(v[f"f-{p}"]) for p in PHASES}
    assert max(f, key=f.get) == "survey" and f["warmup"] > f["climb"] > f["takeoff"], "the order the page describes"
    save_figure(fig, "p32-phase-fractions")


def make_all():
    energy_chain()
    mission_phases()
    survey_pattern()
    phase_fractions()


def values():
    """Every number page 3.2 prints, and a check of the printed chain against the equations at full precision."""
    v = _printed()
    for key, val in v.items():
        record(TAG, key, val)
    exact = fractions()
    for p in PHASES:
        close_to(num(v[f"f-{p}"]), exact[p], 0.005, f"printed {p} fraction against its equation", rel=True)
    close_to(num(v["WBW0"]), battery_fraction(), 0.002, "printed battery weight fraction against its equation", rel=True)
    close_to(num(v["rho_B"]), rho_B(), 1e-5, "printed rho_B", rel=True)
    d = distances()
    close_to(num(v["V-cl"]) * num(v["T-cl"]), d["climb"], 0.002, "the climb distance is V times the climb time", rel=True)
    for tag, V, kw in (("cr", EX["V_cr"], {}), ("sv", EX["V_turn"], {}), ("tu", EX["V_turn"], dict(n=load_factor(EX))),
                       ("cl", EX["k_TO"] * EX["V_s"], dict(gamma=EX["gamma"]))):
        close_to(num(v[f"LD-{tag}"]), lift_to_drag(V, **kw)[3], 0.002, f"printed L/D, {tag}", rel=True)
    assert sum(int(v[f"share-{p}"]) for p in PHASES) == 100, "the printed shares add up to 100"
    assert abs(num(v["V-LDmax"]) - EX["V_turn"]) < 0.05, "the survey lines are flown at the speed of the maximum L/D"
    assert abs(num(v["LD-sv"]) - 1.0 / (2.0 * math.sqrt(EX["CD0"] * k_of(EX)))) < 0.005
    # the RFP box of the page
    for key in ("takeoff_max_m", "climb_altitude_m", "laps"):
        record(TAG, key, str(RFP[key]))

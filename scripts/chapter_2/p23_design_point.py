"""Figures and values of 2.3 The design point (notes/chapter-2/design-point.md).

The worked example of the chapter: the constraint diagram of the invented survey aircraft
of chapter_2/example.py, its two corners and its design point. Every number is invented for
these notes; none is a given of the course RFP or a value of an aircraft designed for it.

values() records each printed step of the worked example. A later step uses the digits
printed before it, so a reader who redoes the step with the printed numbers gets the
printed result (scripts/check_chains.py checks this on the page).
"""
from chapter_2.style import *
from chapter_2.example import (EX, POWER_NAMES, lines, lowest, ws_stall, corner, apex, wp_level, tw_takeoff,
                               wp_takeoff, wp_climb_at, v_min_power, ground_roll, WP, k_of, load_factor)

TAG = "p23"
X_MAX, Y_MAX = 160.0, 0.40
HASH = 4.5                  # pt, length of a hash mark
NAMES = dict(stall="stall", cruise="cruise", climb="climb", turn="sustained turn", takeoff="takeoff")


def _num(s):
    return float(s.replace(",", ""))


def _setup(ax, xlim, ylim):
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_xlabel("Wing loading, $W/S$, N/m²")
    ax.set_ylabel("Power loading, $W/P$, N/W")


def _points():
    """The coordinates of A, B and C as the page prints them (C from the printed digits of B), and
    the margin. values() checks that it records the same strings."""
    WSs, wp_c, _, _ = corner(EX)
    a_ws, a_wp = apex(EX)
    v = {"WS": fmt(WSs, 4), "WP-to": fmt(wp_c, 3), "WS-A": fmt(a_ws, 3), "WP-A": fmt(a_wp, 3),
         "margin": fmt_dec(EX["margin"], 1)}
    v["WS-C"] = fmt(_num(v["WS"]) / EX["margin"], 4)
    v["WP-C"] = fmt(_num(v["WP-to"]) / EX["margin"], 3)
    return v


def constraint_diagram():
    """The five constraints of the survey aircraft on one diagram: the design space lies below the
    lowest power constraint and left of the stall limit."""
    ws = np.linspace(0.3, X_MAX, 1200)                 # from just right of the axis: two constraints divide by W/S
    L = lines(ws)
    WSs, wp_c, name_c, _ = corner(EX)
    a_ws, a_wp = apex(EX)
    fig, ax = data_axes(6.5, 4.7)
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.12, top=0.97)
    _setup(ax, (0.0, X_MAX), (0.0, Y_MAX))
    ax.set_xticks([0, 50, 100, 150])
    ax.set_yticks([0.0, 0.1, 0.2, 0.3, 0.4])
    ok = ws <= WSs
    ax.fill_between(np.r_[0.0, ws[ok], WSs], 0.0, np.r_[0.0, lowest(ws[ok]), wp_c], color=FEASIBLE_FILL, lw=0,
                    zorder=0.6)
    # no hash mark at a corner marker or where two constraint lines cross
    skip = [(WSs, float(np.interp(WSs, ws, L[k]))) for k in POWER_NAMES]
    for i, k1 in enumerate(POWER_NAMES):
        for k2 in POWER_NAMES[i + 1:]:
            dd = L[k1] - L[k2]
            for j in np.nonzero(np.diff(np.sign(dd)) != 0)[0]:
                if L[k1][j] <= Y_MAX:
                    skip.append((float(ws[j]), float(L[k1][j])))
    for k in POWER_NAMES:
        keep = L[k] <= 1.6 * Y_MAX
        ax.plot(ws[keep], L[k][keep], zorder=4, **constraint_kw(k))
        hash_band(ax, ws[keep], L[k][keep], +1, width=HASH, skip=skip)
    yy = np.linspace(0.0, Y_MAX, 60)
    ax.plot(np.full_like(yy, WSs), yy, zorder=4, **constraint_kw("stall"))
    hash_band(ax, np.full_like(yy, WSs), yy, -1, width=HASH, skip=skip)
    ax.plot([a_ws], [a_wp], "o", ms=MS_POINT, mfc="white", mec=INK, mew=1.6, zorder=8)
    ax.plot([WSs], [wp_c], "o", ms=MS_POINT, color=INK, zorder=8)
    y_at = lambda k, x: float(np.interp(x, ws, L[k]))  # noqa: E731
    # each label sits beside its own line, on white; the two corners carry the letters of the next figure
    text(ax, (WSs, 0.376), f"stall speed,\n{EX['V_s']} m/s", direction=0, dist=14, fs=FS_SMALL, ha="left")
    text(ax, (112.0, y_at("cruise", 112.0)), f"cruise, {EX['V_cr']} m/s", direction=125, dist=13, fs=FS_SMALL,
         color=constraint_text("cruise"))
    text(ax, (142.0, y_at("climb", 142.0)), f"climb, {EX['gamma']}°", direction=-90, dist=5, fs=FS_SMALL,
         color=constraint_text("climb"))
    text(ax, (72.0, 0.352), f"sustained turn, {EX['R']} m radius", fs=FS_SMALL,
         color=constraint_text("turn"))
    text(ax, (143.0, y_at("takeoff", 143.0)), f"takeoff, {EX['s_TO']} m", direction=-90, dist=11, fs=FS_SMALL,
         color=constraint_text("takeoff"))
    text(ax, (72.0, 0.055), "design space", fs=FS_SMALL, backing=FEASIBLE_FILL)
    text(ax, (a_ws, a_wp), "A", direction=-90, dist=9, fs=FS_SMALL, backing=FEASIBLE_FILL)
    text(ax, (WSs, wp_c), "B", direction=-135, dist=8, fs=FS_SMALL, backing=FEASIBLE_FILL)
    assert name_c == "takeoff", "the takeoff constraint sets the power loading at the stall limit"
    assert all(y_at(k, WSs) > wp_c for k in ("cruise", "climb", "turn")), "the other three lie above it there"
    assert 1.15 * a_wp < float(L["climb"][0]) and a_wp < float(np.interp(a_ws, ws, L["turn"])), \
        "the climb line and the turn curve lie above the whole design space"
    close_to(float(wp_climb_at(a_ws, EX)), float(L["climb"][0]), 0.03,
             "the climb with the lift-to-drag ratio at corner A is close to the horizontal line", rel=True)
    save_figure(fig, "p23-constraint-diagram")


def design_point():
    """The upper edge of the design space, enlarged: the two corners and the design point with its
    margin, each with its coordinates as the page prints them."""
    xlim, ylim = (60.0, 150.0), (0.03, 0.19)
    ws = np.linspace(xlim[0], xlim[1], 600)
    L = lines(ws)
    WSs, wp_c, _, _ = corner(EX)
    a_ws, a_wp = apex(EX)
    d_ws, d_wp = WSs / EX["margin"], wp_c / EX["margin"]
    v = _points()
    lab = {n: f"({v[x]}, {v[y]})" for n, x, y in (("A", "WS-A", "WP-A"), ("B", "WS", "WP-to"), ("C", "WS-C", "WP-C"))}
    fig, ax = data_axes(6.5, 4.3)
    fig.subplots_adjust(left=0.125, right=0.975, bottom=0.13, top=0.97)
    _setup(ax, xlim, ylim)
    ax.set_xticks([60, 80, 100, 120, 140])
    ax.set_yticks([0.05, 0.10, 0.15])
    ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f"))
    ok = ws <= WSs
    ax.fill_between(np.r_[ws[ok], WSs], ylim[0], np.r_[lowest(ws[ok]), wp_c], color=FEASIBLE_FILL, lw=0, zorder=0.6)
    for k in ("cruise", "climb", "takeoff"):
        ax.plot(ws, L[k], zorder=4, **constraint_kw(k))
    yy = np.linspace(ylim[0], ylim[1], 40)
    ax.plot(np.full_like(yy, WSs), yy, zorder=4, **constraint_kw("stall"))
    ax.plot([a_ws], [a_wp], "o", ms=MS_POINT, mfc="white", mec=INK, mew=1.6, zorder=8)
    ax.plot([WSs], [wp_c], "o", ms=MS_POINT, color=INK, zorder=8)
    ax.plot([d_ws], [d_wp], "D", ms=MS_POINT - 1, color=INK, zorder=8)
    y_at = lambda k, x: float(np.interp(x, ws, L[k]))  # noqa: E731
    text(ax, (63.5, y_at("cruise", 63.5)), "cruise", direction=-50, dist=9, fs=FS_SMALL, color=constraint_text("cruise"),
         backing=FEASIBLE_FILL)
    text(ax, (140.0, y_at("climb", 140.0)), "climb", direction=-90, dist=5, fs=FS_SMALL, color=constraint_text("climb"))
    text(ax, (98.0, y_at("takeoff", 98.0)), "takeoff", direction=60, dist=8, fs=FS_SMALL,
         color=constraint_text("takeoff"))
    text(ax, (WSs, 0.140), "stall\nlimit", direction=0, dist=7, fs=FS_SMALL, ha="left")
    callout(ax, (a_ws, a_wp), f"A {lab['A']}\ncruise meets takeoff", at=(93.0, 0.148), ha="left", fs=FS_SMALL)
    callout(ax, (WSs, wp_c), f"B {lab['B']}\ntakeoff meets\nthe stall limit", at=(128.5, 0.108), ha="left", fs=FS_SMALL)
    text(ax, (d_ws, d_wp), f"C {lab['C']}\nB with the margin", direction=-115, dist=9, fs=FS_SMALL, ha="right",
         backing=FEASIBLE_FILL)
    # the margin: from B toward the origin, both coordinates divided by the same number
    gap = np.array([0.16, 0.16])
    p0, p1 = np.array([WSs, wp_c]), np.array([d_ws, d_wp])
    arrow(ax, p0 + gap[0] * (p1 - p0), p1 - gap[1] * (p1 - p0), color=INK, lw=LW_THIN, head="small", zorder=7)
    text(ax, p0 + 0.38 * (p1 - p0), f"÷ {v['margin']}", direction=-90, dist=10, fs=FS_SMALL, backing=FEASIBLE_FILL)
    text(ax, (72.0, 0.052), "design space", fs=FS_SMALL, backing=FEASIBLE_FILL)
    assert d_wp < y_at("takeoff", d_ws) and d_ws < WSs, "the design point with its margin lies inside the design space"
    close_to(float(WP["cruise"](a_ws, EX)), float(WP["takeoff"](a_ws, EX)), 1e-5, "A lies on the cruise line and on the takeoff curve")
    assert a_ws < WSs and a_wp > wp_c, "A is to the left of B and above it"
    save_figure(fig, "p23-design-point")


def make_all():
    constraint_diagram()
    design_point()


# ===================================================================== printed values
def values():
    """Every number page 2.3 prints, rounded as printed; each step uses the printed digits before it."""
    x = EX
    r = lambda k, v: record(TAG, k, v)  # noqa: E731
    # the inputs of the example, as the tables print them
    r("rho", fmt_dec(x["rho"], 3)); r("g", fmt_dec(x["g"], 2))
    for k in ("V_s", "V_cr", "gamma", "V_turn", "R", "s_TO"):
        r(k, str(x[k]))
    r("CLmax", fmt_dec(x["CLmax"], 1)); r("AR", fmt_dec(x["AR"], 1)); r("e", fmt_dec(x["e"], 2))
    r("CD0", fmt_dec(x["CD0"], 3)); r("Phi", fmt_dec(x["Phi"], 2)); r("mu", fmt_dec(x["mu"], 2))
    r("k_TO", fmt_dec(x["k_TO"], 1)); r("CLG", fmt_dec(x["CLG"], 1))
    for k in ("eta_to", "eta_cl", "eta_cr", "eta_tu", "eta_motor"):
        r(k, fmt_dec(x[k], 2))
    r("margin", fmt_dec(x["margin"], 1)); r("mass", fmt_dec(x["mass"], 1))
    rho, g = x["rho"], x["g"]
    # step 1: the stall limit
    WS = _num(r("WS", fmt(0.5 * rho * x["V_s"] ** 2 * x["CLmax"], 4)))
    # step 2: the drag polar
    k = _num(r("k", fmt(1.0 / (math.pi * x["AR"] * x["e"]), 4)))
    # step 3: cruise
    slope = _num(r("cr-slope", fmt(x["eta_cr"] * x["Phi"] / (0.5 * 1.1 * x["CD0"] * rho * x["V_cr"] ** 3), 4)))
    wp_cr = _num(r("WP-cr", fmt(slope * WS, 3)))
    # step 4: climb
    # the speed for minimum power is below the liftoff speed, so the climb is flown at the liftoff speed
    V_LD = _num(r("V-LD", fmt(math.sqrt(2.0 * WS / rho * math.sqrt(k / x["CD0"])), 4)))
    V_mp = _num(r("V-mp", fmt(0.76 * V_LD, 4)))
    r("V-mp-above", fmt_dec(V_mp - x["V_s"], 2))
    close_to(V_mp, v_min_power(x), 0.004, "printed minimum-power speed against its equation", rel=True)
    V_TO = _num(r("V-TO", fmt_dec(x["k_TO"] * x["V_s"], 1)))
    assert V_mp < V_TO and x["eta_cl"] == x["eta_to"], "climb at the liftoff speed, with the efficiency of that speed"
    CLR = _num(r("CLR", fmt(x["CLmax"] / x["k_TO"] ** 2, 4)))
    LD_cl = _num(r("LD-cl", fmt(CLR / (x["CD0"] + k * CLR ** 2), 4)))
    wp_cl = _num(r("WP-cl", fmt(x["eta_cl"] / (V_TO * (1.0 / LD_cl + math.sin(math.radians(x["gamma"])))), 3)))
    # step 5: sustained turn
    q = _num(r("q-turn", fmt(0.5 * rho * x["V_turn"] ** 2, 4)))
    n = _num(r("n", fmt(math.sqrt(1.0 + (x["V_turn"] ** 2 / (x["R"] * g)) ** 2), 4)))
    r("phi", fmt_dec(math.degrees(math.acos(1.0 / n)), 0))
    r("n-max", fmt(q * x["CLmax"] / WS, 3))
    wp_tu = _num(r("WP-tu", fmt(x["eta_tu"] / (q * x["V_turn"] * (x["CD0"] / WS + k * (n / q) ** 2 * WS)), 3)))
    r("WS-peak", fmt(q / n * math.sqrt(x["CD0"] * math.pi * x["AR"] * x["e"]), 3))
    # step 6: takeoff
    CDG = _num(r("CDG", fmt(x["CD0"] + k * x["CLG"] ** 2 - x["mu"] * x["CLG"], 4)))
    xx = _num(r("to-x", fmt(rho * g * CDG * x["s_TO"] / WS, 4)))
    den = _num(r("to-den", fmt(1.0 - math.exp(-xx), 4)))
    TW = _num(r("TW", fmt(x["mu"] + (CDG / CLR) / den, 4)))
    r("TW-simple", fmt(x["mu"] + V_TO ** 2 / (2.0 * g * x["s_TO"]), 4))
    wp_to = _num(r("WP-to", fmt(x["eta_to"] / (V_TO * TW), 3)))
    # the same corner with the factor 0.6 of the other form of the takeoff constraint (page 2.2)
    wp_06 = float(wp_takeoff(ws_stall(x), dict(x, s_TO=0.6 * x["s_TO"])))
    r("WP-06", fmt(wp_06, 3)); r("P-06-more", fmt_dec(100.0 * (wp_to / wp_06 - 1.0), 0))
    # the printed chain agrees with the equations evaluated at full precision
    exact = corner(x)
    for name, printed in (("cruise", wp_cr), ("climb", wp_cl), ("turn", wp_tu), ("takeoff", wp_to)):
        close_to(printed, exact[3][name], 0.004, f"printed {name} power loading against its equation", rel=True)
    close_to(ground_roll(float(tw_takeoff(exact[0], x)), exact[0], x), x["s_TO"], 1e-3,
             "the closed form gives the ground roll that step-by-step integration gives", rel=True)
    assert min(wp_cr, wp_cl, wp_tu, wp_to) == wp_to and exact[2] == "takeoff"
    # the corner B, the design point C and the aircraft
    W = _num(r("W", fmt(x["mass"] * g, 4)))
    r("S-B", fmt(W / WS, 3)); r("P-B", fmt(W / wp_to, 3))
    WS_C = _num(r("WS-C", fmt(WS / x["margin"], 4)))
    WP_C = _num(r("WP-C", fmt(wp_to / x["margin"], 3)))
    r("S-C", fmt(W / WS_C, 3))
    P_C = _num(r("P-C", fmt(W / WP_C, 3)))
    r("Pel-C", fmt(P_C / x["eta_motor"], 3))
    r("margin-pct", fmt_dec(100.0 * (x["margin"] - 1.0), 0))
    # the other corner A, where the cruise line meets the takeoff curve
    a_ws, a_wp = apex(x)
    WS_A = _num(r("WS-A", fmt(a_ws, 3)))
    WP_A = _num(r("WP-A", fmt(a_wp, 3)))
    r("S-A", fmt(W / WS_A, 3)); r("P-A", fmt(W / WP_A, 3))
    r("A-wing-more", fmt_dec(100.0 * (WS / WS_A - 1.0), 0))
    r("A-power-less", fmt_dec(100.0 * (1.0 - wp_to / WP_A), 0))
    # check of the cruise assumption at the stall limit
    q_cr = _num(r("q-cr", fmt(0.5 * rho * x["V_cr"] ** 2, 4)))
    CL_cr = _num(r("CL-cr", fmt(WS / q_cr, 3)))
    CDi = _num(r("CDi-cr", fmt(k * CL_cr ** 2, 3)))
    r("CDi-ratio", fmt_dec(CDi / x["CD0"], 2))
    r("WP-cr-full", fmt(float(wp_level(WS, x, x["V_cr"], x["eta_cr"], throttle=x["Phi"])), 3))
    # what a change of one assumption does to the corner at the stall limit
    cases = [("clmax", dict(CLmax=1.2)), ("kto-lo", dict(k_TO=1.1)), ("kto-hi", dict(k_TO=1.3)),
             ("eta", dict(eta_to=0.40, eta_cl=0.40)), ("mu", dict(mu=0.12)),
             ("cd0", dict(CD0=0.040)), ("sto", dict(s_TO=20))]
    r("alt-CLmax", fmt_dec(1.2, 1)); r("alt-eta", fmt_dec(0.40, 2)); r("alt-mu", fmt_dec(0.12, 2))
    r("alt-CD0", fmt_dec(0.040, 3)); r("alt-sTO", "20"); r("alt-kTO-lo", fmt_dec(1.1, 1)); r("alt-kTO-hi", fmt_dec(1.3, 1))
    for tag, change in cases:
        y = dict(x, **change)
        ws_c, wp_c, name, _ = corner(y)
        r(f"alt-{tag}-WS", fmt(ws_c, 4)); r(f"alt-{tag}-WP", fmt(wp_c, 3))
        r(f"alt-{tag}-S", fmt(W / ws_c, 3)); r(f"alt-{tag}-P", fmt(W / wp_c, 3))
        assert name == "takeoff", f"the takeoff sets the power in the case {tag}"
        VALUES.setdefault("_binding", {})[tag] = name
    print("   binding constraint per case:", VALUES.pop("_binding"))
    for k, shown in _points().items():
        assert VALUES[PAGES[TAG]][k] == shown, f"the design-point figure prints {k} = {shown}, the page {VALUES[PAGES[TAG]][k]}"

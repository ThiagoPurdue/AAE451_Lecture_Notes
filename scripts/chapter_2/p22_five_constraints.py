"""Figures and values of 2.2 The five constraints (notes/chapter-2/five-constraints.md).

Four force diagrams (level flight, the climb, the level turn, the takeoff ground roll) and
one computed figure: the shape of each constraint on the plane of power loading against
wing loading, for the invented survey aircraft of chapter_2/example.py. The page prints
only the constants of the method; the numbers of the example are on page 2.3.
"""
from chapter_2.style import *
from chapter_2.drawing2 import aircraft_side, aircraft_rear, cg_mark, ground
from chapter_2.example import EX, POWER_NAMES, lines, lowest, ws_stall, corner

TAG = "p22"
GAMMA_DRAWN = 20.0        # deg, climb angle as drawn (larger than a real one)
PHI_DRAWN = 40.0          # deg, bank angle as drawn
LD_DRAWN = 2.3            # drawn lift-to-drag ratio (a real one is several times larger)
NOSE_GAP, TAIL_GAP = 0.07, 0.03   # where the thrust and drag arrows start, ahead of the propeller and behind the tail


def _unit(deg):
    a = math.radians(deg)
    return np.array([math.cos(a), math.sin(a)])


def level_forces():
    """Level flight: lift equals weight and thrust equals drag."""
    fig, ax = canvas(5.8, 3.7)
    Wl, AC = 1.15, 2.0
    a = aircraft_side(ax, (2.9, 1.75), AC)
    cg = a["cg"]
    D = Wl / LD_DRAWN
    f = [np.array([0.0, Wl]), np.array([0.0, -Wl]), np.array([-D, 0.0]), np.array([D, 0.0])]
    kind_arrow(ax, cg, cg + f[0], "force", "lift, $L$")
    kind_arrow(ax, cg, cg + f[1], "force", "weight, $W$")
    n0 = a["nose"] + np.array([-NOSE_GAP, 0.0])
    kind_arrow(ax, n0, n0 + f[2], "force", "thrust, $T$")
    t0 = a["tail"] + np.array([TAIL_GAP, 0.0])
    kind_arrow(ax, t0, t0 + f[3], "force", "drag, $D$")
    cg_mark(ax, cg)
    kind_arrow(ax, (1.3, 3.3), (0.6, 3.3), "velocity", "velocity, $V$", label_dir=-90, dist=6)
    close_to(float(np.hypot(*np.sum(f, axis=0))), 0.0, 1e-12, "level flight: the four forces drawn add to zero")
    close_to(Wl / D, LD_DRAWN, 1e-12, "the drawn lift-to-drag ratio")
    trim_canvas(fig)
    save_figure(fig, "p22-level-forces")


def climb_forces():
    """Steady climb: the thrust balances the drag and the part of the weight along the flight path."""
    fig, ax = canvas(6.6, 4.0)
    Wl, AC = 1.15, 2.0
    g = GAMMA_DRAWN
    u, nrm = _unit(180.0 - g), _unit(90.0 - g)         # along the flight path (nose to the left), and lift
    a = aircraft_side(ax, (3.6, 1.75), AC, pitch_deg=g)
    cg = a["cg"]
    D = Wl / LD_DRAWN
    T = D + Wl * math.sin(math.radians(g))
    L = Wl * math.cos(math.radians(g))
    f = [L * nrm, np.array([0.0, -Wl]), T * u, -D * u]
    kind_arrow(ax, cg, cg + f[0], "force", "lift, $L$")
    kind_arrow(ax, cg, cg + f[1], "force", "weight, $W$")
    n0 = a["nose"] + NOSE_GAP * u
    kind_arrow(ax, n0, n0 + f[2], "force", "thrust, $T$", label_dir=90.0 - g, dist=18, label_at="mid")
    t0 = a["tail"] - TAIL_GAP * u
    kind_arrow(ax, t0, t0 + f[3], "force", "drag, $D$")
    cg_mark(ax, cg)
    close_to(float(np.hypot(*np.sum(f, axis=0))), 0.0, 1e-12, "steady climb: the four forces drawn add to zero")
    # the flight path and the horizon leave one point ahead of the thrust arrow; the climb angle lies between them
    O = n0 + f[2] + 0.14 * u
    leg = 0.95
    line(ax, O, O + leg * u, "boundary")
    line(ax, O, O + np.array([-leg, 0.0]), "reference")
    angle_arc(ax, O, 0.62, 180.0 - g, 180.0, "$\\gamma$", dist=5)
    text(ax, O + leg * u, "flight path", direction=180.0 - g, dist=4, fs=FS_SMALL)
    text(ax, O + np.array([-leg, 0.0]), "horizon", direction=180, dist=4, fs=FS_SMALL)
    assert abs(np.dot(f[0], u)) < 1e-12 and np.dot(f[2], u) > 0 > np.dot(f[3], u), \
        "lift is drawn perpendicular to the flight path, thrust along it and drag against it"
    trim_canvas(fig)
    save_figure(fig, "p22-climb-forces")


def turn_forces():
    """Level turn seen from behind: the lift is tilted, its vertical part carries the weight and its
    horizontal part turns the aircraft."""
    fig, ax = canvas(6.2, 4.4)
    Wl, AC = 1.1, 2.2
    ph = PHI_DRAWN
    cg0 = np.array([3.0, 1.95])
    line(ax, cg0 + np.array([-1.75, 0.0]), cg0 + np.array([1.75, 0.0]), "reference", zorder=1)   # the horizon
    a = aircraft_rear(ax, cg0, AC, bank_deg=ph)
    cg = a["cg"]
    L = Wl / math.cos(math.radians(ph))
    lift = L * _unit(90.0 - ph)                           # perpendicular to the wing, toward the turn center
    kind_arrow(ax, cg, cg + lift, "force", "lift, $L$", label_dir=0)
    kind_arrow(ax, cg, cg + np.array([0.0, -Wl]), "force", "weight, $W$")
    cg_mark(ax, cg)
    # the two parts of the lift: dashed construction lines, a right triangle with the lift
    top = cg + np.array([0.0, lift[1]])
    line(ax, cg + np.array([0.0, 0.10]), top, "boundary", zorder=6)
    line(ax, top, cg + lift - np.array([pt(ax, 5.0), 0.0]), "boundary", zorder=6)
    text(ax, cg + np.array([0.0, 0.82 * lift[1]]), "$L \\cos \\phi$", direction=180, dist=6)
    text(ax, cg + np.array([0.5 * lift[0], lift[1]]), "$L \\sin \\phi$", direction=90, dist=6)
    angle_arc(ax, cg, 0.62, 90.0 - ph, 90.0, "$\\phi$", dist=7)
    wc = a["wing_center"]                                 # the wing line meets the horizon here, right of the center of gravity
    hz = np.array([wc[0] + (wc[1] - cg[1]) / math.tan(math.radians(ph)), cg[1]])
    angle_arc(ax, hz, 1.25, 180.0 - ph, 180.0, "$\\phi$", dist=7)      # the bank angle, between the horizon and the wing
    text(ax, cg0 + np.array([1.75, 0.0]), "horizon", direction=0, dist=4, fs=FS_SMALL)
    close_to(lift[1], Wl, 1e-12, "the vertical part of the lift equals the weight")
    close_to(lift[0], Wl * math.tan(math.radians(ph)), 1e-12, "the horizontal part is W tan(phi)")
    assert a["wing_right"][1] < a["wing_left"][1] and lift[0] > 0, "banked to the right, lift tilted to the right"
    trim_canvas(fig)
    save_figure(fig, "p22-turn-forces")


def ground_roll_forces():
    """Takeoff ground roll: thrust against drag and against the friction on the weight the wing
    does not yet carry. The ground line is drawn; its forces on the aircraft are shown at the main wheel."""
    fig, ax = canvas(7.0, 4.6)
    Wl, AC = 1.3, 2.7
    a = aircraft_side(ax, (3.3, 2.9), AC)
    cg, mc = a["cg"], a["main_contact"]
    Lf, Tf, Df, mu_drawn = 0.45, 0.85, 0.36, 0.75
    L, N = Lf * Wl, (1.0 - Lf) * Wl
    F = mu_drawn * N                                       # friction, drawn several times too long
    yg = float(mc[1])
    ground(ax, 0.9, 6.3, yg, clear=[(cg[0] - 0.10, cg[0] + 0.10), (mc[0] - 0.10, mc[0] + F + 0.16)])
    kind_arrow(ax, cg, cg + np.array([0.0, L]), "force", "lift, $L$")
    kind_arrow(ax, cg, cg + np.array([0.0, -Wl]), "force", "weight, $W$", label_dir=180, dist=6)
    n0 = a["nose"] + np.array([-NOSE_GAP, 0.0])
    kind_arrow(ax, n0, n0 + np.array([-Tf * Wl, 0.0]), "force", "thrust, $T$")
    t0 = a["tail"] + np.array([TAIL_GAP, 0.0])
    kind_arrow(ax, t0, t0 + np.array([Df * Wl, 0.0]), "force", "drag, $D$")
    cg_mark(ax, cg)
    below = pt(ax, 1.5)                                     # the tip stops just under the ground line
    kind_arrow(ax, mc + np.array([0.0, -N - below]), mc + np.array([0.0, -below]), "force")
    text(ax, mc + np.array([0.0, -N - below]), "wheel load, $W\\,{-}\\,L$", direction=0, dist=8, va="bottom")
    f0 = mc + np.array([0.05, 0.0])                        # friction acts at the contact point, along the ground
    kind_arrow(ax, f0, f0 + np.array([F, 0.0]), "force", "friction, $\\mu\\,(W\\,{-}\\,L)$", label_dir=28, dist=9)
    kind_arrow(ax, (1.5, 4.25), (0.8, 4.25), "velocity", "velocity, $V$", label_dir=-90, dist=6)
    close_to(L + N, Wl, 1e-12, "drawn lift plus wheel load equal the drawn weight")
    assert Tf * Wl > Df * Wl + F, "the net force drawn points forward"
    assert mc[0] > cg[0], "the main wheel is drawn behind the center of gravity (nose to the left)"
    trim_canvas(fig)
    # allowed: the friction arrow is drawn on the ground line, from the contact point, because
    # friction acts along the ground there (the standard free-body picture)
    save_figure(fig, "p22-ground-roll-forces", allow=("lies on a line",))


def constraint_shapes():
    """Each constraint alone on the plane of W/P against W/S, with hash marks on the side it
    excludes, then the five together. Computed for the invented survey aircraft."""
    ws = np.linspace(0.3, 160.0, 800)                 # from just right of the axis: two constraints divide by W/S
    L = lines(ws)
    WSs = ws_stall(EX)
    hi = 0.40
    fig, axs = data_axes(6.5, 4.7, nrows=2, ncols=3, sharex=True, sharey=True)
    fig.subplots_adjust(left=0.115, right=0.985, bottom=0.135, top=0.93, wspace=0.10, hspace=0.30)
    titles = ["1  stall speed", "2  cruise speed", "3  climb", "4  sustained turn", "5  takeoff", "6  all five"]
    names = ("stall",) + POWER_NAMES
    for ax in axs.flat:
        ax.set_xlim(0.0, 160.0); ax.set_ylim(0.0, hi)
        ax.set_xticks([0, 50, 100, 150])
        ax.set_yticks([0.0, 0.1, 0.2, 0.3])
    yy = np.linspace(0.0, hi, 40)
    for ax, title, name in zip(axs.flat, titles, names + ("all",)):
        ax.set_title(title, fontsize=FS_SMALL, loc="left", pad=4)
        if name == "stall":
            ax.fill_betweenx([0.0, hi], 0.0, WSs, color=FEASIBLE_FILL, lw=0, zorder=0.6)
            ax.plot(np.full_like(yy, WSs), yy, zorder=4, **constraint_kw("stall"))
            hash_band(ax, np.full_like(yy, WSs), yy, -1, width=4.5)
        elif name == "all":
            ok = ws <= WSs
            ax.fill_between(ws[ok], 0.0, np.minimum(lowest(ws[ok]), hi), color=FEASIBLE_FILL, lw=0, zorder=0.6)
            ax.plot(np.full_like(yy, WSs), yy, zorder=4, **constraint_kw("stall"))
            for k in POWER_NAMES:
                ax.plot(ws, L[k], zorder=4, **constraint_kw(k))
            c = corner(EX)
            ax.plot([c[0]], [c[1]], "o", ms=MS_POINT - 1, color=INK, zorder=8)
        else:
            y = L[name]
            keep = y <= 1.6 * hi
            xf, yf = ws[keep], np.minimum(y[keep], hi)
            if name == "takeoff":                          # left of where the curve enters, all of the plot is allowed
                xf, yf = np.r_[0.0, xf], np.r_[hi, yf]
            ax.fill_between(xf, 0.0, yf, color=FEASIBLE_FILL, lw=0, zorder=0.6)
            ax.plot(ws[keep], y[keep], zorder=4, **constraint_kw(name))
            hash_band(ax, ws[keep], y[keep], +1, width=4.5)
    fig.supxlabel("Wing loading, $W/S$, N/m²", fontsize=FS_LABEL, y=0.012)
    fig.supylabel("Power loading, $W/P$, N/W", fontsize=FS_LABEL, x=0.012)
    # what is drawn is what the equations say
    assert np.all(np.diff(L["cruise"]) > 0), "the cruise line rises with the wing loading"
    close_to(float(np.ptp(L["climb"])), 0.0, 1e-12, "the climb line is horizontal")
    i = int(np.argmax(L["turn"]))
    assert 0 < i < len(ws) - 1, "the turn curve has its maximum inside the plot"
    assert np.all(np.diff(L["takeoff"]) < 0), "the takeoff curve falls as the wing loading rises"
    save_figure(fig, "p22-constraint-shapes")


def make_all():
    level_forces()
    climb_forces()
    turn_forces()
    ground_roll_forces()
    constraint_shapes()


def values():
    """The constants of the method that page 2.2 prints."""
    r = lambda k, v: record(TAG, k, v)  # noqa: E731
    r("cd_factor", fmt_dec(1.1, 1))                       # C_D = 1.1 C_D,0 in cruise
    r("cdi_share", fmt_dec(0.1, 1))                       # C_D,i = 0.1 C_D,0
    r("cdi_check", fmt_dec(0.2, 1))                       # above this ratio, use the full drag polar in cruise
    r("throttle", fmt_dec(0.75, 2))
    r("vmp_exact", fmt(3.0 ** -0.25, 4))                  # 0.7598
    r("ld_exact", fmt(math.sqrt(3.0) / 2.0, 4))           # 0.8660
    r("vmp_used", fmt_dec(0.76, 2))
    r("ld_used", fmt_dec(0.866, 3))
    r("kto_lo", fmt_dec(1.1, 1))
    r("kto_hi", fmt_dec(1.3, 1))
    r("to_fraction", fmt_dec(0.6, 1))                     # the factor in the exponent of the textbook form
    r("to_accel_factor", fmt_dec(1.0 / 0.6, 2))           # the same speed in 0.6 of the distance: 1.67 times the acceleration
    for key in ("takeoff_max_m", "climb_altitude_m", "laps", "grass_max_cm"):   # the RFP box
        r(key, str(RFP[key]))

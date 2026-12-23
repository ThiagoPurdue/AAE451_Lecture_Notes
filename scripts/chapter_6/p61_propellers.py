"""Figures and values of 6.1 Propellers (notes/chapter-6/propellers.md).

The order of work of the chapter, a blade section with its velocities at two flight speeds,
the two forces on a blade section and what they give along the shaft and in the plane of
rotation, the measured twist of a real blade, the measured thrust and power coefficients of
the propeller of the example with their smooth curves, the efficiency of two propellers of
the same diameter and different pitch, and the thrust of the propeller against the flight
speed at three rotation speeds. The propeller data are published (chapter_6/propdata.py,
UIUC Propeller Data Site); the aircraft is invented for these notes, and nothing here is a
given of the course RFP or a value of an aircraft designed for it.

The looks of the lines and markers are the roles of chapter_6/style.py.

values() records each printed step. A later step uses the digits printed before it
(scripts/check_chains.py checks this on the page).
"""
from matplotlib.patches import Polygon

from chapter_6.style import *
from chapter_6 import propdata as PD
from chapter_6 import example as E
from chapter_6.example import (B, N, num, PROP, PROP_LOW, INCH, D, J_MAX, data, ct, cp, eta_prop, eta_peak,
                               j_zero_thrust, thrust)
from chapter_2.drawing2 import naca4
from chapter_2.example import EX, v_liftoff

TAG = "p61"
STEPS = ["Shaft power from the design point", "Battery power and current", "Thrust for the takeoff",
         "Candidate parts and their checks", "Operating point and requirements"]
STATION = 0.50               # r/R of the blade section in the velocity figure
RPM_SECTION = 7500           # rpm of that figure
V_SECTION = (10.0, 24.0)     # m/s, the two flight speeds of that figure
RPM_READ, V_READ = 6000, 15.0          # the chart reading the page works out
RPM_LINES = (5000, 7000, 9000)         # the rotation speeds of the thrust figure
N_PUBLISHED = 41                       # rows of the two published runs of the propeller of the example
UNPRINTED = {"CP0-lo", "CT0-lo", "J-last-lo", "V-last-9000", "n-points-lo", "rpm0-lo"}       # computed here, not printed on the page
_CACHE = {}


def _geom(name=PROP):
    g = np.array(PD.GEOMETRY[name], dtype=float)
    return g[:, 0], g[:, 1], g[:, 2]


def _printed():
    """The printed chain of the page."""
    if "v" not in _CACHE:
        _CACHE["v"] = _chain()
    return dict(_CACHE["v"])


def _chain():
    v = {k: B[k] for k in ("D-in", "pitch-in", "D", "rho")}
    rho = N("rho")
    v["inch"] = "0.0254"
    v["pitch-ratio"] = fmt_dec(N("pitch-in") / N("D-in"), 3)
    v["pitch-in-low"] = fmt_dec(PD.PITCH[PROP_LOW], 1)
    v["pitch-ratio-low"] = fmt_dec(PD.PITCH[PROP_LOW] / PD.DIAMETER[PROP_LOW], 2)
    # the measured blade: pitch angle at three quarters of the radius, and the pitch it gives
    r, _, beta = _geom()
    i75 = int(np.argmin(np.abs(r - 0.75)))
    v["beta-75"] = fmt_dec(beta[i75], 2)
    v["pitch-ratio-75"] = fmt_dec(math.pi * 0.75 * math.tan(math.radians(num(v["beta-75"]))), 3)
    v["beta-tip"] = fmt_dec(beta[-1], 0)
    v["beta-20"] = fmt_dec(beta[int(np.argmin(np.abs(r - 0.20)))], 0)
    # the blade section of the velocity figure
    i = int(np.argmin(np.abs(r - STATION)))
    v["sec-station"] = fmt_dec(100.0 * STATION, 0)
    v["sec-beta"] = fmt_dec(beta[i], 1)
    v["sec-rpm"] = fmt_dec(RPM_SECTION, 0)
    wr = RPM_SECTION * 2.0 * math.pi / 60.0 * STATION * D / 2.0
    v["sec-wr"] = fmt_dec(wr, 0)
    for k, V in zip(("slow", "fast"), V_SECTION):
        phi = math.degrees(math.atan(V / wr))
        v[f"sec-V-{k}"] = fmt_dec(V, 0)
        v[f"sec-phi-{k}"] = fmt_dec(phi, 1)
        v[f"sec-alpha-{k}"] = fmt_dec(num(v["sec-beta"]) - num(v[f"sec-phi-{k}"]), 1)
    # reading the chart at one flight condition
    n = RPM_READ / 60.0
    v["read-rpm"] = fmt_dec(RPM_READ, 0)
    v["read-n"] = fmt_dec(n, 0)
    v["read-V"] = fmt_dec(V_READ, 0)
    v["read-J"] = fmt_dec(V_READ / (n * N("D")), 3)
    J = num(v["read-J"])
    v["read-CT"] = fmt_dec(float(ct(J)), 4)
    v["read-CP"] = fmt_dec(float(cp(J)), 4)
    v["D4"] = fmt(N("D") ** 4, 4)
    v["D5"] = fmt(N("D") ** 5, 4)
    v["read-T"] = fmt_dec(num(v["read-CT"]) * rho * n ** 2 * num(v["D4"]), 2)
    v["read-P"] = fmt_dec(num(v["read-CP"]) * rho * n ** 3 * num(v["D5"]), 1)
    v["read-eta"] = fmt_dec(J * num(v["read-CT"]) / num(v["read-CP"]), 2)
    v["read-TV"] = fmt_dec(num(v["read-T"]) * V_READ, 1)
    close_to(num(v["read-TV"]) / num(v["read-P"]), num(v["read-eta"]), 0.006, "thrust power over shaft power is the same efficiency")
    v["read-pct"] = fmt_dec(100.0 * num(v["read-eta"]), 0)
    # the two propellers: static coefficients, peak efficiency, advance ratio of zero thrust
    for k, name in (("hi", PROP), ("lo", PROP_LOW)):
        rpm0, ct0, cp0, _ = PD.STATIC[name]
        v[f"CT0-{k}"] = fmt_dec(ct0, 4)
        v[f"CP0-{k}"] = fmt_dec(cp0, 4)
        v[f"rpm0-{k}"] = fmt_dec(rpm0, 0)
        e, je = eta_peak(name)
        v[f"eta-max-{k}"] = fmt_dec(e, 2)
        v[f"J-eta-{k}"] = fmt_dec(je, 2)
        v[f"J-zero-{k}"] = fmt_dec(j_zero_thrust(name), 2)
        Jd, CTd, CPd = data(name)
        v[f"n-points-{k}"] = str(len(Jd) - 1)
        v[f"J-last-{k}"] = fmt_dec(float(Jd.max()), 2)
    JJ = np.linspace(0.1, 0.6, 2000)
    d = eta_prop(JJ) - eta_prop(JJ, PROP_LOW)
    v["J-cross"] = fmt_dec(float(JJ[int(np.argmax(d > 0.0))]), 1)
    v["CP-last"] = fmt_dec(float(data(PROP)[2][-1]), 3)
    v["n-geom"] = str(len(PD.GEOMETRY[PROP]))
    v["n-published"] = str(N_PUBLISHED)
    assert int(v["n-points-hi"]) == N_PUBLISHED - 1, "one published row is not carried"
    # where the takeoff and the climb of the example are flown on the chart (page 6.3 finds them)
    v["J-liftoff"] = fmt_dec(E.operate(v_liftoff(EX))["J"], 2)
    v["J-climb"] = fmt_dec(E.flight_ops()["climb"]["J"], 2)
    assert num(v["J-liftoff"]) < num(v["J-cross"]) < num(v["J-climb"]), \
        "the liftoff at full throttle is below the crossing of the two efficiency curves and the climb is above it"
    # the rotation speed of the data against the rotation speeds of the example
    ops = E.flight_ops()
    v["rpm-use-low"] = fmt_dec(round(min(o["rpm"] for o in ops.values()), -2), 0)
    v["rpm-use-high"] = fmt_dec(round(N("rpm-0"), -2), 0)
    run = PD.STATIC_RUN[PROP]
    assert run[-1][:3] == PD.STATIC[PROP][:3], "the last row of the static run is the static point of the curves"
    v["run-rpm-low"] = fmt_dec(run[0][0], 0)
    v["run-CT0-low"] = fmt_dec(run[0][1], 4)
    v["run-CT0-rise"] = fmt_dec(100.0 * (run[-1][1] / run[0][1] - 1.0), 0)
    (rpm4, e4, _, _), (rpm5, e5, _, _) = PD.PEAK_ETA[PROP]
    v["run-rpm-4"] = fmt_dec(round(rpm4, -2), 0)
    v["run-rpm-5"] = fmt_dec(round(rpm5, -2), 0)
    v["run-eta-4"] = fmt_dec(e4, 2)
    v["run-eta-5"] = fmt_dec(e5, 2)
    Jd, CTd, CPd = data(PROP)
    e6 = float(np.max(Jd[1:] * CTd[1:] / CPd[1:]))
    v["run-eta-6"] = fmt_dec(e6, 2)
    v["run-power-more"] = fmt_dec(100.0 * (num(v["run-eta-6"]) / num(v["run-eta-5"]) - 1.0), 0)
    assert e4 < e5 < e6, "the highest measured efficiency rises with the rotation speed of the run"
    # thrust against speed: static thrust at each rotation speed, and the speed of zero thrust
    for rpm in RPM_LINES:
        v[f"T0-{rpm}"] = fmt_dec(float(thrust(0.0, rpm)), 1)
        v[f"V0-{rpm}"] = fmt_dec(num(v["J-zero-hi"]) * rpm / 60.0 * N("D"), 0)
        v[f"rpm-{rpm}"] = fmt_dec(rpm, 0)
    v["rpm-ratio"] = fmt_dec(RPM_LINES[2] / RPM_LINES[0], 1)
    v["T-ratio"] = fmt_dec(num(v["rpm-ratio"]) ** 2, 2)
    # the static thrust at the lowest of the three rotation speeds with the coefficient measured near it
    rpm_m, ct_m, _ = PD.STATIC_RUN[PROP][2]
    v["run-rpm-near"] = fmt_dec(rpm_m, 0)
    v["run-CT0-near"] = fmt_dec(ct_m, 4)
    v["T0-near"] = fmt_dec(ct_m * rho * (RPM_LINES[0] / 60.0) ** 2 * N("D") ** 4, 1)
    assert abs(rpm_m - RPM_LINES[0]) < 50 and num(v["T0-near"]) < num(v[f"T0-{RPM_LINES[0]}"])
    v["V-last-9000"] = fmt_dec(J_MAX * RPM_LINES[2] / 60.0 * N("D"), 1)
    v["cruise-V"] = fmt_dec(EX["V_cr"], 0)
    v["T-cr-9000"] = fmt_dec(float(thrust(EX["V_cr"], RPM_LINES[2])), 1)
    v["T-drop"] = fmt_dec(100.0 * (1.0 - float(thrust(EX["V_cr"], RPM_LINES[2])) / float(thrust(0.0, RPM_LINES[2]))), 0)
    return v


# ============================================================================== figures
def order_of_work():
    """The five steps of the chapter in one column, the page each is on, and the return when the
    weight or an efficiency changes."""
    fig, ax = canvas(5.4, 4.9)
    w, cx = 2.35, 2.95
    bs = column(ax, STEPS, cx, 4.75, w, gap=27.0, fs=FS_NOTE)
    for a, b in zip(bs[:-1], bs[1:]):
        route(ax, a, "bottom", b, "top")
    for k, b in enumerate(bs, 1):
        step_marker(ax, b.side("top", 0.0), k, fs=FS_NOTE)
    left = bs[0].cx - w / 2 - pt(ax, 30)
    route(ax, bs[4], "left", bs[0], "left", via=[("x", left)], dst_f=0.3,
          label="repeat with\nthe new weight\nand both sets\nof computed\nefficiencies", label_at=0.5, label_side=1, fs=FS_NOTE)
    xr = bs[0].cx + w / 2 + pt(ax, 9)
    brace(ax, (xr, bs[0].cy + bs[0].h / 2), (xr, bs[3].cy - bs[3].h / 2), "page 6.2", side=1, fs=FS_NOTE)
    brace(ax, (xr, bs[4].cy + bs[4].h / 2), (xr, bs[4].cy - bs[4].h / 2), "page 6.3", side=1, fs=FS_NOTE)
    ys = [b.cy for b in bs]
    assert ys == sorted(ys, reverse=True) and len(bs) == 5, "five steps, top to bottom"
    trim_canvas(fig)
    save_figure(fig, "p61-order-of-work")


CHORD_DRAWN = 1.25           # the chord of the drawn blade section, data units
K_ROT = 1.40                 # drawn length of the rotation velocity
R_PHI, R_ALPHA, R_LINES = 1.68, 2.02, 2.25       # radii of the two arcs and of the ends of their lines
LOW = CHORD_DRAWN + 0.40     # how far the plane of rotation and the chord line run below the leading edge


def _blade(ax, O, beta, chord=CHORD_DRAWN):
    """The blade section with its leading edge at O, seen from the blade tip: the plane of
    rotation is vertical, the aircraft flies to the left and the curved side faces forward.
    Returns the unit vectors along the chord and toward the curved side."""
    b = math.radians(beta)
    e1 = np.array([math.sin(b), -math.cos(b)])           # leading edge to trailing edge
    e2 = np.array([-math.cos(b), -math.sin(b)])          # toward the curved side
    o = naca4("4410", n=60)
    xy = np.asarray(O, float) + np.outer(o[:, 0] * chord, e1) + np.outer(o[:, 1] * chord, e2)
    ax.add_patch(opaque(Polygon(xy, closed=True, fc=HIGHLIGHT, ec=INK, lw=LW_OUTLINE, joinstyle="round", zorder=3)))
    return e1, e2


def _section_panel(ax, O, V, wr, beta, v, key, names):
    """One panel of the blade section figure. The two velocities of the section start at its
    leading edge O: the rotation, up the plane of rotation, then the flight, to the left. The
    air relative to the section arrives along their sum (open arrow). Beyond the triangle, the
    angle of the air is the arc between the plane of rotation and the line of the air, and the
    angle of attack is the arc between that line and the chord line."""
    O = np.asarray(O, float)
    ph = math.degrees(math.atan(V / wr))
    al = beta - ph
    _blade(ax, O, beta)
    ray = lambda deg, r: O + r * np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])      # noqa: E731
    k = K_ROT / wr                                       # data units per m/s
    C = O + np.array([0.0, K_ROT])
    A = C + np.array([-k * V, 0.0])
    rA = float(np.hypot(*(A - O)))
    assert rA < R_PHI - 0.12, "the arcs lie beyond the velocity triangle"
    # the plane of rotation (below the leading edge and above the rotation velocity), the chord
    # line (through the section, and its extension where the angle of attack is marked) and
    # the line of the air beyond the triangle
    ax.plot([O[0], O[0]], [O[1] - LOW, O[1] - 0.04], zorder=2, **line_kw("boundary"))
    ax.plot([O[0], O[0]], [C[1] + 0.10, O[1] + R_PHI + 0.03], zorder=2, **line_kw("boundary"))
    ax.plot(*zip(O, ray(270.0 + beta, LOW)), color=GRAY, lw=LW_THIN, zorder=2)
    ax.plot(*zip(ray(90.0 + beta, R_PHI - 0.10), ray(90.0 + beta, R_LINES)), color=GRAY, lw=LW_THIN, zorder=2)
    ax.plot(*zip(ray(90.0 + ph, rA + 0.06), ray(90.0 + ph, R_LINES)), color=INK, lw=LW_THIN, zorder=2)
    # the velocities of the section and the air relative to it
    kind_arrow(ax, O + np.array([0.0, 0.05]), C, "velocity")
    kind_arrow(ax, C, A, "velocity", head="small")
    flow_arrow(ax, O + 0.90 * (A - O), O + 0.12 * (A - O), width=5.0, head_width=11.0, head_len=9.0)
    # the angles
    angle_arc(ax, O, R_PHI, 90.0, 90.0 + ph)
    if al > 6.0:
        angle_arc(ax, O, R_ALPHA, 90.0 + ph, 90.0 + beta)
    else:                                                # a small angle: the arcs outside it, heads on its two lines
        angle_arc(ax, O, R_ALPHA, 90.0 + ph - 13.0, 90.0 + ph, arrow_end=True)
        angle_arc(ax, O, R_ALPHA, 90.0 + beta + 13.0, 90.0 + beta, arrow_end=True)
    angle_arc(ax, O, CHORD_DRAWN + 0.20, 270.0, 270.0 + beta)
    name_a, name_p, name_b = (("angle of attack,\n", "angle of the air,\n", "pitch angle, ") if names else ("", "", ""))
    callout(ax, ray(90.0 + 0.5 * ph, R_PHI), f"{name_p}$\\phi$ = {v[f'sec-phi-{key}']}°",
            at=O + np.array([0.42, R_LINES + 0.28]), ha="left", fs=FS_NOTE)
    if al > 6.0:
        callout(ax, ray(90.0 + ph + 0.5 * al, R_ALPHA), f"{name_a}$\\alpha$ = {v[f'sec-alpha-{key}']}°",
                at=ray(90.0 + ph + 0.5 * al, R_ALPHA) + np.array([-0.45, 0.62]), ha="right", fs=FS_NOTE)
    else:
        text(ax, ray(90.0 + beta + 13.0, R_ALPHA), f"{name_a}$\\alpha$ = {v[f'sec-alpha-{key}']}°", direction=170.0,
             dist=5, fs=FS_NOTE, ha="right")
    text(ax, O + np.array([0.5 * LOW * math.sin(math.radians(beta)), -LOW]), f"{name_b}$\\beta$ = {v['sec-beta']}°",
         direction=-90, dist=6, fs=FS_NOTE, ha="center")
    text(ax, C, "flight, $V$" if names else "$V$", direction=0, dist=7, fs=FS_NOTE, color=TEXT_KIND["velocity"])
    text(ax, 0.5 * (O + C), "rotation, $\\omega r$" if names else "$\\omega r$", direction=0, dist=7, fs=FS_NOTE,
         color=TEXT_KIND["velocity"])
    if names:
        text(ax, O + 0.52 * (A - O), "air relative\nto the section", direction=188.0, dist=9, fs=FS_NOTE, ha="right")
        text(ax, O + np.array([0.0, -0.62 * LOW]), "plane of\nrotation", direction=180, dist=6, fs=FS_NOTE, ha="right",
             color=STEEL)
        text(ax, ray(270.0 + beta, LOW), "chord line", direction=0, dist=6, fs=FS_NOTE, ha="left", color=STEEL)
    close_to(math.degrees(math.atan2(A[1] - O[1], O[0] - A[0])), 90.0 - ph, 1e-9,
             "the air arrives along the sum of the two velocities of the section")
    return ph


def blade_section():
    """A blade section with its velocities at a low and at a high flight speed, one above the
    other: the angle of attack is the pitch angle less the angle of the air, which grows with
    the flight speed."""
    v = _printed()
    beta, wr = num(v["sec-beta"]), num(v["sec-wr"])
    fig, ax = canvas(4.4, xlim=(-3.5, 3.1), ylim=(-8.0, 3.8))
    phis = []
    for i, (Oy, V, key) in enumerate(((0.0, V_SECTION[0], "slow"), (-5.6, V_SECTION[1], "fast"))):
        phis.append(_section_panel(ax, (0.0, Oy), V, wr, beta, v, key, names=(i == 0)))
        text(ax, (-3.4, Oy + 3.25), f"Flight speed {v[f'sec-V-{key}']} m/s", fs=FS_LABEL, ha="left", weight="bold")
        close_to(beta - phis[-1], num(v[f"sec-alpha-{key}"]), 0.06, "the drawn angle of attack is the printed one")
    assert phis[0] < phis[1] < beta, "the faster flight has the larger angle of the air, below the pitch angle"
    trim_canvas(fig)
    save_figure(fig, "p61-blade-section")


def blade_forces():
    """The lift and the drag of a blade section, and what their sum gives along the shaft (the
    thrust) and in the plane of rotation (the force the torque of the motor works against).
    Schematic: the angles and the lengths are chosen to read well."""
    beta, ph, L, Dr, chord = 34.0, 20.0, 3.0, 1.5, 1.55
    fig, ax = canvas(5.1, xlim=(-5.4, 2.8), ylim=(-3.8, 3.3))
    O = np.array([0.0, 0.6])
    e1, e2 = _blade(ax, O, beta, chord=chord)
    P = O + 0.25 * chord * e1                            # the forces act at the quarter chord
    p = math.radians(ph)
    air = np.array([math.sin(p), -math.cos(p)])          # the air relative to the section
    lift = L * np.array([-math.cos(p), -math.sin(p)])    # at a right angle to it, toward the curved side
    drag = Dr * air
    F = lift + drag
    thrust, inplane = np.array([F[0], 0.0]), np.array([0.0, F[1]])
    assert abs(float(lift @ air)) < 1e-12 and float(lift @ e2) > 0.0, "the lift is at a right angle to the air, toward the curved side"
    close_to(-F[0], L * math.cos(p) - Dr * math.sin(p), 1e-12, "thrust = L cos(phi) - D sin(phi)")
    close_to(-F[1], L * math.sin(p) + Dr * math.cos(p), 1e-12, "force in the plane of rotation = L sin(phi) + D cos(phi)")
    assert F[0] < 0.0 and F[1] < 0.0, "the thrust points forward and the force in the plane opposes the rotation"
    assert Dr > 0.75 * chord + 0.15, "the head of the drag arrow is clear of the trailing edge"
    # the plane of rotation, above the leading edge, and the air
    ax.plot([O[0], O[0]], [O[1] + 0.12, O[1] + 2.25], zorder=2, **line_kw("boundary"))
    text(ax, (O[0], O[1] + 2.25), "plane of rotation", direction=0, dist=6, fs=FS_NOTE, ha="left", color=STEEL)
    flow_arrow(ax, O - 2.30 * air, O - 0.22 * air, width=5.0, head_width=11.0, head_len=9.0)
    text(ax, O - 1.35 * air, "air relative\nto the section", direction=180.0, dist=15, fs=FS_NOTE, ha="right")
    # the box of the sum, then the forces
    dots = dict(color=GRAY, lw=LW_THIN, ls=(0, (2.0, 2.0)), zorder=4)
    for a, b in ((P + thrust, P + F), (P + inplane, P + F), (P + lift, P + F)):
        ax.plot(*zip(a, b), **dots)
    kind_arrow(ax, P, P + thrust, "force", lw=1.5, head="normal")
    kind_arrow(ax, P, P + inplane, "force", lw=1.5, head="normal")
    kind_arrow(ax, P, P + lift, "force")
    kind_arrow(ax, P, P + drag, "force")
    text(ax, P + lift, "lift, at a right angle\nto the air", direction=195.0, dist=7, fs=FS_NOTE, ha="right")
    text(ax, P + drag, "drag,\nalong the air", direction=-15.0, dist=8, fs=FS_NOTE, ha="left")
    text(ax, P + thrust, "thrust,\nalong the shaft", direction=135.0, dist=7, fs=FS_NOTE, ha="right")
    text(ax, P + inplane, "force in the plane\nof rotation; times the\nradius $r$, the torque", direction=-90.0, dist=7,
         fs=FS_NOTE, ha="center")
    trim_canvas(fig)
    save_figure(fig, "p61-blade-forces")


def blade_twist():
    """Measured pitch angle of the blade of the example along its radius, with the angle a
    constant pitch gives."""
    v = _printed()
    r, _, beta = _geom()
    fig, ax = plot_axes(6.5, 3.9, "Position along the blade, $r/R_\\mathrm{tip}$", "Pitch angle, $\\beta$, degrees",
                        (0.0, 1.05), (0.0, 60.0), [0.0, 0.2, 0.4, 0.6, 0.8, 1.0], [0, 10, 20, 30, 40, 50, 60],
                        xfmt="%.1f", left=0.095, right=0.975, bottom=0.145, top=0.97)
    rr = np.linspace(0.17, 1.0, 200)
    const = np.degrees(np.arctan(num(v["pitch-ratio"]) / (math.pi * rr)))
    ax.plot(rr, const, zorder=4, **line_kw("prop"))
    ax.plot(r, beta, "o", ms=MS_POINT - 2, color=INK, zorder=6)
    label_curve(ax, rr, const, 0.36, f"constant pitch\nof {v['pitch-in']} inches", "prop", offset=(62, 26), fs=FS_NOTE)
    text(ax, (r[4], beta[4]), "measured", direction=225, dist=9, fs=FS_NOTE, ha="right", va="top")
    callout(ax, (r[0], beta[0]), "thick section\nat the hub", at=(0.03, 20.0), ha="left", fs=FS_NOTE)
    i50 = int(np.argmin(np.abs(r - STATION)))
    callout(ax, (r[i50], beta[i50]), f"the section at half\nthe radius,\n{v['sec-beta']}°", at=(0.36, 9.0), ha="left",
            fs=FS_NOTE)
    i75 = int(np.argmin(np.abs(r - 0.75)))
    callout(ax, (r[i75], beta[i75]), f"at 75% of the radius,\n$\\beta$ = {v['beta-75']}°", at=(0.72, 37.0),
            ha="left", fs=FS_NOTE)
    text(ax, (1.0, 5.0), "tip", fs=FS_NOTE, ha="center", color=STEEL)
    out = r >= 0.30
    dev = np.abs(beta[out] - np.degrees(np.arctan(num(v["pitch-ratio"]) / (math.pi * r[out]))))
    assert dev.max() < 1.0, "outboard of 30% of the radius the measured angle is within 1 degree of the constant pitch"
    close_to(beta[i50], num(v["sec-beta"]), 0.06, "the marked section is the one of the velocity figure")
    save_figure(fig, "p61-blade-twist")


def _j_axes(ylabel, ymax, yticks, fmt_y):
    return plot_axes(6.5, 4.0, "Advance ratio, $J$", ylabel, (0.0, 1.0), (0.0, ymax), [0.0, 0.2, 0.4, 0.6, 0.8, 1.0],
                     yticks, xfmt="%.1f", yfmt=fmt_y, left=0.105, right=0.975, bottom=0.14, top=0.965)


def _measured_and_beyond(ax, fn, name, role, j_end, zorder=5):
    """A smooth curve in its role over the measured range of advance ratio, and thin and dotted
    from the last measured point to j_end. Returns the two arrays of the measured part."""
    jm = E.curves(name)[3]
    JJ = np.linspace(0.0, min(jm, j_end), 300)
    ax.plot(JJ, fn(JJ), zorder=zorder, **line_kw(role))
    if j_end > jm:
        Jx = np.linspace(jm, j_end, 30)
        ax.plot(Jx, fn(Jx), color=line_kw(role)["color"], zorder=zorder, **EXTRAPOLATED)
    return JJ, fn(JJ)


def coefficients():
    """Measured thrust and power coefficients of the propeller of the example and their smooth curves."""
    v = _printed()
    J, CT, CP = data(PROP)
    fig, ax = _j_axes("Thrust and power coefficients", 0.12, [0.0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12],
                      "%.2f")
    j0 = num(v["J-zero-hi"])
    JT, cT = _measured_and_beyond(ax, ct, PROP, "prop", j0)
    JP, cP = _measured_and_beyond(ax, cp, PROP, "prop-cp", j0)
    ax.plot(J[1:], CT[1:], "o", ms=3.6, color=INK, zorder=6)
    ax.plot(J[1:], CP[1:], "s", ms=3.4, color=INK, zorder=6)
    mark(ax, (0.0, CT[0]), "rest", clip_on=False)
    mark(ax, (0.0, CP[0]), "rest", clip_on=False)
    label_curve(ax, JT, cT, 0.42, "thrust coefficient, $C_T$", "prop", offset=(60, 22), fs=FS_NOTE)
    label_curve(ax, JP, cP, 0.30, "power coefficient, $C_P$", "prop-cp", offset=(0, -24), fs=FS_NOTE)
    callout(ax, (0.0, CT[0]), f"at rest, from the static\nrun at {v['rpm0-hi']} rpm", at=(0.06, 0.086), ha="left",
            fs=FS_NOTE, gap=6.0)
    callout(ax, (0.5 * (J_MAX + j0), float(cp(0.5 * (J_MAX + j0)))), f"extrapolated beyond\n$J$ = {v['J-last-hi']}",
            at=(0.80, 0.072), ha="center", fs=FS_NOTE)
    callout(ax, (j0, 0.0), f"no thrust at\n$J$ = {v['J-zero-hi']}", at=(0.915, 0.034), ha="left", fs=FS_NOTE, gap=5.0)
    assert float(np.abs(ct(J) - CT).max()) < 0.0015 and float(np.abs(cp(J) - CP).max()) < 0.0015, \
        "the smooth curves pass within 0.0015 of every published point"
    close_to(float(ct(0.0)), num(v["CT0-hi"]), 0.0015, "the curve starts at the published static thrust coefficient")
    assert J_MAX < j0 < J_MAX + 0.05, "the thrust reaches zero just past the last measured point"
    save_figure(fig, "p61-coefficients")


def efficiency():
    """Propeller efficiency against advance ratio for two propellers of the same diameter."""
    v = _printed()
    fig, ax = _j_axes("Propeller efficiency, $\\eta_p$", 1.0, [0.0, 0.2, 0.4, 0.6, 0.8, 1.0], "%.1f")
    spec = (("hi", PROP, "prop", "o", (34, 30)), ("lo", PROP_LOW, "prop-low", "s", (-78, 38)))
    for k, name, role, mk, off in spec:
        J, CT, CP = data(name)
        jz = j_zero_thrust(name)
        _measured_and_beyond(ax, lambda x, n=name: eta_prop(x, n), name, role, jz)
        m = (J > 0.0) & (CT > 0.0)
        ax.plot(J[m], J[m] * CT[m] / CP[m], mk, ms=3.6, color=INK, zorder=6)
        e, je = eta_peak(name)
        ax.plot([je], [e], "+", ms=11, mew=1.6, color=INK, zorder=7)
        pitch = v["pitch-in"] if k == "hi" else v["pitch-in-low"]
        text(ax, (je, e), f"{v['D-in']} × {pitch}:\npeak {v[f'eta-max-{k}']} at $J$ = {v[f'J-eta-{k}']}", offset=off,
             fs=FS_NOTE, color=text_color(role))
        close_to(e, num(v[f"eta-max-{k}"]), 0.006, "the printed peak efficiency")
    jc = num(v["J-cross"])
    callout(ax, (jc, float(eta_prop(jc))), f"the curves cross\nnear $J$ = {v['J-cross']}", at=(0.33, 0.25), ha="center",
            fs=FS_NOTE, gap=6.0)
    assert eta_peak(PROP)[1] > eta_peak(PROP_LOW)[1] and j_zero_thrust(PROP) > j_zero_thrust(PROP_LOW), \
        "more pitch moves the peak and the end of the curve to a higher advance ratio"
    assert abs(float(eta_prop(jc)) - float(eta_prop(jc, PROP_LOW))) < 0.02, "the two curves cross near the printed advance ratio"
    save_figure(fig, "p61-efficiency")


def thrust_speed():
    """Thrust of the propeller of the example against flight speed at three rotation speeds."""
    v = _printed()
    fig, ax = thrust_axes()
    jz = j_zero_thrust()
    place = {5000: (9.0, (40, 13)), 7000: (16.0, (42, 13)), 9000: (13.0, (44, 14))}
    for rpm in RPM_LINES:
        Vm, Vz = J_MAX * rpm / 60.0 * D, jz * rpm / 60.0 * D
        V = np.linspace(0.0, Vm, 200)
        T = thrust(V, rpm)
        ax.plot(V, T, zorder=5, **line_kw("prop"))
        Vx = np.linspace(Vm, Vz, 20)
        ax.plot(Vx, thrust(Vx, rpm), color=line_kw("prop")["color"], zorder=5, **EXTRAPOLATED)
        mark(ax, (0.0, T[0]), "rest", clip_on=False)
        text(ax, (0.0, T[0]), f"{v[f'T0-{rpm}']} N", offset=(25, 13), fs=FS_NOTE)
        x_at, off = place[rpm]
        label_curve(ax, V, T, x_at, f"{v[f'rpm-{rpm}']} rpm", "prop", offset=off, fs=FS_NOTE)
        close_to(float(T[0]), num(v[f"T0-{rpm}"]), 0.06, "the printed static thrust")
        assert np.all(np.diff(T[V > 0.2 * Vz]) < 0.0), "past the first fifth of the range the thrust falls as the speed rises"
    Vc, Tc = EX["V_cr"], float(thrust(EX["V_cr"], RPM_LINES[2]))
    ax.plot([Vc], [Tc], "+", ms=11, mew=1.6, color=INK, zorder=7)
    callout(ax, (Vc, Tc), f"{v['T-cr-9000']} N at {v['cruise-V']} m/s", at=(31.5, 13.4), ha="center", fs=FS_NOTE, gap=7.0)
    Vm9 = J_MAX * RPM_LINES[2] / 60.0 * D
    callout(ax, (0.5 * (Vm9 + jz * RPM_LINES[2] / 60.0 * D), 0.35), "extrapolated", at=(37.0, 4.6), ha="center", fs=FS_NOTE)
    close_to(Tc, num(v["T-cr-9000"]), 0.06, "the printed thrust of the worked point")
    save_figure(fig, "p61-thrust-speed")


def make_all():
    order_of_work()
    blade_section()
    blade_forces()
    blade_twist()
    coefficients()
    efficiency()
    thrust_speed()

# ===================================================================== printed values
D_LARGER = 13                 # inches: the larger propeller of the comparison at the same power


def _same_power():
    """The static thrust from the shaft power and the diameter, and a larger propeller of the same
    coefficients at the same shaft power."""
    v, rho, P = {}, N("rho"), N("P-0")
    c = _printed()
    v["sp-P"] = B["P-0"]
    v["sp-rho13"] = fmt_dec(rho ** (1.0 / 3.0), 3)
    v["sp-x"] = fmt_dec(P * N("D") / num(c["CP0-hi"]), 0)
    v["sp-x23"] = fmt_dec(num(v["sp-x"]) ** (2.0 / 3.0), 1)
    v["sp-T"] = fmt_dec(num(c["CT0-hi"]) * num(v["sp-rho13"]) * num(v["sp-x23"]), 1)
    assert v["sp-T"] == B["T-0"], "the thrust of page 6.3 at the same shaft power"
    r = D_LARGER / N("D-in")
    v["sp-D"] = str(D_LARGER)
    v["sp-T-ratio"] = fmt_dec(r ** (2.0 / 3.0), 2)
    v["sp-n-ratio"] = fmt_dec(r ** (-5.0 / 3.0), 2)
    v["sp-Q-ratio"] = fmt_dec(1.0 / num(v["sp-n-ratio"]), 2)
    v["sp-clear"] = fmt_dec((D_LARGER - N("D-in")) / 2.0 * 25.4, 0)
    return v


def values():
    """Every number page 6.1 prints."""
    v = {**_printed(), **_same_power()}
    for k, val in v.items():
        if k not in UNPRINTED:
            record(TAG, k, val)
    print("  ", {k: v[k] for k in ("pitch-ratio", "beta-75", "pitch-ratio-75", "sec-beta", "sec-wr", "sec-phi-slow",
                                  "sec-alpha-slow", "sec-phi-fast", "sec-alpha-fast", "read-J", "read-CT", "read-CP",
                                  "read-T", "read-P", "read-eta", "read-TV")})
    print("  ", {k: v[k] for k in v if k.startswith(("CT0", "CP0", "eta-max", "J-eta", "J-zero", "T0-", "V0-", "T-"))})

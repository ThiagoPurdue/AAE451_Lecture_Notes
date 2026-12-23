"""Figures and values of 5.3 The tail and static stability (notes/chapter-5/static-stability.md).

The horizontal tail of the invented survey aircraft: the pitching moment of the wing and of
the tail about the center of gravity, the forces and distances of the moment equation, the
downwash at the tail, the neutral point and the static margin of the two loadings, the
pitching moment against the lift coefficient, and the scissor plot. Every number is invented
for these notes (chapter_5/example.py); none is a given of the course RFP or a value of an
aircraft designed for it.

values() records each printed step. A later step uses the digits printed before it, so a
reader who redoes the step with the printed numbers gets the printed result
(scripts/check_chains.py checks this on the page).
"""
from chapter_5.style import *
from chapter_5.example import (GEO, SEC, EX, B, N, num, scissor, cg_limits, smallest_tail, neutral_point,
                               aircraft_coeffs, cm_line, cl_rotation, cg_elevator_stop)
from chapter_2.drawing2 import aircraft_side, cg_mark, naca4, WING, HTAIL, CG as CG_SIDE
import matplotlib.ticker as mticker

TAG = "p53"
LOADINGS = ("fwd", "aft")
XCG = dict(zip(LOADINGS, GEO["x_cg"]))
CG_MARKER = {"fwd": "s", "aft": "^"}              # the two loadings as points: a square and a triangle
ALPHA_DRAWN, EPS_DRAWN = 24, 11                   # deg, the angles of the downwash schematic (larger than in flight)
ALPHA_RANGE = (-4.0, 14.0)                        # deg, the angle-of-attack axis of the first figure
SCISSOR_X, SCISSOR_TOP = (-0.10, 0.65), 0.40      # the axes of the scissor plot
CL_AXIS = (0.0, 1.6)                              # every plot of the chapter against the lift coefficient


def _printed():
    """The printed chain of the page: every value as a string, each from the printed digits before it."""
    g, x, v = GEO, EX, {}
    for k in ("S", "mac", "St_S", "St", "AR_t", "bt", "ct_t", "l_t", "arm", "VH", "cla", "e", "AR", "aW", "aT",
              "kappa", "dw", "aT-eff", "x_ac", "x_np", "xcg-fwd", "xcg-aft", "SM-fwd", "SM-aft"):
        v[k] = B[k]
    mac_mm = N("mac") * 1000.0
    v["mac-mm"] = fmt_dec(mac_mm, 0)
    v["tc_t"] = fmt_dec(100.0 * g["tc_t"], 0)                      # percent
    v["it"] = fmt_dec(g["it_deg"], 0)
    # downwash and the slope of the tail lift against the angle of attack of the aircraft
    v["one-minus-dw"] = fmt_dec(1.0 - N("dw"), 3)
    assert fmt_dec(N("aT") * num(v["one-minus-dw"]), 3) == B["aT-eff"]
    # lift-curve slope of the aircraft, the tail term, the stability derivative
    v["CLa"] = fmt_dec(N("aW") + g["St_S"] * N("aT-eff"), 3)
    v["tail-term"] = fmt_dec(N("aT-eff") * N("VH"), 3)
    CLa, tt = num(v["CLa"]), num(v["tail-term"])
    v["dx-fwd"] = fmt_dec(XCG["fwd"] - g["x_ac"], 2)
    for name in LOADINGS:
        v[f"CMa-{name}"] = fmt_dec(-(CLa * (XCG[name] - g["x_ac"]) - tt), 3)   # magnitude; the value is negative
        assert fmt_dec(num(v[f"CMa-{name}"]) / CLa, 3) == B[f"SM-{name}"], "the two forms of the static margin agree"
        v[f"SM-mm-{name}"] = fmt_dec(N(f"SM-{name}") * mac_mm, 0)
    # neutral point
    v["np-shift"] = fmt_dec(tt / CLa, 3)
    assert fmt_dec(g["x_ac"] + num(v["np-shift"]), 3) == B["x_np"]
    v["np-mm"] = fmt_dec(N("x_np") * mac_mm, 0)
    v["cg-travel"] = fmt_dec(XCG["aft"] - XCG["fwd"], 2)
    v["cg-travel-mm"] = fmt_dec(num(v["cg-travel"]) * mac_mm, 1)
    # the pitching moment against the lift coefficient, elevator neutral
    v["CM-zero-lift"] = fmt_dec(float(cm_line(0.0, 0.0, XCG["fwd"])), 3)
    for name in LOADINGS:
        v[f"CL-trim-{name}"] = fmt_dec(num(v["CM-zero-lift"]) / N(f"SM-{name}"), 3)
    # the band of static margin and the scissor plot
    lo, hi = g["SM_band"]
    v["SM-lo"] = fmt_dec(lo, 2); v["SM-hi"] = fmt_dec(hi, 2)
    v["xcg-band-aft"] = fmt_dec(N("x_np") - lo, 3)
    v["xcg-band-fwd"] = fmt_dec(N("x_np") - hi, 3)
    v["band-mm"] = fmt_dec((hi - lo) * mac_mm, 0)
    v["CLmax"] = fmt_dec(x["CLmax"], 1)
    v["k_TO"] = fmt_dec(x["k_TO"], 1)
    v["CL-rot"] = fmt_dec(x["CLmax"] / x["k_TO"] ** 2, 3)
    v["CLt-up"] = fmt_dec(-g["CLt_up"], 2)                          # magnitude; the value is negative
    v["CLt-up-lo"] = "0.5"; v["CLt-up-hi"] = "0.8"                  # the range this course uses
    v["CM-rot"] = fmt_dec(g["CM_rot"], 2)
    v["CM-rot-lo"] = "0.1"; v["CM-rot-hi"] = "0.2"
    v["a-stall"] = fmt_dec(SEC["stall"], 1)
    v["a-stall-rad"] = fmt_dec(math.radians(SEC["stall"]), 3)
    v["CLt-rec"] = fmt_dec(N("aT") * num(v["a-stall-rad"]), 2)
    # the stall recovery curve is the stability curve with a lower ratio in front
    v["ratio-rec"] = fmt_dec(x["CLmax"] / num(v["CLt-rec"]), 2)
    v["ratio-stab"] = fmt_dec(N("aW") / N("aT-eff"), 2)
    assert num(v["ratio-rec"]) < num(v["ratio-stab"]), "the stall recovery curve lies below the stability curve"
    v["CL-ground"] = fmt_dec(x["CLG"], 1)                           # Chapter 2: lift coefficient of the ground roll
    v["Cm0"] = fmt_dec(-SEC["Cm0"], 2)                              # magnitude; the value is negative
    for name in LOADINGS:                                          # the table: what each limit needs at each loading
        sc = scissor(XCG[name])
        for lim in ("stability", "stall", "rotation"):
            v[f"need-{lim}-{name}"] = fmt_dec(float(sc[lim]), 2)
    # the two worked steps of the page, from the printed digits
    xa, xf, f = XCG["aft"], XCG["fwd"], N("arm")
    assert fmt_dec(N("aW") * (xa - g["x_ac"] + lo) / (N("aT-eff") * (f - xa + g["x_ac"] - lo)), 2) == v["need-stability-aft"]
    assert fmt_dec((-num(v["Cm0"]) + num(v["CL-rot"]) * (xf - g["x_ac"]) - num(v["CM-rot"]))
                   / (-num(v["CLt-up"]) * (f - xf + g["x_ac"])), 2) == v["need-rotation-fwd"]
    lim = cg_limits()
    assert lim["aft_name"] == "stability", "the aft limit of the example is the stability limit"
    assert fmt_dec(lim["aft"], 3) == v["xcg-band-aft"], "the aft limit is the neutral point less the lowest margin"
    v["xcg-limit-fwd"] = fmt_dec(lim["fwd"], 2)
    v["xcg-limit-stall"] = fmt_dec(lim["all"]["stall"], 2)
    xs, rs = smallest_tail()
    v["small-x"] = fmt_dec(xs, 2); v["small-r"] = fmt_dec(rs, 2)
    # the second forward limit, which page 5.4 checks: the elevator at its stop at the maximum lift coefficient
    v["xcg-elev-stop"] = fmt_dec(cg_elevator_stop(), 2)
    assert lim["fwd"] < cg_elevator_stop() < XCG["fwd"], "the elevator limit is aft of the rotation limit, ahead of both loadings"
    # ---- numbers that only an alt text or a caption prints
    a0, a1 = math.radians(ALPHA_RANGE[0]), math.radians(ALPHA_RANGE[1])
    for key, i in (("wing", 0), ("tail", 1)):
        v[f"alt-{key}-lo"] = fmt_dec(abs(_parts(a0, xf)[i]), 2)
        v[f"alt-{key}-hi"] = fmt_dec(abs(_parts(a1, xf)[i]), 2)
    v["alt-sum-lo"] = fmt_dec(abs(sum(_parts(a0, xf))), 2)
    v["alt-sum-hi"] = fmt_dec(abs(sum(_parts(a1, xf))), 2)
    c = aircraft_coeffs(xf)
    v["alt-a-trim"] = fmt_dec(abs(math.degrees(-c["CM0"] / c["CMa"])), 1)      # magnitude; the angle is negative
    wing_slope = N("aW") * (xf - g["x_ac"])
    tail_slope = N("aT-eff") * (g["St_S"] * (xf - g["x_ac"]) - N("VH"))
    assert -tail_slope / wing_slope > 10.0, "the caption: the tail moment falls more than ten times as fast"
    xr = np.linspace(SCISSOR_X[0], SCISSOR_X[1], 7501)
    sr = scissor(xr)
    v["alt-rot-left"] = fmt_dec(float(sr["rotation"][0]), 2)
    v["alt-rot-zero"] = fmt_dec(float(xr[int(np.argmin(np.abs(sr["rotation"])))]), 2)
    v["alt-stab-zero"] = fmt_dec(g["x_ac"] - lo, 2)
    v["alt-stab-top"] = fmt_dec(float(xr[int(np.argmin(np.abs(sr["stability"] - SCISSOR_TOP)))]), 2)
    return v


def _parts(alpha, xcg):
    """Pitching moment coefficient about the center of gravity of the wing and of the tail, elevator
    neutral, at the angle of attack alpha (rad) of the fuselage reference line."""
    c = aircraft_coeffs(xcg)
    d = xcg - GEO["x_ac"]
    CLw = c["CL0w"] + N("aW") * alpha
    CLt = c["CL0t"] + N("aT-eff") * alpha
    return SEC["Cm0"] + CLw * d, GEO["St_S"] * CLt * d - CLt * N("VH")


# ---------------------------------------------------------------- the wing and the tail against the angle of attack
def moment_contributions():
    """The pitching moment of the wing rises with the angle of attack and that of the tail falls."""
    xcg = XCG["fwd"]
    v = _printed()
    a_deg = np.linspace(ALPHA_RANGE[0], ALPHA_RANGE[1], 181)
    a = np.radians(a_deg)
    wing, tail = _parts(a, xcg)
    total = wing + tail
    c = aircraft_coeffs(xcg)
    a_trim = math.degrees(-c["CM0"] / c["CMa"])
    fig, ax = data_axes(6.2, 4.0)
    fig.subplots_adjust(left=0.135, right=0.975, bottom=0.135, top=0.965)
    ax.set_xlim(-4.0, 14.0); ax.set_ylim(-0.30, 0.20)
    ax.set_xticks([-4, 0, 4, 8, 12]); ax.set_yticks([-0.3, -0.2, -0.1, 0.0, 0.1, 0.2])
    degree_ticks(ax, "x", 4)
    ax.set_xlabel("Angle of attack, $\\alpha$")
    ax.set_ylabel("Pitching moment coefficient, $C_M$")
    ax.plot([-4.0, 14.0], [0.0, 0.0], color=GRAY, lw=LW_THIN, zorder=2)
    ax.plot(a_deg, wing, zorder=4, **line_kw(3))
    ax.plot(a_deg, tail, zorder=4, **line_kw(4))
    ax.plot(a_deg, total, zorder=5, **line_kw(CG_SERIES["fwd"]))
    ax.plot([a_trim], [0.0], CG_MARKER["fwd"], ms=MS_POINT, color=line_kw(CG_SERIES["fwd"])["color"], zorder=8)
    text(ax, (13.7, float(np.interp(13.7, a_deg, wing))), "wing: rises with the angle", direction=90, dist=6, fs=FS_SMALL,
         color=text_color(3), ha="right")
    text(ax, (1.2, float(np.interp(1.2, a_deg, tail))), "tail: falls with the angle", direction=40, dist=12, fs=FS_SMALL,
         color=text_color(4), ha="left", va="bottom")
    text(ax, (8.0, float(np.interp(8.0, a_deg, total))), "wing and tail together", direction=-142, dist=12,
         fs=FS_SMALL, ha="right", va="top", color=text_color(CG_SERIES["fwd"]))
    callout(ax, (a_trim, 0.0), f"trim, $\\alpha$ = −{v['alt-a-trim']}°", at=(-3.8, -0.042), ha="left", fs=FS_SMALL, gap=6)
    close_to(a_trim, -num(v["alt-a-trim"]), 0.05, "the printed trim angle")
    text(ax, (11.2, 0.175), "nose up", fs=FS_SMALL, ha="left", color=STEEL)
    text(ax, (-3.6, -0.27), "nose down", fs=FS_SMALL, ha="left", color=STEEL)
    # what is drawn is what the page says
    assert np.all(np.diff(wing) > 0) and np.all(np.diff(tail) < 0) and np.all(np.diff(total) < 0)
    CL = c["CL0"] + c["CLa"] * a
    close_to(float(np.max(np.abs(total - cm_line(CL, 0.0, xcg)))), 0.0, 1e-12, "wing plus tail is the aircraft's moment")
    close_to(float(np.interp(a_trim, a_deg, total)), 0.0, 1e-9, "the marked point is where the total is zero")
    save_figure(fig, "p53-moment-contributions")


# ------------------------------------------------------------------------- forces and distances of the moment sum
def moment_arms():
    """The wing lift, the wing moment and the tail lift about the center of gravity, each in its positive direction."""
    L = 5.3
    fig, ax = canvas(6.6, 5.1)
    cg = np.array([2.35, 2.25])
    a = aircraft_side(ax, cg, L)

    def place(x, z):
        return cg + (np.array([x, z]) - np.array(CG_SIDE)) * L

    wac = place(WING["x"] + 0.25 * WING["chord"], WING["z"] + 0.012)       # quarter chord of the wing section
    tac = place(HTAIL["x"] + 0.25 * HTAIL["chord"], HTAIL["z"])            # quarter chord of the tail section
    LW, LT = 2.50, 1.08                    # the tail force is the small one; its arrowhead clears the fin outline
    kind_arrow(ax, wac, wac + np.array([0.0, LW]), "force", "wing lift, $L^{W}$")
    kind_arrow(ax, tac, tac + np.array([0.0, LT]), "force", "tail lift, $L^{T}$", label_dir=150, dist=3)
    moment_arrow(ax, wac, 0.62, 165.0, 108.0, "wing moment, $M_{\\mathrm{ac}}^{W}$", label_at=150.0, dist=3)
    for p in (wac, tac):
        ax.plot([p[0]], [p[1]], "o", ms=4.5, color=INK, zorder=9)
    cg_mark(ax, a["cg"])
    # station lines and the two distances, below the wheels
    y1, y2 = cg[1] - 0.245 * L, cg[1] - 0.315 * L
    line(ax, (a["cg"][0], a["cg"][1] - pt(ax, 7)), (a["cg"][0], y1 - pt(ax, 4)))
    line(ax, (a["cg"][0], a["cg"][1] + pt(ax, 7)), (a["cg"][0], cg[1] + 0.21 * L))
    text(ax, (a["cg"][0], cg[1] + 0.21 * L), "center of gravity", direction=20, dist=4, fs=FS_SMALL, ha="left")
    y3 = y2 - pt(ax, 9)
    line(ax, (wac[0], wac[1] - pt(ax, 5)), (wac[0], y3))
    line(ax, (tac[0], tac[1] - pt(ax, 5)), (tac[0], y3))
    dimension(ax, (wac[0], y1), (a["cg"][0], y1), None, extension=False)
    text(ax, (wac[0], y1), "arm of the wing lift,\n$x_{\\mathrm{cg}} - x_{\\mathrm{ac}}$", direction=180, dist=11,
         ha="right")
    dimension(ax, (wac[0], y2), (tac[0], y2), "tail arm, $l_t$", label_side=1, extension=False)
    # the two points where the forces act, named at the foot of their station lines
    text(ax, (wac[0], y3), "aerodynamic center\nof the wing", direction=-90, dist=4, fs=FS_SMALL, va="top")
    text(ax, (tac[0], y3), "aerodynamic center\nof the tail", direction=-90, dist=4, fs=FS_SMALL, va="top")
    assert wac[0] < a["cg"][0] < tac[0], "nose to the left: wing aerodynamic center, center of gravity, tail"
    assert wac[1] > cg[1] and LW > 2.0 * LT > 0, "both lifts are drawn upward, the tail lift much the shorter"
    trim_canvas(fig)
    save_figure(fig, "p53-moment-arms")


# ---------------------------------------------------------------------------------------- downwash at the tail
def _section(ax, code, qc, chord, alpha_deg, zorder=4.0):
    """A NACA four-digit section with its quarter chord at qc (data), nose to the left, pitched nose-up
    by alpha_deg. Returns its leading and trailing edge."""
    th = math.radians(alpha_deg)
    o = (naca4(code) - np.array([0.25, 0.0])) * chord
    R = np.array([[math.cos(th), math.sin(th)], [-math.sin(th), math.cos(th)]])       # clockwise on the page
    xy = o @ R.T + np.asarray(qc, float)
    ax.add_patch(opaque(Polygon(xy, closed=True, fc=PART_FILL, ec=INK, lw=LW_OUTLINE * 0.7, joinstyle="round",
                                zorder=zorder)))
    u = np.array([math.cos(th), -math.sin(th)])                                      # leading edge to trailing edge
    return np.asarray(qc, float) - 0.25 * chord * u, np.asarray(qc, float) + 0.75 * chord * u


def downwash():
    """The wing turns the flow down, so the tail meets it at a smaller angle than the wing does."""
    al, ep = ALPHA_DRAWN, EPS_DRAWN
    fig, ax = canvas(7.0, 3.6)
    wqc = np.array([1.85, 2.75])
    arm, cw, ct = 2.3, 1.35, 0.72
    ua = np.array([math.cos(math.radians(al)), -math.sin(math.radians(al))])          # along the chords, aft
    ue = np.array([math.cos(math.radians(ep)), -math.sin(math.radians(ep))])          # the flow at the tail
    tqc = wqc + arm * ua
    wle, wte = _section(ax, "2412", wqc, cw, al)
    tle, tte = _section(ax, "0009", tqc, ct, al)
    # the wing: its angle of attack, between the direction of the free stream and the chord line
    R = 0.95
    line(ax, wle, wle + np.array([-R, 0.0]), "reference")
    line(ax, wle, wle - R * ua, "boundary")
    angle_arc(ax, wle, 0.72, 180.0 - al, 180.0, "$\\alpha$", dist=5)
    text(ax, wqc + np.array([0.42, 0.50]), "wing, at the angle\nof attack $\\alpha$", fs=FS_SMALL, color=STEEL)
    # the flow that reaches the tail: level ahead of the wing, turned down by the downwash angle behind it
    knee = wqc + np.array([0.35, 0.0])
    t0 = tle - 0.10 * ue
    y_up = t0[1] - (t0[0] - knee[0]) * ue[1] / ue[0]            # height of the level part
    Lv = 0.85
    v0 = np.array([wle[0] - R - 0.25, y_up])
    flow_arrow(ax, v0, v0 + np.array([Lv, 0.0]))
    text(ax, v0 + np.array([0.5 * Lv - 0.03, 0.0]), "free stream", direction=-90, dist=10, fs=FS_SMALL)
    t1 = t0 - Lv * ue
    xs = np.linspace(v0[0] + Lv, t1[0], 240)
    w = 0.10
    ys = y_up + ue[1] / ue[0] * w * np.log1p(np.exp((xs - knee[0]) / w))
    ax.plot(xs, ys, color=GRAY, lw=LW_THIN, zorder=2)
    flow_arrow(ax, t1, t0)
    text(ax, (knee[0] + 0.55, y_up - 0.50), "flow turned down\nby the wing", fs=FS_SMALL, color=STEEL)
    # the tail: the three directions, behind the trailing edge
    Rt, Re, Ra = 1.30, 1.15, 0.85                    # the two angles on two radii, so they read as two arcs
    line(ax, tte, tte + np.array([Rt, 0.0]), "reference")
    line(ax, tte, tte + Rt * ue, "reference")
    line(ax, tte, tte + (Ra + 0.15) * ua, "boundary")
    angle_arc(ax, tte, Re, -ep, 0.0, None)
    angle_arc(ax, tte, Ra, -al, -ep, None)
    m1, m2 = math.radians(ep / 2), math.radians((al + ep) / 2)
    text(ax, tte + (Rt + 0.06) * np.array([math.cos(m1), -math.sin(m1)]), "downwash angle, $\\varepsilon$", direction=0,
         dist=4, ha="left")
    callout(ax, tte + Ra * np.array([math.cos(m2), -math.sin(m2)]), "tail angle, $\\alpha - \\varepsilon$",
            at=tte + np.array([Rt + 0.10, -0.55]), ha="left", gap=3)
    text(ax, tqc + np.array([-0.05, -0.40]), "horizontal tail", fs=FS_SMALL, color=STEEL)
    # what is drawn: both chords at the same angle (no incidence), the flow at the tail turned by the downwash angle
    close_to(math.degrees(math.atan2(-(wte - wle)[1], (wte - wle)[0])), al, 1e-9, "wing chord at the drawn angle of attack")
    close_to(math.degrees(math.atan2(-(tte - tle)[1], (tte - tle)[0])), al, 1e-9, "tail chord parallel to the wing chord")
    close_to(float(ys[-1]), float(t1[1]), 0.01, "the turned flow line meets the arrow that reaches the tail")
    close_to(math.degrees(math.atan2(-(t0 - t1)[1], (t0 - t1)[0])), ep, 1e-9, "the flow reaches the tail turned down by the drawn downwash angle")
    assert 0.0 < ep < al and float(ys.min()) < wte[1] - 0.15, "the flow line passes below the wing"
    trim_canvas(fig)
    save_figure(fig, "p53-downwash")


# ----------------------------------------------------------------- the neutral point on the mean aerodynamic chord
def neutral_point_chord():
    """Aerodynamic center of the wing, the two centers of gravity and the neutral point along the chord, to scale."""
    v = _printed()
    xac, xn = GEO["x_ac"], N("x_np")
    fig, ax = canvas(6.6, xlim=(-0.09, 1.09), ylim=(-0.40, 0.27))
    sec = naca4("3414")
    ax.add_patch(opaque(Polygon(sec, closed=True, fc=PART_FILL, ec=INK, lw=LW_OUTLINE * 0.7, joinstyle="round", zorder=3)))
    ax.plot([0.0, 1.0], [0.0, 0.0], color=GRAY, lw=LW_THIN, zorder=3.5)
    for t in np.arange(0.0, 1.0001, 0.1):
        ax.plot([t, t], [-pt(ax, 2.5), pt(ax, 2.5)], color=GRAY, lw=0.7, zorder=3.5)
    text(ax, (0.0, 0.0), "0", direction=180, dist=7, fs=FS_SMALL)
    text(ax, (1.0, 0.0), "1", direction=0, dist=7, fs=FS_SMALL)
    text(ax, (0.0, 0.0), "leading\nedge", direction=-115, dist=22, fs=FS_SMALL, color=STEEL, ha="center", va="top")
    text(ax, (1.0, 0.0), "trailing\nedge", direction=90, dist=10, fs=FS_SMALL, color=STEEL, ha="center", va="bottom")
    text(ax, (0.76, -0.088), "fraction of the mean aerodynamic chord", fs=FS_SMALL, color=STEEL)
    # the four points on the chord line (small markers: the first three are 0.02 and 0.03 of the chord apart)
    ax.plot([xac], [0.0], "o", ms=4.5, mfc="white", mec=INK, mew=1.2, zorder=8)
    for name in LOADINGS:
        ax.plot([XCG[name]], [0.0], CG_MARKER[name], ms=4.5, color=line_kw(CG_SERIES[name])["color"], zorder=8)
    ax.plot([xn], [0.0], "D", ms=6.5, color=INK, zorder=8)
    callout(ax, (xac, 0.0), f"aerodynamic center\nof the wing, {v['x_ac']}", at=(0.215, 0.205), ha="right", fs=FS_SMALL, gap=5)
    callout(ax, (xn, 0.0), f"neutral point, {v['x_np']}", at=(0.50, 0.205), ha="left", fs=FS_SMALL, gap=5)
    # the static margin of each loading: from its center of gravity back to the neutral point
    rows = {"aft": -0.165, "fwd": -0.305}
    for name in LOADINGS:
        y = rows[name]
        dimension(ax, (XCG[name], y), (xn, y), None, extension=False)
        ax.plot([XCG[name], XCG[name]], [-pt(ax, 6), y - pt(ax, 4)], color=line_kw(CG_SERIES[name])["color"], lw=0.8,
                zorder=3.6)
        text(ax, (xn, y), f"{CG_NAMES[name]}: center of gravity at {v['xcg-' + name]},\n"
             f"static margin {v['x_np']} − {v['xcg-' + name]} = {v['SM-' + name]}", direction=0, dist=9, fs=FS_SMALL,
             ha="left", color=text_color(CG_SERIES[name]))
        close_to(xn - XCG[name], N(f"SM-{name}"), 1e-9, f"drawn static margin, {name}")
    ax.plot([xn, xn], [-pt(ax, 6), rows["fwd"] - pt(ax, 4)], color=INK, lw=0.8, zorder=3.6)
    assert xac < XCG["fwd"] < XCG["aft"] < xn < 1.0, "along the chord: aerodynamic center, the two centers of gravity, neutral point"
    close_to(float(sec[:, 0].max() - sec[:, 0].min()), 1.0, 1e-9, "the section is drawn one chord long")
    trim_canvas(fig)
    save_figure(fig, "p53-neutral-point")


# ------------------------------------------------------------------------ pitching moment against lift coefficient
def cm_lines():
    """The pitching moment against the lift coefficient for the two loadings, elevator neutral."""
    v = _printed()
    CL = np.linspace(0.0, 1.4, 141)
    fig, ax = data_axes(6.2, 4.0)
    fig.subplots_adjust(left=0.135, right=0.975, bottom=0.135, top=0.965)
    ax.set_xlim(*CL_AXIS); ax.set_ylim(-0.25, 0.10)
    ax.set_xticks(np.arange(0.0, 1.61, 0.2)); ax.set_yticks([-0.2, -0.1, 0.0, 0.1])
    ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f"))
    ax.set_xlabel("Lift coefficient, $C_L$")
    ax.set_ylabel("Pitching moment coefficient, $C_M$")
    ax.plot(CL_AXIS, [0.0, 0.0], color=GRAY, lw=LW_THIN, zorder=2)
    cm0 = float(cm_line(0.0, 0.0, XCG["fwd"]))
    ax.plot([0.0, 1.4], [cm0, cm0], zorder=3, **line_kw("boundary"))
    cm = {name: cm_line(CL, 0.0, XCG[name]) for name in LOADINGS}
    for name in LOADINGS:
        ax.plot(CL, cm[name], zorder=5, **line_kw(CG_SERIES[name]))
        c = aircraft_coeffs(XCG[name])
        x0 = cm0 / (-c["CMa"] / c["CLa"])
        ax.plot([x0], [0.0], CG_MARKER[name], ms=MS_POINT, color=line_kw(CG_SERIES[name])["color"], zorder=8)
        close_to(float(np.interp(x0, CL, cm[name])), 0.0, 1e-9, f"the marked trim point lies on the line, {name}")
        close_to(float(np.polyfit(CL, cm[name], 1)[0]), -(N("x_np") - XCG[name]), 5e-4, f"slope is minus the static margin, {name}")
        close_to(x0, num(v[f"CL-trim-{name}"]), 6e-4, f"printed trim lift coefficient, {name}")
    close_to(float(cm["fwd"][0]), float(cm["aft"][0]), 1e-12, "the two lines start at the same moment at zero lift")
    text(ax, (0.72, float(np.interp(0.72, CL, cm["aft"]))), f"{CG_NAMES['aft']}: slope −{v['SM-aft']}", direction=50,
         dist=10, fs=FS_SMALL, color=text_color(CG_SERIES["aft"]), ha="left", va="bottom")
    text(ax, (0.95, float(np.interp(0.95, CL, cm["fwd"]))), f"{CG_NAMES['fwd']}: slope −{v['SM-fwd']}", direction=-135,
         dist=9, fs=FS_SMALL, color=text_color(CG_SERIES["fwd"]), ha="right", va="top")
    text(ax, (0.88, cm0), "center of gravity at the neutral point: no slope", direction=90, dist=5, fs=FS_SMALL, color=STEEL)
    text(ax, (0.0, cm0), f"{v['CM-zero-lift']} at zero lift", direction=55, dist=7, fs=FS_SMALL, ha="left", va="bottom")
    close_to(cm0, num(v["CM-zero-lift"]), 5e-4, "the printed moment at zero lift")
    callout(ax, (num(v["CL-trim-fwd"]), 0.0), f"trim at $C_L$ = {v['CL-trim-fwd']}", at=(0.03, -0.07), ha="left",
            fs=FS_SMALL, gap=6)
    callout(ax, (num(v["CL-trim-aft"]), 0.0), f"trim at $C_L$ = {v['CL-trim-aft']}", at=(0.46, 0.028), ha="left",
            fs=FS_SMALL, gap=6)
    text(ax, (1.57, 0.086), "nose up", fs=FS_SMALL, ha="right", color=STEEL)
    text(ax, (0.03, -0.235), "nose down", fs=FS_SMALL, ha="left", color=STEEL)
    save_figure(fig, "p53-cm-lines")


# --------------------------------------------------------------------------------------------- the scissor plot
def scissor_plot():
    """Tail area ratio that each limit needs against the position of the center of gravity."""
    v = _printed()
    r = GEO["St_S"]
    lo, hi = GEO["SM_band"]
    x = np.linspace(SCISSOR_X[0], SCISSOR_X[1], 751)
    sc = scissor(x)
    band = scissor(x, SM=hi)["stability"]
    lim = cg_limits()
    xs, rs = smallest_tail()
    top = SCISSOR_TOP
    fig, ax = data_axes(6.5, 4.5)
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.125, top=0.97)
    ax.set_xlim(*SCISSOR_X); ax.set_ylim(0.0, top)
    ax.set_xticks([-0.1, 0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6]); ax.set_yticks([0.0, 0.1, 0.2, 0.3, 0.4])
    ax.set_xlabel("Center of gravity, $\\bar{x}_{\\mathrm{cg}}$, fraction of the mean aerodynamic chord")
    ax.set_ylabel("Tail area ratio, $S_t/S$")
    need = np.maximum.reduce([sc["stability"], sc["stall"], sc["rotation"], np.zeros_like(x)])
    ax.fill_between(x, np.minimum(need, top), top, color=HIGHLIGHT, lw=0, zorder=0.6)
    inside = band >= sc["rotation"]                    # the upper edge of the band, where the tail meets the other limits
    ax.plot(x[inside], band[inside], zorder=3, **line_kw("boundary"))
    ax.plot(x, sc["stall"], zorder=4, **line_kw(4))
    ax.plot(x, sc["rotation"], zorder=4, **line_kw(3))
    ax.plot(x, sc["stability"], zorder=5, **line_kw(0))
    # the chosen tail: the allowed range and the two loadings
    ax.plot([lim["fwd"], lim["aft"]], [r, r], color=INK, lw=2.6, solid_capstyle="butt", zorder=6)
    for xe in (lim["fwd"], lim["aft"]):
        ax.plot([xe, xe], [r - 0.008, r + 0.008], color=INK, lw=1.6, zorder=6)
    up = 0.024                                         # the two loadings just above the bar, each on a short drop line
    for name in LOADINGS:
        col = line_kw(CG_SERIES[name])["color"]
        ax.plot([XCG[name], XCG[name]], [r, r + up], color=col, lw=1.2, zorder=7)
        ax.plot([XCG[name]], [r + up], CG_MARKER[name], ms=MS_POINT, color=col, zorder=8)
    # the values the text reads along the bar: its two ends and where the top of the band crosses it
    xb = N("x_np") - hi
    ax.plot([xb, xb], [r - 0.008, r + 0.008], color=INK, lw=1.2, zorder=6)
    text(ax, (lim["fwd"], r), v["xcg-limit-fwd"], direction=-140, dist=9, fs=FS_SMALL, ha="right", va="top")
    text(ax, (xb + 0.007, r - 0.008), v["xcg-band-fwd"], fs=FS_SMALL, ha="left", va="top", backing=HIGHLIGHT)
    text(ax, (lim["aft"] + 0.017, r - 0.013), v["xcg-band-aft"], fs=FS_SMALL, ha="left")
    ax.plot([xs], [rs], "o", ms=MS_POINT, mfc="white", mec=INK, mew=1.6, zorder=8)
    text(ax, (-0.01, 0.158), "takeoff rotation", fs=FS_SMALL, color=text_color(3))
    text(ax, (0.135, 0.030), f"stability,\nstatic margin {v['SM-lo']}", fs=FS_SMALL, ha="right")
    text(ax, (0.50, float(np.interp(0.50, x, sc["stall"]))), "stall recovery", direction=-50, dist=10, fs=FS_SMALL,
         color=text_color(4), ha="left", va="top")
    text(ax, (0.36, float(np.interp(0.36, x, band))), f"static margin {v['SM-hi']}", direction=135, dist=8, fs=FS_SMALL,
         color=STEEL, ha="right", va="bottom", backing=HIGHLIGHT)
    text(ax, (0.144, r), f"chosen tail, {v['St_S']}", direction=90, dist=6, fs=FS_SMALL, backing=HIGHLIGHT)
    text(ax, (0.045, 0.345), "tail large enough\nfor the three limits", fs=FS_SMALL, backing=HIGHLIGHT)
    callout(ax, (xs, rs), f"smallest tail:\n{v['small-r']} at {v['small-x']}", at=(0.105, 0.078), ha="right", fs=FS_SMALL, gap=6)
    # the two loadings, named in a key
    for k, name in enumerate(LOADINGS):
        yk = 0.075 - 0.032 * k
        ax.plot([0.435], [yk], CG_MARKER[name], ms=MS_POINT, color=line_kw(CG_SERIES[name])["color"], zorder=8)
        text(ax, (0.435, yk), f"{CG_NAMES[name]}, {v['xcg-' + name]}", direction=0, dist=9, fs=FS_SMALL, ha="left",
             color=text_color(CG_SERIES[name]))
    # what is drawn is what the page prints
    for name in LOADINGS:
        s1 = scissor(XCG[name])
        assert r > max(float(s1[k]) for k in s1), f"the chosen tail is above the three limits, {name}"
    close_to(lim["aft"], N("x_np") - lo, 1e-3, "the aft end of the range is the neutral point less the lowest margin")
    close_to(float(np.interp(lim["fwd"], x, sc["rotation"])), r, 1e-3, "the forward end of the range lies on the rotation curve")
    close_to(float(np.interp(xs, x, sc["rotation"])), rs, 1e-3, "the smallest tail lies on the rotation curve")
    close_to(float(np.interp(xs, x, sc["stability"])), rs, 1e-3, "the smallest tail lies on the stability curve")
    close_to(float(np.interp(N("x_np") - hi, x, band)), r, 1e-3, "the margin is at the top of the band where the dashed curve meets the chosen tail")
    assert np.all(np.diff(sc["stability"]) > 0) and np.all(np.diff(sc["rotation"]) < 0)
    save_figure(fig, "p53-scissor")


def make_all():
    moment_contributions()
    moment_arms()
    downwash()
    neutral_point_chord()
    cm_lines()
    scissor_plot()


ARMS = (0.45, 0.55, 0.70)                         # m, the tail arms compared at the same neutral point


def tail_pairs():
    """The section on area or arm: the tail area that keeps the neutral point of the page at each tail
    arm of ARMS, from the printed values of the example."""
    v, d = {}, N("x_np") - GEO["x_ac"]
    k, aW, mac, S = N("aT-eff"), N("aW"), N("mac"), N("S")
    v["pair-d"] = fmt_dec(d, 3)
    for i, l in enumerate(ARMS):
        f = num(fmt_dec(l / mac, 2))
        r = d * aW / (k * (f - d))                                  # neutral point equation solved for St/S
        v[f"pair-l-{i}"] = fmt_dec(l, 2)
        v[f"pair-r-{i}"] = fmt_dec(r, 2)
        wet = 2.0 * 1.02 * r * S                                    # both sides, as in the drag build-up
        v[f"pair-wet-{i}"] = fmt_dec(wet, 2)
        v[f"pair-VH-{i}"] = fmt_dec(r * f, 2)
        v[f"pair-lf-{i}"] = fmt_dec(GEO["l_f"] + l - GEO["l_t"], 2)
        v[f"pair-cmq-{i}"] = fmt_dec(2.0 * r * f * f * N("aT"), 1)  # magnitude; the derivative is negative
    assert v["pair-r-1"] == fmt_dec(GEO["St_S"], 2), "the middle pair is the tail of the example"
    # the longest arm against the present one: what the fuselage adds and what the tail saves
    dl = ARMS[2] - ARMS[1]
    more, less = math.pi * GEO["d_f"] * dl, num(v["pair-wet-1"]) - num(v["pair-wet-2"])
    v["pair-dl"], v["pair-df"], v["pair-wetf"] = fmt_dec(dl, 2), fmt_dec(GEO["d_f"], 2), fmt_dec(more, 2)
    assert 1.6 < more / less < 2.0, "the fuselage adds almost twice what the tail saves"
    return v


def values():
    """Every number page 5.3 prints."""
    record_all(TAG, _printed())
    record_all(TAG, tail_pairs())
    for key in ("cube_mass_g", "payload_cubes_min"):                # the RFP box
        record(TAG, key, str(RFP[key]))

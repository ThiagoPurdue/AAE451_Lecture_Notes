"""Figures and values of 5.4 Trim and trim drag (notes/chapter-5/trim.md).

The elevator that trims the invented survey aircraft at each lift coefficient, for its two
loadings, and the drag that the balance costs. Every number is invented for these notes
(chapter_5/example.py), except the section coefficients of the wing airfoil, which are
published data (AIRFOILS there). None is a given of the course RFP or a value of an aircraft
designed for it.

values() records each printed step. A later step uses the digits printed before it, so a
reader who redoes the step with the printed numbers gets the printed result
(scripts/check_chains.py checks this on the page). The figures are drawn from the equations
of chapter_5/example.py at full precision, and each figure function asserts that the point
it marks is the one the page prints.
"""
from chapter_5.style import *
from chapter_5.example import (EX, GEO, SEC, AIRFOILS, B, N, num, tau, aircraft_coeffs, trim_solve, trim, cm_line,
                               tail_lift, cd_clean, cd_trim, ld_max_trim, cg_elevator_stop, cg_limits)
from chapter_2.drawing2 import naca4

TAG = "p54"
XF, XA = GEO["x_cg"]                      # forward (camera on board) and aft (camera removed)
CLMAX = EX["CLmax"]
DE_LINES = (2.0, 0.0, -4.0, -8.0)         # deg, the elevator angles of the trim diagram
DEG = 180.0 / math.pi
XMAX = 1.6                                # right end of the lift coefficient axis of the three plots
CG_MARKER = {"fwd": "s", "aft": "^"}      # the two loadings as points: a square and a triangle (as on page 5.3)
RESERVE = 5.0                             # deg of up elevator kept in reserve in the forward-limit example
DD = 15.0                                 # deg, the elevator angle drawn in the sign figure
Y_ENV = (-30.0, 20.0)                     # axis of the trim envelope, deg
Y_DIA = (-0.30, 0.30)                     # axis of the trim diagram
Y_DCD = 0.0006                            # top of the trim drag axis
_MEMO = {}


def _trim_drag(CL, xcg, cm0=None):
    """Trim drag coefficient, the trimmed polar less the clean one, at full precision. cm0
    replaces the section pitching moment of the example's airfoil (for the comparison with a
    section of more camber)."""
    g = GEO
    cm0 = SEC["Cm0"] if cm0 is None else cm0
    CL = np.asarray(CL, float)
    r = g["St_S"]
    clt = (cm0 + CL * (xcg - g["x_ac"])) / N("VH")
    clw = CL - r * clt
    eps = g["kappa"] * clw / (math.pi * EX["AR"])
    return N("K") * (clw ** 2 - CL ** 2) + r * clt ** 2 / (math.pi * g["e_t"] * g["AR_t"]) + r * clt * eps


def _uni(s):
    """A printed number with the minus sign of running text."""
    return s.replace("-", "−")


def _printed():
    """The printed chain of the page: every value as a string, each from the printed digits before it."""
    if "v" in _MEMO:
        return dict(_MEMO["v"])
    g, x, v = GEO, EX, {}
    for k in ("aW", "aT", "dw", "VH", "St_S", "x_ac", "xcg-fwd", "xcg-aft", "AR", "AR_t", "kappa", "K", "CD0",
              "CL_cr", "CD_cr", "LD_cr", "CL_LDmax", "SM-fwd", "WS", "V_cr"):
        v[k] = B[k]
    r, xac, xcg = g["St_S"], g["x_ac"], XF
    aW, aT, dw, VH = N("aW"), N("aT"), N("dw"), N("VH")
    # ---- the section of the wing and the settings of the example
    v["airfoil"] = g["airfoil"]
    v["Cl0"] = fmt_dec(SEC["Cl0"], 2); v["cla"] = B["cla"]; v["Cm0"] = fmt_dec(SEC["Cm0"], 3)
    v["iw"] = fmt_dec(g["iw_deg"], 0); v["it"] = fmt_dec(g["it_deg"], 0)
    v["E"] = fmt_dec(g["E"], 2)
    v["de-up"] = fmt_dec(-g["de_lim"][0], 0); v["de-down"] = fmt_dec(g["de_lim"][1], 0)
    v["e_t"] = fmt_dec(g["e_t"], 2)
    v["CLmax"] = fmt_dec(CLMAX, 1)
    v["rho"] = fmt_dec(x["rho"], 3)
    # ---- control effectiveness of the elevator
    v["cos-theta"] = fmt_dec(2.0 * g["E"] - 1.0, 2)
    v["theta"] = fmt_dec(math.acos(num(v["cos-theta"])), 3)
    v["sin-theta"] = fmt_dec(math.sin(num(v["theta"])), 3)
    v["visc"] = fmt_dec(g["tau_visc"], 2)
    v["tau-ideal"] = fmt_dec(1.0 - (num(v["theta"]) - num(v["sin-theta"])) / math.pi, 3)
    v["tau_e"] = fmt_dec(g["tau_visc"] * (1.0 - (num(v["theta"]) - num(v["sin-theta"])) / math.pi), 3)
    te = num(v["tau_e"])
    v["it-per-de"] = fmt_dec(1.0 / te, 2)
    # ---- lift and moment at zero fuselage angle
    v["alpha0"] = fmt_dec(-SEC["Cl0"] / SEC["Cla"], 4)
    a0 = num(v["alpha0"])
    v["alpha0-deg"] = fmt_dec(a0 * DEG, 2)
    v["CL0W"] = fmt_dec(aW * (math.radians(g["iw_deg"]) - a0), 3)
    CL0W = num(v["CL0W"])
    v["eps0"] = fmt_dec(g["kappa"] * CL0W / (math.pi * x["AR"]), 4)
    eps0 = num(v["eps0"])
    v["eps0-deg"] = fmt_dec(eps0 * DEG, 2)
    v["CL0T"] = fmt_dec(aT * (math.radians(g["it_deg"]) - eps0), 3)
    CL0T = num(v["CL0T"])
    v["CL0"] = fmt_dec(CL0W + r * CL0T, 3)
    CL0 = num(v["CL0"])
    v["CM0"] = fmt_dec(SEC["Cm0"] + CL0 * (xcg - xac) - CL0T * VH, 4)
    # ---- slopes and elevator derivatives
    v["CLa"] = fmt_dec(aW + r * aT * (1.0 - dw), 2)
    CLa = num(v["CLa"])
    v["CMa"] = fmt_dec(CLa * (xcg - xac) - aT * (1.0 - dw) * VH, 3)
    v["CLde"] = fmt_dec(r * aT * te, 3)
    v["CMde"] = fmt_dec(aT * te * (r * (xcg - xac) - VH), 3)
    c = _coeffs(v)
    # ---- the trim solution at cruise, forward center of gravity
    v["den"] = fmt_dec(c["CLa"] * c["CMde"] - c["CLde"] * c["CMa"], 3)
    den = num(v["den"])

    def solve(CL):
        alpha = (c["CM0"] * c["CLde"] + c["CMde"] * (CL - c["CL0"])) / den
        de = -(c["CM0"] * c["CLa"] + c["CMa"] * (CL - c["CL0"])) / den
        return alpha, de
    a, d = solve(N("CL_cr"))
    v["alpha-cr"] = fmt_dec(a, 5); v["alpha-cr-deg"] = fmt_dec(num(v["alpha-cr"]) * DEG, 2)
    v["de-cr"] = fmt_dec(d, 5); v["de-cr-deg"] = fmt_dec(num(v["de-cr"]) * DEG, 2)
    # elevator neutral: the lift coefficient and the speed at which the aircraft trims
    v["CL-neutral"] = fmt_dec(c["CL0"] - c["CM0"] * c["CLa"] / c["CMa"], 3)
    v["V-neutral"] = fmt_dec(math.sqrt(2.0 * g["WS"] / (x["rho"] * num(v["CL-neutral"]))), 1)
    # ---- the trim envelope
    a, d = solve(CLMAX)
    v["de-max"] = fmt_dec(d, 4); v["de-max-deg"] = fmt_dec(num(v["de-max"]) * DEG, 2)
    v["de-left"] = fmt_dec(-g["de_lim"][0] + num(v["de-max-deg"]), 1)
    v["de-max-aft-deg"] = fmt_dec(float(trim(CLMAX, XA)[1]), 2)
    v["de-zero-deg"] = fmt_dec(float(trim(0.0, XF)[1]), 1)
    for name, xc in (("fwd", XF), ("aft", XA)):                    # degrees of up elevator per unit of lift coefficient
        v[f"slope-{name}"] = fmt_dec(float(trim(0.0, xc)[1] - trim(1.0, xc)[1]), 1)
    # the forward limit that the elevator travel gives, and the rotation limit of page 5.3
    v["cg-stop"] = fmt_dec(cg_elevator_stop(), 2)
    v["de-reserve"] = fmt_dec(RESERVE, 0)
    v["de-usable"] = fmt_dec(-g["de_lim"][0] - RESERVE, 0)
    v["cg-stop-res"] = fmt_dec(cg_elevator_stop(RESERVE), 2)
    v["cg-rot"] = fmt_dec(cg_limits()["fwd"], 2)
    # ---- the trim diagram
    v["dCM-dCL"] = fmt_dec(c["CMa"] / c["CLa"], 3)
    v["CM-zero-lift"] = fmt_dec(c["CM0"] - c["CMa"] * c["CL0"] / c["CLa"], 3)
    # ---- trim drag at cruise, forward center of gravity
    CLc, K, CD0 = N("CL_cr"), N("K"), N("CD0")
    v["CLT-cr"] = fmt_dec((SEC["Cm0"] + CLc * (xcg - xac)) / VH, 3)
    CLT = num(v["CLT-cr"])
    v["CLW-cr"] = fmt_dec(CLc - r * CLT, 3)
    CLW = num(v["CLW-cr"])
    v["eps-cr"] = fmt_dec(g["kappa"] * CLW / (math.pi * x["AR"]), 4)
    eps = num(v["eps-cr"])
    v["eps-cr-deg"] = fmt_dec(eps * DEG, 2)
    v["CDi-clean"] = fmt_dec(K * CLc ** 2, 5)
    v["CDi-wing"] = fmt_dec(K * CLW ** 2, 5)
    v["dCDi-wing"] = fmt_dec(num(v["CDi-wing"]) - num(v["CDi-clean"]), 5)
    v["CDi-tail"] = fmt_dec(r * CLT ** 2 / (math.pi * g["e_t"] * g["AR_t"]), 5)
    v["CD-tilt"] = fmt_dec(r * CLT * eps, 5)
    v["CD-trim-cr"] = fmt_dec(CD0 + num(v["CDi-wing"]) + num(v["CDi-tail"]) + num(v["CD-tilt"]), 4)
    v["dCD-cr"] = fmt_dec(num(v["CD-trim-cr"]) - N("CD_cr"), 4)
    v["dCD-counts"] = fmt_dec(1e4 * num(v["dCD-cr"]), 0)
    v["dCD-pct"] = fmt_dec(100.0 * num(v["dCD-cr"]) / N("CD_cr"), 0)
    v["LD-trim-cr"] = fmt_dec(CLc / num(v["CD-trim-cr"]), 1)
    v["dCD-cr-aft"] = fmt_dec(float(_trim_drag(CLc, XA)), 4)
    # the tail load: what the airfoil needs, and its value at the maximum lift coefficient
    v["CLT-zero"] = fmt_dec(SEC["Cm0"] / VH, 3)
    v["CLT-max"] = fmt_dec((SEC["Cm0"] + CLMAX * (xcg - xac)) / VH, 3)
    v["CLT-max-aft"] = fmt_dec((SEC["Cm0"] + CLMAX * (XA - xac)) / VH, 3)
    v["xcg-no-load"] = fmt_dec(xac - SEC["Cm0"] / CLMAX, 3)
    # the same aircraft with the section of the highest lift in the airfoil table of page 5.1
    cm_hi = AIRFOILS["Selig S1223"][1]
    v["Cm0-high"] = fmt_dec(cm_hi, 3)
    v["CLT-high"] = fmt_dec((cm_hi + CLc * (xcg - xac)) / VH, 3)
    v["CLT-ratio"] = fmt_dec(num(v["CLT-high"]) / CLT, 1)
    v["dCD-high"] = fmt_dec(float(_trim_drag(CLc, XF, cm_hi)), 4)
    # ---- the trimmed polar
    ld, cl = ld_max_trim(XF)
    # the maximum lift-to-drag ratios with two decimals: the clean one from the printed K and CD0
    v["LDmax-clean"] = fmt_dec(1.0 / (2.0 * math.sqrt(K * CD0)), 2)
    v["LDmax-trim"] = fmt_dec(ld, 2); v["CL-LDmax-trim"] = fmt_dec(cl, 2)
    v["LDmax-trim-aft"] = fmt_dec(ld_max_trim(XA)[0], 2)
    v["LD-loss-pct"] = fmt_dec(100.0 * (num(v["LDmax-clean"]) - num(v["LDmax-trim"])) / num(v["LDmax-clean"]), 1)
    # ---- values that only the alt texts and the captions of the figures give
    v["alt-dd"] = fmt_dec(DD, 0)
    v["alt-tau-ideal-half"] = fmt_dec(tau(0.5, 1.0), 2); v["alt-tau-half"] = fmt_dec(tau(0.5), 2)
    v["alt-eff-xmax"] = "0.5"
    v["alt-xmax"] = fmt_dec(XMAX, 1)
    v["alt-env-lo"] = fmt_dec(-Y_ENV[0], 0); v["alt-env-hi"] = fmt_dec(Y_ENV[1], 0)
    v["alt-dia-lo"] = fmt_dec(-Y_DIA[0], 1); v["alt-dia-hi"] = fmt_dec(Y_DIA[1], 1)
    for d in DE_LINES:
        cl = c["CL0"] - (c["CM0"] * c["CLa"] + math.radians(d) * den) / c["CMa"]
        v[f"alt-cross-{d:g}"] = fmt_dec(cl, 2)
        v[f"alt-de-{d:g}"] = fmt_dec(abs(d), 0)
    v["alt-dcd-top"] = fmt_dec(Y_DCD, 4)
    v["alt-dCD-zero"] = fmt_dec(float(_trim_drag(0.0, XF)), 4)
    v["alt-dCD-max-fwd"] = fmt_dec(float(_trim_drag(CLMAX, XF)), 4)
    v["alt-dCD-max-aft"] = fmt_dec(float(_trim_drag(CLMAX, XA)), 5)
    _MEMO["v"] = dict(v)
    return v


def _coeffs(v):
    """The six printed coefficients of the forward loading as numbers, for trim_solve()."""
    return {k: num(v[k]) for k in ("CL0", "CLa", "CLde", "CM0", "CMa", "CMde")}


def _axes(ylabel, zero=True):
    """Data axes of the plots against the lift coefficient, with a thin gray zero line."""
    fig, ax = data_axes(6.5, 4.2)
    fig.subplots_adjust(left=0.125, right=0.975, bottom=0.13, top=0.97)
    ax.set_xlim(0.0, XMAX)
    ax.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6])
    ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f"))
    ax.set_xlabel("Lift coefficient, $C_L$")
    ax.set_ylabel(ylabel)
    if zero:
        ax.plot([0.0, XMAX], [0.0, 0.0], color=GRAY, lw=LW_THIN, zorder=2)
    return fig, ax


def _stall_line(ax, y0, y1, y, two_lines=False):
    """The maximum lift coefficient of the example as a thin vertical line, named in words at height y."""
    v = _printed()
    ax.plot([CLMAX, CLMAX], [y0, y1], color=GRAY, lw=LW_THIN, ls=(0, (4, 3)), zorder=2)
    sep = "\n" if two_lines else " "
    text(ax, (CLMAX, y), f"maximum lift coefficient,{sep}$C_{{L,\\mathrm{{max}}}}$ = {v['CLmax']}", direction=180, dist=6,
         ha="right")


def _color(name):
    return line_kw(CG_SERIES[name])["color"]


def _part(ax, pts, fill=PART_FILL, lw=LW_OUTLINE, zorder=3.0, hatch=None):
    return opaque(ax.add_patch(Polygon(np.asarray(pts, float), closed=True, fc=fill, ec=INK, lw=lw, hatch=hatch,
                                       joinstyle="round", zorder=zorder)))


def _rot(deg):
    c_, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return np.array([[c_, -s_], [s_, c_]])


DASHDOT = (0, (7.0, 2.2, 1.4, 2.2))


def elevator_sign():
    """A tail section with its elevator deflected trailing edge down: the chords, the sign and the added lift."""
    E, dd = GEO["E"], DD                                    # elevator chord fraction; drawn deflection, deg
    xh = 1.0 - E
    hinge = np.array([xh, 0.0])
    fig, ax = canvas(6.0, xlim=(-0.46, 2.05), ylim=(-0.70, 0.52))
    sec = naca4("0009", n=120)
    up = sec[: len(sec) // 2 + 1]                           # upper surface, trailing edge to leading edge
    th = float(np.interp(xh, up[::-1, 0], up[::-1, 1]))     # half thickness at the hinge
    fixed = np.array([q for q in sec if q[0] <= xh - 1.6 * th])
    a = np.linspace(math.pi / 2.0, 3.0 * math.pi / 2.0, 19)  # the round nose of the elevator, about the hinge
    nose = np.column_stack([xh + th * np.cos(a), th * np.sin(a)])
    rear_up = np.array([q for q in up if q[0] > xh])        # trailing edge to the hinge, upper
    rear_lo = rear_up[::-1] * np.array([1.0, -1.0])
    moving = (np.vstack([rear_up, nose, rear_lo]) - hinge) @ _rot(-dd).T + hinge
    _part(ax, fixed, zorder=4)
    _part(ax, moving, fill=SURFACE_FILL, zorder=3, hatch=HATCH_SURFACE, lw=LW_OUTLINE * 0.8)
    u = _rot(-dd) @ np.array([1.0, 0.0])
    te = hinge + E * u
    # the chord line of the tail, extended behind the trailing edge, and the chord line of the elevator
    ax.plot([-0.06, 1.34], [0.0, 0.0], color=GRAY, lw=LW_THIN, ls=DASHDOT, zorder=5)
    R = 0.64
    ax.plot([xh, xh + R * u[0]], [0.0, R * u[1]], color=GRAY, lw=LW_THIN, ls=DASHDOT, zorder=5)
    ax.plot([xh], [0.0], "o", ms=3.2, color=INK, zorder=6)
    angle_arc(ax, hinge, 0.56, 0.0, -dd, None, arrow_end=True)
    text(ax, (xh + 0.69, -0.105), "elevator angle, $\\delta_e$:\npositive trailing edge down", direction=0, dist=0,
         fs=FS_SMALL, ha="left", va="center")
    text(ax, (1.34, 0.0), "chord line of the tail", direction=90, dist=5, fs=FS_SMALL, ha="right")
    text(ax, (xh - 0.02, th), "hinge", direction=110, dist=6, fs=FS_SMALL, ha="right")
    dimension(ax, (0.0, 0.0), (1.0, 0.0), "chord of the tail section, $c$", offset=-0.50, fs=FS_SMALL)
    dimension(ax, hinge, te, None, offset=-0.15)
    mid = 0.5 * (hinge + te) + 0.15 * np.array([u[1], -u[0]])
    text(ax, mid, "elevator chord, $c_f$", direction=-105, dist=6, fs=FS_SMALL, ha="right", va="top")
    kind_arrow(ax, (0.36, 0.075), (0.36, 0.36), "force", "added tail lift", fs=FS_SMALL)
    flow_arrow(ax, (-0.42, 0.0), (-0.12, 0.0))
    text(ax, (-0.27, 0.0), "airflow", direction=90, dist=11, fs=FS_SMALL)
    close_to(float(np.hypot(*(te - hinge))), E, 1e-9, "the drawn elevator chord is the example's fraction")
    close_to(math.degrees(math.atan2(-te[1], te[0] - xh)), dd, 1e-9, "the drawn deflection")
    assert te[1] < 0.0 and dd <= GEO["de_lim"][1], "a positive deflection is drawn trailing edge down, inside the travel"
    trim_canvas(fig)
    save_figure(fig, "p54-elevator-sign")


def incidences():
    """Side view: the reference line of the fuselage, the two incidences and the angle of attack, all positive."""
    al, iw, it = 14.0, 13.0, 14.0                           # drawn angles, deg: enlarged, no value is printed
    Lf, hf, hb = 3.8, 0.10, 0.03                            # length, half height of the body and of its tail boom
    fig, ax = canvas(6.4, xlim=(-2.45, 4.40), ylim=(-0.98, 0.66))
    x = np.linspace(0.0, Lf, 161)
    h = np.where(x < 0.40, hf * np.sqrt(np.clip(1.0 - ((0.40 - x) / 0.40) ** 2, 0.0, 1.0)),
                 np.where(x < 2.0, hf, np.where(x < 2.4, hf + (hb - hf) * (x - 2.0) / 0.4, hb)))
    _part(ax, np.vstack([np.column_stack([x, h]), np.column_stack([x[::-1], -h[::-1]])]), zorder=3, lw=LW_OUTLINE * 0.8)

    def section(code, chord, pivot, inc, z):
        """A section of the given chord, turned leading edge up by inc about its quarter chord at `pivot`."""
        o = (naca4(code, n=80) - np.array([0.25, 0.0])) * chord
        _part(ax, o @ _rot(-inc).T + pivot, zorder=z, lw=LW_OUTLINE * 0.8)
        return _rot(-inc) @ np.array([-1.0, 0.0])          # unit vector along the chord line, toward the leading edge

    pw, pt = np.array([1.50, 0.0]), np.array([3.36, 0.0])
    cw, ct = 1.0, 0.56
    uw = section("4412", cw, pw, iw, 4.0)
    ut = section("0009", ct, pt, it, 4.1)
    # the reference line of the fuselage, and the chord lines extended ahead of the leading edges
    ax.plot([-0.78, Lf + 0.25], [0.0, 0.0], color=INK, lw=LW_THIN, ls=DASHDOT, zorder=6)
    ends = {}
    for name, p_, u_, c_, r_ in (("w", pw, uw, cw, 1.36), ("t", pt, ut, ct, 1.06)):
        q0, q1 = p_ - 0.75 * c_ * u_, p_ + r_ * u_
        ax.plot([q0[0], q1[0]], [q0[1], q1[1]], color=GRAY, lw=LW_THIN, ls=DASHDOT, zorder=6)
        ends[name] = q1
    angle_arc(ax, pw, 1.20, 180.0, 180.0 - iw, None, arrow_end=True)
    angle_arc(ax, pt, 0.90, 180.0, 180.0 - it, None, arrow_end=True)
    text(ax, ends["w"], "wing incidence, $i_w$", direction=90, dist=5, fs=FS_SMALL, ha="center")
    text(ax, ends["t"], "tail incidence, $i_t$", direction=90, dist=5, fs=FS_SMALL, ha="center")
    callout(ax, pw - 0.50 * cw * uw, "chord line\nof the wing", at=(1.45, -0.66), fs=FS_SMALL, ha="center")
    callout(ax, (2.62, 0.0), "reference line\nof the fuselage", at=(2.62, -0.66), fs=FS_SMALL, ha="center")
    callout(ax, pt - 0.48 * ct * ut, "chord line\nof the tail", at=(3.86, -0.66), fs=FS_SMALL, ha="center")
    # the airflow, at the angle of attack to the reference line
    w = -(_rot(al) @ np.array([1.0, 0.0]))                  # from the nose toward the oncoming air
    ax.plot([0.0, 0.80 * w[0]], [0.0, 0.80 * w[1]], color=GRAY, lw=LW_THIN, zorder=6)
    angle_arc(ax, (0.0, 0.0), 0.70, 180.0, 180.0 + al, None, arrow_end=True)
    text(ax, (-0.71, -0.085), "angle of attack, $\\alpha$", direction=180, dist=9, fs=FS_SMALL, ha="right")
    f0 = np.array([-1.55, -0.66])
    flow_arrow(ax, f0, f0 - 0.62 * w)
    text(ax, f0 - 0.62 * w, "airflow", direction=0, dist=7, fs=FS_SMALL, ha="left")
    assert uw[1] > 0.0 and ut[1] > 0.0 and w[1] < 0.0, "both incidences and the angle of attack are drawn positive"
    trim_canvas(fig)
    save_figure(fig, "p54-incidences")


def effectiveness():
    """Control effectiveness against the chord fraction of the surface, with the example's elevator."""
    v = _printed()
    E = GEO["E"]
    fig, ax = data_axes(6.5, 4.2)
    fig.subplots_adjust(left=0.10, right=0.975, bottom=0.13, top=0.97)
    f = np.linspace(0.0, 0.5, 401)
    ideal = np.array([tau(q, 1.0) for q in f])
    real = np.array([tau(q) for q in f])
    ax.set_xlim(0.0, 0.5); ax.set_ylim(0.0, 1.0)
    ax.set_xticks([0.0, 0.1, 0.2, 0.3, 0.4, 0.5]); ax.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.xaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f"))
    ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f"))
    ax.set_xlabel("Chord of the control surface over chord of the section, $c_f/c$")
    ax.set_ylabel("Control effectiveness, $\\tau$")
    ax.plot(f, ideal, zorder=4, **line_kw(3))
    ax.plot(f, real, zorder=5, **line_kw(0))
    te = num(v["tau_e"])
    ax.plot([E, E], [0.0, te], color=GRAY, lw=LW_THIN, ls=(0, (4, 3)), zorder=2)
    ax.plot([0.0, E], [te, te], color=GRAY, lw=LW_THIN, ls=(0, (4, 3)), zorder=2)
    ax.plot([E], [te], "o", ms=MS_POINT, color=INK, zorder=8)
    text(ax, (E, te), f"elevator of the example:\nchord fraction {v['E']}, $\\tau_e$ = {v['tau_e']}", direction=-45,
         dist=10, fs=FS_SMALL, ha="left", va="top")
    text(ax, (0.36, float(np.interp(0.36, f, ideal))), "thin airfoil theory", direction=135, dist=9, fs=FS_SMALL,
         color=text_color(3), ha="right", va="bottom")
    text(ax, (0.14, float(np.interp(0.14, f, real))), f"with the factor {v['visc']}", direction=-60, dist=14,
         fs=FS_SMALL, color=text_color(0), ha="left", va="top")
    close_to(tau(E), te, 0.0006, "the marked point is the printed effectiveness")
    close_to(tau(E, 1.0), num(v["tau-ideal"]), 0.0006, "thin airfoil theory at the example's chord fraction")
    close_to(float(ideal[-1]), num(v["alt-tau-ideal-half"]), 0.006, "the end of the upper curve, as the alt text gives it")
    close_to(float(real[-1]), num(v["alt-tau-half"]), 0.006, "the end of the lower curve, as the alt text gives it")
    assert min(np.diff(real)) > 0 and ideal.max() < 1.0, "a longer chord gives more, and never more than 1"
    assert real[200] / real[-1] > 0.5 * 1.2, "the first half of the chord gives well over half of the effect"
    save_figure(fig, "p54-effectiveness")


def trim_envelope():
    """Elevator to trim against lift coefficient for the two loadings, with the travel limits."""
    v = _printed()
    up, down = GEO["de_lim"]
    y0, y1 = Y_ENV
    fig, ax = _axes("Elevator to trim, $\\delta_e$, degrees")
    CL = np.linspace(0.0, CLMAX, 141)
    ax.set_ylim(y0, y1)
    ax.set_yticks([-30, -20, -10, 0, 10, 20])
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda y, _: f"{y:g}".replace("-", "−")))
    de = {}
    for name, xc in (("fwd", XF), ("aft", XA)):
        de[name] = trim(CL, xc)[1]
        ax.plot(CL, de[name], zorder=5, **line_kw(CG_SERIES[name]))
    for lim, s, d in ((up, f"travel limit, {v['de-up']}° up", 90), (down, f"travel limit, {v['de-down']}° down", -90)):
        ax.plot([0.0, XMAX], [lim, lim], color=INK, lw=LW_THIN, ls=(0, (4, 3)), zorder=2)
        text(ax, (0.40, lim), s, direction=d, dist=5, fs=FS_SMALL, ha="left")
    _stall_line(ax, y0, y1, 17.5)
    # the two loadings at the maximum lift coefficient, and the cruise point of the worked example
    ends = {"fwd": num(v["de-max-deg"]), "aft": num(v["de-max-aft-deg"])}
    for name, d in (("fwd", -24.0), ("aft", 24.0)):
        ax.plot([CLMAX], [ends[name]], CG_MARKER[name], ms=MS_POINT, color=_color(name), zorder=8)
        close_to(float(de[name][-1]), ends[name], 0.02, f"the marked point is the printed elevator at the maximum lift, {name}")
        key = "de-max-deg" if name == "fwd" else "de-max-aft-deg"
        text(ax, (CLMAX, ends[name]), f"{_uni(v[key])}°", direction=d, dist=9, fs=FS_SMALL, ha="left",
             color=text_color(CG_SERIES[name]))
    CLc, dc = N("CL_cr"), num(v["de-cr-deg"])
    ax.plot([CLc], [dc], CG_MARKER["fwd"], ms=MS_POINT, color=_color("fwd"), zorder=8)
    callout(ax, (CLc, dc), f"cruise: {_uni(v['de-cr-deg'])}°", at=(0.05, -8.5), ha="left", fs=FS_SMALL, gap=6)
    close_to(float(np.interp(CLc, CL, de["fwd"])), dc, 0.02, "the marked cruise point is the printed elevator angle")
    xa = CLMAX - 0.07
    arrow(ax, (xa, float(np.interp(xa, CL, de["fwd"])) - 0.5), (xa, up), color=INK, lw=LW_THIN, head="small", both=True,
          zorder=6)
    text(ax, (xa, 0.5 * (ends["fwd"] + up) + 2.5), f"{v['de-left']}° left", direction=180, dist=5, fs=FS_SMALL)
    text(ax, (0.95, float(np.interp(0.95, CL, de["fwd"]))), CG_NAMES["fwd"], direction=-135, dist=9,
         color=text_color(CG_SERIES["fwd"]), ha="right", va="top")
    text(ax, (1.00, float(np.interp(1.00, CL, de["aft"]))), CG_NAMES["aft"], direction=50, dist=8,
         color=text_color(CG_SERIES["aft"]), ha="left", va="bottom")
    text(ax, (0.03, y1 - 2.0), "trailing edge down", fs=FS_SMALL, ha="left", color=STEEL)
    text(ax, (0.03, y0 + 2.0), "trailing edge up", fs=FS_SMALL, ha="left", color=STEEL)
    close_to(float(de["fwd"][0]), float(de["aft"][0]), 1e-6, "the two lines meet at zero lift")
    assert max(de["fwd"][1:] - de["aft"][1:]) < 0.0, "the forward loading needs more up elevator at every lift coefficient"
    assert up < de["fwd"].min() and max(de["fwd"].max(), de["aft"].max()) < down, "both loadings trim inside the travel"
    save_figure(fig, "p54-trim-envelope")


def trim_diagram():
    """Pitching moment against lift coefficient with the elevator held at four angles, forward loading."""
    v = _printed()
    y0, y1 = Y_DIA
    fig, ax = _axes("Pitching moment coefficient, $C_M$")
    CL = np.linspace(0.0, CLMAX, 141)
    ax.set_ylim(y0, y1)
    ax.set_yticks([-0.3, -0.2, -0.1, 0.0, 0.1, 0.2, 0.3])
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda y, _: f"{y:.1f}".replace("-", "−")))
    _stall_line(ax, y0, y1, 0.268)
    role = CG_SERIES["fwd"]
    crossings, slopes = [], []
    for d in DE_LINES:
        cm = cm_line(CL, d, XF)
        ax.plot(CL, cm, zorder=5, **(line_kw(role) if d == 0.0 else line_kw(role, linewidth=1.2)))
        cl0 = float(np.interp(0.0, cm[::-1], CL[::-1]))
        crossings.append(cl0); slopes.append(float((cm[-1] - cm[0]) / CLMAX))
        ax.plot([cl0], [0.0], CG_MARKER["fwd"], ms=MS_POINT, color=_color("fwd"), zorder=8)
        close_to(float(trim(cl0, XF)[1]), d, 0.01, f"the line of {d:g} deg crosses zero where that elevator trims")
        close_to(cl0, num(v[f"alt-cross-{d:g}"]), 0.006, f"the printed crossing of the line of {d:g} deg")
        if d == DE_LINES[0]:                                # below the first line: there is no room above it
            text(ax, (cl0 - 0.02, -0.034), v[f"alt-cross-{d:g}"], fs=FS_SMALL, ha="left", va="top")
        else:
            text(ax, (cl0, 0.0), v[f"alt-cross-{d:g}"], direction=55, dist=8, fs=FS_SMALL, ha="left", va="bottom")
        s = f"$\\delta_e$ = {d:+g}°".replace("-", "−").replace("+0", "0")
        text(ax, (CLMAX, float(cm[-1])), s, direction={2.0: -22, 0.0: 18}.get(d, 0), dist=8, fs=FS_SMALL,
             color=text_color(role), ha="left")
    text(ax, (1.36, 0.165), "squares: trim points, $C_M$ = 0,\nwith the lift coefficient of each", fs=FS_SMALL, ha="right")
    text(ax, (0.03, y1 - 0.022), "nose up", fs=FS_SMALL, ha="left", color=STEEL)
    text(ax, (0.03, y0 + 0.022), "nose down", fs=FS_SMALL, ha="left", color=STEEL)
    close_to(crossings[1], num(v["CL-neutral"]), 0.002, "elevator neutral trims at the printed lift coefficient")
    close_to(float(cm_line(0.0, 0.0, XF)), num(v["CM-zero-lift"]), 0.001, "the printed moment at zero lift")
    assert max(slopes) - min(slopes) < 1e-9, "the lines are parallel"
    close_to(slopes[0], num(v["dCM-dCL"]), 0.001, "their slope is the printed one")
    close_to(slopes[0], -N("SM-fwd"), 0.001, "and it is minus the static margin of page 5.3")
    assert min(np.diff(crossings)) > 0 and crossings[-1] < CLMAX, "more up elevator trims at a higher lift coefficient"
    save_figure(fig, "p54-trim-diagram")


def trim_drag():
    """The trim drag coefficient against the lift coefficient for the two loadings, cruise marked."""
    v = _printed()
    fig, ax = _axes("Trim drag coefficient, $\\Delta C_D$", zero=False)
    CL = np.linspace(0.0, CLMAX, 281)
    ax.set_ylim(0.0, Y_DCD)
    ax.set_yticks([0.0, 0.0002, 0.0004, 0.0006])
    ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.4f"))
    CLc = N("CL_cr")
    dcd = {}
    for name, xc in (("fwd", XF), ("aft", XA)):
        dcd[name] = cd_trim(CL, xc) - cd_clean(CL)
        close_to(float(np.max(np.abs(dcd[name] - _trim_drag(CL, xc)))), 0.0, 1e-12, "one trim drag, from two routes")
        ax.plot(CL, dcd[name], zorder=5, **line_kw(CG_SERIES[name]))
        yc = float(np.interp(CLc, CL, dcd[name]))
        ax.plot([CLc], [yc], CG_MARKER[name], ms=MS_POINT, color=_color(name), zorder=8)
        close_to(yc, num(v["dCD-cr" if name == "fwd" else "dCD-cr-aft"]), 0.00005, f"the marked cruise point, {name}")
        assert dcd[name].min() > 0.0, "the trimmed polar lies above the clean one at every lift coefficient"
        assert tail_lift(CL, xc).max() < 0.0, "the tail pushes down over the whole range, for both loadings"
    _stall_line(ax, 0.0, Y_DCD, 0.00056, two_lines=True)
    callout(ax, (CLc, float(np.interp(CLc, CL, dcd["fwd"]))), f"cruise: {v['dCD-cr']}",
            at=(0.40, 0.00052), ha="left", fs=FS_SMALL, gap=6)
    callout(ax, (CLc, float(np.interp(CLc, CL, dcd["aft"]))), f"cruise: {v['dCD-cr-aft']}",
            at=(0.06, 0.00022), ha="left", fs=FS_SMALL, gap=6)
    text(ax, (0.60, float(np.interp(0.60, CL, dcd["fwd"]))), CG_NAMES["fwd"],
         direction=60, dist=9, color=text_color(CG_SERIES["fwd"]), ha="left", va="bottom")
    text(ax, (0.80, float(np.interp(0.80, CL, dcd["aft"]))), CG_NAMES["aft"],
         direction=-120, dist=9, color=text_color(CG_SERIES["aft"]), ha="right", va="top")
    close_to(float(dcd["fwd"][0]), float(dcd["aft"][0]), 1e-12, "at zero lift the two loadings have the same trim drag")
    close_to(float(dcd["fwd"][0]), num(v["alt-dCD-zero"]), 0.00005, "the start of both lines, as the alt text gives it")
    close_to(float(dcd["fwd"][-1]), num(v["alt-dCD-max-fwd"]), 0.00005, "the end of the forward line, as the alt text gives it")
    close_to(float(dcd["aft"][-1]), num(v["alt-dCD-max-aft"]), 0.000005, "the end of the aft line, as the alt text gives it")
    assert max(dcd["aft"][1:] - dcd["fwd"][1:]) < 0.0, "the forward loading has the larger trim drag"
    assert max(dcd["fwd"].max(), dcd["aft"].max()) < Y_DCD, "both lines are inside the axis"
    save_figure(fig, "p54-trim-drag")


def make_all():
    elevator_sign()
    incidences()
    effectiveness()
    trim_envelope()
    trim_diagram()
    trim_drag()


# keys printed in running text or in a table, with the minus sign of text
TEXT_MINUS = ("de-cr-deg", "de-max-deg", "de-max-aft-deg", "alpha0-deg", "CLT-max-aft", "CM0", "CMa", "CMde", "Cm0")
# keys printed only that way (the first five)
TEXT_ONLY = TEXT_MINUS[:5]


def values():
    """Every number page 5.4 prints, and checks of the printed chain against the equations at full precision."""
    v = _printed()
    for key, val in v.items():
        if key not in TEXT_ONLY:
            record(TAG, key, val)
    for key in TEXT_MINUS:
        record(TAG, key + "-text", _uni(v[key]))
    # the center of gravity at which the tail carries no load in cruise
    x0 = GEO["x_ac"] - SEC["Cm0"] / N("CL_cr")
    assert x0 > N("x_np"), "the boundary lies behind the neutral point"
    record(TAG, "xcg-no-tail-load-cruise", fmt_dec(x0, 2))
    # the printed coefficients against the equations of the example
    full, c = aircraft_coeffs(XF), _coeffs(v)
    for k, tol in (("CL0", 0.0006), ("CLa", 0.006), ("CLde", 0.0006), ("CM0", 0.0002), ("CMa", 0.0006), ("CMde", 0.001)):
        close_to(c[k], full[k], tol, f"printed {k} against its equation")
    close_to(num(v["tau_e"]), tau(GEO["E"]), 0.0006, "printed elevator effectiveness")
    # the printed trim angles against the full-precision solution
    for CL, ka, kd in ((N("CL_cr"), "alpha-cr-deg", "de-cr-deg"), (CLMAX, None, "de-max-deg")):
        a, d = trim(CL, XF)
        close_to(num(v[kd]), float(d), 0.02, f"printed elevator to trim at CL = {CL}")
        if ka:
            close_to(num(v[ka]), float(a), 0.02, f"printed angle of attack at CL = {CL}")
    a, d = trim_solve(N("CL_cr"), c)
    close_to(num(v["de-cr"]), float(d), 2e-5, "the printed determinant gives the same elevator as the six coefficients")
    assert GEO["de_lim"][0] < num(v["de-max-deg"]) < num(v["de-max-aft-deg"]) < 0.0, "forward needs more, inside the travel"
    close_to(num(v["de-left"]), num(v["de-max-deg"]) - GEO["de_lim"][0], 0.05, "travel left")
    close_to(float(trim(num(v["CL-neutral"]), XF)[1]), 0.0, 0.03, "elevator neutral at the printed lift coefficient")
    assert num(v["V-neutral"]) > EX["V_cr"], "the neutral-elevator speed is above the cruise speed"
    close_to(float(trim(0.0, XF)[1]), float(trim(0.0, XA)[1]), 1e-9, "one elevator angle at zero lift for both loadings")
    close_to(num(v["slope-fwd"]), num(v["CMa"]) / num(v["den"]) * DEG, 0.05, "elevator per unit lift coefficient")
    assert abs(num(v["slope-fwd"])) > abs(num(v["slope-aft"])), "more static margin, more elevator per unit of lift"
    close_to(num(v["dCM-dCL"]), -N("SM-fwd"), 0.001, "the slope of the trim diagram is minus the static margin")
    assert num(v["CM-zero-lift"]) > 0.0, "nose-up moment at zero lift, as trim at positive lift needs"
    # trim drag
    close_to(num(v["CLT-cr"]), float(tail_lift(N("CL_cr"), XF)), 0.0006, "printed tail lift at cruise")
    close_to(num(v["CD-trim-cr"]), float(cd_trim(N("CL_cr"), XF)), 0.0001, "printed trimmed drag at cruise")
    te, al, de = num(v["tau_e"]), num(v["alpha-cr"]), num(v["de-cr"])
    close_to(N("aT") * (al * (1.0 - N("dw")) - num(v["eps0"]) + te * de), num(v["CLT-cr"]), 0.002,
             "the tail lift of the trim angles is the tail lift of the moment balance")
    assert num(v["CLT-zero"]) < num(v["CLT-cr"]) < num(v["CLT-max"]) < num(v["CLT-max-aft"]) < 0.0
    assert XA < num(v["xcg-no-load"]), "both loadings are ahead of the point where the tail load changes sign"
    assert abs(num(v["Cm0-high"])) > 3.0 * abs(SEC["Cm0"]), "more than three times the pitching moment"
    close_to(num(v["CLT-high"]), float((AIRFOILS["Selig S1223"][1] + N("CL_cr") * (XF - GEO["x_ac"])) / N("VH")), 0.0006,
             "printed tail lift with the section of more camber")
    assert num(v["LDmax-trim"]) < num(v["LDmax-trim-aft"]) < num(v["LDmax-clean"]), "the forward loading has the larger trim drag"
    close_to(num(v["LDmax-clean"]), N("LDmax"), 0.05, "the clean maximum is the one page 5.2 prints, with one more digit")
    assert num(v["LD-trim-cr"]) < N("LD_cr")
    close_to(num(v["dCD-cr"]), float(_trim_drag(N("CL_cr"), XF)), 0.00005, "printed trim drag at cruise")
    close_to(float(_trim_drag(N("CL_cr"), XF)), float(cd_trim(N("CL_cr"), XF) - cd_clean(N("CL_cr"))), 1e-12,
             "the trim drag of this module is the one of the shared example")
    assert v["dCD-pct"] == "1" and v["dCD-counts"] == "4", "the page says 4 drag counts, about 1%"
    assert num(v["dCD-cr-aft"]) < num(v["dCD-cr"]), "the aft loading has the smaller trim drag at cruise"
    # the downwash cancels most of the extra induced drag of the wing
    assert abs(num(v["CD-tilt"]) + num(v["dCDi-wing"])) < 0.1 * num(v["dCDi-wing"]), "the tilt term nearly cancels it"
    # both loadings: the trimmed polar is above the clean one at every lift coefficient up to the maximum
    CL = np.linspace(0.0, CLMAX, 281)
    for xc in (XF, XA):
        assert _trim_drag(CL, xc).min() > 0.0
    # a lifting tail (center of gravity aft of the stability limit): no false gain worth a warning
    worst = min(float(_trim_drag(CL, xc).min()) for xc in np.linspace(XA, 0.45, 16))
    assert -0.00005 < worst, "with a lifting tail the equation never gives a drag below the clean polar at four decimals"
    assert float(tail_lift(CLMAX, 0.40)) > 0.0 and float(_trim_drag(CLMAX, 0.40)) > 0.0
    # the section with more camber: more than three times the download, more than ten times the trim drag
    assert 3.0 < num(v["CLT-ratio"]) < 4.0 and num(v["dCD-high"]) > 10.0 * num(v["dCD-cr"])
    assert 0.3 < num(v["LD-loss-pct"]) < 0.7, "the page says about half a percent"
    # the two forward limits: the elevator stop is aft of the rotation limit, and both loadings are aft of both
    assert num(v["cg-rot"]) < num(v["cg-stop"]) < num(v["cg-stop-res"]) < XF
    close_to(float(trim(CLMAX, cg_elevator_stop())[1]), GEO["de_lim"][0], 0.05, "at that position the trim takes the whole travel")
    close_to(float(trim(CLMAX, cg_elevator_stop(RESERVE))[1]), GEO["de_lim"][0] + RESERVE, 0.05, "and with the reserve")
    record(TAG, "cubes-min", str(RFP["payload_cubes_min"]))
    record(TAG, "cube-g", str(RFP["cube_mass_g"]))

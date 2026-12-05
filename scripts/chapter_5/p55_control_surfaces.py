"""Figures and values of 5.5 The vertical tail, the rudder, and the ailerons
(notes/chapter-5/control-surfaces.md).

The vertical tail of the invented survey aircraft from its volume coefficient, its yaw
stiffness, the rudder in a crosswind, the ailerons and the roll rate they give, the roll due
to sideslip, and the rate derivatives. Every number is invented for these notes
(chapter_5/example.py); none is a given of the course RFP or a value of an aircraft designed
for it.

values() records each printed step. A later step uses the digits printed before it, so a
reader who redoes the step with the printed numbers gets the printed result
(scripts/check_chains.py checks this on the page). Signs are written on the page; the record
holds magnitudes.

Sign convention of the page: sideslip positive with the relative wind from the right wing;
yawing moment positive nose to the right; rolling moment and roll rate positive right wing
down; rudder positive trailing edge to the left; aileron deflection positive for a roll to
the right. In a view from above the nose is to the left, so the right wing is up on the page.
"""
from chapter_5.style import *
from chapter_5.example import (GEO, EX, B, N, num, chord, fuselage_volume, aileron_integral, lateral,
                               rate_derivatives, aircraft_coeffs, slope_helmbold, sidewash_factor)
from chapter_5.drawing5 import plan, strip_points, wing_points, LW
from chapter_2.drawing2 import cg_mark, naca4

TAG = "p55"
V_V_RAYMER = 0.04                  # Raymer (2018), Table 6.4: single-engine general aviation aircraft
# Starting values of the course for a small radio-controlled aircraft (page table tbl-cs-starting)
START = {"VV": (0.02, 0.08), "VV-first": (0.03, 0.05), "ARv": (1.2, 1.8), "rudder-chord": (0.30, 0.45),
         "rudder-travel": (25, 35), "aileron-span": (0.20, 0.40), "aileron-chord": (0.15, 0.30),
         "aileron-travel": (10, 25), "roll-rate": (90, 300), "roll-rate-trainer": (90, 150)}
START_ND = {"VV": 2, "VV-first": 2, "ARv": 1, "rudder-chord": 2, "rudder-travel": 0, "aileron-span": 2,
            "aileron-chord": 2, "aileron-travel": 0, "roll-rate": 0, "roll-rate-trainer": 0}
ACCURACY = (20, 50)                # percent, what the course expects of these hand estimates
DIFFERENTIAL = (25, 15)            # deg up and down, the example of differential ailerons
BAND_CN = (0.05, 0.15)             # per rad, expected yaw stiffness (Gudmundsson 2014, general aviation)
BAND_CL = (0.05, 0.15)             # per rad, expected size of the roll due to sideslip (same source), negative
OVER = (1.3, 2)                    # strip theory gives this much more aileron power than a real wing
BETA_DRAWN = 20                    # deg, sideslip as drawn in the schematic of the yaw stiffness
DIHEDRAL_DRAWN = 10                # deg, dihedral as drawn in the schematic of the roll due to sideslip
STRIP_FILL = "#CFB991"             # the strip of the aileron integral: a gold that shows in color and in gray
DASH_DOT = (0, (7, 2, 1.5, 2))     # a centerline or a quarter-chord line
SHARED = ("S", "b", "AR", "taper", "cr", "V_V", "AR_v", "l_v", "Sv", "hv", "cv", "aV", "aW", "cla",
          "l_f", "d_f", "VH", "arm", "aT", "dw", "xcg-fwd", "xcg-aft", "sidewash", "y_mac")


def _theta(cf):
    """The angle of the control effectiveness relation for a surface of chord fraction cf, rad."""
    return math.acos(2.0 * cf - 1.0)


def _printed():
    """The printed chain of the page: every value as a string, each from the printed digits before it."""
    g, x, v = GEO, EX, {}
    for k in SHARED:
        v[k] = B[k]
    S, b, lam, pi = N("S"), N("b"), g["taper"], math.pi
    # ---- the vertical tail from its volume coefficient
    v["Sv-pct"] = fmt_dec(100.0 * N("Sv") / S, 0)
    v["aV-ratio"] = fmt_dec(pi * g["AR_v"] / g["cla_v"], 2)
    v["VV-first"] = fmt_dec(g["V_V_first"], 2)
    v["VV-raymer"] = fmt_dec(V_V_RAYMER, 2)
    v["Sv-first"] = fmt_dec(g["V_V_first"] * S * b / g["l_v"], 4)
    for key, (lo, hi) in START.items():
        v[f"start-{key}-lo"], v[f"start-{key}-hi"] = fmt_dec(lo, START_ND[key]), fmt_dec(hi, START_ND[key])
    # ---- the factor of the flow at the vertical tail (Nelson's relation), final and first choice
    v["z-wing"] = fmt_dec(g["z_wing"], 3)
    assert g["sweep_qc_deg"] == 0, "the page takes the cosine of the sweep as 1 (the 2 under the area ratio)"
    for key, Sv in (("", N("Sv")), ("-first", num(v["Sv-first"]))):
        f = 0.724 + 3.06 * Sv / (2.0 * S) - 0.4 * g["z_wing"] / g["d_f"] + 0.009 * N("AR")
        v["sidewash" + key] = fmt_dec(f, 3)
        close_to(f, sidewash_factor(Sv / S), 1e-9, "the printed chain is Nelson's relation of example.py")
    assert v["sidewash"] == B["sidewash"], "the factor of the final tail is the shared printed value"
    # ---- yaw stiffness
    v["Vf"] = fmt_dec(fuselage_volume(), 5)
    v["cn-fus"] = fmt_dec(2.0 * num(v["Vf"]) / (S * b), 4)
    for key, VV in (("", g["V_V"]), ("-first", g["V_V_first"])):
        v["cn-fin" + key] = fmt_dec(round(num(v["sidewash" + key]) * VV * N("aV"), 9), 4)
        v["cn-beta" + key] = fmt_dec(num(v["cn-fin" + key]) - num(v["cn-fus"]), 4)
    v["band-cn-lo"], v["band-cn-hi"] = fmt_dec(BAND_CN[0], 2), fmt_dec(BAND_CN[1], 2)
    # ---- the rudder and the crosswind
    v["cr-cv"] = fmt_dec(g["cr_cv"], 2)
    v["dr-lim"] = fmt_dec(g["dr_lim"], 0)
    v["tau-visc"] = fmt_dec(g["tau_visc"], 2)
    th = _theta(g["cr_cv"])
    v["cos-r"] = fmt_dec(abs(2.0 * g["cr_cv"] - 1.0), 2)
    v["th-r"], v["sin-r"] = fmt_dec(th, 4), fmt_dec(math.sin(th), 4)
    v["tau-r"] = fmt_dec(g["tau_visc"] * (1.0 - (num(v["th-r"]) - num(v["sin-r"])) / pi), 3)
    v["cn-dr"] = fmt_dec(g["V_V"] * N("aV") * num(v["tau-r"]), 4)        # eta_v = 1, no sidewash
    v["crosswind"] = fmt_dec(g["crosswind"], 1)
    v["beta"] = fmt_dec(math.degrees(math.atan(g["crosswind"])), 1)
    v["dr"] = fmt_dec(num(v["cn-beta"]) / num(v["cn-dr"]) * num(v["beta"]), 1)
    v["dr-left"] = fmt_dec(g["dr_lim"] - num(v["dr"]), 1)
    v["dr-pct"] = fmt_dec(100.0 * num(v["dr"]) / g["dr_lim"], 0)
    # ---- the ailerons
    v["ca-c"] = fmt_dec(g["ca_c"], 2)
    v["ya-in"], v["ya-out"] = fmt_dec(g["y_a"][0], 2), fmt_dec(g["y_a"][1], 2)
    v["da"] = fmt_dec(g["da"], 0)
    v["p-req"] = fmt_dec(g["p_req"], 0)
    v["k-app"] = fmt_dec(g["k_app"], 1)
    v["V-s"] = str(x["V_s"])
    v["half-b"] = fmt_dec(b / 2.0, 3)
    v["y1"] = fmt_dec(g["y_a"][0] * num(v["half-b"]), 3)
    v["y2"] = fmt_dec(g["y_a"][1] * num(v["half-b"]), 3)
    y1, y2 = num(v["y1"]), num(v["y2"])
    v["ba"] = fmt_dec(y2 - y1, 3)
    tha = _theta(g["ca_c"])
    v["cos-a"] = fmt_dec(abs(2.0 * g["ca_c"] - 1.0), 2)
    v["th-a"], v["sin-a"] = fmt_dec(tha, 4), fmt_dec(math.sin(tha), 4)
    v["tau-a"] = fmt_dec(g["tau_visc"] * (1.0 - (num(v["th-a"]) - num(v["sin-a"])) / pi), 3)
    v["a-roll"] = fmt_dec(N("cla") / (1.0 + 2.0 * N("cla") / (pi * N("AR"))), 2)
    aR = num(v["a-roll"])
    v["taper-1"] = fmt_dec(1.0 - lam, 1)
    v["clp"] = fmt_dec(aR / 12 * (1.0 + 3.0 * lam) / (1.0 + lam), 3)
    v["integral"] = fmt_dec(N("cr") * ((y2 ** 2 - y1 ** 2) / 2.0
                                       - 2.0 * (1.0 - lam) * (y2 ** 3 - y1 ** 3) / (3.0 * b)), 5)
    v["cl-da"] = fmt_dec(2.0 * aR * num(v["tau-a"]) * num(v["integral"]) / (S * b), 3)
    v["helix"] = fmt_dec(num(v["cl-da"]) / num(v["clp"]) * g["da"], 2)
    v["helix-rad"] = fmt_dec(math.radians(num(v["helix"])), 3)
    two_V_b = 2.0 * g["k_app"] * x["V_s"] / b
    v["p"] = fmt_dec(num(v["helix"]) * two_V_b, 0)
    v["cl-da-req"] = fmt_dec(g["p_req"] / two_V_b * num(v["clp"]) / g["da"], 3)
    v["roll-margin"] = fmt_dec(num(v["p"]) / g["p_req"], 1)
    v["over-lo"], v["over-hi"] = fmt_dec(OVER[0], 1), str(OVER[1])
    v["p-over-lo"] = fmt_dec(num(v["p"]) / OVER[0], 0)
    v["p-over-hi"] = str(int(num(v["p"]) // OVER[1]))
    # ---- roll due to sideslip
    v["dihedral"] = fmt_dec(g["dihedral_deg"], 0)
    v["dihedral-rad"] = fmt_dec(math.radians(g["dihedral_deg"]), 4)
    v["clb-dih"] = fmt_dec(N("aW") * num(v["dihedral-rad"]) * N("y_mac") / b, 4)
    v["clb-pos"] = fmt_dec(1.2 * math.sqrt(N("AR")) * (g["z_wing"] / b) * (2.0 * g["d_f"] / b), 4)
    v["clb"] = fmt_dec(num(v["clb-dih"]) + num(v["clb-pos"]), 3)
    v["clb-share"] = fmt_dec(100.0 * num(v["clb-dih"]) / (num(v["clb-dih"]) + num(v["clb-pos"])), 0)
    per_rad = N("aW") * N("y_mac") / b                             # dihedral term per radian of dihedral
    v["pos-deg"] = fmt_dec(math.degrees(num(v["clb-pos"]) / per_rad), 1)
    v["dih-lo"] = fmt_dec(math.degrees((BAND_CL[0] - num(v["clb-pos"])) / per_rad), 1)
    v["dih-hi"] = fmt_dec(math.degrees((BAND_CL[1] - num(v["clb-pos"])) / per_rad), 1)
    v["band-cl-lo"], v["band-cl-hi"] = fmt_dec(BAND_CL[0], 2), fmt_dec(BAND_CL[1], 2)
    # ---- the ailerons in the steady sideslip of the crosswind
    v["da-slip"] = fmt_dec(num(v["clb"]) / num(v["cl-da"]) * num(v["beta"]), 1)
    v["da-slip-lo"] = fmt_dec(num(v["da-slip"]) * OVER[0], 1)
    v["da-slip-hi"] = fmt_dec(num(v["da-slip"]) * OVER[1], 1)
    # ---- the rate derivatives and the pitch stiffness of page 5.3
    v["CMq"] = fmt_dec(2.0 * N("VH") * N("arm") * N("aT"), 2)
    v["CMadot"] = fmt_dec(num(v["CMq"]) * N("dw"), 2)
    v["Cnr"] = fmt_dec(2.0 * g["V_V"] * (g["l_v"] / b) * N("aV"), 4)        # eta_v = 1
    # the same printed chain as page 5.3, so that the two pages print the same digits
    CLa = num(fmt_dec(N("aW") + g["St_S"] * N("aT-eff"), 3))
    tail = num(fmt_dec(N("aT-eff") * N("VH"), 3))
    for name, xc in zip(("fwd", "aft"), g["x_cg"]):
        v[f"CMa-{name}"] = fmt_dec(-(CLa * (xc - g["x_ac"]) - tail), 3)
        close_to(num(v[f"CMa-{name}"]), -aircraft_coeffs(xc)["CMa"], 0.002, "pitch stiffness of page 5.3")
    # ---- numbers that only a caption, an alt text, a remark or an exercise prints
    v["beta-drawn"], v["dihedral-drawn"] = str(BETA_DRAWN), str(DIHEDRAL_DRAWN)
    v["accuracy-lo"], v["accuracy-hi"] = str(ACCURACY[0]), str(ACCURACY[1])
    v["diff-up"], v["diff-down"] = str(DIFFERENTIAL[0]), str(DIFFERENTIAL[1])
    return v


# ===================================================================== drawing helpers
def _cg_x():
    """Station of the forward center of gravity, m from the nose (the quarter-chord line is straight)."""
    return GEO["x_qc"] + (GEO["x_cg"][0] - 0.25) * N("mac")


def _part(ax, pts, fill=PART_FILL, lw=LW, zorder=3.0, hatch=None):
    return opaque(ax.add_patch(Polygon(np.asarray(pts, float), closed=True, fc=fill, ec=INK, lw=lw, hatch=hatch,
                                       joinstyle="round", zorder=zorder)))


def _fin_top(ax, T, delta_deg, lw):
    """The vertical tail seen from above with its rudder turned by delta_deg, trailing edge to the
    left wing (down on the page). T maps meters to data. Returns the hinge and the trailing edge."""
    c, xq = N("cv"), GEO["x_qc"] + GEO["l_v"]
    le, hinge = np.array([xq - 0.25 * c, 0.0]), np.array([xq + (0.75 - GEO["cr_cv"]) * c, 0.0])
    d = math.radians(delta_deg)
    te = hinge + GEO["cr_cv"] * c * np.array([math.cos(d), -math.sin(d)])
    for a, b_ in ((le, hinge), (hinge, te)):
        q = np.array([T(a), T(b_)])
        ax.plot(q[:, 0], q[:, 1], color=INK, lw=lw * 1.6, solid_capstyle="round", zorder=4.5)
    return T(hinge), T(te)


def _rear(ax, origin, s, dihedral_deg):
    """The example aircraft seen from behind, to scale, s data units per meter, with its fuselage
    centerline at `origin`: tailplane, fin, fuselage and the wing set into the top of the fuselage,
    each panel raised by dihedral_deg. Returns the function that maps (y, z) in meters to data and
    the unit vectors along the right and the left panel."""
    o = np.asarray(origin, float)

    def T(p):
        return o + s * np.asarray(p, float)

    g = GEO
    h, zw = N("b") / 2.0, g["z_wing"]
    rise = h * math.tan(math.radians(dihedral_deg))
    tr, tt = g["tc"] * N("cr"), g["tc"] * N("ct")
    ht, tk = N("bt") / 2.0, g["tc_t"] * N("ct_t")
    tf = g["tc_v"] * N("cv")
    r = g["d_f"] / 2.0
    a = np.linspace(0.0, 2.0 * math.pi, 48, endpoint=False)
    _part(ax, T([(-ht, -tk / 2), (ht, -tk / 2), (ht, tk / 2), (-ht, tk / 2)]), zorder=3.0)
    _part(ax, T([(-tf / 2, 0.0), (tf / 2, 0.0), (tf / 2, r + N("hv")), (-tf / 2, r + N("hv"))]), zorder=3.1)
    _part(ax, T(np.column_stack([r * np.cos(a), r * np.sin(a)])), zorder=3.2)
    _part(ax, T([(-h, zw + rise - tt / 2), (0.0, zw - tr / 2), (h, zw + rise - tt / 2), (h, zw + rise + tt / 2),
                 (0.0, zw + tr / 2), (-h, zw + rise + tt / 2)]), zorder=3.3)
    e = math.radians(dihedral_deg)
    return T, np.array([math.cos(e), math.sin(e)]), np.array([-math.cos(e), math.sin(e)])


# ===================================================================== figures
def fin_sizing():
    """The vertical tail that the volume coefficient gives, on the aircraft from above and from the side."""
    v = _printed()
    g = GEO
    fig, ax = canvas(7.0, 4.5)
    s = 2.1
    h = N("b") / 2.0
    T = plan(ax, (1.3, 2.2), s)
    xq, xf = g["x_qc"], g["x_qc"] + g["l_v"]
    q = np.array([T((xq, -h)), T((xq, h))])
    ax.plot(q[:, 0], q[:, 1], color=GRAY, lw=LW_THIN, ls=DASH_DOT, zorder=5)
    xt = xq - 0.25 * chord(h)
    dimension(ax, T((xt, -h)), T((xt, h)), f"wingspan,\n$b$ = {v['b']} m", offset=s * (xt + 0.09), label_side=1)
    ext = np.array([T((xf, -N("bt") / 2.0)), T((xf, -h))])
    ax.plot(ext[:, 0], ext[:, 1], color=INK, lw=0.7, zorder=2.5)
    dimension(ax, T((xq, -h)), T((xf, -h)), None, offset=-s * 0.09)
    text(ax, T((0.5 * (xq + xf), -h - 0.09)), f"arm, $l_v$ = {v['l_v']} m", direction=-90, dist=9)
    callout(ax, T((xq, 0.55 * h)), "quarter-chord\nline of the wing", at=T((0.56, 0.72 * h)), fs=FS_SMALL, gap=2)
    point(ax, T((xf, 0.0)), kind="open", ms=5.0)
    callout(ax, T((xf + 0.115, 0.0)), "vertical tail", at=T((1.0, -0.45)), fs=FS_SMALL, ha="left", va="top", gap=3)
    y_title = T((0.0, h))[1]
    text(ax, (T((0.5 * g["l_f"], 0.0))[0], y_title), "From above", direction=90, dist=12, fs=FS_SMALL)

    # the tail from the left side, enlarged: x aft, z up
    s2 = 5.8
    r, c, hv = g["d_f"] / 2.0, N("cv"), N("hv")
    x_le, x_te = xf - 0.25 * c, xf + 0.75 * c
    x_h = x_te - g["cr_cv"] * c
    x0, xe = x_le - 0.085, g["l_f"]
    o2 = np.array([5.15 - s2 * x_le, 1.0])

    def T2(p):
        return o2 + s2 * np.asarray(p, float)

    t = np.linspace(math.pi / 2.0, -math.pi / 2.0, 30)
    cap = np.column_stack([xe - r + r * np.cos(t), r * np.sin(t)])
    body = np.vstack([[(x0, r)], cap, [(x0, -r)]])
    opaque(ax.add_patch(Polygon(T2(body), closed=True, fc=PART_FILL, ec="none", zorder=3.0)))
    bl = T2(body)
    ax.plot(bl[:, 0], bl[:, 1], color=INK, lw=LW, zorder=3.05, solid_joinstyle="round")
    zs = np.linspace(-r, r, 40)                                    # the cut through the fuselage
    cut = T2(np.column_stack([x0 + 0.006 * np.sin(2.0 * math.pi * zs / (2.0 * r)), zs]))
    ax.plot(cut[:, 0], cut[:, 1], color=INK, lw=LW_DETAIL * 0.8, zorder=3.06)
    _part(ax, T2([(x_le, r), (x_h, r), (x_h, r + hv), (x_le, r + hv)]), zorder=3.2)
    rud = _part(ax, T2([(x_h, r), (x_te, r), (x_te, r + hv), (x_h, r + hv)]), fill=SURFACE_FILL, zorder=3.2,
                hatch=HATCH_SURFACE)
    sec = naca4("0009") * N("ct_t") + np.array([g["x_qc"] + g["l_t"] - 0.25 * N("ct_t"), 0.0])
    _part(ax, T2(sec), zorder=3.3)
    dimension(ax, T2((x_le, r + hv)), T2((x_te, r + hv)), None, offset=0.22)
    text(ax, T2((0.5 * (x_le + x_te), r + hv)) + np.array([0.0, 0.22]), f"chord, $c_v$ = {v['cv']} m", direction=90,
         dist=9)
    # the height is measured from the top of the fuselage, which is its lower extension line
    off_h = 0.27
    top = T2((x_le, r + hv))
    ax.plot([top[0], top[0] - 1.12 * off_h], [top[1], top[1]], color=INK, lw=0.7, zorder=2.5)
    dimension(ax, T2((x_le, r)), top, f"height,\n$h_v$ = {v['hv']} m", offset=off_h, label_side=1, extension=False)
    callout(ax, T2((x_h + 0.5 * g["cr_cv"] * c, r + 0.45 * hv)), "rudder", at=T2((x_te, r + 0.45 * hv)) + (0.28, 0.0),
            ha="left", gap=1)
    point(ax, T2((xf, r + 0.55 * hv)), kind="open", ms=5.0)
    text(ax, T2((x_le + 0.31 * c, r + 0.55 * hv)), "quarter\nchord", direction=-90, dist=8, fs=FS_SMALL)
    xm = T2((0.5 * (x0 + xe), -r))
    text(ax, xm, f"area of the vertical tail,\n$S_v$ = {v['Sv']} m²", direction=-90, dist=8, fs=FS_SMALL)
    text(ax, (xm[0], y_title), "Tail from the left side, enlarged", direction=90, dist=12, fs=FS_SMALL)
    close_to(c * hv, N("Sv"), 0.0002, "the drawn fin has the printed area")
    close_to(N("Sv") * g["l_v"] / (N("S") * N("b")), g["V_V"], 0.0005, "and the stated volume coefficient")
    close_to((rud.get_xy()[1, 0] - rud.get_xy()[0, 0]) / s2, g["cr_cv"] * c, 1e-9, "rudder chord as stated")
    gap = r - math.sqrt(r ** 2 - max(0.0, x_te - (xe - r)) ** 2)   # under the trailing edge, on the rounded end
    assert x_te < xe and gap < 0.001, "the vertical tail stands on the fuselage (less than 1 mm of gap at its end)"
    assert x0 < x_le - off_h / s2, "the fuselage reaches under the height dimension"
    trim_canvas(fig)
    save_figure(fig, "p55-fin-sizing")


def _wing_names(ax, T, fs=FS_SMALL):
    """Name the two wings of a view from above (nose to the left: the right wing is up on the page)."""
    h, x = N("b") / 2.0, GEO["x_qc"] + 0.25 * N("ct")
    text(ax, T((x, h)), "right wing", direction=90, dist=5, fs=fs)
    text(ax, T((x, -h)), "left wing", direction=-90, dist=5, fs=fs)


def sideslip():
    """Yaw stiffness: in a sideslip the side force on the vertical tail turns the nose into the wind."""
    fig, ax = canvas(6.8, 4.6)
    s, be = 2.5, math.radians(BETA_DRAWN)
    T = plan(ax, (2.9, 2.3), s)
    cg, nose = T((_cg_x(), 0.0)), T((0.0, 0.0))
    fin = T((GEO["x_qc"] + GEO["l_v"], 0.0))
    line(ax, nose, nose + np.array([-2.55, 0.0]), "boundary", zorder=2)
    u = np.array([-math.cos(be), math.sin(be)])                    # forward and toward the right wing
    kind_arrow(ax, cg, cg + 1.75 * u, "velocity", "velocity, $V$", label_dir=150, dist=3)
    angle_arc(ax, cg, 1.3, 180.0 - BETA_DRAWN, 180.0, "positive sideslip angle, $\\beta$", dist=5)
    w0 = cg + np.array([-2.55, 1.75])
    flow_arrow(ax, w0, w0 - 0.72 * u, label="relative wind", label_dir=0, dist=5)
    side = np.array([0.0, -1.0])
    kind_arrow(ax, fin, fin + side, "force", "side force on\nthe vertical tail", label_dir=-90)
    moment_arrow(ax, cg, 1.35, 252, 200, "yawing moment (positive):\nthe nose turns\ninto the wind", label_at=232,
                 dist=5)
    cg_mark(ax, cg)
    callout(ax, cg, "center of gravity", at=cg + np.array([0.85, 0.95]), fs=FS_SMALL, va="bottom", gap=6)
    _wing_names(ax, T)
    arm = fin - cg
    assert u[1] > 0 and u[0] < 0, "the aircraft moves forward and toward its right wing: positive sideslip"
    assert side[1] < 0, "the wind from the right pushes the vertical tail toward the left wing"
    assert arm[0] * side[1] - arm[1] * side[0] < 0, "clockwise from above: the nose turns to the right, into the wind"
    trim_canvas(fig)
    save_figure(fig, "p55-sideslip")


def _tail_section(ax, le, s, delta_deg):
    """The section of the vertical tail seen from above (a symmetric 9% section), chord s data
    units, leading edge at `le`, with a round-nosed rudder turned by delta_deg, trailing edge
    down on the page. Returns the hinge point and the trailing edge."""
    sec = naca4("0009", n=80)
    xh = 1.0 - GEO["cr_cv"]
    up = sec[: len(sec) // 2 + 1]                                   # upper surface, trailing edge to leading edge
    th = float(np.interp(xh, up[::-1, 0], up[::-1, 1]))            # half thickness at the hinge
    d = math.radians(delta_deg)
    rot = np.array([[math.cos(d), math.sin(d)], [-math.sin(d), math.cos(d)]])
    fixed = np.array([p for p in sec if p[0] <= xh - 1.6 * th])
    a = np.linspace(math.pi / 2.0, 3.0 * math.pi / 2.0, 16)
    nose = np.column_stack([xh + th * np.cos(a), th * np.sin(a)])
    rear_up = np.array([p for p in up if p[0] > xh])               # trailing edge to the hinge, upper
    rear_lo = rear_up[::-1] * np.array([1.0, -1.0])
    moving = np.vstack([rear_up, nose, rear_lo])
    moving = (moving - np.array([xh, 0.0])) @ rot.T + np.array([xh, 0.0])
    le = np.asarray(le, float)
    _part(ax, le + s * fixed, zorder=3.2)
    _part(ax, le + s * moving, fill=SURFACE_FILL, zorder=3.1, hatch=HATCH_SURFACE, lw=LW * 0.8)
    hinge = le + s * np.array([xh, 0.0])
    return hinge, hinge + s * GEO["cr_cv"] * np.array([math.cos(d), -math.sin(d)])


def crosswind():
    """The crosswind check: the sideslip that the crosswind gives and the rudder that holds it, to scale."""
    v = _printed()
    g = GEO
    fig, ax = canvas(6.9, 4.9)
    s = 1.8
    beta, dr = num(v["beta"]), num(v["dr"])
    o = np.array([2.9, 3.2])
    T = plan(ax, o, s, parts=("htail", "fuselage", "wing"))
    _fin_top(ax, T, dr, LW)
    cg, tail = T((_cg_x(), 0.0)), T((g["l_f"], 0.0))
    L = 2.7
    R = cg + np.array([-L, 0.0])
    Q = R + np.array([0.0, L * g["crosswind"]])
    line(ax, R + np.array([-0.5, 0.0]), R, "boundary", zorder=1)   # the runway centerline, outside the triangle
    line(ax, tail, tail + np.array([1.5, 0.0]), "boundary", zorder=1)
    ax.plot([cg[0], R[0]], [cg[1], R[1]], color=INK, lw=LW_THIN, zorder=6)
    ax.plot([R[0], R[0]], [R[1], Q[1] - pt(ax, 6)], color=INK, lw=LW_THIN, zorder=6)
    kind_arrow(ax, cg, Q, "velocity", "velocity\nthrough the air", label_dir=140, dist=2)
    cg_mark(ax, cg)
    callout(ax, cg, "center of gravity", at=cg + np.array([-0.45, -0.9]), fs=FS_SMALL, ha="right", gap=6)
    text(ax, 0.5 * (R + Q), "crosswind\nspeed, $V_w$", direction=180, dist=6)
    text(ax, 0.5 * (R + T((0.0, 0.0))), "speed along\nthe runway, $V$", direction=-90, dist=6)
    angle_arc(ax, cg, 1.6, 180.0 - beta, 180.0, "sideslip, $\\beta$", dist=5)
    for xw in (1.9, 2.35):
        flow_arrow(ax, (xw, o[1] + 1.6), (xw, o[1] + 1.02))
    text(ax, (1.9, o[1] + 1.33), "crosswind", direction=180, dist=12, fs=FS_SMALL)
    text(ax, tail + np.array([0.85, 0.0]), "runway centerline", direction=90, dist=5, fs=FS_SMALL)
    text(ax, T((g["x_qc"] + 0.75 * N("ct"), N("b") / 2.0 - 0.04)), "right wing", direction=0, dist=6, fs=FS_SMALL)

    # the section of the vertical tail from above, enlarged, with both angles to scale
    s3 = 8.5 * N("cv")
    ra, rb = 1.0, 1.12                                             # radius of the two angle arcs
    mid = 0.5 * (T((0.0, 0.0))[0] + tail[0])                       # under the middle of the aircraft
    le = np.array([mid - 0.5 * ((1.0 - g["cr_cv"]) * s3 + ra - rb), 1.05])
    hinge, te = _tail_section(ax, le, s3, dr)
    b_ = math.radians(beta)
    wdir = np.array([math.cos(b_), -math.sin(b_)])                 # the relative wind, from ahead and from the right
    line(ax, hinge + np.array([0.14, 0.0]), hinge + np.array([ra + 0.04, 0.0]), "boundary", zorder=2)
    line(ax, te, hinge + ((ra + 0.04) / (s3 * g["cr_cv"])) * (te - hinge), "boundary", zorder=2)
    line(ax, le + np.array([-0.06, 0.0]), le + np.array([-rb - 0.04, 0.0]), "boundary", zorder=2)
    line(ax, le - 1.03 * wdir, le - (rb + 0.04) * wdir, "boundary", zorder=2)
    flow_arrow(ax, le - 1.0 * wdir, le - 0.35 * wdir)
    text(ax, le - 0.67 * wdir, "relative wind", direction=90, dist=15, fs=FS_SMALL)
    angle_arc(ax, le, rb, 180.0 - beta, 180.0, f"sideslip,\n$\\beta$ = {v['beta']}°", dist=7)
    angle_arc(ax, hinge, ra, -dr, 0.0, f"rudder angle,\n$\\delta_r$ = {v['dr']}°", dist=7)
    text(ax, (0.5 * (le[0] - rb + hinge[0] + ra), le[1]),
         "Vertical tail from above, enlarged.\nBoth angles are positive as drawn.", direction=-90, dist=30,
         fs=FS_SMALL)
    close_to(math.degrees(math.atan2(Q[1] - cg[1], cg[0] - Q[0])), beta, 0.05, "the sideslip is drawn to scale")
    close_to((Q[1] - R[1]) / L, g["crosswind"], 1e-9, "crosswind over the speed along the runway, as stated")
    assert Q[1] > cg[1], "through the air the aircraft moves toward its right wing: a positive sideslip"
    assert te[1] < hinge[1] and wdir[1] < 0, "the wind comes from the right wing and the trailing edge goes downwind"
    close_to(math.degrees(math.atan2(hinge[1] - te[1], te[0] - hinge[0])), dr, 0.01, "the rudder angle is drawn to scale")
    trim_canvas(fig)
    save_figure(fig, "p55-crosswind")


def aileron_planform():
    """The ailerons of the example on the wing, to scale, with one strip of the integral."""
    v = _printed()
    g = GEO
    fig, ax = canvas(6.8, 4.4)
    s = 2.3
    T = plan(ax, (1.55, 2.2), s)
    y1, y2 = num(v["y1"]), num(v["y2"])
    f0 = 1.0 - g["ca_c"]
    ail = []
    for sg in (1.0, -1.0):
        ya, yb = sorted((sg * y1, sg * y2))
        ail.append(_part(ax, T(strip_points(ya, yb, f0, 1.0)), fill=SURFACE_FILL, lw=LW_DETAIL, zorder=3.6,
                         hatch=HATCH_SURFACE))
    ys, dy = 0.52, 0.022                                           # the strip of the integral
    _part(ax, T(strip_points(ys - dy / 2, ys + dy / 2, 0.0, 1.0)), fill=STRIP_FILL, lw=LW_DETAIL, zorder=3.7)
    ax.add_patch(Polygon(T(wing_points()), closed=True, fc="none", ec=INK, lw=LW, joinstyle="round",
                         zorder=3.8))                              # the wing outline again, at one weight
    xd = (1.17, 1.76)
    xe, xy_ = g["l_f"], -0.07
    for xa, xb in ((-0.24, 0.0), (xe, xd[1] + 0.03)):              # the centerline, ahead of the nose and behind the tail
        ax.plot(*np.array([T((xa, 0.0)), T((xb, 0.0))]).T, color=GRAY, lw=LW_THIN, ls=DASH_DOT, zorder=2.4)
    text(ax, T((-0.24, 0.0)), "centerline", direction=180, dist=5, fs=FS_SMALL)
    for xdim, y, name, key in ((xd[0], y1, "inboard end", "y1"), (xd[1], y2, "outboard end", "y2")):
        x_te = g["x_qc"] + 0.75 * chord(y)
        ax.plot(*np.array([T((x_te, y)), T((xdim + 0.03, y))]).T, color=INK, lw=0.7, zorder=2.5)
        dimension(ax, T((xdim, 0.0)), T((xdim, y)), None, ticks=False)
        text(ax, T((xdim, 0.5 * y)), f"{name},\n$y_{key[1]}$ = {v[key]} m", direction=0, dist=6, fs=FS_SMALL)
    x_le = g["x_qc"] - 0.25 * chord(ys)
    ax.plot(*np.array([T((x_le, ys)), T((xy_ - 0.03, ys))]).T, color=INK, lw=0.7, zorder=2.5)
    dimension(ax, T((xy_, 0.0)), T((xy_, ys)), None, ticks=False)
    text(ax, T((xy_, 0.5 * ys)), "arm, $y$", direction=180, dist=6, fs=FS_SMALL)
    callout(ax, T((g["x_qc"], ys)), "strip at $y$:\nchord $c(y)$,\nwidth $dy$", at=T((0.03, ys + 0.21)), fs=FS_SMALL,
            ha="right", gap=3)
    ym = 0.61
    for sg, side, sense, at in ((1.0, "right", "up", (0.62, 0.55)), (-1.0, "left", "down", (0.64, -0.64))):
        note = f"{side} aileron: {sense} for a\npositive aileron angle"
        if sg < 0:
            note = f"{side} aileron, {v['ca-c']} of the chord:\n{sense} for a positive aileron angle"
        callout(ax, T((g["x_qc"] + (0.75 - 0.5 * g["ca_c"]) * chord(ym), sg * ym)), note, at=T(at), fs=FS_SMALL,
                ha="left", gap=1)

    def area(pa):
        p = pa.get_xy()[:-1] if np.allclose(pa.get_xy()[0], pa.get_xy()[-1]) else pa.get_xy()
        x, y = p[:, 0], p[:, 1]
        return 0.5 * abs(np.dot(x, np.roll(y, 1)) - np.dot(y, np.roll(x, 1))) / s ** 2

    mean_c = 0.5 * (chord(y1) + chord(y2))
    close_to(area(ail[0]), g["ca_c"] * mean_c * (y2 - y1), 1e-9, "the drawn aileron has the stated area")
    close_to(area(ail[0]), area(ail[1]), 1e-12, "the two ailerons are the same")
    close_to(num(v["integral"]), aileron_integral(y1, y2), 2e-5, "closed form of the integral against the trapezoids")
    assert y1 < ys < y2 < N("b") / 2.0, "the strip is inside the aileron span, the aileron inside the wing"
    assert T((0.3, ys))[1] > T((0.3, 0.0))[1], "the strip and the dimensions are on the right wing, up on the page"
    trim_canvas(fig)
    save_figure(fig, "p55-aileron-planform")


def roll_helix():
    """Steady roll from behind, and the path of the down-going wing tip from the side."""
    v = _printed()
    fig, ax = canvas(6.8, 5.4)
    s = 2.9
    c0 = np.array([3.3, 3.75])
    T, _, _ = _rear(ax, c0, s, GEO["dihedral_deg"])
    h, zw = N("b") / 2.0, GEO["z_wing"]
    rise = h * math.tan(math.radians(GEO["dihedral_deg"]))
    Vlen = 3.1
    tipv = Vlen * math.tan(math.radians(num(v["helix"])))          # p b / 2, to the scale of the V arrow
    tr, tl = T((h, zw + rise)), T((-h, zw + rise))
    kind_arrow(ax, tr + np.array([0.08, 0.0]), tr + np.array([0.08, -tipv]), "velocity")
    kind_arrow(ax, tl + np.array([-0.08, 0.0]), tl + np.array([-0.08, tipv]), "velocity")
    text(ax, tr + np.array([0.08, -0.5 * tipv]), "tip speed,\n$p\\,b/2$", direction=0, dist=7, fs=FS_SMALL,
         color=text_color(1), ha="left")
    roll = (118, 62)                                               # clockwise from behind: right wing down
    moment_arrow(ax, c0, 1.25, *roll, kind="velocity")
    text(ax, c0 + np.array([0.0, 1.25]), "roll rate, $p$\n(positive as drawn)", direction=90, dist=6,
         color=text_color(1))
    damp = (242, 298)                                              # counterclockwise: against the roll
    moment_arrow(ax, c0, 0.62, *damp, "damping moment", dist=4)
    ym = 0.66 * h
    for sg, name, Lf in ((1.0, "more lift", 0.9), (-1.0, "less lift", 0.5)):
        p0 = T((sg * ym, zw + ym / h * rise + 0.02))
        kind_arrow(ax, p0, p0 + np.array([0.0, Lf]), "force", name, fs=FS_SMALL)
        text(ax, T((sg * 0.72 * h, zw)), ("right" if sg > 0 else "left") + " wing", direction=-90, dist=9, fs=FS_SMALL)
    text(ax, c0 + np.array([0.0, -0.62]), "From behind", direction=-90, dist=32, fs=FS_SMALL)

    # the down-going tip from the left side: it moves forward at V and down at p b / 2
    A = np.array([5.0, 1.75])
    Bp = A + np.array([-Vlen, 0.0])
    C = Bp + np.array([0.0, -tipv])
    kind_arrow(ax, A, C, "velocity")
    line(ax, A, Bp, "boundary", zorder=2)
    ax.plot([Bp[0], C[0]], [Bp[1], C[1] + pt(ax, 7)], zorder=2, **line_kw("boundary"))
    text(ax, A + 0.7 * (Bp - A), "airspeed, $V$", direction=90, dist=5, fs=FS_SMALL)
    text(ax, 0.5 * (Bp + C), "tip speed,\n$p\\,b/2$", direction=180, dist=6, fs=FS_SMALL)
    ang = math.degrees(math.atan2(tipv, Vlen))
    ra, out = 1.0, 11.0                                            # a small angle: the arrows are outside it
    angle_arc(ax, A, ra, 180.0, 180.0 + ang, None)
    angle_arc(ax, A, ra, 180.0 - out, 180.0, None, arrow_end=True)
    angle_arc(ax, A, ra, 180.0 + ang + out, 180.0 + ang, None, arrow_end=True)
    at = math.radians(180.0 - out)
    text(ax, A + ra * np.array([math.cos(at), math.sin(at)]), f"helix angle,\n$p\\,b/(2V)$ = {v['helix']}°",
         direction=90, dist=4, fs=FS_SMALL, ha="left")
    text(ax, A + 0.72 * (C - A), "path of the tip\nthrough the air", direction=-90, dist=6, fs=FS_SMALL,
         color=text_color(1), ha="left")
    text(ax, (0.5 * (A[0] + Bp[0]), C[1]), "Right wing tip from the left side", direction=-90, dist=48, fs=FS_SMALL)
    close_to(ang, num(v["helix"]), 1e-9, "the drawn angle is the printed helix angle")
    close_to(tipv / Vlen, num(v["helix-rad"]), 0.002, "tip speed over airspeed is the helix angle in radians (small angle)")
    assert tr[0] > c0[0], "the right wing is on the right in a view from behind, and it goes down"
    assert roll[1] < roll[0] and damp[1] > damp[0], "the roll is clockwise from behind and the damping moment opposes it"
    trim_canvas(fig)
    save_figure(fig, "p55-roll-helix")


def _root_detail(ax, origin, s, dihedral_deg, y_cut):
    """The fuselage section at the wing seen from behind, s data units per meter, centered at
    `origin`: the round fuselage and the two wing panels, cut at y_cut from the centerline.
    Returns the function that maps (y, z) in meters to data."""
    o = np.asarray(origin, float)

    def D(p):
        return o + s * np.asarray(p, float)

    g = GEO
    h, zw, r = N("b") / 2.0, g["z_wing"], g["d_f"] / 2.0
    tr, tt = g["tc"] * N("cr"), g["tc"] * N("ct")
    tk = tr + (tt - tr) * y_cut / h                                # thickness at the cut
    up = y_cut * math.tan(math.radians(dihedral_deg))
    a = np.linspace(0.0, 2.0 * math.pi, 72, endpoint=False)
    _part(ax, D(np.column_stack([r * np.cos(a), r * np.sin(a)])), zorder=3.2)
    lower = np.array([(-y_cut, zw + up - tk / 2), (0.0, zw - tr / 2), (y_cut, zw + up - tk / 2)])
    upper = np.array([(y_cut, zw + up + tk / 2), (0.0, zw + tr / 2), (-y_cut, zw + up + tk / 2)])
    opaque(ax.add_patch(Polygon(D(np.vstack([lower, upper])), closed=True, fc=PART_FILL, ec="none", zorder=3.3)))
    for edge in (lower, upper):
        q = D(edge)
        ax.plot(q[:, 0], q[:, 1], color=INK, lw=LW, zorder=3.35, solid_joinstyle="round", solid_capstyle="round")
    zs = np.linspace(-tk / 2, tk / 2, 30)                          # the cut through each panel
    for sg in (1.0, -1.0):
        q = D(np.column_stack([sg * y_cut + 0.002 * np.sin(2.0 * math.pi * zs / tk), zw + up + zs]))
        ax.plot(q[:, 0], q[:, 1], color=INK, lw=LW_DETAIL * 0.8, zorder=3.36)
    return D


def dihedral():
    """Roll due to sideslip: with dihedral the panel on the windward side gains lift."""
    g = GEO
    fig, ax = canvas(6.8, 5.9)
    s = 2.9
    c0 = np.array([2.9, 4.0])
    T, er, el = _rear(ax, c0, s, DIHEDRAL_DRAWN)
    h, zw, r = N("b") / 2.0, g["z_wing"], g["d_f"] / 2.0
    rise = h * math.tan(math.radians(DIHEDRAL_DRAWN))
    root, tip = T((0.0, zw)), T((h, zw + rise))
    reach = 1.28 * s * h
    line(ax, root, root + np.array([reach, 0.0]), "boundary", zorder=2)
    line(ax, tip + 0.05 * er, root + reach * er, "boundary", zorder=2)
    angle_arc(ax, root, 1.2 * s * h, 0.0, DIHEDRAL_DRAWN, "dihedral\nangle, $\\Gamma$", dist=5)
    ym = 0.7 * h
    lifts = {}
    for sg, e, name, Lf in ((1.0, er, "more lift", 0.85), (-1.0, el, "less lift", 0.45)):
        nrm = np.array([-sg * e[1], abs(e[0])])                    # perpendicular to the panel, upward
        p0 = T((sg * ym, zw + ym / h * rise)) + 0.06 * nrm
        kind_arrow(ax, p0, p0 + Lf * nrm, "force", name, fs=FS_SMALL)
        lifts[sg] = (p0 - c0, Lf * nrm)
    f0 = c0 + np.array([2.0, -0.02])                               # the sideways flow, under the right panel
    wind = np.array([-0.75, 0.0])
    flow_arrow(ax, f0, f0 + wind)
    text(ax, f0 + 0.5 * wind, "sideways part of the relative wind\n(positive sideslip: air from the right)",
         direction=-90, dist=12, fs=FS_SMALL)
    moment_arrow(ax, c0, 1.25, 62, 118, "rolling moment (negative):\nthe right wing rises", dist=4)
    for sg, e in ((1.0, er), (-1.0, el)):
        text(ax, T((sg * 0.97 * h, zw + 0.97 * rise)), ("right" if sg > 0 else "left") + " wing", direction=90,
             dist=9, fs=FS_SMALL)
    text(ax, c0 + np.array([0.0, -s * r]), "From behind", direction=-90, dist=44, fs=FS_SMALL)

    # the fuselage section at the wing, enlarged: the two lengths of the wing position term
    s4 = 9.5
    d0 = np.array([2.0, 1.8])
    D = _root_detail(ax, d0, s4, DIHEDRAL_DRAWN, 0.14)
    for sg in (-1.0, 1.0):                                         # the centerline of the fuselage, outside the section
        ax.plot(*np.array([D((sg * (r + 0.008), 0.0)), D((sg * (r + 0.05), 0.0))]).T, color=GRAY, lw=LW_THIN,
                ls=DASH_DOT, zorder=2.4)
    ax.plot(*np.array([D((-r + 0.006, 0.0)), D((r - 0.006, 0.0))]).T, color=GRAY, lw=LW_THIN, ls=DASH_DOT, zorder=5)
    text(ax, D((-r - 0.05, 0.0)), "centerline of\nthe fuselage", direction=180, dist=5, fs=FS_SMALL)
    dimension(ax, D((0.0, 0.0)), D((0.0, zw)), None, ticks=False, extension=False, zorder=6)
    point(ax, D((0.0, zw)), kind="open", ms=5.0)
    callout(ax, D((0.0, 0.5 * zw)), "height of the wing root\nabove the centerline, $z_w$", at=D((r, 0.018)) + (0.75, 0.0),
            fs=FS_SMALL, ha="left", gap=2)
    dimension(ax, D((-r, 0.0)), D((r, 0.0)), None, offset=-(s4 * r + 0.25))
    text(ax, D((0.0, -r)) + np.array([0.0, -0.25]), "fuselage diameter, $d_f$", direction=-90, dist=13, fs=FS_SMALL)
    text(ax, D((0.0, -r)), "Fuselage section at the wing, enlarged", direction=-90, dist=60, fs=FS_SMALL)
    roll = sum(q[0] * f[1] - q[1] * f[0] for q, f in lifts.values())
    assert roll > 0, "counterclockwise from behind: the right wing rises, a negative rolling moment"
    assert abs(np.dot(lifts[1.0][1], er)) < 1e-12 and abs(np.dot(lifts[-1.0][1], el)) < 1e-12, \
        "each lift is drawn perpendicular to its panel"
    assert wind[0] < 0 and f0[0] > c0[0], "the sideways flow comes from the right, under the right panel"
    assert 0.0 < zw < r, "the wing root is above the centerline, inside the fuselage"
    trim_canvas(fig)
    save_figure(fig, "p55-dihedral")


def make_all():
    fin_sizing()
    sideslip()
    crosswind()
    aileron_planform()
    roll_helix()
    dihedral()


def values():
    """Every number page 5.5 prints, and checks of the printed chain against the equations at full precision."""
    v = _printed()
    record_all(TAG, v)
    g, lat, rd = GEO, lateral(), rate_derivatives()
    assert v["aV"] == fmt_dec(slope_helmbold(g["cla_v"], g["AR_v"]), 2), "the fin slope from the formula of page 5.1"
    close_to(num(v["Sv"]), g["V_V"] * N("S") * N("b") / g["l_v"], 0.00005, "fin area from the volume coefficient")
    close_to(num(v["cn-fin"]), lat["cn_fin"], 0.0005, "fin term of the yaw stiffness")
    close_to(num(v["cn-fus"]), -lat["cn_fus"], 0.0001, "fuselage term of the yaw stiffness")
    close_to(num(v["cn-beta"]), lat["cn_beta"], 0.0002, "yaw stiffness")
    assert num(v["cn-beta-first"]) < BAND_CN[0] < num(v["cn-beta"]) < BAND_CN[1], "the first choice misses the band, the final one meets it"
    assert num(v["sidewash-first"]) < num(v["sidewash"]) < 1.0, "a high wing: the factor is below 1, and it grows with the tail"
    close_to(num(v["tau-r"]), lat["tau_r"], 0.0005, "rudder effectiveness")
    close_to(num(v["tau-a"]), lat["tau_a"], 0.0005, "aileron effectiveness")
    close_to(num(v["cn-dr"]), -lat["cn_dr"], 0.0002, "rudder power")
    close_to(num(v["beta"]), lat["beta"], 0.05, "sideslip in the crosswind")
    close_to(num(v["dr"]), lat["dr"], 0.06, "rudder in the crosswind")
    assert 0.0 < num(v["dr"]) < g["dr_lim"], "the rudder holds the crosswind inside its travel"
    close_to(num(v["a-roll"]), lat["aR"], 0.005, "lift-curve slope in roll")
    close_to(num(v["clp"]), -lat["clp"], 0.001, "roll damping")
    close_to(num(v["integral"]), lat["integral"], 0.00003, "aileron integral")
    close_to(num(v["cl-da"]), lat["cl_da"], 0.0006, "aileron power")
    close_to(num(v["p"]), lat["p"], 0.6, "roll rate at the approach speed")
    close_to(num(v["cl-da-req"]), lat["cl_da_req"], 0.0006, "aileron power the target needs")
    assert num(v["p"]) > g["p_req"] > num(v["p-over-hi"]), "above the target as computed, below it at the largest bias"
    assert num(v["p-over-lo"]) > g["p_req"]
    close_to(num(v["clb-dih"]), -lat["clb_dih"], 0.0001, "roll due to sideslip, dihedral")
    close_to(num(v["clb-pos"]), -lat["clb_pos"], 0.0001, "roll due to sideslip, wing position")
    close_to(num(v["clb"]), -lat["clb"], 0.0006, "roll due to sideslip")
    assert BAND_CL[0] < num(v["clb"]) < BAND_CL[1] and num(v["clb-pos"]) < BAND_CL[0]
    assert num(v["dih-lo"]) < g["dihedral_deg"] < num(v["dih-hi"]), "the dihedral of the example is inside the band"
    close_to(N("y_mac") / N("b"), (1.0 + 2.0 * g["taper"]) / (6.0 * (1.0 + g["taper"])), 0.0005,
             "the arm of the half wing over the span is (1 + 2 taper) / (6 (1 + taper))")
    close_to(num(v["da-slip"]), lat["da_slip"], 0.06, "aileron that holds the steady sideslip")
    assert 0.0 < num(v["da-slip-hi"]) < g["da"], "the ailerons hold the sideslip inside their travel, bias included"
    span_share = num(v["ba"]) / N("b")
    for key, val in (("VV", g["V_V"]), ("ARv", g["AR_v"]), ("rudder-chord", g["cr_cv"]), ("rudder-travel", g["dr_lim"]),
                     ("aileron-span", round(span_share, 2)), ("aileron-chord", g["ca_c"]), ("aileron-travel", g["da"]),
                     ("roll-rate", g["p_req"]), ("VV-first", g["V_V_first"])):
        assert START[key][0] <= val <= START[key][1], f"the example value of {key} is inside the starting range"
    close_to(num(v["CMq"]), -rd["CMq"], 0.005, "pitch damping")
    close_to(num(v["CMadot"]), -rd["CMadot"], 0.006, "downwash lag")
    close_to(num(v["Cnr"]), -rd["Cnr"], 0.0001, "yaw damping")
    assert all(aircraft_coeffs(xc)["CMa"] < 0 for xc in g["x_cg"]), "pitch stiffness negative at both loadings"
    record(TAG, "span_max_cm", str(RFP["span_max_cm"]))

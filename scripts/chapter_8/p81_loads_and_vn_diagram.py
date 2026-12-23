"""Figures and values of 8.1 The load path and the V-n diagram (notes/chapter-8/loads-and-vn-diagram.md).

Four figures: the load path of the example aircraft (a flow diagram from each source of load
to the keel), its primary structure in a side view to scale, the V-n diagram built in four
steps (four panels on one scale), and the assembled diagram with the gust lines. The numbers
are the V-n diagram of the example, from chapter_8/example.py, each recomputed here from the
digits the page prints before it, so a student who repeats a step gets the printed result.

The envelope is drawn by the conventions of Assignment A8: the stall lines solid only where
the load factor is 1 or more in magnitude and closed to the axis by a vertical at each stall
speed; the negative limit held to the dive speed; the envelope shaded inside the solid lines.
Page 8.2 imports envelope() to mark its five load points on the same drawing. The servo speeds
of page 7.2 are read from the value record of Chapter 7, as chapter_8/example.py reads page 7.3.
"""
import json
import math
import os

import numpy as np
from matplotlib.patches import Polygon, Rectangle, Circle

from chapter_8.style import *
from chapter_8 import example as X
from chapter_8.example import VN, MAT, STRUCT, GEAR, num
from chapter_2.example import EX
from chapter_5.example import GEO, N as N5

TAG = "p81"
V_AXIS = (0.0, 46.0)          # m/s, the speed axis of every V-n plot of the chapter
N_AXIS = (-7.2, 8.0)          # load factor axis: the raw certification gust lines, and a band for the speed names
LB_N = 4.448                  # N per pound force, as the page prints it
CFR_N = (2.1, 24000.0, 10000.0)   # 14 CFR 23.337(a): n = 2.1 + 24,000/(W + 10,000), W in pounds
# The line looks of the V-n diagram (one meaning each, in every V-n plot of pages 8.1 and 8.2):
#   maneuver envelope          black, heavy, solid; light gold inside
#   stall line past the corner thin gray, dotted (not part of the envelope)
#   operational gust lines     dark green, dash-dot-dot (series 4, darkened to 3:1 on the gold fill)
#   certification gust lines   steel, thin, dashed (drawn raw, for comparison)
#   a speed                    thin gray dotted vertical, labeled
ENV_KW = dict(color=INK, lw=2.2, solid_capstyle="butt", solid_joinstyle="miter")
STALL_EXT_KW = dict(color=GRAY, lw=1.4, ls=(0, (0.1, 2.2)), dash_capstyle="round")
SITE_KW = series_kw(3, linewidth=1.8, color=text_color(4))
CERT_KW = dict(color=STEEL, lw=1.1, ls=(0, (6.0, 3.0)))
SPEED_KW = dict(color=GRAY, lw=0.8, ls=(0, (1.2, 2.2)))


# ================================================================================ values
def _printed():
    """Every number page 8.1 prints, each from the printed digits before it."""
    v = {}
    vn = X.vn()
    v["W0"] = fmt_dec(X.W, 2)
    v["WS"] = fmt_dec(X.WS, 1)
    v["rho"] = fmt_dec(EX["rho"], 3)
    v["g"] = fmt_dec(EX["g"], 2)
    v["CLmax"] = fmt_dec(EX["CLmax"], 1)
    v["CLmin"] = fmt_dec(VN["CLmin"], 1, minus="−")
    v["CLmin-abs"] = fmt_dec(-VN["CLmin"], 1)
    v["FS"] = fmt_dec(VN["FS"], 1)
    v["lbf"] = fmt_dec(LB_N, 3)
    close_to(LB_N, X.LB, 5e-4, "the printed pound force")
    # ---- step 2: the limit load factors
    v["W-lb"] = fmt_dec(num(v["W0"]) / num(v["lbf"]), 3)
    a, b, c = CFR_N
    v["cfr-a"], v["cfr-b"], v["cfr-c"] = fmt_dec(a, 1), fmt_dec(b, 0), fmt_dec(c, 0)
    v["n-raw"] = fmt_dec(a + b / (num(v["W-lb"]) + c), 3)
    close_to(num(v["n-raw"]), vn["n_raw"], 6e-4, "the raw load factor of the certification formula")
    v["n-lo"], v["n-hi"] = fmt_dec(VN["n_lo"], 1), fmt_dec(VN["n_hi"], 1)
    v["npos"] = fmt_dec(vn["npos"], 1)
    assert num(v["n-raw"]) > num(v["n-hi"]), "the formula is above the bracket: the upper value holds"
    v["neg-k"] = fmt_dec(VN["neg"], 1)
    v["nneg"] = fmt_dec(-num(v["neg-k"]) * num(v["npos"]), 2, minus="−")
    v["nneg-abs"] = fmt_dec(num(v["neg-k"]) * num(v["npos"]), 2)
    close_to(num(v["nneg"]), vn["nneg"], 1e-9, "the negative limit")
    v["n-ult"] = fmt_dec(num(v["FS"]) * num(v["npos"]), 2)
    v["n-ult-neg"] = fmt_dec(num(v["FS"]) * num(v["nneg"]), 2, minus="−")
    # ---- step 1 and 3: the stall speeds and the corners
    v["VS"] = fmt_dec(math.sqrt(2.0 * num(v["WS"]) / (num(v["rho"]) * num(v["CLmax"]))), 2)
    v["VSn"] = fmt_dec(math.sqrt(2.0 * num(v["WS"]) / (num(v["rho"]) * num(v["CLmin-abs"]))), 2)
    v["VA"] = fmt_dec(math.sqrt(2.0 * num(v["npos"]) * num(v["WS"]) / (num(v["rho"]) * num(v["CLmax"]))), 2)
    v["VAn"] = fmt_dec(math.sqrt(2.0 * num(v["nneg-abs"]) * num(v["WS"]) / (num(v["rho"]) * num(v["CLmin-abs"]))), 2)
    for k, key in (("VS", "VS"), ("VSn", "VSn"), ("VA", "VA"), ("VAn", "VAn")):
        close_to(num(v[k]), vn[key], 0.006, f"the printed {k}")
    v["qA"] = fmt_dec(num(v["npos"]) * num(v["WS"]) / num(v["CLmax"]), 2)
    close_to(num(v["qA"]), vn["qA"], 0.006, "the dynamic pressure at the corner")
    v["VC"] = fmt_dec(vn["VC"], 0)
    v["Vmax"] = fmt_dec(vn["Vmax"], 1)
    v["VD-k"] = fmt_dec(VN["VD_factor"], 2)
    v["VD"] = fmt_dec(num(v["VD-k"]) * num(v["Vmax"]), 3)
    close_to(num(v["VD"]), vn["VD"], 1e-9, "the dive speed")
    v["VD-short"] = fmt_dec(vn["VD"], 1)
    v["VNE-k"] = fmt_dec(VN["VNE_factor"], 1)
    v["VNE"] = fmt_dec(num(v["VNE-k"]) * num(v["VD"]), 2)
    close_to(num(v["VNE"]), vn["VNE"], 0.006, "the never-exceed speed")
    v["VC-125"] = fmt_dec(num(v["VD-k"]) * num(v["VC"]), 0)
    assert num(v["VC-125"]) < num(v["Vmax"]) < num(v["VNE"]), "the dive speed follows the maximum level speed"
    # two decimals: page 8.2 carries q_D into the tail download, whose third digit sets the wing lift
    v["qC"] = fmt_dec(0.5 * num(v["rho"]) * num(v["VC"]) ** 2, 2)
    v["qD"] = fmt_dec(0.5 * num(v["rho"]) * num(v["VD"]) ** 2, 2)
    close_to(num(v["qD"]), vn["qD"], 0.006, "the dynamic pressure at the dive speed")
    # ---- the servos of page 7.2: the airspeed at which each torque margin reaches zero
    c7 = json.loads((SCRIPTS / "chapter_7" / "values.json").read_text(encoding="utf-8"))["servos-and-linkages"]
    for k in ("a", "e", "r"):
        v[f"Vout-{k}"] = c7[f"Vout-{k}"]
    v["Vstall-e"] = c7["V-stall-e"]
    assert max(num(v[f"Vout-{k}"]) for k in "aer") < num(v["VD"]), "every servo runs out of margin below V_D"
    assert num(v["Vout-e"]) < num(v["Vout-a"]) < num(v["VNE"]) < num(v["Vout-r"]), "two of them below V_NE"
    assert num(v["VD"]) < num(v["Vstall-e"]), "the elevator servo still holds full travel at V_D, without its factor"
    # ---- step 4: the gusts
    v["mac"] = fmt_dec(X.MAC, 3)
    v["aW"] = fmt_dec(X.AW, 2)
    v["mu"] = fmt_dec(2.0 * num(v["WS"]) / (num(v["rho"]) * num(v["mac"]) * num(v["aW"]) * num(v["g"])), 2)
    v["Kg"] = fmt_dec(0.88 * num(v["mu"]) / (5.3 + num(v["mu"])), 3)
    close_to(num(v["mu"]), vn["mu"], 0.006, "the mass ratio")
    close_to(num(v["Kg"]), vn["Kg"], 6e-4, "the gust alleviation factor")
    # the rule's mean geometric chord S/b instead of the mean aerodynamic chord
    v["S"] = fmt_dec(X.S, 3)
    v["mgc"] = fmt_dec(X.S / X.B, 4)
    mu_g = 2.0 * num(v["WS"]) / (num(v["rho"]) * num(v["mgc"]) * num(v["aW"]) * num(v["g"]))
    v["Kg-mgc"] = fmt_dec(0.88 * mu_g / (5.3 + mu_g), 3)
    Kg_mgc = X.k_gust(X.gust_mass_ratio(c=X.S / X.B))
    v["Kg-pct"] = fmt_dec(100.0 * (Kg_mgc / vn["Kg"] - 1.0), 1)
    assert num(v["Kg-mgc"]) > num(v["Kg"]) and X.MAC > X.S / X.B, "the longer chord gives the smaller gust load"
    Uc, Ud = VN["U_cert"]
    Us, Usd = VN["U_site"]
    v["Uc"], v["Ud"] = fmt_dec(Uc, 2), fmt_dec(Ud, 2)
    v["Uc-ft"], v["Ud-ft"] = "50", "25"
    close_to(Uc / 0.3048, 50.0, 1e-9, "50 ft/s"); close_to(Ud / 0.3048, 25.0, 1e-9, "25 ft/s")
    v["Us"], v["Usd"] = fmt_dec(Us, 1), fmt_dec(Usd, 2)

    def dn(U, V):
        return num(v["Kg"]) * num(v["rho"]) * U * V * num(v["aW"]) / (2.0 * num(v["WS"]))

    v["ng-cert-C"] = fmt_dec(1.0 + dn(num(v["Uc"]), num(v["VC"])), 2)
    v["ng-cert-D"] = fmt_dec(1.0 + dn(num(v["Ud"]), num(v["VD"])), 2)
    v["ng-site-C"] = fmt_dec(1.0 + dn(num(v["Us"]), num(v["VC"])), 2)
    v["ng-site-D"] = fmt_dec(1.0 + dn(num(v["Usd"]), num(v["VD"])), 2)
    v["dn-cert-C"] = fmt_dec(dn(num(v["Uc"]), num(v["VC"])), 2)
    v["ng-cert-C-neg"] = fmt_dec(1.0 - dn(num(v["Uc"]), num(v["VC"])), 2, minus="−")
    v["ng-cert-D-neg"] = fmt_dec(1.0 - dn(num(v["Ud"]), num(v["VD"])), 2, minus="−")
    v["ng-site-C-neg"] = fmt_dec(1.0 - dn(num(v["Us"]), num(v["VC"])), 2, minus="−")
    v["ng-site-D-neg"] = fmt_dec(1.0 - dn(num(v["Usd"]), num(v["VD"])), 2, minus="−")
    for k, key in (("ng-cert-C", "ng_cert_C"), ("ng-cert-D", "ng_cert_D"), ("ng-site-C", "ng_site_C"),
                   ("ng-site-D", "ng_site_D")):
        close_to(num(v[k]), vn[key], 0.006, f"the printed {k}")
    v["nstall-C"] = fmt_dec(num(v["qC"]) * num(v["CLmax"]) / num(v["WS"]), 2)
    v["nstall-C-neg"] = fmt_dec(-num(v["qC"]) * num(v["CLmin-abs"]) / num(v["WS"]), 2, minus="−")
    close_to(num(v["nstall-C"]), vn["nstall_C"], 0.006, "the stall line at cruise")
    assert num(v["npos"]) < num(v["nstall-C"]) < num(v["n-ult"]) < num(v["ng-cert-C"]), \
        "the capped certification gust is past the limit and short of the ultimate load factor"
    assert num(v["ng-cert-D"]) > num(v["n-ult"]), "the raw certification gust at V_D is past the ultimate load factor"
    assert num(v["nstall-C-neg"]) > num(v["ng-cert-C-neg"]), "the inverted stall caps the down gust at cruise"
    v["VNO"] = fmt_dec(2.0 * num(v["WS"]) * (num(v["npos"]) - 1.0)
                       / (num(v["Kg"]) * num(v["rho"]) * num(v["Us"]) * num(v["aW"])), 2)
    close_to(num(v["VNO"]), vn["VNO"], 0.006, "V_NO")
    assert num(v["Vmax"]) < num(v["VNO"]) < num(v["VNE"])
    v["npos-1"] = fmt_dec(num(v["npos"]) - 1.0, 1)
    # the field gust is not halved by the air at V_D: held at 4.5 m/s it passes n+
    v["ng-site-D-full"] = fmt_dec(1.0 + dn(num(v["Us"]), num(v["VD"])), 2)
    assert num(v["ng-site-D-full"]) > num(v["npos"]) > num(v["ng-site-D"])
    # ---- the lightest flying weight: without the payload (page 8.6), the same gust
    W_np = X.mass_properties()["Without payload"]["W"]
    v["W-np"] = fmt_dec(W_np, 2)
    v["WS-np"] = fmt_dec(num(v["W-np"]) / num(v["S"]), 2)
    v["mu-np"] = fmt_dec(2.0 * num(v["WS-np"]) / (num(v["rho"]) * num(v["mac"]) * num(v["aW"]) * num(v["g"])), 2)
    v["Kg-np"] = fmt_dec(0.88 * num(v["mu-np"]) / (5.3 + num(v["mu-np"])), 3)

    def dn_np(U, V):
        return num(v["Kg-np"]) * num(v["rho"]) * U * V * num(v["aW"]) / (2.0 * num(v["WS-np"]))

    v["ng-np-C"] = fmt_dec(1.0 + dn_np(num(v["Us"]), num(v["VC"])), 2)
    v["VNO-np"] = fmt_dec(2.0 * num(v["WS-np"]) * num(v["npos-1"])
                          / (num(v["Kg-np"]) * num(v["rho"]) * num(v["Us"]) * num(v["aW"])), 2)
    v["ng-np-max"] = fmt_dec(1.0 + dn_np(num(v["Us"]), num(v["Vmax"])), 2)
    v["L-np-max"] = fmt_dec(num(v["ng-np-max"]) * num(v["W-np"]), 1)
    v["L-npos"] = fmt_dec(num(v["npos"]) * num(v["W0"]), 1)
    ws_np = W_np / X.S
    Kg_np = X.k_gust(X.gust_mass_ratio(ws=ws_np))
    VNO_np = (vn["npos"] - 1.0) * 2.0 * ws_np / (Kg_np * EX["rho"] * Us * X.AW)
    close_to(num(v["VNO-np"]), VNO_np, 0.02, "V_NO without the payload")
    close_to(num(v["Kg-np"]), Kg_np, 6e-4, "K_g without the payload")
    assert num(v["VNO-np"]) < num(v["Vmax"]), "without the payload the gust limit falls below the maximum level speed"
    assert num(v["L-np-max"]) < num(v["L-npos"]), "the wing lift in that gust stays below its design value"
    return v


# ======================================================================== the V-n drawing
def _stall(V, CL):
    return 0.5 * EX["rho"] * np.asarray(V, float) ** 2 * CL / X.WS


def envelope_outline(vn=None):
    """The maneuver envelope as one closed polygon (V, n), by the A8 conventions."""
    vn = X.vn() if vn is None else vn
    Vp = np.linspace(vn["VS"], vn["VA"], 120)
    Vn = np.linspace(vn["VAn"], vn["VSn"], 120)
    pts = [(vn["VS"], 0.0)] + list(zip(Vp, _stall(Vp, EX["CLmax"]))) + [(vn["VD"], vn["npos"]), (vn["VD"], vn["nneg"])]
    pts += list(zip(Vn, -_stall(Vn, -VN["CLmin"]))) + [(vn["VSn"], 0.0)]
    P = np.array(pts)
    close_to(P[120, 1], vn["npos"], 1e-9, "the stall line meets the positive limit at V_A")
    close_to(P[123, 1], vn["nneg"], 1e-9, "the inverted stall line meets the negative limit")
    return P


def envelope(ax, shade=True, zorder=4.0):
    """Draw the maneuver envelope: shaded inside, a heavy black boundary. The closing segment on
    the axis, between the two stall speeds, is not drawn (it is not a boundary of the loads)."""
    P = envelope_outline()
    if shade:
        ax.add_patch(Polygon(P, closed=True, fc=HIGHLIGHT, ec="none", zorder=zorder - 2.0))
    return ax.plot(P[:, 0], P[:, 1], zorder=zorder, **ENV_KW)[0]


def _vn_axes(ax, xlabel=True, ylabel=True, ticks=True):
    ax.set_xlim(*V_AXIS)
    ax.set_ylim(*N_AXIS)
    ax.set_xticks(np.arange(0.0, 46.0, 10.0))
    ax.set_yticks(np.arange(-6.0, 8.1, 2.0))
    ax.set_xticks(np.arange(0.0, 46.0, 10.0))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: f"{t:.0f}".replace("-", "−")))
    if xlabel:
        ax.set_xlabel("Equivalent airspeed, m/s")
    if ylabel:
        ax.set_ylabel("Load factor, $n$")
    if not ticks:
        ax.tick_params(labelbottom=xlabel, labelleft=ylabel)
    ax.axhline(0.0, color=INK, lw=0.8, zorder=1.5)


def _gust_ray(ax, U, V_end, sign=1, **kw):
    """A raw gust line from n = 1 at zero speed to the speed V_end."""
    V = np.array([0.0, V_end])
    n = 1.0 + sign * X.k_gust() * U * V * X.AW * EX["rho"] / (2.0 * X.WS)
    return ax.plot(V, n, solid_capstyle="butt", **kw)[0]


# ================================================================================ figures
def load_path():
    """From each source of load to the keel, through the member and the joint that carry it."""
    fig, ax = canvas(6.7, 4.55)
    rows = [("Air on the wing", "Wing spar, carbon tube", "Wing mount, two nylon bolts"),
            ("Air on the tails", "Tail spars, carbon tubes", "Glue lines at the tail slot and the fin root"),
            ("Mass items: motor, battery, camera, avionics", "Trays, straps, and mounts", "Screws and bonds"),
            ("Ground at touchdown", "Wheels and gear legs, music wire", "Gear plates and nose block")]
    w_src, w_mem, w_jnt, gap = 1.42, 1.42, 1.42, 0.30
    x_src = 0.05 + w_src / 2
    x_mem = x_src + w_src / 2 + gap + w_mem / 2
    x_jnt = x_mem + w_mem / 2 + gap + w_jnt / 2
    x_keel0 = x_jnt + w_jnt / 2 + gap
    w_keel = 6.65 - x_keel0
    ys = [3.72, 2.62, 1.52, 0.42]
    hs = [box_height(ax, s, w, FS_SMALL) for r in rows for s, w in zip(r, (w_src, w_mem, w_jnt))]
    h = max(hs)
    heads = []
    for k, (r, y) in enumerate(zip(rows, ys)):
        b1 = box(ax, (x_src, y), r[0], w=w_src, h=h, fs=FS_SMALL, fill="white", name=f"src{k}")
        b2 = box(ax, (x_mem, y), r[1], w=w_mem, h=h, fs=FS_SMALL, name=f"mem{k}")
        b3 = box(ax, (x_jnt, y), r[2], w=w_jnt, h=h, fs=FS_SMALL, name=f"jnt{k}")
        route(ax, b1, "right", b2, "left")
        route(ax, b2, "right", b3, "left")
        heads.append(b3)
    top, bot = ys[0] + h / 2, ys[-1] - h / 2
    keel = box(ax, (x_keel0 + w_keel / 2, 0.5 * (top + bot)), "Keel and fuselage shell: the beam where every path meets",
               w=w_keel, h=top - bot, fs=FS_SMALL, fill=HIGHLIGHT, name="keel")
    for b3 in heads:
        route(ax, b3, "right", keel, "left", dst_f=(b3.cy - bot) / (top - bot))
    # column heads
    for x, s in ((x_src, "Source of load"), (x_mem, "Member that carries it"), (x_jnt, "Joint"),
                 (x_keel0 + w_keel / 2, "Fuselage beam")):
        text(ax, (x, top + 0.08), s, direction=90, dist=2, fs=FS_SMALL, backing=False, fontweight="bold")
    # the fuselage beam spans every row: each joint box ends inside its height
    assert all(keel.cy - keel.h / 2 <= b.cy - b.h / 2 and b.cy + b.h / 2 <= keel.cy + keel.h / 2 for b in heads)
    assert all(b.cx + b.w / 2 < keel.cx - keel.w / 2 for b in heads), "the joints lie left of the beam"
    trim_canvas(fig)
    save_figure(fig, "p81-load-path")


def structure():
    """The primary structure of the example in a side view to scale: what carries load, and the
    covering that only holds the shape. The shell outline is thin gray, as if transparent; the
    members that carry load are heavy black or dark gold, and the rear fuselage shell (the
    tailcone), the one shell that carries load, is drawn heavy from the wing trailing edge aft.
    The spar sections are enlarged so that they show at page width."""
    from chapter_7.drawing7 import side, fin_side, XLIM, LW, PART_FILL
    from chapter_5.drawing5 import fuselage_points
    from chapter_6.example import CH7 as C6
    r = GEO["d_f"] / 2.0
    L = GEO["l_f"]
    zg = X.Z_GROUND
    xlim, ylim = (XLIM[0] + 0.17, XLIM[1]), (zg - 0.13, 0.43)
    fig, ax = canvas(6.7, xlim=xlim, ylim=ylim)
    D = C6["propeller_diameter_m"]
    side(ax, D, parts=("htail", "wing"), zorder=3.0, hinges=False)
    # the fin from the fuselage top line (Chapter 7 starts it 10 mm lower, under an opaque shell)
    fxy = fin_side()
    fxy[:, 1] = np.maximum(fxy[:, 1], r)
    fin = ax.add_patch(opaque(Polygon(fxy, closed=True, fc=PART_FILL, ec=INK, lw=LW, joinstyle="round", zorder=3.0)))
    polys = [p for p in ax.patches if isinstance(p, Polygon)]
    htail = next(p for p in polys if abs(p.get_xy()[:, 0].min() - (X.X_T - 0.25 * X.CTT)) < 1e-6)
    wing = next(p for p in polys if abs(p.get_xy()[:, 0].min() - (X.X_QC - 0.25 * X.CR)) < 2e-3)
    assert abs(htail.get_xy()[:, 1].mean()) < 0.01, "the horizontal tail lies on the centerline"
    # the shell: a thin gray outline under the wing root section (which hides it where they overlap)
    P = fuselage_points(60)
    ax.add_patch(Polygon(P, closed=True, fc="none", ec=GRAY, lw=0.9, zorder=2.5))
    # the tailcone, from the trailing edge of the wing root aft: drawn as primary structure
    x0 = STRUCT["tailcone_x"]
    t = np.linspace(np.pi / 2.0, -np.pi / 2.0, 41)
    tc = np.vstack([[(x0, r)], np.column_stack([L - r + r * np.cos(t), r * np.sin(t)]), [(x0, -r)]])
    cone = ax.plot(tc[:, 0], tc[:, 1], color=INK, lw=2.6, zorder=5.5, solid_capstyle="butt", solid_joinstyle="round")[0]
    # the keel: a spruce strip let into the bottom of the shell, from the firewall to the tail, dark gold;
    # its flat underside forms the bottom of the fuselage
    k0, k1 = STRUCT["keel_x"]
    kh = X.KEEL[1] / 1000.0
    keel = ax.add_patch(Rectangle((k0, STRUCT["keel_z"] - kh / 2), k1 - k0, kh, fc=AGED, ec=INK, lw=1.2, zorder=6.0))
    # the spars end on, filled black and enlarged (10 mm and 6 mm tubes drawn 16 mm and 12 mm)
    zs = GEO["z_wing"] + 0.016
    spar = on_part(ax.add_patch(Circle((X.X_QC, zs), 0.008, fc=INK, ec=INK, lw=0.8, zorder=6.0)), wing)
    hspar = on_part(ax.add_patch(Circle((X.X_T, 0.0), 0.006, fc=INK, ec=INK, lw=0.8, zorder=6.0)), htail)
    wd = X.WHEEL_D
    xn, xm = GEAR["x_n"], GEAR["x_m"]
    z_ax = zg + wd / 2.0
    LEG = dict(color=INK, lw=2.6, zorder=6.5, solid_capstyle="butt")
    ax.plot([xn, xn], [-r, z_ax], **LEG)
    ax.plot([xm, xm], [GEAR["z_root_m"], z_ax], **LEG)
    for x in (xn, xm):
        ax.add_patch(opaque(Circle((x, z_ax), wd / 2.0, fc="white", ec=INK, lw=1.2, zorder=6.8)))
        ax.add_patch(Circle((x, z_ax), 0.006, fc=INK, ec=INK, zorder=6.9))
    ax.plot([xlim[0] + 0.02, xlim[1] - 0.02], [zg, zg], color=INK, lw=0.9, zorder=2)
    fin_top = r + X.HV * 0.92
    ax.plot([X.X_V, X.X_V], [r, fin_top], color=INK, lw=2.6, zorder=5.8, solid_capstyle="butt")
    # labels, each beside its member
    callout(ax, (X.X_QC, zs + 0.008), "wing spar, carbon tube", at=(X.X_QC - 0.07, 0.205), fs=FS_SMALL)
    text(ax, (0.62, STRUCT["keel_z"] - kh / 2), "keel, spruce strip", direction=-90, dist=4, fs=FS_SMALL, backing=False)
    text(ax, (xn, -0.105), "nose leg", direction=0, dist=6, fs=FS_SMALL, backing=False)
    text(ax, (xm + wd / 2.0, z_ax), "main legs,\nmusic wire", direction=0, dist=6, fs=FS_SMALL, backing=False)
    text(ax, (htail.get_xy()[:, 0].min(), 0.0), "horizontal tail spar", direction=180, dist=5, fs=FS_SMALL,
         backing=False)
    text(ax, (X.X_V, r + 0.16), "fin spar", direction=0, dist=5, fs=FS_SMALL, backing=False)
    callout(ax, (0.70, r + 0.002), "rear fuselage shell (tailcone),\nbalsa: carries the torsion\nof the fin",
            at=(0.62, 0.20), fs=FS_SMALL)
    text(ax, (0.19, 0.0), "front fuselage shell:\nholds the shape", fs=FS_SMALL, color=GRAY, backing=False)
    # measured from the drawing: the keel at its length, inside the shell; the heavy tailcone
    # outline from the wing trailing edge to the tail
    kx = keel.get_x(), keel.get_x() + keel.get_width()
    close_to(kx[1] - kx[0], STRUCT["keel_x"][1] - STRUCT["keel_x"][0], 1e-12, "the keel is drawn at its length")
    assert kx[0] > r * 0.9 and kx[1] < L, "the keel lies inside the shell, from the firewall"
    close_to(keel.get_y(), -X.keel_edge(X.KEEL[0]), 1e-12, "the keel underside at the lower edges, on the outer skin")
    close_to(float(fin.get_xy()[:, 1].min()), r, 1e-12, "the fin starts at the fuselage top line")
    xd = cone.get_xdata()
    close_to(float(np.min(xd)), STRUCT["tailcone_x"], 1e-12, "the tailcone starts at the wing trailing edge")
    close_to(float(np.max(xd)), L, 1e-9, "and ends at the tail")
    assert spar.get_radius() > 0.005 and hspar.get_radius() > 0.003, "the spar marks are enlarged"
    trim_canvas(fig)
    save_figure(fig, "p81-structure")


def _speed_names(ax, vn, names, y=N_AXIS[0] + 0.45, y0=N_AXIS[0] + 1.45):
    """Thin dotted verticals from the band at the bottom up to the envelope, and the names of
    the speeds in the band, each centered on its speed (or set to one side: "l" or "r")."""
    for name, V, top, side_ in names:
        ax.plot([V, V], [y0, top], zorder=2, **SPEED_KW)
        ha = {"c": "center", "l": "right", "r": "left"}[side_]
        dx = {"c": 0, "l": 2, "r": -2}[side_]
        text(ax, (V, y), name, fs=FS_SMALL, ha=ha, offset=(dx, 0), backing=False)


def _cert_lines(ax, vn, zorder=3.5):
    """The certification gust envelope, raw: from n = 1 to the gust at V_C, then straight to the
    gust at V_D (14 CFR 23.333(c)), up and down."""
    for s in (1, -1):
        ax.plot([0.0, vn["VC"], vn["VD"]], [1.0, 1.0 + s * (vn["ng_cert_C"] - 1.0), 1.0 + s * (vn["ng_cert_D"] - 1.0)],
                zorder=zorder, solid_joinstyle="miter", **CERT_KW)


def _site_lines(ax, vn, zorder=4.5):
    """The operational gust envelope of the flying field, the same construction."""
    for s in (1, -1):
        ax.plot([0.0, vn["VC"], vn["VD"]], [1.0, 1.0 + s * (vn["ng_site_C"] - 1.0), 1.0 + s * (vn["ng_site_D"] - 1.0)],
                zorder=zorder, **SITE_KW)


def vn_steps():
    """The V-n diagram in its first four steps on one scale: what each step adds (black), on top
    of the steps before (gray). Step 5, the assembled diagram, is the next figure."""
    v = _printed()
    vn = X.vn()
    fig, axs = data_axes(6.7, 5.9, nrows=2, ncols=2, grid=False)
    fig.subplots_adjust(left=0.085, right=0.985, bottom=0.09, top=0.94, hspace=0.34, wspace=0.10)
    titles = ["1  Stall lines", "2  Limit load factors", "3  Design speeds", "4  Gust lines"]
    OLD = dict(color=GRAY, lw=1.2, solid_capstyle="butt")
    NEW = dict(color=INK, lw=2.0, solid_capstyle="butt")
    drawn = {}
    for k, ax in enumerate(axs.flat):
        _vn_axes(ax, xlabel=k >= 2, ylabel=k % 2 == 0, ticks=False)
        ax.set_title(titles[k], loc="left", fontsize=FS_LABEL, pad=9)
        st = NEW if k == 0 else OLD
        # step 1 carries the stall lines on to 40 m/s; the upper one leaves the frame (clipped there)
        Vp = np.linspace(vn["VS"], vn["VA"] if k >= 1 else 40.0, 150)
        Vq = np.linspace(vn["VSn"], vn["VAn"] if k >= 1 else 40.0, 150)
        drawn[k] = ax.plot(Vp, _stall(Vp, EX["CLmax"]), zorder=4, **st)[0]
        ax.plot(Vq, -_stall(Vq, -VN["CLmin"]), zorder=4, **st)
        ax.plot([vn["VS"]] * 2, [0.0, 1.0], zorder=4, **st)
        ax.plot([vn["VSn"]] * 2, [0.0, -1.0], zorder=4, **st)
        if k == 0:
            V0 = np.linspace(0.0, vn["VS"], 40)
            ax.plot(V0, _stall(V0, EX["CLmax"]), zorder=3, **STALL_EXT_KW)
            V0 = np.linspace(0.0, vn["VSn"], 40)
            ax.plot(V0, -_stall(V0, -VN["CLmin"]), zorder=3, **STALL_EXT_KW)
            text(ax, (vn["VS"], 1.0), "$V_S$", direction=140, dist=7, fs=FS_SMALL, backing=False)
            text(ax, (vn["VSn"], -1.0), "$V_S^-$", direction=-145, dist=7, fs=FS_SMALL, backing=False)
            text(ax, (24.0, float(_stall(24.0, EX["CLmax"]))), "stall line", direction=-35, dist=8, fs=FS_SMALL,
                 backing=False)
            text(ax, (26.5, float(-_stall(26.5, -VN["CLmin"]))), "inverted stall line", direction=40, dist=8,
                 fs=FS_SMALL, backing=False)
        if k >= 1:
            # step 2 draws the limits to the right; step 3 closes them at V_D
            st = NEW if k == 1 else OLD
            ax.plot([vn["VA"], vn["VD"]], [vn["npos"]] * 2, zorder=4, **st)
            ax.plot([vn["VAn"], vn["VD"]], [vn["nneg"]] * 2, zorder=4, **st)
            if k >= 2:
                ax.plot([vn["VD"]] * 2, [vn["nneg"], vn["npos"]], zorder=4, **(NEW if k == 2 else OLD))
            if k == 1:
                text(ax, (31.0, vn["npos"]), f"$n^+$ = {v['npos']}", direction=90, dist=5, fs=FS_SMALL, backing=False)
                text(ax, (31.0, vn["nneg"]), f"$n^-$ = {v['nneg']}", direction=-90, dist=7, fs=FS_SMALL, backing=False)
        if k == 2:
            # the speeds this step adds, black dotted, named in two rows at the bottom
            lo, hi = N_AXIS[0] + 1.0, N_AXIS[0] + 2.75
            for name, V, row, side_ in (("$V_A$", vn["VA"], lo, "l"), ("$V_C$", vn["VC"], hi, "r"),
                                        ("$V_\\mathrm{max}$", vn["Vmax"], lo, "c"), ("$V_{NE}$", vn["VNE"], hi, "c"),
                                        ("$V_D$", vn["VD"], lo, "c")):
                y0 = row + 1.1
                ax.plot([V, V], [y0, vn["nneg"]], zorder=2.1, color=INK, lw=0.9, ls=(0, (1.2, 2.2)))
                ha = {"c": "center", "l": "right", "r": "left"}[side_]
                text(ax, (V, row), name, fs=FS_SMALL, ha=ha, offset=({"c": 0, "l": 2, "r": -2}[side_], 0),
                     backing=False)
        if k == 3:
            _cert_lines(ax, vn)
            _site_lines(ax, vn)
            text(ax, (7.8, 5.7), "certification", fs=FS_SMALL, color=STEEL, backing=False)
            text(ax, (33.0, 1.45), "operational", fs=FS_SMALL, color=text_color(4), backing=False)
    close_to(float(_stall(vn["VA"], EX["CLmax"])), vn["npos"], 1e-9, "the corner is on the stall line")
    # step 1 draws the whole stall line (no flat top): its last point is the stall load factor at 40 m/s
    close_to(float(drawn[0].get_ydata()[-1]), float(_stall(40.0, EX["CLmax"])), 1e-9, "the stall line is not clipped")
    assert float(drawn[0].get_ydata()[-1]) > N_AXIS[1], "it leaves the frame at the top"
    save_figure(fig, "p81-vn-steps")


def vn_diagram():
    """The assembled V-n diagram: the envelope, the operational gust lines and V_NO, and the raw
    certification gust lines with the cruise gust capped by the stall line. The gust speeds are
    given in the caption."""
    v = _printed()
    vn = X.vn()
    fig, ax = data_axes(6.7, 5.4, grid=False)
    fig.subplots_adjust(left=0.085, right=0.975, bottom=0.095, top=0.985)
    _vn_axes(ax)
    env = envelope(ax)
    # the stall lines past the corners, a little past cruise speed: where the gusts at cruise are capped
    V1 = np.linspace(vn["VA"], vn["VC"] + 1.2, 30)
    ax.plot(V1, _stall(V1, EX["CLmax"]), zorder=3.8, **STALL_EXT_KW)
    V2 = np.linspace(vn["VAn"], vn["VC"] + 1.2, 40)
    ax.plot(V2, -_stall(V2, -VN["CLmin"]), zorder=3.8, **STALL_EXT_KW)
    _cert_lines(ax, vn)
    _site_lines(ax, vn)
    # the operational gust line at cruise, carried on to the positive limit: V_NO
    ax.plot([vn["VC"], vn["VNO"]], [vn["ng_site_C"], vn["npos"]], zorder=4.4, color=SITE_KW["color"], lw=1.0,
            ls=(0, (1.5, 2.0)))
    ax.plot([vn["VNO"]], [vn["npos"]], "o", ms=MS_POINT, mfc=SITE_KW["color"], mec=SITE_KW["color"], mew=1.5, zorder=7)
    text(ax, (vn["VNO"], vn["npos"]), f"$V_{{NO}}$ = {v['VNO']} m/s", direction=55, dist=8, fs=FS_SMALL)
    # the certification gusts at cruise, capped by the stall lines (the lower value is in the caption)
    n_neg_cap = float(-_stall(vn["VC"], -VN["CLmin"]))
    for nn in (vn["nstall_C"], n_neg_cap):
        ax.plot([vn["VC"]], [nn], "s", ms=MS_POINT, mfc=STEEL, mec=STEEL, mew=1.5, zorder=7)
    callout(ax, (vn["VC"], vn["nstall_C"]), f"capped by\nstall: {v['nstall-C']}", at=(19.6, 4.7), fs=FS_SMALL,
            color=STEEL, ha="center", gap=6, backing=False)
    text(ax, (vn["VC"], vn["ng_cert_C"]), v["ng-cert-C"], direction=90, dist=5, fs=FS_SMALL, color=STEEL)
    text(ax, (vn["VD"], vn["ng_cert_D"]), v["ng-cert-D"], direction=0, dist=5, fs=FS_SMALL, color=STEEL)
    text(ax, (12, 6.9), "certification gust", fs=FS_SMALL, color=STEEL)
    text(ax, (33.0, 1.30), "operational gust", fs=FS_SMALL, color=text_color(4), backing=HIGHLIGHT)
    # the speeds, named in the band at the bottom
    _speed_names(ax, vn, [("$V_S$", vn["VS"], 0.0, "c"), ("$V_A$", vn["VA"], vn["nneg"], "l"),
                          ("$V_C$", vn["VC"], vn["nneg"], "r"), ("$V_\\mathrm{max}$", vn["Vmax"], vn["nneg"], "c"),
                          ("$V_{NE}$", vn["VNE"], vn["nneg"], "c"), ("$V_D$", vn["VD"], vn["nneg"], "c")])
    text(ax, (29.5, vn["npos"]), f"$n^+$ = {v['npos']}", direction=90, dist=5, fs=FS_SMALL)
    text(ax, (29.4, vn["nneg"]), f"$n^-$ = {v['nneg']}", direction=-90, dist=7, fs=FS_SMALL)
    assert vn["Vmax"] < vn["VNO"] < vn["VNE"] < vn["VD"], "the order of the speeds on the axis"
    close_to(vn["ng_site_C"] + (vn["VNO"] - vn["VC"]) * (vn["ng_site_C"] - 1.0) / vn["VC"], vn["npos"], 1e-9,
             "the operational gust line reaches the positive limit at V_NO")
    # measured from the drawing: the envelope's top runs at n+ to V_D
    P = np.column_stack([env.get_xdata(), env.get_ydata()])
    close_to(float(P[:, 1].max()), vn["npos"], 1e-9, "the top of the envelope is n+")
    close_to(float(P[:, 0].max()), vn["VD"], 1e-9, "its right side is V_D")
    save_figure(fig, "p81-vn-diagram")


def make_all():
    load_path()
    structure()
    vn_steps()
    vn_diagram()


# ===================================================================== printed values
N_CHOICES = (2.8, 3.8, 5.0)      # limit load factors compared on the page
WS_LOW = 80.0                    # N/m^2, a lower wing loading for the comparison of a pull-up and a gust


def _choice():
    """What a limit load factor allows (bank angle, gust at the cruise speed) and what it costs (spar mass),
    and the pull-up and the gust at the cruise speed at two wing loadings."""
    p, v = _printed(), {}
    vn = X.vn()
    ws, VC = num(p["WS"]) if "WS" in p else num(fmt_dec(X.WS, 1)), X.V_CRUISE
    for i, n in enumerate(N_CHOICES):
        v[f"nc-n-{i}"] = fmt_dec(n, 1)
        v[f"nc-VA-{i}"] = fmt_dec(vn["VS"] * math.sqrt(n), 2)
        v[f"nc-bank-{i}"] = fmt_dec(math.degrees(math.acos(1.0 / n)), 0)
        v[f"nc-U-{i}"] = fmt_dec(2.0 * ws * (n - 1.0) / (vn["Kg"] * X.RHO * VC * X.AW), 1)
        v[f"nc-spar-{i}"] = fmt_dec(n / vn["npos"], 2)
    mu = X.gust_mass_ratio(WS_LOW)
    v["wl-ws"] = fmt_dec(WS_LOW, 0)
    v["wl-pull-now"], v["wl-pull-low"] = fmt_dec(float(X.n_stall(VC)), 2), fmt_dec(float(X.n_stall(VC, ws=WS_LOW)), 2)
    U = X.VN["U_site"][0]
    v["wl-gust-now"] = fmt_dec(float(X.n_gust(VC, U)) - 1.0, 2)
    v["wl-gust-low"] = fmt_dec(X.k_gust(mu) * U * VC * X.AW * X.RHO / (2.0 * WS_LOW), 2)
    v["wl-factor-pull"] = fmt_dec(num(v["wl-pull-low"]) / num(v["wl-pull-now"]), 2)
    v["wl-factor-gust"] = fmt_dec(num(v["wl-gust-low"]) / num(v["wl-gust-now"]), 2)
    return v


def values():
    """Every number page 8.1 prints."""
    v = {**_printed(), **_choice()}
    skip = {"CLmin-abs", "nneg-abs", "VD-short", "Uc-ft", "Ud-ft"}
    for k, val in v.items():
        if k not in skip:
            record(TAG, k, val)
    if os.environ.get("TABLES"):
        for k, val in v.items():
            print(f"{k:16s} {val}")

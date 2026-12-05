"""The example aircraft of Chapter 7 from the side and from above, to scale, and the boxes of
its equipment.

Geometry in meters from chapter_5/example.py (the wing, the tails and the fuselage of the
invented survey aircraft) with the datum of Chapter 7: x from the nose, positive aft; y from
the plane of symmetry, positive toward the right wing; z from the fuselage centerline,
positive up. On the page the nose is to the left. In the top view the right wing is at the
top of the figure (the aircraft is seen from above, flying to the left). The module also holds
the one drawing of a servo that the schematics of pages 7.1 and 7.2 share.

The wing root section is the SD7062 airfoil of the example, from the coordinate file of the
UIUC Airfoil Coordinates Database (m-selig.ae.illinois.edu/ads/coord/sd7062.dat). The tail
sections are NACA 0009, from the four-digit equation. The landing gear is not drawn.
"""
import math

import numpy as np
from matplotlib.patches import PathPatch, Polygon, Rectangle
from matplotlib.path import Path as MPath

from diagrams import INK, GRAY, STEEL, LW_OUTLINE, LW_DETAIL, LW_FINE, PART_FILL, opaque
from chapter_2.drawing2 import naca4
from chapter_5.example import GEO, N, chord
from chapter_5.drawing5 import wing_points, htail_points, fuselage_points, fin_line

LW = LW_OUTLINE * 0.7

SD7062 = np.array([
    (1.00000, 0.00000), (0.99652, 0.00057), (0.98634, 0.00242), (0.97004, 0.00571), (0.94818, 0.01036),
    (0.92127, 0.01615), (0.88967, 0.02289), (0.85381, 0.03049), (0.81427, 0.03885), (0.77166, 0.04778),
    (0.72662, 0.05702), (0.67973, 0.06626), (0.63154, 0.07517), (0.58254, 0.08347), (0.53322, 0.09089),
    (0.48402, 0.09723), (0.43540, 0.10229), (0.38779, 0.10592), (0.34159, 0.10801), (0.29720, 0.10846),
    (0.25496, 0.10722), (0.21521, 0.10428), (0.17825, 0.09965), (0.14432, 0.09340), (0.11363, 0.08562),
    (0.08637, 0.07647), (0.06269, 0.06616), (0.04272, 0.05491), (0.02650, 0.04300), (0.01410, 0.03081),
    (0.00562, 0.01871), (0.00103, 0.00711), (0.00027, -0.00327), (0.00425, -0.01115), (0.01414, -0.01701),
    (0.02991, -0.02205), (0.05099, -0.02623), (0.07710, -0.02948), (0.10798, -0.03179), (0.14328, -0.03319),
    (0.18265, -0.03367), (0.22570, -0.03327), (0.27199, -0.03206), (0.32105, -0.03010), (0.37238, -0.02747),
    (0.42547, -0.02426), (0.47979, -0.02064), (0.53477, -0.01680), (0.58975, -0.01295), (0.64403, -0.00927),
    (0.69692, -0.00593), (0.74768, -0.00307), (0.79557, -0.00079), (0.83990, 0.00087), (0.87998, 0.00189),
    (0.91518, 0.00230), (0.94491, 0.00216), (0.96864, 0.00163), (0.98593, 0.00092), (0.99646, 0.00027),
    (1.00001, 0.00000)])
assert abs((SD7062[:, 1].max() - SD7062[:, 1].min()) - GEO["tc"]) < 0.005, "the section is 14% thick"


def wing_root_side():
    """The wing root section in the side view: (x, z) outline in meters."""
    c = N("cr")
    return SD7062 * c + np.array([GEO["x_qc"] - 0.25 * c, GEO["z_wing"]])


def htail_side():
    c = N("ct_t")
    return naca4("0009") * c + np.array([GEO["x_qc"] + GEO["l_t"] - 0.25 * c, 0.0])


def fin_side():
    """The rectangular vertical tail on top of the fuselage: (x, z) outline."""
    c, h, r = N("cv"), N("hv"), GEO["d_f"] / 2.0
    x0 = GEO["x_qc"] + GEO["l_v"] - 0.25 * c
    return np.array([(x0, r - 0.01), (x0, r + h), (x0 + c, r + h), (x0 + c, r - 0.01)])


def break_line(ax, p0, p1, at=(0.5,), amp=3.0, lw=LW_FINE, zorder=6.0, color=INK):
    """The break line of a part that is cut short: a thin straight line from p0 to p1 (data) with
    a zigzag `amp` points high at each fraction of `at`. Returns the Line2D."""
    from diagrams import pt
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0
    L = float(np.hypot(*d))
    u = d / L
    n = np.array([-u[1], u[0]])
    a = pt(ax, amp)
    pts = [p0]
    for f in sorted(at):
        c = p0 + f * d
        pts += [c - 1.5 * a * u, c - 0.5 * a * u + a * n, c + 0.5 * a * u - a * n, c + 1.5 * a * u]
    pts.append(p1)
    P = np.array(pts)
    ln = ax.plot(P[:, 0], P[:, 1], color=color, lw=lw, zorder=zorder, solid_joinstyle="miter", solid_capstyle="butt")[0]
    ln.set_gid("break-line")
    return ln


HINGE_LS = (0, (4.0, 2.5))          # the hinge line of a control surface: thin, dashed
FIN_STUB = 0.060                    # m, height of the vertical tail kept in the side view above the fuselage


def hinge_x():
    """Stations (m) of the hinge lines of the elevator and of the rudder."""
    xe = GEO["x_qc"] + GEO["l_t"] + (0.75 - GEO["E"]) * N("ct_t")
    xr = GEO["x_qc"] + GEO["l_v"] + (0.75 - GEO["cr_cv"]) * N("cv")
    return xe, xr


def side(ax, D_prop, parts=("fin", "fuselage", "htail", "wing", "prop"), lw=LW, zorder=3.0, fin_top=None, hinges=True):
    """Draw the example aircraft from the left side in meters (x to the right, z up), nose at
    the origin. fin_top cuts the vertical tail at that height and closes it with a break line (a
    layout drawing does not need its top). hinges: the hinge lines of the elevator and the rudder,
    thin and dashed. Where the trailing edge of the wing root runs along the top of the fuselage,
    only the wing is drawn. Returns nothing; the axes are in meters."""
    r = GEO["d_f"] / 2.0
    xe, xr = hinge_x()
    for k, name in enumerate(parts):
        z = zorder + 0.1 * k
        if name == "prop":
            ax.add_patch(opaque(Rectangle((-0.006, -D_prop / 2.0), 0.006, D_prop, fc=PART_FILL, ec=INK, lw=lw, zorder=z)))
            continue
        xy = dict(fin=fin_side, fuselage=fuselage_points, htail=htail_side, wing=wing_root_side)[name]()
        if name == "fin" and fin_top is not None:
            x0, x1 = xy[:, 0].min(), xy[:, 0].max()
            ax.add_patch(opaque(Rectangle((x0, r - 0.01), x1 - x0, fin_top - r + 0.01, fc=PART_FILL, ec="none", zorder=z)))
            for x in (x0, x1):
                ax.plot([x, x], [r, fin_top], color=INK, lw=lw, zorder=z, solid_capstyle="butt")
            break_line(ax, (x0, fin_top), (x1, fin_top), at=(0.3, 0.7), zorder=z)
            if hinges:
                ax.plot([xr, xr], [r, fin_top], color=INK, lw=LW_FINE, ls=HINGE_LS, zorder=z)
            continue
        opaque(ax.add_patch(Polygon(xy, closed=True, fc=PART_FILL, ec=INK, lw=lw, joinstyle="round", zorder=z)))
        if name == "fuselage" and "wing" in parts:
            # the wing root lies on the top of the fuselage: hide the fuselage line under the wing
            w = wing_root_side()
            ax.add_patch(Rectangle((w[:, 0].min() + 0.004, r - 0.0013), w[:, 0].max() - w[:, 0].min() - 0.003, 0.0026,
                                   fc=PART_FILL, ec="none", zorder=z + 0.01))
        if name == "fin" and hinges:
            ax.plot([xr, xr], [r, xy[:, 1].max()], color=INK, lw=LW_FINE, ls=HINGE_LS, zorder=z)
        if name == "htail" and hinges:
            t = 0.5 * 0.09 * N("ct_t") * 0.75
            ax.plot([xe, xe], [-t, t], color=INK, lw=LW_FINE, zorder=z + 0.01)


def top(ax, D_prop, parts=("htail", "fuselage", "wing", "fin", "prop"), lw=LW, zorder=3.0, flip=False):
    """Draw the example aircraft from above in meters, nose at the origin, nose to the left. The
    screen ordinate is +y, so the right wing (y > 0) is at the top of the figure, as an observer
    above the aircraft sees it when it flies to the left. flip=True gives the mirror image, the
    view from below. Returns s, the sign that maps y to the screen (+1, or -1 with flip)."""
    s = -1.0 if flip else 1.0
    for k, name in enumerate(parts):
        z = zorder + 0.1 * k
        if name == "fin":
            f = fin_line()
            ax.plot(f[:, 0], s * f[:, 1], color=INK, lw=lw * 1.6, solid_capstyle="butt", zorder=z)
        elif name == "prop":
            ax.add_patch(opaque(Rectangle((-0.006, -D_prop / 2.0), 0.006, D_prop, fc=PART_FILL, ec=INK, lw=lw, zorder=z)))
        else:
            xy = dict(htail=htail_points, fuselage=fuselage_points, wing=wing_points)[name]()
            xy = np.column_stack([xy[:, 0], s * xy[:, 1]])
            opaque(ax.add_patch(Polygon(xy, closed=True, fc=PART_FILL, ec=INK, lw=lw, joinstyle="round", zorder=z)))
    return s


def _clip(xy, ymin):
    """The polygon xy cut by the line y = ymin (the part with y >= ymin is kept)."""
    out = []
    n = len(xy)
    for i in range(n):
        a, b = xy[i], xy[(i + 1) % n]
        ina, inb = a[1] >= ymin, b[1] >= ymin
        if ina:
            out.append(tuple(a))
        if ina != inb:
            t = (ymin - a[1]) / (b[1] - a[1])
            out.append((a[0] + t * (b[0] - a[0]), ymin))
    return np.array(out)


def _outline(ax, pts, s, cut, lw, zorder):
    """A planform outline, cut open at the line y = cut (the cut edge is not drawn). Returns the
    two ends of the cut (x values) or None when the planform is not cut."""
    xy = _clip(np.column_stack([pts[:, 0], s * pts[:, 1]]), cut)
    n = len(xy)
    run = []
    if not any(abs(q[1] - cut) < 1e-12 for q in xy):
        ax.add_patch(Polygon(xy, closed=True, fc="none", ec=INK, lw=lw, joinstyle="round", zorder=zorder))
        return None
    k0 = next(i for i in range(n) if abs(xy[i][1] - cut) < 1e-12 and abs(xy[(i + 1) % n][1] - cut) > 1e-12)
    for j in range(n):
        q = xy[(k0 + j) % n]
        run.append(q)
        if j and abs(q[1] - cut) < 1e-12:
            break
    ax.add_patch(PathPatch(MPath(np.array(run)), fc="none", ec=INK, lw=lw, joinstyle="round", capstyle="butt",
                           zorder=zorder))
    xs = sorted(q[0] for q in run if abs(q[1] - cut) < 1e-12)
    return xs[0], xs[-1]


def top_outline(ax, D_prop, cut, s=1.0, lw=LW, spar=True, hinges=True):
    """The example aircraft from above as outlines (no fill, so zones drawn under it show), nose
    to the left, the right wing at the top of the figure (screen ordinate = s*y with s = +1, the
    view from above). The left wing and the left half of the horizontal tail are cut at the screen ordinate `cut` and
    closed with a break line. The vertical tail is a thin closed outline on the centerline, the
    carbon wing spar a heavy line, the hinge lines of the ailerons and the elevator thin and
    dashed. Returns dict(wing_cut=(x0, x1), tail_cut=(x0, x1))."""
    out = {}
    for name, pts, z in (("tail_cut", htail_points(), 3.0), ("fus", fuselage_points(), 3.1), ("wing_cut", wing_points(), 3.2)):
        ends = _outline(ax, pts, s, cut, lw, z)
        if ends is not None:
            out[name] = ends
            break_line(ax, (ends[0] - 0.012, cut), (ends[1] + 0.012, cut), at=(0.5,), zorder=z + 0.05)
    # the vertical tail: its section, a thin closed outline
    c, x0 = N("cv"), GEO["x_qc"] + GEO["l_v"] - 0.25 * N("cv")
    sec = naca4("0009") * c + np.array([x0, 0.0])
    ax.add_patch(Polygon(sec, closed=True, fc=PART_FILL, ec=INK, lw=LW_FINE, joinstyle="round", zorder=3.3))
    ax.add_patch(Rectangle((-0.006, -D_prop / 2.0), 0.006, D_prop, fc="white", ec=INK, lw=lw, zorder=3.4))
    b2 = N("b") / 2.0
    if spar:
        ax.plot([GEO["x_qc"], GEO["x_qc"]], [cut, b2], color=INK, lw=3.0, solid_capstyle="butt", zorder=3.6)
    if hinges:
        ya = [f * b2 for f in GEO["y_a"]]
        xa = [GEO["x_qc"] + (0.75 - GEO["ca_c"]) * float(chord(y)) for y in ya]
        ax.plot(xa, ya, color=INK, lw=LW_FINE, ls=HINGE_LS, zorder=3.5)                 # the right aileron (top of the figure)
        for y, x in zip(ya, xa):                                                          # its two ends
            ax.plot([x, GEO["x_qc"] + 0.75 * float(chord(y))], [y, y], color=INK, lw=LW_FINE, zorder=3.5)
        xe = hinge_x()[0]
        ax.plot([xe, xe], [cut, N("bt") / 2.0], color=INK, lw=LW_FINE, ls=HINGE_LS, zorder=3.5)
    return out


def ruler(ax, z, x1=1.05, fs=12):
    """The position axis under a view: ticks every 0.1 m, numbers every 0.2 m."""
    from diagrams import LW_THIN, text
    ax.plot([0.0, x1], [z, z], color=INK, lw=LW_THIN, zorder=2, solid_capstyle="butt")
    for k in range(0, 11):
        x = 0.1 * k
        long_ = k % 2 == 0
        ax.plot([x, x], [z, z - (0.012 if long_ else 0.007)], color=INK, lw=LW_THIN, zorder=2)
        if long_:
            text(ax, (x, z - 0.012), "0" if k == 0 else f"{x:.1f}", direction=-90, dist=2, fs=fs, backing=False)


# The window of the side view and of the top views: one scale and one left margin, so a
# position reads the same in every view of the chapter.
XLIM = (-0.215, 1.075)        # m
W_VIEW = 7.4                  # in, width of every view


# ------------------------------------------------------------------------------- the servo
def servo(ax, shaft, w=1.5, h=1.0, shaft_at=0.25, arm=0.62, tab=0.30, boss=0.12, zorder=4.0):
    """One drawing of a servo for every schematic of the chapter, seen from the side (canvas
    units, inches): the case, a mounting tab on each end, the output shaft near one end of the
    top (shaft_at: fraction of the case length from the left end) and the arm standing on it.
    shaft: the center of the output shaft (data). arm: the radius from the shaft to the hole of
    the arm. Returns dict(shaft, hole, x0, x1, top, bottom, tab_y, tabs=(x_left, x_right))."""
    from matplotlib.patches import Circle
    sx, sy = shaft
    x0 = sx - shaft_at * w
    top_ = sy - boss
    y0 = top_ - h
    ty = top_ - 0.38 * h                                       # the upper face of the two tabs
    tt = 0.09                                                  # their thickness
    ax.add_patch(opaque(Rectangle((x0 - tab, ty - tt), w + 2 * tab, tt, fc=PART_FILL, ec=INK, lw=LW_DETAIL, zorder=zorder)))
    ax.add_patch(opaque(Rectangle((x0, y0), w, h, fc=PART_FILL, ec=INK, lw=LW_OUTLINE, zorder=zorder + 0.1)))
    ax.add_patch(opaque(Rectangle((sx - 0.11, top_), 0.22, boss, fc=PART_FILL, ec=INK, lw=LW_DETAIL, zorder=zorder + 0.2)))
    aw = 0.055
    ax.add_patch(opaque(Polygon([(sx - 1.5 * aw, sy), (sx - aw, sy + arm + 0.10), (sx + aw, sy + arm + 0.10), (sx + 1.5 * aw, sy)],
                                closed=True, fc=PART_FILL, ec=INK, lw=LW_DETAIL, zorder=zorder + 1.0)))
    ax.add_patch(opaque(Circle((sx, sy), 0.085, fc=INK, ec=INK, zorder=zorder + 1.2)))
    ax.add_patch(opaque(Circle((sx, sy + arm), 0.045, fc="white", ec=INK, lw=1.0, zorder=zorder + 1.3)))
    return dict(shaft=(sx, sy), hole=(sx, sy + arm), x0=x0, x1=x0 + w, top=top_, bottom=y0, tab_y=ty,
                tabs=(x0 - 0.5 * tab, x0 + w + 0.5 * tab))


def box_rect(it, view="side", s=1.0):
    """(x0, y0, w, h) of an item's box in the side view (x, z) or in the top view (x, s*y)."""
    L, W, H = (v / 1000.0 for v in it["size"])
    x, y, z = it["pos"]
    if view == "side":
        return x - L / 2.0, z - H / 2.0, L, H
    return x - L / 2.0, s * y - W / 2.0, L, W


def draw_box(ax, it, view="side", s=1.0, fc="white", ec=INK, lw=LW_DETAIL, hatch=None, zorder=5.0, ls="-"):
    """Draw the box of an item to scale. Returns the Rectangle."""
    x0, y0, w, h = box_rect(it, view, s)
    return ax.add_patch(opaque(Rectangle((x0, y0), w, h, fc=fc, ec=ec, lw=lw, hatch=hatch, zorder=zorder, ls=ls)))

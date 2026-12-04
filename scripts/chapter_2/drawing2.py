"""A small fixed-wing aircraft as line art, for the force diagrams of Chapter 2.

A generic high-wing aircraft with a tractor propeller and a fixed tricycle landing gear, in
the proportions of a small electric aircraft of about 1.2 m length and 1.5 m span. It is not
a real aircraft and not a design for any request for proposal; it only gives the forces
something to act on. The wing and tail sections are NACA four-digit outlines from their
equation. Side view: nose to the left. Rear view: seen from behind.
"""
import math

import numpy as np
from matplotlib.patches import Circle, Polygon, Wedge

from figkit import GRAY, INK, LW_THIN, opaque
from diagrams import pt
from diagrams import LW_OUTLINE, PART_FILL

# side view, in units of the fuselage length: x aft from the nose, z up from the thrust line
FUSELAGE = [(0.0, 0.0), (0.03, 0.035), (0.12, 0.060), (0.30, 0.075), (0.50, 0.070), (0.75, 0.040),
            (0.97, 0.025), (1.0, 0.020), (1.0, 0.0), (0.75, -0.020), (0.50, -0.055), (0.30, -0.065),
            (0.12, -0.055), (0.03, -0.030)]
FIN = [(0.84, 0.03), (0.93, 0.20), (1.0, 0.20), (1.0, 0.03)]
WING = dict(x=0.25, z=0.070, chord=0.22, section="2412")       # set into the top of the fuselage
HTAIL = dict(x=0.86, z=0.012, chord=0.12, section="0009")      # on the tail cone, below the fin
PROP = dict(x=-0.012, half=0.14, thick=0.008)             # the propeller disc seen edge-on
WHEEL_R = 0.030
NOSE_WHEEL, MAIN_WHEEL = 0.14, 0.50                       # x of the wheel centers
WHEEL_Z = -0.165                                          # z of the wheel centers
CG = (0.36, 0.0)
SPAN = 1.25                                               # wingspan over fuselage length


def naca4(code, n=40):
    """Outline of a NACA four-digit section of unit chord from its equation: upper surface from
    the trailing edge to the leading edge, then the lower surface back. Returns an (m, 2) array."""
    m, p, t = int(code[0]) / 100.0, int(code[1]) / 10.0, int(code[2:]) / 100.0
    x = 0.5 * (1.0 - np.cos(np.linspace(0.0, math.pi, n)))
    yt = 5.0 * t * (0.2969 * np.sqrt(x) - 0.1260 * x - 0.3516 * x ** 2 + 0.2843 * x ** 3 - 0.1015 * x ** 4)
    yc = np.zeros_like(x)
    if m > 0:
        fwd = x < p
        yc[fwd] = m / p ** 2 * (2 * p * x[fwd] - x[fwd] ** 2)
        yc[~fwd] = m / (1 - p) ** 2 * ((1 - 2 * p) + 2 * p * x[~fwd] - x[~fwd] ** 2)
    upper = np.column_stack([x, yc + yt])[::-1]
    lower = np.column_stack([x, yc - yt])[1:]
    return np.vstack([upper, lower])


def _circle(c, r, n=36):
    a = np.linspace(0.0, 2 * math.pi, n, endpoint=False)
    return np.column_stack([c[0] + r * np.cos(a), c[1] + r * np.sin(a)])


def _rect(x0, x1, z0, z1):
    return np.array([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], float)


def cg_mark(ax, xy, r=4.5, zorder=9.0):
    """The center-of-gravity symbol, a circle of radius r points with two opposite quarters
    filled, at xy (data). It lies over the tails of the force arrows that start there.
    Example: cg_mark(ax, a["cg"])"""
    rr = pt(ax, r)
    ax.add_patch(Circle(xy, rr, fc="white", ec=INK, lw=0.9, zorder=zorder))
    for t0 in (0.0, 180.0):
        ax.add_patch(Wedge(xy, rr, t0, t0 + 90.0, fc=INK, ec="none", lw=0.0, zorder=zorder + 0.01))


def aircraft_side(ax, cg, length, pitch_deg=0.0, zorder=3.0, lw=LW_OUTLINE * 0.7):
    """Draw the side view with its center of gravity at `cg` (data), `length` long, nose to the
    left, pitched nose-up by pitch_deg about the center of gravity. Returns the data points
    dict(cg, nose, tail, main_contact) of the drawn aircraft."""
    th = math.radians(pitch_deg)
    c = np.asarray(cg, float)

    def place(xz):
        d = (np.asarray(xz, float) - np.array(CG)) * length          # x aft, z up, from the cg
        x, z = d[:, 0], d[:, 1]                                       # nose to the left: x aft is screen x
        return np.column_stack([x * math.cos(th) + z * math.sin(th), -x * math.sin(th) + z * math.cos(th)]) + c

    def sect(d):
        o = naca4(d["section"]) * d["chord"]
        return o + np.array([d["x"], d["z"]])

    strut = 0.006
    parts = [                                                         # back to front
        _rect(NOSE_WHEEL - strut, NOSE_WHEEL + strut, WHEEL_Z, -0.05),
        _rect(MAIN_WHEEL - strut, MAIN_WHEEL + strut, WHEEL_Z, -0.05),
        np.array(FIN, float),
        np.array(FUSELAGE, float),
        sect(HTAIL),
        sect(WING),
        _circle((NOSE_WHEEL, WHEEL_Z), WHEEL_R),
        _circle((MAIN_WHEEL, WHEEL_Z), WHEEL_R),
        _rect(PROP["x"] - PROP["thick"], PROP["x"] + PROP["thick"], -PROP["half"], PROP["half"]),
    ]
    for i, xz in enumerate(parts):
        ax.add_patch(opaque(Polygon(place(xz), closed=True, fc=PART_FILL, ec=INK, lw=lw, joinstyle="round",
                                    zorder=zorder + 0.01 * i)))
    pts = place([(0.0, 0.0), (1.0, 0.01), (MAIN_WHEEL, WHEEL_Z - WHEEL_R), CG])
    return dict(nose=pts[0], tail=pts[1], main_contact=pts[2], cg=pts[3])


def aircraft_rear(ax, cg, length, bank_deg=0.0, zorder=3.0, lw=LW_OUTLINE * 0.7):
    """Draw the same aircraft seen from behind with its center of gravity at `cg` (data), for a
    fuselage `length` long, banked to the right by bank_deg (right wing down): the fuselage, the
    high wing, the horizontal tail behind the fuselage and the main landing gear. The fin is left
    out: seen from behind it lies along the lift. Returns dict(cg, wing_right, wing_left): the
    center and the two wing tips as drawn."""
    ph = math.radians(bank_deg)
    c = np.asarray(cg, float)

    def place(yz):
        d = np.asarray(yz, float) * length                           # y to the right, z up, from the cg
        return np.column_stack([d[:, 0] * math.cos(ph) + d[:, 1] * math.sin(ph),
                                -d[:, 0] * math.sin(ph) + d[:, 1] * math.cos(ph)]) + c

    half, track, ww = SPAN / 2.0, 0.060, 0.011
    body = _circle((0.0, 0.0), 1.0)
    body[:, 0] *= 0.055                                               # an oval: 0.11 wide, 0.14 high
    body[:, 1] = 0.005 + 0.070 * body[:, 1]

    def leg(sg):
        return np.array([(sg * 0.022, -0.058), (sg * 0.036, -0.050), (sg * (track + 0.004), WHEEL_Z),
                         (sg * (track - 0.008), WHEEL_Z)], float)

    parts = [
        _rect(-0.19, 0.19, 0.006, 0.018),                             # horizontal tail, behind the fuselage
        leg(-1), leg(+1),
        body,
        _rect(-half, half, 0.058, 0.084),                             # wing, on top of the fuselage
        _rect(-track - ww, -track + ww, WHEEL_Z - WHEEL_R, WHEEL_Z + WHEEL_R),
        _rect(track - ww, track + ww, WHEEL_Z - WHEEL_R, WHEEL_Z + WHEEL_R),
    ]
    for i, yz in enumerate(parts):
        ax.add_patch(opaque(Polygon(place(yz), closed=True, fc=PART_FILL, ec=INK, lw=lw, joinstyle="round",
                                    zorder=zorder + 0.01 * i)))
    pts = place([(0.0, 0.0), (half, 0.071), (-half, 0.071)])
    return dict(cg=pts[0], wing_right=pts[1], wing_left=pts[2], wing_center=place([(0.0, 0.071)])[0])


def ground(ax, x0, x1, y, clear=None, pitch=9.0, depth=5.0):
    """The ground: a thin line from x0 to x1 at height y (data), with short strokes under it every
    `pitch` points, `depth` points deep. No strokes are drawn inside the intervals of clear=[(xa, xb), ...],
    where a force arrow crosses the line or lies under it. Example: ground(ax, 0.5, 6.0, 1.2)"""
    from matplotlib.collections import LineCollection
    ax.plot([x0, x1], [y, y], color=GRAY, lw=LW_THIN, zorder=2)
    dx, dy = pt(ax, pitch), pt(ax, depth)
    xs = np.arange(x0 + dx, x1, dx)
    for xa, xb in (clear or ()):
        xs = xs[(xs < xa) | (xs - dy > xb)]
    segs = [[(x, y), (x - dy, y - dy)] for x in xs]
    ax.add_collection(LineCollection(segs, colors=GRAY, linewidths=0.7, zorder=1.9), autolim=False)

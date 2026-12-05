"""The example aircraft of Chapter 5 seen from above, to scale.

Geometry in meters from the shared printed values of chapter_5/example.py: x from the nose,
positive aft; y from the centerline. On the page the nose is to the left (x to the right).
The wing has a straight taper with a straight quarter-chord line; the horizontal tail is
rectangular; the fuselage is a cylinder with rounded ends, as the drag build-up takes it.
The aircraft is invented for these notes.
"""
import numpy as np
from matplotlib.patches import Polygon

from diagrams import INK, LW_OUTLINE, LW_DETAIL, PART_FILL, opaque
from chapter_5.example import GEO, N, chord

LW = LW_OUTLINE * 0.7


def wing_points(y0=None, y1=None):
    """Outline of the wing between spanwise stations y0 and y1 (default: tip to tip), as an
    (n, 2) array of (x, y): leading edge from y0 to y1, then the trailing edge back."""
    h = N("b") / 2.0
    y0 = -h if y0 is None else y0
    y1 = h if y1 is None else y1
    ys = [y for y in (y0, 0.0, y1) if y0 <= y <= y1]
    ys = sorted(set(ys))
    le = [(GEO["x_qc"] - 0.25 * chord(y), y) for y in ys]
    te = [(GEO["x_qc"] + 0.75 * chord(y), y) for y in reversed(ys)]
    return np.array(le + te)


def strip_points(y0, y1, f0, f1):
    """A strip of the wing between spanwise stations y0 and y1 and between the chord fractions
    f0 and f1 (0 = leading edge, 1 = trailing edge): an aileron is strip_points(y1, y2, 0.75, 1.0)."""
    def x(y, f):
        return GEO["x_qc"] + (f - 0.25) * chord(y)
    return np.array([(x(y0, f0), y0), (x(y1, f0), y1), (x(y1, f1), y1), (x(y0, f1), y0)])


def htail_points():
    """Outline of the rectangular horizontal tail."""
    c, h, xq = N("ct_t"), N("bt") / 2.0, GEO["x_qc"] + GEO["l_t"]
    return np.array([(xq - 0.25 * c, -h), (xq - 0.25 * c, h), (xq + 0.75 * c, h), (xq + 0.75 * c, -h)])


def fuselage_points(n=24):
    """Outline of the cylinder with rounded ends."""
    L, r = GEO["l_f"], GEO["d_f"] / 2.0
    t = np.linspace(-np.pi / 2.0, np.pi / 2.0, n)
    tail = np.column_stack([L - r + r * np.cos(t), r * np.sin(t)])
    nose = np.column_stack([r - r * np.cos(t), -r * np.sin(t)])
    return np.vstack([tail, nose])


def fin_line():
    """The vertical tail seen from above: a line along its chord."""
    c, xq = N("cv"), GEO["x_qc"] + GEO["l_v"]
    return np.array([(xq - 0.25 * c, 0.0), (xq + 0.75 * c, 0.0)])


def plan(ax, origin=(0.0, 0.0), s=1.0, parts=("htail", "fuselage", "wing", "fin"), lw=LW, zorder=3.0):
    """Draw the example aircraft from above with its nose at `origin` (data), s data units per
    meter, nose to the left. Returns T, the function that maps points in meters to data."""
    o = np.asarray(origin, float)

    def T(p):
        return o + s * np.asarray(p, float)

    draw = dict(htail=htail_points, fuselage=fuselage_points, wing=wing_points)
    for k, name in enumerate(parts):
        if name == "fin":
            f = T(fin_line())
            ax.plot(f[:, 0], f[:, 1], color=INK, lw=lw * 1.6, solid_capstyle="butt", zorder=zorder + 0.1 * k)
        else:
            opaque(ax.add_patch(Polygon(T(draw[name]()), closed=True, fc=PART_FILL, ec=INK, lw=lw,
                                        joinstyle="round", zorder=zorder + 0.1 * k)))
    return T

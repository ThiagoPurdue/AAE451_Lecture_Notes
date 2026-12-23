"""The example aircraft of Chapter 10 in three views, to scale, for the schematics of pages 10.1
and 10.2. The plan view is chapter_5/drawing5.py; the side view follows chapter_7/drawing7.py and
the rear view the one of page 5.5, here with the vertical tail, all from the geometry of
chapter_5/example.py. x from the nose, positive aft; y toward the right wing; z up from the
fuselage centerline; meters. The landing gear is not drawn.
"""
import math

import numpy as np
from matplotlib.patches import Polygon

from diagrams import INK, LW_OUTLINE, LW_DETAIL, PART_FILL, HIGHLIGHT, opaque
from chapter_5.example import GEO, N
from chapter_5.drawing5 import fuselage_points, plan  # noqa: F401
from chapter_7.drawing7 import wing_root_side, htail_side, fin_side

LW = LW_OUTLINE * 0.7


def _part(ax, pts, fill=PART_FILL, lw=LW, zorder=3.0, hatch=None):
    return opaque(ax.add_patch(Polygon(np.asarray(pts, float), closed=True, fc=fill, ec=INK, lw=lw, hatch=hatch,
                                       joinstyle="round", zorder=zorder)))


def side(ax, origin, s, highlight=(), zorder=3.0, prop=0.279, pitch_deg=0.0, about=(0.0, 0.0)):
    """The aircraft from the left, nose to the left, its nose at `origin`, s data units per meter, turned
    nose up by pitch_deg about the point `about` (m). Returns T: meters (x aft, z up) to data."""
    o = np.asarray(origin, float)
    t, a0 = math.radians(pitch_deg), np.asarray(about, float)

    def T(p):
        d = np.asarray(p, float) - a0
        x, z = d[..., 0], d[..., 1]
        r = np.stack([x * math.cos(t) + z * math.sin(t), -x * math.sin(t) + z * math.cos(t)], axis=-1)
        return o + s * (r + a0)

    parts = dict(fin=fin_side(), fuselage=fuselage_points(), htail=htail_side(), wing=wing_root_side(),
                 prop=np.array([(-0.006, -prop / 2), (0.0, -prop / 2), (0.0, prop / 2), (-0.006, prop / 2)]))
    for k, (name, xy) in enumerate(parts.items()):
        _part(ax, T(xy), fill=HIGHLIGHT if name in highlight else PART_FILL, zorder=zorder + 0.1 * k)
    return T


def rear(ax, origin, s, dihedral_deg=None, highlight=(), zorder=3.0, bank_deg=0.0):
    """The aircraft from behind, right wing to the right, its fuselage centerline at `origin`, banked by
    bank_deg about that centerline (positive: right wing down).
    Returns T: meters (y right, z up) to data."""
    o = np.asarray(origin, float)
    g = GEO
    dih = g["dihedral_deg"] if dihedral_deg is None else dihedral_deg

    f = math.radians(bank_deg)

    def T(p):
        p = np.asarray(p, float)
        y, z = p[..., 0], p[..., 1]
        return o + s * np.stack([y * math.cos(f) + z * math.sin(f), -y * math.sin(f) + z * math.cos(f)], axis=-1)

    h, zw, r = N("b") / 2.0, g["z_wing"], g["d_f"] / 2.0
    rise = h * math.tan(math.radians(dih))
    tr, tt = g["tc"] * N("cr"), g["tc"] * N("ct")
    ht, tk, tf = N("bt") / 2.0, g["tc_t"] * N("ct_t"), g["tc_v"] * N("cv")
    a = np.linspace(0.0, 2.0 * math.pi, 48, endpoint=False)
    parts = dict(
        htail=[(-ht, -tk / 2), (ht, -tk / 2), (ht, tk / 2), (-ht, tk / 2)],
        fin=[(-tf / 2, 0.0), (tf / 2, 0.0), (tf / 2, r + N("hv")), (-tf / 2, r + N("hv"))],
        fuselage=np.column_stack([r * np.cos(a), r * np.sin(a)]),
        wing=[(-h, zw + rise - tt / 2), (0.0, zw - tr / 2), (h, zw + rise - tt / 2), (h, zw + rise + tt / 2),
              (0.0, zw + tr / 2), (-h, zw + rise + tt / 2)])
    for k, (name, xy) in enumerate(parts.items()):
        _part(ax, T(xy), fill=HIGHLIGHT if name in highlight else PART_FILL, zorder=zorder + 0.1 * k)
    return T

"""Chapter 2, Constraint analysis: the chapter's record of printed values and save_figure,
on top of the book's shared figure code (scripts/diagrams.py, scripts/figkit.py).

A page module starts with the one import line

    from chapter_2.style import *

and is run through scripts/make_chapter_figures.py, never directly: a second import path
would make a second copy of the value record. The example aircraft of the chapter and its
constraint equations are in chapter_2/example.py, which the page modules import.
"""
import re as _re
import sys
from pathlib import Path

if __name__ not in ("chapter_2.style", "__main__"):
    raise ImportError("import this module as chapter_2.style, not as a bare 'style': "
                      "the value record must be one object")

SCRIPTS = Path(__file__).resolve().parents[1]
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import figkit as _figkit  # noqa: E402
from diagrams import *  # noqa: E402,F401,F403
from diagrams import _backing, _screen_angle, _style  # noqa: E402,F401
from rfp import RFP  # noqa: E402,F401

# Subscripts of two or more characters ($C_{L,\mathrm{max}}$, $C_{D,0}$, $V_{\mathrm{TO}}$,
# $s_{\mathrm{TO}}$, $(L/D)_{\mathrm{max}}$) are set at SUB_WORD (0.88 of the main size, at
# least 10 pt on the page), as a word subscript is. Rebinding here affects only a run that
# imports Chapter 2, so Chapter 1 draws identically to before.
_figkit._WORD_SUB = _re.compile(
    r"_\{?\\(?:mathrm\{[A-Za-z]{2,}\}|infty)"
    r"|_\{[^{}]*(?:\\mathrm\{[A-Za-z]{2,}\})[^{}]*\}"
    r"|_\{[^{}]*[A-Za-z0-9][^{}]*[A-Za-z0-9][^{}]*\}"
)

PAGES = {
    "p21": "constraint-diagram",
    "p22": "five-constraints",
    "p23": "design-point",
}
CHAPTER = Chapter(2, PAGES, Path(__file__).resolve().parent)
VALUES, VALUES_FILE, WRITTEN = CHAPTER.VALUES, CHAPTER.VALUES_FILE, CHAPTER.WRITTEN
record, write_values, save_figure = CHAPTER.record, CHAPTER.write_values, CHAPTER.save_figure

# ===================================================================== the look of a constraint
# One look per constraint in every figure of the chapter: its own color and its own line style,
# and a label color with at least 4.5:1 on white. The stall limit is the one vertical line.
CONSTRAINT_STYLE = {
    "stall":   dict(color=INK, ls="-", lw=2.2, text=INK),
    "cruise":  dict(color=SERIES[0], ls=(0, (6.0, 2.5)), lw=2.0, text=SERIES[0]),
    "climb":   dict(color=STEEL, ls=(0, (7.0, 2.2, 1.4, 2.2)), lw=2.0, text=STEEL),
    "turn":    dict(color="#007A5A", ls=(0, (6.0, 1.8, 1.2, 1.8, 1.2, 1.8)), lw=2.0, text="#007A5A"),
    "takeoff": dict(color=SERIES[1], ls=(0, (0.1, 1.9)), lw=3.0, text="#B34E00", cap="round"),
}
FEASIBLE_FILL = HIGHLIGHT      # Purdue light gold: the designs that meet the requirement(s)
EXCLUDED_FILL = "#E6E6E6"      # light gray with a hatch: the designs a requirement removes
MS_POINT = 7.0                 # marker size of a corner or a design point


def constraint_kw(name, **over):
    """ax.plot() keywords of the constraint `name` ("stall", "cruise", "climb", "turn", "takeoff").
    Example: ax.plot(ws, wp, **constraint_kw("cruise"))"""
    st = CONSTRAINT_STYLE[name]
    kw = dict(color=st["color"], linestyle=st["ls"], linewidth=st["lw"])
    if st.get("cap") == "round":
        kw.update(dash_capstyle="round")
    kw.update(over)
    return kw


def constraint_text(name):
    """Label color of the constraint `name`. Example: text(ax, xy, "cruise", color=constraint_text("cruise"))"""
    return CONSTRAINT_STYLE[name]["text"]


def hash_band(ax, x, y, side, width=5.0, pitch=5.0, lean=0.75, zorder=3.2, skip=(), skip_r=9.0):
    """Hash marks on the side of a constraint line where a design does not meet the requirement:
    short strokes every `pitch` points along the curve (x, y), each `width` points out from the
    curve, on the left of the direction of travel for side=+1 and on its right for side=-1, and
    leaning along the curve by `lean` of the width. A curve drawn from left to right has its left
    above it; a vertical line drawn upward has its right at higher x. Call it after the axes
    limits and the figure layout are final (the strokes are laid out on the screen, so they are
    evenly spaced whatever the scales of the axes). A hairline along the outer end of the strokes
    is added to ax.lines so that the layout check keeps every label clear of the hash marks.
    No stroke starts within skip_r points of a point of `skip` (data): a corner marker, or the
    place where two constraint lines cross.
    Returns the collection of strokes. Example: hash_band(ax, ws, wp, +1)"""
    from matplotlib.collections import LineCollection
    ax.figure.canvas.draw()
    px = ax.figure.dpi / 72.0
    P = ax.transData.transform(np.column_stack([np.asarray(x, float), np.asarray(y, float)]))
    seg = np.hypot(*np.diff(P, axis=0).T)
    s = np.r_[0.0, np.cumsum(seg)]
    at = np.arange(0.5 * pitch * px, s[-1], pitch * px)
    Q = np.column_stack([np.interp(at, s, P[:, 0]), np.interp(at, s, P[:, 1])])
    d = np.column_stack([np.interp(at, s, np.gradient(P[:, 0], s)), np.interp(at, s, np.gradient(P[:, 1], s))])
    d /= np.hypot(d[:, 0], d[:, 1])[:, None]
    nrm = side * np.column_stack([-d[:, 1], d[:, 0]])
    if len(skip):
        S = ax.transData.transform(np.asarray(skip, float).reshape(-1, 2))
        far = np.min(np.hypot(Q[:, None, 0] - S[None, :, 0], Q[:, None, 1] - S[None, :, 1]), axis=1) > skip_r * px
        Q, d, nrm = Q[far], d[far], nrm[far]
    E = Q + width * px * (nrm + lean * d)
    inv = ax.transData.inverted()
    segs = np.stack([inv.transform(Q), inv.transform(E)], axis=1)
    lc = LineCollection(segs, colors=GRAY, linewidths=0.9, capstyle="butt", zorder=zorder)
    ax.add_collection(lc, autolim=False)
    edge = inv.transform(E)
    ax.plot(edge[:, 0], edge[:, 1], color=GRAY, lw=0.01, zorder=zorder - 0.1, scalex=False, scaley=False)
    return lc

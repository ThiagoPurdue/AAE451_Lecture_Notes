"""Chapter 8, Structures: the chapter's record of printed values and save_figure, on top of the
book's shared figure code (scripts/diagrams.py, scripts/figkit.py).

A page module starts with the one import line

    from chapter_8.style import *

and is run through scripts/make_chapter_figures.py, never directly: a second import path
would make a second copy of the value record. The example aircraft of the chapter, its loads,
its structure, its landing gear and its mass properties are in chapter_8/example.py.
"""
import sys
from pathlib import Path

if __name__ not in ("chapter_8.style", "__main__"):
    raise ImportError("import this module as chapter_8.style, not as a bare 'style': "
                      "the value record must be one object")

SCRIPTS = Path(__file__).resolve().parents[1]
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from diagrams import *  # noqa: E402,F401,F403
from diagrams import _backing, _screen_angle, _style  # noqa: E402,F401
from rfp import RFP  # noqa: E402,F401
from make_figures import AGED  # noqa: E402,F401
import re as _re  # noqa: E402
import figkit as _figkit  # noqa: E402

# Subscripts of two or more characters are set at SUB_WORD (0.88 of the main size, at least
# 10 pt on the page), as in Chapters 2, 5 and 7. So is a sign written as a superscript ($n^+$,
# $n^-$, $V_S^-$): in this chapter the sign is the meaning, and at mathtext's 0.7 it nearly vanishes.
_figkit._WORD_SUB = _re.compile(
    r"_\{?\\(?:mathrm\{[A-Za-z]{2,}\}|infty)"
    r"|_\{[^{}]*(?:\\mathrm\{[A-Za-z]{2,}\})[^{}]*\}"
    r"|_\{[^{}]*[A-Za-z0-9][^{}]*[A-Za-z0-9][^{}]*\}"
    r"|\^\{?[+\-]"
)

PAGES = {
    "p81": "loads-and-vn-diagram",
    "p82": "wing-and-tail",
    "p83": "landing-gear",
    "p84": "fuselage-and-margins",
    "p85": "shear-flow",
    "p86": "mass-properties",
}
CHAPTER = Chapter(8, PAGES, Path(__file__).resolve().parent)
VALUES, VALUES_FILE, WRITTEN = CHAPTER.VALUES, CHAPTER.VALUES_FILE, CHAPTER.WRITTEN
record, write_values, save_figure = CHAPTER.record, CHAPTER.write_values, CHAPTER.save_figure

# ---------------------------------------------------------------------------- text size
# Chapter 8 writes its notes, tick labels and numbers at 12 units, the size of its labels, as
# Chapter 7 does: many of its figures are read on a narrow screen.
FS_SMALL = FS_LABEL


def data_axes(*a, **kw):
    """The kit's data_axes with the tick labels at 12 units."""
    fig, ax = _figkit.data_axes(*a, **kw)
    for one in (ax.flat if hasattr(ax, "flat") else [ax]):
        one.tick_params(labelsize=FS_LABEL)
    return fig, ax


# ------------------------------------------------------------------ one style, one meaning
# A line style, a marker or a fill means the same thing in every figure of the chapter.
#
# The load cases of the fuselage beam (page 8.4), in every plot of them (color, dash pattern and
# marker together, through the kit's data series). As on page 8.2, black solid is the case that
# governs; a case that governs a member is drawn heavier than the others:
#   full elevator at V_D (governs bending)          series 0: black, solid, circles
#   hard landing, nose wheel clear (governs shear)   series 1: blue, dashed, squares
#   pull-up at V_D                                    series 2: vermilion, dotted, triangles
#   hard landing, three wheels                        series 4: green, dash-dot-dot, down triangles
CASE_ROLE = {"elevator": 0, "nose clear": 1, "maneuver": 2, "landing": 4}
CASE_NAME = {"elevator": "full elevator at $V_D$", "nose clear": "hard landing, nose wheel clear",
             "maneuver": "pull-up at $V_D$", "landing": "hard landing, three wheels"}
# Pass and fail of a candidate section, in every selection chart and table figure:
#   passes  light gold fill, black edge        fails  white fill, steel hatch "//"
#   the installed (selected) candidate carries a heavier black edge
PASS_FILL = HIGHLIGHT
FAIL_FILL = "white"
FAIL_HATCH = "//"
SELECTED_LW = 2.4
# Allowables and limits drawn on a chart: steel gray, dash-dot, labeled on the line. This is the
# look of the kit's data series 3, so a data curve of this chapter never uses series 3: take the
# data series through series_kw(i), which skips it.
LIMIT_KW = dict(color=STEEL, linestyle=(0, (7.0, 2.2, 1.4, 2.2)), linewidth=1.6)
# A thin BLACK dash-dot line in a drawing is the drafting center line: a CG station, the shear
# center, an axis of symmetry. It differs from the limit look in color and weight and is never
# a limit; a limit drawn on a chart is labeled on the line ("M.S. = 0", "allowable").
MS_POINT = 7.0
DATA_SERIES = (0, 1, 2, 4)     # black solid, blue dashed, vermilion dotted, green dash-dot-dot
# Markers: filled means passes, open means fails, in every chart that marks a check. A quoted
# point that is not a check (a maximum, a value read off a curve) is a filled marker of its series.


def series_kw(i, **over):
    """Keyword arguments for ax.plot() of the i-th data curve of a chart (i = 0 to 3), never in the
    limit style."""
    return line_kw(DATA_SERIES[i], **over)


def series_text(i):
    """Label color of the i-th data curve of series_kw."""
    return text_color(DATA_SERIES[i])


def case_kw(case, **over):
    """Keyword arguments for ax.plot() of one load case of CASE_ROLE."""
    return line_kw(CASE_ROLE[case], **over)


def record_all(tag, values):
    """Record every item of a dict of printed strings for the page `tag`."""
    for key, val in values.items():
        record(tag, key, val)

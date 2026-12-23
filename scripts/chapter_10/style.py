"""Chapter 10, Flight simulation: the chapter's record of printed values and save_figure, on top
of the book's shared figure code (scripts/diagrams.py, scripts/figkit.py).

A page module starts with the one import line

    from chapter_10.style import *

and is run through scripts/make_chapter_figures.py, never directly: a second import path would
make a second copy of the value record. The flight model of the example aircraft is in
chapter_10/example.py.
"""
import sys
from pathlib import Path

if __name__ not in ("chapter_10.style", "__main__"):
    raise ImportError("import this module as chapter_10.style, not as a bare 'style': "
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
# 10 pt on the page), as in Chapters 2, 5, 7, 8 and 9.
_figkit._WORD_SUB = _re.compile(
    r"_\{?\\(?:mathrm\{[A-Za-z]{2,}\}|infty)"
    r"|_\{[^{}]*(?:\\mathrm\{[A-Za-z]{2,}\})[^{}]*\}"
    r"|_\{[^{}]*[A-Za-z0-9][^{}]*[A-Za-z0-9][^{}]*\}"
    r"|\^\{?[+\-]"
)

PAGES = {
    "p101": "aerodynamic-model",
    "p102": "estimating-derivatives",
    "p103": "motion-theory",
    "p104": "modes-and-records",
    "p105": "using-a-simulator",
}
CHAPTER = Chapter(10, PAGES, Path(__file__).resolve().parent)
VALUES, VALUES_FILE, WRITTEN = CHAPTER.VALUES, CHAPTER.VALUES_FILE, CHAPTER.WRITTEN
record, write_values, save_figure = CHAPTER.record, CHAPTER.write_values, CHAPTER.save_figure

MINUS = "−"                    # the minus sign of numbers printed outside math (tables, prose)

# ---------------------------------------------------------------------------- text size
# Chapter 10 writes its notes, tick labels and numbers at 12 units, the size of its labels, as
# Chapters 7 to 9 do: many of its figures are read on a narrow screen.
FS_SMALL = FS_LABEL


def data_axes(*a, **kw):
    """The kit's data_axes with the tick labels at 12 units."""
    fig, ax = _figkit.data_axes(*a, **kw)
    for one in (ax.flat if hasattr(ax, "flat") else [ax]):
        one.tick_params(labelsize=FS_LABEL)
    return fig, ax


# ------------------------------------------------------------------ one style, one meaning
# The two loadings of the example keep the look of Chapter 5: the camera on board (the forward
# center of gravity) is blue, dashed, with a square; the camera removed (the aft one) is
# vermilion, dotted, with a triangle. A chart of one loading only draws its record in black.
LOADING_SERIES = {"Loaded": 1, "Without payload": 2}
LOADING_NAME = {"Loaded": "camera on board", "Without payload": "camera removed"}
# Limits drawn on a chart: steel gray, dash-dot, labeled on the line (as in Chapter 9). A data
# curve never uses the kit's series 3, which looks the same.
LIMIT_KW = dict(color=STEEL, linestyle=(0, (7.0, 2.2, 1.4, 2.2)), linewidth=1.6)
BAND_FILL = dict(color=HIGHLIGHT, linewidth=0)       # the usual range of a quantity: light gold
MS_POINT = 7.0
DATA_SERIES = (0, 1, 2, 4)     # black solid, blue dashed, vermilion dotted, green dash-dot-dot


def series_kw(i, **over):
    """Keyword arguments for ax.plot() of the i-th data curve of a chart (i = 0 to 3)."""
    return line_kw(DATA_SERIES[i], **over)


def series_text(i):
    """Label color of the i-th data curve of series_kw."""
    return text_color(DATA_SERIES[i])


def neg(x, nd):
    """x to nd decimals with the true minus sign, for tables and prose."""
    return fmt_dec(x, nd, MINUS)


def record_all(tag, values):
    """Record every item of a dict of printed strings for the page `tag`."""
    for key, val in values.items():
        record(tag, key, val)

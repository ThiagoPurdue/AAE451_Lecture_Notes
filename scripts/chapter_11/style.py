"""Chapter 11, Flight test data: the chapter's record of printed values and save_figure, on
top of the book's shared figure code (scripts/diagrams.py, scripts/figkit.py).

A page module starts with the one import line

    from chapter_11.style import *

and is run through scripts/make_chapter_figures.py, never directly: a second import path
would make a second copy of the value record. The synthetic flight log of the example aircraft
and the steps that process it are in chapter_11/example.py.
"""
import sys
from pathlib import Path

if __name__ not in ("chapter_11.style", "__main__"):
    raise ImportError("import this module as chapter_11.style, not as a bare 'style': "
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
# 10 pt on the page), as in Chapters 2, 5, and 7 to 9.
_figkit._WORD_SUB = _re.compile(
    r"_\{?\\(?:mathrm\{[A-Za-z]{2,}\}|infty)"
    r"|_\{[^{}]*(?:\\mathrm\{[A-Za-z]{2,}\})[^{}]*\}"
    r"|_\{[^{}]*[A-Za-z0-9][^{}]*[A-Za-z0-9][^{}]*\}"
    r"|\^\{?[+\-]"
)

PAGES = {
    "p111": "before-the-flight",
    "p112": "from-log-to-value",
    "p113": "comparing-and-learning",
    "p114": "accidents-and-design-review",
}
CHAPTER = Chapter(11, PAGES, Path(__file__).resolve().parent)
VALUES, VALUES_FILE, WRITTEN = CHAPTER.VALUES, CHAPTER.VALUES_FILE, CHAPTER.WRITTEN
record, write_values, save_figure = CHAPTER.record, CHAPTER.write_values, CHAPTER.save_figure

# ---------------------------------------------------------------------------- text size
# Chapter 11 writes its notes, tick labels and numbers at 12 units, the size of its labels, as
# Chapters 7 to 9 do: many of its figures are read on a narrow screen.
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
# A measured time history is series_kw(0), black and solid. A second signal or a second condition in
# the same panel is series_kw(1), blue and dashed; a third one series_kw(2), vermilion and dotted.
# Predicted and corrected values are drawn with an open marker, measured values with a filled one.
# An event of a log (liftoff, touchdown, the release of a control) is a thin vertical line in EVENT_KW.
EVENT_KW = dict(color=INK, linestyle=(0, (2.0, 2.0)), linewidth=0.9)
# Limits drawn on a chart (a requirement, the stall margin, the structural load factor): steel
# gray, dash-dot, labeled on the line. This is the look of the kit's data series 3, so a data
# curve of this chapter never uses series 3: take the data series through series_kw(i), which
# skips it.
LIMIT_KW = dict(color=STEEL, linestyle=(0, (7.0, 2.2, 1.4, 2.2)), linewidth=1.6)
# Pass and fail, in every chart and table figure that marks a check:
#   passes  light gold fill, black edge        fails  white fill, steel hatch "//"
PASS_FILL = HIGHLIGHT
FAIL_FILL = "white"
FAIL_HATCH = "//"
MS_POINT = 7.0
DATA_SERIES = (0, 1, 2, 4)     # black solid, blue dashed, vermilion dotted, green dash-dot-dot
# Markers: filled means passes, open means fails, in every chart that marks a check. A quoted
# point that is not a check (an optimum, a value read off a curve) is a filled marker of its series.


def series_kw(i, **over):
    """Keyword arguments for ax.plot() of the i-th data curve of a chart (i = 0 to 3), never in the
    limit style."""
    return line_kw(DATA_SERIES[i], **over)


def series_text(i):
    """Label color of the i-th data curve of series_kw."""
    return text_color(DATA_SERIES[i])


def record_all(tag, values):
    """Record every item of a dict of printed strings for the page `tag`."""
    for key, val in values.items():
        record(tag, key, val)

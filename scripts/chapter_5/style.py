"""Chapter 5, Wing and tail design, stability and control: the chapter's record of printed
values and save_figure, on top of the book's shared figure code (scripts/diagrams.py,
scripts/figkit.py).

A page module starts with the one import line

    from chapter_5.style import *

and is run through scripts/make_chapter_figures.py, never directly: a second import path
would make a second copy of the value record. The example aircraft of the chapter and its
equations are in chapter_5/example.py (B holds the values that more than one page prints),
and the plan view of the example aircraft, to scale, is in chapter_5/drawing5.py.
"""
import sys
from pathlib import Path

if __name__ not in ("chapter_5.style", "__main__"):
    raise ImportError("import this module as chapter_5.style, not as a bare 'style': "
                      "the value record must be one object")

SCRIPTS = Path(__file__).resolve().parents[1]
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from diagrams import *  # noqa: E402,F401,F403
from diagrams import _backing, _screen_angle, _style  # noqa: E402,F401
from rfp import RFP  # noqa: E402,F401
import re as _re  # noqa: E402
import figkit as _figkit  # noqa: E402

# Subscripts of two or more characters ($C_{L,\mathrm{max}}$, $C_{D,0}$, $C_{M,\alpha}$,
# $(L/D)_{\mathrm{max}}$) are set at SUB_WORD (0.88 of the main size, at least 10 pt on the
# page), as in Chapter 2. In a figure write a subscript on one level, with a comma:
# $C_{L,\alpha}$, not $C_{L_\alpha}$, whose second level would fall below 10 pt.
_figkit._WORD_SUB = _re.compile(
    r"_\{?\\(?:mathrm\{[A-Za-z]{2,}\}|infty)"
    r"|_\{[^{}]*(?:\\mathrm\{[A-Za-z]{2,}\})[^{}]*\}"
    r"|_\{[^{}]*[A-Za-z0-9][^{}]*[A-Za-z0-9][^{}]*\}"
)

PAGES = {
    "p51": "wing-design",
    "p52": "drag-buildup",
    "p53": "static-stability",
    "p54": "trim",
    "p55": "control-surfaces",
}
CHAPTER = Chapter(5, PAGES, Path(__file__).resolve().parent)
VALUES, VALUES_FILE, WRITTEN = CHAPTER.VALUES, CHAPTER.VALUES_FILE, CHAPTER.WRITTEN
record, write_values, save_figure = CHAPTER.record, CHAPTER.write_values, CHAPTER.save_figure

# One look per loading in every figure of the chapter (pages 5.3 to 5.5): the forward center
# of gravity (camera on board) is series 1, the aft one (camera removed) is series 2.
CG_SERIES = {"fwd": 1, "aft": 2}
CG_NAMES = {"fwd": "camera on board", "aft": "camera removed"}
MS_POINT = 7.0


def record_all(tag, values):
    """Record every item of a dict of printed strings for the page `tag`."""
    for key, val in values.items():
        record(tag, key, val)

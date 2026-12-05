"""Chapter 3, Weight estimation: the chapter's record of printed values and save_figure, on
top of the book's shared figure code (scripts/diagrams.py, scripts/figkit.py).

A page module starts with the one import line

    from chapter_3.style import *

and is run through scripts/make_chapter_figures.py, never directly: a second import path
would make a second copy of the value record. The example aircraft of the chapter and the
equations of the weight estimate are in chapter_3/example.py, which the page modules import.
"""
import sys
from pathlib import Path

if __name__ not in ("chapter_3.style", "__main__"):
    raise ImportError("import this module as chapter_3.style, not as a bare 'style': "
                      "the value record must be one object")

SCRIPTS = Path(__file__).resolve().parents[1]
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from diagrams import *  # noqa: E402,F401,F403
from diagrams import _backing, _screen_angle, _style  # noqa: E402,F401
from rfp import RFP  # noqa: E402,F401

PAGES = {
    "p31": "empty-weight",
    "p32": "mission-energy",
    "p33": "takeoff-weight",
}
CHAPTER = Chapter(3, PAGES, Path(__file__).resolve().parent)
VALUES, VALUES_FILE, WRITTEN = CHAPTER.VALUES, CHAPTER.VALUES_FILE, CHAPTER.WRITTEN
record, write_values, save_figure = CHAPTER.record, CHAPTER.write_values, CHAPTER.save_figure

# ===================================================================== the three weight groups
# One look per weight group in every figure of the chapter: its own color, its own hatch and a
# label color with at least 4.5:1 on white.
GROUP_STYLE = {
    "empty":   dict(color=STEEL, hatch="//", text=STEEL, name="Empty"),
    "battery": dict(color=SERIES[1], hatch="xx", text="#B34E00", name="Battery"),
    "payload": dict(color=SERIES[0], hatch="..", text=SERIES[0], name="Payload"),
}


def num(s):
    """A printed number back as a float: num("55,046") -> 55046.0"""
    return float(str(s).replace(",", ""))

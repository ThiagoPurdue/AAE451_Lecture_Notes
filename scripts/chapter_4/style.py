"""Chapter 4, Concept generation and selection: the chapter's record of printed values and
save_figure, on top of the book's shared figure code (scripts/diagrams.py, scripts/figkit.py).

A page module starts with the one import line

    from chapter_4.style import *

and is run through scripts/make_chapter_figures.py, never directly: a second import path
would make a second copy of the value record. The invented example of the chapter (the
morphological chart, the concepts, the two matrices) is in chapter_4/example.py, and the
line art of the aircraft is in chapter_4/drawing4.py.
"""
import sys
from pathlib import Path

if __name__ not in ("chapter_4.style", "__main__"):
    raise ImportError("import this module as chapter_4.style, not as a bare 'style': "
                      "the value record must be one object")

SCRIPTS = Path(__file__).resolve().parents[1]
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from diagrams import *  # noqa: E402,F401,F403
from diagrams import _backing, _screen_angle, _style  # noqa: E402,F401
from rfp import RFP  # noqa: E402,F401

PAGES = {
    "p41": "generating-concepts",
    "p42": "configuration-options",
    "p43": "selecting-a-concept",
    "p44": "comparing-designs",
}
CHAPTER = Chapter(4, PAGES, Path(__file__).resolve().parent)
VALUES, VALUES_FILE, WRITTEN = CHAPTER.VALUES, CHAPTER.VALUES_FILE, CHAPTER.WRITTEN
record, write_values, save_figure = CHAPTER.record, CHAPTER.write_values, CHAPTER.save_figure

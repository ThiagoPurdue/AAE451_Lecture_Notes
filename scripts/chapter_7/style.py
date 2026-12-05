"""Chapter 7, Avionics and electronics: the chapter's record of printed values and
save_figure, on top of the book's shared figure code (scripts/diagrams.py, scripts/figkit.py).

A page module starts with the one import line

    from chapter_7.style import *

and is run through scripts/make_chapter_figures.py, never directly: a second import path
would make a second copy of the value record. The example aircraft of the chapter, its
equipment and its equations are in chapter_7/example.py, and the side and top views of the
example aircraft, to scale, are in chapter_7/drawing7.py.
"""
import sys
from pathlib import Path

if __name__ not in ("chapter_7.style", "__main__"):
    raise ImportError("import this module as chapter_7.style, not as a bare 'style': "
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
# 10 pt on the page), as in Chapters 2 and 5. The two hinge moment slopes keep the form of the
# page, $C_{h_\delta}$ and $C_{h_\alpha}$: the rule below sets the h at 0.88 of the label and the
# Greek letter under it at 0.77 (9.3 units in a 12 unit label), a single letter, which the gate allows.
_figkit._WORD_SUB = _re.compile(
    r"_\{?\\(?:mathrm\{[A-Za-z]{2,}\}|infty)"
    r"|_\{[^{}]*(?:\\mathrm\{[A-Za-z]{2,}\})[^{}]*\}"
    r"|_\{[^{}]*[A-Za-z0-9][^{}]*[A-Za-z0-9][^{}]*\}"
)

PAGES = {
    "p71": "avionics-and-placement",
    "p72": "servos-and-linkages",
    "p73": "power-and-wiring",
}
CHAPTER = Chapter(7, PAGES, Path(__file__).resolve().parent)
VALUES, VALUES_FILE, WRITTEN = CHAPTER.VALUES, CHAPTER.VALUES_FILE, CHAPTER.WRITTEN
record, write_values, save_figure = CHAPTER.record, CHAPTER.write_values, CHAPTER.save_figure

# ---------------------------------------------------------------------------- text size
# Chapter 7 writes its notes, tick labels and numbers at 12 units, the size of its labels: many
# of its figures are shown on a narrow screen.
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
# The three control surfaces, in every plot (color, dash pattern and marker together):
#   aileron   black, solid, circles        elevator   blue, dashed, squares
#   rudder    vermilion, dotted, triangles
SURFACE_ROLE = {"Aileron": 0, "Elevator": 1, "Rudder": 2}          # index of the kit's data series
SURFACE_MARK = {"Aileron": "o", "Elevator": "s", "Rudder": "^"}
# What is not a control surface is steel gray, each with its own dash pattern and marker:
#   the two servos, the run that supplies the servo rail, the two coefficients of the theory.
PLAIN = {
    "small":  dict(ls=(0, (6.0, 2.5)), marker="D", lw=1.8),                    # the small servo
    "large":  dict(ls=(0, (7.0, 2.2, 1.4, 2.2)), marker="v", lw=1.8),          # the large servo
    "supply": dict(ls=(0, (7.0, 2.2, 1.4, 2.2)), marker="D", lw=2.4),          # run R8, the supply of the servo rail
    "first":  dict(ls="-", marker=None, lw=2.4),                                # first curve of a pair
    "second": dict(ls=(0, (6.0, 2.5)), marker=None, lw=2.4),                    # second curve of a pair
}


def plain_kw(name, **over):
    """Keyword arguments for ax.plot() of a line that is not a control surface."""
    st = PLAIN[name]
    kw = dict(color=STEEL, linestyle=st["ls"], linewidth=st["lw"])
    kw.update(over)
    return kw


# The three supplies, in every diagram (Purdue palette; weight and dash pattern as well as color,
# so a diagram still reads in grayscale):
#   battery supply   heavy black solid     battery, power module, speed controller, motor
#   servo rail       steel gray dashed     5.0 V from the battery eliminator circuit
#   controller rail  aged gold dotted      5.2 V from the power module, through the flight controller
SUPPLY = {
    "battery":    dict(color=INK, lw=2.6, ls="-"),
    "servo":      dict(color=STEEL, lw=1.8, ls=(0, (5, 2.5))),
    "controller": dict(color=AGED, lw=2.0, ls=(0, (1.0, 1.8))),
    "signal":     dict(color=STEEL, lw=1.0, ls="-"),
}
SUPPLY_NAME = {"battery": "battery supply", "servo": "servo rail, 5.0 V", "controller": "controller rail, 5.2 V",
               "signal": "signal only"}
# The fill of an item, in every drawing and diagram of the chapter:
#   dark        on the battery supply (white text in a diagram box)
#   light gold  fed from the servo rail or the controller rail
#   white       no supply (the pitot probe) and the payload (the camera)
FILL_BATTERY = STEEL
FILL_RAIL = HIGHLIGHT
FILL_NONE = "white"
MS_POINT = 7.0


def supply_fill(supply):
    """The fill of an item from its supply: "battery", "servo", "controller", "none" or None."""
    return FILL_BATTERY if supply == "battery" else FILL_RAIL if supply in ("servo", "controller") else FILL_NONE


def vlabel(ax, xy, s, y, fs=None, ha="center", gap=3.0, shift=0.0, zorder=9.0, **kw):
    """A name on a vertical leader: a thin line from the point xy (data) straight up or down to
    the height y, and the text just beyond its end (ha: how the text sits on the leader; shift
    moves the text sideways, in points). Returns the Annotation."""
    up = y > xy[1]
    ax.plot([xy[0], xy[0]], [xy[1], y], color=INK, lw=0.7, zorder=zorder, solid_capstyle="butt")
    return text(ax, (xy[0], y), s, direction=90.0 if up else -90.0, dist=gap, offset=(shift, 0.0), fs=fs or FS_SMALL, ha=ha,
                backing=False, zorder=zorder + 1, **kw)


def record_all(tag, values):
    """Record every item of a dict of printed strings for the page `tag`."""
    for key, val in values.items():
        record(tag, key, val)

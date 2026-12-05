"""Chapter 6, Propulsion sizing: the chapter's record of printed
values and save_figure, on top of the book's shared figure code (scripts/diagrams.py,
scripts/figkit.py).

A page module starts with the one import line

    from chapter_6.style import *

and is run through scripts/make_chapter_figures.py, never directly: a second import path
would make a second copy of the value record. The example of the chapter and its equations
are in chapter_6/example.py (B holds the values that more than one page prints), and the
published propeller data are in chapter_6/propdata.py.
"""
import sys
from pathlib import Path

if __name__ not in ("chapter_6.style", "__main__"):
    raise ImportError("import this module as chapter_6.style, not as a bare 'style': "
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
    "p61": "propellers",
    "p62": "motor-and-battery",
    "p63": "matching",
}
CHAPTER = Chapter(6, PAGES, Path(__file__).resolve().parent)
VALUES, VALUES_FILE, WRITTEN = CHAPTER.VALUES, CHAPTER.VALUES_FILE, CHAPTER.WRITTEN
record, write_values, save_figure = CHAPTER.record, CHAPTER.write_values, CHAPTER.save_figure

MS_POINT = 7.0


def record_all(tag, values):
    """Record every item of a dict of printed strings for the page `tag`."""
    for key, val in values.items():
        record(tag, key, val)


# ------------------------------------------------------------------ the looks of the chapter
# One look means one thing on all three pages.
#   supply (what the motor or the propeller gives), by throttle setting:
#       "full" black solid, "t75" blue dashed, "t50" vermilion dotted
#   demand (drag, drag plus friction, the torque the propeller needs):
#       "demand" steel dash-dot, "demand2" green dash-dot-dot for a second one
#   the measured propeller data of page 6.1, which are neither:
#       "prop" aged gold solid (the propeller of the example: C_T, efficiency, thrust),
#       "prop-cp" aged gold short dashes (its power coefficient),
#       "prop-low" purple long dashes (the propeller with less pitch)
#   markers: open diamond = cruise, filled circle = at rest or no load, filled triangle =
#       maximum level speed, open circle = a data point left out of a fit
#   bars: light gold fill, black edge, no hatch
FS_NOTE = 12                   # pt, the smallest text of a figure of this chapter
EXTRAPOLATED = dict(lw=1.1, ls=(0, (0.1, 2.4)), dash_capstyle="round")       # beyond the last measured point
BAR = dict(color=LIGHT, edgecolor=INK, lw=1.2)
_series = _figkit.SERIES_STYLE
register_roles({
    "full": dict(_series[0]),
    "t75": dict(_series[1]),
    "t50": dict(_series[2]),
    "demand": dict(_series[3]),
    "demand2": dict(_series[4]),
    "prop": dict(color=AGED, text="#7A5D2F", ls="-", lw=LW_MAIN),
    "prop-cp": dict(color=AGED, text="#7A5D2F", ls=(0, (3.2, 1.8)), lw=LW_MAIN),
    "prop-low": dict(color=SERIES[3], text="#9C4577", ls=(0, (9.0, 3.0)), lw=LW_MAIN),
})
THROTTLE_ROLE = {1.0: "full", 0.75: "t75", 0.5: "t50"}
THROTTLE_NAME = {1.0: "full throttle", 0.75: "throttle 0.75", 0.5: "throttle 0.5"}
MARK = {
    "cruise": dict(marker="D", ms=MS_POINT, mfc="white", mec=INK, mew=1.5, ls="none"),
    "rest": dict(marker="o", ms=MS_POINT, mfc=INK, mec=INK, mew=1.0, ls="none"),
    "vmax": dict(marker="^", ms=MS_POINT + 1.5, mfc=INK, mec=INK, mew=1.0, ls="none"),
    "left-out": dict(marker="o", ms=MS_POINT, mfc="white", mec=INK, mew=1.5, ls="none"),
}


def mark(ax, xy, kind, zorder=8, **over):
    """A point marker in one of the roles of MARK at xy (data). Example: mark(ax, (24, 4.7), "cruise")"""
    kw = dict(MARK[kind])
    kw.update(over)
    return ax.plot([xy[0]], [xy[1]], zorder=zorder, **kw)[0]


def plot_axes(width, height, xlabel, ylabel, xlim, ylim, xticks, yticks, xfmt=None, yfmt=None, grid=True, **adjust):
    """Axes of a data plot of this chapter: labels in the form "Name, symbol, unit", ticks and
    limits given, tick labels at FS_NOTE. xfmt, yfmt: a format such as "%.1f", or None for
    numbers with commas."""
    fig, ax = data_axes(width, height, grid=grid)
    if adjust:
        fig.subplots_adjust(**adjust)
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_xticks(xticks); ax.set_yticks(yticks)
    for axis, f in ((ax.xaxis, xfmt), (ax.yaxis, yfmt)):
        axis.set_major_formatter(mticker.FormatStrFormatter(f) if f else CommaFormatter())
    ax.tick_params(labelsize=FS_NOTE)
    ax.set_xlabel(xlabel, fontsize=FS_NOTE)
    ax.set_ylabel(ylabel, fontsize=FS_NOTE)
    return fig, ax


def axis_break(ax, y=0.035, size=5.0):
    """The break mark of a vertical axis that does not start at zero: two short slanted strokes
    across the axis line, just above its lower end."""
    k = size / 72.0 / ax.figure.get_size_inches()[1] / ax.get_position().height
    kx = size / 72.0 / ax.figure.get_size_inches()[0] / ax.get_position().width
    for dy in (0.0, 0.022):
        ax.plot([-kx, kx], [y + dy - 0.6 * k, y + dy + 0.6 * k], transform=ax.transAxes, color=INK, lw=0.9,
                clip_on=False, zorder=12, solid_capstyle="butt")


def thrust_axes(ylabel="Thrust, $T$, N", height=4.0):
    """The axes that the two thrust figures of the chapter share (p61-thrust-speed, p63-thrust-map)."""
    return plot_axes(6.5, height, "Flight speed, $V$, m/s", ylabel, (0.0, 40.0), (0.0, 20.0), [0, 10, 20, 30, 40],
                     [0, 5, 10, 15, 20], left=0.095, right=0.975, bottom=0.14, top=0.955)


def torque_axes(ylabel, height=4.0):
    """The axes that the two torque figures of the chapter share (p62-motor-lines, p63-operating-point)."""
    return plot_axes(6.5, height, "Rotation speed, rpm", ylabel, (0.0, 12000.0), (0.0, 0.8),
                     [0, 2000, 4000, 6000, 8000, 10000, 12000], [0.0, 0.2, 0.4, 0.6, 0.8], yfmt="%.1f",
                     left=0.105, right=0.975, bottom=0.14, top=0.955)


def dim_outside(ax, x, y0, y1, label=None, side=1, tail=13.0, dist=6.0, fs=FS_NOTE):
    """A short vertical dimension at x between the heights y0 < y1, drawn with its arrows outside:
    two small arrows point at the two heights from below and from above, and a thin line joins
    them. The label sits beside the middle (side=+1: right, -1: left)."""
    t = pt(ax, tail)
    ax.plot([x, x], [y0, y1], color=INK, lw=LW_THIN, zorder=6, solid_capstyle="butt")
    arrow(ax, (x, y1 + t), (x, y1), color=INK, lw=LW_THIN, head="small", zorder=6)
    arrow(ax, (x, y0 - t), (x, y0), color=INK, lw=LW_THIN, head="small", zorder=6)
    if label:
        text(ax, (x, 0.5 * (y0 + y1)), label, direction=0.0 if side > 0 else 180.0, dist=dist, fs=fs,
             ha="left" if side > 0 else "right")


def callout_end(ax, xy, s, at, end=(1.0, 0.5), **kw):
    """callout() whose leader leaves the label at `end` (a point of the label box, as fractions of
    its width and height: (1.0, 0.5) is the middle of its right edge) and not at its center. For
    a long label whose leader would otherwise run under its own text.
    Example: callout_end(ax, (20.8, 14.4), "full pack: 20.8 m", at=(19.3, 15.8), ha="right")"""
    an = callout(ax, xy, s, at, **kw)
    an._arrow_relpos = end
    return an

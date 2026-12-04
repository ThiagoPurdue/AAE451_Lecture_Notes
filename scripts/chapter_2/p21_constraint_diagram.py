"""Figures and values of 2.1 The constraint diagram (notes/chapter-2/constraint-diagram.md).

Three schematics with no numbers: the power from the battery to the aircraft and which power
the diagram uses, the two axes and what moving along each one means, and a design space
bounded by one power constraint and the stall limit. The page prints one unit conversion
and, in its RFP box, four givens of the RFP.
"""
from chapter_2.style import *

TAG = "p21"
W_PER_HP = 745.7          # watts in one mechanical horsepower (550 ft lbf/s), to four figures


def power_chain():
    """The power from the battery to the aircraft: the constraint diagram uses the shaft power."""
    fig, ax = canvas(6.2, 5.2)
    w, cx = 2.3, 1.3
    names = ["Battery", "Speed controller and motor", "Propeller", "Aircraft in flight"]
    bs = column(ax, names, cx, 5.1, w, gap=56.0)
    labels = ["electrical power", "shaft power, $P$:\nthe power of the constraint diagram",
              "thrust power, $TV = \\eta_p P$"]
    for a, b, s in zip(bs[:-1], bs[1:], labels):
        route(ax, a, "bottom", b, "top", label=s, label_at=0.5, label_side=1)
    # the two losses the text names leave sideways, in a lighter arrow than the main flow
    for b, s in ((bs[1], "lost as heat"), (bs[2], "lost in the air\nbehind the propeller")):
        p0 = np.array(b.side("right"), float)
        kind_arrow(ax, p0, p0 + np.array([0.55, 0.0]), "leads_to", s, fs=FS_SMALL, lw=1.0, head="small")
    ys = [b.cy for b in bs]
    assert ys == sorted(ys, reverse=True) and len(bs) == 4, "the power flows from the battery down to the aircraft"
    trim_canvas(fig)
    save_figure(fig, "p21-power-chain")


def _bare_axes(width, height):
    """Data axes with named axes and no numbers, for a schematic of the diagram."""
    fig, ax = data_axes(width, height, grid=False)
    fig.subplots_adjust(left=0.09, right=0.98, bottom=0.12, top=0.97)
    ax.set_xlim(0.0, 10.0); ax.set_ylim(0.0, 10.0)
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel("Wing loading, $W/S$, N/m²")
    ax.set_ylabel("Power loading, $W/P$, N/W")
    return fig, ax


def axes_meaning():
    """Weight is on top of both ratios, so up and to the right is the smaller aircraft."""
    fig, ax = _bare_axes(5.6, 3.9)
    kind_arrow(ax, (2.6, 1.2), (8.6, 1.2), "leads_to")
    text(ax, (5.6, 1.2), "less wing area for the same weight", direction=90, dist=6, fs=FS_SMALL)
    kind_arrow(ax, (1.0, 2.6), (1.0, 8.8), "leads_to")
    text(ax, (1.0, 5.7), "less power for\nthe same weight", direction=0, dist=7, fs=FS_SMALL, ha="left")
    point(ax, (2.6, 2.6), "large wing,\nlarge motor", direction=45, fs=FS_SMALL)
    point(ax, (8.6, 8.8), "small wing,\nsmall motor", direction=-135, fs=FS_SMALL)
    save_figure(fig, "p21-axes")


def design_space():
    """Two constraints, their excluded sides, the design space and the corner."""
    fig, ax = _bare_axes(5.6, 3.9)
    slope, wall = 0.8, 7.0
    xs = np.linspace(0.0, 10.0, 60)
    ax.fill([0.0, wall, wall], [0.0, 0.0, slope * wall], color=FEASIBLE_FILL, lw=0, zorder=0.6)
    ax.plot(xs, slope * xs, **constraint_kw("cruise"), zorder=4)
    hash_band(ax, xs, slope * xs, +1)
    ys = np.linspace(0.0, 10.0, 60)
    ax.plot(np.full_like(ys, wall), ys, **constraint_kw("stall"), zorder=4)
    hash_band(ax, np.full_like(ys, wall), ys, -1)
    ax.plot([wall], [slope * wall], "o", ms=MS_POINT, color=INK, zorder=8)
    text(ax, (3.6, 1.1), "design space", fs=FS_SMALL, backing=FEASIBLE_FILL)
    text(ax, (6.0, slope * 6.0), "a power constraint", direction=118, dist=14, fs=FS_SMALL,
         color=constraint_text("cruise"))
    text(ax, (wall, 1.6), "the stall limit", direction=0, dist=16, fs=FS_SMALL, ha="left")
    callout(ax, (wall, slope * wall), "design point", at=(6.7, 3.5), ha="right", fs=FS_SMALL, backing=FEASIBLE_FILL)
    close_to(slope * wall, 5.6, 1e-9, "the design point lies on both constraints")
    save_figure(fig, "p21-design-space")


def make_all():
    power_chain()
    axes_meaning()
    design_space()


def values():
    """The numbers page 2.1 prints: watts in a horsepower, and four givens of the RFP in its RFP box."""
    record(TAG, "W_per_hp", fmt_dec(W_PER_HP, 1))
    for key in ("takeoff_max_m", "climb_altitude_m", "power_max_W", "span_max_cm"):
        record(TAG, key, str(RFP[key]))

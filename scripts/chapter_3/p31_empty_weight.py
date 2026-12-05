"""Figures and values of 3.1 Weight groups and the empty weight fraction
(notes/chapter-3/empty-weight.md).

Two schematics (why the weight has to be solved for, and the four steps of the method) and
one plot of real data: the empty weight fraction of 31 aircraft built in four earlier
classes of the course, digitized from the chart the course gives with Assignment A3
(chapter_3/example.py, HIST). The page also prints, in its RFP box, three givens of the RFP.
"""
from chapter_3.style import *
from chapter_3.example import HIST, BAND, hist_all, pooled_fit

TAG = "p31"
CLASS_LOOK = {            # class -> (marker, color, filled)
    "A": ("^", SERIES[1], True),
    "B": ("o", SERIES[0], True),
    "C": ("s", STEEL, False),
    "D": ("D", "#007A5A", False),
}
STEPS = [
    "Payload weight, from the mission",
    "Battery weight fraction, from the energy of each mission segment",
    "Empty weight fraction, from data on similar aircraft",
    "Takeoff weight, where the three groups add up",
]


def weight_loop():
    """The takeoff weight sizes the empty weight and the battery, and both add to it."""
    fig, ax = canvas(6.8, 3.7)
    w = 2.35
    pay = box(ax, (3.4, 3.30), "Payload weight, $W_P$:\nset by the mission", w=w, keep_breaks=True)
    w0 = box(ax, (3.4, 2.10), "Takeoff weight, $W_0$", w=w, fill=HIGHLIGHT, bold=True)
    emp = box(ax, (1.25, 0.62), "Empty weight, $W_e$: the structure, the motor, and the landing gear that carry $W_0$", w=w)
    bat = box(ax, (5.55, 0.62), "Battery weight, $W_B$: the energy to fly $W_0$ through the mission", w=w)
    route(ax, pay, "bottom", w0, "top")
    route(ax, w0, "left", emp, "top", label="sizes", label_at=0.25, label_side=-1)
    route(ax, emp, "right", w0, "bottom", dst_f=0.3, label="adds to", label_at=0.80, label_side=1)
    route(ax, w0, "right", bat, "top", label="sizes", label_at=0.25, label_side=1)
    route(ax, bat, "left", w0, "bottom", dst_f=0.7, label="adds to", label_at=0.80, label_side=-1)
    assert emp.cy < w0.cy < pay.cy and emp.cx < w0.cx < bat.cx, "payload above, the two sized groups below"
    trim_canvas(fig)
    save_figure(fig, "p31-weight-loop")


def empty_weight_data():
    """Empty weight fraction against takeoff weight for the aircraft of four earlier classes."""
    fig, ax = data_axes(6.5, 4.4)
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.125, top=0.97)
    xlim, ylim = (20.0, 90.0), (0.35, 0.95)
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_xlabel("Takeoff weight, $W_0$, N")
    ax.set_ylabel("Empty weight fraction, $W_e/W_0$")
    ax.set_xticks([20, 30, 40, 50, 60, 70, 80, 90])
    ax.set_yticks([0.4, 0.5, 0.6, 0.7, 0.8, 0.9])
    ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f"))
    ax.fill_between(xlim, BAND[0], BAND[1], color=HIGHLIGHT, lw=0, zorder=0.6)
    for y in BAND:
        ax.plot(xlim, [y, y], color=GRAY, lw=LW_THIN, zorder=1)
    for name, pts in HIST.items():
        mk, col, filled = CLASS_LOOK[name]
        ax.plot([p[0] for p in pts], [p[1] for p in pts], mk, ms=7.5, mfc=col if filled else "white", mec=col,
                mew=1.6, ls="none", zorder=6, label=f"class {name}")
    inside = sum(BAND[0] <= p[1] <= BAND[1] for p in hist_all())
    text(ax, (78.5, 0.715), f"{inside} of {len(hist_all())} aircraft\nare in this band", fs=FS_SMALL, backing=HIGHLIGHT)
    leg = ax.legend(loc="lower left", bbox_to_anchor=(0.02, 0.02), ncol=2, handletextpad=0.3, columnspacing=1.2,
                    borderaxespad=0.0, frameon=False)
    for t in leg.get_texts():
        t.set_fontsize(FS_SMALL)
    assert (inside, len(hist_all())) == (24, 31), "the count the page and the course chart give"
    assert all(xlim[0] < p[0] < xlim[1] and ylim[0] < p[1] < ylim[1] for p in hist_all()), "every aircraft is on the plot"
    save_figure(fig, "p31-empty-weight-data")


def method_steps():
    """The four steps of the first weight estimate, and the return when an assumption changes."""
    fig, ax = canvas(7.2, 2.6)
    w, gap, left = 1.50, 20.0, 0.25
    bs = row(ax, STEPS, 1.75, left, w, gap=gap, fills=[None, None, None, BOX_FILL_START])
    for a, b in zip(bs[:-1], bs[1:]):
        route(ax, a, "right", b, "left")
    for k, b in enumerate(bs, 1):
        step_marker(ax, b.side("top", 0.0), k)
    low = bs[0].cy - bs[0].h / 2 - pt(ax, 30)
    route(ax, bs[3], "bottom", bs[1], "bottom", via=[("y", low)], label="repeat when an assumption changes",
          label_at=0.5, label_side=1)
    xs = [b.cx for b in bs]
    assert xs == sorted(xs) and len(bs) == 4, "four steps, left to right"
    trim_canvas(fig)
    save_figure(fig, "p31-method")


def make_all():
    weight_loop()
    empty_weight_data()
    method_steps()


def values():
    """The numbers page 3.1 prints: the table of the four classes, the band, and three givens of the RFP."""
    r = lambda k, v: record(TAG, k, v)  # noqa: E731
    pts = hist_all()
    r("n-aircraft", str(len(pts)))
    r("n-classes", str(len(HIST)))
    r("band-lo", fmt_dec(BAND[0], 2)); r("band-hi", fmt_dec(BAND[1], 2))
    r("n-band", str(sum(BAND[0] <= p[1] <= BAND[1] for p in pts)))
    r("W-min", fmt_dec(min(p[0] for p in pts), 0)); r("W-max", fmt_dec(max(p[0] for p in pts), 0))
    r("m-min", fmt_dec(min(p[0] for p in pts) / 9.81, 1)); r("m-max", fmt_dec(max(p[0] for p in pts) / 9.81, 1))
    r("f-min", fmt_dec(min(p[1] for p in pts), 2)); r("f-max", fmt_dec(max(p[1] for p in pts), 2))
    means = {}
    for name, cls in HIST.items():
        ys = [p[1] for p in cls]
        means[name] = sum(ys) / len(ys)
        r(f"{name}-n", str(len(cls)))
        r(f"{name}-W-lo", fmt_dec(min(p[0] for p in cls), 0)); r(f"{name}-W-hi", fmt_dec(max(p[0] for p in cls), 0))
        r(f"{name}-mean", fmt_dec(means[name], 2))
        r(f"{name}-lo", fmt_dec(min(ys), 2)); r(f"{name}-hi", fmt_dec(max(ys), 2))
    r("mean-spread", fmt_dec(max(means.values()) - min(means.values()), 2))
    slope, _, r2 = pooled_fit()
    assert r2 < 0.01, "a line through all the aircraft explains less than 1% of the variation"
    # over the whole range of weight the fitted line moves the fraction by less than the classes differ
    r("fit-change", fmt_dec(abs(slope) * (max(p[0] for p in pts) - min(p[0] for p in pts)), 2))
    assert sum(len(c) for c in HIST.values()) == 31
    for key in ("mtow_max_kg", "cube_mass_g", "payload_cubes_min"):
        r(key, str(RFP[key]))
    r("mtow_max_N", fmt_dec(RFP["mtow_max_N"], 2))

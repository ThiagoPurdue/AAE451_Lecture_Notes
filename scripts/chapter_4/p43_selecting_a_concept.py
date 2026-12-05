"""Figures and values of 4.3 Selecting a concept (notes/chapter-4/selecting-a-concept.md).

The record of the concepts of the invented example through the selection, the pusher
concept beside the combined concept that the first run of the Pugh matrix produced, and the
weighted score of the three finalists against the importance of one criterion. The page
prints the two runs of the Pugh matrix and the weighted decision matrix of example.py.
"""
import numpy as np
from matplotlib.patches import Circle

from chapter_4.style import *
from chapter_4 import example as EX
from chapter_4.drawing4 import HALF, PUSH_POD, PYLON, WING, check_geometry, side_view

TAG = "p43"

# the concepts still in the comparison after each step of the example, in order
STAGES = [
    ("Generated", "ABCD"),
    ("After the gate", "ABC"),
    ("After the first run", "ABCE"),
    ("After the second run", "ABE"),
    ("Carried forward", "BE"),
]
LOOK = {"E": dict(role=0, marker="^"), "B": dict(role=1, marker="s"), "A": dict(role=3, marker="o")}


def convergence():
    """Which concepts are in the comparison after each step: the number falls, rises, and falls."""
    fig, ax = canvas(6.9, 3.2)
    xs = np.linspace(1.15, 6.15, len(STAGES))
    lane = {"A": 2.55, "E": 2.05, "B": 1.55, "C": 1.05, "D": 0.55}
    r = pt(ax, 10)
    for k, y in lane.items():
        on = [x for x, (_, members) in zip(xs, STAGES) if k in members]
        ax.plot([on[0], on[-1]], [y, y], color=GRAY, lw=LW_THIN, zorder=2)
        for x in on:
            ax.add_patch(opaque(Circle((x, y), r, fc=DISC_FILL, ec=INK, lw=DISC_LW, zorder=5)))
            ax.text(x, y, k, ha="center", va="center", fontsize=FS_SMALL, color=INK, zorder=6)
    for parent in "AB":                                    # E combines features of A and of B
        ax.plot([xs[1], xs[2]], [lane[parent], lane["E"]], color=GRAY, lw=LW_THIN, ls=(0, (4, 3)), zorder=2)
    for x, (name, members) in zip(xs, STAGES):
        text(ax, (x, 0.22), name.replace("After the ", "After the\n"), fs=FS_SMALL, va="top")
        text(ax, (x, 2.95), str(len(members)), fs=FS_LABEL, va="bottom")
    text(ax, (xs[0] - 0.42, 3.03), "Number of\nconcepts", fs=FS_SMALL, ha="right")
    xk, yk = xs[3] - 0.45, 0.80                             # the key of the dashed lines
    ax.plot([xk, xk + 0.36], [yk, yk], color=GRAY, lw=LW_THIN, ls=(0, (4, 3)), zorder=2)
    text(ax, (xk + 0.44, yk), "combined into\na new concept", fs=FS_SMALL, ha="left")
    counts = [len(m) for _, m in STAGES]
    assert counts == [4, 3, 4, 3, 2], "the number of concepts falls, rises once, and falls again"
    assert set(STAGES[-1][1]) == {EX.WINNER, EX.SECOND}
    assert set(STAGES[2][1]) - set(STAGES[1][1]) == {EX.HYBRID[0]}
    assert set(STAGES[3][1]) == set(EX.PUGH[1]["cols"]) - {"C"} | {EX.PUGH[1]["datum"]}
    trim_canvas(fig)
    save_figure(fig, "p43-convergence")


def hybrid():
    """Concept B and the combined concept E: the same pod, boom and tail, the propeller moved."""
    fig, ax = canvas(7.2, 2.6)
    s = 3.7
    y0 = 0.80
    for x0, k, name, prop in ((0.75, "B", EX.CONCEPTS["B"][0], "pusher"), (4.30, EX.HYBRID[0], EX.HYBRID[1], "pylon")):
        side_view(ax, (x0, y0), s, body="pod-boom", wing="high", tail="v", prop=prop, gear="tricycle", camera="nose")
        text(ax, (x0, 2.42), f"{k}  {name}", fs=FS_LABEL, fontweight="bold", ha="left")
        if prop == "pusher":
            callout(ax, (x0 + PUSH_POD["x"] * s, y0 + 0.172 * s), "propeller behind\nthe wing", at=(x0 + 0.47 * s, y0 + 0.29 * s),
                    fs=FS_SMALL, ha="left")
        else:
            callout(ax, (x0 + PYLON["x"] * s, y0 + 0.236 * s), "propeller ahead of the wing,\non a pylon",
                    at=(x0 + 0.24 * s, y0 + 0.31 * s), fs=FS_SMALL, ha="left")
        callout(ax, (x0 + 0.024 * s, y0 - 0.016 * s), "camera", at=(x0 - 0.03 * s, y0 - 0.10 * s), fs=FS_SMALL, ha="right")
    check_geometry()
    assert PUSH_POD["x"] - HALF > WING["x"] + WING["cr"], "in B the propeller is behind the trailing edge"
    assert PYLON["x"] + HALF < WING["x"], "in E the propeller is ahead of the leading edge"
    trim_canvas(fig)
    save_figure(fig, "p43-hybrid")


def sensitivity():
    """Weighted score of the three finalists as the importance of one criterion goes from 0 to 10."""
    fig, ax = data_axes(6.0, 3.9)
    fig.subplots_adjust(left=0.11, right=0.97, bottom=0.14, top=0.96)
    x = np.linspace(0.0, 10.0, 101)
    name = dict(EX.CONCEPTS, **{EX.HYBRID[0]: (EX.HYBRID[1], None)})
    for k in EX.FINALISTS:
        y = np.array([EX.total_with(k, v) for v in x])
        st = LOOK[k]
        ax.plot(x, y, **line_kw(st["role"]), zorder=4)
        ax.plot(x[::10], y[::10], st["marker"], color=line_kw(st["role"])["color"], ms=5.5, zorder=5, clip_on=False)
    base = EX.IMPORTANCE[EX.VARIED]
    ax.set_xlim(-0.3, 10.3); ax.set_ylim(2.8, 4.6)
    ax.set_xticks(range(0, 11)); ax.set_yticks([3.0, 3.5, 4.0, 4.5])
    ax.set_xlabel(f"Importance, $I$, of \u201c{dict((c[0], c[1]) for c in EX.CRITERIA)[EX.VARIED].lower()}\u201d")
    ax.set_ylabel("Weighted score, $J$")
    ax.plot([base, base], [2.8, 4.6], color=GRAY, lw=LW_THIN, ls=(0, (4, 3)), zorder=2)
    text(ax, (base, 4.52), "importance used in the matrix", direction=180, dist=6, fs=FS_SMALL)
    tie_y = EX.total_with(EX.WINNER, EX.TIE)
    ax.plot([EX.TIE], [tie_y], "o", ms=7.5, mfc="white", mec=INK, mew=1.4, zorder=7)
    assert EX.TIE < base and (EX.WINNER, EX.SECOND) == ("B", "E"), "the labels below are placed for this case"
    callout(ax, (EX.TIE, tie_y), f"B and E tie\nat {fmt_dec(tie_y, 2)}", at=(5.55, 3.66), fs=FS_SMALL, ha="right")
    for k, ang, dist in (("B", 55, 8), ("E", -125, 9), ("A", -55, 8)):   # the three scores of the matrix
        text(ax, (base, EX.TOTAL[k]), fmt_dec(EX.TOTAL[k], 2), direction=ang, dist=dist, fs=FS_SMALL,
             color=text_color(LOOK[k]["role"]))
    text(ax, (3.0, EX.total_with("E", 3.0)), f"E  {name['E'][0]}", direction=60, dist=9, fs=FS_SMALL,
         color=text_color(LOOK["E"]["role"]))
    text(ax, (1.5, EX.total_with("B", 1.5)), f"B  {name['B'][0]}", direction=-90, dist=9, fs=FS_SMALL,
         color=text_color(LOOK["B"]["role"]))
    text(ax, (4.0, EX.total_with("A", 4.0)), f"A  {name['A'][0]}", direction=-60, dist=9, fs=FS_SMALL,
         color=text_color(LOOK["A"]["role"]))
    close_to(EX.total_with("B", base), EX.TOTAL["B"], 1e-12, "the curve passes through the score of the matrix")
    assert EX.total_with("E", 0.0) > EX.total_with("B", 0.0) and EX.total_with("B", 10.0) > EX.total_with("E", 10.0)
    assert all(EX.total_with("A", v) < min(EX.total_with("B", v), EX.total_with("E", v)) for v in x), "A stays third"
    save_figure(fig, "p43-sensitivity")


def make_all():
    convergence()
    hybrid()
    sensitivity()


def values():
    """The numbers page 4.3 prints: both matrices, the scores, and the tie."""
    record(TAG, "criteria", str(len(EX.CRITERIA)))
    record(TAG, "importance-sum", str(EX.I_SUM))
    record(TAG, "importance-hi", str(EX.I_SCALE[1]))
    record(TAG, "scale-lo", str(EX.SCALE[0]))
    record(TAG, "scale-hi", str(EX.SCALE[1]))
    for i, (k, *_r) in enumerate(EX.CRITERIA):
        record(TAG, f"importance-{k}", str(EX.IMPORTANCE[k]))
        record(TAG, f"weight-{k}", fmt_dec(EX.WEIGHT[k], 3))
        for c in EX.FINALISTS:
            record(TAG, f"score-{c}-{k}", str(EX.SCORES[c][i]))
    wsum = sum(round(EX.WEIGHT[k], 3) for k in EX.KEYS)
    close_to(wsum, 1.0, 1e-9, "the printed weights add up to one")
    record(TAG, "weight-sum", fmt_dec(wsum, 3))
    for c in EX.FINALISTS:
        raw = sum(EX.IMPORTANCE[k] * s for k, s in zip(EX.KEYS, EX.SCORES[c]))
        record(TAG, f"raw-{c}", str(raw))
        record(TAG, f"total-{c}", fmt_dec(EX.TOTAL[c], 2))
    record(TAG, "lead", fmt_dec(EX.TOTAL[EX.WINNER] - EX.TOTAL[EX.SECOND], 2))
    record(TAG, "lead-pct", fmt_dec(100.0 * (EX.TOTAL[EX.WINNER] / EX.TOTAL[EX.SECOND] - 1.0), 1))
    record(TAG, "tie", fmt_dec(EX.TIE, 0))
    record(TAG, "tie-score", fmt_dec(EX.total_with(EX.WINNER, EX.TIE), 2))
    wmax = max(EX.WEIGHT.values())
    assert wmax == EX.WEIGHT[EX.KEYS[0]] and wmax / (EX.TOTAL[EX.WINNER] - EX.TOTAL[EX.SECOND]) > 4.0, \
        "one point on the first criterion moves a score by more than four times the lead"
    for c in ("E", "A"):                                   # the ends of two curves, read in the alt text
        record(TAG, f"left-{c}", fmt_dec(EX.total_with(c, 0.0), 2))
        record(TAG, f"right-{c}", fmt_dec(EX.total_with(c, 10.0), 2))
    for key in ("mtow_max_kg", "span_max_cm", "power_max_W", "budget_usd"):
        record(TAG, key, str(RFP[key]))
    for n, run in enumerate(EX.PUGH, 1):
        for c, col in run["cols"].items():
            for sign, v in zip(("plus", "same", "minus"), EX.pugh_sums(col)):
                record(TAG, f"pugh{n}-{c}-{sign}", str(v))

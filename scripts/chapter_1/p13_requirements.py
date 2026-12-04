"""Figures and values of 1.3 Requirements (notes/chapter-1/requirements.md).

One schematic: the design, build, and flight test of the course drawn as a V, with each test
on the right facing what it checks on the left. The example requirements, the compliance
table and the trade study of the page are for an invented survey aircraft, not the aircraft
of the RFP; their values are stored here and recorded for the page.
"""
from chapter_1.style import *

TAG = "p13"

# The compliance table of the invented survey aircraft:
# (requirement, unit, threshold, target, current value, larger is better)
COMPLIANCE = [
    ("Area photographed in one flight", "ha", 40, 60, 46, True),
    ("Takeoff distance from a farm track", "m", 30, 20, 34, False),
    ("Time from the case to ready for flight", "min", 12, 8, 10, False),
    ("Mass of the aircraft ready for flight", "kg", 4.0, 3.5, 3.8, False),
    ("Wind in which the survey can be flown", "m/s", 8, 10, 8, True),
]


def status(threshold, target, current, larger):
    """'Meets target', 'Meets threshold' or 'Does not meet threshold', by the sense of the row."""
    ok_target = current >= target if larger else current <= target
    ok_threshold = current >= threshold if larger else current <= threshold
    return "Meets target" if ok_target else ("Meets threshold" if ok_threshold else "Does not meet threshold")


def vee():
    """Design, build and test as a V: what is decided on the left is checked on the right."""
    fig, ax = canvas(7.2, 3.9)
    w, dx, dy = 1.50, 0.62, 0.98
    x0, ytop = 0.81, 3.35
    left = ["Stakeholder needs", "Requirements", "Design: sizing, analysis, drawings"]
    right = ["Bench and ground tests", "Inspection, demonstration, and flight test", "The customer accepts the aircraft"]
    hb = max(box_height(ax, s, w) for s in left + right + ["Build"])
    Ls = [box(ax, (x0 + k * dx, ytop - k * dy), s, w=w, h=hb, fill=BOX_FILL_START if k == 0 else BOX_FILL)
          for k, s in enumerate(left)]
    xb = 3.6
    build = box(ax, (xb, ytop - 3 * dy), "Build", w=1.0, h=hb, fill=HIGHLIGHT, bold=True)
    xr0 = 2 * xb - (x0 + 2 * dx)
    Rs = [box(ax, (xr0 + k * dx, ytop - (2 - k) * dy), s, w=w, h=hb, fill=BOX_FILL_START if k == 2 else BOX_FILL)
          for k, s in enumerate(right)]
    # down the left leg, up the right leg
    for a, b in zip(Ls[:-1], Ls[1:]):
        route(ax, a, "bottom", b, "left", src_f=0.22)
    route(ax, Ls[-1], "bottom", build, "left", src_f=0.22)
    route(ax, build, "right", Rs[0], "bottom", dst_f=0.78)
    for a, b in zip(Rs[:-1], Rs[1:]):
        route(ax, a, "right", b, "bottom", dst_f=0.78)
    # each test faces what it checks
    pairs = [(Ls[0], Rs[2], "validation: does it do what they need?"),
             (Ls[1], Rs[1], "verification: is each one met?"),
             (Ls[2], Rs[0], "do the parts work?")]
    for a, b, s in pairs:
        p0, p1 = a.side("right"), b.side("left")
        line(ax, p0, p1, "boundary")
        text(ax, (0.5 * (p0[0] + p1[0]), p0[1]), s, direction=90.0, dist=3.0, fs=FS_SMALL)
        assert abs(a.cy - b.cy) < 1e-9, "a test is drawn level with what it checks"
    assert build.cy < min(b.cy for b in Ls + Rs), "the build is the lowest point of the V"
    trim_canvas(fig)
    save_figure(fig, "p13-vee")


def make_all():
    vee()


def values():
    """The numbers of the compliance table and of the paragraph that reads it."""
    counts = {"Meets target": 0, "Meets threshold": 0, "Does not meet threshold": 0}
    for k, (_, _, th, tg, cur, larger) in enumerate(COMPLIANCE, 1):
        nd = 1 if isinstance(th, float) else 0
        record(TAG, f"row{k}_threshold", fmt_dec(th, nd))
        record(TAG, f"row{k}_target", fmt_dec(tg, nd))
        record(TAG, f"row{k}_current", fmt_dec(cur, nd))
        counts[status(th, tg, cur, larger)] += 1
    record(TAG, "rows", str(len(COMPLIANCE)))
    record(TAG, "n_meets_threshold_or_better", str(counts["Meets target"] + counts["Meets threshold"]))
    record(TAG, "n_fails", str(counts["Does not meet threshold"]))
    record(TAG, "n_meets_target", str(counts["Meets target"]))
    # rows that meet the threshold with room to spare (the current value is not on the threshold)
    room = sum(1 for _, _, th, tg, cur, larger in COMPLIANCE
               if status(th, tg, cur, larger) != "Does not meet threshold" and cur != th)
    record(TAG, "n_with_room", str(room))
    # the one row below its threshold: by how much the takeoff distance has to come down
    _, _, th, _, cur, _ = COMPLIANCE[1]
    record(TAG, "takeoff_excess_m", fmt_dec(cur - th, 0))
    assert counts["Does not meet threshold"] == 1 and counts["Meets target"] == 0, counts

"""Figures and values of 1.2 Needs, mission statement, and concept of operations
(notes/chapter-1/needs-and-conops.md).

The running example of the page is invented for these notes: a small electric aircraft that
photographs the fields of a farm cooperative. It is not the aircraft of the RFP. The only
values of the RFP the page prints are the givens of its mission, taken from scripts/rfp.py.
"""
from chapter_1.style import *

TAG = "p12"

CHAIN = [
    ("Stakeholders", "Everyone with an interest in the aircraft."),
    ("Needs", "What each one wants to be able to do."),
    ("Requirements", "What the system shall do, with a value."),
    ("Design", "An aircraft sized to meet the requirements."),
    ("Verification", "Evidence that each requirement is met."),
]

# One working day of the invented survey aircraft, in order.
DAY = [
    "Carry the aircraft to the field in its case",
    "Assemble it and run the preflight checks",
    "Take off from the farm track",
    "Fly the survey lines on autopilot while the pilot watches",
    "Land on the same track",
    "Change the battery and download the pictures",
]

# The mission of the invented survey aircraft: (name, length drawn, altitude at its end, where the name sits)
ALT = 1.5
PROFILE = [
    ("takeoff", 1.0, 0.0, 0.5),
    ("climb", 1.1, ALT, 0.45),
    ("cruise out", 1.7, ALT, 0.5),
    ("survey", 2.1, ALT, 0.5),
    ("return", 1.7, ALT, 0.5),
    ("descent", 1.1, 0.0, 0.55),
    ("landing", 1.0, 0.0, 0.5),
]


def needs_chain():
    """From the stakeholders to the evidence, left to right, in the look of the phases figure."""
    fig, ax = canvas(7.4, 2.3)
    w, gap, left = 1.27, 15.0, 0.06
    names = row(ax, [c[0] for c in CHAIN], 1.80, left, w, gap=gap, bold=True,
                fills=[BOX_FILL_START, None, None, None, BOX_FILL_START])
    for a, b in zip(names[:-1], names[1:]):
        route(ax, a, "right", b, "left")
    top = names[0].cy - names[0].h / 2 - pt(ax, 9.0)
    for n, (_, note) in zip(names, CHAIN):
        h = box_height(ax, note, w, FS_SMALL, 3.0)
        q = box(ax, (n.cx, top - h / 2), note, w=w, h=h, fs=FS_SMALL, lw=0.0, pad=3.0)
        assert abs(n.cx - q.cx) < 1e-9 and q.cy < n.cy, "each note sits under its box"
    xs = [b.cx for b in names]
    assert xs == sorted(xs) and [c[0] for c in CHAIN].index("Needs") < [c[0] for c in CHAIN].index("Requirements"), \
        "needs come before requirements"
    trim_canvas(fig)
    save_figure(fig, "p12-needs-chain")


def conops_day():
    """A day in the life of the invented survey aircraft: six steps in reading order."""
    fig, ax = canvas(6.8, 2.9)
    w, gap, left = 1.85, 30.0, 0.2
    r1 = row(ax, DAY[:3], 2.25, left, w, gap=gap, fills=[BOX_FILL_START, None, None])
    r2 = row(ax, DAY[3:], 0.75, left, w, gap=gap, fills=[None, None, BOX_FILL_START])
    for a, b in zip(r1[:-1], r1[1:]):
        route(ax, a, "right", b, "left")
    for a, b in zip(r2[:-1], r2[1:]):
        route(ax, a, "right", b, "left")
    ymid = 0.5 * ((r1[0].cy - r1[0].h / 2) + (r2[0].cy + r2[0].h / 2))
    route(ax, r1[-1], "bottom", r2[0], "top", via=[("y", ymid)])
    for k, b in enumerate(r1 + r2, 1):
        step_marker(ax, b.side("top", 0.0), k)                  # on the top left corner, clear of the arrows
    order = [(round(-b.cy, 6), b.cx) for b in r1 + r2]
    assert order == sorted(order) and len(order) == 6, "six steps, left to right and top to bottom"
    trim_canvas(fig)
    save_figure(fig, "p12-conops-day")


def survey_profile():
    """The mission profile of the invented survey aircraft: seven segments, numbered ends."""
    L = sum(s[1] for s in PROFILE)
    fig, ax = canvas(6.8, xlim=(-1.0, L + 2.0), ylim=(-1.15, ALT + 0.75))
    ndir = [90, 135, 90, 90, 90, 90, 45, 90]
    xs, ys, ln = mission_profile(ax, PROFILE, ndir, ground=(-0.45, 1.75), axes_names=True)
    assert len(xs) == len(PROFILE) + 1 and ys[0] == 0.0 and ys[-1] == 0.0, "the mission starts and ends on the ground"
    assert max(ys) == ALT and list(ys[2:6]) == [ALT] * 4, "cruise out, survey and return are level"
    trim_canvas(fig)
    save_figure(fig, "p12-survey-profile")


def make_all():
    needs_chain()
    conops_day()
    survey_profile()


def values():
    """The givens of the RFP mission that the RFP box of page 1.2 quotes, and the segment count."""
    record(TAG, "takeoff_max_m", fmt_dec(RFP["takeoff_max_m"], 0))
    record(TAG, "climb_altitude_m", fmt_dec(RFP["climb_altitude_m"], 0))
    record(TAG, "laps", fmt_dec(RFP["laps"], 0))
    record(TAG, "grass_max_cm", fmt_dec(RFP["grass_max_cm"], 0))
    record(TAG, "profile_segments", str(len(PROFILE)))
    record(TAG, "day_steps", str(len(DAY)))

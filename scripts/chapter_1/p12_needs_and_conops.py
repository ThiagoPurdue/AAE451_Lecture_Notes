"""Figures and values of 1.2 Needs, mission statement, and concept of operations
(notes/chapter-1/needs-and-conops.md).

The running example of the page is invented for these notes: a small electric aircraft that
photographs the fields of a farm cooperative. It is not the aircraft of the RFP. The page
states the invented RFP of that example once (example_rfp()), and the later chapters link to
it. The only values of the course RFP the page prints are the givens of its mission, taken
from scripts/rfp.py.
"""
import json
from pathlib import Path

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


# ------------------------------------------------------------- the RFP of the example aircraft
# Page 1.2 states the RFP of the invented survey aircraft once (section "example-aircraft"), and
# every later page links to it. Its numbers are read from the code of the pages that use them, so
# none is typed twice: the compliance table of page 1.3 (area, takeoff, setup time, mass, wind),
# the performance requirements of page 2.3 (chapter_2/example.py) and the mission and the camera
# of page 3.2 (chapter_3/example.py). The packed length is the one number typed here: it is
# invented, and the aircraft of Chapters 5 to 9 meets it (asserted against Chapter 5's geometry).
from chapter_1.p13_requirements import COMPLIANCE  # noqa: E402
from chapter_2.example import EX  # noqa: E402
from chapter_3.example import SIZ, SPACING  # noqa: E402

PACKED_MAX_M = 1.5      # m, longest part of the aircraft packed in its case (invented)


def _limit(value, larger, unit):
    """'at least 40 ha' or 'at most 30 m'."""
    nd = 1 if isinstance(value, float) else 0
    return f"{'at least' if larger else 'at most'} {fmt_dec(value, nd)} {unit}"


def _target(value, unit):
    return f"{fmt_dec(value, 1 if isinstance(value, float) else 0)} {unit}"


def example_rfp():
    """The rows of the two tables of the section, and the numbers of its mission paragraph."""
    area, takeoff, setup, mass, wind = COMPLIANCE
    assert takeoff[2] == EX["s_TO"], "one takeoff distance: page 1.3's threshold is page 2.3's ground roll"
    assert area[3] == SIZ["n_lines"] * SIZ["line"] * SPACING / 1e4, "the mission photographs the target area"
    assert SPACING == 2 * EX["R"], "the turn joins two neighboring lines"
    performance = [
        (f"{area[0]}", _limit(area[2], area[5], area[1]), _target(area[3], area[1])),
        (f"{takeoff[0]} of dry, short grass, in no wind", _limit(takeoff[2], takeoff[5], takeoff[1]),
         _target(takeoff[3], takeoff[1])),
        (f"Steady {wind[0][0].lower()}{wind[0][1:]}", _limit(wind[2], wind[5], wind[1]), _target(wind[3], wind[1])),
        ("Stall speed", _limit(EX["V_s"], False, "m/s"), "none"),
        ("Cruise speed to the field and back", f"{fmt_dec(EX['V_cr'], 0)} m/s", "none"),
        ("Climb angle after takeoff", f"at least {fmt_dec(EX['gamma'], 0)}°", "none"),
        ("Turn radius between two survey lines", _limit(EX["R"], False, "m"), "none"),
    ]
    size = [
        (f"{mass[0]}, with the battery and the camera", _limit(mass[2], mass[5], mass[1]), _target(mass[3], mass[1])),
        (f"{setup[0]}, by one person", _limit(setup[2], setup[5], setup[1]), _target(setup[3], setup[1])),
        ("Longest part, packed in its case", _limit(PACKED_MAX_M, False, "m"), "none"),
    ]
    # the aircraft of Chapters 5 to 9 meets the invented packed length. Its longest parts are the
    # one-piece fuselage (page 5.2) and the one-piece wing: the wing bolts on at the centerline and
    # its spar is a single carbon tube the full span long (spar_mass() in chapter_8/example.py), so
    # the whole span (page 5.1) is the length to check, never half of it
    c5 = json.loads((Path(__file__).resolve().parent.parent / "chapter_5" / "values.json").read_text(encoding="utf-8"))
    fuselage, span = float(c5["drag-buildup"]["len-fuse"]), float(c5["wing-design"]["b"])
    assert max(fuselage, span) < PACKED_MAX_M, (fuselage, span)
    mission = dict(h=fmt_dec(SIZ["h"], 0), transit=fmt_dec(SIZ["d_transit"], 0), lines=str(SIZ["n_lines"]),
                   line=fmt_dec(SIZ["line"], 0), spacing=fmt_dec(SPACING, 0), area=fmt_dec(area[3], 0),
                   camera=fmt_dec(SIZ["payload_kg"], 2))
    return performance, size, mission


def values():
    """The givens of the RFP mission that the RFP box of page 1.2 quotes, the segment count, and
    the RFP of the example aircraft."""
    performance, size, mission = example_rfp()
    for name, rows in (("perf", performance), ("size", size)):
        for k, r in enumerate(rows, 1):
            record(TAG, f"rfp-{name}-{k}", "| " + " | ".join(r) + " |")
    for k, s in mission.items():
        record(TAG, f"rfp-{k}", s)
    record(TAG, "takeoff_max_m", fmt_dec(RFP["takeoff_max_m"], 0))
    record(TAG, "climb_altitude_m", fmt_dec(RFP["climb_altitude_m"], 0))
    record(TAG, "laps", fmt_dec(RFP["laps"], 0))
    record(TAG, "grass_max_cm", fmt_dec(RFP["grass_max_cm"], 0))
    record(TAG, "profile_segments", str(len(PROFILE)))
    record(TAG, "day_steps", str(len(DAY)))

"""Figures and values of 1.1 The aircraft design process (notes/chapter-1/design-process.md).

Four schematics: the phases from the requirements to the flight test, the conceptual design
loop, the elements of an uncrewed aircraft system, and the levels of a system. The only
numbers the page prints from here are givens of the RFP (the weight limit) and the weight
classes of two published classifications, stored below with their sources.
"""
from chapter_1.style import *

TAG = "p11"

# ===================================================================== published classifications
LB_PER_KG = 2.20462           # pounds per kilogram (NIST SP 811)
# 14 CFR 107.3: a small unmanned aircraft weighs less than 55 pounds on takeoff.
FAA_SMALL_UAS_LB = 55
# U.S. Department of Defense unmanned aircraft system groups: the upper limit of the maximum
# gross takeoff weight of Groups 1 to 3, in pounds (Groups 4 and 5 are above the Group 3 limit).
DOD_GROUP_MAX_LB = {1: 20, 2: 55, 3: 1320}
DOD_GROUP2_MIN_LB = 21        # the source prints Group 2 as 21 to 55 lb

PHASES = [
    ("Conceptual design", "Choose the layout. Find the weight, the wing area, and the power."),
    ("Preliminary design", "Analyze the chosen layout in each discipline."),
    ("Detail design", "Design every part that will be built."),
    ("Build", "Make the parts. Assemble, weigh, and balance."),
    ("Flight test", "Measure. Compare with the predictions."),
]


def design_phases():
    """The five phases of the course, left to right, with the question each one answers."""
    fig, ax = canvas(7.4, 2.3)
    w, gap = 1.27, 15.0
    left = 0.06
    names = row(ax, [p[0] for p in PHASES], 1.80, left, w, gap=gap, bold=True,
                fills=[BOX_FILL_START, None, None, None, BOX_FILL_START])
    for a, b in zip(names[:-1], names[1:]):
        route(ax, a, "right", b, "left")
    top = names[0].cy - names[0].h / 2 - pt(ax, 9.0)          # the notes hang from one line
    notes = []
    for n, (_, note) in zip(names, PHASES):
        h = box_height(ax, note, w, FS_SMALL, 3.0)
        notes.append(box(ax, (n.cx, top - h / 2), note, w=w, h=h, fs=FS_SMALL, lw=0.0, pad=3.0))
    for n, q in zip(names, notes):
        assert abs(n.cx - q.cx) < 1e-9 and q.cy < n.cy, "each note sits under its phase"
    xs = [b.cx for b in names]
    assert xs == sorted(xs) and len(xs) == 5, "five phases in reading order"
    trim_canvas(fig)
    save_figure(fig, "p11-design-phases")


def design_loop():
    """The conceptual design loop: sketch, size, analyze, compare with the requirements, repeat."""
    fig, ax = canvas(5.6, 5.6)
    cx, w = 2.0, 3.0
    steps = ["Requirements and concept of operations",
             "Sketch concepts and select one",
             "Size it: weight, wing area, power",
             "Analyze it: aerodynamics, propulsion, weights, stability, performance"]
    bs = column(ax, steps, cx, 5.45, w, gap=18.0, fills=[BOX_FILL_START, None, None, None])
    for a, b in zip(bs[:-1], bs[1:]):
        route(ax, a, "bottom", b, "top")
    for k, b in enumerate(bs[1:], 1):
        step_marker(ax, None, k, beside=b)
    dw, dh, _ = decision_size(ax, "Does it meet the requirements?", w=2.9)
    dy = bs[-1].cy - bs[-1].h / 2 - pt(ax, 18.0) - dh / 2
    d = decision(ax, (cx, dy), "Does it meet the requirements?", w=2.9)
    route(ax, bs[-1], "bottom", d, "top")
    end_h = box_height(ax, "Starting point of preliminary design", w)
    end = box(ax, (cx, dy - dh / 2 - pt(ax, 34.0) - end_h / 2), "Starting point of preliminary design", w=w,
              fill=BOX_FILL_START)
    route(ax, d, "bottom", end, "top", label="yes", label_at=0.3, label_side=-1)
    # no: back to the sizing step, around the right of the column (the step numbers are on the left)
    xr = cx + w / 2 + pt(ax, 30.0)
    route(ax, d, "right", bs[2], "right", via=[("x", xr)], label="no: change the design", label_at=0.5,
          label_side=-1)
    assert d.cy < bs[-1].cy and end.cy < d.cy, "the decision follows the analysis and the baseline follows a yes"
    trim_canvas(fig)
    save_figure(fig, "p11-design-loop")


def uas_elements():
    """The elements of an uncrewed aircraft system inside one boundary, with the two radio links."""
    fig, ax = canvas(6.6, 4.3)
    w = 2.5
    air = box(ax, (3.3, 3.35), "Uncrewed aircraft: airframe, propulsion and battery, flight controller, sensors",
              w=3.0, fill=HIGHLIGHT, group="aircraft")
    pay = box(ax, (3.3 + 1.5 + 0.5, 3.35), "Payload", w=1.0, h=air.h, group="aircraft")   # carried in the aircraft
    gcs = box(ax, (3.3, 1.45), "Ground control station: pilot, transmitter, computer", w=3.0)
    lr = box(ax, (0.95, 1.45), "Launch and recovery equipment: launcher or net, if needed", w=1.45)
    sup = box(ax, (5.66, 1.45), "Support equipment: charger, spare batteries, tools, transport case", w=1.5)
    # the two radio links, drawn as two arrows side by side
    up = route(ax, gcs, "top", air, "bottom", src_f=0.3, dst_f=0.3, label="commands", label_at=0.5, label_side=1)
    down = route(ax, air, "bottom", gcs, "top", src_f=0.7, dst_f=0.7, label="telemetry", label_at=0.5, label_side=1)
    # the boundary of the system
    x0, x1 = 0.08, 6.52
    y0 = min(b.cy - b.h / 2 for b in (gcs, lr, sup)) - pt(ax, 12)      # paddings in points
    y1 = air.cy + air.h / 2 + pt(ax, 26)
    bnd = FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle=f"round,pad=0,rounding_size={pt(ax, 6.0)}",
                         fc="none", ec=INK, lw=1.4, ls=(0, (5.0, 3.0)), zorder=1)
    ax.add_patch(bnd)
    text(ax, (x0 + pt(ax, 8.0), y1 - pt(ax, 11.0)), "Uncrewed aircraft system (UAS)", fs=FS_LABEL, ha="left",
         backing=False, fontweight="bold")
    text(ax, (0.5 * (x0 + x1), y0), "Outside the system: the flying site, the airspace and its rules, "
         "the weather, other aircraft", direction=-90.0, dist=6.0, fs=FS_SMALL, backing=False, fontstyle="italic")
    for b in (air, pay, gcs, lr, sup):
        assert x0 < b.cx - b.w / 2 and b.cx + b.w / 2 < x1 and y0 < b.cy - b.h / 2 and b.cy + b.h / 2 < y1, \
            "every element lies inside the boundary"
    assert gcs.cy < air.cy, "the ground control station is drawn below the aircraft"
    trim_canvas(fig)
    save_figure(fig, "p11-uas-elements")


LEVELS = [
    ("Level 1: system of systems", "The uncrewed aircraft system at its flying site: aircraft, ground control "
                                   "station, radio links, support equipment"),
    ("Level 2: system", "The uncrewed aircraft"),
    ("Level 3: subsystem", "Airframe, propulsion, electrical power, flight control and avionics, payload bay, "
                           "landing gear"),
    ("Level 4: component", "Wing, tail, fuselage, motor, propeller, battery, speed controller, servos, "
                           "flight controller, wheels"),
]


def system_levels():
    """Four levels of a system, each made of the level below, with small-aircraft examples."""
    fig, ax = canvas(6.6, 4.2)
    wn, we = 1.75, 4.55
    xn = 0.06 + wn / 2
    xe = 0.06 + wn + we / 2
    y = 4.1
    names, rows = [], []
    for name, examples in LEVELS:
        h = max(box_height(ax, name, wn), box_height(ax, examples, we, FS_SMALL))
        names.append(box(ax, (xn, y - h / 2), name, w=wn, h=h, fill=HIGHLIGHT, bold=True, group="level"))
        rows.append(box(ax, (xe, y - h / 2), examples, w=we, h=h, fs=FS_SMALL, group="level"))
        y -= h + pt(ax, 20.0)
    for a, b in zip(names[:-1], names[1:]):
        route(ax, a, "bottom", b, "top")
    ys = [b.cy for b in names]
    assert ys == sorted(ys, reverse=True) and len(ys) == 4, "four levels, the largest system at the top"
    trim_canvas(fig)
    save_figure(fig, "p11-system-levels")


def make_all():
    design_phases()
    design_loop()
    uas_elements()
    system_levels()


def values():
    """The numbers page 1.1 prints: the RFP weight limit and the two weight classifications."""
    kg = RFP["mtow_max_kg"]
    lb = kg * LB_PER_KG
    record(TAG, "mtow_kg", fmt_dec(kg, 0))
    record(TAG, "mtow_N", fmt_dec(RFP["mtow_max_N"], 2))
    record(TAG, "mtow_lb", fmt_dec(lb, 1))
    record(TAG, "faa_small_lb", str(FAA_SMALL_UAS_LB))
    record(TAG, "faa_small_kg", fmt_dec(FAA_SMALL_UAS_LB / LB_PER_KG, 0))
    record(TAG, "dod_group2_min_lb", str(DOD_GROUP2_MIN_LB))
    for g, m in DOD_GROUP_MAX_LB.items():
        record(TAG, f"dod_group{g}_lb", fmt_dec(m, 0))
    assert lb < DOD_GROUP_MAX_LB[1] and lb < FAA_SMALL_UAS_LB, \
        "an aircraft at the RFP weight limit is a small unmanned aircraft and falls in Group 1"

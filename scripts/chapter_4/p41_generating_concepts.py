"""Figures and values of 4.1 Generating concepts (notes/chapter-4/generating-concepts.md).

A flow chart of the chapter (generate, gate, compare, improve) and the four invented concepts
of the survey aircraft in plan and side view. The page prints the size of the invented
morphological chart and the length of a brainstorming session.
"""
from matplotlib.patches import Rectangle

from chapter_4.style import *
from chapter_4 import example as EX
from chapter_4.drawing4 import PUSH_POD, PUSH_TWIN, PUSH_WING, check_geometry, plan_view, side_view

TAG = "p41"
BRAINSTORM_MIN = 30          # minutes, the usual upper limit of one brainstorming session

STEPS = ["Requirements and concept of operations", "Generate many concepts", "Remove the concepts that break a limit",
         "Compare the rest and improve them", "A few concepts to carry forward"]

# how each concept of example.CONCEPTS is drawn
DRAW = {
    "A": dict(body="single", wing="high", tail="plain", prop="tractor", gear="taildragger"),
    "B": dict(body="pod-boom", wing="high", tail="v", prop="pusher", gear="tricycle"),
    "C": dict(body="twin-boom", wing="high", tail="h", prop="pusher", gear="tricycle"),
    "D": dict(body="wing", wing="mid", tail=None, prop="pusher", gear=None),
}
CAMERA = {"A": "belly", "B": "nose", "C": "nose", "D": "belly"}
# labels of the side views: text, the point it names, where the text goes (both in spans from the nose), alignment
LABELS = {
    "A": [("propeller", (0.004, 0.090), (-0.03, 0.285), "left"), ("camera", (0.25, -0.060), (0.33, -0.235), "left")],
    "B": [("camera", (0.024, -0.016), (-0.03, 0.285), "left"), ("propeller", (PUSH_POD["x"], 0.180), (0.33, 0.300), "left")],
    "C": [("camera", (0.024, -0.016), (-0.03, 0.285), "left"), ("propeller", (PUSH_TWIN["x"], 0.095), (0.33, 0.300), "left")],
    "D": [("camera", (0.10, -0.044), (0.06, -0.235), "right"), ("propeller", (PUSH_WING["x"], -0.065), (0.30, -0.235), "left")],
}


def process():
    """From the requirements to a few concepts: generate, remove, compare, and back."""
    fig, ax = canvas(7.4, 2.2)
    w, gap, left = 1.27, 15.0, 0.06
    bs = row(ax, STEPS, 0.80, left, w, gap=gap, fills=[BOX_FILL_START, None, None, None, BOX_FILL_START])
    for a, b in zip(bs[:-1], bs[1:]):
        route(ax, a, "right", b, "left")
    up = bs[3].cy + bs[3].h / 2 + pt(ax, 22)
    route(ax, bs[3], "top", bs[1], "top", via=[("y", up), ("x", bs[1].cx)], label="new and combined concepts",
          label_at=0.5, label_side=-1)
    xs = [b.cx for b in bs]
    assert xs == sorted(xs) and STEPS.index("Generate many concepts") < STEPS.index("Compare the rest and improve them")
    trim_canvas(fig)
    save_figure(fig, "p41-process")


def concepts():
    """The four concepts of the invented survey aircraft: each from above, and from the left side
    under it, nose under nose, all with the same wingspan."""
    fig, ax = canvas(7.4, 4.4)
    s = 1.9                                               # wingspan as drawn, inches: one scale for every view
    x_first, step = 1.15, 1.58                            # the nose of concept A, and the distance between noses
    y_title, y_plan, y_side = 4.12, 2.92, 0.88            # title, centerline of the plan views, thrust line of the side views
    assert step - 0.70 * s >= 0.2, "the aircraft of two columns stay apart"
    text(ax, (0.05, y_plan), "from\nabove", fs=FS_SMALL, ha="left")
    text(ax, (0.05, y_side), "from\nthe left", fs=FS_SMALL, ha="left")
    for i, (k, (name, _)) in enumerate(EX.CONCEPTS.items()):
        d = DRAW[k]
        x0 = x_first + i * step + (0.14 * s if d["body"] == "wing" else 0.0)   # the flying wing is short: center it
        text(ax, (x_first + i * step - 0.02 * s, y_title), f"{k}  {name}", fs=FS_LABEL, fontweight="bold", ha="left")
        info, _a = plan_view(ax, (x0, y_plan), s, body=d["body"], tail=d["tail"], prop=d["prop"])
        side_view(ax, (x0, y_side), s, body=d["body"], wing=d["wing"], tail=d["tail"], prop=d["prop"], gear=d["gear"],
                  camera=CAMERA[k])
        assert abs(info["span"] - s) < 1e-12, "every concept is drawn with the same wingspan"

        def at(u, v):                                     # a point of the side view, model coordinates
            return (x0 + u * s, y_side + v * s)

        for label, target, where, ha in LABELS[k]:
            callout(ax, at(*target), label, at=at(*where), fs=FS_SMALL, ha=ha)
    assert list(EX.CONCEPTS) == ["A", "B", "C", "D"] and len(DRAW) == 4
    for k, (name, picks) in EX.CONCEPTS.items():          # the drawing agrees with the chart
        row = dict(zip([r for _, r, _ in EX.CHART], picks))
        assert ("nose" in row["Camera position"]) == (CAMERA[k] == "nose"), k
        assert ("Pusher" in row["Propeller position"]) == (DRAW[k]["prop"] == "pusher"), k
    check_geometry()
    trim_canvas(fig)
    save_figure(fig, "p41-concepts")


def make_all():
    process()
    concepts()


def values():
    """The numbers page 4.1 prints."""
    record(TAG, "brainstorm-min", str(BRAINSTORM_MIN))
    record(TAG, "chart-rows", str(len(EX.CHART)))
    for f, r, opts in EX.CHART:
        record(TAG, "options-" + r.lower().replace(" ", "-"), str(len(opts)))
    record(TAG, "combinations", fmt(EX.N_COMBINATIONS, 4))

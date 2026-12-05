"""Figures and values of 4.2 Configuration options (notes/chapter-4/configuration-options.md).

One small schematic per option of the five arrangement choices of a small aircraft: wing
position (front views), fuselage layout (plan views), tail (rear views), propeller position
and landing gear (side views). The schematics carry no text; the card beside each one names
it. The page prints givens of the RFP in its RFP boxes.
"""
from matplotlib.patches import Rectangle

from chapter_4.style import *
from chapter_4.drawing4 import (BOOM_Y, CG, GROUND_Z, HTAIL, TAILDRAGGER_X, TRICYCLE_X, check_geometry, front_view, fuse_side,
                                plan_view, side_view, tail_rear, taildragger_pitch)
from chapter_2.drawing2 import ground

TAG = "p42"
RFP_KEYS = ["span_max_cm", "storage_width_cm", "storage_height_cm", "storage_length_cm", "grass_max_cm",
            "takeoff_max_m", "assembly_max_min", "loading_max_min", "cube_side_mm", "cube_mass_g"]


def _icon(width, height):
    """A canvas of fixed size: every schematic of one row of cards has the same frame."""
    fig, ax = canvas(width, height)
    ax.add_patch(Rectangle((0.0, 0.0), width, height, fc="none", ec="none", lw=0.0, zorder=0))
    return fig, ax


def wing_positions():
    """The three wing positions from the front, standing on the ground, without the tail."""
    s, y, got = 2.8, 0.13, {}
    for kind in ("high", "mid", "low"):
        fig, ax = _icon(3.0, 0.92)
        got[kind] = front_view(ax, (1.5, y - GROUND_Z * s), s, wing=kind).info
        ground(ax, 0.06, 2.94, y)
        save_figure(fig, f"p42-wing-{kind}")
    assert got["high"]["z"] > 0.03 and abs(got["mid"]["z"]) < 0.01 and got["low"]["z"] < -0.03
    assert got["low"]["dihedral"] >= 4.0 > got["high"]["dihedral"], "the low wing is the one that needs dihedral"
    assert got["low"]["track"] > 1.5 * got["high"]["track"], "the gear on a low wing has the wider track"
    assert got["high"]["tip_clearance"] > got["low"]["tip_clearance"] > 0.05, "the high wing is farther from the ground"


def _plan_icon(name, s=2.3, **kw):
    fig, ax = _icon(1.9, 2.5)
    wing = kw["body"] == "wing"
    length = 0.42 if wing else 0.70
    info, _ = plan_view(ax, (0.95 - 0.5 * length * s + (0.04 * s if wing else 0.0), 1.25), s, **kw)
    assert length * s < 1.9 - 0.2, "the aircraft fills the frame and stays inside it"
    assert abs(info["span"] - s) < 1e-12
    save_figure(fig, name)


def fuselage_layouts():
    """The four layouts from above, with no propeller: the row is about the body."""
    _plan_icon("p42-body-single", body="single", tail="plain", prop=None)
    _plan_icon("p42-body-pod-boom", body="pod-boom", tail="v", prop=None)
    _plan_icon("p42-body-twin-boom", body="twin-boom", tail="h", prop=None)
    _plan_icon("p42-body-flying-wing", body="wing", tail=None, prop=None)


def tails():
    s, got = 6.0, {}
    for kind, name in (("plain", "low"), ("t", "t"), ("v", "v"), ("h", "h")):
        fig, ax = _icon(2.5, 1.45)
        got[kind] = tail_rear(ax, (1.25, 0.24), s, kind=kind).info
        save_figure(fig, f"p42-tail-{name}")
    assert got["plain"]["half"] == got["t"]["half"] == HTAIL["half"] and got["h"]["half"] == BOOM_Y
    assert max(g["top"] for g in got.values()) * s < 1.45 - 0.24 and HTAIL["half"] * s < 1.25


def propellers():
    """The three propeller positions from above, on the layout each one usually goes with."""
    _plan_icon("p42-prop-tractor", body="single", tail="plain", prop="tractor")
    _plan_icon("p42-prop-pusher", body="twin-boom", tail="h", prop="pusher")   # nothing crosses the propeller
    _plan_icon("p42-prop-twin", body="single", tail="plain", prop="twin")


def landing_gears():
    s = 3.0                                               # one scale for the three
    geo = check_geometry()
    assert TRICYCLE_X[1] > CG[0] > TAILDRAGGER_X[0], "main wheels behind the center of gravity, or ahead of it"
    # tricycle: level on its three wheels
    fig, ax = _icon(2.7, 1.25)
    y = 0.16
    side_view(ax, (0.30, y - GROUND_Z * s), s, gear="tricycle", cg=True)
    ground(ax, 0.08, 2.62, y)
    save_figure(fig, "p42-gear-tricycle")
    # tail-dragger: resting on its main wheels and its tail wheel, nose up
    fig, ax = _icon(2.7, 1.25)
    pitch, pivot = taildragger_pitch()
    assert 8.0 < pitch < 16.0, "a tail-dragger sits nose-up by about 10 to 15 degrees"
    side_view(ax, (0.30, y - pivot[1] * s), s, gear="taildragger", pitch=pitch, pivot=pivot, cg=True)
    ground(ax, 0.08, 2.62, y)
    save_figure(fig, "p42-gear-taildragger")
    # no gear: on its belly, the propeller stopped level
    fig, ax = _icon(2.7, 1.25)
    belly = -float(fuse_side()[:, 1].min())
    assert 0.04 < belly < 0.05, "the lowest point of the fuselage rests on the ground"
    side_view(ax, (0.30, y + belly * s), s, gear=None, prop_stopped=True)
    ground(ax, 0.08, 2.62, y)
    save_figure(fig, "p42-gear-none")


def make_all():
    wing_positions()
    fuselage_layouts()
    tails()
    propellers()
    landing_gears()


def values():
    """The givens of the RFP that the RFP boxes of page 4.2 print."""
    for key in RFP_KEYS:
        record(TAG, key, str(RFP[key]))

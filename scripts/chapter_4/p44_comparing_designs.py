"""Figures and values of 4.4 Comparing designs (notes/chapter-4/comparing-designs.md).

The aspect ratio of the invented survey aircraft is changed twice: alone, and together with
the mass of the wing spar that follows from it. The takeoff mass comes from the sizing of
Chapter 3 (chapter_3/example.py) at the wing loading of the design point of page 2.3; the
power loading of the design point moves with the corner of the constraint diagram of Chapter 2.
The spar of the present design is the tube of page 8.2, and its mass follows page 5.1:
m ~ n W b^2 / (sigma h) with h ~ S/b, so at a fixed wing loading m ~ AR^1.5 W^1.5. The tail,
the fuselage and every other part of the empty weight stay a fixed share of the takeoff weight.
Every number is invented for these notes; none is a given of the course RFP or a value of an
aircraft designed for it.
"""
import json
from functools import lru_cache

from chapter_4.style import *
from chapter_2.example import EX, corner
from chapter_3.example import SIZ, battery_fraction, takeoff_weight

TAG = "p44"
_C8 = json.loads((SCRIPTS / "chapter_8" / "values.json").read_text(encoding="utf-8"))
AR0 = EX["AR"]
SPAR_KG = 0.0647                     # kg, the spar of the present design (page 8.2); checked in values()
TABLE = (5.0, AR0, 8.0, 10.0)        # the aspect ratios of the table
NEW = 8.0                            # the change of the effects table
CORNER0 = corner(EX)[1]
TAPER, NU = 0.60, 1.46e-5            # the taper ratio and the viscosity of page 5.1
PACKED = 1.5                         # m, longest packed part (page 1.2)


@lru_cache(None)
def size(ar, spar=SPAR_KG, we=SIZ["WeW0"], follow=True):
    """The aircraft sized at aspect ratio ar. follow=False keeps the empty weight fraction;
    follow=True takes the spar out of it and scales it with the span and the weight."""
    x, s0 = dict(EX, AR=ar), dict(SIZ, WeW0=we)
    s = dict(s0, WP=SIZ["WP"] * corner(x)[1] / CORNER0)
    W0, g = takeoff_weight(s0, EX), EX["g"]
    f0, fb, W = spar * g / W0, battery_fraction(s, x), takeoff_weight(s, x)
    sp = f0 * W
    if follow:
        for _ in range(400):
            sp = f0 * W0 * (ar / AR0) ** 1.5 * (W / W0) ** 1.5
            new = (we - f0) * W + sp + fb * W + SIZ["payload_kg"] * g
            if abs(new - W) < 1e-10:
                break
            W = 0.5 * (W + new)
        assert abs(new - W) < 1e-6, "the weight converges"
    S = W / SIZ["WS"]
    b = math.sqrt(ar * S)
    cr = 2.0 * S / (b * (1.0 + TAPER))
    mac = 2.0 / 3.0 * cr * (1.0 + TAPER + TAPER ** 2) / (1.0 + TAPER)
    return dict(m=W / g, spar=sp / g, mB=fb * W / g, S=S, b=b, cr=cr, mac=mac, Re=EX["V_s"] * mac / NU, set=corner(x)[2])


def best(spar=SPAR_KG, we=SIZ["WeW0"]):
    """The aspect ratio of the lightest aircraft, with the spar that follows (4.1 to 11: below 4.1
    the climb speed of Chapter 2 would change)."""
    a = np.arange(4.1, 11.0001, 0.01)
    m = [size(round(float(v), 4), spar, we)["m"] for v in a]
    i = int(np.argmin(m))
    assert 0 < i < len(a) - 1, "the minimum is inside the range"
    return float(a[i])


def aspect_ratio():
    """Takeoff mass against aspect ratio: the aspect ratio alone, and the whole change."""
    fig, ax = data_axes(6.5, 4.2)
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.13, top=0.97)
    a = np.linspace(4.5, 10.0, 111)
    alone = np.array([size(round(float(v), 4), follow=False)["m"] for v in a])
    whole = np.array([size(round(float(v), 4))["m"] for v in a])
    ax.set_xlim(4.4, 10.2); ax.set_ylim(3.3, 4.0)
    ax.set_xticks([5, 6, 7, 8, 9, 10]); ax.set_yticks([3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0])
    ax.set_xlabel("Aspect ratio, AR")
    ax.set_ylabel("Takeoff mass, kg")
    ax.plot(a, alone, zorder=4, **line_kw(1))
    ax.plot(a, whole, zorder=5, **line_kw(0))
    m0 = size(AR0)["m"]
    ax.plot([AR0], [m0], "o", ms=8, color=INK, zorder=8)
    text(ax, (AR0, m0), "present design", direction=90, dist=22, fs=FS_SMALL)
    text(ax, (9.0, float(np.interp(9.0, a, whole))), "aspect ratio and the\nspar that follows", direction=120, dist=12,
         fs=FS_SMALL, color=text_color(0), ha="right", va="bottom")
    text(ax, (9.0, float(np.interp(9.0, a, alone))), "aspect ratio alone", direction=-120, dist=11, fs=FS_SMALL,
         color=text_color(1), ha="right", va="top")
    assert all(np.diff(alone) < 0.0), "alone, a higher aspect ratio always looks lighter"
    assert whole[0] > whole.min() < whole[-1], "with the spar, the takeoff mass has a minimum"
    close_to(float(np.interp(AR0, a, alone)), m0, 0.001, "the two curves meet at the present design")
    save_figure(fig, "p44-aspect-ratio")


def make_all():
    aspect_ratio()


def values():
    """The numbers page 4.4 prints."""
    tube = _C8["wing-and-tail"]
    assert any(v == "64.7" for v in tube.values()), "the spar of the present design is the tube of page 8.2"
    base = size(AR0)
    close_to(base["m"], 3.594, 0.0015, "the present design is the aircraft of page 3.3")
    assert all(size(a)["set"] == "takeoff" for a in TABLE), "takeoff sets the power at every aspect ratio of the table"
    for a in TABLE:
        k = fmt_dec(a, 1)
        al, wh = size(a, follow=False), size(a)
        record(TAG, f"b-{k}", fmt_dec(wh["b"], 2))
        record(TAG, f"spar-{k}", fmt_dec(1000.0 * wh["spar"], 0))
        record(TAG, f"mB-{k}", fmt_dec(wh["mB"], 2))
        record(TAG, f"alone-{k}", fmt_dec(al["m"], 2))
        record(TAG, f"whole-{k}", fmt_dec(wh["m"], 2))
    assert fmt_dec(base["m"], 2) == "3.59"
    n = size(NEW)
    record(TAG, "alone-gain", fmt_dec(1000.0 * (size(AR0, follow=False)["m"] - size(NEW, follow=False)["m"]), 0))
    record(TAG, "whole-loss", fmt_dec(1000.0 * (n["m"] - base["m"]), 0))
    record(TAG, "spar-gain", fmt_dec(1000.0 * (n["spar"] - base["spar"]), 0))
    record(TAG, "batt-gain", fmt_dec(1000.0 * (base["mB"] - n["mB"]), 0))
    record(TAG, "Re-0", fmt_dec(1000.0 * round(base["Re"] / 1000.0), 0))
    record(TAG, "Re-1", fmt_dec(1000.0 * round(n["Re"] / 1000.0), 0))
    record(TAG, "h-pct", fmt_dec(100.0 * (1.0 - n["cr"] / base["cr"]), 0))
    record(TAG, "ki-pct", fmt_dec(100.0 * (1.0 - AR0 / NEW), 0))
    record(TAG, "roll-pct", fmt_dec(100.0 * (1.0 - base["b"] / n["b"]), 0))
    record(TAG, "packed", fmt_dec(PACKED, 1))
    assert base["b"] < PACKED < n["b"], "the wing of the new design no longer packs in one piece"
    # the flat range: aspect ratios within 1% of the lightest aircraft
    a = np.arange(4.1, 11.0001, 0.05)
    m = np.array([size(round(float(v), 4))["m"] for v in a])
    inside = a[m <= 1.01 * m.min()]
    record(TAG, "flat-lo", fmt_dec(math.ceil(inside[0] * 10) / 10, 1))
    record(TAG, "flat-hi", fmt_dec(math.floor(inside[-1] * 10) / 10, 1))
    # what an uncertain input does to the masses and to the best aspect ratio
    record(TAG, "best", fmt_dec(best(), 1))
    for k, we in (("lo", SIZ["WeW0_lo"]), ("hi", SIZ["WeW0_hi"])):
        record(TAG, f"we-{k}", fmt_dec(we, 2))
        record(TAG, f"best-we-{k}", fmt_dec(best(we=we), 1))
        record(TAG, f"m-we-{k}", fmt_dec(size(AR0, we=we)["m"], 2))
    record(TAG, "best-spar-half", fmt_dec(best(spar=0.5 * SPAR_KG), 1))
    record(TAG, "best-spar-twice", fmt_dec(best(spar=2.0 * SPAR_KG), 1))

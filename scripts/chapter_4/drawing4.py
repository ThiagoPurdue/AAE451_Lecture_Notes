"""Small fixed-wing aircraft as line art, for the configuration figures of Chapter 4.

Generic layouts of a small electric aircraft in three kinds of view: plan (from above), side
and front. They are not real aircraft and not designs for any request for proposal; they
show where the wing, the fuselage, the tail, the propeller and the landing gear are in each
option. All lengths are in units of the wingspan. Plan and side views have the nose to the
left. The wing and tail sections of the side views are NACA four-digit outlines from their
equation.

    plan_view(ax, origin, s, body=, tail=, prop=)        origin: the nose, on the centerline
    side_view(ax, origin, s, body=, wing=, tail=, prop=, gear=)   origin: the nose, on the thrust line
    front_view(ax, origin, s, wing=)                      origin: the center of the fuselage
    tail_rear(ax, origin, s, kind=)                       origin: the end of the fuselage or booms

The tail kind "plain" is one fin with the horizontal tail at its base.
"""
import math

import numpy as np
from matplotlib.patches import Polygon

from figkit import INK, opaque
from diagrams import LW_DETAIL, LW_OUTLINE, PART_FILL
from chapter_2.drawing2 import naca4

LW = LW_OUTLINE * 0.7            # the outline of every part, as in the aircraft of Chapter 2
LENGTH = 0.70                    # fuselage or boom end, from the nose
R_PROP = 0.085                   # propeller radius
WING = dict(x=0.17, cr=0.17, ct=0.11, half=0.5)
HTAIL = dict(x=0.605, cr=0.085, ct=0.060, half=0.17)
VTAIL = dict(x=0.605, cr=0.090, ct=0.060, half=0.13)        # the two panels, seen from above
BOOM_Y = 0.11                    # twin booms: distance from the centerline
WHEEL_R, WHEEL_Z = 0.021, -0.115
GROUND_Z = WHEEL_Z - WHEEL_R
CG = (WING["x"] + 0.25 * WING["cr"], 0.0)                    # center of gravity: quarter chord of the wing root
TRICYCLE_X = (0.05, 0.25)        # nose wheel and main wheels, from the nose
TAILDRAGGER_X = (0.17, 0.682)    # main wheels and tail wheel
TAIL_WHEEL_R, TAIL_WHEEL_Z = 0.014, -0.016


class Art:
    """Adds parts to an axes, back to front. Model coordinates (u along the screen x, v up) are
    scaled by s and moved to `origin`; `pitch` (deg, nose-up for a nose-left side view) turns
    them about `pivot` first."""

    def __init__(self, ax, origin, s, pitch=0.0, pivot=(0.0, 0.0), zorder=3.0, lw=LW):
        self.ax, self.o, self.s, self.lw = ax, np.asarray(origin, float), float(s), lw
        self.th, self.pv, self.z, self.n = math.radians(pitch), np.asarray(pivot, float), zorder, 0

    def T(self, pts):
        d = np.atleast_2d(np.asarray(pts, float)) - self.pv
        c, s_ = math.cos(self.th), math.sin(self.th)
        r = np.column_stack([d[:, 0] * c + d[:, 1] * s_, -d[:, 0] * s_ + d[:, 1] * c]) + self.pv
        return r * self.s + self.o

    def poly(self, pts, fill=PART_FILL):
        self.n += 1
        pa = Polygon(self.T(pts), closed=True, fc=fill, ec=INK, lw=self.lw, joinstyle="round",
                     zorder=self.z + 0.01 * self.n)
        return self.ax.add_patch(opaque(pa))

    def line(self, p0, p1):
        self.n += 1
        q = self.T([p0, p1])
        return self.ax.plot(q[:, 0], q[:, 1], color=INK, lw=LW_DETAIL * 0.8, solid_capstyle="butt",
                            zorder=self.z + 0.01 * self.n, scalex=False, scaley=False)[0]

    def stroke(self, p0, p1):
        """A thin surface seen edge-on (a tail or a fin), as one line of the outline weight."""
        self.n += 1
        q = self.T([p0, p1])
        return self.ax.plot(q[:, 0], q[:, 1], color=INK, lw=self.lw * 1.15, solid_capstyle="butt",
                            zorder=self.z + 0.01 * self.n, scalex=False, scaley=False)[0]

    def hidden(self, pts):
        """The outline of a part that lies behind another part, dashed."""
        self.n += 1
        q = self.T(np.vstack([pts, pts[:1]]))
        return self.ax.plot(q[:, 0], q[:, 1], color=INK, lw=LW_DETAIL * 0.8, ls=(0, (2.5, 2.0)),
                            zorder=self.z + 0.01 * self.n, scalex=False, scaley=False)[0]

    def mark(self, pts):
        """A small solid part (the camera)."""
        return self.poly(pts, fill=INK)

    def cg(self, c=None, r=0.017):
        """The center-of-gravity symbol: a circle in four quarters, two of them black."""
        c = CG if c is None else c
        self.poly(ellipse(c, r, r, n=48))
        for t0 in (0.0, math.pi):
            t = np.linspace(t0, t0 + 0.5 * math.pi, 14)
            self.poly(np.vstack([[c], np.column_stack([c[0] + r * np.cos(t), c[1] + r * np.sin(t)])]), fill=INK)


# ===================================================================== outlines
def smooth(pts, per=8, corners=()):
    """A closed smooth curve through pts, `per` points per span. Each span is a cubic with end
    tangents along the chord of the two neighbors, scaled by the length of the span, so that a
    short span beside a long one does not overshoot. The points whose index is in `corners`
    stay sharp."""
    P = np.asarray(pts, float)
    n, out = len(P), []
    corners = {c % n for c in corners}

    def unit(v):
        return v / max(float(np.hypot(*v)), 1e-12)

    for i in range(n):
        j = (i + 1) % n
        p1, p2 = P[i], P[j]
        L = float(np.hypot(*(p2 - p1)))
        m1 = L * (unit(p2 - p1) if i in corners else unit(p2 - P[i - 1]))
        m2 = L * (unit(p2 - p1) if j in corners else unit(P[(j + 1) % n] - p1))
        for t in np.linspace(0.0, 1.0, per, endpoint=False):
            out.append((2 * t ** 3 - 3 * t ** 2 + 1) * p1 + (t ** 3 - 2 * t ** 2 + t) * m1
                       + (-2 * t ** 3 + 3 * t ** 2) * p2 + (t ** 3 - t ** 2) * m2)
    return np.array(out)


def mirror(upper):
    """Close a half outline given from the nose to the tail on one side of the centerline."""
    u = np.asarray(upper, float)
    low = u[::-1].copy()
    low[:, 1] *= -1.0
    keep = np.abs(low[:, 1]) > 1e-12
    return np.vstack([u, low[keep]])


def rect(x0, x1, y0, y1):
    return np.array([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], float)


def ellipse(c, a, b, n=40):
    t = np.linspace(0.0, 2 * math.pi, n, endpoint=False)
    return np.column_stack([c[0] + a * np.cos(t), c[1] + b * np.sin(t)])


def surface(x, cr, ct, half, sweep=None):
    """Plan outline of a tapered wing or tail: root leading edge at x on the centerline. The
    quarter-chord line is straight across unless `sweep` gives the tip leading edge offset."""
    dx = 0.25 * (cr - ct) if sweep is None else sweep
    return np.array([(x + dx, -half), (x, 0.0), (x + dx, half), (x + dx + ct, half), (x + cr, 0.0),
                     (x + dx + ct, -half)], float)


def hinge(art, x, cr, ct, half, y0, y1, at, sweep=None):
    """The hinge line and the two end cuts of a control surface between y0 and y1 on both sides."""
    dx = 0.25 * (cr - ct) if sweep is None else sweep

    def le(y):
        return x + dx * abs(y) / half

    def ch(y):
        return cr - (cr - ct) * abs(y) / half

    for sg in (-1.0, 1.0):
        a, b = sg * y0, sg * y1
        art.line((le(a) + at * ch(a), a), (le(b) + at * ch(b), b))
        for y in (a, b):
            art.line((le(y) + at * ch(y), y), (le(y) + ch(y), y))


FUSE_PLAN = [(0.0, 0.0), (0.02, 0.020), (0.08, 0.038), (0.20, 0.045), (0.35, 0.038), (0.55, 0.020),
             (0.66, 0.010), (LENGTH, 0.006)]
POD_PLAN = [(0.0, 0.0), (0.02, 0.022), (0.08, 0.042), (0.18, 0.050), (0.28, 0.045), (0.35, 0.030), (0.385, 0.018)]
POD_END = 0.385                  # the flat aft face of the pod
FUSE_SIDE = [(0.0, 0.0), (0.021, 0.0245), (0.084, 0.042), (0.21, 0.0525), (0.35, 0.049), (0.525, 0.028),
             (0.679, 0.0175), (LENGTH, 0.014), (LENGTH, 0.0), (0.525, -0.014), (0.35, -0.0385),
             (0.21, -0.0455), (0.084, -0.0385), (0.021, -0.021)]
POD_SIDE = [(0.0, 0.0), (0.021, 0.025), (0.084, 0.043), (0.20, 0.052), (0.33, 0.050), (0.385, 0.030),
            (0.385, -0.012), (0.30, -0.040), (0.20, -0.047), (0.084, -0.039), (0.021, -0.021)]
FUSE_SIDE_CORNERS, POD_SIDE_CORNERS = (7, 8), (5, 6)
BOOM_SIDE = (-0.036, -0.022)     # the single boom leaves the bottom of the pod
# pusher propellers: station, height of the thrust line, radius
PUSH_POD = dict(x=0.412, z=0.105, r=0.070)       # on a mount above the single boom
PUSH_TWIN = dict(x=0.409, z=0.010, r=0.080)      # behind the pod, between two booms
PUSH_WING = dict(x=0.347, z=0.000, r=0.060)      # behind the center body of the flying wing
PYLON = dict(x=0.153, z=0.165, r=0.075)          # ahead of the wing, on a pylon above it
HALF = 0.004                                     # half thickness of a propeller seen edge-on


def _blunt(half):
    """Closed plan outline from a half outline that ends in a flat face: both end points stay sharp."""
    pts = mirror(half)
    k = len(half) - 1
    return smooth(pts, corners=(k, k + 1))


def fuse_side():
    return smooth(FUSE_SIDE, per=6, corners=FUSE_SIDE_CORNERS)


def pod_side():
    return smooth(POD_SIDE, per=6, corners=POD_SIDE_CORNERS)


def _tractor(a, r=R_PROP, stopped=False):
    """A propeller on the nose with its spinner (plan or side view: the same outline)."""
    a.poly(rect(0.0, 2 * HALF, -(0.010 if stopped else r), 0.010 if stopped else r))
    a.poly([(0.0, 0.013), (-0.012, 0.009), (-0.022, 0.0), (-0.012, -0.009), (0.0, -0.013)])


def check_geometry():
    """The checks a reader would make by eye: nothing overshoots, every propeller is clear of the
    airframe, and each landing gear carries the aircraft the way its card says."""
    for name, o, end in (("fuselage", fuse_side(), LENGTH), ("pod", pod_side(), POD_END),
                         ("fuselage from above", _blunt(FUSE_PLAN), LENGTH), ("pod from above", _blunt(POD_PLAN), POD_END)):
        assert o[:, 0].max() <= end + 1e-9 and o[:, 0].min() >= -1e-9, name + " outline overshoots its end"
    clear = 0.018                                                   # the least gap we draw, in spans
    p = PUSH_POD                                                    # above the boom, behind the pod and the wing
    assert p["x"] - HALF - POD_END >= clear and p["z"] - p["r"] - BOOM_SIDE[1] >= clear
    assert p["z"] - p["r"] >= POD_SIDE[5][1] and p["x"] - HALF > WING["x"] + WING["cr"]
    p = PUSH_TWIN                                                   # between the booms, ahead of the tail
    assert BOOM_Y - 0.007 - p["r"] >= clear and p["z"] - p["r"] > GROUND_Z + clear and p["x"] + HALF < 0.60
    p, f = PUSH_WING, FLY                                           # behind the swept trailing edge
    te_at_tip = f["x"] + f["cr"] + (f["sweep"] + f["ct"] - f["cr"]) * p["r"] / f["half"]
    assert p["x"] - HALF - te_at_tip >= clear
    p = PYLON                                                       # ahead of the leading edge, above the pod
    assert p["x"] + HALF < WING["x"] and p["z"] - p["r"] - POD_SIDE[3][1] >= clear
    assert R_PROP < -GROUND_Z - clear, "the propeller on the nose clears the ground on level wheels"
    xn, xm = TRICYCLE_X                                             # tricycle: light nose wheel, mains just aft
    nose_share = (xm - CG[0]) / (xm - xn)
    behind = math.degrees(math.atan2(xm - CG[0], CG[1] - GROUND_Z))
    assert 0.08 <= nose_share <= 0.20 and 10.0 <= behind <= 20.0, (nose_share, behind)
    xm, xt = TAILDRAGGER_X                                          # tail-dragger: mains ahead of the center of gravity
    ahead = math.degrees(math.atan2(CG[0] - xm, CG[1] - GROUND_Z))
    assert 13 <= ahead <= 24 and xt > CG[0], ahead
    return dict(nose_share=nose_share, behind=behind, ahead=ahead)
WING_Z = {"high": 0.049, "mid": 0.004, "low": -0.036}
FLY = dict(x=0.0, cr=0.30, ct=0.13, half=0.5, sweep=0.25)   # flying wing, from above


def _prop(art, x, c=0.0, r=R_PROP):
    """A turning propeller seen edge-on, in a plan view (c: lateral position) or a side view (c: height)."""
    art.poly(rect(x - HALF, x + HALF, c - r, c + r))


# ===================================================================== plan view
def plan_view(ax, origin, s, body="single", tail="plain", prop="tractor", **kw):
    """The aircraft seen from above, nose to the left, wingspan s (data).
    body: "single", "pod-boom", "twin-boom" or "wing" (a flying wing).
    tail: "plain", "t", "v", "h" or None. prop: "tractor", "pusher", "twin", "pylon" or None.
    Returns dict(span, length) in data units and the Art."""
    a = Art(ax, origin, s, **kw)
    w = WING
    if body == "wing":
        f = FLY
        a.poly(surface(f["x"], f["cr"], f["ct"], f["half"], f["sweep"]))
        hinge(a, f["x"], f["cr"], f["ct"], f["half"], 0.12, 0.47, 0.78, f["sweep"])
        for sg in (-1.0, 1.0):                                         # winglets, seen edge-on
            a.stroke((f["sweep"] + 0.015, sg * 0.5), (f["sweep"] + f["ct"] + 0.02, sg * 0.5))
        if prop == "pusher":
            a.poly(rect(0.27, PUSH_WING["x"] - HALF, -0.012, 0.012))
            _prop(a, PUSH_WING["x"], r=PUSH_WING["r"])
        a.poly(smooth(mirror([(-0.03, 0.0), (-0.01, 0.022), (0.06, 0.042), (0.16, 0.042), (0.25, 0.022),
                              (0.285, 0.0)])))
        return dict(span=s, length=0.42 * s), a

    if body == "single":
        a.poly(_blunt(FUSE_PLAN))
    elif body == "pod-boom":
        a.poly(rect(0.30, LENGTH, -0.008, 0.008))
        a.poly(_blunt(POD_PLAN))
    elif body == "twin-boom":
        for sg in (-1.0, 1.0):
            a.poly(rect(w["x"] + 0.05, LENGTH, sg * BOOM_Y - 0.007, sg * BOOM_Y + 0.007))
        a.poly(_blunt(POD_PLAN))
    else:
        raise ValueError(body)
    if prop == "tractor":
        _tractor(a)

    if prop == "twin":                                                 # nacelles ahead of the wing
        for sg in (-1.0, 1.0):
            _prop(a, w["x"] - 0.066, sg * 0.17, r=0.07)
            a.poly(rect(w["x"] - 0.066 + HALF, w["x"] + 0.05, sg * 0.17 - 0.014, sg * 0.17 + 0.014))
    a.poly(surface(w["x"], w["cr"], w["ct"], w["half"]))
    hinge(a, w["x"], w["cr"], w["ct"], w["half"], 0.27, 0.47, 0.72)
    if prop == "pusher" and body == "pod-boom":                        # the motor sits on the pod, above the boom
        a.poly(rect(0.33, PUSH_POD["x"] - HALF, -0.012, 0.012))
        _prop(a, PUSH_POD["x"], r=PUSH_POD["r"])
    elif prop == "pusher":                                             # behind the pod, between the booms
        a.poly(rect(POD_END, PUSH_TWIN["x"] - HALF, -0.012, 0.012))
        _prop(a, PUSH_TWIN["x"], r=PUSH_TWIN["r"])
    elif prop == "pylon":                                              # a nacelle on a pylon above the wing
        _prop(a, PYLON["x"], r=PYLON["r"])
        a.poly(rect(PYLON["x"] + HALF, 0.30, -0.012, 0.012))

    if tail in ("plain", "t"):
        x = HTAIL["x"] + (0.025 if tail == "t" else 0.0)
        if tail == "plain":
            a.poly(surface(x, HTAIL["cr"], HTAIL["ct"], HTAIL["half"]))
            hinge(a, x, HTAIL["cr"], HTAIL["ct"], HTAIL["half"], 0.02, 0.165, 0.62)
            a.stroke((0.60, 0.0), (LENGTH, 0.0))                       # the fin, seen edge-on
        else:
            a.stroke((0.60, 0.0), (LENGTH, 0.0))
            a.poly(surface(x, HTAIL["cr"] * 0.9, HTAIL["ct"], HTAIL["half"]))
            hinge(a, x, HTAIL["cr"] * 0.9, HTAIL["ct"], HTAIL["half"], 0.02, 0.165, 0.62)
    elif tail == "v":
        v = VTAIL
        a.poly(surface(v["x"], v["cr"], v["ct"], v["half"]))
        hinge(a, v["x"], v["cr"], v["ct"], v["half"], 0.02, 0.125, 0.62)
    elif tail == "h":
        a.poly(rect(0.625, LENGTH, -BOOM_Y, BOOM_Y))
        a.line((0.675, -BOOM_Y + 0.008), (0.675, BOOM_Y - 0.008))
        for sg in (-1.0, 1.0):
            a.stroke((0.615, sg * BOOM_Y), (LENGTH, sg * BOOM_Y))
    return dict(span=s, length=LENGTH * s), a


# ===================================================================== side view
def _section(code, x, z, chord):
    return naca4(code) * chord + np.array([x, z])


def _gear(a, kind, body):
    """Struts first (behind the body); returns the wheels to draw last."""
    wheels = []
    if kind == "tricycle":
        for x in TRICYCLE_X:
            a.poly(rect(x - 0.004, x + 0.004, WHEEL_Z, -0.02))
            wheels.append(ellipse((x, WHEEL_Z), WHEEL_R, WHEEL_R))
    elif kind == "taildragger":
        xm, xt = TAILDRAGGER_X
        a.poly(rect(xm - 0.004, xm + 0.004, WHEEL_Z, -0.02))
        wheels.append(ellipse((xm, WHEEL_Z), WHEEL_R, WHEEL_R))
        a.poly(rect(xt - 0.003, xt + 0.003, TAIL_WHEEL_Z, 0.004))
        wheels.append(ellipse((xt, TAIL_WHEEL_Z), TAIL_WHEEL_R, TAIL_WHEEL_R, n=28))
    return wheels


def side_view(ax, origin, s, body="single", wing="high", tail="plain", prop="tractor", gear=None,
              prop_stopped=False, camera=None, cg=False, **kw):
    """The aircraft seen from its left side, nose to the left, for a wingspan s (data).
    body: "single", "pod-boom", "twin-boom" or "wing". wing: "high", "mid" or "low".
    tail: "plain", "t", "v", "h" or None. prop: "tractor", "pusher", "twin", "pylon" or None.
    gear: "tricycle", "taildragger" or None. prop_stopped: draw a tractor propeller as its hub only
    (a two-blade propeller stopped level). camera: "nose", "belly" or None. cg: draw the
    center-of-gravity symbol. Returns the Art."""
    a = Art(ax, origin, s, **kw)
    if body == "wing":
        a.poly(_section("0014", 0.0, 0.0, 0.30))                                    # the root section
        a.poly(smooth([(-0.03, 0.0), (-0.012, 0.020), (0.05, 0.036), (0.13, 0.034), (0.20, 0.018), (0.225, 0.004),
                       (0.20, -0.016), (0.13, -0.030), (0.05, -0.030), (-0.012, -0.016)]))
        if camera == "belly":
            a.mark(ellipse((0.10, -0.031), 0.013, 0.010, n=24))
        blade = rect(PUSH_WING["x"] - HALF, PUSH_WING["x"] + HALF, -PUSH_WING["r"], PUSH_WING["r"])
        if prop == "pusher":
            a.poly(rect(0.295, PUSH_WING["x"] - HALF, -0.010, 0.010))
            a.poly(blade)
        a.poly([(0.275, 0.004), (0.335, 0.080), (0.385, 0.080), (0.378, 0.004)])    # the near winglet
        a.poly(_section("0010", 0.25, 0.0, 0.13))                                   # the near tip section
        if prop == "pusher":
            a.hidden(blade)                                                         # the propeller behind them
        return a

    wheels = _gear(a, gear, body)
    zw = WING_Z[wing]
    if body == "single":
        if tail in ("plain", "t"):
            a.poly([(0.585, 0.02), (0.65, 0.165), (LENGTH, 0.165), (LENGTH, 0.014)])
            a.line((0.672, 0.165), (0.672, 0.017))
        a.poly(fuse_side())
        if tail == "v":
            a.poly([(0.60, 0.016), (0.655, 0.12), (LENGTH, 0.12), (LENGTH, 0.012)])
            a.line((0.672, 0.12), (0.672, 0.016))
        if tail == "plain":
            a.stroke((HTAIL["x"], 0.012), (HTAIL["x"] + HTAIL["cr"], 0.012))
        elif tail == "t":
            a.stroke((HTAIL["x"] + 0.03, 0.168), (HTAIL["x"] + 0.03 + HTAIL["cr"] * 0.9, 0.168))
    elif body == "pod-boom":
        z0, z1 = BOOM_SIDE
        if tail == "v":
            a.poly([(0.61, z1), (0.66, 0.10), (LENGTH, 0.10), (LENGTH, z1)])
            a.line((0.675, 0.10), (0.675, z1))
        elif tail in ("plain", "t"):
            a.poly([(0.60, z1), (0.655, 0.13), (LENGTH, 0.13), (LENGTH, z1)])
            a.line((0.675, 0.13), (0.675, z1))
        a.poly(rect(0.30, LENGTH, z0, z1))
        if tail == "plain":
            a.stroke((HTAIL["x"], z1 + 0.004), (HTAIL["x"] + HTAIL["cr"], z1 + 0.004))
        elif tail == "t":
            a.stroke((HTAIL["x"] + 0.03, 0.133), (HTAIL["x"] + 0.03 + HTAIL["cr"] * 0.9, 0.133))
        if prop == "pusher":                                           # the motor mount rises behind the wing
            q = PUSH_POD
            a.poly([(0.27, 0.045), (0.335, q["z"] + 0.014), (q["x"] - HALF, q["z"] + 0.014),
                    (q["x"] - HALF, q["z"] - 0.014), (0.385, q["z"] - 0.022), (0.36, 0.03)])
        elif prop == "pylon":
            a.poly([(0.215, 0.05), (0.205, 0.15), (0.27, 0.15), (0.285, 0.05)])
        a.poly(pod_side())
    elif body == "twin-boom":
        a.poly(pod_side())
        if prop == "pusher":
            q = PUSH_TWIN
            a.poly(rect(POD_END, q["x"] - HALF, q["z"] - 0.012, q["z"] + 0.012))
            _prop(a, q["x"], q["z"], q["r"])
        a.poly(rect(WING["x"] + 0.05, LENGTH, 0.030, 0.044))                         # the near boom
        a.poly([(0.60, 0.044), (0.65, 0.16), (LENGTH, 0.16), (LENGTH, 0.044)])
        a.line((0.675, 0.16), (0.675, 0.044))
        a.stroke((0.625, 0.050), (0.70, 0.050))                                      # the tail between the fins
    else:
        raise ValueError(body)

    if prop == "twin":                                                 # a nacelle on the wing, nose left clear
        a.poly(_section("2412", WING["x"], zw, WING["cr"]))
        a.poly(smooth([(WING["x"] - 0.06, zw - 0.004), (WING["x"] - 0.045, zw + 0.016), (WING["x"] + 0.04, zw + 0.014),
                       (WING["x"] + 0.10, zw - 0.002), (WING["x"] + 0.04, zw - 0.022), (WING["x"] - 0.045, zw - 0.022)]))
        _prop(a, WING["x"] - 0.066, zw - 0.004, 0.07)
    else:
        a.poly(_section("2412", WING["x"], zw, WING["cr"]))
    if prop == "pusher" and body == "pod-boom":
        _prop(a, PUSH_POD["x"], PUSH_POD["z"], PUSH_POD["r"])
    elif prop == "pylon":
        q = PYLON
        a.poly(smooth([(q["x"] + HALF, q["z"] + 0.012), (0.18, q["z"] + 0.017), (0.27, q["z"] + 0.015), (0.31, q["z"]),
                       (0.27, q["z"] - 0.015), (0.18, q["z"] - 0.017), (q["x"] + HALF, q["z"] - 0.012)], corners=(0, 6)))
        _prop(a, q["x"], q["z"], q["r"])
    for wv in wheels:
        a.poly(wv)
    if prop == "tractor":
        _tractor(a, stopped=prop_stopped)
    if camera == "nose":
        a.mark(ellipse((0.030, -0.022), 0.012, 0.012, n=24))
    elif camera == "belly":
        a.mark(ellipse((0.25, -0.046), 0.014, 0.011, n=24))
    if cg:
        a.cg()
    return a


# ===================================================================== front view
def front_view(ax, origin, s, wing="high", **kw):
    """The aircraft seen from the front, for a wingspan s (data): the fuselage, the wing in one of
    three positions, and the main landing gear (on the fuselage for a high or mid
    wing, on the wing for a low wing). Returns the Art."""
    a = Art(ax, origin, s, **kw)
    dihedral = {"high": 1.0, "mid": 2.0, "low": 5.0}[wing]
    zc = {"high": 0.052, "mid": 0.0, "low": -0.045}[wing]
    t, rise = 0.016, 0.5 * math.tan(math.radians(dihedral))
    wing_poly = [(-0.5, zc + rise), (0.0, zc), (0.5, zc + rise), (0.5, zc + rise + t * 0.6), (0.0, zc + t),
                 (-0.5, zc + rise + t * 0.6)]
    track = 0.15 if wing == "low" else 0.085
    legs = []
    for sg in (-1.0, 1.0):
        if wing == "low":
            top = zc + track / 0.5 * rise
            legs.append(rect(sg * track - 0.004, sg * track + 0.004, WHEEL_Z, top))
        else:
            legs.append(np.array([(sg * 0.025, -0.04), (sg * 0.04, -0.035), (sg * (track + 0.004), WHEEL_Z),
                                  (sg * (track - 0.006), WHEEL_Z)], float))
    body = ellipse((0.0, 0.0), 0.05, 0.055)
    order = {"high": legs + [body, wing_poly], "mid": [wing_poly] + legs + [body], "low": [body, wing_poly] + legs}[wing]
    for p in order:
        a.poly(p)
    for sg in (-1.0, 1.0):
        a.poly(rect(sg * track - 0.008, sg * track + 0.008, WHEEL_Z - WHEEL_R, WHEEL_Z + WHEEL_R))
    a.info = dict(z=zc, dihedral=dihedral, track=2 * track, tip_clearance=zc + rise - GROUND_Z)
    return a


# ===================================================================== the tail from behind
def tail_rear(ax, origin, s, kind="plain", **kw):
    """The tail seen from behind, for a wingspan s (data): the end of the fuselage (or of the two
    booms) and the tail surfaces. kind: "plain", "t", "v" or "h". Returns the Art."""
    a = Art(ax, origin, s, **kw)
    half, t = HTAIL["half"], 0.010
    if kind in ("plain", "t"):
        if kind == "plain":
            a.poly(rect(-half, half, 0.006, 0.006 + t))
        a.poly(rect(-0.005, 0.005, 0.0, 0.165))
        a.poly(ellipse((0.0, 0.0), 0.020, 0.020))
        if kind == "t":
            a.poly(rect(-half, half, 0.160, 0.160 + t))
    elif kind == "v":
        for sg in (-1.0, 1.0):
            g = math.radians(38.0)
            d, nrm = np.array([sg * math.cos(g), math.sin(g)]), np.array([-sg * math.sin(g), math.cos(g)])
            p0 = np.array([0.0, 0.004])
            a.poly([p0 - nrm * t / 2, p0 + d * 0.17 - nrm * t / 2, p0 + d * 0.17 + nrm * t / 2, p0 + nrm * t / 2])
        a.poly(ellipse((0.0, 0.0), 0.020, 0.020))
    elif kind == "h":
        a.poly(rect(-BOOM_Y, BOOM_Y, 0.004, 0.004 + t))
        for sg in (-1.0, 1.0):
            a.poly(rect(sg * BOOM_Y - 0.005, sg * BOOM_Y + 0.005, 0.0, 0.13))
            a.poly(ellipse((sg * BOOM_Y, 0.0), 0.011, 0.011, n=28))
    else:
        raise ValueError(kind)
    a.info = dict(half=BOOM_Y if kind == "h" else half, top=0.160 + t if kind == "t" else 0.165)
    return a


def taildragger_pitch():
    """Nose-up angle (deg) at which the tail-dragger rests on its main wheels and its tail wheel,
    and the point on the ground under the main wheel (model coordinates)."""
    xm, zm = TAILDRAGGER_X[0], WHEEL_Z - WHEEL_R
    xt, zt = TAILDRAGGER_X[1], TAIL_WHEEL_Z - TAIL_WHEEL_R
    return math.degrees(math.atan2(zt - zm, xt - xm)), (xm, zm)

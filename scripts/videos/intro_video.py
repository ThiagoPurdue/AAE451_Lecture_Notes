"""Fifteen-second opening animation of the AAE 451 Lecture Notes, on the About page (Manim Community 0.18).

"Design, Build, Fly": three equations of the notes write themselves, one at a time, and each turns into
the thing it sizes:
    W/S = 1/2 rho V_s^2 C_Lmax    -> a constraint diagram; the stall line moves into place   (page 2.2, "Stall speed")
    sigma_b = M / Z               -> the aircraft from ahead; the wing bends under its lift   (page 8.2, "Stresses in a round spar")
    t = E_usable / P_bat          -> an aircraft flying a lap while its battery drains        (page 9.1, "Endurance and range")
Each equation is written large, then shrinks to a caption while its drawing draws itself above it, in a
row at the top, under the words DESIGN, BUILD and FLY. The course title then sets below the row. No date
or semester is on screen, so the video can be used every year. There is no sound; the caption under the
video on notes/index.md is its full text description.

Build (never inside OneDrive: the media folder is outside the book):
    scripts/videos/render.sh ~/aae451_work/intro_video
A draft at a quarter of the pixels:
    cd scripts/videos
    PYTHONDONTWRITEBYTECODE=1 manim render -r 960,540 --fps 30 --media_dir <folder outside OneDrive> \
        -o draft intro_video.py CourseIntro

Design rules (those of the AAE251 course animation, which this one follows):
  - Every drawing is built in its final place at its final size. Nothing is scaled after it is drawn, so
    the line weights stay right (Manim does not scale stroke widths) and nothing crosses the equation.
  - Two line weights: 4 for the main lines, 2 for the secondary lines.
  - Gold, aged gold and gray on black; white only for the one thing the equation is about.
  - Every time is a whole number of frames at 30 fps and the times add to exactly 15 s (450 frames).
  - An equation never morphs into a drawing (the in-between frames are noise): it becomes the caption.
  - What moves obeys the equation on screen, and the script asserts it:
      the stall line sits at a wing loading proportional to V_s^2 while V_s rises at a steady rate;
      the bending moment and the bend of the wing are the integrals of an elliptic lift, growing with it;
      the battery drains at a constant rate (constant P_bat) while the aircraft flies at constant speed.
  - Nothing moves once the title is set; the last 2.7 seconds are the poster.

Manim 0.18 traps (found on the AAE251 animations):
  - A fill added to the scene before its FadeIn, or given a z index, stays invisible until the play ends.
  - A rate function must stay inside 0..1: a rounding error above 1 stops the render.
  - Manim counts the frames of an animation by rounding up and those of a wait by rounding down; rt()
    and still() below give whole frames.
"""
import numpy as np
from manim import (BLACK, BOLD, ORIGIN, UP, WHITE, AnimationGroup, Arrow, Circle, Create, DashedVMobject, Dot,
                   FadeIn, GrowFromCenter, LaggedStart, Line, MarkupText, MathTex, Polygon, Rectangle, RoundedRectangle,
                   ReplacementTransform, Scene, Text, Transform, UpdateFromAlphaFunc, VGroup, VMobject, Write,
                   config, rate_functions, smooth)

GOLD = "#CFB991"        # Purdue Boilermaker Gold
AGED = "#8E6F3E"        # Purdue Aged Gold
GRAY = "#9D9795"        # Purdue Railway Gray
config.background_color = BLACK
W_MAIN, W_SUB = 4.0, 2.0                                      # the two line weights

# ------------------------------------------------------------------ timing (seconds); the total is 15.0
FPS = 30
T_LEAD = 0.3                                                  # clean black before the first stroke
T_WRITE, T_HOLD, T_HAND = 0.8, 0.6, 0.8                       # each equation: written, held, handed to its drawing
T_SWEEP, T_POINT = 0.9, 0.3                                   # design: the stall line moves, then the design point
T_BEND = 1.0                                                  # build: the wing takes its lift
T_LAP = 2.0                                                   # fly: one lap
T_TITLE, T_STILL = 1.2, 2.7                                   # the title sets, then all is still
TOTAL = T_LEAD + 3 * (T_WRITE + T_HOLD + T_HAND) + T_SWEEP + T_POINT + T_BEND + T_LAP + T_TITLE + T_STILL
assert abs(TOTAL - 15.0) < 1e-9
for _t in (T_LEAD, T_WRITE, T_HOLD, T_HAND, T_SWEEP, T_POINT, T_BEND, T_LAP, T_TITLE, T_STILL):
    assert abs(_t * FPS - round(_t * FPS)) < 1e-9             # whole frames


def rt(seconds):
    """Run time of an animation that gives exactly seconds * FPS frames (Manim counts frames by rounding up)."""
    return round(seconds * FPS) / FPS - 1e-4


def still(seconds):
    """Length of a wait that gives exactly seconds * FPS frames (Manim counts the frames of a still by rounding down)."""
    return round(seconds * FPS) / FPS + 1e-4


def unit(v):
    """Clamp to 0..1 (a rounding error above 1 stops Manim)."""
    return float(min(max(v, 0.0), 1.0))


# ------------------------------------------------------------------ layout (the frame is 14.22 wide and 8 high)
SLOT_X = 4.1                                                  # the drawings sit at x = -4.1, 0 and 4.1
ICON_Y, CAP_Y = 1.85, 0.15                                    # row of drawings, row of small equations under it
BOX_W, BOX_H = 3.5, 2.6                                       # every drawing stays inside this box
WORD_Y = 3.50                                                 # DESIGN, BUILD, FLY above the drawings
STAGE_Y = -1.60                                               # where each equation is written
NUMBER_Y, RULE_Y, NAME_Y, SCHOOL_Y = -1.05, -1.78, -2.30, -3.02   # the title block
EQ_SCALE, CAP_SCALE = 1.6, 0.60
SCHOOL = "Purdue University  |  School of Aeronautics and Astronautics"


def path(points, color=GOLD, width=W_MAIN, close=False):
    m = VMobject(stroke_color=color, stroke_width=width)
    pts = [np.array([p[0], p[1], 0.0]) for p in points]
    if close:
        pts.append(pts[0])
    m.set_points_as_corners(pts)
    return m


def in_box(mobs, center, name):
    """Stop the render if a drawing leaves its box."""
    g = VGroup(*mobs)
    lo, hi = g.get_corner(np.array([-1, -1, 0])), g.get_corner(np.array([1, 1, 0]))
    assert lo[0] >= center[0] - BOX_W / 2 - 1e-6 and hi[0] <= center[0] + BOX_W / 2 + 1e-6, f"{name}: too wide"
    assert lo[1] >= center[1] - BOX_H / 2 - 1e-6 and hi[1] <= center[1] + BOX_H / 2 + 1e-6, f"{name}: too tall"


# ------------------------------------------------------------------ DESIGN: the constraint diagram (page 2.3)
AX_W, AX_H = 2.95, 1.90                                       # plot size; wing loading across, power loading up
ORIGIN_D = np.array([-1.35, -0.98, 0.0])                      # the corner of the axes, from the centre of the slot
U_STALL = 0.78                                                # where the stall line ends, as a share of the axis
V_START = 0.70                                                # the stall speed starts at this share of its final value


def constraint_curves():
    """Schematic shapes of page 2.2 in units of the axes (u across, v up), no values: the cruise line rises from
    the origin, the takeoff curve falls, the climb line is level and the turn curve has a hump."""
    return {
        "cruise": lambda u: 1.35 * u,
        "takeoff": lambda u: 0.12 + 0.30 / (u + 0.18),
        "climb": lambda u: 0.80 + 0.0 * u,
        "turn": lambda u: 1.0 / (0.337 / max(u, 1e-6) + 0.877 * u),
    }


def envelope(u):
    """Lowest of the four curves: the top edge of the design space."""
    return min(f(u) for f in constraint_curves().values())


def design_diagram(center):
    """Returns (axes, axis labels, curves, stall line maker, space maker, design point, u of the stall line)."""
    o = ORIGIN_D + center

    def xy(u, v):
        return o + np.array([u * AX_W, v * AX_H, 0.0])

    axes = VGroup(
        Arrow(o, xy(1.0, 0), buff=0, stroke_width=W_SUB, color=GRAY, tip_length=0.12, max_tip_length_to_length_ratio=1),
        Arrow(o, xy(0, 1.0), buff=0, stroke_width=W_SUB, color=GRAY, tip_length=0.12, max_tip_length_to_length_ratio=1))
    lab_x = MathTex(r"W/S", color=GRAY).scale(0.44).next_to(xy(1.0, 0), np.array([0, -1, 0]), buff=0.08)
    lab_x.align_to(xy(1.0, 0), np.array([1, 0, 0]))                # under the end of the wing-loading axis
    lab_y = MathTex(r"W/P", color=GRAY).scale(0.44).next_to(xy(0, 1.0), UP, buff=0.07)   # over the power-loading axis
    curves = VGroup()
    for name, f in constraint_curves().items():
        u = np.linspace(0.02, 0.96, 120)
        pts = [xy(a, f(a)) for a in u if f(a) <= 0.96]
        curves.add(path(pts, GOLD, W_SUB))

    def stall_line(u):
        return Line(xy(u, 0), xy(u, 0.96), stroke_color=WHITE, stroke_width=W_MAIN)

    def space(u):
        top = [xy(a, envelope(a)) for a in np.linspace(0.0, u, 80)]
        return Polygon(*top, xy(u, 0), xy(0, 0), stroke_width=0, fill_color=GOLD, fill_opacity=0.22)

    # The design point of page 2.3: where the stall line meets the takeoff curve, divided by 1.1 for margin.
    f_to = constraint_curves()["takeoff"]
    point_uv = (U_STALL / 1.1, f_to(U_STALL) / 1.1)
    assert point_uv[1] < envelope(point_uv[0]) and point_uv[0] < U_STALL     # inside the design space
    point = Dot(xy(*point_uv), radius=0.075, color=WHITE)
    return axes, VGroup(lab_x, lab_y), curves, stall_line, space, point, xy


# ------------------------------------------------------------------ BUILD: the wing as a cantilever (page 8.2)
# The aircraft seen from ahead: a high wing on the fuselage, the fin, the main gear. Each half wing is a cantilever
# from the side of the fuselage; its ribs show edge-on as short lines across the wing and the spar runs inside.
FUS_W, FUS_H, FUS_Y = 0.40, 0.46, -0.08                       # fuselage section: width, height, centre (from the slot centre)
HALF_SPAN = 1.60                                              # centre line to wing tip
T_ROOT, T_TIP = 0.14, 0.07                                    # thickness of the wing seen from ahead, root and tip
N_RIBS = 6                                                    # ribs on each half wing, the first at the root
TIP_DEFL = 0.24                                               # tip deflection at full load
LIFT_MAX = 0.56                                               # longest lift arrow (at the root)
N_ARROWS = 6                                                  # lift arrows on each half wing
M_BASE_Y, M_HEIGHT = -1.22, 0.46                              # bending moment diagram under the aircraft


def beam(n=400):
    """Elliptic lift on a cantilever of unit length: load w, shear V, moment M and deflection d at eta = y/s.
    V and M are integrated inboard from the free tip, d outboard from the clamped root (EI d'' = M)."""
    eta = np.linspace(0.0, 1.0, n)
    w = np.sqrt(np.clip(1 - eta ** 2, 0, None))

    def from_tip(f):
        seg = (f[1:] + f[:-1]) / 2 * np.diff(eta)
        return np.concatenate([np.cumsum(seg[::-1])[::-1], [0.0]])

    def from_root(f):
        seg = (f[1:] + f[:-1]) / 2 * np.diff(eta)
        return np.concatenate([[0.0], np.cumsum(seg)])

    V = from_tip(w)
    M = from_tip(V)
    d = from_root(from_root(M))
    assert abs(V[0] - np.pi / 4) < 1e-4                           # root shear = half-wing lift
    assert abs(M[0] - 1 / 3) < 1e-4                               # root moment = integral of w * eta = 1/3
    assert np.all(np.diff(M) <= 1e-12) and abs(M[-1]) < 1e-12     # largest at the root, zero at the tip
    assert np.all(np.diff(d) >= 0)                                # the wing bends up all the way to the tip
    return eta, w, M / M[0], d / d[-1]


def build_drawing(center):
    """Returns (aircraft parts that stay still, their fills, wing maker, lift maker, moment diagram maker, baseline).
    The makers take n, the share of the full lift, and return shapes with the same points for every n, so a
    Transform between two loads moves each point in a straight line: in between, the bend is exactly n times."""
    eta, w, m, d = beam()
    half = FUS_W / 2
    span = HALF_SPAN - half                                        # length of each cantilever
    y_top = center[1] + FUS_Y + FUS_H / 2                          # top of the fuselage: the wing sits on it
    y_mid0 = y_top + T_ROOT / 2                                    # chord line of the unloaded wing
    xs = np.unique(np.concatenate([np.linspace(-HALF_SPAN, -half, 41), np.linspace(-half, half, 9),
                                   np.linspace(half, HALF_SPAN, 41)]))

    def e_of(x):                                                   # share of the cantilever from the root, 0 over the fuselage
        return unit((abs(x) - half) / span)

    def t_of(x):
        return T_ROOT + (T_TIP - T_ROOT) * e_of(x)

    def mid(x, n):
        return y_mid0 + n * TIP_DEFL * np.interp(e_of(x), eta, d)

    def P(x, y):
        return np.array([center[0] + x, y, 0.0])

    def wing(n):
        cap = np.linspace(np.pi / 2, -np.pi / 2, 9)
        r = T_TIP / 2
        pts = [P(x, mid(x, n) + t_of(x) / 2) for x in xs]
        pts += [P(HALF_SPAN + r * np.cos(a), mid(HALF_SPAN, n) + r * np.sin(a)) for a in cap[1:-1]]
        pts += [P(x, mid(x, n) - t_of(x) / 2) for x in xs[::-1]]
        pts += [P(-HALF_SPAN - r * np.cos(a), mid(-HALF_SPAN, n) - r * np.sin(a)) for a in cap[1:-1]]
        outline = path(pts, GOLD, W_SUB, close=True)
        fill = Polygon(*pts, stroke_width=0, fill_color=GOLD, fill_opacity=0.20)
        ribs = VGroup()
        for k in range(N_RIBS):
            for side in (-1, 1):
                x = side * (half + k / N_RIBS * span)
                ribs.add(path([P(x, mid(x, n) - t_of(x) / 2), P(x, mid(x, n) + t_of(x) / 2)], GOLD, W_SUB))
        spar = path([P(x, mid(x, n)) for x in xs if abs(x) <= HALF_SPAN - 0.04], WHITE, W_MAIN)
        return outline, fill, ribs, spar

    def lift(n):
        """Elliptic lift on each half wing: arrows from the upper surface, joined at their heads by the load curve."""
        k, o = max(n, 0.02) * LIFT_MAX, unit(n / 0.15)
        g = VGroup()
        for side in (-1, 1):
            for i in range(N_ARROWS):
                x = side * (half + (i + 0.5) / N_ARROWS * span)
                base = P(x, mid(x, n) + t_of(x) / 2)
                g.add(Arrow(base, base + UP * k * np.interp(e_of(x), eta, w), buff=0, stroke_width=W_SUB, color=GRAY,
                            tip_length=0.10, max_tip_length_to_length_ratio=0.45,
                            max_stroke_width_to_length_ratio=40).set_opacity(o))
            xs_side = [x for x in xs if side * x >= half - 1e-9]
            curve = path([P(x, mid(x, n) + t_of(x) / 2 + k * np.interp(e_of(x), eta, w)) for x in xs_side], GRAY, W_SUB)
            g.add(curve.set_stroke(opacity=o))                     # stroke only: set_opacity would also fill the curve
        return g

    def moment(n):
        """Bending moment along the span: largest at the roots, carried across the fuselage, zero at the tips."""
        top = [P(x, M_BASE_Y + center[1] + n * M_HEIGHT * np.interp(e_of(x), eta, m)) for x in xs]
        edge = path(top, WHITE, W_SUB)
        fill = Polygon(*top, P(HALF_SPAN, M_BASE_Y + center[1]), P(-HALF_SPAN, M_BASE_Y + center[1]),
                       stroke_width=0, fill_color=GOLD, fill_opacity=0.22)
        return edge, fill

    baseline = path([P(-HALF_SPAN, M_BASE_Y + center[1]), P(HALF_SPAN, M_BASE_Y + center[1])], GRAY, W_SUB)
    fc = P(0.0, center[1] + FUS_Y)
    body = RoundedRectangle(width=FUS_W, height=FUS_H, corner_radius=0.12, stroke_color=GOLD, stroke_width=W_MAIN).move_to(fc)
    body_fill = RoundedRectangle(width=FUS_W, height=FUS_H, corner_radius=0.12, stroke_width=0,
                                 fill_color=GOLD, fill_opacity=0.20).move_to(fc)
    spinner = Circle(radius=0.06, stroke_color=GOLD, stroke_width=W_SUB).move_to(fc)
    y_wing_top = y_mid0 + T_ROOT / 2
    fin = path([P(-0.045, y_wing_top), P(-0.015, y_wing_top + 0.42), P(0.015, y_wing_top + 0.42), P(0.045, y_wing_top)],
               GOLD, W_SUB)
    y_bot = fc[1] - FUS_H / 2
    gear = VGroup()
    for side in (-1, 1):
        foot = P(side * 0.44, y_bot - 0.28)
        gear.add(path([P(side * 0.10, y_bot + 0.02), foot], GOLD, W_SUB))
        gear.add(RoundedRectangle(width=0.07, height=0.17, corner_radius=0.03, stroke_color=GOLD,
                                  stroke_width=W_SUB).move_to(foot + np.array([side * 0.035, -0.02, 0.0])))
    return VGroup(body, spinner, fin, *gear), body_fill, wing, lift, moment, baseline


# ------------------------------------------------------------------ FLY: a lap on the battery (page 9.1)
LAP_STRAIGHT, LAP_R = 1.66, 0.62                              # the course: two straights and two half circles
PLANE_SPAN = 0.56
BATT_W, BATT_H = 0.66, 0.30
BATT_LEFT = 0.55                                              # share of the usable energy left after the lap


def lap_points(center, n=240):
    """Points equally spaced along the course, counterclockwise from the middle of the lower straight.
    Returns (points, heading in radians at each point)."""
    L, r = LAP_STRAIGHT, LAP_R
    total = 2 * L + 2 * np.pi * r
    pts, head = [], []
    for s in np.linspace(0.0, total, n + 1):
        if s < L / 2:
            p, h = (s, -r), 0.0
        elif s < L / 2 + np.pi * r:
            a = (s - L / 2) / r
            p, h = (L / 2 + r * np.sin(a), -r * np.cos(a)), a
        elif s < 1.5 * L + np.pi * r:
            p, h = (L / 2 - (s - L / 2 - np.pi * r), r), np.pi
        elif s < 1.5 * L + 2 * np.pi * r:
            a = (s - 1.5 * L - np.pi * r) / r
            p, h = (-L / 2 - r * np.sin(a), r * np.cos(a)), np.pi + a
        else:
            p, h = (-L / 2 + (s - 1.5 * L - 2 * np.pi * r), -r), 2 * np.pi
        pts.append(np.array([p[0], p[1], 0.0]) + center)
        head.append(h)
    gaps = np.linalg.norm(np.diff(np.array(pts), axis=0), axis=1)
    assert gaps.max() - gaps.min() < 1e-3 * gaps.mean()           # equal steps: Create and the aircraft go at constant speed
    return pts, np.array(head)


def top_view_aircraft(span=PLANE_SPAN):
    """The site mark (notes/_static/logo.svg): a small propeller aircraft seen from above, nose along +x,
    centred on the wing. Coordinates are those of the 64-unit logo."""
    k = span / 52.8

    def to(pts):
        return [np.array([-(ly - 26.0) * k, -(lx - 32.0) * k, 0.0]) for lx, ly in pts]

    fus = [(32, 11), (34.2, 11.8), (35.3, 14), (35.6, 19), (34.4, 46), (33.4, 53), (30.6, 53), (29.6, 46),
           (28.4, 19), (28.7, 14), (29.8, 11.8)]
    wing = [(5.6, 24.3), (6.2, 22.8), (7.5, 22.4), (28, 20.6), (36, 20.6), (56.5, 22.4), (57.8, 22.8), (58.4, 24.3),
            (58.4, 27.6), (57.8, 29.0), (56.5, 29.5), (7.5, 29.5), (6.2, 29.0), (5.6, 27.6)]
    tail = [(20.8, 49.2), (21.3, 47.9), (22.4, 47.6), (30, 46.4), (34, 46.4), (41.6, 47.6), (42.7, 47.9), (43.2, 49.2),
            (43.2, 51.6), (42.7, 52.8), (41.6, 53.2), (22.4, 53.2), (21.3, 52.8), (20.8, 51.6)]
    prop = [(23, 9.6), (41, 9.6), (41, 12.2), (23, 12.2)]
    return VGroup(*[Polygon(*to(p), stroke_width=0, fill_color=GOLD, fill_opacity=1.0) for p in (fus, wing, tail, prop)])


def battery(center):
    """Returns (outline, terminal, energy bar maker)."""
    body = Rectangle(width=BATT_W, height=BATT_H, stroke_color=GOLD, stroke_width=W_SUB).move_to(center)
    nub = Rectangle(width=0.05, height=0.12, stroke_width=0, fill_color=GOLD, fill_opacity=1.0)
    nub.next_to(body, np.array([1, 0, 0]), buff=0)
    pad = 0.05
    inner_w, inner_h = BATT_W - 2 * pad, BATT_H - 2 * pad
    left = center[0] - inner_w / 2

    def bar(share):
        r = Rectangle(width=max(share, 1e-3) * inner_w, height=inner_h, stroke_width=0, fill_color=WHITE, fill_opacity=0.92)
        return r.move_to(np.array([left + max(share, 1e-3) * inner_w / 2, center[1], 0.0]))

    return body, nub, bar, inner_w, left


# ------------------------------------------------------------------ the scene
class CourseIntro(Scene):
    def equation(self, tex):
        """The large equation, written on the stage."""
        return MathTex(tex, color=WHITE).scale(EQ_SCALE).set_stroke(WHITE, 1.2).move_to([0, STAGE_Y, 0])

    def caption(self, tex, x):
        """The small equation under a drawing."""
        return MathTex(tex, color=GRAY).scale(CAP_SCALE).move_to([x, CAP_Y, 0])

    def word(self, text, x):
        """DESIGN, BUILD or FLY above a drawing."""
        w = MarkupText(f'<span letter_spacing="6000">{text}</span>', font="Arial", weight=BOLD, color=AGED)
        return w.scale_to_fit_height(0.19).move_to([x, WORD_Y, 0])

    def write(self, eq):
        self.play(Write(eq), run_time=rt(T_WRITE))
        self.wait(still(T_HOLD))

    def hand_off(self, eq, cap, lines, fills=()):
        """The equation shrinks to the caption of its drawing while the drawing draws itself.
        The fills come first in the group, so they are added to the scene first and sit below the lines.
        Do not add a fill to the scene before this and do not give it a z index (see the traps above)."""
        self.play(AnimationGroup(
            ReplacementTransform(eq, cap, rate_func=rate_functions.ease_in_out_cubic),
            AnimationGroup(*[FadeIn(m) for m in fills], LaggedStart(*[Create(m) for m in lines], lag_ratio=0.15)),
            lag_ratio=0.25), run_time=rt(T_HAND))

    def construct(self):
        tex = (r"\frac{W}{S} = \tfrac{1}{2}\,\rho\,V_s^2\,C_{L_\text{max}}",     # page 2.2, Stall speed
               r"\sigma_b = \frac{M}{Z}",                                       # page 8.2, Stresses in a round spar
               r"t = \frac{E_\text{usable}}{P_\text{bat}}")                     # page 9.1, Endurance and range
        xs = (-SLOT_X, 0.0, SLOT_X)
        centers = [np.array([x, ICON_Y, 0.0]) for x in xs]
        ease_out = rate_functions.ease_out_cubic
        self.wait(still(T_LEAD))

        # ---- DESIGN: stall speed -> constraint diagram; the stall line moves out as V_s^2
        axes, labels, curves, stall_line, space, point, xy = design_diagram(centers[0])
        u0 = U_STALL * V_START ** 2
        line, region = stall_line(u0), space(u0)
        in_box([axes, labels, curves, stall_line(U_STALL), space(U_STALL), point], centers[0], "design")
        eq, cap = self.equation(tex[0]), self.caption(tex[0], xs[0])
        self.write(eq)
        self.hand_off(eq, cap, [*axes, *curves, line], [region, labels, self.word("DESIGN", xs[0])])

        def stall_u(alpha):                                        # V_s eases up to its final value; W/S follows V_s^2
            v = V_START + (1 - V_START) * smooth(unit(alpha))
            return U_STALL * v ** 2

        def move_line(m, alpha):
            u = stall_u(alpha)
            m.become(stall_line(u))
            assert abs((m.get_start()[0] - xy(0, 0)[0]) / AX_W - u) < 1e-9
        self.play(UpdateFromAlphaFunc(line, move_line, rate_func=rate_functions.linear),
                  UpdateFromAlphaFunc(region, lambda m, a: m.become(space(stall_u(a))), rate_func=rate_functions.linear),
                  run_time=rt(T_SWEEP))
        assert abs(stall_u(1.0) - U_STALL) < 1e-12
        self.play(GrowFromCenter(point, rate_func=ease_out), run_time=rt(T_POINT))

        # ---- BUILD: bending stress -> the wing as a cantilever; lift, bend and moment grow together
        still_parts, body_fill, wing_of, lift_of, moment, baseline = build_drawing(centers[1])
        outline, wfill, ribs, spar = wing_of(0.0)
        edge, fill = moment(0.0)
        lift = lift_of(0.0)
        in_box([still_parts, *wing_of(1.0), lift_of(1.0), *moment(1.0), baseline], centers[1], "build")
        eq, cap = self.equation(tex[1]), self.caption(tex[1], xs[1])
        self.write(eq)
        self.hand_off(eq, cap, [*still_parts, outline, *ribs, spar, baseline],
                      [body_fill, wfill, fill, edge, self.word("BUILD", xs[1])])
        self.add(lift)
        spar0 = spar.copy()
        outline1, wfill1, ribs1, spar1 = wing_of(1.0)
        # Transform moves every point in a straight line, so the shape in between is exactly n times the full one.
        self.play(*[Transform(a, b) for a, b in zip([outline, wfill, *ribs, spar, edge, fill],
                                                    [outline1, wfill1, *ribs1, spar1, *moment(1.0)])],
                  UpdateFromAlphaFunc(lift, lambda g, a: g.become(lift_of(unit(a)))),   # a is already eased by smooth
                  run_time=rt(T_BEND), rate_func=smooth)
        rise_r, rise_l = spar.get_end() - spar0.get_end(), spar.get_start() - spar0.get_start()
        assert abs(rise_r[1] - rise_l[1]) < 1e-9 and abs(rise_r[0]) < 1e-9                    # both halves bend alike, straight up
        eta, _, _, d = beam()
        e_end = (spar0.get_end()[0] - centers[1][0] - FUS_W / 2) / (HALF_SPAN - FUS_W / 2)
        assert abs(rise_r[1] - TIP_DEFL * np.interp(e_end, eta, d)) < 1e-9                    # the bend of the beam solution
        top = edge.get_all_points()[:, 1].max()
        assert abs(top - (centers[1][1] + M_BASE_Y + M_HEIGHT)) < 1e-6                         # largest moment: across the fuselage

        # ---- FLY: endurance -> one lap; constant speed, constant battery power
        pts, head = lap_points(centers[2])
        course = DashedVMobject(path(pts, GRAY, W_SUB), num_dashes=46, dashed_ratio=0.5)
        trail = path(pts, GOLD, W_MAIN)
        pylons = VGroup(*[Circle(radius=0.06, stroke_color=GRAY, stroke_width=W_SUB).move_to(centers[2] + np.array([s * LAP_STRAIGHT / 2, 0, 0]))
                          for s in (-1, 1)])
        body, nub, bar, inner_w, left = battery(centers[2])
        energy = bar(1.0)
        plane0 = top_view_aircraft()

        def place(alpha):
            k = unit(alpha) * (len(pts) - 1)
            i = min(int(k), len(pts) - 2)
            f = k - i
            p = pts[i] * (1 - f) + pts[i + 1] * f
            h = head[i] * (1 - f) + head[i + 1] * f
            return plane0.copy().rotate(h, about_point=ORIGIN).shift(p)

        plane = place(0.0)
        in_box([course, pylons, body, nub] + [place(a) for a in np.linspace(0, 1, 41)], centers[2], "fly")
        eq, cap = self.equation(tex[2]), self.caption(tex[2], xs[2])
        self.write(eq)
        self.hand_off(eq, cap, [course, pylons, body], [energy, nub, plane, self.word("FLY", xs[2])])
        self.add_foreground_mobjects(plane)                        # the aircraft flies over its own track

        def drain(m, alpha):                                       # E falls at the constant rate P_bat
            share = 1 - (1 - BATT_LEFT) * unit(alpha)
            m.become(bar(share))
            assert abs((m.get_right()[0] - left) / inner_w - share) < 1e-6
        self.play(Create(trail, rate_func=rate_functions.linear),
                  UpdateFromAlphaFunc(plane, lambda m, a: m.become(place(a)), rate_func=rate_functions.linear),
                  UpdateFromAlphaFunc(energy, drain, rate_func=rate_functions.linear),
                  run_time=rt(T_LAP))

        # ---- the course title
        number = MarkupText('<span letter_spacing="1800">AAE 451</span>', font="Arial", weight=BOLD, color=WHITE)
        number.scale_to_fit_height(0.72).move_to([0, NUMBER_Y, 0])
        rule = Line(np.array([-0.7, RULE_Y, 0]), np.array([0.7, RULE_Y, 0]), stroke_color=GOLD, stroke_width=W_SUB)
        ref = Text("Introduction to Aerospace Design", font="Arial")       # same type size as the AAE251 animation
        name = Text("Design, Build, Fly", font="Arial", color=GOLD).scale(7.6 / ref.width)
        name.move_to([0, NAME_Y, 0])
        school = Text(SCHOOL, font="Arial", color=GRAY).scale_to_fit_width(6.2).move_to([0, SCHOOL_Y, 0])
        self.play(LaggedStart(FadeIn(number, shift=UP * 0.15, rate_func=ease_out), GrowFromCenter(rule, rate_func=ease_out),
                              FadeIn(name, shift=UP * 0.10, rate_func=ease_out),
                              FadeIn(school, rate_func=ease_out), lag_ratio=0.30), run_time=rt(T_TITLE))

        # ---- hold on the title: nothing moves
        self.wait(still(T_STILL))

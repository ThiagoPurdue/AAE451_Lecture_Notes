"""Figures and values of 7.1 The avionics and where they go
(notes/chapter-7/avionics-and-placement.md).

Five figures: the control chain (a block diagram), the layout of the example from the side,
to scale, the zones of the placement rules from above, to scale (the two views share one scale,
one left margin and one position axis), the check of one pair of boxes, to scale, and the loads
on a servo mount (a schematic). The numbers are the register
of the example, its placement checks and its mounts, all from chapter_7/example.py.
"""
import math
import os

import numpy as np
from matplotlib.patches import Circle, PathPatch, Polygon, Rectangle
from matplotlib.path import Path as MPath

from chapter_7.style import *
from chapter_7 import example as X
from chapter_7.example import PROP, NAMES, LIMITS, MOUNT, MOUNTS, item, gap, gaps
from chapter_7.drawing7 import side, top_outline, ruler, servo, draw_box, box_rect, wing_root_side, FIN_STUB, XLIM, W_VIEW
from chapter_5.example import GEO, N as N5, chord, num
from chapter_2.drawing2 import cg_mark

TAG = "p71"
NO = {name: i + 1 for i, name in enumerate(NAMES)}          # the number of an item in the register
SUPPLY_WORD = {"battery": "battery supply", "controller": "controller rail", "servo": "servo rail", "none": "none"}
DISC_R = 9.5                                                 # pt, a disc that holds two digits
HOOK_LOOP_N = 20.0                                           # N, capacity of hook-and-loop tape alone (invented)


def _g(x):
    """A mass or a size as the manufacturer prints it: no decimal when it is a whole number."""
    return fmt_dec(x, 0) if abs(x - round(x)) < 1e-9 else fmt_dec(x, 1)


def _m(x, nd=3):
    """A coordinate in meters."""
    return "0" if abs(x) < 5e-7 else fmt_dec(x, nd, minus="−")


def _mm(x, nd=1):
    return fmt_dec(1000.0 * x, nd, minus="−")


def _printed():
    v = {}
    # ---- the register
    total = 0.0
    for name in NAMES:
        it, i = item(name), NO[name]
        v[f"m-{i}"] = _g(it["mass"])
        total += num(v[f"m-{i}"])
        for k, c in enumerate("LWH"):
            v[f"{c}-{i}"] = _g(it["size"][k])
        for k, c in enumerate("xyz"):
            v[f"{c}-{i}"] = _m(it["pos"][k])
    v["m-total"] = fmt_dec(total, 1)
    v["kg-total"] = X.C3["kg-total"]
    v["m-share"] = fmt_dec(100.0 * total / (1000.0 * num(v["kg-total"])), 1)
    v["n-items"] = str(len(NAMES))
    # ---- the geometry the rules use
    v["D"] = fmt_dec(PROP["D_prop"], 2)
    v["D-half"] = fmt_dec(PROP["D_prop"] / 2.0, 2)
    v["b-half"] = fmt_dec(N5("b") / 2.0, 3)
    v["d-f"] = fmt_dec(1000.0 * GEO["d_f"], 0)
    v["wall"] = fmt_dec(1000.0 * X.WALL, 0)
    v["xcg-fwd"], v["xcg-aft"] = fmt_dec(X.X_CG[0], 3), fmt_dec(X.X_CG[1], 3)
    v["camera-g"] = fmt_dec(X.CAMERA["mass"], 0)
    for k, c in enumerate("LWH"):
        v[f"camera-{c}"] = _g(X.CAMERA["size"][k])
    for k, c in enumerate("xyz"):
        v[f"camera-{c}"] = _m(X.CAMERA["pos"][k])
    for part, key in (("battery", "battery"), ("motor", "motor")):
        for k, c in enumerate("LWH"):
            v[f"{key}-{c}"] = _g(PROP[part]["size"][k])
        for k, c in enumerate("xyz"):
            v[f"{key}-{c}"] = _m(PROP[part]["pos"][k])
    for name, key in (("Wing spar", "spar"), ("Wing mount", "mount")):
        it = item(name)
        for k, c in enumerate("LWH"):
            v[f"{key}-{c}"] = _g(it["size"][k])
        for k, c in enumerate("xyz"):
            v[f"{key}-{c}"] = _m(it["pos"][k])
    # the structure and the wing of Chapter 5 in the datum
    v["l-f"] = fmt_dec(GEO["l_f"], 2)
    v["x-qc"] = fmt_dec(GEO["x_qc"], 3)
    v["z-wing"] = fmt_dec(GEO["z_wing"], 3)
    v["dihedral"] = fmt_dec(GEO["dihedral_deg"], 0)
    v["mac"] = fmt_dec(N5("mac"), 3)
    v["x-lemac"] = fmt_dec(X.X_LEMAC, 3)
    v["cg-fwd-pct"], v["cg-aft-pct"] = fmt_dec(100.0 * GEO["x_cg"][0], 0), fmt_dec(100.0 * GEO["x_cg"][1], 0)
    for e in ("fwd", "aft"):
        close_to(num(v["x-lemac"]) + num(v[f"cg-{e}-pct"]) / 100.0 * num(v["mac"]), num(v[f"xcg-{e}"]), 6e-4,
                 f"the {e} center of gravity in percent of the mean aerodynamic chord")
    # the allowances of the register (invented) and the cases they are added to
    v["allow-fc"], v["allow-pm"] = _g(X.ALLOW["Flight controller"]), _g(X.ALLOW["Power module"])
    v["case-small"], v["case-large"] = _g(X.SERVO_SMALL["case"][0]), _g(X.SERVO_LARGE["case"][0])
    v["case-fc"], v["case-pm"] = _g(X.P["Flight controller"]["size"][0]), _g(X.P["Power module"]["size"][0])
    for name, k in (("Flight controller", "fc"), ("Power module", "pm")):
        close_to(num(v[f"case-{k}"]) + 2.0 * num(v[f"allow-{k}"]), item(name)["size"][0], 1e-9,
                 f"the installed length of the {name} is its case plus the allowance at each end")
    # ---- the limits of the example
    for k in ("slipstream", "pitot_ahead", "pitot_tip", "fc_cg"):            # distances between positions, m
        v[f"lim-{k}"] = fmt_dec(LIMITS[k], 2)
    for k in ("hot", "radio"):                                                # clearances between boxes, mm
        v[f"lim-{k}"] = fmt_dec(1000.0 * LIMITS[k], 0)
    v["lim-clearance"] = fmt_dec(1000.0 * LIMITS["clearance"], 0)
    # ---- the placement checks: value against limit
    yp = item("Pitot probe")["pos"][1]
    v["y-pitot"] = fmt_dec(yp, 2)
    v["c1"] = fmt_dec(num(v["y-pitot"]) - num(v["D-half"]), 2)
    pit = item("Pitot probe")
    v["x-tip"] = fmt_dec(pit["pos"][0] - pit["size"][0] / 2000.0, 3)
    v["x-le"] = fmt_dec(X.x_le(yp), 3)
    v["c-pitot"] = fmt_dec(float(chord(yp)), 3)
    v["c2"] = fmt_dec((num(v["x-le"]) - num(v["x-tip"])) / num(v["c-pitot"]), 2)
    v["c2-m"] = fmt_dec(num(v["x-le"]) - num(v["x-tip"]), 3)
    v["c3"] = fmt_dec(num(v["b-half"]) - num(v["y-pitot"]), 3)
    gps = item("GPS unit")
    v["x-gps-front"] = fmt_dec(gps["pos"][0] - gps["size"][0] / 2000.0, 3)
    v["x-te"] = fmt_dec(X.X_TE_ROOT, 3)
    v["c4"] = fmt_dec(num(v["x-gps-front"]) - num(v["x-te"]), 3)
    hot_gps = min((gap(gps, item(h)), h) for h in X.HOT)
    hot_rx = min((gap(item("Receiver"), item(h)), h) for h in X.HOT)
    assert hot_gps[1] == hot_rx[1] == "Battery", "the battery is the nearest item on the battery supply"
    v["c5"], v["c6"] = _mm(hot_gps[0], 0), _mm(hot_rx[0], 0)                # clearances between boxes, mm
    spar = item("Wing spar")
    v["c7"], v["c8"] = _mm(gap(gps, spar), 0), _mm(gap(item("Receiver"), spar), 0)
    fc = item("Flight controller")
    v["c9"] = fmt_dec(num(v[f"x-{NO['Flight controller']}"]) - num(v["xcg-fwd"]), 3)       # from the farther end of the range
    v["c9-aft"] = fmt_dec(num(v[f"x-{NO['Flight controller']}"]) - num(v["xcg-aft"]), 3)
    assert num(v["c9"]) > num(v["c9-aft"]), "the forward center of gravity is the farther one from the flight controller"
    pairs = X.all_pairs()
    v["n-boxes"] = str(len(X.PARTS))
    v["n-pairs"] = str(len(pairs))
    assert pairs[0][1:] in (("Battery", "Camera"), ("Camera", "Battery")), "the tightest pair is the battery and the camera"
    v["c10"] = _mm(pairs[0][0])
    room = min((X.room_inside(n), n) for n in X.INSIDE_BOXES)
    assert room[1] == "Camera", "the camera is the box closest to the wall"
    v["c11"] = _mm(room[0])
    v["n-inside"] = str(len(X.INSIDE_BOXES))
    checks = [(num(v["c1"]), LIMITS["slipstream"], 1), (num(v["c2"]), LIMITS["pitot_ahead"], 1),
              (num(v["c3"]), LIMITS["pitot_tip"], 1), (num(v["c4"]), LIMITS["sky"], 1),
              (num(v["c5"]), 1000.0 * LIMITS["hot"], 1), (num(v["c6"]), 1000.0 * LIMITS["hot"], 1),
              (num(v["c7"]), 1000.0 * LIMITS["radio"], 1), (num(v["c8"]), 1000.0 * LIMITS["radio"], 1),
              (num(v["c9"]), LIMITS["fc_cg"], -1), (num(v["c10"]), 1000.0 * LIMITS["clearance"], 1),
              (num(v["c11"]), 1000.0 * LIMITS["clearance"], 1)]
    assert all((val - lim) * sense >= 0 for val, lim, sense in checks), "every placement check of the final layout passes"
    v["n-checks"] = str(len(checks))
    # ---- one pair, worked: the battery and the camera
    bat, cam = item("Battery"), item("Camera")
    for k, c in enumerate("xyz"):
        v[f"pair-d{c}"] = _g(round(1000.0 * abs(bat["pos"][k] - cam["pos"][k]), 6))          # all in mm
        v[f"pair-s{c}"] = _g((bat["size"][k] + cam["size"][k]) / 2.0)
        v[f"pair-g{c}"] = fmt_dec(num(v[f"pair-d{c}"]) - num(v[f"pair-s{c}"]), 1)
    close_to(max(num(v[f"pair-g{c}"]) for c in "xyz") / 1000.0, pairs[0][0], 1e-9, "the largest of the three gaps of the pair")
    assert v["pair-gx"] == v["c10"], "the worked gap is check 10"
    # ---- the first position of the flight controller
    first = dict(fc, pos=X.FC_FIRST)
    v["fc1-x"], v["fc1-z"] = _m(X.FC_FIRST[0]), _m(X.FC_FIRST[2])
    g_cam, g_mnt = gaps(first, cam), gaps(first, item("Wing mount"))
    assert max(g_cam) < 0 and max(g_mnt) > LIMITS["clearance"], "the first position passes the wing mount and meets the camera"
    for k, c in enumerate("xyz"):
        v[f"fc1-g{c}"] = _mm(g_cam[k])
    v["fc1-shared"] = _mm(-max(g_cam))
    v["fc1-mount"] = _mm(max(g_mnt))
    v["shelf"] = _mm(gap(cam, item("Wing mount")))
    v["fc-thick"] = _g(fc["size"][2])
    v["shelf-need"] = fmt_dec(num(v["fc-thick"]) + 2 * num(v["lim-clearance"]), 1)
    v["fc-cam"] = _mm(gap(fc, cam))
    v["fc-mount"] = _mm(gap(fc, item("Wing mount")))
    v["fc-cg-mid"] = fmt_dec(fc["pos"][0] - 0.5 * (X.X_CG[0] + X.X_CG[1]), 3)
    # ---- the mounts
    v["n"], v["FS"], v["g"] = fmt_dec(MOUNT["n"], 0), fmt_dec(MOUNT["FS"], 1), fmt_dec(X.G0, 2)
    v["hook-N"] = fmt_dec(HOOK_LOOP_N, 0)
    v["shear-cap"] = fmt_dec(MOUNT["shear"], 0)
    loads = {}
    for i, (name, how, cap) in enumerate(MOUNTS):
        it = item(name)
        m = it["mass"] / 1000.0
        v[f"mt-m-{i}"] = fmt_dec(m, 4 if it["mass"] < 100 and it["mass"] != round(it["mass"]) else 3)
        Fn = MOUNT["n"] * m * X.G0                                    # inertia, N (unrounded)
        v[f"mt-Fn-{i}"] = fmt_dec(Fn, 1)
        Fp = 0.0
        if "servo" in name:
            sv = X.SERVO_LARGE if name.startswith("Rudder") else X.SERVO_SMALL
            surf = "Rudder" if name.startswith("Rudder") else "Aileron"
            T = X.servo_torque(sv, X.RAIL["servo_V"])                 # N cm
            rs, h, a = X.SURFACES[surf]["r_s"] / 10.0, sv["h_mm"] / 10.0, sv["arm_mm"] / 10.0     # cm
            assert X.SURFACES[surf]["servo"] is sv
            v[f"mt-T-{i}"] = fmt_dec(T, 1)
            v[f"mt-rs-{i}"], v[f"mt-h-{i}"], v[f"mt-a-{i}"] = fmt_dec(rs, 1), fmt_dec(h, 1), fmt_dec(a, 1)
            Fpush = T / rs                                            # N, the pushrod force on the arm
            Fp = T * (1.0 + h / rs) / a                               # N, the pair on the two screws
            v[f"mt-Fpush-{i}"] = fmt_dec(Fpush, 1)
            # the shear on one screw, worked from the printed pushrod force
            v[f"mt-shear-{i}"] = fmt_dec(num(v[f"mt-Fpush-{i}"]) / 2.0, 2)
            v[f"mt-shear-F-{i}"] = fmt_dec(MOUNT["FS"] * num(v[f"mt-shear-{i}"]), 1)
            v[f"mt-shear-MS-{i}"] = fmt_dec(MOUNT["shear"] / num(v[f"mt-shear-F-{i}"]) - 1.0, 2)
            close_to(num(v[f"mt-shear-MS-{i}"]), MOUNT["shear"] / (MOUNT["FS"] * Fpush / 2.0) - 1.0, 0.0101,
                     "the worked shear margin agrees with the unrounded one")
            assert num(v[f"mt-shear-MS-{i}"]) > 0, "every servo mount carries its shear"
        v[f"mt-Fs-{i}"] = fmt_dec(Fp, 1) if Fp else "0"
        F = MOUNT["FS"] * (Fn + Fp)
        loads[i] = F
        # the table prints the loads with two decimals, so that its rows reproduce from what it prints
        v[f"tb-Fn-{i}"], v[f"tb-Fs-{i}"] = fmt_dec(Fn, 2), (fmt_dec(Fp, 2) if Fp else "0")
        v[f"tb-F-{i}"] = fmt_dec(MOUNT["FS"] * (num(v[f"tb-Fn-{i}"]) + num(v[f"tb-Fs-{i}"])), 2)
        v[f"mt-F-{i}"] = fmt_dec(F, 1)
        v[f"mt-cap-{i}"] = fmt_dec(cap, 0)
        v[f"mt-MS-{i}"] = fmt_dec(cap / F - 1.0, 2)
        close_to(num(fmt_dec(cap / num(v[f"tb-F-{i}"]) - 1.0, 2)), num(v[f"mt-MS-{i}"]), 0.0101,
                 "the table row reproduces its margin to the last printed digit")
        assert num(v[f"mt-MS-{i}"]) > 0, "every mount of the example has a positive margin"
    ratio = min(num(v[f"tb-Fs-{i}"]) / num(v[f"tb-Fn-{i}"]) for i in loads if num(v[f"tb-Fs-{i}"]) > 0)
    v["mt-ratio"] = fmt_dec(math.floor(ratio), 0)          # the page: "more than 20 times the inertia load"
    assert ratio > num(v["mt-ratio"])
    v["hook-MS"] = fmt_dec(HOOK_LOOP_N / loads[0] - 1.0, 2)
    assert num(v["hook-MS"]) < 0, "hook-and-loop tape alone does not hold the battery"
    v["rail-V"] = fmt_dec(X.RAIL["servo_V"], 1)
    return v


# ================================================================================ figures
DETAIL = dict(x=(0.185, 0.447), z=(-0.066, 0.100))      # m, the window of the detail figure (pair_check)


def control_chain():
    """The control chain, from top to bottom: every signal passes through the flight controller."""
    W = 5.0
    fig, ax = canvas(W, 6.0)
    m, w3 = 0.06, 1.50
    g3 = (W - 2 * m - 3 * w3) / 2.0
    xs = [m + w3 / 2 + k * (w3 + g3) for k in range(3)]
    y = 5.70
    tx = box(ax, (xs[0], y), "Transmitter, in the pilot's hands", w=w3)
    y_in = tx.cy - tx.h / 2 - 0.95                            # top of the row of inputs
    names = ["Receiver", "GPS unit", "Airspeed sensor, fed by the pitot probe"]
    h_in = max(box_height(ax, n, w3) for n in names)
    rx, gps, asp = (box(ax, (x, y_in - h_in / 2), n, w=w3, h=h_in) for x, n in zip(xs, names))
    wf = W - 2 * m
    y_fc = y_in - h_in - 0.42
    hf = box_height(ax, "Flight controller: measures the motion of the aircraft and computes the commands", wf)
    fc = box(ax, (W / 2, y_fc - hf / 2), "Flight controller: measures the motion of the aircraft and computes the commands",
             w=wf)
    f = lambda x: (x - (fc.cx - fc.w / 2)) / fc.w             # noqa: E731
    # the boundary between the ground and the aircraft, open where the radio link crosses it
    yb = 0.5 * (tx.cy - tx.h / 2 + y_in) - 0.06
    for x0, x1 in ((m, tx.cx - 0.16), (tx.cx + 0.16, W - m)):
        ax.plot([x0, x1], [yb, yb], color=GRAY, lw=LW_THIN, ls=(0, (5, 3)), zorder=2)
    text(ax, (W - m, yb), "on the ground", direction=90, dist=4, fs=FS_SMALL, ha="right", color=STEEL, backing=False)
    text(ax, (W - m, yb), "in the aircraft", direction=-90, dist=4, fs=FS_SMALL, ha="right", color=STEEL, backing=False)
    link = route(ax, tx, "bottom", rx, "top")
    link.set_linestyle((0, (4, 2.5)))
    text(ax, (tx.cx, 0.5 * (tx.cy - tx.h / 2 + yb)), "radio link", direction=0, dist=8, fs=FS_SMALL, backing=False)
    links = [("Transmitter", "Receiver")]
    for b_, name in ((rx, "Receiver"), (gps, "GPS unit"), (asp, "Airspeed sensor")):
        route(ax, b_, "bottom", fc, "top", dst_f=f(b_.cx))
        links.append((name, "Flight controller"))
    w2 = 1.95
    x1, x2 = m + w2 / 2 + 0.25, W - m - w2 / 2 - 0.25
    y3 = fc.cy - fc.h / 2 - 0.42
    h3 = max(box_height(ax, n, w2) for n in ("Four servos and their linkages", "Speed controller"))
    sv = box(ax, (x1, y3 - h3 / 2), "Four servos and their linkages", w=w2, h=h3)
    esc = box(ax, (x2, y3 - h3 / 2), "Speed controller", w=w2, h=h3)
    y4 = y3 - h3 - 0.42
    h4 = max(box_height(ax, n, w2) for n in ("Ailerons, elevator, and rudder", "Motor and propeller"))
    cs = box(ax, (x1, y4 - h4 / 2), "Ailerons, elevator, and rudder", w=w2, h=h4)
    mot = box(ax, (x2, y4 - h4 / 2), "Motor and propeller", w=w2, h=h4)
    route(ax, fc, "bottom", sv, "top", src_f=f(x1))
    route(ax, fc, "bottom", esc, "top", src_f=f(x2))
    route(ax, sv, "bottom", cs, "top")
    route(ax, esc, "bottom", mot, "top")
    links += [("Flight controller", "Servos"), ("Flight controller", "Speed controller")]
    assert sum("Flight controller" in pair for pair in links) == 5, "three inputs and two outputs meet at the flight controller"
    assert tx.cy > yb > rx.cy > fc.cy > sv.cy > cs.cy, "signals run from top to bottom through the flight controller"
    trim_canvas(fig)
    save_figure(fig, "p71-control-chain")


def _triad(ax, o, L, up, across):
    """The directions of the datum beside a view: x aft, and z up (side view) or y toward the
    right wing (top view). o: the corner of the two arrows (data), L: their length (data)."""
    arrow(ax, o, (o[0] + L, o[1]), lw=LW_THIN, head="small", zorder=6)
    arrow(ax, o, (o[0], o[1] + up * L), lw=LW_THIN, head="small", zorder=6)
    text(ax, (o[0] + L, o[1]), "$x$, aft", direction=0, dist=3, fs=FS_SMALL, backing=False)
    text(ax, (o[0], o[1] + up * L), across, direction=90 * up, dist=3, fs=FS_SMALL, backing=False)


def _fill_of(name):
    """Dark: on the battery supply. Light gold: fed from a rail. White: no supply, or the payload."""
    return supply_fill(item(name).get("supply"))


def _disc(ax, name, at, view="side", s=1.0, dx=0.0):
    """The number of an item of the register on a vertical leader: the disc at `at`, the leader
    straight up or down to the item (dx moves the leader along x, inside the box of the item)."""
    x, y, z = item(name)["pos"]
    target = (x + dx, z) if view == "side" else (x + dx, s * y)
    assert abs(at[0] - target[0]) < 1e-9, "the leader of a numbered disc is vertical"
    return numbered_callout(ax, target, NO[name], at=at, r=DISC_R)


def layout():
    """The example from the left side, to scale, with the items inside the fuselage."""
    v = _printed()
    fig, ax = canvas(W_VIEW, xlim=XLIM, ylim=(-0.335, 0.218))
    r = GEO["d_f"] / 2.0
    side(ax, PROP["D_prop"], fin_top=r + FIN_STUB)
    ax.plot([-0.03, 1.07], [0.0, 0.0], color=GRAY, lw=LW_FINE, ls=(0, (9, 3, 2, 3)), zorder=3.45)
    # the structure of the detail figure, then the payload, the propulsion parts and the avionics
    draw_box(ax, item("Wing mount"), fc=SURFACE_FILL, hatch=HATCH_SURFACE, zorder=4.0, lw=LW_FINE)
    draw_box(ax, item("Wing spar"), fc=INK, zorder=4.1, lw=LW_FINE)
    cam = draw_box(ax, item("Camera"), fc=FILL_NONE, zorder=4.7)
    inside = [n for n in NAMES if abs(item(n)["pos"][1]) < 0.06]
    for name in ["Motor", "Battery"] + inside:
        draw_box(ax, item(name), fc=_fill_of(name), zorder=5.0)
    (dx0, dx1), (dz0, dz1) = DETAIL["x"], DETAIL["z"]
    ax.add_patch(Rectangle((dx0, dz0), dx1 - dx0, dz1 - dz0, fc="none", ec=GRAY, lw=LW_THIN, zorder=8.0))
    text(ax, (dx1, dz1), "detail", direction=90, dist=3, fs=FS_SMALL, ha="right", color=STEEL, backing=False)
    # numbers of the register on vertical leaders: below the fuselage, the GPS unit above
    zb, za = -0.105, 0.150
    at = {"Speed controller": zb, "Power module": zb, "Flight controller": zb, "Receiver": zb, "GPS unit": za,
          "Elevator servo": zb, "Rudder servo": zb - 0.050}
    assert set(at) == set(inside), "every item inside or on the fuselage has its number"
    for name, z in at.items():
        _disc(ax, name, (item(name)["pos"][0], z))
    # the parts that are not in the register, in words, on vertical leaders
    mo, ba = PROP["motor"], PROP["battery"]
    vlabel(ax, (mo["pos"][0], mo["pos"][2] + mo["size"][2] / 2000.0), "motor", 0.112, ha="left", shift=-4.0)
    vlabel(ax, (ba["pos"][0], ba["pos"][2] + ba["size"][2] / 2000.0), "battery", 0.112, ha="left", shift=-4.0)
    xc = 0.243
    vlabel(ax, (xc, X.CAMERA["pos"][2] - X.CAMERA["size"][2] / 2000.0), "camera", zb + 0.014)
    # the two centers of gravity and the distance of check 9
    zd = -0.182
    cg_mark(ax, (X.X_CG[0], 0.0))
    ax.plot([X.X_CG[0], X.X_CG[0]], [-pt(ax, 4.5), zd - 0.004], color=INK, lw=0.7, zorder=8.5)
    ax.plot([X.X_CG[1], X.X_CG[1]], [-0.004, zd + 0.010], color=INK, lw=0.7, zorder=8.5)
    ax.plot([X.X_CG[1]], [0.0], "o", ms=2.6, color=INK, zorder=9.2)
    text(ax, (X.X_CG[0], zd), "center of gravity,\nwith and without the camera", direction=180, dist=6, fs=FS_SMALL,
         backing=False)
    xf = item("Flight controller")["pos"][0]
    ax.plot([xf, xf], [zb - pt(ax, DISC_R), zd - 0.004], color=INK, lw=0.7, zorder=2.5)
    dimension(ax, (X.X_CG[0], zd), (xf, zd), None, extension=False, ticks=False)
    text(ax, (0.5 * (X.X_CG[0] + xf), zd), f"{v['c9']} m", direction=-90, dist=9, fs=FS_SMALL, backing=False)
    close_to(xf - X.X_CG[0], num(v["c9"]), 6e-4, "the drawn distance from the forward center of gravity to the flight controller")
    text(ax, (-0.012, 0.100), "propeller", direction=180, dist=3, fs=FS_SMALL, backing=False)
    text(ax, (0.489, 0.080), "wing", direction=90, dist=3, fs=FS_SMALL, backing=False)
    text(ax, (0.8987, r + FIN_STUB), "vertical tail", direction=90, dist=6, fs=FS_SMALL, backing=False)
    text(ax, (0.883, 0.008), "horizontal tail", direction=90, dist=3, fs=FS_SMALL, backing=False)
    _triad(ax, (-0.200, -0.105), 0.07, 1, "$z$, up")
    ruler(ax, -0.252, fs=FS_SMALL)
    text(ax, (0.525, -0.252), "Position $x$ from the nose, m", direction=-90, dist=26, fs=FS_LABEL, backing=False)
    # the drawing agrees with the register: every box is inside the fuselage outline or sits on it
    for name in inside:
        x0, z0, w, h = box_rect(item(name))
        if item(name)["inside"]:
            assert -r < z0 and z0 + h < r, f"{name} is inside the fuselage"
        else:
            close_to(z0, r, 1e-9, f"{name} sits on top of the fuselage")
    close_to(cam.get_x() + cam.get_width() / 2.0, num(v["camera-x"]), 5e-4, "the camera is drawn at its printed position")
    save_figure(fig, "p71-layout")


def zones():
    """The zones of the placement rules on the top view, to scale and seen from above: right wing and fuselage."""
    v = _printed()
    cut = -0.190
    fig, ax = canvas(W_VIEW, xlim=XLIM, ylim=(-0.440, 0.805))
    s = 1.0                                       # screen ordinate = +y: seen from above, the right wing is at the top
    R = PROP["D_prop"] / 2.0
    cr, xq, rf = N5("cr"), GEO["x_qc"], GEO["d_f"] / 2.0
    # the propeller wash: a band as wide as the propeller disc, from the disc to the tail
    ax.add_patch(Rectangle((0.0, -R), 1.05, 2 * R, fc=SURFACE_FILL, ec="none", zorder=1.0))
    for y in (-R, R):
        ax.plot([0.0, 1.05], [y, y], color=INK, lw=LW_THIN, ls=(0, (6, 3)), zorder=1.2)
    # the aircraft, drawn as outlines so that the zones show
    top_outline(ax, PROP["D_prop"], cut, s)
    # within 150 mm of the items on the battery supply
    hot = [item(h) for h in X.HOT]
    d = LIMITS["hot"]
    x_hot = max(h["pos"][0] + h["size"][0] / 2000.0 for h in hot) + d
    y_hot = max(abs(h["pos"][1]) + h["size"][1] / 2000.0 for h in hot) + d
    x0_hot = min(h["pos"][0] - h["size"][0] / 2000.0 for h in hot) - d
    assert -y_hot > cut, "the zone of the battery supply is drawn whole"
    ax.plot([x0_hot, x0_hot, x_hot, x_hot, x0_hot], [-y_hot, y_hot, y_hot, -y_hot, -y_hot], color=INK, lw=1.3,
            ls=(0, (7, 2.5, 1.5, 2.5)), zorder=4.0)
    # the boxes
    shown = ["Motor", "Battery", "Speed controller", "Power module", "Flight controller", "Receiver", "GPS unit",
             "Airspeed sensor", "Pitot probe", "Right aileron servo", "Elevator servo", "Rudder servo"]
    for name in shown:
        draw_box(ax, item(name), view="top", s=s, fc=_fill_of(name), zorder=5.0)
    yb = -0.245
    _disc(ax, "Flight controller", (0.400, yb), "top", s)
    _disc(ax, "Receiver", (0.470, yb), "top", s)
    _disc(ax, "GPS unit", (0.545, yb), "top", s)
    _disc(ax, "Elevator servo", (0.715, yb), "top", s)
    _disc(ax, "Rudder servo", (0.760, yb - 0.052), "top", s)
    _disc(ax, "Airspeed sensor", (0.337, 0.285), "top", s, dx=0.007)
    _disc(ax, "Pitot probe", (0.195, 0.285), "top", s, dx=-0.020)
    _disc(ax, "Right aileron servo", (0.350, 0.605), "top", s)
    # dimensions of two rules of the pitot probe
    yp = item("Pitot probe")["pos"][1]
    xt = num(v["x-tip"])
    xd = -0.165
    dimension(ax, (xd, R), (xd, yp), f"{v['c1']} m", label_side=-1, fs=FS_SMALL, extension=False)
    ax.plot([xd - 0.010, xt - 0.006], [yp, yp], color=INK, lw=0.7, zorder=2.5)
    ax.plot([xd - 0.010, -0.010], [R, R], color=INK, lw=0.7, zorder=2.5)
    xle = X.x_le(yp)
    dimension(ax, (xt, yp), (xle, yp), None, offset=0.063, fs=FS_SMALL)
    text(ax, (xt, yp + 0.063), f"{v['c2']} $c$ ({v['c2-m']} m)", direction=180, dist=8, fs=FS_SMALL)
    # names of the zones and of the parts
    text(ax, (0.66, 0.5 * (rf + R)), "propeller wash", fs=FS_SMALL, backing=False)
    text(ax, (x0_hot, -y_hot), f"within {v['lim-hot']} mm of the items\non the battery supply", direction=-90, dist=5,
         fs=FS_SMALL, ha="left", backing=False)
    text(ax, (-0.070, 0.0), f"propeller,\n{v['D']} m", fs=FS_SMALL, backing=False)
    vlabel(ax, (xq, N5("b") / 2.0), "carbon wing spar", 0.745)
    vlabel(ax, (0.980, -0.001), "vertical\ntail", -0.064, shift=16.0)
    text(ax, (0.400, 0.235), "wing", fs=FS_SMALL, backing=False)
    text(ax, (0.883, 0.275), "horizontal tail", direction=90, dist=2, fs=FS_SMALL, backing=False)
    _triad(ax, (0.90, 0.655), 0.07, 1, "$y$, right wing")
    ruler(ax, -0.352, fs=FS_SMALL)
    text(ax, (0.525, -0.352), "Position $x$ from the nose, m", direction=-90, dist=26, fs=FS_LABEL, backing=False)
    # the drawing agrees with the checks of the page
    close_to(yp - R, num(v["c1"]), 6e-4, "the pitot probe is drawn outside the propeller wash by the printed distance")
    close_to((xle - xt) / float(chord(yp)), num(v["c2"]), 0.005, "the tip of the probe is ahead of the leading edge")
    for name in ("GPS unit", "Receiver"):
        x0 = box_rect(item(name), "top", s)[0]
        assert x0 > x_hot, f"the {name} is drawn outside the zone of the battery supply"
    assert box_rect(item("GPS unit"), "top", s)[0] > xq + 0.75 * cr, "the GPS unit is drawn behind the trailing edge"
    save_figure(fig, "p71-zones")


def pair_check():
    """The first and the final position of the flight controller, with the camera and the wing mount."""
    v = _printed()
    (x0, x1), (z0, z1) = DETAIL["x"], DETAIL["z"]
    fig, ax = canvas(6.5, xlim=(x0 - 0.002, x1 + 0.002), ylim=(z0 - 0.026, z1 + 0.002))
    r = GEO["d_f"] / 2.0
    frame = ax.add_patch(Rectangle((x0, z0), x1 - x0, z1 - z0, fc="none", ec=GRAY, lw=LW_THIN, zorder=20))
    # fuselage shell and wing root section, cut by the frame of the detail
    for z in (-r, r):
        ax.plot([x0, x1], [z, z], color=INK, lw=LW_OUTLINE, zorder=2.0, solid_capstyle="butt")
    w = wing_root_side()
    wing = ax.add_patch(opaque(Polygon(w, closed=True, fc=PART_FILL, ec=INK, lw=LW_OUTLINE, zorder=2.5)))
    wing.set_clip_path(frame)
    draw_box(ax, item("Wing mount"), fc=SURFACE_FILL, hatch=HATCH_SURFACE, zorder=4.0)
    spar = item("Wing spar")
    draw_box(ax, spar, fc=INK, zorder=4.1)
    lower = w[len(w) // 2:]
    assert spar["pos"][2] - spar["size"][2] / 2000.0 > float(np.interp(spar["pos"][0], lower[:, 0], lower[:, 1])) + 0.003, \
        "the spar is drawn inside the wing section, clear of its lower surface"
    cam = item("Camera")
    draw_box(ax, cam, fc=FILL_NONE, zorder=4.2, lw=LW_BOX)
    fc = item("Flight controller")
    first = dict(fc, pos=X.FC_FIRST)
    draw_box(ax, fc, fc=FILL_RAIL, zorder=5.0, lw=LW_BOX)
    # the space the first position shares with the camera: cross-hatched, under the two outlines
    fx0, fz0, fw, fh = box_rect(first)
    cx0, cz0, cw, ch = box_rect(cam)
    ox0, ox1, oz0, oz1 = max(fx0, cx0), min(fx0 + fw, cx0 + cw), max(fz0, cz0), min(fz0 + fh, cz0 + ch)
    ax.add_patch(Rectangle((ox0, oz0), ox1 - ox0, oz1 - oz0, fc="white", ec=INK, lw=0.0, hatch="xxxxxx", zorder=4.3))
    ax.add_patch(Rectangle((cx0, cz0), cw, ch, fc="none", ec=INK, lw=LW_BOX, zorder=4.4))
    draw_box(ax, first, fc="none", zorder=5.2, lw=LW_BOX, ls=(0, (5, 2.5)))
    close_to(oz1 - oz0, num(v["fc1-shared"]) / 1000.0, 5e-5, "the shared height is the printed overlap")
    # names
    text(ax, (cam["pos"][0], cam["pos"][2] - 0.012), "camera", fs=FS_LABEL, backing=False)
    callout(ax, (0.5 * (ox0 + ox1), oz0), f"$s_z$ = {v['fc1-gz']} mm:\nshared height",
            at=(0.5 * (ox0 + ox1), 0.001), fs=FS_SMALL, ha="center", va="top", gap=0.0)
    callout(ax, (fx0 + fw, fz0 + 0.5 * fh), "first position of the\nflight controller", at=(0.372, 0.036), fs=FS_SMALL,
            ha="left", va="center")
    text(ax, (fc["pos"][0] + 0.006, fc["pos"][2] - fc["size"][2] / 2000.0), "final position of the\nflight controller",
         direction=-90, dist=5, fs=FS_SMALL, backing=False)
    callout(ax, (box_rect(item("Wing mount"))[0], 0.036), "wing mount", at=(x0 + 0.005, 0.036), fs=FS_SMALL, ha="left",
            va="center", gap=0.0)
    text(ax, (spar["pos"][0] + spar["size"][0] / 2000.0, spar["pos"][2]), "wing spar", direction=0, dist=5, fs=FS_SMALL,
         backing=False)
    text(ax, (0.415, 0.068), "wing", fs=FS_SMALL, backing=False)
    text(ax, (0.205, -r), "fuselage", direction=90, dist=4, fs=FS_SMALL, backing=False)
    # the gap of the final position to the camera, along x
    gx0, gx1 = cx0 + cw, box_rect(fc)[0]
    zd = -0.036
    ax.plot([gx1, gx1], [fc["pos"][2] - fc["size"][2] / 2000.0, zd - 0.003], color=INK, lw=0.7, zorder=6)
    dimension(ax, (gx0, zd), (gx1, zd), None, extension=False, ticks=False)
    text(ax, (gx1, zd), f"$s_x$ = {v['fc-cam']} mm", direction=0, dist=6, fs=FS_SMALL, backing=False)
    close_to(gx1 - gx0, num(v["fc-cam"]) / 1000.0, 5e-5, "the drawn gap is the printed one")
    # positions along the lower edge of the frame
    for x in (0.20, 0.30, 0.40):
        ax.plot([x, x], [z0, z0 - 0.003], color=INK, lw=LW_THIN, zorder=2)
        text(ax, (x, z0 - 0.003), f"{x:.2f}", direction=-90, dist=2, fs=FS_SMALL, backing=False)
    text(ax, (0.5 * (x0 + x1), z0 - 0.003), "Position $x$ from the nose, m", direction=-90, dist=20, fs=FS_LABEL, backing=False)
    save_figure(fig, "p71-pair-check")


def servo_mount():
    """A servo held by two screws. The pushrod holds the arm with the force F at the hole, r_s above
    the shaft and h + r_s above the strips: the mount carries F as shear and its moment as two
    forces a apart."""
    fig, ax = canvas(5.8, 4.5)
    bw, bh, tab = 1.6, 1.15, 0.36
    rs = 0.62
    sv = servo(ax, (2.55, 3.05), w=bw, h=bh, tab=tab, arm=rs, boss=0.26)
    yr = sv["tab_y"] - 0.09                  # top of the two strips: the under side of the tabs
    xl, xr = sv["tabs"]
    a = xr - xl                              # distance between the two screws
    for x0, x1 in ((sv["x0"] - tab - 0.62, sv["x0"] - 0.03), (sv["x1"] + 0.03, sv["x1"] + tab + 0.62)):
        ax.add_patch(opaque(Rectangle((x0, yr - 0.24), x1 - x0, 0.24, fc="white", ec=INK, lw=LW_DETAIL, hatch="////", zorder=3)))
    for xs in (xl, xr):                      # the two screws
        ax.plot([xs, xs], [yr - 0.20, yr + 0.09], color=INK, lw=2.2, zorder=5, solid_capstyle="butt")
        ax.add_patch(opaque(Rectangle((xs - 0.09, yr + 0.09), 0.18, 0.06, fc=INK, ec=INK, lw=0.5, zorder=5)))
    hub, hole = sv["shaft"], sv["hole"]
    # the force of the pushrod on the arm, at its hole
    tip = (hole[0] - 0.85, hole[1])
    kind_arrow(ax, (hole[0] - 0.10, hole[1]), tip, "force")
    text(ax, tip, "pushrod force\non the arm,\n$F = T/r_s$", direction=180, dist=5, fs=FS_SMALL, backing=False)
    text(ax, (hub[0] - 0.10, 0.5 * (hub[1] + hole[1]) - 0.08), "servo arm", direction=180, dist=4, fs=FS_SMALL,
         backing=False)
    # the heights, on the right: h from the top of the strips to the shaft, r_s from the shaft to the hole
    xd = sv["x1"] + tab + 0.62 + 0.25
    for y in (hub[1], hole[1]):
        ax.plot([hub[0] + 0.16, xd + 0.06], [y, y], color=INK, lw=0.7, zorder=2)
    ax.plot([sv["x1"] + tab + 0.66, xd + 0.06], [yr, yr], color=INK, lw=0.7, zorder=2)
    dimension(ax, (xd, yr), (xd, hub[1]), "$h$", label_side=-1, extension=False)
    dimension(ax, (xd, hub[1]), (xd, hole[1]), "$r_s$", label_side=-1, extension=False)
    # the two forces of the servo on the strips
    L = 0.60
    y_t = yr - 0.34
    kind_arrow(ax, (xl, y_t), (xl, y_t - L), "force")
    kind_arrow(ax, (xr, y_t - L), (xr, y_t), "force")
    lab = "$T(1 + h/r_s)/a$"
    text(ax, (xl, y_t - 0.5 * L), lab, direction=180, dist=8, fs=FS_SMALL)
    text(ax, (xr, y_t - 0.5 * L), lab, direction=0, dist=8, fs=FS_SMALL)
    yd = y_t - L - 0.22
    dimension(ax, (xl, yd), (xr, yd), "$a$", label_side=-1, extension=False)
    text(ax, (0.5 * (xl + xr), yd - 0.30), "forces of the servo on the two strips,\nwith $F/2$ along each strip at its screw", direction=-90, dist=4, fs=FS_SMALL,
         backing=False)
    text(ax, (sv["x0"] - tab - 0.62, yr - 0.12), "plywood strip", direction=180, dist=5, fs=FS_SMALL, backing=False)
    ax.plot([xr + 0.04, xr + 0.12], [yr + 0.16, yr + 0.27], color=INK, lw=0.7, zorder=6)
    text(ax, (xr + 0.12, yr + 0.29), "screw", direction=0, dist=2, fs=FS_SMALL, backing=False)
    text(ax, (sv["x0"] + 0.62 * bw, sv["bottom"] + 0.30 * bh), "servo", fs=FS_LABEL, backing=False)
    assert abs((xr - xl) - a) < 1e-12, "the two forces are drawn the distance a apart"
    assert abs((hub[0] - sv["x0"]) / bw - 0.25) < 1e-9, "the output shaft is a quarter of the case length from one end"
    assert abs(hole[1] - hub[1] - rs) < 1e-12 and hub[1] > yr, "the hole is r_s above the shaft, the shaft h above the strips"
    trim_canvas(fig)
    save_figure(fig, "p71-servo-mount")


def make_all():
    control_chain()
    layout()
    zones()
    pair_check()
    servo_mount()


# ===================================================================== printed values
# The rehearsal of the assembly on the full-size mockup (invented times, s)
SETUP = [("out of the case", 75), ("wing joined and seated", 140), ("wing connectors", 110),
         ("battery and center of gravity", 100), ("battery plug and hatch", 45), ("checks", 130)]


def _setup():
    """The assembly sequence against the setup time of the example's requirement (page 1.3)."""
    from chapter_1.p13_requirements import COMPLIANCE
    row = next(r for r in COMPLIANCE if r[0].startswith("Time from the case"))
    v = {f"su-{i}": str(t) for i, (_, t) in enumerate(SETUP, 1)}
    total = sum(t for _, t in SETUP)
    v["su-total"] = str(total)
    v["su-min"], v["su-limit"], v["su-objective"] = fmt_dec(total / 60.0, 0), str(row[2]), str(row[3])
    assert total / 60.0 == row[4], "the rehearsed time is the current value of the compliance matrix"
    v["su-wing"] = str(SETUP[1][1] + SETUP[2][1])
    v["su-wing-share"] = fmt_dec(100.0 * num(v["su-wing"]) / total, 0)
    return v


def values():
    """Every number page 7.1 prints."""
    v = {**_printed(), **_setup()}
    skip = {"pair-dy", "shelf-need", "fc-cg-mid", "mt-m-1", "mt-m-3", "mt-T-3",
            "fc1-mount", "shelf", "fc-thick", "mt-F-1", "mt-F-3", "mt-Fn-3", "mt-Fs-3"}   # computed, not printed
    for k, val in v.items():
        if k not in skip:
            record(TAG, k, val)
    for i, name in enumerate(RFP["provided"]):
        record(TAG, f"rfp-provided-{i}", name)
    if os.environ.get("TABLES"):
        for name in NAMES:
            i = NO[name]
            it = item(name)
            print(f"| {i} | {name} | {v[f'm-{i}']} | {v[f'L-{i}']} × {v[f'W-{i}']} × {v[f'H-{i}']} | {v[f'x-{i}']} | "
                  f"{v[f'y-{i}']} | {v[f'z-{i}']} | {SUPPLY_WORD[it['supply']]} |")
        for i, (name, how, cap) in enumerate(MOUNTS):
            print(f"| {name} | {how} | {v[f'tb-Fn-{i}']} | {v[f'tb-Fs-{i}']} | {v[f'tb-F-{i}']} | {v[f'mt-cap-{i}']} | "
                  f"{v[f'mt-MS-{i}']} |")
        print({k: val for k, val in v.items() if not k[:2] in ("m-", "L-", "W-", "H-", "x-", "y-", "z-") or k in
               ("m-total", "m-share", "x-tip", "x-le", "x-te", "x-gps-front", "y-pitot")})


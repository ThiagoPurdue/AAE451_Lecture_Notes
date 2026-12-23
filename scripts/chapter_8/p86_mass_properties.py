"""Figures and values of 8.6 Mass properties: center of gravity and moments of inertia
(notes/chapter-8/mass-properties.md).

Four figures: the example aircraft from the side with every item of the parts list drawn as a
disc whose area is its mass, and the center of gravity; the two centers of gravity on the mean
aerodynamic chord against the limits of the static margin band; the shift of the center of
gravity that an error in the mass of each item causes; and the three moments of inertia split
into the part of the point masses and the part of the items' own inertia. A small schematic
compares the layout axes with the body axes. The numbers are the weight build-up, the centers
of gravity and the inertia tensor of the example, from chapter_8/example.py.
"""
import math
import os

import numpy as np
from matplotlib.patches import Circle, Rectangle

from chapter_8.style import *
from chapter_8 import example as X
from chapter_8.example import GEO, G0, MAC, X_LEMAC, num
from chapter_3.example import SIZ, battery_fraction
from chapter_5.example import N as N5
from chapter_7.example import PROP
from chapter_7.drawing7 import side
from chapter_8.p83_landing_gear import draw_gear     # the gear exactly as page 8.3 draws it
from chapter_2.drawing2 import cg_mark

TAG = "p86"
MINUS = "−"                    # the minus sign of numbers printed outside math (tables, prose)
GROUPS = ["structure", "landing gear", "propulsion", "battery", "payload", "avionics"]
LOADINGS = ("Loaded", "Without payload")
# The uncertainty of a mass before the part is weighed, by where the number came from (invented
# round values for the example): an estimate of a structure that is not built yet, a part sized
# on a page of this chapter from its section and density, and a part bought with a datasheet.
UNCERTAINTY = {"estimate": 0.20, "sized": 0.10, "datasheet": 0.03}
# Two items of earlier chapters whose masses are computed, not read from a datasheet: the battery's
# is its energy over an assumed specific energy (Chapter 6), the wiring's comes from the run lengths
# and gauges of its schedule (Chapter 7). They are as uncertain as a part sized on these pages.
COMPUTED = ("Battery", "Wiring")
N_TORNADO = 8                  # items shown in the sensitivity figure
N_CONTRIB = 8                  # items listed in the table of the largest contributors
EMPTY_OUT = ("battery", "payload")     # Chapter 3: empty weight is everything but the battery and the payload


def source_kind(r):
    names = {q["name"] for q in _rows()}
    assert set(COMPUTED) <= names, "every computed item is in the weight build-up"
    if r["source"] == "invented":
        return "estimate"
    return "sized" if r["source"].startswith("page 8") or r["name"] in COMPUTED else "datasheet"


def source_text(src):
    return {"invented": "estimate"}.get(src, src)


def _rows():
    return X.mass_properties()["rows"]


def contributions(name="Loaded"):
    """Each item's part of Ixx, Iyy, Izz (kg m^2): point mass about the CG plus its own inertia."""
    mp = X.mass_properties()
    p = mp[name]
    rows = [r for r in mp["rows"] if name == "Loaded" or r["group"] != "payload"]
    m = np.array([r["m"] for r in rows]) / 1000.0
    d = np.array([r["pos"] for r in rows]) - np.array(p["cg"])
    pt_ = m[:, None] * np.column_stack([d[:, 1] ** 2 + d[:, 2] ** 2, d[:, 0] ** 2 + d[:, 2] ** 2, d[:, 0] ** 2 + d[:, 1] ** 2])
    own = p["own_items"]
    tot = pt_ + own
    for k in range(3):
        close_to(tot[:, k].sum(), p["I"][k, k], 1e-12, "the items add up to the tensor")
    return rows, pt_, own, tot


def limits_mac():
    """Forward and aft limits of the center of gravity (fractions of the mean chord) from the band."""
    band = GEO["SM_band"]
    return N5("x_np") - band[1], N5("x_np") - band[0]


def cg_shift(m_g, x_i, name="Loaded", dm=None):
    """Shift (m) of the CG x when the mass of an item at x_i changes by dm grams."""
    p = X.mass_properties()[name]
    M = p["M"]
    dm = dm / 1000.0
    return (M * p["cg"][0] + dm * x_i) / (M + dm) - p["cg"][0]


def principal():
    p = X.mass_properties()["Loaded"]
    w, V = np.linalg.eigh(p["I"])
    # the principal axis closest to the body x axis, and its angle from it in the x-z plane
    k = int(np.argmax(np.abs(V[0, :])))
    v = V[:, k] * np.sign(V[0, k])
    eps = math.degrees(math.atan2(v[2], v[0]))         # positive: the axis points forward and down (z down)
    return w, eps, k


def _printed():
    v = {}
    mp = X.mass_properties()
    L, E = mp["Loaded"], mp["Without payload"]
    rows = mp["rows"]
    v["M-ch3"] = fmt_dec(X.W / G0, 3)
    v["M-load"] = fmt_dec(L["M"], 3)
    v["M-empty"] = fmt_dec(E["M"], 3)
    v["M-load-g"] = fmt_dec(1000.0 * L["M"], 1)
    v["M-load-g0"] = fmt_dec(1000.0 * L["M"], 0)          # the mass in grams in the two hand calculations
    v["dM"] = fmt_dec(100.0 * (1.0 - L["M"] / (X.W / G0)), 1)
    v["n-items"] = str(len(rows))
    # ---- the empty weight against the empty weight fraction Chapter 3 assumed
    assert set(EMPTY_OUT) <= set(GROUPS) and {r["group"] for r in rows} <= set(GROUPS), "every row is in a known group"
    We = sum(r["m"] for r in rows if r["group"] not in EMPTY_OUT) / 1000.0
    v["We"] = fmt_dec(We, 3)
    v["We-g"] = fmt_dec(1000.0 * We, 1)
    v["We-frac"] = fmt_dec(num(v["We"]) / num(v["M-load"]), 3)
    close_to(num(v["We-frac"]), We / L["M"], 6e-4, "the empty weight fraction from the printed operands")
    v["WeW0-ch3"] = fmt_dec(SIZ["WeW0"], 2)
    v["We-ch3"] = fmt_dec(SIZ["WeW0"] * num(v["M-ch3"]), 3)
    v["We-diff-g"] = fmt_dec(1000.0 * (num(v["We-ch3"]) - num(v["We"])), 0)
    assert We < SIZ["WeW0"] * X.W / G0, "the build-up's empty weight is under Chapter 3's"
    bat_g = sum(r["m"] for r in rows if r["group"] == "battery")
    assert bat_g > 1000.0 * battery_fraction() * X.W / G0, "the battery came out above its Chapter 3 allocation"
    cam = [r for r in rows if r["group"] == "payload"]
    assert len(cam) == 1, "one payload item, the camera and its mount"
    v["cam-kg"] = fmt_dec(cam[0]["m"] / 1000.0, 2)
    v["tray-g"] = fmt_dec([r for r in rows if r["name"] == "Camera tray"][0]["m"], 0)
    # the loop has closed: the keel the loads size with this list's own weight and center of gravity is
    # the keel in the list (example.py asserts it is the lightest that passes and fits)
    fz = X.fuselage()
    assert (fz["sel"]["b"], fz["sel"]["h"]) == X.KEEL and fz["x_cg"] == L["cg"][0], \
        "the loads were run with this page's center of gravity and pick the keel in the list"
    close_to(fz["sel"]["mass_g"], [r for r in rows if r["name"] == "Keel"][0]["m"], 0.051, "the keel row is the keel picked")
    close_to(X.wing()["sel"]["mass_g"], [r for r in rows if r["name"] == "Wing spar"][0]["m"], 0.051,
             "the spar the wing loads pick, with this page's center of gravity, is the spar row")
    # ---- the groups
    for g in GROUPS:
        gr = [r for r in rows if r["group"] == g]
        m = sum(r["m"] for r in gr)
        key = g.replace(" ", "-")
        v[f"g-{key}-m"] = fmt_dec(m, 1)
        v[f"g-{key}-pct"] = fmt_dec(100.0 * m / (1000.0 * L["M"]), 1)
        v[f"g-{key}-x"] = fmt_dec(sum(r["m"] * r["pos"][0] for r in gr) / m, 3)
    # ---- the parts list
    for i, r in enumerate(rows):
        v[f"r{i}-m"] = fmt_dec(r["m"], 1)
        for j, ax_ in enumerate("xyz"):
            v[f"r{i}-{ax_}"] = fmt_dec(r["pos"][j], 3, MINUS)
        v[f"row{i}"] = (f"| {r['name']} | {r['group']} | {v[f'r{i}-m']} | {v[f'r{i}-x']} | {v[f'r{i}-y']} | "
                        f"{v[f'r{i}-z']} | {source_text(r['source'])} |")
    # ---- the centers of gravity
    v["xle"], v["mac"] = fmt_dec(X_LEMAC, 3), fmt_dec(MAC, 3)
    v["mac-mm"] = fmt_dec(1000.0 * MAC, 0)
    v["xnp"] = fmt_dec(N5("x_np"), 3)
    v["xnp-pct"] = fmt_dec(100.0 * N5("x_np"), 1)
    for name, k in zip(LOADINGS, ("L", "E")):
        p = mp[name]
        v[f"x-{k}"] = fmt_dec(p["cg"][0], 4)
        v[f"y-{k}"] = fmt_dec(1000.0 * p["cg"][1], 1)
        v[f"z-{k}"] = fmt_dec(1000.0 * p["cg"][2], 1)
        f = (num(v[f"x-{k}"]) - num(v["xle"])) / num(v["mac"])
        v[f"f-{k}"] = fmt_dec(f, 3)
        v[f"pct-{k}"] = fmt_dec(100.0 * p["cg_mac"], 1)
        close_to(f, p["cg_mac"], 6e-4, "the printed fraction of the mean chord")
        v[f"SM-{k}"] = fmt_dec(num(v["xnp"]) - num(v[f"f-{k}"]), 3)
        close_to(num(v[f"SM-{k}"]), p["SM"], 6e-4, "the printed static margin")
    v["ch5-L"], v["ch5-E"] = (fmt_dec(100.0 * c, 0) for c in GEO["x_cg"])
    v["ch5-SM-L"] = fmt_dec(N5("x_np") - GEO["x_cg"][0], 3)
    v["ch5-SM-E"] = fmt_dec(N5("x_np") - GEO["x_cg"][1], 3)
    v["aft-L"] = fmt_dec(100.0 * (L["cg_mac"] - GEO["x_cg"][0]), 1)
    v["aft-E"] = fmt_dec(100.0 * (E["cg_mac"] - GEO["x_cg"][1]), 1)
    v["y-item"] = fmt_dec([r for r in rows if r["name"] == "Pitot probe"][0]["pos"][1], 2)
    band = GEO["SM_band"]
    v["band-lo"], v["band-hi"] = fmt_dec(band[0], 2), fmt_dec(band[1], 2)
    f_fwd, f_aft = limits_mac()
    v["fwd-pct"], v["aft-pct"] = fmt_dec(100.0 * f_fwd, 1), fmt_dec(100.0 * f_aft, 1)
    v["fwd-x"] = fmt_dec(X_LEMAC + f_fwd * MAC, 4)
    v["aft-x"] = fmt_dec(X_LEMAC + f_aft * MAC, 4)
    v["to-fwd-L"] = fmt_dec(100.0 * (L["cg_mac"] - f_fwd), 1)
    v["to-aft-E"] = fmt_dec(100.0 * (f_aft - E["cg_mac"]), 1)
    # ---- sensitivity: one item heavier or lighter, one item moved
    for kind, u in UNCERTAINTY.items():
        v[f"u-{kind}"] = fmt_dec(100.0 * u, 0)
    tc = [r for r in rows if r["name"] == "Fuselage, tailcone"][0]
    v["tc-m"] = fmt_dec(tc["m"], 0)
    v["tc-x"] = fmt_dec(tc["pos"][0], 3)
    v["tc-arm"] = fmt_dec(tc["pos"][0] - L["cg"][0], 3)
    sh = cg_shift(tc["m"], tc["pos"][0], dm=-UNCERTAINTY["estimate"] * tc["m"])
    v["tc-u-g"] = fmt_dec(UNCERTAINTY["estimate"] * tc["m"], 0)
    shp = -num(v["tc-u-g"]) * num(v["tc-arm"]) / (num(v["M-load-g0"]) - num(v["tc-u-g"]))    # m, printed operands
    v["tc-shift-m"] = fmt_dec(shp, 4)
    close_to(shp, sh, 6e-5, "the shift of the CG from the printed operands")
    v["tc-shift-mm"] = fmt_dec(-1000.0 * sh, 1)
    v["tc-shift-pct"] = fmt_dec(-100.0 * sh / MAC, 1)
    x_f = X_LEMAC + f_fwd * MAC
    dm = 1000.0 * L["M"] * (x_f - L["cg"][0]) / (tc["pos"][0] - x_f)      # g, the error that puts the CG on the limit
    close_to(cg_shift(tc["m"], tc["pos"][0], dm=dm), x_f - L["cg"][0], 1e-12, "the tailcone error that reaches the limit")
    v["tc-dm"] = fmt_dec(-dm, 1)
    v["tc-dm-pct"] = fmt_dec(-100.0 * dm / tc["m"], 0)
    assert -dm / tc["m"] > UNCERTAINTY["estimate"], "the tailcone alone, inside its uncertainty, stops short of the limit"
    assert max(-min(r["lo"], r["hi"]) for r in _tornado_rows()) < 100.0 * (L["cg_mac"] - f_fwd), \
        "no single item, inside its uncertainty, reaches the forward limit"
    # the three far estimates aft, all light by their uncertainty at once
    aft3 = [r for r in rows if r["name"] in ("Fuselage, tailcone", "Horizontal tail", "Vertical tail")]
    dms = [-UNCERTAINTY[source_kind(r)] * r["m"] / 1000.0 for r in aft3]
    sh3 = (L["M"] * L["cg"][0] + sum(d * r["pos"][0] for d, r in zip(dms, aft3))) / (L["M"] + sum(dms)) - L["cg"][0]
    v["aft3-pct"] = fmt_dec(-100.0 * sh3 / MAC, 1)
    assert -sh3 > L["cg"][0] - x_f, "the three together carry the center of gravity past the forward limit"
    # the largest first moment about the center of gravity, m |x - x_cg|, is the tailcone's
    fm = {r["name"]: r["m"] * abs(r["pos"][0] - L["cg"][0]) for r in rows}
    assert max(fm, key=fm.get) == "Fuselage, tailcone", "the tailcone has the largest moment about the CG"
    bat = [r for r in rows if r["name"] == "Battery"][0]
    v["bat-m"] = fmt_dec(bat["m"], 0)
    v["bat-lever"] = fmt_dec(num(v["bat-m"]) / num(v["M-load-g0"]), 3)
    close_to(num(v["bat-lever"]), bat["m"] / (1000.0 * L["M"]), 6e-4, "the battery's lever from the printed operands")
    v["bat-move"] = fmt_dec(1000.0 * (L["cg"][0] - x_f) * L["M"] * 1000.0 / bat["m"], 0)   # mm forward to reach the limit
    v["bat-10"] = fmt_dec(10.0 * num(v["bat-lever"]), 2)
    # ---- the moments of inertia
    for name, k in zip(LOADINGS, ("L", "E")):
        p = mp[name]
        for a in ("Ixx", "Iyy", "Izz"):
            v[f"{a}-{k}"] = fmt_dec(p[a], 4)
        v[f"Ixz-{k}"] = fmt(p["Ixz"], 3)
        v[f"own-{k}"] = fmt_dec(100.0 * p["own_share_xx"], 1)
        for j, a in enumerate("xyz"):          # radius of gyration from the printed moment and mass
            kk = math.sqrt(num(v[f"I{a}{a}-{k}"]) / num(v["M-load" if k == "L" else "M-empty"]))
            v[f"k{a}-{k}"] = fmt_dec(kk, 3)
            close_to(kk, p["k"][j], 6e-4, "the radius of gyration from the printed values")
    v["Ixy-L"] = fmt(L["Ixy"], 2, MINUS)
    v["Iyz-L"] = fmt(L["Iyz"], 2, MINUS)
    for i, j, key in ((0, 1, "T01"), (0, 2, "T02"), (1, 2, "T12")):
        v[key] = fmt_dec(L["I"][i, j], 4)
    v["Ixx-pt"] = fmt_dec(L["I_point"][0, 0], 4)
    v["Ixx-own"] = fmt_dec(L["I_own"][0, 0], 4)
    v["Ixx-ratio"] = fmt_dec(num(v["Ixx-L"]) / num(v["Ixx-pt"]), 1)     # the page's chain, from its printed operands
    close_to(num(v["Ixx-ratio"]), L["Ixx"] / L["I_point"][0, 0], 0.1, "the point-mass factor")
    own_l = 100.0 * num(v["Ixx-own"]) / num(v["Ixx-L"])          # the page's chain, from its printed operands
    close_to(own_l, 100.0 * L["own_share_xx"], 0.06, "the own share of the roll inertia")
    v["own-L"] = fmt_dec(own_l, 1)
    wp = [r for r in rows if r["name"] == "Wing panels"][0]
    v["wing-m"] = fmt_dec(wp["m"] / 1000.0, 3)
    v["b"] = fmt_dec(X.B, 2)
    v["wing-rod"] = fmt_dec(num(v["wing-m"]) * num(v["b"]) ** 2 / 12, 4)
    v["wing-rod-pct"] = fmt_dec(100.0 * num(v["wing-rod"]) / num(v["Ixx-L"]), 0)
    # a tapered wing with its mass in proportion to the chord: I = m (b/2)^2 (1/3 - k/4)/(1 - k/2), k = 1 - taper
    lam = GEO["taper"]
    v["taper"] = fmt_dec(lam, 1)
    kt = 1.0 - num(v["taper"])
    v["wing-taper"] = fmt_dec(num(v["wing-m"]) * (num(v["b"]) / 2.0) ** 2 * (1.0 / 3.0 - kt / 4.0) / (1.0 - kt / 2.0), 4)
    v["wing-taper-pct"] = fmt_dec(100.0 * (1.0 - num(v["wing-taper"]) / num(v["wing-rod"])), 1)
    yy = np.linspace(0.0, 1.0, 20001)               # check the closed form by integrating along the semi-span
    cc = 1.0 - kt * yy
    close_to(num(v["wing-m"]) * (num(v["b"]) / 2.0) ** 2 * np.trapezoid(cc * yy ** 2, yy) / np.trapezoid(cc, yy),
             num(v["wing-taper"]), 6e-5, "the tapered wing's roll inertia, closed form against the integral")
    assert num(v["wing-taper"]) < num(v["wing-rod"]), "taper takes mass from the tips"
    w, eps, k = principal()
    for i in range(3):
        v[f"P{i}"] = fmt_dec(w[i], 4)
    v["eps"] = fmt_dec(eps, 1)
    v["tan2e"] = fmt_dec(2.0 * num(v["Ixz-L"]) / (num(v["Izz-L"]) - num(v["Ixx-L"])), 3)
    close_to(0.5 * math.degrees(math.atan(num(v["tan2e"]))), eps, 0.05, "the tilt of the principal axis")
    v["plate"] = fmt_dec(num(v["Ixx-L"]) + num(v["Iyy-L"]) - num(v["Izz-L"]), 4)
    # the farthest mass from each axis through the center of gravity: the corners of the item boxes
    far = {}
    for r in rows:
        half = np.array(r["size"]) / 2000.0
        for sg in np.array(np.meshgrid([-1, 1], [-1, 1], [-1, 1])).T.reshape(-1, 3):
            d = np.array(r["pos"]) + sg * half - np.array(L["cg"])
            for j, (a, b_) in enumerate(((1, 2), (0, 2), (0, 1))):
                rr = math.hypot(d[a], d[b_])
                if rr > far.get(j, (0.0, ""))[0]:
                    far[j] = (rr, r["name"])
    assert [far[j][1] for j in range(3)] == ["Wing panels", "Vertical tail", "Fuselage, tailcone"], \
        "the farthest masses are the wing tip (roll), the top of the fin (pitch), and the end of the tailcone (yaw)"
    for j, a in enumerate("xyz"):
        v[f"far-{a}"] = fmt_dec(far[j][0], 3)
        assert L["k"][j] < far[j][0], "each radius of gyration is under the distance to the farthest mass"
    h = np.array([r["size"][2] for r in rows]) / 1000.0
    mz = np.array([r["m"] for r in rows]) / 1000.0
    zz = np.array([r["pos"][2] for r in rows]) - L["cg"][2]
    close_to(2.0 * float(np.sum(mz * (zz ** 2 + h ** 2 / 12))), L["Ixx"] + L["Iyy"] - L["Izz"], 1e-12,
             "I_xx + I_yy - I_zz = 2 sum m (z^2 + h^2/12)")
    # ---- Ixz: the same in the two frames; the items that make it
    rows_, pt_, own, tot = contributions()
    m = np.array([r["m"] for r in rows_]) / 1000.0
    d = np.array([r["pos"] for r in rows_]) - np.array(L["cg"])
    ixz_layout = float(np.sum(m * d[:, 0] * d[:, 2]))
    close_to(ixz_layout, L["Ixz"], 1e-12, "I_xz is the same in layout and body axes")
    xz = sorted(zip(m * d[:, 0] * d[:, 2], [r["name"] for r in rows_]))
    assert {n_ for _, n_ in xz[-2:]} == {"Vertical tail", "Nose gear"} and {n_ for _, n_ in xz[:2]} == {"Keel", "Main gear"}, \
        "I_xz: the vertical tail and the nose gear add most, the keel and the main gear take most away"
    ixy_layout = float(np.sum(m * d[:, 0] * d[:, 1]))
    close_to(ixy_layout, -L["Ixy"], 1e-12, "I_xy changes sign")
    # ---- the largest contributors
    # the table of the largest contributors gives each item's share of each moment of inertia, in
    # percent, one decimal; its last row is the three moments in kg m^2 (the keys Ixx-L, Iyy-L, Izz-L)
    order = np.argsort(-tot[:, 2])[:N_CONTRIB]
    rest = np.setdiff1d(np.arange(len(rows_)), order)
    for j, a in enumerate("xyz"):
        close_to(float(tot[:, j].sum()), float(L["I"][j, j]), 1e-12, f"the contributions add up to I_{a}{a}")
        col = [100.0 * tot[i, j] / L["I"][j, j] for i in order] + [100.0 * tot[rest, j].sum() / L["I"][j, j]]
        for n_, s in enumerate(col[:-1]):
            v[f"c{n_}-I{a}"] = fmt_dec(s, 1)
        v[f"rest-I{a}"] = fmt_dec(col[-1], 1)
        assert abs(sum(num(fmt_dec(s, 1)) for s in col) - 100.0) <= 0.05 * len(col), "the printed shares add up to 100 within rounding"
    for n_, i in enumerate(order):
        v[f"c{n_}-m"] = fmt_dec(rows_[i]["m"], 1)
    v["rest-m"] = fmt_dec(sum(rows_[i]["m"] for i in rest), 1)
    v["rest-n"] = str(len(rest))
    return v


# ================================================================================ figures
def _ruler(ax, z, x1=1.05, fs=FS_SMALL):
    """The position axis of Chapter 7's views (ticks every 0.1 m, numbers every 0.2 m), with one
    decimal on every number, the zero included. Returns the number labels."""
    ax.plot([0.0, x1], [z, z], color=INK, lw=LW_THIN, zorder=2, solid_capstyle="butt")
    out = []
    for k in range(0, 11):
        x = 0.1 * k
        long_ = k % 2 == 0
        ax.plot([x, x], [z, z - (0.012 if long_ else 0.007)], color=INK, lw=LW_THIN, zorder=2)
        if long_:
            out.append(text(ax, (x, z - 0.012), f"{x:.1f}", direction=-90, dist=2, fs=fs, backing=False))
    return out


R_KEY = (100.0, 500.0)          # g, the two discs of the key


def disc_r(ax, m_g):
    """Radius (data) of an item's disc: area proportional to its mass, 760 g at 15 pt."""
    return pt(ax, 15.0) * math.sqrt(m_g / 760.0)


def cg_layout():
    """The example from the left side with every item as a disc of area proportional to its mass."""
    v = _printed()
    mp = X.mass_properties()
    L = mp["Loaded"]
    fig, ax = canvas(6.5, xlim=(-0.17, 1.10), ylim=(-0.43, 0.385))
    side(ax, PROP["D_prop"], hinges=False)
    n_before = len(ax.patches)
    z_side = max(pa.get_zorder() for pa in ax.patches)
    contacts = draw_gear(ax)
    rows = sorted(mp["rows"], key=lambda r: -r["m"])
    for r in rows:
        x, _, z = r["pos"]
        ax.add_patch(Circle((x, z), disc_r(ax, r["m"]), fc=GOLD, ec=INK, lw=0.7, alpha=0.75, zorder=6.0))
    # the center of gravity, camera on board, on a vertical line down to its name
    xc, zc = L["cg"][0], L["cg"][2]
    zl = -0.265
    station = ax.plot([xc, xc], [zc, zl], color=INK, lw=0.8, ls=(0, (6.0, 2.0, 1.4, 2.0)), zorder=2.5)[0]
    ax.add_patch(Circle((xc, zc), pt(ax, 9.0), fc="white", ec="none", zorder=9.3))      # halo
    cg_mark(ax, (xc, zc), r=7.0, zorder=9.5)
    text(ax, (xc, zl), f"center of gravity, camera on board, $x$ = {v['x-L']} m", direction=0, dist=4, fs=FS_SMALL,
         backing=False)
    # names of the five heaviest items, on short leaders
    names = {"Wing panels": ((0.52, 0.20), "wing panels"), "Camera": ((0.22, -0.16), "camera"),
             "Fuselage, front": ((0.17, 0.27), "fuselage, front part"), "Battery": ((0.08, 0.17), "battery"),
             "Fuselage, tailcone": ((0.84, -0.13), "tailcone")}
    for r in mp["rows"]:
        if r["name"] in names:
            at, s_ = names[r["name"]]
            callout(ax, (r["pos"][0], r["pos"][2]), s_, at=at, fs=FS_SMALL, backing=False,
                    gap=disc_r(ax, r["m"]) / pt(ax, 1.0) + 1.0)
    # the key of the disc sizes, above the wing
    ky = 0.33
    for i, m in enumerate(R_KEY):
        cx = 0.50 + 0.16 * i
        ax.add_patch(Circle((cx, ky), disc_r(ax, m), fc=GOLD, ec=INK, lw=0.7, alpha=0.75, zorder=6.0))
        text(ax, (cx + disc_r(ax, m), ky), f"{m:.0f} g", direction=0, dist=3, fs=FS_SMALL, backing=False)
    text(ax, (0.50 - disc_r(ax, R_KEY[0]), ky), "disc area is mass:", direction=180, dist=5, fs=FS_SMALL, backing=False)
    nums = _ruler(ax, -0.33, x1=1.05, fs=FS_SMALL)
    text(ax, (0.525, -0.33), "Position $x$ from the nose, m", direction=-90, dist=19, fs=FS_SMALL, backing=False)
    close_to(disc_r(ax, 700.0) ** 2 / disc_r(ax, 350.0) ** 2, 2.0, 1e-9, "disc area in proportion to mass")
    close_to(station.get_xdata()[0], num(v["x-L"]), 6e-5, "the station line of the center of gravity at its printed x")
    hz = [r for r in mp["rows"] if r["name"] == "Horizontal tail"][0]
    assert hz["pos"][2] == 0.0, "the horizontal tail on the fuselage centerline, where the side view draws it"
    assert zl + pt(ax, 8.0) < X.Z_GROUND, "the name of the center of gravity is below the wheels"
    # the gear of page 8.3: the main leg from its root on the side of the fuselage, over the fuselage
    legs = [ln for ln in ax.lines if np.allclose(ln.get_xdata(), X.GEAR["x_m"]) and len(ln.get_xdata()) == 2]
    assert legs and max(legs[0].get_ydata()) == X.GEAR["z_root_m"] and legs[0].get_zorder() > z_side, \
        "the main leg starts at its side root, drawn over the fuselage"
    assert len(ax.patches) - n_before >= 4 and contacts["main"][1] == X.Z_GROUND, "two wheels, each with its hub"
    assert nums[0].get_text() == "0.0" and all("." in t.get_text() for t in nums), "one decimal on every number"
    trim_canvas(fig)
    save_figure(fig, "p86-cg-layout")


ROWS_CG = [("Static margin band", None), ("Camera on board, this page", ("Loaded", True)),
           ("Camera on board, Chapter 5", ("Loaded", False)), ("Camera removed, this page", ("Without payload", True)),
           ("Camera removed, Chapter 5", ("Without payload", False)), ("Neutral point", "np")]
MARK = {"Loaded": "s", "Without payload": "^"}       # the markers of Chapter 5 for the two loadings


def _no_grid(ax):
    assert not any(g.get_visible() for g in ax.get_xgridlines() + ax.get_ygridlines()), "no grid on a chart"


def cg_limits():
    """The two centers of gravity on the mean aerodynamic chord, the limits of the band and the
    neutral point."""
    v = _printed()
    mp = X.mass_properties()
    f_fwd, f_aft = limits_mac()
    fig, ax = data_axes(6.5, 3.4, grid=False)
    fig.subplots_adjust(left=0.36, right=0.975, bottom=0.17, top=0.81)
    n = len(ROWS_CG)
    ys = np.arange(n)[::-1].astype(float)
    ax.set_xlim(20.0, 50.0)
    ax.set_ylim(-0.6, n - 0.4)
    ax.set_xticks(np.arange(20, 51, 5))
    ax.set_yticks(ys, [r[0] for r in ROWS_CG])
    ax.set_xlabel("Position on the mean aerodynamic chord, %")
    for x, s in ((100 * f_fwd, f"forward limit,\n{v['fwd-pct']}%, SM {v['band-hi']}"),
                 (100 * f_aft, f"aft limit,\n{v['aft-pct']}%, SM {v['band-lo']}")):
        ax.plot([x, x], [-0.6, n - 0.4], zorder=2, **LIMIT_KW)
        text(ax, (x, n - 0.4), s, direction=90, dist=3, fs=FS_SMALL, color=STEEL, backing=False)
    for y, (name, what) in zip(ys, ROWS_CG):
        if what is None:
            ax.add_patch(Rectangle((100 * f_fwd, y - 0.25), 100 * (f_aft - f_fwd), 0.5, fc=PASS_FILL, ec=INK, lw=1.0,
                                   zorder=3))
            text(ax, (100 * f_aft, y), f"static margin {v['band-lo']} to {v['band-hi']}", direction=0, dist=6,
                 fs=FS_SMALL, backing=False)
        elif what == "np":
            ax.plot([100 * N5("x_np")], [y], "D", ms=MS_POINT + 1, color=INK, zorder=6)
            text(ax, (100 * N5("x_np"), y), v["xnp-pct"], direction=180, dist=8, fs=FS_SMALL)
        else:
            load, here = what
            f = mp[load]["cg_mac"] if here else GEO["x_cg"][0 if load == "Loaded" else 1]
            ax.plot([100 * f], [y], MARK[load], ms=MS_POINT + 1, mfc=INK, mec=INK, mew=1.4, zorder=6)
            s = v["pct-L" if load == "Loaded" else "pct-E"] if here else v["ch5-L" if load == "Loaded" else "ch5-E"]
            right = 100 * f_aft - 100 * f > 4.5 or f > f_aft      # the value to the right unless the aft limit is close
            text(ax, (100 * f, y), s, direction=0 if right else 180, dist=8, fs=FS_SMALL)
    for p in (mp["Loaded"], mp["Without payload"]):
        assert f_fwd <= p["cg_mac"] <= f_aft, "both centers of gravity are inside the band"
    band = [pa for pa in ax.patches if isinstance(pa, Rectangle)][0]
    close_to(band.get_x(), num(v["fwd-pct"]), 0.051, "the band starts at the printed forward limit")
    close_to(band.get_x() + band.get_width(), num(v["aft-pct"]), 0.051, "and ends at the printed aft limit")
    _no_grid(ax)
    save_figure(fig, "p86-cg-limits")


def _tornado_rows():
    mp = X.mass_properties()
    out = []
    for r in mp["rows"]:
        if r["group"] == "payload":
            continue
        u = UNCERTAINTY[source_kind(r)]
        lo = cg_shift(r["m"], r["pos"][0], dm=-u * r["m"]) / MAC * 100.0
        hi = cg_shift(r["m"], r["pos"][0], dm=u * r["m"]) / MAC * 100.0
        out.append(dict(name=r["name"], kind=source_kind(r), u=u, lo=lo, hi=hi, span=abs(hi - lo)))
    out.sort(key=lambda d: -d["span"])
    return out


def cg_sensitivity():
    """Shift of the center of gravity, camera on board, for the uncertainty of each item's mass."""
    v = _printed()
    rows = _tornado_rows()[:N_TORNADO]
    f_fwd, _ = limits_mac()
    L = X.mass_properties()["Loaded"]
    to_fwd = 100.0 * (f_fwd - L["cg_mac"])
    fig, ax = data_axes(6.5, 4.1, grid=False)
    fig.subplots_adjust(left=0.30, right=0.975, bottom=0.19, top=0.98)
    n = len(rows)
    ypos = np.arange(n)[::-1]
    for y, r in zip(ypos, rows):
        a, b = min(r["lo"], r["hi"]), max(r["lo"], r["hi"])
        ax.add_patch(Rectangle((a, y - 0.32), b - a, 0.64, fc=GOLD if r["kind"] == "estimate" else "white", ec=INK,
                               lw=1.0, zorder=3))
        ax.plot([0.0, 0.0], [y - 0.32, y + 0.32], color=INK, lw=1.0, zorder=4)
    lab = {"Fuselage, tailcone": "Tailcone", "Fuselage, front": "Fuselage, front part",
           "Firewall and motor mount": "Firewall and mount"}
    ax.set_yticks(ypos, [lab.get(r["name"], r["name"]) for r in rows])
    ax.set_ylim(-0.7, n - 0.3)
    x0 = math.floor(2.0 * (to_fwd - 0.2)) / 2.0   # the axis reaches past the forward limit, to a half unit
    assert x0 < to_fwd - 0.2 and x0 > to_fwd - 0.8, "room for the limit line, little empty axis"
    ax.set_xlim(x0, 2.5)
    ax.set_xticks(np.arange(math.ceil(x0), 2.01, 1.0))
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: "0" if abs(t) < 1e-9 else f"{t:.0f}".replace("-", "−")))
    ax.set_xlabel("Shift of the center of gravity, % of the mean\naerodynamic chord, aft positive")
    ax.plot([to_fwd, to_fwd], [-0.7, n - 0.3], zorder=5, **LIMIT_KW)
    text(ax, (to_fwd, 0.0), "forward limit", direction=0, dist=5, fs=FS_SMALL, color=STEEL)
    kinds = sorted({r["kind"] for r in rows}, key=lambda k: -UNCERTAINTY[k])
    for i, k in enumerate(kinds):                  # the key: a swatch of each fill, then its meaning
        yk = 1.25 - 0.9 * i
        ax.add_patch(Rectangle((1.05, yk - 0.25), 0.22, 0.5, fc=GOLD if k == "estimate" else "white", ec=INK, lw=1.0,
                               zorder=3))
        text(ax, (1.27, yk), f"{k}, ±{UNCERTAINTY[k] * 100:.0f}%", direction=0, dist=5, fs=FS_SMALL)
    top = rows[0]
    assert top["name"] == "Fuselage, tailcone" and to_fwd < min(top["lo"], top["hi"]), \
        "the tailcone has the widest bar, and it stops short of the forward limit"
    bars = [pa for pa in ax.patches if isinstance(pa, Rectangle) and pa.get_width() > 0.3]
    close_to(-min(b_.get_x() for b_ in bars), num(v["tc-shift-pct"]), 0.051, "the widest drawn bar ends at the printed shift")
    close_to(-min(top["lo"], top["hi"]), num(v["tc-shift-pct"]), 0.051, "the bar of the tailcone ends at the printed shift")
    _no_grid(ax)
    save_figure(fig, "p86-cg-sensitivity")


def _triad(ax, o, L, sx, sz, nx, nz):
    """Two axis arrows from o (data): x along sx (+1 aft, -1 forward), z along sz (+1 up, -1 down)."""
    ax_x = kind_arrow(ax, o, (o[0] + sx * L, o[1]), "axis")
    ax_z = kind_arrow(ax, o, (o[0], o[1] + sz * L), "axis")
    text(ax, (o[0] + sx * L, o[1]), nx, direction=0 if sx > 0 else -90, dist=4 if sx > 0 else 8, fs=FS_SMALL,
         backing=False)
    text(ax, (o[0], o[1] + sz * L), nz, direction=90 if sz > 0 else -90, dist=4, fs=FS_SMALL, backing=False)
    return ax_x, ax_z


def axes_frames():
    """Layout axes at the nose (x aft, z up) and body axes at the center of gravity (x forward, z down)."""
    L = X.mass_properties()["Loaded"]
    fig, ax = canvas(6.5, xlim=(-0.40, 1.10), ylim=(-0.21, 0.36))
    side(ax, PROP["D_prop"], hinges=False, lw=LW_DETAIL)
    o1 = np.array([-0.36, 0.06])
    ax1 = _triad(ax, o1, 0.10, 1, 1, "$x$, aft", "$z$, up")
    ry = pt(ax, 4.5)                               # y into the page: a circle with a cross
    ax.add_patch(Circle(tuple(o1), ry, fc="white", ec=INK, lw=1.0, zorder=8))
    d = ry / math.sqrt(2.0)
    for sx in (1, -1):
        ax.plot([o1[0] - d, o1[0] + d], [o1[1] - sx * d, o1[1] + sx * d], color=INK, lw=1.0, zorder=8.1)
    text(ax, tuple(o1), "$y$, into the page", direction=-90, dist=8, fs=FS_SMALL, backing=False)
    text(ax, (o1[0], 0.25), "layout axes: origin at the nose,\ndrawn beside the aircraft", direction=90, dist=0,
         fs=FS_SMALL, backing=False, ha="left")
    o2 = np.array([L["cg"][0], L["cg"][2]])
    ax2 = _triad(ax, o2, 0.12, -1, -1, "$x$, forward", "$z$, down")
    for (bx, bz), sx, sz in ((ax1, 1, 1), (ax2, -1, -1)):
        (x0, _), (x1, _) = bx._posA_posB
        (_, z0), (_, z1) = bz._posA_posB
        assert np.sign(x1 - x0) == sx and np.sign(z1 - z0) == sz, "the drawn axes point as named"
    cg_mark(ax, tuple(o2), zorder=9.5)
    text(ax, (o2[0], o2[1] - 0.12), "body axes: origin at\nthe center of gravity", direction=0, dist=40, fs=FS_SMALL,
         backing=False)
    trim_canvas(fig)
    save_figure(fig, "p86-axes")


def inertia_split():
    """The three moments of inertia, camera on board, as the point-mass part and the own-inertia part."""
    v = _printed()
    L = X.mass_properties()["Loaded"]
    fig, ax = data_axes(6.5, 2.9, grid=False)
    fig.subplots_adjust(left=0.17, right=0.97, bottom=0.21, top=0.97)
    names = [("Roll, $I_{xx}$", 0), ("Pitch, $I_{yy}$", 1), ("Yaw, $I_{zz}$", 2)]
    ypos = [2, 1, 0]
    for (lab, j), y in zip(names, ypos):
        a, b = L["I_point"][j, j], L["I_own"][j, j]
        ax.add_patch(Rectangle((0.0, y - 0.3), a, 0.6, fc="white", ec=INK, lw=1.0, zorder=3))
        ax.add_patch(Rectangle((a, y - 0.3), b, 0.6, fc=GOLD, ec=INK, lw=1.0, zorder=3))
        text(ax, (a + b, y), f"{fmt_dec(a + b, 4)}, own {fmt_dec(100 * b / (a + b), 0)}%", direction=0, dist=5,
             fs=FS_SMALL)
    ax.set_yticks(ypos, [n for n, _ in names])
    ax.set_ylim(-0.6, 2.6)
    ax.set_xlim(0.0, 0.40)
    ax.set_xticks(np.arange(0.0, 0.401, 0.05))
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: f"{t + 0.0:.2f}"))
    ax.set_xlabel("Moment of inertia about the center of gravity, kg·m²")
    a0, b0 = L["I_point"][2, 2], L["I_own"][2, 2]
    text(ax, (a0 / 2.0, 0.0), "point masses", fs=FS_SMALL, backing=False)
    text(ax, (a0 + b0 / 2.0, 0.0), "own inertia", fs=FS_SMALL, backing=False)
    roll = [pa for pa in ax.patches if isinstance(pa, Rectangle) and abs(pa.get_y() + 0.3 - 2.0) < 1e-9]
    close_to(max(pa.get_x() + pa.get_width() for pa in roll), num(v["Ixx-L"]), 6e-5, "the drawn roll bar ends at the printed I_xx")
    _no_grid(ax)
    save_figure(fig, "p86-inertia-split")


def make_all():
    cg_layout()
    cg_limits()
    cg_sensitivity()
    axes_frames()
    inertia_split()


# ===================================================================== printed values
# The lines of the budget of page 3.3 and the rows of the build-up that each one pays for
LINES = {
    "wing": ("Wing panels", "Wing spar", "Wing mount"),
    "tail": ("Horizontal tail", "Vertical tail"),
    "fuselage": ("Fuselage, front", "Fuselage, tailcone", "Keel", "Firewall and motor mount", "Battery tray and strap",
                 "Hatch", "Camera tray"),
    "gear": ("Nose gear", "Main gear"),
    "propulsion": ("Motor", "Propeller"),
    "avionics": ("Speed controller", "Power module", "Flight controller", "Receiver", "GPS unit", "Airspeed sensor",
                 "Pitot probe", "Right aileron servo", "Left aileron servo", "Elevator servo", "Rudder servo"),
    "wiring": ("Wiring",),
    "hardware": ("Hardware and glue",),
}
PRICE = dict(tube=30, wood=8)                   # dollars (invented)
PLAN = dict(A=(7, ""), B=(3, "A"), C=(4, "A"), D=(2, "C"), E=(3, "D"), F=(1, "BE"))    # days, what must be ready first (invented)
SAMPLE = 0.40                                   # m between the supports of the bending test


def _budget():
    """The build-up against the budget of Chapter 3, line by line; the two spar concepts by price; the
    longest chain of the building plan; the force of the bending test."""
    import json
    base = Path(X.__file__).resolve().parents[1]
    c3 = json.loads((base / "chapter_3" / "values.json").read_text(encoding="utf-8"))["takeoff-weight"]
    c82 = json.loads((base / "chapter_8" / "values.json").read_text(encoding="utf-8"))["wing-and-tail"]
    rows = {r["name"]: r for r in X.mass_properties()["rows"]}
    v, used, over = {}, 0.0, 0.0
    names = [n for line in LINES.values() for n in line]
    assert sorted(names) == sorted(n for n, r in rows.items() if r["group"] not in EMPTY_OUT), "each row is in one line"
    for k, line in LINES.items():
        m = sum(rows[n]["m"] for n in line)
        used += m
        b = num(c3[f"budget-{k}"])
        v[f"bu-b-{k}"] = c3[f"budget-{k}"]
        v[f"bu-m-{k}"] = fmt_dec(m, 1)
        d = num(v[f"bu-m-{k}"]) - b
        over += d
        v[f"bu-d-{k}"] = ("+" if d > 0 else "−") + fmt_dec(abs(d), 1)
    v["bu-over"] = fmt_dec(over, 0)
    v["bu-reserve"] = c3["budget-reserve"]
    v["bu-left"] = fmt_dec(num(c3["budget-reserve"]) - num(v["bu-over"]), 0)
    assert v["bu-left"] == _printed()["We-diff-g"], "the reserve that is left is the difference to the empty mass of Chapter 3"
    est = sum(r["m"] for r in rows.values() if r["group"] not in EMPTY_OUT and source_kind(r) == "estimate")
    v["bu-est"] = fmt_dec(est, 0)
    v["bu-left-pct"] = fmt_dec(100.0 * num(v["bu-left"]) / est, 1)
    # the two spars of page 8.2
    v["pr-tube"], v["pr-wood"] = str(PRICE["tube"]), str(PRICE["wood"])
    v["pr-m-tube"], v["pr-m-wood"] = fmt_dec(rows["Wing spar"]["m"], 0), c82["cc-m"]
    v["pr-dm"] = fmt_dec(num(v["pr-m-wood"]) - num(v["pr-m-tube"]), 0)
    v["pr-d"] = str(PRICE["tube"] - PRICE["wood"])
    v["pr-per-g"] = fmt_dec(num(v["pr-d"]) / num(v["pr-dm"]), 0)
    # the plan
    end = {}
    for k, (d, need) in PLAN.items():
        end[k] = d + max([end[n] for n in need], default=0)
        v[f"pl-{k}"] = str(d)
    v["pl-total"] = str(end["F"])
    v["pl-wing"] = str(end["B"] + PLAN["F"][0])
    v["pl-slack"] = str(end["E"] - end["B"])
    # the bending test of a sample of the spar on two supports
    v["bt-L"] = fmt_dec(SAMPLE, 2)
    v["bt-M"] = fmt_dec(1.5 * num(c82["M0-4"]), 2)
    v["bt-F"] = fmt_dec(4.0 * num(v["bt-M"]) / SAMPLE, 0)
    v["bt-kg"] = fmt_dec(num(v["bt-F"]) / 9.81, 0)
    return v


def values():
    """Every number page 8.6 prints."""
    v = {**_printed(), **_budget()}
    for k, val in v.items():
        record(TAG, k, val)
    if os.environ.get("TABLES"):
        rows = X.mass_properties()["rows"]
        for i, r in enumerate(rows):
            print(f"| {r['name']} | {r['group']} | {v[f'r{i}-m']} | {v[f'r{i}-x']} | {v[f'r{i}-y']} | {v[f'r{i}-z']} | "
                  f"{source_text(r['source'])} |")
        rows_, pt_, own, tot = contributions()
        order = np.argsort(-tot[:, 2])[:N_CONTRIB]
        for n_, i in enumerate(order):
            print(f"| {rows_[i]['name']} | {v[f'c{n_}-m']} | {v[f'c{n_}-Ix']} | {v[f'c{n_}-Iy']} | {v[f'c{n_}-Iz']} |")
        print({k: val for k, val in v.items() if not k.startswith(("r", "c"))})

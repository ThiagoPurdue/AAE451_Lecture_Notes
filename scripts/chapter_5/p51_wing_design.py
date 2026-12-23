"""Figures and values of 5.1 Wing design (notes/chapter-5/wing-design.md).

The planform of the invented survey aircraft, three airfoil sections from the NACA
four-digit equation, the published section data of eight airfoils (chapter_5/example.py,
AIRFOILS), a weighted decision matrix on that data with invented weights, and the two
relations for the lift-curve slope of a finite wing. The aircraft and the weights are
invented for these notes; none is a given of the course RFP or a value of an aircraft
designed for it.

values() records each printed step. A later step uses the digits printed before it
(scripts/check_chains.py checks this on the page).
"""
import os

from matplotlib.patches import Polygon

from chapter_5.style import *
from chapter_5.example import (AIRFOILS, AIRFOIL_COLS, AIRFOIL_RE, GEO, SEC, B, N, num, chord, slope_lifting_line,
                               slope_helmbold, tail_lift)
from chapter_5.drawing5 import wing_points
from chapter_2.drawing2 import naca4
from chapter_2.example import EX

TAG = "p51"
SECTIONS = [("0009", "NACA 0009: symmetric, 9% thick"), ("2412", "NACA 2412: 2% camber, 12% thick"),
            ("4415", "NACA 4415: 4% camber, 15% thick")]
# the criteria of the example's airfoil trade: (column, weight, higher is better). Invented weights.
TRADE = [("Clmax", 0.40, True), ("Cm0", 0.30, True), ("Cdmin", 0.30, False)]
# the same matrix with the section lift-to-drag ratio as a fourth criterion (the sensitivity check)
TRADE_4 = [("Clmax", 0.35, True), ("LDmax", 0.25, True), ("Cm0", 0.20, True), ("Cdmin", 0.20, False)]
K_3D = 0.9                  # wing maximum lift coefficient over the section's, unswept wing of high aspect ratio
SPEEDS = [("stall", "V_s"), ("survey", "V_turn"), ("cruise", "V_cr")]
COL_FMT = dict(Cl0=2, Cm0=3, Cla=2, Clmax=2, stall=1, LDmax=1, Cdmin=4)


def _col(name):
    return np.array([AIRFOILS[a][AIRFOIL_COLS.index(name)] for a in AIRFOILS])


def _trade(criteria):
    """Scaled value of each airfoil on each criterion (0 = worst candidate, 1 = best), as printed
    with two decimals, and the weighted total from those printed digits."""
    names = list(AIRFOILS)
    out = {a: {} for a in names}
    for col, w, high in criteria:
        x = _col(col)
        s = (x - x.min()) / (x.max() - x.min())
        s = s if high else 1.0 - s
        for a, val in zip(names, s):
            out[a][col] = fmt_dec(float(val), 2)
    raw = sum(w * ((_col(col) - _col(col).min()) / (_col(col).max() - _col(col).min()) if high
                   else 1.0 - (_col(col) - _col(col).min()) / (_col(col).max() - _col(col).min()))
              for col, w, high in criteria)
    for a, r in zip(names, raw):
        out[a]["total"] = fmt_dec(sum(w * num(out[a][col]) for col, w, _ in criteria), 2)
        out[a]["raw"] = float(r)
    return out


def _rank(tr):
    """Order by the printed total; two candidates with the same printed total by the unrounded one."""
    return sorted(tr, key=lambda a: (-num(tr[a]["total"]), -tr[a]["raw"]))


def _printed():
    """The printed chain of the page."""
    g, x, v = GEO, EX, {}
    for k in ("W0", "WS", "S", "AR", "b", "taper", "cr", "ct", "mac", "y_mac", "cla", "e", "aW", "aT", "AR_t"):
        v[k] = B[k]
    # Reynolds number on the mean aerodynamic chord at three speeds, to three figures
    v["nu"] = "1.46"
    for name, key in SPEEDS:
        v[f"V-{name}"] = str(x[key])
        v[f"Re-{name}"] = fmt_dec(float(f"{x[key] * N('mac') / g['nu']:.3g}"), 0)
    assert v["Re-cruise"] == B["Re-wing"], "the cruise Reynolds number is the one of the drag build-up"
    v["Re-data"] = fmt_dec(AIRFOIL_RE, 0)
    # the trade
    for col, w, _ in TRADE:
        v[f"w-{col}"] = fmt_dec(w, 2)
    for col, w, _ in TRADE_4:
        v[f"w4-{col}"] = fmt_dec(w, 2)
    tr = _trade(TRADE)
    for i, a in enumerate(AIRFOILS):
        for col, _, _ in TRADE:
            v[f"s-{i}-{col}"] = tr[a][col]
        v[f"s-{i}-total"] = tr[a]["total"]
    order = _rank(tr)
    v["first"], v["second"] = order[0], order[1]
    v["gap"] = fmt_dec(num(tr[order[0]]["total"]) - num(tr[order[1]]["total"]), 2)
    v["first-4"] = _rank(_trade(TRADE_4))[0]
    # does the section give the maximum lift coefficient the constraint diagram assumed
    v["k3d"] = fmt_dec(K_3D, 1)
    v["CLmax"] = fmt_dec(x["CLmax"], 1)
    v["Clmax-sec"] = fmt_dec(SEC["Clmax"], 2)
    v["CLmax-wing"] = fmt_dec(K_3D * SEC["Clmax"], 2)
    second = dict(zip(AIRFOIL_COLS, AIRFOILS[order[1]]))
    v["Clmax-second"] = fmt_dec(second["Clmax"], 2)
    v["CLmax-second"] = fmt_dec(K_3D * second["Clmax"], 2)
    v["Clmax-need"] = fmt_dec(x["CLmax"] / K_3D, 2)
    v["tc-pct"] = fmt_dec(100.0 * g["tc"], 0)
    ld = _col("LDmax")
    v["ld-lo"], v["ld-hi"] = fmt_dec(float(ld.min()), 0), fmt_dec(float(ld.max()), 0)
    # the moment the three high-lift sections carry, against the others
    cm = _col("Cm0")
    hi = cm < -0.2
    v["cm-ratio-lo"] = fmt_dec(abs(cm[hi]).min() / abs(cm[~hi]).max(), 1)
    v["cm-ratio-hi"] = fmt_dec(abs(cm[hi]).max() / abs(cm[~hi]).min(), 1)
    # lift-curve slope: lifting line at the tail's aspect ratio, for the comparison in the text
    v["two-pi"] = fmt_dec(2.0 * math.pi, 2)
    v["LL-tail"] = fmt_dec(slope_lifting_line(2.0 * math.pi, g["AR_t"], 1.0), 2)
    v["slope-loss"] = fmt_dec(100.0 * (1.0 - N("aW") / N("cla")), 0)
    # published: induced drag of a straight-tapered and of a rectangular wing over the elliptical wing's
    # (Raymer, 2018, Chapter 4), and the aspect ratio above which lifting-line theory holds (Anderson, 2017)
    v["taper-best"], v["taper-best-pct"], v["rect-pct"], v["AR-LL"] = "0.45", "1", "7", "4"
    # what the lift-slope figure shows, for its alt text (section slope of 2 pi, span efficiency of 1)
    a0 = 2.0 * math.pi
    v["alt-helm-10"] = fmt_dec(slope_helmbold(a0, 10.0), 1)
    v["alt-ll-10"] = fmt_dec(slope_lifting_line(a0, 10.0, 1.0), 1)
    v["alt-aV"] = fmt_dec(slope_helmbold(a0, g["AR_v"]), 1)
    v["alt-aT"] = fmt_dec(slope_helmbold(a0, g["AR_t"]), 1)
    v["alt-aW"] = fmt_dec(N("aW"), 1)
    return v


SPAN_AR = (5.0, EX["AR"], 8.0)      # the aspect ratios of the span table, at the wing area of the example
WASHOUT, SWEEP = 2.0, 5.0           # deg, examples of twist and sweep (invented)


def _span():
    """What the span costs the spar, the lift of the tail at the maximum lift, and the shift that twist
    and sweep make: each step from the printed digits before it."""
    v, g = {}, GEO
    S, lam, tc = N("S"), g["taper"], g["tc"]
    b0, cr0 = N("b"), N("cr")
    for ar in SPAN_AR:
        k = fmt_dec(ar, 1)
        v[f"span-b-{k}"] = fmt_dec(math.sqrt(ar * S), 2)
        v[f"span-cr-{k}"] = fmt_dec(2.0 * S / (num(v[f"span-b-{k}"]) * (1.0 + lam)), 3)
        v[f"span-h-{k}"] = fmt_dec(1000.0 * tc * num(v[f"span-cr-{k}"]), 0)
        v[f"span-k-{k}"] = fmt_dec(1.0 / (math.pi * N("e") * ar), 4)
        v[f"span-m-{k}"] = fmt_dec((ar / EX["AR"]) ** 1.5, 2)
        v[f"span-tube-{k}"] = fmt_dec(ar / EX["AR"], 2)
    assert v["span-b-6.5"] == B["b"] and v["span-cr-6.5"] == B["cr"], "the middle row is the example"
    # b^3 at a fixed area is AR^1.5: from the geometry itself
    for ar in SPAN_AR:
        b, cr = math.sqrt(ar * S), 2.0 * S / (math.sqrt(ar * S) * (1.0 + lam))
        close_to((b / b0) ** 2 / (cr / cr0), (ar / EX["AR"]) ** 1.5, 0.01, "b^2/h follows AR^1.5", rel=True)
    # the moment arm of the lift of one half wing with an elliptical distribution, share of the half-span
    y = np.linspace(0.0, 1.0, 200001)
    l = np.sqrt(1.0 - y ** 2)
    arm = float(np.trapezoid(l * y, y) / np.trapezoid(l, y))
    close_to(arm, 4.0 / (3.0 * math.pi), 1e-4, "centroid of an elliptical load")
    v["arm"] = fmt_dec(arm, 2)
    # from the wing to the aircraft: the tail download at the maximum lift (page 5.4)
    clt = abs(float(tail_lift(EX["CLmax"], GEO["x_cg"][0])))
    v["CLT-max"] = fmt_dec(clt, 3)
    v["St_S"] = fmt_dec(g["St_S"], 2)
    v["dCL-tail"] = fmt_dec(num(v["St_S"]) * num(v["CLT-max"]), 3)
    v["CLmax-ac"] = fmt_dec(num(fmt_dec(K_3D * SEC["Clmax"], 2)) - num(v["dCL-tail"]), 2)
    assert num(v["CLmax-ac"]) >= EX["CLmax"]
    # twist and sweep, both at the mean aerodynamic chord
    v["washout"], v["sweep"] = fmt_dec(WASHOUT, 0), fmt_dec(SWEEP, 0)
    v["y-share"] = fmt_dec((1.0 + 2.0 * lam) / (3.0 * (1.0 + lam)), 2)
    eta = np.linspace(0.0, 1.0, 20001)
    c = 1.0 - (1.0 - lam) * eta
    close_to(float(np.trapezoid(eta * c, eta) / np.trapezoid(c, eta)), (1.0 + 2.0 * lam) / (3.0 * (1.0 + lam)), 1e-6,
             "the area-weighted mean of a linear twist is the twist at the mean aerodynamic chord")
    v["washout-mean"] = fmt_dec(WASHOUT * num(v["y-share"]), 1)
    v["sweep-shift"] = fmt_dec(N("y_mac") * math.tan(math.radians(SWEEP)), 3)
    v["sweep-pct"] = fmt_dec(100.0 * num(v["sweep-shift"]) / N("mac"), 0)
    return v


# ============================================================================== figures
def planform():
    """The wing of the example from above, to scale: span, root, tip and mean aerodynamic chord."""
    v = _printed()
    h, cr, ct, mac, ym = N("b") / 2.0, N("cr"), N("ct"), N("mac"), N("y_mac")
    fig, ax = canvas(6.5, xlim=(-0.86, 0.90), ylim=(-0.46, 0.24))
    # screen: spanwise station to the right, aft down; the quarter-chord line lies on y = 0
    wing = wing_points()
    xy = np.column_stack([wing[:, 1], -(wing[:, 0] - GEO["x_qc"])])
    ax.add_patch(opaque(Polygon(xy, closed=True, fc=PART_FILL, ec=INK, lw=LW_OUTLINE, joinstyle="round", zorder=3)))
    le = lambda y: 0.25 * float(chord(y))      # noqa: E731
    te = lambda y: -0.75 * float(chord(y))     # noqa: E731
    ax.plot([-h, -0.03], [0.0, 0.0], zorder=4, **line_kw("boundary"))
    ax.plot([0.03, h], [0.0, 0.0], zorder=4, **line_kw("boundary"))
    text(ax, (-0.47, 0.0), "quarter-chord line", direction=-90, dist=6, fs=FS_SMALL, color=text_color("boundary"))
    # root chord, on the centerline
    arrow(ax, (0.0, te(0.0)), (0.0, le(0.0)), lw=LW_THIN, head="small", both=True, zorder=6)
    text(ax, (0.0, -0.105), f"root chord,\n$c_r$ = {v['cr']} m", direction=180, dist=8, fs=FS_SMALL, ha="right")
    # the mean aerodynamic chord on the right half
    ax.plot([ym, ym], [te(ym), le(ym)], color=SERIES[0], lw=LW_MAIN, zorder=5, solid_capstyle="butt")
    text(ax, (ym, te(ym)), f"mean aerodynamic\nchord, $\\bar{{c}}$ = {v['mac']} m", direction=-90, dist=9, fs=FS_SMALL,
         ha="left", offset=(-8, 0))
    dimension(ax, (0.0, le(0.0)), (ym, le(0.0)), f"$\\bar{{y}}$ = {v['y_mac']} m", offset=0.05, fs=FS_SMALL)
    dimension(ax, (-h, te(0.0)), (h, te(0.0)), f"wingspan, $b$ = {v['b']} m", offset=-0.16, label_side=-1, fs=FS_SMALL)
    dimension(ax, (h, te(h)), (h, le(h)), None, offset=-0.04, fs=FS_SMALL)
    text(ax, (h + 0.04, le(h)), f"tip chord,\n$c_t$ = {v['ct']} m", direction=90, dist=9, fs=FS_SMALL, ha="right")
    # which way the wing flies, and its two edges
    arrow(ax, (-0.66, 0.105), (-0.66, 0.205), color=SERIES[0], lw=LW_ARROW, zorder=6)
    text(ax, (-0.66, 0.155), "direction\nof flight", direction=0, dist=8, fs=FS_SMALL, ha="left", color=text_color(0))
    ye = -0.40
    callout(ax, (ye, le(ye)), "leading edge", at=(-0.33, 0.13), ha="left", fs=FS_SMALL, color=STEEL)
    callout(ax, (ye, te(ye)), "trailing edge", at=(-0.33, -0.25), ha="left", fs=FS_SMALL, color=STEEL)
    area = 0.5 * 2.0 * h * (cr + ct)
    close_to(area, N("S"), 0.002, "the drawn planform has the printed wing area")
    close_to(float(chord(ym)), mac, 0.0006, "the chord at the drawn station is the mean aerodynamic chord")
    close_to(ct / cr, GEO["taper"], 0.003, "the drawn taper ratio")
    trim_canvas(fig)
    save_figure(fig, "p51-planform")


def airfoils():
    """Three sections from the NACA four-digit equation, with their chord and camber lines."""
    fig, ax = canvas(5.6, xlim=(-0.08, 1.08), ylim=(-0.92, 0.26))
    dz = 0.37
    for i, (code, name) in enumerate(SECTIONS):
        o = naca4(code, n=80)
        z0 = -i * dz
        ax.add_patch(opaque(Polygon(o + np.array([0.0, z0]), closed=True, fc=PART_FILL, ec=INK, lw=LW_OUTLINE,
                                    joinstyle="round", zorder=3)))
        n = len(o) // 2 + 1
        upper, lower = o[:n][::-1], o[n - 1:]
        camber = 0.5 * (upper[:, 1] + lower[:, 1])
        ax.plot([0.0, 1.0], [z0, z0], color=GRAY, lw=LW_THIN, zorder=4)
        if int(code[0]):
            ax.plot(upper[:, 0], z0 + camber, zorder=5, **line_kw(1, linewidth=1.4))
        text(ax, (0.0, z0 + 0.15), name, direction=0, dist=0, fs=FS_SMALL, ha="left")
        m = int(code[0]) / 100.0
        close_to(float(camber.max()), m, 0.0005, f"NACA {code}: the drawn camber is the one its number gives")
        close_to(float((upper[:, 1] - lower[:, 1]).max()), int(code[2:]) / 100.0, 0.0015,
                 f"NACA {code}: the drawn thickness is the one its number gives")
        if code == "4415":
            j = int(np.argmin(np.abs(upper[:, 0] - 0.62)))
            callout(ax, (upper[j, 0], z0 + camber[j]), "camber line", at=(0.74, z0 + 0.15), ha="left", fs=FS_SMALL,
                    color=text_color(1))
            callout(ax, (0.50, z0), "chord line", at=(0.60, z0 - 0.13), ha="left", fs=FS_SMALL, color=STEEL)
    trim_canvas(fig)
    save_figure(fig, "p51-airfoils")


def airfoil_data():
    """Maximum lift coefficient against the pitching moment coefficient of the eight sections."""
    cm, cl = _col("Cm0"), _col("Clmax")
    names = list(AIRFOILS)
    fig, ax = data_axes(6.5, 4.2)
    fig.subplots_adjust(left=0.10, right=0.975, bottom=0.13, top=0.97)
    ax.set_xlim(-0.30, 0.0); ax.set_ylim(1.0, 2.5)
    ax.set_xticks([-0.30, -0.25, -0.20, -0.15, -0.10, -0.05, 0.0])
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: "0" if abs(t) < 1e-9 else f"{t:.2f}".replace("-", "−")))
    ax.set_yticks([1.0, 1.5, 2.0, 2.5])
    ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f"))
    ax.set_xlabel("Pitching moment coefficient at zero angle of attack, $C_{m,0}$")
    ax.set_ylabel("Maximum lift coefficient, $C_{l,\\mathrm{max}}$")
    chosen = GEO["airfoil"]
    for a, x_, y_ in zip(names, cm, cl):
        if a == chosen:
            ax.plot([x_], [y_], "D", ms=MS_POINT, color=INK, zorder=8)
        else:
            ax.plot([x_], [y_], "o", ms=MS_POINT, mfc="white", mec=INK, mew=1.5, zorder=8)
    place = {"Selig S1223": (90, 8, None), "Eppler E423": (30, 9, "left"), "Selig S1210": (-90, 9, None),
             "Eppler 205": (-20, 9, "left"), "NACA 2412": (15, 9, "left"), "SD7062": (90, 9, None),
             "Clark Y": (180, 9, "right"), "MH 32": (-140, 9, "right")}
    for a, x_, y_ in zip(names, cm, cl):
        d, dist, ha = place[a]
        text(ax, (x_, y_), a + (", the example" if a == chosen else ""), direction=d, dist=dist, fs=FS_SMALL, ha=ha)
    text(ax, (-0.180, 2.26), "high lift,\nlarge nose-down moment", fs=FS_SMALL, color=STEEL, ha="center")
    text(ax, (-0.168, 1.56), "moderate lift,\nsmall moment", fs=FS_SMALL, color=STEEL, ha="center")
    hi = cm < -0.2
    assert cl[hi].min() > cl[~hi].max(), "the three sections with the large moment have the three highest maximum lift coefficients"
    assert abs(cm[hi]).min() > 2.5 * abs(cm[~hi]).max()
    save_figure(fig, "p51-airfoil-data")


def lift_slope():
    """Lift-curve slope of a finite wing against aspect ratio, for a section slope of 2 pi."""
    a0 = 2.0 * math.pi
    AR = np.linspace(0.01, 10.0, 500)
    helm = np.array([slope_helmbold(a0, a) for a in AR])
    ll = np.array([slope_lifting_line(a0, a, 1.0) for a in AR])
    slender = math.pi * AR / 2.0
    fig, ax = data_axes(6.5, 4.2)
    fig.subplots_adjust(left=0.095, right=0.975, bottom=0.13, top=0.97)
    ax.set_xlim(0.0, 10.0); ax.set_ylim(0.0, 7.0)
    ax.set_xticks([0, 2, 4, 6, 8, 10]); ax.set_yticks([0, 1, 2, 3, 4, 5, 6, 7])
    ax.set_xlabel("Aspect ratio")
    ax.set_ylabel("Lift-curve slope, per radian")
    ax.plot([0.0, 10.0], [a0, a0], zorder=3, **line_kw("boundary"))
    keep = slender <= 4.0
    ax.plot(AR[keep], slender[keep], zorder=3, **line_kw(3))
    ax.plot(AR, ll, zorder=4, **line_kw(1))
    ax.plot(AR, helm, zorder=5, **line_kw(0))
    text(ax, (7.6, a0), "section, $2\\pi$", direction=90, dist=5, fs=FS_SMALL, color=text_color("boundary"))
    label_curve(ax, AR, ll, 8.8, "lifting line\n(high aspect ratio)", 1, offset=(0, 22), fs=FS_SMALL)
    label_curve(ax, AR, helm, 8.6, "Helmbold\n(any aspect ratio)", 0, offset=(0, -24), fs=FS_SMALL)
    text(ax, (float(AR[keep][-1]), float(slender[keep][-1])), "slender wing", direction=90, dist=7, fs=FS_SMALL,
         color=text_color(3))
    # the tails on Helmbold's curve, the wing on the lifting-line curve: the relation the example uses for each
    for a, name, y in ((GEO["AR_v"], "vertical tail", slope_helmbold(a0, GEO["AR_v"])),
                       (GEO["AR_t"], "horizontal tail", slope_helmbold(a0, GEO["AR_t"])),
                       (EX["AR"], "wing", slope_lifting_line(a0, EX["AR"], 1.0))):
        ax.plot([a], [y], "o", ms=MS_POINT, color=INK, zorder=8)
        d = {"vertical tail": -40, "horizontal tail": -60, "wing": 100}[name]
        text(ax, (a, y), f"{name},\nAR {a:g}", direction=d, dist=9, fs=FS_SMALL, ha="left" if d < 0 else "center")
    close_to(slope_lifting_line(a0, EX["AR"], 1.0), N("aW"), 0.01, "the marked wing value is the printed wing slope, within 1%", rel=True)
    close_to(slope_helmbold(a0, GEO["AR_t"]), N("aT"), 0.005, "the marked tail value is the printed tail slope")
    assert np.all(helm <= ll + 1e-12) and np.all(ll < a0), "the any-aspect-ratio curve lies at or below the lifting line"
    i2 = int(np.argmin(np.abs(AR - 2.0)))
    close_to(float(ll[i2]), float(slender[i2]), 0.03, "the lifting line crosses the slender-wing limit at an aspect ratio of 2")
    close_to(float(helm[-1] / ll[-1]), 1.0, 0.03, "the two relations agree within 3% at an aspect ratio of 10")
    save_figure(fig, "p51-lift-slope")


def make_all():
    planform()
    airfoils()
    airfoil_data()
    lift_slope()


# ===================================================================== printed values
def values():
    """Every number page 5.1 prints."""
    v = _printed()
    for k, val in v.items():
        if k not in ("first", "second", "first-4"):
            record(TAG, k, val)
    for k, val in _span().items():
        record(TAG, k, val)
    # the published section data, as the table prints it
    for i, a in enumerate(AIRFOILS):
        for col, val in zip(AIRFOIL_COLS, AIRFOILS[a]):
            record(TAG, f"af-{i}-{col}", fmt_dec(val, COL_FMT[col], minus="−"))
    assert v["first"] == GEO["airfoil"], f"the example's airfoil leads its own trade, not {v['first']}"
    assert v["first-4"] != v["first"], "the fourth criterion changes the first place"
    assert num(v["CLmax-wing"]) >= EX["CLmax"] > num(v["CLmax-second"])
    print("   trade order:", _rank(_trade(TRADE)), "| with four criteria:", _rank(_trade(TRADE_4)))
    print("  ", {k: v[k] for k in ("Re-stall", "Re-survey", "Re-cruise", "gap", "CLmax-wing", "CLmax-second",
                                  "Clmax-need", "cm-ratio-lo", "cm-ratio-hi", "LL-tail", "slope-loss")})
    if os.environ.get("TABLES"):                      # the rows of the two tables, to paste into the page
        tr = _trade(TRADE)
        for a in AIRFOILS:
            print("| " + " | ".join([a] + [fmt_dec(val, COL_FMT[c], minus="−") for c, val in zip(AIRFOIL_COLS, AIRFOILS[a])]) + " |")
        for a in _rank(tr):
            print("| " + " | ".join([a] + [tr[a][c] for c, _, _ in TRADE] + [tr[a]["total"]]) + " |")

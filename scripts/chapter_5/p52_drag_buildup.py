"""Figures and values of 5.2 The drag build-up and the clean polar (notes/chapter-5/drag-buildup.md).

The parasite drag of the invented survey aircraft, component by component, its landing
gear from drag areas, its Oswald efficiency and its clean drag polar. The numbers are the
shared printed values of chapter_5/example.py (B); the aircraft is invented for these
notes, and none of it is a given of the course RFP or a value of an aircraft designed
for it. GEAR_AREAS is published data: drag area per frontal area of landing gear parts,
after Raymer (2018), Table 12.6, the rows the lecture uses.

values() records each printed step. A later step uses the digits printed before it
(scripts/check_chains.py checks this on the page).
"""
import os

from matplotlib.patches import FancyBboxPatch, Polygon, Rectangle

from chapter_5.style import *
from chapter_5.example import GEO, B, N, num, cf_turbulent, cf_laminar, cd_clean
from chapter_5.drawing5 import wing_points, strip_points, htail_points, fuselage_points, fin_line
from chapter_2.example import EX, k_of, ld_max

TAG = "p52"
COMPONENTS = [("wing", "Wing"), ("htail", "Horizontal tail"), ("vtail", "Vertical tail"), ("fuse", "Fuselage")]
GEAR_AREAS = [("Wheel and tire", "0.25"), ("Streamlined wheel and tire", "0.18"), ("Wheel and tire in a fairing", "0.13"),
              ("Streamlined strut", "0.05"), ("Round strut or wire", "0.30"), ("Flat spring leg", "1.40"),
              ("Fork or irregular fitting", "1.0 to 1.4")]
# interference factors: the lecture's three values, and two more tail layouts from the same source
Q_TABLE = [("High wing or mid wing", "1.0"), ("Low wing without fillets", "1.1 to 1.4"),
           ("One vertical tail, horizontal tail on the fuselage", "1.04 to 1.05"), ("V-tail", "1.03"), ("H-tail", "1.08")]
RE_TRANSITION = 5.0e5
RE_AXIS = (3.0e4, 5.0e6)     # the Reynolds number axis of the skin friction plot
E_USUAL = (0.70, 0.85)       # Oswald efficiency of complete aircraft, the range the lecture gives


def _printed():
    """The printed chain of the page: the shared values plus the ones only this page prints."""
    g, x = GEO, EX
    v = dict(B)
    v["tc"] = fmt_dec(g["tc"], 2); v["tc_t"] = fmt_dec(g["tc_t"], 2); v["xc_m"] = fmt_dec(g["xc_m"], 2)
    v["rho"] = fmt_dec(x["rho"], 3)
    v["S-mm2"] = fmt_dec(N("S") * 1e6, 0)
    v["Re-trans"] = "500,000"
    # the wing row, worked: covered area and laminar comparison
    v["covered"] = fmt_dec(g["d_f"] * N("cr"), 4)
    v["Cf-lam-wing"] = fmt_dec(cf_laminar(N("Re-wing")), 5)
    v["lam-share"] = fmt_dec(100.0 * num(v["Cf-lam-wing"]) / N("Cf-wing"), 0)
    # the gear items of the example: number, height and width in mm
    for i, (name, n, k, h, w) in enumerate(g["gear"]):
        v[f"gear-n-{i}"] = str(n); v[f"gear-h-{i}"] = fmt_dec(h * 1e3, 0); v[f"gear-w-{i}"] = fmt_dec(w * 1e3, 0)
    # shares of the total, in whole percent, and drag counts
    total = N("CD0-comp") + N("CD0-gear") + N("CD0-misc")
    items = [(k, N(f"CD0-{k}")) for k, _ in COMPONENTS] + [("gear", N("CD0-gear")), ("misc", N("CD0-misc"))]
    for k, val in items:
        v[f"pct-{k}"] = fmt_dec(100.0 * val / total, 0)
    assert 99 <= sum(num(v[f"pct-{k}"]) for k, _ in items) <= 101, "the printed shares add up to 100 within rounding"
    v["counts"] = fmt_dec(N("CD0") * 1e4, 0)
    v["counts-gear"] = fmt_dec(N("CD0-gear") * 1e4, 0)
    v["misc-lo"], v["misc-hi"] = "5", "10"
    # the clean polar: drag at the best lift-to-drag ratio, shares at cruise
    v["CD-LDmax"] = fmt_dec(2.0 * N("CD0"), 3)
    v["CDi-cr"] = fmt_dec(N("K") * N("CL_cr") ** 2, 4)
    v["pct-par-cr"] = fmt_dec(100.0 * N("CD0") / N("CD_cr"), 0)
    # against the assumptions of Chapter 2
    v["ch2-CD0"] = fmt_dec(x["CD0"], 3); v["ch2-e"] = fmt_dec(x["e"], 2)
    v["ch2-k"] = fmt(k_of(x), 4)
    v["ch2-LDmax"] = fmt_dec(1.0 / (2.0 * math.sqrt(num(v["ch2-k"]) * x["CD0"])), 2)
    v["e-lo"], v["e-hi"] = fmt_dec(E_USUAL[0], 2), fmt_dec(E_USUAL[1], 2)
    v["LDmax-e"] = fmt_dec(1.0 / (2.0 * math.sqrt(num(v["ch2-k"]) * N("CD0"))), 2)
    v["db"] = fmt_dec(g["d_f"] / N("b"), 3)
    v["cd0-above"] = fmt_dec(100.0 * (N("CD0") / x["CD0"] - 1.0), 0)
    v["Q-pct-lo"], v["Q-pct-hi"] = fmt_dec(100.0 * (1.1 - 1.0), 0), fmt_dec(100.0 * (1.4 - 1.0), 0)
    # the wire struts: their Reynolds number, and the drag coefficient the example takes for them
    wire = g["gear"][1][4]
    v["wire-mm"] = fmt_dec(wire * 1e3, 0)
    v["Re-wire"] = fmt_dec(float(f"{x['V_cr'] * wire / g['nu']:.2g}"), 0)
    v["cd-wire"] = fmt_dec(g["cd_wire"], 1)
    assert g["gear"][1][2] == g["gear"][2][2] == g["cd_wire"], "both struts take the wire value"
    assert g["cd_wire"] / num(GEAR_AREAS[4][1]) > 3.0, "more than three times the value of the table, as the page says"
    assert N("CD0-gear") > 2.0 * N("CD0-fuse"), "the landing gear has more than twice the drag of the fuselage, as the caption says"
    # numbers that only an alt text prints
    v["alt-cf-turb-lo"] = fmt_dec(cf_turbulent(RE_AXIS[0]), 4); v["alt-cf-turb-hi"] = fmt_dec(cf_turbulent(RE_AXIS[1]), 4)
    v["alt-cf-lam-lo"] = fmt_dec(cf_laminar(RE_AXIS[0]), 4); v["alt-cf-lam-hi"] = fmt_dec(cf_laminar(RE_AXIS[1]), 4)
    v["alt-cd-clmax"] = fmt_dec(float(cd_clean(x["CLmax"])), 3)
    return v


# ============================================================================== figures
def skin_friction():
    """Flat-plate skin friction coefficient against Reynolds number, with the four components."""
    v = _printed()
    Re = np.logspace(math.log10(RE_AXIS[0]), math.log10(RE_AXIS[1]), 300)
    turb = np.array([cf_turbulent(r) for r in Re])
    lam = np.array([cf_laminar(r) for r in Re])
    fig, ax = data_axes(6.5, 4.2)
    fig.subplots_adjust(left=0.12, right=0.975, bottom=0.13, top=0.97)
    ax.set_xscale("log")
    ax.set_xlim(*RE_AXIS); ax.set_ylim(0.0, 0.010)
    ax.set_xticks([3e4, 1e5, 3e5, 1e6, 3e6])
    ax.set_xticklabels(["30,000", "100,000", "300,000", "1,000,000", "3,000,000"])
    ax.xaxis.set_minor_formatter(mticker.NullFormatter())
    ax.set_yticks([0.0, 0.002, 0.004, 0.006, 0.008, 0.010])
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: "0" if t == 0 else f"{t:.3f}"))
    ax.set_xlabel("Reynolds number on the length of the part")
    ax.set_ylabel("Skin friction coefficient, $C_f$")
    ax.plot(Re, turb, zorder=4, **line_kw(0))
    ax.plot(Re, lam, zorder=4, **line_kw(1))
    ax.plot([RE_TRANSITION] * 2, [0.0, 0.010], zorder=2, **line_kw("boundary"))
    text(ax, (RE_TRANSITION, 0.0092), "transition\nnear 500,000", direction=0, dist=6, fs=FS_SMALL, ha="left",
         color=text_color("boundary"))
    label_curve(ax, Re, turb, 3.4e6, "turbulent", 0, offset=(0, 17), fs=FS_SMALL)
    label_curve(ax, Re, lam, 1.6e5, "laminar", 1, offset=(-22, -17), fs=FS_SMALL)
    at = dict(htail=(1.05e5, 0.0088), vtail=(2.2e5, 0.0090), wing=(4.05e5, 0.0074), fuse=(1.9e6, 0.0058))
    names = dict(htail="horizontal\ntail", vtail="vertical\ntail", wing="wing", fuse="fuselage")
    for k, _ in COMPONENTS:
        r, c = N(f"Re-{k}"), N(f"Cf-{k}")
        ax.plot([r], [c], "o", ms=MS_POINT, color=INK, zorder=8)
        callout(ax, (r, c), names[k], at=at[k], fs=FS_SMALL, ha="center", va="bottom")
        close_to(cf_turbulent(r), c, 6e-6, f"{k}: the marked point is on the turbulent curve")
    assert np.all(turb > lam), "turbulent friction is above laminar friction over the whole range"
    save_figure(fig, "p52-skin-friction")


def wetted_area():
    """The example aircraft from above, to scale: exposed wing and tail area, the part of the
    wing that the fuselage covers, and the two dimensions of the fuselage."""
    v = _printed()
    h, d, L = N("b") / 2.0, GEO["d_f"], GEO["l_f"]
    fig, ax = canvas(6.2, xlim=(-0.66, 1.60), ylim=(-0.80, 0.86))
    lw = LW_OUTLINE * 0.7
    ax.add_patch(opaque(Polygon(htail_points(), closed=True, fc=HIGHLIGHT, ec=INK, lw=lw, joinstyle="round", zorder=3)))
    ax.add_patch(opaque(Polygon(fuselage_points(), closed=True, fc=PART_FILL, ec=INK, lw=lw, joinstyle="round",
                                zorder=3.1)))
    # the wing is on top of the fuselage, as in the other plan views of the chapter: the two
    # exposed panels are shaded, the strip over the fuselage is not
    ax.add_patch(opaque(Polygon(wing_points(), closed=True, fc=HIGHLIGHT, ec=INK, lw=lw, joinstyle="round", zorder=3.2)))
    ax.add_patch(Polygon(strip_points(-d / 2.0, d / 2.0, 0.012, 0.988), closed=True, fc=PART_FILL, ec="none",
                         zorder=3.3))
    f = fin_line()
    ax.plot(f[:, 0], f[:, 1], color=INK, lw=lw * 1.6, solid_capstyle="butt", zorder=5)
    # the sides of the fuselage under the wing
    xle, xte = GEO["x_qc"] - 0.25 * N("cr"), GEO["x_qc"] + 0.75 * N("cr")
    for y0 in (-d / 2.0, d / 2.0):
        ax.plot([xle, xte], [y0, y0], zorder=6, **line_kw("boundary"))
    callout(ax, (0.33, 0.45), "exposed\nwing area", at=(-0.02, 0.60), ha="right", fs=FS_SMALL)
    callout(ax, (0.42, -0.45), "exposed\nwing area", at=(0.62, -0.50), ha="left", fs=FS_SMALL)
    callout(ax, (xte - 0.012, 0.02), "over the\nfuselage,\nnot counted", at=(0.63, 0.44), ha="left", fs=FS_SMALL)
    callout(ax, (GEO["x_qc"] + GEO["l_t"] + 0.03, 0.17), "horizontal tail,\nall exposed", at=(1.14, 0.48), ha="left",
            fs=FS_SMALL)
    callout(ax, (float(f[:, 0].mean()) + 0.02, 0.0), "vertical tail,\nseen on edge", at=(1.14, 0.20), ha="left",
            fs=FS_SMALL)
    dimension(ax, (0.0, -h), (L, -h), f"fuselage length, $l_f$ = {v['l_f']} m", offset=-0.05, label_side=-1, fs=FS_SMALL,
              extension=False)
    ax.plot([0.0, 0.0], [-h - 0.065, -d / 2.0 - 0.02], color=INK, lw=0.7, zorder=2)
    ax.plot([L, L], [-h - 0.065, -d / 2.0 - 0.02], color=INK, lw=0.7, zorder=2)
    dimension(ax, (0.0, -d / 2.0), (0.0, d / 2.0), None, offset=0.07, fs=FS_SMALL)
    text(ax, (-0.07, 0.0), f"diameter,\n$d_f$ = {v['d_f']} m", direction=180, dist=13, fs=FS_SMALL, ha="right")
    wing = wing_points()
    area = 0.5 * abs(np.dot(wing[:, 0], np.roll(wing[:, 1], 1)) - np.dot(wing[:, 1], np.roll(wing[:, 0], 1)))
    close_to(area, N("S"), 0.002, "the drawn wing has the printed area")
    close_to(2.0 * 1.02 * (area - d * N("cr")), N("Swet-wing"), 0.004, "the wetted area follows from the drawn exposed area")
    assert float(htail_points()[:, 0].max()) < L and float(f[:, 0].max()) < L, "the tails end ahead of the fuselage end"
    trim_canvas(fig)
    save_figure(fig, "p52-wetted-area")


def gear_areas():
    """Front view of one wheel on its strut, with the two frontal areas of the drag estimate."""
    fig, ax = canvas(4.2, xlim=(-1.9, 2.3), ylim=(-0.55, 3.0))
    dw, ww, ls, ws = 1.05, 0.36, 1.35, 0.075          # drawn sizes (schematic)
    ax.plot([-1.0, 1.0], [dw - 0.12 + ls] * 2, color=INK, lw=LW_OUTLINE, zorder=3)
    ax.add_patch(opaque(Rectangle((-ws / 2.0, dw - 0.12), ws, ls, fc=SURFACE_FILL, ec=INK, lw=LW_DETAIL, zorder=4)))
    ax.add_patch(opaque(FancyBboxPatch((-ww / 2.0 + 0.08, 0.08), ww - 0.16, dw - 0.16, boxstyle="round,pad=0.08",
                                       fc=SURFACE_FILL, ec=INK, lw=LW_OUTLINE * 0.8, zorder=5)))
    ground_y = 0.0
    ax.plot([-1.3, 1.3], [ground_y] * 2, color=GRAY, lw=LW_THIN, zorder=2)
    text(ax, (0.45, dw - 0.12 + ls), "fuselage", direction=90, dist=5, fs=FS_SMALL)
    dimension(ax, (ww / 2.0, 0.0), (ww / 2.0, dw), "wheel diameter", offset=-0.28, label_side=-1, fs=FS_SMALL)
    dimension(ax, (-ww / 2.0, 0.0), (ww / 2.0, 0.0), None, offset=-0.25, fs=FS_SMALL)
    text(ax, (ww / 2.0, -0.25), "wheel width", direction=0, dist=10, fs=FS_SMALL, ha="left")
    dimension(ax, (-ws / 2.0, dw), (-ws / 2.0, dw - 0.12 + ls), "strut length", offset=0.45, label_side=1, fs=FS_SMALL)
    callout(ax, (0.0, dw + 0.55 * (ls - 0.12)), "strut width", at=(0.75, dw + 0.75), ha="left", fs=FS_SMALL)
    text(ax, (-1.3, ground_y), "ground", direction=90, dist=4, fs=FS_SMALL, color=STEEL, ha="left")
    assert dw > ww and ls > ws, "the wheel is seen from the front: taller than wide"
    trim_canvas(fig)
    save_figure(fig, "p52-gear-areas")


def buildup_bars():
    """The parasite drag of the example by part, largest first."""
    v = _printed()
    items = [("Wing", "wing"), ("Landing gear", "gear"), ("Fuselage", "fuse"), ("Horizontal tail", "htail"),
             ("Vertical tail", "vtail"), ("Small items", "misc")]
    vals = [N(f"CD0-{k}") for _, k in items]
    assert vals == sorted(vals, reverse=True), "the bars are in order, largest first"
    fig, ax = data_axes(6.5, 3.6)
    fig.subplots_adjust(left=0.215, right=0.975, bottom=0.16, top=0.97)
    labels = [f"{v[f'CD0-{k}']}  ({v[f'pct-{k}']}%)" for _, k in items]
    cont = bars(ax, [n for n, _ in items], vals, styles=[0] * len(items), value_text=labels, horizontal=True, fs=FS_SMALL)
    for bar in cont.patches:                 # one series: a flat fill, no hatch
        bar.set_hatch(None)
        bar.set_facecolor(HIGHLIGHT)
    ax.invert_yaxis()
    ax.set_xlim(0.0, 0.0185)
    ax.set_xticks([0.0, 0.005, 0.010, 0.015])
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: "0" if t == 0 else f"{t:.3f}"))
    ax.set_xlabel("Contribution to the zero-lift drag coefficient")
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="y", length=0)
    close_to(sum(vals), N("CD0"), 0.00006, "the bars add up to the printed zero-lift drag coefficient")
    save_figure(fig, "p52-buildup-bars")


def clean_polar():
    """The clean drag polar of the example: drag coefficient against lift coefficient."""
    v = _printed()
    CL = np.linspace(0.0, EX["CLmax"], 300)
    CD = cd_clean(CL)
    cl_b, cd_b = math.sqrt(N("CD0") / N("K")), 2.0 * N("CD0")
    fig, ax = data_axes(6.5, 4.3)
    fig.subplots_adjust(left=0.115, right=0.975, bottom=0.13, top=0.97)
    ax.set_xlim(0.0, 1.6); ax.set_ylim(0.0, 0.16)
    ax.set_xticks(np.arange(0.0, 1.61, 0.2))
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: f"{t:.1f}"))
    ax.set_yticks([0.0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12, 0.14, 0.16])
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda t, _: f"{t:.2f}"))
    ax.set_xlabel("Lift coefficient, $C_L$")
    ax.set_ylabel("Drag coefficient, $C_D$")
    xt = np.array([0.0, 1.35])
    ax.plot(xt, xt * cd_b / cl_b, zorder=3, **line_kw("boundary"))
    ax.plot(CL, CD, zorder=4, **line_kw(0))
    ax.plot([cl_b], [cd_b], "o", ms=MS_POINT, color=INK, zorder=8)
    ax.plot([N("CL_cr")], [N("CD_cr")], "D", ms=MS_POINT - 1, mfc="white", mec=INK, mew=1.5, zorder=8)
    ax.plot([0.0], [N("CD0")], "s", ms=MS_POINT - 1, color=INK, zorder=8, clip_on=False)
    callout(ax, (0.0, N("CD0")), f"zero-lift drag,\n{v['CD0']}", at=(0.05, 0.070), fs=FS_SMALL, ha="left")
    callout(ax, (N("CL_cr"), N("CD_cr")), f"cruise at {v['V_cr']} m/s,\n$L/D$ = {v['LD_cr']}", at=(0.44, 0.104),
            fs=FS_SMALL, ha="center", va="bottom")
    callout(ax, (cl_b, cd_b), f"best lift-to-drag ratio,\n{v['LDmax']} at $C_L$ = {v['CL_LDmax']}", at=(1.03, 0.040),
            fs=FS_SMALL, ha="left")
    text(ax, (0.70, 0.70 * cd_b / cl_b), "line from the origin\nthat touches the polar", direction=-80, dist=42,
         fs=FS_SMALL, color=text_color("boundary"))
    label_curve(ax, CL, CD, 1.2, "clean polar", 0, offset=(-34, 7), fs=FS_SMALL)
    close_to(float(cd_clean(cl_b)), cd_b, 1e-9, "at the best lift-to-drag ratio the drag is twice the zero-lift drag")
    assert np.all(CD + 1e-9 >= CL * cd_b / cl_b * 0.999), "the polar lies on or above the line from the origin"
    close_to(cl_b / cd_b, N("LDmax"), 0.006, "the marked point has the printed best lift-to-drag ratio")
    save_figure(fig, "p52-clean-polar")


def make_all():
    skin_friction()
    wetted_area()
    gear_areas()
    buildup_bars()
    clean_polar()


# ===================================================================== printed values
def values():
    """Every number page 5.2 prints."""
    v = _printed()
    skip = {"W0", "y_mac", "aW", "aT", "aV", "kappa", "dw", "arm", "VH", "x_ac", "aT-eff", "x_np", "xcg-fwd", "sidewash",
            "SM-fwd", "xcg-aft", "SM-aft", "cla", "ct", "taper", "AR_t", "AR_v", "l_t", "l_v", "V_V", "St_S",
            "bt", "hv", "len-wing", "CD-LDmax", "db", "nu"}
    for k, val in v.items():
        if k not in skip:
            record(TAG, k, val)
    for i, (name, val) in enumerate(GEAR_AREAS):
        for j, part in enumerate(val.split(" to ")):
            record(TAG, f"dq-{i}-{j}", part)
    for i, (name, val) in enumerate(Q_TABLE):
        for j, part in enumerate(val.split(" to ")):
            record(TAG, f"Q-table-{i}-{j}", part)
    # the printed chain agrees with the equations at full precision
    close_to(N("LDmax"), 1.0 / (2.0 * math.sqrt(N("K") * N("CD0"))), 0.005, "best lift-to-drag ratio")
    close_to(num(v["ch2-LDmax"]), ld_max(EX), 0.005, "the best lift-to-drag ratio of the Chapter 2 assumptions")
    assert num(v["e"]) > E_USUAL[1], "the relation gives an efficiency above the usual range, as the page says"
    assert N("CD0") > EX["CD0"], "the build-up is above the Chapter 2 assumption, as the page says"
    assert num(v["LDmax-e"]) < num(v["ch2-LDmax"]) < N("LDmax"), "the order of the three ratios the page compares"
    if os.environ.get("TABLES"):
        for k, name in COMPONENTS:
            print("| " + " | ".join([name] + [v[f"{c}-{k}"] for c in ("len", "Re", "Cf", "FF", "Q", "Swet", "CD0")]
                                    + [v[f"pct-{k}"]]) + " |")
        for i, (name, n, kk, h, w) in enumerate(GEO["gear"]):
            print("| " + " | ".join([name, v[f"gear-n-{i}"], f"{v[f'gear-h-{i}']} × {v[f'gear-w-{i}']}", v[f"gear-A-{i}"],
                                    v[f"gear-k-{i}"], v[f"gear-fe-{i}"]]) + " |")
        print({k: v[k] for k in ("CD0-comp", "CD0-gear", "CD0-misc", "CD0", "pct-gear", "pct-misc", "counts", "counts-gear",
                                 "covered", "Cf-lam-wing", "lam-share", "CD-LDmax", "CDi-cr", "pct-par-cr", "ch2-k",
                                 "ch2-LDmax", "LDmax-e", "db", "S-mm2", "e", "K", "LDmax", "CL_LDmax", "q_cr", "CL_cr",
                                 "CD_cr", "LD_cr", "fineness", "St", "Sv", "ct_t", "cv", "gear-fe")})

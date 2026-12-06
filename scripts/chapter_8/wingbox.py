"""The built-up wing box of page 8.5 and the ring frame of a semi-monocoque fuselage.

The example aircraft of the chapter has a spar-and-foam wing (page 8.2) and a balsa shell
with a keel (page 8.4). Page 8.5 shows the other way to build them, for the method only: a
wing box of two spruce-capped spars with balsa webs, one spruce stringer on top and one on
the bottom, balsa ribs, and polyester covering film, carrying the root loads of page 8.2 at
their governing point of the envelope; and a plywood ring frame that carries the wing
reaction into a film-covered fuselage. Every size, material property and rib pitch defined
here is invented for these notes; the loads, the planform and the airfoil are those of the
example aircraft (chapter_8/example.py, chapter_5/example.py, the SD7062 coordinates of
chapter_7/drawing7.py).

The section of the box, in its own plane at the wing root, seen from the left side of the
aircraft (leading edge to the left): X chordwise from the leading edge, positive aft; Z from
the chord line, positive up; both in millimeters. The section axes of the method, y and z,
are X and Z measured from the centroid. Forces in newtons, shear flows in N/mm, stresses in
MPa (N/mm^2), moments in N mm inside the functions; a moment is positive nose-up.

The booms are numbered in walking order, clockwise in that view: 1 front spar cap, top;
2 stringer, top; 3 rear spar cap, top; 4 rear spar cap, bottom; 5 stringer, bottom;
6 front spar cap, bottom. Panel k runs from boom k to boom k + 1 (panel 6 from boom 6 back
to boom 1, the front web, where the section is cut). A shear flow is positive along the walk.
"""
import math
from functools import lru_cache

import numpy as np

from chapter_7.drawing7 import SD7062
from chapter_8 import example as X
from chapter_8.example import MAT, VN, CR, RF, G0

# --------------------------------------------------------------------- the box (invented)
BOX = dict(
    x_fs=0.15, x_rs=0.60,      # chord fractions of the front and rear spars
    x_st=0.375,                # chord fraction of the two stringers, midway between the spars
    cap=(6.0, 3.0),            # mm, spruce spar caps: width along the chord x depth
    a_st=4.0,                  # mm, side of the square spruce stringers
    t_web=3.0,                 # mm, balsa spar webs, grain vertical
    t_rib=2.0,                 # mm, balsa rib webs
    pitches=(80.0, 60.0, 40.0, 30.0),   # mm, the rib pitches tried, coarsest first; the first that passes is built
    K=1.0,                     # effective-length factor of a stringer between two ribs (pinned ends)
)
# Polyester covering film (a heat-shrink film of the kind sold for model aircraft); invented
# round values for these notes. The film carries shear as a tension field (it wrinkles at a
# small load), with an effective shear modulus of a quarter of its tensile modulus.
FILM = dict(t=0.040, E=3.5e3, sig=80.0)              # mm, MPa, MPa (tensile allowable)
FILM["G"] = FILM["E"] / 4.0                          # MPa, complete tension field
ALPHA_TF = 45.0                                       # deg, angle of the wrinkles of a complete tension field
BALSA_G = 150.0                                       # MPa, shear modulus of the balsa webs (invented)
SPRUCE, BALSA = MAT["spruce"], MAT["balsa"]
E_ST = SPRUCE["E"] / 1e6                              # MPa
SIG_ST = SPRUCE["sig"] / 1e6                          # MPa, spruce allowable in tension and compression
TAU_BALSA = BALSA["tau"] / 1e6                        # MPa
FS = VN["FS"]
NAMES = ["front spar cap, top", "stringer, top", "rear spar cap, top", "rear spar cap, bottom", "stringer, bottom",
         "front spar cap, bottom"]
PANELS = ["top skin, front", "top skin, rear", "rear web", "bottom skin, rear", "bottom skin, front", "front web"]
KIND = ["film", "film", "web", "film", "film", "web"]


def _surfaces():
    """Upper and lower surfaces of the SD7062 as functions of x/c (chord fractions)."""
    k = int(np.argmin(SD7062[:, 0]))
    up = SD7062[:k + 1][::-1]
    lo = SD7062[k:]
    return (lambda x: float(np.interp(x, up[:, 0], up[:, 1]))), (lambda x: float(np.interp(x, lo[:, 0], lo[:, 1])))


def geometry(c_mm=None):
    """Boom positions (X, Z) in mm at the root chord, the stiffener areas, and the skin depth at
    the spars and at the stringers."""
    c = 1000.0 * CR if c_mm is None else c_mm
    up, lo = _surfaces()
    cw, cd = BOX["cap"]
    a = BOX["a_st"]
    out = []
    for i, (xf, side) in enumerate([(BOX["x_fs"], 1), (BOX["x_st"], 1), (BOX["x_rs"], 1),
                                    (BOX["x_rs"], -1), (BOX["x_st"], -1), (BOX["x_fs"], -1)]):
        d = (a if i in (1, 4) else cd) / 2.0
        z = c * (up(xf) if side > 0 else lo(xf)) - side * d
        out.append((c * xf, z))
    A_st = np.array([cw * cd, a * a, cw * cd, cw * cd, a * a, cw * cd])
    depth = {xf: c * (up(xf) - lo(xf)) for xf in (BOX["x_fs"], BOX["x_st"], BOX["x_rs"])}
    return dict(c=c, r=np.array(out), A_st=A_st, depth=depth, up=up, lo=lo)


def _section(B, r):
    """Centroid, second moments about it and boom coordinates (y, z) from it."""
    Xb = float(np.sum(B * r[:, 0]) / B.sum())
    Zb = float(np.sum(B * r[:, 1]) / B.sum())
    y, z = r[:, 0] - Xb, r[:, 1] - Zb
    return dict(Xb=Xb, Zb=Zb, y=y, z=z, Iyy=float(np.sum(B * z * z)), Izz=float(np.sum(B * y * y)),
                Iyz=float(np.sum(B * y * z)))


def direct_stress(s, My, Mz=0.0):
    """Boom stresses (MPa) from the moments (N mm) about the section's y and z axes, the general
    formula of an unsymmetric section: My = sum sigma B z, Mz = sum sigma B y."""
    D = s["Iyy"] * s["Izz"] - s["Iyz"] ** 2
    return ((My * s["Izz"] - Mz * s["Iyz"]) * s["z"] + (Mz * s["Iyy"] - My * s["Iyz"]) * s["y"]) / D


def _neighbors(i):
    """The two panels at boom i: (panel index, the other boom)."""
    return [((i - 1) % 6, (i - 1) % 6), (i, (i + 1) % 6)]


def boom_areas(geo, My, tol=1e-10, nmax=50):
    """Boom areas by the rule of the page: a boom on the compression side is its stiffener alone;
    a boom on the tension side adds the share t b/6 (2 + sigma_j/sigma_i) of each film panel
    beside it, times E_film/E_st. The webs (grain vertical) add nothing. Iterated from the
    stiffeners alone until the centroid stops moving. Returns the history of the iteration."""
    r, A = geo["r"], geo["A_st"]
    B = A.copy()
    hist = []
    for it in range(nmax):
        s = _section(B, r)
        sig = direct_stress(s, My)
        hist.append(dict(B=B.copy(), Zb=s["Zb"], Xb=s["Xb"], s=s, sig=sig))
        Bn = A.copy()
        for i in range(6):
            if sig[i] <= 0.0:
                continue
            for k, j in _neighbors(i):
                if KIND[k] != "film":
                    continue
                b = float(np.hypot(*(r[j] - r[i])))
                Bn[i] += FILM["t"] * b / 6.0 * (2.0 + sig[j] / sig[i]) * FILM["E"] / E_ST
        if np.max(np.abs(Bn - B)) < tol and it > 0:
            break
        B = Bn
    assert it < nmax - 1, "the boom areas converge"
    return hist


def open_flows(s, B, Vz):
    """Open-section shear flow of each panel (N/mm), cut in panel 6 (the front web), V_y = 0."""
    D = s["Iyy"] * s["Izz"] - s["Iyz"] ** 2
    terms = B * (s["Izz"] * s["z"] - s["Iyz"] * s["y"])
    qb = -Vz / D * np.cumsum(terms)
    qb[5] = 0.0                                       # the cut panel; the sum over all six booms is zero
    return qb


def panels(s):
    """Panel vectors (mm), lengths (mm) and swept areas 2A_k about the centroid (positive for the
    clockwise walk), in the section axes."""
    p = np.column_stack([s["y"], s["z"]])
    d = np.roll(p, -1, axis=0) - p
    two_A = -(p[:, 0] * np.roll(p, -1, axis=0)[:, 1] - p[:, 1] * np.roll(p, -1, axis=0)[:, 0])
    return dict(d=d, b=np.hypot(d[:, 0], d[:, 1]), two_A=two_A, p=p)


def column_stress(L, a=None, E=E_ST, K=None):
    """Euler stress (MPa) of a stiffener between two ribs L mm apart, buckling across its side a (mm):
    the square stringer by default; a spar cap buckles sideways, across its width, because its web
    braces it in the plane of the web."""
    a = BOX["a_st"] if a is None else a
    K = BOX["K"] if K is None else K
    return math.pi ** 2 * E * a * a / (12 * (K * L) ** 2)


def film_loads(r, q_u, b_len):
    """What the tension field of the film panels does to each edge member (boom), at ultimate.
    A complete tension field at the angle alpha pulls on an edge member sideways, in the plane of the
    skin, with q tan(alpha) per unit span (the shear flow itself at 45 deg: the film thickness does
    not enter), and its spanwise component, tension in the film, is reacted by a compression of
    q b cot(alpha) / 2 in each of the two edge members of the panel (Bruhn's diagonal tension).
    A stringer takes the net pull of its two film panels; a spar cap takes the chordwise part of its
    one film panel's pull, since its web braces it in the plane of the web. The two panels of a
    stringer are taken in line, so their pulls subtract.
    Returns, per boom: the sideways load w (N/mm) and the added compression dP (N)."""
    tan_a = math.tan(math.radians(ALPHA_TF))
    w, dP = np.zeros(6), np.zeros(6)
    for i in range(6):
        pulls = []
        for k, j in _neighbors(i):
            if KIND[k] != "film":
                continue
            u = (r[j] - r[i]) / float(np.hypot(*(r[j] - r[i])))
            pulls.append(abs(q_u[k]) * tan_a * u)          # the panel pulls the member toward itself
            dP[i] += abs(q_u[k]) * b_len[k] / tan_a / 2.0
        if i in (1, 4):
            assert len(pulls) == 2 and np.dot(pulls[0], pulls[1]) < 0.0, "a stringer's two panels pull it apart"
            w[i] = abs(float(np.hypot(*pulls[0])) - float(np.hypot(*pulls[1])))
        else:
            assert len(pulls) == 1, "a cap has one film panel"
            w[i] = abs(float(pulls[0][0]))
    return w, dP


def edge_members(b, L):
    """Every boom as a beam-column between two ribs L mm apart, at ultimate: the direct stress of
    bending plus the compression the film adds, and the bending wL^2/12 of the sideways pull between
    the ribs (both ends held by continuous ribs), amplified by 1/(1 - sigma/sigma_cr) when the member
    is in compression. Returns one dict per boom."""
    A = b["geo"]["A_st"]
    w, dP = b["film_w"], b["film_dP"]
    out = []
    for i in range(6):
        stringer = i in (1, 4)
        wid = BOX["a_st"] if stringer else BOX["cap"][0]     # mm, the side across which it bends and buckles
        thk = BOX["a_st"] if stringer else BOX["cap"][1]
        Z = thk * wid ** 2 / 6.0
        M = w[i] * L ** 2 / 12                              # N mm
        sb = M / Z
        sax = float(b["sig_u"][i]) - dP[i] / A[i]             # MPa, negative in compression
        scr = column_stress(L, a=wid)
        if sax < 0.0:
            ratio = -sax / scr
            amp = 1.0 / (1.0 - ratio) if ratio < 1.0 else math.inf
            comb = -sax + sb * amp
        else:
            ratio, amp, comb = 0.0, 1.0, sax + sb
        out.append(dict(i=i, w=w[i], dP=dP[i], dsig=dP[i] / A[i], Z=Z, M=M, sb=sb, sax=sax, scr=scr, ratio=ratio,
                        amp=amp, comb=comb, ms=SIG_ST / comb - 1.0, ms_col=min(scr, SIG_ST) / abs(sax) - 1.0,
                        mode="compression" if sax < 0.0 else "tension"))
    return out


def rib_loads(b, L):
    """One rib at the root, ribs L mm apart: the air load of its bay, w L, at the quarter chord, and
    the bay's share of the section pitching moment, q c^2 Cm0 L, into the two spars by moments about
    the rear spar. Each spar's reaction is a shear flow in the rib web between that spar's cap centers.
    Limit loads; the web is checked at ultimate."""
    c = b["geo"]["c"]
    dL = b["w_root"] * L / 1000.0                             # N
    M_bay = b["case"]["q"] * X.CR ** 2 * X.CM0 * L      # N mm: q (Pa) c^2 (m^2) Cm0 is N m per m of span, times L in mm
    arm = (BOX["x_rs"] - BOX["x_fs"]) * c
    R_f = (dL * (BOX["x_rs"] - 0.25) * c + M_bay) / arm
    R_r = dL - R_f
    h_f = float(b["geo"]["r"][0, 1] - b["geo"]["r"][5, 1])   # mm, between the caps of each spar
    h_r = float(b["geo"]["r"][2, 1] - b["geo"]["r"][3, 1])
    webs = []
    for name, R, h in (("front", R_f, h_f), ("rear", R_r, h_r)):
        q_ = R / h
        tau = FS * q_ / BOX["t_rib"]
        webs.append(dict(spar=name, R=R, h=h, q=q_, tau=tau, ms=TAU_BALSA / tau - 1.0))
    return dict(L=L, w=b["w_root"], dL=dL, half=dL / 2.0, M_bay=M_bay, arm=arm, share_f=(BOX["x_rs"] - 0.25) / (BOX["x_rs"] - BOX["x_fs"]),
                R_f=R_f, R_r=R_r, webs=webs, gov=min(webs, key=lambda x: x["ms"]))


@lru_cache(None)
def box():
    w = X.wing()
    case = next(cc for cc in w["cases"] if cc["name"] == w["governing"])
    Vz = case["V0"]                                   # N, limit
    M = 1000.0 * case["M0"]                           # N mm, positive with the tips bent up
    Tcm = 1000.0 * case["T0"]                         # N mm, section moments about the quarter chord, nose-up +
    geo = geometry()
    c = geo["c"]
    My = -M                                           # lift puts the top in compression
    hist = boom_areas(geo, My)
    last = hist[-1]
    B, s = last["B"], last["s"]
    sig = direct_stress(s, My)
    pn = panels(s)
    qb = open_flows(s, B, Vz)
    two_A = pn["two_A"]
    A2 = float(two_A.sum())                           # 2A, twice the cell area
    x_ac = 0.25 * c
    T_O = Vz * (s["Xb"] - x_ac) + Tcm                 # N mm, moment of the loads about the centroid, nose-up +
    qs0_V = -float(np.sum(qb * two_A)) / A2
    q_T = T_O / A2
    q = qb + qs0_V + q_T
    Fy, Fz = float(np.sum(q * pn["d"][:, 0])), float(np.sum(q * pn["d"][:, 1]))
    Mo = float(np.sum(q * two_A))
    assert abs(Fz - Vz) < 1e-9 * Vz, "the flows carry the shear"
    assert abs(Fy) < 1e-9 * Vz, "the flows have no horizontal resultant"
    assert abs(Mo - T_O) < 1e-9 * abs(T_O), "the flows carry the moment about the centroid"
    assert abs(np.sum(B * s["z"])) < 1e-9 and abs(np.sum(B * s["y"])) < 1e-9
    assert np.all(sig[:3] < 0.0) and np.all(sig[3:] > 0.0), "top booms in compression, bottom booms in tension"
    # ---- the shear center: the point where V_z bends the cell without twisting it
    Gt = np.array([FILM["G"] * FILM["t"] if k == "film" else BALSA_G * BOX["t_web"] for k in KIND])
    qb1 = open_flows(s, B, 1.0)
    qs0_sc = -float(np.sum(qb1 * pn["b"] / Gt)) / float(np.sum(pn["b"] / Gt))
    y_sc = -(float(np.sum(qb1 * two_A)) + A2 * qs0_sc)          # from the centroid, aft +
    X_sc = s["Xb"] + y_sc
    T_sc = Vz * (X_sc - x_ac) + Tcm
    q_alt = Vz * (qb1 + qs0_sc) + T_sc / A2                       # the same flows, built about the shear center
    assert np.max(np.abs(q_alt - q)) < 1e-9, "the flows do not depend on the reference point"
    twist = float(np.sum(q * pn["b"] / Gt)) / A2                  # rad/mm, rate of twist, from the total flows
    assert abs(twist - T_sc / A2 ** 2 * float(np.sum(pn["b"] / Gt))) < 1e-12, "the twist comes from the torque about the shear center"
    # ---- what the idealization leaves out: the panels are straight between the boom centers,
    # while the film runs along the airfoil and encloses more area between the spars
    up, lo = geo["up"], geo["lo"]
    xs_ = np.linspace(BOX["x_fs"], BOX["x_rs"], 2001)
    film_area = float(np.trapezoid([c * (up(x_) - lo(x_)) for x_ in xs_], c * xs_))
    assert film_area > A2 / 2.0, "the film encloses more than the straight panels"
    film_pct = 100.0 * (B - geo["A_st"]) / geo["A_st"]          # what the film adds to each boom, percent
    # ---- checks at ultimate
    sig_u = FS * sig
    q_u = FS * q
    film_w, film_dP = film_loads(geo["r"], q_u, pn["b"])
    w_root = float(case["L"]["w"][0])                 # N/m, limit
    out = dict(case=case, Vz=Vz, M=M, Tcm=Tcm, My=My, geo=geo, hist=hist, B=B, s=s, sig=sig, sig_u=sig_u, pn=pn,
               qb=qb, qs0_V=qs0_V, q_T=q_T, q=q, q_u=q_u, A2=A2, T_O=T_O, Fy=Fy, Fz=Fz, Mo=Mo, Gt=Gt, qs0_sc=qs0_sc,
               X_sc=X_sc, T_sc=T_sc, twist=twist, x_ac=x_ac, film_area=film_area, film_pct=film_pct,
               film_w=film_w, film_dP=film_dP, w_root=w_root)
    panel_rows = []
    for k in range(6):
        if KIND[k] == "web":
            tau = abs(q_u[k]) / BOX["t_web"]
            panel_rows.append(dict(name=f"Panel {k + 1}, {PANELS[k]}", kind="web", stress=tau, allow=TAU_BALSA, mode="shear"))
        else:
            panel_rows.append(dict(name=f"Panel {k + 1}, {PANELS[k]}", kind="film", stress=2.0 * abs(q_u[k]) / FILM["t"],
                                   allow=FILM["sig"], mode="tension field"))
    for r_ in panel_rows:
        r_["ms"] = r_["allow"] / r_["stress"] - 1.0
    # ---- the rib pitch: every pitch tried, coarsest first; the first at which every row passes is built
    trials = []
    for L in BOX["pitches"]:
        em = edge_members(out, L)
        rib = rib_loads(out, L)
        worst = min(min(e["ms"] for e in em), min(e["ms_col"] for e in em), rib["gov"]["ms"],
                    min(r_["ms"] for r_ in panel_rows))
        trials.append(dict(L=L, em=em, rib=rib, worst=worst))
    built = next(t for t in trials if t["worst"] >= 0.0)
    L = built["L"]
    assert built is trials[-1], "only the closest pitch tried passes"
    t80, t60 = trials[0], trials[1]
    assert t80["em"][1]["ms_col"] < 0.0, "at the first pitch the top stringer buckles as a column"
    assert t60["em"][1]["ms_col"] >= 0.0 > t60["em"][1]["ms"], "at 60 mm it stands as a column but fails as a beam-column"
    assert all(t["em"][1]["ms"] == min(e["ms"] for e in t["em"]) for t in trials[1:]), "the top stringer is the critical boom"
    # the pitch of zero margin: of the column alone (direct stress plus the film's compression), and of the beam-column
    sax2 = -built["em"][1]["sax"]
    L_col = math.sqrt(math.pi ** 2 * E_ST * BOX["a_st"] ** 2 / (12 * sax2)) / BOX["K"]
    lo_, hi_ = BOX["pitches"][-1], BOX["pitches"][-2]
    for _ in range(80):
        mid = 0.5 * (lo_ + hi_)
        lo_, hi_ = (mid, hi_) if edge_members(out, mid)[1]["ms"] >= 0.0 else (lo_, mid)
    L_zero = 0.5 * (lo_ + hi_)
    assert BOX["pitches"][-1] < L_zero < BOX["pitches"][-2] < L_col < BOX["pitches"][0]
    rows = []
    for e in built["em"]:
        rows.append(dict(name=f"Boom {e['i'] + 1}, {NAMES[e['i']]}", kind="boom", stress=e["comb"], allow=SIG_ST,
                         mode=e["mode"], ms=e["ms"]))
    rows += panel_rows
    rib = built["rib"]
    fail = trials[-2]                                  # the next coarser pitch: the row that set the choice
    margins = rows + [dict(name=f"Stringer, top, column, ribs {L:.0f} mm apart", kind="column", stress=sax2,
                           allow=min(built["em"][1]["scr"], SIG_ST), mode="buckling", ms=built["em"][1]["ms_col"]),
                      dict(name=f"Stringer, top, ribs {fail['L']:.0f} mm apart", kind="beam-column",
                           stress=fail["em"][1]["comb"], allow=SIG_ST, mode="beam-column", ms=fail["em"][1]["ms"]),
                      dict(name=f"Rib web at the {rib['gov']['spar']} spar", kind="rib", stress=rib["gov"]["tau"],
                           allow=TAU_BALSA, mode="shear", ms=rib["gov"]["ms"])]
    assert [m_["ms"] < 0.0 for m_ in margins].count(True) == 1, "one failing row: the stringer at the next coarser pitch"
    assert rib["gov"]["spar"] == "rear", "with the section moment, the rear spar takes most of the bay load"
    out.update(rows=rows, trials=trials, built=built, L=L, L_col=L_col, L_zero=L_zero, rib=rib, margins=margins,
               em=built["em"])
    return out


# --------------------------------------------------------------------------- the ring frame
FRAME = dict(b=3.0, h=14.0)        # mm, birch plywood ring: thickness x depth (invented)
PLY = MAT["birch plywood"]


def ring_moment(n=4001):
    """Bending moment of a thin circular ring, radius 1, under a unit load at the top (pointing to
    the center) reacted by the shear flow q = P sin(phi) / (pi R) of the skin; phi from the
    load, clockwise. Closed ring: three redundants at a cut at the load point, from zero
    relative rotation and displacement of the two faces (bending energy only). Returns phi and
    M / (P R)."""
    phi = np.linspace(0.0, 2.0 * math.pi, n)
    Xp, Zp = np.sin(phi), np.cos(phi)
    fx = -np.sin(phi) * np.cos(phi) / math.pi
    fz = np.sin(phi) ** 2 / math.pi
    ds = phi[1] - phi[0]

    def cum(f):
        return np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * ds)])
    Fx, Fz, C = cum(fx), cum(fz), cum(Xp * fz - Zp * fx)
    M_load = C - (Xp * Fz - Zp * Fx)
    g = [np.ones_like(phi), -(1.0 - Zp), -Xp]
    trap = lambda f: float(np.sum(0.5 * (f[1:] + f[:-1]) * ds))   # noqa: E731
    A = np.array([[trap(gi * gj) for gj in g] for gi in g])
    b = -np.array([trap(M_load * gi) for gi in g])
    x = np.linalg.solve(A, b)
    M = M_load + x[0] * g[0] + x[1] * g[1] + x[2] * g[2]
    assert abs(trap(fz) - 1.0) < 1e-6 and abs(trap(fx)) < 1e-9, "the shear flow balances the load"
    return phi, M


@lru_cache(None)
def frame():
    """The ring frame at the wing. The fuselage is a fuselage load, so it takes the weight build-up
    (page 8.6), as page 8.4 does: at the positive limit load factor the wing pulls on the fuselage
    with the wing lift L_w = n W - L_t less the wing's own weight, n W_wing, at the flight speed of
    page 8.4 that gives the larger pull (the larger tail download, at V_D). Each flight case of page
    8.4 is taken with its own load factor, as the wing bolts of page 8.4 are; the checked pitch
    maneuver, flown at 1 g, pulls less. The frame carries, at the load point, the bending moment
    k P R and a hoop tension N, from the equilibrium of half the ring; R is the skin radius, which
    overstates the moment of a frame whose centroid lies inside the skin."""
    mp = X.mass_properties()["Loaded"]
    wing_kg = sum(r["m"] for r in X.mass_table() if r["name"] in ("Wing panels", "Wing spar")) / 1000.0
    pulls = {f["name"]: f["Lw"] - f["n"] * wing_kg * G0 for f in X.fuselage()["flight"]}
    fc = max(X.fuselage()["flight"], key=lambda f: pulls[f["name"]])
    P = pulls[fc["name"]]                             # N, limit: the fuselage hangs from the wing
    assert fc["kind"] == "pull-up" and abs(P - (fc["n"] * (mp["W"] - wing_kg * G0) - fc["Lt"])) < 1e-9 * P, \
        "the pull is n (W - W_wing) - L_t"
    assert fc["Lt"] < 0.0, "the tail pushes down, so the wing pulls harder than the weight it carries"
    chk = next(f for f in X.fuselage()["flight"] if f["kind"] == "checked")
    R = 1000.0 * RF                                   # mm
    phi, m = ring_moment()
    k = float(np.max(np.abs(m)))
    assert abs(k - 3.0 / (4.0 * math.pi)) < 1e-4, "the classic coefficient, 0.2387"
    assert abs(phi[int(np.argmax(np.abs(m)))]) < 1e-9 or abs(phi[int(np.argmax(np.abs(m)))] - 2 * math.pi) < 1e-9, \
        "the largest moment is at the load"
    # the hoop force at the load point, from the moments about the center of the half ring between the
    # load and the bottom: the film's flow on it has the moment 2 P R / pi, so with M outer-face-tension
    # positive (M = -m), N_top = P (M_bot - M_top + 2/pi) / 2, tension positive
    M_top, M_bot = -float(m[0]), -float(np.interp(math.pi, phi, m))
    n_top = (M_bot - M_top + 2.0 / math.pi) / 2.0     # N / P
    assert abs(n_top - k) < 1e-4 and n_top > 0.0, "a hoop tension of 0.2387 P at the load point"
    q_max = P / (math.pi * R)                         # N/mm, at the sides
    Mmax = k * P * R                                  # N mm, limit
    N = n_top * P                                     # N, limit, tension
    A = FRAME["b"] * FRAME["h"]
    Z = FRAME["b"] * FRAME["h"] ** 2 / 6.0
    sig_M, sig_N = FS * Mmax / Z, FS * N / A
    sig_u = sig_M + sig_N                             # outer face at the load point: both in tension
    film_u = 2.0 * FS * q_max / FILM["t"]
    return dict(P=P, R=R, phi=phi, m=m, k=k, n_top=n_top, q_max=q_max, Mmax=Mmax, N=N, A=A, Z=Z, sig_M=sig_M,
                sig_N=sig_N, sig_u=sig_u, ms=PLY["sig"] / 1e6 / sig_u - 1.0, ms_M=PLY["sig"] / 1e6 / sig_M - 1.0,
                R_c=R - FRAME["h"] / 2.0, film_u=film_u, ms_film=FILM["sig"] / film_u - 1.0, n=fc["n"], W=mp["W"],
                W_wing=wing_kg * G0, Lt=fc["Lt"], Lw=fc["Lw"], case=fc["name"], P_checked=pulls[chk["name"]])


def summary():
    b = box()
    s = b["s"]
    print("case", b["case"]["name"], "Vz", b["Vz"], "M", b["M"], "Tcm", b["Tcm"], "c", b["geo"]["c"])
    print("depths", {k: round(v, 2) for k, v in b["geo"]["depth"].items()})
    for h in b["hist"]:
        print("  iter Zb", round(h["Zb"], 4), "Xb", round(h["Xb"], 3), "B", np.round(h["B"], 3))
    print("Xb", s["Xb"], "x/c", s["Xb"] / b["geo"]["c"], "Zb", s["Zb"], "Iyy", s["Iyy"], "Izz", s["Izz"], "Iyz", s["Iyz"])
    for i in range(6):
        print(f"  boom {i+1} {NAMES[i]:24s} y {s['y'][i]:7.2f} z {s['z'][i]:7.2f} B {b['B'][i]:7.3f} sig {b['sig'][i]:7.2f} ult {b['sig_u'][i]:7.2f}")
    for k in range(6):
        print(f"  panel {k+1} {PANELS[k]:20s} b {b['pn']['b'][k]:7.2f} 2A {b['pn']['two_A'][k]:8.1f} qb {b['qb'][k]:7.3f} q {b['q'][k]:7.3f}")
    print("2A", b["A2"], "T_O", b["T_O"], "qs0_V", b["qs0_V"], "q_T", b["q_T"], "checks", b["Fy"], b["Fz"], b["Mo"])
    print("X_sc", b["X_sc"], "x/c", b["X_sc"] / b["geo"]["c"], "T_sc", b["T_sc"], "twist deg/m", math.degrees(b["twist"]) * 1000)
    for m in b["margins"]:
        print(f"  {m['name']:34s} {m['mode']:24s} {m['stress']:8.3f} / {m['allow']:6.2f}  M.S. {m['ms']:+.3f}")
    print("film area", b["film_area"], "vs straight", b["A2"] / 2, "film share %", np.round(b["film_pct"], 2))
    print("film w", np.round(b["film_w"], 4), "dP", np.round(b["film_dP"], 3))
    for t in b["trials"]:
        print("pitch", t["L"], "worst", round(t["worst"], 3), "rib", {k: round(v, 3) for k, v in t["rib"]["gov"].items() if k != "spar"})
        for e in t["em"]:
            print(f"   boom {e['i']+1} {e['mode']:11s} sax {e['sax']:7.2f} dsig {e['dsig']:5.2f} sb {e['sb']:7.2f} "
                  f"scr {e['scr']:7.2f} amp {e['amp']:6.3f} comb {e['comb']:8.2f} ms {e['ms']:+.3f} ms_col {e['ms_col']:+.3f}")
    print("L_col", b["L_col"], "L_zero", b["L_zero"])
    print("rib", {k: v for k, v in b["rib"].items() if k != "webs"}, b["rib"]["webs"])
    f = frame()
    print("frame", {k: (round(v, 4) if isinstance(v, float) else None) for k, v in f.items() if k not in ("phi", "m")})


if __name__ == "__main__":
    summary()

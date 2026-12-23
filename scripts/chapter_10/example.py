"""The example of Chapter 10: the flight model of the survey aircraft of Chapters 1 to 9.

Nothing about the aircraft is retyped here. Its geometry, lift-curve slopes, volume coefficients
and control effectiveness come from chapter_5.example; its mass, center of gravity and inertia,
in two loadings, from chapter_8.example (page 8.6); its trimmed drag, propulsion and speeds from
chapter_9.example.

What this module adds:
  derivatives(loading)     the full set of aerodynamic derivatives, per radian, at the center of
                           gravity of the loading and at the cruise lift coefficient;
  Model(loading, ...)      the dimensional derivatives, the longitudinal and the lateral matrices of
                           the linear model, their eigenvalues, and the approximate formulas;
  nonlinear(...)           the six equations of motion with the same aerodynamic model, used to
                           check the matrices (finite differences) and the eigenvalues (a time
                           simulation measured the way a recorded flight is measured);
  steady_sideslip, power_loss, turn_back   the difficult cases of page 10.5.

Sign convention (page 10.1): body axes x forward, y to the right, z down. alpha positive nose above
the flight path, beta positive with the wind from the right, p right wing down, q nose up, r nose
right. Elevator positive trailing edge down, aileron positive for a roll to the right, rudder
positive trailing edge to the left. In this module qbar is the dynamic pressure and q the pitch rate.
"""
import math
from functools import lru_cache

import numpy as np

from chapter_5 import example as E5
from chapter_5.example import GEO, EX, N, cd_trim, trim_solve, tau, fuselage_volume  # noqa: F401
from chapter_8 import example as E8
from chapter_9 import example as X

G, RHO, S, B = X.G, X.RHO0, X.S, X.B_SPAN
CBAR = N("mac")
V_CR = X.V_CR
CLMAX = X.CLMAX
LOADINGS = ("Loaded", "Without payload")          # the keys of page 8.6
LONG, LAT = ("u", "alpha", "q", "theta"), ("beta", "p", "r", "phi")
K_SIDE = 0.40                    # per rad, side force of the fuselage on its side area: starting value of the course
DE_LIM = GEO["de_lim"]           # deg, elevator travel (trailing edge up, trailing edge down)
_LAT = E5.lateral()
_RATE = E5.rate_derivatives()


# ================================================================== the derivatives
def mass(loading):
    """Mass, weight, center of gravity and inertia of page 8.6. Ixz is the sum of m x z in body axes."""
    p = E8.mass_properties()[loading]
    # height of the center of gravity above the fuselage centerline, m (layout axis z up)
    return dict(M=p["M"], W=p["W"], xcg=p["cg_mac"], zcg=p["cg"][2], Ixx=p["Ixx"], Iyy=p["Iyy"], Izz=p["Izz"],
                Ixz=p["Ixz"], Ixy=p["Ixy"], Iyz=p["Iyz"], I=p["I"], SM=p["SM"])


def side_area():
    """Side area of the fuselage: a cylinder with rounded ends."""
    d, l = GEO["d_f"], GEO["l_f"]
    return d * (l - d) + math.pi * d * d / 4.0


def fin_height(loading):
    """Height of the aerodynamic center of the vertical tail above the center of gravity, m: half
    the fuselage diameter plus half the height of the tail, less the height of the center of gravity."""
    return GEO["d_f"] / 2.0 + N("hv") / 2.0 - mass(loading)["zcg"]


def derivatives(loading, V=V_CR, xcg=None, dihedral=None, n=1.0):
    """Every derivative of the linear model, per radian, for a loading in level flight at V."""
    m = mass(loading)
    x = m["xcg"] if xcg is None else xcg
    CL = n * m["W"] / (0.5 * RHO * V * V * S)
    c = E5.aircraft_coeffs(x)
    aT, aV, VH, VV = N("aT"), N("aV"), N("VH"), GEO["V_V"]
    r, SvS, lv = GEO["St_S"], N("Sv") / S, GEO["l_v"]
    zv = fin_height(loading)
    tr = _LAT["tau_r"]
    clb_dih = _LAT["clb_dih"] * (1.0 if dihedral is None else dihedral / GEO["dihedral_deg"])
    clb_fin = -N("sidewash") * SvS * aV * zv / B
    cyb_fin = -N("sidewash") * SvS * aV
    cyb_fus = -K_SIDE * side_area() / S
    h = 1e-4
    CD = float(cd_trim(CL, x))
    dCD = float(cd_trim(CL + h, x) - cd_trim(CL - h, x)) / (2 * h)
    d = dict(CL=CL, CL0=c["CL0"], CLa=c["CLa"], CLq=2.0 * VH * aT, CLde=c["CLde"], CD=CD, CDCL=dCD, CDa=dCD * c["CLa"],
             CM0=c["CM0"], CMa=c["CMa"], CMq=_RATE["CMq"], CMad=_RATE["CMadot"], CMde=c["CMde"],
             CYb=cyb_fin + cyb_fus, CYb_fin=cyb_fin, CYb_fus=cyb_fus, CYr=2.0 * SvS * lv / B * aV, CYdr=SvS * aV * tr,
             Clb=clb_dih + _LAT["clb_pos"] + clb_fin, Clb_wing=clb_dih + _LAT["clb_pos"], Clb_fin=clb_fin,
             Clp=_LAT["clp"], Clr=CL / 4.0 + 2.0 * SvS * lv / B * zv / B * aV, Clr_wing=CL / 4.0,
             Clr_fin=2.0 * SvS * lv / B * zv / B * aV, Clda=_LAT["cl_da"], Cldr=SvS * zv / B * aV * tr,
             Cnb=_LAT["cn_beta"], Cnp=-CL / 8.0, Cnr=_RATE["Cnr"], Cnda=-2.0 * N("K") * CL * _LAT["cl_da"],
             Cndr=_LAT["cn_dr"], zv=zv)
    al, de = trim_solve(CL, c)
    d["alpha"], d["de"] = float(al), float(de)
    return d


# signs that must hold at every loading (page 10.1)
SIGN = dict(CLa=1, CMa=-1, CMq=-1, CMad=-1, CMde=-1, CYb=-1, CYr=1, CYdr=1, Clb=-1, Clp=-1, Clr=1, Clda=1, Cldr=1,
            Cnb=1, Cnr=-1, Cnda=-1, Cndr=-1, CLq=1, CLde=1)
for _l in LOADINGS:
    _d = derivatives(_l)
    for _k, _s in SIGN.items():
        assert _s * _d[_k] > 0.0, f"{_l}: the sign of {_k}"


# ================================================================== the linear model
def _mode(lam):
    """Natural frequency, damping ratio, period and time to half amplitude of a complex root; time
    constant and time to half (or, unstable, to double) amplitude of a real one."""
    if abs(lam.imag) > 1e-9:
        wn = abs(lam)
        return dict(lam=lam, wn=wn, zeta=-lam.real / wn, T=2.0 * math.pi / abs(lam.imag), wd=abs(lam.imag),
                    t_half=math.log(2.0) / abs(lam.real))
    return dict(lam=lam.real, tau=-1.0 / lam.real, t_half=math.log(2.0) / abs(lam.real))


class Model:
    """The linear model of one loading in level flight at V, about the trimmed state.

    Longitudinal states: u (m/s), alpha (rad), q (rad/s), theta (rad); control: the elevator.
    Lateral states: beta (rad), p, r (rad/s), phi (rad); controls: the ailerons and the rudder.
    The x axis lies along the velocity of the trimmed flight. The trim angle of attack of the example
    is under one degree, so the inertia about the fuselage axes is used as it is."""

    def __init__(self, loading, V=V_CR, over=None, inertia=None, throttle="fixed", **kw):
        self.loading, self.V = loading, V
        self.m = dict(mass(loading), **(inertia or {}))
        d = self.d = derivatives(loading, V, **kw)
        d.update(over or {})
        m, M_ = self.m, self.m["M"]
        qS = 0.5 * RHO * V * V * S
        self.qbar = 0.5 * RHO * V * V
        D = qS * d["CD"]
        self.op = X.throttle_for(V, D)
        t0, h = self.op["thr"], 0.05
        self.T0 = D
        # thrust against speed with the throttle lever held (0 for a thrust that does not change)
        self.dTdV = 0.0 if throttle == "constant thrust" else (X.operate(V + h, t0)["T"] - X.operate(V - h, t0)["T"]) / (2 * h)
        c, b = CBAR, B
        self.Xu = (-2.0 * qS * d["CD"] / V + self.dTdV) / M_
        self.Xa = qS * (d["CL"] - d["CDa"]) / M_
        self.Zu = -2.0 * qS * d["CL"] / (V * M_)
        self.Za = -qS * (d["CLa"] + d["CD"]) / M_
        self.Zq = -qS * d["CLq"] * c / (2.0 * V) / M_
        self.Zde = -qS * d["CLde"] / M_
        k = qS * c / m["Iyy"]
        self.Ma, self.Mq, self.Mad, self.Mde = (k * d["CMa"], k * c / (2 * V) * d["CMq"], k * c / (2 * V) * d["CMad"],
                                                k * d["CMde"])
        self.Yb, self.Yr, self.Ydr = qS * d["CYb"] / M_, qS * b / (2 * V) * d["CYr"] / M_, qS * d["CYdr"] / M_
        kx, kz, h2 = qS * b / m["Ixx"], qS * b / m["Izz"], b / (2 * V)
        self.Lb, self.Lp, self.Lr = kx * d["Clb"], kx * h2 * d["Clp"], kx * h2 * d["Clr"]
        self.Lda, self.Ldr = kx * d["Clda"], kx * d["Cldr"]
        self.Nb, self.Np, self.Nr = kz * d["Cnb"], kz * h2 * d["Cnp"], kz * h2 * d["Cnr"]
        self.Nda, self.Ndr = kz * d["Cnda"], kz * d["Cndr"]

    # ---- longitudinal
    def long(self):
        """A (4 x 4) and B (4 x 1), states u, alpha, q, theta."""
        V = self.V
        a_u, a_a, a_q, a_d = self.Zu / V, self.Za / V, 1.0 + self.Zq / V, self.Zde / V
        A = np.array([[self.Xu, self.Xa, 0.0, -G],
                      [a_u, a_a, a_q, 0.0],
                      [self.Mad * a_u, self.Ma + self.Mad * a_a, self.Mq + self.Mad * a_q, 0.0],
                      [0.0, 0.0, 1.0, 0.0]])
        return A, np.array([[0.0], [a_d], [self.Mde + self.Mad * a_d], [0.0]])

    def long_modes(self):
        e = [z for z in np.linalg.eigvals(self.long()[0]).astype(complex) if z.imag >= 0]
        e.sort(key=abs)
        assert len(e) == 2 and all(z.imag > 0 for z in e), "two oscillations"
        return dict(phugoid=_mode(e[0]), short=_mode(e[1]))

    def long_approx(self):
        """Short period with the speed held; the phugoid of Lanchester (constant angle of attack and constant
        thrust), and the one of page 10.3, slowed by the pitch damping and with the damping of the propeller:
        the two lowest terms of the characteristic equation give w^2 = 2 (g / V)^2 (-Ma) / w_sp^2."""
        V, d = self.V, self.d
        w2 = self.Za * self.Mq / V - self.Ma
        wn = math.sqrt(w2)
        z = -(self.Mq + self.Mad + self.Za / V) / (2.0 * wn)
        wp = math.sqrt(2.0) * G / V
        wc = wp * math.sqrt(-self.Ma) / wn
        zc = -self.Xu / (2.0 * wc)
        return dict(short=dict(wn=wn, zeta=z, T=2 * math.pi / (wn * math.sqrt(1 - z * z))),
                    lanchester=dict(wn=wp, zeta=d["CD"] / (math.sqrt(2.0) * d["CL"]), T=2 * math.pi / wp),
                    phugoid=dict(wn=wc, zeta=zc, T=2 * math.pi / (wc * math.sqrt(1 - zc * zc))))

    # ---- lateral
    def lat(self):
        """A (4 x 4) and B (4 x 2: ailerons, rudder), states beta, p, r, phi, with the product of inertia."""
        V, m = self.V, self.m
        i1, i3 = m["Ixz"] / m["Ixx"], m["Ixz"] / m["Izz"]
        E = np.array([[1.0, -i1], [-i3, 1.0]])
        R = np.linalg.solve(E, np.array([[self.Lb, self.Lp, self.Lr, 0.0], [self.Nb, self.Np, self.Nr, 0.0]]))
        U = np.linalg.solve(E, np.array([[self.Lda, self.Ldr], [self.Nda, self.Ndr]]))
        A = np.array([[self.Yb / V, 0.0, self.Yr / V - 1.0, G / V], R[0], R[1], [0.0, 1.0, 0.0, 0.0]])
        return A, np.vstack([[0.0, self.Ydr / V], U, [0.0, 0.0]])

    def lat_modes(self):
        e = np.linalg.eigvals(self.lat()[0]).astype(complex)
        osc = [z for z in e if z.imag > 1e-9]
        real = sorted([z for z in e if abs(z.imag) <= 1e-9], key=abs)
        assert len(osc) == 1 and len(real) == 2, "one oscillation and two real roots"
        return dict(dutch=_mode(osc[0]), spiral=_mode(real[0]), roll=_mode(real[1]))

    def lat_approx(self):
        V = self.V
        w2 = self.Nb + self.Yb * self.Nr / V
        wn = math.sqrt(w2)
        z = -(self.Yb / V + self.Nr) / (2.0 * wn)
        num_ = self.Lb * self.Nr - self.Nb * self.Lr
        return dict(dutch=dict(wn=wn, zeta=z, T=2 * math.pi / (wn * math.sqrt(1 - z * z))),
                    roll=dict(tau=-1.0 / self.Lp),
                    spiral_simple=num_ / self.Lb,
                    spiral=G / V * num_ / (self.Lp * self.Nb - self.Lb * (self.Np - G / V)))


def pitch_only(mod):
    """Pitching at constant speed on a straight path, alpha = theta: the mass, spring and damper of page
    10.3. Returns the spring and the damper per unit of pitch inertia, the frequency and the damping."""
    spring, damper = -mod.Ma, -(mod.Mq + mod.Mad)
    wn = math.sqrt(spring)
    return dict(spring=spring, damper=damper, wn=wn, zeta=damper / (2.0 * wn))


def elevator_per_g(mod):
    """Elevator (deg, negative = trailing edge up) for one more g in a steady pull-up at constant speed:
    the two equations of the short period with alpha and q constant and q = g / V, the lift of the
    elevator and of the pitch rate left out."""
    return math.degrees(G / mod.Mde * (mod.Ma / mod.Za - mod.Mq / mod.V))


def short_period_case(loading="Loaded", dx=0.0, arm=1.0, inertia=1.0):
    """The Model of a loading with one change at a time: the center of gravity moved aft by dx (fraction of
    the MAC), the tail arm times `arm` with the same tail area, the pitch inertia times `inertia`."""
    x = mass(loading)["xcg"] + dx
    over = {}
    if arm != 1.0:
        aT, VH, dw, r = N("aT"), N("VH") * arm, N("dw"), GEO["St_S"]
        d = derivatives(loading, xcg=x)
        over = dict(CMa=d["CLa"] * (x - 0.25) - aT * (1.0 - dw) * VH, CLq=2.0 * VH * aT, CMq=_RATE["CMq"] * arm ** 2,
                    CMad=_RATE["CMadot"] * arm ** 2, CMde=aT * tau(GEO["E"]) * (r * (x - 0.25) - VH))
    return Model(loading, over=over, xcg=x, inertia=dict(Iyy=mass(loading)["Iyy"] * inertia))


# ================================================================== the six equations
def nonlinear(mod):
    """dx/dt = f(x, u) of the six rigid-body equations with the aerodynamic model of `mod`, thrust from
    the propeller at the trimmed throttle, on a flat earth. x = (u, v, w, p, q, r, phi, theta) in the
    axes of the trimmed flight, control = (elevator, aileron, rudder) from their trimmed positions."""
    d, m, V0 = mod.d, mod.m, mod.V
    J = np.array([[m["Ixx"], 0.0, -m["Ixz"]], [0.0, m["Iyy"], 0.0], [-m["Ixz"], 0.0, m["Izz"]]])
    Ji = np.linalg.inv(J)
    M_ = m["M"]
    vs = np.arange(V0 - 14, V0 + 12, 0.25)
    if mod.dTdV == 0.0:
        ts = np.full_like(vs, mod.T0)
    else:
        # only the speeds at which the propeller data give an operating point; np.interp holds the ends
        pts = [(float(v), X.operate(float(v), mod.op["thr"])) for v in vs]
        vs = np.array([v for v, o in pts if o is not None])
        ts = np.array([o["T"] for v, o in pts if o is not None])
        assert vs[0] < V0 - 5.0 and vs[-1] > V0 + 2.0, "the thrust table brackets the trimmed speed"

    def f(x, ctl):
        u, v, w, p, q, r, phi, th = x
        de, da, dr = ctl
        V = math.sqrt(u * u + v * v + w * w)
        al, be = math.atan2(w, u), math.asin(v / V)
        qS = 0.5 * RHO * V * V * S
        ph, qh, rh = p * B / (2 * V), q * CBAR / (2 * V), r * B / (2 * V)
        CL = d["CL"] + d["CLa"] * al + d["CLq"] * qh + d["CLde"] * de
        # the drag follows the lift due to the angle of attack
        CD = d["CD"] + d["CDCL"] * d["CLa"] * al
        CY = d["CYb"] * be + d["CYr"] * rh + d["CYdr"] * dr
        ca, sa = math.cos(al), math.sin(al)
        T = mod.T0 + mod.dTdV * (V - V0) if abs(V - V0) < 0.01 else float(np.interp(V, vs, ts))
        Fx = T + qS * (CL * sa - CD * ca) - M_ * G * math.sin(th)
        Fy = qS * CY + M_ * G * math.cos(th) * math.sin(phi)
        Fz = -qS * (CL * ca + CD * sa) + M_ * G * math.cos(th) * math.cos(phi)
        du, dv, dw = Fx / M_ + r * v - q * w, Fy / M_ + p * w - r * u, Fz / M_ + q * u - p * v
        alphadot = (u * dw - w * du) / (u * u + w * w)
        L = qS * B * (d["Clb"] * be + d["Clp"] * ph + d["Clr"] * rh + d["Clda"] * da + d["Cldr"] * dr)
        Mm = qS * CBAR * (d["CMa"] * al + d["CMq"] * qh + d["CMad"] * alphadot * CBAR / (2 * V) + d["CMde"] * de)
        Nn = qS * B * (d["Cnb"] * be + d["Cnp"] * ph + d["Cnr"] * rh + d["Cnda"] * da + d["Cndr"] * dr)
        om = np.array([p, q, r])
        dom = Ji @ (np.array([L, Mm, Nn]) - np.cross(om, J @ om))
        return np.array([du, dv, dw, *dom, p + math.tan(th) * (q * math.sin(phi) + r * math.cos(phi)),
                         q * math.cos(phi) - r * math.sin(phi)])
    return f


def x_trim(mod):
    return np.array([mod.V, 0, 0, 0, 0, 0, 0, 0], float)


def rk4(f, x0, t, ctl):
    """Fourth-order Runge-Kutta on the times t; ctl(t) gives the controls."""
    x = np.array(x0, float)
    out = [x.copy()]
    for a, b_ in zip(t[:-1], t[1:]):
        h = b_ - a
        um = ctl(0.5 * (a + b_))
        k1 = f(x, ctl(a))
        k2 = f(x + 0.5 * h * k1, um)
        k3 = f(x + 0.5 * h * k2, um)
        k4 = f(x + h * k3, ctl(b_))
        x = x + h / 6.0 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(x.copy())
    return np.array(out)


def numeric_matrices(mod, h=1e-5):
    """The two matrices of `mod` by central differences of the six equations: an independent check."""
    f, x0 = nonlinear(mod), x_trim(mod)
    assert np.max(np.abs(f(x0, (0, 0, 0)))) < 1e-9, "the reference state is an equilibrium"
    F = np.zeros((8, 8))
    for i in range(8):
        e = np.zeros(8)
        e[i] = h
        F[:, i] = (f(x0 + e, (0, 0, 0)) - f(x0 - e, (0, 0, 0))) / (2 * h)
    V = mod.V
    iu = [0, 2, 4, 7]                       # u, w, q, theta
    s = np.diag([1.0, 1.0 / V, 1.0, 1.0])   # alpha = w / V
    Al = s @ F[np.ix_(iu, iu)] @ np.linalg.inv(s)
    il = [1, 3, 5, 6]                       # v, p, r, phi
    Aq = s = np.diag([1.0 / V, 1.0, 1.0, 1.0])
    Aq = s @ F[np.ix_(il, il)] @ np.linalg.inv(s)
    return Al, Aq


for _l in LOADINGS:
    _mod = Model(_l)
    _Al, _Aq = numeric_matrices(_mod)
    assert np.allclose(_Al, _mod.long()[0], atol=2e-4, rtol=1e-4), f"{_l}: the longitudinal matrix"
    assert np.allclose(_Aq, _mod.lat()[0], atol=2e-4, rtol=1e-4), f"{_l}: the lateral matrix"


# ================================================================== reading a record
def peaks(t, y):
    """Times and values of the extremes of y(t), maxima and minima, refined by a parabola."""
    i = np.where((y[1:-1] - y[:-2]) * (y[2:] - y[1:-1]) < 0)[0] + 1
    tt, yy = [], []
    for k in i:
        a, b_, c = y[k - 1], y[k], y[k + 1]
        s = 0.5 * (a - c) / (a - 2 * b_ + c)
        tt.append(t[k] + s * (t[k + 1] - t[k]))
        yy.append(b_ - 0.25 * (a - c) * s)
    return np.array(tt), np.array(yy)


def decrement(x1, x2, n=1):
    """Logarithmic decrement per cycle and damping ratio from two extremes n cycles apart."""
    dl = math.log(abs(x1 / x2)) / n
    return dl, dl / math.sqrt(4.0 * math.pi ** 2 + dl ** 2)


def doublet(size, half, t0=0.0):
    """A doublet: +size for `half` seconds from t0, then -size for the same time."""
    return lambda t: size if t0 <= t < t0 + half else (-size if t0 + half <= t < t0 + 2 * half else 0.0)


def linear_response(A, B_, x0, t, ctl):
    return rk4(lambda x, u: A @ x + (B_ @ np.atleast_1d(u)), x0, t, ctl)


# ================================================================== the modes, measured on a record
@lru_cache(None)
def measured_modes(loading="Loaded"):
    """Period and damping of the phugoid and of the Dutch roll, and the time constants of the roll and
    of the spiral, read from time simulations of the six equations (not of the matrices): an
    independent check of the eigenvalues, with the steps of page 10.4."""
    mod = Model(loading)
    f, x0 = nonlinear(mod), x_trim(mod)
    out = {}
    # phugoid: a small speed error along the eigenvector, elevator held
    A = mod.long()[0]
    lam, vec = np.linalg.eig(A)
    v = np.real(vec[:, int(np.argmin(np.abs(lam) + (lam.imag < 0)))])
    v = v / abs(v[0]) * 0.05
    t = np.arange(0.0, 40.0, 0.01)
    y = rk4(f, x0 + np.array([v[0], 0, v[1] * mod.V, 0, v[2], 0, 0, v[3]]), t, lambda t_: (0, 0, 0))[:, 0] - mod.V
    tp, yp = peaks(t, y)
    dl = 2.0 * math.log(abs(yp[0] / yp[1]))
    out["phugoid"] = dict(T=2.0 * (tp[1] - tp[0]), zeta=dl / math.sqrt(4 * math.pi ** 2 + dl ** 2))
    # Dutch roll: a small sideslip along the eigenvector, controls held
    A = mod.lat()[0]
    lam, vec = np.linalg.eig(A)
    v = np.real(vec[:, int(np.argmax(lam.imag))])
    v = v / abs(v[0]) * 0.001
    t = np.arange(0.0, 4.0, 0.002)
    y = rk4(f, x0 + np.array([0, v[0] * mod.V, 0, v[1], 0, v[2], v[3], 0]), t, lambda t_: (0, 0, 0))[:, 5]
    tp, yp = peaks(t, y)
    _, z = decrement(yp[0], yp[2])
    out["dutch"] = dict(T=tp[2] - tp[0], zeta=z)
    # roll: the real root, from the slope of ln p
    i = int(np.argmin(np.real(lam)))
    v = np.real(vec[:, i])
    v = v / abs(v[1]) * 0.01
    t = np.arange(0.0, 0.2, 0.0005)
    y = rk4(f, x0 + np.array([0, v[0] * mod.V, 0, v[1], 0, v[2], v[3], 0]), t, lambda t_: (0, 0, 0))[:, 3]
    out["roll"] = dict(tau=t[200] / math.log(y[0] / y[200]))
    # spiral: the smallest real root, from the bank angle
    i = int(np.argmin(np.abs(lam)))
    v = np.real(vec[:, i])
    v = v / abs(v[3]) * 0.002
    t = np.arange(0.0, 30.0, 0.01)
    y = rk4(f, x0 + np.array([0, v[0] * mod.V, 0, v[1], 0, v[2], v[3], 0]), t, lambda t_: (0, 0, 0))[:, 6]
    out["spiral"] = dict(tau=t[-1] / math.log(y[0] / y[-1]))
    # short period: its two roots fitted to the recorded pitch rate of a free response
    A = mod.long()[0]
    lam, vec = np.linalg.eig(A)
    k = int(np.argmax(lam.imag))
    v = np.real(vec[:, k])
    v = v / abs(v[1]) * 0.001
    t = np.arange(0.0, 0.6, 0.001)
    y = rk4(f, x0 + np.array([v[0], 0, v[1] * mod.V, 0, v[2], 0, 0, v[3]]), t, lambda t_: (0, 0, 0))[:, 4]
    # y(t + 2h) = a y(t + h) + b y(t): the two roots of the oscillation from the record alone
    h = 40
    M2 = np.column_stack([y[h:-h], y[:-2 * h]])
    a, b_ = np.linalg.lstsq(M2, y[2 * h:], rcond=None)[0]
    z_ = np.roots([1.0, -a, -b_]).astype(complex)[0]
    s_ = np.log(z_) / (h * 0.001)
    out["short"] = dict(T=2 * math.pi / abs(s_.imag), zeta=-s_.real / abs(s_))
    return out


for _l in LOADINGS:
    _mod, _r = Model(_l), measured_modes(_l)
    _lo, _la = _mod.long_modes(), _mod.lat_modes()
    for _k, _m in (("phugoid", _lo["phugoid"]), ("short", _lo["short"]), ("dutch", _la["dutch"])):
        assert abs(_r[_k]["T"] / _m["T"] - 1.0) < 0.01, f"{_l}, {_k}: the period of the simulation, {_r[_k]['T']} {_m['T']}"
        assert abs(_r[_k]["zeta"] / _m["zeta"] - 1.0) < 0.02, f"{_l}, {_k}: the damping, {_r[_k]['zeta']} {_m['zeta']}"
    for _k in ("roll", "spiral"):
        assert abs(_r[_k]["tau"] / _la[_k]["tau"] - 1.0) < 0.02, f"{_l}, {_k}: the time constant, {_r[_k]} {_la[_k]}"


# ================================================================== the difficult cases (page 10.5)
def steady_sideslip(beta_deg, V, loading="Loaded", fin=True, dihedral=None):
    """Rudder, aileron and bank angle (deg) that hold a steady sideslip on a straight, level path:
    the yawing moment, the rolling moment and the side force are all zero."""
    d = derivatives(loading, V, dihedral=dihedral)
    be = math.radians(beta_deg)
    clb = d["Clb"] if fin else d["Clb_wing"]
    A = np.array([[d["Cndr"], d["Cnda"], 0.0], [d["Cldr"], d["Clda"], 0.0], [d["CYdr"], 0.0, d["CL"]]])
    dr, da, ph = np.linalg.solve(A, -be * np.array([d["Cnb"], clb, d["CYb"]]))
    return dict(dr=math.degrees(dr), da=math.degrees(da), phi=math.degrees(ph), CL=d["CL"], Cnda=d["Cnda"])


def glide(V, n=1.0, w=None):
    """Power-off sink rate (m/s) and glide angle (deg) at airspeed V and load factor n; the drag of a
    stopped or turning propeller is not included."""
    w = X.W if w is None else w
    D = X.drag(V, w, n)[0]
    return dict(D=D, sink=V * D / w, gamma=math.degrees(math.asin(D / w)), CL=n * w / (0.5 * RHO * V * V * S))


def power_loss(hold_path, h0, dt=0.0005, t_end=8.0):
    """Point mass after a loss of power in the climb at 1.2 V_s on a nominal pack. hold_path: the pilot
    keeps the flight-path angle of the climb, so the angle of attack rises until the wing stalls.
    Otherwise the elevator stays where it is and the angle of attack, so the lift coefficient, does not
    change. Returns t, V, h, gamma (rad) and the lift coefficient."""
    V0 = X.K_SPEED * X.stall_speed()
    g0 = math.radians(X.climb_at(V0, X.W, "nominal")["gamma"])
    m = X.M
    qS = lambda V: 0.5 * RHO * V * V * S          # noqa: E731
    CL0 = X.W * math.cos(g0) / qS(V0)
    V, h, g, t = V0, h0, g0, 0.0
    rows = []
    while t <= t_end and h > 0.0:
        CL = X.W * math.cos(g) / qS(V) if hold_path else CL0
        rows.append((t, V, h, g, CL))
        if hold_path and CL >= CLMAX:
            break
        D = qS(V) * float(cd_trim(CL, X.XCG))
        dV = -D / m - G * math.sin(g)
        dg = 0.0 if hold_path else (qS(V) * CL / m - G * math.cos(g)) / V
        h += V * math.sin(g) * dt
        V, g, t = V + dV * dt, g + dg * dt, t + dt
    return np.array(rows)


def turn_back(bank_deg=45, angle_deg=210):
    """Height lost in a gliding turn at 1.2 times the stall speed of the turn, and the height paid for
    the speed gained from the climb speed to the turn speed."""
    n = 1.0 / math.cos(math.radians(bank_deg))
    V = X.K_SPEED * X.stall_speed() * math.sqrt(n)
    R = V * V / (G * math.tan(math.radians(bank_deg)))
    t = math.radians(angle_deg) * R / V
    s = glide(V, n)
    V0 = X.K_SPEED * X.stall_speed()
    return dict(n=n, V=V, R=R, t=t, sink=s["sink"], dh_turn=s["sink"] * t, dh_speed=(V * V - V0 * V0) / (2 * G))


# ================================================================== two design changes
BATTERY_FWD = 0.015                    # m, the battery moved toward the nose: its front then stops short of the firewall
DIHEDRAL_NEW = 4.0                     # deg


def with_battery_moved(dx=BATTERY_FWD):
    """Center of gravity (fraction of the MAC) and pitch inertia of each loading with the battery dx
    farther forward (the rest of the layout unchanged)."""
    out = {}
    rows = E8.mass_table()
    bat, wall = ([r for r in rows if r["name"] == n][0] for n in ("Battery", "Firewall and motor mount"))
    mb = bat["m"] / 1000.0
    room = bat["pos"][0] - dx - bat["size"][0] / 2000.0 - (wall["pos"][0] + wall["size"][0] / 2000.0)
    assert room > 0.0, "the battery stays behind the firewall"
    for l in LOADINGS:
        new = []
        for r in rows:
            if l != "Loaded" and r["group"] == "payload":
                continue
            r = dict(r)
            if r["name"] == "Battery":
                r["pos"] = (r["pos"][0] - dx, r["pos"][1], r["pos"][2])
            new.append(r)
        p = E8._properties(new)
        out[l] = dict(xcg=p["cg_mac"], Iyy=p["Iyy"], Ixx=p["Ixx"], Izz=p["Izz"], Ixz=p["Ixz"])
        close = mass(l)["xcg"] - mb * dx / p["M"] / CBAR
        assert abs(close - p["cg_mac"]) < 1e-6, "the shift of the center of gravity is m_b dx / M"
    return out


def changed(loading, battery=False, dihedral=None):
    """The Model of a loading with one or both changes."""
    kw, ine = {}, None
    if battery:
        p = with_battery_moved()[loading]
        kw["xcg"] = p["xcg"]
        ine = dict(xcg=p["xcg"], Iyy=p["Iyy"], Ixx=p["Ixx"], Izz=p["Izz"], Ixz=p["Ixz"])
    if dihedral is not None:
        kw["dihedral"] = dihedral
    return Model(loading, inertia=ine, **kw)


def elevator_at(CL, xcg):
    """Elevator (deg) that trims the lift coefficient CL out of ground effect."""
    return float(E5.trim(CL, xcg)[1])


def ground_effect_elevator(CL, xcg, share):
    """Extra elevator (deg, negative = trailing edge up) when the ground removes `share` of the
    downwash at the tail: the tail rises in angle of attack by share x epsilon."""
    clt = float(E5.tail_lift(CL, xcg))
    eps = GEO["kappa"] * (CL - GEO["St_S"] * clt) / (math.pi * EX["AR"])
    return math.degrees(eps), -share * math.degrees(eps) / tau(GEO["E"])


if __name__ == "__main__":
    np.set_printoptions(precision=4, suppress=True, linewidth=140)
    for l in LOADINGS:
        print("=====", l, {k: round(float(v), 5) for k, v in mass(l).items() if k != "I"})
        d = derivatives(l)
        print({k: round(float(v), 4) for k, v in d.items()})
        print("alpha, de deg", math.degrees(d["alpha"]), math.degrees(d["de"]))
        o = Model(l)
        print("dT/dV", o.dTdV, "thr", o.op["thr"], "T0", o.T0, "CD", d["CD"])
        print({k: round(getattr(o, k), 4) for k in "Xu Xa Zu Za Zq Zde Ma Mq Mad Mde Yb Yr Ydr Lb Lp Lr Lda Ldr Nb Np Nr Nda Ndr".split()})
        print(o.long()[0]); print(o.lat()[0])
        print("long", o.long_modes()); print("approx", o.long_approx())
        print("lat", o.lat_modes()); print("approx", o.lat_approx())
        o2 = Model(l, over=dict(Clb=d["Clb_wing"]))
        print("lat without the fin term", o2.lat_modes())
    print("measured", {l: measured_modes(l) for l in LOADINGS})
    Va = X.K_APP * X.stall_speed()
    b = math.degrees(math.atan(GEO["crosswind"]))
    print("sideslip", b, Va, steady_sideslip(b, Va), steady_sideslip(b, Va, fin=False), steady_sideslip(b, X.K_APP * X.stall_speed(X.EMPTY["W"]), "Without payload"))
    a = power_loss(True, 10.0); print("held", a[-1], "V0", a[0])
    c = power_loss(False, 10.0); i = int(np.argmin(c[:, 1])); print("free: least speed", c[i], "end", c[-1], "top", c[:, 2].max())
    print("glide", glide(X.K_SPEED * X.stall_speed()), "turn", turn_back())
    print("battery", with_battery_moved())
    for l in LOADINGS:
        for kw in ({}, dict(battery=True), dict(dihedral=4.0), dict(battery=True, dihedral=4.0)):
            o = changed(l, **kw)
            lo, la = o.long_modes(), o.lat_modes()
            print(l, kw, "SM", round(N("x_np") - o.m["xcg"], 4), "wsp", round(lo["short"]["wn"], 2), "z", round(lo["short"]["zeta"], 3),
                  "dr", round(la["dutch"]["wn"], 2), round(la["dutch"]["zeta"], 3), "spiral lam", round(la["spiral"]["lam"], 4), "t", round(la["spiral"]["t_half"], 1),
                  "deCLmax", round(elevator_at(CLMAX, o.m["xcg"]), 2), "Clb", round(o.d["Clb"], 4))
    print("ge", ground_effect_elevator(CLMAX, X.XCG, 0.5), elevator_at(CLMAX, X.XCG))

"""The example of Chapter 2 and the five constraint equations.

The example is the survey aircraft of Chapter 1, an invented aircraft for an invented
customer. Every number in EX is invented for these notes: the five requirements, the
assumptions and the mass. None of them is a given of the course RFP and none is a value of
an aircraft designed for it.

The functions give the power loading W/P (N/W, shaft power) that each requirement allows
at a wing loading W/S (N/m^2); they take numpy arrays. A design meets a requirement when
its W/P is at or below the value returned, and the stall requirement when its W/S is at or
below ws_stall().
"""
import math

import numpy as np

EX = dict(
    # conditions
    rho=1.225,        # kg/m^3, air density at sea level in the standard atmosphere
    g=9.81,           # m/s^2
    # requirements (invented)
    V_s=12,           # m/s, stall speed, at most
    V_cr=24,          # m/s, cruise speed to the field and back
    gamma=6,          # deg, climb angle after takeoff, at least
    V_turn=16,        # m/s, speed in the turn between two survey lines
    R=40,             # m, radius of that turn, at most
    s_TO=30,          # m, takeoff from dry, short grass, no wind (the threshold of Chapter 1)
    # assumptions (invented)
    CLmax=1.4,        # maximum lift coefficient of the whole aircraft
    AR=6.5,           # aspect ratio
    e=0.78,           # Oswald efficiency factor
    CD0=0.032,        # zero-lift drag coefficient of the whole aircraft, landing gear included
    Phi=0.75,         # throttle setting in cruise
    mu=0.08,          # rolling friction coefficient on dry, short grass
    k_TO=1.2,         # liftoff speed over stall speed
    CLG=0.5,          # lift coefficient during the ground roll
    # propeller efficiencies at full throttle; the thrust eta P / V falls as the speed rises
    eta_to=0.50,      # at the liftoff speed: the thrust of the ground roll is held at this value
    eta_cl=0.50,      # climb, flown at the liftoff speed, so the same number
    eta_tu=0.55,      # turn
    eta_cr=0.72,      # cruise
    margin=1.1,       # both coordinates of the corner are divided by this
    mass=3.8,         # kg, the current mass estimate of Chapter 1
    eta_motor=0.80,   # efficiency of the motor and the speed controller together
)
POWER_NAMES = ("cruise", "climb", "turn", "takeoff")      # the four constraints on W/P, in page order


def k_of(x):
    """Induced drag factor k = 1/(pi AR e)."""
    return 1.0 / (math.pi * x["AR"] * x["e"])


def ld_max(x):
    return 1.0 / (2.0 * math.sqrt(x["CD0"] * k_of(x)))


def ws_stall(x):
    """Highest wing loading the stall speed allows, N/m^2."""
    return 0.5 * x["rho"] * x["V_s"] ** 2 * x["CLmax"]


def v_min_power(x):
    """Speed for minimum power at the stall wing loading: 3^(-1/4) of the speed for (L/D)max,
    with the factor rounded to 0.76 as the lecture prints it."""
    v_ld = math.sqrt(2.0 * ws_stall(x) / x["rho"] * math.sqrt(k_of(x) / x["CD0"]))
    return 0.76 * v_ld


def v_liftoff(x):
    return x["k_TO"] * x["V_s"]


def v_climb(x):
    """Climb speed of the example: the liftoff speed. The speed for minimum power is below it
    (asserted), so the aircraft would have to slow down after liftoff to climb there."""
    assert v_min_power(x) < v_liftoff(x), "the minimum-power speed is below the liftoff speed"
    return v_liftoff(x)


def ld_climb(x):
    """Lift-to-drag ratio at the climb speed and the stall wing loading."""
    cl = ws_stall(x) / (0.5 * x["rho"] * v_climb(x) ** 2)
    return cl / (x["CD0"] + k_of(x) * cl ** 2)


def load_factor(x):
    """Load factor of a level turn of radius R at speed V_turn."""
    return math.sqrt(1.0 + (x["V_turn"] ** 2 / (x["R"] * x["g"])) ** 2)


def wp_cruise(ws, x):
    return x["eta_cr"] * x["Phi"] / (0.5 * 1.1 * x["CD0"] * x["rho"] * x["V_cr"] ** 3) * np.asarray(ws, float)


def wp_level(ws, x, V, eta, n=1.0, throttle=1.0):
    """Level flight or a level turn at load factor n with the full drag polar."""
    ws = np.asarray(ws, float)
    q = 0.5 * x["rho"] * V ** 2
    return eta * throttle / (q * V * (x["CD0"] / ws + k_of(x) * (n / q) ** 2 * ws))


def wp_climb(ws, x):
    """Climb at the climb speed, with the lift-to-drag ratio of the stall wing loading at every
    wing loading: a horizontal line."""
    val = x["eta_cl"] / (v_climb(x) * (1.0 / ld_climb(x) + math.sin(math.radians(x["gamma"]))))
    return val + 0.0 * np.asarray(ws, float)


def wp_climb_at(ws, x):
    """Climb at the climb speed with the lift-to-drag ratio of the wing loading ws itself."""
    return wp_level_plus(ws, x, v_climb(x), x["eta_cl"], math.sin(math.radians(x["gamma"])))


def wp_level_plus(ws, x, V, eta, extra):
    ws = np.asarray(ws, float)
    q = 0.5 * x["rho"] * V ** 2
    return eta / (V * (q * x["CD0"] / ws + k_of(x) * ws / q + extra))


def wp_turn(ws, x):
    return wp_level(ws, x, x["V_turn"], x["eta_tu"], n=load_factor(x))


def cdg(x):
    """Ground-roll drag coefficient less the friction the wing's lift removes."""
    return x["CD0"] + k_of(x) * x["CLG"] ** 2 - x["mu"] * x["CLG"]


def clr(x):
    """Lift coefficient at liftoff."""
    return x["CLmax"] / x["k_TO"] ** 2


def tw_takeoff(ws, x):
    """Thrust-to-weight ratio for which the ground roll, from rest to liftoff, is s_TO: the
    integral of V dV / (g [T/W - mu - q C_DG / (W/S)]) with a constant thrust."""
    ws = np.asarray(ws, float)
    xx = x["rho"] * x["g"] * cdg(x) * x["s_TO"] / ws
    return x["mu"] + (cdg(x) / clr(x)) / (-np.expm1(-xx))


def wp_takeoff(ws, x):
    ws = np.asarray(ws, float)
    v_to = np.sqrt(2.0 * ws / (x["rho"] * clr(x)))
    return x["eta_to"] / (v_to * tw_takeoff(ws, x))


WP = dict(cruise=wp_cruise, climb=wp_climb, turn=wp_turn, takeoff=wp_takeoff)


def lines(ws, x=EX):
    """The four power-loading constraints at the wing loadings ws: name -> array."""
    return {name: WP[name](ws, x) for name in POWER_NAMES}


def lowest(ws, x=EX):
    """The lowest of the four power loadings at ws: the upper edge of the design space."""
    return np.min(np.vstack(list(lines(ws, x).values())), axis=0)


def corner(x=EX):
    """The corner at the stall limit: (W/S, W/P, name of the constraint that sets W/P)."""
    ws = ws_stall(x)
    at = {name: float(WP[name](ws, x)) for name in POWER_NAMES}
    name = min(at, key=at.get)
    return ws, at[name], name, at


def apex(x=EX):
    """The point of the design space with the highest power loading, left of the stall limit:
    (W/S, W/P). Found on a fine grid; for EX it is where the cruise line meets the takeoff curve."""
    ws = np.linspace(5.0, ws_stall(x), 200001)
    low = lowest(ws, x)
    i = int(np.argmax(low))
    return float(ws[i]), float(low[i])


def ground_roll(tw, ws, x, steps=20000):
    """Ground roll (m) by numerical integration of V dV / (g [T/W - mu - q C_DG / (W/S)]) from rest
    to the liftoff speed, for a check of tw_takeoff()."""
    v_to = math.sqrt(2.0 * ws / (x["rho"] * clr(x)))
    v = (np.arange(steps) + 0.5) * v_to / steps
    acc = x["g"] * (tw - x["mu"] - 0.5 * x["rho"] * v ** 2 * cdg(x) / ws)
    return float(np.sum(v / acc) * v_to / steps)

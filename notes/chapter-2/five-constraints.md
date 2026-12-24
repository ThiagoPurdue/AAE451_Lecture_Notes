---
title: "2.2 The five constraints"
short_title: 2.2 Five constraints
---

Constructing a constraint diagram requires one equation for each performance requirement. This page derives five common constraints: stall speed, cruise speed, climb, sustained turn, and takeoff. Each derivation begins with the force balance in a specific flight condition and expresses the result as a relation between power loading $W/P$ and wing loading $W/S$.

:::{note} Key takeaways
- Stall speed bounds wing loading directly and involves no power. The other four requirements bound power loading.
- All four power constraints follow from the same relation, $W/P = \eta_p / (V \cdot T/W)$, evaluated with the thrust-to-weight ratio required by each flight condition.
- Each constraint has a characteristic shape: a vertical line, a straight line through the origin, a horizontal line, a curve with a peak, and a decreasing curve.
- Each requirement supplies one parameter in its constraint equation; the remaining inputs are assumptions, and three of the constraints come with validity checks.
:::

## What the power constraints share

Four of the five constraints depend on installed power, and all four build on the same two foundational relations.

The first is the definition of {term}`propeller efficiency` from [page 2.1](constraint-diagram.md), $\eta_p = T V / P$. Solving for $P$ and dividing aircraft weight by shaft power gives the general power-loading equation:

:::{math}
:label: eq-wp-general
\frac{W}{P} = \frac{\eta_p}{V\,(T/W)}
:::

Formulating any power constraint requires two quantities: the airspeed $V$ of that flight condition and the required thrust-to-weight ratio $T/W$ at that speed. Full-throttle shaft power $P$ is treated as constant across airspeeds.

The second relation is the {term}`drag polar`, which relates total aircraft drag coefficient $C_D$ to lift coefficient $C_L$:

:::{math}
:label: eq-polar
C_D = C_{D_0} + k\,C_L^2 \qquad k = \frac{1}{\pi\,\text{AR}\,e}
:::

Here $C_{D_0}$ is the {term}`zero-lift drag coefficient`, AR is wing {term}`aspect ratio`, and $e$ is the Oswald efficiency factor. The first term represents parasite drag and the second represents induced drag (drag due to lift). Throughout, $q = \tfrac12 \rho V^2$ is the dynamic pressure, where $\rho$ is air density.

## Stall speed

The {term}`stall speed` $V_s$ is the minimum airspeed at which the wing can support the aircraft weight in level flight. Because a low stall speed permits slower approaches and shorter landings, most requirement sets place an upper limit on $V_s$.

:::{figure} figures/p22-level-forces.svg
:label: fig-level-forces
:alt: Side view of a small high-wing aircraft with a propeller at the nose, flying level to the left. A quartered circle marks the center of gravity. Lift, L, acts straight up from it and weight, W, straight down, with the same length. Thrust, T, acts forward from the nose and drag, D, backward from the tail, with the same length. A separate arrow shows the velocity, V, pointing left.
:width: 70%

Schematic of steady level flight. Lift equals weight and thrust equals drag. Drag is exaggerated for clarity; in practice, lift is roughly ten times drag.
:::

In steady level flight, lift balances weight ({numref}`fig-level-forces`). At stall, the wing operates at its {term}`maximum lift coefficient` $C_{L_\text{max}}$, so $W = \tfrac12 \rho V_s^2 S\,C_{L_\text{max}}$. Dividing both sides by wing area gives

:::{math}
:label: eq-stall
\frac{W}{S} = \tfrac12\,\rho\,V_s^2\,C_{L_\text{max}}
:::

Power does not appear in [](#eq-stall). A stall speed requirement fixes an upper limit on wing loading and plots as a vertical line; any design to the right has too little wing area to fly as slowly as required. A higher $C_{L_\text{max}}$ shifts this boundary to the right, allowing a smaller wing.

A landing distance requirement behaves the same way. Because landing ground roll scales with the square of touchdown speed, it also caps wing loading and adds a second vertical line.

:::{warning} Two things to get right in the stall constraint
The maximum lift coefficient in [](#eq-stall) is for the complete, trimmed aircraft. It is lower than the maximum lift coefficient of the 2D airfoil section alone; substituting section data here will undersize the wing.

The stall speed in [](#eq-stall) is a design target selected now, whereas the actual stall speed of the finished aircraft is computed later and will generally differ. Assign them distinct variable names in your analysis files.
:::

## Cruise speed

In steady level cruise, thrust equals drag, so the required thrust-to-weight ratio is drag divided by weight:

$$
\frac{T}{W} = \frac{q\,S\,C_D}{W} = \frac{q\,C_D}{W/S}
$$

At typical cruise speeds, the lift coefficient is low and induced drag is small compared to parasite drag. Approximating induced drag as 0.1 of parasite drag, $k\,C_L^2 = 0.1\,C_{D_0}$, gives $C_D = 1.1\,C_{D_0}$.

The constraint diagram uses full-throttle shaft power, whereas an aircraft normally cruises at partial throttle. If cruise uses a fraction $\Phi$ of full-throttle power (commonly 0.75), the shaft power in cruise is $\Phi P$. Substituting $T/W$ and $\Phi P$ into [](#eq-wp-general) with $q = \tfrac12 \rho V_\text{cr}^2$ yields

:::{math}
:label: eq-cruise
\frac{W}{P} = \left[\frac{\eta_p\,\Phi}{\tfrac12\,\rho\,V_\text{cr}^3\,(1.1\,C_{D_0})}\right]\frac{W}{S}
:::

Because everything inside the brackets is constant, the cruise constraint is a straight line through the origin. Any design above this line lacks the power to hold cruise speed $V_\text{cr}$. Notice that cruise speed enters as the cube: for a given drag coefficient, a 10% increase in cruise speed requires roughly one-third more power, rotating the line downward toward the horizontal axis.

:::{tip} Check the induced drag
After choosing a wing loading, compute the cruise lift coefficient $C_L = (W/S)/q$ and the ratio $k\,C_L^2 / C_{D_0}$. If it exceeds 0.2, replace [](#eq-cruise) with the turn constraint [](#eq-turn) evaluated at a load factor of 1 and scaled by $\Phi$, which models level flight using the full drag polar.
:::

## Climb

A climb requirement specifies that the aircraft gain altitude along a path inclined at climb angle $\gamma$ above the horizontal.

:::{figure} figures/p22-climb-forces.svg
:label: fig-climb-forces
:alt: Side view of the same aircraft climbing to the upper left. Ahead of the nose, a dashed line along the flight path and a horizontal line, the horizon, leave the same point, and the angle between them is gamma. Lift, L, acts from the center of gravity perpendicular to the flight path. Weight, W, acts straight down. Thrust, T, acts forward along the flight path and is almost twice as long as the drag, D, which acts backward along it.
:width: 80%

Schematic of a steady climb, with climb angle exaggerated for clarity. Because weight is no longer perpendicular to the flight path, thrust must balance both drag and the component of weight along the path.
:::

Resolving the forces in {numref}`fig-climb-forces` parallel and perpendicular to the flight path, and taking thrust to act along the flight path (accurate at small angles of attack), gives

$$
T = D + W \sin\gamma \qquad L = W \cos\gamma
$$

For small climb angles, $\cos\gamma$ is close to 1 and $L = W$, so drag is $D = W / (L/D)$. Dividing the thrust equation by weight gives

$$
\frac{T}{W} = \frac{1}{L/D} + \sin\gamma
$$

The first term is the thrust-to-weight ratio required for level flight; the second is the additional thrust needed to lift the aircraft along the climb path. Substituting into [](#eq-wp-general) yields

:::{math}
:label: eq-climb-general
\frac{W}{P} = \frac{\eta_p}{V\left(\dfrac{1}{L/D} + \sin\gamma\right)}
:::

The {term}`lift-to-drag ratio` $L/D$ depends on climb airspeed $V$. The climb is flown at the minimum-power speed for level flight, which maximizes rate of climb when available thrust power is constant with airspeed. For the parabolic drag polar in [](#eq-polar), the maximum lift-to-drag ratio and the airspeed at which it occurs are

$$
\left(\frac{L}{D}\right)_\text{max} = \frac{1}{2\sqrt{C_{D_0}\,k}} \qquad
V_{(L/D)_\text{max}} = \sqrt{\frac{2}{\rho}\,\frac{W}{S}\,\sqrt{\frac{k}{C_{D_0}}}}
$$

The minimum-power speed is $3^{-1/4} = 0.7598$ times that speed, where the lift-to-drag ratio is $\sqrt{3}/2 = 0.8660$ of the maximum. Rounding these factors to 0.76 and 0.866 gives the climb constraint:

:::{math}
:label: eq-climb
\frac{W}{P} = \frac{\eta_p}{V\left(\dfrac{1}{0.866\,(L/D)_\text{max}} + \sin\gamma\right)}
\qquad V = 0.76\,V_{(L/D)_\text{max}}
:::

Although the minimum-power speed varies with wing loading, evaluate it once at the stall-limit wing loading and hold that speed and lift-to-drag ratio fixed across the plot. This approximation holds well near the stall boundary and reduces the climb constraint to a horizontal line. If the climb line forms an active boundary of your design space far below the stall limit, re-evaluate it using the lift-to-drag ratio at that wing loading.

A climb requirement may state the climb angle directly, specify a rate of climb $RC$ (giving $\sin\gamma = RC / V$), or specify an altitude gain $h$ over a ground distance $d$ (giving $\tan\gamma = h / d$).

:::{warning} Check the climb speed against the liftoff speed
The ratio of minimum-power speed to stall speed is independent of wing loading:

$$
\frac{V}{V_s} = 0.76\,\sqrt{C_{L_\text{max}}\,\sqrt{k / C_{D_0}}}
$$

For a small aircraft with fixed landing gear, this ratio is typically close to 1. Because the aircraft lifts off at 1.1 to 1.3 times stall speed, climbing slower than liftoff speed leaves insufficient stall margin. If the minimum-power speed falls below liftoff speed, climb at or above liftoff speed instead: compute $C_L = (W/S)/q$ and $L/D = C_L / (C_{D_0} + k\,C_L^2)$ at that speed, and evaluate [](#eq-climb-general).
:::

## Sustained turn

On a closed course or a parallel-line survey mission, the aircraft must turn at a specified radius without losing airspeed or altitude. This maneuver is a sustained level turn.

:::{figure} figures/p22-turn-forces.svg
:label: fig-turn-forces
:alt: The same aircraft seen from behind, with its wing, tailplane, and landing gear, banked to the right. The fin is not drawn. The right wing is below a horizontal line, the horizon, and the left wing is above it by the angle phi. Lift, L, acts from the center of gravity perpendicular to the wing, tilted to the right of the vertical by the same angle phi. Two dashed lines form a right triangle with it: L cosine phi, vertical, and L sine phi, horizontal. Weight, W, acts straight down and has the length of the vertical side.
:width: 60%

Schematic of a level turn viewed from behind. The vertical component of lift, $L \cos\phi$, supports aircraft weight, while the horizontal component, $L \sin\phi$, curves the flight path.
:::

In a level turn at bank angle $\phi$ ({numref}`fig-turn-forces`), the vertical component of lift must still balance weight, so total lift exceeds weight. Their ratio defines the {term}`load factor` $n$:

$$
n = \frac{L}{W} = \frac{1}{\cos\phi}
$$

The horizontal component of lift provides the centripetal force for a circular path. At airspeed $V$, the turn radius $R$ and turn rate $\omega$ are

$$
R = \frac{V^2}{g\,\sqrt{n^2 - 1}} \qquad \omega = \frac{V}{R}
$$

where $g$ is gravitational acceleration. Requirements usually specify turn radius and leave turn airspeed to the team. Solving the turn-radius relation for load factor gives

:::{math}
:label: eq-load-factor
n = \sqrt{1 + \left(\frac{V^2}{R\,g}\right)^2}
:::

Because the wing generates lift $nW$ in the turn, its lift coefficient is $C_L = nW/(qS)$. Thrust must equal drag at this higher lift coefficient, accounting for the increased induced drag:

$$
\frac{T}{W} = q\left[\frac{C_{D_0}}{W/S} + k\left(\frac{n}{q}\right)^2 \frac{W}{S}\right]
$$

Substituting into [](#eq-wp-general) gives

:::{math}
:label: eq-turn
\frac{W}{P} = \frac{\eta_p}{q\,V\left[\dfrac{C_{D_0}}{W/S} + k\left(\dfrac{n}{q}\right)^2 \dfrac{W}{S}\right]}
:::

Wing loading appears in both denominator terms with opposite effects. At low wing loading, the wing is large and parasite drag dominates; at high wing loading, the wing is small, operates at a high lift coefficient, and induced drag dominates. Consequently, the turn constraint forms a curve with a single peak at

$$
\left(\frac{W}{S}\right)^{*} = \frac{q}{n}\sqrt{\frac{C_{D_0}}{k}}
$$

Any design above this curve lacks the power to sustain the turn without losing airspeed.

:::{warning} Check that the wing can reach the load factor
The wing stalls in a turn if $nW$ exceeds its maximum lift, capping the achievable load factor at $n \le q\,C_{L_\text{max}} / (W/S)$. Verify this limit at your design-point wing loading; it is not shown on the constraint plot.
:::

## Takeoff

A takeoff requirement specifies a maximum ground roll distance $S_\text{TO}$ within which the aircraft must accelerate from rest to liftoff speed. Because motion occurs along the runway, the analysis starts with the forces acting during the ground roll.

:::{figure} figures/p22-ground-roll-forces.svg
:label: fig-ground-roll-forces
:alt: Side view of the aircraft on its wheels on a ground line, rolling to the left. Thrust, T, acts forward from the nose. Drag, D, acts backward from the tail. Lift, L, acts up from the center of gravity and is shorter than the weight, W, which acts down. Under the main wheel an arrow pointing up to the ground line is the wheel load, W minus L. From the same point an arrow pointing backward along the ground line is the friction, mu times W minus L. A separate arrow shows the velocity, V, pointing left.
:width: 80%

Schematic of the takeoff ground roll, with ground reaction forces shown at the main wheel (rolling friction is exaggerated for clarity). Thrust overcomes aerodynamic drag and rolling friction on the portion of weight still supported by the landing gear.
:::

During the ground roll, the wing generates lift $L$ while the wheels support the remaining weight, $W - L$ ({numref}`fig-ground-roll-forces`). The runway resists the rolling wheels with a friction force $\mu\,(W - L)$, where $\mu$ is the surface rolling friction coefficient. Applying Newton's second law along the runway for an aircraft of mass $m = W/g$ gives

$$
m\,\frac{dV}{dt} = T - D - \mu\,(W - L)
$$

Expressing lift and drag in terms of their ground-roll coefficients, $C_{L_G}$ and $C_{D,\text{TO}}$, and dividing by weight yields

:::{math}
:label: eq-roll
\frac{1}{g}\,\frac{dV}{dt} = \frac{T}{W} - \mu - \frac{q\,C_{D_G}}{W/S}
\qquad C_{D_G} = C_{D,\text{TO}} - \mu\,C_{L_G}
:::

The combined coefficient $C_{D_G}$ captures both velocity-dependent terms: aerodynamic drag retards the aircraft, while lift unloads the wheels and reduces rolling friction. The ground-roll drag coefficient is $C_{D,\text{TO}} = C_{D_0} + k\,C_{L_G}^2$, plus any incremental drag from takeoff devices not already included in $C_{D_0}$.

The {term}`ground roll` is the distance covered while accelerating from rest to liftoff speed $V_\text{TO}$. Over a short time interval $dt$, the aircraft travels $ds = V\,dt$, so

$$
S_\text{TO} = \int_0^{V_\text{TO}} \frac{V\,dV}{dV/dt}
$$

Assuming constant thrust during the ground roll and integrating [](#eq-roll) yields

$$
S_\text{TO} = \frac{W/S}{\rho\,g\,C_{D_G}}\;
\ln\!\left[\frac{T/W - \mu}{T/W - \mu - C_{D_G}/C_{L_R}}\right]
$$

where $C_{L_R}$ is the lift coefficient at liftoff (R for rotation, when the pilot pitches the nose up). For stall margin, the aircraft lifts off at $V_\text{TO} = 1.1\,V_s$ to $1.3\,V_s$, giving

$$
C_{L_R} = \frac{C_{L_\text{max}}}{(V_\text{TO}/V_s)^2} \qquad
V_\text{TO} = \sqrt{\frac{2}{\rho\,C_{L_R}}\,\frac{W}{S}}
$$

Solving for the required thrust-to-weight ratio and applying [](#eq-wp-general) at liftoff speed gives

:::{math}
:label: eq-takeoff
\frac{T}{W} = \mu + \frac{C_{D_G}/C_{L_R}}{1 - \exp\!\left(-\dfrac{\rho\,g\,C_{D_G}\,S_\text{TO}}{W/S}\right)}
\qquad \frac{W}{P} = \frac{\eta_p}{V_\text{TO}\,(T/W)}
:::

Any design above this curve lacks the power to lift off within $S_\text{TO}$.

**The curve decreases with wing loading.** A smaller wing requires a higher liftoff speed, which must be reached within the same ground roll distance.

**Small-exponent approximation.** When the exponent in [](#eq-takeoff) is small, the equation simplifies to $T/W \approx \mu + V_\text{TO}^2 / (2\,g\,S_\text{TO})$. The second term is the constant acceleration (in units of $g$) needed to reach $V_\text{TO}$ from rest in distance $S_\text{TO}$, making it a convenient sanity check. Note that $C_{D_G}$ can be negative when $\mu\,C_{L_G}$ is large, and [](#eq-takeoff) remains valid; when $C_{D_G}$ is zero, use this simplified form.

**Ground-roll propeller efficiency.** Equation [](#eq-takeoff) treats thrust as constant and equal to $\eta_p P / V_\text{TO}$. The value of $\eta_p$ that reproduces the actual ground roll equals the mean thrust during the roll times liftoff speed, divided by shaft power, which requires the propeller thrust curve. For an initial diagram, using the full-throttle propeller efficiency at liftoff speed is conservative, because a fixed-pitch propeller typically produces more thrust at lower airspeeds. Both values are lower than cruise efficiency, and overestimating $\eta_p$ here will undersize the motor.

**Alternative textbook form.** You may encounter a version of [](#eq-takeoff) containing a factor of 0.6 in the exponent. That form replaces $S_\text{TO}$ with $0.6\,S_\text{TO}$, requiring 1.67 times the acceleration to reach the same liftoff speed in a shorter distance. In these notes, $S_\text{TO}$ denotes the entire ground roll. Check how your requirement measures takeoff distance and document which form you use.

**Numerical integration.** Stepping [](#eq-roll) forward in small time increments reproduces [](#eq-takeoff) for constant thrust and readily handles thrust curves that vary with airspeed.

:::{warning} Do not count the same drag twice
If your $C_{D_0}$ already includes fixed landing gear, do not add landing gear drag again in $C_{D,\text{TO}}$. Document every component included in $C_{D_0}$ before adding incremental drag terms.
:::

## The five shapes

{numref}`fig-constraint-shapes` shows each constraint individually and all five overlaid together for the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) on the next page. {numref}`tbl-constraints` summarizes the inputs for each constraint.

:::{figure} figures/p22-constraint-shapes.svg
:label: fig-constraint-shapes
:alt: Six small plots of power loading, from 0 to 0.40 newtons per watt, against wing loading, from 0 to 160 newtons per square meter. In each of the first five the allowed side is shaded and hash marks are on the other side. Panel 1, stall speed: a vertical line near 124, allowed to its left. Panel 2, cruise speed: a straight line rising from the origin, allowed below. Panel 3, climb: a horizontal line near 0.18, allowed below. Panel 4, sustained turn: a curve that rises steeply, peaks near 0.32 at a wing loading near 94, and falls slowly, allowed below. Panel 5, takeoff: a curve that falls from the top of the plot near a wing loading of 32 to about 0.06 at 160, allowed below. Panel 6: the five lines together. The region below all of them and left of the stall limit is shaded, and a dot marks where the takeoff curve meets the stall limit.
:width: 85%

Constraint curves computed for an example aircraft using the equations on this page. With the climb constraint evaluated once at the stall limit, only the takeoff curve decreases across the entire wing-loading range.
:::

:::{table} Constraint shapes, requirement inputs, and team assumptions.
:label: tbl-constraints

| Constraint | Shape on diagram | Specified by requirement | Assumed by team |
| --- | --- | --- | --- |
| Stall speed | Vertical line | $V_s$ | $C_{L_\text{max}}$ |
| Cruise speed | Straight line through origin | $V_\text{cr}$ | $\eta_p$, $\Phi$, $C_{D_0}$ |
| Climb | Horizontal line | $\gamma$, or rate of climb | $\eta_p$, climb speed, $C_{D_0}$, AR, $e$ |
| Sustained turn | Curve with a peak | $R$ or $\omega$ | $\eta_p$, turn speed, $C_{D_0}$, AR, $e$ |
| Takeoff | Decreasing curve | $S_\text{TO}$ | $\eta_p$, $\mu$, $V_\text{TO}/V_s$, $C_{L_G}$, $C_{D,\text{TO}}$ |

:::

Propeller efficiency appears in four of the five rows, each evaluated at its corresponding flight condition. Zero-lift drag coefficient is typically the most uncertain parameter at this stage, and the slope of the cruise line is inversely proportional to it.

:::{table} Symbols used in this chapter.
:label: tbl-symbols

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $W/S$ | Wing loading: takeoff weight divided by wing area | N/m² |
| $W/P$ | Power loading: takeoff weight divided by full-throttle shaft power | N/W |
| $\rho$ | Air density | kg/m³ |
| $q$ | Dynamic pressure, $\tfrac12 \rho V^2$ | Pa |
| $V_s$, $V_\text{cr}$, $V_\text{TO}$ | Stall speed, cruise speed, liftoff speed | m/s |
| $\eta_p$ | Propeller efficiency, $TV/P$ | dimensionless |
| $\Phi$ | Fraction of full-throttle power used in cruise | dimensionless |
| $C_{L_\text{max}}$ | Whole-aircraft maximum lift coefficient | dimensionless |
| $C_{D_0}$ | Zero-lift drag coefficient | dimensionless |
| $k$ | Induced drag factor, $1/(\pi\,\text{AR}\,e)$ | dimensionless |
| AR, $e$ | Aspect ratio, Oswald efficiency factor | dimensionless |
| $\gamma$ | Climb angle | degrees |
| $\phi$ | Bank angle | degrees |
| $n$ | Load factor, $L/W$ | dimensionless |
| $R$, $\omega$ | Turn radius, turn rate | m, rad/s |
| $\mu$ | Rolling friction coefficient | dimensionless |
| $S_\text{TO}$ | Takeoff ground roll | m |
| $C_{L_G}$, $C_{L_R}$ | Ground-roll lift coefficient, liftoff lift coefficient | dimensionless |
| $C_{D,\text{TO}}$, $C_{D_G}$ | Ground-roll drag coefficient, effective ground-roll drag coefficient ($C_{D,\text{TO}} - \mu\,C_{L_G}$) | dimensionless |

:::

:::{admonition} Your RFP
:class: rfp

The RFP requires a paved-runway takeoff within 25 m of the start line, a climb to 30 m, and 3 full laps, followed by a soft-field landing on packed dirt (possibly wet) with grass up to 10 cm tall.

- Which of the five constraints have numerical targets stated directly in the RFP? For the others, what values will your team adopt, and what justifies them?
- The RFP gives a target climb altitude without specifying an angle, rate, or distance. What characteristics of your flying site determine how steeply the aircraft must climb?
- The takeoff roll is on pavement. Which parameter in the takeoff constraint depends on the runway surface, and what value will you use?
- Which boundary on your constraint diagram, if any, is affected by the soft-field landing?
- The laps require turns. What turn radius and airspeed will you design for, and can the wing achieve the required load factor without stalling?
- The RFP considers takeoff complete when all ground contact points leave the surface. Does [](#eq-takeoff) measure the same distance?
:::

:::{important} Summary
- Stall speed bounds wing loading directly: $W/S = \tfrac12 \rho V_s^2 C_{L_\text{max}}$.
- Cruise, climb, turn, and takeoff each bound power loading through $W/P = \eta_p / (V \cdot T/W)$, using their respective airspeed, thrust-to-weight ratio, and propeller efficiency.
- Perform three checks not shown on the plot: cruise induced-drag ratio, climb speed relative to liftoff speed, and turn load factor relative to maximum lift.
:::

:::{exercise} For discussion
:label: ex-five-constraints

1. Suppose the cruise speed requirement increases by 20%. By what factor does the slope of the cruise constraint change, and does the design space expand or shrink?
2. A team uses its 2D airfoil section maximum lift coefficient in the stall constraint. Which way does the stall boundary shift compared with the correct limit, and what will flight testing reveal?
3. In [](#eq-turn), which term increases when wing loading doubles, and which decreases? What drag component does each represent?
4. Using the simplified takeoff constraint, how does the thrust-to-weight ratio required for acceleration change if the allowable takeoff distance is halved?
:::

:::{seealso} Reading
Sadraey (2013), Chapter 4, Gudmundsson (2014), Chapter 3, and Raymer (2018), Chapter 5, derive similar constraint equations. Verify which ratio each author plots: power loading, power-to-weight ratio, or thrust-to-weight ratio.
:::

## References

- Gudmundsson, S. (2014). *General Aviation Aircraft Design: Applied Methods and Procedures*. Butterworth-Heinemann. Chapter 3.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 5.
- Sadraey, M. H. (2013). *Aircraft Design: A Systems Engineering Approach*. Wiley. Chapter 4.

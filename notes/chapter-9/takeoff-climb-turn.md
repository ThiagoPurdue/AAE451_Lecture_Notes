---
title: "9.2 Takeoff, climb, and turns"
short_title: 9.2 Takeoff, climb, and turns
---

[Page 9.1](level-flight.md) analyzed the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) in steady level flight. Three phases of the survey mission are non-level: takeoff from the farm track, climb to survey altitude, and turns between survey lines. Each appeared as a constraint on the diagram in [Chapter 2](../chapter-2/constraint-diagram.md) using assumed efficiencies and coefficients. This page evaluates all three maneuvers for the built-up aircraft using the propulsion model from [page 6.3](../chapter-6/matching.md) and the same $1.2V_s$ {term}`stall margin` ([page 9.1](level-flight.md)).

:::{note} Key takeaways
- Ground roll distance is obtained by integrating the equation of motion along the runway. Always verify time-step convergence: in a first-order scheme, halving the step size halves the discretization error.
- Liftoff speed now uses the stall speed of the built-up aircraft, shortening the predicted roll relative to Chapters 2 and 6, which used the stall-speed requirement as an upper bound.
- Ground lift coefficient trades rolling friction against induced drag, but because both forces are small compared with thrust, the ground roll is insensitive to it.
- High density altitude and a nominal battery pack affect takeoff distance far more than aerodynamic coefficients. On a nominal pack, the example aircraft reaches the 30 m threshold at a density altitude of 995 m.
- Sustained turn performance is bounded by stall margin at low speed and by available thrust at high speed; the tightest sustained turn occurs where those two boundaries intersect.
:::

## The ground roll

During the ground roll, the aircraft accelerates at full throttle from rest to liftoff speed. Three horizontal forces act along a level track: thrust $T$, drag $D$, and wheel rolling friction. Rolling friction equals the friction coefficient $\mu$ multiplied by the normal load on the wheels, $W - L$. The equations of motion are

:::{math}
:label: eq-tc-roll
\frac{W}{g}\frac{dV}{dt} = T(V) - q\,S\left(C_{D_0} + k\,C_{L_G}^2\right) - \mu\left(W - q\,S\,C_{L_G}\right), \qquad \frac{dx}{dt} = V
:::

where $W/g$ is the aircraft mass, 3.591 kg, and $C_{L_G}$ is the lift coefficient while rolling on the wheels, the {term}`ground lift coefficient` from [page 2.2](../chapter-2/five-constraints.md). Drag is evaluated from the clean polar of [page 5.2](../chapter-5/drag-buildup.md) at $C_{L_G}$, and thrust comes from the full-throttle propulsion model at each airspeed along the roll. For dry, short grass the calculation retains the rolling friction coefficient $\mu$ = 0.08 from [page 2.3](../chapter-2/design-point.md).

Page 2.2 solved this equation in closed form by assuming constant thrust. Because thrust varies with airspeed here, the equation is integrated numerically in time using a simple first-order marching scheme:

1. At the start of step $n$, evaluate thrust, drag, rolling friction, and acceleration $a_n$ at airspeed $V_n$.
2. Hold $a_n$ constant over the interval $\Delta t$: $V_{n+1} = V_n + a_n\,\Delta t$ and $x_{n+1} = x_n + V_n\,\Delta t + \frac{1}{2}a_n\,\Delta t^2$, using the speed at the start of the step.
3. Stop when the next step would exceed the liftoff speed $V_\text{LO}$, truncating the final step to $(V_\text{LO} - V_n)/a_n$ so the roll ends exactly at $V_\text{LO}$.

At the reference battery state with a 2 ms time step, the aircraft lifts off at 13.73 m/s after 3.05 s and a 21.44 m ground roll ({numref}`fig-tc-takeoff`). Mean thrust over the roll is 18.93 N, giving a thrust-to-weight ratio of $18.93 / 35.23 = 0.54$, and the roll consumes 0.50 Wh of battery energy.

This model assumes instantaneous liftoff upon reaching $1.2V_s$; an actual takeoff adds a brief rotation phase as the pilot raises the nose, lengthening the roll slightly. The model also neglects ground effect, which reduces induced drag near the surface, slightly shortens the roll, and raises the optimal ground lift coefficient $\mu/(2k)$ derived below.

:::{figure} figures/p92-takeoff.svg
:label: fig-tc-takeoff
:alt: Two stacked plots against time from 0 to 3.6 seconds. Top: airspeed from 0 to 16 meters per second. A solid black curve rises almost linearly from zero to a dash-dot line at 13.73 meters per second, labeled liftoff speed, 1.2 V s, which it reaches at a filled circle labeled liftoff, 3.05 seconds. Bottom: distance along the ground from 0 to 34 meters. A solid black curve rises like a parabola to a filled circle labeled ground roll, 21.44 meters, at 3.05 seconds, below a dash-dot line at 30 meters labeled at most 30 meters.
:width: 85%

Computed airspeed and ground distance during the full-throttle takeoff roll of the example aircraft at the reference battery state. Because net accelerating force varies little along the roll, airspeed rises nearly linearly with time and distance grows nearly quadratically.
:::

The nearly linear speed profile follows from the force balance. At rest, net force is thrust minus friction, $19.73 - 2.82 = 16.91$ N. At liftoff, thrust is 17.70 N and combined drag and friction total 3.45 N. Over the entire roll, net accelerating force decreases by only about one-sixth.

The requirement on [page 1.3](../chapter-1/requirements.md) specifies a 30 m threshold and a 20 m target. At the reference battery state the aircraft satisfies the threshold, while only the full-pack case (18.88 m) also meets the target.

### The time step

A numerical solution is incomplete until step-size independence is verified. {numref}`tbl-tc-steps` lists the computed ground roll across eight time steps.

:::{table} Computed ground roll of the example aircraft at the reference battery state against the integration time step.
:label: tbl-tc-steps

| Time step, s | Ground roll, m |
| ---: | ---: |
| 0.2 | 21.268 |
| 0.1 | 21.354 |
| 0.05 | 21.396 |
| 0.02 | 21.422 |
| 0.01 | 21.431 |
| 0.005 | 21.435 |
| 0.002 | 21.438 |
| 0.001 | 21.439 |
:::

Two trends appear in the table. First, the computed roll converges from below: each step holds the starting acceleration constant even though acceleration decreases as speed builds, so a coarse step overpredicts speed gain and reaches liftoff prematurely. Second, halving the time step halves the error. Reducing the step from 0.2 s to 0.1 s increases the roll by $21.354 - 21.268 = 0.086$ m, and halving again to 0.05 s adds $21.396 - 21.354 = 0.042$ m, which is the expected behavior of a first-order scheme. Between 2 ms and 1 ms the result changes by 1 mm, so the 2 ms step is well converged for design calculations.

This convergence check requires no exact solution to compare against; if halving the time step does not halve the change between solutions, inspect the integration scheme for implementation errors.

## The liftoff speed

Chapters 2 and 6 used a liftoff speed of $1.2 \times 12 = 14.4$ m/s because the detailed build-up did not yet exist and the 12 m/s stall-speed requirement was the only available bound. Because that requirement is an upper bound on stall speed, those earlier roll estimates were conservative. The weight build-up now gives an actual stall speed of 11.44 m/s and a liftoff speed of $1.2 \times 11.44 = 13.73$ m/s.

Only the input changed. The earlier method was appropriate for the information available at the time, and re-running the integration with Chapter 6 inputs reproduces the 23.6 m roll from page 6.3. Ground roll scales approximately with the square of liftoff speed:

:::{math}
\left(\frac{13.73}{14.4}\right)^2 = 0.909, \qquad 0.909 \times 23.6 = 21.5\ \text{m}
:::

Integrating at the lower liftoff speed with the Chapter 2 ground lift coefficient gives 21.23 m. The simple squared-speed scaling slightly overestimates the distance because a roll ending at lower airspeed also operates at higher average thrust. Full-pack and nominal-pack rolls shift in the same direction: page 6.3 reported 20.8 m and 27.4 m, whereas the built-up aircraft gives 18.88 m and 24.88 m.

## The ground lift coefficient

Page 2.3 assumed $C_{L_G}$ = 0.5; it can now be determined directly. Sitting on its landing gear, the fuselage is level ($\theta_g$ = 0 on [page 8.3](../chapter-8/landing-gear.md)), wing incidence is zero, and the elevator is neutral. The ground lift coefficient is $C_{L_0}$ from [page 5.4](../chapter-5/trim.md), the zero-angle-of-attack lift coefficient of the complete aircraft with neutral elevator: $C_{L_G}$ = 0.30.

An optimal value exists because lift affects total resistance in two opposing ways: it increases induced drag while unloading the wheels to reduce rolling friction. Differentiating drag plus friction with respect to $C_{L_G}$ yields

:::{math}
:label: eq-tc-clg
\frac{\partial}{\partial C_{L_G}}\left[q S\left(C_{D_0} + k\,C_{L_G}^2\right) + \mu\left(W - q S C_{L_G}\right)\right] = q S\left(2k\,C_{L_G} - \mu\right) = 0
\quad\Longrightarrow\quad C_{L_G,\text{best}} = \frac{\mu}{2k}
:::

This optimum is independent of airspeed and applies throughout the roll. For the example aircraft, $0.08 / (2 \times 0.0503) = 0.795$. Below this value, additional lift reduces friction more than it increases drag; above it, drag penalties outweigh friction savings. The ground lift coefficient cannot exceed the liftoff lift coefficient, the stall-margin limit of 0.972, because higher lift would cause the aircraft to lift off below $1.2V_s$.

{numref}`fig-tc-ground-lift` compares all three values. The computed value of 0.30 gives 21.44 m, the assumed 0.5 gives 21.23 m, and the optimum of 0.795 gives 21.12 m. Even zero lift yields only 21.96 m. Across the full span from zero lift to the optimum, ground roll varies by $21.96 - 21.12 = 0.84$ m, or about 4% of the roll.

:::{figure} figures/p92-ground-lift.svg
:label: fig-tc-ground-lift
:alt: Two plots side by side. Left: force along the roll, from 0 to 22 newtons, against airspeed from 0 to 16 meters per second, at the computed ground lift coefficient, noted on the plot as C L G equals 0.30. A solid black curve for the thrust at full throttle starts at 19.73 newtons, stays near that value up to about 7 meters per second, and falls to 17.70 newtons at the liftoff speed of 13.73 meters per second. Near the bottom, a green dash-dot-dot curve for the rolling friction falls from 2.82 newtons at rest to 1.95 newtons at liftoff, and a dotted vermilion curve for the drag rises from zero to 1.50 newtons. Right: ground roll, from 20 to 22.5 meters, against the ground lift coefficient from 0 to 1.05. A solid curve falls from 21.96 meters at zero to a shallow minimum and rises slightly toward 0.97. Filled circles with leaders mark computed, 21.44 meters, at 0.30; Chapter 2, 21.23 meters, at 0.5; and least, 21.12 meters, at 0.795. A vertical dimension between thin lines at 21.96 and 21.12 meters reads 0.84 meters, 4% of the roll. A dash-dot line at 0.972, labeled C L at liftoff, 0.972, closes the range on the right.
:width: 85%

Computed forces along the ground roll of the example aircraft and sensitivity of ground roll to ground lift coefficient, at the reference battery state. Because drag and friction are small compared with thrust, trading one against the other via the ground lift coefficient changes the roll by less than a meter.
:::

The left panel explains this insensitivity. At liftoff, dynamic pressure is $0.5 \times 1.225 \times 13.73^2 = 115.5$ Pa, giving $qS = 115.5 \times 0.314 = 36.27$ N. At the computed ground lift coefficient,

:::{math}
\begin{aligned}
D &= 36.27 \times \left(0.0369 + 0.0503 \times 0.30^2\right) = 1.50\ \text{N} \quad \\
\mu\,(W - qSC_{L_G}) &= 0.08 \times \left(35.23 - 36.27 \times 0.30\right) = 1.95\ \text{N}
\end{aligned}
:::

and at the optimal coefficient,

:::{math}
\begin{aligned}
D &= 36.27 \times \left(0.0369 + 0.0503 \times 0.795^2\right) = 2.49\ \text{N} \quad \\
\mu\,(W - qSC_{L_G}) &= 0.08 \times \left(35.23 - 36.27 \times 0.795\right) = 0.51\ \text{N}
\end{aligned}
:::

Shifting to the optimal coefficient saves 1.44 N of rolling friction at the cost of 0.99 N of extra drag. The net reduction in resistance at liftoff is $3.45 - 3.00 = 0.45$ N, small compared with 17.70 N of thrust, and near the start of the roll where $q$ is small the benefit vanishes. The 0.2 difference between the assumed and computed $C_{L_G}$ shifted the roll by only $21.44 - 21.23 = 0.21$ m.

## The conditions that move the roll

Ground roll changes significantly when operating conditions alter thrust or liftoff speed by more than a few percent. Four factors matter most: battery state, air density, wind, and the surface of the field. {numref}`tbl-tc-cases` and {numref}`fig-tc-cases` summarize the first three.

:::{prf:definition} Density altitude
:label: def-density-altitude

The {term}`density altitude` of an airfield is the altitude in the standard atmosphere having the same air density as the airfield. High ambient temperature raises density altitude above field elevation; cold air lowers it.
:::

**Battery state.** A full pack (16.8 V open circuit, sagging across its 0.028 Ω internal resistance under load) produces higher thrust than the reference battery state, lifting off in 2.69 s and 18.88 m. A nominal pack (14.8 V open circuit) sags below the reference voltage, lengthening the roll to 3.52 s and 24.88 m. Following page 6.3, compliance is evaluated on a nominal pack as a conservative bound near the end of usable charge (page 9.1). At sea level, the nominal pack retains $30 - 24.88 = 5.12$ m of margin below the threshold.

**Air density.** Consider operating from a field at 500 m elevation on a 35 °C afternoon. Using standard atmospheric pressure at field elevation (lapse rate 0.0065 K/m) and ambient temperature, with the standard-atmosphere exponent $\frac{9.81}{287.05 \times 0.0065} = 5.258$, gives

:::{math}
\begin{aligned}
p &= 101{,}325 \times \left(1 - \frac{0.0065 \times 500}{288.15}\right)^{5.258} = 95{,}459\ \text{Pa} \quad \\
T &= 35 + 273.15 = 308.15\ \text{K} \quad \\
\rho &= \frac{95{,}459}{287.05 \times 308.15} = 1.0792\ \text{kg/m}^3
\end{aligned}
:::

The resulting density ratio is $1.0792 / 1.225 = 0.881$, matching standard atmospheric density at 1,300 m. Reduced air density penalizes takeoff twice: stall speed and liftoff speed rise as $1/\sqrt{\rho}$, requiring a higher true airspeed at liftoff, while propeller thrust decreases in thinner air. Ground roll increases to 27.61 m at the reference battery state and 23.88 m on a full pack. On a nominal pack it reaches 31.83 m, exceeding the 30 m threshold.

The lower panel of {numref}`fig-tc-cases` plots ground roll versus density altitude for each battery state, marking the hot-field case. On a nominal pack, ground roll hits the 30 m limit at an air density of 1.1121 kg/m³, corresponding to a density altitude of 995 m. Higher battery voltage extends that limit to 1,710 m (1.0360 kg/m³) at the reference battery state and 2,493 m (0.9574 kg/m³) on a full pack. Above 995 m density altitude, battery state determines whether the aircraft meets the threshold. Because the requirement on page 1.3 specifies surface type and wind (dry short grass, calm wind) but omits air density and battery state, [page 9.4](validation.md) examines how incomplete operating conditions affect requirement wording.

**Wind.** A headwind shortens the ground roll because the aircraft starts rolling with initial airspeed equal to the wind speed, and ground distance integrates ground speed $V - w$. For an illustrative 3 m/s headwind along the track, the roll at the reference battery state drops to 13.26 m. Scaling by the square of the required ground-speed increment gives a close estimate:

:::{math}
\left(\frac{13.73 - 3}{13.73}\right)^2 = 0.611, \qquad 0.611 \times 21.44 = 13.1\ \text{m}
:::

which agrees closely with the integrated 13.26 m. On a nominal pack, the same 3 m/s headwind reduces the roll to 15.43 m.

A tailwind works the other way: the wheels have to reach the liftoff airspeed plus the wind. A tailwind of only 2 m/s lengthens the roll on a nominal pack from 24.88 m to 32.39 m, past the threshold. Take off into the wind.

**Surface.** Rolling friction depends mostly on the ground. {numref}`tbl-tc-friction` lists published values for the wheels of full-size aircraft. Wetmore's values are measured, and Marchman's are typical.

:::{table} Published rolling friction coefficients for the wheels of full-size aircraft (Marchman, 2004; Wetmore, 1937).
:label: tbl-tc-friction

| Surface | Marchman, typical | Wetmore, measured |
| --- | --- | --- |
| Concrete or asphalt | 0.02 to 0.05 | 0.009 to 0.035 |
| Hard or firm turf | 0.04 to 0.05 | 0.023 to 0.054 |
| Moderately soft turf | | 0.064 to 0.077 |
| Turf with short grass | 0.05 | |
| Turf with long grass | 0.07 to 0.10 | |
| Soft ground | 0.10 to 0.30 | |

:::

A small wheel has to roll over the same grass and the same holes as a large one, so a small aircraft should be at the upper end of these ranges or above it. Page 2.3 therefore took 0.08 for short grass. With 0.12, as after rain or in longer grass, the roll on a nominal pack grows from 24.88 m to 27.24 m. You can measure your own value before the first flight: pull the loaded aircraft slowly across the field with a spring scale and divide the force by the weight. [Page 9.5](sensitivity.md) combines the surface with the other conditions of a bad day.

:::{table} Computed ground roll of the example aircraft across operating conditions, compared against the 30 m threshold.
:label: tbl-tc-cases

| Condition | Battery state | Density, kg/m³ | Headwind, m/s | Ground roll, m | Threshold |
| --- | --- | ---: | ---: | ---: | --- |
| Sea level, no wind | Reference | 1.225 | 0 | 21.44 | Met |
| Sea level, no wind | Full pack | 1.225 | 0 | 18.88 | Met |
| Sea level, no wind | Nominal pack | 1.225 | 0 | 24.88 | Met |
| Hot field, 500 m, 35 °C | Reference | 1.0792 | 0 | 27.61 | Met |
| Hot field, 500 m, 35 °C | Full pack | 1.0792 | 0 | 23.88 | Met |
| Hot field, 500 m, 35 °C | Nominal pack | 1.0792 | 0 | 31.83 | **Not met** |
| Sea level, breeze | Reference | 1.225 | 3 | 13.26 | Met |
| Sea level, breeze | Nominal pack | 1.225 | 3 | 15.43 | Met |
:::

:::{figure} figures/p92-takeoff-cases.svg
:label: fig-tc-cases
:alt: Two plots stacked, their left edges aligned. Top: horizontal bars of ground roll, from 0 to 40 meters, with a dash-dot line at 30 meters labeled at most 30 meters. Light gold bars that pass: Reference battery state, 21.44 meters; Full pack, 18.88 meters; Nominal pack, 24.88 meters; and 3 meters per second headwind, reference battery state, 13.26 meters. A white hatched bar that fails: Hot field, nominal pack, 31.83 meters, past the line. Bottom: ground roll, from 15 to 45 meters, against density altitude from 0 to 3,000 meters, for three battery states, each rising with altitude and named at its right end: reference battery state, solid black, from 21.44 meters; full pack, dashed blue, from 18.88 meters; and nominal pack, dotted vermilion, from 24.88 meters. Each curve crosses the dash-dot line at 30 meters, labeled at most 30 meters, at a filled circle with a thin drop line to the axis; the drop lines are labeled 995 m for the nominal pack, 1,710 m for the reference battery state, and 2,493 m for the full pack. A thin gray vertical line at 1,300 meters, labeled hot field, 500 m at 35 °C: density altitude 1,300 m, carries a circle on each curve: filled for the reference battery state and the full pack, which pass, open for the nominal pack, which fails.
:width: 85%

Computed ground roll of the example aircraft across operating conditions (top) and versus density altitude for three battery states (bottom). All three battery states satisfy the 30 m threshold at sea level, whereas a nominal pack at a 500 m, 35 °C field exceeds it; drop lines mark the limiting density altitude for each battery state.
:::

## The climb

After liftoff, the aircraft climbs at full throttle to the 100 m survey altitude from page 3.2. Chapter 2 requires a climb angle of at least 6°.

:::{prf:definition} Rate of climb and the speeds of best climb
:label: def-rate-of-climb

{term}`Rate of climb` is the vertical velocity component of the aircraft, $V\sin\gamma$, where $\gamma$ is the flight-path climb angle. The {term}`best-rate-of-climb speed`, $V_y$, maximizes altitude gained per unit time; the {term}`best-angle-of-climb speed`, $V_x$, maximizes altitude gained per unit horizontal distance.
:::

Force balance parallel and perpendicular to the flight path in a steady climb gives

:::{math}
:label: eq-tc-climb
T - D - W\sin\gamma = 0, \qquad L = W\cos\gamma, \qquad \text{RoC} = V\sin\gamma
:::

Because lift is reduced by $\cos\gamma$, induced drag in a climb is lower than in level flight. Chapter 2 and standard preliminary estimates adopt the small-angle approximation $\cos\gamma \approx 1$, evaluating drag from the level-flight polar to get $\text{RoC} \approx (T - D_\text{level})\,V/W$. This section solves the exact equations by iterating on $\gamma$ and compares the two results.

Maximum rate of climb occurs at $V_y$ = 19.17 m/s, where full-throttle thrust is 15.588 N and drag (at $L = W\cos\gamma$) is 3.406 N, compared with 3.511 N in level flight at the same speed. The force balance along the flight path gives

:::{math}
\begin{aligned}
\sin\gamma &= \frac{15.588 - 3.406}{35.23} = 0.3458, \qquad \gamma = 20.2^\circ \quad \\
\text{RoC} &= 19.17 \times 0.3458 = 6.63\ \text{m/s}
\end{aligned}
:::

Page 2.2 derived the climb constraint at the minimum-power speed, which yields the best climb rate only when available power is constant with airspeed, and page 2.3 substituted the liftoff speed because the minimum-power speed fell below it. Here, full-throttle propeller thrust power rises with airspeed across this range, placing $V_y$ well above both speeds.

The small-angle approximation gives 6.57 m/s, only 0.9% lower. Its error grows with climb angle and with the share of induced drag, peaking at low speed: at $1.2V_s$, the exact climb rate is 5.82 m/s versus 5.70 m/s (a 2.1% difference), and the climb angle is 25.10° versus 24.55°. Because the small-angle approximation charges the aircraft with level-flight induced drag, it is always slightly conservative. The discrepancy is too small to resolve visually, so {numref}`fig-tc-climb` plots only the exact solution.

Climb angle continues to rise as airspeed decreases down to stall, placing the analytical optimum below the stall margin. The stall margin fixes $V_x$ at 13.73 m/s, identical to the endurance speed from page 9.1, giving a 25.10° climb angle ({numref}`fig-tc-climb`), more than four times the 6° requirement. The 6° requirement is satisfied at all airspeeds up to 28.7 m/s, near maximum level speed.

:::{figure} figures/p92-climb.svg
:label: fig-tc-climb
:alt: Two plots side by side against airspeed from 0 to 35 meters per second, each with a light gray band below 13.73 meters per second. Both solid black curves, the exact solution, start at the stall speed inside the band. Left: rate of climb from 0 to 8 meters per second. The curve rises through 5.82 meters per second at 1.2 times the stall speed, peaks at a filled circle labeled best rate, 6.63 meters per second, at V y equals 19.17 meters per second, and falls to zero at the maximum level speed. Right: climb angle from 0 to 30 degrees. The curve is highest at the stall speed, inside the band, and falls steadily with speed; at the edge of the band a filled circle is labeled V x equals 13.73 meters per second, set by 1.2 V s: 25.10 degrees. A dash-dot line at 6 degrees, labeled at least 6 degrees, is crossed at a filled circle labeled 6 degrees up to 28.7 meters per second.
:width: 85%

Computed rate of climb and climb angle at full throttle versus airspeed for the example aircraft at the reference battery state (exact solution). Because the analytical best-angle speed lies below $1.2V_s$, the stall margin sets $V_x$. The small-angle approximation agrees within 2.1% and is compared in the text.
:::

Climbing to 100 m at $V_y$ takes

:::{math}
t = \frac{100}{6.63} = 15.1\ \text{s}, \qquad x = \frac{100}{\tan\gamma} = \frac{100 \times \sqrt{1 - 0.3458^2}}{0.3458} = 271\ \text{m}
:::

over the ground, with the battery delivering 586 W continuously. That high power draw explains why climbing at $V_y$ is preferred: minimizing time spent at full throttle minimizes climb energy. [Page 9.3](mission-and-payload.md) includes this segment in the mission energy budget.

Full throttle remains a burst condition ([page 9.1](level-flight.md), check 1). At $V_y$, motor current is 36.5 A, exceeding the 30 A continuous limit of the power-module wires. Combined ground roll and climb last about 18 s, well within the one-minute burst limit; page 9.3 adds ground warm-up time to verify the full takeoff sequence.

## Turns

Level turns connect the survey lines of [page 3.2](../chapter-3/mission-energy.md), and [page 2.3](../chapter-2/design-point.md) limits their radius to at most 40 m at 16 m/s. In a coordinated level turn, lift balances weight vertically while supplying centripetal force horizontally. Load factor and bank angle follow from speed and turn radius:

:::{math}
:label: eq-tc-turn
n = \sqrt{1 + \left(\frac{V^2}{gR}\right)^2}, \qquad \cos\phi = \frac{1}{n}, \qquad R = \frac{V^2}{g\sqrt{n^2 - 1}}
:::

For the survey turn,

:::{math}
\begin{aligned}
n &= \sqrt{1 + \left(\frac{16^2}{9.81 \times 40}\right)^2} = 1.194 \quad \\
q &= 0.5 \times 1.225 \times 16^2 = 156.8\ \text{Pa} \quad \\
C_L &= \frac{1.194 \times 35.23}{156.8 \times 0.314} = 0.854
\end{aligned}
:::

corresponding to a 33.1° bank angle. The lift coefficient stays below the stall-margin limit of $1.4 / 1.44 = 0.972$, leaving adequate stall margin throughout the turn. Drag increases from 3.10 N in level flight at 16 m/s to 3.63 N in the turn, raising battery power from 89.6 W to 103.3 W, a 15% increase. Because full-throttle battery power available at 16 m/s is 592 W, thrust is far from its limit.

:::{prf:definition} Sustained turn
:label: def-sustained-turn

A **sustained turn** is a level turn flown at constant airspeed and altitude with thrust equal to drag. Any turn requiring more thrust than the propulsion system can supply bleeds airspeed or altitude and cannot be maintained.
:::

The tightest sustained turn at any airspeed is bounded by three limits on load factor:

- **Stall margin:** the lift coefficient cannot exceed the stall-margin limit $C_{L_\text{max}}/1.44$, which restricts $n \le qS\,(C_{L_\text{max}}/1.44)/W = (V / 1.2V_s)^2$.
- **Thrust:** full-throttle thrust must equal drag at load factor $n$, defined by $T(V) = D(V, n)$. This boundary applies only where the corresponding lift coefficient stays below $C_{L_\text{max}}$; at lower speeds the wing stalls before thrust runs out.
- **Structure:** load factor cannot exceed the 3.8 limit load factor from [page 8.1](../chapter-8/loads-and-vn-diagram.md).

The sustained load factor at each airspeed is the minimum of these three bounds, and minimum turn radius follows from [](#eq-tc-turn). At the 16 m/s survey speed, the stall margin governs:

:::{math}
\begin{aligned}
n &= \left(\frac{16}{13.73}\right)^2 = 1.358 \quad \\
\sqrt{n^2 - 1} &= \sqrt{1.358^2 - 1} = 0.9188 \quad \\
R_\text{min} &= \frac{16^2}{9.81 \times 0.9188} = 28.4\ \text{m}
\end{aligned}
:::

At 16 m/s, the aircraft can sustain a 28.4 m turn radius, well inside the 40 m mission requirement.

{numref}`fig-tc-turn` plots all three boundaries across the speed envelope. The stall-margin bound rises quadratically with airspeed. The thrust bound is shown only above 23.0 m/s, where its required lift coefficient drops below $C_{L_\text{max}}$, and decreases toward 1 at maximum level speed as excess thrust vanishes. The two boundaries intersect at 26.57 m/s and a load factor of 3.747, yielding the tightest sustained turn:

:::{math}
\begin{aligned}
\sqrt{n^2 - 1} &= \sqrt{3.747^2 - 1} = 3.611 \quad \\
R_\text{min} &= \frac{26.57^2}{9.81 \times 3.611} = 19.9\ \text{m}
\end{aligned}
:::

This full-throttle maneuver draws 33.3 A, making it a burst condition of under one minute like the climb.

:::{figure} figures/p92-turn-radius.svg
:label: fig-tc-turn
:alt: Two plots stacked, sharing an airspeed axis from 0 to 35 meters per second, each with a light gray band below 13.73 meters per second. Top: load factor from 0.4 to 5. A wide light gray band, the sustained load factor, labeled sustained near its high-speed end, follows the lower of two limits drawn on top of it. A dashed blue line, labeled stall margin where it runs above the limit line, rises with the square of the speed from 1 at 13.73 meters per second. A dotted vermilion curve, labeled thrust, starts near 4 at 23.0 meters per second and falls to 1 at the maximum level speed. The two cross at a filled circle at 26.57 meters per second, labeled from below tightest, n = 3.75 < 3.8, just under a dash-dot line at 3.8 labeled limit load factor, at most 3.8. A filled circle at 16 meters per second, labeled survey turn, n = 1.19, sits just below the band. Bottom: smallest turn radius from 0 to 100 meters. A solid curve comes down from the top of the plot at 13.73 meters per second, flattens near 20 meters, reaches its minimum at a filled circle labeled tightest, 19.9 m, n = 3.75, at 26.57 m/s, and rises steeply toward the maximum level speed. A filled circle labeled survey turn, 40 m, at 16 meters per second lies above the curve.
:width: 85%

Sustained load-factor boundaries (top) and minimum sustained turn radius (bottom) for the example aircraft at the reference battery state. Stall margin limits low-speed turns and thrust limits high-speed turns; the thrust curve begins at 23.0 m/s, where the corresponding lift coefficient drops below $C_{L_\text{max}}$. Minimum turn radius occurs at the intersection of the two curves, and the structural limit load factor is never reached in a sustained turn.
:::

For this aircraft, structure never limits a sustained turn: the stall-margin boundary would reach 3.8 only at $13.73 \times \sqrt{3.8} = 26.8$ m/s, by which point thrust has already become the active limit. The structural limit load factor still matters because transient maneuvers such as pull-ups and gusts can briefly generate load factors that steady thrust could never hold, as captured by the V-n diagram on page 8.1. Because the tightest sustained turn reaches a load factor of 3.747, just below 3.8, an autopilot that holds turns by commanding bank angle should cap that angle so load factor stays within structural limits.

:::{admonition} Your RFP
:class: rfp

Assignment A9 applies these methods to your team's aircraft.

- Which liftoff speed does your ground roll use, and is it based on the stall speed of your built-up aircraft?
- What time step does your integration use, and have you verified step-size convergence?
- Which rolling friction coefficient do your requirements and operating field specify, and what is the source of that value?
- How did you determine your ground lift coefficient, and how much does ground roll change between that value and $\mu/(2k)$?
- Which battery state, field elevation, ambient temperature, and wind conditions does your takeoff requirement specify, and does your aircraft meet the threshold under the most demanding operating combination?
- At what density altitude does your ground roll reach its limit for each battery state?
- How long does your aircraft operate at full throttle from takeoff through the top of climb, and does that duration stay within the burst rating of your power-module wires?
- Does your climb analysis use the exact equations or the small-angle approximation, and how large is the difference at your climb speed?
- Does your best-angle-of-climb speed exceed your stall margin, and does your climb angle meet the requirement?
- Which limit governs your minimum sustained turn radius at survey speed, and how much margin exists relative to the required turn radius?
:::

:::{important} Summary
- Ground roll integrates $m\,dV/dt = T - D - \mu(W - L)$ from rest to $1.2V_s$. In a first-order scheme, halving the time step halves the discretization error, providing a direct convergence check.
- Built-up liftoff speed ($1.2V_s$ based on actual stall speed) replaces the requirement-based estimate from Chapters 2 and 6, with ground roll scaling roughly with its square.
- The optimal ground lift coefficient is $\mu/(2k)$ at every airspeed, but because drag and friction are small compared with thrust, ground roll is insensitive to it.
- Battery state, density altitude, and wind dominate takeoff distance, so takeoff requirements should state their operating conditions explicitly.
- The small-angle climb approximation is slightly conservative; for this aircraft, the stall margin sets the best-angle-of-climb speed.
- Sustained turn load factor is the minimum of stall-margin, thrust, and structural bounds, with the tightest sustained turn occurring where the stall-margin and thrust curves intersect.
- Ground roll, full-throttle climb, and thrust-limited turns are burst conditions that must stay within the one-minute rating of the power-module wires.
:::

:::{exercise} For discussion
:label: ex-takeoff-climb-turn

1. The integration in {numref}`tbl-tc-steps` converges from below. If the scheme evaluated acceleration at the end of each step instead of the start, from which side would it converge, and why?
2. [](#eq-tc-clg) gives the optimal ground lift coefficient as $\mu/(2k)$. On a paved runway, $\mu$ is roughly one-third of its grass value. Does the optimal coefficient increase or decrease, and does it have more or less influence on ground roll?
3. Suppose your team operates from a field at 300 m elevation on 32 °C summer afternoons. Compute the density altitude and decide which battery state you would use to plan takeoff compliance.
4. A pilot climbs at $1.2V_s$ to clear trees at the end of the field. How much altitude does the aircraft gain per meter of horizontal travel at $1.2V_s$ compared with $V_y$, and how much extra battery energy does climbing to 100 m require?
5. The tightest sustained turn of this aircraft occurs at 26.57 m/s, faster than cruise speed. Explain why a turn at 26.57 m/s is tighter than one at 16 m/s even though turn radius scales with $V^2$.
:::

## References

- Marchman, J. F. III (2004). *Aerodynamics and Aircraft Performance* (3rd ed.). University Libraries at Virginia Tech. Chapter 7, table of typical friction coefficients. http://hdl.handle.net/10919/96525
- Wetmore, J. W. (1937). *The rolling friction of several airplane wheels and tires and the effect of rolling friction on take-off* (NACA Report No. 583). National Advisory Committee for Aeronautics. https://ntrs.nasa.gov/citations/19930091658

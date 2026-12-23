---
title: "6.3 Matching the motor and the propeller"
short_title: 6.3 Matching
---

[Page 6.1](propellers.md) showed that propeller torque demand increases with rotation speed, while [page 6.2](motor-and-battery.md) showed that motor torque output decreases with rotation speed. Coupled on a single shaft, the two settle at the unique rotation speed where their torques match. This page solves for that operating point across all flight conditions, evaluates thrust, current, and efficiencies, verifies component limits and performance requirements, and feeds the updated results back to earlier chapters.

:::{note} Key takeaways
- A motor and propeller operate at the rotation speed where motor shaft torque equals propeller torque demand.
- Solving this torque balance across airspeeds and throttle settings yields thrust, current, battery power, and both efficiencies.
- Check electrical current and power limits at the worst-case airspeed on a fully charged battery pack, and verify takeoff distance using a pack at nominal voltage.
- Compare computed and assumed efficiencies in two separate sets: full-throttle efficiencies for the constraint diagram, and required-thrust efficiencies for mission energy. Then re-run the weight estimate using updated efficiencies and actual component masses.
:::

## The operating point

From [page 6.2](motor-and-battery.md), the motor delivers shaft torque

$$
Q_m = K_t\left(\frac{\delta_t\,V_B - K_t\,\omega}{R} - I_0\right)
$$

which declines linearly as angular velocity $\omega$ increases (Drela, 2007). From [page 6.1](propellers.md), the propeller requires torque

$$
Q_p = \frac{C_P(J)\;\rho\,n^2 D^5}{2\pi}
\qquad\text{with}\qquad J = \frac{V}{n\,D} \quad\text{and}\quad n = \frac{\omega}{2\pi}
$$

which increases with rotation speed. Because one curve falls while the other rises, they intersect at a single point.

:::{prf:definition} Operating point
:label: def-operating-point

The {term}`operating point` of a coupled motor and propeller is the rotation speed at which motor shaft torque equals propeller torque demand for a given flight speed, {term}`throttle setting`, and battery voltage.
:::

Because $C_P$ depends on advance ratio $J$, which in turn depends on the unknown rotation speed, we solve $Q_m = Q_p$ numerically. {numref}`tbl-trial` illustrates this iteration for the [example survey aircraft](../chapter-1/needs-and-conops.md#example-aircraft) at static full throttle with 14.8 V at the speed controller. At 9,000 revolutions per minute (rpm), the motor produces excess torque and accelerates the propeller; at 10,000 rpm, propeller demand exceeds motor torque. The two balance at 9,375 rpm.

:::{table} Motor and propeller torque for the example survey aircraft at static full throttle (14.8 V at the speed controller).
:label: tbl-trial

| Rotation speed (rpm) | Motor torque (N·m) | Propeller torque (N·m) |
| ---: | ---: | ---: |
| 8,000 | 0.870 | 0.333 |
| 9,000 | 0.570 | 0.421 |
| 9,375 | 0.457 | 0.457 |
| 10,000 | 0.270 | 0.520 |

:::

In practice, a few lines of bisection between zero and the no-load speed find the root reliably. We can verify the 9,375 rpm solution by hand: $n = 9{,}375 / 60 = 156.25$ rev/s, or

$$
\omega = \frac{2\pi \times 9{,}375}{60} = 981.7 \text{ rad/s}
$$

The motor draws

$$
I = \frac{14.8 - 0.01291 \times 981.7}{0.0582} = 36.5 \text{ A}
$$

producing $Q_m = 0.01291 \times (36.5 - 1.1) = 0.457$ N·m. At rest, the propeller coefficients are $C_P = 0.0564$ and $C_T = 0.1083$; with $D^5 = 0.001703 \text{ m}^5$, propeller torque demand is

$$
Q_p = \frac{0.0564 \times 1.225 \times 156.25^2 \times 0.001703}{2\pi} = 0.457 \text{ N}{\cdot}\text{m}
$$

Once the matched rotation speed (where $Q_m = Q_p = Q$) is known, all remaining performance quantities follow immediately. Using $D^4 = 0.006094 \text{ m}^4$:

$$
T = 0.1083 \times 1.225 \times 156.25^2 \times 0.006094 = 19.7 \text{ N}
$$

$$
P = Q\,\omega = 0.457 \times 981.7 = 449 \text{ W}
\qquad
P_B = V_B\,I = 14.8 \times 36.5 = 540 \text{ W}
$$

Combined motor-and-controller efficiency is $449 / 540 = 0.83$, and static thrust-to-weight ratio is $19.7 / 35.26 = 0.56$.

**Comparison with bench measurements.** The bench table on [page 6.2](motor-and-battery.md) lists this exact propeller at 14.8 V static: 9,290 rpm, 36.9 A, and 1,920 g ($1.920 \times 9.81 = 18.8$ N). Our coupled model runs 0.9% faster, draws 1.1% less current, and predicts 4.8% more thrust, which indicates the typical accuracy of the numbers on this page. Remember that two extrapolations are present: propeller coefficients measured near 6,000 rpm are applied up to 9,375 rpm ([page 6.1](propellers.md)), and motor constants fitted at full throttle are applied at partial throttle below (page 6.2).

{numref}`fig-operating-point` displays both the static full-throttle intersection and the cruise operating point.

:::{figure} figures/p63-operating-point.svg
:label: fig-operating-point
:alt: Plot of torque, from 0 to 0.8 newton meters, against rotation speed from 0 to 12,000 rpm. A solid straight line for the motor at full throttle falls steeply and crosses a rising dash-dot curve for the propeller at rest at a filled circle, 9,375 rpm and 0.457 newton meters. A dashed line for the motor at a throttle setting of 0.75 crosses a second rising curve, for the propeller at 24 m/s, at an open diamond, the cruise, 7,497 rpm and 0.199 newton meters. Both points are below a horizontal dashed line at 0.63 newton meters, the torque at the maximum continuous current of 50 A.
:width: 85%

Motor-propeller torque matching for the example survey aircraft using UIUC propeller coefficients (Brandt et al., n.d.). Forward flight reduces propeller torque at a given rpm, while reducing throttle shifts the motor torque line to the left.
:::

### What moves the operating point

Before you change a part, sketch the two torque curves and move one of them. {numref}`tbl-point-moves` does it for the example with one change at a time.

:::{table} Full-throttle operating point of the example after one change at a time. The larger propeller has the same coefficients.
:label: tbl-point-moves

| Change | Speed (rpm) | Shaft torque (N·m) | Motor current (A) | Thrust (N) |
| --- | ---: | ---: | ---: | ---: |
| None: at rest, 14.8 V, 11 in | 9,375 | 0.457 | 36.5 | 19.7 |
| Flight speed 24 m/s | 9,428 | 0.441 | 35.3 | 13.2 |
| 13.3 V at the speed controller | 8,529 | 0.378 | 30.4 | 16.3 |
| Diameter 12 in | 8,817 | 0.625 | 49.5 | 24.7 |

:::

- **Flight speed** lowers the curve of the propeller a little, because $C_P$ falls slowly with the advance ratio. The motor turns slightly faster. The thrust falls by a third all the same, because $C_T$ falls much faster than $C_P$.
- **A lower voltage** shifts the line of the motor toward lower speed. Speed, current, and thrust all fall. This is the same aircraft late in the flight, or in cold weather.
- **A larger diameter** raises the curve of the propeller with $D^5$. The motor slows down, the torque and the current rise, and the thrust rises too. One inch adds 25% of thrust here and 36% of current, which brings this motor to its limit of 50 A.

The last row is different from the comparison at the same power on [page 6.1](propellers.md). When you change only the propeller, the power also changes, and most of the gain in thrust is paid with current.

## The cost of assuming the rotation speed

A frequent shortcut estimates propeller rpm simply as $K_v V_B$. For our example, that yields $760 \times 14.8 = 11{,}248$ rpm, or

$$
\frac{11{,}248}{9{,}375} = 1.20
$$

a 20% overestimate. Because advance ratio is zero at rest regardless of rpm, static thrust scales with rpm squared and shaft power with rpm cubed. Neglecting motor load thus inflates predicted static thrust by $1.20^2 = 1.44$ and shaft power by $1.20^3 = 1.73$.

Holding rpm artificially fixed also distorts propeller sizing: a larger-diameter propeller appears to demand power proportional to $D^5$ and gets discarded prematurely, whereas on a real motor it slows down under the higher torque load and may prove more efficient overall.

## Thrust and power in flight

Repeating the torque balance across flight speeds and throttle settings maps out available thrust across the flight envelope. {numref}`fig-thrust-map` overlays thrust curves at three throttle settings against level-flight aircraft drag.

:::{figure} figures/p63-thrust-map.svg
:label: fig-thrust-map
:alt: Plot of thrust and drag in newtons, from 0 to 20, against flight speed from 0 to 40 m/s. Three thrust curves fall with speed: full throttle, solid, from 19.7 N at rest; a throttle setting of 0.75, dashed, from 12 N; and a throttle setting of 0.5, dotted, from 6 N. A dash-dot drag curve starts at the stall speed of 12 m/s, has its lowest value near 15 m/s, and rises. It crosses the dashed curve at an open diamond, the cruise at 24 m/s, and the solid curve at a filled triangle, the maximum level speed of 31.8 m/s.
:width: 85%

Thrust available and level-flight drag for the example survey aircraft at 14.8 V, using the forward-CG trimmed drag polar from page 5.4. Steady level flight is possible wherever thrust exceeds drag; partial-throttle curves terminate at the highest measured advance ratio.
:::

In steady flight, required thrust is known from the drag polar and we solve for the throttle setting that supplies it. Consider cruise at 24 m/s: dynamic pressure is $\tfrac{1}{2} \times 1.225 \times 24^2 = 352.8$ Pa, giving a lift coefficient of

$$
C_L = \frac{35.26}{352.8 \times 0.314} = 0.318
$$

From the {term}`trimmed polar` on [page 5.4](../chapter-5/trim.md), $C_D = 0.0424$ at this lift coefficient, corresponding to a drag of

$$
352.8 \times 0.314 \times 0.0424 = 4.70 \text{ N}
$$

Matching 4.70 N of thrust at 24 m/s requires a throttle setting of 0.75 and a rotation speed of 7,497 rpm, consuming 156.2 W at the shaft and 183.3 W from the battery. The resulting advance ratio and efficiencies are

$$
J = \frac{24}{\frac{7{,}497}{60} \times 0.2794} = 0.69
\qquad
\eta_p = \frac{4.70 \times 24}{156.2} = 0.72
\qquad
\eta_m = \frac{156.2}{183.3} = 0.85
$$

{numref}`tbl-flight-points` and {numref}`tbl-flight-powers` summarize all four airborne segments of the [Chapter 3](../chapter-3/mission-energy.md) mission, with climb flown at liftoff speed along a 6° path and turns flown at a load factor of 1.194.

:::{table} Operating points across the airborne mission segments for the example survey aircraft (14.8 V at the speed controller).
:label: tbl-flight-points

| Segment | Flight speed (m/s) | Thrust (N) | Throttle setting | Rotation speed (rpm) | Advance ratio |
| --- | ---: | ---: | ---: | ---: | ---: |
| Climb | 14.4 | 6.72 | 0.65 | 6,362 | 0.49 |
| Turns | 16 | 3.64 | 0.55 | 5,555 | 0.62 |
| Survey lines | 16 | 3.10 | 0.53 | 5,371 | 0.64 |
| Cruise | 24 | 4.70 | 0.75 | 7,497 | 0.69 |

:::

:::{table} Powers, currents, and efficiencies corresponding to the operating points in {numref}`tbl-flight-points`.
:label: tbl-flight-powers

| Segment | Shaft power (W) | Motor current (A) | Battery power (W) | Battery current (A) | Propeller efficiency | Efficiency of the motor and speed controller |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Climb | 138.7 | 17.2 | 165.4 | 11.2 | 0.70 | 0.84 |
| Turns | 79.0 | 11.6 | 95.1 | 6.4 | 0.74 | 0.83 |
| Survey lines | 67.4 | 10.4 | 81.6 | 5.5 | 0.74 | 0.83 |
| Cruise | 156.2 | 16.5 | 183.3 | 12.4 | 0.72 | 0.85 |

:::

Notice the two distinct currents in {numref}`tbl-flight-powers`. Motor current flows through the windings and governs motor heating and motor wire gauge. Battery current equals battery power divided by pack voltage ($183.3 / 14.8 = 12.4$ A in cruise); it governs battery wire sizing and depletes pack capacity. The two currents are equal only at full throttle.

Two additional flight-envelope metrics follow from {numref}`fig-thrust-map`. At 14.8 V, full-throttle thrust intersects drag at 31.8 m/s. Accounting for pack internal resistance from page 6.2, maximum level speed reaches 34.1 m/s on a freshly charged pack and drops to 30.4 m/s on a pack at nominal open-circuit voltage. Whenever downstream chapters require maximum level speed (for example, structural or control-surface hinge loads), use the full-pack figure of 34.1 m/s. Note that both maximum speeds occur well above the wind-tunnel test rpm and thus extrapolate the propeller data.

At the 24 m/s cruise speed, full throttle produces 13.2 N of thrust at 436 W shaft power, meaning steady cruise uses $156.2 / 436 = 0.36$ of available power. Recall that [Chapter 2](../chapter-2/five-constraints.md) set a cruise power fraction limit $\Phi = 0.75$ as an upper bound on allowable cruise throttle. The actual fraction in use is an analysis output (at the Chapter 2 design point, the cruise constraint itself required only 0.27 because another constraint sized the powerplant). That the cruise throttle setting $\delta_t$ also equals 0.75 is purely coincidental: $\Phi$ is a ratio of shaft powers, whereas $\delta_t$ is a fraction of battery voltage.

## The takeoff

[Page 6.2](motor-and-battery.md) estimated a required mean takeoff thrust of 15.43 N. With thrust available now known as a function of airspeed, we can integrate the runway equation of motion from Chapter 2 directly:

$$
\frac{W_0}{g}\,\frac{dV}{dt} = T(V) - D - \mu\left(W_0 - L\right)
$$

(Here again $D$ denotes aerodynamic drag rather than propeller diameter.) Time-stepping from rest to liftoff speed using the matched operating point at each speed yields the ground-roll distance ({numref}`fig-ground-roll`).

:::{figure} figures/p63-ground-roll.svg
:label: fig-ground-roll
:alt: Plot of force in newtons, from 0 to 20, against speed along the runway from 0 to 16 m/s. A solid curve for the thrust at full throttle starts at 19.7 N and falls to 17.5 N at the liftoff speed of 14.4 m/s, with a mean of 18.8 N. A dash-dot curve for the drag and the rolling friction rises from 2.8 N to 3.2 N. The area between them is shaded and labeled net force that accelerates the aircraft. A thin horizontal line at 15.43 N, the mean thrust that the first estimate of page 6.2 needs, lies below the thrust curve everywhere.
:width: 85%

Full-throttle ground-roll forces for the example survey aircraft at 14.8 V. Available thrust remains well above the 15.43 N mean-thrust estimate throughout the entire takeoff run.
:::

With 14.8 V held at the speed controller, the aircraft accelerates to 14.4 m/s in 23.6 m and 3.2 s, comfortably inside the 30 m requirement. Distance-averaged thrust is 18.8 N (well above the 15.43 N target), and thrust at liftoff remains 17.5 N.

However, that calculation reflects a single battery state. As [page 6.2](motor-and-battery.md) demonstrated, holding 14.8 V at the controller input under 36.5 A corresponds to an open-circuit pack voltage of 15.82 V, early in discharge. Furthermore, terminal voltage sags dynamically with current. Re-integrating the ground roll with pack internal resistance included gives a liftoff distance of 20.8 m on a fully charged pack (16.8 V open-circuit) and 27.4 m on a pack discharged to nominal open-circuit voltage of 14.8 V ({numref}`fig-takeoff-distance`).

:::{figure} figures/p63-takeoff-distance.svg
:label: fig-takeoff-distance
:alt: Plot of speed along the runway, from 0 to 20 m/s, against distance along the runway from 0 to 32 m. Three curves rise from rest, steeply at first, to a horizontal dashed line at the liftoff speed of 14.4 m/s. They reach it at 20.8 m for a full pack at 16.8 V with no load, at 23.6 m with 14.8 V held at the speed controller, and at 27.4 m for a pack at its nominal voltage of 14.8 V with no load. A vertical dashed line marks the takeoff distance of the requirement, 30 m, to the right of all three.
:width: 85%

Full-throttle takeoff ground roll across three battery states. Pack state of charge shifts ground roll by 6.6 m, leaving only 2.6 m of margin inside the 30 m limit at nominal open-circuit voltage.
:::

Although all three cases satisfy the 30 m limit, the nominal-pack margin is tight at 2.6 m: a slightly depleted pack, softer turf, or modest weight growth could easily erode it. Always report the assumed pack voltage alongside any takeoff distance, and evaluate compliance at nominal open-circuit voltage. Because ground roll is highly sensitive to weight, re-run this integration after every mass update.

## The checks

[Page 6.2](motor-and-battery.md) performed the initial no-load propeller rpm screen directly from datasheets. All remaining component checks depend on loaded operating points and must be evaluated at full throttle on a fully charged pack, where current and electrical power peak. Under these conditions, the example pack delivers 15.7 V at the speed controller (slightly above the page 6.2 estimate, which used the initial current guess), producing a worst-case current of 40.7 A and battery power of 638 W. {numref}`tbl-checks` compares all six checks against their respective limits, including the nominal-pack ground roll from above.

:::{table} Component and performance limit checks for the example survey aircraft at full throttle, evaluated at the governing battery state for each check.
:label: tbl-checks

| Check | Pack | Value | Limit | Share of the limit |
| --- | --- | ---: | ---: | ---: |
| Rotation speed with no load | Full, 16.8 V | 12,768 rpm | 13,636 rpm | 94% |
| Motor current | Full, 16.8 V | 40.7 A | 50 A | 81% |
| Electrical power | Full, 16.8 V | 638 W | 750 W | 85% |
| Speed controller current × 1.2 | Full, 16.8 V | 48.8 A | 60 A | 81% |
| Pack discharge rate | Full, 16.8 V | 12.3 per hour | 30 per hour | 41% |
| Ground roll | Nominal, 14.8 V | 27.4 m | 30 m | 91% |

:::

The first row reproduces the no-load rpm check from page 6.2 using the manufacturer's recommended limit (APC Propellers, n.d.). Speed-controller sizing applies the 1.2 margin ($1.2 \times 40.7 = 48.8$ A), and discharge rate is $40.7 / 3.3 = 12.3$ per hour. {numref}`fig-checks` displays all six checks as percentages of their respective limits.

:::{figure} figures/p63-checks.svg
:label: fig-checks
:alt: Horizontal bar chart of six checks, each as a share of its limit, on an axis that ends at the limit, 100%. On a full pack at 16.8 V: rotation speed with no load, 94%; motor current, 81%; electrical power, 85%; speed controller current times 1.2, 81%; pack discharge rate, 41%. On a nominal pack at 14.8 V: ground roll, 91%. Beside each bar are the value and the limit of the table above.
:width: 85%

Summary of component and performance limits corresponding to {numref}`tbl-checks`. Unloaded propeller rpm and nominal-pack ground roll lie closest to their limits, while battery discharge rate retains ample margin.
:::

As noted on page 6.2, the no-load rpm check is conservative. With the propeller installed on a full pack, loaded rpm peaks at maximum level speed at 10,500 rpm, well inside the 13,636 rpm limit. A motor-propeller candidate that fails the no-load screen should be evaluated at loaded peak rpm before rejection; however, because a propeller unloads during a steep dive, any system relying on aerodynamic load to stay within its rpm limit also requires an operational dive-speed restriction.

Always sweep across the entire airspeed range to locate peak current and power, as the worst case does not always occur statically. At 14.8 V, for instance, current in our example is 36.5 A at rest but rises slightly to 37.0 A at 14 m/s because $C_P$ increases modestly before dropping off. Any RFP electrical power cap must likewise be verified at the battery terminals at this worst-case airspeed on a fully charged pack.

Present your own candidate trade study in the format of {numref}`tbl-checks`: one row per check, stating pack state, computed value, limit, and which candidates fail each gate.

## Assumed and computed efficiencies

Chapters 2 and 3 relied on assumed segment propeller efficiencies alongside a fixed 0.80 motor-and-controller efficiency. The matched operating points now supply computed values for both, grouped into two separate tables because Chapters 2 and 3 use efficiency differently.

**Required-thrust efficiencies for Chapter 3 mission energy.** During a flight segment, battery energy drains at the throttle setting required to fly that segment. {numref}`tbl-efficiencies` compares assumed and computed efficiencies at those required-thrust operating points, where the final two columns report overall battery-to-thrust-power efficiency ($T V / P_B$, equal to $4.70 \times 24 / 183.3 = 0.62$ in cruise). For takeoff, propeller efficiency follows the Chapter 2 definition using mean thrust, liftoff speed, and shaft power: $18.8 \times 14.4 / 449 = 0.60$.

:::{table} Assumed (Chapter 3) versus computed efficiencies at required-thrust operating points across mission segments for the example survey aircraft.
:label: tbl-efficiencies

| Segment | Propeller, assumed | Propeller, computed | Motor and speed controller, assumed | Motor and speed controller, computed | Battery to thrust power, assumed | Battery to thrust power, computed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Takeoff | 0.50 | 0.60 | 0.80 | 0.83 | 0.40 | 0.50 |
| Climb | 0.50 | 0.70 | 0.80 | 0.84 | 0.40 | 0.59 |
| Turns | 0.55 | 0.74 | 0.80 | 0.83 | 0.44 | 0.61 |
| Survey lines | 0.60 | 0.74 | 0.80 | 0.83 | 0.48 | 0.61 |
| Cruise | 0.72 | 0.72 | 0.80 | 0.85 | 0.58 | 0.62 |

:::

**Full-throttle efficiencies for the Chapter 2 constraint diagram.** Each constraint in Chapter 2 sizes maximum installed power, so it requires full-throttle propeller efficiency at the corresponding constraint speed. {numref}`tbl-efficiencies-full` lists these full-throttle operating points. At 14.4 m/s, full-throttle propeller efficiency is $17.46 \times 14.4 / 453.9 = 0.55$, well below the 0.70 achieved at 0.65 throttle in {numref}`tbl-efficiencies`, because full throttle at low airspeed drives the propeller to a low advance ratio far from its peak efficiency.

:::{table} Assumed (Chapter 2) versus computed full-throttle propeller efficiency at each constraint speed for the example survey aircraft.
:label: tbl-efficiencies-full

| Constraint | Flight speed (m/s) | Thrust at full throttle (N) | Shaft power (W) | Propeller efficiency, assumed | Propeller efficiency, computed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Takeoff | 0 to 14.4 | 18.8, the mean | 449 | 0.50 | 0.60 |
| Climb | 14.4 | 17.46 | 453.9 | 0.50 | 0.55 |
| Turn | 16 | 16.86 | 452.7 | 0.55 | 0.60 |
| Cruise | 24 | 13.16 | 435.7 | 0.72 | 0.72 |

:::

:::{figure} figures/p63-efficiencies.svg
:label: fig-efficiencies
:alt: Two charts, one above the other, each with one row for each segment and an axis of efficiency from 0 to 1. Each row joins an open square, the assumed value, to a filled square, the computed value. At the thrust required, from the battery to the thrust power: takeoff, 0.40 and 0.50; climb, 0.40 and 0.59; turns, 0.44 and 0.61; survey lines, 0.48 and 0.61; cruise, 0.58 and 0.62. At full throttle, for the propeller alone: takeoff, 0.50 and 0.60; climb, 0.50 and 0.55; turn, 0.55 and 0.60; cruise, 0.72 for both.
:width: 80%

Comparison of assumed and computed efficiencies from {numref}`tbl-efficiencies` and {numref}`tbl-efficiencies-full`. Mission energy improves substantially more than constraint sizing: climb efficiency rises by 0.19 at required thrust, versus 0.05 at full throttle.
:::

Feed each set back to its respective chapter: {numref}`tbl-efficiencies-full` updates the constraint diagram, while {numref}`tbl-efficiencies` updates mission energy. Substituting the partial-throttle climb efficiency of 0.70 into the Chapter 2 climb constraint would underpredict required installed power.

In our example, every computed efficiency matches or exceeds its initial assumption, but do not take that outcome for granted. Here our early estimates were conservative and the 11 × 8.5 pitch matches the mission well, placing turns, survey lines, and cruise right near peak efficiency. Selecting an under-pitched propeller for cruise would reverse the gap.

Notice also that while the Chapter 2 design point asked for 487 W at the shaft ([page 6.2](motor-and-battery.md)), this matched system delivers 449 W statically. That 487 W figure included Chapter 2's 1.1 design-point margin; bare takeoff with the 15.43 N mean thrust and assumed 0.50 propeller efficiency required only

$$
\frac{15.43 \times 14.4}{0.50} = 444 \text{ W}
$$

Thus, 449 W would satisfy the 30 m runway even at 0.50 efficiency, while the extra ground-roll margin comes from achieving 0.60. Always report assumed and computed efficiencies side by side.

## Back to the weight estimate

With computed battery powers in hand, we can recalculate total mission energy using the segment durations from Chapter 3 ({numref}`tbl-energy-check`).

:::{table} Updated mission energy for the example survey aircraft using computed battery powers, compared with the Chapter 3 estimate.
:label: tbl-energy-check

| Segment | Time (s) | Battery power (W) | Energy (Wh) | Chapter 3 (Wh) |
| --- | ---: | ---: | ---: | ---: |
| Warm-up | 41.7 | 540 | 6.26 | 7.06 |
| Takeoff | 4.2 | 548 | 0.64 | 0.71 |
| Climb | 66.4 | 165.4 | 3.05 | 4.58 |
| Cruise out and return | 125.0 | 183.3 | 6.36 | 6.15 |
| Survey lines | 468.8 | 81.6 | 10.63 | 13.69 |
| Turns | 70.7 | 95.1 | 1.87 | 2.74 |
| Heat in the pack | | | 0.82 | |
| **The mission** | | | **29.63** | **34.93** |

:::

Warm-up uses static full-throttle battery power (540 W), while takeoff uses the peak full-throttle battery power at 14.8 V (548 W, occurring at 14 m/s). Across the six flight segments, energy delivered to the speed controller totals $6.26 + 0.64 + 3.05 + 6.36 + 10.63 + 1.87 = 28.81$ Wh.

Internal battery heating ($I_B^2 R_\text{pack}$ across the 0.028 Ω pack resistance) adds another 0.82 Wh over the mission, or 2.8% of controller input energy, bringing total energy drawn from the cells to $28.81 + 0.82 = 29.63$ Wh.

Two competing updates shifted mission energy relative to Chapter 3: higher computed propulsion efficiencies lowered demand across most segments, while Chapter 5's trimmed drag polar raised cruise drag slightly. Applying the two Chapter 3 capacity derating factors gives a minimum stored energy of

$$
\frac{29.63}{0.80 \times 0.95} = 39.0 \text{ Wh}
$$

corresponding to $39.0 / 14.8 = 2.64$ Ah, or $39.0 / 150 = 0.260$ kg of cells. Our selected 3.3 Ah pack stores 48.84 Wh at a mass of 0.326 kg.

Always compare consistent definitions when reporting an {term}`energy margin`. Chapter 3 sized its pack at $1 / (0.80 \times 0.95) = 1.32$ times mission energy based solely on the two capacity factors. Because our commercial 3.3 Ah pack is larger than that minimum, its total stored energy is $48.84 / 34.93 = 1.40$ times the Chapter 3 mission energy and $48.84 / 29.63 = 1.65$ times our updated mission energy. After applying the two derating factors, usable energy is $0.80 \times 0.95 \times 48.84 = 37.12$ Wh, or $37.12 / 29.63 = 1.25$ times updated mission demand.

Your team now faces a standard design trade-off: downsizing the battery reduces takeoff weight and power demand, whereas keeping the 3.3 Ah pack preserves reserve for headwinds or a go-around. Because most mission energy is consumed at partial throttle, where the motor model has not been validated (page 6.2), run partial-throttle bench tests before committing to a smaller battery. Either way, close the sizing loop by re-running the weight estimate with actual motor, speed controller, propeller, and battery masses. Keep in mind that any net weight increase cascades through thrust, motor, and battery sizing according to the growth factor introduced on [page 3.3](../chapter-3/takeoff-weight.md).

[Page 9.3](../chapter-9/mission-and-payload.md) computes the same mission segment by segment at the built-up weight of Chapter 8, with the avionics draw and the heat in the pack counted, and compares its energy with this estimate.

## The installation

Wind-tunnel and bench data characterize an isolated propeller. Installing that propeller on an airframe introduces three additional design considerations.

**Thrust line offset.** The {term}`thrust line` runs along the propeller shaft axis. If it passes directly through the center of gravity, throttle changes generate no pitching moment. If offset vertically by distance $z_T$, however, every throttle change alters pitch trim ({numref}`fig-thrust-line`).

:::{figure} figures/p63-thrust-line.svg
:label: fig-thrust-line
:alt: Side view of a small aircraft with the nose to the left. A dashed line, the thrust line, runs along the propeller shaft from the nose to beyond the tail, and a thick arrow at the propeller points forward, labeled thrust T. The center of gravity is marked a short distance below the line, and a dimension aft of the tail, with its arrows outside, marks that distance as z T. A curved arrow above the fuselage shows the nose-down moment, T times z T.
:width: 70%

Schematic, not to scale. A thrust line above the center of gravity creates a nose-down pitching moment proportional to thrust.
:::

Suppose the example aircraft's thrust line sits 0.04 m above the center of gravity. At liftoff (17.5 N thrust and dynamic pressure $\tfrac{1}{2} \times 1.225 \times 14.4^2 = 127.0$ Pa), the resulting nose-down pitching moment is $17.5 \times 0.04 = 0.70$ N·m. Using Chapter 5's nose-up-positive sign convention, wing area, and mean aerodynamic chord, the thrust pitching-moment coefficient is

$$
C_{M,T} = -\frac{17.5 \times 0.04}{127.0 \times 0.314 \times 0.224} = -0.078
$$

This contribution is significant: [page 5.3](../chapter-5/static-stability.md) set aside a nose-up moment coefficient allowance of 0.10 to cover unmodeled takeoff rotation effects, including thrust offset. Document the vertical offset $z_T$ explicitly and incorporate $C_{M,T}$ into your [page 5.4](../chapter-5/trim.md) trim and stability analysis.

**Fuselage blockage.** Unlike an open test stand, an airframe places a fuselage directly in the slipstream. Our example fuselage has a 0.12 m diameter behind the 0.2794 m propeller disk, obstructing

$$
\left(\frac{0.12}{0.2794}\right)^2 = 0.184
$$

or 18% of the swept disk area ({numref}`fig-installation`). Installed thrust loss increases with both blockage fraction and nose bluntness. Because inboard blade sections contribute relatively little thrust, raw area ratio overstates the actual thrust penalty, though exact blockage losses are difficult to predict analytically at this stage. Keep the fuselage nose slim and smooth behind the spinner, treat bench thrust as an upper bound, and measure installed static thrust on the completed airframe.

**Ground clearance.** Landing gear geometry often constrains maximum propeller diameter before electrical or rpm limits do. The nose gear from [page 5.2](../chapter-5/drag-buildup.md) uses a 0.13 m strut on a 0.07 m wheel. Measuring the strut from wheel axle to fuselage belly with the shaft along the fuselage centerline puts the shaft height at

$$
0.13 + \frac{0.07}{2} + \frac{0.12}{2} = 0.225 \text{ m}
$$

above the ground. With blade tips extending $0.2794 / 2 = 0.1397$ m below the shaft, static tip clearance is $0.225 - 0.1397 = 0.085$ m (85 mm). Always verify clearance at the steepest nose-down attitude permitted by gear deflection, and account for runway surface roughness such as grass.

:::{figure} figures/p63-installation.svg
:label: fig-installation
:alt: Front view of the nose, to scale. A dashed circle 0.2794 m in diameter, the propeller disk, has its center 0.225 m above the ground. Inside it a shaded circle 0.12 m in diameter, the fuselage section, covers 18% of the disk area. A thin nose strut goes from the fuselage down to the nose wheel on the ground. A dimension marks the tip clearance between the ground and the lowest point of the disk, 85 mm.
:width: 75%

Front-view installation geometry for the example survey aircraft, using the page 5.2 nose gear and a centerline shaft. The fuselage blocks 18% of the propeller disk, and blade tips clear the ground by 85 mm.
:::

:::{admonition} Your RFP
:class: rfp

Assignment A6 applies the methods on this page.

- At what rpm does your coupled system run at static full throttle, and how far does that sit below $K_v V_B$?
- At what airspeed and battery state does your battery power peak, and how much margin remains below the RFP electrical power cap?
- Does your integrated ground roll satisfy the RFP takeoff distance, at which pack voltage, and how does the RFP define takeoff completion?
- Which assumed efficiencies shifted most after matching, and which earlier sizing steps must you re-run?
- What is your thrust-line offset relative to the center of gravity, what percentage of your propeller disk is blocked by the fuselage, and how much tip clearance do you have above the RFP runway surface?
:::

:::{important} Summary
- Couple the motor and propeller by solving for the rpm where their torques balance at each flight speed and throttle setting; never approximate rpm as $K_v V_B$.
- Verify electrical current and power limits at the worst-case airspeed on a fully charged pack, and verify takeoff distance by integrating the ground roll with the full thrust curve at a stated battery voltage.
- Compare computed and assumed efficiencies separately for the constraint diagram (full throttle) and mission energy (required thrust), recompute total mission energy, and iterate takeoff weight with actual component masses.
:::

:::{exercise} For discussion
:label: ex-matching

1. Two propellers of identical diameter have pitches of 7 inches and 12 inches. Mounted on the same motor and battery pack, which draws more current statically, and which yields the higher maximum level airspeed? Justify your answer using the motor and propeller torque curves.
2. Suppose your ground roll was computed for pavement, but flight testing moves to grass. Which term in the runway equation of motion changes most?
3. A candidate propulsion system exceeds its motor's continuous current rating at low airspeed while clearing every other limit. Is this design acceptable, and what parameter would you adjust first?
4. Your static thrust test measures 8% less thrust than your matched model predicts. Give one possible modeling cause and one installation cause, and explain how you would distinguish between them experimentally.
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-6.html
:label: quiz-chapter-6
:width: 100%
:enumerated: false

Quiz on Chapter 6: eight questions, one at a time, with the explanation after each answer. It is not graded and nothing is recorded.
:::

## References

- APC Propellers. (n.d.). *RPM limits*. Landing Products. https://www.apcprop.com/technical-information/rpm-limits/
- Brandt, J. B., Deters, R. W., Ananda, G. K., Dantsker, O. D., & Selig, M. S. (n.d.). *UIUC Propeller Database, Volumes 1 to 4*. University of Illinois at Urbana-Champaign. https://m-selig.ae.illinois.edu/props/propDB.html
- Drela, M. (2007). *First-Order DC Electric Motor Model*. Massachusetts Institute of Technology. https://web.mit.edu/drela/Public/web/qprop/motor1_theory.pdf

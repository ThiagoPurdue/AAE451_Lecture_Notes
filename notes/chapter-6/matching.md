---
title: "6.3 Matching the motor and the propeller"
short_title: 6.3 Matching
---

[Page 6.1](propellers.md) showed that a propeller needs more torque the faster it turns. [Page 6.2](motor-and-battery.md) showed that a motor gives less torque the faster it turns. The two are on the same shaft, so they run at the one rotation speed where the torques are equal. This page finds that rotation speed, computes the thrust, the current, and the efficiencies in every flight condition, checks the parts and the requirements, and takes the results back to the earlier chapters.

:::{note} What to take from this page
- The motor and the propeller run at the rotation speed at which the torque of the motor equals the torque that the propeller needs.
- Solve for it at every flight speed and throttle setting. The thrust, the current, the battery power, and both efficiencies follow.
- Check the current and the power at the worst point of the flight speed range, on a fully charged pack. Check the takeoff with a pack at its nominal voltage.
- Compare each computed efficiency with the one you assumed, in two sets: at full throttle for the constraint diagram, and at the thrust required for the energy. Then run the weight estimate again with the new values and the real masses.
:::

## The operating point

The motor of [page 6.2](motor-and-battery.md) supplies

$$
Q_m = K_t\left(\frac{\delta_t\,V_B - K_t\,\omega}{R} - I_0\right)
$$

which falls as the rotation speed $\omega$ rises (Drela, 2007). The propeller of [page 6.1](propellers.md) needs

$$
Q_p = \frac{C_P(J)\;\rho\,n^2 D^5}{2\pi}
\qquad\text{with}\qquad J = \frac{V}{n\,D} \quad\text{and}\quad n = \frac{\omega}{2\pi}
$$

which rises with it. One curve falls and the other rises, so they cross once.

:::{prf:definition} Operating point
:label: def-operating-point

The {term}`operating point` of a motor and a propeller is the rotation speed at which the torque of the motor equals the torque that the propeller needs, at one flight speed, one {term}`throttle setting`, and one pack voltage.
:::

The power coefficient depends on the advance ratio, and the advance ratio depends on the rotation speed that we are looking for. So the equation $Q_m = Q_p$ is solved by trial. {numref}`tbl-trial` does it for the example, the invented survey aircraft, at rest, at full throttle, with 14.8 V at the speed controller. At 9,000 revolutions per minute (rpm) the motor has torque to spare and speeds up. At 10,000 rpm the propeller needs more than the motor gives. The two agree at 9,375 rpm.

:::{table} Torque of the motor and of the propeller of the invented survey aircraft at rest, at full throttle and 14.8 V.
:label: tbl-trial

| Rotation speed (rpm) | Motor torque (N·m) | Propeller torque (N·m) |
| ---: | ---: | ---: |
| 8,000 | 0.870 | 0.333 |
| 9,000 | 0.570 | 0.421 |
| 9,375 | 0.457 | 0.457 |
| 10,000 | 0.270 | 0.520 |

:::

In code this is a few lines: a bisection between zero and the no-load rotation speed. The row of the solution can be checked by hand. The rotation speed is $9{,}375 / 60 = 156.25$ rev/s, or

$$
\omega = \frac{2\pi \times 9{,}375}{60} = 981.7 \text{ rad/s}
$$

The motor then draws

$$
I = \frac{14.8 - 0.01291 \times 981.7}{0.0582} = 36.5 \text{ A}
$$

and gives $Q_m = 0.01291 \times (36.5 - 1.1) = 0.457$ N·m. At rest the propeller has $C_P = 0.0564$ and $C_T = 0.1083$, and with $D^5 = 0.001703 \text{ m}^5$ it needs

$$
Q_p = \frac{0.0564 \times 1.225 \times 156.25^2 \times 0.001703}{2\pi} = 0.457 \text{ N}{\cdot}\text{m}
$$

Everything else follows from this one rotation speed, where $Q_m = Q_p = Q$. With $D^4 = 0.006094 \text{ m}^4$:

$$
T = 0.1083 \times 1.225 \times 156.25^2 \times 0.006094 = 19.7 \text{ N}
$$

$$
P = Q\,\omega = 0.457 \times 981.7 = 449 \text{ W}
\qquad
P_B = V_B\,I = 14.8 \times 36.5 = 540 \text{ W}
$$

The efficiency of the motor and speed controller is $449 / 540 = 0.83$, and the static thrust is $19.7 / 35.26 = 0.56$ of the takeoff weight.

**The same point on the bench.** The bench table of [page 6.2](motor-and-battery.md) has this propeller at rest at the same voltage: 9,290 rpm, 36.9 A, and 1,920 g, which is $1.920 \times 9.81 = 18.8$ N. The model turns 0.9% faster, draws 1.1% less current, and gives 4.8% more thrust. Take these as the size of the error of the numbers of this page. Two things are extended here. The propeller coefficients were measured near 6,000 rpm and are used at 9,375 rpm ([page 6.1](propellers.md)). The motor constants were fitted at full throttle, and the flight points below are at part throttle (page 6.2).

{numref}`fig-operating-point` shows the crossing at rest, and a second one for the cruise.

:::{figure} figures/p63-operating-point.svg
:label: fig-operating-point
:alt: Plot of torque, from 0 to 0.8 newton meters, against rotation speed from 0 to 12,000 rpm. A solid straight line for the motor at full throttle falls steeply and crosses a rising dash-dot curve for the propeller at rest at a filled circle, 9,375 rpm and 0.457 newton meters. A dashed line for the motor at a throttle setting of 0.75 crosses a second rising curve, for the propeller at 24 m/s, at an open diamond, the cruise, 7,497 rpm and 0.199 newton meters. Both points are below a horizontal dashed line at 0.63 newton meters, the torque at the maximum continuous current of 50 A.
:width: 85%

Computed for the invented survey aircraft, with the propeller coefficients of the UIUC Propeller Database (Brandt et al., n.d.). In flight the propeller needs less torque at the same rotation speed, and a lower throttle setting moves the motor line to the left.
:::

## The cost of assuming the rotation speed

A common shortcut takes the rotation speed as the speed constant times the voltage. For the example that is $760 \times 14.8 = 11{,}248$ rpm, and

$$
\frac{11{,}248}{9{,}375} = 1.20
$$

The assumed rotation speed is 20% too high. At rest the advance ratio is zero at any rotation speed, so the thrust goes with the square of the rotation speed and the power with the cube. The assumption gives $1.20^2 = 1.44$ times the static thrust and $1.20^3 = 1.73$ times the shaft power.

With the rotation speed held fixed, a larger propeller seems to need power in proportion to $D^5$, and it drops out of your comparison. A real motor slows down under the larger load, and the larger propeller may be the better choice.

## Thrust and power in flight

The same solution is repeated at every flight speed and throttle setting. {numref}`fig-thrust-map` shows the thrust that results at three throttle settings, with the drag of the aircraft in level flight.

:::{figure} figures/p63-thrust-map.svg
:label: fig-thrust-map
:alt: Plot of thrust and drag in newtons, from 0 to 20, against flight speed from 0 to 40 m/s. Three thrust curves fall with speed: full throttle, solid, from 19.7 N at rest; a throttle setting of 0.75, dashed, from 12 N; and a throttle setting of 0.5, dotted, from 6 N. A dash-dot drag curve starts at the stall speed of 12 m/s, has its lowest value near 15 m/s, and rises. It crosses the dashed curve at an open diamond, the cruise at 24 m/s, and the solid curve at a filled triangle, the maximum level speed of 31.8 m/s.
:width: 85%

Computed for the invented survey aircraft with 14.8 V at the speed controller, with the trimmed polar of page 5.4 at the forward center of gravity. Level flight is possible where a thrust curve is above the drag curve. The two part-throttle curves end at the last measured advance ratio of the propeller data.
:::

In flight we know the thrust that is needed and look for the throttle setting that gives it. Take the cruise at 24 m/s. The dynamic pressure is $\tfrac{1}{2} \times 1.225 \times 24^2 = 352.8$ Pa and the lift coefficient is

$$
C_L = \frac{35.26}{352.8 \times 0.314} = 0.318
$$

The {term}`trimmed polar` of [page 5.4](../chapter-5/trim.md) gives $C_D = 0.0424$ at this lift coefficient, so the drag is

$$
352.8 \times 0.314 \times 0.0424 = 4.70 \text{ N}
$$

The operating point that gives 4.70 N at 24 m/s is at a throttle setting of 0.75 and 7,497 rpm. Its shaft power is 156.2 W and its battery power is 183.3 W. Its advance ratio and its two efficiencies are

$$
J = \frac{24}{\frac{7{,}497}{60} \times 0.2794} = 0.69
\qquad
\eta_p = \frac{4.70 \times 24}{156.2} = 0.72
\qquad
\eta_m = \frac{156.2}{183.3} = 0.85
$$

{numref}`tbl-flight-points` has the four airborne segments of the mission of [Chapter 3](../chapter-3/mission-energy.md), and {numref}`tbl-flight-powers` has their powers and currents. The climb is at the liftoff speed on a path of 6°, and the turns are at a load factor of 1.194.

:::{table} Operating points of the invented survey aircraft in the airborne segments of its mission, with 14.8 V at the speed controller.
:label: tbl-flight-points

| Segment | Flight speed (m/s) | Thrust (N) | Throttle setting | Rotation speed (rpm) | Advance ratio |
| --- | ---: | ---: | ---: | ---: | ---: |
| Climb | 14.4 | 6.72 | 0.65 | 6,362 | 0.49 |
| Turns | 16 | 3.64 | 0.55 | 5,555 | 0.62 |
| Survey lines | 16 | 3.10 | 0.53 | 5,371 | 0.64 |
| Cruise | 24 | 4.70 | 0.75 | 7,497 | 0.69 |

:::

:::{table} Powers, currents, and efficiencies at the operating points of {numref}`tbl-flight-points`.
:label: tbl-flight-powers

| Segment | Shaft power (W) | Motor current (A) | Battery power (W) | Battery current (A) | Propeller efficiency | Efficiency of the motor and speed controller |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Climb | 138.7 | 17.2 | 165.4 | 11.2 | 0.70 | 0.84 |
| Turns | 79.0 | 11.6 | 95.1 | 6.4 | 0.74 | 0.83 |
| Survey lines | 67.4 | 10.4 | 81.6 | 5.5 | 0.74 | 0.83 |
| Cruise | 156.2 | 16.5 | 183.3 | 12.4 | 0.72 | 0.85 |

:::

The table has two currents. The motor current is the current in the windings, and it sets the heating of the motor and the size of the wires between the speed controller and the motor. The battery current is the battery power divided by the pack voltage, for the cruise $183.3 / 14.8 = 12.4$ A. It sets the size of the wires from the pack and it is the current that uses up the capacity. At full throttle the two are equal.

Two more results come from the figure. The full-throttle curve meets the drag curve at 31.8 m/s, the maximum level speed with 14.8 V at the speed controller. On a full pack, with the pack resistance of page 6.2, the maximum level speed is 34.1 m/s, and on a pack that has come down to its nominal voltage it is 30.4 m/s. Use the value on a full pack wherever a later chapter needs the highest speed the aircraft can reach in level flight, for example for the loads. Both speeds are at rotation speeds far above the runs of the propeller data, so they extend the data.

At the cruise speed, full throttle would give 13.2 N and take 436 W at the shaft. The cruise uses $156.2 / 436 = 0.36$ of that power. [Chapter 2](../chapter-2/five-constraints.md) took a fraction $\Phi$ of 0.75. In the constraint diagram $\Phi$ acts as a limit: the largest share of the full-throttle power that the cruise may use. The share in use is a result, and this page is the first to compute it. At the design point the cruise line of Chapter 2 itself needed a share of 0.27, because another constraint set the power. The throttle setting of the cruise row is also 0.75, by coincidence. The two are different quantities: $\Phi$ is a share of the power, and $\delta_t$ is a share of the pack voltage.

## The takeoff

[Page 6.2](motor-and-battery.md) estimated that the takeoff needs a mean thrust of 15.43 N. We can now do better, because we have the thrust at every speed of the ground roll. The equation of motion along the runway is the one of Chapter 2:

$$
\frac{W_0}{g}\,\frac{dV}{dt} = T(V) - D - \mu\left(W_0 - L\right)
$$

In this equation $D$ is the drag, not the diameter. Step it forward in time from rest to the liftoff speed, with the thrust of the operating point at each speed, and add up the distance ({numref}`fig-ground-roll`).

:::{figure} figures/p63-ground-roll.svg
:label: fig-ground-roll
:alt: Plot of force in newtons, from 0 to 20, against speed along the runway from 0 to 16 m/s. A solid curve for the thrust at full throttle starts at 19.7 N and falls to 17.5 N at the liftoff speed of 14.4 m/s, with a mean of 18.8 N. A dash-dot curve for the drag and the rolling friction rises from 2.8 N to 3.2 N. The area between them is shaded and labeled net force that accelerates the aircraft. A thin horizontal line at 15.43 N, the mean thrust that the first estimate of page 6.2 needs, lies below the thrust curve everywhere.
:width: 85%

Computed for the invented survey aircraft with 14.8 V at the speed controller. The thrust stays above the mean thrust of the first estimate over the whole ground roll.
:::

With 14.8 V at the speed controller the aircraft reaches 14.4 m/s after 23.6 m, in 3.2 s. The requirement of the example is 30 m. The mean thrust over the distance is 18.8 N, above the 15.43 N of the first estimate, and the thrust at liftoff is still 17.5 N.

That ground roll belongs to one state of the pack. [Page 6.2](motor-and-battery.md) showed that 14.8 V at the speed controller, at the 36.5 A of this takeoff, is a pack at 15.82 V with no load, early in its discharge. The voltage of a real pack is not constant either: it falls as the current rises. We step the ground roll again with the pack resistance of page 6.2, for a full pack and for a pack that has come down to its nominal voltage of 14.8 V with no load ({numref}`fig-takeoff-distance`). The full pack lifts off after 20.8 m, and the pack at its nominal voltage after 27.4 m.

:::{figure} figures/p63-takeoff-distance.svg
:label: fig-takeoff-distance
:alt: Plot of speed along the runway, from 0 to 20 m/s, against distance along the runway from 0 to 32 m. Three curves rise from rest, steeply at first, to a horizontal dashed line at the liftoff speed of 14.4 m/s. They reach it at 20.8 m for a full pack at 16.8 V with no load, at 23.6 m with 14.8 V held at the speed controller, and at 27.4 m for a pack at its nominal voltage of 14.8 V with no load. A vertical dashed line marks the takeoff distance of the requirement, 30 m, to the right of all three.
:width: 85%

Computed for the invented survey aircraft at full throttle. The state of the pack moves the ground roll by 6.6 m, and the pack at its nominal voltage leaves 2.6 m of the 30 m.
:::

The requirement is met in all three cases, but the room is small: 2.6 m with a pack at its nominal voltage. A pack that is lower still, a soft field, or a heavier aircraft would use it up. State the pack voltage with every ground roll that you report, and judge the takeoff with the pack at its nominal voltage.

The ground roll is also sensitive to the weight. Run it again after every change of mass.

## The checks

[Page 6.2](motor-and-battery.md) checked the rotation speed of the propeller from the specification sheets. The other limits of the parts need the operating point. Make these checks at full throttle on a full pack, because that is where the current is highest. The pack of the example then gives 15.7 V at the speed controller. This is a little above the value of page 6.2, which used the current of the first estimate. The worst point of the flight speed range has a current of 40.7 A and a battery power of 638 W. {numref}`tbl-checks` compares them with the limits of the parts, and adds the ground roll of the section above.

:::{table} Checks of the invented survey aircraft at full throttle, each with the state of the pack it is made for.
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

The first row is the check of page 6.2. The speed controller row is $1.2 \times 40.7 = 48.8$ A, and the discharge rate is $40.7 / 3.3 = 12.3$ per hour. The limit of the propeller is the suggested value of its maker (APC Propellers, n.d.). {numref}`fig-checks` shows the six rows as shares of their limits.

:::{figure} figures/p63-checks.svg
:label: fig-checks
:alt: Horizontal bar chart of six checks, each as a share of its limit, on an axis that ends at the limit, 100%. On a full pack at 16.8 V: rotation speed with no load, 94%; motor current, 81%; electrical power, 85%; speed controller current times 1.2, 81%; pack discharge rate, 41%. On a nominal pack at 14.8 V: ground roll, 91%. Beside each bar are the value and the limit of the table above.
:width: 85%

Computed for the invented survey aircraft, row for row with {numref}`tbl-checks`. The rotation speed of the propeller and the ground roll are the closest to their limits, and the pack has the most room.
:::

The rotation speed with no load is a screen on the safe side. With the propeller on, the rotation speed on a full pack is highest at the maximum level speed, 10,500 rpm, far inside the limit. A candidate that is over the limit with no load is checked next at this loaded rotation speed before it is removed. In a dive the propeller unloads and the rotation speed moves toward the no-load value, so a candidate that depends on the load to stay inside the limit also needs a limit on its dive speed.

Look for the worst point over the whole range of flight speeds. It is not always at rest. With 14.8 V at the speed controller the current of the example is 36.5 A at rest and 37.0 A at 14 m/s, because the power coefficient of this propeller rises a little before it falls. A limit on the electrical power of the propulsion system, when a customer sets one, is checked in the same way: at the battery, at the same worst point, on a full pack.

Present your candidates as {numref}`tbl-checks` does: one row for each check, with the state of the pack, the value, the limit, and the candidates that the check removes.

## Assumed and computed efficiencies

Chapters 2 and 3 used a propeller efficiency for each segment and one efficiency of 0.80 for the motor and speed controller. The operating points give both. They are compared in two sets, because the two earlier chapters use an efficiency in two different ways.

**At the thrust required, for the energy of Chapter 3.** The battery is drained at the throttle setting that each segment is flown at. {numref}`tbl-efficiencies` has the efficiencies at those operating points. The last two columns are from the battery to the thrust power, the thrust times the flight speed over the battery power. For the cruise that is $4.70 \times 24 / 183.3 = 0.62$. For the takeoff, the propeller efficiency is the one that Chapter 2 defines: the mean thrust, times the liftoff speed, divided by the shaft power, $18.8 \times 14.4 / 449 = 0.60$.

:::{table} Efficiencies of the invented survey aircraft at the thrust required in each segment: assumed in Chapter 3, and computed at the operating points.
:label: tbl-efficiencies

| Segment | Propeller, assumed | Propeller, computed | Motor and speed controller, assumed | Motor and speed controller, computed | Battery to thrust power, assumed | Battery to thrust power, computed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Takeoff | 0.50 | 0.60 | 0.80 | 0.83 | 0.40 | 0.50 |
| Climb | 0.50 | 0.70 | 0.80 | 0.84 | 0.40 | 0.59 |
| Turns | 0.55 | 0.74 | 0.80 | 0.83 | 0.44 | 0.61 |
| Survey lines | 0.60 | 0.74 | 0.80 | 0.83 | 0.48 | 0.61 |
| Cruise | 0.72 | 0.72 | 0.80 | 0.85 | 0.58 | 0.62 |

:::

**At full throttle, for the constraint diagram of Chapter 2.** Each constraint of Chapter 2 sets the power that the system must be able to give, so its efficiency is the one at full throttle at the speed of that constraint. {numref}`tbl-efficiencies-full` has the full-throttle operating points. At 14.4 m/s the propeller efficiency at full throttle is $17.46 \times 14.4 / 453.9 = 0.55$, where the climb of {numref}`tbl-efficiencies`, at a throttle setting of 0.65, has 0.70. A propeller at full throttle and low flight speed works at a low advance ratio, far from its best point.

:::{table} Propeller efficiency of the invented survey aircraft at full throttle at the speed of each constraint: assumed in Chapter 2, and computed.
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

Computed for the invented survey aircraft, from {numref}`tbl-efficiencies` and {numref}`tbl-efficiencies-full`. The energy gains more than the constraint diagram: the climb is 0.19 above its assumed value at the thrust required, and 0.05 above it at full throttle.
:::

Take each set back to its own chapter. The second set goes into the constraint diagram, and the first into the energy of each segment. A team that puts the 0.70 of the climb segment into the climb constraint draws a design point with too little power.

In this example every computed value is at or above the assumed one. Do not expect that. The first estimates were careful, and the propeller suits the mission: the turns, the survey lines, and the cruise all fall near the peak of its efficiency curve. A propeller with too little pitch for the cruise would show the opposite.

The design point of [page 6.2](motor-and-battery.md) gave 487 W at the shaft, and this system gives 449 W at rest. The 487 W include the margin of 1.1 that Chapter 2 put on the design point. The takeoff alone, with the mean thrust of the first estimate and the assumed propeller efficiency of 0.50, needs

$$
\frac{15.43 \times 14.4}{0.50} = 444 \text{ W}
$$

So the 449 W of this system would meet the 30 m even at an efficiency of 0.50. The room to spare in the ground roll comes from the computed 0.60.

Report the assumed and the computed values together.

## Back to the weight estimate

The battery of Chapter 3 was sized with the assumed efficiencies and the assumed polar. We can now add up the energy of the mission from the battery power of each segment and the time it takes. {numref}`tbl-energy-check` keeps the times of Chapter 3.

:::{table} Energy of the mission of the invented survey aircraft: with the battery power of this page, and as estimated in Chapter 3.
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

The warm-up row has the battery power at rest. The takeoff row has 548 W, the highest battery power at full throttle with 14.8 V at the speed controller, which is at 14 m/s. The six segments add up to $6.26 + 0.64 + 3.05 + 6.36 + 10.63 + 1.87 = 28.81$ Wh at the speed controller.

The pack also heats itself. Its resistance of 0.028 Ω carries the battery current, and the loss is the square of that current times the resistance. Summed over the six segments it is 0.82 Wh, 2.8% of the energy at the speed controller. The energy that leaves the cells is $28.81 + 0.82 = 29.63$ Wh.

Two things changed since Chapter 3: the efficiencies of this page, which lower the energy, and the trimmed polar of Chapter 5, which raises it in the cruise. With the two capacity factors of Chapter 3, the pack has to store

$$
\frac{29.63}{0.80 \times 0.95} = 39.0 \text{ Wh}
$$

That is $39.0 / 14.8 = 2.64$ Ah, or $39.0 / 150 = 0.260$ kg. The pack that we chose stores 48.84 Wh and has a mass of 0.326 kg.

Compare like with like when you state an {term}`energy margin`. Chapter 3 sized its pack at 1.32 times the energy of the mission, and that ratio is the two capacity factors alone, $1 / (0.80 \times 0.95) = 1.32$. The pack that we chose is larger than the one of Chapter 3. Against the mission energy of Chapter 3 its margin is $48.84 / 34.93 = 1.40$, and against the energy of this page it is $48.84 / 29.63 = 1.65$. Its usable energy, after the two capacity factors, is $0.80 \times 0.95 \times 48.84 = 37.12$ Wh, which is $37.12 / 29.63 = 1.25$ times the mission.

The team now has a choice. A smaller pack makes the aircraft lighter, and a lighter aircraft needs less power. The larger pack keeps a reserve for wind and for a second approach. Most of the energy is used at part throttle, where the motor model has not been tested (page 6.2). Run the motor on the bench at part throttle before you make the pack smaller. In both cases the weight estimate is run again, now with the real masses of the motor, the speed controller, the propeller, and the pack.

Expect the weight to go up, because more weight needs more thrust and more thrust needs a heavier motor and pack, as the growth factor of [page 3.3](../chapter-3/takeoff-weight.md) shows.

## The installation

On the bench and in the wind tunnel the propeller is alone. On the aircraft three more things matter.

**The thrust line.** The {term}`thrust line` is the line along which the thrust acts, the axis of the propeller shaft. When it passes through the center of gravity, a change of the throttle setting gives no pitching moment. When it is offset by a distance $z_T$, every change of the throttle setting changes the trim ({numref}`fig-thrust-line`).

:::{figure} figures/p63-thrust-line.svg
:label: fig-thrust-line
:alt: Side view of a small aircraft with the nose to the left. A dashed line, the thrust line, runs along the propeller shaft from the nose to beyond the tail, and a thick arrow at the propeller points forward, labeled thrust T. The center of gravity is marked a short distance below the line, and a dimension aft of the tail, with its arrows outside, marks that distance as z T. A curved arrow above the fuselage shows the nose-down moment, T times z T.
:width: 70%

Schematic, not to scale. A thrust line above the center of gravity gives a nose-down moment that grows with the throttle setting.
:::

Suppose the thrust line of the example is 0.04 m above the center of gravity. At liftoff, with 17.5 N of thrust and a dynamic pressure of $\tfrac{1}{2} \times 1.225 \times 14.4^2 = 127.0$ Pa, the moment is $17.5 \times 0.04 = 0.70$ N·m, nose down. Chapter 5 counts a pitching moment as positive nose up, so the coefficient is negative. With the wing area and the mean aerodynamic chord of Chapter 5,

$$
C_{M,T} = -\frac{17.5 \times 0.04}{127.0 \times 0.314 \times 0.224} = -0.078
$$

This term is large. [Page 5.3](../chapter-5/static-stability.md) took a nose-up moment coefficient of 0.10 for everything that the rotation at takeoff needs beyond the terms it wrote out, and the thrust line was one item in it. Add this term to the trim of [page 5.4](../chapter-5/trim.md). Decide where the thrust line is, write the offset down, and carry the moment into the stability work.

**The airframe behind the propeller.** On the bench the air behind the propeller is free. On the aircraft a fuselage stands in it. The fuselage of the example is 0.12 m in diameter behind a propeller disk of 0.2794 m, the circle that the blade tips sweep, so it covers

$$
\left(\frac{0.12}{0.2794}\right)^2 = 0.184
$$

of the disk area, 18% ({numref}`fig-installation`). As a rule of thumb, the loss of thrust grows with this share and with the bluntness of the body. The inner part of a blade gives little thrust, so the share of the area overstates the loss. We have no measured value for it, and it is hard to predict at this stage. Keep the body behind the disk small and smooth, and treat the thrust of the bench as an upper limit. Only a static thrust test of your own installation gives this number.

**Ground clearance.** The landing gear often limits the diameter before anything else does. The nose gear of [page 5.2](../chapter-5/drag-buildup.md) is a strut of 0.13 m on a wheel of 0.07 m. Take the strut from the axle of the wheel to the lower surface of the fuselage, and the shaft on the axis of the fuselage. The shaft is then

$$
0.13 + \frac{0.07}{2} + \frac{0.12}{2} = 0.225 \text{ m}
$$

above the ground. The blade tips reach $0.2794 / 2 = 0.1397$ m below the shaft, so the tip clearance is $0.225 - 0.1397 = 0.085$ m, or 85 mm. Check the clearance with the aircraft at the most nose-down attitude that the gear allows, and against the surface it flies from: grass takes away part of it.

:::{figure} figures/p63-installation.svg
:label: fig-installation
:alt: Front view of the nose, to scale. A dashed circle 0.2794 m in diameter, the propeller disk, has its center 0.225 m above the ground. Inside it a shaded circle 0.12 m in diameter, the fuselage section, covers 18% of the disk area. A thin nose strut goes from the fuselage down to the nose wheel on the ground. A dimension marks the tip clearance between the ground and the lowest point of the disk, 85 mm.
:width: 75%

Computed for the invented survey aircraft, with the nose gear of page 5.2 and the shaft on the axis of the fuselage. The fuselage covers 18% of the propeller disk, and the blade tips pass 85 mm above the ground.
:::

:::{admonition} Your RFP
:class: rfp

Assignment A6 uses the methods of this page.

- At what rotation speed does your system run at rest with full throttle? How far is that from the speed constant times the pack voltage?
- The RFP limits the electrical power of the propulsion system. At what flight speed and pack voltage is your battery power highest, and how much room is left?
- Does your ground roll, computed with your own thrust curve, fit within the takeoff distance of the RFP? For which state of the pack? How does the RFP define the end of the takeoff?
- Which of your assumed efficiencies changed the most? Which earlier steps do you run again?
- Where is your thrust line relative to your center of gravity, what is behind your propeller disk, and how far are the blade tips from the landing surface of the RFP?
:::

:::{important} Summary
- The motor and the propeller run where their torques are equal. Solve for that rotation speed at each flight speed and throttle setting, and do not replace it by the speed constant times the voltage.
- Check the currents and the power at the worst point of the flight speed range on a full pack. Check the takeoff by stepping the ground roll with the computed thrust, and state the pack voltage it is computed for.
- Compare the computed efficiencies with the assumed values in two sets, at full throttle for the constraint diagram and at the thrust required for the energy. Add up the energy again, and repeat the weight estimate with the real masses.
:::

:::{exercise} For discussion
:label: ex-matching

1. Two propellers have the same diameter. One has a pitch of 7 inches and the other 12 inches. On the same motor and pack, which draws more current at rest? Which gives the higher maximum level speed? Explain with the two torque curves.
2. Your ground roll was computed for pavement, and the field is grass. Which term of the equation of motion changes the most?
3. A candidate system is above the continuous current of its motor at low flight speed and inside every other limit. Is it acceptable? What would you change first?
4. Your static thrust test gives 8% less thrust than your model. Give one reason in the model and one in the installation, and say how you would tell them apart.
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

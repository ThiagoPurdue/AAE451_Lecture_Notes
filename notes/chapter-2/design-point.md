---
title: "2.3 The design point"
short_title: 2.3 Design point
---

We work one constraint diagram with the equations of [page 2.2](five-constraints.md). The example is the invented survey aircraft of Chapter 1.

:::{note} What to take from this page
- The stall limit is computed first, because the other constraints are evaluated at it.
- A diagram can have more than one corner. The team chooses between them and gives the reason.
- A margin moves the design point inside the design space, toward more wing and more power.
- The design point depends on the assumptions. Change them one at a time to see which ones matter.
:::

## The example

The survey aircraft has to take off from dry, short grass within 30 m. Its mass estimate is 3.8 kg. The other requirements in {numref}`tbl-ex-requirements` and every assumption in {numref}`tbl-ex-assumptions` are invented for this page. They are not values for your aircraft. The last column of {numref}`tbl-ex-assumptions` says where a team gets each number.

:::{table} Performance requirements of the invented survey aircraft.
:label: tbl-ex-requirements

| Requirement | Symbol | Value |
| --- | --- | ---: |
| Stall speed, at most | $V_s$ | 12 m/s |
| Cruise speed | $V_\text{cr}$ | 24 m/s |
| Climb angle after takeoff, at least | $\gamma$ | 6° |
| Radius of the turn between two survey lines, at most | $R$ | 40 m |
| Takeoff ground roll, at most | $S_\text{TO}$ | 30 m |

:::

:::{table} Assumptions of the example. Every value is invented.
:label: tbl-ex-assumptions

| Assumption | Symbol | Value | Where a team gets it |
| --- | --- | ---: | --- |
| Air density | $\rho$ | 1.225 kg/m³ | Altitude and temperature of the flying site |
| Acceleration of gravity | $g$ | 9.81 m/s² | Constant |
| Maximum lift coefficient of the aircraft | $C_{L_\text{max}}$ | 1.4 | Airfoil data, reduced for the whole aircraft |
| Aspect ratio | AR | 6.5 | Choice of the team |
| Oswald efficiency factor | $e$ | 0.78 | Estimate from the wing planform |
| Zero-lift drag coefficient, landing gear included | $C_{D_0}$ | 0.032 | Aircraft of the same class, then a drag buildup |
| Fraction of the full-throttle power used in cruise | $\Phi$ | 0.75 | Choice of the team |
| Speed in the turn | $V$ | 16 m/s | Choice of the team |
| Rolling friction coefficient on dry, short grass | $\mu$ | 0.08 | Published values for the surface |
| Liftoff speed over stall speed | $V_\text{TO}/V_s$ | 1.2 | Choice of the team |
| Lift coefficient during the ground roll | $C_{L_G}$ | 0.5 | Wing incidence and attitude on the ground |
| Propeller efficiency at the liftoff speed, for the ground roll and the climb | $\eta_p$ | 0.50 | Propeller data at that speed |
| Propeller efficiency in the turn | $\eta_p$ | 0.55 | Propeller data at that speed |
| Propeller efficiency in cruise | $\eta_p$ | 0.72 | Propeller data at that speed |
| Efficiency of the motor and the speed controller together | none | 0.80 | Motor and speed controller data |
| Margin on the design point | none | 1.1 | Choice of the team |

:::

With these propeller efficiencies the thrust $\eta_p P / V$ falls as the speed rises, as it does for a fixed-pitch propeller. Make the same check on your values.

## The five constraints

**Stall speed.** The stall limit comes first:

$$
\begin{aligned}
\frac{W}{S} &= 0.5 \times 1.225 \times {12}^{2} \times 1.4 \\
&= 123.5\ \text{N/m}^2
\end{aligned}
$$

To compare the four power constraints, we compute each one at this wing loading.

**Drag polar.** The induced drag factor is used several times:

$$
k = \frac{1}{\pi \times 6.5 \times 0.78} = 0.06278
$$

**Cruise speed.** The bracket of the cruise constraint is a constant:

$$
\frac{0.72 \times 0.75}{0.5 \times 1.1 \times 0.032 \times 1.225 \times {24}^{3}} = 0.001812
$$

At the stall limit, $W/P = 0.001812 \times 123.5 = 0.224$ N/W.

**Climb.** The speed for the best lift-to-drag ratio at the stall limit is

$$
V_{(L/D)_\text{max}} = \sqrt{\frac{2 \times 123.5}{1.225}\sqrt{\frac{0.06278}{0.032}}} = 16.81\ \text{m/s}
$$

The speed for minimum power is $0.76 \times 16.81 = 12.78$ m/s, which is $12.78 - 12 = 0.78$ m/s above the stall speed. The liftoff speed is $V_\text{TO} = 1.2 \times 12 = 14.4$ m/s. The minimum-power speed is below it, so we climb at the liftoff speed and use [the general climb constraint of page 2.2](#eq-climb-general). At the stall limit, the lift coefficient at that speed is

$$
C_{L_R} = \frac{1.4}{{1.2}^{2}} = 0.9722
$$

The lift-to-drag ratio and the constraint are

$$
\frac{L}{D} = \frac{0.9722}{0.032 + 0.06278 \times {0.9722}^{2}} = 10.64
$$

$$
\begin{aligned}
\frac{W}{P} &= \frac{0.50}{14.4 \times \left[1/10.64 + \sin {6}^\circ\right]} \\
&= 0.175\ \text{N/W}
\end{aligned}
$$

**Sustained turn.** The dynamic pressure in the turn is $q = 0.5 \times 1.225 \times {16}^{2} = 156.8$ Pa. The load factor follows from the radius and the speed:

$$
n = \sqrt{1 + \left(\frac{{16}^{2}}{40 \times 9.81}\right)^{2}} = 1.194
$$

That is a bank angle of 33°. The constraint at the stall limit is

$$
\begin{aligned}
\frac{W}{P} &= \frac{0.55}{156.8 \times 16 \times \left[0.032/123.5 + 0.06278 \times (1.194/156.8)^{2} \times 123.5\right]} \\
&= 0.309\ \text{N/W}
\end{aligned}
$$

The curve has its maximum at $W/S = 93.8$ N/m².

**Takeoff.** The liftoff speed and $C_{L_R}$ are those of the climb. The other coefficient is

$$
C_{D_G} = 0.032 + 0.06278 \times {0.5}^{2} - 0.08 \times 0.5 = 0.007695
$$

The exponent is

$$
\frac{1.225 \times 9.81 \times 0.007695 \times 30}{123.5} = 0.02246
$$

and $1 - \exp(-0.02246) = 0.02221$. The thrust-to-weight ratio and the constraint are

$$
\frac{T}{W} = 0.08 + \frac{0.007695 / 0.9722}{0.02221} = 0.4364
$$

$$
\frac{W}{P} = \frac{0.50}{14.4 \times 0.4364} = 0.0796\ \text{N/W}
$$

Check with the simple form:

$$
0.08 + \frac{{14.4}^{2}}{2 \times 9.81 \times 30} = 0.4323
$$

The form with 0.6 in the exponent ([page 2.2](five-constraints.md)) gives 0.0517 N/W here, which is 54% more power.

## The diagram

{numref}`fig-constraint-diagram` shows the five constraints over the whole range of wing loading.

:::{figure} figures/p23-constraint-diagram.svg
:label: fig-constraint-diagram
:alt: Constraint diagram of the example: power loading from 0 to 0.40 newtons per watt against wing loading from 0 to 160 newtons per square meter. The stall limit, 12 meters per second, is a solid vertical line at 123.5 with hash marks on its right. The cruise line, 24 meters per second, is dashed and rises from the origin through 0.224 at the stall limit. The climb line, 6 degrees, is horizontal at 0.175. The sustained turn curve, 40 meter radius, peaks at 0.32 near a wing loading of 94. The takeoff curve, 30 meters, is dotted and falls from the top of the plot through 0.0796 at the stall limit. Hash marks are above each of these four. The shaded design space lies below the cruise line at low wing loading and below the takeoff curve at higher wing loading, and ends at the stall limit. An open circle, A, marks where the cruise line meets the takeoff curve. A dot, B, marks where the takeoff curve meets the stall limit.
:width: 85%

Computed for the invented survey aircraft. The cruise line bounds the design space at low wing loading and the takeoff curve bounds it at high wing loading.
:::

Read it in this order:

1. Find the side of each line that has no hash marks. The design space is where all five of those sides overlap.
2. Find which constraints form its edge. Here they are the cruise, the takeoff, and the stall speed. The climb and the turn lie above the edge everywhere, so this aircraft meets them with power to spare.
3. Find the corners of the edge. This diagram has two, A and B.

## Two corners

{numref}`fig-design-point` shows the corners, and {numref}`tbl-corners` gives the aircraft that each one stands for. The weight is $W = 3.8 \times 9.81 = 37.28$ N.

:::{figure} figures/p23-design-point.svg
:label: fig-design-point
:alt: Enlarged part of the constraint diagram, wing loading from 60 to 150 newtons per square meter and power loading from 0.03 to 0.19 newtons per watt. Point A, an open circle at a wing loading of 78.3 and a power loading of 0.142, is where the cruise line meets the takeoff curve. Point B, a dot at 123.5 and 0.0796, is where the takeoff curve meets the stall limit. An arrow labeled divided by 1.1 points from B to point C, a diamond at 112.3 and 0.0724, inside the shaded design space. The climb line is horizontal near the top of the plot, above all three points.
:width: 85%

Computed for the invented survey aircraft, with the hash marks left out. Corner A has the smallest motor and corner B the smallest wing. Point C is corner B with both coordinates divided by 1.1.
:::

:::{table} The two corners and the design point of the example, for a weight of 37.28 N.
:label: tbl-corners

| Point | Wing loading, $W/S$ (N/m²) | Power loading, $W/P$ (N/W) | Wing area, $S$ (m²) | Shaft power, $P$ (W) |
| --- | ---: | ---: | ---: | ---: |
| A: cruise meets takeoff | 78.3 | 0.142 | 0.476 | 263 |
| B: takeoff meets the stall limit | 123.5 | 0.0796 | 0.302 | 468 |
| C: B with a margin | 112.3 | 0.0724 | 0.332 | 515 |

:::

Corner A needs 44% less power than corner B, and 58% more wing. A is further up and B is further right, so the team has to choose. A large wing adds weight and drag, takes more room in transport, and is disturbed more by gusts. A large motor is heavier, and it needs a speed controller and a battery that can deliver its current. For this example we take corner B, the smaller wing, and accept the larger motor.

Chapter 4 estimates the weight, and the comparison can be repeated then with a weight for each option.

## The margin

A design point on a constraint line has nothing to spare. If the aircraft comes out heavier than estimated, or the propeller less efficient, the requirement is missed. So we move the point inside the design space. Here both coordinates of corner B are divided by a margin of 1.1:

$$
\frac{W}{S} = \frac{123.5}{1.1} = 112.3\ \text{N/m}^2
\qquad
\frac{W}{P} = \frac{0.0796}{1.1} = 0.0724\ \text{N/W}
$$

This is point C. If the aircraft comes out 10% heavier with the same wing and the same motor, both ratios rise by 10% and the point is back at corner B.

A point on the cruise line stays on it when both coordinates are divided by the same number. At corner A the margin would go on the power loading alone.

At point C the wing area is $37.28 / 112.3 = 0.332$ m² and the shaft power is $37.28 / 0.0724 = 515$ W. With an efficiency of 0.80 for the motor and the speed controller together, the battery has to deliver $515 / 0.80 = 644$ W of electrical power at full throttle.

The value of the margin is a choice of the team. State it and give the reason.

## Three checks

The plot does not show whether the assumptions inside the constraints hold. Check them at corner B. Its wing loading is the highest, which is the most severe case for the turn and for the cruise.

**Climb speed.** We made this check before computing the climb. The speed for minimum power is below the liftoff speed, so the climb is flown at the liftoff speed.

**Load factor in the turn.** The wing can reach $n = 156.8 \times 1.4 / 123.5 = 1.78$ at the turn speed. The turn needs 1.194, so it can be flown.

**Induced drag in cruise.** The cruise constraint assumed that the induced drag is 0.1 of the parasite drag. With $q = 0.5 \times 1.225 \times {24}^{2} = 352.8$ Pa at the cruise speed:

$$
C_L = \frac{123.5}{352.8} = 0.350
\qquad
k\,C_L^2 = 0.06278 \times {0.350}^{2} = 0.00769
$$

The ratio is $0.00769 / 0.032 = 0.24$, where the constraint assumed 0.1. With the full drag polar the cruise constraint at the stall limit is 0.198 N/W where the assumption gave 0.224 N/W. The assumption allows a smaller motor than the cruise needs. Here the takeoff sets the power at corner B, so the design point does not move. At the lower wing loading of corner A the lift coefficient is lower, and the ratio is close to 0.1.

## When an assumption changes

{numref}`tbl-sensitivity` repeats the calculation of corner B seven times, each time with one input changed. The takeoff sets the power in every row.

:::{table} Corner B of the example when one input changes, for the same weight of 37.28 N.
:label: tbl-sensitivity

| Change | Wing loading, $W/S$ (N/m²) | Power loading, $W/P$ (N/W) | Wing area, $S$ (m²) | Shaft power, $P$ (W) |
| --- | ---: | ---: | ---: | ---: |
| None | 123.5 | 0.0796 | 0.302 | 468 |
| $C_{L_\text{max}}$ of 1.2 | 105.8 | 0.0795 | 0.352 | 469 |
| $V_\text{TO}/V_s$ of 1.1 | 123.5 | 0.0998 | 0.302 | 373 |
| $V_\text{TO}/V_s$ of 1.3 | 123.5 | 0.0643 | 0.302 | 579 |
| $\eta_p$ of 0.40 at the liftoff speed | 123.5 | 0.0637 | 0.302 | 586 |
| $\mu$ of 0.12 | 123.5 | 0.0745 | 0.302 | 500 |
| $C_{D_0}$ of 0.040 | 123.5 | 0.0788 | 0.302 | 473 |
| $S_\text{TO}$ of 20 m | 123.5 | 0.0567 | 0.302 | 658 |

:::

Of these inputs, the liftoff speed, the propeller efficiency at that speed, and the takeoff distance change the power the most. A lower maximum lift coefficient costs wing area and almost no power. The zero-lift drag coefficient changes the power little at corner B, and more at corner A on the cruise line.

For your aircraft, find the two or three assumptions that move your design point the most, and measure or estimate those first.

:::{admonition} Your RFP
:class: rfp

Assignment A2 asks for the constraint diagram of your aircraft, with the design space marked and a design point that you justify. The brief lists what the diagram has to show.

- Which constraints form the edge of your design space? Which ones never reach it?
- Does your diagram have more than one corner? What decides between them for your mission?
- What margin do you apply, to which coordinate, and why that value?
- Which assumption, changed by a realistic amount, moves your design point the most?
- Does your design point pass the three checks of this page?
:::

:::{important} Summary
- Compute the stall limit first, then each power constraint, and find which ones form the edge of the design space.
- Choose a corner, give the reason, and apply a stated margin.
- Check the climb speed, the load factor, and the induced drag in cruise, and vary the assumptions that the design point depends on.
:::

:::{exercise} For discussion
:label: ex-design-point

1. In the example, the cruise speed requirement is raised. Which corner moves, and in which direction?
2. A team applies its margin to the power loading only. What does it protect against, and what does it leave unprotected?
3. The mass estimate of the example rises by 10% after the diagram is drawn. Which numbers of {numref}`tbl-corners` change, and which stay the same?
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-2.html
:label: quiz-chapter-2
:width: 100%
:enumerated: false

Quiz on Chapter 2: eight questions, one at a time, with the explanation after each answer. It is not graded and nothing is recorded.
:::

## References

- Gudmundsson, S. (2014). *General Aviation Aircraft Design: Applied Methods and Procedures*. Butterworth-Heinemann. Chapter 3.
- Sadraey, M. H. (2013). *Aircraft Design: A Systems Engineering Approach*. Wiley. Chapter 4.

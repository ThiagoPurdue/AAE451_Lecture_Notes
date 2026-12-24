---
title: "2.3 The design point"
short_title: 2.3 Design point
---

This page constructs a complete constraint diagram using the equations from [page 2.2](five-constraints.md), applied to the [example survey aircraft](../chapter-1/needs-and-conops.md#example-aircraft) introduced in Chapter 1.

:::{note} Key takeaways
- Compute the stall limit first, because the other constraints are evaluated at that wing loading.
- A constraint diagram may have multiple corners; the team must weigh the trade-off between them and justify its selection.
- Applying a design margin shifts the design point inward into the design space, adding wing area and installed power.
- Because the design point depends on assumed parameters, vary them one at a time to identify the strongest sensitivities.
:::

## The example

The survey aircraft must take off from dry, short grass within 30 m, with an initial mass estimate of 3.8 kg. The performance requirements in {numref}`tbl-ex-requirements` and the assumptions in {numref}`tbl-ex-assumptions` are illustrative values for this worked example, not targets for your aircraft. The final column of {numref}`tbl-ex-assumptions` indicates where a design team obtains each parameter.

:::{table} Performance requirements for the example survey aircraft.
:label: tbl-ex-requirements

| Requirement | Symbol | Value |
| --- | --- | ---: |
| Maximum stall speed | $V_s$ | 12 m/s |
| Cruise speed | $V_\text{cr}$ | 24 m/s |
| Minimum climb angle after takeoff | $\gamma$ | 6° |
| Maximum turn radius between survey lines | $R$ | 40 m |
| Maximum takeoff ground roll | $S_\text{TO}$ | 30 m |

:::

:::{table} Assumptions for the worked example (illustrative values).
:label: tbl-ex-assumptions

| Assumption | Symbol | Value | Source |
| --- | --- | ---: | --- |
| Air density | $\rho$ | 1.225 kg/m³ | Flying-site altitude and temperature |
| Gravitational acceleration | $g$ | 9.81 m/s² | Physical constant |
| Whole-aircraft maximum lift coefficient | $C_{L_\text{max}}$ | 1.4 | Airfoil data, reduced for finite wing and trim |
| Aspect ratio | AR | 6.5 | Team selection |
| Oswald efficiency factor | $e$ | 0.78 | Estimated from wing planform |
| Zero-lift drag coefficient (landing gear included) | $C_{D_0}$ | 0.032 | Similar aircraft, later refined by drag buildup |
| Fraction of full-throttle power used in cruise | $\Phi$ | 0.75 | Team selection |
| Airspeed in the turn | $V$ | 16 m/s | Team selection |
| Rolling friction coefficient on dry, short grass | $\mu$ | 0.08 | Published surface values |
| Liftoff-to-stall speed ratio | $V_\text{TO}/V_s$ | 1.2 | Team selection |
| Ground-roll lift coefficient | $C_{L_G}$ | 0.5 | Wing incidence and ground attitude |
| Propeller efficiency at liftoff speed (ground roll and climb) | $\eta_p$ | 0.50 | Propeller performance data at liftoff speed |
| Propeller efficiency in the turn | $\eta_p$ | 0.55 | Propeller performance data at turn speed |
| Propeller efficiency in cruise | $\eta_p$ | 0.72 | Propeller performance data at cruise speed |
| Combined motor and speed controller efficiency | none | 0.80 | Motor and speed controller data |
| Design-point margin factor | none | 1.1 | Team selection |

:::

With these propeller efficiencies, available thrust $\eta_p P / V$ decreases as airspeed rises, matching the behavior of a fixed-pitch propeller. Verify this same trend for your own assumed efficiencies.

## The five constraints

**Stall speed.** The stall limit is computed first:

$$
\begin{aligned}
\frac{W}{S} &= 0.5 \times 1.225 \times {12}^{2} \times 1.4 \\
&= 123.5\ \text{N/m}^2
\end{aligned}
$$

To compare the four power constraints directly, each is evaluated at this wing loading.

**Drag polar.** The induced drag factor appears in several constraints:

$$
k = \frac{1}{\pi \times 6.5 \times 0.78} = 0.06278
$$

**Cruise speed.** The constant slope in the cruise constraint is

$$
\frac{0.72 \times 0.75}{0.5 \times 1.1 \times 0.032 \times 1.225 \times {24}^{3}} = 0.001812
$$

At the stall limit, $W/P = 0.001812 \times 123.5 = 0.224$ N/W.

**Climb.** At the stall limit, the airspeed for maximum lift-to-drag ratio is

$$
V_{(L/D)_\text{max}} = \sqrt{\frac{2 \times 123.5}{1.225}\sqrt{\frac{0.06278}{0.032}}} = 16.81\ \text{m/s}
$$

The minimum-power speed is $0.76 \times 16.81 = 12.78$ m/s, only $12.78 - 12 = 0.78$ m/s above stall. Because this falls below the liftoff speed $V_\text{TO} = 1.2 \times 12 = 14.4$ m/s, the climb is flown at liftoff speed and [the general climb constraint of page 2.2](#eq-climb-general) applies. At the stall limit, the lift coefficient at liftoff speed is

$$
C_{L_R} = \frac{1.4}{{1.2}^{2}} = 0.9722
$$

The corresponding lift-to-drag ratio and power loading are

$$
\frac{L}{D} = \frac{0.9722}{0.032 + 0.06278 \times {0.9722}^{2}} = 10.64
$$

$$
\begin{aligned}
\frac{W}{P} &= \frac{0.50}{14.4 \times \left[1/10.64 + \sin {6}^\circ\right]} \\
&= 0.175\ \text{N/W}
\end{aligned}
$$

**Sustained turn.** Dynamic pressure in the turn is $q = 0.5 \times 1.225 \times {16}^{2} = 156.8$ Pa. The turn radius and airspeed give a load factor of

$$
n = \sqrt{1 + \left(\frac{{16}^{2}}{40 \times 9.81}\right)^{2}} = 1.194
$$

This corresponds to a bank angle of 33°. Evaluated at the stall limit, the turn constraint gives

$$
\begin{aligned}
\frac{W}{P} &= \frac{0.55}{156.8 \times 16 \times \left[0.032/123.5 + 0.06278 \times (1.194/156.8)^{2} \times 123.5\right]} \\
&= 0.309\ \text{N/W}
\end{aligned}
$$

This curve reaches its peak at $W/S = 93.8$ N/m².

**Takeoff.** Liftoff speed and $C_{L_R}$ match the climb calculation above. The effective ground-roll drag coefficient is

$$
C_{D_G} = 0.032 + 0.06278 \times {0.5}^{2} - 0.08 \times 0.5 = 0.007695
$$

The exponent is

$$
\frac{1.225 \times 9.81 \times 0.007695 \times 30}{123.5} = 0.02246
$$

giving $1 - \exp(-0.02246) = 0.02221$. The required thrust-to-weight ratio and power loading are

$$
\frac{T}{W} = 0.08 + \frac{0.007695 / 0.9722}{0.02221} = 0.4364
$$

$$
\frac{W}{P} = \frac{0.50}{14.4 \times 0.4364} = 0.0796\ \text{N/W}
$$

Checking against the simplified form:

$$
0.08 + \frac{{14.4}^{2}}{2 \times 9.81 \times 30} = 0.4323
$$

The alternative form with 0.6 in the exponent ([page 2.2](five-constraints.md)) gives 0.0517 N/W here, which requires 54% more power.

## The diagram

{numref}`fig-constraint-diagram` plots all five constraints across the full wing-loading range.

:::{figure} figures/p23-constraint-diagram.svg
:label: fig-constraint-diagram
:alt: Constraint diagram of the example: power loading from 0 to 0.40 newtons per watt against wing loading from 0 to 160 newtons per square meter. The stall limit, 12 meters per second, is a solid vertical line at 123.5 with hash marks on its right. The cruise line, 24 meters per second, is dashed and rises from the origin through 0.224 at the stall limit. The climb line, 6 degrees, is horizontal at 0.175. The sustained turn curve, 40 meter radius, peaks at 0.32 near a wing loading of 94. The takeoff curve, 30 meters, is dotted and falls from the top of the plot through 0.0796 at the stall limit. Hash marks are above each of these four. The shaded design space lies below the cruise line at low wing loading and below the takeoff curve at higher wing loading, and ends at the stall limit. An open circle, A, marks where the cruise line meets the takeoff curve. A dot, B, marks where the takeoff curve meets the stall limit.
:width: 85%

Constraint diagram for the example survey aircraft. The cruise line bounds the design space at low wing loading, and the takeoff curve bounds it at higher wing loading.
:::

To interpret the diagram:

1. Identify the unhatched (feasible) side of each constraint; the design space is the region where all five feasible sides overlap.
2. Determine which constraints form active boundaries of that region. Here, cruise, takeoff, and stall speed define the boundary, while climb and sustained turn lie above it everywhere and are met with power to spare.
3. Locate the corners along the upper-right boundary. This diagram has two: A and B.

## Two corners

{numref}`fig-design-point` enlarges the region around these corners, and {numref}`tbl-corners` compares the resulting aircraft sizes for a takeoff weight of $W = 3.8 \times 9.81 = 37.28$ N.

:::{figure} figures/p23-design-point.svg
:label: fig-design-point
:alt: Enlarged part of the constraint diagram, wing loading from 60 to 150 newtons per square meter and power loading from 0.03 to 0.19 newtons per watt. Point A, an open circle at a wing loading of 78.3 and a power loading of 0.142, is where the cruise line meets the takeoff curve. Point B, a dot at 123.5 and 0.0796, is where the takeoff curve meets the stall limit. An arrow labeled divided by 1.1 points from B to point C, a diamond at 112.3 and 0.0724, inside the shaded design space. The climb line is horizontal near the top of the plot, above all three points.
:width: 85%

Enlarged view of the design space for the example survey aircraft (hash marks omitted). Corner A minimizes motor power and corner B minimizes wing area. Point C divides both coordinates of corner B by 1.1.
:::

:::{table} Comparison of the two corners and final design point for a weight of 37.28 N.
:label: tbl-corners

| Point | Wing loading, $W/S$ (N/m²) | Power loading, $W/P$ (N/W) | Wing area, $S$ (m²) | Shaft power, $P$ (W) |
| --- | ---: | ---: | ---: | ---: |
| A: cruise meets takeoff | 78.3 | 0.142 | 0.476 | 263 |
| B: takeoff meets stall limit | 123.5 | 0.0796 | 0.302 | 468 |
| C: B with design margin | 112.3 | 0.0724 | 0.332 | 515 |

:::

Corner A requires 44% less shaft power than corner B, but 58% more wing area. Because corner A sits higher and corner B sits farther to the right, neither dominates the other and the team must weigh the trade-off. A larger wing adds structural weight and drag, takes more room in transport, and increases gust sensitivity; a larger motor adds propulsion weight and requires a higher-current speed controller and battery. For this example, the team selects corner B to keep the wing compact and accepts the larger motor.

Once takeoff weight is estimated in Chapter 3, this comparison can be revisited with separate weight estimates for each option.

## The margin

A design point sitting directly on a constraint boundary leaves no margin: if the finished aircraft is heavier than estimated or propeller efficiency falls short, the requirement will be missed. To guard against this, shift the design point inward into the design space. Dividing both coordinates of corner B by a margin factor of 1.1 yields

$$
\frac{W}{S} = \frac{123.5}{1.1} = 112.3\ \text{N/m}^2
\qquad
\frac{W}{P} = \frac{0.0796}{1.1} = 0.0724\ \text{N/W}
$$

This gives point C. If the finished aircraft turns out 10% heavier with the same wing and motor, both ratios rise by 10%, shifting the operating point right back to corner B.

Because the cruise line passes through the origin, dividing both coordinates by the same factor keeps a point on the cruise line sitting on that boundary. At corner A, the margin would be applied to power loading alone.

At point C, wing area is $37.28 / 112.3 = 0.332$ m² and shaft power is $37.28 / 0.0724 = 515$ W. With a combined motor and speed controller efficiency of 0.80, the battery must deliver $515 / 0.80 = 644$ W of electrical power at full throttle.

Choosing the margin factor is a team decision; state the chosen value and justify it.

## Three checks

The constraint plot alone does not confirm whether the assumptions built into each equation remain valid. All three are checked at corner B, whose higher wing loading represents the most demanding case for both turn and cruise.

**Climb speed.** This check was already made before computing the climb constraint: because minimum-power speed fell below liftoff speed, the climb is flown at liftoff speed.

**Load factor in the turn.** At the turn airspeed, the wing can achieve $n = 156.8 \times 1.4 / 123.5 = 1.78$. Because the turn requires only 1.194, the maneuver stays well clear of stall.

**Induced drag in cruise.** The cruise constraint assumed that induced drag equals 0.1 of parasite drag. With dynamic pressure $q = 0.5 \times 1.225 \times {24}^{2} = 352.8$ Pa at cruise speed,

$$
C_L = \frac{123.5}{352.8} = 0.350
\qquad
k\,C_L^2 = 0.06278 \times {0.350}^{2} = 0.00769
$$

The actual ratio is $0.00769 / 0.032 = 0.24$, more than double the assumed 0.1. Re-evaluating the cruise constraint with the full drag polar reduces allowable power loading at the stall limit from 0.224 N/W to 0.198 N/W, showing that the simplified assumption underestimated cruise power. Here, takeoff still governs power at corner B, so the design point does not move. At the lower wing loading of corner A, the cruise lift coefficient is smaller and the ratio stays close to 0.1.

## When an assumption changes

{numref}`tbl-sensitivity` recalculates corner B seven times, perturbing one input at a time. Takeoff governs required power in every row.

:::{table} Sensitivity of corner B to individual input changes, holding takeoff weight fixed at 37.28 N.
:label: tbl-sensitivity

| Change | Wing loading, $W/S$ (N/m²) | Power loading, $W/P$ (N/W) | Wing area, $S$ (m²) | Shaft power, $P$ (W) |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 123.5 | 0.0796 | 0.302 | 468 |
| $C_{L_\text{max}}$ lowered to 1.2 | 105.8 | 0.0795 | 0.352 | 469 |
| $V_\text{TO}/V_s$ lowered to 1.1 | 123.5 | 0.0998 | 0.302 | 373 |
| $V_\text{TO}/V_s$ raised to 1.3 | 123.5 | 0.0643 | 0.302 | 579 |
| Liftoff $\eta_p$ lowered to 0.40 | 123.5 | 0.0637 | 0.302 | 586 |
| $\mu$ increased to 0.12 | 123.5 | 0.0745 | 0.302 | 500 |
| $C_{D_0}$ increased to 0.040 | 123.5 | 0.0788 | 0.302 | 473 |
| $S_\text{TO}$ shortened to 20 m | 123.5 | 0.0567 | 0.302 | 658 |

:::

Among these inputs, liftoff speed ratio, liftoff propeller efficiency, and takeoff distance have the largest effect on required power. Reducing maximum lift coefficient increases wing area while barely changing power. Zero-lift drag coefficient has little impact at corner B, though it matters far more at corner A along the cruise boundary.

For your own aircraft, identify the two or three assumptions that move your design point the most, and prioritize measuring or refining those parameters first.

:::{admonition} Your RFP
:class: rfp

Assignment A2 asks for your aircraft's constraint diagram with the design space shaded and a justified design point. Check the assignment brief for all required elements.

- Which constraints form the active boundary of your design space, and which ones are inactive?
- Does your diagram have more than one corner? What mission factors decide between them?
- What margin factor will you apply, to which coordinates, and why?
- Which assumption, varied across a realistic range, shifts your design point the most?
- Does your design point pass all three validity checks on this page?
:::

:::{important} Summary
- Compute the stall limit first, evaluate each power constraint, and identify the active boundaries of the design space.
- Choose a corner, justify the trade-off, and apply a documented margin.
- Verify climb speed, turn load factor, and cruise induced drag, and test the sensitivity of your design point to key assumptions.
:::

:::{exercise} For discussion
:label: ex-design-point

1. In the worked example, suppose the cruise speed requirement is raised. Which corner moves, and in what direction?
2. A team applies its margin to power loading only. What uncertainties does this protect against, and what does it leave unprotected?
3. Suppose the mass estimate for the example aircraft increases by 10% after the diagram is drawn. Which entries in {numref}`tbl-corners` change, and which remain unchanged?
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-2.html
:label: quiz-chapter-2
:width: 100%
:enumerated: false

Chapter 2 self-check quiz: eight questions, one at a time, with explanations after each answer. Ungraded and unrecorded.
:::

## References

- Gudmundsson, S. (2014). *General Aviation Aircraft Design: Applied Methods and Procedures*. Butterworth-Heinemann. Chapter 3.
- Sadraey, M. H. (2013). *Aircraft Design: A Systems Engineering Approach*. Wiley. Chapter 4.

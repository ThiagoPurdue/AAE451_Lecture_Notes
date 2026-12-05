---
title: "2.1 The constraint diagram"
short_title: 2.1 Constraint diagram
---

Chapter 1 established a set of aircraft requirements, several of which specify flight performance such as takeoff distance and cruise speed. Our next task is to determine the wing area and motor power combinations that satisfy all performance requirements simultaneously, before aircraft weight is known. This page introduces the graphical tool used for that step: the {term}`constraint diagram`.

:::{note} Key takeaways
- Two design ratios characterize the aircraft at this stage: wing loading $W/S$ and power loading $W/P$, where $P$ is motor shaft power.
- Each performance requirement plots as a curve on a graph of $W/P$ versus $W/S$, separating feasible designs on one side from infeasible designs on the other.
- The design space is the region that satisfies every requirement simultaneously. The design point is selected inside it, as far up and to the right as the constraints allow.
- Once takeoff weight is estimated, these two ratios determine the wing area and motor shaft power.
:::

## Two ratios in place of three numbers

Initial sizing involves three primary unknowns: takeoff weight $W$, wing area $S$, and shaft power $P$. We cannot solve for all three independently because aircraft weight depends on wing and motor size, while wing and motor sizing in turn depends on weight.

Fortunately, the performance equations do not require these three quantities separately. Consider the {term}`stall speed` $V_s$. In steady level flight, lift equals weight, so at the {term}`maximum lift coefficient` $C_{L_\text{max}}$,

$$
V_s = \sqrt{\frac{2}{\rho\,C_{L_\text{max}}}\,\frac{W}{S}}
$$

where $\rho$ is air density. Weight and wing area appear only as the ratio $W/S$. A light aircraft and a heavy aircraft with the same $W/S$ and $C_{L_\text{max}}$ stall at the same airspeed. The remaining performance requirements behave the same way, introducing a second ratio that relates weight to power.

:::{prf:definition} Wing loading
:label: def-wing-loading

The {term}`wing loading` $W/S$ is the aircraft weight divided by wing reference area, in N/m².
:::

:::{prf:definition} Power loading
:label: def-power-loading

The {term}`power loading` $W/P$ is the aircraft weight divided by full-throttle motor shaft power, in N/W.
:::

We work with these two ratios first and defer the weight estimate to Chapter 3. Here $W$ denotes takeoff weight. Because an electric aircraft burns no fuel, its weight remains constant from takeoff to landing, so a single weight $W$ applies to every performance requirement.

:::{warning} State the units
Label the units on both axes. These notes use N/m² for $W/S$ and N/W for $W/P$. Older textbooks often give power loading in pounds per horsepower, where 1 hp equals 745.7 W.
:::

## Which power

On an electric aircraft, "power" can refer to three distinct quantities along the propulsion chain ({numref}`fig-power-chain`).

:::{figure} figures/p21-power-chain.svg
:label: fig-power-chain
:alt: Four boxes in a column joined by arrows pointing down. Battery, then an arrow labeled electrical power. Speed controller and motor, then an arrow labeled shaft power, P, used in the constraint diagram. Propeller, then an arrow labeled thrust power, T V equals eta sub p times P. Aircraft in flight. Two short arrows leave sideways: from the speed controller and motor, lost as heat, and from the propeller, lost in the wake behind the propeller.
:width: 65%

Schematic of the electric propulsion power chain. Power is lost at each stage from battery to aircraft; the constraint diagram uses motor shaft power $P$, delivered between the motor and propeller.
:::

- The battery supplies **electrical power**.
- The {term}`speed controller` and motor convert electrical power into **{term}`shaft power`** $P$, equal to shaft torque times angular velocity, with some energy lost as heat.
- The propeller converts shaft power into **thrust power**, equal to thrust $T$ times airspeed $V$, with additional losses left in the slipstream.

:::{prf:definition} Propeller efficiency
:label: def-propeller-efficiency

The {term}`propeller efficiency` $\eta_p$ is the ratio of thrust power to shaft power, $\eta_p = T V / P$.
:::

Propeller efficiency varies with airspeed. It is zero when the aircraft is stationary ($V = 0$) and peaks near the cruise speed for which the propeller is matched. Each constraint uses the propeller efficiency corresponding to its own flight condition.

A limit on electrical power is distinct from a limit on shaft power $P$. To convert between the two, divide shaft power by the combined efficiency of the motor and speed controller.

Because a small UAS operates within a few hundred meters of the ground, we use a single air density across all constraints, corresponding to the flying site.

## What the axes mean

Every constraint diagram in these notes uses the same axes: wing loading $W/S$ on the horizontal axis and power loading $W/P$ on the vertical axis ({numref}`fig-axes`).

:::{figure} figures/p21-axes.svg
:label: fig-axes
:alt: Plot axes with no numbers. The horizontal axis is wing loading, W over S, in newtons per square meter. The vertical axis is power loading, W over P, in newtons per watt. An arrow pointing right reads less wing area for the same weight. An arrow pointing up reads less power for the same weight. A dot at the lower left is labeled large wing, large motor. A dot at the upper right is labeled small wing, small motor.
:width: 70%

Schematic of constraint diagram axes. Because weight appears in the numerator of both ratios, moving up and to the right yields a smaller wing and a smaller motor for a given weight.
:::

Smaller wings and smaller motors are lighter and less expensive, so we look for a design point as far up and to the right as the constraints permit.

:::{warning} Check which ratio a book plots
Many textbooks plot power-to-weight ratio $P/W$, or thrust-to-weight ratio $T/W$ for jet aircraft. On those plots, a smaller motor lies toward the bottom and the feasible region lies above the constraint curves. Always check the axis labels before comparing a published diagram with your own.
:::

## One line for each requirement

Each performance requirement translates into an algebraic relationship between the two ratios. Setting the requirement at its exact boundary yields

$$
\frac{W}{P} = f\!\left(\frac{W}{S}\right)
$$

The function $f$ depends on the flight condition specified by the requirement and comes from its force balance. The next page derives $f$ for five standard constraints.

When plotted on the constraint diagram, this relation forms a curve separating designs that exceed the requirement from those that fail it. By convention, we mark the infeasible side with hash marks drawn along the curve.

Constraints take three basic forms:

- A power-limited requirement, such as cruise speed or climb, bounds $W/P$ from above. Any design above the curve has too little power for its weight.
- Stall speed requires no power. It bounds $W/S$ directly and plots as a vertical line; any design to the right has too little wing area for its weight.
- A cap on installed power, such as a maximum electrical power limit, bounds $W/P$ from below. It plots as a horizontal line at takeoff weight divided by maximum allowable shaft power, so its vertical position depends on aircraft weight.

## The design space and the design point

Once all constraint curves are plotted, the region clear of hash marks contains every feasible design.

:::{prf:definition} Design space
:label: def-design-space

The {term}`design space` is the set of points on the constraint diagram that satisfy every requirement simultaneously. It is also called the feasible region.
:::

:::{figure} figures/p21-design-space.svg
:label: fig-design-space
:alt: Plot of power loading against wing loading with no numbers. A dashed line rises from the origin and is labeled a power constraint, with hash marks above it. A solid vertical line is labeled the stall limit, with hash marks on its right. The triangle below the dashed line and left of the vertical line is shaded and labeled design space. A dot where the two lines meet is labeled design point.
:width: 70%

Schematic constraint diagram with two requirements. Hash marks point toward the infeasible side of each boundary, and the design point sits at the upper-right corner of the shaded design space.
:::

In {numref}`fig-design-space`, the design space lies below the power constraint and to the left of the stall limit. Points deep inside this region meet every requirement, but they carry more wing area and more installed power than necessary.

:::{prf:definition} Design point
:label: def-design-point

The {term}`design point` is the pair of values, $W/S$ and $W/P$, selected by the team within the design space to size the aircraft.
:::

With two constraints, the natural choice is the corner where they intersect. Practical diagrams include more constraints and often have multiple corners; [Page 2.3](design-point.md) examines such a case.

At this stage, the design point still consists of two ratios. Once aircraft weight $W$ is estimated, those ratios yield the initial wing area and shaft power:

$$
S = \frac{W}{W/S} \qquad P = \frac{W}{W/P}
$$

## The method

Constructing a constraint diagram follows three steps:

1. **Collect the performance requirements.** Assign a quantitative value to each requirement.
2. **Formulate and plot each constraint.** Mark the infeasible side of every curve.
3. **Select the design point** within the design space and document which constraints define it.

Each requirement supplies only one parameter in its constraint equation. The remaining parameters describe an aircraft that does not yet exist: maximum lift coefficient, drag polar parameters, and propeller efficiency. Document each assumption along with its value and justification. Later in the design cycle, as wing geometry, drag buildup, and propeller data mature, update these assumptions and redraw the diagram.

:::{admonition} Your RFP
:class: rfp

The RFP requires a takeoff within 25 m and a climb to 30 m, while limiting propulsion electrical power to 1000 W and wingspan to 150 cm. Assignment A2 asks for a constraint diagram and selected design point for your aircraft.

- Which sentences in the RFP constrain wing loading, power loading, or both?
- Which constraints require parameters not specified in the RFP? Who selects those values, and what justifies each choice?
- The RFP caps electrical power, whereas the diagram plots shaft power. What must you know or assume before plotting that limit?
- The RFP limits wingspan, whereas the diagram yields wing area. What additional parameter relates span to area?
:::

:::{important} Summary
- Plot power loading $W/P$ (based on full-throttle shaft power) against wing loading $W/S$.
- Plot one curve for each requirement, mark its infeasible side, and choose a design point in the design space toward the upper right.
- Combine the design point with a weight estimate to determine wing area and shaft power, and document every assumed parameter.
:::

:::{exercise} For discussion
:label: ex-constraint-diagram

1. Two aircraft share the same wing loading and maximum lift coefficient, but one weighs twice as much as the other. Compare their stall speeds and wing areas.
2. A textbook constraint diagram plots $P/W$ against $W/S$. On which side of a cruise curve does the design space lie, and on which side of the stall limit?
3. A candidate point lies deep inside the design space, far from every constraint curve. Which requirements does it satisfy, and why is it a poor design point? Give two reasons.
:::

:::{seealso} Reading
Raymer (2018), Chapter 5, Gudmundsson (2014), Chapter 3, and Sadraey (2013), Chapter 4, present the same constraint analysis.
:::

## References

- Gudmundsson, S. (2014). *General Aviation Aircraft Design: Applied Methods and Procedures*. Butterworth-Heinemann. Chapter 3.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 5.
- Sadraey, M. H. (2013). *Aircraft Design: A Systems Engineering Approach*. Wiley. Chapter 4.

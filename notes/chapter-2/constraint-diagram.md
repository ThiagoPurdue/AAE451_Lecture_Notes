---
title: "2.1 The constraint diagram"
short_title: 2.1 Constraint diagram
---

Chapter 1 ended with a set of requirements. Some of them are about performance, such as a takeoff distance or a cruise speed. We now have to find the wings and the motors that meet all of them at once, before we know what the aircraft weighs. This page introduces the plot we use for that, the {term}`constraint diagram`.

:::{note} What to take from this page
- Two ratios describe the aircraft at this stage: the wing loading $W/S$ and the power loading $W/P$. The power is the shaft power of the motor.
- Each performance requirement becomes one line on a plot of $W/P$ against $W/S$. One side of the line meets the requirement and the other does not.
- The design space is the region that meets every requirement. The design point is chosen inside it, as far up and to the right as the constraints allow.
- The two ratios become a wing area and a shaft power once the weight is known.
:::

## Two ratios in place of three numbers

A first sizing has three unknowns: the weight $W$, the wing area $S$, and the power $P$. We cannot compute all three at once. The weight depends on the wing and on the motor, and they depend on the weight.

The performance equations do not need the three numbers separately. Take the {term}`stall speed` $V_s$. In level flight the lift equals the weight, so at the {term}`maximum lift coefficient` $C_{L_\text{max}}$

$$
V_s = \sqrt{\frac{2}{\rho\,C_{L_\text{max}}}\,\frac{W}{S}}
$$

where $\rho$ is the air density. The weight and the wing area appear only as the ratio $W/S$. A light aircraft and a heavy one with the same $W/S$ and the same $C_{L_\text{max}}$ stall at the same speed. The other requirements behave the same way, with a second ratio for the power.

:::{prf:definition} Wing loading
:label: def-wing-loading

The {term}`wing loading` $W/S$ is the weight of the aircraft divided by the reference area of its wing, in N/m².
:::

:::{prf:definition} Power loading
:label: def-power-loading

The {term}`power loading` $W/P$ is the weight of the aircraft divided by the shaft power of its motor at full throttle, in N/W.
:::

So we work with the two ratios first, and we leave the weight for Chapter 4. The weight $W$ is the takeoff weight. An electric aircraft burns no fuel, so its weight is the same from takeoff to landing, and one $W$ serves every requirement.

:::{warning} State the units
Write the units on both axes. These notes use N/m² for $W/S$ and N/W for $W/P$. Older books give the power loading in pounds per horsepower, and one horsepower is 745.7 W.
:::

## Which power

"Power" can mean three different numbers on an electric aircraft ({numref}`fig-power-chain`).

:::{figure} figures/p21-power-chain.svg
:label: fig-power-chain
:alt: Four boxes in a column joined by arrows pointing down. Battery, then an arrow labeled electrical power. Speed controller and motor, then an arrow labeled shaft power, P, the power of the constraint diagram. Propeller, then an arrow labeled thrust power, T V equals eta sub p times P. Aircraft in flight. Two short arrows leave sideways: from the speed controller and motor, lost as heat, and from the propeller, lost in the air behind the propeller.
:width: 65%

Schematic. Power is lost at each step from the battery to the aircraft, and the constraint diagram uses the shaft power $P$, between the motor and the propeller.
:::

- The battery delivers **electrical power**.
- The {term}`speed controller` and the motor turn it into **{term}`shaft power`** $P$, the torque of the motor shaft times its rotation speed. Some power is lost as heat on the way.
- The propeller turns the shaft power into **thrust power**, the thrust $T$ times the flight speed $V$. More power is lost in the air the propeller leaves behind.

:::{prf:definition} Propeller efficiency
:label: def-propeller-efficiency

The {term}`propeller efficiency` $\eta_p$ is the thrust power divided by the shaft power, $\eta_p = T V / P$.
:::

The propeller efficiency changes with the speed. It is zero when the aircraft stands still, because $V = 0$, and it is highest near the cruise speed the propeller was chosen for. Each constraint uses the efficiency of its own flight condition.

A limit on electrical power is not a limit on $P$. To compare the two, divide the shaft power by the efficiency of the motor and the speed controller together.

A small UAS flies within a few hundred meters of the ground, so we use one air density for every constraint, that of the flying site.

## What the axes mean

Every constraint diagram of these notes has the same two axes: $W/S$ along the bottom and $W/P$ up the side ({numref}`fig-axes`).

:::{figure} figures/p21-axes.svg
:label: fig-axes
:alt: Plot axes with no numbers. The horizontal axis is wing loading, W over S, in newtons per square meter. The vertical axis is power loading, W over P, in newtons per watt. An arrow pointing right reads less wing area for the same weight. An arrow pointing up reads less power for the same weight. A dot at the lower left is labeled large wing, large motor. A dot at the upper right is labeled small wing, small motor.
:width: 70%

Schematic. The weight is on top of both ratios, so a point further up and to the right has a smaller wing and a smaller motor for the same weight.
:::

A smaller wing and a smaller motor are lighter and cheaper, so we look for a design as far up and to the right as the requirements allow.

:::{warning} Check which ratio a book plots
Many books plot the power-to-weight ratio $P/W$, or the thrust-to-weight ratio $T/W$ for a jet. On those plots a smaller motor is down, and the region that meets the requirements lies above the lines. Read the axis label before you compare a diagram from a book with yours.
:::

## One line for each requirement

Each performance requirement is turned into a relation between the two ratios. We ask which designs meet the requirement exactly, and we write the answer as

$$
\frac{W}{P} = f\!\left(\frac{W}{S}\right)
$$

The function $f$ is different for each requirement. It comes from the forces in the flight condition that the requirement describes. The next page derives it for five of them.

Plotted on the diagram, the relation is a line. A design on one side meets the requirement with room to spare, and a design on the other side fails it. We mark the failing side with hash marks, short strokes drawn along the line.

There are three kinds of line:

- A requirement that needs power, such as a cruise speed or a climb, limits $W/P$ from above. A design above the line has too little power for its weight.
- The stall speed needs no power. It limits $W/S$, so it plots as a vertical line. A design to the right of it has too little wing for its weight.
- A limit on the power itself, such as a largest electrical power, limits $W/P$ from below. The line is horizontal at the weight divided by the largest shaft power allowed, so its height depends on the weight.

## The design space and the design point

With every line drawn, one region of the diagram is left with no hash marks on it.

:::{prf:definition} Design space
:label: def-design-space

The {term}`design space` is the set of points of the diagram that meet every requirement at once. It is also called the feasible region.
:::

:::{figure} figures/p21-design-space.svg
:label: fig-design-space
:alt: Plot of power loading against wing loading with no numbers. A dashed line rises from the origin and is labeled a power constraint, with hash marks above it. A solid vertical line is labeled the stall limit, with hash marks on its right. The triangle below the dashed line and left of the vertical line is shaded and labeled design space. A dot where the two lines meet is labeled design point.
:width: 70%

Schematic with two constraints. The hash marks of both lines point away from the shaded design space, and the design point is at its upper right corner.
:::

In {numref}`fig-design-space` the design space lies below the power constraint and to the left of the stall limit. The points deep inside it carry more wing and more power than the requirements ask for.

:::{prf:definition} Design point
:label: def-design-point

The {term}`design point` is the pair of values, $W/S$ and $W/P$, that the team chooses for its aircraft. It lies in the design space.
:::

With two constraints the choice is the corner where they meet. A real diagram has more lines and can have more than one corner. [Page 2.3](design-point.md) shows such a case.

The design point is still two ratios. Once the weight $W$ is estimated, they give the first size of the aircraft:

$$
S = \frac{W}{W/S} \qquad P = \frac{W}{W/P}
$$

## The method

The analysis has three steps.

1. **Collect the performance requirements.** Each one needs a value.
2. **Write one constraint for each requirement and plot it.** Mark the side that fails.
3. **Choose the design point** in the design space, and say which constraints set it.

A requirement supplies only one of the numbers in its constraint. The others describe an aircraft that does not exist yet: its maximum lift coefficient, its drag, and its propeller efficiency. These are assumptions. Write each one down with its value and the reason for it. Later in the project, when the wing, the drag estimate, and the propeller are known, you change the assumptions and draw the diagram again.

:::{admonition} Your RFP
:class: rfp

The RFP asks for a takeoff within 25 m and a climb to 30 m. It limits the electrical power of the propulsion system to 1000 W and the wingspan to 150 cm. Assignment A2 asks for the constraint diagram of your aircraft and for its design point.

- Which sentences of the RFP limit the wing loading, the power loading, or both?
- Which constraints need a number that the RFP does not give? Who chooses that number, and what is the choice based on?
- The RFP limits the electrical power, and the diagram uses the shaft power. What do you have to know or assume before you can draw that limit on your diagram?
- The RFP limits the wingspan, and the diagram gives a wing area. What else do you need to get a span from an area?
:::

:::{important} Summary
- Plot the power loading $W/P$ against the wing loading $W/S$, with the shaft power at full throttle.
- Draw one line for each requirement, mark its failing side, and choose the design point in the design space, up and to the right.
- A weight estimate turns the design point into a wing area and a shaft power. Record every number you assume in a constraint.
:::

:::{exercise} For discussion
:label: ex-constraint-diagram

1. Two aircraft have the same wing loading and the same maximum lift coefficient. One weighs twice as much as the other. Compare their stall speeds and their wing areas.
2. A diagram in a book plots $P/W$ against $W/S$. On which side of a cruise line is the design space, and on which side of the stall limit?
3. A point lies deep inside the design space, far from every line. Which requirements does it meet? Give two reasons why it is a poor design point.
:::

:::{seealso} Reading
Raymer (2018), Chapter 5, Gudmundsson (2014), Chapter 3, and Sadraey (2013), Chapter 4, treat the same analysis.
:::

## References

- Gudmundsson, S. (2014). *General Aviation Aircraft Design: Applied Methods and Procedures*. Butterworth-Heinemann. Chapter 3.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 5.
- Sadraey, M. H. (2013). *Aircraft Design: A Systems Engineering Approach*. Wiley. Chapter 4.

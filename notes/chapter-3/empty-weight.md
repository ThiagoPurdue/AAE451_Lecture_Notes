---
title: "3.1 Weight groups and the empty weight fraction"
short_title: 3.1 Empty weight fraction
---

Chapter 2 gave two ratios, the wing loading and the power loading. They become a wing area and a motor power once we have a weight. This chapter estimates that weight before any part of the aircraft is chosen. This page sets up the method and finds the largest of its inputs, the empty weight fraction.

:::{note} What to take from this page
- The takeoff weight is the sum of three groups: empty weight, battery, and payload.
- The payload weight is known from the mission. The other two groups are estimated as fractions of the takeoff weight, so the takeoff weight is solved for.
- The empty weight fraction comes from aircraft that were built. For the aircraft of this course it lies between 0.60 and 0.85 in most cases, and it does not follow the takeoff weight.
- Choose the fraction from aircraft that resemble yours, and keep the range for a later check.
:::

## Why the weight is solved for

We cannot weigh an aircraft that does not exist, and we cannot add up its parts, because no part is chosen yet. What we have is the mission. It tells us what the aircraft carries and how far it flies.

The mission sets the payload. The rest of the aircraft follows from the takeoff weight ({numref}`fig-weight-loop`). The structure, the motor, and the landing gear are sized to carry the whole aircraft. The battery is sized to fly the whole aircraft through the mission. Both are part of the weight that sizes them. A heavier battery needs a stronger structure, and a heavier structure needs a larger battery.

:::{figure} figures/p31-weight-loop.svg
:label: fig-weight-loop
:alt: Block diagram. A box at the top, payload weight, set by the mission, has an arrow down to a highlighted box in the middle, takeoff weight. Two arrows labeled sizes leave the takeoff weight box. One goes to a box at the lower left, empty weight: the structure, the motor, and the landing gear that carry the takeoff weight. The other goes to a box at the lower right, battery weight: the energy to fly the takeoff weight through the mission. An arrow labeled adds to returns from each of the two lower boxes to the takeoff weight box.
:width: 95%

Schematic. The takeoff weight sizes the empty weight and the battery, and both are part of the takeoff weight.
:::

So the weight is the solution of an equation. We write the two groups that depend on the takeoff weight as fractions of it, and solve.

## Three weight groups

:::{prf:definition} Takeoff weight
:label: def-takeoff-weight

The {term}`takeoff weight` $W_0$ is the weight of the aircraft ready for flight, with its battery and its payload on board. It is the weight $W$ of Chapter 2.
:::

Everything on the aircraft belongs to one of three groups ({numref}`tbl-weight-groups`):

:::{math}
:label: eq-weight-groups
W_0 = W_e + W_B + W_P
:::

:::{table} The three weight groups of a small electric aircraft.
:label: tbl-weight-groups

| Group | Symbol | What it holds | Where its estimate comes from |
| --- | --- | --- | --- |
| {term}`Empty weight` | $W_e$ | Wing, fuselage, tail, landing gear, motor, speed controller, propeller, servos, receiver, flight controller, wiring | Aircraft that were built |
| Battery | $W_B$ | The battery that drives the motor | The energy of the mission |
| Payload | $W_P$ | What the mission asks the aircraft to carry | The mission |

:::

Three remarks on this split.

- A working rule for the empty weight: it is everything that cannot be removed from the aircraft without a tool. The battery and the payload come out by hand.
- A fuel-burning aircraft gets lighter during the flight. An electric aircraft does not. The battery weighs the same full and empty, so the takeoff weight is the weight in every segment of the mission.
- The weights are forces, in newtons. A scale reads a mass in kilograms. Multiply it by $g = 9.81$ m/s² before it goes into an equation of this chapter.

Divide [](#eq-weight-groups) by $W_0$ and solve for it:

:::{math}
:label: eq-takeoff-weight
W_0 = \frac{W_P}{1 - \dfrac{W_e}{W_0} - \dfrac{W_B}{W_0}}
:::

:::{prf:definition} Empty weight fraction and battery weight fraction
:label: def-weight-fractions

The {term}`empty weight fraction` is the empty weight divided by the takeoff weight, $W_e/W_0$. The {term}`battery weight fraction` is the battery weight divided by the takeoff weight, $W_B/W_0$.
:::

The two fractions can be estimated before the size of the aircraft is known. The battery weight fraction comes from the mission, segment by segment, on [page 3.2](mission-energy.md). The empty weight fraction comes from data.

The denominator of [](#eq-takeoff-weight) is the share of the takeoff weight that is left for the payload. When the two fractions add up to 1 or more, nothing is left, and no aircraft of any size can fly the mission with these assumptions.

## The empty weight fraction of built aircraft

Aircraft of one category, built with the same materials for similar missions, have similar empty weight fractions. A {term}`weight estimating relationship` is a curve fitted to the empty weight fraction of built aircraft, plotted against their takeoff weight. Raymer (2018), Chapter 3, gives such fits for several categories of aircraft.

For an aircraft like yours there is closer data: the aircraft of earlier classes of this course. {numref}`fig-empty-weight-data` shows 31 of them, from 4 classes. Their takeoff weights go from 26 to 85 N, which is 2.6 to 8.7 kg.

:::{figure} figures/p31-empty-weight-data.svg
:label: fig-empty-weight-data
:alt: Scatter plot of the empty weight fraction, from 0.35 to 0.95, against the takeoff weight, from 20 to 90 newtons, for 31 aircraft in four classes. Class A, filled triangles: 4 aircraft between 42 and 85 newtons, all between 0.81 and 0.86. Class B, filled circles: 9 aircraft between 26 and 47 newtons, between 0.61 and 0.78. Class C, open squares: 7 aircraft between 54 and 69 newtons, between 0.42 and 0.65. Class D, open diamonds: 11 aircraft between 27 and 56 newtons, between 0.73 and 0.84. A shaded band from 0.60 to 0.85 holds 24 of the 31 aircraft. The points show no trend with the takeoff weight.
:width: 85%

Data of 31 aircraft built in 4 earlier classes of the course, read from the chart given with Assignment A3. Each class forms its own group, and the takeoff weight does not predict the fraction.
:::

:::{table} Empty weight fraction of the aircraft of {numref}`fig-empty-weight-data`, by class. The values are read from a chart and are good to about two digits.
:label: tbl-empty-weight-classes

| Class | Aircraft | Takeoff weight (N) | Mean $W_e/W_0$ | Lowest | Highest |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 4 | 42 to 85 | 0.84 | 0.81 | 0.86 |
| B | 9 | 26 to 47 | 0.67 | 0.61 | 0.78 |
| C | 7 | 54 to 69 | 0.56 | 0.42 | 0.65 |
| D | 11 | 27 to 56 | 0.78 | 0.73 | 0.84 |

:::

We read three things from the figure and from {numref}`tbl-empty-weight-classes`.

**The spread is wide.** The fractions go from 0.42 to 0.86. The band from 0.60 to 0.85 holds 24 of the 31 aircraft.

**The weight does not set the fraction.** A straight line fitted through all 31 points explains less than 1% of the variation. From the lightest aircraft to the heaviest, that line falls by 0.04. The class means differ by up to 0.28.

**Each class forms a group.** The aircraft of one class share an RFP, a set of materials, and a way of building. These set the fraction more than the weight does. The three shares of the takeoff weight also add up to 1, so an aircraft with a large share of payload or of battery has a low empty weight fraction.

## Choosing a value

The data do not give one number, so the team has to choose, and say why.

1. Pick the aircraft that resemble yours: a similar mission, a similar share of payload, and the same materials and building methods. Aircraft of this course are the best source, because the same shop built them.
2. Take the mean of that group as your empty weight fraction.
3. Keep the lowest and the highest value of the group. [Page 3.3](takeoff-weight.md) repeats the estimate with both.

A low empty weight fraction is harder to build. Weight tends to grow during a design, because parts are added and few are removed. A value from the low end of your group needs a reason.

For the invented survey aircraft of these notes we take 0.72, with 0.68 and 0.76 as the lowest and the highest value. These three numbers are invented for the example.

:::{tip} A constant or a fitted line
A weight estimating relationship can be a line, $W_e/W_0 = a\,W_0 + b$. Put into [](#eq-takeoff-weight), it gives a quadratic equation for $W_0$. With a constant fraction the equation is solved in one step. The data of {numref}`fig-empty-weight-data` show no trend with the weight, so these notes use a constant.
:::

:::{warning} Keep the assumed fraction
Later in the course you will weigh parts and add them up, and that gives a second empty weight fraction. Record the one you assume now separately, and do not overwrite it. A sizing calculation that takes the later fraction as its input only repeats it.
:::

## The method in four steps

{numref}`fig-method` puts the pages of this chapter in order.

:::{figure} figures/p31-method.svg
:label: fig-method
:alt: Flow chart of four numbered boxes in a row, joined by arrows from left to right. Step 1, payload weight, from the mission. Step 2, battery weight fraction, from the energy of each mission segment. Step 3, empty weight fraction, from data on similar aircraft. Step 4, takeoff weight, where the three groups add up. A return arrow labeled repeat when an assumption changes goes from step 4 back to step 2.
:width: 95%

Schematic of the first weight estimate. The estimate is repeated each time the design gives a better value for one of its assumptions.
:::

1. **Payload weight.** Add up what the mission asks the aircraft to carry.
2. **Battery weight fraction.** Compute the energy of each segment of the mission as a fraction of the takeoff weight ([page 3.2](mission-energy.md)).
3. **Empty weight fraction.** Choose it from built aircraft, as on this page.
4. **Takeoff weight.** Solve [](#eq-takeoff-weight), then check the result and vary the assumptions ([page 3.3](takeoff-weight.md)).

The result is a first estimate. Its inputs are a drag polar, propeller efficiencies, and a fraction read from other aircraft. Each later chapter replaces one of them with a better value, and the estimate is run again.

:::{admonition} Your RFP
:class: rfp

The RFP limits the maximum takeoff weight to 6 kg, which is 58.84 N. The payload is made of cubes of 520 g each, and the aircraft has to carry at least 1. The RFP also supplies some of the equipment on board. Assignment A3 asks for the first weight estimate of your aircraft.

- How many cubes does your aircraft carry, and why that number? What is your payload weight in newtons?
- The supplied equipment is on every aircraft. In which weight group do you count it, and why?
- Which aircraft of {numref}`fig-empty-weight-data` resemble yours? What do you know about how they were built?
- What empty weight fraction do you assume, and what are the lowest and the highest values you consider realistic?
:::

:::{important} Summary
- The takeoff weight is the payload weight divided by the share that the empty weight and the battery leave for it.
- The empty weight fraction comes from built aircraft that resemble yours. In the data of the course, the class sets it more than the weight does.
- Record the assumed fraction with its range. It is compared later with the fraction of the aircraft you build.
:::

:::{exercise} For discussion
:label: ex-empty-weight

1. Two teams assume empty weight fractions of 0.65 and 0.75 for the same mission. Which team has the heavier aircraft, and which one has the harder aircraft to build?
2. A team counts its flight controller as payload. Does its takeoff weight change? Does its empty weight fraction change?
3. Class C of {numref}`tbl-empty-weight-classes` has the lowest fractions. Name two different reasons that could explain it, and say what you would ask that class to find out which one applies.
:::

## References

- Gundlach, J. (2012). *Designing Unmanned Aircraft Systems: A Comprehensive Approach*. American Institute of Aeronautics and Astronautics. Chapter 3.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 3.

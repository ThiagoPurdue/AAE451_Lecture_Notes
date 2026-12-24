---
title: "3.1 Weight groups and the empty weight fraction"
short_title: 3.1 Empty weight fraction
---

Chapter 2 produced two sizing ratios: wing loading and power loading. Converting them into an actual wing area and shaft power requires an estimate of aircraft weight. This chapter develops that initial weight estimate before any individual components are selected. This page sets up the sizing equation and establishes its largest input, the empty weight fraction.

:::{note} Key takeaways
- Takeoff weight is the sum of three groups: empty weight, battery weight, and payload weight.
- Payload weight is fixed by the mission, while empty weight and battery weight are estimated as fractions of takeoff weight so takeoff weight can be solved directly.
- Empty weight fraction comes from historical aircraft data. For aircraft built in this course, it typically lies between 0.60 and 0.85 and shows no trend with takeoff weight.
- Select a baseline fraction from aircraft that closely resemble yours, and retain the group's low and high bounds for a sensitivity check.
:::

## Why the weight is solved for

You cannot weigh an aircraft that does not yet exist, nor can you sum component weights before components are chosen. At this stage, you know only the mission: what payload the aircraft must carry and what flight profile it must complete.

While the mission sets payload weight, the rest of the aircraft scales with takeoff weight ({numref}`fig-weight-loop`). Structure, propulsion hardware, and landing gear must support the entire aircraft, and the battery must supply enough energy to fly the entire aircraft through the mission. Because both groups contribute to the weight that sizes them, a heavier battery requires a stronger structure, and a heavier structure requires a larger battery.

:::{figure} figures/p31-weight-loop.svg
:label: fig-weight-loop
:alt: Block diagram. A box at the top, payload weight, set by the mission, has an arrow down to a highlighted box in the middle, takeoff weight. Two arrows labeled sizes leave the takeoff weight box. One goes to a box at the lower left, empty weight: the structure, the motor, and the landing gear that carry the takeoff weight. The other goes to a box at the lower right, battery weight: the energy to fly the takeoff weight through the mission. An arrow labeled adds to returns from each of the two lower boxes to the takeoff weight box.
:width: 95%

Schematic of weight coupling in initial sizing. Takeoff weight sizes both empty weight and battery weight, which in turn sum into takeoff weight.
:::

Because of this coupling, takeoff weight must be solved from a closure equation. The method expresses empty weight and battery weight as fractions of takeoff weight and solves for $W_0$.

## Three weight groups

:::{prf:definition} Takeoff weight
:label: def-takeoff-weight

The {term}`takeoff weight` $W_0$ is the total weight of the aircraft ready for flight, including battery and payload. It is the weight $W$ used in Chapter 2.
:::

Every item on the aircraft belongs to one of three weight groups ({numref}`tbl-weight-groups`):

:::{math}
:label: eq-weight-groups
W_0 = W_e + W_B + W_P
:::

:::{table} The three weight groups of a small electric aircraft.
:label: tbl-weight-groups

| Group | Symbol | Components included | Basis for estimate |
| --- | --- | --- | --- |
| {term}`Empty weight` | $W_e$ | Wing, fuselage, tail, landing gear, motor, speed controller, propeller, servos, receiver, flight controller, wiring | Historical data from similar aircraft |
| Battery | $W_B$ | Propulsion battery pack | Mission energy analysis |
| Payload | $W_P$ | Mission-specified cargo or sensors | Mission requirements |

:::

Three conventions apply to this breakdown:

- **Working rule for empty weight:** include everything that requires tools to remove from the airframe. The battery and payload are removable by hand.
- **Constant flight weight:** unlike a fuel-burning aircraft, an electric aircraft does not lose weight in flight. Because a battery weighs the same full and empty, takeoff weight applies across every mission segment.
- **Force versus mass:** weights are forces in newtons, whereas a scale reads mass in kilograms. Multiply measured masses by $g = 9.81$ m/s² before substituting into any equation in this chapter.

Dividing [](#eq-weight-groups) by $W_0$ and solving for $W_0$ gives

:::{math}
:label: eq-takeoff-weight
W_0 = \frac{W_P}{1 - \dfrac{W_e}{W_0} - \dfrac{W_B}{W_0}}
:::

:::{prf:definition} Empty weight fraction and battery weight fraction
:label: def-weight-fractions

The {term}`empty weight fraction` is empty weight divided by takeoff weight, $W_e/W_0$. The {term}`battery weight fraction` is battery weight divided by takeoff weight, $W_B/W_0$.
:::

Both fractions can be estimated before aircraft dimensions are known. Battery weight fraction is calculated segment by segment from the mission profile ([page 3.2](mission-energy.md)), while empty weight fraction comes from historical data.

The denominator of [](#eq-takeoff-weight) is the share of takeoff weight available for payload. If the empty and battery fractions sum to 1 or more, no payload capacity remains and no aircraft of any size can close the mission under those assumptions.

## The empty weight fraction of built aircraft

Aircraft within the same category, constructed with similar materials for comparable missions, exhibit similar empty weight fractions. A {term}`weight estimating relationship` is a curve fitted to empty weight fraction versus takeoff weight across historical aircraft; Raymer (2018), Chapter 3, provides fits for several aircraft categories.

For your design, however, closer reference data are available from aircraft built by previous classes in this course. {numref}`fig-empty-weight-data` plots 31 such aircraft from 4 classes, spanning takeoff weights from 26 to 85 N (2.6 to 8.7 kg).

:::{figure} figures/p31-empty-weight-data.svg
:label: fig-empty-weight-data
:alt: Scatter plot of the empty weight fraction, from 0.35 to 0.95, against the takeoff weight, from 20 to 90 newtons, for 31 aircraft in four classes. Class A, filled triangles: 4 aircraft between 42 and 85 newtons, all between 0.81 and 0.86. Class B, filled circles: 9 aircraft between 26 and 47 newtons, between 0.61 and 0.78. Class C, open squares: 7 aircraft between 54 and 69 newtons, between 0.42 and 0.65. Class D, open diamonds: 11 aircraft between 27 and 56 newtons, between 0.73 and 0.84. A shaded band from 0.60 to 0.85 holds 24 of the 31 aircraft. The points show no trend with the takeoff weight.
:width: 85%

Historical data for 31 aircraft built in 4 previous offerings of this course, digitized from the chart provided with Assignment A3. Each class clusters into its own band, and takeoff weight does not predict empty weight fraction.
:::

:::{table} Empty weight fraction by class for the aircraft in {numref}`fig-empty-weight-data` (digitized from a plot; accurate to about two significant figures).
:label: tbl-empty-weight-classes

| Class | Aircraft | Takeoff weight (N) | Mean $W_e/W_0$ | Lowest | Highest |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 4 | 42 to 85 | 0.84 | 0.81 | 0.86 |
| B | 9 | 26 to 47 | 0.67 | 0.61 | 0.78 |
| C | 7 | 54 to 69 | 0.56 | 0.42 | 0.65 |
| D | 11 | 27 to 56 | 0.78 | 0.73 | 0.84 |

:::

Three conclusions follow from the figure and {numref}`tbl-empty-weight-classes`:

**Wide overall spread.** Empty weight fractions span 0.42 to 0.86, with 24 of the 31 aircraft falling within the 0.60 to 0.85 band.

**No meaningful trend with takeoff weight.** A linear fit across all 31 points explains less than 1% of the variance, falling by only 0.04 from the lightest aircraft to the heaviest. By contrast, class means differ by up to 0.28.

**Strong grouping by class.** Aircraft in the same class share an RFP, materials, and fabrication methods, which influence empty weight fraction far more than takeoff weight does. Because all three weight fractions sum to 1, an aircraft carrying a large payload or battery fraction necessarily has a lower empty weight fraction.

## Choosing a value

Because historical data span a range rather than a single value, your team must choose a baseline and justify it:

1. Select previously built aircraft that closely resemble yours in mission profile, payload share, materials, and fabrication methods. Course aircraft are the strongest reference because they were built in the same shop.
2. Adopt the mean of that reference group as your baseline empty weight fraction.
3. Retain the lowest and highest values of the group; [Page 3.3](takeoff-weight.md) repeats the sizing calculation at both bounds.

A low empty weight fraction is harder to build in practice. Weight tends to grow during detail design as hardware is added and rarely removed, so choosing a value from the lower end of your reference group requires solid justification.

The [example survey aircraft](../chapter-1/needs-and-conops.md#example-aircraft) uses an illustrative baseline of 0.72, with 0.68 and 0.76 as the low and high bounds.

:::{tip} A constant or a fitted line
A weight estimating relationship can take a linear form, $W_e/W_0 = a\,W_0 + b$, which turns [](#eq-takeoff-weight) into a quadratic equation for $W_0$. With a constant fraction, the equation solves in one step. Because the data in {numref}`fig-empty-weight-data` show no trend with takeoff weight, these notes use a constant fraction.
:::

:::{warning} Keep the assumed fraction
Later in the course, you will weigh individual parts and sum them to obtain a bottom-up empty weight fraction. Record your initial assumed fraction separately and do not overwrite it; a sizing calculation that feeds the bottom-up fraction back in as its input merely repeats itself.
:::

## The method in four steps

{numref}`fig-method` summarizes the workflow across this chapter.

:::{figure} figures/p31-method.svg
:label: fig-method
:alt: Flow chart of four numbered boxes in a row, joined by arrows from left to right. Step 1, payload weight, from the mission. Step 2, battery weight fraction, from the energy of each mission segment. Step 3, empty weight fraction, from data on similar aircraft. Step 4, takeoff weight, where the three groups add up. A return arrow labeled repeat when an assumption changes goes from step 4 back to step 2.
:width: 95%

Workflow for initial weight estimation. Repeat the calculation whenever design refinement yields better values for the input assumptions.
:::

1. **Payload weight.** Sum all items the mission requires the aircraft to carry.
2. **Battery weight fraction.** Compute the energy fraction of each mission segment and apply capacity factors ([page 3.2](mission-energy.md)).
3. **Empty weight fraction.** Select a baseline and range from historical data on comparable aircraft, as described on this page.
4. **Takeoff weight.** Solve [](#eq-takeoff-weight), verify the result against requirements, and test sensitivity to key assumptions ([page 3.3](takeoff-weight.md)).

This yields a preliminary estimate built on an assumed drag polar, propeller efficiencies, and historical empty weight fraction. Later chapters replace each assumption with calculated or measured data, and the weight estimate is updated accordingly.

:::{admonition} Your RFP
:class: rfp

The RFP limits maximum takeoff weight to 6 kg (58.84 N). The payload consists of 520 g cubes, with at least 1 cube required, and the RFP also specifies supplied onboard equipment. Assignment A3 asks for the initial weight estimate of your aircraft.

- How many cubes will your aircraft carry, and why? What is your resulting payload weight in newtons?
- Every aircraft carries the supplied equipment. Which weight group should include it, and why?
- Which aircraft in {numref}`fig-empty-weight-data` most closely resemble yours, and what do you know about how they were built?
- What empty weight fraction will you assume, and what realistic lower and upper bounds define your range?
:::

:::{important} Summary
- Takeoff weight equals payload weight divided by the share remaining after empty weight and battery weight.
- Estimate empty weight fraction from similar historical aircraft; in the course database, class-level design and construction factors matter more than takeoff weight.
- Record both the assumed fraction and its range for later comparison against the finished aircraft.
:::

:::{exercise} For discussion
:label: ex-empty-weight

1. Two teams assume empty weight fractions of 0.65 and 0.75 for the same mission. Which team obtains the heavier aircraft estimate, and which faces the more demanding structural build?
2. A team counts its flight controller as payload rather than empty weight. Does its takeoff weight change? Does its empty weight fraction change?
3. Class C in {numref}`tbl-empty-weight-classes` has the lowest empty weight fractions. Suggest two distinct reasons that could explain this, and state what you would ask that class to find out which applies.
:::

## References

- Gundlach, J. (2012). *Designing Unmanned Aircraft Systems: A Comprehensive Approach*. American Institute of Aeronautics and Astronautics. Chapter 3.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 3.

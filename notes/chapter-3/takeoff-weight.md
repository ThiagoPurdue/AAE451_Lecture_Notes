---
title: "3.3 The takeoff weight"
short_title: 3.3 Takeoff weight
---

We now have the payload weight and the two fractions. We solve for the takeoff weight of the invented survey aircraft and divide it into its three groups. The design point of Chapter 2 then gives a first wing area and a first motor power. Last, we vary the assumptions to see which ones the result depends on.

:::{note} What to take from this page
- At the takeoff weight, the weight left after the empty weight equals the battery plus the payload.
- One more newton of payload adds several newtons of takeoff weight.
- With the weight, the design point gives a wing area and a shaft power, and the result can be checked against the requirements.
- The empty weight fraction moves the result more than any other assumption. Repeat the estimate with its lowest and its highest value.
:::

## Solving for the takeoff weight

The survey aircraft carries a camera and its mount, 0.70 kg together. The payload weight is $W_P = 0.70 \times 9.81 = 6.867$ N. The empty weight fraction is 0.72 ([page 3.1](empty-weight.md)) and the battery weight fraction is 0.08524 ([page 3.2](mission-energy.md)). The share of the takeoff weight left for the payload is

$$
1 - 0.72 - 0.08524 = 0.19476
$$

and the equation of page 3.1 gives the takeoff weight:

$$
W_0 = \frac{6.867}{0.19476} = 35.26\ \text{N}
$$

That is a mass of $35.26 / 9.81 = 3.594$ kg.

{numref}`fig-closure` shows the same solution as a plot. One line is the weight left after the empty weight, $W_0 - W_e = (1 - 0.72)\,W_0$. The other is the weight that the battery and the payload need, $W_B + W_P = 0.08524\,W_0 + 6.867$ N. The lines meet at the takeoff weight.

:::{figure} figures/p33-closure.svg
:label: fig-closure
:alt: Plot of weight in newtons, from 0 to 16, against takeoff weight in newtons, from 0 to 50. A solid line, the weight left after the empty weight, rises from the origin to 14 at a takeoff weight of 50. A dashed line, battery plus payload, starts at the payload weight of 6.867 newtons on the vertical axis and rises more slowly, to about 11 at 50. The lines meet at a dot at a takeoff weight of 35.26 newtons, where both are about 9.9. Left of the dot the dashed line is above the solid line, with the note lighter than this, the battery and the payload do not fit. Right of the dot the solid line is above, with the note heavier than this, weight is left over.
:width: 85%

Computed for the invented survey aircraft. Left of the point the aircraft is too light to hold its battery and its payload. Right of it, the aircraft is heavier than the mission needs.
:::

Draw this plot for your aircraft. It shows how the two lines approach each other. When their slopes are close, a small change in either fraction moves the crossing a long way.

## The weight budget

The takeoff weight divides into $W_e = 0.72 \times 35.26 = 25.39$ N of empty weight and $W_B = 0.08524 \times 35.26 = 3.006$ N of battery, with the 6.867 N of payload. {numref}`tbl-weight-budget` and {numref}`fig-weight-budget` give the {term}`weight budget`.

:::{table} Weight budget of the invented survey aircraft.
:label: tbl-weight-budget

| Group | Share (%) | Weight (N) | Mass (kg) |
| --- | ---: | ---: | ---: |
| Empty | 72.0 | 25.4 | 2.588 |
| Battery | 8.5 | 3.0 | 0.306 |
| Payload | 19.5 | 6.9 | 0.700 |
| **Takeoff** | **100** | **35.3** | **3.594** |

:::

:::{figure} figures/p33-weight-budget.svg
:label: fig-weight-budget
:alt: One horizontal bar on an axis of weight from 0 to 35 newtons, divided into three parts with different hatching. Empty, 25.4 newtons, 72.0 percent. Battery, 3.0 newtons, 8.5 percent. Payload, 6.9 newtons, 19.5 percent.
:width: 90%

Computed for the invented survey aircraft. The empty weight is almost three quarters of the takeoff weight.
:::

The budget gives each part of the team a number to design to. The wing, the fuselage, the tail, the landing gear, the motor, and the electronics have 2.588 kg between them. The battery has 0.306 kg.

## What a newton of payload costs

In the equation for $W_0$ the payload weight is divided by the share left for it. One more newton of payload adds

$$
\frac{1}{0.19476} = 5.13\ \text{N}
$$

to the takeoff weight, as long as the two fractions hold. This ratio is called the growth factor. The heavier payload needs more battery and more empty weight, and these need more of both in turn. For the example, 100 g more camera gives $0.1 \times 5.13 = 0.513$ kg more aircraft.

The same factor applies to every weight that does not scale with the aircraft, such as a second camera or a heavier receiver.

## The battery

The battery of 3.006 N stores $3.006 \times 55{,}046 / 3{,}600 = 45.96$ Wh, with the energy per unit weight of page 3.2. The mission takes $0.06478 \times 35.26 \times 55{,}046 / 3{,}600 = 34.93$ Wh. {numref}`tbl-energy-budget` shows where the stored energy goes.

:::{table} Energy of the battery of the invented survey aircraft, in watt hours.
:label: tbl-energy-budget

| Use | Energy (Wh) |
| --- | ---: |
| Warm-up | 7.06 |
| Takeoff | 0.71 |
| Climb | 4.58 |
| Cruise out and return | 6.15 |
| Survey lines | 13.69 |
| Turns | 2.74 |
| **The mission** | **34.93** |
| Not used, to protect the pack | 8.73 |
| Not available at the temperature of the flight day | 2.30 |
| **Stored in the pack** | **45.96** |

:::

The pack keeps $45.96 \times 0.95 = 43.66$ Wh at the temperature of the flight day, and the mission uses $43.66 \times 0.80 = 34.93$ Wh of it.

The {term}`energy margin` is the energy stored in the pack divided by the energy of the mission. Here it is $45.96 / 34.93 = 1.32$, and all of it comes from the two capacity factors. State your margin and where it comes from. If you add a reserve on top, for wind or for a second approach, say so and give the number.

At 150 Wh/kg the pack has a mass of $45.96 / 150 = 0.306$ kg, as in the budget. At 14.8 V it has a capacity of $45.96 / 14.8 = 3.11$ Ah. Packs are sold in steps of capacity, so the pack you buy will be larger than this. Repeat the estimate with the weight of the real pack. The pack also has to deliver the current of the motor at full throttle. That check comes with the propulsion sizing.

## The first size of the wing and of the motor

The design point of [page 2.3](../chapter-2/design-point.md) is a wing loading of 112.3 N/m² and a power loading of 0.0724 N/W. With the takeoff weight they give

$$
S = \frac{35.26}{112.3} = 0.314\ \text{m}^2
\qquad
P = \frac{35.26}{0.0724} = 487\ \text{W}
$$

With an aspect ratio of 6.5 the wingspan is $\sqrt{6.5 \times 0.314} = 1.43$ m. With an efficiency of 0.80 for the motor and the speed controller together, the battery has to deliver $487 / 0.80 = 609$ W at full throttle.

Chapter 2 used a mass estimate of 3.8 kg. {numref}`tbl-first-size` compares the two. The design point is the same, because it is made of ratios. The sizes follow the weight.

:::{table} The size of the invented survey aircraft with the mass estimate of Chapter 2 and with the estimate of this page.
:label: tbl-first-size

| Weight from | Takeoff weight (N) | Wing area, $S$ (m²) | Shaft power, $P$ (W) | Electrical power (W) |
| --- | ---: | ---: | ---: | ---: |
| The mass estimate of Chapter 2 | 37.28 | 0.332 | 515 | 644 |
| The estimate of this page | 35.26 | 0.314 | 487 | 609 |

:::

## Three checks

**Against the requirements.** The compliance matrix of Chapter 1 has a threshold of 4.0 kg and a target of 3.5 kg for the mass ready for flight. The estimate of 3.594 kg meets the threshold with $4.0 - 3.594 = 0.41$ kg to spare. It misses the target by $3.594 - 3.5 = 0.09$ kg.

**Against the data.** A team that takes its empty weight fraction from the aircraft of page 3.1 checks that its takeoff weight lies inside their range, from 26 to 85 N. The 35.26 N of the example does. A fraction used outside the range of its data is an extrapolation, and has to be labeled as one.

**Against its own inputs.** The energy estimate used the wing loading and the power loading of the design point. If the weight estimate leads the team to move the design point, the battery weight fraction changes, and the estimate is repeated.

## When an assumption changes

{numref}`tbl-weight-sensitivity` repeats the estimate with one input changed at a time.

:::{table} Takeoff mass of the invented survey aircraft when one input changes.
:label: tbl-weight-sensitivity

| Change | Battery weight fraction | Takeoff mass (kg) | Battery mass (kg) | Change in takeoff mass (%) |
| --- | ---: | ---: | ---: | ---: |
| None | 0.085 | 3.59 | 0.31 | 0 |
| Empty weight fraction of 0.68 | 0.085 | 2.98 | 0.25 | −17 |
| Empty weight fraction of 0.76 | 0.085 | 4.52 | 0.39 | +26 |
| Specific energy of 130 Wh/kg | 0.098 | 3.85 | 0.38 | +7 |
| Every lift-to-drag ratio 20% lower | 0.100 | 3.90 | 0.39 | +8 |
| Cold day, 0.80 of the capacity left | 0.101 | 3.92 | 0.40 | +9 |
| Warm-up of 20 takeoffs | 0.102 | 3.94 | 0.40 | +10 |
| Payload of 0.80 kg | 0.085 | 4.11 | 0.35 | +14 |

:::

The empty weight fraction moves the result the most. A change of 0.04, which is small against the spread of the data on page 3.1, changes the takeoff mass by −17% or +26%. {numref}`fig-weight-sensitivity` shows why the two are not equal: the curve gets steeper as the share left for the payload shrinks.

:::{figure} figures/p33-sensitivity.svg
:label: fig-weight-sensitivity
:alt: Plot of takeoff mass in kilograms, from 0 to 7, against the empty weight fraction, from 0.60 to 0.80. The curve rises from 2.2 kilograms at 0.60 to 6.1 kilograms at 0.80 and gets steeper to the right. Three points are marked: 2.98 kilograms at 0.68, 3.59 kilograms at 0.72, a filled dot, and 4.52 kilograms at 0.76. A dashed horizontal line marks the requirement, 4.0 kilograms or less. The curve crosses it at an empty weight fraction of about 0.74.
:width: 85%

Computed for the invented survey aircraft with a battery weight fraction of 0.085. The curve gets steeper to the right, so a step of 0.04 adds more mass than it removes. The filled dot is the estimate of this page, and the open circles are the lowest and the highest empty weight fraction of page 3.1.
:::

With the highest fraction the aircraft has a mass of 4.52 kg and misses the requirement of 4.0 kg. The fraction at which the estimate reaches the threshold follows from the same equation. A mass of 4.0 kg is a weight of $4.0 \times 9.81 = 39.24$ N. The payload is then $6.867 / 39.24 = 0.1750$ of the takeoff weight, and the empty weight fraction is

$$
1 - 0.08524 - 0.1750 = 0.740
$$

The empty weight of the survey aircraft has to stay below 0.740 of the takeoff weight. The assumed 0.72 leaves a margin of 0.02. This number tells the team how much weight growth the requirement allows.

The four changes to the energy estimate add 7% to 10% each. In the payload row, 14% more payload gives 14% more aircraft.

## After the first estimate

The estimate is repeated as the design advances. The drag polar, the propeller efficiencies, and the motor data improve, and each one changes the battery weight fraction. Later, parts are weighed and added up, and the sum replaces the empty weight fraction.

Keep the first estimate with its assumptions. When the aircraft is built and weighed, the comparison shows which assumption was wrong. A later team that uses your aircraft as data needs that record.

:::{admonition} Your RFP
:class: rfp

The RFP limits the maximum takeoff weight to 6 kg, the wingspan to 150 cm, and the electrical power of the propulsion to 1000 W. Assignment A3 asks for the takeoff weight of your aircraft and for its weight budget.

- Where do your two lines cross? How much room is there between your takeoff weight and the limit of the RFP?
- With your design point, what wing area and what electrical power does your takeoff weight give? At your aspect ratio, what is the wingspan? Are the three inside the limits?
- What is your growth factor? What does one more payload cube add to your takeoff weight?
- What is your energy margin, and where does it come from?
- Which assumption moves your takeoff weight the most? At what empty weight fraction does your aircraft reach a limit of the RFP?
:::

:::{important} Summary
- Solve for the takeoff weight, divide it into the three groups, and compute the wing area and the power from the design point.
- State the energy margin of the battery and check the weight against the requirements and against the range of the data.
- Vary the assumptions one at a time, the empty weight fraction first, and keep the first estimate for the comparison with the built aircraft.
:::

:::{exercise} For discussion
:label: ex-takeoff-weight

1. In {numref}`fig-closure`, which line changes when the empty weight fraction rises, and which one when the mission gets longer? In each case, which way does the crossing move?
2. The survey aircraft could reach its mass target of 3.5 kg with a lower empty weight, a shorter mission, or a lighter camera. With {numref}`tbl-weight-sensitivity`, which one would you look at first, and what would you ask the customer?
3. A team buys a pack that is 30% heavier than its estimate because it was the next size in the shop. What happens to its takeoff weight, its wing area, and its flight time?
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-3.html
:label: quiz-chapter-3
:width: 100%
:enumerated: false

Quiz on Chapter 3: eight questions, one at a time, with the explanation after each answer. It is not graded and nothing is recorded.
:::

## References

- Gundlach, J. (2012). *Designing Unmanned Aircraft Systems: A Comprehensive Approach*. American Institute of Aeronautics and Astronautics. Chapter 3.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapters 3 and 20.

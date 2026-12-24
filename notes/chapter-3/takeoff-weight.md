---
title: "3.3 The takeoff weight"
short_title: 3.3 Takeoff weight
---

With payload weight and both weight fractions established, this page solves for the takeoff weight of the [example survey aircraft](../chapter-1/needs-and-conops.md#example-aircraft) and breaks it into its three weight groups. Combining takeoff weight with the Chapter 2 design point yields initial wing area and shaft power. Finally, the page varies the assumptions one at a time to identify the strongest drivers of aircraft weight.

:::{note} Key takeaways
- At the converged takeoff weight, the weight remaining after empty weight equals battery weight plus payload weight.
- Each additional newton of payload adds several newtons to takeoff weight.
- Combining takeoff weight with the design point gives wing area and shaft power, allowing immediate checks against mission requirements.
- Empty weight fraction moves takeoff weight more than any other assumption; repeat the sizing at both its lower and upper bounds.
:::

## Solving for the takeoff weight

The survey aircraft carries a camera and mount totaling 0.70 kg, giving a payload weight of $W_P = 0.70 \times 9.81 = 6.867$ N. With an empty weight fraction of 0.72 ([page 3.1](empty-weight.md)) and a battery weight fraction of 0.08524 ([page 3.2](mission-energy.md)), the weight fraction remaining for payload is

$$
1 - 0.72 - 0.08524 = 0.19476
$$

Applying the closure equation from page 3.1 gives takeoff weight:

$$
W_0 = \frac{6.867}{0.19476} = 35.26\ \text{N}
$$

This corresponds to a takeoff mass of $35.26 / 9.81 = 3.594$ kg.

{numref}`fig-closure` illustrates this solution graphically. The solid line gives the weight available after empty weight, $W_0 - W_e = (1 - 0.72)\,W_0$, and the dashed line gives the weight required by battery and payload, $W_B + W_P = 0.08524\,W_0 + 6.867$ N. Their intersection determines the takeoff weight.

:::{figure} figures/p33-closure.svg
:label: fig-closure
:alt: Plot of weight in newtons, from 0 to 16, against takeoff weight in newtons, from 0 to 50. A solid line, the weight left after the empty weight, rises from the origin to 14 at a takeoff weight of 50. A dashed line, battery plus payload, starts at the payload weight of 6.867 newtons on the vertical axis and rises more slowly, to about 11 at 50. The lines meet at a dot at a takeoff weight of 35.26 newtons, where both are about 9.9. Left of the dot the dashed line is above the solid line, with the note lighter than this, the battery and the payload do not fit. Right of the dot the solid line is above, with the note heavier than this, weight is left over.
:width: 85%

Weight closure for the example survey aircraft. To the left of the intersection, the aircraft is too light to accommodate its battery and payload; to the right, it is heavier than the mission requires.
:::

Plot this closure diagram for your own aircraft. The angle between the two lines shows sensitivity directly: when their slopes are close, a small shift in either fraction moves the intersection substantially.

## The weight budget

Multiplying takeoff weight by each fraction yields $W_e = 0.72 \times 35.26 = 25.39$ N of empty weight and $W_B = 0.08524 \times 35.26 = 3.006$ N of battery, alongside 6.867 N of payload. {numref}`tbl-weight-budget` and {numref}`fig-weight-budget` present the resulting {term}`weight budget`.

:::{table} Weight budget for the example survey aircraft.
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

Weight budget for the example survey aircraft. Empty weight accounts for nearly three-quarters of takeoff weight.
:::

This budget gives the member responsible for each subsystem a concrete mass allocation: wing, fuselage, tail, landing gear, motor, and electronics share 2.588 kg, while the battery is allocated 0.306 kg.

### One line for each owner

A budget works only when one person is responsible for each line. Divide the empty mass into lines, name the owner of each one, and keep a reserve. {numref}`tbl-owner-budget` does this for the survey aircraft.

:::{table} Budget of the empty mass of the example survey aircraft. The shares are invented.
:label: tbl-owner-budget

| Line | Owner | Share of the empty mass (%) | Mass (g) |
| --- | --- | ---: | ---: |
| Wing, with its spar and mount | Structures | 31.0 | 802 |
| Horizontal and vertical tail | Stability and control | 3.5 | 91 |
| Fuselage, keel, trays, and hatches | Structures | 33.0 | 854 |
| Landing gear | Structures | 6.0 | 155 |
| Motor and propeller | Propulsion | 8.0 | 207 |
| Avionics, servos, and speed controller | Avionics | 8.0 | 207 |
| Cables and connectors | Avionics | 2.0 | 52 |
| Screws, glue, and tape | Manufacturing | 3.5 | 91 |
| Reserve | Weight and balance | 5.0 | 129 |
| **Empty mass** | | **100** | **2,588** |

:::

Choose each share from the best source you have at this point: a datasheet for the parts you can already name, a similar part from an earlier aircraft, or the area of the part times the mass per square meter of its material.

The mass of an aircraft grows during a project, because parts are forgotten and joints are made stronger. The reserve covers that growth. One person controls it, and an owner who needs more than the line allows has to ask for it. Without a reserve, the first line that grows takes the aircraft above its takeoff weight. [Page 8.6](../chapter-8/mass-properties.md#the-budget-of-chapter-3) compares this budget with the finished build-up.

## What a newton of payload costs

In the takeoff weight equation, payload weight is divided by the payload weight fraction. Holding both weight fractions fixed, each additional newton of payload adds

$$
\frac{1}{0.19476} = 5.13\ \text{N}
$$

to takeoff weight. This ratio is the growth factor: extra payload requires more battery and stronger structure, which in turn require still more battery and structure. For this example, adding 100 g to the camera adds $0.1 \times 5.13 = 0.513$ kg to takeoff mass.

The same growth factor applies to any fixed weight that does not scale with aircraft size, such as a second camera or a heavier receiver.

## The battery

Using the battery energy per unit weight from page 3.2, a 3.006 N pack stores $3.006 \times 55{,}046 / 3{,}600 = 45.96$ Wh, whereas the mission consumes $0.06478 \times 35.26 \times 55{,}046 / 3{,}600 = 34.93$ Wh. {numref}`tbl-energy-budget` breaks down how this stored energy is allocated.

:::{table} Battery energy budget for the example survey aircraft (in watt-hours).
:label: tbl-energy-budget

| Use | Energy (Wh) |
| --- | ---: |
| Warm-up | 7.06 |
| Takeoff | 0.71 |
| Climb | 4.58 |
| Cruise out and return | 6.15 |
| Survey lines | 13.69 |
| Turns | 2.74 |
| **Mission total** | **34.93** |
| Unusable reserve (cell protection) | 8.73 |
| Cold-temperature derating | 2.30 |
| **Total stored in pack** | **45.96** |

:::

At flight-day temperature, the pack delivers $45.96 \times 0.95 = 43.66$ Wh, and the mission consumes $43.66 \times 0.80 = 34.93$ Wh of that capacity.

The {term}`energy margin` is the ratio of stored battery energy to mission energy consumption. Here it equals $45.96 / 34.93 = 1.32$, coming entirely from the two capacity factors. State your energy margin and its source; if you add an explicit reserve for headwinds or a go-around, document that value separately.

At 150 Wh/kg, the pack weighs $45.96 / 150 = 0.306$ kg (matching the budget), and at 14.8 V its capacity is $45.96 / 14.8 = 3.11$ Ah. Because commercial packs are sold in discrete capacities, the pack you purchase will be somewhat larger; rerun the sizing estimate with the actual pack weight. The battery must also deliver the current of the motor at full throttle, which is checked below once the power is known.

## The first size of the wing and of the motor

The design point from [page 2.3](../chapter-2/design-point.md) is a wing loading of 112.3 N/m² and a power loading of 0.0724 N/W. Combining these with the estimated takeoff weight gives

$$
S = \frac{35.26}{112.3} = 0.314\ \text{m}^2
\qquad
P = \frac{35.26}{0.0724} = 487\ \text{W}
$$

At an aspect ratio of 6.5, this wing area yields a wingspan of $\sqrt{6.5 \times 0.314} = 1.43$ m. With a combined motor and speed controller efficiency of 0.80, the battery must deliver $487 / 0.80 = 609$ W of electrical power at full throttle.

Chapter 2 assumed an initial mass of 3.8 kg; {numref}`tbl-first-size` compares both sizing results. Because the design point is defined in ratios, it remains unchanged while wing area and power scale directly with weight.

:::{table} Initial sizing comparison for the example survey aircraft using the Chapter 2 mass estimate versus the Chapter 3 weight estimate.
:label: tbl-first-size

| Weight source | Takeoff weight (N) | Wing area, $S$ (m²) | Shaft power, $P$ (W) | Electrical power (W) |
| --- | ---: | ---: | ---: | ---: |
| Chapter 2 mass estimate | 37.28 | 0.332 | 515 | 644 |
| Chapter 3 weight estimate | 35.26 | 0.314 | 487 | 609 |

:::

## Energy or current

The mission sets the energy that the battery must store. The motor sets the current that the battery must deliver. Each one gives a pack size, and the pack must have the larger of the two.

At full throttle the battery delivers 609 W. At 14.8 V that is a current of $609 / 14.8 = 41.1$ A. A battery label gives the highest continuous current as a multiple of the capacity, the {term}`discharge rate`. A pack labeled 30C can deliver a current in amperes up to 30 times its capacity in ampere-hours. The smallest pack that can deliver the current has a capacity of

$$
\frac{41.1}{30} = 1.37\ \text{Ah}
$$

The mission needs 3.11 Ah, so the energy sizes this battery and the current does not.

The result can be the opposite. A pack rated at 10C would need $41.1 / 10 = 4.11$ Ah. That pack stores $4.11 \times 14.8 = 60.8$ Wh and has a mass of $60.8 / 150 = 0.405$ kg, more than the mission needs. Its weight fraction is $0.405 / 3.594 = 0.113$, and the takeoff weight becomes

$$
W_0 = \frac{6.867}{1 - 0.72 - 0.113} = 41.1\ \text{N}
$$

which is 17% more than before. The higher discharge rate of the first pack saves more than half a kilogram of aircraft.

You can see which case applies before you look at any pack. The discharge rate that the aircraft needs is its full-throttle power divided by its stored energy, here $609 / 45.96 = 13.3$ per hour. A pack with a higher rate is sized by energy, and a pack with a lower one by current. A short mission with a powerful motor raises this number. The voltage does not enter it: with more cells the current falls, and the capacity in ampere-hours falls by the same factor.

### How many cells

Packs with the same stored energy have nearly the same mass, whatever their number of cells. The number of cells changes the current. For a power $P_B$ and a stored energy $E_B$, a pack of $N$ cells of 3.7 V has the capacity and the current

$$
C = \frac{E_B}{3.7\,N} \qquad\qquad I = \frac{P_B}{3.7\,N}
$$

{numref}`tbl-cells` compares three packs that store the 45.96 Wh of the example and deliver 609 W.

:::{table} Three packs with the same stored energy for the example survey aircraft. The last two columns are relative to four cells.
:label: tbl-cells

| Cells | Nominal voltage (V) | Capacity (Ah) | Current at full throttle (A) | Heat in the same cables | Speed constant for the same rotation speed |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 11.1 | 4.14 | 54.9 | 1.78 | 1.33 |
| 4 | 14.8 | 3.11 | 41.1 | 1.00 | 1.00 |
| 6 | 22.2 | 2.07 | 27.4 | 0.44 | 0.67 |

:::

**What more cells give.** The cables, the connectors, and the speed controller are sized by the current, so they become lighter. The heat in a given cable is $I^2 R$ and falls with the square of the number of cells. The pack itself gains nothing, because its cells are smaller and their resistance is higher.

**What more cells require.** The motor must change with the voltage. To turn the same propeller at the same rotation speed, its {term}`speed constant` must fall as the voltage rises. A team that keeps the motor and the propeller gets a faster propeller, and the power of a propeller grows with the cube of the rotation speed. From four to six cells the power can rise by a factor of up to $1.5^3 = 3.4$, and that can exceed the limits of the motor, of the speed controller, and of the RFP. The speed controller and the power module must also accept the higher voltage, and a regulator that turns the extra voltage into heat runs hotter ([page 7.3](../chapter-7/power-and-wiring.md)).

Before you choose, look for the motors and the propellers that exist for each number of cells. Chapter 6 matches them.

## Three checks

**Against requirements.** The Chapter 1 compliance matrix specifies a threshold of 4.0 kg and a target of 3.5 kg for flight-ready mass. At 3.594 kg, the aircraft clears the threshold by $4.0 - 3.594 = 0.41$ kg, while exceeding the target by $3.594 - 3.5 = 0.09$ kg.

**Against historical data.** Any team taking its empty weight fraction from the page 3.1 database should confirm that its takeoff weight lies within the historical range of 26 to 85 N. At 35.26 N, the example aircraft falls comfortably inside this range; applying a historical fraction outside its weight range is an extrapolation and must be flagged as such.

**Against sizing inputs.** The mission energy calculation used the design-point wing loading and power loading. If the weight estimate prompts your team to shift the design point, update the battery weight fraction and repeat the weight closure.

## When an assumption changes

{numref}`tbl-weight-sensitivity` repeats the weight calculation while perturbing one input at a time.

:::{table} Sensitivity of takeoff mass for the example survey aircraft to individual input changes.
:label: tbl-weight-sensitivity

| Change | Battery weight fraction | Takeoff mass (kg) | Battery mass (kg) | Change in takeoff mass (%) |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 0.085 | 3.59 | 0.31 | 0 |
| Empty weight fraction lowered to 0.68 | 0.085 | 2.98 | 0.25 | −17 |
| Empty weight fraction raised to 0.76 | 0.085 | 4.52 | 0.39 | +26 |
| Specific energy lowered to 130 Wh/kg | 0.098 | 3.85 | 0.38 | +7 |
| Every lift-to-drag ratio 20% lower | 0.100 | 3.90 | 0.39 | +8 |
| Cold day (0.80 usable temperature factor) | 0.101 | 3.92 | 0.40 | +9 |
| Warm-up increased to 20 takeoffs | 0.102 | 3.94 | 0.40 | +10 |
| Payload increased to 0.80 kg | 0.085 | 4.11 | 0.35 | +14 |

:::

Empty weight fraction moves takeoff mass far more than any other parameter. A shift of 0.04 (modest compared with the historical scatter on page 3.1) alters takeoff mass by −17% or +26%. {numref}`fig-weight-sensitivity` explains this asymmetry: the curve steepens sharply as the remaining payload fraction shrinks.

:::{figure} figures/p33-sensitivity.svg
:label: fig-weight-sensitivity
:alt: Plot of takeoff mass in kilograms, from 0 to 7, against the empty weight fraction, from 0.60 to 0.80. The curve rises from 2.2 kilograms at 0.60 to 6.1 kilograms at 0.80 and gets steeper to the right. Three points are marked: 2.98 kilograms at 0.68, 3.59 kilograms at 0.72, a filled dot, and 4.52 kilograms at 0.76. A dashed horizontal line marks the requirement, 4.0 kilograms or less. The curve crosses it at an empty weight fraction of about 0.74.
:width: 85%

Takeoff mass versus empty weight fraction for the example survey aircraft at a battery weight fraction of 0.085. Because the curve steepens to the right, a step of 0.04 adds more mass than it removes. The filled dot marks the baseline estimate, and open circles mark the low and high bounds from page 3.1.
:::

At the upper empty weight fraction of 0.76, takeoff mass reaches 4.52 kg and misses the 4.0 kg requirement. You can solve directly for the critical fraction that hits the threshold: a mass of 4.0 kg equals $4.0 \times 9.81 = 39.24$ N, giving a payload share of $6.867 / 39.24 = 0.1750$ and a maximum allowable empty weight fraction of

$$
1 - 0.08524 - 0.1750 = 0.740
$$

Empty weight must stay below 0.740 of takeoff weight. The baseline assumption of 0.72 leaves a margin of only 0.02, quantifying exactly how much structural weight growth the requirement can absorb.

Each of the four energy-related changes increases takeoff mass by 7% to 10%. In the payload row, 14% more payload produces a proportional 14% increase in aircraft mass.

## After the first estimate

Repeat this weight estimate as the design matures. Refined drag polars, propeller curves, and motor test data update the battery weight fraction; later, weighing individual components replaces the historical empty weight fraction with a bottom-up buildup.

Preserve this initial estimate along with its assumptions. Comparing the initial estimate against the finished, weighed aircraft shows which assumptions held and which drifted, creating a valuable record for future teams using your aircraft as historical data.

:::{admonition} Your RFP
:class: rfp

The RFP caps maximum takeoff weight at 6 kg, wingspan at 150 cm, and propulsion electrical power at 1000 W. Assignment A3 asks for your aircraft's takeoff weight and weight budget.

- Where do your closure lines intersect, and how much margin remains below the RFP weight limit?
- Combining your takeoff weight with your design point, what wing area, wingspan (at your chosen aspect ratio), and electrical power result? Do all three stay within RFP limits?
- What is your growth factor, and how much takeoff weight does one additional payload cube add?
- What is your battery energy margin, and where does it come from?
- What discharge rate does your aircraft need at full throttle, and does energy or current size your battery?
- How many cells do you use, and what do the cables, the speed controller, and the motor gain or lose with one cell more?
- Who owns each line of your empty mass budget, and who can release the reserve?
- Which assumption shifts your takeoff weight the most, and at what empty weight fraction does your design reach an RFP limit?
:::

:::{important} Summary
- Solve for takeoff weight, allocate it across empty weight, battery, and payload, and compute wing area and shaft power from the design point.
- Document battery energy margin and check takeoff weight against both mission requirements and the historical data range.
- Compare the pack that the mission energy needs with the one that the full-throttle current needs, and compare numbers of cells at the same energy.
- Vary key assumptions one at a time (starting with empty weight fraction), and retain this initial estimate for comparison against the built aircraft.
:::

:::{exercise} For discussion
:label: ex-takeoff-weight

1. In {numref}`fig-closure`, which line shifts when empty weight fraction rises, and which shifts when mission distance increases? In each case, which way does the intersection move?
2. The example survey aircraft could reach its 3.5 kg mass target through lower empty weight, a shorter mission, or a lighter camera. Based on {numref}`tbl-weight-sensitivity`, which option would you investigate first, and what would you ask the customer?
3. A team purchases a battery pack 30% heavier than estimated because it is the next available commercial size. How does this affect takeoff weight, wing area, and flight time?
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-3.html
:label: quiz-chapter-3
:width: 100%
:enumerated: false

Chapter 3 self-check quiz: eight questions, one at a time, with explanations after each answer. Ungraded and unrecorded.
:::

## References

- Gundlach, J. (2012). *Designing Unmanned Aircraft Systems: A Comprehensive Approach*. American Institute of Aeronautics and Astronautics. Chapter 3.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapters 3 and 20.

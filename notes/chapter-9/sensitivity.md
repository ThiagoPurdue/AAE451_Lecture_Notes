---
title: "9.5 Sensitivity and the day of the flight"
short_title: 9.5 Sensitivity
---

Pages 9.1 to 9.4 computed the performance of one aircraft, with one set of inputs, mostly on a standard day. This page finds how far those results move when an input turns out different, and when the day of the flight is worse than planned. The first result shows the team what to measure early, and the second gives the limits of the flight test card. The [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) and the same performance model are used again.

:::{note} Key takeaways
- Stall speed, ground roll, and endurance follow weight, wing area, and air density with simple exponents. Weight has the largest ones: 1/2, 2, and −3/2.
- Derive the exponents and write a prediction before you run the code. A large difference between the two is either an effect the derivation leaves out or an error in an input.
- Compare every change with the margin of the requirement it touches, because a small change can use up a small margin.
- Conditions at the field multiply. Long grass and a used battery may each be acceptable alone and still break a requirement together.
:::

## How the results scale

Take the clean polar of [page 9.1](level-flight.md#closed-form-and-computed-speeds), change one input, and keep all the others. The wing area changes at constant aspect ratio, so $k$ stays the same. {numref}`tbl-exponents` collects the results of four short derivations.

**Stall speed.** From $V_s = \sqrt{2W/(\rho S C_{L_\text{max}})}$, the exponents are 1/2 for the weight and −1/2 for the wing area and the density. The zero-lift drag does not appear.

**Ground roll.** Let $\bar F$ be the mean net force along the roll: thrust minus drag minus rolling friction. Its work over the distance $s$ gives the aircraft its kinetic energy at the liftoff speed of $1.2V_s$:

:::{math}
:label: eq-sn-roll
\bar F\, s = \frac{1}{2}\,\frac{W}{g}\,(1.2 V_s)^2 \quad \Rightarrow \quad s = \frac{1.44\, W^2}{g\,\rho\, S\, C_{L_\text{max}}\,\bar F}
:::

The weight counts twice: it is the mass to accelerate, and it raises the liftoff speed. The density also counts twice for a propeller aircraft. It appears once in [](#eq-sn-roll), and once more because the thrust falls with it. The exponent is −1 at the same net force and close to −2 when the thrust follows the density.

**Rate of climb.** From [](#eq-tc-climb) of [page 9.2](takeoff-climb-turn.md), the rate of climb is $V(T - D)/W$. It is a difference, so it has no single exponent. At $V_y$ the example has 15.59 N of thrust and 3.41 N of drag. The drag takes only 22% of the thrust, so the weight exponent is close to −1, and changes of $C_{D_0}$ or $S$ hardly show. An aircraft with little excess thrust behaves differently: there, a small increase in drag removes a large part of the climb.

**Endurance.** At a constant propulsion efficiency, endurance is inversely proportional to the power $DV$ of [](#eq-lf-power-level) on [page 9.1](level-flight.md). At the lift coefficient of best endurance, where $k C_L^2 = 3 C_{D_0}$, that power is

:::{math}
:label: eq-sn-power
(DV)_\text{min} = W\sqrt{\frac{2W}{\rho S}}\;\frac{4\, C_{D_0}}{\left(3\, C_{D_0}/k\right)^{3/4}} = \frac{4}{3^{3/4}}\,\sqrt{\frac{2}{\rho S}}\;W^{3/2}\, k^{3/4}\, C_{D_0}^{1/4}
:::

When the stall margin sets the speed, as it does for the example, the lift coefficient is fixed at 0.972. The exponents of weight, wing area, and density stay the same. The induced drag coefficient is then $0.0503 \times {0.972}^{2} = 0.0475$, and the exponent of $C_{D_0}$ becomes minus its share of the drag. That share is $0.0369 / (0.0369 + 0.0475) = 0.44$, so the exponent is −0.44 in place of the −1/4 of the table.

:::{table} Exponent, or sign, with which each result changes when one input changes and the others stay the same.
:label: tbl-exponents

| Input | Stall speed | Ground roll | Rate of climb | Endurance at the best speed |
| --- | ---: | ---: | ---: | ---: |
| Weight, $W$ | 1/2 | 2 | about −1 | −3/2 |
| Wing area, $S$ | −1/2 | −1 | small | 1/2 |
| Zero-lift drag, $C_{D_0}$ | 0 | small, + | small, − | −1/4 |
| Air density, $\rho$ | −1/2 | −1 to −2 | + | 1/2 |

:::

**Fixed wing or fixed wing loading.** The table holds for a wing that is decided or built. While the wing is still being sized, a heavier aircraft gets a larger wing with the same $W/S$. Replace $S$ by a quantity proportional to $W$ and the weight exponents change: 0 for the stall speed, 1 for the ground roll, still about −1 for the rate of climb, and −1 for the endurance. The heavier structure then shows as a larger wing, while the stall speed looks unaffected. State which of the two cases you compute before you compare numbers.

### A prediction before the run

Suppose the structure comes out 10% heavier than the 1,908.5 g of [page 8.6](../chapter-8/mass-properties.md). That is 191 g more on an aircraft of 3,591 g, or 5.3% more weight. The wing keeps its area. {numref}`tbl-prediction` compares the prediction from the exponents with the full model.

:::{table} Effect of a structure that is 10% heavier on the example aircraft: predicted with the exponents, and computed with the performance model.
:label: tbl-prediction

| Result | Exponent | Predicted, % | Computed, % |
| --- | ---: | ---: | ---: |
| Stall speed | 1/2 | +2.6 | +2.6 |
| Ground roll | 2 | +10.9 | +12.9 |
| Rate of climb | −1 | −5.1 | −5.8 |
| Endurance | −3/2 | −7.5 | −6.5 |

:::

The signs agree, the sizes are within about two points, and each difference has an explanation. The ground roll grows more than predicted because the heavier aircraft also has more rolling friction and lifts off at a higher speed, where the thrust is lower. The rate of climb falls more because the induced drag grows with the square of the weight. The endurance falls less because the 7.2 W of the avionics do not grow with the weight.

## One input at a time

[Page 4.4](../chapter-4/comparing-designs.md#one-input-at-a-time) gave the rules of a sensitivity study. Change one input by a realistic amount, hold the others, and report several results. {numref}`tbl-perf-sensitivity` applies them to the example, with inputs from five disciplines. The energy is what remains after the survey in the 8 m/s wind of the requirement. {numref}`fig-perf-sensitivity` shows the two results that change most.

:::{table} One change at a time on the example aircraft, at sea level on a standard day, with the ground roll on a nominal pack. Bold values are outside their limit.
:label: tbl-perf-sensitivity

| Change | Stall speed, m/s | Ground roll, m | Rate of climb, m/s | Energy left, Wh | Static margin |
| --- | ---: | ---: | ---: | ---: | ---: |
| Limit | at most 12 | at most 30 | | at least 0 | 0.10 to 0.20 |
| Present design | 11.44 | 24.88 | 6.63 | 1.10 | 0.169 |
| Structure 10% heavier | 11.74 | 28.09 | 6.24 | 0.07 | 0.154 |
| Wing area 10% smaller | **12.06** | 28.06 | 6.64 | 0.82 | **0.201** |
| Zero-lift drag 20% higher | 11.44 | 25.14 | 6.36 | **−2.09** | 0.169 |
| Maximum lift coefficient 1.3 in place of 1.4 | 11.87 | 27.05 | 6.63 | 1.08 | 0.169 |
| Propeller thrust 10% lower at the same shaft power | 11.44 | 28.38 | 5.77 | **−1.92** | 0.169 |
| Usable battery energy 20% lower | 11.44 | 24.88 | 6.63 | **−6.33** | 0.169 |
| Avionics power 50% higher | 11.44 | 24.88 | 6.63 | 0.05 | 0.169 |
| Camera 20 mm farther aft | 11.44 | 24.88 | 6.63 | 1.10 | 0.152 |

:::

:::{figure} figures/p95-sensitivity.svg
:label: fig-perf-sensitivity
:alt: Two bar charts side by side with the same list of eight cases. Left: ground roll, 0 to 35 meters, with a dash-dot line at 30 meters labeled at most 30 meters. All bars are light gold and end before the line: present design, 24.88; battery energy 20% lower, 24.88; zero-lift drag 20% higher, 25.14; propeller thrust 10% lower, 28.38; avionics power 50% higher, 24.88; structure 10% heavier, 28.09; wing area 10% smaller, 28.06; and maximum lift 1.3, not 1.4, 27.05. Right: energy left, minus 7 to 4 watt-hours, with a dash-dot line at zero labeled at least 0. Three bars go left of zero and are white and hatched: battery energy, minus 6.33; zero-lift drag, minus 2.09; propeller thrust, minus 1.92. The others are light gold: present design, 1.10; avionics power, 0.05; structure, 0.07; wing area, 0.82; and maximum lift, 1.08.
:width: 80%

Computed ground roll on a nominal pack and energy left after the survey in an 8 m/s wind, for the present design and seven single changes, ordered by the energy left. No change breaks the takeoff requirement, and three of them break the survey in the wind.
:::

**Read each change against its margin.** The ground roll has 5.12 m of margin, and the energy in the wind has 1.10 Wh, only 3% of the usable energy. The heavier structure adds 3.21 m to the roll, 63% of that margin. It also takes 1.03 Wh, which is 94% of the other margin. If the structure grows, the aircraft misses the energy requirement before the takeoff requirement.

**Find the inputs that matter most.** The usable energy of the battery and the zero-lift drag come first, followed by the thrust of the propeller. The team can measure two of them on the ground: discharge the pack at the current of the survey, and run the static thrust test with the propeller that will fly. The drag can only be measured in the first flights, so keep it conservative until then.

**A row of the table is not a complete design.** The smaller wing in the table keeps the tail, the spar, and the mass of the present one. It shows what the wing area does. To decide on a smaller wing, complete the change as [page 4.4](../chapter-4/comparing-designs.md#completing-the-change) explains, with a smaller tail and a lighter structure.

## A bad day at the field

The aircraft has to meet its requirements on the day it flies. {numref}`tbl-bad-day` takes four conditions that can happen in one season, first one at a time and then together. The used pack has twice the internal resistance and 20% less usable energy; a cold pack does the same on a cold day (page 3.2). The hot field is the one of [page 9.2](takeoff-climb-turn.md#the-conditions-that-move-the-roll).

:::{table} The example aircraft on a bad day. The ground roll and the climb angle through the air at $1.2V_s$ are on a nominal pack; the energy is what remains after the survey without wind. Bold values are outside their limit.
:label: tbl-bad-day

| Condition | Ground roll, m | Climb angle, ° | Energy left, Wh |
| --- | ---: | ---: | ---: |
| Limit | at most 30 | at least 6 | at least 0 |
| Standard day, no wind, short grass | 24.88 | 21.1 | 5.83 |
| Tailwind of 2 m/s | **32.39** | 21.1 | 5.83 |
| Longer grass, $\mu$ = 0.12 in place of 0.08 | 27.24 | 21.1 | 5.83 |
| Used pack | 28.46 | 18.1 | **−2.56** |
| Hot field, 500 m and 35 °C | **31.83** | 18.4 | 7.23 |
| All four together | **52.20** | 15.9 | **−1.04** |

:::

**The effects multiply.** Each condition changes a factor of [](#eq-sn-roll): the speed to gain over the ground, the friction and the thrust in $\bar F$, or the density. The four ratios to the standard day give

$$
1.302 \times 1.095 \times 1.144 \times 1.279 = 2.086, \qquad 2.086 \times 24.88 = 51.9\ \text{m}
$$

close to the 52.20 m of the model. Adding the four increases would give only 45.3 m.

**Find what fails first.** For this aircraft it is the ground roll. The tailwind or the hot field alone breaks it. The longer grass and the used pack are acceptable one by one, but together they give about $1.095 \times 1.144 \times 24.88 = 31.2$ m, which is not. The used pack also ends the survey early. The climb angle never comes near its limit, so nobody needs to spend time on it.

The hot field leaves more energy, because thin air has less parasite drag at the same true airspeed. Do not plan with that gain, because the hot day also gives a longer takeoff.

### Limits for the flight test card

A useful limit is a value that somebody can read at the field: air temperature, wind, battery voltage at rest, and minutes of flight. Compute the limits as a set, with the surface you expect, because they act together. [Page 11.1](../chapter-11/before-the-flight.md#go-or-no-go) uses them for the decision to fly. For a field at 200 m with $\mu$ = 0.12, the team of the example could write:

- The air temperature is at most 30 °C, which is a density altitude of 769 m.
- The tailwind along the runway is at most 1 m/s. With more, the aircraft takes off in the other direction.
- The battery at rest has at least 16.0 V, or 4.0 V per cell.
- The aircraft lands at most 12.5 min after the start of the takeoff. At the mean power of the survey, a used pack has spent its usable energy at that time.

With the first three at their limit at the same moment, the ground roll is 29.8 m. The set holds with almost no margin. If the team relaxes one limit, it has to tighten another one. With a pack at 14.8 V at rest, for example, the same field without any wind gives 31.7 m.

The headwind limit comes from the survey energy of [page 9.3](mission-and-payload.md#the-same-mission-in-wind), and the crosswind limit from the rudder of [page 5.5](../chapter-5/control-surfaces.md). For the temperature and the wind of your field, use a published climate record of the month in which you fly.

:::{admonition} Your RFP
:class: rfp

Assignment A9 asks for the exponents, a sensitivity study, and the limits for the day of the flight.

- What do the exponents predict for your aircraft with a structure that is 10% heavier? Where does the code differ from the prediction, and why?
- Which six changes, from at least five disciplines, could happen to your aircraft, and how large would each one be?
- Which of your requirements has the smallest margin, and which input uses it up first?
- Which of the two most important inputs can you measure on the ground before the first flight, and how?
- What temperature and wind does the climate record give for your field in the month of the flight?
- Which condition, or which combination, breaks a requirement first?
- Which limits go on your flight test card, and does the aircraft still meet its requirements with all of them reached together?
:::

:::{important} Summary
- With the other inputs constant, stall speed goes with $\sqrt{W/(\rho S)}$, ground roll with $W^2/(\rho S \bar F)$, and endurance with $W^{-3/2}\sqrt{\rho S}$. The rate of climb is a difference of thrust and drag and has no single exponent.
- A prediction made with the exponents before the run tests the code, and the differences show which effects the simple derivation leaves out.
- In a sensitivity study, change one input by a realistic amount and compare each effect with the margin of its requirement. For the example, energy in the wind is the smallest margin; battery energy and zero-lift drag matter most.
- Conditions of the day multiply, so two acceptable conditions can be unacceptable together.
- Limits for the flight test card are readings at the field, computed as a set, with all of them reached at the same time.
:::

:::{exercise} For discussion
:label: ex-sensitivity

1. Your aircraft misses the takeoff distance by 5%. Using the exponents, how much weight would you have to remove, or how much wing area would you have to add? Which of the two is easier to obtain after the parts are ordered?
2. A larger battery adds energy and weight. Use the exponent of the endurance to explain why endurance does not double when the battery mass doubles, and why at some battery mass it stops growing.
3. The rate of climb of the example hardly changes with $C_{D_0}$. Describe an aircraft for which it would change a lot, and say what the pilot would notice.
4. The table of the bad day has no row for the crosswind. Which discipline sets that limit, and which result of page 5.5 would you use?
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-9.html
:label: quiz-chapter-9
:width: 100%
:enumerated: false

Quiz on Chapter 9: eight questions, one at a time, with the explanation after each answer. It is not graded and nothing is recorded.
:::

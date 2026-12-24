---
title: "9.3 Mission and payload"
short_title: 9.3 Mission and payload
---

Pages 9.1 and 9.2 evaluated the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft)'s performance one flight condition at a time: level flight, takeoff, climb, and turn. An actual survey mission strings these phases together on a single battery. [Chapter 3](../chapter-3/mission-energy.md) estimated total mission energy before the aircraft was designed, relying on assumed component efficiencies and lift-to-drag ratios. [Page 6.3](../chapter-6/matching.md) replaced those assumed efficiencies with computed battery power for the matched motor and propeller, while keeping Chapter 3's segment durations. This page simulates the mission segment by segment for the built-up aircraft from Chapter 8, using the weight and center of gravity from [page 8.6](../chapter-8/mass-properties.md), the trimmed drag polar from [page 5.4](../chapter-5/trim.md), and the propulsion model from page 6.3. It then determines how much payload the aircraft can carry before a requirement fails.

:::{note} Key takeaways
- A segment-by-segment mission simulation assigns each phase its own airspeed and throttle setting while accounting for avionics draw and internal pack heating. The example aircraft needs 31.29 Wh of its 37.12 Wh usable energy, 1.66 Wh more than on page 6.3, because the energy saved by the faster climb and shorter ground roll is outweighed by the descent, circuit, and avionics.
- At full throttle, battery current exceeds the 30 A continuous rating of the power-module wires. Running warm-up, ground roll, and a full-throttle climb back to back lasts 59.8 s against the one-minute burst rating, leaving virtually no margin; adding a cooling pause before takeoff restores it.
- Wind along the survey lines always increases mission energy even when half the lines are flown downwind, because time lost upwind exceeds time gained downwind. The required 8 m/s wind adds 4.73 Wh and leaves only 1.10 Wh of usable energy.
- Holding the center of gravity fixed, the active limit on payload is the survey in an 8 m/s wind at 0.903 kg, just 0.203 kg above the camera mass, and this limit relies on the computed Oswald efficiency. The 30 m ground roll on a nominal pack follows closely at 0.997 kg.
:::

## The mission, segment by segment

Chapter 3 represented the survey flight as a {term}`mission profile`, assigning each segment a fraction of takeoff weight. A segment-by-segment simulation replaces those fractions with actual flight operating points: for each segment it determines the flight speed, the throttle setting required to hold that speed, and the resulting battery power, then multiplies power by segment duration to obtain energy. The simulation rests on six assumptions:

- **Aircraft.** Total mass is 3.591 kg with the camera installed, giving $W$ = 35.23 N. The built-up {term}`center of gravity` is held at 29.4% of {term}`mean aerodynamic chord`, and aerodynamic drag follows the {term}`trimmed polar` from page 5.4 at that position.
- **Atmosphere.** Sea level on a standard day ($\rho$ = 1.225 kg/m³) in calm air; wind effects are added later on this page.
- **Propulsion.** The matched motor, propeller, and battery pack from page 6.3, holding 14.8 V at the {term}`speed controller` (the reference battery state used on pages 9.1 and 9.2).
- **Battery power.** Evaluated at the cells as the sum of speed-controller input power, the 7.2 W average avionics draw from [page 7.3](../chapter-7/power-and-wiring.md), and internal resistive heating in the pack. The 7.2 W figure represents avionics draw at the regulator outputs and omits the small loss inside the regulators themselves.
- **Airspeeds.** Each segment is flown at a constant airspeed, neglecting accelerations between segments.
- **Throttle closed.** During descent and final glide, only the avionics draw power. Drag from a stopped or windmilling propeller is not modeled; including it would steepen both glides, reducing both glide distance and duration. Omitting propeller drag is slightly optimistic in glide distance and slightly pessimistic in energy.

Total battery power at the cells combines speed-controller input $P_B$ from page 6.3 with avionics power and pack heating:

:::{math}
:label: eq-cells-power
P_\text{bat} = P_B + P_\text{av} + I_B^2 R_\text{pack}, \qquad I_B = \frac{P_B + P_\text{av}}{V_B}
:::

where $P_\text{av}$ = 7.2 W, $V_B$ = 14.8 V at the speed controller, and $R_\text{pack}$ = 0.028 Ω is the pack's internal resistance. {numref}`tbl-mission-segments` lists all ten mission segments.

:::{table} Segment-by-segment survey mission for the example aircraft at sea level in calm air. Battery power is evaluated at the cells, including avionics draw and internal pack heating.
:label: tbl-mission-segments

| Segment | Flight speed (m/s) | Throttle | Time (s) | Battery power (W) | Energy (Wh) |
| --- | ---: | --- | ---: | ---: | ---: |
| Warm-up | 0 | full throttle, at rest | 41.7 | 586.0 | 6.79 |
| Ground roll | 0 to 13.73 | full throttle | 3.05 | 588.9 | 0.50 |
| Climb to 100 m | 19.17 | full throttle | 15.1 | 585.8 | 2.46 |
| Cruise out, 1,500 m | 24 | thrust equals drag | 62.5 | 194.7 | 3.38 |
| Survey lines, 10 of 750 m | 16 | thrust equals drag | 469 | 89.6 | 11.67 |
| Turns, 9 half turns of 40 m | 16 | thrust equals drag at $n$ = 1.194 | 70.7 | 103.3 | 2.03 |
| Cruise back, 1,500 m | 24 | thrust equals drag | 62.5 | 194.7 | 3.38 |
| Descent to 30 m | 14.59 | throttle closed | 55.8 | 7.2 | 0.11 |
| Circuit, 600 m | 14.87 | thrust equals drag | 40.3 | 82.8 | 0.93 |
| Final glide | 14.87 | throttle closed | 23.4 | 7.2 | 0.05 |
| **Whole mission** | | | **843.8** | | **31.29** |

:::

**Warm-up and ground roll.** Chapter 3 budgeted 10 equivalent full-throttle takeoff runs on the ground for preflight checks, taxiing, and aborted starts, giving $10 \times 4.17 = 41.7$ s ([page 3.2](../chapter-3/mission-energy.md)). That duration is retained here because ground checks do not become shorter when the computed ground roll decreases; as noted on page 3.2, your team should replace 41.7 s with your own timed procedure. At static full throttle, the cells deliver 586.0 W. The aircraft then accelerates to liftoff at 1.2 times the built-up stall speed, $1.2 \times 11.44 = 13.73$ m/s, lifting off after 21.4 m and 3.046 s ([page 9.2](takeoff-climb-turn.md)).

**Climb.** The aircraft climbs at full throttle at the best-rate-of-climb speed from page 9.2, 19.17 m/s. With a climb angle of 20.2° and a climb rate of 6.63 m/s, reaching the 100 m survey altitude takes 15.09 s.

**Cruise and survey.** Outbound and return transit legs each cover 1,500 m at the 24 m/s cruise speed. The survey pattern consists of 10 parallel lines of 750 m at 16 m/s, linked by 9 half turns of 40 m radius. Each survey line takes $750 / 16 = 46.88$ s. At 16 m/s, the speed controller draws 81.41 W; adding avionics draw gives a battery current at 14.8 V of

$$
I_B = \frac{81.41 + 7.2}{14.8} = 5.987\ \text{A}
$$

Internal pack heating is $5.987^2 \times 0.028 = 1.004$ W, so the cells supply $81.41 + 7.2 + 1.004 = 89.61$ W and each line consumes $89.61 \times 46.88 / 3600 = 1.167$ Wh. Each 40 m half turn lasts $\pi \times 40 / 16 = 7.854$ s at the load factor of 1.194 from page 9.2, increasing induced drag and raising cell power to 103.31 W (15% above level survey flight). Each turn consumes $103.31 \times 7.854 / 3600 = 0.2254$ Wh.

**Descent.** With throttle closed, the aircraft glides at the {term}`best-glide speed`, where the trimmed polar reaches its maximum lift-to-drag ratio: 14.59 m/s at $L/D$ = 11.58. The sink rate is

$$
\frac{V}{\sqrt{1 + (L/D)^2}} = \frac{14.59}{\sqrt{1 + 11.58^2}} = 1.255\ \text{m/s}
$$

Descending 70 m from survey altitude to circuit height takes $70 / 1.255 = 55.8$ s.

**Circuit and final glide.** Before landing, the aircraft flies a 600 m level circuit at 30 m altitude at the approach speed from [page 5.5](../chapter-5/control-surfaces.md), $1.3 \times 11.44 = 14.87$ m/s; the 600 m path and 30 m height represent a typical small-field traffic pattern chosen for this example. The final glide from 30 m is flown power-off at approach speed, where $L/D$ is 11.57, nearly equal to the maximum value.

In total, the mission lasts 843.8 s (14.1 min) and consumes 31.29 Wh. Usable battery energy equals the stored 48.84 Wh multiplied by Chapter 3's two capacity factors:

$$
0.80 \times 0.95 \times 48.84 = 37.12\ \text{Wh}
$$

leaving $37.12 - 31.29 = 5.83$ Wh remaining at landing.

## Height, power, and state of charge

While {numref}`tbl-mission-segments` summarizes segment totals, a time history shows when energy is consumed and how close the battery approaches its usable floor. This page defines {term}`state of charge` as the fraction of total stored energy remaining in the pack, so usable energy is exhausted when state of charge drops to $1 - 0.80 \times 0.95 = 0.24$, or 24%. Because some tools instead define state of charge on usable energy alone (running from 100% down to 0 at that floor), always state which convention you report.

:::{figure} figures/p93-mission.svg
:label: fig-mission-history
:alt: Three stacked panels against the time from the start of the warm-up, 0 to 15 minutes. Top panel, height in meters from 0 to 120: zero until 0.75 minutes, a climb, labeled climb, to 100 meters at 1.00 minutes, level at 100 meters through the parts labeled cruise out, survey lines and turns, and cruise back until 12.07 minutes, then a ramp down labeled descent to landing to 30 meters at 13.00 minutes, level at 30 meters until 13.67 minutes, and a ramp to the ground at 14.1 minutes. Middle panel, battery power in watts from 0 to 700, one solid step line: 586 watts at full throttle through the warm-up, the ground roll, and the climb until 1.00 minutes, labeled full throttle, 586 watts, 59.8 seconds; 195 watts in the cruise out to 2.04 minutes; steps between 90 and 103 watts in the survey, labeled lines 90 watts, turns 103 watts; 195 watts in the cruise back, labeled cruise, 195 watts; 7.2 watts in the descent; 82.8 watts in the circuit; and 7.2 watts in the final glide, marked throttle closed. Bottom panel, state of charge in percent from 0 to 100: a solid line falling from 100 percent, steeply in the first minute and then steadily, with a dot labeled tenth line done, 45.1 percent at 11.03 minutes and a dot labeled landed, 35.9 percent at 14.1 minutes, both above a dash-dot line at 24 percent labeled usable energy spent, 24 percent.
:width: 80%

Computed mission time history for the example aircraft at sea level in calm air. The first 59.8 s at full throttle consume 31% of total mission energy, and the pack finishes at 35.9%, comfortably above the 24% usable-energy floor. The full-throttle portion is plotted as a single step at its mean power because its three constituent segments differ by less than 1% ({numref}`tbl-mission-segments`).
:::

Three features of {numref}`fig-mission-history` merit attention. First, the ground segments and climb are brief yet energy-intensive, consuming $6.79 + 0.50 + 2.46 = 9.75$ Wh in 59.8 s, or 31% of total mission energy. Second, although survey flight draws the lowest power per second (about 90 W on the lines versus 195 W in cruise), it accounts for the largest share of mission energy, $11.67 + 2.03 = 13.70$ Wh, because lines and turns together last $469 + 70.7 = 539.7$ s. Third, the battery finishes at 35.9% after landing (and 45.1% upon completing the tenth line), staying well above the 24% floor. Expressed as a percentage of usable energy, the pack ends with $5.83 / 37.12 \times 100 = 15.7$% remaining.

## Energy against the earlier estimates

Total mission energy is 1.66 Wh higher than on page 6.3, while individual segments shift by larger amounts. {numref}`tbl-energy-compare` compares all three estimates. For a direct comparison with page 6.3, the rightmost column splits cell energy into speed-controller input (the quantity counted on page 6.3), avionics draw, and internal pack heating.

:::{table} Segment-by-segment mission energy for the example aircraft across the Chapter 3 estimate, the page 6.3 update, and this page. Segment rows in the last column report speed-controller input; avionics and pack heating are listed separately.
:label: tbl-energy-compare

| Segment | Chapter 3 (Wh) | Page 6.3 (Wh) | This page (Wh) |
| --- | ---: | ---: | ---: |
| Warm-up | 7.06 | 6.26 | 6.26 |
| Ground roll | 0.71 | 0.64 | 0.46 |
| Climb | 4.58 | 3.05 | 2.26 |
| Cruise out and back | 6.15 | 6.36 | 6.35 |
| Survey lines | 13.69 | 10.63 | 10.60 |
| Turns | 2.74 | 1.87 | 1.86 |
| Descent to landing | not counted | not counted | 0.84 |
| Avionics | not counted | not counted | 1.69 |
| Heat in the pack | not counted | 0.82 | 0.96 |
| **Whole mission** | **34.93** | **29.63** | **31.29** |

:::

:::{figure} figures/p93-energy.svg
:label: fig-energy-compare
:alt: Horizontal bar chart of the change in energy from page 6.3 to this page, in watt-hours, on an axis from minus 1.0 to plus 2.0 with a vertical line at zero. Light gray bars, from top to bottom: warm-up, 0.00; ground roll, minus 0.18; climb, minus 0.79; cruise out and back, minus 0.01; survey lines, minus 0.03; turns, minus 0.01; descent to landing, new, plus 0.84; avionics, new, plus 1.69; heat in the pack, plus 0.14. Below a separating line, a black bar for the whole mission, plus 1.66.
:width: 85%

Computed change in segment mission energy for the example aircraft (this page minus page 6.3). The faster climb and shorter ground roll save 0.97 Wh, while the newly modeled descent-to-landing and avionics rows add 2.53 Wh, increasing total mission energy by 1.66 Wh.
:::

Four items account for the differences between page 6.3 and this simulation:

**Warm-up is unchanged.** Page 6.3 charged the 41.7 s warm-up from page 3.2 at the static full-throttle speed-controller power of 540 W. Holding that same duration at 540.4 W yields the same 6.26 Wh.

**Ground roll is shorter.** Chapter 3 modeled the ground roll over the full 30 m at constant acceleration to 14.4 m/s, lasting 4.2 s, and page 6.3 kept that duration. The integrated roll from page 9.2 finishes in 3.05 s because actual thrust exceeds Chapter 3's assumption and the built-up aircraft lifts off at 13.73 m/s.

**Climb is faster.** Chapter 3 climbed at liftoff speed along the 6° minimum climb angle, taking 66.4 s to reach 100 m, and page 6.3 retained that duration at partial throttle. Here the aircraft climbs at full throttle in 15.09 s. Both climbs gain the same potential energy, $35.23 \times 100 / 3600 = 0.98$ Wh, but a slow, shallow climb covers a much longer path and works against aerodynamic drag for 66.4 s. Speed-controller energy during climb drops from 3.05 to 2.26 Wh.

**Previously omitted rows appear.** Descent, circuit, and final glide add 0.84 Wh at the speed controller, all consumed during the 82.8 W circuit (only avionics draw power during the two glides). Avionics draw 7.2 W throughout the entire flight, adding $7.2 \times 843.8 / 3600 = 1.69$ Wh; neither Chapter 3 nor page 6.3 included avionics in mission energy. While page 7.3 estimated 1.46 Wh over 731 s airborne, this simulation counts all 843.8 s including warm-up.

Cruise, survey lines, and turns agree with page 6.3 within a few hundredths of a watt-hour because they share the same speeds and durations and the built-up weight nearly matches Chapter 3 ([page 9.4](validation.md)). Relative to page 6.3, the shorter roll and faster climb save

$$
(0.64 - 0.46) + (3.05 - 2.26) = 0.97\ \text{Wh}
$$

whereas the newly modeled segments add $0.84 + 1.69 = 2.53$ Wh and internal pack heating rises by $0.96 - 0.82 = 0.14$ Wh. The savings offset roughly one third of these additions, raising total energy by $31.29 - 29.63 = 1.66$ Wh. Compared with Chapter 3, total energy drops by $34.93 - 31.29 = 3.64$ Wh because page 6.3 had already replaced the low assumed propeller efficiencies.

## The energy left

The 5.83 Wh remaining at landing can be expressed in three practical ways:

**As additional survey lines.** Each additional line-and-turn pair requires $1.167 + 0.2254 = 1.392$ Wh, so usable energy supports

$$
10 + 5.83 / 1.392 = 14.19
$$

survey lines in calm air (14 whole lines).

**As battery mass.** The pack from page 6.3 weighs 326 g at a {term}`specific energy` of 150 Wh/kg. The remaining 5.83/37.12 fraction of usable energy corresponds to $5.83 / 37.12 \times 326 = 51$ g of battery mass. Downsizing the pack would trim that mass, and the lighter aircraft would in turn demand slightly less energy.

**As a wind reserve.** As the wind analysis below shows, an 8 m/s wind consumes 4.73 Wh of this margin, leaving only 1.10 Wh. That 51 g of battery cannot simply be removed. The 24% unusable floor is already protected by the capacity factors and is separate from the 5.83 Wh margin.

## The full-throttle burst

Page 7.3 checked the power-module wires and connectors, which are rated for 30 A continuous and 60 A for bursts under one minute. Under page 6.3's mission timing, ground full-throttle operation lasted $41.7 + 4.2 = 45.9$ s, followed by a partial-throttle climb well below 30 A. Because this simulation climbs at full throttle, the climb now adds to the burst.

Full-throttle battery current reaches 37.2 A during the ground roll and 37.0 A during climb, both exceeding the 30 A continuous rating. Following page 7.3's convention of counting warm-up back to back with takeoff, the combined full-throttle burst lasts

$$
41.7 + 3.05 + 15.09 = 59.8\ \text{s}
$$

which sits only $60 - 59.8 = 0.2$ s below the one-minute burst rating. That leaves effectively no margin: a slightly sluggish acceleration or an extra run-up would exceed the limit. The same constraint caps climb height: after warm-up and ground roll, only $(60 - 41.7 - 3.05) \times 6.63 = 101$ m of climb fit within the minute, barely above the 100 m survey altitude.

This 59.8 s figure is conservative. Page 3.2 defined the 41.7 s warm-up as an energy allowance equivalent to ten full-throttle takeoffs (or a longer run at partial throttle); only full-throttle ground runs count toward the thermal burst, and your timed preflight procedure sets their true length.

Your team can restore burst margin operationally in two ways:

- **Add a pre-takeoff pause.** Allowing the wires to cool between ground checks and takeoff limits the burst to ground roll plus climb, $3.05 + 15.09 = 18.1$ s, enabling a full-throttle climb of up to $(60 - 3.05) \times 6.63 = 378$ m.
- **Climb at partial throttle.** Reducing throttle lowers current below the continuous rating at the cost of a longer climb; Exercise 2 examines the energy penalty.

Either operational control belongs on the preflight checklist alongside a hard rule: limit full throttle to at most one minute at a time, counting the final ground run-up before takeoff.

## The same mission in wind

The wind requirement on [page 1.3](../chapter-1/requirements.md) specifies flying the survey in a steady wind of at least 8 m/s. The mission is re-run with an 8 m/s wind aligned with both transit (headwind outbound) and survey lines (headwind on alternating lines). Turns remain at the same airspeed and duration, neglecting ground-track drift.

Flown into an 8 m/s headwind, a survey line has a ground speed of 8 m/s; flown downwind, its ground speed is 24 m/s. Flying one upwind and one downwind line takes

$$
750 / 8 + 750 / 24 = 125.00\ \text{s}
$$

since $750 / 8 = 93.75$ s and $750 / 24 = 31.25$ s, compared with $2 \times 750 / 16 = 93.75$ s in calm air. The extra time spent battling the headwind exceeds the time saved downwind, while airspeed, battery power, and energy burn rate stay identical in both directions. Transit legs behave the same way. Overall, the 8 m/s wind adds $36.02 - 31.29 = 4.73$ Wh, bringing total mission energy to 36.02 Wh over 16.9 min and leaving $37.12 - 36.02 = 1.10$ Wh.

:::{figure} figures/p93-wind.svg
:label: fig-mission-wind
:alt: State of charge in percent, 0 to 100, against the time from the start of the warm-up in minutes, 0 to 20. A solid black line for calm air falls from 100 percent and ends at a dot labeled calm air, 35.9 percent, at 14.1 minutes. A dashed blue line for an 8 meter per second wind lies on the black line for the first two minutes and then runs a little below it, except for a short stretch where the black line drops steeply and the blue line stays a little above it. The blue line ends at a dot labeled 8 meters per second wind, 26.2 percent, at 16.9 minutes. A dash-dot line at 24 percent is labeled usable energy spent, 24 percent.
:width: 85%

Computed state of charge for the example aircraft over the survey mission in calm air and in the required 8 m/s wind. The wind lengthens every upwind survey line and the outbound transit, leaving the pack at 26.2%, just above the 24% usable floor.
:::

Wind also increases the energy required for each additional survey line. An average line lasts $(93.75 + 31.25) / 2 = 62.50$ s and consumes $62.50 \times 89.61 / 3600 = 1.556$ Wh, bringing a line-and-turn pair to $1.556 + 0.2254 = 1.781$ Wh. Usable energy then supports

$$
10 + 1.10 / 1.781 = 10.62
$$

survey lines, leaving $1.10 / 37.12 \times 100 = 3.0$% of usable energy remaining. The highest steady wind in which all ten lines fit within usable energy is 8.65 m/s, so the example aircraft clears the 8 m/s threshold by a narrow margin while falling short of the 10 m/s target. Because this margin depends directly on computed drag and propeller data, [page 9.4](validation.md) examines its sensitivity to Oswald efficiency and low-rpm propeller losses.

Transit speed offers an operational trade-off. Page 9.1 showed that battery energy per meter of ground distance is minimized at 15.09 m/s in calm air and 18.50 m/s into an 8 m/s headwind. With an 8 m/s tailwind, drawing the tangent from minus 8 m/s on the speed axis gives 13.82 m/s, just above the 13.73 m/s stall-margin floor. In the required 8 m/s wind, flying the transit at 24 m/s consumes 7.61 Wh over 140.6 s:

- **At 15.09 m/s both ways**, transit consumes 6.45 Wh, saving 1.16 Wh.
- **At the optimal airspeed for each leg** (18.50 m/s outbound and 13.82 m/s returning), transit consumes 5.92 Wh, saving 1.69 Wh, or $1.69 / 1.781 = 0.95$ of a survey line in wind.

Either option saves more energy than the 1.10 Wh wind margin, though transit time increases from 140.6 s to 276.4 s or 211.6 s. Because 24 m/s cruise is a requirement from [page 2.3](../chapter-2/design-point.md), slowing the transit is the lowest-cost way to recover energy when time permits, provided you document it as a requirement change.

## The maximum payload

The baseline camera from [page 3.3](../chapter-3/takeoff-weight.md) weighs 0.70 kg, and a customer will naturally ask how much extra payload the aircraft can carry. A payload sweep from 0 to 1.3 kg in 0.1 kg increments (14 points) adds each mass to the 2.8913 kg payload-free mass (battery installed) and recomputes every weight-dependent metric at each point. Each requirement fails at a distinct payload mass, and the lowest of those crossings defines the maximum payload.

The center of gravity is held fixed at its camera-installed value during the sweep, a simplification verified at the end of this section. {numref}`tbl-payload-limits` lists all seven limits in the order encountered; each entry is rounded down so that the reported payload still satisfies its requirement.

:::{table} Payload limit for each weight-dependent requirement of the example aircraft (center of gravity held at the camera-installed position, values rounded down). Baseline camera mass from page 3.3 is 0.70 kg.
:label: tbl-payload-limits

| Limit | Payload at the limit (kg) |
| --- | ---: |
| Survey lines in the 8 m/s wind, at least 10 | 0.903 |
| Ground roll on a nominal pack, at most 30 m | 0.997 |
| Stall speed, at most 12 m/s | 1.061 |
| Mass ready for flight, at most 4.0 kg | 1.108 |
| Lift coefficient in the survey turn, at most 0.972 | 1.195 |
| Survey lines in calm air, at least 10 | 1.83 |
| Climb angle at 1.2 $V_s$ on a nominal pack, at least 6° | 4.2 |

:::

Three of these limits admit closed-form solutions. At fixed airspeed and turn radius, turn lift coefficient scales linearly with weight, so the turn limit reduces to a single division. Similarly, the 12 m/s stall-speed requirement fixes the maximum mass the wing can support at $C_{L_\text{max}}$ = 1.4:

$$
m = \frac{1.225 \times 0.314 \times 1.4 \times 12^2}{2 \times 9.81} = 3.9524\ \text{kg}
$$

yielding a payload limit of $3.9524 - 2.8913 = 1.0611$ kg, or 1.061 kg rounded down. The total mass requirement from page 1.3 gives $4.0 - 2.8913 = 1.1087$ kg (1.108 kg rounded down), and turn lift coefficient reaches the 0.972 stall-margin cap at 1.195 kg. The remaining four limits require numerical root-finding: at each payload mass the sweep re-runs the calm-air and 8 m/s wind missions, integrates the ground roll, and solves the climb equations, then uses bisection to pinpoint each crossing. Two limits lie well beyond the 1.3 kg sweep: calm-air survey lines fail at 1.83 kg, and climb angle fails at 4.2 kg (where total aircraft mass would exceed 7 kg, far above the 4.0 kg limit).

:::{figure} figures/p93-payload.svg
:label: fig-payload-limits
:alt: Six panels against payload in kilograms, 0 to 1.3, each with a dash-dot limit line labeled with its direction and a light gold band from the camera, 0.70 kilograms, to the maximum payload, 0.903 kilograms. Survey lines possible: a solid black curve labeled calm air falls from 17 to 12, above the line labeled at least 10, and a dashed blue curve labeled 8 meters per second wind falls from 13 to 9 and meets the line at a dot labeled maximum, 0.903 kilograms; a label at the left edge of the band reads camera, 0.70 kilograms. Ground roll on a nominal pack in meters rises from 15.1 to 35.9 and meets the line labeled at most 30 meters at a dot labeled ground roll, 0.997 kilograms. Stall speed in meters per second rises from 10.26 to 12.36 and meets the line labeled at most 12 meters per second at a dot labeled stall speed, 1.061 kilograms. Mass ready for flight in kilograms rises from 2.891 to 4.191 and meets the line labeled at most 4.0 kilograms at a dot labeled mass, 1.108 kilograms. Lift coefficient in the turn rises from 0.688 to 0.997 and meets the line labeled at most 0.972 at a dot labeled turn, 1.195 kilograms. Climb angle at 1.2 times the stall speed on a nominal pack, in degrees, falls from about 29 to about 17, above the line labeled at least 6 degrees.
:width: 85%

Weight-dependent performance of the example aircraft versus payload mass (center of gravity fixed). The light gold band spans from the baseline camera to the maximum payload. The 8 m/s wind survey hits its limit first at 0.903 kg, followed by ground roll on a nominal pack at 0.997 kg.
:::

The 8 m/s wind survey requirement sets the maximum payload at 0.903 kg, only 0.203 kg above the baseline camera. Added weight raises the survey lift coefficient and induced drag on every line and turn, quickly consuming the small remaining wind reserve. This limit also depends on the computed Oswald efficiency of 0.973, which page 5.2 flagged as optimistic; [page 9.4](validation.md) shows that even at the top of the typical Oswald efficiency range, the baseline camera itself fails the wind requirement.

Ground roll on a nominal pack (the battery state page 6.3 used for takeoff verification) follows just 0.094 kg higher, at 0.997 kg. Roll distance climbs steeply with mass, from 15.1 m with no payload to 24.9 m with the camera and 28.32 m at maximum payload, because a heavier aircraft both requires a higher liftoff speed and accelerates more slowly. Stall speed follows 0.064 kg behind ground roll, and the total mass cap follows right behind. Having four distinct limits clustered within $1.108 - 0.903 = 0.205$ kg indicates a tightly balanced design with no single weak link to fix: raising the energy limit requires lower survey drag or higher specific energy, adding thrust shortens ground roll only until stall speed intervenes, and enlarging the wing adds structural mass.

A nominal pack (14.8 V open circuit) is a conservative check near the end of usable charge. On the reference battery state, ground roll reaches 30 m at 1.26 kg of payload, and on a full pack at 1.50 kg. Under either of those higher battery states, stall speed (1.061 kg) becomes the second-active limit after wind; because stall speed relies on the still-assumed $C_{L_\text{max}}$ of 1.4, [page 9.4](validation.md) examines how a lower maximum lift coefficient shifts that limit.

Climb performance stays well clear of its constraint. Best rate of climb at $V_y$ decreases from 8.45 m/s with no payload to 6.63 m/s with the camera and 6.22 m/s at maximum payload, where climbing to 100 m takes $100 / 6.22 = 16.1$ s. Climb angle at 1.2 times stall speed with the camera is 21.1° on a nominal pack (25.10° on the reference battery state from page 9.2). Calm-air survey capacity (1.83 kg) also remains distant because 5.83 Wh remain in calm air compared with only 1.10 Wh in wind.

Peak motor power is independent of aircraft weight. On a full pack at full throttle, the motor draws its peak of 638 W against its 750 W rating regardless of payload; adding payload degrades flight performance without overloading the motor.

**Effect of center-of-gravity shift.** Holding the center of gravity fixed is an approximation. Because the payload sits at the camera station ($x$ = 0.277 m from the nose), ahead of the camera-installed center of gravity at $x$ = 0.310 m, adding 0.203 kg shifts the center of gravity forward by 0.8 percentage points of mean aerodynamic chord from 29.4%. Moving forward demands slightly more tail download to trim ([page 5.4](../chapter-5/trim.md)), raising trimmed drag by 0.1% at survey speed while increasing {term}`static margin` to 0.177, still well within the 0.10 to 0.20 band. Holding the center of gravity fixed is mildly optimistic, but the resulting drag error is too small to shift any limit in {numref}`tbl-payload-limits`. That shift would matter for a payload mounted far from the center of gravity, or for payloads lighter than the camera, which move the center of gravity aft toward the no-payload boundary checked on page 8.6.

:::{admonition} Your RFP
:class: rfp

Assignment A9 requires your mission simulation and maximum payload analysis.

- Which mission segments did your Chapter 3 estimate omit (such as descent, circuit, or avionics), and how much energy do they add?
- How many laps or survey lines does your mission require, and what is the final state of charge? State whether you express it relative to stored or usable energy.
- How long is your combined full-throttle burst from the final ground run-up through climb completion, and how does it compare with the burst ratings of your power module, speed controller, and wires? If margin is tight, what operational change will you make?
- What cruise airspeed does your mission simulation use for transit, and does your sizing closure use the same speed?
- What is the highest steady wind in which your aircraft completes the mission on usable energy, and does it meet the threshold and target of your wind requirement?
- Which requirement sets your maximum payload (in whole payload units), and how close are the next two limits? Include every weight-dependent requirement (including wind), sweep payload up to your RFP mass cap, and state the battery state and wind condition for each limit.
- Where is your payload located relative to the center of gravity, and how far does the center of gravity shift between zero payload and maximum payload?
:::

:::{important} Summary
- Simulate the mission segment by segment at each segment's actual speed and throttle setting, computing energy as power times duration with battery power evaluated at the cells: $P_\text{bat} = P_B + P_\text{av} + I_B^2 R_\text{pack}$.
- Retain your timed or budgeted ground run-up duration; it does not shrink with a shorter computed takeoff roll.
- Compare mission energy against earlier estimates segment by segment, because savings in one segment can mask newly added costs elsewhere.
- Report remaining energy as extra survey lines, equivalent battery mass, and wind reserve, and state clearly how state of charge is defined.
- Check the combined full-throttle burst (warm-up, ground roll, and full-throttle climb) against the current ratings of the wires and the speed controller; if margin is tight, resolve it operationally with a pre-takeoff pause or a partial-throttle climb.
- Steady wind along a back-and-forth flight path always increases energy consumption at fixed airspeed because time lost upwind exceeds time gained downwind.
- Maximum payload is set by the lowest payload at which any weight-dependent requirement fails (including wind) under a stated battery state. Round each limit down so the reported payload remains compliant, and hold the center of gravity fixed only after verifying its shift is small.
:::

:::{exercise} For discussion
:label: ex-mission-payload

1. Using {numref}`tbl-mission-segments`, calculate the fraction of total mission energy spent on the ground before liftoff. How would that fraction change if timed preflight checks required only 15 s of full-throttle running?
2. Suppose your aircraft climbs at 1.2 times stall speed at partial throttle, reaching 100 m in 60 s. Without calculating, determine whether climb energy is higher or lower than the full-throttle climb on this page, identify which energy term drives the difference, and state how the slower climb affects the full-throttle burst.
3. Prove that for any steady wind $w$ aligned with the survey lines, flying one upwind and one downwind line of length $L$ at airspeed $V$ takes $2LV/(V^2 - w^2)$, which always exceeds the calm-air duration. What happens as $w$ approaches $V$?
4. Explain, in terms of battery energy per meter over the ground, why best-range airspeed increases in a headwind compared with calm air.
5. A customer wants to carry a 1.0 kg camera while meeting every requirement. Which limits in {numref}`tbl-payload-limits` does that camera violate? Propose two aircraft or operational changes that could meet all limits, and identify which other limits each change tightens.
6. If that 1.0 kg camera were mounted 0.10 m forward of the example's camera station, would static margin stay within the target band? Use the method of page 8.6.
:::

## References

- Gudmundsson, S. (2014). *General Aviation Aircraft Design: Applied Methods and Procedures*. Butterworth-Heinemann.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 17.

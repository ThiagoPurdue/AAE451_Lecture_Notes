---
title: "9.3 Mission and payload"
short_title: 9.3 Mission and payload
---

Pages 9.1 and 9.2 found the performance of the example aircraft one flight condition at a time: level flight, the takeoff, the climb, and the turn. A survey flight strings these conditions together, and one battery has to carry all of them. [Chapter 3](../chapter-3/mission-energy.md) estimated the energy of that flight before the aircraft existed, from assumed efficiencies and lift-to-drag ratios. [Page 6.3](../chapter-6/matching.md) replaced the assumed efficiencies with the computed battery powers of the matched motor and propeller, but kept Chapter 3's segment times. Now we compute the mission segment by segment with the aircraft as it stands at the end of Chapter 8. We use the weight and center of gravity of [page 8.6](../chapter-8/mass-properties.md), the trimmed polar of [page 5.4](../chapter-5/trim.md), and the propulsion model of page 6.3. Then we ask how much payload the aircraft can carry before a requirement fails.

:::{note} Key takeaways
- A segment-by-segment calculation gives each part of the mission its own speed and throttle setting, and it counts the avionics draw and the heat in the pack. The example aircraft needs 31.29 Wh of the 37.12 Wh usable, 1.66 Wh more than page 6.3. The faster climb and the shorter roll save less than the descent, the circuit, and the avionics add.
- At full throttle the battery current is above the 30 A continuous rating of the power-module leads. The warm-up, the ground roll, and a full-throttle climb together last 59.8 s against the one-minute burst rating, which leaves no usable margin. A pause before the takeoff restores it.
- A wind along the survey lines costs energy even though half the lines are flown downwind, because the time lost upwind is larger than the time gained downwind. The 8 m/s wind of the requirement costs 4.73 Wh and leaves only 1.10 Wh.
- With the center of gravity held, the first limit on payload is the survey in the 8 m/s wind of the requirement, at 0.903 kg, only 0.203 kg more than the camera. It rests on the computed Oswald efficiency. The 30 m ground roll on a nominal pack comes next, at 0.997 kg.
:::

## The mission, segment by segment

Chapter 3 described the survey mission as a {term}`mission profile` and gave each segment a fraction of the takeoff weight. A segment-by-segment simulation replaces each fraction with an operating point. In each segment we find the flight speed, the throttle setting that holds that speed, and the battery power. The energy of the segment is the power times the time. We make these assumptions:

- **Aircraft.** Mass 3.591 kg with the camera, so $W$ = 35.23 N. The {term}`center of gravity` of the build-up is held at 29.4% of the {term}`mean aerodynamic chord`, and the drag is the {term}`trimmed polar` of page 5.4 at that center of gravity.
- **Air.** Sea level on a standard day ($\rho$ = 1.225 kg/m³) and no wind. The wind comes later on this page.
- **Propulsion.** The motor, propeller, and pack of page 6.3, with 14.8 V held at the {term}`speed controller`: the reference battery state of pages 9.1 and 9.2.
- **Battery power.** Counted at the cells: the speed controller input, the 7.2 W average avionics draw of [page 7.3](../chapter-7/power-and-wiring.md), and the heat in the pack. The 7.2 W is what the avionics draw from the outputs of their regulators; the small loss inside the regulators is not counted.
- **Speeds.** Each segment is flown at one speed. The accelerations between segments are not modeled.
- **Throttle closed.** In the descent and the final glide only the avionics draw power. The drag of the stopped or windmilling propeller is not modeled. It would steepen both glides, so they would cover less ground in less time: the model is optimistic in glide distance and slightly pessimistic in energy.

The battery power at the cells adds the avionics and the pack heat to the speed controller input $P_B$ of page 6.3:

:::{math}
:label: eq-cells-power
P_\text{bat} = P_B + P_\text{av} + I_B^2 R_\text{pack}, \qquad I_B = \frac{P_B + P_\text{av}}{V_B}
:::

Here $P_\text{av}$ = 7.2 W, $V_B$ = 14.8 V at the speed controller, and $R_\text{pack}$ = 0.028 Ω, the internal resistance of the pack. {numref}`tbl-mission-segments` lists the ten segments of the mission.

:::{table} The survey mission of the example aircraft flown segment by segment at sea level in calm air. Battery power is counted at the cells, so it includes the avionics and the heat in the pack.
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

**Warm-up and ground roll.** Chapter 3 allowed 10 equivalent full-throttle takeoffs on the ground for checks, taxiing, and aborted attempts, $10 \times 4.17 = 41.7$ s ([page 3.2](../chapter-3/mission-energy.md)). We keep that time. The ground checks do not get shorter because the computed roll did, and page 3.2 asks you to replace the 41.7 s with your own timed procedure. At full throttle at rest the cells deliver 586.0 W. The aircraft then lifts off at 1.2 times its stall speed from the build-up, $1.2 \times 11.44 = 13.73$ m/s, after 21.4 m and 3.046 s ([page 9.2](takeoff-climb-turn.md)).

**Climb.** The aircraft climbs at full throttle at the speed for the best rate of climb of page 9.2, 19.17 m/s. The climb angle is 20.2° and the rate of climb 6.63 m/s, so the 100 m survey height takes 15.09 s.

**Cruise and survey.** The transit is 1,500 m each way at the 24 m/s cruise speed. The survey is 10 lines of 750 m at 16 m/s, joined by 9 half turns of 40 m radius. One survey line takes $750 / 16 = 46.88$ s. At 16 m/s the speed controller draws 81.41 W. With the avionics, the battery current at 14.8 V is

$$
I_B = \frac{81.41 + 7.2}{14.8} = 5.987\ \text{A}
$$

The heat in the pack is $5.987^2 \times 0.028 = 1.004$ W. So the cells deliver $81.41 + 7.2 + 1.004 = 89.61$ W, and one line uses $89.61 \times 46.88 / 3600 = 1.167$ Wh. A half turn of 40 m radius takes $\pi \times 40 / 16 = 7.854$ s. The turn needs the load factor 1.194 of page 9.2, so the drag rises and the cells deliver 103.31 W, 15% more than on a line. One turn uses $103.31 \times 7.854 / 3600 = 0.2254$ Wh.

**Descent.** With the throttle closed the aircraft glides at the {term}`best-glide speed`, the speed of the largest lift-to-drag ratio of the trimmed polar: 14.59 m/s at $L/D$ = 11.58. The rate of descent is

$$
\frac{V}{\sqrt{1 + (L/D)^2}} = \frac{14.59}{\sqrt{1 + 11.58^2}} = 1.255\ \text{m/s}
$$

The 70 m descent from the survey height to the circuit height takes $70 / 1.255 = 55.8$ s.

**Circuit and final glide.** Before landing, the aircraft flies a 600 m circuit at 30 m, level, at the approach speed of [page 5.5](../chapter-5/control-surfaces.md), $1.3 \times 11.44 = 14.87$ m/s. The 600 m and the 30 m are a typical pattern for a small field, chosen for this example. The final glide from 30 m is flown at the approach speed with the throttle closed, where the lift-to-drag ratio is 11.57, close to its largest value.

In all, the mission takes 843.8 s, or 14.1 min, and uses 31.29 Wh. The usable energy is the stored 48.84 Wh times Chapter 3's two capacity factors:

$$
0.80 \times 0.95 \times 48.84 = 37.12\ \text{Wh}
$$

So $37.12 - 31.29 = 5.83$ Wh is left at the landing.

## Height, power, and state of charge

A table gives the totals. A time history shows when the energy goes and how close the pack comes to its floor. We track the {term}`state of charge` as the share of the stored energy still in the pack. The usable energy is spent when the state of charge falls to $1 - 0.80 \times 0.95 = 0.24$, or 24%. Some tools count the state of charge on the usable energy instead, from 100% at the start to 0 at that floor, so say which one you report.

:::{figure} figures/p93-mission.svg
:label: fig-mission-history
:alt: Three stacked panels against the time from the start of the warm-up, 0 to 15 minutes. Top panel, height in meters from 0 to 120: zero until 0.75 minutes, a climb, labeled climb, to 100 meters at 1.00 minutes, level at 100 meters through the parts labeled cruise out, survey lines and turns, and cruise back until 12.07 minutes, then a ramp down labeled descent to landing to 30 meters at 13.00 minutes, level at 30 meters until 13.67 minutes, and a ramp to the ground at 14.1 minutes. Middle panel, battery power in watts from 0 to 700, one solid step line: 586 watts at full throttle through the warm-up, the ground roll, and the climb until 1.00 minutes, labeled full throttle, 586 watts, 59.8 seconds; 195 watts in the cruise out to 2.04 minutes; steps between 90 and 103 watts in the survey, labeled lines 90 watts, turns 103 watts; 195 watts in the cruise back, labeled cruise, 195 watts; 7.2 watts in the descent; 82.8 watts in the circuit; and 7.2 watts in the final glide, marked throttle closed. Bottom panel, state of charge in percent from 0 to 100: a solid line falling from 100 percent, steeply in the first minute and then steadily, with a dot labeled tenth line done, 45.1 percent at 11.03 minutes and a dot labeled landed, 35.9 percent at 14.1 minutes, both above a dash-dot line at 24 percent labeled usable energy spent, 24 percent.
:width: 80%

Computed mission time history of the example aircraft at sea level in calm air. The first 59.8 s at full throttle take 31% of the mission energy, and the pack ends at 35.9%, above the 24% floor of the usable energy. The full-throttle part is drawn as one step at its mean power; its three segments differ by less than 1% ({numref}`tbl-mission-segments`).
:::

Three features of {numref}`fig-mission-history` are worth reading. First, the ground segments and the climb are short but expensive. They take $6.79 + 0.50 + 2.46 = 9.75$ Wh in 59.8 s, 31% of the mission energy. Second, the survey is the cheapest flying of the mission per second: about 90 W on the lines against 195 W in cruise. It still takes the largest share, $11.67 + 2.03 = 13.70$ Wh, because the lines and turns together last $469 + 70.7 = 539.7$ s. Third, the pack ends at 35.9% after the landing and at 45.1% when the tenth line is done, both above the 24% floor. Counted on the usable energy, the pack ends at $5.83 / 37.12 \times 100 = 15.7$%.

## Energy against the earlier estimates

The total is 1.66 Wh above page 6.3, and the segments differ more than the total does. {numref}`tbl-energy-compare` compares the three estimates. To compare like with like, this page's column splits each segment's energy at the cells into three parts: the speed controller input (what page 6.3 counted), the avionics, and the heat in the pack.

:::{table} Energy of each mission segment of the example aircraft: the Chapter 3 estimate, the page 6.3 update, and this page. The segment rows of this page are the speed controller input; the avionics and the heat in the pack have their own rows.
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

Computed change in the energy of each mission segment of the example aircraft, this page minus page 6.3. The faster climb and the shorter roll save 0.97 Wh; the descent to landing and the avionics, which page 6.3 did not count, add 2.53 Wh, and the mission needs 1.66 Wh more.
:::

Four rows explain the differences.

**The warm-up is the same.** Page 6.3 charged the 41.7 s of page 3.2 at the static full-throttle power at the speed controller, 540 W. This page holds the same time at 540.4 W, so both give 6.26 Wh.

**The ground roll is shorter.** Chapter 3 took the ground roll as a run over the full 30 m at constant acceleration to 14.4 m/s, which lasts 4.2 s, and page 6.3 kept that time. The integrated roll of page 9.2 lasts 3.05 s for two reasons. The thrust is larger than Chapter 3 assumed, and the built-up aircraft lifts off at 13.73 m/s.

**The climb is faster.** In Chapter 3 the aircraft climbed at the liftoff speed and the 6° minimum angle, taking 66.4 s to reach 100 m; page 6.3 kept that time at partial throttle. Here it climbs at full throttle in 15.09 s. The potential energy gained is the same in both, $35.23 \times 100 / 3600 = 0.98$ Wh. The difference is the drag: a slow, shallow climb flies a longer path and works against the drag for 66.4 s. At the speed controller the climb falls from 3.05 to 2.26 Wh.

**New rows appear.** The descent, the circuit, and the final glide add 0.84 Wh at the speed controller, all of it in the circuit at 82.8 W. In the two glides only the avionics draw power, and they have their own row. The avionics draw 7.2 W for the whole flight, $7.2 \times 843.8 / 3600 = 1.69$ Wh. Neither Chapter 3 nor page 6.3 carried them in the mission energy. Page 7.3 estimated 1.46 Wh over the 731 s in the air; this page counts the whole 843.8 s, the warm-up included.

The cruise, the survey, and the turns agree with page 6.3 within a few hundredths of a watt-hour. They use the same speeds and times, and the weight of the build-up is almost exactly the Chapter 3 estimate ([page 9.4](validation.md)). Against page 6.3, the shorter roll and the faster climb save

$$
(0.64 - 0.46) + (3.05 - 2.26) = 0.97\ \text{Wh}
$$

The new rows add $0.84 + 1.69 = 2.53$ Wh, and the heat in the pack grows by $0.96 - 0.82 = 0.14$ Wh. The savings offset only about a third of the additions, and the total rises by $31.29 - 29.63 = 1.66$ Wh. Against Chapter 3 it falls by $34.93 - 31.29 = 3.64$ Wh, because page 6.3 had already corrected the propeller efficiencies.

## The energy left

Report the 5.83 Wh left at the landing in three ways.

**As survey lines.** A further line and turn cost $1.167 + 0.2254 = 1.392$ Wh. So the usable energy would allow

$$
10 + 5.83 / 1.392 = 14.19
$$

survey lines in calm air, 14 whole lines.

**As battery mass.** The pack of page 6.3 weighs 326 g at a {term}`specific energy` of 150 Wh/kg. The energy left is the share 5.83/37.12 of the usable energy, worth $5.83 / 37.12 \times 326 = 51$ g of battery. A smaller pack would save that mass, and the lighter aircraft would then need a little less energy again.

**As a reserve for wind.** The wind section below shows that the 8 m/s wind of the requirement uses 4.73 Wh of it and leaves 1.10 Wh. The 51 g is not free to remove. The reserve below the usable energy, the 24% floor, is already counted by the capacity factors and is not part of the 5.83 Wh.

## The full-throttle burst

Page 7.3 checked the power-module leads with their connectors, rated for 30 A continuous and 60 A for bursts under one minute. With the timing of page 6.3, full throttle on the ground was $41.7 + 4.2 = 45.9$ s, and the climb drew a partial-throttle current well under 30 A. Here the climb is at full throttle, so it joins the burst.

At full throttle the battery current is 37.2 A in the ground roll and 37.0 A in the climb, both above the 30 A continuous rating. Counted as page 7.3 counted it, with the warm-up run back to back with the takeoff, the full-throttle burst is

$$
41.7 + 3.05 + 15.09 = 59.8\ \text{s}
$$

That is $60 - 59.8 = 0.2$ s under the one-minute rating, which leaves no usable margin: a slow start or one more run-up would exceed it. The same limit caps the climb. After the warm-up and the roll, $(60 - 41.7 - 3.05) \times 6.63 = 101$ m of climb fit inside the minute, just above the 100 m survey height.

The 59.8 s is a conservative bound. Page 3.2 defines the 41.7 s of warm-up as an energy: ten takeoffs at full throttle, or a longer run at partial throttle. Only the full-throttle part of the ground checks counts toward the burst, and your timed procedure says how long it is.

Your team restores the margin in the operation, in one of two ways:

- **A pause before the takeoff.** If the leads cool between the ground checks and the takeoff, the burst is the roll and the climb, $3.05 + 15.09 = 18.1$ s. A full-throttle climb could then reach $(60 - 3.05) \times 6.63 = 378$ m.
- **A partial-throttle climb.** It draws less current and takes longer. Exercise 2 asks what it costs in energy.

Either one goes on the preflight checklist with the rule: full throttle for at most one minute at a time, counting the last ground run before the takeoff.

## The same mission in wind

The wind requirement of [page 1.3](../chapter-1/requirements.md) asks for the survey to be flown in a steady wind of at least 8 m/s. We compute the mission again with an 8 m/s wind along the transit (a headwind on the way out) and along the survey lines (a headwind on every other line). The turns are flown at the same airspeed and take the same time; their drift over the ground is not modeled.

A survey line flown into the wind has a ground speed of 8 m/s, and a line flown downwind has 24 m/s. One line of each takes

$$
750 / 8 + 750 / 24 = 125.00\ \text{s}
$$

because $750 / 8 = 93.75$ s and $750 / 24 = 31.25$ s. In calm air the same two lines take $2 \times 750 / 16 = 93.75$ s. The aircraft spends longer flying into the wind than it saves flying with it, and the airspeed, the power, and therefore the energy per second are the same in both directions. The transit behaves the same way. In all, the wind adds $36.02 - 31.29 = 4.73$ Wh: the mission takes 36.02 Wh and 16.9 min, and leaves $37.12 - 36.02 = 1.10$ Wh.

:::{figure} figures/p93-wind.svg
:label: fig-mission-wind
:alt: State of charge in percent, 0 to 100, against the time from the start of the warm-up in minutes, 0 to 20. A solid black line for calm air falls from 100 percent and ends at a dot labeled calm air, 35.9 percent, at 14.1 minutes. A dashed blue line for an 8 meter per second wind lies on the black line for the first two minutes and then runs a little below it, except for a short stretch where the black line drops steeply and the blue line stays a little above it. The blue line ends at a dot labeled 8 meters per second wind, 26.2 percent, at 16.9 minutes. A dash-dot line at 24 percent is labeled usable energy spent, 24 percent.
:width: 85%

Computed state of charge of the example aircraft over the survey mission in calm air and in the 8 m/s wind of the requirement. The wind stretches every upwind line and the outbound transit, and the pack ends at 26.2%, just above the 24% floor.
:::

In the wind, an extra line also costs more. A line averages $(93.75 + 31.25) / 2 = 62.50$ s, so it uses $62.50 \times 89.61 / 3600 = 1.556$ Wh, and a line with its turn $1.556 + 0.2254 = 1.781$ Wh. The usable energy then allows

$$
10 + 1.10 / 1.781 = 10.62
$$

survey lines. Counted on the usable energy, the pack ends at $1.10 / 37.12 \times 100 = 3.0$%. The highest wind in which the ten lines can still be flown on the usable energy is 8.65 m/s. The example aircraft meets the 8 m/s threshold of the requirement by a small margin, but not its 10 m/s target. That result rests on the computed drag and on the propeller data, and [page 9.4](validation.md) shows how much it depends on the Oswald efficiency and on the propeller at low rotation speed.

The transit offers a choice. Page 9.1 found that the battery energy per meter over the ground is smallest at 15.09 m/s in calm air and at 18.50 m/s into an 8 m/s headwind. With the wind behind, the same tangent drawn from minus 8 m/s on the speed axis gives 13.82 m/s, just above the 13.73 m/s of the stall margin. In the 8 m/s wind of the requirement, the transit at 24 m/s uses 7.61 Wh in 140.6 s:

- **At 15.09 m/s both ways** it uses 6.45 Wh and saves 1.16 Wh.
- **At the best speed of each leg**, 18.50 m/s out and 13.82 m/s back, it uses 5.92 Wh and saves 1.69 Wh, $1.69 / 1.781 = 0.95$ of a survey line in the wind.

Either saving is more than the 1.10 Wh the wind leaves, but the transit then takes 276.4 s or 211.6 s instead of 140.6 s. The 24 m/s cruise speed is a requirement of [page 2.3](../chapter-2/design-point.md). If your team needs energy more than time, the transit speed is the cheapest place to find it. Flying slower changes a requirement, so record it as a change.

## The maximum payload

The camera of [page 3.3](../chapter-3/takeoff-weight.md) is 0.70 kg. A customer will ask how much more the example aircraft can carry. We sweep the payload from 0 to 1.3 kg in 0.1 kg steps, 14 points, and add it to the aircraft without payload, 2.8913 kg with the battery on board. At each point we recompute every result that depends on the weight. Each one meets its limit at some payload, and the smallest of these payloads is the maximum payload.

The center of gravity is held at its value with the camera. That is a simplification, which we check at the end of this section. {numref}`tbl-payload-limits` lists the seven limits in the order they are reached. Each payload in it is rounded down, so that the printed payload still meets its requirement.

:::{table} Payload at each limit of the example aircraft, with the center of gravity held at its value with the camera, each payload rounded down. The camera of page 3.3 is 0.70 kg.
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

Three of the limits have a direct solution. At a fixed speed and turn radius the lift coefficient in the turn is proportional to the weight, so the turn limit is a single division. The stall speed requirement fixes the largest mass the wing can hold at 12 m/s with $C_{L_\text{max}}$ = 1.4:

$$
m = \frac{1.225 \times 0.314 \times 1.4 \times 12^2}{2 \times 9.81} = 3.9524\ \text{kg}
$$

so the payload at the limit is $3.9524 - 2.8913 = 1.0611$ kg, or 1.061 kg rounded down. The mass requirement of page 1.3 gives $4.0 - 2.8913 = 1.1087$ kg, or 1.108 kg rounded down. The turn lift coefficient reaches the stall-margin limit, 0.972, at 1.195 kg. The other four are found numerically. The mission is computed again in the 8 m/s wind and in calm air, the ground roll is integrated, and the climb is solved at each weight. The sweep shows where each curve meets its limit, and a bisection on the payload finds the crossing. Two of the limits lie beyond the 1.3 kg sweep: the survey lines in calm air at 1.83 kg, and the climb angle at 4.2 kg, where the aircraft would weigh more than 7 kg, far past the 4.0 kg mass limit.

:::{figure} figures/p93-payload.svg
:label: fig-payload-limits
:alt: Six panels against payload in kilograms, 0 to 1.3, each with a dash-dot limit line labeled with its direction and a light gold band from the camera, 0.70 kilograms, to the maximum payload, 0.903 kilograms. Survey lines possible: a solid black curve labeled calm air falls from 17 to 12, above the line labeled at least 10, and a dashed blue curve labeled 8 meters per second wind falls from 13 to 9 and meets the line at a dot labeled maximum, 0.903 kilograms; a label at the left edge of the band reads camera, 0.70 kilograms. Ground roll on a nominal pack in meters rises from 15.1 to 35.9 and meets the line labeled at most 30 meters at a dot labeled ground roll, 0.997 kilograms. Stall speed in meters per second rises from 10.26 to 12.36 and meets the line labeled at most 12 meters per second at a dot labeled stall speed, 1.061 kilograms. Mass ready for flight in kilograms rises from 2.891 to 4.191 and meets the line labeled at most 4.0 kilograms at a dot labeled mass, 1.108 kilograms. Lift coefficient in the turn rises from 0.688 to 0.997 and meets the line labeled at most 0.972 at a dot labeled turn, 1.195 kilograms. Climb angle at 1.2 times the stall speed on a nominal pack, in degrees, falls from about 29 to about 17, above the line labeled at least 6 degrees.
:width: 85%

Computed weight-dependent results of the example aircraft against payload, with the center of gravity held. The light gold band runs from the camera to the maximum payload. The survey in the 8 m/s wind reaches its limit first, at 0.903 kg, and the ground roll on a nominal pack follows at 0.997 kg.
:::

The survey in the 8 m/s wind of the requirement sets the maximum payload at 0.903 kg. That is only 0.203 kg more than the camera. A heavier aircraft flies the survey at a higher lift coefficient, so every line and turn costs more energy, and the wind has already taken most of the reserve. The limit rests on the computed Oswald efficiency, 0.973, which page 5.2 calls optimistic. [Page 9.4](validation.md) shows that at the top of the typical range of the Oswald efficiency even the camera alone does not fit the wind requirement.

The ground roll on a nominal pack, the battery state page 6.3 used for the takeoff check, comes next, 0.094 kg later, at 0.997 kg. The roll grows fast with weight: 15.1 m with no payload, 24.9 m with the camera, and 28.32 m at the maximum payload. A heavier aircraft needs a higher liftoff speed and accelerates more slowly toward it. The stall speed limit follows 0.064 kg after the roll, and the mass limit soon after. Four limits within $1.108 - 0.903 = 0.205$ kg of each other leave no single weak point to fix. The first limit is energy: less drag at the survey speed, or more usable energy for the same mass, moves it. More thrust shortens the roll but soon meets the stall speed limit, and a larger wing adds mass.

The nominal pack, 14.8 V open circuit, is a conservative bound near the end of the usable charge. On the reference battery state the roll reaches 30 m at a payload of 1.26 kg, and on a full pack at 1.50 kg. On the other battery states the stall speed limit, 1.061 kg, comes second, after the wind. That limit rests on the maximum lift coefficient of 1.4, which is still an assumption; [page 9.4](validation.md) shows what a lower value would do.

The climb is far from its limit. The rate of climb at $V_y$ falls from 8.45 m/s with no payload to 6.63 m/s with the camera and 6.22 m/s at the maximum payload. There the climb to 100 m takes $100 / 6.22 = 16.1$ s. The climb angle at 1.2 times the stall speed is 21.1° with the camera on a nominal pack; on the reference battery state of page 9.2 it is 25.10°. The survey lines in calm air, at 1.83 kg, are far away too: in calm air 5.83 Wh is left for the extra weight, and in the wind only 1.10 Wh.

The peak motor power does not depend on the weight. On a full pack the motor draws its peak of 638 W against its 750 W limit at full throttle, whatever the payload. A heavier payload costs performance but does not overload the motor.

**The center of gravity.** Holding the center of gravity fixed is the simplification of this sweep. The payload sits at the camera station, $x$ = 0.277 m from the nose, ahead of the center of gravity with the camera at $x$ = 0.310 m. Adding 0.203 kg there moves the center of gravity forward 0.8 percentage points of the mean aerodynamic chord, from 29.4%. A forward center of gravity needs more tail download to trim ([page 5.4](../chapter-5/trim.md)), so the trimmed drag rises. At the survey speed the rise is 0.1%, and the {term}`static margin` grows to 0.177, still inside the band of 0.10 to 0.20. The fixed center of gravity errs on the optimistic side, by an amount too small to move any limit of {numref}`tbl-payload-limits`. The error would matter for a payload far from the center of gravity. It would also matter for a payload lighter than the camera, which moves the center of gravity aft, toward the no-payload value page 8.6 checked against the aft limit.

:::{admonition} Your RFP
:class: rfp

Assignment A9 asks for your mission simulation and your maximum payload.

- Which segments of your mission did your Chapter 3 estimate leave out, such as the descent, the circuit, or the avionics, and how much energy do they add?
- How many laps or survey lines does your mission require, and what is the state of charge at the end of them? Say whether you count it on the stored or on the usable energy.
- How long does your full-throttle burst last, from the last ground run through the end of the climb, and how does it compare with the burst rating of your power module, speed controller, and leads? If the margin is small, what will you change in the operation?
- What cruise speed does your mission calculation use for the transit, and does the closure of your sizing use the same speed?
- What is the highest wind in which your aircraft can still complete the mission on its usable energy, and does it meet the threshold and the target of your wind requirement?
- Which limit sets your maximum payload, counted in whole payload units, and how far behind it are the next two limits? Include every requirement that depends on the weight, the wind case among them. Sweep the payload up to the mass limit of your RFP, and name the battery state and the wind of each limit.
- Where does your payload sit relative to your center of gravity, and how far does the center of gravity move between no payload and the maximum payload?
:::

:::{important} Summary
- Fly the mission segment by segment: each segment at its own speed and throttle setting, the energy as power times time, the battery power counted at the cells with the avionics and the heat in the pack, $P_\text{bat} = P_B + P_\text{av} + I_B^2 R_\text{pack}$.
- Keep the ground running time you timed or assumed. It does not shrink with the computed roll.
- Compare the energy with the earlier estimates segment by segment. Savings in one segment can hide new costs in another.
- Report the energy left as survey lines, as battery mass, and as a reserve for wind, and say how you count the state of charge.
- Check the full-throttle burst against the current rating of the leads and the speed controller, counting the warm-up, the ground roll, and a full-throttle climb together. A burst at its limit is fixed in the operation, with a pause before the takeoff or a partial-throttle climb.
- A wind along the flight path always costs energy at the same airspeed, because the time lost upwind is larger than the time gained downwind.
- The maximum payload is the smallest payload at which any weight-dependent requirement fails, the wind case included, on a stated battery state. Round each limit down, so that the printed payload still meets its requirement. Hold the center of gravity only after checking how far the payload moves it.
:::

:::{exercise} For discussion
:label: ex-mission-payload

1. Using {numref}`tbl-mission-segments`, find the share of the mission energy spent on the ground, before the wheels leave it. How would that share change if your team timed its preflight checks and found that it runs the motor at full throttle for 15 s in all?
2. Your aircraft climbs at 1.2 times the stall speed at partial throttle and reaches 100 m in 60 s. Without computing, say whether its climb energy is larger or smaller than the full-throttle climb of this page, which term of the energy makes the difference, and what the slower climb does to the full-throttle burst.
3. Show that for any wind $w$ along the lines, flying one line upwind and one downwind at airspeed $V$ takes $2LV/(V^2 - w^2)$, and that this is always longer than in calm air. What happens as $w$ approaches $V$?
4. The best-range speed in a headwind is higher than in calm air. Explain why, using the energy per meter over the ground.
5. A customer wants to carry a 1.0 kg camera and still meet every requirement. Which limits of {numref}`tbl-payload-limits` does that camera exceed? Name two changes to the aircraft or to the operation that would make it possible, and say which other limits each change brings closer.
6. If the 1.0 kg camera were mounted 0.10 m ahead of the camera station of the example, would the static margin stay inside the band? Use the method of page 8.6.
:::

## References

- Gudmundsson, S. (2014). *General Aviation Aircraft Design: Applied Methods and Procedures*. Butterworth-Heinemann.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 17.

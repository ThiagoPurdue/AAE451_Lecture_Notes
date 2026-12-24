---
title: "3.2 The energy of the mission"
short_title: 3.2 Mission energy
---

The propulsion battery must store enough energy for the entire mission. This page evaluates mission energy one segment (or phase) at a time and expresses each contribution as a fraction of takeoff weight. Summing these fractions and accounting for unusable battery capacity yields the battery weight fraction needed in [page 3.1](empty-weight.md).

:::{note} Key takeaways
- A battery stores a fixed amount of energy per newton of weight. Watch the units: specific energy in Wh/kg must be converted to J/kg and divided by $g$.
- Each mission segment requires a share of takeoff weight in battery, its segment fraction. In level flight, this equals distance divided by the product of lift-to-drag ratio, propulsion efficiencies, and battery energy per unit weight.
- Lift-to-drag ratio varies across segments; evaluate it at the flight speed of each segment.
- Divide the sum of segment fractions by two capacity factors to account for stored energy that is unavailable in flight.
:::

## From the battery to the thrust

Recall the three-stage propulsion power chain from [page 2.1](../chapter-2/constraint-diagram.md). The battery delivers electrical power $P_B$, the motor and speed controller convert it to shaft power $P = \eta_m P_B$, and the propeller converts shaft power to thrust power $T V = \eta_p P$. Throughout these notes, $\eta_m$ represents the combined efficiency of the motor and speed controller; do not multiply by a separate speed controller efficiency when your motor data already include it.

To produce thrust $T$ at airspeed $V$, the battery must supply

:::{math}
:label: eq-battery-power
P_B = \frac{T\,V}{\eta_p\,\eta_m}
:::

## What a battery stores

:::{prf:definition} Specific energy
:label: def-specific-energy

The {term}`specific energy` $e_B$ of a battery is the energy stored per unit mass, typically quoted in watt-hours per kilogram (Wh/kg).
:::

A pack label specifies nominal voltage and capacity, and a scale gives pack mass. Consider a sample 14.8 V, 3.0 Ah pack with a mass of 0.296 kg. It stores $14.8 \times 3.0 = 44.4$ Wh, giving a specific energy of $44.4 / 0.296 = 150$ Wh/kg. Compute this figure for an actual pack of the type you plan to purchase, including wires and connector.

Because weights in this chapter are forces, the calculation needs energy per unit weight, $\rho_B$. Since one watt-hour equals 3,600 J,

$$
150 \times 3{,}600 = 540{,}000\ \text{J/kg}
\qquad
\rho_B = \frac{540{,}000}{9.81} = 55{,}046\ \text{J/N}
$$

A joule per newton simplifies to a meter: this battery stores enough energy to lift its own weight by 55 km. A battery of weight $W_B$ stores total energy $\rho_B W_B$.

:::{warning} Divide by g
Using specific energy in J/kg alongside weights in newtons produces a battery weight fraction that is 9.81 times too small. Convert to J/N first, and check that every segment fraction below is dimensionless.
:::

## The energy that can be used

Two capacity factors reduce the share of stored energy available in flight:

- **Usable capacity**, $\eta_\text{use}$. Deeply discharging a lithium-polymer pack damages its cells and causes voltage sag near the end of discharge. Standard practice is to size the mission for 80% of rated capacity.
- **Temperature factor**, $\eta_\text{temp}$. A cold pack delivers less usable energy than a warm one (Battery University, 2021). Choose this factor based on expected flight-day temperature.

The worked example uses $\eta_\text{use} = 0.80$ and $\eta_\text{temp} = 0.95$. {numref}`fig-energy-chain` traces 100 Wh from the battery pack to useful thrust work in cruise using the example efficiencies.

:::{figure} figures/p32-energy-chain.svg
:label: fig-energy-chain
:alt: Horizontal bar chart of energy in watt hours for each 100 watt hours stored. Stored in the pack, 100. Available on a cool morning, 95. Used in the mission, 76. At the motor shaft, 60.8. Thrust work in cruise, 44.
:width: 85%

Energy cascade computed with the illustrative values of the example. Out of 100 Wh stored in the pack, less than half becomes thrust work in cruise.
:::

Step by step, $100 \times 0.95 = 95$ Wh remain available on a cool morning, of which $95 \times 0.80 = 76$ Wh are usable for the mission. Passing through the motor and speed controller leaves $76 \times 0.80 = 60.8$ Wh at the motor shaft, and multiplying by cruise propeller efficiency yields $60.8 \times 0.72 = 44$ Wh of thrust work.

## The fraction of one segment

A segment lasting duration $t$ at battery power $P_B$ draws energy $P_B\,t$ from the pack, requiring a battery weight of $P_B\,t / \rho_B$. Dividing by takeoff weight defines the segment fraction $f$. Substituting [](#eq-battery-power) and distance $d = V t$ gives

:::{math}
:label: eq-phase-fraction
f = \frac{P_B\,t}{\rho_B\,W_0} = \frac{T}{W_0}\;\frac{d}{\eta_p\,\eta_m\,\rho_B}
:::

Each segment requires its thrust-to-weight ratio (from the force balances of Chapter 2), distance, and propeller efficiency. The capacity factors are applied once to the total sum:

:::{math}
:label: eq-battery-fraction
\frac{W_B}{W_0} = \frac{f_1 + f_2 + \dots}{\eta_\text{use}\,\eta_\text{temp}}
:::

**Level flight.** Thrust equals drag and lift equals weight, so $T/W_0 = 1/(L/D)$:

:::{math}
:label: eq-f-level
f = \frac{d}{(L/D)\,\eta_p\,\eta_m\,\rho_B}
:::

**Level turn.** Lift equals $n$ times weight, where $n$ is the {term}`load factor` from [page 2.2](../chapter-2/five-constraints.md). Thrust is $n\,W_0/(L/D)$, with $L/D$ evaluated at the turn lift coefficient:

:::{math}
:label: eq-f-turn
f = \frac{n\,d}{(L/D)\,\eta_p\,\eta_m\,\rho_B}
:::

**Climb.** Along a path inclined at angle $\gamma$, thrust balances drag plus the weight component along the path, while lift equals $W_0 \cos\gamma$. Climbing to altitude $h$ at airspeed $V$ takes time $t = h / (V \sin\gamma)$, giving

:::{math}
:label: eq-f-climb
f = \frac{V\,t}{\eta_p\,\eta_m\,\rho_B}\left(\frac{\cos\gamma}{L/D} + \sin\gamma\right)
:::

**Takeoff.** During the ground roll, the motor runs at full throttle with shaft power $P = W_0 / (W/P)$ (using the design-point power loading) and battery power $P/\eta_m$. For a ground roll lasting time $t$,

:::{math}
:label: eq-f-takeoff
f = \frac{t}{\eta_m\,(W/P)\,\rho_B}
:::

Assuming uniform acceleration from rest to liftoff speed $V_\text{TO}$ over ground roll $S_\text{TO}$ gives $t = 2\,S_\text{TO}/V_\text{TO}$. Evaluate this using the maximum ground roll permitted by the requirement.

**Warm-up.** The motor also draws power on the ground during preflight checks, taxiing, and any aborted takeoff attempt. This allowance is modeled as an equivalent number $N$ of full-throttle takeoffs, with its segment fraction set to $N$ times the takeoff fraction (equivalent to a longer run at partial throttle).

**Descent and landing.** These segments require minimal power. Modeling the return leg as level cruise over its entire distance covers their energy.

## The lift-to-drag ratio of each segment

Because {term}`lift-to-drag ratio` varies with airspeed, evaluate it from the {term}`drag polar` of [page 2.2](../chapter-2/five-constraints.md) at the design-point wing loading. In each segment, the lift coefficient is

$$
C_L = \frac{n \cos\gamma}{q}\,\frac{W}{S}
$$

where $q = \tfrac12 \rho V^2$ is dynamic pressure, $n = 1$ outside turns, and $\gamma = 0$ outside climbs. Drag coefficient follows from $C_D = C_{D_0} + k\,C_L^2$, giving $L/D = C_L / C_D$.

:::{warning} Use the lift-to-drag ratio of each segment
Maximum lift-to-drag ratio occurs at only one airspeed. Any segment flown faster or slower operates at a lower $L/D$ and requires more energy. If you apply $(L/D)_\text{max}$ everywhere, note explicitly that the result is only a lower bound on mission energy.
:::

## The mission of the example

The [example survey aircraft](../chapter-1/needs-and-conops.md#example-aircraft) takes off from a farm track, climbs to 100 m, and cruises 1,500 m to the field. Over the field, it flies 10 parallel lines of 750 m spaced 80 m apart, connected by 9 half-turns of 40 m radius ({numref}`fig-survey-pattern`), imaging $10 \times 750 \times 80 = 600{,}000$ m² (60 ha). The return transit is also 1,500 m. {numref}`fig-mission-phases` shows the complete mission profile.

:::{figure} figures/p32-mission-phases.svg
:label: fig-mission-phases
:alt: Mission profile drawn as altitude against distance, with points numbered 0 to 7. From 0 to 1, warm-up and takeoff along the ground. From 1 to 2, climb. From 2 to 3, cruise out at constant altitude. From 3 to 4, survey lines and turns at the same altitude. From 4 to 5, return at the same altitude. From 5 to 6, descent, and from 6 to 7, landing, both drawn with a thin line.
:width: 95%

Mission profile for the example survey aircraft (not to scale). The energy budget explicitly models segments drawn with a thick line; descent and landing are absorbed into the return leg.
:::

:::{figure} figures/p32-survey-pattern.svg
:label: fig-survey-pattern
:alt: Plan view of a shaded rectangular field, 750 meters wide. The flight path enters at the lower left, crosses the field from left to right, makes a half turn outside the field, and crosses back, 10 times in all, moving up the field by 80 meters at each half turn. It leaves at the upper left. A label reads 10 lines 80 m apart, 9 half turns of radius 40 m.
:width: 65%

Plan view of the survey pattern for the example aircraft (to scale). Line spacing equals twice the turn radius, so a single half-turn joins adjacent lines.
:::

Total segment distances are $2 \times 1{,}500 = 3{,}000$ m of cruise, $10 \times 750 = 7{,}500$ m of survey lines, and $9 \times \pi \times 40 = 1{,}131$ m of turns. {numref}`tbl-energy-inputs` lists the remaining illustrative inputs alongside where a team obtains each value.

:::{table} Inputs for the example mission energy estimate (illustrative values).
:label: tbl-energy-inputs

| Input | Symbol | Value | Source |
| --- | --- | ---: | --- |
| Air density | $\rho$ | 1.225 kg/m³ | Flying-site altitude and temperature |
| Survey altitude above field | $h$ | 100 m | Mission profile |
| Cruise airspeed | $V$ | 24 m/s | Chapter 2 requirement |
| Airspeed on survey lines and in turns | $V$ | 16 m/s | Team selection |
| Climb airspeed (liftoff speed) | $V_\text{TO}$ | 14.4 m/s | Page 2.3 |
| Climb angle | $\gamma$ | 6° | Chapter 2 requirement |
| Load factor in turns | $n$ | 1.194 | Page 2.3, from turn radius and airspeed |
| Takeoff ground roll | $S_\text{TO}$ | 30 m | Chapter 2 requirement |
| Wing loading | $W/S$ | 112.3 N/m² | Page 2.3 design point |
| Power loading | $W/P$ | 0.0724 N/W | Page 2.3 design point |
| Zero-lift drag coefficient | $C_{D_0}$ | 0.032 | Page 2.3 |
| Induced drag factor | $k$ | 0.06278 | Page 2.3 |
| Propeller efficiency in cruise | $\eta_p$ | 0.72 | Propeller data at cruise speed and thrust |
| Propeller efficiency on survey lines | $\eta_p$ | 0.60 | Propeller data at survey speed and thrust |
| Propeller efficiency in turns | $\eta_p$ | 0.55 | Propeller data at turn speed and thrust |
| Propeller efficiency in climb | $\eta_p$ | 0.50 | Propeller data at climb speed and thrust |
| Combined motor and speed controller efficiency | $\eta_m$ | 0.80 | Motor and speed controller data |
| Battery specific energy | $e_B$ | 150 Wh/kg | Pack specifications and measured mass |
| Usable capacity factor | $\eta_\text{use}$ | 0.80 | Discharge guideline for battery chemistry |
| Temperature factor | $\eta_\text{temp}$ | 0.95 | Battery performance at flight-day temperature |
| Ground warm-up allowance (equivalent takeoffs) | $N$ | 10 | Ground checkout procedure |

:::

Although survey lines and turns are flown at the same airspeed, their thrust levels differ, leading to different propeller efficiencies. Climbing at the minimum required angle and retaining full transit distance for cruise are both conservative choices.

## The example, segment by segment

{numref}`tbl-ld` lists the lift-to-drag ratio across all four flight conditions, with $C_L$ multiplied by $n = 1.194$ in turns and by $\cos {6}^\circ$ in climb. Each calculation uses the rounded values shown in preceding steps, so carrying full precision throughout may differ in the final digit.

:::{table} Lift-to-drag ratio of the example survey aircraft in each flight condition at a wing loading of 112.3 N/m².
:label: tbl-ld

| Segment | Speed (m/s) | $q$ (Pa) | $C_L$ | $C_D$ | $L/D$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cruise | 24 | 352.8 | 0.3183 | 0.03836 | 8.298 |
| Survey lines | 16 | 156.8 | 0.7162 | 0.06420 | 11.16 |
| Turns | 16 | 156.8 | 0.8551 | 0.07790 | 10.98 |
| Climb | 14.4 | 127.0 | 0.8794 | 0.08055 | 10.92 |

:::

From the formula on page 2.2, the airspeed for maximum lift-to-drag ratio at this wing loading is

$$
\sqrt{\frac{2 \times 112.3}{1.225}\sqrt{\frac{0.06278}{0.032}}} = 16.03\ \text{m/s}
$$

Thus, the survey lines are flown right at $(L/D)_\text{max}$. Cruise is flown considerably faster, reducing $L/D$ to $8.298 / 11.16 = 0.74$ of its peak; using $(L/D)_\text{max}$ in every segment would underestimate cruise energy by roughly one-quarter.

**Cruise out and return,** from [](#eq-f-level):

$$
f = \frac{3{,}000}{8.298 \times 0.72 \times 0.80 \times 55{,}046} = 0.0114
$$

**Survey lines:**

$$
f = \frac{7{,}500}{11.16 \times 0.60 \times 0.80 \times 55{,}046} = 0.0254
$$

**Turns,** from [](#eq-f-turn):

$$
f = \frac{1.194 \times 1{,}131}{10.98 \times 0.55 \times 0.80 \times 55{,}046} = 0.00508
$$

**Climb.** Time to climb to 100 m is

$$
t = \frac{100}{14.4 \times \sin {6}^\circ} = 66.4\ \text{s}
$$

and [](#eq-f-climb) gives

$$
\begin{aligned}
f &= \frac{14.4 \times 66.4}{0.50 \times 0.80 \times 55{,}046}\left(\frac{\cos {6}^\circ}{10.92} + \sin {6}^\circ\right) \\
&= 0.00849
\end{aligned}
$$

**Takeoff.** Ground roll duration is $2 \times 30 / 14.4 = 4.17$ s, and [](#eq-f-takeoff) yields

$$
f = \frac{4.17}{0.80 \times 0.0724 \times 55{,}046} = 0.00131
$$

**Warm-up.** Ten equivalent takeoffs correspond to $10 \times 4.17 = 41.7$ s at full throttle, giving $f = 10 \times 0.00131 = 0.0131$.

## The battery weight fraction

{numref}`tbl-phase-fractions` and {numref}`fig-phase-fractions` summarize all six mission segments.

:::{table} Segment fractions and percentage energy shares for the example survey aircraft.
:label: tbl-phase-fractions

| Segment | Distance or time | Fraction, $f$ | Share (%) |
| --- | ---: | ---: | ---: |
| Warm-up | 41.7 s | 0.0131 | 20 |
| Takeoff | 4.17 s | 0.00131 | 2 |
| Climb | 66.4 s | 0.00849 | 13 |
| Cruise out and return | 3,000 m | 0.0114 | 18 |
| Survey lines | 7,500 m | 0.0254 | 39 |
| Turns | 1,131 m | 0.00508 | 8 |
| **Sum** | | **0.06478** | **100** |

:::

:::{figure} figures/p32-phase-fractions.svg
:label: fig-phase-fractions
:alt: Horizontal bar chart of the six segment fractions, on an axis from 0 to 0.03. Warm-up, 0.0131. Takeoff, 0.00131. Climb, 0.00849. Cruise out and return, 0.0114. Survey lines, 0.0254. Turns, 0.00508.
:width: 85%

Mission segment fractions for the example survey aircraft. Survey lines consume the most energy, while ground warm-up exceeds climb.
:::

Applying both capacity factors in [](#eq-battery-fraction) gives

$$
\frac{W_B}{W_0} = \frac{0.06478}{0.80 \times 0.95} = 0.08524
$$

Three points deserve attention:

- **No takeoff weight was needed.** Every segment used dimensionless ratios (wing loading, power loading, or lift-to-drag ratio). This battery weight fraction holds for any aircraft weight sharing the same design point, drag polar, efficiencies, and mission.
- **Ground warm-up is substantial.** At 20% of total mission energy, warm-up exceeds the climb segment. The equivalent takeoff count remains a rough estimate until you time your actual ground procedure.
- **Total flight time is modest.** Airborne durations are 125 s in cruise, 469 s on survey lines, 71 s in turns, and 66 s in climb, totaling 731 s (about 12 min). Check this total against any mission endurance requirement.

This estimate omits headwinds, go-arounds, and avionics or payload power draw, and applies a single combined motor and speed controller efficiency across all throttle settings. The usable capacity factor absorbs minor unmodeled losses; if any omitted item is large for your mission, add it as an explicit segment.

:::{admonition} Your RFP
:class: rfp

The RFP requires a takeoff within 25 m, a climb to 30 m, and 3 full laps. Assignment A3 asks for the battery weight fraction of your mission, evaluated segment by segment.

- What is the total length of one lap at your flying field, how much of it consists of turns, and at what turn radius?
- At what airspeed will you fly each segment, and what lift-to-drag ratio does your drag polar predict at each speed?
- How long does your motor run on the ground before takeoff, and who on the team can time your procedure?
- What specific energy do candidate commercial packs achieve once wires and connectors are included?
- What flight-day temperature do you anticipate, and what usable capacity fraction will you assume?
:::

:::{important} Summary
- Convert battery specific energy to J/N, then compute each segment fraction from its thrust-to-weight ratio, distance, and efficiencies.
- Evaluate lift-to-drag ratio at each segment's actual flight speed, and include ground warm-up energy.
- Sum all segment fractions and divide by usable capacity and temperature factors to obtain $W_B/W_0$.
:::

:::{exercise} For discussion
:label: ex-mission-energy

1. In the worked example, suppose cruise speed is reduced to match the survey speed. Which rows of {numref}`tbl-phase-fractions` change, and in which direction?
2. A team finds a propeller with higher efficiency in cruise but lower efficiency in climb. Based on the shares in {numref}`tbl-phase-fractions`, is that a favorable trade for the survey aircraft?
3. Computing the battery weight fraction did not require takeoff weight. Which inputs in {numref}`tbl-energy-inputs` would change if takeoff weight came out much higher than expected while keeping the same wing and motor?
:::

## References

- Battery University (2021). *BU-502: Discharging at High and Low Temperatures*. https://batteryuniversity.com/article/bu-502-discharging-at-high-and-low-temperatures
- Gundlach, J. (2012). *Designing Unmanned Aircraft Systems: A Comprehensive Approach*. American Institute of Aeronautics and Astronautics. Chapter 3.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 20.

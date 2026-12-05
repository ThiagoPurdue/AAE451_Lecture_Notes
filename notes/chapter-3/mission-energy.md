---
title: "3.2 The energy of the mission"
short_title: 3.2 Mission energy
---

The battery has to hold the energy of the whole mission. This page computes that energy one segment of the mission profile at a time and writes each result as a fraction of the takeoff weight. The sum, corrected for the part of the battery that cannot be used, is the battery weight fraction that [page 3.1](empty-weight.md) asked for. A segment is also called a phase of the mission.

:::{note} What to take from this page
- A battery stores a fixed energy for each newton of its weight. Check the units: a specific energy in Wh/kg has to be divided by $g$.
- Each segment of the mission needs a share of the takeoff weight in battery, its segment fraction. In level flight it is the distance divided by the lift-to-drag ratio, the two efficiencies, and the energy per unit weight of the battery.
- The lift-to-drag ratio is different in each segment. Compute it at the speed of the segment.
- The sum of the segment fractions is divided by two capacity factors, because a part of the stored energy is not available in flight.
:::

## From the battery to the thrust

The power chain of [page 2.1](../chapter-2/constraint-diagram.md) has three steps. The battery delivers electrical power $P_B$. The motor and the speed controller turn it into shaft power, $P = \eta_m P_B$. The propeller turns the shaft power into thrust power, $T V = \eta_p P$. In these notes $\eta_m$ is the efficiency of the motor and the speed controller together. Do not multiply by a separate speed controller efficiency when your motor data already includes it.

For a thrust $T$ at a speed $V$ the battery has to deliver

:::{math}
:label: eq-battery-power
P_B = \frac{T\,V}{\eta_p\,\eta_m}
:::

## What a battery stores

:::{prf:definition} Specific energy
:label: def-specific-energy

The {term}`specific energy` $e_B$ of a battery is the energy it stores divided by its mass. It is usually given in watt hours per kilogram, Wh/kg.
:::

The label of a pack gives a voltage and a capacity, and a scale gives its mass. Take an invented pack of 14.8 V and 3.0 Ah with a mass of 0.296 kg. It stores $14.8 \times 3.0 = 44.4$ Wh, and its specific energy is $44.4 / 0.296 = 150$ Wh/kg. Compute this number from a pack of the kind you plan to buy, wires and connector included.

The weights of this chapter are forces, so we need the energy per unit weight, $\rho_B$. One watt hour is 3,600 J:

$$
150 \times 3{,}600 = 540{,}000\ \text{J/kg}
\qquad
\rho_B = \frac{540{,}000}{9.81} = 55{,}046\ \text{J/N}
$$

A joule per newton is a meter. This battery stores enough energy to lift its own weight by 55 km. A battery of weight $W_B$ stores the energy $\rho_B W_B$.

:::{warning} Divide by g
A specific energy in J/kg used with a weight in newtons gives a battery weight fraction that is 9.81 times too small. Convert to J/N first, and check that every segment fraction below comes out with no unit.
:::

## The energy that can be used

Two capacity factors reduce the energy that a flight can take from the pack.

- **Usable capacity**, $\eta_\text{use}$. A lithium polymer pack is damaged when it is emptied completely, and its voltage falls near the end of the discharge. A usual rule is to plan the flight on 80% of the capacity.
- **Temperature**, $\eta_\text{temp}$. A cold pack delivers less energy than a warm one (Battery University, 2021). The factor depends on the temperature of the flight day.

The example uses $\eta_\text{use} = 0.80$ and $\eta_\text{temp} = 0.95$. {numref}`fig-energy-chain` follows 100 Wh from the pack to the aircraft in cruise, with the efficiencies of the example.

:::{figure} figures/p32-energy-chain.svg
:label: fig-energy-chain
:alt: Horizontal bar chart of energy in watt hours for each 100 watt hours stored. Stored in the pack, 100. Available on a cool morning, 95. Used in the mission, 76. At the motor shaft, 60.8. Thrust work in cruise, 44.
:width: 85%

Computed with the invented values of the example. Of 100 Wh stored, less than half becomes thrust work in cruise.
:::

The steps are $100 \times 0.95 = 95$ Wh available on a cool morning and $95 \times 0.80 = 76$ Wh used in the mission. Of these, $76 \times 0.80 = 60.8$ Wh reach the motor shaft, and $60.8 \times 0.72 = 44$ Wh become thrust work with the propeller efficiency of the cruise.

## The fraction of one segment

A segment that lasts a time $t$ at a battery power $P_B$ takes the energy $P_B\,t$ from the pack. The battery weight that stores this energy is $P_B\,t / \rho_B$. We divide it by the takeoff weight and call the result the segment fraction, $f$. With [](#eq-battery-power), and with the distance flown $d = V t$:

:::{math}
:label: eq-phase-fraction
f = \frac{P_B\,t}{\rho_B\,W_0} = \frac{T}{W_0}\;\frac{d}{\eta_p\,\eta_m\,\rho_B}
:::

Each segment needs its thrust-to-weight ratio, its distance, and its propeller efficiency. The thrust-to-weight ratios come from the force balances of Chapter 2. The capacity factors are applied once, to the sum:

:::{math}
:label: eq-battery-fraction
\frac{W_B}{W_0} = \frac{f_1 + f_2 + \dots}{\eta_\text{use}\,\eta_\text{temp}}
:::

**Level flight.** The thrust equals the drag and the lift equals the weight, so $T/W_0 = 1/(L/D)$:

:::{math}
:label: eq-f-level
f = \frac{d}{(L/D)\,\eta_p\,\eta_m\,\rho_B}
:::

**Level turn.** The lift is $n$ times the weight, where $n$ is the {term}`load factor` of [page 2.2](../chapter-2/five-constraints.md). The thrust is $n\,W_0/(L/D)$, with the lift-to-drag ratio at the lift coefficient of the turn:

:::{math}
:label: eq-f-turn
f = \frac{n\,d}{(L/D)\,\eta_p\,\eta_m\,\rho_B}
:::

**Climb.** On a path that rises at the angle $\gamma$, the thrust balances the drag and a part of the weight, and the lift is $W_0 \cos\gamma$. A climb to the height $h$ at the speed $V$ takes the time $t = h / (V \sin\gamma)$:

:::{math}
:label: eq-f-climb
f = \frac{V\,t}{\eta_p\,\eta_m\,\rho_B}\left(\frac{\cos\gamma}{L/D} + \sin\gamma\right)
:::

**Takeoff.** The motor runs at full throttle. Its shaft power is $P = W_0 / (W/P)$, with the power loading of the design point, and the battery delivers $P/\eta_m$. For a ground roll that lasts the time $t$,

:::{math}
:label: eq-f-takeoff
f = \frac{t}{\eta_m\,(W/P)\,\rho_B}
:::

If the aircraft accelerates evenly from rest to the liftoff speed $V_\text{TO}$ over the ground roll $S_\text{TO}$, the time is $t = 2\,S_\text{TO}/V_\text{TO}$. We use the ground roll of the requirement, the longest one allowed.

**Warm-up.** The motor also runs on the ground before the takeoff, for the control check, the taxi, and a takeoff that is stopped and started again. We count this as a number $N$ of takeoffs at full throttle, so its fraction is $N$ times that of the takeoff. A longer run at part throttle takes the same energy.

**Descent and landing.** These take little power. We count the return as level cruise over its whole distance and add nothing for them.

## The lift-to-drag ratio of each segment

The {term}`lift-to-drag ratio` changes with the speed. We compute it from the {term}`drag polar` of [page 2.2](../chapter-2/five-constraints.md) at the wing loading of the design point. In each segment the lift coefficient is

$$
C_L = \frac{n \cos\gamma}{q}\,\frac{W}{S}
$$

Here $q = \tfrac12 \rho V^2$ is the dynamic pressure, $n = 1$ outside the turn, and $\gamma = 0$ outside the climb. The drag coefficient is $C_D = C_{D_0} + k\,C_L^2$, and $L/D = C_L / C_D$.

:::{warning} Use the lift-to-drag ratio of each segment
The maximum lift-to-drag ratio belongs to one speed. A segment flown faster or slower has a lower ratio, and its energy is higher. If you use the maximum everywhere, say that the result is the lowest energy the mission could need.
:::

## The mission of the example

The invented survey aircraft takes off from a farm track, climbs to 100 m, and flies 1,500 m to the field. There it flies 10 parallel lines of 750 m, 80 m apart, joined by 9 half turns of 40 m radius ({numref}`fig-survey-pattern`). It photographs $10 \times 750 \times 80 = 600{,}000$ m², which is 60 ha. The return is also taken as 1,500 m. {numref}`fig-mission-phases` shows the profile.

:::{figure} figures/p32-mission-phases.svg
:label: fig-mission-phases
:alt: Mission profile drawn as altitude against distance, with points numbered 0 to 7. From 0 to 1, warm-up and takeoff along the ground. From 1 to 2, climb. From 2 to 3, cruise out at constant altitude. From 3 to 4, survey lines and turns at the same altitude. From 4 to 5, return at the same altitude. From 5 to 6, descent, and from 6 to 7, landing, both drawn with a thin line.
:width: 95%

Schematic of the mission of the invented survey aircraft, not to scale. The estimate counts the segments drawn with a thick line. The descent and the landing are counted inside the return.
:::

:::{figure} figures/p32-survey-pattern.svg
:label: fig-survey-pattern
:alt: Plan view of a shaded rectangular field, 750 meters wide. The flight path enters at the lower left, crosses the field from left to right, makes a half turn outside the field, and crosses back, 10 times in all, moving up the field by 80 meters at each half turn. It leaves at the upper left. A label reads 10 lines 80 m apart, 9 half turns of radius 40 m.
:width: 65%

The survey of the invented survey aircraft seen from above, to scale. The spacing of the lines is twice the turn radius, so one half turn joins two lines.
:::

The distances are $2 \times 1{,}500 = 3{,}000$ m of cruise, $10 \times 750 = 7{,}500$ m of survey lines, and $9 \times \pi \times 40 = 1{,}131$ m of turns. {numref}`tbl-energy-inputs` lists the other inputs. Every value is invented, and the last column says where a team gets its own.

:::{table} Inputs of the energy estimate of the example. Every value is invented.
:label: tbl-energy-inputs

| Input | Symbol | Value | Where a team gets it |
| --- | --- | ---: | --- |
| Air density | $\rho$ | 1.225 kg/m³ | Altitude and temperature of the flying site |
| Height of the survey above the field | $h$ | 100 m | Mission |
| Speed in cruise | $V$ | 24 m/s | Requirement of Chapter 2 |
| Speed on the survey lines and in the turns | $V$ | 16 m/s | Choice of the team |
| Speed in the climb, the liftoff speed | $V_\text{TO}$ | 14.4 m/s | Page 2.3 |
| Climb angle | $\gamma$ | 6° | Requirement of Chapter 2 |
| Load factor in the turns | $n$ | 1.194 | Page 2.3, from the radius and the speed |
| Takeoff ground roll | $S_\text{TO}$ | 30 m | Requirement of Chapter 2 |
| Wing loading | $W/S$ | 112.3 N/m² | Design point of page 2.3 |
| Power loading | $W/P$ | 0.0724 N/W | Design point of page 2.3 |
| Zero-lift drag coefficient | $C_{D_0}$ | 0.032 | Page 2.3 |
| Induced drag factor | $k$ | 0.06278 | Page 2.3 |
| Propeller efficiency in cruise | $\eta_p$ | 0.72 | Propeller data at that speed and thrust |
| Propeller efficiency on the survey lines | $\eta_p$ | 0.60 | Propeller data at that speed and thrust |
| Propeller efficiency in the turns | $\eta_p$ | 0.55 | Propeller data at that speed and thrust |
| Propeller efficiency in the climb | $\eta_p$ | 0.50 | Propeller data at that speed and thrust |
| Efficiency of the motor and the speed controller together | $\eta_m$ | 0.80 | Motor and speed controller data |
| Specific energy of the battery | $e_B$ | 150 Wh/kg | Label and mass of a pack |
| Usable capacity | $\eta_\text{use}$ | 0.80 | Rule for the battery type |
| Temperature factor | $\eta_\text{temp}$ | 0.95 | Battery data at the temperature of the flight day |
| Warm-up, in takeoffs | $N$ | 10 | Procedure on the ground |

:::

The survey lines and the turns are flown at the same speed with different thrust, so their propeller efficiencies differ. The example climbs at the angle of the requirement and does not take the ground distance of the climb off the cruise. Both choices are on the careful side.

## The example, segment by segment

{numref}`tbl-ld` gives the lift-to-drag ratio of the four flight conditions. In the turn the lift coefficient is multiplied by $n = 1.194$, and in the climb by $\cos {6}^\circ$. Each step uses the rounded values printed before it, so a result worked with more digits can differ in its last digit.

:::{table} Lift-to-drag ratio of the invented survey aircraft in each flight condition, at a wing loading of 112.3 N/m².
:label: tbl-ld

| Segment | Speed (m/s) | $q$ (Pa) | $C_L$ | $C_D$ | $L/D$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cruise | 24 | 352.8 | 0.3183 | 0.03836 | 8.298 |
| Survey lines | 16 | 156.8 | 0.7162 | 0.06420 | 11.16 |
| Turns | 16 | 156.8 | 0.8551 | 0.07790 | 10.98 |
| Climb | 14.4 | 127.0 | 0.8794 | 0.08055 | 10.92 |

:::

With the formula of page 2.2, the speed of the maximum lift-to-drag ratio at this wing loading is

$$
\sqrt{\frac{2 \times 112.3}{1.225}\sqrt{\frac{0.06278}{0.032}}} = 16.03\ \text{m/s}
$$

so the survey lines are flown at the maximum. The cruise is flown much faster, and its ratio is $8.298 / 11.16 = 0.74$ of that. With the maximum ratio in every segment, the cruise energy would come out a quarter too low.

**Cruise out and return,** with [](#eq-f-level):

$$
f = \frac{3{,}000}{8.298 \times 0.72 \times 0.80 \times 55{,}046} = 0.0114
$$

**Survey lines:**

$$
f = \frac{7{,}500}{11.16 \times 0.60 \times 0.80 \times 55{,}046} = 0.0254
$$

**Turns,** with [](#eq-f-turn):

$$
f = \frac{1.194 \times 1{,}131}{10.98 \times 0.55 \times 0.80 \times 55{,}046} = 0.00508
$$

**Climb.** The time to 100 m is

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

**Takeoff.** The ground roll lasts $2 \times 30 / 14.4 = 4.17$ s, and [](#eq-f-takeoff) gives

$$
f = \frac{4.17}{0.80 \times 0.0724 \times 55{,}046} = 0.00131
$$

**Warm-up.** Ten takeoffs are $10 \times 4.17 = 41.7$ s at full throttle, and $f = 10 \times 0.00131 = 0.0131$.

## The battery weight fraction

{numref}`tbl-phase-fractions` and {numref}`fig-phase-fractions` collect the six segments.

:::{table} Segment fractions of the invented survey aircraft, and the share of each segment in the sum.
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

Computed for the invented survey aircraft. The survey lines take the most energy, and the warm-up takes more than the climb.
:::

With the two capacity factors, [](#eq-battery-fraction) gives

$$
\frac{W_B}{W_0} = \frac{0.06478}{0.80 \times 0.95} = 0.08524
$$

Three remarks on this result.

- **No weight was needed.** Every segment used a ratio: the wing loading, the power loading, or a lift-to-drag ratio. The fraction holds for an aircraft of any weight with this design point, this drag polar, these efficiencies, and this mission.
- **The warm-up is large.** It is 20% of the sum, more than the climb. The number of takeoffs it stands for is a guess until you have timed your own procedure.
- **The flight is short.** The times in the air are 125 s of cruise, 469 s on the survey lines, 71 s in the turns, and 66 s of climb. That is 731 s, about 12 min. Check it against the flight time the mission asks for.

The estimate leaves out the wind, a second approach to the runway, and the power of the avionics and the payload. It also uses one efficiency for the motor and the speed controller at every throttle setting. The usable capacity factor covers a part of these. If one of them is large in your mission, add it as a segment.

:::{admonition} Your RFP
:class: rfp

The RFP asks for a takeoff within 25 m, a climb to 30 m, and 3 full laps. Assignment A3 asks for the battery weight fraction of your mission, segment by segment.

- What is the length of one lap at your flying field? How much of it is flown in turns, and at what radius?
- At what speed do you fly each segment, and what is the lift-to-drag ratio of your drag polar at that speed?
- How long does your motor run on the ground before a takeoff? Who on the team can time it?
- What specific energy do the packs you can buy reach, with their wires and connector?
- What temperature do you expect on the flight day, and what share of the capacity do you plan to use?
:::

:::{important} Summary
- Convert the specific energy of the battery to joules per newton, and compute the fraction of each segment from its thrust-to-weight ratio, its distance, and its efficiencies.
- Use the lift-to-drag ratio of each flight condition, and count the time the motor runs on the ground.
- Add the segment fractions and divide by the usable capacity and the temperature factor.
:::

:::{exercise} For discussion
:label: ex-mission-energy

1. In the example the cruise speed is lowered to the survey speed. Which rows of {numref}`tbl-phase-fractions` change, and in which direction?
2. A team finds a propeller with a higher efficiency in cruise and a lower one in the climb. With the shares of {numref}`tbl-phase-fractions`, is that a good exchange for the survey aircraft?
3. The battery weight fraction did not need the takeoff weight. Which inputs of {numref}`tbl-energy-inputs` would change if the takeoff weight came out much higher than expected with the same wing and motor?
:::

## References

- Battery University (2021). *BU-502: Discharging at High and Low Temperatures*. https://batteryuniversity.com/article/bu-502-discharging-at-high-and-low-temperatures
- Gundlach, J. (2012). *Designing Unmanned Aircraft Systems: A Comprehensive Approach*. American Institute of Aeronautics and Astronautics. Chapter 3.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 20.

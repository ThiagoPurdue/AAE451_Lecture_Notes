---
title: "9.1 Level flight: drag, power, endurance, and range"
short_title: 9.1 Level flight
---

Chapters 2 to 7 sized the example aircraft with assumed or estimated numbers. [Chapter 8](../chapter-8/mass-properties.md) then built it up part by part: 3.591 kg with the camera on board, and the center of gravity at 29.4% of the {term}`mean aerodynamic chord`. This chapter asks what that aircraft can do.

On this page we compute its level-flight speeds, its {term}`endurance`, and its {term}`range`. [Page 9.2](takeoff-climb-turn.md) covers the takeoff, the climb, and the turns. [Page 9.3](mission-and-payload.md) computes the survey mission and the maximum payload. [Page 9.4](validation.md) compares every result with the requirements of [Chapter 1](../chapter-1/requirements.md) and [Chapter 2](../chapter-2/five-constraints.md) and with the assumptions made along the way.

:::{note} Key takeaways
- Every performance number comes from two models that must agree: the airframe gives the drag, and the propulsion gives the thrust and the battery power it costs.
- Count the power at the battery. At the cruise speed the cells deliver 1.73 times the power the airframe needs, and the factor changes with speed.
- The stall margin sets the endurance speed. The speed of least power is below 1.2 times the stall speed, so the aircraft flies at that limit.
- The best range is where a line from the origin touches the battery power curve. In a headwind the line starts at the wind speed.
- Full throttle is a burst of under one minute. The power-module leads, not the motor, set that limit.
:::

## The aircraft analyzed

We analyze the example aircraft exactly as [page 8.6](../chapter-8/mass-properties.md) left it, with the camera on board. Two models meet in every number on this page.

- **The airframe model** gives the drag in level flight. It is the {term}`trimmed polar` of [page 5.4](../chapter-5/trim.md), evaluated at the center of gravity of the build-up: the {term}`clean polar` of [page 5.2](../chapter-5/drag-buildup.md) plus the {term}`trim drag` of the tail load.
- **The propulsion model** gives the thrust and the electrical power. It is the {term}`operating point` of [page 6.3](../chapter-6/matching.md): the torque balance of the motor and the propeller at a given airspeed and {term}`throttle setting`, with the pack and the {term}`speed controller` of [page 6.2](../chapter-6/motor-and-battery.md).

A level-flight point is where the two agree: the thrust the propulsion delivers equals the drag the airframe needs. {numref}`tbl-lf-state` lists every input. Nothing in it is new; each value comes from the page named in the last column.

:::{table} The state of the example aircraft analyzed in this chapter, with the page each value comes from.
:label: tbl-lf-state

| Quantity | Symbol | Value | From |
| --- | --- | ---: | --- |
| Mass, camera on board | $M$ | 3.591 kg | page 8.6 |
| Weight | $W$ | 35.23 N | page 8.6 |
| Center of gravity, fraction of the mean aerodynamic chord | $\bar x_\text{cg}$ | 0.294 | page 8.6 |
| Wing area | $S$ | 0.314 m² | page 5.1 |
| Maximum lift coefficient | $C_{L_\text{max}}$ | 1.4 | page 2.3 |
| Zero-lift drag coefficient | $C_{D_0}$ | 0.0369 | page 5.2 |
| Induced drag factor | $k$ | 0.0503 | page 5.2 |
| Propeller diameter and pitch | | 11 × 8.5 in | page 6.1 |
| Motor torque constant, fitted | $K_t$ | 0.01291 N·m/A | page 6.2 |
| Speed constant of the fit (datasheet) | $K_v$ | 740 rpm/V (760 rpm/V) | page 6.2 |
| Drive resistance, fitted | $R$ | 0.0582 Ω | page 6.2 |
| No-load current | $I_0$ | 1.1 A | page 6.2 |
| Battery cells and capacity | | 4, 3.3 Ah | page 6.2 |
| Pack resistance | $R_\text{pack}$ | 0.028 Ω | page 6.2 |
| Nominal and full voltage | | 14.8 V, 16.8 V | page 6.2 |
| Stored energy | $E_\text{pack}$ | 48.84 Wh | page 6.3 |
| Average avionics power | $P_\text{av}$ | 7.2 W | page 7.3 |
| Air density, sea level | $\rho$ | 1.225 kg/m³ | page 2.3 |
:::

The motor values are those page 6.2 fitted to the bench data. The fitted $K_t$ corresponds to a speed constant of 740 rpm/V, and the model uses it; the datasheet value, 760 rpm/V, is given for reference only.

The weight is $3.591 \times 9.81 = 35.23$ N, and the stall speed of the built-up aircraft follows from it:

:::{math}
:label: eq-lf-stall
V_s = \sqrt{\frac{2W}{\rho\, S\, C_{L_\text{max}}}} = \sqrt{\frac{2 \times 35.23}{1.225 \times 0.314 \times 1.4}} = 11.44\ \text{m/s}
:::

This is below the 12 m/s requirement of Chapter 2. Notice that Chapters 2 and 6 used the requirement itself as the stall speed, because no aircraft existed yet. From here on we use the stall speed of the build-up.

:::{prf:definition} Stall margin
:label: def-stall-margin

The {term}`stall margin` of this chapter is a lower limit on every quoted speed: no speed is quoted below $1.2V_s$, the liftoff-to-stall speed ratio of [page 2.3](../chapter-2/design-point.md). In level flight that speed is $1.2 \times 11.44 = 13.73$ m/s. In a turn or a climb, where the lift differs from the weight, the same margin limits the lift coefficient to $C_{L_\text{max}}$ divided by $1.2^2 = 1.44$, that is $1.4 / 1.44 = 0.972$. We call this value the **stall-margin limit**.
:::

A speed below the stall margin is too slow to quote. The figures shade the speeds below $1.2V_s$.

The electrical state needs one more choice, the **battery state**: the voltage at the speed controller. This chapter uses three battery states, each with one name.

- **The reference battery state** holds 14.8 V at the speed controller, the state page 6.3 used for its performance curves. Holding that voltage at full throttle takes a pack early in its discharge ([page 6.2](../chapter-6/motor-and-battery.md)). Every number in this chapter is at the reference battery state unless it names another.
- **A full pack** is 16.8 V open circuit, less the voltage drop across its 0.028 Ω resistance: the start of a flight.
- **A nominal pack** is 14.8 V open circuit, 3.7 V per cell, with the same drop: a conservative bound near the end of the usable charge.

We add the full and nominal packs wherever the battery voltage changes the answer: the {term}`maximum level speed` on this page and the takeoff on page 9.2.

## Three checks before any number

Before we trust any number below, we make three checks on the operating points behind the curves.

1. **Full throttle is within every limit, for a short time.** Page 6.3 found that at full throttle on a full pack the motor draws 40.7 A and 638 W. Its continuous ratings on four cells are 50 A and 750 W. Both powers are below the RFP's 1,000 W limit. The fourth limit is the power-module leads of [page 7.3](../chapter-7/power-and-wiring.md): 30 A continuous, and 60 A for under one minute. At full throttle the current at the speed controller input equals the motor current. On a full pack it stays above 30 A at every level-flight speed; page 7.3 found 30.2 A even at the full-pack maximum level speed. At the reference battery state it falls below 30 A only above about 29 m/s. Full throttle is therefore a **burst** of under one minute. The takeoff, a full-throttle climb, a turn at full throttle, and the maximum level speed on a full pack are all bursts.
2. **Only the usable energy counts.** The pack stores 48.84 Wh. With the usable-capacity and temperature factors of [page 3.2](../chapter-3/mission-energy.md), the energy we may spend is $0.80 \times 0.95 \times 48.84 = 37.12$ Wh. Every endurance and range below uses this number, never the stored one.
3. **Outside the data there is no answer.** The model has three edges, and we treat them differently.
   - The propeller data of [page 6.1](../chapter-6/propellers.md) end at an {term}`advance ratio` of 0.874. A point that would need a larger advance ratio, or a throttle setting above 1, has no operating point. The model returns no value there, and the page prints none. This is the only edge we refuse.
   - The propeller coefficients are the 6,000 rpm runs. In this chapter the propeller turns at about 4,900 rpm at the endurance speed and 9,800 rpm at the maximum level speed at the reference battery state, and at 10,500 rpm at the maximum level speed on a full pack. Page 6.1 found that at peak efficiency near 5,000 rpm the propeller needs about 4% more shaft power for the same thrust power than near 6,000 rpm. The results at slow speed are optimistic in energy: the endurance most, then the survey lines and the turns. [Page 9.4](validation.md) computes the effect on the mission in the wind.
   - The motor was fitted to bench rows taken at full throttle only, between 8,900 and 10,120 rpm (page 6.2). Every partial-throttle point, cruise included, extrapolates the fit. So does the maximum level speed on a full pack, at 10,500 rpm.

A fitted curve extrapolated past its last measured point keeps producing numbers, and they look as good as the measured ones. Your model should refuse them where it can. The second and third edges cannot be refused without losing the cruise, so [page 9.4](validation.md) lists them for the flight test.

## Thrust required and thrust available

:::{prf:definition} Thrust and power, required and available
:label: def-required-available

The {term}`thrust required` in steady level flight is the drag at that speed, with the lift equal to the weight. The {term}`thrust available` is the thrust the propulsion system delivers at full throttle at that speed. The {term}`power required` and {term}`power available` are the same comparison in power: at the airframe, the drag times the speed; at the battery, the electrical power the cells deliver to produce that thrust.
:::

In level flight the lift equals the weight, so the lift coefficient at airspeed $V$ is $C_L = W/(qS)$, with $q = \frac{1}{2}\rho V^2$. The drag is

:::{math}
:label: eq-lf-drag
D = q\,S\,C_D(C_L), \qquad C_D = C_{D_0} + k\,C_L^2 + \Delta C_{D,\text{trim}}
:::

where the last term is the trim drag of page 5.4 at the build-up center of gravity. We split the drag into two parts. The **parasite part** $qSC_{D_0}$ grows with the square of the speed. The rest, induced plus trim, falls as the speed rises, because the lift coefficient is inversely proportional to $V^2$.

At the cruise speed of 24 m/s the numbers are

:::{math}
\begin{aligned}
q &= 0.5 \times 1.225 \times 24^2 = 352.8\ \text{Pa} \quad \\
C_L &= \frac{35.23}{352.8 \times 0.314} = 0.318 \quad \\
D_p &= 352.8 \times 0.314 \times 0.0369 = 4.088\ \text{N}
\end{aligned}
:::

The trimmed polar gives a total drag of 4.689 N. The induced and trim part is $4.689 - 4.088 = 0.601$ N, only 13% of the total. At cruise the example aircraft is a parasite-drag aircraft: a smaller $C_{D_0}$ would help it much more than a larger span.

The thrust available at 24 m/s is 13.16 N, almost three times the drag. The propulsion model matches the drag with a throttle setting of 0.75, the cruise setting of page 6.3. {numref}`fig-lf-thrust` shows both curves over the whole speed range.

:::{figure} figures/p91-thrust.svg
:label: fig-lf-thrust
:alt: Plot of thrust or drag, from 0 to 22 newtons, against airspeed from 0 to 35 meters per second, with a light gray band over the speeds below 1.2 times the stall speed, 13.73 meters per second. A solid black curve, the thrust available at full throttle, stays near 20 newtons up to about 7 meters per second and then falls steadily. A dotted vermilion curve, the thrust required, or drag, starts at the stall speed, falls to its least value at a filled circle labeled least drag, 14.59 meters per second, and then rises. The two curves cross at a filled black circle labeled maximum level speed, 31.8 meters per second. Below the drag curve, a green dash-dot-dot curve for the parasite part rises with speed, and a thin gray curve for the induced and trim part falls with speed; the two parts are about equal near the least-drag speed.
:width: 85%

Computed thrust available and thrust required in level flight of the example aircraft, at the reference battery state. The parasite part dominates the drag at every speed above the least-drag speed, and the thrust curve meets the drag curve at the maximum level speed.
:::

Notice where the drag is least. On a parabolic polar the induced and parasite parts are equal there, and the figure shows nearly the same on the trimmed polar. Above that speed, every extra meter per second costs parasite drag.

## Closed-form and computed speeds

Textbooks give the speeds of least drag and least power in closed form. They come from the clean parabolic polar $C_D = C_{D_0} + k C_L^2$ with no trim drag:

:::{math}
:label: eq-lf-closed
V_\text{md} = \sqrt{\frac{2W}{\rho S}}\left(\frac{k}{C_{D_0}}\right)^{1/4}, \qquad V_\text{mp} = 3^{-1/4}\, V_\text{md}
:::

For the example aircraft,

:::{math}
\begin{aligned}
V_\text{md} &= \sqrt{\frac{2 \times 35.23}{1.225 \times 0.314}} \times \left(\frac{0.0503}{0.0369}\right)^{1/4} = 14.62\ \text{m/s} \quad \\
V_\text{mp} &= \frac{14.62}{3^{1/4}} = 11.11\ \text{m/s}
\end{aligned}
:::

On the trimmed polar we cannot write a closed form, so we find the least value on the computed curve. The least drag is 3.043 N at 14.59 m/s; the closed form is off by only 0.03 m/s. The best lift-to-drag ratio is $35.23 / 3.043 = 11.58$, from the trimmed polar of page 5.4 evaluated at a center of gravity of 0.294.

The speed of least power behaves differently. The closed form puts it at 11.11 m/s, below the stall speed of 11.44 m/s. On the trimmed polar the airframe power $DV$ keeps falling all the way down to the stall, where it is 39.0 W. The aircraft cannot fly at the speed the formula gives. This is the first place where the stall margin sets a performance speed.

## Power at the airframe and power at the battery

The airframe needs the power $DV$. The battery must deliver much more, because every component between the cells and the air takes its share. We follow the cruise point down the chain, from the air to the cells.

1. **Airframe.** $4.689 \times 24 = 112.5$ W of thrust power.
2. **Propeller.** The operating point needs 156.0 W at the motor shaft, so the {term}`propeller efficiency` is $112.5 / 156.0 = 0.721$.
3. **Motor and speed controller.** The speed controller draws 182.9 W, so the motor and speed controller efficiency is $156.0 / 182.9 = 0.853$.
4. **Avionics.** The flight controller, receiver, servos, and sensors draw their 7.2 W average from the same pack.
5. **Pack resistance.** The current through the pack heats its internal resistance.

The current through the pack, $I_B$, is the power drawn by the speed controller and the avionics divided by the 14.8 V. It heats the pack resistance by

:::{math}
I_B^2 R_\text{pack} = \left(\frac{182.9 + 7.2}{14.8}\right)^2 \times 0.028 = 4.62\ \text{W}
:::

The power the cells deliver is the sum of the three draws:

:::{math}
:label: eq-lf-battery
P_\text{bat} = P_B + P_\text{av} + I_B^2 R_\text{pack} = 182.9 + 7.2 + 4.62 = 194.7\ \text{W}
:::

The overall efficiency from the cells to the thrust power is $112.5 / 194.7 = 0.578$. In other words, the battery delivers $194.7 / 112.5 = 1.73$ times the power the airframe needs. {numref}`fig-lf-power` shows both curves over the whole speed range.

:::{figure} figures/p91-power.svg
:label: fig-lf-power
:alt: Plot of power, from 0 to 700 watts, against airspeed from 0 to 35 meters per second, with a light gray band below 13.73 meters per second. A solid black curve, the power available at the battery at full throttle, stays near 600 watts up to about 22 meters per second and then falls. A dashed blue curve, the power required at the battery, starts at the stall speed near 75 watts, passes a filled circle labeled cruise, 194.7 watts, at 24 meters per second, and ends where it meets the available curve at a filled black circle labeled maximum level speed, 31.8 meters per second, no level flight past it. A dotted vermilion curve, the power required at the airframe, drag times speed, starts near 40 watts at the stall speed and passes a filled circle labeled cruise, 112.5 watts, at 24 meters per second.
:width: 85%

Computed power required at the airframe and at the battery, and power available at the battery, for the example aircraft at the reference battery state. The battery supplies 1.92 times the airframe power at the stall speed and 1.73 times at cruise: as a ratio, the losses of the propeller, the motor, the speed controller, the avionics, and the pack count most at the slow end.
:::

The gap between the available and required battery curves is not the power available for the climb. A climb needs excess thrust: the rate of climb is $(T_\text{av} - D)\,V/W$, the excess thrust times the speed over the weight, and [page 9.2](takeoff-climb-turn.md) computes it that way. The battery gap is larger, because the cells also pay the losses of the propeller and the motor on the extra thrust.

The factor 1.73 is not a constant. {numref}`fig-lf-efficiency` shows each efficiency along the level-flight speed range.

- The propeller efficiency is nearly flat, between 0.72 and 0.74. The propeller of page 6.1 was chosen for this speed range, and it works near its peak everywhere.
- The motor and speed controller efficiency rises from 0.81 at the stall speed to 0.86 at high speed. At low speed the throttle setting falls to 0.47, and the motor turns slowly with a large share of fixed losses.
- The overall efficiency, $DV / P_\text{bat}$, rises from 0.52 at the stall speed to 0.58. It is below the product of the propeller and motor efficiencies because of the avionics and the pack heat. The 7.2 W of avionics is a fixed draw. It counts most at the slow end, where the propulsion power is small.

:::{figure} figures/p91-efficiency.svg
:label: fig-lf-efficiency
:alt: Plot of efficiency, from 0.4 to 0.9, against airspeed from 0 to 35 meters per second, with a light gray band below 13.73 meters per second; every curve runs from the stall speed to the maximum level speed. A solid black curve, the propeller efficiency, stays between 0.72 and 0.74 with a broad peak near 15 meters per second. A dashed blue curve, the motor and speed controller efficiency, rises from 0.81 to 0.86. A dotted vermilion curve, the product of the propeller and motor efficiencies, rises slowly and stays near 0.6. A green dash-dot-dot curve, the overall efficiency, drag times speed over battery power, rises from 0.52 to 0.58 and then flattens.
:width: 85%

Computed efficiencies of the example aircraft from the battery to the thrust power along the level-flight speed range. The propeller efficiency is nearly flat; the rise of the motor efficiency with throttle and the fixed avionics draw set the shape of the overall curve.
:::

This changes the optimum speeds. A speed that minimizes the airframe power $DV$ does not minimize the battery power, because the overall efficiency is lower at the slower speed. The battery power is least at 11.91 m/s, where it is 74.5 W. That is faster than the airframe optimum but still below the stall margin. At the stall speed itself the battery power is 74.8 W: the curve is flat near its bottom.

## Endurance and range

:::{prf:definition} Endurance and range
:label: def-endurance-range

The **endurance** is the time the aircraft can fly on its usable battery energy. The **range** is the distance it can cover over the ground on that energy. In steady level flight at airspeed $V$ with battery power $P_\text{bat}$, the endurance is $E_\text{usable} / P_\text{bat}$ and the range in still air is $E_\text{usable} V / P_\text{bat}$.
:::

A battery-powered aircraft keeps its weight for the whole flight. Its endurance is the usable energy divided by the battery power, and its range is that time multiplied by the speed:

:::{math}
:label: eq-lf-endurance
t = \frac{E_\text{usable}}{P_\text{bat}}, \qquad R = \frac{E_\text{usable}\, V}{P_\text{bat}}
:::

For the longest endurance we want the least battery power. That speed, 11.91 m/s, is below the stall margin. We fly at the margin itself, 13.73 m/s, where the cells deliver 77.80 W:

:::{math}
t = \frac{60 \times 37.12}{77.80} = 28.6\ \text{min}
:::

At this slow speed the avionics take 9% of the battery power. On a slower and lighter aircraft that share grows. If you forget the avionics, you overestimate the endurance by about the same share.

For the longest range we want the most distance per unit of energy, the largest $V / P_\text{bat}$. On a plot of battery power against speed, $P_\text{bat}/V$ is the slope of a line from the origin to a point on the curve. The best range is where that slope is least: the line from the origin that just touches the curve ({numref}`fig-lf-range`). The tangent touches at 15.09 m/s, where the cells deliver 83.97 W:

:::{math}
R = \frac{3.6 \times 37.12 \times 15.09}{83.97} = 24.0\ \text{km}
:::

The factor 3.6 converts watt-hours per watt times meters per second to kilometers.

The airframe optimum for range is the speed of least drag, 14.59 m/s. The battery optimum is 0.50 m/s faster. To see why, count the power at each station of the chain in turn, from the air to the cells, and find the best-range speed of each ({numref}`tbl-lf-range-basis`).

:::{table} Best-range speed of the example aircraft (least power over speed) with the power counted at each station of the chain, from the airframe to the cells, at the reference battery state.
:label: tbl-lf-range-basis

| Power counted at | Best-range speed, m/s | Change from the row above, m/s |
| --- | ---: | ---: |
| Airframe, $DV$ (the speed of least drag) | 14.59 | |
| Motor shaft | 14.60 | 0.01 faster |
| Speed controller input, $P_B$ | 14.81 | 0.21 faster |
| Speed controller input and avionics, $P_B + P_\text{av}$ | 15.13 | 0.32 faster |
| Cells, $P_\text{bat}$ (adds the pack heat) | 15.09 | 0.04 slower |
:::

The propeller moves the speed by almost nothing, because its efficiency is nearly flat here. The motor and speed controller move it 0.21 m/s, because their efficiency rises with throttle. The largest step, 0.32 m/s, is the avionics: a fixed 7.2 W is spent for every second in the air, and a faster speed covers more ground in each second. The pack heat takes back 0.04 m/s, because it grows with the square of the current and penalizes the faster speeds. The steps add up: $0.01 + 0.21 + 0.32 - 0.04 = 0.50$ m/s.

The range at each speed shows how little the shift is worth:

:::{math}
\begin{aligned}
\text{least drag, } 14.59\ \text{m/s:}\qquad R &= \frac{3.6 \times 37.12 \times 14.59}{81.33} = 23.97\ \text{km} \quad \\
\text{battery optimum, } 15.09\ \text{m/s:}\qquad R &= \frac{3.6 \times 37.12 \times 15.09}{83.97} = 24.01\ \text{km}
\end{aligned}
:::

The two speeds give almost the same range. The range curve is flat near its top: flying a little fast costs little. Flying slow toward the stall margin costs more, and it also brings the aircraft closer to the stall in a gust.

{numref}`tbl-lf-speeds` collects the optimum speeds of the three methods. The last column is the speed we fly.

:::{table} The speeds of best endurance and best range of the example aircraft: closed form on the clean polar, found on the trimmed polar at the airframe and at the battery, and the speed used with the stall margin of $1.2V_s$. All speeds in m/s.
:label: tbl-lf-speeds

| Optimum | Closed form | Least at the airframe | Least at the battery | Speed used |
| --- | ---: | ---: | ---: | ---: |
| Endurance (least power) | 11.11 | at $V_s$, 11.44 | 11.91 | 13.73 |
| Range (least power per speed) | 14.62 | 14.59 | 15.09 | 15.09 |
:::

### The electric range equation

The range is often written in a form that shows what the designer controls. Hepperle (2012), Section 4.0, writes it for battery-electric flight as the battery energy per unit weight times the overall efficiency times the lift-to-drag ratio. With our symbols,

:::{math}
:label: eq-lf-range-eq
R = \frac{E_\text{usable}}{W}\; \eta \;\frac{L}{D}, \qquad \eta = \frac{DV}{P_\text{bat}}
:::

where $\eta$ is the overall efficiency from the cells to the thrust power. At the best-range speed the drag is 3.050 N, so

:::{math}
\begin{aligned}
E_\text{usable} &= 37.12 \times 3600 = 133{,}632\ \text{J} \quad \\
\eta &= \frac{3.050 \times 15.09}{83.97} = 0.548 \quad \\
L/D &= \frac{35.23}{3.050} = 11.55 \quad \\
R &= \frac{133{,}632 \times 0.548 \times 11.55}{35.23} = 24{,}008\ \text{m}
\end{aligned}
:::

This is the 24.0 km of the tangent construction, computed a second way. Notice how speed enters the equation. Hepperle points out that the range does not depend on the flight speed directly, only through the efficiency and the lift-to-drag ratio. The best-range speed is the speed of the largest product $\eta\,(L/D)$. At the least-drag speed the product is $0.546 \times 11.58 = 6.32$. At the battery optimum it is $0.548 \times 11.55 = 6.33$. The battery optimum gives up a little $L/D$ for a little more efficiency, and comes out ahead.

The equation also shows the levers you have for range: the specific energy of the battery, the efficiency of the whole propulsion chain, and the aerodynamic efficiency of the airframe. Weight enters directly. Mass that is not battery adds weight without adding energy, and the range falls in inverse proportion to the weight.

### Range in a headwind

The survey requirement of Chapter 1 must hold in an 8 m/s wind. Into a headwind $w$, the ground speed is $V - w$, so the range becomes

:::{math}
:label: eq-lf-range-wind
R = \frac{E_\text{usable}\,(V - w)}{P_\text{bat}}
:::

The same tangent construction works with the line starting at $(w, 0)$ on the speed axis instead of the origin ({numref}`fig-lf-range`). With $w$ = 8 m/s the tangent touches at 18.50 m/s and 111.47 W:

:::{math}
\begin{aligned}
\text{at } 18.50\ \text{m/s:}\qquad R &= \frac{3.6 \times 37.12 \times (18.50 - 8)}{111.47} = 12.6\ \text{km} \quad \\
\text{at } 15.09\ \text{m/s:}\qquad R &= \frac{3.6 \times 37.12 \times (15.09 - 8)}{83.97} = 11.3\ \text{km}
\end{aligned}
:::

Into an 8 m/s wind the best speed rises by 3.4 m/s. If the pilot keeps the still-air speed, the aircraft covers less ground on the same energy.

:::{figure} figures/p91-range.svg
:label: fig-lf-range
:alt: Plot of battery power, from 0 to 250 watts, against airspeed from 0 to 35 meters per second, with a light gray band below 13.73 meters per second. A dashed blue curve, the battery power required, starts inside the band, has its lowest point at a filled circle labeled least power, 11.91 meters per second, rises steeply past 20 meters per second, and leaves the top of the plot near 26 meters per second. A filled circle at the edge of the band is labeled endurance, 13.73 meters per second. A thin gray straight line from the origin, labeled tangent, still air, touches the curve at a ringed filled circle labeled best range, 15.09 meters per second, and runs on about 2 meters per second past it. A second thin gray line starts at a black dot at 8 meters per second on the speed axis, labeled tangent from the headwind, 8 meters per second, touches the curve at a ringed filled circle labeled best range into the wind, 18.50 meters per second, and also runs on past it. Both lines are drawn over the curve.
:width: 85%

Computed battery power required in level flight of the example aircraft, with the tangents that give the best range. In still air the tangent starts at the origin. In an 8 m/s headwind it starts at 8 m/s on the axis, and the best-range speed moves from 15.09 m/s to 18.50 m/s. Near each tangent point the line and the curve nearly coincide: a small change of speed changes the range little.
:::

## The maximum level speed

The {term}`maximum level speed` is where the thrust available at full throttle falls to the drag. At the reference battery state it is 31.83 m/s, where thrust and drag are both 7.58 N and the cells deliver 420 W. The speed depends on the battery voltage. {numref}`tbl-lf-vmax` gives it on the three battery states.

:::{table} Maximum level speed of the example aircraft on the three battery states, at the build-up weight. The full and nominal packs include the voltage drop across the 0.028 Ω pack resistance.
:label: tbl-lf-vmax

| Battery state | Voltage | $V_\text{max}$, m/s |
| --- | --- | ---: |
| Reference battery state | 14.8 V at the speed controller | 31.8 |
| Full pack | 16.8 V open circuit | 34.1 |
| Nominal pack | 14.8 V open circuit | 30.4 |
:::

All three equal the values of page 6.3 to 0.1 m/s. The weight changed little between Chapter 3 and the build-up, and at high speed the drag is almost all parasite drag, which does not depend on the weight. The full-pack value, 34.1 m/s, is the one [page 8.1](../chapter-8/loads-and-vn-diagram.md) used to set the dive speed. That choice is the right one for loads: the aircraft is fastest at the start of a flight, on a full pack.

On a full pack the maximum level speed is a burst: it draws 30.2 A against the 30 A continuous rating of the leads (check 1). At the reference battery state it draws 26.5 A, inside the rating.

The maximum level speed is also where the battery power curves of this page end. Past it, full throttle gives less thrust than the drag, the propulsion model has no operating point, and the model returns none, as the third check requires.

:::{admonition} Your RFP
:class: rfp

Assignment A9 applies these methods to your team's aircraft.

- Which weight, center of gravity, and drag polar does your performance analysis use, and do they come from your weight build-up and your trimmed polar?
- Which battery state does each of your results use, and which state does each requirement call for?
- Have you checked full throttle against the current and power limits of every component, the leads included, and for how long your aircraft may hold it?
- Where does your propeller data end, and what does your analysis return for a speed or throttle setting outside it? At which rpm and throttle were your propeller and motor data taken, and how far from them does your aircraft fly?
- What factor separates the battery power from the airframe power at your cruise speed, and at your slowest speed?
- Is your speed of least power above 1.2 times your stall speed, or does the stall margin set your endurance speed?
- What are your endurance and range on the usable energy, and at which speeds?
- Which cruise speed does your mission closure use, and is it one of the speeds you computed here?
- How far does your best-range speed move in the wind of your requirements, and what range do you lose if the pilot does not change speed?
- Which battery state did you use for your maximum level speed, and which one did your structural analysis use for the dive speed?
:::

:::{important} Summary
- A level-flight point is where the thrust of the propulsion model equals the drag of the trimmed polar. Outside the propeller data or above full throttle there is no answer, and your model should return none.
- The battery delivers $P_\text{bat} = P_B + P_\text{av} + I_B^2R_\text{pack}$. The overall efficiency $DV/P_\text{bat}$ is lowest at low speed, where the motor runs at low throttle and the avionics count most.
- The endurance is $E_\text{usable}/P_\text{bat}$ at the least battery power, and the range is $E_\text{usable}V/P_\text{bat}$ at the tangent from the origin. In a headwind $w$ the tangent starts at $(w, 0)$.
- The range equation $R = (E_\text{usable}/W)\,\eta\,(L/D)$ shows the three levers: energy per unit weight, efficiency of the propulsion chain, and lift-to-drag ratio.
- No speed is quoted below $1.2V_s$. For this aircraft that margin sets the endurance speed.
- Full throttle is a burst of under one minute: the power-module leads are rated 30 A continuous.
:::

:::{exercise} For discussion
:label: ex-level-flight

1. The closed-form speed of least power of this aircraft is below its stall speed. Which design change would move it above the stall margin: a larger wing, a higher aspect ratio, or a lower $C_{D_0}$? Use [](#eq-lf-closed) and [](#eq-lf-stall) to decide.
2. Suppose the avionics drew twice as much power. Using {numref}`tbl-lf-range-basis`, would the best-range speed move faster or slower, and by roughly how much? Sketch the change on {numref}`fig-lf-range`.
3. Your team measures the overall efficiency at the cruise speed in a ground test and finds 0.50 instead of 0.578. Which of the five steps of the power chain would you suspect first, and how would you test each one?
4. Using [](#eq-lf-range-eq), estimate how much the range changes if 100 g of payload is added with no change in the battery. Which of the three levers does it act on?
5. The tangent construction in a headwind assumes the wind is the same over the whole flight. For an out-and-back survey with the wind along the track, is the best speed the same on both legs? Explain with {numref}`fig-lf-range`.
:::

## References

- Hepperle, M. (2012). *Electric flight: Potential and limitations* (STO-MP-AVT-209, Paper 9). German Aerospace Center (DLR). https://elib.dlr.de/78726/1/MP-AVT-209-09.pdf

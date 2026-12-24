---
title: "9.1 Level flight: drag, power, endurance, and range"
short_title: 9.1 Level flight
---

Chapters 2 through 7 sized the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) using assumed or estimated values. [Chapter 8](../chapter-8/mass-properties.md) then established the component-level mass build-up: 3.591 kg with the camera on board, and a center of gravity at 29.4% of the {term}`mean aerodynamic chord`. This chapter evaluates the performance of that built-up aircraft.

This page computes level-flight speeds, {term}`endurance`, and {term}`range`. [Page 9.2](takeoff-climb-turn.md) covers takeoff, climb, and sustained turns. [Page 9.3](mission-and-payload.md) evaluates the survey mission and maximum payload. [Page 9.4](validation.md) compares every result against the requirements from [Chapter 1](../chapter-1/requirements.md) and [Chapter 2](../chapter-2/five-constraints.md) and against the modeling assumptions made earlier.

:::{note} Key takeaways
- Every steady performance calculation couples two models: the airframe model gives drag, and the propulsion model gives thrust and the corresponding battery power.
- Performance must be evaluated using battery power rather than airframe power. At cruise speed, the cells deliver 1.73 times the aerodynamic power required by the airframe, and that ratio varies with airspeed.
- The stall margin sets the endurance speed. Because the minimum-power speed falls below 1.2 times the stall speed, the aircraft flies at the stall-margin boundary instead.
- Maximum range occurs where a tangent ray from the origin touches the battery power curve. In a headwind, that tangent originates at the wind speed on the horizontal axis.
- Full throttle is restricted to bursts of under one minute by the power-module wires rather than the motor.
:::

## The aircraft analyzed

This page analyzes the example aircraft in the exact built-up configuration from [page 8.6](../chapter-8/mass-properties.md), with the camera installed. Every calculation on this page combines two models:

- **Airframe model:** gives drag in level flight using the {term}`trimmed polar` from [page 5.4](../chapter-5/trim.md) evaluated at the built-up center of gravity, combining the {term}`clean polar` from [page 5.2](../chapter-5/drag-buildup.md) with horizontal-tail {term}`trim drag`.
- **Propulsion model:** gives thrust and electrical power using the {term}`operating point` from [page 6.3](../chapter-6/matching.md), balancing motor and propeller torque at a given airspeed and {term}`throttle setting` with the battery pack and {term}`speed controller` from [page 6.2](../chapter-6/motor-and-battery.md).

Steady level flight occurs where propulsion thrust equals airframe drag. {numref}`tbl-lf-state` lists all model inputs; each value carries forward from the source page noted in the last column.

:::{table} Baseline parameters of the example aircraft analyzed in this chapter, with the source page for each value.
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

The motor parameters are the values fitted to bench measurements on page 6.2. The fitted $K_t$ corresponds to a speed constant of 740 rpm/V, which the model uses; the datasheet value of 760 rpm/V is listed for reference only.

The weight is $3.591 \times 9.81 = 35.23$ N, which gives the stall speed of the built-up aircraft:

:::{math}
:label: eq-lf-stall
V_s = \sqrt{\frac{2W}{\rho\, S\, C_{L_\text{max}}}} = \sqrt{\frac{2 \times 35.23}{1.225 \times 0.314 \times 1.4}} = 11.44\ \text{m/s}
:::

This is below the 12 m/s requirement from Chapter 2. Chapters 2 and 6 used the requirement itself as the stall speed because no built-up aircraft existed yet; from this point on, the calculations use the stall speed of the built-up configuration.

:::{prf:definition} Stall margin
:label: def-stall-margin

The {term}`stall margin` in this chapter imposes a lower bound on every quoted airspeed: no speed is quoted below $1.2V_s$, matching the liftoff-to-stall speed ratio from [page 2.3](../chapter-2/design-point.md). In level flight this bound is $1.2 \times 11.44 = 13.73$ m/s. In a turn or climb, where lift differs from weight, the same margin caps the lift coefficient at $C_{L_\text{max}}$ divided by $1.2^2 = 1.44$, giving $1.4 / 1.44 = 0.972$. This bound is called the **stall-margin limit**.
:::

Speeds below the stall margin are excluded from quoted performance points and shaded in the figures below $1.2V_s$.

The electrical model requires one additional specification, the **battery state**, which sets the voltage supplied to the speed controller. This chapter uses three named battery states:

- **Reference battery state:** holds 14.8 V at the speed controller input, matching the performance curves on page 6.3. Maintaining that voltage at full throttle corresponds to a pack early in its discharge ([page 6.2](../chapter-6/motor-and-battery.md)). Unless another state is specified, all results in this chapter use the reference battery state.
- **Full pack:** 16.8 V open circuit, minus the voltage drop across its 0.028 Ω internal resistance, representing the start of a flight.
- **Nominal pack:** 14.8 V open circuit (3.7 V per cell), with the same internal resistance drop, providing a conservative bound near the end of usable charge.

Full and nominal pack cases are evaluated wherever battery voltage alters the result, specifically {term}`maximum level speed` on this page and takeoff distance on page 9.2.

## Three checks before any number

Before computing performance curves, check three limits on the underlying operating points:

1. **Full-throttle limits and burst duration.** Page 6.3 showed that at full throttle on a full pack, the motor draws 40.7 A and 638 W, within its four-cell continuous ratings of 50 A and 750 W and below the RFP's 1,000 W limit. The binding constraint is the power-module wiring from [page 7.3](../chapter-7/power-and-wiring.md), rated for 30 A continuous and 60 A for bursts under one minute. At full throttle, the current at the speed controller input equals the motor current. On a full pack it exceeds 30 A across the entire level-flight speed range, remaining at 30.2 A even at the full-pack maximum level speed (page 7.3). At the reference battery state it drops below 30 A only above about 29 m/s. Accordingly, full throttle is restricted to **bursts** of under one minute, covering takeoff, full-throttle climb, full-throttle turns, and full-pack maximum level speed.
2. **Usable battery energy.** The battery pack stores 48.84 Wh. Applying the usable-capacity and temperature derating factors from [page 3.2](../chapter-3/mission-energy.md) gives an available energy of $0.80 \times 0.95 \times 48.84 = 37.12$ Wh. Every endurance and range calculation below uses this usable energy rather than the total stored energy.
3. **Model validity boundaries.** The propulsion model encounters three boundaries that are handled differently:
   - The propeller test data from [page 6.1](../chapter-6/propellers.md) end at an {term}`advance ratio` of 0.874. Any condition requiring a higher advance ratio or a throttle setting above 1 has no valid operating point, so the model returns no value and none is reported. This is the only boundary enforced as a hard cutoff.
   - The propeller coefficients come from the 6,000 rpm tunnel runs. In this chapter, propeller speed ranges from about 4,900 rpm at the endurance speed to 9,800 rpm at maximum level speed at the reference battery state, and 10,500 rpm on a full pack. Page 6.1 showed that near 5,000 rpm the propeller requires about 4% more shaft power for the same thrust power than near 6,000 rpm. Low-speed energy predictions are slightly optimistic as a result, affecting endurance most, followed by survey lines and turns. [Page 9.4](validation.md) quantifies this effect on the windy survey mission.
   - The motor parameters were fitted to full-throttle bench points between 8,900 and 10,120 rpm (page 6.2). Every partial-throttle operating point, including cruise, extrapolates that fit, as does full-pack maximum level speed at 10,500 rpm.

An extrapolated curve fit continues to produce plausible-looking numbers well outside its measured domain, so a performance code should reject invalid points wherever possible. Because excluding the second and third boundaries would eliminate cruise itself, [page 9.4](validation.md) flags both for flight-test verification.

## Thrust required and thrust available

:::{prf:definition} Thrust and power, required and available
:label: def-required-available

{term}`Thrust required` in steady level flight equals aerodynamic drag at that airspeed with lift equal to weight. {term}`Thrust available` is the thrust delivered by the propulsion system at full throttle at that airspeed. {term}`Power required` and {term}`power available` express the same comparison in terms of power: drag multiplied by airspeed at the airframe, or the corresponding electrical power drawn from the battery cells.
:::

In level flight lift equals weight, giving a lift coefficient $C_L = W/(qS)$ at airspeed $V$, where $q = \frac{1}{2}\rho V^2$. Total drag is

:::{math}
:label: eq-lf-drag
D = q\,S\,C_D(C_L), \qquad C_D = C_{D_0} + k\,C_L^2 + \Delta C_{D,\text{trim}}
:::

where the last term is the trim drag from page 5.4 at the built-up center of gravity. Drag splits into two components: **parasite drag** $qSC_{D_0}$, which grows with $V^2$, and combined induced and trim drag, which decreases with airspeed because $C_L$ varies inversely with $V^2$.

At the 24 m/s cruise speed,

:::{math}
\begin{aligned}
q &= 0.5 \times 1.225 \times 24^2 = 352.8\ \text{Pa} \quad \\
C_L &= \frac{35.23}{352.8 \times 0.314} = 0.318 \quad \\
D_p &= 352.8 \times 0.314 \times 0.0369 = 4.088\ \text{N}
\end{aligned}
:::

The trimmed polar gives a total drag of 4.689 N, leaving $4.689 - 4.088 = 0.601$ N for induced and trim drag combined, or only 13% of the total. At cruise, the aircraft is dominated by parasite drag: reducing $C_{D_0}$ improves cruise efficiency far more than increasing wingspan.

Thrust available at 24 m/s is 13.16 N, nearly three times the drag. The propulsion model matches drag at a throttle setting of 0.75, consistent with the cruise setting from page 6.3. {numref}`fig-lf-thrust` plots both curves across the full speed range.

:::{figure} figures/p91-thrust.svg
:label: fig-lf-thrust
:alt: Plot of thrust or drag, from 0 to 22 newtons, against airspeed from 0 to 35 meters per second, with a light gray band over the speeds below 1.2 times the stall speed, 13.73 meters per second. A solid black curve, the thrust available at full throttle, stays near 20 newtons up to about 7 meters per second and then falls steadily. A dotted vermilion curve, the thrust required, or drag, starts at the stall speed, falls to its least value at a filled circle labeled least drag, 14.59 meters per second, and then rises. The two curves cross at a filled black circle labeled maximum level speed, 31.8 meters per second. Below the drag curve, a green dash-dot-dot curve for the parasite part rises with speed, and a thin gray curve for the induced and trim part falls with speed; the two parts are about equal near the least-drag speed.
:width: 85%

Computed thrust available and thrust required in level flight for the example aircraft at the reference battery state. Parasite drag dominates above the minimum-drag speed, and the thrust and drag curves intersect at the maximum level speed.
:::

On a parabolic drag polar, induced and parasite drag are equal at the minimum-drag speed, and {numref}`fig-lf-thrust` shows nearly the same balance on the trimmed polar. Above that speed, further increases in airspeed rapidly increase parasite drag.

## Closed-form and computed speeds

In level flight the lift equals the weight, so the airspeed follows from the lift coefficient, $V = \sqrt{2W/(\rho S C_L)}$. The drag and the power $DV$ are then

:::{math}
:label: eq-lf-power-level
D = W\,\frac{C_D}{C_L}, \qquad DV = W\sqrt{\frac{2W}{\rho S}}\;\frac{C_D}{C_L^{3/2}}
:::

If the propulsion efficiency is constant, range is longest at the least drag and endurance is longest at the least power. On the clean parabolic polar $C_D = C_{D_0} + k C_L^2$, without trim drag, [page 5.2](../chapter-5/drag-buildup.md#the-clean-polar) found the smallest $C_D/C_L$ at $k C_L^2 = C_{D_0}$. The same step for $C_D/C_L^{3/2}$ gives

:::{math}
:label: eq-lf-best-cl
\frac{d}{dC_L}\left(\frac{C_{D_0}}{C_L^{3/2}} + k\, C_L^{1/2}\right) = -\frac{3}{2}\frac{C_{D_0}}{C_L^{5/2}} + \frac{1}{2}\frac{k}{C_L^{1/2}} = 0 \quad \Rightarrow \quad k C_L^2 = 3\,C_{D_0}
:::

At best range, induced drag equals parasite drag. At best endurance it is three times as large, so the lift coefficient is $\sqrt{3}$ times higher and the airspeed $3^{1/4}$ times lower. For the example aircraft the two lift coefficients are

:::{math}
\begin{aligned}
C_{L,\text{range}} &= \sqrt{\frac{0.0369}{0.0503}} = 0.857 \quad \\
C_{L,\text{endurance}} &= \sqrt{3} \times 0.857 = 1.48
\end{aligned}
:::

The second one is above the $C_{L_\text{max}}$ of 1.4: the wing would stall before it reached that speed. The minimum-drag and minimum-power speeds are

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

Because the trimmed polar has no closed-form minimum, the minimum is located numerically along the computed drag curve. Minimum drag is 3.043 N at 14.59 m/s, within 0.03 m/s of the closed-form estimate. The maximum lift-to-drag ratio is $35.23 / 3.043 = 11.58$, obtained from the trimmed polar of page 5.4 at a center of gravity of 0.294.

The minimum-power speed behaves differently. The closed-form formula places it at 11.11 m/s, below the 11.44 m/s stall speed. On the trimmed polar, airframe power $DV$ decreases all the way down to stall, reaching 39.0 W there. Because the aircraft cannot fly at the analytical optimum, the stall margin sets this operating speed.

## Power at the airframe and power at the battery

The airframe requires aerodynamic thrust power $DV$, while the battery must supply substantially more power to cover losses at every stage in the propulsion and electrical chain. Tracing the 24 m/s cruise condition from the airframe back to the cells:

1. **Airframe.** $4.689 \times 24 = 112.5$ W of thrust power.
2. **Propeller.** The operating point requires 156.0 W at the motor shaft, giving a {term}`propeller efficiency` of $112.5 / 156.0 = 0.721$.
3. **Motor and speed controller.** The speed controller draws 182.9 W, giving a combined motor and speed controller efficiency of $156.0 / 182.9 = 0.853$.
4. **Avionics.** The flight controller, receiver, servos, and sensors draw an average of 7.2 W from the same battery pack.
5. **Pack resistance.** Battery current produces resistive heating across the pack's internal resistance.

The battery current $I_B$ equals the combined speed-controller and avionics power divided by 14.8 V, producing an internal resistive loss of

:::{math}
I_B^2 R_\text{pack} = \left(\frac{182.9 + 7.2}{14.8}\right)^2 \times 0.028 = 4.62\ \text{W}
:::

Total electrical power delivered by the cells is the sum of these three terms:

:::{math}
:label: eq-lf-battery
P_\text{bat} = P_B + P_\text{av} + I_B^2 R_\text{pack} = 182.9 + 7.2 + 4.62 = 194.7\ \text{W}
:::

Overall efficiency from battery cells to thrust power is $112.5 / 194.7 = 0.578$; equivalently, the battery supplies $194.7 / 112.5 = 1.73$ times the aerodynamic power needed by the airframe. {numref}`fig-lf-power` plots both power curves across the speed range.

:::{figure} figures/p91-power.svg
:label: fig-lf-power
:alt: Plot of power, from 0 to 700 watts, against airspeed from 0 to 35 meters per second, with a light gray band below 13.73 meters per second. A solid black curve, the power available at the battery at full throttle, stays near 600 watts up to about 22 meters per second and then falls. A dashed blue curve, the power required at the battery, starts at the stall speed near 75 watts, passes a filled circle labeled cruise, 194.7 watts, at 24 meters per second, and ends where it meets the available curve at a filled black circle labeled maximum level speed, 31.8 meters per second, no level flight past it. A dotted vermilion curve, the power required at the airframe, drag times speed, starts near 40 watts at the stall speed and passes a filled circle labeled cruise, 112.5 watts, at 24 meters per second.
:width: 85%

Computed power required at the airframe and at the battery, along with battery power available, for the example aircraft at the reference battery state. The battery supplies 1.92 times the airframe power at stall and 1.73 times at cruise, showing that propeller, motor, speed-controller, avionics, and pack losses represent a larger relative share at low airspeed.
:::

The vertical gap between available and required battery power is not the excess power available for climb. Climb rate depends on excess thrust: $(T_\text{av} - D)\,V/W$, as computed on [page 9.2](takeoff-climb-turn.md). The battery power gap is larger because the cells must also supply propeller and motor losses associated with the extra thrust.

The 1.73 power ratio is not constant across airspeeds. {numref}`fig-lf-efficiency` breaks down each efficiency stage over the level-flight speed range:

- Propeller efficiency remains nearly flat between 0.72 and 0.74 because the propeller from page 6.1 was matched to this speed range and operates near its peak throughout.
- Combined motor and speed controller efficiency rises from 0.81 at stall to 0.86 at high speed. At low speed, the throttle setting drops to 0.47 and fixed losses make up a larger share of input power.
- Overall efficiency $DV / P_\text{bat}$ rises from 0.52 at stall to 0.58 at high speed. It remains below the product of propeller and motor efficiencies because of avionics power and pack heating. The fixed 7.2 W avionics load has the largest relative impact at low speed, where propulsion power is lowest.

:::{figure} figures/p91-efficiency.svg
:label: fig-lf-efficiency
:alt: Plot of efficiency, from 0.4 to 0.9, against airspeed from 0 to 35 meters per second, with a light gray band below 13.73 meters per second; every curve runs from the stall speed to the maximum level speed. A solid black curve, the propeller efficiency, stays between 0.72 and 0.74 with a broad peak near 15 meters per second. A dashed blue curve, the motor and speed controller efficiency, rises from 0.81 to 0.86. A dotted vermilion curve, the product of the propeller and motor efficiencies, rises slowly and stays near 0.6. A green dash-dot-dot curve, the overall efficiency, drag times speed over battery power, rises from 0.52 to 0.58 and then flattens.
:width: 85%

Computed component and overall efficiencies from the battery to thrust power across the level-flight speed range. Propeller efficiency stays nearly flat, while rising motor efficiency with throttle and the fixed avionics load govern the shape of the overall curve.
:::

Because overall efficiency drops at lower airspeeds, the speed that minimizes airframe power $DV$ does not minimize battery power. Minimum battery power occurs at 11.91 m/s, at 74.5 W, which is faster than the airframe optimum but still below the stall margin. At the stall speed itself, battery power is 74.8 W, showing how flat the curve is near its minimum.

## Endurance and range

:::{prf:definition} Endurance and range
:label: def-endurance-range

**Endurance** is the flight time achievable on the usable battery energy. **Range** is the ground distance covered on that energy. In steady level flight at airspeed $V$ and battery power $P_\text{bat}$, endurance is $E_\text{usable} / P_\text{bat}$ and still-air range is $E_\text{usable} V / P_\text{bat}$.
:::

Because a battery-powered aircraft maintains constant weight throughout flight, endurance is usable energy divided by battery power, and range is endurance multiplied by airspeed:

:::{math}
:label: eq-lf-endurance
t = \frac{E_\text{usable}}{P_\text{bat}}, \qquad R = \frac{E_\text{usable}\, V}{P_\text{bat}}
:::

Maximum endurance requires minimum battery power. Because that minimum (11.91 m/s) lies below the stall margin, the aircraft flies at the stall-margin boundary of 13.73 m/s, where the cells supply 77.80 W:

:::{math}
t = \frac{60 \times 37.12}{77.80} = 28.6\ \text{min}
:::

At this low speed, avionics account for 9% of total battery power. On slower, lighter aircraft that fraction is even higher; omitting avionics power overestimates endurance by roughly the same percentage.

Maximum range maximizes distance per unit energy, or $V / P_\text{bat}$. On a plot of battery power versus airspeed, $P_\text{bat}/V$ is the slope of a ray from the origin to a point on the curve. Maximum range occurs where that slope is smallest, at the ray tangent to the curve ({numref}`fig-lf-range`). The tangent touches at 15.09 m/s, where the cells supply 83.97 W:

:::{math}
R = \frac{3.6 \times 37.12 \times 15.09}{83.97} = 24.0\ \text{km}
:::

The factor 3.6 converts watt-hours per watt multiplied by meters per second into kilometers.

The airframe range optimum is the minimum-drag speed of 14.59 m/s, whereas the battery optimum is 0.50 m/s faster. To see why, {numref}`tbl-lf-range-basis` evaluates the best-range speed at each successive station along the power chain, from airframe thrust power back to the cells.

:::{table} Best-range speed of the example aircraft (minimum power-to-speed ratio) evaluated at each station along the power chain, from airframe to cells, at the reference battery state.
:label: tbl-lf-range-basis

| Power counted at | Best-range speed, m/s | Change from the row above, m/s |
| --- | ---: | ---: |
| Airframe, $DV$ (minimum-drag speed) | 14.59 | |
| Motor shaft | 14.60 | 0.01 faster |
| Speed controller input, $P_B$ | 14.81 | 0.21 faster |
| Speed controller input and avionics, $P_B + P_\text{av}$ | 15.13 | 0.32 faster |
| Cells, $P_\text{bat}$ (adds the pack heat) | 15.09 | 0.04 slower |
:::

Propeller efficiency is nearly flat near this speed, shifting the optimum by just 0.01 m/s. Motor and speed controller efficiency increases with throttle, moving the optimum 0.21 m/s faster. The largest shift, 0.32 m/s, comes from the avionics: a constant 7.2 W is drawn every second in flight, favoring higher speed to cover more ground per second. Internal pack heating pulls the optimum 0.04 m/s slower because $I_B^2 R_\text{pack}$ rises with the square of current and penalizes higher speeds. These increments sum to $0.01 + 0.21 + 0.32 - 0.04 = 0.50$ m/s.

Comparing range at both speeds shows how small the practical difference is:

:::{math}
\begin{aligned}
\text{least drag, } 14.59\ \text{m/s:}\qquad R &= \frac{3.6 \times 37.12 \times 14.59}{81.33} = 23.97\ \text{km} \quad \\
\text{battery optimum, } 15.09\ \text{m/s:}\qquad R &= \frac{3.6 \times 37.12 \times 15.09}{83.97} = 24.01\ \text{km}
\end{aligned}
:::

Both speeds deliver nearly identical range because the curve is broad near its peak. Flying slightly faster than the optimum carries little range penalty, whereas flying slower moves closer to the stall margin and reduces gust margin.

{numref}`tbl-lf-speeds` summarizes the optimum speeds obtained from each method, with the final column giving the operating speed flown.

:::{table} Best-endurance and best-range speeds of the example aircraft: closed-form clean polar, numerical trimmed polar at the airframe and battery, and operating speed constrained by the $1.2V_s$ stall margin. All speeds in m/s.
:label: tbl-lf-speeds

| Optimum | Closed form | Least at the airframe | Least at the battery | Speed used |
| --- | ---: | ---: | ---: | ---: |
| Endurance (least power) | 11.11 | at $V_s$, 11.44 | 11.91 | 13.73 |
| Range (least power per speed) | 14.62 | 14.59 | 15.09 | 15.09 |
:::

### The electric range equation

Range is often written in a form that highlights the primary design parameters. Hepperle (2012), Section 4.0, expresses battery-electric range as usable battery energy per unit weight multiplied by overall efficiency and lift-to-drag ratio. In the notation of these notes,

:::{math}
:label: eq-lf-range-eq
R = \frac{E_\text{usable}}{W}\; \eta \;\frac{L}{D}, \qquad \eta = \frac{DV}{P_\text{bat}}
:::

where $\eta$ is overall efficiency from battery cells to thrust power. At the best-range speed, drag is 3.050 N, so

:::{math}
\begin{aligned}
E_\text{usable} &= 37.12 \times 3600 = 133{,}632\ \text{J} \quad \\
\eta &= \frac{3.050 \times 15.09}{83.97} = 0.548 \quad \\
L/D &= \frac{35.23}{3.050} = 11.55 \quad \\
R &= \frac{133{,}632 \times 0.548 \times 11.55}{35.23} = 24{,}008\ \text{m}
\end{aligned}
:::

This reproduces the 24.0 km result from the tangent construction. As Hepperle notes, airspeed does not appear explicitly in [](#eq-lf-range-eq); it enters only through overall efficiency and lift-to-drag ratio. Maximum range occurs where the product $\eta\,(L/D)$ peaks. At the minimum-drag speed, that product is $0.546 \times 11.58 = 6.32$; at the battery optimum, it is $0.548 \times 11.55 = 6.33$. Trading a small amount of $L/D$ for slightly higher propulsion efficiency yields a net gain.

The equation also identifies the three primary design levers for range: battery specific energy, overall propulsion efficiency, and airframe aerodynamic efficiency. Weight enters directly in the denominator: adding non-battery mass increases weight without adding energy, reducing range in inverse proportion to weight.

**The same flight with fuel.** A battery has the same mass empty as full, so $W$ in [](#eq-lf-range-eq) is constant. An aircraft that burns fuel gets lighter on the way. Let $f$ be the share of the takeoff weight that is battery or fuel, and $e_B$ the usable energy per unit of its mass. Over a short distance the fuel aircraft gains $dR = -(e_B/g)\,\eta\,(L/D)\,dW/W$. Adding these steps from the takeoff weight to the weight without fuel gives

:::{math}
:label: eq-lf-fuel
R_\text{battery} = \frac{e_B}{g}\,\eta\,\frac{L}{D}\,f, \qquad R_\text{fuel} = \frac{e_B}{g}\,\eta\,\frac{L}{D}\,\ln\frac{1}{1 - f}
:::

The logarithm is always larger than $f$. For the battery share of the example, $326 / 3{,}591 = 0.091$, the logarithm is 0.095, so an aircraft that burned its battery would fly 5% farther. At a share of 0.40 it would fly 28% farther. The electric aircraft also lands as heavy as it took off, so the landing speed and the landing loads are those of the full takeoff weight.

### Range in a headwind

The survey requirement from Chapter 1 must be satisfied in an 8 m/s wind. Into a headwind $w$, ground speed drops to $V - w$, so range becomes

:::{math}
:label: eq-lf-range-wind
R = \frac{E_\text{usable}\,(V - w)}{P_\text{bat}}
:::

The same tangent construction applies, except that the ray originates at $(w, 0)$ on the speed axis instead of the origin ({numref}`fig-lf-range`). For $w$ = 8 m/s, the tangent touches at 18.50 m/s and 111.47 W:

:::{math}
\begin{aligned}
\text{at } 18.50\ \text{m/s:}\qquad R &= \frac{3.6 \times 37.12 \times (18.50 - 8)}{111.47} = 12.6\ \text{km} \quad \\
\text{at } 15.09\ \text{m/s:}\qquad R &= \frac{3.6 \times 37.12 \times (15.09 - 8)}{83.97} = 11.3\ \text{km}
\end{aligned}
:::

Against an 8 m/s headwind, the optimal airspeed increases by 3.4 m/s. Holding the still-air speed reduces ground distance covered on the same battery energy.

:::{figure} figures/p91-range.svg
:label: fig-lf-range
:alt: Plot of battery power, from 0 to 250 watts, against airspeed from 0 to 35 meters per second, with a light gray band below 13.73 meters per second. A dashed blue curve, the battery power required, starts inside the band, has its lowest point at a filled circle labeled least power, 11.91 meters per second, rises steeply past 20 meters per second, and leaves the top of the plot near 26 meters per second. A filled circle at the edge of the band is labeled endurance, 13.73 meters per second. A thin gray straight line from the origin, labeled tangent, still air, touches the curve at a ringed filled circle labeled best range, 15.09 meters per second, and runs on about 2 meters per second past it. A second thin gray line starts at a black dot at 8 meters per second on the speed axis, labeled tangent from the headwind, 8 meters per second, touches the curve at a ringed filled circle labeled best range into the wind, 18.50 meters per second, and also runs on past it. Both lines are drawn over the curve.
:width: 85%

Computed battery power required in level flight for the example aircraft, showing the tangent constructions for maximum range. In still air the tangent starts at the origin; in an 8 m/s headwind it starts at 8 m/s on the horizontal axis, shifting the best-range speed from 15.09 m/s to 18.50 m/s. Near each tangent point the ray and curve nearly coincide, so small airspeed deviations have little effect on range.
:::

## The maximum level speed

{term}`Maximum level speed` occurs where full-throttle thrust available equals drag. At the reference battery state, this occurs at 31.83 m/s, where thrust and drag are both 7.58 N and the cells supply 420 W. Because maximum thrust depends on voltage, {numref}`tbl-lf-vmax` lists $V_\text{max}$ across all three battery states.

:::{table} Maximum level speed of the example aircraft across the three battery states at the built-up weight. Full and nominal pack cases include the voltage drop across the 0.028 Ω internal resistance.
:label: tbl-lf-vmax

| Battery state | Voltage | $V_\text{max}$, m/s |
| --- | --- | ---: |
| Reference battery state | 14.8 V at the speed controller | 31.8 |
| Full pack | 16.8 V open circuit | 34.1 |
| Nominal pack | 14.8 V open circuit | 30.4 |
:::

All three values match page 6.3 within 0.1 m/s. Aircraft weight changed little between Chapter 3 and the final build-up, and high-speed drag is almost entirely parasite drag, which is independent of weight. The full-pack value of 34.1 m/s was used on [page 8.1](../chapter-8/loads-and-vn-diagram.md) to establish the dive speed, which is appropriate for structural loads because the aircraft reaches its highest speed early in flight on a fresh pack.

On a full pack, maximum level speed is a burst condition: it draws 30.2 A against the 30 A continuous limit of the power-module wires (check 1). At the reference battery state, current drops to 26.5 A, within the continuous rating.

Maximum level speed also marks the upper end of the level-flight battery power curves. Above this speed, full-throttle thrust falls short of drag, no steady operating point exists, and the model returns no value, consistent with check 3.

:::{admonition} Your RFP
:class: rfp

Assignment A9 applies these methods to your team's aircraft.

- Which weight, center of gravity, and drag polar does your performance analysis use, and do they match your weight build-up and trimmed polar?
- Which battery state applies to each performance calculation, and which state does each requirement specify?
- Have you verified full-throttle current and power against every component limit, including the power-module wires, and determined the allowable burst duration?
- Where do your propeller data end, and how does your analysis handle speeds or throttle settings outside that range? At what rpm and throttle were your propeller and motor data measured, and how far from those conditions does your aircraft operate?
- What is the ratio of battery power to airframe thrust power at your cruise speed and at your minimum operating speed?
- Does your minimum-power speed lie above 1.2 times your stall speed, or does the stall margin govern your endurance speed?
- What are your endurance and range based on usable battery energy, and at what airspeeds?
- Which cruise speed does your mission closure assume, and how does it compare with the optimum speeds computed here?
- How much does your best-range speed increase in the required headwind, and how much range is lost if the pilot maintains the still-air speed?
- Which battery state did you use for maximum level speed, and which state did your structural analysis use for dive speed?
:::

:::{important} Summary
- A steady level-flight point occurs where propulsion thrust equals trimmed-polar drag. Outside the propeller data or above full throttle, no operating point exists and the model should return none.
- Total battery power is $P_\text{bat} = P_B + P_\text{av} + I_B^2R_\text{pack}$. Overall efficiency $DV/P_\text{bat}$ is lowest at low airspeed, where the motor runs at low throttle and fixed avionics power represents a larger share of total draw.
- Endurance is $E_\text{usable}/P_\text{bat}$ at minimum battery power, and range is $E_\text{usable}V/P_\text{bat}$ at the tangent ray from the origin. In a headwind $w$, the tangent originates at $(w, 0)$.
- The electric range equation $R = (E_\text{usable}/W)\,\eta\,(L/D)$ shows the three main design levers: battery energy per unit weight, overall propulsion efficiency, and lift-to-drag ratio.
- No operating speed is quoted below $1.2V_s$; for this aircraft, that stall margin sets the endurance speed.
- Full throttle is restricted to bursts of under one minute by the 30 A continuous rating of the power-module wires.
:::

:::{exercise} For discussion
:label: ex-level-flight

1. The closed-form minimum-power speed of this aircraft lies below its stall speed. Which design change would move it above the stall margin: a larger wing, a higher aspect ratio, or a lower $C_{D_0}$? Use [](#eq-lf-closed) and [](#eq-lf-stall) to justify your answer.
2. Suppose avionics power doubled. Using {numref}`tbl-lf-range-basis`, would the best-range speed increase or decrease, and by roughly how much? Sketch the resulting shift on {numref}`fig-lf-range`.
3. Suppose ground testing at cruise speed yields an overall efficiency of 0.50 instead of 0.578. Which of the five stages in the power chain would you investigate first, and how would you isolate and test each stage?
4. Using [](#eq-lf-range-eq), estimate the change in range if 100 g of payload is added with the same battery. Which of the three range levers is affected?
5. The headwind tangent construction assumes constant wind throughout the flight. For an out-and-back survey with wind aligned along the track, should the pilot fly the same airspeed on both legs? Explain using {numref}`fig-lf-range`.
:::

## References

- Hepperle, M. (2012). *Electric flight: Potential and limitations* (STO-MP-AVT-209, Paper 9). German Aerospace Center (DLR). https://elib.dlr.de/78726/1/MP-AVT-209-09.pdf

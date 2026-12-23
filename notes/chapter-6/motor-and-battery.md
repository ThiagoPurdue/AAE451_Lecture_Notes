---
title: "6.2 The motor, the battery, and the speed controller"
short_title: 6.2 Motor and battery
---

[Page 6.1](propellers.md) showed how to compute propeller thrust and shaft power at a known rotation speed. In the aircraft, an electric motor drives the propeller, drawing energy from a battery pack through a {term}`speed controller`. This page translates the design point into component sizing targets, introduces a simple circuit model for the motor and speed controller, and fits that model to static bench data.

:::{note} Key takeaways
- The design point specifies required shaft power. Dividing by motor-and-controller efficiency gives battery power, and dividing by pack voltage gives current.
- Three parameters characterize a brushless motor and speed controller: torque constant, drive resistance, and no-load current. Fit the first two to bench data and hold out one data point to validate the fit.
- Motor-and-controller efficiency emerges directly from the circuit model and varies with both current and throttle setting.
- Screen propeller rpm limits using the motor's no-load speed on a fully charged battery pack.
:::

## From the design point to a current

The constraint diagram in [Chapter 2](../chapter-2/design-point.md) established a {term}`design point` specified by wing loading and {term}`power loading` (takeoff weight divided by full-throttle {term}`shaft power`). For the [example survey aircraft](../chapter-1/needs-and-conops.md#example-aircraft) from Chapters 2 and 3, the required shaft power is

$$
P = \frac{W_0}{W/P} = \frac{35.26}{0.0724} = 487 \text{ W}
$$

Because the motor and speed controller dissipate a fraction of the input electrical power as heat, the battery must supply more than 487 W. [Chapter 3](../chapter-3/mission-energy.md) assumed a combined motor-and-controller efficiency $\eta_m = 0.80$, giving a battery power of

$$
P_B = \frac{P}{\eta_m} = \frac{487}{0.80} = 609 \text{ W}
$$

Current draw depends on pack voltage $V_B$. Chapter 3 selected a four-cell lithium polymer (4S LiPo) pack at 3.7 V nominal per cell, or $4 \times 3.7 = 14.8$ V:

$$
I = \frac{P_B}{V_B} = \frac{609}{14.8} = 41.1 \text{ A}
$$

These three figures establish initial component targets: a motor capable of 487 W at the shaft, paired with a battery pack and speed controller rated for at least 41.1 A. Because they rely on an assumed efficiency, [page 6.3](matching.md) replaces them with computed operating-point values.

## The thrust for the takeoff

Shaft power alone does not guarantee takeoff performance. Acceleration along the runway requires thrust at low airspeed, where a propeller operates least efficiently. Approximating thrust as constant over the {term}`ground roll`, the mean thrust required to reach liftoff speed $V_\text{TO}$ within distance $S_\text{TO}$ is

$$
\bar T = \frac{W_0\,V_\text{TO}^2}{2\,g\,S_\text{TO}} + \bar D + \mu\left(W_0 - \bar L\right)
$$

The first term provides linear acceleration, the second term $\bar D$ represents aerodynamic drag (here $D$ denotes drag rather than propeller diameter), and the third accounts for rolling friction on the weight still supported by the landing gear. We evaluate mean lift and drag at $V_\text{TO}/\sqrt 2$, where dynamic pressure is half its liftoff value.

For the example aircraft, liftoff speed is 1.2 times stall speed ($1.2 \times 12 = 14.4$ m/s), required ground roll is 30 m, and rolling friction coefficient is $\mu = 0.08$. The acceleration term is

$$
\frac{35.26 \times 14.4^2}{2 \times 9.81 \times 30} = 12.42 \text{ N}
$$

With wing area 0.314 m², the mean dynamic pressure times wing area is

$$
\bar q\,S = \frac{1}{2} \times 1.225 \times \frac{14.4^2}{2} \times 0.314 = 19.94 \text{ N}
$$

At a ground-roll lift coefficient of 0.5, the clean drag polar from [page 5.2](../chapter-5/drag-buildup.md) gives $C_{D,\text{TO}} = 0.0369 + 0.0503 \times 0.5^2 = 0.0495$. The resulting aerodynamic and friction forces are:

- Lift: $0.5 \times 19.94 = 9.97$ N
- Drag: $0.0495 \times 19.94 = 0.987$ N
- Rolling friction: $0.08 \times (35.26 - 9.97) = 2.023$ N

Summing all three contributions yields

$$
\bar T = 12.42 + 0.987 + 2.023 = 15.43 \text{ N}
$$

This required mean thrust equals 0.44 of takeoff weight, with acceleration accounting for 80% of the total. Any candidate propulsion system must deliver at least 15.43 N mean thrust between rest and 14.4 m/s. [Page 6.3](matching.md) re-evaluates the ground roll using the full speed-dependent thrust curve.

## What each part limits

An electric propulsion system comprises four main components. {numref}`tbl-parts` summarizes the key datasheet parameters and the design limits they govern.

:::{table} Key specification-sheet parameters and design limits for each propulsion component.
:label: tbl-parts

| Part | Numbers to read | What they limit |
| --- | --- | --- |
| Motor | Speed constant, no-load current, winding resistance, maximum continuous current and power, mass | Rotation speed, torque, heating |
| Propeller | Diameter, pitch, rotation speed limit | Thrust, shaft power, clearance |
| Speed controller | Maximum continuous current, supply for the avionics | Current, with a margin |
| Battery pack | Number of cells, capacity, discharge rate, mass, size | Voltage, energy, current, the space it needs |

:::

These four components cannot be chosen independently: cell count sets voltage, voltage sets rotation speed, rotation speed sets current draw, and current draw sizes both the speed controller and battery pack. Always evaluate complete motor, propeller, and battery combinations against one another.

## The motor as a circuit

A spinning electric motor acts simultaneously as a generator, producing a {term}`back voltage` proportional to its angular velocity. To first order, we model the motor and speed controller together as this voltage source in series with an effective resistance, plus a constant no-load current representing friction and magnetic core losses (Drela, 2007; {numref}`fig-motor-circuit`).

The speed controller delivers a fraction of pack voltage to the motor. Denoting this fraction as the {term}`throttle setting` $\delta_t$ (from 0 to 1), the applied voltage is $V_m = \delta_t\,V_B$ (subscripted $V_B$ and $V_m$ denote voltages, while bare $V$ denotes flight speed). The difference between applied voltage and back voltage drives motor winding current $I$ through the drive resistance. At partial throttle, battery current is lower than motor current: the speed controller draws $\delta_t\,I$ from the pack.

:::{figure} figures/p62-motor-circuit.svg
:label: fig-motor-circuit
:alt: Circuit diagram drawn from top to bottom. At the top a pack with its resistance supplies the battery current at the pack voltage V B. In the middle a box is the speed controller, with the throttle setting delta t. Below it the motor current I goes through the drive resistance R, where the voltage I R is lost, to the motor, whose back voltage is K t times omega. A shaft leaves the motor with a curved arrow for the shaft torque Q m.
:width: 55%

Schematic, adapted from Drela (2007). Applied voltage $V_m$ equals back voltage plus the resistive voltage drop across the drive resistance.
:::

Two governing equations describe the electrical loop and shaft torque:

:::{math}
:label: eq-motor
V_m = K_t\,\omega + I\,R
\qquad\qquad
Q_m = K_t\left(I - I_0\right)
:::

- $K_t$ is the {term}`torque constant` in N·m/A (numerically identical to the back-EMF constant in V·s/rad).
- $R$ is the total {term}`drive resistance` in ohms, combining motor windings, speed controller, wiring, and connectors.
- $I_0$ is the {term}`no-load current`, required to overcome mechanical friction and magnetic core losses.
- $\omega$ is angular velocity in rad/s, and $Q_m$ is shaft torque.

Motor datasheets rarely list $K_t$ directly; instead, they report the {term}`speed constant` $K_v$ in rpm/V, which is its inverse in conventional units:

$$
K_t = \frac{60}{2\pi\,K_v}
$$

Solving the first equation of [](#eq-motor) for current $I$ and substituting into the second yields shaft torque as a linear function of angular velocity:

:::{math}
:label: eq-motor-torque
Q_m = K_t\left(\frac{\delta_t\,V_B - K_t\,\omega}{R} - I_0\right)
:::

{numref}`fig-motor-lines` plots this torque-speed relation for the example motor at three throttle settings, using the constants fitted below.

:::{figure} figures/p62-motor-lines.svg
:label: fig-motor-lines
:alt: Plot of motor torque, from 0 to 0.8 newton meters, against rotation speed from 0 to 12,000 rpm. Three steep parallel straight lines fall to the right, each ending in a filled circle at zero torque: full throttle at 10,900 rpm, a throttle setting of 0.75 at 8,200 rpm, and a throttle setting of 0.5 at 5,400 rpm. A small triangle on one line marks the slope: 1,000 rpm slower, 0.30 newton meters and 23 A more. A horizontal dashed line at 0.63 newton meters marks the torque at the maximum continuous current of 50 A.
:width: 85%

Torque-speed characteristics of the example motor at 14.8 V. Because the lines are steep, slowing the motor by 1,000 rpm increases shaft torque by 0.30 N·m and current by 23 A.
:::

Because these lines are steep, a slightly heavier propeller slows the motor modestly while driving torque and current up sharply. Reducing throttle shifts the line to the left without changing its slope.

## A specification sheet

The example motor used in these notes is a representative synthetic design whose datasheet parameters appear in {numref}`tbl-motor-spec`.

:::{table} Specification sheet for the example motor.
:label: tbl-motor-spec

| Quantity | Value |
| --- | ---: |
| Speed constant, $K_v$ | 760 rpm/V |
| No-load current, $I_0$ | 1.1 A at 10 V |
| Winding resistance | 0.042 Ω |
| Maximum continuous current | 50 A |
| Maximum continuous power, four cells | 750 W |
| Mass | 170 g |

:::

Four items on a motor datasheet warrant careful attention:

- **Maximum power depends on cell count.** Always use the rating specified for your actual battery configuration.
- **Published resistance covers the motor windings alone**, excluding the speed controller, wires, and connectors.
- **No-load current is measured at a single test voltage.** In our first-order model, we treat it as constant.
- **Published $K_v$ is measured unloaded.** When loaded bench data yield a different effective value, use the bench-fitted value for performance predictions.

Cite the manufacturer's specification sheet for every constant you adopt.

## The bench table

Many manufacturers publish static bench-test tables listing one motor at a fixed supply voltage across several propellers. {numref}`tbl-bench` provides a synthetic bench table for our example motor, including realistic experimental scatter. Voltage and current are measured at the speed-controller input, and static thrust is listed in grams-force (multiply by 9.81 / 1,000 to convert to newtons).

:::{table} Static bench data for the example motor at 14.8 V across five propellers.
:label: tbl-bench

| Propeller | Current (A) | Electrical power (W) | Rotation speed (rpm) | Thrust (g) | Thrust per watt (g/W) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 10 × 5 | 18.7 | 277 | 10,120 | 1,450 | 5.23 |
| 10 × 7 | 23.3 | 345 | 9,960 | 1,560 | 4.52 |
| 11 × 5.5 | 23.6 | 349 | 9,930 | 1,860 | 5.33 |
| 11 × 8.5 | 36.9 | 546 | 9,290 | 1,920 | 3.52 |
| 11 × 10 | 47.4 | 702 | 8,900 | 1,730 | 2.46 |

:::

Three practical trends are apparent in this table:

- **Higher propeller load slows the motor and raises current.** From the 10 × 5 to the 11 × 10, rotation speed drops by 1,220 rpm while current climbs from 18.7 A to 47.4 A.
- **Higher pitch does not guarantee higher static thrust.** The 11 × 10 draws 702 W for only 1,730 g of static thrust, whereas the 11 × 8.5 delivers 1,920 g at 546 W. Higher pitch pays off at cruise speed rather than at rest ([page 6.1](propellers.md)).
- **Thrust per watt is purely a static metric.** It peaks for large-diameter, low-pitch propellers and says little about cruise efficiency.

## Fitting the motor to the bench table

Each row of {numref}`tbl-bench` supplies a measured current-speed pair at a known input voltage, which must satisfy the first equation of [](#eq-motor) for a single pair of constants $K_t$ and $R$. Estimating two unknowns from multiple rows is a straightforward linear least-squares fit.

We fit four of the five rows, holding out the 11 × 8.5 row (our chosen propeller) to validate the model independently. The least-squares fit yields

$$
K_t = 0.01291 \text{ N}{\cdot}\text{m/A} \qquad\qquad R = 0.0582\ \Omega
$$

with a root-mean-square voltage residual of 0.02 V across the four fitted rows and a maximum residual of 0.03 V. Comparing these fitted constants against the datasheet provides a sanity check:

- **Speed constant.** $K_t = 0.01291$ N·m/A corresponds to 740 rpm/V, 2.6% lower than the datasheet value of 760 rpm/V ($60 / (2\pi \times 760) = 0.01256$ N·m/A). Differences of a few percent in either direction are typical because datasheet $K_v$ is measured unloaded and with a different controller.
- **Drive resistance.** The fitted 0.0582 Ω is 1.4 times the 0.042 Ω bare winding resistance, reflecting added resistance in the speed controller, wires, and connectors. A fitted value lower than the published winding resistance would signal a measurement or fitting error.

Because input voltage and current were measured ahead of the speed controller, the fitted resistance $R$ already captures controller losses. Do not apply an additional speed-controller efficiency factor on top of this model, or you will double-count those losses.

**Scope of the fit.** All bench rows were recorded at full throttle: 14.8 V, 18.7 to 47.4 A, and 8,900 to 10,120 rpm. Applying the model at partial throttle extrapolates beyond this test envelope, so collect partial-throttle bench data before making sizing decisions (such as downsizing a battery) that depend heavily on partial-throttle efficiency. Note also that $\delta_t$ represents the fraction of pack voltage applied to the motor, not the transmitter stick position; the mapping between stick position and voltage fraction varies by speed controller.

**Validating against the held-out row.** With the 11 × 8.5 propeller, the motor draws 36.9 A. The resistive drop is $36.9 \times 0.0582 = 2.15$ V, leaving $14.8 - 2.15 = 12.65$ V of back voltage and predicting

$$
\omega = \frac{12.65}{0.01291} = 979.9 \text{ rad/s}
$$

or $979.9 \times 60 / (2\pi) = 9{,}357$ rpm, just 0.7% above the measured 9,290 rpm. By comparison, bare datasheet constants predict $(14.8 - 36.9 \times 0.042) \times 760 = 10{,}070$ rpm, an 8% overestimate ({numref}`fig-bench-fit`).

Evaluating the same held-out row in reverse illustrates current sensitivity. At the measured 9,290 rpm (972.8 rad/s), back voltage is $0.01291 \times 972.8 = 12.56$ V, predicting a current of

$$
I = \frac{14.8 - 12.56}{0.0582} = 38.5 \text{ A}
$$

which is 4.3% higher than the measured 36.9 A. Because the motor's torque-speed slope is steep, a small discrepancy in rpm translates into a much larger discrepancy in current. Expect current predictions from this first-order model to be accurate within roughly 5%.

:::{figure} figures/p62-bench-fit.svg
:label: fig-bench-fit
:alt: Plot of rotation speed, from 8,000 to 12,000 rpm with a break mark on the axis, against current from 0 to 60 A. Four filled points, each named by its propeller, at 18.7, 23.3, 23.6, and 47.4 A lie on a heavy straight line that falls from 10,950 rpm at zero current. An open circle at 36.9 A and 9,290 rpm, the 11 × 8.5 row left out of the fit, lies just below the line. A thin gray line from the specification sheet starts at 11,248 rpm, 300 rpm above the fitted line at zero current and 970 rpm above it at 60 A.
:width: 85%

Linear fit to four rows of the example bench table. The fitted line predicts the held-out 11 × 8.5 point within 0.7%, whereas the datasheet line overpredicts rotation speed across the entire current range. Note that the vertical axis begins at 8,000 rpm.
:::

## Where the electrical power goes

With the motor constants established, we can break down power losses for any bench run. Taking the 11 × 5.5 row, where $\omega = 2\pi \times 9{,}930 / 60 = 1{,}039.9$ rad/s:

- Electrical input power: $14.8 \times 23.6 = 349.3$ W
- Resistive heat loss in the drive: $23.6^2 \times 0.0582 = 32.4$ W
- No-load mechanical and core loss ($I_0\,K_t\,\omega$): $1.1 \times 0.01291 \times 1{,}039.9 = 14.8$ W
- Delivered shaft power: $349.3 - 32.4 - 14.8 = 302.1$ W

The resulting motor-and-controller efficiency for this run is $302.1 / 349.3 = 0.865$ ({numref}`fig-power-split`).

:::{figure} figures/p62-power-split.svg
:label: fig-power-split
:alt: One horizontal bar for the battery power of one bench run, 349.3 W, divided into three parts. Shaft power, 302.1 W, 86.5%. Heat in the drive resistance, 32.4 W, 9.3%. No-load loss, 14.8 W, 4.2%.
:width: 80%

Power breakdown for the 11 × 5.5 bench run. At this current, resistive heating is roughly twice the no-load loss.
:::

This computed shaft power also provides a cross-check against wind-tunnel propeller data. For the 11 × 5.5 row, static thrust is $1.860 \times 9.81 = 18.25$ N and rotation speed is $9{,}930 / 60 = 165.5$ rev/s. Using $D^4 = 0.006094 \text{ m}^4$ and $D^5 = 0.001703 \text{ m}^5$, the dimensionless coefficients from [page 6.1](propellers.md) are

$$
C_T = \frac{18.25}{1.225 \times 165.5^2 \times 0.006094} = 0.0893
\qquad
C_P = \frac{302.1}{1.225 \times 165.5^3 \times 0.001703} = 0.0319
$$

Published static wind-tunnel values for this propeller are 0.0903 and 0.0323 (Brandt et al., n.d.), agreeing within 1.1% and 1.2%. Because our synthetic bench table was generated near the UIUC values, this close match mainly confirms our arithmetic; with real hardware, a discrepancy exceeding 10% indicates that either the motor bench data or the propeller database does not accurately represent your parts.

## The efficiency of the motor and speed controller

Expressing combined motor-and-controller efficiency $\eta_m = P / P_B$ via [](#eq-motor) gives

$$
\eta_m = \frac{P}{P_B} = \left(1 - \frac{I_0}{I}\right)\left(1 - \frac{I\,R}{V_m}\right)
$$

No-load losses dominate the first factor at low current, whereas resistive heating dominates the second factor at high current. Peak efficiency occurs at an intermediate current $I = \sqrt{I_0 V_m / R}$. At full throttle (14.8 V), this optimum is

$$
\sqrt{\frac{1.1 \times 14.8}{0.0582}} = 16.7 \text{ A}
$$

reaching an efficiency of 0.87 ({numref}`fig-motor-efficiency`).

:::{figure} figures/p62-motor-efficiency.svg
:label: fig-motor-efficiency
:alt: Plot of the efficiency of the motor and speed controller, from 0 to 1, against motor current from 0 to 60 A, at two throttle settings, both rising steeply from zero at 1.1 A. The solid curve for full throttle is 0.71 at 4 A, peaks at 0.87 at 16.7 A, and falls slowly to 0.79 at 50 A. The dashed curve for a throttle setting of 0.75 peaks at 0.85 at 14.5 A and falls to 0.72 at 50 A. A vertical dashed line marks the maximum continuous current at 50 A.
:width: 85%

Computed motor-and-controller efficiency for the example motor at 14.8 V. Efficiency peaks at moderate current and drops across the full current range at partial throttle.
:::

At the 50 A continuous current limit, efficiency declines to 0.79; at a light load of 4 A, it drops to 0.71. At a throttle setting of 0.75, peak efficiency falls to 0.85 (at 14.5 A) and drops to 0.72 at 50 A. Clearly, a single assumed value like 0.80 cannot remain accurate across all flight phases.

## The battery pack

The battery pack must meet voltage, energy, and discharge-current requirements simultaneously. As with the motor, the example pack specifications below are synthetic.

**Voltage.** Standard lithium polymer cells operate at 3.6 to 3.7 V nominal and charge to 4.2 V (Battery University, 2023). Four cells in series provide a {term}`nominal voltage` of 14.8 V and a fully charged voltage of $4 \times 4.2 = 16.8$ V.

**Energy.** Chapter 3 established a required stored energy of 45.96 Wh, or 3.11 Ah at 14.8 V. Selecting the next standard commercial capacity, 3.3 Ah, provides $14.8 \times 3.3 = 48.84$ Wh. At the 150 Wh/kg specific energy assumed in Chapter 3, pack mass is $48.84 / 150 = 0.326$ kg, slightly above the 0.306 kg budget allocation.

**Current.** Pack {term}`discharge rate` is current divided by capacity (expressed in C, or h⁻¹). Our example pack carries a 30C continuous rating (30 per hour), allowing up to $30 \times 3.3 = 99$ A. The estimated peak current of 41.1 A corresponds to a comfortable $41.1 / 3.3 = 12.5$ per hour.

**Voltage under load.** The resistance of the battery and of the wires causes the terminal voltage to sag under current draw. With 0.028 Ω between the cells and speed controller, 41.1 A produces a voltage drop of $41.1 \times 0.028 = 1.15$ V. Consequently, a fully charged pack delivers $16.8 - 1.15 = 15.65$ V at the controller input, while a pack discharged to nominal open-circuit voltage delivers $14.8 - 1.15 = 13.65$ V.

As a result, controller input voltage varies continuously with both state of charge and current ({numref}`fig-pack-voltage`). Throughout this chapter, baseline performance calculations use 14.8 V at the controller input, while component limit checks use a fully charged pack where current and rpm reach their maxima.

Always specify the state of charge implied by your chosen reference voltage. At static full throttle, the example system draws 36.5 A ([page 6.3](matching.md)), losing $36.5 \times 0.028 = 1.02$ V across pack resistance. Maintaining 14.8 V at the speed controller under that load requires an open-circuit pack voltage of $14.8 + 1.02 = 15.82$ V (3.96 V per cell), representing a pack early in its discharge. Because a pack at nominal open-circuit voltage produces lower thrust, page 6.3 also checks takeoff performance at that depleted state.

:::{figure} figures/p62-pack-voltage.svg
:label: fig-pack-voltage
:alt: Plot of the voltage at the speed controller, from 0 to 18 V, against battery current from 0 to 60 A. Two straight lines fall slowly to the right, one for a full pack from 16.8 V with no load and one for a pack at its nominal voltage from 14.8 V with no load. Plus signs mark 15.65 V and 13.65 V at 41.1 A, one on each line. A filled circle at 14.8 V and 36.5 A, the point of the performance numbers of page 6.3, lies between the two lines.
:width: 85%

Speed-controller input voltage versus current for the example pack (internal resistance 0.028 Ω). The 14.8 V performance reference point sits between a freshly charged pack and one at nominal open-circuit voltage.
:::

As noted earlier, the motor, speed controller, and battery pack in this example (along with their ratings) are synthetic values created for these notes.

## The speed controller

Size the speed controller based on maximum continuous current, applying a safety margin above peak predicted motor current. Using a 1.2 margin on our initial 41.1 A estimate gives $1.2 \times 41.1 = 49.3$ A, leading us to select a 60 A controller. Many speed controllers also incorporate a regulator powering the receiver and servos; [Chapter 7](../chapter-7/power-and-wiring.md) sizes that auxiliary load.

## The first check: the rotation speed of the propeller

One structural limit can be screened directly from datasheets before any torque matching. Centrifugal loads increase with rpm squared, so manufacturers specify a maximum allowable rotation speed. For APC thin electric propellers, the recommended limit is 150,000 rpm divided by diameter in inches (APC Propellers, n.d.):

$$
\frac{150{,}000}{11} = 13{,}636 \text{ rpm}
$$

Compare this limit against the highest speed the motor can theoretically reach: unloaded on a fully charged pack. Using the no-load speed is conservative because aerodynamic torque always slows the motor, and checking at 16.8 V accounts for the 13.5% voltage increase above nominal at takeoff. Taking the higher of published and fitted speed constants (760 rpm/V) gives

$$
760 \times 16.8 = 12{,}768 \text{ rpm}
$$

Our example motor clears the limit cleanly. Consider instead a higher-$K_v$ winding of the same motor at 820 rpm/V chosen for extra power: at nominal voltage it reaches $820 \times 14.8 = 12{,}136$ rpm (within the limit), but on a freshly charged pack it reaches $820 \times 16.8 = 13{,}776$ rpm, exceeding the limit ({numref}`fig-speed-check`).

Treat this no-load calculation as an initial screening check. Any motor that passes is structurally safe under all load conditions. A candidate that exceeds the limit unloaded need not be rejected immediately; instead, compute its loaded rpm on a full pack ([page 6.3](matching.md)) and compare that loaded value against the limit.

:::{figure} figures/p62-speed-check.svg
:label: fig-speed-check
:alt: Horizontal bar chart of rotation speed with no load for two motor windings at two pack voltages, with a vertical dashed line at the limit of the 11 inch propeller, 13,636 rpm. 760 rpm/V on a nominal pack at 14.8 V, 11,248 rpm. 760 rpm/V on a full pack at 16.8 V, 12,768 rpm. 820 rpm/V on a nominal pack, 12,136 rpm. 820 rpm/V on a full pack, 13,776 rpm, the one bar with a heavier edge and the words over the limit.
:width: 90%

No-load rotation speed screening for two motor windings compared with the propeller manufacturer's rpm limit (APC Propellers, n.d.). The 820 rpm/V winding clears the limit at nominal voltage but exceeds it on a fully charged pack.
:::

Verifying electrical current and power limits requires finding the loaded operating speed with the propeller installed, which is the subject of [page 6.3](matching.md).

:::{admonition} Your RFP
:class: rfp

Assignment A6 applies the methods on this page.

- What required shaft power follows from your design point, and what battery power and current result? Which efficiencies did you assume?
- The RFP caps propulsion electrical power. Where in this calculation chain does that cap apply: at the shaft or at the battery?
- What mean takeoff thrust does your aircraft require? Which term dominates, and which RFP parameter drives it?
- What bench test data do you have for your candidate motor? How many rows did you include in the fit, and how many did you hold out for validation?
- What is your motor's no-load rpm on a full pack, and how does it compare with your propeller's rpm limit?
:::

:::{important} Summary
- The design point determines required shaft power, assumed efficiency gives battery power, and pack voltage sets initial target current; a mean-thrust ground-roll calculation gives an initial takeoff thrust target.
- A brushless drive is modeled by torque constant, drive resistance, and no-load current. Fit the first two to input-side bench data, validate against a held-out row, and avoid double-counting controller losses.
- Terminal voltage varies with state of charge and current draw. Report the reference voltage used for performance predictions, and screen component limits on a fully charged pack.
:::

:::{exercise} For discussion
:label: ex-motor-and-battery

1. A team multiplies $K_v = 760$ rpm/V by 14.8 V and reports that its propeller turns at 11,248 rpm. Identify two physical reasons why the actual rotation speed is lower.
2. Fitting a bench table produces a drive resistance smaller than the datasheet winding resistance. List three possible causes to investigate.
3. Two battery packs store equal energy, one configured with three cells in series (3S) and the other with six (6S). How does switching from 3S to 6S affect motor $K_v$, speed-controller current rating, and wire sizing?
4. A motor draws 4 A in cruise while its efficiency peaks at 16.7 A. What propulsion change would improve cruise efficiency, and what penalty would it impose at takeoff?
:::

## References

- APC Propellers. (n.d.). *RPM limits*. Landing Products. https://www.apcprop.com/technical-information/rpm-limits/
- Battery University. (2023). *BU-205: Types of Lithium-ion*. https://batteryuniversity.com/article/bu-205-types-of-lithium-ion
- Brandt, J. B., Deters, R. W., Ananda, G. K., Dantsker, O. D., & Selig, M. S. (n.d.). *UIUC Propeller Database, Volumes 1 to 4*. University of Illinois at Urbana-Champaign. https://m-selig.ae.illinois.edu/props/propDB.html
- Drela, M. (2007). *First-Order DC Electric Motor Model*. Massachusetts Institute of Technology. https://web.mit.edu/drela/Public/web/qprop/motor1_theory.pdf

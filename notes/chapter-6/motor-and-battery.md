---
title: "6.2 The motor, the battery, and the speed controller"
short_title: 6.2 Motor and battery
---

[Page 6.1](propellers.md) gave the thrust and the shaft power of a propeller at a known rotation speed. The motor turns the propeller, and the battery feeds the motor through the {term}`speed controller`. This page turns the design point into the numbers that these parts have to meet, describes each part with a small model, and fits the motor model to a bench table.

:::{note} What to take from this page
- The design point gives a shaft power. Divide it by the efficiency of the motor and speed controller for the battery power. Divide that by the pack voltage for the current.
- A motor is described by three numbers: a torque constant, a drive resistance, and a no-load current. Fit the first two to bench data, and keep one row out of the fit to test it.
- The efficiency of the motor and speed controller comes out of the model. It changes with the current and with the throttle setting.
- Check the rotation speed limit of the propeller with no load on a fully charged pack.
:::

## From the design point to a current

The constraint diagram of [Chapter 2](../chapter-2/design-point.md) ended in a {term}`design point`: a wing loading and a {term}`power loading`. The power loading is the takeoff weight divided by the {term}`shaft power` at full throttle. For the invented survey aircraft of Chapters 2 and 3 the shaft power follows:

$$
P = \frac{W_0}{W/P} = \frac{35.26}{0.0724} = 487 \text{ W}
$$

This is power at the shaft. The battery supplies more, because the motor and the speed controller lose part of the power as heat. [Chapter 3](../chapter-3/mission-energy.md) assumed an efficiency $\eta_m = 0.80$ for the two together, so the battery power is

$$
P_B = \frac{P}{\eta_m} = \frac{487}{0.80} = 609 \text{ W}
$$

The current depends on the pack voltage $V_B$. Chapter 3 took a pack of four lithium polymer cells in series, at 3.7 V each, which is $4 \times 3.7 = 14.8$ V:

$$
I = \frac{P_B}{V_B} = \frac{609}{14.8} = 41.1 \text{ A}
$$

These three numbers start the search for parts: a motor for 487 W at the shaft, and a pack and a speed controller for 41.1 A. They rest on an assumed efficiency. [Page 6.3](matching.md) replaces them with computed values.

## The thrust for the takeoff

The power is not the whole requirement. The takeoff needs thrust at low speed, where a propeller is least efficient. We take the thrust as constant over the {term}`ground roll` and find the value that brings the aircraft to its liftoff speed $V_\text{TO}$ within the distance $S_\text{TO}$:

$$
\bar T = \frac{W_0\,V_\text{TO}^2}{2\,g\,S_\text{TO}} + \bar D + \mu\left(W_0 - \bar L\right)
$$

The first term is the force that accelerates the aircraft. The second, $\bar D$, is the drag (in this equation $D$ is the drag and not the diameter), and the third is the rolling friction on the part of the weight that the wing does not carry yet. We take the drag and the lift at the speed $V_\text{TO}/\sqrt 2$, where the dynamic pressure is half of its value at liftoff.

For the example, the liftoff speed is 1.2 times the stall speed, $1.2 \times 12 = 14.4$ m/s, the required ground roll is 30 m, and the friction coefficient is $\mu = 0.08$. The first term is

$$
\frac{35.26 \times 14.4^2}{2 \times 9.81 \times 30} = 12.42 \text{ N}
$$

The mean dynamic pressure times the wing area of 0.314 m² is

$$
\bar q\,S = \frac{1}{2} \times 1.225 \times \frac{14.4^2}{2} \times 0.314 = 19.94 \text{ N}
$$

On the ground the lift coefficient is 0.5, and the clean polar of [page 5.2](../chapter-5/drag-buildup.md) gives $C_{D,\text{TO}} = 0.0369 + 0.0503 \times 0.5^2 = 0.0495$. Then:

- the lift is $0.5 \times 19.94 = 9.97$ N;
- the drag is $0.0495 \times 19.94 = 0.987$ N;
- the friction is $0.08 \times (35.26 - 9.97) = 2.023$ N.

Together,

$$
\bar T = 12.42 + 0.987 + 2.023 = 15.43 \text{ N}
$$

This is 0.44 of the takeoff weight, and 80% of it is the acceleration. A candidate system has to give a mean thrust of 15.43 N from rest to 14.4 m/s. [Page 6.3](matching.md) checks the takeoff again with the computed thrust curve.

## What each part limits

Four parts make the system. {numref}`tbl-parts` lists what to read on the specification sheet of each one.

:::{table} The numbers to read for each part of the propulsion system.
:label: tbl-parts

| Part | Numbers to read | What they limit |
| --- | --- | --- |
| Motor | Speed constant, no-load current, winding resistance, maximum continuous current and power, mass | Rotation speed, torque, heating |
| Propeller | Diameter, pitch, rotation speed limit | Thrust, shaft power, clearance |
| Speed controller | Maximum continuous current, supply for the avionics | Current, with a margin |
| Battery pack | Number of cells, capacity, discharge rate, mass, size | Voltage, energy, current, the space it needs |

:::

The parts are not chosen one at a time. The number of cells sets the voltage, the voltage sets the rotation speed, the rotation speed sets the current, and the current sets the speed controller and the pack. Compare complete systems: one motor, one propeller, and one pack against another set of three.

## The motor as a circuit

A turning motor is also a generator: it produces a {term}`back voltage` in proportion to its rotation speed. To a good first estimate a motor is this voltage source in series with a resistance, with a constant current lost to friction (Drela, 2007). We use that model of the motor for the motor and its speed controller together ({numref}`fig-motor-circuit`).

The speed controller applies a share of the pack voltage to the motor. We call this share the {term}`throttle setting` $\delta_t$, from 0 to 1, so the applied voltage is $V_m = \delta_t\,V_B$. A $V$ with the subscript $B$ or $m$ is a voltage, and $V$ alone is the flight speed. The difference between the applied voltage and the back voltage drives the motor current $I$ through the drive resistance. The battery current is smaller than the motor current at part throttle: the speed controller takes $\delta_t\,I$ from the pack.

:::{figure} figures/p62-motor-circuit.svg
:label: fig-motor-circuit
:alt: Circuit diagram drawn from top to bottom. At the top a pack with its resistance supplies the battery current at the pack voltage V B. In the middle a box is the speed controller, with the throttle setting delta t. Below it the motor current I goes through the drive resistance R, where the voltage I R is lost, to the motor, whose back voltage is K t times omega. A shaft leaves the motor with a curved arrow for the shaft torque Q m.
:width: 55%

Schematic, after Drela (2007). The applied voltage $V_m$ is the back voltage plus the voltage lost in the drive resistance.
:::

Two equations describe the loop and the shaft:

:::{math}
:label: eq-motor
V_m = K_t\,\omega + I\,R
\qquad\qquad
Q_m = K_t\left(I - I_0\right)
:::

- $K_t$ is the {term}`torque constant`, in N·m/A. The same number, in V·s/rad, gives the back voltage.
- $R$ is the {term}`drive resistance`, in ohms: the windings, the speed controller, the wires, and the connectors together.
- $I_0$ is the {term}`no-load current`, the current the motor draws to turn itself against friction and magnetic losses.
- $\omega$ is the rotation speed in rad/s, and $Q_m$ is the torque at the shaft.

Specification sheets do not give $K_t$. They give the {term}`speed constant` $K_v$, in revolutions per minute (rpm) per volt, which is its inverse, in other units:

$$
K_t = \frac{60}{2\pi\,K_v}
$$

Solve the first equation of [](#eq-motor) for the current and put it in the second. The torque of the motor is then a straight line in the rotation speed:

:::{math}
:label: eq-motor-torque
Q_m = K_t\left(\frac{\delta_t\,V_B - K_t\,\omega}{R} - I_0\right)
:::

{numref}`fig-motor-lines` draws it for the motor of the example at three throttle settings, with the constants that we find below.

:::{figure} figures/p62-motor-lines.svg
:label: fig-motor-lines
:alt: Plot of motor torque, from 0 to 0.8 newton meters, against rotation speed from 0 to 12,000 rpm. Three steep parallel straight lines fall to the right, each ending in a filled circle at zero torque: full throttle at 10,900 rpm, a throttle setting of 0.75 at 8,200 rpm, and a throttle setting of 0.5 at 5,400 rpm. A small triangle on one line marks the slope: 1,000 rpm slower, 0.30 newton meters and 23 A more. A horizontal dashed line at 0.63 newton meters marks the torque at the maximum continuous current of 50 A.
:width: 85%

Computed for the invented motor of the example at 14.8 V. The lines are steep: a motor that is slowed by 1,000 rpm gives 0.30 N·m more torque and draws 23 A more.
:::

A larger propeller slows the motor a little, and the torque and the current rise a lot. A lower throttle setting moves the line to the left with the same slope.

## A specification sheet

The motor of the example is invented for these notes. {numref}`tbl-motor-spec` is what its specification sheet would give.

:::{table} Specification of the invented motor of the example.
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

Read such a sheet with care in four places.

- **The maximum power is quoted for one number of cells.** Use the value for the pack you fly.
- **The resistance is that of the winding alone.**
- **The no-load current is measured at one voltage.** We use it as a constant.
- **The speed constant is the maker's number, with no load.** When a bench test with a propeller gives another value, use the bench value for the performance.

Cite the specification sheet of the maker for every constant.

## The bench table

Many makers publish a table of static runs: one motor, one voltage, several propellers. {numref}`tbl-bench` is such a table for the motor of the example, invented too, with the scatter that a real table has. The voltage and the current are measured at the input of the speed controller. Such tables give the thrust in grams. Multiply by 9.81 / 1,000 for newtons.

:::{table} Bench table of the invented motor of the example: static runs at 14.8 V with five propellers.
:label: tbl-bench

| Propeller | Current (A) | Electrical power (W) | Rotation speed (rpm) | Thrust (g) | Thrust per watt (g/W) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 10 × 5 | 18.7 | 277 | 10,120 | 1,450 | 5.23 |
| 10 × 7 | 23.3 | 345 | 9,960 | 1,560 | 4.52 |
| 11 × 5.5 | 23.6 | 349 | 9,930 | 1,860 | 5.33 |
| 11 × 8.5 | 36.9 | 546 | 9,290 | 1,920 | 3.52 |
| 11 × 10 | 47.4 | 702 | 8,900 | 1,730 | 2.46 |

:::

The table already shows how the system behaves.

- **A larger load slows the motor.** From the first row to the last the rotation speed falls by 1,220 rpm and the current rises from 18.7 A to 47.4 A.
- **More pitch is not more thrust at rest.** The 11 × 10 draws 702 W for 1,730 g. The 11 × 8.5 gives 1,920 g for 546 W. The extra pitch helps at high flight speed, as on [page 6.1](propellers.md).
- **Thrust per watt is a number for an aircraft at rest.** It is highest with a large diameter and a low pitch, and it does not describe the cruise.

## Fitting the motor to the bench table

Each row of the table is one measured pair of current and rotation speed at a known voltage. The first equation of [](#eq-motor) has to hold in every row, with the same $K_t$ and the same $R$. Two unknowns and several rows is a least-squares problem.

We fit four of the five rows. The fifth, the 11 × 8.5, is the propeller of our example, and we keep it out of the fit to test the result. The fit gives

$$
K_t = 0.01291 \text{ N}{\cdot}\text{m/A} \qquad\qquad R = 0.0582\ \Omega
$$

and the four rows agree with the fitted line with a root mean square difference of 0.02 V. The largest difference is 0.03 V. Compare the two constants with the specification sheet.

- **The speed constant.** $K_t = 0.01291$ N·m/A is 740 rpm/V. The specification sheet gives 760, and that value gives $60 / (2\pi \times 760) = 0.01256$ N·m/A. The two differ by 2.6%. A fitted and a published speed constant usually differ by a few percent, in either direction, because the published one is measured with no load and with another speed controller. The test of the fit is the row that was left out, below.
- **The drive resistance.** The fitted 0.0582 Ω is 1.4 times the winding resistance of 0.042 Ω. A fitted value below the winding resistance would be a warning.

Because the current and the voltage were measured at the input of the speed controller, $R$ already contains its losses. Do not multiply by an efficiency of the speed controller on top. That would count its losses twice.

**What the fit covers.** Every row of the table is at full throttle: 14.8 V, 18.7 to 47.4 A, and 8,900 to 10,120 rpm. A result at part throttle uses the model outside these rows and is an extrapolation. A bench run at part throttle is needed before a decision rests on such a result, for example before a pack is made smaller. The throttle setting $\delta_t$ of the model is a share of the pack voltage. It is not the stick position of the transmitter, and each speed controller has its own relation between the two.

**The row we kept out.** With the 11 × 8.5 the motor draws 36.9 A. The voltage lost in the drive resistance is $36.9 \times 0.0582 = 2.15$ V, which leaves $14.8 - 2.15 = 12.65$ V of back voltage, and

$$
\omega = \frac{12.65}{0.01291} = 979.9 \text{ rad/s}
$$

This is $979.9 \times 60 / (2\pi) = 9{,}357$ rpm. The table has 9,290 rpm, so the model is 0.7% high on a row that was not in the fit. The constants of the specification sheet give $(14.8 - 36.9 \times 0.042) \times 760 = 10{,}070$ rpm for the same row, 8% high ({numref}`fig-bench-fit`).

The same row read the other way gives a larger difference. At the measured 9,290 rpm, or 972.8 rad/s, the back voltage is $0.01291 \times 972.8 = 12.56$ V, and the model draws

$$
I = \frac{14.8 - 12.56}{0.0582} = 38.5 \text{ A}
$$

against the 36.9 A of the table, 4.3% more. The motor lines are steep, so a small difference in rotation speed is a larger one in current. Expect the currents of this model to be right within about 5%.

:::{figure} figures/p62-bench-fit.svg
:label: fig-bench-fit
:alt: Plot of rotation speed, from 8,000 to 12,000 rpm with a break mark on the axis, against current from 0 to 60 A. Four filled points, each named by its propeller, at 18.7, 23.3, 23.6, and 47.4 A lie on a heavy straight line that falls from 10,950 rpm at zero current. An open circle at 36.9 A and 9,290 rpm, the 11 × 8.5 row left out of the fit, lies just below the line. A thin gray line from the specification sheet starts at 11,248 rpm, 300 rpm above the fitted line at zero current and 970 rpm above it at 60 A.
:width: 85%

Computed for the invented bench table of the example. The line fitted to four rows passes within 0.7% of the fifth, and the line from the specification sheet is above every row. The rotation speed axis starts at 8,000 rpm.
:::

## Where the electrical power goes

With the constants known, any row of the table can be taken apart. We take the 11 × 5.5. Its rotation speed is $\omega = 2\pi \times 9{,}930 / 60 = 1{,}039.9$ rad/s.

- The battery power is $14.8 \times 23.6 = 349.3$ W.
- The heat in the drive resistance is $23.6^2 \times 0.0582 = 32.4$ W.
- The no-load loss, $I_0\,K_t\,\omega$, is $1.1 \times 0.01291 \times 1{,}039.9 = 14.8$ W.
- The shaft power is what is left, $349.3 - 32.4 - 14.8 = 302.1$ W.

The efficiency of the motor and speed controller in this run is $302.1 / 349.3 = 0.865$ ({numref}`fig-power-split`).

:::{figure} figures/p62-power-split.svg
:label: fig-power-split
:alt: One horizontal bar for the battery power of one bench run, 349.3 W, divided into three parts. Shaft power, 302.1 W, 86.5%. Heat in the drive resistance, 32.4 W, 9.3%. No-load loss, 14.8 W, 4.2%.
:width: 80%

Computed for the 11 × 5.5 row of the invented bench table. The heat in the drive resistance is about twice the no-load loss at this current.
:::

The shaft power also gives a second test of the model. The thrust of this row is $1.860 \times 9.81 = 18.25$ N and the rotation speed is $9{,}930 / 60 = 165.5$ rev/s. With $D^4 = 0.006094 \text{ m}^4$ and $D^5 = 0.001703 \text{ m}^5$, the coefficients of [page 6.1](propellers.md) are

$$
C_T = \frac{18.25}{1.225 \times 165.5^2 \times 0.006094} = 0.0893
\qquad
C_P = \frac{302.1}{1.225 \times 165.5^3 \times 0.001703} = 0.0319
$$

The wind tunnel values of this propeller at rest are 0.0903 and 0.0323 (Brandt et al., n.d.). The bench and the tunnel agree within 1.1% and 1.2%. The invented table was written close to the published coefficients, so here the agreement shows only that the steps are right. With your own parts, a gap of 10% here would mean that one of the two data sets does not describe them.

## The efficiency of the motor and speed controller

The efficiency $\eta_m$ of the motor and speed controller is the shaft power over the battery power. With [](#eq-motor) it becomes

$$
\eta_m = \frac{P}{P_B} = \left(1 - \frac{I_0}{I}\right)\left(1 - \frac{I\,R}{V_m}\right)
$$

The first factor is the no-load loss, which is large at low current. The second is the heat in the drive resistance, which is large at high current. Between the two there is a best current, $I = \sqrt{I_0 V_m / R}$. At full throttle it is

$$
\sqrt{\frac{1.1 \times 14.8}{0.0582}} = 16.7 \text{ A}
$$

with an efficiency of 0.87 ({numref}`fig-motor-efficiency`).

:::{figure} figures/p62-motor-efficiency.svg
:label: fig-motor-efficiency
:alt: Plot of the efficiency of the motor and speed controller, from 0 to 1, against motor current from 0 to 60 A, at two throttle settings, both rising steeply from zero at 1.1 A. The solid curve for full throttle is 0.71 at 4 A, peaks at 0.87 at 16.7 A, and falls slowly to 0.79 at 50 A. The dashed curve for a throttle setting of 0.75 peaks at 0.85 at 14.5 A and falls to 0.72 at 50 A. A vertical dashed line marks the maximum continuous current at 50 A.
:width: 85%

Computed for the invented motor of the example at 14.8 V. The efficiency is highest at a moderate current, and at part throttle the whole curve is lower.
:::

At the maximum continuous current of 50 A the efficiency has fallen to 0.79. At 4 A, a light load, it is only 0.71. At a throttle setting of 0.75 the best value is 0.85, at 14.5 A, and at 50 A the efficiency is 0.72. One assumed number such as 0.80 cannot be right in all of these conditions.

## The battery pack

The pack has to supply the voltage, the energy, and the current. The pack of the example is invented.

**Voltage.** The lithium cells of these packs are 3.6 to 3.7 V nominal and are charged to 4.2 V (Battery University, 2023). Four cells in series give a {term}`nominal voltage` of 14.8 V and $4 \times 4.2 = 16.8$ V when fully charged.

**Energy.** Chapter 3 needs 45.96 Wh, which is 3.11 Ah at 14.8 V. Packs are sold in steps, and we take the next one, 3.3 Ah. It stores $14.8 \times 3.3 = 48.84$ Wh. At the 150 Wh/kg of Chapter 3 its mass is $48.84 / 150 = 0.326$ kg, against 0.306 kg in the weight budget.

**Current.** The {term}`discharge rate` of a pack is its current divided by its capacity. The pack of the example allows 30 per hour continuously (30C on the label), which is $30 \times 3.3 = 99$ A. Our 41.1 A is a rate of $41.1 / 3.3 = 12.5$ per hour.

**Voltage under load.** A pack has an internal resistance, and its voltage falls when it delivers current. With 0.028 Ω for the pack and the wires up to the speed controller, 41.1 A costs $41.1 \times 0.028 = 1.15$ V. A full pack then gives $16.8 - 1.15 = 15.65$ V at the speed controller. A pack that has come down to its nominal voltage gives $14.8 - 1.15 = 13.65$ V.

So the voltage at the speed controller is not one number ({numref}`fig-pack-voltage`). In this chapter we compute the performance with 14.8 V at the speed controller, and we check the limits of the parts with a full pack, where the current and the rotation speed are highest.

State which pack these 14.8 V describe. At full throttle at rest the system of the example draws 36.5 A ([page 6.3](matching.md)), which costs $36.5 \times 0.028 = 1.02$ V. A pack that gives 14.8 V at the speed controller at that current is at $14.8 + 1.02 = 15.82$ V with no load, or 3.96 V per cell. That is a pack in the first part of its discharge. A pack that has come down to its nominal voltage gives less, and page 6.3 computes the takeoff for that pack too.

:::{figure} figures/p62-pack-voltage.svg
:label: fig-pack-voltage
:alt: Plot of the voltage at the speed controller, from 0 to 18 V, against battery current from 0 to 60 A. Two straight lines fall slowly to the right, one for a full pack from 16.8 V with no load and one for a pack at its nominal voltage from 14.8 V with no load. Plus signs mark 15.65 V and 13.65 V at 41.1 A, one on each line. A filled circle at 14.8 V and 36.5 A, the point of the performance numbers of page 6.3, lies between the two lines.
:width: 85%

Computed for the invented pack of the example, with a resistance of 0.028 Ω. The 14.8 V of the performance numbers lie between a full pack and a pack at its nominal voltage.
:::

The motor and the speed controller of the example are invented too, and so are the limits of all three parts.

## The speed controller

The speed controller is chosen by its continuous current. Leave a margin over the highest current the motor can draw. With a factor of 1.2, our first estimate gives $1.2 \times 41.1 = 49.3$ A, and we take a unit rated at 60 A. Many speed controllers also supply the receiver and the servos. [Chapter 7](../chapter-7/power-and-wiring.md) adds up that load.

## The first check: the rotation speed of the propeller

One limit can be checked from the specification sheets alone. A propeller blade is loaded by its own rotation, and the maker gives a rotation speed that it should not exceed. For the thin electric series of our propeller the suggested limit is 150,000 rpm divided by the diameter in inches (APC Propellers, n.d.):

$$
\frac{150{,}000}{11} = 13{,}636 \text{ rpm}
$$

Compare it with the highest rotation speed the motor could reach: with no load, on a full pack. We take no load because a loaded motor always turns slower, so the check is on the safe side. We take a full pack because a flight starts at 16.8 V, 13.5% above the nominal voltage. We take the higher of the published and the fitted speed constants, here the published 760 rpm/V.

$$
760 \times 16.8 = 12{,}768 \text{ rpm}
$$

The motor of the example passes. Suppose we had taken another winding of the same motor, with 820 rpm/V, to get more power. At the nominal voltage it gives $820 \times 14.8 = 12{,}136$ rpm, inside the limit. On a full pack it gives $820 \times 16.8 = 13{,}776$ rpm, over the limit ({numref}`fig-speed-check`).

This check is a screen. A candidate that passes it is safe at any load. A candidate that is over the limit with no load is not removed yet: compute its rotation speed with the propeller on, on a full pack, as [page 6.3](matching.md) does, and compare that speed with the limit.

:::{figure} figures/p62-speed-check.svg
:label: fig-speed-check
:alt: Horizontal bar chart of rotation speed with no load for two motor windings at two pack voltages, with a vertical dashed line at the limit of the 11 inch propeller, 13,636 rpm. 760 rpm/V on a nominal pack at 14.8 V, 11,248 rpm. 760 rpm/V on a full pack at 16.8 V, 12,768 rpm. 820 rpm/V on a nominal pack, 12,136 rpm. 820 rpm/V on a full pack, 13,776 rpm, the one bar with a heavier edge and the words over the limit.
:width: 90%

Computed for the invented motor of the example, with the rotation speed limit suggested by the propeller maker (APC Propellers, n.d.). The second winding passes at the nominal voltage and is over the limit on a full pack.
:::

The other checks, on the current and the power, need the rotation speed with the propeller on, which [page 6.3](matching.md) finds.

:::{admonition} Your RFP
:class: rfp

Assignment A6 uses the methods of this page.

- What shaft power does your design point give, and what battery power and current follow from it? Which efficiencies did you assume to get there?
- The RFP limits the electrical power of the propulsion system. Where in your chain of numbers does that limit apply: at the shaft or at the battery?
- What mean thrust does your takeoff need? Which term is the largest, and which input of that term comes from the RFP?
- Which bench data do you have for your motor? How many rows did you fit, and how many did you keep to test the fit?
- What is the no-load rotation speed of your motor on a full pack, and what is the rotation speed limit of your propeller?
:::

:::{important} Summary
- The design point gives the shaft power, the assumed efficiency gives the battery power, and the pack voltage gives the current. A mean thrust over the ground roll gives a first number for the takeoff.
- A torque constant, a drive resistance, and a no-load current describe the motor. Fit the first two to bench data measured at the input of the speed controller, test the fit on a row you kept out, and do not count the speed controller twice.
- The pack voltage changes with the charge and with the current. Compute the performance at a stated voltage, and check the limits on a full pack.
:::

:::{exercise} For discussion
:label: ex-motor-and-battery

1. A team reads a speed constant of 760 rpm/V and a pack of 14.8 V, and writes that its propeller turns at 11,248 rpm. Name two reasons why the real rotation speed is lower.
2. The fit of a bench table gives a drive resistance below the winding resistance of the specification sheet. List three things you would check.
3. Two packs store the same energy. One has three cells and the other has six. What changes for the motor, the speed controller, and the wires?
4. A motor runs at 4 A in cruise and has its best efficiency at 16.7 A. What would you change in the system, and what would that cost at takeoff?
:::

## References

- APC Propellers. (n.d.). *RPM limits*. Landing Products. https://www.apcprop.com/technical-information/rpm-limits/
- Battery University. (2023). *BU-205: Types of Lithium-ion*. https://batteryuniversity.com/article/bu-205-types-of-lithium-ion
- Brandt, J. B., Deters, R. W., Ananda, G. K., Dantsker, O. D., & Selig, M. S. (n.d.). *UIUC Propeller Database, Volumes 1 to 4*. University of Illinois at Urbana-Champaign. https://m-selig.ae.illinois.edu/props/propDB.html
- Drela, M. (2007). *First-Order DC Electric Motor Model*. Massachusetts Institute of Technology. https://web.mit.edu/drela/Public/web/qprop/motor1_theory.pdf

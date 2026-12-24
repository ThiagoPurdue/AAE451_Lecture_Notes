---
title: "11.3 Comparing and deciding"
short_title: 11.3 Comparing and deciding
---

The measured values are now available, and most of them differ from the predictions. The team needs the cause of each difference. The ground roll of the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) came out shorter than predicted, although the aircraft is heavier and the grass is longer. A team that stops at "better than predicted" misses that the takeoff requirement is at risk.

This page separates each difference into its causes, corrects the measurements to the conditions of the requirement, and gives the outcome of every row of the compliance matrix. The flight is the invented one of [page 11.2](from-log-to-value.md). The design review and the investigation of an accident follow on [page 11.4](accidents-and-design-review.md).

:::{note} Key takeaways
- Put three values side by side: predicted, as built, and measured. Building explains the first difference. Analysis, conditions, and flying explain the second.
- Change one input at a time and write down each step. What is left at the end is the part you cannot explain, and you report it.
- Correct a measurement to the conditions of the requirement before you compare it with the limit. The example takeoff measured 18.3 m and corrects to 34.0 m in calm air on the same field.
- A requirement is met, not met, or not shown yet, and each outcome needs its evidence. A flight can also reopen a requirement that analysis had closed.
:::

## Theory first

Before you run the code with the measured mass and density, estimate what should happen. The relations of Chapter 9 are enough, and the estimate shows whether to trust the output.

The mass went from 3.591 to 3.720 kg, a factor of 1.036. The density went from 1.225 to 1.155 kg/m³, a factor of 0.943. Now look at what each quantity depends on.

**Stall speed.** The relation $W = \frac{1}{2}\rho V_s^2 S C_{L_\text{max}}$ gives $V_s \propto \sqrt{W/\rho}$.

**Ground roll.** The aircraft accelerates at about $g\,T/W$ to a speed whose square is proportional to $W/\rho$. With $s = V^2/(2a)$ and a thrust proportional to the density,

:::{math}
:label: eq-ft-roll-scale
s \propto \frac{W}{\rho} \times \frac{W}{T} \propto \left(\frac{W}{\rho}\right)^2
:::

One factor of the weight raises the liftoff speed, and the other lowers the acceleration.

**Power in level flight at a fixed airspeed.** The drag has two parts:

:::{math}
:label: eq-ft-drag-scale
D = \frac{1}{2}\rho V^2 S\, C_{D_0} + \frac{2 k W^2}{\rho V^2 S}
:::

where $k$ is the induced drag factor of page 5.2. The {term}`parasite drag` is proportional to $\rho$, and the induced drag to $W^2/\rho$. At 16 m/s and sea level they are 1.82 N and 1.27 N for the example.

**Rate of climb.** The rate is $(T - D)V/W$. At the best climb speed the thrust is 15.6 N and the drag 3.5 N.

For the ground roll the numbers are $1.036^2 = 1.073$ for the mass and $1/0.943^2 = 1.125$ for the density, and together

$$
1.073 \times 1.125 = 1.21
$$

so the ground roll should be about 21% longer. {numref}`tbl-ft-theory` gives the same estimate for the other quantities and compares it with the code.

:::{table} Changes from the predicted to the as-built example aircraft, estimated from the relations and computed with the full performance model.
:label: tbl-ft-theory

| Quantity | Relation | From the mass (%) | From the density (%) | Together (%) | Computed (%) |
| --- | --- | ---: | ---: | ---: | ---: |
| Stall speed | $\sqrt{W/\rho}$ | +1.8 | +3.0 | +4.8 | +4.8 |
| Ground roll | $(W/\rho)^2$ | +7.3 | +12.5 | +20.7 | +21.7 |
| Power in level flight at 16 m/s | parasite and induced drag | +3.0 | −0.9 | +2.3 | +1.8 |
| Rate of climb | $(T - D)V/W$ | −3.5 | −7.3 | −10.6 | −7.9 |

:::

For the power, both changes are entered in the two drag terms at once. For the other rows, the two factors are multiplied. In the code, the stall speed goes from 11.44 to 11.99 m/s and the average rate of climb from 6.62 to 6.10 m/s.

The first three estimates agree closely with the code. The climb does not, because the estimate assumed that the thrust falls with the density, by 6%. In thinner air the propeller is easier to turn, so the motor runs faster and the thrust falls by only 4%.

The power changes little. At this speed thin air lowers the parasite drag and raises the induced drag by almost the same amount. If the flight shows a much higher power, the mass and the density are not the reason.

## Three values side by side

The three values are in {numref}`tbl-ft-three`. The predicted column is copied from the file of page 11.1. The as-built column comes from the same code with the measured mass, center of gravity, and density. The measured column comes from page 11.2.

:::{table} Predicted, as-built, and measured values of the example aircraft. Column A is the change from predicted to as built, and column B from as built to measured. The last column compares B with the tolerance stated on page 11.1.
:label: tbl-ft-three

| Quantity | Predicted | As built | Measured | A (%) | B (%) | Inside the tolerance |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Ground roll (m) | 24.9 | 30.3 | 18.3 | +22 | −40 | no |
| Airspeed at liftoff (m/s) | 13.7 | 14.4 | 14.6 | +5 | +1 | yes |
| Time to 100 m (s) | 15.1 | 16.4 | 16.4 | +9 | 0 | yes |
| Time for three laps (s) | 328 | 328 | 361 | 0 | +10 | no |
| Power on a survey line (W) | 88.6 | 90.2 | 95.6 | +2 | +6 | yes |
| Energy of three laps (Wh) | 8.26 | 8.43 | 9.71 | +2 | +15.2 | no, 15.2% against 15% |
| Highest electrical power (W) | 643 | 621 | 628 | −3 | +1 | yes |
| Airspeed at touchdown (m/s) | 13.2 | 13.8 | 14.5 | +5 | +5 | yes |
| Highest load factor at touchdown | 4.09 | 4.03 | 3.42 | −1 | −15 | yes, below the design value |
| Throttle on a survey line | 0.53 | 0.54 | 0.51 | +2 | −6 | yes |

:::

Read the table by columns.

**Column A is the building.** It uses the same code and the same assumptions, with another mass and other air. If this column is large, the team needs better control of the mass in the workshop.

**Column B is everything else.** It mixes three sources:

- **the analysis:** a drag coefficient, a friction coefficient, or a propeller efficiency that was wrong;
- **the conditions:** wind, a full battery, and long grass, which the prediction did not include;
- **the flying:** the speed at which the pilot rotated and the width of the turns.

Check also the values that are inside the tolerance. The power is 6% high and inside its 15%. The energy is 15.2% high, slightly outside its 15%. When several results differ in the same direction, they usually have one common cause. The time to 100 m agrees to the last digit, and part of that is chance. The full battery made the steady climb faster than the model with its nominal voltage, and the seconds in which the aircraft gained speed after liftoff made the time longer again.

The elevator angle on a survey line was also predicted. The example log does not contain it, because nobody measured the surface against the servo pulse before the flight. That row stays empty, and the team states this in the report.

## Where the difference comes from

To separate the sources, start from the as-built value and change one input at a time to what it was in the flight. Each step uses the ground roll integration of [page 9.2](../chapter-9/takeoff-climb-turn.md#the-ground-roll). {numref}`fig-ft-steps` shows the result for the ground roll.

:::{figure} figures/p113-roll-steps.svg
:label: fig-ft-steps
:alt: Horizontal bar chart of the ground roll in meters, axis from 0 to 35, with ten rows from top to bottom. Predicted, a full bar to 24.9. Then floating bars for each change: mass, plus 2.1; air density, plus 3.3. As built, a full bar to 30.3. Then headwind, minus 8.8; full pack, minus 5.4; liftoff speed, plus 0.6; longer grass, plus 1.2; not explained, plus 0.4. Measured, a full bar to 18.3.
:width: 80%

Computed for the example aircraft: the ground roll from the predicted to the measured value, one cause at a time. Headwind and a full battery hide the extra mass, the thin air, and the longer grass.
:::

1. **Mass:** +2.1 m, from 24.9 to 27.0 m.
2. **Air density:** +3.3 m, to 30.3 m. This is the aircraft as built.
3. **Headwind** of 2.3 m/s: −8.8 m, to 21.5 m. The aircraft needs less ground speed to reach the same airspeed.
4. **Full pack:** −5.4 m, to 16.1 m. The prediction used the nominal voltage.
5. **Liftoff speed:** +0.6 m, to 16.7 m. The pilot lifted off at 14.6 m/s, 1.22 times the stall speed. The model uses 1.2.
6. **Longer grass:** +1.2 m, to 17.9 m, with the rolling friction measured below.
7. **Not explained:** +0.4 m, to the measured 18.3 m.

The short ground roll came from the wind and the full battery. Without them, the aircraft needs more than the 30 m of the requirement.

The size of a step depends on the order in which you make the steps. A headwind takes more meters from a long roll than from a short one. Keep one order for the whole report, and state it.

**A step needs evidence.** The wind came from an anemometer, the voltage from the log, and the liftoff speed from page 11.2. There is no evidence yet for the longer grass, and it could be used to explain almost any takeoff. So the team measures its rolling friction.

### The rolling friction from the landing

After touchdown the throttle is closed, and the aircraft slows down by friction and drag alone. The equation of motion of page 9.2 without thrust, solved for the friction coefficient, is

:::{math}
:label: eq-ft-mu
\mu = \frac{M a - D}{W - L}
:::

where $a$ is the deceleration. Between ground speeds of 8 and 1 m/s the log gives a steady deceleration of 1.17 m/s², at a mean ground speed of 4.5 m/s. With the headwind the airspeed is $4.5 + 2.3 = 6.8$ m/s, so $qS$ = 8.38 N, the lift is $8.38 \times 0.299 = 2.51$ N, and the drag is $8.38 \times 0.0414 = 0.35$ N. With the weight of 36.49 N,

$$
\mu = \frac{3.720 \times 1.17 - 0.35}{36.49 - 2.51} = 0.118
$$

Page 2.3 assumed 0.08 for dry, short grass. For a second check, pull the aircraft slowly across the grass with a spring scale. The team read 4.3 N, and $4.3 / 36.49 = 0.118$. The two methods agree, so the team accepts this number.

### The energy of three laps

The measured energy is $9.71 - 8.43 = 1.28$ Wh above the as-built value. The same steps apply.

- **Building:** +0.17 Wh, from 8.26 to 8.43 Wh. This is the aircraft as built.
- **Speed flown:** the laps were flown at 15.61 m/s and not at 16 m/s, because the sensor read high. The effect is −0.01 Wh, to 8.42 Wh.
- **Wind:** +0.60 Wh, to 9.02 Wh.
- **Left over:** +0.69 Wh, which is 8%.

The wind costs energy although the aircraft flies as many meters with it as against it. With the ground speeds of page 11.2, one line of 750 m takes

$$
\frac{750}{11.53} = 65.0\ \text{s}, \qquad \frac{750}{19.65} = 38.2\ \text{s}
$$

against the wind and with it. Together they take 103.2 s, and in calm air the two lines take $2 \times 750 / 15.61 = 96.1$ s. That is 7% more time at the same power. The same effect explains the longer lap time: with the wind and the speed flown, the model needs 361 s for three laps, which is the measured value.

**The rest is drag, or efficiency.** At 15.61 m/s the model needs 88.0 W, and the measurement is 95.6 W, which is 9% more. The avionics take 7.2 W of both. If the propulsion works as efficiently as in the model, the drag grows in proportion to the rest of the power. The model has 3.15 N, so

$$
D = 3.15 \times \frac{95.6 - 7.2}{88.0 - 7.2} = 3.45\ \text{N}
$$

and with $qS$ = 44.2 N,

$$
\Delta C_{D_0} = \frac{3.45 - 3.15}{44.2} = 0.0068
$$

The zero-lift drag coefficient rises from 0.0369 to $0.0369 + 0.0068 = 0.0437$, or 18%. Page 5.2 allowed 5% of the component drag for gaps, antennas, and other small items, and gives 5 to 10% as the usual range. The flight shows more, so the team inspects the aircraft for open gaps at the control surfaces, tape that has lifted, and the edge of the camera window.

The flight has not proved that it is drag. A propeller that is less efficient than its published data would give the same power. A test that separates the two is a glide with the motor stopped, because the propeller power is then out of the balance (page 9.4). Until it is flown, the team writes "drag or propeller efficiency, drag more likely."

### The three largest differences

For each of the three largest differences, Assignment A11 asks for the cause, the evidence, and the assumption it goes back to. {numref}`tbl-ft-causes` shows how the example team answers.

:::{table} Largest differences between the aircraft as built and the measurement, with cause, evidence, and origin.
:label: tbl-ft-causes

| Difference | Most likely cause | Evidence | Goes back to |
| --- | --- | --- | --- |
| Ground roll, −40% | headwind and full battery; partly offset by friction | anemometer, voltage at the start, deceleration after landing, pull test | A9: calm air and nominal voltage; A2: rolling friction 0.08 |
| Energy of three laps, +15% | wind for half of it, drag for the rest | circle of the GPS velocities; power on straight lines in both directions | A9: laps in calm air; A5: 5% allowance for gaps and small items |
| Load factor at touchdown, −15% | damping of the legs and the tires; part of it may be the error of the sink rate | raw accelerometer, sink rate | A8: spring without damping |

:::

"Pilot error," "wind," and "sensor noise" without a number are not causes. If the evidence is missing, say which measurement would supply it.

## Correcting to the same conditions

The requirement is 30 m. The measured value is 18.3 m, but in a headwind and with a full battery. To compare the two, bring the measurement to the conditions of the requirement. The method is a ratio of two model results:

:::{math}
:label: eq-ft-correct
s_\text{corrected} = s_\text{measured} \times \frac{s_\text{model}(\text{required conditions})}{s_\text{model}(\text{test conditions})}
:::

The model does not need to be perfect. An error that affects both conditions in the same proportion cancels in the ratio.

With the wind, the battery, the liftoff speed, and the friction of the test, the model gives 17.9 m. In calm air, with a nominal pack and the model's own liftoff speed, on the same grass and in the same air, it gives 33.3 m. So

$$
s = 18.3 \times \frac{33.3}{17.9} = 34.0\ \text{m}
$$

At sea level on a standard day the model gives 29.5 m, and the corrected value is $18.3 \times 29.5 / 17.9 = 30.2$ m. If the grass is also the short, dry grass of page 2.3, the model gives 27.0 m, and the corrected value is 27.6 m.

**A check by hand.** For the wind alone there is a short formula. A roll with constant acceleration covers $V_g^2/(2a)$, and in a headwind $w$ the ground speed at liftoff is $V_\text{LO} - w$. So

$$
s_\text{calm} = s \left(\frac{V_\text{LO}}{V_\text{LO} - w}\right)^2 = 18.3 \times \left(\frac{14.6}{14.6 - 2.3}\right)^2
$$

which is 25.8 m. The model, with only the wind removed, gives 25.2 m instead of 17.9 m, and the ratio leads to the same 25.8 m.

**Repeat the measurement.** The FAA (2011) recommends six runs for the takeoff of a small crewed airplane, with the wind measured beside the runway during each one. The team of the example flew five on the same afternoon ({numref}`tbl-ft-five` and {numref}`fig-ft-five`).

:::{table} Five takeoffs of the example aircraft with a full pack, each corrected to calm air, a nominal pack, and a liftoff at 1.2 times the stall speed on the same field. The model for the corrected conditions gives 33.3 m.
:label: tbl-ft-five

| Takeoff | Headwind (m/s) | Liftoff speed over stall speed | Measured (m) | Model, same conditions (m) | Corrected (m) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 2.3 | 1.22 | 18.3 | 17.9 | 34.0 |
| 2 | 3.4 | 1.23 | 15.2 | 15.5 | 32.7 |
| 3 | 1.1 | 1.22 | 22.6 | 21.8 | 34.5 |
| 4 | 0.2 | 1.27 | 27.8 | 27.0 | 34.3 |
| 5 | 2.0 | 1.21 | 18.6 | 18.7 | 33.1 |

:::

:::{figure} figures/p113-takeoffs.svg
:label: fig-ft-five
:alt: Chart of the ground roll of five takeoffs, vertical axis from 0 to 40 meters. Filled circles show the measured values, 18.3, 15.2, 22.6, 27.8, and 18.6 meters, each labeled with its headwind of 2.3, 3.4, 1.1, 0.2, and 2.0 meters per second. Arrows point up from each circle to an open square with the corrected value, 34.0, 32.7, 34.5, 34.3, and 33.1 meters. A dash-dot line marks the limit of 30 meters: all circles are below it and all squares above it.
:width: 85%

Computed from the invented takeoffs. The measured values depend on the wind of the moment. The corrected values lie close together, and all of them are above the limit.
:::

The measured values run from 15.2 to 27.8 m, a spread of 12.6 m, with a mean of 20.5 m. After the correction they run from 32.7 to 34.5 m, a spread of 1.8 m, with a mean of 33.7 m. The smaller spread is the best sign that the correction is right. If it had stayed as large as before, something other than the wind would be changing between the takeoffs.

The first takeoff corrects to 34.0 m. The mean of the five is the better value, so the correction uses it. With the model results from above, the mean becomes $33.7 \times 29.5 / 33.3 = 29.9$ m at sea level on the grass of the field, and $33.7 \times 27.0 / 33.3 = 27.3$ m at sea level on short, dry grass.

:::{warning}
Report the measured value and the corrected value together, with the conditions of each. A corrected value alone cannot be checked, and a measured value alone cannot be compared with the requirement.
:::

## Met, not met, or not shown yet

Page 9.4 used three outcomes: Verified, Failed, and Open. The design log of the course uses the words "met," "not met," and "not shown yet" for the same three. A flight can now close some of the open rows, and it can also reopen a row that analysis had closed ({numref}`tbl-ft-requirements`).

:::{table} Compliance matrix of the example aircraft after the first test day. Values computed with the as-built mass and the drag and friction measured in flight are marked as analysis.
:label: tbl-ft-requirements

| Requirement | Method and evidence | Value | Outcome |
| --- | --- | --- | --- |
| Mass, at most 4.0 kg (target 3.5) | inspection: three scales | 3.720 kg | Verified; target not met |
| Case to ready, at most 12 min (target 8) | demonstration: three assemblies | 11.2, 9.8, and 9.4 min | Verified; target not met |
| Climb angle, at least 6° | test: climb rate 6.74 m/s at 18.8 m/s | 21° | Verified |
| Turn of 40 m radius at 16 m/s | test: six half turns at 15.61 m/s with the height held | load factor 1.15 | Verified |
| Cruise at 24 m/s | analysis with the measured drag | maximum level speed 29.5 m/s | Verified |
| Stall speed, at most 12 m/s | analysis with the measured mass, at sea level | 11.6 m/s at $C_{L_\text{max}}$ = 1.4 and 12.1 m/s at 1.3 | Open, was Verified |
| Takeoff from a farm track, at most 30 m (target 20) | test: mean of five takeoffs, corrected | 27.3 m on short grass and 29.9 m on the grass of the field, both at sea level; 33.7 m on the test day | Open: the requirement does not say which grass and which air |
| Area photographed, at least 40 ha (target 60) | analysis with the measured drag | 72 ha in calm air, 54 ha in an 8 m/s wind | Open: survey not flown |
| Wind in the survey, at least 8 m/s | laps flown in 4.15 m/s | | Open: wind not reached |

:::

Three rows need a comment.

**The stall speed is no longer verified.** Page 9.4 closed this row by analysis, because even the lowest plausible maximum lift coefficient gave 11.87 m/s. The aircraft is now heavier, and the same coefficient gives 12.1 m/s. The analysis no longer covers the whole range, so the row is open again until the stall test. This is why you weigh the aircraft before the first flight (page 11.1).

**The takeoff cannot be closed by measuring.** The measurements agree with each other, but the requirement is incomplete. Page 9.4 found that it does not state the elevation and the temperature, and the flight shows that it does not state the grass either. The team goes back to the customer with 27.3, 29.9, and 33.7 m and asks which of these fields is the farm track.

**The area no longer reaches its target in wind.** The area is counted in whole survey lines of 6 ha, as on page 9.4. With the predicted drag the as-built aircraft would photograph 84 ha. With the drag measured in flight it is 12 lines or 72 ha, still above the target in calm air. In wind, 9 lines or 54 ha are above the threshold and below the target.

**Requirements nobody measured** stay open, and each row names the test that would close it. In the example these are a stall approach at survey height, a glide with the motor stopped, a survey mission, and a mission in a stronger wind. An open row with a planned test is a good result, but do not mark a row "met" without evidence.

**Handling.** A requirement such as "one trained operator can fly the approach without help" cannot be measured with a sensor. Its evidence is what the pilot wrote on the day of the flight, before seeing the log: "needed right rudder in the climb," "nose heavy on approach." Ask the same questions after every flight, and keep the words of the pilot. Then look for each comment in the log.

**After an accident,** the table still applies to everything that was flown before the event. Fill in those rows, leave the others open, and continue with page 11.4.

:::{admonition} Your RFP
:class: rfp

Assignment A11 asks for the comparison of the flight with the prediction and with the aircraft as built, and for the results against the requirements.

- By what percent do your mass and the air density of the day change your stall speed, ground roll, power, and climb? Does the code agree, and if not, which assumption explains it?
- For your three largest differences, what is the evidence for the cause you name, and what evidence would contradict it?
- What are your ground roll and your energy after correction to the conditions of the RFP?
- Which requirements did your flights not test, and which test would close each one? Did any requirement that you had closed by analysis open again?
- Which requirement of your RFP leaves out a condition that changes the result, and whom do you ask about it?
:::

:::{important} Summary
- Estimate the effect of the measured mass and density with the relations of Chapter 9 before running the code. For the example, the ground roll should grow by about 21%, and the model gives 22%.
- The difference from predicted to as built comes from the building. The difference from as built to measured comes from the analysis, the conditions, and the flying. Separate the causes one step at a time, with evidence for each step, and report what is left.
- Correct a measurement with the ratio of two model results. Five measured ground rolls between 15.2 and 27.8 m become 32.7 to 34.5 m under the same conditions.
- A requirement is verified, failed, or open, with its evidence. A heavier aircraft can reopen a row that analysis had closed.
:::

:::{exercise} For discussion
:label: ex-comparing-and-learning

1. The measured ground roll of a team is exactly the predicted one, 17 m. The aircraft is 5% heavier than designed, and there was a headwind. What would you ask before you congratulate them?
2. In {numref}`fig-ft-steps`, make the step of the headwind the last one instead of the third. Would its size grow or shrink, and why?
3. The highest electrical power agrees within 1%, and the power on the laps is 6% high. What does this show about the motor model and about the drag?
4. The five corrected takeoffs of {numref}`tbl-ft-five` agree with each other. Which error in the method would move all five in the same direction, so that the small spread does not show it?
5. A requirement of your RFP was met in flight on a cold morning. Under which conditions would you no longer promise it?
:::

## References

- FAA (2011). *Flight Test Guide for Certification of Part 23 Airplanes*, Advisory Circular AC 23-8C. Federal Aviation Administration. Guidance on § 23.53, takeoff performance.

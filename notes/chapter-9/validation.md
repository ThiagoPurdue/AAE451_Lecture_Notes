---
title: "9.4 Validation and verification"
short_title: 9.4 Validation
---

Every chapter before this one rested on numbers we assumed so that the design could move forward: an Oswald efficiency in Chapter 2, propeller efficiencies in Chapter 3, a center of gravity in Chapter 5. Pages 9.1 to 9.3 computed the performance of the example aircraft as built up in Chapter 8, with most of those assumptions replaced by computed values. Some inputs are still assumed, such as the rolling friction and the avionics draw. Two matter most. The maximum lift coefficient, 1.4, has not been computed for the whole aircraft. The Oswald efficiency was computed with one correlation, and no test has checked it.

Now we check each assumption against the value computed later and ask what the difference changes. We confirm the parts can be bought or made, get the airspeed right for the flight test, and update the {term}`compliance matrix` of [page 1.3](../chapter-1/requirements.md). One requirement passes the analysis and still does not say what the customer needs.

:::{note} Key takeaways
- Compare every assumption with the value computed later, and say what each difference changes. In the example most assumptions were conservative. Two results rest on inputs no test has checked. The 8 m/s wind requirement needs an Oswald efficiency of at least 0.853, about the top of the typical range, and up to 0.920 with the low-rpm propeller penalty of page 6.1. The maximum payload rests on both inputs: the wind limit sets it at the computed Oswald efficiency, and the stall speed limit sets it below a maximum lift coefficient of about 1.34. At 1.3 instead of 1.4 it falls from 0.903 to 0.778 kg.
- An airspeed sensor measures a pressure difference. The equivalent airspeed sets the stall and the loads; the true airspeed, $V_E/\sqrt{\sigma}$, sets the ground speed and the time over a line. Two opposite legs at one airspeed reading give the true airspeed and the wind from GPS, and so check the sensor.
- The outcome of a requirement follows from its verification method. A requirement verified by analysis is Verified when it holds over the plausible range of every assumed input it rests on. One verified by test, demonstration, or inspection, or by an analysis that fails somewhere in that range, stays Open, with a prediction and a place in the flight-test program.
- A takeoff requirement that passes at sea level on a standard day and fails on a hot afternoon at a field 500 m up was written without its condition. Finding that is validation.
:::

## Assumptions against results

Chapters 2 to 8 used 16 assumptions that this chapter can now check, and Chapters 3 and 6 made 7 predictions that it computes again. {numref}`tbl-assumptions` lists each assumption with the page where it was assumed, the value computed later, and the error, $100\,(\text{computed}/\text{assumed} - 1)$ in percent. The errors are computed from the unrounded values and rounded to whole percents, because the assumed values carry only two or three figures. The last column says what the assumption feeds and whether any earlier step has to be redone. {numref}`tbl-predictions` does the same for the predictions.

:::{table} The assumptions of the example aircraft against the values computed in Chapters 5 to 9. A positive error means the computed value is larger than the assumed one. The maximum lift coefficient has not been computed for the whole aircraft.
:label: tbl-assumptions

| Quantity | Assumed (page) | Computed | Error (%) | What it changes |
| --- | ---: | ---: | ---: | --- |
| Zero-lift drag coefficient | 0.032 (page 2.3) | 0.0369 | +15 | power and energy in every segment; this chapter uses the computed value |
| Oswald efficiency | 0.78 (page 2.3) | 0.973 | +25 | induced drag; the computed value is optimistic, see the sensitivity below |
| Maximum lift coefficient | 1.4 (page 2.3) | not computed | unknown | stall speed and every speed set by the stall margin; a stall test decides |
| Stall speed, m/s | 12 (page 2.3) | 11.44 | −5 | liftoff and approach speeds; computed on the assumed maximum lift coefficient |
| Liftoff speed, m/s | 14.4 (page 2.3) | 13.73 | −5 | ground roll; computed in this chapter |
| Ground lift coefficient | 0.5 (page 2.3) | 0.30 | −40 | ground roll, longer by about 1%; nothing to redo |
| Propeller efficiency, climb constraint at 14.4 m/s, full throttle | 0.50 (page 2.3) | 0.554 | +11 | installed power of the constraint diagram; nothing to redo (page 6.3) |
| Propeller efficiency, turn constraint at 16 m/s, full throttle | 0.55 (page 2.3) | 0.596 | +8 | installed power of the constraint diagram; nothing to redo (page 6.3) |
| Share of full-throttle power used in cruise, an upper bound | 0.75 (page 2.3) | 0.36 | −52 | cruise constraint; not the active one, nothing to redo (page 6.3) |
| Propeller efficiency, climb segment | 0.50 (page 3.2) | 0.666 | +33 | climb energy; the aircraft now climbs at full throttle at 19.17 m/s |
| Propeller efficiency, turns | 0.55 (page 3.2) | 0.738 | +34 | turn energy; this chapter uses the operating point |
| Propeller efficiency, survey lines | 0.60 (page 3.2) | 0.737 | +23 | survey energy; this chapter uses the operating point |
| Propeller efficiency, cruise | 0.72 (page 3.2) | 0.722 | 0 | cruise energy; this chapter uses the operating point |
| Motor and speed controller efficiency, cruise | 0.80 (page 3.2) | 0.853 | +7 | every segment; this chapter uses the operating point |
| Center of gravity with the camera, fraction of the mean aerodynamic chord | 0.27 (page 5.4) | 0.294 | +9 | trim drag and static margin; page 8.6 checked the band |
| Center of gravity without the camera, fraction of the mean aerodynamic chord | 0.30 (page 5.4) | 0.329 | +10 | trim drag and static margin; page 8.6 checked the band |

:::

:::{table} The predictions of Chapters 3 and 6 for the example aircraft against the values computed in Chapters 8 and 9.
:label: tbl-predictions

| Quantity | Predicted (page) | Computed | Error (%) | What it changes |
| --- | ---: | ---: | ---: | --- |
| Mass ready for flight, kg | 3.594 (page 3.3) | 3.591 | 0 | every weight-dependent result; nothing to redo |
| Maximum lift-to-drag ratio | 11.16 (page 3.2) | 11.58 | +4 | glide and cruise; this chapter uses the trimmed polar |
| Mean thrust in the ground roll, N | 18.8 (page 6.3) | 18.93 | +1 | ground roll; this chapter integrates it to the lower liftoff speed |
| Ground roll on a nominal pack, m | 27.4 (page 6.3) | 24.9 | −9 | margin on the 30 m requirement; nothing to redo |
| Maximum level speed on a full pack, m/s | 34.1 (page 6.3) | 34.15 | 0 | dive speed and every load of Chapter 8; nothing to redo |
| Energy of the survey mission, Wh | 34.93 (page 3.3) | 31.29 | −10 | battery size; the pack sized on the larger number carries the reserve the wind uses |
| Energy of the survey mission, Wh | 29.63 (page 6.3) | 31.29 | +6 | the reserve for wind is smaller than page 6.3 showed (page 9.3) |

:::

:::{figure} figures/p94-assumptions.svg
:label: fig-assumptions
:alt: Lollipop chart of the error of 16 assumptions and 7 earlier predictions, computed against assumed, in percent, on an axis from minus 60 to plus 40, with a vertical line at zero, in five groups with bold headings. A key on a line of its own above the first group reads: filled circle, safe side or zero; open circle, unsafe side. Aerodynamics: zero-lift drag coefficient, plus 15, open marker; Oswald efficiency, plus 25, filled; maximum lift coefficient, no marker, the words not computed; stall speed, minus 5, filled; liftoff speed, minus 5, filled; ground lift coefficient, minus 40, open. Constraints, full throttle: propeller at the climb constraint, 14.4 meters per second, plus 11; propeller at the turn constraint, 16 meters per second, plus 8; share of power in cruise, minus 52; all filled. Mission segments: propeller in the climb, plus 33; in the turns, plus 34; on the survey lines, plus 23; in cruise, 0; motor and speed controller, plus 7; all filled. Center of gravity: with the camera, plus 9, open; without the camera, plus 10, open. Earlier predictions: mass ready for flight, 0; maximum lift-to-drag ratio, plus 4; mean thrust in the roll, plus 1; ground roll on a nominal pack, minus 9; maximum level speed, 0; mission energy of page 3.3, minus 10; all filled; mission energy of page 6.3, plus 6, open.
:width: 80%

Computed error of each assumption and earlier prediction of the example aircraft, in the groups of the two tables. A filled marker is an error on the safe side, or one that rounds to zero; an open marker is an error on the unsafe side. The maximum lift coefficient has no computed value.
:::

Read the tables in five groups.

**Aerodynamics.** The drag build-up of [page 5.2](../chapter-5/drag-buildup.md) found more parasite drag than Chapter 2 assumed and a higher Oswald efficiency. The two nearly cancel at the best lift-to-drag ratio, 11.58 against the 11.16 of page 3.2. This is the group to watch: the higher parasite drag comes from a part-by-part build-up, while the Oswald efficiency comes from one correlation. The next section checks its effect. The stall speed is below the 12 m/s that Chapters 2 and 6 used, and the liftoff speed and every speed set by the stall margin come down with it. All of them are computed from the maximum lift coefficient of 1.4, which is still an assumption. The ground lift coefficient is lower than assumed, the unsafe direction, but it lengthens the roll by only about 1%.

**Constraints at full throttle.** Page 2.3 assumed the propeller efficiency at full throttle for the climb and turn constraints. At page 2.3's own speeds, 14.4 and 16 m/s, the computed values are 0.554 and 0.596, a little higher. These are the like-for-like comparisons. The mission efficiencies of the next group are at other throttle settings and speeds, and page 6.3 warned against taking them back into the constraint diagram. The share of full-throttle power used in cruise, an upper bound on page 2.3, is 0.36 against 0.75. Page 6.3 already found both and noted that another constraint of Chapter 2 sized the power. The cruise constraint was not the active one, and nothing has to be redone.

**Mission segments.** Page 3.2 assumed an efficiency for each segment of the mission. Every computed propeller efficiency came out equal to or higher than assumed, and the motor and speed controller higher too. The climb row is the full-throttle climb of page 9.3, at the best-rate-of-climb speed $V_y$ = 19.17 m/s. Pages 9.1 to 9.3 used the operating points throughout.

**Center of gravity.** Both computed centers of gravity sit aft of the values page 5.4 assumed, the unsafe direction for the static margin. Page 8.6 checked both against the band, and this chapter computes the trim drag at the computed positions.

**Earlier predictions.** The build-up agrees with the takeoff mass of page 3.3 to 0.1%. The mean thrust in the roll agrees with page 6.3 within 1%. The ground roll on a nominal pack is shorter than page 6.3 found, mostly because the liftoff speed is lower. The mission energy is below the estimate of page 3.3. The battery was sized on that larger estimate, and the difference is the reserve the wind uses. The mission energy is above the estimate of page 6.3, which makes that reserve smaller than page 6.3 showed; [page 9.3](mission-and-payload.md) explains each part of the difference.

None of these errors reverses a decision of the earlier chapters. Most of the assumed values were conservative, and each later chapter already replaced them with computed values. Each error on the unsafe side is small, already checked, or tested in flight. The ground lift coefficient moves the roll by about 1%, and page 8.6 checked the centers of gravity. The higher zero-lift drag is offset only if the Oswald efficiency holds. The smaller wind reserve is the subject of page 9.3. A design whose assumptions err the other way would need the earlier sizing redone with the computed values. Your team makes the same tables for its aircraft, and its conclusion depends on the signs of the errors.

## The Oswald efficiency

The drag build-up of page 5.2 computed $e$ = 0.973 with a correlation that accounts only for the fuselage in the middle of the span. It also warned that the Oswald efficiency of a complete aircraft is typically between 0.70 and 0.85. Every result of this chapter used 0.973, and no test has checked it. So we compute the mission again with a lower $e$. The induced drag factor is $k = 1/(\pi\,\text{AR}\,e)$, and with the aspect ratio of 6.5,

$$
k = \frac{1}{\pi \times 6.5 \times 0.78} = 0.0628, \qquad k = \frac{1}{\pi \times 6.5 \times 0.973} = 0.0503
$$

For each $e$ we add the difference in $k$ times $C_L^2$ to the trimmed polar; for $e$ = 0.78 it is $0.0628 - 0.0503 = 0.0125$. Then we compute every segment of page 9.3 again ({numref}`tbl-oswald`).

:::{table} Sensitivity of the mission of the example aircraft to the Oswald efficiency, with every other input unchanged. The survey lines possible are counted on the usable energy, in calm air and in the 8 m/s wind of the wind requirement.
:label: tbl-oswald

| Oswald efficiency | Mission energy (Wh) | Survey lines, calm air | Survey lines, 8 m/s wind | Endurance (min) |
| ---: | ---: | ---: | ---: | ---: |
| 0.973 | 31.29 | 14.19 | 10.62 | 28.6 |
| 0.85 | 32.20 | 13.36 | 9.99 | 26.7 |
| 0.78 | 32.85 | 12.81 | 9.57 | 25.4 |
| 0.70 | 33.77 | 12.10 | 9.04 | 23.9 |

:::

In calm air every value of $e$ in the typical range passes the survey. At 0.70 the mission takes 33.77 Wh instead of 31.29 Wh, and the usable energy still covers 12.10 lines against the 10 required. Across that range the wind requirement fails. At $e$ = 0.85, the top of the typical range, the mission in an 8 m/s wind leaves energy for 9.99 of the 10 lines, and at 0.70 for 9.04. The requirement needs $e$ of at least 0.853, about the top of the typical range. Below that threshold even the camera alone does not fit: the wind limit on payload, 0.903 kg at the computed $e$ on [page 9.3](mission-and-payload.md#the-maximum-payload), falls below the 0.70 kg of the camera. The endurance falls from 28.6 to 23.9 min across the table.

**The propeller at low rotation speed.** The threshold of 0.853 still uses the propeller coefficients of page 6.1, measured near 6,000 rpm. Page 6.1 found that at peak efficiency near 5,000 rpm the propeller needs about 4% more shaft power for the same thrust power than near 6,000 rpm. In the wind mission the survey lines run at 5,370 rpm and the turns at 5,550 rpm. With 4% more shaft power at the same thrust, the power the cells deliver rises from 89.61 W to 92.83 W on a line and from 103.31 W to 107.14 W in a turn. Over the mission in the 8 m/s wind that costs 0.633 Wh, and the energy the mission leaves falls to

$$
1.098 - 0.633 = 0.465\ \text{Wh}
$$

With the penalty the requirement needs $e$ of at least 0.920. The full 4% is an upper estimate, because the lines and turns run faster than 5,000 rpm. The true threshold lies between the two, at or above the top of the typical range.

So the wind row rests on an untested coefficient whose computed value is optimistic. The analysis cannot close that row. This sets the order of the flight test:

1. **Airspeed calibration.** Every later comparison is made at an airspeed, so calibrate the sensor first, as the airspeed section below describes.
2. **The drag polar.** A series of steady glides with the throttle closed, at several airspeeds, gives the lift-to-drag ratio at each speed, and from it the zero-lift drag coefficient and $e$.
3. **The stall.** Slow flight to the stall, at a safe height, gives the stall speed and with it the maximum lift coefficient of the aircraft.
4. **The survey power.** The survey lines run below the rotation speed of the propeller data, and the motor fit of page 6.2 was made at full throttle while the survey is flown at partial throttle. Log the power on a survey line with a power module at the pack terminals. It measures the speed controller and the avionics together: 88.61 W computed here, or 91.75 W with the full penalty. The heat in the pack is not in that reading.

If the measured $e$ is near the bottom of the range, your team has two choices before the wind test. Fly the transit slower (page 9.3), which changes the 24 m/s cruise requirement, and compute the wind mission again. Or report the wind row as not met.

## Parts and their limits

Before any flight test, the parts have to exist and work together. Page 6.3 matched a purchased motor, propeller, pack, and speed controller and checked them against their limits. None of these checks depends on the weight, so the build-up of Chapter 8 does not move them:

- **Rotation speed.** On a full pack the no-load speed is 12,768 rpm against the propeller limit of 13,636 rpm, 94% of it. This check uses the datasheet speed constant of the motor, 760 rpm/V, on purpose. It is higher than the fitted 740 rpm/V of page 6.2 that the performance model uses. It gives the higher no-load speed and errs on the safe side. With the propeller installed, the loaded speed peaks at 10,500 rpm.
- **Motor current and power.** At full throttle on a full pack the motor draws 40.7 A against its 50 A rating and 638 W against its 750 W rating.
- **Speed controller.** The peak current times 1.2 is 48.8 A against the 60 A rating.
- **Power-module leads.** In the ground roll the battery current is 37.2 A, above the 30 A continuous rating of the leads of [page 7.3](../chapter-7/power-and-wiring.md), which carry 60 A for under one minute. Full throttle is a burst, and [page 9.3](mission-and-payload.md#the-full-throttle-burst) found that the warm-up, the roll, and the climb together leave no usable margin on it.

Page 9.1, check 1, used these four limits. Chapter 7 placed the avionics and sized the wiring for these currents, and Chapter 8 sized the structure for the loads at this weight. So every part of the aircraft analyzed in this chapter can be bought or made.

## Airspeed

The flight test will compare measured performance with these predictions, and every comparison is made at an airspeed. An airspeed sensor does not measure a speed. The {term}`pitot probe` brings the total and the static pressure to the sensor, and the sensor measures their difference, the dynamic pressure $q = \frac{1}{2}\rho V^2$. To report a speed, the sensor needs a density, and it uses the sea-level value $\rho_0$. Four airspeeds follow from this one reading, and your team has to say which one it means.

:::{prf:definition} Indicated, calibrated, equivalent, and true airspeed
:label: def-airspeeds

- **{term}`Indicated airspeed`** (IAS) is the speed the sensor reports: the measured pressure difference converted to a speed with the sea-level density.
- **{term}`Calibrated airspeed`** (CAS) is the indicated airspeed corrected for the errors of the instrument and of the position of the probe on the aircraft.
- **{term}`Equivalent airspeed`** (EAS), $V_E$, is the calibrated airspeed corrected for the compressibility of the air. At the speeds of a small electric aircraft this correction is negligible, so the calibrated and equivalent airspeeds are equal.
- **{term}`True airspeed`** (TAS), $V$, is the speed of the aircraft relative to the air. Equal dynamic pressure gives $\frac{1}{2}\rho V^2 = \frac{1}{2}\rho_0 V_E^2$, so $V = V_E/\sqrt{\sigma}$ with the density ratio $\sigma = \rho/\rho_0$.
:::

The lift, the drag, the stall, and every load depend on the dynamic pressure, so they depend on the equivalent airspeed alone. The aircraft stalls at the same airspeed reading at any field. The time over a survey line and the ground speed depend on the true airspeed.

**The density at the field.** Suppose the flight test is flown at the hot field of [page 9.2](takeoff-climb-turn.md#the-conditions-that-move-the-roll), 500 m above sea level at 35 °C. Page 9.2 found its density from the pressure and the temperature, $\rho = p/(RT)$ = 1.0792 kg/m³. That day, read the pressure from the barometer of the flight controller or from the local weather report. The density ratio is

$$
\sigma = 1.0792 / 1.225 = 0.881
$$

The {term}`density altitude` of this field, defined on page 9.2, is 1,300 m, much higher than its 500 m elevation because of the heat. The takeoff at this field is the takeoff at 1,300 m.

**From the reading to the true airspeed.** The aircraft flies the survey with a steady reading of 16.0 m/s. If the sensor has no error, that is the equivalent airspeed, and the true airspeed is

$$
V = 16.0 \sqrt{1.225 / 1.0792} = 17.05\ \text{m/s}
$$

Going the other way, a survey planned at 16 m/s true airspeed is flown at a reading of $16 \sqrt{1.0792 / 1.225} = 15.02$ m/s.

**Checking the sensor with GPS.** The GPS measures the speed over the ground, which is the true airspeed plus the wind. A GPS speed alone is never an airspeed. Two legs flown in opposite directions at the same airspeed reading cancel the wind ({numref}`fig-wind-legs`). Suppose the GPS logs 20.3 m/s on the downwind leg and 13.1 m/s on the upwind leg. The true airspeed is the mean and the wind is half the difference:

$$
V = \frac{20.3 + 13.1}{2} = 16.70\ \text{m/s}, \qquad w = \frac{20.3 - 13.1}{2} = 3.60\ \text{m/s}
$$

:::{figure} figures/p94-wind-legs.svg
:label: fig-wind-legs
:alt: Two rows of arrows, all pointing right except one. Downwind: a black arrow labeled true airspeed 16.70 meters per second, a gold arrow labeled wind 3.60 meters per second starting at its tip and pointing the same way, and below them a gray arrow labeled ground speed 20.3 meters per second, as long as the two together. Upwind: the same black arrow, a gold arrow labeled wind 3.60 meters per second starting at its tip and pointing back, to the left, and below them a shorter gray arrow labeled ground speed 13.1 meters per second.
:width: 95%

Schematic. On two opposite legs of the example aircraft at one airspeed, the wind adds to the true airspeed on one leg and subtracts on the other. The mean ground speed is the true airspeed; half the difference is the wind. The arrows carry the numbers of the example in the text. Each row is drawn in its own direction of flight, to the right; on the upwind leg the wind points back.
:::

The reading of 16.0 m/s converts to 17.05 m/s true. In true airspeed the sensor reads high by $17.05 - 16.70 = 0.35$ m/s, or $0.35 / 16.70 \times 100 = 2.1$%. The equivalent airspeed that matches the GPS is

$$
16.70 \sqrt{1.0792 / 1.225} = 15.67\ \text{m/s}
$$

and in equivalent airspeed the reading of 16.0 m/s is $16.0 - 15.67 = 0.33$ m/s high. That difference is the calibration error of the sensor: the {term}`position error` of the probe on the aircraft, where the local flow is not the free stream, plus any error of the instrument. Repeat the pair of legs at several readings, from near the stall to the cruise speed, and you have the calibration of the sensor. Enter it in the flight controller before you compare any measured performance with this chapter.

The simple mean holds when the wind blows along the legs and stays steady while you fly them. A wind across the legs does not cancel. Holding the track, the aircraft heads partly into the wind on both legs, both ground speeds are $\sqrt{V^2 - w^2}$, and their mean falls short of the true airspeed by about $w^2/(2V)$. For the wind of this example blowing across the legs, that is

$$
3.60^2 / (2 \times 16.70) = 0.39\ \text{m/s}
$$

as large as the calibration error being measured. Fly the legs into and with the wind, keep them short, and repeat each pair. A third leg at a right angle to the first two shows whether the wind is across the legs.

## The requirements

Page 1.3 gave each requirement a verification method: inspection, analysis, demonstration, or test. Assignment A9 calls the check of the requirements against the performance results "requirements validation." In the terms of page 1.3 that check is {term}`verification`: it asks whether each requirement is met. {term}`Validation` asks the other question, whether the requirements describe what the customer needs. This page does both.

An analysis is only as good as its inputs, and some of them are still assumed. A requirement verified by analysis can be closed only if it holds for any value of each assumed input within a plausible range. The outcome of each requirement follows from its method and from those ranges:

- **Verified.** The method is analysis, and the requirement holds over the plausible range of every assumed input the analysis rests on. The table gives the worst value over the ranges. We judge each performance requirement of [page 2.3](../chapter-2/design-point.md) on a nominal pack, the conservative battery state that page 6.3 used for the takeoff.
- **Open.** The method is test, demonstration, or inspection, or the analysis fails somewhere in the range. The analysis value is a prediction. The row stays Open until the test, with a plan that says what will be measured and when.
- **Failed.** The analysis on the computed inputs, or the test, shows the requirement not met. A Failed row is reported as it is, with the action that will fix it. None of the example's rows fails.

Three assumed inputs need a range:

- **Maximum lift coefficient, 1.3 to 1.4.** Page 5.1 estimated 1.43 for the wing alone. The tail download in trim and the fuselage take part of that, and we allow for it down to 1.3. The 1.3 is an allowance chosen for this check, not a computed value; the stall test measures the real one.
- **Oswald efficiency, 0.70 to 0.973.** From the bottom of the typical range of page 5.2 to the computed value.
- **Rolling friction coefficient, 0.08 to 0.12.** Page 2.3 gives 0.08 for dry, short grass and tries 0.12 in its sensitivity table. It acts on the ground roll only. At the worst corner of the other two ranges the roll on a nominal pack reaches 30 m at $\mu$ = 0.124, above the range. The takeoff test measures it.

We compute every analysis row at the four combinations of the ends of the first two ranges, the ground roll also at the high end of the third, and keep the worst. {numref}`tbl-requirements-9` updates the compliance matrix with the results.

:::{table} The requirements of the example aircraft after the performance analysis. The prediction uses the computed inputs and $C_{L_\text{max}}$ = 1.4; the worst value is over the ranges of the assumed inputs. Every prediction is for sea level on a standard day, in calm air and on a nominal pack, unless the row names another condition.
:label: tbl-requirements-9

| Requirement | Source | Method | Prediction | Worst over the ranges | Outcome |
| --- | --- | --- | --- | --- | --- |
| Stall speed, at most 12 m/s | page 2.3 | Analysis | 11.44 m/s | 11.87 m/s at $C_{L_\text{max}}$ = 1.3 | Verified |
| Cruise at 24 m/s | page 2.3 | Analysis | maximum level speed 30.43 m/s | 30.30 m/s at $e$ = 0.70 | Verified |
| Climb angle after takeoff, at least 6° | page 2.3 | Analysis | 21.1° at 1.2 $V_s$ | 19.80° at $C_{L_\text{max}}$ = 1.3 and $e$ = 0.70 | Verified |
| Turn of 40 m radius at 16 m/s | page 2.3 | Analysis | $C_L$ 0.854 of 0.972; drag 3.63 N of 14.73 N | $C_L$ 0.854 of 0.903 at $C_{L_\text{max}}$ = 1.3; drag 4.34 N at $e$ = 0.70 | Verified |
| Ground roll, at most 30 m | page 2.3 | Analysis | 24.9 m | 29.7 m at $C_{L_\text{max}}$ = 1.3, $e$ = 0.70, and $\mu$ = 0.12 | Verified |
| Area photographed in one flight, at least 40 ha (target 60) | page 1.3 | Test | 84 ha in calm air, 60 ha in an 8 m/s wind, on the reference battery state; meets target | 72 ha and 54 ha at $e$ = 0.70; meets threshold | Open |
| Takeoff distance from a farm track, at most 30 m (target 20) | page 1.3 | Test | ground roll 24.9 m, meets threshold | 29.7 m, meets threshold | Open |
| Time from the case to ready for flight, at most 12 min (target 8) | page 1.3 | Demonstration | 10 min (page 1.3), meets threshold | no range | Open |
| Mass of the aircraft ready for flight, at most 4.0 kg (target 3.5) | page 1.3 | Inspection | 3.591 kg (page 8.6), meets threshold | no range | Open |
| Wind in which the survey can be flown, at least 8 m/s (target 10) | page 1.3 | Test | 8.65 m/s at the computed $e$, on the reference battery state; meets threshold | 6.63 m/s at $C_{L_\text{max}}$ = 1.3 and $e$ = 0.70; does not meet threshold | Open |

:::

The stall speed, 11.44 m/s, is computed from the assumed maximum lift coefficient of 1.4. At 1.3 it rises to

$$
V_s = 11.44 \sqrt{1.4 / 1.3} = 11.87\ \text{m/s}
$$

still below 12 m/s. The requirement fails only below $1.4 \times (11.44 / 12)^2 = 1.272$. It holds for any maximum lift coefficient of 1.28 or more, and the stall row is Verified. The payload has less room. With $C_{L_\text{max}}$ = 1.3 the stall speed limit of page 9.3 becomes

$$
m = \frac{1.225 \times 0.314 \times 1.3 \times 12^2}{2 \times 9.81} = 3.6701\ \text{kg}
$$

a payload of $3.6701 - 2.8913 = 0.7788$ kg, or 0.778 kg rounded down. At that coefficient the ground roll limit falls from 0.997 to 0.861 kg and the wind limit from 0.903 to 0.899 kg. The stall speed limit then sets the maximum payload, only 0.078 kg more than the camera. It does so for any maximum lift coefficient below about 1.34.

The turn row needs two checks. The lift coefficient in the 40 m turn is 0.854, below the stall-margin limit, $1.4 / 1.2^2 = 0.972$. At $C_{L_\text{max}}$ = 1.3 the limit is $1.3 / 1.2^2 = 0.903$, still above 0.854. The drag in the turn, 3.63 N, is far below the 14.73 N of thrust that full throttle gives at 16 m/s on a nominal pack; at $e$ = 0.70 it is 4.34 N. The cruise row is met because the maximum level speed on a nominal pack, 30.43 m/s, is above 24 m/s, and at $e$ = 0.70 it is still 30.30 m/s. The climb angle, 21.1° at 1.2$V_s$, is 19.80° at the worst corner, against the 6° required.

Both takeoff rows predict the ground roll, from rest to the moment the wheels leave the track. On a nominal pack it is 24.9 m, and 29.7 m at the worst corner of the three ranges, inside the 30 m of both. The test has to measure the same quantity, not the distance to clear an obstacle.

The Open rows each have a plan, in the order of the test program:

- **Mass.** Weigh the aircraft ready for flight, with the battery and the camera on board. The prediction is the build-up of page 8.6, 3.591 kg. When: at the weigh-in, before the first flight.
- **Setup time.** A single operator takes the aircraft from its case to ready for flight while someone times it. Nothing in Chapters 2 to 9 predicts this number, so the estimate of page 1.3, 10 min, stands until the demonstration. When: at the first field session, and again once the crew has practiced.
- **Takeoff distance.** Measure the ground roll on a marked track with the wind, the temperature, the field elevation, and the battery voltage recorded, and correct the result to the conditions of the requirement. The prediction is 24.9 m on a nominal pack. The same runs measure the rolling friction coefficient, taken here as 0.08 to 0.12. When: on the first flights.
- **Stall speed.** Fly slowly to the stall at a safe height and read the calibrated airspeed. The stall row is already Verified, and this test closes no row. It measures the maximum lift coefficient. Below about 1.34 the stall speed limit, and not the wind, sets the maximum payload. When: after the airspeed calibration.
- **Area photographed.** Fly the survey and count the area covered by the photographs. Each line covers $750 \times 80 / 10{,}000 = 6$ ha at the 80 m line spacing of page 3.2. The prediction is 14 whole lines in calm air, $14 \times 750 \times 80 / 10{,}000 = 84$ ha, and 10 in an 8 m/s wind, $10 \times 750 \times 80 / 10{,}000 = 60$ ha. At $e$ = 0.70 the counts fall to 12 and 9 whole lines, 72 ha and 54 ha, still above the 40 ha threshold. When: after the drag polar and the survey power have been measured.
- **Wind.** Fly the survey in a measured steady wind. The prediction of page 9.3, 8.65 m/s, holds only at the computed $e$. The requirement needs $e$ of at least 0.853, and at 0.70 the highest wind for the ten lines is 6.63 m/s. When: last, after the drag polar has measured $e$.

## The hot-day takeoff

The ground roll on a nominal pack is 24.9 m at sea level on a standard day, inside the 30 m of both takeoff requirements. [Page 9.2](takeoff-climb-turn.md#the-conditions-that-move-the-roll) computed the same aircraft at the hot field of the airspeed section, 500 m up on a 35 °C afternoon, where the density altitude is 1,300 m. On a nominal pack the roll there is 31.83 m, and the requirement fails. The roll reaches 30 m at a density altitude of 995 m. On a full pack the roll at the hot field is 23.88 m, so the outcome also depends on the battery state.

The analysis of page 2.3 stands. It verified the requirement for the conditions it assumed: sea level, a standard day, calm air, dry short grass, and the battery state of page 6.3. The requirement names the surface and the wind but not the field elevation, the temperature, or the battery state. Page 1.3 showed the same defect in a mass requirement that did not say whether the battery and the camera were on board. A takeoff requirement without a field elevation, a temperature, and a battery state can be verified for one set of conditions and fail for the customer's.

Finding this is validation. If the customer flies from farms 500 m up in summer, the requirement as written is not the need. The rewrite is a decision for your team and the customer, and it has a cost. Naming a density altitude of 1,300 m makes the example aircraft fail a requirement it now meets; the fix is more thrust, a larger wing, or less weight. Exercise 1 asks for that rewrite.

:::{admonition} Your RFP
:class: rfp

Assignment A9 asks you to compare your results with your assumptions and your requirements.

- Which of your assumptions from Chapters 2 to 8 erred on the optimistic side, and what would change if you redid the earlier sizing with the computed value? Compare like with like: a full-throttle efficiency with a full-throttle efficiency at the same speed.
- Which of your inputs are still assumed, and which results rest on them?
- For each requirement you verify by analysis, what plausible range do you give each assumed input, and does the requirement still hold at the worst end?
- How do your mission energy and your most demanding requirement change across the typical range of the Oswald efficiency, 0.70 to 0.85? At which rotation speeds do your survey lines and turns run, and how far are they from your propeller data?
- For each requirement, what is the verification method, and does the outcome you report follow from it? For each Open row, what will be measured, and when?
- Does each of your performance requirements state its conditions: the density altitude or the elevation and temperature of the field, the battery state, the wind, the surface, and the rolling friction coefficient your brief and your field call for?
- How will you calibrate your airspeed sensor before the flight test, and how will you find the wind?
:::

:::{important} Summary
- Tabulate every assumption against its computed value, with the error and what it feeds, and keep the earlier predictions in a table of their own. Compare like with like. The signs of the errors decide whether the earlier sizing has to be redone.
- Test the results least supported by data. For the example these are the Oswald efficiency, where the 8 m/s wind requirement needs at least 0.853 (up to 0.920 with the low-rpm propeller penalty), and the maximum lift coefficient. The maximum payload rests on both.
- The sensor measures dynamic pressure. Equivalent airspeed $V_E$ sets lift, stall, and loads; true airspeed is $V = V_E/\sqrt{\sigma}$ with $\sigma = \rho/\rho_0$, and $\rho = p/(RT)$ at the field.
- On two opposite legs at the same reading, the true airspeed is the mean of the two GPS ground speeds and the wind is half their difference. Compare it with the sensor to find the calibration error. A wind across the legs biases the mean low by about $w^2/(2V)$.
- The verification method sets the outcome. Analysis rows that hold over the plausible range of every assumed input can be Verified now. A row the analysis or a test shows not met is Failed. Every other row stays Open, with a prediction and a place in the test program.
- A requirement that passes in one set of conditions and fails in the customer's is missing its condition. Validation finds it; the rewrite belongs to your team and the customer.
:::

:::{exercise} For discussion
:label: ex-validation

1. Rewrite the takeoff distance requirement of page 1.3 with its conditions. Which field elevation and temperature, or which density altitude, which battery state, which wind, and which surface would you name, and why? For each choice, say what it costs the example aircraft.
2. Using {numref}`tbl-assumptions`, find an assumption whose error would have changed a decision of an earlier chapter if its sign had been reversed. Which chapter would you redo, and with what?
3. Your team flies two opposite legs and logs ground speeds of 18.0 and 18.4 m/s, while the airspeed sensor reads 16.0 m/s on both. What do you conclude about the wind, and what should your team fly next?
4. The stall speed of the example is 11.44 m/s at sea level. At the hot field, what airspeed reading will the stall occur at, and what true airspeed? Which of the two sets the liftoff distance?
5. A requirement says the aircraft "shall fly the survey in winds up to 8 m/s." Using {numref}`tbl-oswald` and the low-rpm propeller penalty, write the prediction you would enter in the compliance matrix before the flight test, with its conditions.
6. The stall test finds a maximum lift coefficient of 1.2, below the range of this page. Which rows of {numref}`tbl-requirements-9` change, and what then sets the maximum payload of the example aircraft?
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-9.html
:label: quiz-chapter-9
:width: 100%
:enumerated: false

Quiz on Chapter 9: eight questions, one at a time, with the explanation after each answer. It is not graded and nothing is recorded.
:::

## References

- Anderson, J. D. (2016). *Introduction to Flight* (8th ed.). McGraw-Hill Education. Chapters 3 and 4.
- NASA (2016). *NASA Systems Engineering Handbook*, NASA/SP-2016-6105 Rev 2. National Aeronautics and Space Administration. Section 5.3, Product Verification, and Section 5.4, Product Validation.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 17.

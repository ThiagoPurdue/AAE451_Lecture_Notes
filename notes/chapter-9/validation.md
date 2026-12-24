---
title: "9.4 Validation and verification"
short_title: 9.4 Validation
---

Every preceding chapter relied on assumed values so that design could move forward: an Oswald efficiency in Chapter 2, propeller efficiencies in Chapter 3, and center-of-gravity positions in Chapter 5. Pages 9.1 to 9.3 evaluated the built-up aircraft from Chapter 8, replacing most of those assumptions with computed values. Several inputs remain assumed, including rolling friction and avionics draw, and two carry the greatest uncertainty: the whole-aircraft maximum lift coefficient of 1.4 has never been computed, and the Oswald efficiency comes from a single empirical correlation with no test confirmation.

This page compares each assumption against its later computed value and traces what every discrepancy changes. It also verifies that all components can be purchased or fabricated within their limits, establishes airspeed definitions and calibration for flight testing, and updates the {term}`compliance matrix` from [page 1.3](../chapter-1/requirements.md). Finally, it examines how a requirement can pass analysis yet still fail to capture what the customer actually needs.

:::{note} Key takeaways
- Compare every assumption against its computed value and identify what each difference affects. Most assumptions for the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) were conservative, yet two key results rest on untested inputs: meeting the 8 m/s wind requirement demands an Oswald efficiency of at least 0.853 (the top of the typical range), rising to 0.920 with the low-rpm propeller penalty from page 6.1, while maximum payload shifts from the wind limit to the stall-speed limit below a maximum lift coefficient of about 1.34 (dropping from 0.903 to 0.778 kg at 1.3 instead of 1.4).
- An airspeed sensor measures dynamic pressure rather than speed directly. Equivalent airspeed governs stall and aerodynamic loads, whereas true airspeed ($V_E/\sqrt{\sigma}$) governs ground speed and survey duration. Flying two opposite legs at a constant airspeed reading yields true airspeed and wind speed from GPS, calibrating the sensor.
- Requirement status follows directly from its verification method. Requirements verified by analysis close as Verified only when they hold across the plausible range of every assumed input; requirements verified by test, demonstration, or inspection (or by an analysis that fails within that range) remain Open, with a prediction and a flight-test plan.
- A takeoff requirement that passes at sea level on a standard day but fails on a hot afternoon at 500 m elevation is missing its operating conditions; uncovering that omission is validation.
:::

## Assumptions against results

Chapters 2 through 8 introduced 16 assumptions that can now be checked against computed results, along with 7 earlier predictions from Chapters 3 and 6 that this chapter recalculates. {numref}`tbl-assumptions` compares each assumption with its origin page, its later computed value, and its percentage error, $100\,(\text{computed}/\text{assumed} - 1)$. Errors are calculated from unrounded values and rounded to whole percents because the assumed figures carry only two or three significant digits. The final column notes which calculations depend on the assumption and whether any earlier step must be repeated. {numref}`tbl-predictions` presents the same comparison for the earlier predictions.

:::{table} Assumptions for the example aircraft compared with values computed in Chapters 5 to 9. A positive error indicates that the computed value exceeds the assumption; whole-aircraft maximum lift coefficient has not been computed.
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

:::{table} Earlier performance and mass predictions from Chapters 3 and 6 compared with values computed in Chapters 8 and 9.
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

Computed percentage error for each assumption and earlier prediction of the example aircraft, grouped as in the two tables. Filled markers indicate conservative (safe-side) errors or errors rounding to zero; open markers indicate unconservative (unsafe-side) errors. Whole-aircraft maximum lift coefficient has no computed value.
:::

The two tables can be interpreted across five groups:

**Aerodynamics.** The drag build-up on [page 5.2](../chapter-5/drag-buildup.md) found higher parasite drag than Chapter 2 assumed alongside a higher Oswald efficiency; the two effects nearly cancel at maximum lift-to-drag ratio (11.58 versus 11.16 on page 3.2). This group needs the closest attention because parasite drag comes from a component-by-component build-up whereas Oswald efficiency relies on a single correlation, whose sensitivity is checked next. Built-up stall speed falls below the 12 m/s used in Chapters 2 and 6, lowering liftoff speed and every speed tied to the stall margin, though all of them still rely on the assumed maximum lift coefficient of 1.4. Ground lift coefficient is lower than assumed (unsafe side), but it extends ground roll by only about 1%.

**Constraints at full throttle.** Page 2.3 assumed full-throttle propeller efficiencies for the climb and turn constraints. Evaluated at those same speeds (14.4 and 16 m/s), the computed efficiencies are slightly higher, 0.554 and 0.596. These represent true like-for-like comparisons; the mission efficiencies in the next group occur at different speeds and partial throttle settings, and page 6.3 warned against feeding them back into the constraint diagram. The cruise power fraction, capped at 0.75 on page 2.3, drops to 0.36; as page 6.3 noted, another constraint governed installed power, so the cruise constraint was inactive and requires no revision.

**Mission segments.** Page 3.2 assumed propulsion efficiencies for each mission segment. Every computed propeller efficiency met or exceeded its assumption, as did combined motor-and-controller efficiency. The climb row corresponds to the full-throttle climb on page 9.3 at best-rate-of-climb speed $V_y$ = 19.17 m/s, and pages 9.1 to 9.3 used full operating-point solutions throughout.

**Center of gravity.** Both built-up centers of gravity sit aft of the values assumed on page 5.4, shifting toward the unsafe side for static margin. Page 8.6 verified both positions against the target band, and this chapter evaluates trim drag at the computed locations.

**Earlier predictions.** Built-up takeoff mass agrees with page 3.3 within 0.1%, and mean takeoff thrust agrees with page 6.3 within 1%. Nominal-pack ground roll is shorter than page 6.3 predicted, primarily because liftoff speed decreased. Mission energy falls below page 3.3's estimate, and because the battery was sized to that higher figure, the difference provides the reserve needed for wind. Mission energy exceeds page 6.3's estimate, narrowing that wind reserve as detailed on [page 9.3](mission-and-payload.md).

None of these discrepancies reverses an earlier design decision. Most assumptions proved conservative, and later chapters replaced them with computed values as they became available. Every unsafe-side error is either minor (ground lift coefficient shifts ground roll by about 1%), already verified (center-of-gravity positions on page 8.6), or targeted for flight testing (higher zero-lift drag is offset only if Oswald efficiency holds, and the narrower wind reserve was analyzed on page 9.3). Had the assumptions erred in the opposite direction, earlier sizing steps would need to be repeated with updated values. Your team should assemble the same two tables for your aircraft; whether earlier chapters require rework depends on the signs and magnitudes of your errors.

## The Oswald efficiency

The drag build-up on page 5.2 computed $e$ = 0.973 using a correlation that accounts only for mid-span fuselage interference, while cautioning that complete-aircraft Oswald efficiencies typically lie between 0.70 and 0.85. Because every performance calculation in this chapter relied on 0.973 without experimental confirmation, the mission is now re-run at lower values of $e$. The induced drag factor is $k = 1/(\pi\,\text{AR}\,e)$; with an aspect ratio of 6.5,

$$
k = \frac{1}{\pi \times 6.5 \times 0.78} = 0.0628, \qquad k = \frac{1}{\pi \times 6.5 \times 0.973} = 0.0503
$$

For each candidate $e$, the increment in $k$ multiplied by $C_L^2$ is added to the trimmed polar ($0.0628 - 0.0503 = 0.0125$ at $e$ = 0.78) and every mission segment from page 9.3 is recalculated ({numref}`tbl-oswald`).

:::{table} Sensitivity of example-aircraft mission performance to Oswald efficiency, with all other inputs fixed. Survey lines possible are based on usable energy in calm air and in the required 8 m/s wind.
:label: tbl-oswald

| Oswald efficiency | Mission energy (Wh) | Survey lines, calm air | Survey lines, 8 m/s wind | Endurance (min) |
| ---: | ---: | ---: | ---: | ---: |
| 0.973 | 31.29 | 14.19 | 10.62 | 28.6 |
| 0.85 | 32.20 | 13.36 | 9.99 | 26.7 |
| 0.78 | 32.85 | 12.81 | 9.57 | 25.4 |
| 0.70 | 33.77 | 12.10 | 9.04 | 23.9 |

:::

In calm air, every value of $e$ across the typical range easily meets the survey requirement: even at 0.70, mission energy rises from 31.29 to 33.77 Wh while usable energy still supports 12.10 lines against the 10 required. Across that same typical range, however, the wind requirement fails. At $e$ = 0.85 (the upper bound of the typical range), an 8 m/s wind leaves energy for only 9.99 of the 10 lines, falling to 9.04 lines at 0.70. Passing the 8 m/s wind requirement demands $e$ of at least 0.853, right at the top of the typical range. Below 0.853, even the baseline camera cannot complete the wind mission, meaning the 0.903 kg wind payload limit from [page 9.3](mission-and-payload.md#the-maximum-payload) drops below the 0.70 kg camera mass. Endurance drops from 28.6 to 23.9 min across the table.

**Low-rpm propeller penalty.** The 0.853 threshold still relies on propeller coefficients from page 6.1 measured near 6,000 rpm. Page 6.1 noted that near 5,000 rpm, peak-efficiency operation demands roughly 4% more shaft power for the same thrust power than near 6,000 rpm. During the wind mission, survey lines run at 5,370 rpm and turns at 5,550 rpm. Applying a 4% shaft-power penalty at fixed thrust raises cell power from 89.61 W to 92.83 W on survey lines and from 103.31 W to 107.14 W in turns, adding 0.633 Wh over the 8 m/s wind mission and cutting remaining usable energy to

$$
1.098 - 0.633 = 0.465\ \text{Wh}
$$

With this penalty included, the wind requirement demands $e$ of at least 0.920. Because lines and turns operate above 5,000 rpm, the full 4% penalty is an upper bound; the actual minimum $e$ lies between 0.853 and 0.920, right at or above the top of the typical range.

Because the wind requirement rests on an optimistic, untested drag parameter, analysis alone cannot close it. This uncertainty sets the sequence of flight tests:

1. **Airspeed calibration.** Because every subsequent flight-test comparison depends on accurate airspeed, calibrate the pitot sensor first using the method below.
2. **Drag polar.** Steady power-off glides across several airspeeds yield $L/D$ versus speed, from which both zero-lift drag coefficient and $e$ follow directly.
3. **Stall speed.** Gradual deceleration to stall at safe altitude measures stall speed and hence whole-aircraft maximum lift coefficient.
4. **Survey power.** Survey flight runs below the propeller test rpm and at partial throttle, whereas the page 6.2 motor fit was taken at full throttle. Logging pack-terminal power on a steady survey line measures combined speed-controller and avionics power (88.61 W predicted here, or 91.75 W with the full low-rpm penalty, excluding internal pack heating).

If flight testing measures $e$ near the bottom of the typical range, your team has two options before attempting the wind test: slow the transit legs (page 9.3), which modifies the 24 m/s cruise requirement and requires re-running the wind mission, or report the wind requirement as not met.

## Parts and their limits

Before flight testing begins, every selected component must be commercially available or fabricable and operate within its ratings. Page 6.3 matched an off-the-shelf motor, propeller, battery pack, and speed controller and verified them against electrical and mechanical limits. Because none of those checks depends on aircraft weight, the Chapter 8 build-up leaves them unchanged:

- **Propeller rpm limit.** On a fully charged pack, no-load motor speed is 12,768 rpm against the propeller's 13,636 rpm structural limit (94% of the limit). This check intentionally uses the manufacturer's 760 rpm/V datasheet constant rather than the fitted 740 rpm/V value from page 6.2 used in performance calculations, giving a conservative upper bound. With the propeller mounted, peak loaded speed reaches 10,500 rpm.
- **Motor current and power.** At full throttle on a full pack, the motor draws 40.7 A against its 50 A rating and 638 W against its 750 W rating.
- **Speed controller.** Applying a 1.2 safety factor to peak current yields 48.8 A against the 60 A controller rating.
- **Power-module wires.** Ground-roll battery current reaches 37.2 A, exceeding the 30 A continuous rating of the wires on [page 7.3](../chapter-7/power-and-wiring.md) (rated to 60 A for bursts under one minute). Full-throttle operation must be treated as a burst; as [page 9.3](mission-and-payload.md#the-full-throttle-burst) showed, running warm-up, ground roll, and climb back to back leaves no usable burst margin.

Check 1 on page 9.1 relied on these four limits. Chapter 7 placed the avionics and sized the wiring for these currents, and Chapter 8 sized the primary structure for the loads at this weight, confirming that every component analyzed in this chapter can be purchased or fabricated.

## Airspeed

Flight testing compares measured aircraft performance against chapter predictions, and every comparison relies on airspeed. An airspeed sensor does not measure speed directly; the {term}`pitot probe` routes total and static pressure to the transducer, which measures their difference, the dynamic pressure $q = \frac{1}{2}\rho V^2$. To convert pressure into speed, the sensor assumes standard sea-level density $\rho_0$. Four airspeed definitions follow from this single measurement, and your team must state clearly which one you report.

:::{prf:definition} Indicated, calibrated, equivalent, and true airspeed
:label: def-airspeeds

- **{term}`Indicated airspeed`** (IAS) is the raw speed reported by the sensor, converting measured dynamic pressure to speed using sea-level density $\rho_0$.
- **{term}`Calibrated airspeed`** (CAS) is indicated airspeed corrected for instrument error and pitot-probe installation (position) error.
- **{term}`Equivalent airspeed`** (EAS), $V_E$, is calibrated airspeed corrected for air compressibility. At the low subsonic speeds of a small electric aircraft, compressibility is negligible, so calibrated and equivalent airspeed are equal.
- **{term}`True airspeed`** (TAS), $V$, is the aircraft's actual speed relative to the air mass. Equating dynamic pressures gives $\frac{1}{2}\rho V^2 = \frac{1}{2}\rho_0 V_E^2$, or $V = V_E/\sqrt{\sigma}$ where $\sigma = \rho/\rho_0$ is the density ratio.
:::

Lift, drag, stall, and aerodynamic loads all depend on dynamic pressure and hence on equivalent airspeed alone, so the aircraft stalls at the same airspeed reading at any field elevation or temperature. Ground speed and time over a survey line, by contrast, depend on true airspeed.

**Field air density.** Suppose flight testing takes place at the hot field from [page 9.2](takeoff-climb-turn.md#the-conditions-that-move-the-roll), at 500 m elevation and 35 °C. Page 9.2 calculated ambient density from local pressure and temperature as $\rho = p/(RT)$ = 1.0792 kg/m³ (on test day, read ambient pressure from the flight controller's barometer or local weather report). The density ratio is

$$
\sigma = 1.0792 / 1.225 = 0.881
$$

giving a {term}`density altitude` (defined on page 9.2) of 1,300 m, well above the 500 m physical elevation because of the heat. Takeoff performance at this field matches a standard day at 1,300 m.

**Converting indicated reading to true airspeed.** Suppose the aircraft flies a survey line holding a steady airspeed reading of 16.0 m/s. Assuming zero sensor error, that reading equals equivalent airspeed, corresponding to a true airspeed of

$$
V = 16.0 \sqrt{1.225 / 1.0792} = 17.05\ \text{m/s}
$$

Conversely, flying a survey at 16 m/s true airspeed requires holding an indicated reading of $16 \sqrt{1.0792 / 1.225} = 15.02$ m/s.

**Calibrating the sensor with GPS.** GPS measures ground speed (true airspeed plus the wind vector), so GPS speed alone is never a substitute for airspeed. Flying two opposite legs at a constant airspeed reading cancels steady headwind and tailwind components ({numref}`fig-wind-legs`). If GPS logs 20.3 m/s downwind and 13.1 m/s upwind, true airspeed is their mean and wind speed is half their difference:

$$
V = \frac{20.3 + 13.1}{2} = 16.70\ \text{m/s}, \qquad w = \frac{20.3 - 13.1}{2} = 3.60\ \text{m/s}
$$

:::{figure} figures/p94-wind-legs.svg
:label: fig-wind-legs
:alt: Two rows of arrows, all pointing right except one. Downwind: a black arrow labeled true airspeed 16.70 meters per second, a gold arrow labeled wind 3.60 meters per second starting at its tip and pointing the same way, and below them a gray arrow labeled ground speed 20.3 meters per second, as long as the two together. Upwind: the same black arrow, a gold arrow labeled wind 3.60 meters per second starting at its tip and pointing back, to the left, and below them a shorter gray arrow labeled ground speed 13.1 meters per second.
:width: 95%

Schematic of two reciprocal flight legs at constant airspeed. Steady wind adds to true airspeed downwind and subtracts upwind, so mean ground speed equals true airspeed and half the difference equals wind speed. Each row is oriented along the direction of flight (to the right), with wind opposing motion on the upwind leg.
:::

Because the 16.0 m/s sensor reading converts to 17.05 m/s true airspeed, the sensor reads high by $17.05 - 16.70 = 0.35$ m/s in true airspeed, or $0.35 / 16.70 \times 100 = 2.1$%. The equivalent airspeed matching GPS is

$$
16.70 \sqrt{1.0792 / 1.225} = 15.67\ \text{m/s}
$$

so in equivalent airspeed the 16.0 m/s reading is $16.0 - 15.67 = 0.33$ m/s high. That offset represents total sensor calibration error: probe {term}`position error` (from local flow distortion around the airframe) plus instrument bias. Repeating paired legs across several airspeeds from near stall to cruise produces a calibration curve, which should be programmed into the flight controller before comparing any measured flight-test data against this chapter.

Taking the arithmetic mean works when wind is steady and aligned with the flight track; a crosswind does not cancel out. To hold track in a crosswind $w$, the aircraft crabs into the wind on both legs, reducing both ground speeds to $\sqrt{V^2 - w^2}$ and biasing their mean low by roughly $w^2/(2V)$. If the 3.60 m/s wind in this example blew perpendicular to the legs, the bias would be

$$
3.60^2 / (2 \times 16.70) = 0.39\ \text{m/s}
$$

as large as the calibration error itself. Always align calibration legs into and with the wind, keep runs brief, repeat each pair, and fly a third perpendicular leg to check for crosswind. [Page 11.2](../chapter-11/from-log-to-value.md#ft-wind) finds the wind and the true airspeed from complete laps and corrects the setting of the sensor.

## The requirements

Page 1.3 assigned each requirement a verification method: inspection, analysis, demonstration, or test. Although Assignment A9 refers to checking requirements against performance results as "requirements validation," in page 1.3's terminology that check is {term}`verification` (confirming the design meets its written requirements). {term}`Validation` asks the complementary question: whether those written requirements actually describe what the customer needs. This section addresses both.

An analysis is only as trustworthy as its assumed inputs. A requirement verified by analysis can close only if it holds across the plausible range of every assumed input it relies on. Each requirement's status follows from its verification method and sensitivity range:

- **Verified.** The method is analysis, and the requirement holds across the plausible range of every assumed input; the table reports the worst-case value across those ranges. Each performance requirement from [page 2.3](../chapter-2/design-point.md) is evaluated on a nominal pack, matching the conservative battery state used on page 6.3 for takeoff.
- **Open.** The method is test, demonstration, or inspection, or an analysis fails somewhere within the plausible input range. The computed value stands as a pre-test prediction, and the row stays Open until tested under a defined plan specifying what will be measured and when.
- **Failed.** Either the analysis using computed inputs or a physical test shows the requirement is not met. Report any Failed row as-is alongside the corrective action needed; none of the example aircraft's rows fail.

Three assumed inputs require plausible ranges:

- **Maximum lift coefficient, 1.3 to 1.4.** Page 5.1 estimated 1.43 for the clean wing alone; tail download in trim and fuselage interference reduce whole-aircraft $C_{L_\text{max}}$, so the check extends down to 1.3. This lower bound is an engineering allowance rather than a computed value, pending the stall flight test.
- **Oswald efficiency, 0.70 to 0.973.** Spans from the bottom of page 5.2's typical complete-aircraft range to the computed value.
- **Rolling friction coefficient, 0.08 to 0.12.** Page 2.3 used 0.08 for dry, short grass and checked 0.12 in its sensitivity study. Rolling friction affects only the ground roll; at the worst corner of the other two ranges, nominal-pack ground roll reaches 30 m at $\mu$ = 0.124, above this range. Takeoff testing will measure the actual value.

Every analysis row is evaluated across all four corner combinations of the first two ranges (adding the high end of the third range for ground roll), and the worst-case outcome is recorded. {numref}`tbl-requirements-9` shows the updated compliance matrix.

:::{table} Updated compliance matrix for the example aircraft following performance analysis. Predictions use computed inputs and $C_{L_\text{max}}$ = 1.4; worst-case entries span the plausible ranges of all assumed inputs. All values correspond to sea level on a standard day, in calm air and on a nominal pack, unless noted otherwise.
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

The baseline stall speed of 11.44 m/s uses the assumed $C_{L_\text{max}}$ = 1.4. At 1.3, stall speed increases to

$$
V_s = 11.44 \sqrt{1.4 / 1.3} = 11.87\ \text{m/s}
$$

remaining below 12 m/s. Stall speed violates the requirement only below $1.4 \times (11.44 / 12)^2 = 1.272$, so it holds for any $C_{L_\text{max}}$ of 1.28 or higher and closes as Verified. Maximum payload has less cushion: at $C_{L_\text{max}}$ = 1.3, the stall-speed mass limit from page 9.3 drops to

$$
m = \frac{1.225 \times 0.314 \times 1.3 \times 12^2}{2 \times 9.81} = 3.6701\ \text{kg}
$$

restricting payload to $3.6701 - 2.8913 = 0.7788$ kg, or 0.778 kg rounded down. At that same coefficient, the ground-roll payload limit drops from 0.997 to 0.861 kg and the wind limit shifts from 0.903 to 0.899 kg, making stall speed the active constraint at just 0.078 kg above camera mass. Stall speed governs maximum payload whenever $C_{L_\text{max}}$ falls below about 1.34.

The turn requirement involves two checks. Turn lift coefficient at 40 m radius is 0.854, safely below the $1.4 / 1.2^2 = 0.972$ stall-margin cap (and still below the $1.3 / 1.2^2 = 0.903$ cap at $C_{L_\text{max}}$ = 1.3). Turn drag is 3.63 N (rising to 4.34 N at $e$ = 0.70), well below the 14.73 N of full-throttle thrust available at 16 m/s on a nominal pack. Cruise speed is Verified because maximum level speed on a nominal pack reaches 30.43 m/s (30.30 m/s at $e$ = 0.70), easily clearing 24 m/s. Climb angle at 1.2$V_s$ is 21.1° (19.80° at the worst corner), far above the 6° minimum.

Both takeoff rows evaluate ground roll from rest to liftoff. Nominal-pack ground roll is 24.9 m (29.7 m at the worst corner of all three ranges), meeting the 30 m requirement in both rows. Flight testing must measure the same ground-roll distance rather than total distance to clear an obstacle.

Each Open requirement has a verification plan ordered by the flight-test schedule. [Page 11.1](../chapter-11/before-the-flight.md) turns these plans into test points, and [page 11.3](../chapter-11/comparing-and-learning.md#met-not-met-or-not-shown-yet) updates the matrix after a flight.

- **Mass.** Weigh the ready-to-fly aircraft with battery and camera installed against page 8.6's 3.591 kg build-up at weigh-in prior to first flight.
- **Setup time.** Time a single operator assembling the aircraft from its transport case to flight-ready status at the first field session, and repeat once the crew has practiced. Because Chapters 2 through 9 do not model assembly time, page 1.3's 10 min estimate stands until demonstrated.
- **Takeoff distance.** Measure ground roll on a marked track during initial flights while logging wind, temperature, field elevation, and battery voltage, then correct the distance to reference conditions (predicted 24.9 m on a nominal pack). These runs also measure rolling friction coefficient, assumed here between 0.08 and 0.12.
- **Stall speed.** After airspeed calibration, decelerate gently to stall at safe altitude and record calibrated airspeed. Although the stall row is already Verified, this test measures whole-aircraft $C_{L_\text{max}}$, which becomes the active payload limit below about 1.34.
- **Area photographed.** Following drag-polar and survey-power tests, fly the survey mission and calculate photographed area. At page 3.2's 80 m line spacing, each line covers $750 \times 80 / 10{,}000 = 6$ ha, giving predicted coverage of 14 whole lines in calm air ($14 \times 750 \times 80 / 10{,}000 = 84$ ha) and 10 lines in an 8 m/s wind ($10 \times 750 \times 80 / 10{,}000 = 60$ ha). Even at $e$ = 0.70, coverage drops only to 12 and 9 whole lines (72 ha and 54 ha), still clearing the 40 ha threshold.
- **Wind.** Conduct the final test by flying the survey in measured steady wind after drag-polar flights have determined $e$. Page 9.3's 8.65 m/s limit holds only at the computed $e$; passing requires $e$ of at least 0.853, and at $e$ = 0.70 maximum wind for ten lines falls to 6.63 m/s.

## The hot-day takeoff

At sea level on a standard day, nominal-pack ground roll is 24.9 m, comfortably inside both 30 m takeoff requirements. Yet [page 9.2](takeoff-climb-turn.md#the-conditions-that-move-the-roll) evaluated the exact same aircraft at the hot field from the airspeed section (500 m elevation, 35 °C, density altitude 1,300 m) and found a nominal-pack ground roll of 31.83 m, violating the requirement. Ground roll hits 30 m at a density altitude of 995 m; on a fully charged pack at the hot field it drops to 23.88 m, showing that compliance also depends on battery state.

Page 2.3's analysis remains valid for the conditions it assumed: sea level, standard day, calm air, dry short grass, and page 6.3's nominal battery state. The problem lies in the requirement itself, which specified surface and wind while omitting field elevation, ambient temperature, and battery state, just as page 1.3 highlighted a mass requirement that omitted whether battery and camera were installed. Without stated operating conditions, a takeoff requirement can pass verification under textbook assumptions while failing in real customer service.

Identifying that gap is validation. If the customer operates from farms at 500 m elevation during hot weather, the written requirement does not match the actual need. Rewriting it is a joint decision for your team and the customer, and it carries a real design cost: specifying a 1,300 m density altitude causes the example aircraft to fail a requirement it currently meets, demanding higher thrust, a larger wing, or lower mass. Exercise 1 walks through rewriting that requirement. [Page 9.5](sensitivity.md) shows how far the results move with each input, and what happens when several of these conditions occur on the same day.

:::{seealso}
[Chapter 10](../chapter-10/aerodynamic-model.md) puts the aircraft of this chapter into a flight simulator, and [page 10.5](../chapter-10/using-a-simulator.md) gives each prediction a tolerance before the flight test.
:::

:::{admonition} Your RFP
:class: rfp

Assignment A9 requires comparing your performance results against your earlier assumptions and RFP requirements.

- Which assumptions from Chapters 2 to 8 erred on the optimistic side, and what would change if you repeated earlier sizing with the computed values? Compare like with like (full-throttle efficiency against full-throttle efficiency at the same speed).
- Which inputs remain assumed, and which performance results depend on them?
- For each requirement verified by analysis, what plausible range do you assign to every assumed input, and does the requirement still hold at the worst corner?
- How do your mission energy and most demanding requirement behave across the typical Oswald efficiency range of 0.70 to 0.85? At what rpm do your survey lines and turns operate relative to your propeller data?
- What is the verification method for each requirement, and does its reported outcome follow from that method? For each Open row, what will be measured and when?
- Does every performance requirement specify its operating conditions: field elevation and temperature (or density altitude), battery state, wind, surface, and rolling friction coefficient?
- How will you calibrate your airspeed sensor prior to flight testing, and how will you extract wind speed?
:::

:::{important} Summary
- Tabulate every assumption against its computed value with percentage error and downstream impact, keeping earlier predictions in a separate table. Always compare like with like; the signs and magnitudes of the errors determine whether earlier sizing must be repeated.
- Prioritize flight testing for results resting on the weakest data: for the example aircraft, Oswald efficiency (where the 8 m/s wind requirement needs at least 0.853, up to 0.920 with the low-rpm propeller penalty) and maximum lift coefficient, both of which govern maximum payload.
- Pitot-static sensors measure dynamic pressure. Equivalent airspeed $V_E$ governs lift, stall, and aerodynamic loads, while true airspeed $V = V_E/\sqrt{\sigma}$ (with $\sigma = \rho/\rho_0$ and $\rho = p/(RT)$) governs ground speed and mission time.
- Flying two reciprocal legs at a constant indicated reading yields true airspeed as the mean of GPS ground speeds and wind speed as half their difference, allowing direct sensor calibration. Crosswinds bias the mean low by roughly $w^2/(2V)$.
- Requirement outcomes follow their verification method: analysis rows that pass across all plausible input ranges close as Verified, rows shown noncompliant by analysis or test are Failed, and all others remain Open with a prediction and a flight-test plan.
- A requirement that passes under textbook assumptions but fails under customer operating conditions is missing its conditions; validation uncovers the omission, and revising it is a joint decision with the customer.
:::

:::{exercise} For discussion
:label: ex-validation

1. Rewrite the takeoff distance requirement from page 1.3 with complete operating conditions. Which field elevation and temperature (or density altitude), battery state, wind, and surface would you specify, and why? For each choice, explain the design impact on the example aircraft.
2. Using {numref}`tbl-assumptions`, identify an assumption whose error would have overturned an earlier design decision had its sign been reversed. Which chapter would require rework, and with what updated input?
3. Your team flies two opposite calibration legs and logs GPS ground speeds of 18.0 and 18.4 m/s while holding 16.0 m/s indicated airspeed on both legs. What do you conclude about the wind, and what flight leg should you fly next?
4. The example aircraft stalls at 11.44 m/s at sea level. At the hot field, at what indicated airspeed reading and what true airspeed will it stall? Which of the two sets the takeoff ground roll?
5. A requirement states that the aircraft "shall fly the survey in winds up to 8 m/s." Using {numref}`tbl-oswald` and the low-rpm propeller penalty, write the pre-test prediction you would enter in the compliance matrix, including all conditions.
6. Suppose stall flight testing measures a maximum lift coefficient of 1.2, below the range evaluated on this page. Which rows of {numref}`tbl-requirements-9` change, and which limit then sets the example aircraft's maximum payload?
:::

## References

- Anderson, J. D. (2016). *Introduction to Flight* (8th ed.). McGraw-Hill Education. Chapters 3 and 4.
- NASA (2016). *NASA Systems Engineering Handbook*, NASA/SP-2016-6105 Rev 2. National Aeronautics and Space Administration. Section 5.3, Product Verification, and Section 5.4, Product Validation.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 17.

---
title: "11.1 Before the flight"
short_title: 11.1 Before the flight
---

The compliance matrix of [page 9.4](../chapter-9/validation.md#the-requirements) ended with rows marked Open. Each of them has a prediction, and each needs a weighing, a demonstration, or a flight before it can close. Whether a flight gives a usable number is mostly decided on the ground. The mass has to be known, the sensors have to read correctly, and the log has to contain the signal at a high enough rate. After the landing it is too late to fix any of the three.

On this page you turn requirements into test points, weigh the finished aircraft, bring the input file up to date, check the instruments, and set the limits within which you fly. The [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) is used again. **Its weighing, its readings, and its flight in this chapter are invented.** No aircraft was flown. The flight log of page 11.2 was made by a simulation.

:::{note} Key takeaways
- A test point fixes the quantity, the conditions, the sensor, and the limits before the flight. A test card puts one or a few test points on one sheet for the crew.
- Write a tolerance and its reason beside every prediction before you fly, and do not change either afterward.
- Weigh the finished aircraft on a scale under each wheel, in level attitude. The mass is the sum of the readings, and the center of gravity is the sum of the moments divided by the mass.
- The aircraft as built is the same input file with the measured mass, center of gravity, and air density. Comparing it with the design shows what building changed.
- Check that the log records each quantity fast enough. A touchdown lasts a few hundredths of a second, and a signal logged 25 times per second can miss almost half of its peak.
:::

## From a requirement to a test point

"Test the takeoff" is not enough for a crew to act on. They need to know what to measure, with which sensor, in which wind, and when to stop. {numref}`fig-ft-chain` shows the steps between a requirement and its outcome, with the takeoff requirement of the example.

:::{figure} figures/p111-chain.svg
:label: fig-ft-chain
:alt: Flow chart of seven boxes in a column, joined by arrows that point down, each with a line of text to its right. Requirement: takeoff in at most 30 m. Quantity: ground roll, start line to liftoff. Test point: full throttle, short grass, calm air. Test card: speeds, limits, calls, abort rule. Log: velocity and vertical acceleration. Measured value: corrected to the stated conditions. Outcome: verified, failed, or open. The first and the last box have a gold fill.
:width: 65%

Schematic of the path from a requirement to its outcome, with the takeoff of the example aircraft. The first four steps are finished before the flight.
:::

:::{prf:definition} Test point and test card
:label: def-test-point

A **{term}`test point`** is one condition at which one quantity is measured: the configuration, the speed, the height, the wind allowed, and the way the aircraft is flown.

A **{term}`test card`** is the sheet the crew carries for one flight. It lists the test points in the order they are flown, with the limits that end the test.
:::

{numref}`tbl-ft-points` lists the test points for the open rows of the example. The third column names the sensor. If no sensor on the aircraft or on the ground can measure the quantity, the requirement cannot close, and you need to find that out now.

:::{table} Test points for the open requirements of the example aircraft. The two rows at the end measure inputs that page 9.4 could not verify.
:label: tbl-ft-points

| Requirement or input | Quantity to measure | Sensor or tool | Test point |
| --- | --- | --- | --- |
| Mass ready for flight, at most 4.0 kg | mass with battery and camera | three scales | weigh-in, before the first flight |
| Time from the case to ready, at most 12 min | time | stopwatch | one person assembles the aircraft, three times |
| Takeoff from a farm track, at most 30 m | ground roll from the start line to liftoff | GPS and inertial velocity, accelerometer | full throttle from rest, full pack, grass measured and photographed, several takeoffs |
| Area photographed, at least 40 ha | energy of a survey line and usable energy | voltage and current of the pack | survey lines at a constant airspeed reading, light wind |
| Wind in the survey, at least 8 m/s | the same energy, and the wind | voltage, current, GPS, airspeed | the survey in a measured wind, flown last |
| Maximum lift coefficient, 1.3 to 1.4 | stall speed | calibrated airspeed | throttle closed, speed reduced slowly at survey height |
| Zero-lift drag and Oswald efficiency | power in level flight at several speeds | voltage, current, calibrated airspeed | steady legs, two directions at each speed |

:::

**Order the test points from safe to demanding.** Each flight uses only what the flight before it has shown. For a new aircraft the order is:

1. Ground checks, range check of the radio link, and a taxi run at low speed.
2. A first flight with one purpose: takeoff, trim in level flight, a wide circuit, and landing. Nothing is measured on purpose, but everything is logged.
3. The airspeed calibration, because every later comparison depends on it.
4. Laps at a constant airspeed reading, for power and energy.
5. The approach to stall at survey height, with room to recover.
6. The takeoffs that measure the ground roll.
7. The complete mission in light wind, and then the demanding conditions one at a time.

This order is called a build-up. The FAA guide for the flight testing of amateur-built aircraft follows the same idea, from ground tests to the first flight and then to stalls and performance (FAA, 2023).

**Plan to repeat.** One takeoff gives one number, and you cannot tell from it how much the next one would differ. Page 11.3 uses five takeoffs.

## The prediction and its tolerance

Decide in advance what counts as agreement. If the tolerance is chosen after the flight, it tends to be as wide as the difference.

:::{prf:definition} Tolerance of a prediction
:label: def-tolerance

The **{term}`tolerance`** of a prediction is the largest difference between the predicted and the measured value that the team accepts as agreement. It is written down with its reason before the flight.
:::

A tolerance comes from the inputs you are least sure about. Take the ground roll of the example. Page 9.4 predicted 24.9 m with the computed inputs and 29.7 m at the worst corner of the plausible ranges. The difference is

$$
100 \times \frac{29.7 - 24.9}{24.9} = 19\ \%
$$

so the example uses a tolerance of 20%. {numref}`tbl-ft-predictions` is the prediction file of the example. The first rows come from the performance analysis, and the last four are added by the team.

:::{table} Prediction file of the example aircraft, sea level, standard day, calm air. Survey lines are flown at 16 m/s. The tolerances are choices of the example.
:label: tbl-ft-predictions

| Quantity | Predicted | Tolerance | Reason for the tolerance |
| --- | ---: | ---: | --- |
| Ground roll (m) | 24.9 | 20% | grass, maximum lift coefficient, and Oswald efficiency of page 9.4 |
| Airspeed at liftoff (m/s) | 13.7 | 10% | the pilot chooses the moment of rotation |
| Time to 100 m (s) | 15.1 | 15% | the climb speed is held by hand |
| Time for three laps (s) | 328 | 5% | speed is held on a constant reading; the wind is not in the prediction |
| Electrical power on a survey line (W) | 88.6 | 15% | drag build-up and propeller data |
| Energy of three laps (Wh) | 8.26 | 15% | same inputs as the power |
| Highest electrical power (W) | 643 | 10% | motor constants fitted to a test at full throttle |
| Airspeed at touchdown (m/s) | 13.2 | 10% | 1.15 times the stall speed, flown by hand |
| Highest load factor at touchdown | 4.09 | at most | design value of page 8.3, not a typical landing |
| Throttle on a survey line | 0.53 | 0.05 | battery voltage and drag |
| Elevator on a survey line (deg) | −3.7 | 2 | center of gravity and tail incidence as built |

:::

A design value is a different kind of prediction. The load factor of 4.09 belongs to the largest sink rate the gear was sized for. A good landing stays well below it, so the tolerance reads "at most."

Once the file is submitted, it does not change. If you find an error in it before the flight, keep the file, write the corrected value beside it, and say why.

## The finished aircraft on the scales

Page 8.6 computed the mass and the {term}`center of gravity` from a list of parts. Glue, tape, and paint are hard to estimate, so the finished aircraft is almost always heavier than the list. The scales give the mass it flies with. The FAA describes the method for crewed aircraft (FAA, 2016, Chapter 3), and it works the same way with kitchen or luggage scales.

1. Complete the aircraft: battery, payload, propeller, hatches, and every screw it flies with. An item added later has to be weighed and added to the table.
2. Work indoors. A light wind on the wing changes the reading.
3. Check each scale with a known mass, and set it to zero.
4. Put one scale under each wheel. Level the aircraft along the reference line of the drawings with blocks under a wheel if needed. If the nose is high, the center of gravity you compute moves.
5. Read the scales while nobody touches the aircraft. Subtract the {term}`tare`, the mass of the blocks and chocks on each scale.
6. Mark the point on the floor below the reference datum and below each wheel contact, using a plumb line. Remove the aircraft and measure the stations on the floor.
7. Lift the aircraft off, put it back, and repeat twice.

{numref}`fig-ft-weighing` shows the example on three scales. The aircraft is at rest, so the scale readings add up to its mass, and their moments about the nose balance the moment of the weight:

:::{math}
:label: eq-ft-cg
M = \sum m_i, \qquad x_\text{cg} = \frac{\sum m_i x_i}{\sum m_i}
:::

where $m_i$ is the net reading of scale $i$ in kilograms and $x_i$ is the station of its wheel, in meters behind the {term}`reference datum`.

:::{figure} figures/p111-weighing.svg
:label: fig-ft-weighing
:alt: Side view of the example aircraft, drawn to scale and level, nose to the left, with its nose wheel on one scale and its main wheels on the scales behind it. The nose scale reads 0.892 kg; the left and right main scales read 1.426 kg and 1.402 kg. Below the floor, three dimension arrows start at station 0 under the nose: to the nose wheel, 0.050 m; to the center of gravity, 0.3176 m; and to the main wheels, 0.402 m. The center of gravity symbol is on the fuselage a little ahead of the main wheels.
:width: 90%

Computed from the invented scale readings of {numref}`tbl-ft-scales`. The center of gravity lies between the wheels, close to the main wheels because they carry most of the mass.
:::

:::{table} Weighing of the finished example aircraft with battery and camera (invented readings).
:label: tbl-ft-scales

| Scale | Gross (kg) | Tare (kg) | Net (kg) | Station (m) | Moment (kg m) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nose wheel | 0.937 | 0.045 | 0.892 | 0.050 | 0.0446 |
| Left main wheel | 1.486 | 0.060 | 1.426 | 0.402 | 0.5733 |
| Right main wheel | 1.462 | 0.060 | 1.402 | 0.402 | 0.5636 |
| Sum | | | 3.720 | | 1.1815 |

:::

The main wheels were measured 2 mm behind the station of the drawing, which is 0.400 m on page 8.3. Use the measured stations, because the scales carry the aircraft where its wheels really are.

The center of gravity is

$$
x_\text{cg} = \frac{1.1815}{3.720} = 0.3176\ \text{m}
$$

The mean aerodynamic chord is 0.224 m long and starts at station 0.244 m, so as a fraction of the chord

$$
\bar x_\text{cg} = \frac{0.3176 - 0.244}{0.224} = 0.329
$$

and with the neutral point of page 5.3 at 0.463, the {term}`static margin` of the finished aircraft is $0.463 - 0.329 = 0.134$. It is inside the band of 0.10 to 0.20.

**Repeat, and look at the spread.** The three weighings gave 3.720 kg at 0.3176 m, 3.721 kg at 0.3179 m, and 3.719 kg at 0.3172 m. The stations agree within 0.7 mm. If yours differ by several millimeters, look for a scale that sticks, a wheel that is not on the middle of its scale, or an aircraft that was not level.

**Left and right.** The right scale reads 0.024 kg less than the left one. The main wheels are 0.19 m on each side of the centerline, so the center of gravity is off the centerline by

$$
y_\text{cg} = \frac{-0.024 \times 0.19}{3.720} \times 1000 = -1.2\ \text{mm}
$$

a small amount to the left. A larger offset needs aileron in every flight. Move the battery sideways, or add mass to the light wingtip.

**The other loading.** Weigh again without the payload, or subtract the payload and its moment. The aircraft has to be inside the static-margin band in both loadings.

:::{warning}
Balancing the aircraft on your fingertips under the wing does not replace the scales. It is a good check before a flight, with marks at the forward and aft limits, but it does not give a mass, and it is hard to read within a few millimeters.
:::

## The aircraft as built and the aircraft as designed

The performance of Chapter 9 belongs to an aircraft of 3.591 kg. The team now has one of 3.720 kg. If the flight were compared with the old prediction, the effect of 129 g of extra mass would be mixed with every error of the analysis. So compute the performance a second time, with the measured values.

:::{prf:definition} Aircraft as built
:label: def-as-built

The **{term}`aircraft as built <As-built aircraft>`** is the analysis model with the measured mass of the parts, the measured center of gravity, the measured geometry, and the air density of the test day. Everything else stays as it was in the prediction.
:::

{numref}`tbl-ft-built` compares the two. To find where the mass went, the team of the example weighed each part before assembly.

:::{table} Example aircraft as designed (page 8.6) and as built (invented weighing).
:label: tbl-ft-built

| Item | Designed | As built | Difference |
| --- | ---: | ---: | ---: |
| Wing panels (g) | 760 | 804 | +44 |
| Horizontal tail (g) | 50 | 64 | +14 |
| Vertical tail (g) | 40 | 50 | +10 |
| Tailcone of the fuselage (g) | 160 | 189 | +29 |
| Hardware and glue (g) | 100 | 115 | +15 |
| Wiring (g) | 60 | 77 | +17 |
| Mass ready for flight (kg) | 3.591 | 3.720 | +129 g |
| Center of gravity (m) | 0.3098 | 0.3176 | +7.8 mm |
| Center of gravity, fraction of the chord | 0.294 | 0.329 | |
| Static margin | 0.169 | 0.134 | |

:::

The mass grew by 3.6%, and the center of gravity moved aft by 7.8 mm. You can check that the two changes are consistent. The design had a moment of $3.591 \times 0.3098 = 1.1125$ kg m, so the added 0.129 kg sits at a mean station of

$$
\frac{1.1815 - 1.1125}{0.129} = 0.53\ \text{m}
$$

well behind the center of gravity. That agrees with the list: the tail and the tailcone grew, and grams at the tail move the center of gravity more than grams on the wing.

**When the parts do not add up.** Add the weighed parts and compare the sum with the scales. In the example the parts give 3.720 kg at 0.3170 m, only 0.6 mm from the scales. If your sum is short, something is missing from the list, often glue and tape. Give the missing mass to one item, and give that item the station that restores the measured center of gravity:

:::{math}
:label: eq-ft-unlisted
m_u = M - \sum m_i, \qquad x_u = \frac{M x_\text{cg} - \sum m_i x_i}{M - \sum m_i}
:::

Check that $x_u$ is somewhere on the aircraft. If it falls ahead of the propeller or behind the tail, one of the weighed parts or one of the stations is wrong.

**The air of the day.** The density follows from the pressure and the temperature at the field:

:::{math}
:label: eq-ft-rho
\rho = \frac{p}{R T}
:::

On the test day of the example, the barometer of the flight controller reads 98,500 Pa and a thermometer in the shade reads 24 °C, which is 297.15 K:

$$
\rho = \frac{98{,}500}{287.05 \times 297.15} = 1.155\ \text{kg/m}^3
$$

The density ratio is $\sigma = 1.155 / 1.225 = 0.943$. Do not use the temperature of the flight controller itself, because it sits in a closed fuselage and reads several degrees warmer than the air.

{numref}`tbl-ft-inputs` shows where these values go in the course code. Copy your input file, change the copy, and keep both. There is no entry for the measured center of gravity, because the code computes it from the list of parts.

:::{table} Where the measured values go in the input file of the course code.
:label: tbl-ft-inputs

| Measured | Entry of the input file |
| --- | --- |
| Area of the wing you built | `p.Sizing.WingArea_m2` |
| Mass of the wing, the tails, and the fuselage | `p.Mass.Wing_g`, `p.Mass.HTail_g`, `p.Mass.VTail_g`, `p.Mass.Fuselage_g` |
| Mass and station of every other item, with the missing mass in the row "Hardware and glue" | `p.Mass.Other` |
| Station of the payload | `p.Mass.Payload.Position_m` |
| Incidence of the wing and the tail, with an angle gauge on the chord line | `p.Aero.Wing.Incidence_deg`, `p.Aero.HTail.Incidence_deg` |
| Air density of the day | `p.Assumptions.rho_kg_m3` |
| Rolling friction, when you have measured it (page 11.3) | `p.Assumptions.mu_ground` |

:::

**Enter the wing area even if the wing came out exactly as drawn.** While this entry is `NaN`, the code sizes the wing for the weight. A heavier aircraft would get a larger wing and almost the same stall speed, and the result would belong to an aircraft that nobody built.

After the run, check that the code returns the wing area you built and the mass and the center of gravity of the scales. The code has no entry for the wind. Its results are for calm air, and page 11.3 treats the wind separately.

## The instruments

A wrong sensor still gives a smooth and believable curve. So each sensor is compared with something else before the flight. The procedures below follow the documentation of ArduPilot, the software of the flight controller.

**Airspeed.** The {term}`pitot probe` measures a pressure difference, and the zero of the sensor has to be set.

1. Cover the probe loosely before you power the aircraft, so that no wind enters it. The sensor takes its zero when the power comes on. Wait at least one minute for the electronics to warm up, and take the zero again with the preflight calibration of the ground station.
2. Remove the cover. The reading stays near zero in calm air.
3. Blow gently toward the probe from the front. The reading rises. If it falls or does not move, the two tubes are swapped, blocked, or loose.
4. Confirm that the probe is straight, ahead of the propeller wash, and tight.

This shows that the sensor works, but not that it reads the right speed. That check needs the flight, on page 11.2.

**Current and voltage.** Energy is measured with these two, so an error here goes directly into every power and energy. Compare the voltage in the log with a voltmeter on the battery. Then run the motor on the ground, with the aircraft held down, and compare the current with a clamp meter. Most current sensors are not accurate below about 3 A, so ArduPilot recommends about 10 A for this comparison.

In the example the meter reads 10.2 A and the log shows 9.6 A, which is 6% low. The scale of the sensor was 24.0 A per volt. It has to grow in the same proportion:

$$
24.0 \times \frac{10.2}{9.6} = 25.5\ \text{A/V}
$$

The voltmeter reads 16.12 V and the log 16.05 V. That difference is well below the 0.2 V at which ArduPilot suggests a new calibration, so the team leaves the voltage as it is.

:::{warning}
Take the propeller off for every check that does not need it. For the current check the propeller stays on: hold the aircraft down with a strap, keep everyone behind the propeller, and agree on who closes the throttle.
:::

**Compass.** Calibrate it at the field, away from cars, steel tables, and buried metal. Then point the aircraft along a known direction, for example the edge of the runway, and compare the heading. The flight controller reports the heading from true north. A phone may show magnetic north.

**GPS.** Wait for the position to settle. ArduPilot calls a horizontal dilution of precision (HDop) of 1.5 good and values above 2.0 not so good. A slow walk around the runway with the aircraft in your hands gives a track you can compare with a map.

**Accelerometer.** With the aircraft level and at rest, the vertical acceleration reads −9.81 m/s², which is a load factor of 1. Turn the aircraft on its side, and it reads zero.

**Control surfaces.** Two people do this check, one at the transmitter and one at the aircraft.

- Move each stick and say aloud what the surface does. With the stick to the right, the right aileron goes up. With the stick back, the elevator goes up. With right rudder, the trailing edge goes to the right.
- In a stabilized mode, tilt the aircraft by hand. The surfaces move against the tilt.
- Pull on every {term}`pushrod` at both ends. Nothing may come off. If the pushrod is held on the horn by a clevis, a small fork, look for its keeper, the ring that prevents the clevis from opening.
- Measure the deflection at five positions of the stick with an angle gauge, and write the servo pulse width beside each angle. This table converts the logged servo output into degrees. Without it, you cannot tell from the log where the elevator was.

## What the log must contain

The flight controller writes only the messages that are switched on. The parameter `LOG_BITMASK` is a sum of powers of two, one for each group of messages ({numref}`tbl-ft-bitmask`). Set it before the first flight, make a short log on the ground, and open it. If a message you need is missing, you find out now.

:::{table} Groups of messages selected by LOG_BITMASK in ArduPilot Plane that a performance flight needs. The value of the parameter is the sum of 2 to the power of each bit.
:label: tbl-ft-bitmask

| Bit | Group | Needed for |
| ---: | --- | --- |
| 0 | attitude, 25 Hz | turns, accident timeline |
| 2 | GPS | position, ground speed, lap times |
| 4 | control tuning | throttle, airspeed on the laps |
| 7 | inertial sensors | liftoff, load factor |
| 9 | battery monitor | power and energy |
| 10 | compass | heading |
| 13 | radio input and servo output | what the pilot commanded and what the servos received |
| 19 | raw inertial sensors | the peak at touchdown |

:::

Three more steps help:

- `LOG_DISARMED` starts the log before the aircraft is armed, so the preflight is on record.
- `LOG_FILE_DSRMROT` starts a new file after each disarming, so each flight has its own file.
- The current parameter file, saved with each log, shows later which settings were flown.

**The sample rate needed.** The {term}`sample rate` a signal needs depends on how long the event lasts. A lap takes two minutes, and ten samples per second are plenty. The touchdown is the shortest event. While the landing gear legs bend, the aircraft is a mass on two springs. With the leg stiffness $k$ = 4,572 N/m of page 8.3 and the measured mass, the natural frequency is

:::{math}
:label: eq-ft-omega
\omega = \sqrt{\frac{2k}{M}} = \sqrt{\frac{2 \times 4572}{3.720}} = 49.6\ \text{rad/s}
:::

or 7.9 Hz. The first push of the ground is half of a sine wave, and it lasts $\pi/\omega$, which is 63 ms. A log with 25 samples per second has one sample every 40 ms, so one or two samples fall inside the push. In the worst case the two samples nearest to the peak are each half an interval away from it, and the largest value in the log is lower than the peak by the share

:::{math}
:label: eq-ft-missed
1 - \cos\left(\frac{\omega\,\Delta t}{2}\right)
:::

At 25 Hz the angle $\omega \Delta t / 2$ is 56.8°, and

$$
1 - \cos 56.8^\circ = 0.45
$$

The log can miss 45% of the added load. {numref}`fig-ft-sampling` and {numref}`tbl-ft-rates` show the same for other rates.

:::{figure} figures/p111-sampling.svg
:label: fig-ft-sampling
:alt: Line chart. Horizontal axis, sample rate in hertz, logarithmic, from 8 to 520. Vertical axis, the largest share of the peak that can be missed, in percent, from 0 to 108. The curve is flat at 100 percent up to about 16 hertz and then falls steeply. Four marked points: 100 percent at 10 hertz, 45 percent at 25 hertz, 12 percent at 50 hertz, and 0.2 percent at 400 hertz.
:width: 85%

Computed from [](#eq-ft-missed) for the gear of the example aircraft. Below about 16 samples per second the whole push can fall between two samples.
:::

:::{table} Sample rate and the touchdown of the example aircraft, which lasts 63 ms.
:label: tbl-ft-rates

| Rate (Hz) | Interval (ms) | Samples during the push | Peak missed, at most (%) |
| ---: | ---: | ---: | ---: |
| 10 | 100 | 0.6 | 100 |
| 25 | 40 | 1.6 | 45 |
| 50 | 20 | 3.2 | 12 |
| 400 | 2.5 | 25 | 0.2 |

:::

So the group of raw inertial sensors is switched on for the landings, although it makes the file much larger. This group writes every sample of the sensor. In a real log that is about 400 per second or more, depending on the sensor.

## Go or no-go

On the field there is pressure to fly: people have come, the battery is charged, and the wind "will probably drop." If the limits were written in the workshop, the decision is already made.

:::{prf:definition} Go/no-go limit
:label: def-go-no-go

A **{term}`go/no-go limit`** is a value of a measured condition, written down before the test day. Outside it the flight does not start, or it ends.
:::

{numref}`tbl-ft-limits` lists the limits of the example, each with the calculation behind it.

:::{table} Go/no-go limits of the example aircraft. The first five are checked before the takeoff, and the last two end the flight.
:label: tbl-ft-limits

| Condition | Limit | Where it comes from |
| --- | --- | --- |
| Center of gravity | station 0.3029 to 0.3253 m | static margin between 0.20 and 0.10, page 5.3 |
| Crosswind | 4.7 m/s | 0.3 of the approach speed, page 5.5 |
| Clear ground ahead | 149 m | ground roll and stop, below |
| Battery | full, and all cells within 0.03 V | the climb and the reserve assume a full pack |
| Radio link and failsafe | tested on this day | loss of the link closes the throttle or returns the aircraft |
| Flight time | 10.6 min | half of the usable energy, below |
| Any unexplained noise, vibration, or motion | land | the cause is not known |

:::

**Crosswind.** Page 5.5 sized the rudder for a crosswind of 0.3 of the approach speed. The aircraft as built approaches at 15.6 m/s, so the limit is $0.3 \times 15.6 = 4.7$ m/s across the runway.

**Clear ground.** Suppose the motor stops at the moment of liftoff. The aircraft has used 30.3 m of runway to reach 14.4 m/s, and it then rolls to a stop with the throttle closed. The equation of motion of page 9.2, with no thrust, gives 119 m for that. The clear length has to be at least $30.3 + 119 = 149$ m. If the field is shorter, the crew has to know what lies beyond its end.

**Flight time.** For a first flight the team plans to land with half of the usable 37.1 Wh. The turns need the highest power of the laps, 105 W, and if this power is counted for the whole flight,

$$
t = \frac{60 \times 18.6}{105} = 10.6\ \text{min}
$$

Set this as a timer on the transmitter. Use the {term}`state of charge` on the screen only as a second check, because it comes from a capacity that somebody typed.

**The law and the site.** In the United States, for a flight under Part 107, 14 CFR 107.49 requires the remote pilot to assess the weather, the airspace, and the people and property on the ground before the flight. The pilot also checks the control link, the power, and everything attached to the aircraft, and informs all participants about the conditions, the emergency procedures, and their own duties. The rules of your field also apply.

## Who says what

In a flight test few people speak, and they always use the same words. {numref}`tbl-ft-roles` shows one way to divide the work.

:::{table} Roles of a flight test crew and the words each one says.
:label: tbl-ft-roles

| Role | Task | Says |
| --- | --- | --- |
| Pilot | flies and decides; may refuse or stop any point | "Ready," "Abort," "Landing" |
| Test conductor | reads the test card, one point at a time | "Point 2, three laps, reading 16" |
| Station operator | watches the {term}`ground control station` | "Airspeed alive," "Battery half," "Link lost" |
| Observer | watches the aircraft, the sky, and the people | "Traffic," "People on the runway" |
| Recorder | writes times, wind, and remarks; films every flight | "Start," "Mark" |

:::

Two rules cover most situations. Anyone may call "Abort," and nobody discusses it until the aircraft is on the ground. Only the test conductor talks to the pilot during a point.

Rehearse the call "Airspeed alive." If the airspeed reading does not rise in the first second of the ground roll, the pilot closes the throttle. An aircraft in the air without an airspeed reading is much harder to handle than one that stops on the runway.

{numref}`tbl-ft-card` is the card for the flight analyzed on the next page. FAA (2023) gives a similar list for the content of a card: date, place, crew, takeoff weight and center of gravity, planned duration, objective, procedure, emergency plan, and the results.

:::{table} Test card of the flight analyzed in this chapter (invented).
:label: tbl-ft-card

| Item | Entry |
| --- | --- |
| Objective | ground roll, climb to 100 m, energy of three laps, landing |
| Aircraft | 3.720 kg, center of gravity at 0.3176 m, camera installed, battery full |
| Before the start | wind at 2 m height; temperature; pressure; length of the grass; video recording |
| Point 1, takeoff | nose wheel on the start line, full throttle, no flight mode change until 30 m height |
| Point 2, climb | full throttle to 100 m, wings level |
| Point 3, laps | three laps over the start line, airspeed reading 16 m/s, height 100 m |
| Point 4, landing | normal approach, touchdown on the start line, throttle closed, straight roll to a stop |
| Limits | every line of the go/no-go table; bank angle at most 45° |
| If the motor stops | land straight ahead below 30 m; above it, turn toward the field |
| Results | times of the points, wind at takeoff and at landing, remarks of the pilot before anyone opens the log |

:::

**The recorder starts the clock.** Point the camera at the aircraft and run the motor for a second before the first flight. The sound is in the video, and the current is in the log. This moment puts both on the same time scale, which [page 11.4](accidents-and-design-review.md) uses.

**Checklists.** A checklist is read aloud and answered, never recited from memory. Keep four short ones:

- **In the workshop:** parts and tools packed, batteries charged and labeled, parameter file saved, input file as built, test cards printed.
- **After assembly:** joints and screws, pushrods pulled at both ends with keepers in place, center of gravity, propeller tight, hatches closed. After any repair or change to a control, a second person repeats this check.
- **Before each takeoff:** probe cover off, control directions, flight mode, failsafe, battery voltage, wind, runway clear, video running, log recording.
- **After each landing:** disarm, battery out, remarks of the pilot on paper, log copied and named, charge returned to the battery noted, aircraft inspected.

:::{admonition} Your RFP
:class: rfp

Assignment A10 asks for a prediction file with a tolerance for every value, and Assignment A11 compares it with your flights.

- Which limits of the RFP can a flight check, which need a scale, a tape measure, or a stopwatch, and which will nobody have measured before the last flight?
- For each prediction, which input are you least sure about, and what does the result do when that input moves to the end of its plausible range?
- How much heavier is your finished aircraft than your mass table, and where did the mass go? Is the center of gravity inside your limits in both loadings?
- Which message of the log answers each question of Assignment A11, and at which rate is it recorded?
- What are your go/no-go limits, and which calculation gives each of them?
- Who on your team may stop a flight, and with which word?
:::

:::{important} Summary
- Work from the requirement to the quantity, the sensor, the test point, and the card. Fly the points in an order in which each flight needs only what the earlier ones have shown.
- State a tolerance with a reason for each prediction. For the ground roll of the example, the worst plausible inputs give 29.7 m instead of 24.9 m, so the tolerance is 20%.
- The finished example aircraft has a mass of 3.720 kg and a center of gravity at 0.3176 m: 129 g more than designed, and 7.8 mm farther aft. Its static margin fell from 0.169 to 0.134.
- Put the measured masses, the center of gravity, and the air density in a copy of the input file. This is the aircraft as built.
- Compare every sensor with an independent instrument, make a short log on the ground, and open it before the first flight.
- Go/no-go limits, calls, and checklists are written in the workshop and followed on the field.
:::

:::{exercise} For discussion
:label: ex-before-the-flight

1. Your center of gravity is inside the band, but only when the battery is pushed fully forward against its stop. What do you write on the test card, and what do you check before every takeoff?
2. The three weighings of another team give 2.31, 2.31, and 2.38 kg. Which steps of the procedure would you repeat first?
3. A team has only one scale. How could they still find the mass and the center of gravity, and which error would they have to watch for?
4. Choose one requirement of your aircraft and write its test point. Which condition, if it is not written down, would make the result useless a week later?
5. A sensor that reads 6% low in current was found on the ground. If nobody had checked, which results of the flight would have been wrong, and would the error have made the aircraft look better or worse?
6. The wind at the field is 4.5 m/s across the runway, with gusts. The limit is 4.7 m/s. What do you decide, and who decides it?
:::

## References

- ArduPilot. *Plane documentation*: "Using an Airspeed Sensor," "Calibrating an Airspeed Sensor," "Power Monitor/Module Configuration in Mission Planner," "Compass Calibration," "Downloading and Analyzing Data Logs in Mission Planner," and "Complete Parameter List." https://ardupilot.org/plane/
- FAA (2016). *Weight and Balance Handbook*, FAA-H-8083-1B. Federal Aviation Administration. Chapter 3.
- FAA (2023). *Amateur-Built Aircraft and Ultralight Flight Testing Handbook*, Advisory Circular AC 90-89C. Federal Aviation Administration. Section 2.1, test card, and Chapters 5 and 6.
- 14 CFR 107.49, "Preflight familiarization, inspection, and actions for aircraft operation." Code of Federal Regulations.

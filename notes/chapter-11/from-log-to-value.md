---
title: "11.2 From the log to a measured value"
short_title: 11.2 From log to value
---

The aircraft has landed, and the flight controller holds a file with a few hundred thousand lines. None of these lines gives the ground roll. We have to decide which signals show the liftoff, integrate a speed, remove a delay, and correct a sensor. Two people who make these decisions differently get different ground rolls from the same file, so each decision has to be written down with the value.

On this page we go through one flight of the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) from the takeoff to the landing. **The flight is invented.** We simulated it with the performance model of Chapter 9, gave the simulated aircraft the mass of page 11.1, more drag, longer grass, and wind, and added noise, delay, and vibration to the sensors. The values on this page were then found in that log with the steps described here. At the end we compare them with the values we had put in, which nobody can do for a real flight.

:::{note} Key takeaways
- Plot the whole flight first: height, airspeed, and electrical power against time. Divide it into phases before you compute anything.
- Find each event with a written criterion, and check it with a second signal. For the example, liftoff from the vibration gives a ground roll of 18.3 m, and liftoff from the barometer gives 40.2 m.
- Energy is the integral of voltage times current. Distance is the integral of ground speed.
- GPS measures speed over the ground. Flying in all directions separates the wind from the true airspeed and gives the correction of the airspeed sensor.
- A filter makes a curve easier to read and a peak smaller. Measure peaks in the fastest unfiltered signal you have.
:::

## Open the log

The log of an ArduPilot flight controller is a file with the ending `.bin`. Mission Planner and MAVExplorer open it and plot it, and Mission Planner can export it as a MATLAB file. The library pymavlink reads it from a script. Keep the original file unchanged, and work on a copy.

A log is a set of tables called messages. Each message has a name, columns with fixed names, and its own {term}`sample rate`. {numref}`tbl-ft-messages` lists those that a performance flight needs.

:::{table} Messages of an ArduPilot log used in this chapter, with the sample rates of the invented logs. The rates of your log depend on your settings. With those of page 11.1, a real log writes XKF1, ATT, CTUN, RCIN, RCOU, and RSSI 25 times per second.
:label: tbl-ft-messages

| Message | Columns and units | Rate (Hz) | Used for |
| --- | --- | ---: | --- |
| XKF1 | VN, VE, VD velocity (m/s); PN, PE, PD position (m) north, east, and down | 10 | ground speed, height, distance |
| GPS | Spd ground speed (m/s); GCrs direction of motion (deg); Alt (m); HDop; NSats | 5 | wind, laps, check of the position |
| ARSP | Airspeed (m/s); DiffPress (Pa) | 10 | airspeed |
| BARO | Alt (m); Press (Pa) | 10 | height, air pressure |
| BAT | Volt (V); Curr (A); CurrTot (mAh); EnrgTot (Wh) | 10 | power, energy |
| POWR | Vcc, VServo (V) | 10 | voltage of the flight controller and of the servo rail |
| ATT | DesRoll, Roll, DesPitch, Pitch, Yaw (deg) | 10 | turns, attitude |
| CTUN | ThO throttle (%) | 10 | throttle in level flight |
| IMU | AccX, AccY, AccZ (m/s²) | 50 | liftoff |
| ACC | AccX, AccY, AccZ (m/s²), before filtering | 400 | touchdown |
| RCIN, RCOU | pulse width of each channel (µs) | 10 | what the pilot commanded, what the servos received |
| RSSI | RXRSSI, RXLQ (%) | 10 | strength and quality of the radio link |
| MODE, ERR, EV, MSG | text and codes | at each event | flight mode, failures, warnings |

:::

The message XKF1 comes from an estimator that the flight controller runs. The estimator combines the GPS with the accelerometers, the gyroscopes, the compass, and the barometer. Its output is smoother than the GPS and has the GPS delay removed, so it is the best source for the ground speed. The estimator counts down as positive, so the climb rate is −VD and the height is −PD.

**Two sources of height.** With the default settings the estimator takes its height from the barometer (parameter `EK3_SRC1_POSZ`), so −PD carries the errors of the barometer. The altitude of the GPS, GPS.Alt, is the independent second source. It is coarser, so use it to check the height of the climb and of the laps, and not to find the liftoff. Assignment A11 asks for the same: distance from the GPS, and altitude from the flight controller, checked against the GPS. The ground speed of the estimator, which we integrate below, comes from the GPS velocity.

**Time.** Every row carries TimeUS, the time in microseconds since power up. Divide it by 1,000,000 to get seconds. Two rows of different messages with the same row number do not belong to the same moment, because the messages have different rates. To combine two signals, interpolate one of them at the times of the other. In MATLAB, `interp1` does this.

**Units.** Check them for every column before the first calculation. Pulse widths are in microseconds, the charge is in milliampere-hours, and throttle is in percent.

## Look at the whole flight first

{numref}`fig-ft-overview` is the first plot to make, and Assignment A11 asks for it. In one look you see how many laps were flown, whether a sensor dropped out, and where each phase begins.

:::{figure} figures/p112-overview.svg
:label: fig-ft-overview
:alt: Three charts, one above the other, sharing a horizontal axis of log time from 100 to 760 seconds. Vertical dotted lines divide the flight into climb, joining, lap 1, lap 2, lap 3, descent, and landing. Top: height, 0 until 121 seconds, rising to about 100 meters at 138 seconds, level until 596 seconds, then descending to 0 at 714 seconds. Middle: true airspeed, solid, rises to 19 meters per second in the climb and then stays near 15.6; ground speed, dashed, alternates between about 11.5 and 19.7 meters per second on every lap. Bottom: electrical power, about 7 watts at rest, a peak of 628 watts at takeoff, about 95 watts on the laps, 35 to 60 watts in the descent.
:width: 85%

Computed from the invented log, with the airspeed averaged over 1 s. The airspeed is steady on the laps, but the ground speed changes with the direction of flight, which is the first sign of the wind.
:::

Now write down where each phase begins, with a criterion that a computer could apply. {numref}`tbl-ft-phases` is the list for the example.

:::{table} Phases of the example flight and the criterion for the start of each.
:label: tbl-ft-phases

| Event | Log time (s) | Criterion |
| --- | ---: | --- |
| Roll starts | 118.5 | last sample with a ground speed below 0.5 m/s |
| Liftoff | 121.3 | vibration of the wheels ends, see below |
| End of the climb | 137.7 | height first reaches 100 m |
| Lap 1 starts | 235.6 | start line crossed on the way west |
| Lap 2 starts | 355.9 | the same |
| Lap 3 starts | 476.0 | the same |
| Lap 3 ends | 596.3 | the same |
| Touchdown | 714.3 | start of the first large peak of vertical acceleration |
| Stop | 724.4 | ground speed below 0.3 m/s |

:::

## Liftoff and the ground roll

The ground roll is the distance from the start line to the point where the wheels leave the ground. The distance follows from the ground speed:

:::{math}
:label: eq-ft-roll
s = \int_{t_0}^{t_\text{LO}} V_g\, dt \approx \sum \frac{V_{g,i} + V_{g,i-1}}{2}\,(t_i - t_{i-1})
:::

where $V_g$ is the ground speed, $\sqrt{V_\text{north}^2 + V_\text{east}^2}$. What needs judgment is the liftoff time $t_\text{LO}$. At liftoff the aircraft moves at 12.3 m/s over the ground, so an error of 0.1 s is already 1.23 m.

{numref}`fig-ft-liftoff` shows four signals during the takeoff.

:::{figure} figures/p112-liftoff.svg
:label: fig-ft-liftoff
:alt: Four charts, one above the other, against log time from 117 to 124 seconds, with vertical dotted lines at the start of the roll, 118.5 seconds, at liftoff, 121.3 seconds, and where the barometer first shows 1 meter, 122.8 seconds. Ground speed rises smoothly from 0 to 16 meters per second. Minus AccZ stays at 9.8 at rest, shakes more and more during the roll, and calms after liftoff. Vibration, the standard deviation of that signal, climbs to about 3.1 at 120.9 seconds and falls through a dash-dot line at 2.06, marked halfway, at liftoff. Height from the barometer: about 0 at rest, sinks to about minus 0.5 meters during the roll, and rises through 1 meter at the third dotted line.
:width: 85%

Computed from the invented log. The ground speed does not show the liftoff at all, the vibration shows it best, and the height shows it late.
:::

- **Vertical acceleration.** Wheels on grass shake the aircraft. In the air the shaking drops to what the propeller causes. We compute the standard deviation of AccZ in a window of 0.4 s. It reaches 3.08 m/s² late in the roll and settles at 1.04 m/s² in the climb. Liftoff is the moment, after the highest value, at which the standard deviation falls below the level halfway between the two, 2.06 m/s², and stays below.
- **Climb rate.** The first time −VD stays above 0.5 m/s is 121.90 s. This criterion is reliable but late, because the aircraft needs time to build up a climb rate.
- **Barometer.** The height passes 1 m at 122.81 s. This is the latest of all. The pressure inside the fuselage changes with speed, and during the roll the height reads 0.5 m too low. The height of the estimator follows the barometer and shows this error too.

{numref}`tbl-ft-criteria` shows what each choice does to the ground roll.

:::{table} Ground roll of the same takeoff with four ways to find the liftoff or the speed.
:label: tbl-ft-criteria

| Liftoff from | Ground speed from | Ground roll (m) | Against the first row (%) |
| --- | --- | ---: | ---: |
| Vibration, 121.31 s | estimator | 18.3 | |
| Climb rate, 121.90 s | estimator | 26.2 | +43 |
| Barometer at 1 m, 122.81 s | estimator | 40.2 | +120 |
| Vibration, 121.31 s | GPS, with its delay | 15.8 | −14 |

:::

The last row has the right liftoff and the wrong speed. A GPS velocity is already 0.22 s old when it enters the log of the example. At liftoff the aircraft covers $12.3 \times 0.22 = 2.7$ m in that time, and this is about what is missing.

**The sum by hand.** {numref}`tbl-ft-trapezoid` shows the integral with a step of 0.6 s, so that you can check a script against it.

:::{table} Ground roll with the trapezoidal rule, in steps of 0.6 s, from the start of the roll.
:label: tbl-ft-trapezoid

| Time (s) | Ground speed (m/s) | Step (m) | Distance (m) |
| ---: | ---: | ---: | ---: |
| 0.00 | 0.45 | | |
| 0.60 | 3.00 | 1.04 | 1.04 |
| 1.20 | 5.78 | 2.63 | 3.67 |
| 1.80 | 8.32 | 4.23 | 7.90 |
| 2.40 | 10.73 | 5.71 | 13.61 |
| 2.81 | 12.26 | 4.71 | 18.32 |

:::

The coarse sum gives 18.3 m, and the sum over all samples gives the same. In MATLAB, `trapz` does the same with the vectors of time and speed.

Use the video as the independent check. Place the camera at the side of the runway with markers at known distances, and read the frame in which the wheels leave the grass.

## The climb

We measure the height from the start of the roll. Average the height over the seconds before the takeoff and subtract it. The altitude of the GPS is measured from sea level, and the barometer drifts with the weather, so neither starts at zero by itself.

The aircraft reaches 100 m at 137.74 s, so the time from liftoff is $137.74 - 121.31 = 16.4$ s, and the average rate of climb is

$$
\frac{100}{16.4} = 6.10\ \text{m/s}
$$

A straight line fitted to the height between 20 and 80 m has a slope of 6.74 m/s. Both are correct. The average includes the seconds in which the aircraft was still gaining speed after liftoff. The slope is the steady climb, which is the one to compare with the rate of climb of page 9.2. State which one you report.

## Laps, distance, and speed

A lap needs a line on the ground. We use the start line and record each time the position crosses it in the same direction ({numref}`fig-ft-track`).

:::{figure} figures/p112-track.svg
:label: fig-ft-track
:alt: Ground track of the three laps seen from above, a long oval with two straight lines and two half circles. The direction of flight is west on the lower line and east on the upper line, clockwise. A vertical bar in the middle of the lower line marks the start line. An arrow above the track shows the wind blowing toward the east and slightly north. A label says two lines of 750 meters and two half turns of 40 meters radius.
:width: 85%

Computed from the invented log. A lap starts and ends where the aircraft crosses the start line on the way west.
:::

The position comes in 10 samples per second, and the aircraft moves more than a meter between two of them. Interpolate between the last sample before the line and the first one after it.

:::{table} The three laps of the example flight. The reading is the average of the airspeed column, before any correction.
:label: tbl-ft-laps

| Lap | Time (s) | Distance (m) | Ground speed (m/s) | Airspeed reading (m/s) | Height (m) | Power (W) | Energy (Wh) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 120.3 | 1,752 | 14.56 | 15.99 | 99.2 | 98.2 | 3.28 |
| 2 | 120.1 | 1,750 | 14.57 | 16.18 | 99.5 | 95.1 | 3.17 |
| 3 | 120.3 | 1,752 | 14.56 | 16.03 | 100.5 | 97.5 | 3.26 |
| Together | 360.7 | 5,254 | 14.57 | 16.07 | 99.7 | 96.9 | 9.71 |

:::

The distance is the integral of the ground speed, as in the ground roll. Compare it with the length of the course: two lines of 750 m and two half circles of 40 m radius are 1,751 m. An aircraft that flies wide turns covers more, and that extra distance costs energy.

The height in the table is the height of the estimator. As a check, subtract from GPS.Alt its mean value before the takeoff. Over the three laps this gives 99.1 m, against 99.7 m in the table, so the two sources agree. Single samples of the GPS altitude differ from the estimator by up to 3 m, which is why we take only the mean from it.

The three laps agree within about 3% in energy, which shows how well the measurement repeats. If one lap needed 20% more than the others, you would look for a gust, a wide turn, or a climb before you use the average.

## Power and energy

The electrical power at the battery is voltage times current, sample by sample, and the energy is its integral:

:::{math}
:label: eq-ft-energy
P = V_b I_b, \qquad E = \frac{1}{3600} \int P\, dt
:::

with $P$ in watts, $t$ in seconds, and $E$ in watt-hours. The three laps took 9.71 Wh in 360.7 s, which is a mean power of

$$
\frac{3600 \times 9.71}{360.7} = 96.9\ \text{W}
$$

This power includes the avionics. Before the takeoff, with the motor stopped, the log shows 7.2 W. On the straight lines alone the mean is 95.6 W. The turns take more, because the load factor raises the {term}`induced drag`.

**The highest power** is 628 W at 120.6 s, at 15.64 V and 40.2 A, near the end of the ground roll. Look at the neighbors of the highest sample. A peak that is one sample wide is noise in most cases.

**The charge is not the energy.** The three laps took 0.614 Ah. Multiplied by the nominal 14.8 V of the battery this gives

$$
0.614 \times 14.8 = 9.09\ \text{Wh}
$$

which is 6% too low, because the battery was nearly full and its mean voltage was 15.81 V. The {term}`state of charge` on the screen is worse, because it also depends on the capacity that was typed in the settings.

**An independent check.** Integrate the current over the whole flight and compare it with the charge the charger puts back. The log shows 1,095 mAh, and the charger returned 1,100 mAh, a difference of 0.5%. A difference of 5% or more means that the current sensor needs another calibration.

(ft-wind)=
## The wind and the true airspeed

The airspeed sensor has not been checked in flight yet, and we do not know the wind at 100 m. Both follow from the GPS, because the velocity over the ground is the velocity through the air plus the wind:

$$
\vec V_g = \vec V + \vec w
$$

[Page 9.4](../chapter-9/validation.md#airspeed) used two opposite legs. The laps contain such legs. The mean ground speed on the lines toward the west is 11.53 m/s and toward the east 19.65 m/s, so

$$
V = \frac{11.53 + 19.65}{2} = 15.59\ \text{m/s}, \qquad w = \frac{19.65 - 11.53}{2} = 4.06\ \text{m/s}
$$

This finds only the part of the wind along the legs. With the turns we can find both components.

**The circle.** Suppose the aircraft holds a constant airspeed and turns through all directions. The vector $\vec V$ keeps its length and changes its direction, so its tip draws a circle. Adding the wind moves the whole circle. If we plot the east component of the GPS velocity against the north component, the points lie on a circle whose radius is the true airspeed and whose center is the wind ({numref}`fig-ft-circle`).

:::{figure} figures/p112-circle.svg
:label: fig-ft-circle
:alt: Chart of the GPS velocity of the three laps, velocity to the east on the horizontal axis and to the north on the vertical axis, in meters per second. The points lie on a circle of radius 15.61 centered a little to the right of the origin. An arrow from the origin to the center of the circle is labeled wind, 4.15 meters per second. A thin arrow from the center to the circle is labeled true airspeed, 15.61 meters per second. Two dense groups of points, at 11.5 to the west and 19.7 to the east, are the straight lines.
:width: 75%

Computed from the 1,803 GPS samples of the three laps. The center of the circle is the wind, and its radius is the true airspeed.
:::

To find the circle, write its equation and expand it:

$$
(V_\text{east} - w_\text{east})^2 + (V_\text{north} - w_\text{north})^2 = V^2
$$

:::{math}
:label: eq-ft-circle
\begin{aligned}
V_\text{east}^2 + V_\text{north}^2 &= 2\, w_\text{east} V_\text{east} + 2\, w_\text{north} V_\text{north} + c \\
c &= V^2 - w_\text{east}^2 - w_\text{north}^2
\end{aligned}
:::

Each GPS sample gives one such equation, with $V_\text{east} = V_g \sin\chi$ and $V_\text{north} = V_g \cos\chi$ from the ground speed and the direction of motion $\chi$. The unknowns $w_\text{east}$, $w_\text{north}$, and $c$ appear linearly, so this is a least-squares problem with three unknowns, which MATLAB solves with the backslash operator. The example gives $w_\text{east}$ = 4.06 m/s, $w_\text{north}$ = 0.87 m/s, and $c$ = 226.5 m²/s². From these,

$$
w = \sqrt{4.06^2 + 0.87^2} = 4.15\ \text{m/s}
$$

$$
V = \sqrt{226.5 + 4.06^2 + 0.87^2} = 15.61\ \text{m/s}
$$

The wind blows toward 78°, so it comes from 258°. No sample is farther than 0.5 m/s from the circle. If your points form a cloud and not a ring, the airspeed or the wind was not constant, and the result cannot be used.

:::{warning}
Averaging the ground speed over complete turns, or over three headings 120° apart, does not cancel the wind completely. The mean is higher than the true airspeed by about $w^2/(4V)$. For the example that is

$$
\frac{4.15^2}{4 \times 15.61} = 0.28\ \text{m/s}
$$

This is small in light wind, but it always has the same sign. The three-heading check of AC 90-89C (FAA, 2023, Section 5.8) uses such an average, so its result reads high by the same amount.
:::

**Wind and height.** At 2 m above the runway the hand-held anemometer read 2.4 m/s from 258°. At 100 m we find 4.15 m/s. Wind grows with height, because the ground slows the air near it. Use the wind at the runway for the takeoff and the landing, and the wind at the height of the laps for the laps.

## The correction of the airspeed sensor

The sensor computes its reading with the sea-level density, so a perfect sensor would show the {term}`equivalent airspeed` (page 9.4). With the density of the day, 1.155 kg/m³, the equivalent airspeed on the laps is

$$
V_E = 15.61 \sqrt{1.155 / 1.225} = 15.16\ \text{m/s}
$$

The mean reading was 16.07 m/s. The factor between them is

$$
k_V = \frac{16.07}{15.16} = 1.060
$$

so the sensor reads 6% high. The cause can be the position of the probe or the scale of the sensor. From now on every reading $V_i$ of this flight is converted with

:::{math}
:label: eq-ft-tas
V = \frac{V_i}{k_V \sqrt{\sigma}}
:::

where $\sqrt{\sigma} = \sqrt{0.943} = 0.971$. At liftoff the reading was 15.00 m/s:

$$
V_\text{LO} = \frac{15.00}{1.060 \times 0.971} = 14.6\ \text{m/s}
$$

The ground speed gives a second value. The headwind at the runway was 2.3 m/s, so the airspeed was $12.3 + 2.3 = 14.6$ m/s. The two agree.

**For the next flight,** correct the sensor in the flight controller. ArduPilot computes the airspeed from the square root of a ratio times the pressure difference, so the new ratio is the old one divided by $k_V^2$. With the old ratio of 2.0,

$$
\frac{2.0}{1.060^2} = 1.78
$$

which is within the usual range of 1.5 to 3.0. ArduPilot can also find the ratio by itself while the aircraft circles (`ARSPD_AUTOCAL`). Its manual procedure compares the average reading with the average ground speed in turns and takes the two as equal. That ignores the density. At a field with $\sqrt\sigma$ = 0.971 this alone puts 3% into the calibration, so state which method you used.

## The landing

**Landing speed.** At touchdown the reading was 14.93 m/s. The same conversion gives

$$
V_\text{TD} = \frac{14.93}{1.060 \times 0.971} = 14.5\ \text{m/s}
$$

and the ground speed gives $12.1 + 2.3 = 14.4$ m/s. The stall speed of the aircraft as built, in the air of the day, is 12.0 m/s, so the aircraft touched down at $14.5 / 12.0 = 1.21$ times its stall speed.

**Load factor.** In level flight the accelerometer reads −9.81 m/s² on its vertical axis. The {term}`load factor` along that axis is

:::{math}
:label: eq-ft-n
n = \frac{-a_z}{g}
:::

Test it where you know the answer. On the straight lines of the example the mean is 1.00. Over the middle part of each turn it is 1.15. The mean bank angle there is 30.4°, and page 9.2 gives $1/\cos 30.4^\circ = 1.16$.

At touchdown the raw signal, 400 samples per second, reaches −33.55 m/s², which is

$$
n = \frac{33.55}{9.81} = 3.42
$$

The design value of page 8.3 is 4.09, so the gear was loaded less than it was sized for. The sink rate just before the touchdown was 0.61 m/s, close to the design sink rate of 0.6 m/s on page 8.3, so this was not a soft landing. With the frequency of 49.6 rad/s from page 11.1, the formula of page 8.3 gives

$$
n_L = 1 + \frac{0.61 \times 49.6}{9.81} = 4.08
$$

It is higher than the measured value. The formula leaves out the damping of the legs and the tires, and a sink rate taken from a few samples before the touchdown is not exact either.

:::{note} Where the accelerometer sits
The flight controller measures the acceleration at its own position. If the aircraft pitches quickly, a point ahead of or behind the center of gravity has an extra acceleration of the pitch acceleration times that distance. State the distance. For a flight controller close to the center of gravity you can neglect it.
:::

## Filtering and what it does to a peak

{numref}`fig-ft-touchdown` shows the same touchdown in three ways.

:::{figure} figures/p112-touchdown.svg
:label: fig-ft-touchdown
:alt: Line chart of load factor from 0 to 4.2 against time from touchdown, from minus 0.1 to 0.4 seconds. The solid raw signal at 400 samples per second stays near 1, rises to 3.42 about 0.03 seconds after touchdown, falls below 1 at 0.07 seconds, and then oscillates. A dashed line with square markers, 25 samples per second, reaches 2.94 at its highest marker, on the rising side of the peak. A dotted line, the average over 0.2 seconds, never exceeds 1.48.
:width: 85%

Computed from the invented log. The slower log misses the top of the peak, and the moving average removes it. The average at each time uses the 0.1 s before it and the 0.1 s after it, so it rises before the touchdown.
:::

:::{table} Highest load factor at the same touchdown, by signal.
:label: tbl-ft-peak

| Signal | Highest load factor |
| --- | ---: |
| Raw samples, 400 Hz | 3.42 |
| IMU message, 50 Hz | 3.20 |
| Every second IMU sample, 25 Hz | 2.94 |
| Average over 0.2 s of the raw samples | 1.48 |
| Interpolated to the 10 Hz times of the other signals | 1.43 |

:::

The mistake of the last row is often made without noticing. You put all signals on one time grid of 10 Hz to make plotting easier, and the hard landing disappears from the data.

A filter averages neighboring samples. If the window is much shorter than the event, the event survives. If it is longer, the event is spread out and its peak drops. So follow these rules:

- To read a trend, smooth. The airspeed in {numref}`fig-ft-overview` is averaged over 1 s, and its caption says so.
- To measure an integral, do not smooth. The noise averages out in the sum.
- To measure a peak, use the raw signal, and look at the shape. A touchdown rises and falls over several samples.
- The flight controller filters too. The parameter `INS_ACCEL_FILTER` sets the cutoff frequency for the normal messages, and the raw group is recorded before that filter.

## Checking the steps against the values put in

We know what we put into this invented flight, so we can check our results ({numref}`tbl-ft-truth`).

:::{table} Values given to the simulated flight and values found in its log.
:label: tbl-ft-truth

| Quantity | Put in | Found |
| --- | ---: | ---: |
| Log time of the liftoff (s) | 121.4 | 121.3 |
| Ground roll (m) | 19.6 | 18.3 |
| True airspeed at liftoff (m/s) | 15.0 | 14.6 |
| True airspeed on the laps (m/s) | 15.62 | 15.61 |
| Wind at the height of the laps (m/s) | 4.15 | 4.15 |
| Reading over equivalent airspeed | 1.055 | 1.060 |
| Sink rate at touchdown (m/s) | 0.55 | 0.61 |
| Rolling friction coefficient (page 11.3) | 0.115 | 0.118 |

:::

Everything measured over minutes is found within 1%. Everything that depends on one short event is off by more. The sink rate is 11% high, which alone moves the formula for the load factor from 3.78 to 4.08. The liftoff was found 0.1 s early, and the ground roll came out 1.3 m short. So we should not explain a difference of one meter in the ground roll on the next page, and we should fly more than one takeoff.

For a real flight this table does not exist. We replace it with a second way to get the same value: the airspeed at liftoff from the sensor and from the GPS, the charge from the log and from the charger, the liftoff from the vibration and from the video.

## Common mistakes

{numref}`tbl-ft-mistakes` lists the mistakes that student teams make most easily, with their size in this flight.

:::{table} Common mistakes in reading a log, and what each one does to the example.
:label: tbl-ft-mistakes

| Mistake | Effect in the example |
| --- | --- |
| Liftoff taken from the barometer height | ground roll +120% |
| GPS speed used without its delay | ground roll −14% |
| Ground speed reported as the airspeed at liftoff | 12.3 for 14.6 m/s, −16% |
| Airspeed reading used as the true airspeed | +3% on the laps |
| Energy from the charge and the nominal voltage | −6% |
| Highest load factor from a 25 Hz log | −14% |
| Highest load factor from a smoothed signal | 1.48 for 3.42 |
| Rows of two messages matched by row number | the signals are shifted, and the shift grows along the flight |
| One value reported without the criterion | nobody can repeat it |

:::

:::{admonition} Your RFP
:class: rfp

Assignment A11 asks for values from your flight log, each with its sensor and its criterion.

- Which flight do you analyze, and why that one? Was the wind steady, and were all sensors working?
- What are the rates of the messages in your log, and is each one fast enough for the event you want from it?
- Which criterion defines liftoff for your aircraft and your runway? What does a second signal show, and what does the video show?
- What is one lap on your course, and how do you find its start and its end in the data?
- What is the wind at the height of your laps, and by how much does your airspeed sensor read high or low?
- Which altitude does your RFP ask for, and from which reference is it measured? How far is the GPS altitude from the height of the flight controller?
- How does the highest load factor of your landing compare with the value you used to size the gear, and in which message did you find it?
:::

:::{important} Summary
- Plot height, airspeed, and power for the whole flight, mark the phases, and write one criterion for each event.
- The vibration of the vertical accelerometer shows the liftoff best. The climb rate and the barometer show it later, and the GPS speed is delayed.
- Distance is the integral of the ground speed of the estimator, and energy is the integral of voltage times current divided by 3,600. For the example, three laps are 5,254 m, 360.7 s, and 9.71 Wh.
- The GPS velocities of complete laps lie on a circle. Its center is the wind, 4.15 m/s, and its radius is the true airspeed, 15.61 m/s. With the air density this gives the correction of the airspeed sensor.
- Load factor is minus the vertical acceleration divided by $g$. Peaks come from the raw signal: 3.42 at 400 Hz, 2.94 at 25 Hz, and 1.48 after smoothing.
- Report each value with its sensor, its criterion, and a second way of finding it.
:::

:::{exercise} For discussion
:label: ex-from-log-to-value

1. An aircraft with skids takes off from smooth asphalt. Would the vibration criterion still work? Which signals would you use?
2. Your three laps need 6.1, 6.0, and 7.4 Wh. Which plots do you look at before you decide whether to use the average of three?
3. The points of the GPS velocity of another team form half a circle, because they flew only left turns through 180°. Can they still find the wind? What would make the result better?
4. A team finds a highest load factor of 5.8 in one single raw sample, with 1.3 and 1.2 in the samples beside it. What do you tell them?
5. The airspeed sensor failed on the only flight your team has. Which values of Assignment A11 can you still report, and how?
6. Which value of {numref}`tbl-ft-laps` would change if the pilot had flown the laps in the opposite direction, and which would stay the same?
:::

## References

- ArduPilot. *Plane documentation*: "Onboard Message Log Messages," "Downloading and Analyzing Data Logs in Mission Planner," "Diagnosing Some Common Problems Using Logs," "Measuring Vibration," and "Calibrating an Airspeed Sensor." https://ardupilot.org/plane/
- ArduPilot. *Developer documentation*: "Using MAVExplorer for log analysis." https://ardupilot.org/dev/
- FAA (2011). *Flight Test Guide for Certification of Part 23 Airplanes*, Advisory Circular AC 23-8C. Federal Aviation Administration. Appendix 9, airspeed calibration with GPS and over a speed course.
- FAA (2023). *Amateur-Built Aircraft and Ultralight Flight Testing Handbook*, Advisory Circular AC 90-89C. Federal Aviation Administration. Section 5.8, airspeed in-flight accuracy check.

---
title: "10.5 Building, checking, and using a simulator"
short_title: 10.5 Using a simulator
---

You know how your aircraft should move. Now build it in the simulator, check that the simulated aircraft is the one you designed, fly the mission with your pilot, and use what you learn to improve the design. This page follows Assignment A10 in that order.

A simulator is convincing. It has scenery, sound, and an aircraft that responds to the sticks, so everybody in the room believes it. It is still a table of derivatives integrated in time. If the table is wrong, the simulator shows a wrong aircraft that looks right.

:::{note} Key takeaways
- Check the simulated aircraft in steps: mass and inertia, derivatives, a few simple tests, the modes, and only then the mission.
- Products of inertia change sign between programs. In the files of the course simulator the product of $x$ and $z$ has the opposite sign of the one in body axes.
- Compare at the same conditions. The simulator holds the battery voltage constant and rolls on a hard runway, so the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) takes off in 19.3 m there and is expected to need 24.9 m on grass.
- A pilot comment becomes useful when you can name the derivative behind it and the design choice that sets the derivative.
- Give every prediction a tolerance before the flight, and say where the tolerance comes from.
:::

## What the simulator is made of

Three programs work together. **ArduPilot** runs the autopilot software on your computer in place of the flight controller. This is called {term}`software in the loop`. **JSBSim** is the {term}`flight dynamics model`: it integrates the six equations of page 10.3. **FlightGear** draws the result. Mission Planner connects to ArduPilot as it will on the field.

The function `make_simulator_aircraft` writes the aircraft for them:

```matlab
p = runAll;
make_simulator_aircraft(p, 'C:\simulator')                 % with payload
make_simulator_aircraft(p, 'C:\simulator', "NoPayload")    % without payload
```

:::{table} The files of a simulated aircraft and what to look for in each.
:label: tbl-us-files

| File | What it holds | What to check |
| --- | --- | --- |
| `<name>.xml` | reference area, span and chord, mass, center of gravity, inertia, wheels, control travels, all coefficients | everything on this page |
| `Engines/<motor>.xml` | $K_v$, resistance, no-load current, voltage | the fitted values of page 6.2, not the catalog values |
| `Engines/<propeller>.xml` | $C_T$ and $C_P$ against the advance ratio | the diameter, and that the table goes on until the thrust is zero |
| `reset.xml` | position and heading at the start | the runway heading, which you need for the crosswind |
| `<name>-set.xml` | the views, the numbers on the screen, the log | the rate of the log |

:::

Open `<name>.xml` in a text editor once and find your own mass in it. The file is readable, and you can find many mistakes by reading it.

## Mass and inertia, in the right axes

In A10 you compare the mass properties of page 8.6 with those of your CAD model. The two models describe the same aircraft and must give the same numbers, but only about the same point and in the same axes. Go through these steps:

1. **Same parts.** Set the mass of every CAD part to the weighed or listed mass. A solid part with the density of plastic is much heavier than a printed one.
2. **Same point.** CAD programs can report the inertia about the origin of the drawing or about the center of gravity. The simulator needs the center of gravity.
3. **Same axes.** Check where $x$, $y$, and $z$ point in the CAD model, and swap or reverse them until they match the axes of page 8.6.
4. **Same sign convention.** Find in the manual of the program whether it reports $\sum m\,x\,y$ or $-\sum m\,x\,y$ for the products of inertia.

The second step makes a large difference. The pitch inertia of the example with the camera on board is 0.1575 kg·m² about the center of gravity. About the nose, the origin of the layout axes, the parallel-axis theorem adds

$$
m\,(x_\text{cg}^2 + z_\text{cg}^2) = 3.591 \times (0.3098^2 + 0.0110^2) = 0.345\ \text{kg}{\cdot}\text{m}^2
$$

so the program would report 0.1575 + 0.345 = 0.503 kg·m², which is 3.2 times the correct value. An aircraft with this inertia in the simulator pitches like a much larger one, and the short period of page 10.3 shows it at once.

**The products of inertia.** Page 8.6 gives them in {term}`body axes` as positive sums. JSBSim reads the entries of the inertia matrix in its own axes, $x$ aft, $y$ to the right, and $z$ up. {numref}`tbl-us-products` shows what changes. The function of the course makes this change for you. If you type the values yourself, or compare them with a CAD report, you have to make it.

:::{table} Products of inertia of the example aircraft with the camera on board: in body axes, and as the files of the course simulator hold them.
:label: tbl-us-products

| Product | Body axes, sum of mass times the two distances, kg·m² | In the file, kg·m² |
| --- | ---: | ---: |
| $x$ and $y$ | 0.00039 | 0.00039 |
| $x$ and $z$ | 0.00573 | −0.00573 |
| $y$ and $z$ | −0.00023 | −0.00023 |

:::

To check a sign, use the physics. In the example the fin is high and aft and the nose gear is low and forward. If your aircraft looks like this and its $I_{xz}$ in body axes is negative, a sign is wrong. JSBSim also has a switch in the mass section of the file, `negated_crossproduct_inertia`, that reverses the convention. Leave it as the file sets it.

## Comparing the derivatives

The simulator computes its own derivatives from the geometry you give it, and prints them. Put them beside the table of page 10.2. Compare the signs first, because all of them must agree, and then the sizes.

{numref}`tbl-mr-errors` on page 10.4 shows how much an error in a derivative changes each mode. In A10 you explain every difference above 20%. Each one comes from the reference point, from the method, or from an input. Start with $C_{L_\alpha}$, $C_{M_\alpha}$, $C_{n_\beta}$, and the control derivatives, because a large difference there is usually a wrong input. In the rate derivatives it is usually the method.

Some differences have a known cause:

- **The reference point.** The simulator prints the pitching moments about the wing quarter chord, because JSBSim moves the forces to the center of gravity by itself. Compare with the line under the table, which gives them about the center of gravity, or move them with [page 10.1](aerodynamic-model.md#moving-the-moments).
- **The {term}`dihedral effect`.** The simulator includes the fin, as page 10.2 does. A table that has only the wing gives a smaller value.
- **The fuselage.** The simulator and page 10.2 use different estimates for its part of $C_{M_\alpha}$ and $C_{n_\beta}$, and the simulator has no part of the fuselage in $C_{Y_\beta}$.
- **The roll damping.** The simulator uses the lift-curve slope of the wing in straight flight, which is larger than the slope in a roll, so its $C_{l_p}$ is larger.
- **The controls.** The simulator reads the control effectiveness from another curve, and its adverse yaw is about twice that of page 10.2.
- **Four small terms are missing** in the simulator: $C_{L_q}$, $C_{Y_r}$, $C_{Y_{\delta_r}}$, and $C_{n_p}$. In the example this changes the frequency of the Dutch roll from 6.8 to 6.6 rad/s and its damping ratio from 0.15 to 0.16.

Decide for each large difference which of the two values you believe, and write down why. If the simulator is wrong, correct its input, not its output.

## Tests before the mission

Fly a few tests before the mission. They take a few minutes, and each one checks a different part of the model.

:::{table} Tests of the simulated aircraft and what the analysis of the example aircraft predicts, with the camera on board and 14.8 V held at the speed controller.
:label: tbl-us-tests

| Test | How | Prediction | If it disagrees, look at |
| --- | --- | ---: | --- |
| Full throttle, standing still | brakes on, read rotation speed, thrust, and current | 9,375 rpm, 19.73 N, 36.5 A | motor constants, propeller table, voltage |
| Stall speed | throttle closed, hold the height and raise the nose slowly | 11.44 m/s | maximum lift coefficient, mass, wing area |
| Elevator in cruise | level at 24 m/s, no wind, controls steady | −0.15° | $C_{M_0}$, center of gravity, tail incidence |
| Throttle in cruise | the same run | 75% | drag, motor constants |
| Maximum level speed | full throttle, wait until the speed stops growing | 31.8 m/s | drag, propeller table at high speed |

:::

**Compare at the same battery state.** In the simulator the voltage at the motor is the throttle setting times a fixed voltage. The voltage does not drop when the current is high, the battery does not run down, and nothing limits the current. The simulator therefore agrees with the results for a fixed voltage at the speed controller, and the aircraft on the field does not. {numref}`tbl-us-battery` shows the size of the effect.

:::{table} Full throttle standing still for the example aircraft, for three states of the battery.
:label: tbl-us-battery

| Battery | Rotation speed, rpm | Thrust, N | Current, A |
| --- | ---: | ---: | ---: |
| 14.8 V held at the speed controller, as in the simulator | 9,375 | 19.73 | 36.5 |
| Pack at 14.8 V before the load, with its voltage drop | 8,860 | 17.62 | 32.7 |
| Fully charged pack, with its voltage drop | 9,859 | 21.82 | 40.3 |

:::

The maximum level speed changes in the same way: 31.8 m/s at a fixed voltage and 30.4 m/s with the voltage drop of a nominal pack.

You can check the current by hand from the rotation speed on the screen with the motor equation of [page 6.2](../chapter-6/motor-and-battery.md). With the fitted $K_v$ of 740 rpm/V and 0.0582 Ω,

$$
I = \frac{14.8 - 9375/740}{0.0582} = 36.6\ \text{A}
$$

Do this once, because the current in a log can come from another part of the software than the motor you defined.

**Check the airspeed on the screen.** With no wind, airspeed and ground speed must agree in level flight. The display of the course files converts from feet per second. If your version of FlightGear sends knots, the screen shows 59% of the true value, and the log that FlightGear writes has the same error. The log of ArduPilot does not have this error.

If a test disagrees, stop and find out whether the simulator or the prediction is wrong before you continue. Change one thing at a time. When all tests agree, measure the modes as described on page 10.4, and compare them with your predictions of page 10.3.

## Flying the mission

Before the first takeoff, write a table with the predictions of Chapter 9 and, beside each, the difference you will accept. If you choose the limit after you see the result, every result passes. The example flies survey lines. If your mission has laps, add a row for the lap time: the length of the straight legs divided by the cruise speed, plus the length of the turns divided by the speed in the turn.

:::{table} Mission of the example aircraft: prediction, accepted difference, and reason. The accepted differences are invented for this example.
:label: tbl-us-mission

| Quantity | Prediction | Accept | Reason |
| --- | ---: | ---: | --- |
| Takeoff ground roll, m | 19.3 | 2 | same equation, the pilot decides when to rotate |
| Rate of climb, m/s | 6.6 | 0.7 | the pilot does not hold the best climb speed exactly |
| Time to 100 m, s | 15.1 | 2 | follows from the rate of climb |
| Energy of the mission, Wh | 31.3 | 4 | extra turns and speed changes by the pilot |
| Approach speed, m/s | 14.9 | 1 | the pilot sees the aircraft and not the airspeed |

:::

Look at the first row. Page 9.2 computed a ground roll of 24.9 m on grass with a rolling friction of 0.08 and a nominal pack. The wheels in the simulator files roll with a friction of 0.02, like tires on asphalt, and the voltage does not drop. With these two values the same calculation gives 19.3 m. If your simulated takeoff is much shorter than your prediction, first check whether both used the same ground and the same battery.

Fly the mission several times and report all attempts. State the pilot, the wind, and the flight mode. The scatter between attempts is a result too, because it shows how much of your energy depends on the pilot.

## Difficult cases

### Crosswind

Set the wind in the simulator with the ArduPilot parameters `SIM_WIND_SPD`, in m/s, and `SIM_WIND_DIR`, in degrees. The direction is the one the wind comes *from*. For a runway that points north, a wind from the right comes from 90.

A common way to land in a crosswind is to lower the wing into the wind and use the rudder to keep the nose along the runway ({numref}`fig-us-crosswind`). In this steady {term}`sideslip <Sideslip angle>` nothing turns and nothing accelerates, so the yawing moment, the rolling moment, and the side force are all zero:

:::{math}
:label: eq-us-crosswind
\begin{aligned}
C_{n_\beta}\,\beta + C_{n_{\delta_r}}\,\delta_r + C_{n_{\delta_a}}\,\delta_a &= 0 \\
C_{l_\beta}\,\beta + C_{l_{\delta_r}}\,\delta_r + C_{l_{\delta_a}}\,\delta_a &= 0 \\
C_{Y_\beta}\,\beta + C_{Y_{\delta_r}}\,\delta_r + C_L \sin\phi &= 0
\end{aligned}
:::

Three equations give three unknowns: the rudder, the ailerons, and the bank angle.

:::{figure} figures/p105-crosswind.svg
:label: fig-us-crosswind
:alt: The example aircraft in two views. From above, nose to the left on a dashed runway centerline, with two arrows for a wind from the side of the right wing and the rudder turned 13.5 degrees with its trailing edge to the left. From behind, the aircraft banked 6.2 degrees with the right wing low, toward the wind, an arrow for the side force of the air pointing left, away from the wind, and an arrow for the weight pointing down.
:width: 95%

Schematic of the example aircraft in a steady sideslip on the approach, with the computed angles drawn to scale. The rudder keeps the nose along the runway, and the bank lets a part of the lift balance the side force of the wind.
:::

The example lands at 14.9 m/s in a crosswind of 0.3 times that speed, 4.5 m/s, which is a sideslip of 16.7° (the crosswind over the airspeed along the runway). The solution is 13.5° of rudder out of 25°, 5.0° of aileron out of 20°, and a bank of 6.2° toward the wind. The rudder limits the crosswind, and it is at 54% of its travel. Page 5.5 found 14.7° of rudder and 3.7° of aileron, because it used one equation at a time and the wing alone in roll.

In the simulator, watch three things that the equations leave out: the time the pilot needs to enter the sideslip, the clearance of the low wing tip, which goes down by 77 mm, and the touchdown, when the wheels can only roll straight.

### Without the payload

Write the files again for the loading without payload. The mass, the center of gravity, *and* the inertia must change together, because an aircraft with only the mass changed is not the one you will fly.

For the example without the camera the stall speed falls to 10.26 m/s, the approach speed to 13.3 m/s, and the ground roll to 15.1 m. The center of gravity moves aft, and the elevator needed for one more g falls from 3.6° to 2.7°, which is 25% less. The aircraft becomes more sensitive in pitch and flies more slowly at the same time. This is the loading in which a pilot is most likely to complain.

### The flare at the forward center of gravity

:::{prf:definition} Flare and ground effect
:label: def-flare

The {term}`flare` is the last part of the landing, in which the pilot raises the nose to reduce the rate of descent before touchdown. {term}`Ground effect` is the change of the flow near the ground: the ground stops part of the {term}`downwash`, the wing has less induced drag, and the tail meets the air at a higher angle.
:::

The flare needs the most elevator of the whole flight, because the lift coefficient is high, the center of gravity is forward, and the ground takes away some of the downwash. Less downwash means more lift on the tail, which pushes the nose down. The elevator has to cancel it.

For the example with the camera on board, the maximum lift coefficient needs 9.9° of up elevator away from the ground. The downwash at the tail is then 7.9°. If the ground removes half of it, the elevator with its effectiveness of 0.562 has to add

$$
\Delta\delta_e = \frac{0.5 \times 7.9}{0.562} = 7.0^\circ
$$

for a total of 9.9 + 7.0 = 16.9° out of 25°. The half is an assumption. The share grows as the wing gets closer to the ground.

:::{warning} The course simulator has no ground effect
The files hold no term that depends on the height, so the flare will look easier in the simulator than it is. Add the extra elevator by hand, as above, before you say that your elevator is large enough.
:::

### Loss of power after takeoff

This case is decided in the first second. In the climb the aircraft is slow, its nose is high, and gravity slows it down as soon as the thrust is gone. {numref}`fig-us-power` shows two things that can happen to the example when the motor stops at a height of 10 m, in a climb at 13.7 m/s and 21°.

:::{figure} figures/p105-power-loss.svg
:label: fig-us-power
:alt: Two plots against the time after the motor stops, from 0 to 5 seconds. The upper one shows the height, the lower one the airspeed. The solid curve, climb held, rises from 10 to 12.7 meters while the airspeed falls from 13.7 to 11 meters per second, and ends with a cross at 0.6 seconds, labeled stall. The dashed and dotted curve, elevator not moved, reaches a top of 13.7 meters, slows to 10 meters per second at 1.4 seconds, then dives and reaches the ground at 4.5 seconds with 17 meters per second.
:width: 85%

Computed height and airspeed of the example aircraft after a loss of power in the climb, with the aircraft treated as a point. If the pilot holds the climb angle, the wing stalls after 0.6 s. If the pilot does nothing, the aircraft pitches over by itself and dives into the ground.
:::

If the pilot keeps the nose where it was, the wing stalls 0.6 s later at a height of 12.7 m. If the pilot does not touch the elevator, a stable aircraft lowers its nose by itself. It passes through 10.0 m/s without stalling, because on this curved path the wing carries less than the weight, and then it dives. It reaches the ground at 17 m/s in a descent of 8°. The rate of descent at that moment is 2.5 m/s, about four times the 0.6 m/s for which the landing gear was designed on page 8.3.

The right action is in between: lower the nose at once, let the speed return to about 1.2 times the stall speed, 13.7 m/s, glide straight ahead at an angle of 5° and 1.2 m/s of descent, and flare.

Turning back to the runway is tempting. A turn of 210° with 45° of bank at 16.3 m/s takes 6.1 s and loses 12 m, and gaining the extra speed takes another 4 m. The example cannot turn back below 16 m, and that is with a perfect pilot and no delay. Decide the height with your pilot before the flight, and add a margin.

Practice this case in the simulator several times, with the motor stopped by somebody else at a moment the pilot does not know. No formula gives the reaction time of the pilot, and these runs measure it.

## From pilot comments to design changes

After each phase, ask the pilot for a rating and write down the exact words. Test pilots use the scale of Cooper and Harper (1969), which has three questions in order: Is the aircraft controllable? Can the pilot do the task with a tolerable workload? Is it satisfactory without improvement? A10 uses three ratings for the same idea.

:::{table} The three ratings of A10 and the ratings of the Cooper-Harper scale they stand for.
:label: tbl-us-ratings

| Rating in A10 | What it means | Cooper-Harper rating |
| --- | --- | --- |
| easy | the pilot does the task well with little effort | 1 to 3 |
| acceptable with effort | the task succeeds, but the pilot has to work for it, and a change would help | 4 to 6 |
| not acceptable | the task fails, or it takes all of the attention of the pilot, or control is in doubt | 7 to 10 |

:::

:::{prf:definition} Cooper-Harper rating
:label: def-cooper-harper

The {term}`Cooper-Harper rating` is a number from 1, excellent, to 10, control will be lost, that a pilot gives an aircraft for one defined task.
:::

Rate a task and not the aircraft. A pilot can rate "the approach, at 15 m/s, touching down within 5 m of the mark" and cannot rate "the aircraft."

Then translate the comment. A pilot reports what the hands and the eyes did, and you have to find the number behind it.

:::{table} Pilot comments and what may be behind them. Several causes are possible. The records show which one it is.
:label: tbl-us-comments

| The pilot says | Look at | Set by |
| --- | --- | --- |
| "The nose jumps when I touch the elevator." | small static margin, large elevator throw, elevator per g | center of gravity, elevator throw and exponential in the transmitter |
| "The nose wanders, I never get it steady." | low short-period frequency or damping | center of gravity, tail area and arm |
| "It feels heavy and slow to flare." | large static margin, elevator near its limit | center of gravity, elevator chord and throw |
| "I pull and nothing happens on landing." | elevator at its limit, speed near the stall | forward limit of the center of gravity, approach speed |
| "The tail wags in every gust." | low damping of the Dutch roll | fin area and arm, dihedral |
| "I have to hold the wings level all the time." | spiral near neutral, an aircraft that is not trimmed in roll | dihedral, lateral balance, straight wing |
| "When I roll left the nose goes right." | adverse yaw | differential ailerons, mixing the rudder |
| "It rolls too fast near the ground." | large roll rate per stick | aileron throw and exponential |
| "It sinks when I slow down." | flight on the slow side of the minimum drag speed | approach speed, wing area |
| "I lose sight of which way it is banked." | no aerodynamic cause | colors and marks on the wings |

:::

The last row is there because not every comment is about a derivative.

## Two changes, checked in all disciplines

Suppose the pilot of the example says two things after flying without the camera: "The nose is nervous without the camera" and "I have to hold the wings level all the time." The example team tries two changes, one for each comment: move the battery 15 mm forward, which is all the room there is behind the firewall, and raise the dihedral from 2° to 4°.

First the team predicts the effect. The battery has a mass of 326 g, so without the camera the center of gravity moves forward by

$$
\Delta x_\text{cg} = \frac{0.326 \times 15}{2.891} = 1.7\ \text{mm}
$$

which is less than 1% of the chord. The spring of page 10.3 hardly changes. The dihedral adds to $C_{l_\beta}$, so the spiral gets faster and the Dutch roll loses damping. {numref}`tbl-us-effects` gives the numbers.

:::{table} Effects of two design changes on the example aircraft, in cruise unless stated. The first number is with the camera on board, the second without it.
:label: tbl-us-effects

| Quantity | Discipline | As designed | Battery 15 mm forward | Dihedral 4° |
| --- | --- | ---: | ---: | ---: |
| Static margin, % of the chord | stability | 16.9 / 13.4 | 17.5 / 14.1 | 16.9 / 13.4 |
| Short period frequency, rad/s | handling | 13.7 / 13.2 | 13.8 / 13.3 | 13.7 / 13.2 |
| Up elevator per g, degrees | handling | 3.6 / 2.7 | 3.7 / 2.8 | 3.6 / 2.7 |
| Up elevator at the maximum lift coefficient, camera on board, degrees | control | 9.9 | 10.4 | 9.9 |
| Damping ratio of the Dutch roll | handling | 0.15 / 0.16 | 0.15 / 0.16 | 0.13 / 0.15 |
| Spiral, time to half, s | handling | 36 / 24 | 36 / 24 | 14 / 11 |
| Aileron in the crosswind landing, degrees | control | 5.0 | 5.0 | 7.5 |
| Drag in cruise, camera on board, N | performance | 4.69 | 4.69 | 4.69 |
| Mass | structures | no change | no change | no change |
| Work to build | manufacturing | none | new holes in the battery tray | new angle of the spar joint, wing jig changed |

:::

The team adopts the dihedral. It brings the wings level more than twice as fast, it adds no drag, and there is enough aileron left for the crosswind. The Dutch roll loses some damping and stays above the limit of page 10.4. The spar joint is not built yet, so the change needs only a new drawing.

The team rejects the battery move. It works in the right direction but does almost nothing, because the pilot will not feel 0.1° of elevator per g. For the nervous nose they reduce the elevator throw for the loading without the camera and fly again. If that does not help, a larger tail is the next change to try.

A design decision has these parts: a comment, a cause, a prediction, a check, and a table in which every discipline has a row. For your own table, run the code and fly the simulator for each change, because the prediction alone does not show what the pilot thinks of it.

## What you learn from the simulator, and what you cannot

A simulation is built from your own predictions, so it cannot prove them. If it flies at your predicted stall speed, that shows only that you typed the maximum lift coefficient correctly.

:::{table} What you learn from the simulator and what you need the real aircraft for.
:label: tbl-us-knows

| The simulator can show | Only the aircraft can show |
| --- | --- |
| whether the pilot can fly the laps, the approach, and the landing in the time and space you have | the mass, the center of gravity, and the inertia of the aircraft as built |
| how much energy a pilot uses beyond the calculation | the drag, and the maximum lift coefficient |
| what happens when several things come together: wind, a turn, and a low speed | the stall: which wing drops, and how much height it costs |
| which control reaches its limit first | the play in the linkages, the speed of the servos, the bending of the wing |
| how the aircraft feels with another center of gravity, without risk | ground effect, grass, and gusts |
| whether the procedures for an emergency work, and how long the pilot needs to react | the voltage of the battery under load |

:::

When you update your results against the requirements after the simulation, mark what changed since A9 and write why. A longer mission because the pilot needed wider turns is new information, and the same stall speed is not.

## The prediction file

The code writes `A10_Predictions.csv` with the quantities you will measure in flight. You add four values and one column. The added values are the landing speed, the highest load factor in the landing from page 8.3, and the elevator and the throttle in cruise. The column is the **tolerance**.

A tolerance is how far the flight may be from the prediction before you conclude that the analysis was wrong. If it is too wide, no result can disagree and you learn nothing. If it is too narrow, every result looks wrong. Build it from what you do not know:

1. List the inputs you are not sure about, and how far each could be off.
2. Change one at a time and write down the change of the result.
3. Add the error of the measurement.
4. Combine them as the square root of the sum of the squares, because they will not all be off in the same direction at once.

For the ground roll of the example on a nominal pack, 24.9 m:

:::{table} Tolerance of the ground roll of the example aircraft. The ranges of the inputs are judgments of the team, invented for this example.
:label: tbl-us-tolerance

| What could be off | By how much | Change of the ground roll, m |
| --- | --- | ---: |
| mass | 3% heavier | 1.8 |
| maximum lift coefficient | 1.3 in place of 1.4 | 2.2 |
| rolling friction | 0.12 in place of 0.08 | 2.4 |
| wind along the runway | 1 m/s not noticed | 3.4 |
| reading the liftoff point | video and GPS | 2.0 |

:::

$$
\sqrt{1.8^2 + 2.2^2 + 2.4^2 + 3.4^2 + 2.0^2} = 5.4\ \text{m}
$$

So the prediction is 24.9 ± 5.4 m. The upper end is 30.3 m, slightly above the 30 m the example is allowed, and the team knows this before the flight. The largest part comes from the wind, so the team can narrow the tolerance with a hand-held wind meter at the runway.

:::{table} A part of the prediction file of the example aircraft. The tolerances come from estimates like the one above.
:label: tbl-us-predictions

| Quantity | Predicted | Tolerance | Reason for the tolerance |
| --- | ---: | ---: | --- |
| Liftoff speed (m/s) | 13.7 | 0.9 | maximum lift coefficient, airspeed sensor |
| Takeoff ground roll (m) | 24.9 | 5.4 | {numref}`tbl-us-tolerance` |
| Maximum rate of climb (m/s) | 6.6 | 1.0 | thrust and battery voltage, mass |
| Cruise power at the battery (W) | 195 | 29 | drag known to about 15% |
| Approach speed (m/s) | 14.9 | 1.0 | the pilot, airspeed sensor |
| Landing speed (m/s) | 13.2 | 1.0 | 1.15 times the stall speed, the pilot |
| Highest load factor in the landing | 4.1 | 1.5 | rate of descent at touchdown |
| Elevator in cruise (deg) | −0.15 | 1.0 | 0.5° of error in the tail incidence gives 0.9° |
| Throttle in cruise (%) | 75 | 8 | drag, battery voltage |

:::

The tolerance of the elevator is much larger than the prediction, and it has to be. Since $0.5/0.562 = 0.9$, half a degree of error when you glue the tail moves the elevator by almost a degree. If the flight shows 4° in place of −0.15°, you will know that something is different.

If the design changes before it is fixed, submit the file again for the last design, and do not change the file after that. You learn about your analysis when the flight disagrees, and you can only see the disagreement if the prediction was not changed.

:::{admonition} Your RFP
:class: rfp

- Which mass properties does your CAD model report, about which point, in which axes, and with which sign for the products of inertia?
- Which derivatives of the simulator differ most from yours, and which value do you believe?
- Which battery state and which ground does your simulator use, and what do your predictions become for the same state?
- Which control reaches its limit first in your crosswind, and in your flare?
- At which height will your pilot stop trying to turn back?
- Which two changes will you try, from which disciplines, and what do you expect from each before you fly it?
- For each prediction, which unknown input makes the largest part of the tolerance, and can you measure it before the flight?
:::

:::{important} Summary
- Check the simulated aircraft in steps: mass properties in the right axes, derivatives with the same signs, five simple tests at the same battery state, the modes, and then the mission with limits chosen in advance.
- Fly the difficult cases. Add by hand what the simulator does not have, such as ground effect and the voltage drop of the battery.
- Turn each pilot comment into a cause and a design choice, predict the effect of a change, and decide with a table in which every discipline has a row.
- The simulator cannot prove your predictions. Write them down with tolerances, and let the flight test them.
:::

:::{exercise} For discussion
:label: ex-using-a-simulator

1. Your CAD program reports a pitch inertia three times larger than your spreadsheet. List the possible causes in the order in which you would check them.
2. The simulated aircraft reaches a maximum speed 5% higher than page 9.1 predicts for a nominal pack. Is the simulator wrong?
3. In {numref}`tbl-us-effects`, which rows would change if the dihedral were 6°? Which one would stop you from going further?
4. The pilot rates the landing "easy" in the simulator. Name three reasons why the real landing could still be rated "acceptable with effort".
5. Two teams predict a stall speed of 11.0 m/s, one with a tolerance of 0.3 m/s and one with 3 m/s. Both measure 12.1 m/s. What does each team learn?
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-10.html
:label: quiz-chapter-10
:width: 100%
:enumerated: false

Quiz on Chapter 10: eight questions, one at a time, with the explanation after each answer. It is not graded and nothing is recorded.
:::

## References

- ArduPilot. *SITL Simulator (Software in the Loop)*. ArduPilot Documentation. <https://ardupilot.org/dev/docs/sitl-simulator-software-in-the-loop.html>
- ArduPilot. *Using SITL with JSBSim*. ArduPilot Documentation. <https://ardupilot.org/dev/docs/sitl-with-jsbsim.html>
- Cooper, G. E., & Harper, R. P. (1969). *The Use of Pilot Rating in the Evaluation of Aircraft Handling Qualities* (NASA TN D-5153). National Aeronautics and Space Administration.
- Etkin, B., & Reid, L. D. (1996). *Dynamics of Flight: Stability and Control* (3rd ed.). Wiley.
- JSBSim. *JSBSim Reference Manual* and source file `FGMassBalance.cpp`. <https://github.com/JSBSim-Team/jsbsim>
- Nelson, R. C. (1998). *Flight Stability and Automatic Control* (2nd ed.). McGraw-Hill.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics.

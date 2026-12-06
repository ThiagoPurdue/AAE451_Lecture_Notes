---
title: "9.2 Takeoff, climb, and turns"
short_title: 9.2 Takeoff, climb, and turns
---

[Page 9.1](level-flight.md) found what the example aircraft does in steady level flight. Three parts of the survey mission are not level: the takeoff from the farm track, the climb to the survey height, and the turns between survey lines. Each of them was a constraint on the diagram of [Chapter 2](../chapter-2/constraint-diagram.md), drawn with assumed efficiencies and coefficients. On this page we compute each one for the built-up aircraft, with the propulsion model of [page 6.3](../chapter-6/matching.md) and the same {term}`stall margin` of $1.2V_s$ ([page 9.1](level-flight.md)).

:::{note} Key takeaways
- The ground roll is an integration of the equation of motion along the track. Check the time step: the error of a first-order scheme halves when the step halves.
- The liftoff speed now comes from the stall speed of the build-up. The roll is shorter than in Chapters 2 and 6, which had only the stall speed requirement to use.
- The ground lift coefficient trades rolling friction for drag. Both are small against the thrust, so the roll hardly changes with it.
- A hot, high field and a nominal pack move the roll much more than any coefficient does. On a nominal pack the example aircraft reaches the 30 m threshold at a density altitude of 995 m.
- A sustained turn is limited by the stall margin at low speed and by the thrust at high speed. The tightest one is where the two limits cross.
:::

## The ground roll

During the ground roll the aircraft accelerates at full throttle from rest to the liftoff speed. Along a level track three forces act: the thrust $T$, the drag $D$, and the rolling friction of the wheels. The friction is the coefficient $\mu$ times the load on the wheels, the weight less the lift. The equation of motion is

:::{math}
:label: eq-tc-roll
\frac{W}{g}\frac{dV}{dt} = T(V) - q\,S\left(C_{D_0} + k\,C_{L_G}^2\right) - \mu\left(W - q\,S\,C_{L_G}\right), \qquad \frac{dx}{dt} = V
:::

where $W/g$ is the mass, 3.591 kg, and $C_{L_G}$ is the lift coefficient of the aircraft sitting on its wheels, the {term}`ground lift coefficient` of [page 2.2](../chapter-2/five-constraints.md). The drag uses the clean polar of [page 5.2](../chapter-5/drag-buildup.md) at that lift coefficient. The thrust comes from the propulsion model at full throttle, at each airspeed along the roll. On dry, short grass we keep the friction coefficient of [page 2.3](../chapter-2/design-point.md), $\mu$ = 0.08.

Page 2.2 solved this equation in closed form with a constant thrust. Here the thrust changes with speed, and we integrate the equation in time instead. The scheme is the simplest one that works:

1. At the start of step $n$, compute the thrust, the drag, the friction, and the acceleration $a_n$ at the speed $V_n$.
2. Hold $a_n$ for the step $\Delta t$: $V_{n+1} = V_n + a_n\,\Delta t$ and $x_{n+1} = x_n + V_n\,\Delta t + \frac{1}{2}a_n\,\Delta t^2$. The distance uses the speed at the start of the step.
3. Stop when the next step would pass the liftoff speed $V_\text{LO}$. Cut that last step at the time $(V_\text{LO} - V_n)/a_n$, so the roll ends exactly at $V_\text{LO}$.

At the reference battery state and with a step of 2 ms, the aircraft lifts off at 13.73 m/s after 3.05 s and 21.44 m of ground roll ({numref}`fig-tc-takeoff`). The mean thrust over the roll is 18.93 N, a thrust-to-weight ratio of $18.93 / 35.23 = 0.54$, and the roll takes 0.50 Wh from the battery.

The model lifts off the instant the speed reaches $1.2V_s$; a real takeoff adds a short rotation as the pilot raises the nose, and its roll is a little longer. The model also ignores ground effect, which lowers the induced drag near the ground, shortens the roll slightly, and raises the best ground lift coefficient $\mu/(2k)$ found below.

:::{figure} figures/p92-takeoff.svg
:label: fig-tc-takeoff
:alt: Two stacked plots against time from 0 to 3.6 seconds. Top: airspeed from 0 to 16 meters per second. A solid black curve rises almost linearly from zero to a dash-dot line at 13.73 meters per second, labeled liftoff speed, 1.2 V s, which it reaches at a filled circle labeled liftoff, 3.05 seconds. Bottom: distance along the ground from 0 to 34 meters. A solid black curve rises like a parabola to a filled circle labeled ground roll, 21.44 meters, at 3.05 seconds, below a dash-dot line at 30 meters labeled at most 30 meters.
:width: 85%

Computed airspeed and distance along the ground during the takeoff roll of the example aircraft at full throttle, at the reference battery state. The net force on the aircraft changes little along the roll. The speed rises almost linearly with time, and the distance grows almost with its square.
:::

Notice why the speed rises in an almost straight line. At rest the net force is the thrust less the friction, $19.73 - 2.82 = 16.91$ N. At liftoff the thrust is 17.70 N and the drag and friction together are 3.45 N. Over the whole roll the accelerating force falls by only about a sixth.

The requirement of [page 1.3](../chapter-1/requirements.md) sets a threshold of 30 m and a target of 20 m. At the reference battery state the roll meets the threshold. Only the full pack, at 18.88 m, also meets the target.

### The time step

A numerical answer is not finished until we know it does not depend on the step. {numref}`tbl-tc-steps` lists the roll for eight step sizes.

:::{table} Computed ground roll of the example aircraft at the reference battery state against the time step of the integration.
:label: tbl-tc-steps

| Time step, s | Ground roll, m |
| ---: | ---: |
| 0.2 | 21.268 |
| 0.1 | 21.354 |
| 0.05 | 21.396 |
| 0.02 | 21.422 |
| 0.01 | 21.431 |
| 0.005 | 21.435 |
| 0.002 | 21.438 |
| 0.001 | 21.439 |
:::

Two things show in the table. First, the roll converges from below. Each step holds the acceleration of its start, and the acceleration falls along the roll. A long step therefore overestimates the speed it gains and reaches liftoff early. Second, halving the step halves the error. From 0.2 s to 0.1 s the roll grows by $21.354 - 21.268 = 0.086$ m, and from 0.1 s to 0.05 s by $21.396 - 21.354 = 0.042$ m. That is the signature of a first-order scheme. Between 2 ms and 1 ms the roll changes by 1 mm, and the 2 ms step we use is converged for any purpose of this course.

You can run this check on your own integration with no known answer. If halving the step does not halve the change, look for an error in your scheme.

## The liftoff speed

Chapters 2 and 6 used a liftoff speed of $1.2 \times 12 = 14.4$ m/s. They had no aircraft yet, and the stall speed requirement, 12 m/s, was the only stall speed they could use. The requirement is an upper bound on the stall speed, so using it made those rolls conservative. The build-up now gives the actual stall speed, 11.44 m/s, and the liftoff speed $1.2 \times 11.44 = 13.73$ m/s.

This is a change of input. The method of Chapters 2 and 6 was correct for what was known then, and page 6.3 computed 23.6 m with it. With the same model and the inputs of Chapter 6, the integration reproduces that roll. The roll depends roughly on the square of the liftoff speed:

:::{math}
\left(\frac{13.73}{14.4}\right)^2 = 0.909, \qquad 0.909 \times 23.6 = 21.5\ \text{m}
:::

The integration at the new liftoff speed with the Chapter 2 ground lift coefficient gives 21.23 m. The scaling is close but slightly long, because a roll that ends at a lower speed also has a higher mean thrust. The full and nominal packs moved the same way: page 6.3 found 20.8 m and 27.4 m, and here they are 18.88 m and 24.88 m.

## The ground lift coefficient

Page 2.3 assumed $C_{L_G}$ = 0.5. Now we can compute it. On the ground the fuselage sits level on its gear ($\theta_g$ = 0 on [page 8.3](../chapter-8/landing-gear.md)), the wing incidence is zero, and the elevator is neutral. The lift coefficient during the roll is therefore $C_{L_0}$ of [page 5.4](../chapter-5/trim.md), the lift coefficient of the whole aircraft at zero fuselage angle with the elevator neutral: $C_{L_G}$ = 0.30.

There is a best value, because the lift coefficient enters the resistance twice: it adds induced drag and it unloads the wheels. Take the derivative of drag plus friction with respect to $C_{L_G}$:

:::{math}
:label: eq-tc-clg
\frac{\partial}{\partial C_{L_G}}\left[q S\left(C_{D_0} + k\,C_{L_G}^2\right) + \mu\left(W - q S C_{L_G}\right)\right] = q S\left(2k\,C_{L_G} - \mu\right) = 0
\quad\Longrightarrow\quad C_{L_G,\text{best}} = \frac{\mu}{2k}
:::

The best value does not depend on the speed: it is best along the whole roll. For the example aircraft it is $0.08 / (2 \times 0.0503) = 0.795$. Below it, more lift saves more friction than it costs in drag; above it, the opposite. It cannot pass the lift coefficient at liftoff, the stall-margin limit, 0.972: with more lift than that on the ground, the aircraft would leave the ground below $1.2V_s$.

{numref}`fig-tc-ground-lift` compares the three values. The computed 0.30 gives 21.44 m, the assumed 0.5 gives 21.23 m, and the best 0.795 gives 21.12 m. Even zero lift gives only 21.96 m. Over the whole range from zero to the best value the roll changes by $21.96 - 21.12 = 0.84$ m, about 4% of the roll.

:::{figure} figures/p92-ground-lift.svg
:label: fig-tc-ground-lift
:alt: Two plots side by side. Left: force along the roll, from 0 to 22 newtons, against airspeed from 0 to 16 meters per second, at the computed ground lift coefficient, noted on the plot as C L G equals 0.30. A solid black curve for the thrust at full throttle starts at 19.73 newtons, stays near that value up to about 7 meters per second, and falls to 17.70 newtons at the liftoff speed of 13.73 meters per second. Near the bottom, a green dash-dot-dot curve for the rolling friction falls from 2.82 newtons at rest to 1.95 newtons at liftoff, and a dotted vermilion curve for the drag rises from zero to 1.50 newtons. Right: ground roll, from 20 to 22.5 meters, against the ground lift coefficient from 0 to 1.05. A solid curve falls from 21.96 meters at zero to a shallow minimum and rises slightly toward 0.97. Filled circles with leaders mark computed, 21.44 meters, at 0.30; Chapter 2, 21.23 meters, at 0.5; and least, 21.12 meters, at 0.795. A vertical dimension between thin lines at 21.96 and 21.12 meters reads 0.84 meters, 4% of the roll. A dash-dot line at 0.972, labeled C L at liftoff, 0.972, closes the range on the right.
:width: 85%

Computed forces along the ground roll of the example aircraft and the ground roll against the ground lift coefficient, at the reference battery state. Drag and friction together are small against the thrust: trading one for the other through the ground lift coefficient moves the roll by less than a meter.
:::

The left panel shows why. At liftoff the dynamic pressure is $0.5 \times 1.225 \times 13.73^2 = 115.5$ Pa, and $qS = 115.5 \times 0.314 = 36.27$ N. At the computed coefficient,

:::{math}
\begin{aligned}
D &= 36.27 \times \left(0.0369 + 0.0503 \times 0.30^2\right) = 1.50\ \text{N} \quad \\
\mu\,(W - qSC_{L_G}) &= 0.08 \times \left(35.23 - 36.27 \times 0.30\right) = 1.95\ \text{N}
\end{aligned}
:::

and at the best coefficient,

:::{math}
\begin{aligned}
D &= 36.27 \times \left(0.0369 + 0.0503 \times 0.795^2\right) = 2.49\ \text{N} \quad \\
\mu\,(W - qSC_{L_G}) &= 0.08 \times \left(35.23 - 36.27 \times 0.795\right) = 0.51\ \text{N}
\end{aligned}
:::

Going to the best coefficient saves 1.44 N of friction and costs 0.99 N of drag. The net gain at liftoff is $3.45 - 3.00 = 0.45$ N, against a thrust of 17.70 N, and at the start of the roll, where $q$ is near zero, there is no gain at all. The assumption of Chapter 2 was off by two tenths in $C_{L_G}$, and the roll moved by $21.44 - 21.23 = 0.21$ m.

## The conditions that move the roll

The roll moves with anything that changes the thrust or the liftoff speed by more than a few percent. We look at three such conditions: the battery state, the air density, and the wind. {numref}`tbl-tc-cases` and {numref}`fig-tc-cases` collect the results.

:::{prf:definition} Density altitude
:label: def-density-altitude

The {term}`density altitude` of a field is the altitude in the standard atmosphere at which the air has the same density as the air at the field. A hot day raises the density altitude above the field elevation; a cold day lowers it.
:::

**The battery state.** A full pack is 16.8 V open circuit, and its voltage at the speed controller sags with the current through the 0.028 Ω pack resistance. It gives more thrust than the reference battery state, and the aircraft lifts off after 2.69 s and 18.88 m. A nominal pack, 14.8 V open circuit, sags below the reference battery state: 3.52 s and 24.88 m. Page 6.3 took the nominal pack for the compliance check, and so do we. It is a conservative bound near the end of the usable charge (page 9.1). At sea level the nominal pack leaves $30 - 24.88 = 5.12$ m to the threshold.

**The air density.** Suppose the survey is flown from a field 500 m above sea level on an afternoon at 35 °C. We take the standard pressure at the field elevation, with the standard lapse rate of 0.0065 K/m, and the day's temperature. The exponent of the standard atmosphere is $\frac{9.81}{287.05 \times 0.0065} = 5.258$, and

:::{math}
\begin{aligned}
p &= 101{,}325 \times \left(1 - \frac{0.0065 \times 500}{288.15}\right)^{5.258} = 95{,}459\ \text{Pa} \quad \\
T &= 35 + 273.15 = 308.15\ \text{K} \quad \\
\rho &= \frac{95{,}459}{287.05 \times 308.15} = 1.0792\ \text{kg/m}^3
\end{aligned}
:::

The density ratio is $1.0792 / 1.225 = 0.881$, the density of the standard atmosphere at 1,300 m. Thin air hurts the roll twice. The stall speed, and with it the liftoff speed, grows with $1/\sqrt{\rho}$: the aircraft must reach a higher true airspeed. The propeller also gives less thrust in thinner air. At the reference battery state the roll grows to 27.61 m, and on a full pack to 23.88 m. On a nominal pack it is 31.83 m, past the 30 m threshold.

The lower panel of {numref}`fig-tc-cases` shows the roll against density altitude on each battery state, with the hot field marked at its density altitude. On a nominal pack the roll reaches 30 m at a density of 1.1121 kg/m³, a density altitude of 995 m. Higher voltage moves the limit up: at the reference battery state it is 1,710 m (1.0360 kg/m³), and on a full pack 2,493 m (0.9574 kg/m³). Above 995 m the battery state at takeoff decides whether the aircraft meets the threshold. The requirement of page 1.3 names the surface and the wind, dry short grass and no wind, but not the air density or the battery state. [Page 9.4](validation.md) takes up what that means for the wording of a requirement.

**The wind.** A headwind shortens the roll. The aircraft starts the roll with an airspeed equal to the wind, and the ground distance grows with the ground speed, $V - w$. Take a light breeze of 3 m/s along the track, a value invented for this example. At the reference battery state the roll falls to 13.26 m. The square of the ground speed it has to gain gives a quick estimate:

:::{math}
\left(\frac{13.73 - 3}{13.73}\right)^2 = 0.611, \qquad 0.611 \times 21.44 = 13.1\ \text{m}
:::

close to the integrated 13.26 m. On a nominal pack the same breeze gives 15.43 m.

:::{table} Computed ground roll of the example aircraft under the conditions that move it, against the threshold of 30 m.
:label: tbl-tc-cases

| Condition | Battery state | Density, kg/m³ | Headwind, m/s | Ground roll, m | Threshold |
| --- | --- | ---: | ---: | ---: | --- |
| Sea level, no wind | Reference | 1.225 | 0 | 21.44 | Met |
| Sea level, no wind | Full pack | 1.225 | 0 | 18.88 | Met |
| Sea level, no wind | Nominal pack | 1.225 | 0 | 24.88 | Met |
| Hot field, 500 m, 35 °C | Reference | 1.0792 | 0 | 27.61 | Met |
| Hot field, 500 m, 35 °C | Full pack | 1.0792 | 0 | 23.88 | Met |
| Hot field, 500 m, 35 °C | Nominal pack | 1.0792 | 0 | 31.83 | **Not met** |
| Sea level, breeze | Reference | 1.225 | 3 | 13.26 | Met |
| Sea level, breeze | Nominal pack | 1.225 | 3 | 15.43 | Met |
:::

:::{figure} figures/p92-takeoff-cases.svg
:label: fig-tc-cases
:alt: Two plots stacked, their left edges aligned. Top: horizontal bars of ground roll, from 0 to 40 meters, with a dash-dot line at 30 meters labeled at most 30 meters. Light gold bars that pass: Reference battery state, 21.44 meters; Full pack, 18.88 meters; Nominal pack, 24.88 meters; and 3 meters per second headwind, reference battery state, 13.26 meters. A white hatched bar that fails: Hot field, nominal pack, 31.83 meters, past the line. Bottom: ground roll, from 15 to 45 meters, against density altitude from 0 to 3,000 meters, for three battery states, each rising with altitude and named at its right end: reference battery state, solid black, from 21.44 meters; full pack, dashed blue, from 18.88 meters; and nominal pack, dotted vermilion, from 24.88 meters. Each curve crosses the dash-dot line at 30 meters, labeled at most 30 meters, at a filled circle with a thin drop line to the axis; the drop lines are labeled 995 m for the nominal pack, 1,710 m for the reference battery state, and 2,493 m for the full pack. A thin gray vertical line at 1,300 meters, labeled hot field, 500 m at 35 °C: density altitude 1,300 m, carries a circle on each curve: filled for the reference battery state and the full pack, which pass, open for the nominal pack, which fails.
:width: 85%

Computed ground roll of the example aircraft under the conditions that move it, and against density altitude on three battery states. Every battery state passes at sea level. A nominal pack on a hot afternoon at a 500 m field fails the 30 m threshold, and each battery state reaches the threshold at its own density altitude, read at the foot of its drop line.
:::

## The climb

After liftoff the aircraft climbs at full throttle to the survey height of page 3.2, 100 m. The requirement of Chapter 2 asks for a climb angle of at least 6°.

:::{prf:definition} Rate of climb and the speeds of best climb
:label: def-rate-of-climb

The {term}`rate of climb` is the vertical speed of the aircraft, $V\sin\gamma$, where $\gamma$ is the climb angle of the flight path. The {term}`speed for the best rate of climb <best-rate-of-climb speed>`, $V_y$, gains height in the least time. The {term}`speed for the best angle of climb <best-angle-of-climb speed>`, $V_x$, gains height in the least horizontal distance.
:::

In a steady climb the forces balance along and across the flight path:

:::{math}
:label: eq-tc-climb
T - D - W\sin\gamma = 0, \qquad L = W\cos\gamma, \qquad \text{RoC} = V\sin\gamma
:::

The lift is less than the weight by the factor $\cos\gamma$, so the induced drag in the climb is less than in level flight. Chapter 2 and most quick estimates use the small-angle form instead: $\cos\gamma \approx 1$, the drag of level flight, and $\text{RoC} \approx (T - D_\text{level})\,V/W$. We solve the exact form by iteration on $\gamma$ and compare.

The best rate of climb is at $V_y$ = 19.17 m/s. There the thrust at full throttle is 15.588 N, and the drag, with the lift equal to $W\cos\gamma$, is 3.406 N, against 3.511 N in level flight at that speed. The balance along the path gives the angle and the rate:

:::{math}
\begin{aligned}
\sin\gamma &= \frac{15.588 - 3.406}{35.23} = 0.3458, \qquad \gamma = 20.2^\circ \quad \\
\text{RoC} &= 19.17 \times 0.3458 = 6.63\ \text{m/s}
\end{aligned}
:::

Page 2.2 derived the climb constraint at the speed of least power, which gives the best rate when the power available does not change with speed. Page 2.3 then used the liftoff speed, because the speed of least power fell below it. The thrust power of the propeller at full throttle grows with speed over this range, and $V_y$ is well above both speeds.

The small-angle form gives 6.57 m/s, only 0.9% less. The error grows with the angle and with the share of induced drag; it is largest at the slow end. At $1.2V_s$ the exact rate is 5.82 m/s against 5.70 m/s, an error of 2.1%, and the angle is 25.10° against 24.55°. The small-angle form is always slightly pessimistic, because it charges the climb with the induced drag of a lift equal to the weight. The difference is too small to see on a chart, and {numref}`fig-tc-climb` draws the exact solution only.

The climb angle keeps rising as the speed falls, all the way down to the stall speed. The best angle of climb would be below the stall margin. The stall margin sets $V_x$ at 13.73 m/s, the same speed as the endurance speed of page 9.1, with a climb angle of 25.10° ({numref}`fig-tc-climb`). This is four times the 6° requirement. The requirement holds at every speed up to 28.7 m/s, close to the maximum level speed.

:::{figure} figures/p92-climb.svg
:label: fig-tc-climb
:alt: Two plots side by side against airspeed from 0 to 35 meters per second, each with a light gray band below 13.73 meters per second. Both solid black curves, the exact solution, start at the stall speed inside the band. Left: rate of climb from 0 to 8 meters per second. The curve rises through 5.82 meters per second at 1.2 times the stall speed, peaks at a filled circle labeled best rate, 6.63 meters per second, at V y equals 19.17 meters per second, and falls to zero at the maximum level speed. Right: climb angle from 0 to 30 degrees. The curve is highest at the stall speed, inside the band, and falls steadily with speed; at the edge of the band a filled circle is labeled V x equals 13.73 meters per second, set by 1.2 V s: 25.10 degrees. A dash-dot line at 6 degrees, labeled at least 6 degrees, is crossed at a filled circle labeled 6 degrees up to 28.7 meters per second.
:width: 85%

Computed rate and angle of climb of the example aircraft at full throttle against airspeed, at the reference battery state, exact solution. The best angle of climb would lie below $1.2V_s$, and the stall margin sets it. The small-angle form, within 2.1% of these curves, is compared in the text.
:::

At $V_y$ the climb to 100 m takes

:::{math}
t = \frac{100}{6.63} = 15.1\ \text{s}, \qquad x = \frac{100}{\tan\gamma} = \frac{100 \times \sqrt{1 - 0.3458^2}}{0.3458} = 271\ \text{m}
:::

over the ground, with the cells delivering 586 W the whole time. That power is the reason to climb at $V_y$: the climb is a full-throttle segment, and the shorter it lasts, the less energy it takes. [Page 9.3](mission-and-payload.md) counts that energy in the mission.

Full throttle is a burst ([page 9.1](level-flight.md), check 1). At $V_y$ the motor draws 36.5 A, above the 30 A continuous rating of the power-module leads. The roll and the climb together last about 18 s, inside the one-minute burst rating; page 9.3 adds the warm-up to that count.

## Turns

The survey lines of [page 3.2](../chapter-3/mission-energy.md) are joined by level turns, and [page 2.3](../chapter-2/design-point.md) sets their radius at 40 m at most, flown at 16 m/s. In a level turn the lift must hold up the weight and also pull the aircraft around the circle. The load factor and the bank angle follow from the speed and the radius:

:::{math}
:label: eq-tc-turn
n = \sqrt{1 + \left(\frac{V^2}{gR}\right)^2}, \qquad \cos\phi = \frac{1}{n}, \qquad R = \frac{V^2}{g\sqrt{n^2 - 1}}
:::

For the survey turn,

:::{math}
\begin{aligned}
n &= \sqrt{1 + \left(\frac{16^2}{9.81 \times 40}\right)^2} = 1.194 \quad \\
q &= 0.5 \times 1.225 \times 16^2 = 156.8\ \text{Pa} \quad \\
C_L &= \frac{1.194 \times 35.23}{156.8 \times 0.314} = 0.854
\end{aligned}
:::

with a bank angle of 33.1°. The lift coefficient is below the stall-margin limit, $1.4 / 1.44 = 0.972$: the turn is flyable with the margin kept. The drag grows from 3.10 N in level flight at 16 m/s to 3.63 N in the turn, and the battery power from 89.6 W to 103.3 W, 15% more. At full throttle the battery could deliver 592 W at this speed; the thrust is far from its limit.

:::{prf:definition} Sustained turn
:label: def-sustained-turn

A **sustained turn** is a level turn flown at constant speed and constant altitude, with the thrust equal to the drag. A turn that needs more thrust than the propulsion can give loses speed or height and cannot be held.
:::

The tightest turn the aircraft can hold at constant speed and height is set by three limits on the load factor at each speed:

- **The stall margin.** The lift coefficient may not exceed the stall-margin limit, $C_{L_\text{max}}/1.44$. This gives $n \le qS\,(C_{L_\text{max}}/1.44)/W = (V / 1.2V_s)^2$.
- **The thrust.** At full throttle the thrust must equal the drag at load factor $n$: $n$ is the root of $T(V) = D(V, n)$. This limit means something only where its lift coefficient stays below $C_{L_\text{max}}$; at lower speeds the aircraft would stall before the thrust ran out.
- **The structure.** The load factor may not exceed the limit load factor of [page 8.1](../chapter-8/loads-and-vn-diagram.md), 3.8.

The sustained load factor at each speed is the lowest of the three. The smallest radius follows from [](#eq-tc-turn). At the survey speed the stall margin governs:

:::{math}
\begin{aligned}
n &= \left(\frac{16}{13.73}\right)^2 = 1.358 \quad \\
\sqrt{n^2 - 1} &= \sqrt{1.358^2 - 1} = 0.9188 \quad \\
R_\text{min} &= \frac{16^2}{9.81 \times 0.9188} = 28.4\ \text{m}
\end{aligned}
:::

At 16 m/s the aircraft can turn on a 28.4 m radius, tighter than the 40 m the mission asks for.

{numref}`fig-tc-turn` shows the three limits over the whole speed range. The stall-margin line rises with the square of the speed. The thrust limit is drawn only above 23.0 m/s, where the lift coefficient it implies falls below $C_{L_\text{max}}$. From there it falls toward 1 at the maximum level speed, where the thrust runs out. The two limits cross at 26.57 m/s and a load factor of 3.747. That crossing is the tightest sustained turn:

:::{math}
\begin{aligned}
\sqrt{n^2 - 1} &= \sqrt{3.747^2 - 1} = 3.611 \quad \\
R_\text{min} &= \frac{26.57^2}{9.81 \times 3.611} = 19.9\ \text{m}
\end{aligned}
:::

This turn is flown at full throttle, and the motor draws 33.3 A: like the climb, it is a burst of under one minute.

:::{figure} figures/p92-turn-radius.svg
:label: fig-tc-turn
:alt: Two plots stacked, sharing an airspeed axis from 0 to 35 meters per second, each with a light gray band below 13.73 meters per second. Top: load factor from 0.4 to 5. A wide light gray band, the sustained load factor, labeled sustained near its high-speed end, follows the lower of two limits drawn on top of it. A dashed blue line, labeled stall margin where it runs above the limit line, rises with the square of the speed from 1 at 13.73 meters per second. A dotted vermilion curve, labeled thrust, starts near 4 at 23.0 meters per second and falls to 1 at the maximum level speed. The two cross at a filled circle at 26.57 meters per second, labeled from below tightest, n = 3.75 < 3.8, just under a dash-dot line at 3.8 labeled limit load factor, at most 3.8. A filled circle at 16 meters per second, labeled survey turn, n = 1.19, sits just below the band. Bottom: smallest turn radius from 0 to 100 meters. A solid curve comes down from the top of the plot at 13.73 meters per second, flattens near 20 meters, reaches its minimum at a filled circle labeled tightest, 19.9 m, n = 3.75, at 26.57 m/s, and rises steeply toward the maximum level speed. A filled circle labeled survey turn, 40 m, at 16 meters per second lies above the curve.
:width: 85%

Computed load factors that limit a sustained level turn of the example aircraft, and the smallest sustained turn radius, at the reference battery state. The stall margin limits the turn at low speed and the thrust at high speed; the thrust limit is drawn from 23.0 m/s, where its lift coefficient falls below $C_{L_\text{max}}$. The tightest turn is where the two cross, and the limit load factor is never reached in a sustained turn.
:::

Notice that the structure never limits a sustained turn of this aircraft. The stall-margin line would reach 3.8 only at $13.73 \times \sqrt{3.8} = 26.8$ m/s, and by then the thrust has already taken over. The limit load factor still matters. A pull-up or a gust is not a sustained turn: it can reach a load factor the thrust could never hold, and that is what the V-n diagram of page 8.1 covers. The tightest sustained turn, at 3.747, also sits just under the limit of 3.8. If your flight controller holds turns at a commanded bank angle, cap that bank angle so the load factor stays below the limit.

:::{admonition} Your RFP
:class: rfp

Assignment A9 applies these methods to your team's aircraft.

- Which liftoff speed does your ground roll use, and is it based on the stall speed of your build-up?
- What time step does your integration use, and have you shown that halving it changes the roll by less than you care about?
- Which rolling friction coefficient do your team's brief and your field call for, and where does the value come from?
- How did you get your ground lift coefficient, and how much does your roll change between your value and $\mu/(2k)$?
- Which battery state, field elevation, temperature, and wind does your takeoff requirement assume, and does your aircraft meet it at the worst combination your team will fly in?
- At what density altitude does your roll reach its limit on each battery state?
- How long does your aircraft run at full throttle from the takeoff to the top of the climb, and is that inside the burst rating of your leads?
- Does your climb analysis use the exact or the small-angle form, and how large is the difference at your climb speed?
- Is your best angle of climb above your stall margin, and does your climb angle meet the requirement?
- What sets the smallest sustained turn radius of your aircraft at your survey speed, and how much margin does your turn radius have?
:::

:::{important} Summary
- The ground roll integrates $m\,dV/dt = T - D - \mu(W - L)$ from rest to $1.2V_s$. A first-order scheme halves its error when the step is halved; that is the check to run.
- The liftoff speed of the build-up, 1.2 times the actual stall speed, replaces the requirement-based speed of Chapters 2 and 6. The roll scales roughly with its square.
- The best ground lift coefficient is $\mu/(2k)$ at every speed, but drag and friction are small against the thrust: the roll hardly depends on it.
- Battery state, density altitude, and wind move the roll most. A requirement on the takeoff needs its conditions stated.
- The small-angle climb is slightly pessimistic. For this aircraft the stall margin sets the best angle of climb.
- The sustained load factor is the lowest of the stall-margin, thrust, and structural limits. The tightest sustained turn is where the first two cross.
- The roll, the full-throttle climb, and the thrust-limited turn are bursts: each must end within the one-minute rating of the leads.
:::

:::{exercise} For discussion
:label: ex-takeoff-climb-turn

1. The integration in {numref}`tbl-tc-steps` converges from below. Suppose the scheme used the acceleration at the end of each step instead of the start. From which side would it converge, and why?
2. [](#eq-tc-clg) says the best ground lift coefficient is $\mu/(2k)$. On a paved runway, $\mu$ is about a third of the grass value. Does the best coefficient rise or fall, and does it matter more or less for the roll?
3. Your team's field is at 300 m, and summer afternoons reach 32 °C. Find the density altitude, and decide which battery state you would plan the takeoff on.
4. A pilot climbs at $1.2V_s$ to clear trees at the end of the field. How much height does the aircraft gain per meter of ground at that speed compared with $V_y$, and what does it cost in battery energy to reach 100 m?
5. The tightest sustained turn of this aircraft is at 26.57 m/s, faster than the cruise speed. Explain why a turn at that speed is tighter than one at 16 m/s, even though the radius grows with the square of the speed.
:::

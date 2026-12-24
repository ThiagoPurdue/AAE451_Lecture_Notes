---
title: "10.1 The linear aerodynamic model"
short_title: 10.1 Aerodynamic model
---

Chapter 9 treated the aircraft as a point, with lift, drag, thrust, and weight acting along a path. In flight the aircraft also turns about its center of gravity. The nose rises and falls, the wings rock, and the tail swings, and the pilot has to control all of it. In this chapter you build the model of those motions, solve it on paper, and then fly it in a simulator before anything is built.

A flight simulator represents your aircraft with about twenty numbers, called stability and control derivatives, which it multiplies by angles, rates, and control deflections. This page sets the axes and the signs, gives the six equations that use these numbers, and explains what each number does in flight and which part of your aircraft sets it. [Page 10.2](estimating-derivatives.md) computes them.

:::{note} Key takeaways
- The model writes three force coefficients and three moment coefficients as sums. Each term is a derivative times an angle, a rate, or a control deflection, measured from a trimmed flight.
- Static derivatives act like springs, rate derivatives act like dampers, and control derivatives give the moment the pilot can command. Each one has a sign that must hold.
- Every derivative belongs to a part of the aircraft and to a design choice. Learn that link, so that you know which dimension to change when the pilot reports a problem.
- The pitching moment depends on the center of gravity. Moving the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) from the centers of gravity assumed in Chapter 5 to the ones of the weight build-up changes $C_{M_\alpha}$ from −1.012 to −0.887 with the camera on board.
:::

## Axes, angles, and rates

The model uses the {term}`body axes` of [page 8.6](../chapter-8/mass-properties.md). The origin is the center of gravity, $x$ points forward along the fuselage, $y$ points toward the right wing, and $z$ points down. The axes turn with the aircraft. {numref}`fig-am-axes` shows them with the three moments and the three rates.

:::{figure} figures/p101-axes.svg
:label: fig-am-axes
:alt: Three views of the example aircraft with its body axes drawn from the center of gravity. From above, nose to the left, the x axis points forward to the left and the y axis points to the right wing, at the top of the page; a curved arrow ahead of the nose turns from below to above, toward the right wing, labeled yaw, moment N, rate r. From behind, the y axis points to the right wing and the z axis points down; a curved arrow above the right wing turns clockwise and down, labeled roll, moment L, rate p. From the left, nose to the left, the x axis points forward and the z axis points down; a curved arrow ahead of the nose turns upward, labeled pitch, moment M, rate q. A note says that each curved arrow shows the positive direction of a moment and of its rate: nose right, right wing down, nose up.
:width: 100%

Schematic, to scale, of the example aircraft with its body axes. A moment and the rate it drives share one positive direction: right wing down in roll, nose up in pitch, and nose right in yaw.
:::

{numref}`tbl-am-axes` collects the names. The velocity of the aircraft through the air has the components $u$, $v$, and $w$ along the three axes, and two angles describe its direction:

$$
\alpha = \arctan\frac{w}{u} \qquad\qquad \beta = \arcsin\frac{v}{V}
$$

The angle of attack $\alpha$ is positive when the nose is above the flight path. The {term}`sideslip angle` $\beta$ is positive when the wind comes from the right.

:::{table} The quantities of the linear model, by axis. The rates are in radians per second.
:label: tbl-am-axes

| Axis | Force | Velocity | Moment | Rate | Positive moment and rate | Reference length |
| --- | --- | --- | --- | --- | --- | --- |
| $x$, forward | $X$ | $u$ | $L$, roll | $p$ | right wing down | wingspan $b$ |
| $y$, right | $Y$ | $v$ | $M$, pitch | $q$ | nose up | mean aerodynamic chord $\bar c$ |
| $z$, down | $Z$ | $w$ | $N$, yaw | $r$ | nose right | wingspan $b$ |

:::

:::{warning} Four symbols change here
- The dynamic pressure is $\bar q = \tfrac{1}{2}\rho V^2$ in this chapter, with a bar. The letter $q$ without a bar is the pitch rate.
- The letter $L$ alone is the rolling moment. Lift appears only through its coefficient $C_L$.
- The letter $M$ alone is the pitching moment. The mass is $m$; page 8.6 wrote it as $M$.
- $C_l$ is the rolling moment coefficient, as on [page 5.5](../chapter-5/control-surfaces.md).
:::

The layout axes of your weight build-up are different. Their origin is at the nose, with $x$ aft and $z$ up. Page 8.6 converts from one to the other. If you mix the two, the simulator gets a wrong center of gravity. [Page 10.5](using-a-simulator.md) comes back to this error.

## The controls and their signs

The sign conventions of Chapter 5 stay, and {numref}`tbl-am-controls` puts them side by side. All deflections are in radians inside the equations and in degrees in the text.

:::{table} Positive deflection of each control and the motion it starts.
:label: tbl-am-controls

| Control | Symbol | Positive deflection | The moment it produces | Sign of the derivative |
| --- | --- | --- | --- | --- |
| {term}`Elevator` | $\delta_e$ | trailing edge down | nose down | $C_{M_{\delta_e}} < 0$ |
| {term}`Ailerons <Aileron>` | $\delta_a$ | right aileron up, left aileron down | right wing down | $C_{l_{\delta_a}} > 0$ |
| {term}`Rudder` | $\delta_r$ | trailing edge to the left | nose left | $C_{n_{\delta_r}} < 0$ |

:::

Other books, autopilots, and simulators use other conventions. In several of them a positive command gives a positive moment, so a positive elevator raises the nose. Before you compare two numbers, compare the two conventions.

## The six coefficients

Forces and moments become coefficients in the usual way. Forces are divided by $\bar q S$, the pitching moment by $\bar q S \bar c$, and the rolling and yawing moments by $\bar q S b$. The rates need a scale too. A rate of one radian per second means little on a fast aircraft and a lot on a slow one, so the speed that the rotation gives to a wing tip or to the tail is compared with the airspeed:

:::{math}
:label: eq-am-rates
\hat p = \frac{p\,b}{2V} \qquad\qquad \hat q = \frac{q\,\bar c}{2V} \qquad\qquad \hat r = \frac{r\,b}{2V}
:::

These numbers are small. If the example aircraft pitches at 60 degrees per second in cruise at 24 m/s, that is 1.047 rad/s and

$$
\hat q = \frac{1.047 \times 0.224}{2 \times 24} = 0.0049
$$

A small number can still matter, because the derivative that multiplies it is large. With $C_{M_q}$ = −10.33 per radian from page 5.5, the pitch rate makes a moment coefficient of

$$
C_{M_q}\,\hat q = -10.33 \times 0.0049 = -0.0506
$$

The pilot needs 2.5° of up elevator to hold that rate against this moment.

:::{prf:definition} Linear aerodynamic model
:label: def-linear-model

The {term}`linear aerodynamic model` writes each force and moment coefficient as its value in a trimmed flight plus a sum of derivatives, each multiplied by one motion variable or control deflection. The derivatives are constants, valid near that trimmed flight.
:::

For the pitch plane, the coefficients of lift, drag, and pitching moment are:

:::{math}
:label: eq-am-long
\begin{aligned}
C_L &= C_{L_0} + C_{L_\alpha}\,\alpha + C_{L_q}\,\hat q + C_{L_{\delta_e}}\,\delta_e \\
C_D &= C_D(C_L) \\
C_M &= C_{M_0} + C_{M_\alpha}\,\alpha + C_{M_q}\,\hat q + C_{M_{\dot\alpha}}\,\frac{\dot\alpha\,\bar c}{2V} + C_{M_{\delta_e}}\,\delta_e
\end{aligned}
:::

The drag comes from the {term}`trimmed polar` of [page 5.4](../chapter-5/trim.md). For the lateral-directional motion, the coefficients of side force, rolling moment, and yawing moment are:

:::{math}
:label: eq-am-lat
\begin{aligned}
C_Y &= C_{Y_\beta}\,\beta + C_{Y_r}\,\hat r + C_{Y_{\delta_r}}\,\delta_r \\
C_l &= C_{l_\beta}\,\beta + C_{l_p}\,\hat p + C_{l_r}\,\hat r + C_{l_{\delta_a}}\,\delta_a + C_{l_{\delta_r}}\,\delta_r \\
C_n &= C_{n_\beta}\,\beta + C_{n_p}\,\hat p + C_{n_r}\,\hat r + C_{n_{\delta_a}}\,\delta_a + C_{n_{\delta_r}}\,\delta_r
\end{aligned}
:::

Read a subscript as "because of". $C_{n_\beta}$ is the yawing moment because of sideslip, and $C_{l_r}$ is the rolling moment because of yaw rate. Page 5.5 defined a {term}`stability derivative` and a {term}`control derivative`; the two sets of equations above contain all the derivatives this chapter uses. A few small terms are left out, for example the side force due to roll rate.

The two sets do not share a variable. In small motions, an aircraft that is symmetric left to right pitches without rolling and rolls without pitching. This is why the longitudinal motion and the lateral-directional motion can be studied apart.

## Three families

The derivatives fall into three families, and the family of a derivative shows what to expect before you compute anything.

**Static derivatives are springs.** They multiply an angle, $\alpha$ or $\beta$. A spring with the right sign pushes the nose back toward the wind.

**Rate derivatives are dampers.** They multiply $\hat p$, $\hat q$, $\hat r$, or $\dot\alpha$. A damper opposes a motion only while it lasts. It does not bring the nose back to where it was. Two of the rate derivatives, $C_{l_r}$ and $C_{n_p}$, couple roll and yaw and damp nothing by themselves.

**Control derivatives are the commands.** They multiply a deflection, and they give the moment that one degree of control produces.

{numref}`tbl-am-long` and {numref}`tbl-am-lat` list what each one does, the part that produces it, and the design choice that sets it. Your team fills in the same table for your aircraft.

:::{table} Longitudinal derivatives.
:label: tbl-am-long

| Derivative | Sign | What it does in flight | Part | Design choice that sets it |
| --- | --- | --- | --- | --- |
| $C_{L_\alpha}$ | + | turns a change of angle of attack into lift; high values make the ride in gusts rough | wing | {term}`aspect ratio` |
| $C_{M_\alpha}$ | − | the spring in pitch: returns the nose after a gust | wing and horizontal tail | position of the battery and the payload, through the center of gravity; tail area and arm |
| $C_{M_q}$ | − | the damper in pitch: resists a pitch rate | horizontal tail | {term}`tail arm`, squared; tail area |
| $C_{M_{\dot\alpha}}$ | − | adds damping while the angle of attack changes, because the {term}`downwash` reaches the tail late | horizontal tail behind the wing | tail arm, squared; wing aspect ratio |
| $C_{L_q}$ | + | adds a little lift at the tail during a pitch rate | horizontal tail | {term}`tail volume coefficient` |
| $C_{M_{\delta_e}}$ | − | elevator power: moment for one radian of elevator | elevator | elevator chord; tail area and arm |
| $C_{L_{\delta_e}}$ | + | lift lost at the tail when the elevator pulls the nose up | elevator | elevator chord; tail area |

:::

:::{table} Lateral-directional derivatives.
:label: tbl-am-lat

| Derivative | Sign | What it does in flight | Part | Design choice that sets it |
| --- | --- | --- | --- | --- |
| $C_{Y_\beta}$ | − | side force against the sideslip; slows a skid | vertical tail and fuselage | fin area; side area of the fuselage |
| $C_{n_\beta}$ | + | the spring in yaw: turns the nose into the wind | vertical tail, against the fuselage | fin area and arm |
| $C_{l_\beta}$ | − | {term}`dihedral effect`: rolls the aircraft away from the sideslip | wing, and the fin above the center of gravity | {term}`dihedral`; wing height; fin height |
| $C_{l_p}$ | − | the damper in roll: resists a roll rate | wing | {term}`aspect ratio` and {term}`taper ratio` |
| $C_{n_r}$ | − | the damper in yaw: resists a yaw rate | vertical tail | tail arm, squared; fin area |
| $C_{l_r}$ | + | in a turn, the outer wing flies faster and lifts more, which steepens the bank | wing, and the fin above the center of gravity | flight speed, through $C_L$; fin height |
| $C_{n_p}$ | − | in a roll to the right, yaws the nose to the left | wing | flight speed, through $C_L$; aspect ratio |
| $C_{Y_r}$ | + | side force of the fin during a yaw rate | vertical tail | fin area and arm |
| $C_{l_{\delta_a}}$ | + | aileron power: rolling moment for one radian of aileron | ailerons | length, chord, and position of the ailerons |
| $C_{n_{\delta_a}}$ | − | {term}`adverse yaw`: the aircraft yaws away from the commanded turn | ailerons | flight speed, through $C_L$; differential throws |
| $C_{n_{\delta_r}}$ | − | rudder power: yawing moment for one radian of rudder | rudder | rudder chord; fin area and arm |
| $C_{l_{\delta_r}}$, $C_{Y_{\delta_r}}$ | + | small roll and side force that come with the rudder | rudder | fin height; fin area |

:::

:::{admonition} Your RFP
:class: rfp

- For each derivative in the two tables, which part number or drawing dimension of your aircraft sets its value?
- Which of these derivatives change when you fly without the payload cube, and which stay the same?
- Which design choice of your team moves more than one derivative at once?
- Which sign convention does each of your tools use for the elevator, the ailerons, and the rudder?
:::

## What a wrong sign looks like

A sign error does not show in a plot of magnitudes, but it shows in the first second of a simulated flight. {numref}`tbl-am-wrong` lists what you would see. If you meet one of these in the simulator, check the sign and the units before you blame the design.

:::{table} The first motion of an aircraft with a derivative of the wrong sign.
:label: tbl-am-wrong

| Wrong sign | What you see, with the controls held |
| --- | --- |
| $C_{M_\alpha} > 0$ | the nose keeps rising or keeps falling after the smallest gust, faster and faster |
| $C_{n_\beta} < 0$ | the tail swings around and the aircraft flies backward |
| $C_{l_\beta} > 0$ | the aircraft rolls into the sideslip, and right rudder rolls it to the left |
| $C_{M_q} > 0$, $C_{l_p} > 0$, or $C_{n_r} > 0$ | a rotation, once started, keeps growing |
| a control derivative | the aircraft goes the other way from the stick |

:::

A second common error is the unit. A derivative per degree is smaller than the same one per radian by a factor of 57.3. If $C_{L_\alpha}$ of your aircraft is not between 4 and 6, look at the unit first.

(moving-the-moments)=
## Moving the pitching moments to another center of gravity

Chapter 5 computed the pitching moments with assumed centers of gravity, at 0.27 and 0.30 of the mean aerodynamic chord. The weight build-up of page 8.6 put them at 0.2939 and 0.3294. The simulator needs the moments about the real center of gravity, so they have to be moved.

The forces do not change when the moments are taken about another point. Only the arm changes. If the center of gravity moves aft by $\Delta\bar x$ (as a fraction of $\bar c$), the lift gets an extra arm $\Delta\bar x$ ahead of it, and the pitching moment coefficient grows by $C_L\,\Delta\bar x$. This holds for each part of $C_L$ on its own:

:::{math}
:label: eq-am-shift
\begin{aligned}
C_{M_0} &\rightarrow C_{M_0} + C_{L_0}\,\Delta\bar x \\
C_{M_\alpha} &\rightarrow C_{M_\alpha} + C_{L_\alpha}\,\Delta\bar x \\
C_{M_{\delta_e}} &\rightarrow C_{M_{\delta_e}} + C_{L_{\delta_e}}\,\Delta\bar x
\end{aligned}
:::

**Example.** With the camera on board, the center of gravity moves by 0.2939 − 0.27 = 0.0239 of the chord. Page 5.4 gives $C_{L_0}$ = 0.300, $C_{L_\alpha}$ = 5.234, and $C_{L_{\delta_e}}$ = 0.480, and the moments at 0.27. The three moments at the real center of gravity are

$$
C_{M_0} = -0.0069 + 0.300 \times 0.0239 = 0.0003
$$

$$
C_{M_\alpha} = -1.012 + 5.234 \times 0.0239 = -0.887
$$

$$
C_{M_{\delta_e}} = -1.170 + 0.480 \times 0.0239 = -1.16
$$

With the camera removed the shift is 0.3294 − 0.30 = 0.0294, and

$$
C_{M_\alpha} = -0.855 + 5.234 \times 0.0294 = -0.701
$$

with $C_{M_0}$ = 0.0110 and $C_{M_{\delta_e}}$ = −1.14. The check is the {term}`static margin`, $-C_{M_\alpha}/C_{L_\alpha}$. It gives $0.887/5.234 = 0.169$ and $0.701/5.234 = 0.134$, the two values of page 8.6. Taking the camera out weakens the pitch spring by 21%. The elevator power barely moves.

{numref}`fig-am-shift` shows the same result as lines. The lines turn about the moment at zero lift, because with no lift the new arm has nothing to multiply.

:::{figure} figures/p101-cg-shift.svg
:label: fig-am-shift
:alt: A plot of the pitching moment coefficient, from minus 0.15 to 0.10, against the lift coefficient, from 0 to 1, with the elevator neutral. Three straight lines start from one marked point at zero lift, where the moment coefficient is 0.051. The line for the center of gravity at the neutral point, 0.463 of the chord, is horizontal. The dotted line for the camera removed, center of gravity at 0.329, falls and crosses zero near a lift coefficient of 0.38. The dashed line for the camera on board, center of gravity at 0.294, falls more steeply and crosses zero near 0.30.
:width: 85%

Computed for the example aircraft with the elevator neutral. Moving the center of gravity turns the moment line about its value at zero lift. The slope is minus the static margin, so it vanishes with the center of gravity at the neutral point.
:::

The {term}`yaw stiffness` moves in the same way, with the side force in place of the lift and the span in place of the chord. From one loading to the other the center of gravity moves aft by 0.0355 of the chord, and with $C_{Y_\beta}$ = −0.490

$$
\Delta C_{n_\beta} = -0.490 \times \frac{0.0355 \times 0.224}{1.43} = -0.0027
$$

This is 3.5% of the 0.0774 of page 5.5, so the example keeps one value for both loadings. The arms of the damping derivatives change by a few percent as well, and the example also leaves them alone. State this kind of choice in your report with its size.

## Where the linear model stops

The derivatives are slopes at one point. The model is good for motions of a few degrees around a trimmed flight. Outside that range the simulator still gives an answer, but the answer is wrong:

- **Near the stall.** Lift stops growing with $\alpha$, roll damping falls and can change sign, and one wing usually stalls first. The simulator needs a separate stall model. Its stall *speed* can be right while its stall *behavior* is not.
- **At large deflections.** Beyond about 20° the flow separates from a plain hinged surface, and each extra degree adds little moment.
- **At large sideslip.** The fin has a stall angle too.
- **In the propeller wash.** The fin and the tail behind a propeller see faster, turning air at full throttle and low speed. The model here leaves this out, and the first seconds of the takeoff roll show it.
- **Near the ground.** The ground reduces the downwash, which changes the trim in the landing flare. Page 10.5 estimates how much.

:::{important} Summary
- Body axes start at the center of gravity with $x$ forward, $y$ right, and $z$ down. Moments and rates are positive for right wing down, nose up, and nose right.
- The linear model adds springs (static derivatives), dampers (rate derivatives), and control terms. Each derivative has a sign that must hold, a part of the aircraft that makes it, and a design choice that sets it.
- When the center of gravity moves aft by $\Delta\bar x$, every pitching-moment coefficient grows by the matching lift coefficient times $\Delta\bar x$.
:::

:::{exercise} For discussion
:label: ex-aerodynamic-model

1. A simulator reports $C_{M_{\delta_e}}$ = +1.2 per radian for your aircraft, and your table says −1.2. Name two explanations, and a test on the ground that separates them.
2. Your battery moves 40 mm forward. Which derivatives change, which do not, and which one will the pilot notice first?
3. Explain to a teammate why $C_{l_r}$ and $C_{n_p}$ depend on the flight speed while $C_{l_p}$ and $C_{n_r}$ do not.
4. A teammate wants more yaw stiffness and proposes a taller fin with the same area. Which other derivatives of {numref}`tbl-am-lat` change, and in which direction?
5. At the neutral point the moment line of {numref}`fig-am-shift` is flat. Describe what a pilot would feel when a gust raises the nose.
:::

## References

- Etkin, B., & Reid, L. D. (1996). *Dynamics of Flight: Stability and Control* (3rd ed.). Wiley.
- Nelson, R. C. (1998). *Flight Stability and Automatic Control* (2nd ed.). McGraw-Hill.

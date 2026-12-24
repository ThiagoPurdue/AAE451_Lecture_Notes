---
title: "10.3 The theory of the motion"
short_title: 10.3 Theory of the motion
---

The derivatives of [page 10.2](estimating-derivatives.md) act like springs, dampers, and commands. On this page we connect them to the mass and the inertia of the aircraft and find out how it moves: how fast the nose returns after a gust, how long a phugoid takes, and how quickly a roll builds up. We do this with short formulas.

Do this before you fly the simulator. A simulator always gives you a motion. If you computed the frequency and the damping first, you can tell whether the motion is right.

:::{note} Key takeaways
- Pitching at constant speed is a mass on a spring with a damper. The pitch stiffness $C_{M_\alpha}$ is the spring, $C_{M_q}$ and $C_{M_{\dot\alpha}}$ are the damper, and $I_{yy}$ is the mass.
- The [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) pitches with a short period of 0.60 s and a {term}`damping ratio` of 0.648 with the camera on board, and 0.70 s and 0.741 without it.
- The other modes follow from formulas of the same size: a phugoid of about 13 to 15 s, a roll time constant of 0.06 s, and a Dutch roll with a period of 0.99 s.
- With the center of gravity 11 mm farther aft, the nose returns more slowly after a gust and one more g takes 20% less elevator. The pilot feels both.
:::

## The six equations of motion

The aircraft is a rigid body with six degrees of freedom: it moves along three axes and turns about three axes. Newton's second law gives one equation for each. For the forces, mass times acceleration equals the aerodynamic force plus the thrust plus the weight. The body axes turn with the aircraft, so the acceleration has extra terms, such as $q\,w$, that come from the turning of the axes:

:::{math}
:label: eq-mt-forces
\begin{aligned}
m(\dot u + q\,w - r\,v) &= X - m g \sin\theta \\
m(\dot v + r\,u - p\,w) &= Y + m g \cos\theta \sin\phi \\
m(\dot w + p\,v - q\,u) &= Z + m g \cos\theta \cos\phi
\end{aligned}
:::

Here $m$ is the mass of the aircraft. The force $X$ includes the thrust, $\theta$ is the pitch angle of the $x$ axis above the horizon, and $\phi$ is the bank angle. For the moments, inertia times angular acceleration equals the aerodynamic moment. The {term}`product of inertia` $I_{xz}$ couples roll and yaw, and a rotation about two axes at once makes a moment about the third:

:::{math}
:label: eq-mt-moments
\begin{aligned}
I_{xx}\,\dot p - I_{xz}\,\dot r + (I_{zz} - I_{yy})\,q\,r - I_{xz}\,p\,q &= L \\
I_{yy}\,\dot q + (I_{xx} - I_{zz})\,p\,r + I_{xz}\,(p^2 - r^2) &= M \\
I_{zz}\,\dot r - I_{xz}\,\dot p + (I_{yy} - I_{xx})\,p\,q + I_{xz}\,q\,r &= N
\end{aligned}
:::

These are the equations of a symmetric aircraft, with $I_{xz} = \sum m\,x\,z$ in body axes (Etkin & Reid, 1996; Nelson, 1998). Two more relations tie the angles to the rates, for example $\dot\theta = q\cos\phi - r\sin\phi$. A simulator integrates this set a few hundred times per second, with the coefficients of page 10.1 on the right side.

## Trim is the first check

Before any motion, the aircraft must be able to fly straight and level with nothing changing. All accelerations are zero, the rates are zero, and the six equations shrink to the conditions of Chapter 5 and Chapter 9: lift equals weight, thrust equals drag, and the moments are zero.

With the pitching moments moved to the centers of gravity of page 8.6, the two trim equations of [page 5.4](../chapter-5/trim.md) give for cruise at 24 m/s:

:::{table} The trimmed cruise of the example aircraft at 24 m/s, the state about which it moves.
:label: tbl-mt-trim

| Quantity | Camera on board | Camera removed |
| --- | ---: | ---: |
| Lift coefficient | 0.318 | 0.256 |
| Angle of attack, degrees | 0.22 | −0.56 |
| Elevator, degrees, trailing edge down positive | −0.15 | 0.89 |
| Drag and thrust, N | 4.69 | 4.48 |
| Throttle setting, % | 75 | 74 |

:::

Write down the same five numbers for your aircraft. When you put your model in a simulator and set these values, it must keep flying level. If it does not, correct it before you measure anything else.

## Small motions about the trim

The full equations need a computer. Close to the trimmed flight they become much simpler. We keep the first power of each small change and drop every product of two small changes. This is called {term}`linearization`. The longitudinal and the lateral-directional motions then separate, as on page 10.1.

We also divide each force derivative by the mass and each moment derivative by the inertia. The result is called a dimensional derivative. For example,

:::{math}
:label: eq-mt-dimensional
M_\alpha = \frac{\bar q S \bar c}{I_{yy}}\,C_{M_\alpha} \qquad\qquad M_q = \frac{\bar q S \bar c^{\,2}}{2V\,I_{yy}}\,C_{M_q} \qquad\qquad L_p = \frac{\bar q S\, b^2}{2V\,I_{xx}}\,C_{l_p}
:::

$M_\alpha$ is the angular acceleration in pitch, in rad/s², for one radian of angle of attack. The factor $\bar c/(2V)$ or $b/(2V)$ in the rate derivatives comes from the definition of $\hat q$ and $\hat p$. For our example $\bar q S = 352.8 \times 0.314 = 110.8$ N.

## Pitching at constant speed: a mass, a spring, and a damper

Suppose the aircraft flies straight at a constant speed and a gust raises the nose, so that the angle of attack grows by $\alpha$ from its trimmed value. If the flight path stays straight, the pitch rate is $q = \dot\alpha$. The second moment equation becomes

:::{math}
:label: eq-mt-pitch
I_{yy}\,\ddot\alpha \;-\; \bar q S \bar c\,\frac{\bar c}{2V}\left(C_{M_q} + C_{M_{\dot\alpha}}\right)\dot\alpha \;-\; \bar q S \bar c\,C_{M_\alpha}\,\alpha = \bar q S \bar c\,C_{M_{\delta_e}}\,\delta_e
:::

This is the equation of a mass on a spring with a damper ({numref}`fig-mt-spring`).

:::{figure} figures/p103-mass-spring.svg
:label: fig-mt-spring
:alt: Two drawings side by side. On the left, a block labeled mass m hangs from a wall on a coil spring labeled k and a damper labeled c, with an arrow down labeled displacement x, and the words m times acceleration plus c times speed plus k times displacement equals force. On the right, the example aircraft from the left side with its nose raised about the center of gravity, the angle of attack alpha marked between the flight path, a dashed horizontal line, and the nose, a curved arrow labeled disturbance raising the nose, and an opposite curved arrow labeled moments of the spring and of the damper, nose down. Below it are the words I y y times angular acceleration plus c times angular speed plus k times angle of attack equals moment of the elevator.
:width: 95%

Schematic of a mass on a spring and of the aircraft in pitch, with the angle exaggerated. The two obey the same equation. The pitch inertia takes the place of the mass, the pitch stiffness the place of the spring, and the damping of the tail the place of the damper.
:::

:::{table} The parts of the oscillator in the aircraft.
:label: tbl-mt-parts

| Oscillator | Aircraft | Made by |
| --- | --- | --- |
| mass $m$ | pitch inertia $I_{yy}$ | where the heavy items sit: battery, motor, tail |
| spring $k$ | $-\bar q S \bar c\,C_{M_\alpha}$ | static margin times lift-curve slope |
| damper $c$ | $-\bar q S \bar c^{\,2}\,(C_{M_q} + C_{M_{\dot\alpha}})/(2V)$ | tail area times tail arm squared |
| force $F$ | $\bar q S \bar c\,C_{M_{\delta_e}}\,\delta_e$ | the elevator |

:::

$C_{M_\alpha}$ is negative for a stable aircraft, so with the minus sign the spring constant is positive. If the center of gravity goes behind the neutral point, the spring constant becomes negative and pushes the nose away from trim.

:::{prf:definition} Natural frequency and damping ratio
:label: def-frequency-damping

An oscillator $\ddot x + 2\zeta\omega_n\dot x + \omega_n^2 x = 0$ has the {term}`natural frequency` $\omega_n$, in rad/s, and the {term}`damping ratio` $\zeta$. Its period is

$$
T = \frac{2\pi}{\omega_n\sqrt{1 - \zeta^2}}
$$

With $\zeta = 0$ it swings forever. With $0 < \zeta < 1$ the swings die out, and with $\zeta \ge 1$ it returns without swinging.
:::

Divide [](#eq-mt-pitch) by $I_{yy}$ and compare. The spring per unit of inertia is $\omega_n^2 = -M_\alpha$, and the damper gives $2\zeta\omega_n = -(M_q + M_{\dot\alpha})$. With the camera on board, $I_{yy}$ = 0.1575 kg·m² and

$$
-M_\alpha = \frac{110.8 \times 0.224 \times 0.887}{0.1575} = 139.8\ \text{s}^{-2}
$$

$$
\omega_n = \sqrt{139.8} = 11.82\ \text{rad/s}
$$

The two damping derivatives add to −10.33 − 4.83 = −15.16, so

$$
-(M_q + M_{\dot\alpha}) = \frac{110.8 \times 0.224^2 \times 15.16}{2 \times 24 \times 0.1575} = 11.15\ \text{s}^{-1}
$$

$$
\zeta = \frac{11.15}{2 \times 11.82} = 0.47
$$

Without the camera the spring is weaker. The same steps give $-M_\alpha$ = 112.0 s⁻², $\omega_n$ = 10.58 rad/s, and $\zeta$ = 0.53.

## The short period

The oscillator above leaves out the lift of the wing. When the nose rises, the wing lifts more and the aircraft climbs. The flight path bends upward and follows the nose, which takes away part of the angle of attack. This acts as extra damping. Its size is

$$
\frac{Z_\alpha}{V} = -\frac{\bar q S\,(C_{L_\alpha} + C_D)}{m V}
$$

:::{prf:definition} Short period
:label: def-short-period

The {term}`short period` is the fast oscillation of the angle of attack and the pitch rate of an aircraft at nearly constant speed.
:::

With the lift of the wing in the model, the frequency and the damping ratio of the short period are

:::{math}
:label: eq-mt-short
\omega_n^2 = -M_\alpha + M_q\,\frac{Z_\alpha}{V} \qquad\qquad 2\,\zeta\,\omega_n = -\left(M_q + M_{\dot\alpha} + \frac{Z_\alpha}{V}\right)
:::

Use these two in A10. With the camera on board, $C_{L_\alpha} + C_D$ = 5.234 + 0.0423 = 5.276, and

$$
-\frac{Z_\alpha}{V} = \frac{110.8 \times 5.276}{3.591 \times 24} = 6.78\ \text{s}^{-1}
$$

$$
-M_q = \frac{110.8 \times 0.224^2 \times 10.33}{2 \times 24 \times 0.1575} = 7.60\ \text{s}^{-1}
$$

$$
\omega_n^2 = 139.8 + 7.60 \times 6.78 = 191.3\ \text{s}^{-2}
$$

$$
\omega_n = \sqrt{191.3} = 13.83\ \text{rad/s} \qquad\qquad \zeta = \frac{11.15 + 6.78}{2 \times 13.83} = 0.648
$$

$$
T = \frac{2\pi}{13.83\sqrt{1 - 0.648^2}} = 0.60\ \text{s}
$$

Without the camera the mass is 2.891 kg, $I_{yy}$ = 0.1554 kg·m², $C_{M_\alpha}$ = −0.701, and $C_D$ = 0.0405. The lighter aircraft follows its nose more quickly: $-Z_\alpha/V$ = 8.42 s⁻¹. With $-M_q$ = 7.70 s⁻¹ and a total pitch damping of 11.30 s⁻¹,

$$
\omega_n = \sqrt{112.0 + 7.70 \times 8.42} = 13.30\ \text{rad/s} \qquad\qquad \zeta = \frac{11.30 + 8.42}{2 \times 13.30} = 0.741
$$

and the period is 0.70 s. With the camera on board, the lift of the wing raised the frequency by about 17% and the damping ratio from 0.47 to 0.648. If you stop at the simple oscillator, you will underestimate both.

## The phugoid

After the short period has died out, the aircraft can still exchange height for speed. It dives a little, gains speed, gains lift, climbs, loses speed, and dives again.

:::{prf:definition} Phugoid
:label: def-phugoid

The {term}`phugoid` is the slow oscillation of speed, pitch angle, and height of an aircraft, during which the angle of attack hardly changes.
:::

Lanchester found its period more than a century ago from energy alone. If the angle of attack is constant and there is no drag, only the speed matters:

:::{math}
:label: eq-mt-lanchester
\omega_n = \sqrt{2}\,\frac{g}{V} \qquad\qquad T = \frac{\sqrt{2}\,\pi\,V}{g}
:::

At 24 m/s this gives

$$
T = \frac{\sqrt{2} \times \pi \times 24}{9.81} = 10.9\ \text{s}
$$

for any aircraft of any size and weight. For small aircraft this period is too short. Their pitch damping is large compared with their pitch stiffness, so the nose does not follow the curved path freely and the angle of attack does change a little. A correction puts the ratio of the two frequencies we already have into the formula:

:::{math}
:label: eq-mt-phugoid
\omega_{n,\text{ph}} = \sqrt{2}\,\frac{g}{V}\;\frac{\sqrt{-M_\alpha}}{\omega_{n,\text{sp}}}
:::

The correction comes from the complete longitudinal model of [page 10.4](modes-and-records.md) with the fast terms dropped. For the two loadings

$$
\omega_{n,\text{ph}} = \sqrt{2} \times \frac{9.81}{24} \times \frac{11.82}{13.83} = 0.494\ \text{rad/s}
$$

$$
\omega_{n,\text{ph}} = \sqrt{2} \times \frac{9.81}{24} \times \frac{10.58}{13.30} = 0.460\ \text{rad/s}
$$

**Damping.** The phugoid loses energy to the drag. In a dive the drag grows with speed, and if the throttle lever stays where it is, the thrust of a propeller falls with speed. Both slow the aircraft down:

:::{math}
:label: eq-mt-phugoid-damping
2\,\zeta\,\omega_n = \frac{1}{m}\left(\frac{2D}{V} - \frac{\partial T}{\partial V}\right)
:::

At 24 m/s and a fixed throttle the thrust of our propeller falls by 0.606 N for each m/s with the camera and by 0.597 N without it. Read this slope from your own operating points, at a speed 1 m/s below and 1 m/s above cruise with the same throttle. Then

$$
2\,\zeta\,\omega_n = \frac{1}{3.591}\left(\frac{2 \times 4.69}{24} + 0.606\right) = 0.278\ \text{s}^{-1}
$$

$$
\zeta = \frac{0.278}{2 \times 0.494} = 0.28
$$

and the period is 13.2 s. Without the camera the sum is 0.336 s⁻¹, so $\zeta = 0.336/(2 \times 0.460) = 0.37$ and the period is 14.7 s. The propeller does more than half of the damping. The textbook formula $\zeta = C_D/(\sqrt{2}\,C_L)$ counts only the drag of an aircraft with constant thrust and gives 0.09 for the first loading, so it would predict a phugoid that lasts three times longer than ours.

## The roll

:::{prf:definition} Roll mode and time constant
:label: def-roll-mode

The {term}`roll mode` is the motion of an aircraft that starts or stops rolling. It does not oscillate. Its {term}`time constant` $\tau$ is the time after which the roll rate has covered 63% of the way to its final value.
:::

In the roll equation only the roll inertia and the roll damping matter. There is no spring, so nothing brings the wings back and nothing oscillates. The time constant is

:::{math}
:label: eq-mt-roll
\tau = -\frac{1}{L_p}
:::

With the camera on board

$$
-L_p = \frac{110.8 \times 1.43^2 \times 0.567}{2 \times 24 \times 0.1651} = 16.2\ \text{s}^{-1}
$$

and $\tau = 1/16.2 = 0.062$ s. Without it, $I_{xx}$ = 0.1642 kg·m², $-L_p$ = 16.3 s⁻¹, and $\tau$ = 0.061 s. The camera sits near the roll axis, so taking it out does nothing here. A pilot cannot feel a delay this short. The aircraft seems to start rolling at once.

## The Dutch roll

:::{prf:definition} Dutch roll
:label: def-dutch-roll

The {term}`Dutch roll` is an oscillation in yaw, sideslip, and roll at the same time. The nose swings from side to side while the wings rock.
:::

If we look only at the yaw, it is again a mass on a spring with a damper. The spring is the {term}`yaw stiffness` and the mass is $I_{zz}$. The damper is the yaw damping of the fin, plus the side force, which bends the flight path as the lift did in pitch:

:::{math}
:label: eq-mt-dutch
\omega_n^2 = N_\beta + \frac{Y_\beta}{V}\,N_r \qquad\qquad 2\,\zeta\,\omega_n = -\left(N_r + \frac{Y_\beta}{V}\right)
:::

with

$$
N_\beta = \frac{\bar q S\,b}{I_{zz}}\,C_{n_\beta} \qquad N_r = \frac{\bar q S\,b^2}{2V I_{zz}}\,C_{n_r} \qquad \frac{Y_\beta}{V} = \frac{\bar q S}{m V}\,C_{Y_\beta}
$$

With the camera on board, $I_{zz}$ = 0.3004 kg·m²:

$$
N_\beta = \frac{110.8 \times 1.43 \times 0.0774}{0.3004} = 40.8\ \text{s}^{-2}
$$

$$
-N_r = \frac{110.8 \times 1.43^2 \times 0.1125}{2 \times 24 \times 0.3004} = 1.77\ \text{s}^{-1}
$$

$$
-\frac{Y_\beta}{V} = \frac{110.8 \times 0.490}{3.591 \times 24} = 0.63\ \text{s}^{-1}
$$

$$
\omega_n = \sqrt{40.8 + 1.77 \times 0.63} = 6.47\ \text{rad/s} \qquad \zeta = \frac{1.77 + 0.63}{2 \times 6.47} = 0.19
$$

The period is 0.99 s. Without the camera $I_{zz}$ = 0.2988 kg·m² and the three numbers are 41.0, 1.78, and 0.78, which give 6.51 rad/s, a damping ratio of 0.20, and again 0.99 s.

This formula leaves out the roll. The frequency comes out within 6% of the complete linear model. The damping ratio comes out too high, because the rolling motion takes damping away from the Dutch roll. For our example the full model gives 0.15 in place of 0.19. When you use the formula, say that it overestimates the damping.

## The stability of the spiral

:::{prf:definition} Spiral mode
:label: def-spiral-mode

The {term}`spiral mode` is the slow change of the bank angle after a disturbance, with the controls held still. If it is stable the wings come back to level by themselves. If it is unstable the bank grows slowly and the aircraft turns more and more tightly.
:::

Two effects compete. In a bank the aircraft slips toward the low wing, and the dihedral effect lifts that wing. At the same time the fin turns the nose toward the low side, and in that turn the outer wing flies faster and pushes the bank further. The spiral is stable when the first effect wins:

:::{math}
:label: eq-mt-spiral
C_{l_\beta}\,C_{n_r} > C_{n_\beta}\,C_{l_r}
:::

With the camera on board the left side is $0.104 \times 0.1125 = 0.0117$ and the right side $0.0774 \times 0.119 = 0.0092$. The spiral is stable. Without the camera the two sides are $0.102 \times 0.1125 = 0.0115$ and $0.0774 \times 0.103 = 0.0080$, so the spiral is stable as well. The two sides are close, and the result depends on derivatives we do not trust much. With the wing term of $C_{l_\beta}$ alone, the left side would be only $0.058 \times 0.1125 = 0.0065$, and the test would give an unstable spiral. Report the result as "near neutral" and check it in flight.

## All the modes together

{numref}`tbl-mt-modes` compares the results with the complete linear model of page 10.4, which has no approximations beyond the linear one.

:::{table} Modes of the example aircraft in cruise at 24 m/s, from the formulas of this page and from the complete linear model.
:label: tbl-mt-modes

<table>
<thead>
<tr><th scope="col" rowspan="2">Quantity</th><th scope="colgroup" colspan="2">Camera on board</th><th scope="colgroup" colspan="2">Camera removed</th></tr>
<tr><th scope="col">Formula</th><th scope="col">Full model</th><th scope="col">Formula</th><th scope="col">Full model</th></tr>
</thead>
<tbody>
<tr><th scope="row">Short period, natural frequency, rad/s</th><td>13.83</td><td>13.70</td><td>13.30</td><td>13.17</td></tr>
<tr><th scope="row">Short period, damping ratio</th><td>0.648</td><td>0.651</td><td>0.741</td><td>0.745</td></tr>
<tr><th scope="row">Short period, period, s</th><td>0.60</td><td>0.60</td><td>0.70</td><td>0.72</td></tr>
<tr><th scope="row">Phugoid, period, s</th><td>13.2</td><td>13.1</td><td>14.7</td><td>14.4</td></tr>
<tr><th scope="row">Phugoid, damping ratio</th><td>0.28</td><td>0.27</td><td>0.37</td><td>0.35</td></tr>
<tr><th scope="row">Roll, time constant, s</th><td>0.062</td><td>0.060</td><td>0.061</td><td>0.060</td></tr>
<tr><th scope="row">Dutch roll, natural frequency, rad/s</th><td>6.47</td><td>6.84</td><td>6.51</td><td>6.81</td></tr>
<tr><th scope="row">Dutch roll, damping ratio</th><td>0.19</td><td>0.15</td><td>0.20</td><td>0.16</td></tr>
<tr><th scope="row">Dutch roll, period, s</th><td>0.99</td><td>0.93</td><td>0.99</td><td>0.93</td></tr>
</tbody>
</table>

:::

The short period, the phugoid, and the roll come out within a few percent. The Dutch roll formula is less accurate, mainly in damping.

## How a design change moves the short period

The formulas show what a design change does to the motion. Look again at [](#eq-mt-short) and ask what each change does to the spring, the damper, and the mass.

**The center of gravity moves aft.** The spring gets weaker, because $C_{M_\alpha}$ is minus the static margin times the lift-curve slope. The damper and the mass hardly change. The frequency falls and the damping ratio rises. The nose returns more slowly after a gust.

**The tail goes farther back.** The spring grows with the tail arm and the damper with its square. The frequency and the damping ratio both rise. The nose feels firm and settles at once. In a real aircraft the longer tail also moves the center of gravity aft and adds inertia, so do not expect all of the gain.

**The battery and the motor go farther from the center of gravity**, one ahead and one behind, so that the center of gravity stays. Only the mass of the oscillator changes. The frequency falls and the damping ratio falls a little. The aircraft starts to pitch later and overshoots more.

What the pilot feels most is the elevator needed to change the flight path. In a steady pull-up the pitch rate is $q = \Delta n\,g/V$ and the angle of attack is constant. The elevator for one more g is then

:::{math}
:label: eq-mt-elevator
\frac{\delta_e}{\Delta n} = \frac{g}{M_{\delta_e}}\left(\frac{M_\alpha}{Z_\alpha} - \frac{M_q}{V}\right)
:::

with $M_{\delta_e} = \bar q S \bar c\,C_{M_{\delta_e}}/I_{yy}$, which is −183 s⁻² for the example. With the camera on board the aircraft needs 3.6° of up elevator per g. The formula leaves out the lift that the raised elevator takes away from the tail, which adds about 8%.

{numref}`tbl-mt-changes` gives the short period after each of the three changes, one at a time, and {numref}`fig-mt-steps` shows the response to one degree of up elevator.

:::{table} The short period of the example aircraft with the camera on board after one change at a time, from the formulas of this page.
:label: tbl-mt-changes

| Change | $C_{M_\alpha}$ | $C_{M_q}$ | Frequency, rad/s | Damping ratio | Period, s | Up elevator per g, degrees |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| None | −0.887 | −10.3 | 13.8 | 0.65 | 0.60 | 3.6 |
| Center of gravity 11 mm aft, 5% of the chord | −0.625 | −10.3 | 12.2 | 0.73 | 0.75 | 2.9 |
| Tail arm 20% longer, 110 mm, same tail area | −1.110 | −14.9 | 15.8 | 0.72 | 0.58 | 3.9 |
| Pitch inertia 20% larger | −0.887 | −10.3 | 12.6 | 0.64 | 0.65 | 3.6 |

:::

To make the pitch inertia 20% larger you would need, for example, two items of 100 g, one 0.40 m ahead of the center of gravity and one 0.40 m behind it: $2 \times 0.100 \times 0.40^2 = 0.032$ kg·m².

:::{figure} figures/p103-step-cases.svg
:label: fig-mt-steps
:alt: A plot of the change of load factor, from 0 to 0.4 g, against time, from 0 to 1 second after the elevator goes up by one degree. Four curves rise in about 0.2 seconds, overshoot slightly, and settle before 0.6 seconds. As designed, the solid curve settles at 0.28 g. With the center of gravity 11 millimeters aft, the dashed curve settles highest, at 0.35 g. With the tail arm 20 percent longer, the dotted curve settles lowest, at 0.26 g. With the pitch inertia 20 percent larger, the dash-dot curve starts later than the solid one, overshoots a little more, and settles at the same value.
:width: 80%

Computed change of load factor after one degree of up elevator, for the example aircraft with the camera on board and for the three changes. The center of gravity and the tail arm change how much the aircraft responds. The inertia changes only how it gets there.
:::

In the words of a pilot, with the center of gravity aft the elevator is touchy and the nose wanders. With a longer tail the pitch is solid. With more inertia the nose feels heavy, slow to start and slow to stop. When you hear one of these comments on [page 10.5](using-a-simulator.md), you know where to look.

:::{admonition} Your RFP
:class: rfp

- What are the spring, the damper, and the mass of your aircraft in pitch, with numbers and units, in both loadings?
- Which short period, phugoid period, roll time constant, and Dutch roll frequency do you expect in the simulator?
- By how much does the short period change between your most forward and most aft center of gravity, and which of the two will the pilot prefer?
- If your battery has to move to fix the balance, what happens to the pitch inertia, and does it matter?
:::

:::{important} Summary
- In pitch the aircraft is an oscillator with the spring $-\bar q S\bar c\,C_{M_\alpha}$, the damper from $C_{M_q} + C_{M_{\dot\alpha}}$, and the mass $I_{yy}$. The lift of the wing adds damping and stiffness, and [](#eq-mt-short) includes it.
- The phugoid is an exchange of height and speed, the roll is damping against inertia, and the Dutch roll is a yaw oscillator that loses damping to the roll.
- Center of gravity, tail arm, and inertia change the spring, the damper, and the mass. Predict the change with the formulas before you try it in the simulator.
:::

:::{exercise} For discussion
:label: ex-motion-theory

1. The aircraft flies the same trim at a field at 1,500 m, where the air is thinner, with the same airspeed reading. Which terms of [](#eq-mt-short) change?
2. In what way does the short period of the example change with speed, if the center of gravity and the loading stay the same? Look at which terms contain $\bar q$ and which contain $\bar q/V$.
3. A teammate proposes to fix a slow, wandering nose with a larger elevator. Use {numref}`tbl-mt-parts` to explain what a larger elevator changes and what it does not.
4. The phugoid of the example is well damped with the throttle fixed. What happens to it if an autopilot holds the thrust constant?
5. At which static margin does the spring of {numref}`fig-mt-spring` vanish? Does the short period of [](#eq-mt-short) become unstable at that point?
:::

## References

- Caughey, D. A. (2011). *Introduction to Aircraft Stability and Control: Course Notes for M&AE 5070*. Cornell University.
- Etkin, B., & Reid, L. D. (1996). *Dynamics of Flight: Stability and Control* (3rd ed.). Wiley.
- How, J. P. (2004). *Aircraft Stability and Control* (16.333 lecture notes). Massachusetts Institute of Technology.
- Nelson, R. C. (1998). *Flight Stability and Automatic Control* (2nd ed.). McGraw-Hill.

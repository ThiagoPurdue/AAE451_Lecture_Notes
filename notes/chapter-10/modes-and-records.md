---
title: "10.4 The five modes and how to measure them"
short_title: 10.4 Modes and records
---

You computed the motion of your aircraft with short formulas. Now you will measure it. This page first gives the computer solution of the complete linear model, so that you know the right answer. Then it shows how to read the same numbers from a recorded response, as you will do with the simulator and later with the flight log.

The skill to learn is reading a record. To read a damping ratio of 0.15 from a recorded curve, you choose the input that shows the motion, find the peaks, and turn them into a number.

:::{note} Key takeaways
- A small disturbance makes the aircraft move in five ways at once: {term}`short period`, {term}`phugoid`, {term}`roll mode`, {term}`Dutch roll`, and {term}`spiral mode`. Each one is an eigenvalue of the linear model.
- The [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) has a short period of 0.60 s, a Dutch roll of 0.93 s, and a phugoid of 13.1 s in cruise. It rolls with a {term}`time constant` of 0.060 s, and its spiral is stable but slow.
- One {term}`doublet` on each control, from trimmed flight, shows four of the five modes. Release the controls, keep them still, and record long enough.
- Two peaks one cycle apart give the damping ratio through the {term}`logarithmic decrement`.
:::

## The complete linear model

Page 10.3 covered one motion at a time. With all four longitudinal equations kept together, the small changes of speed $u$, angle of attack $\alpha$, pitch rate $q$, and pitch angle $\theta$ follow

:::{math}
:label: eq-mr-long
\begin{bmatrix} \dot u \\ \dot\alpha \\ \dot q \\ \dot\theta \end{bmatrix} =
\begin{bmatrix}
X_u & X_\alpha & 0 & -g \\
Z_u/V & Z_\alpha/V & 1 + Z_q/V & 0 \\
M_{\dot\alpha} Z_u/V & M_\alpha + M_{\dot\alpha} Z_\alpha/V & M_q + M_{\dot\alpha}(1 + Z_q/V) & 0 \\
0 & 0 & 1 & 0
\end{bmatrix}
\begin{bmatrix} u \\ \alpha \\ q \\ \theta \end{bmatrix}
:::

Each row is one equation. The first is the balance of forces along the path, the second the balance across it, the third the pitching moment, and the fourth is the relation between the pitch rate and the pitch angle. Four of the terms are new:

:::{math}
:label: eq-mr-new
\begin{aligned}
X_u &= -\frac{1}{m}\left(\frac{2D}{V} - \frac{\partial T}{\partial V}\right) \\
X_\alpha &= \frac{\bar q S}{m}\left(C_L - C_{D_\alpha}\right) \\
Z_u &= -\frac{2\,\bar q S\,C_L}{m V} \\
Z_q &= -\frac{\bar q S\,\bar c}{2 m V}\,C_{L_q}
\end{aligned}
:::

The lateral motion has the sideslip $\beta$, the roll rate $p$, the yaw rate $r$, and the bank angle $\phi$. The product of inertia mixes the roll and the yaw equations, so it is easier to write a matrix on both sides:

:::{math}
:label: eq-mr-lat
\begin{bmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & -I_{xz}/I_{xx} & 0 \\
0 & -I_{xz}/I_{zz} & 1 & 0 \\
0 & 0 & 0 & 1
\end{bmatrix}
\begin{bmatrix} \dot\beta \\ \dot p \\ \dot r \\ \dot\phi \end{bmatrix} =
\begin{bmatrix}
Y_\beta/V & 0 & Y_r/V - 1 & g/V \\
L_\beta & L_p & L_r & 0 \\
N_\beta & N_p & N_r & 0 \\
0 & 1 & 0 & 0
\end{bmatrix}
\begin{bmatrix} \beta \\ p \\ r \\ \phi \end{bmatrix}
:::

The dimensional derivatives are built as on page 10.3: a force coefficient times $\bar q S/m$, a moment coefficient times $\bar q S \bar c$ or $\bar q S b$ over its inertia, and one more factor $\bar c/(2V)$ or $b/(2V)$ for a rate. For the example with the camera on board, solving the two rows with $I_{xz}$ gives

$$
A_\text{long} = \begin{bmatrix}
-0.28 & 4.70 & 0 & -9.81 \\
-0.034 & -6.78 & 0.975 & 0 \\
0.121 & -115.6 & -11.1 & 0 \\
0 & 0 & 1 & 0
\end{bmatrix}
$$

$$
A_\text{lat} = \begin{bmatrix}
-0.63 & 0 & -0.989 & 0.409 \\
-98.0 & -16.26 & 3.36 & 0 \\
38.96 & -0.93 & -1.70 & 0 \\
0 & 1 & 0 & 0
\end{bmatrix}
$$

Look for the numbers you know. The entry −115.6 comes mostly from the spring $M_\alpha$, −11.1 is the pitch damping, and −16.26 is the roll damping $L_p$.

## From eigenvalues to modes

Left alone after a disturbance, a linear system moves as a sum of terms $e^{\lambda t}$, where each $\lambda$ is an eigenvalue of the matrix. A real eigenvalue is a motion that grows or dies without swinging. A pair of complex eigenvalues is an oscillation:

:::{math}
:label: eq-mr-eigen
\lambda = -\zeta\,\omega_n \pm i\,\omega_n\sqrt{1 - \zeta^2}
:::

If the real part is negative, the motion dies out. The natural frequency is the distance of $\lambda$ from zero, and the rest follows:

:::{math}
:label: eq-mr-read
\omega_n = |\lambda| \qquad \zeta = -\frac{\text{Re}(\lambda)}{|\lambda|} \qquad T = \frac{2\pi}{\text{Im}(\lambda)} \qquad t_{1/2} = \frac{\ln 2}{|\text{Re}(\lambda)|}
:::

The time to half amplitude $t_{1/2}$ is often the most useful of the four, because you can see it on a plot. If the real part is positive, the same formula gives the time to double.

MATLAB computes the eigenvalues:

```matlab
A = [Xu        Xa              0                    -g
     Zu/V      Za/V            1 + Zq/V              0
     Mad*Zu/V  Ma + Mad*Za/V   Mq + Mad*(1 + Zq/V)   0
     0         0               1                     0];
lambda = eig(A)
wn     = abs(lambda)
zeta   = -real(lambda)./wn
T      = 2*pi./abs(imag(lambda))
```

For the example, the fast pair of $A_\text{long}$ is $\lambda = -8.92 \pm 10.40\,i$. By hand,

$$
\omega_n = \sqrt{8.92^2 + 10.40^2} = 13.7\ \text{rad/s} \qquad\qquad \zeta = \frac{8.92}{13.7} = 0.65
$$

$$
T = \frac{2\pi}{10.40} = 0.60\ \text{s} \qquad\qquad t_{1/2} = \frac{\ln 2}{8.92} = 0.08\ \text{s}
$$

:::{table} The modes of the example aircraft in cruise at 24 m/s, from the eigenvalues of the complete linear model. A motion that does not swing has no frequency, damping ratio, or period.
:label: tbl-mr-modes

<table>
<thead>
<tr><th scope="col">Mode</th><th scope="col">Eigenvalue, 1/s</th><th scope="col">Natural frequency, rad/s</th><th scope="col">Damping ratio</th><th scope="col">Period, s</th><th scope="col">Time to half, s</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" colspan="6">Camera on board</th></tr>
<tr><th scope="row">Short period</th><td>−8.92&nbsp;± 10.40&nbsp;i</td><td>13.70</td><td>0.651</td><td>0.60</td><td>0.08</td></tr>
<tr><th scope="row">Phugoid</th><td>−0.133&nbsp;± 0.480&nbsp;i</td><td>0.50</td><td>0.27</td><td>13.1</td><td>5.2</td></tr>
<tr><th scope="row">Roll</th><td>−16.5</td><td>none</td><td>none</td><td>none</td><td>0.042</td></tr>
<tr><th scope="row">Dutch roll</th><td>−1.01&nbsp;± 6.77&nbsp;i</td><td>6.84</td><td>0.15</td><td>0.93</td><td>0.69</td></tr>
<tr><th scope="row">Spiral</th><td>−0.019</td><td>none</td><td>none</td><td>none</td><td>36</td></tr>
<tr><th scope="rowgroup" colspan="6">Camera removed</th></tr>
<tr><th scope="row">Short period</th><td>−9.81&nbsp;± 8.79&nbsp;i</td><td>13.17</td><td>0.745</td><td>0.72</td><td>0.07</td></tr>
<tr><th scope="row">Phugoid</th><td>−0.163&nbsp;± 0.435&nbsp;i</td><td>0.46</td><td>0.35</td><td>14.4</td><td>4.3</td></tr>
<tr><th scope="row">Roll</th><td>−16.6</td><td>none</td><td>none</td><td>none</td><td>0.042</td></tr>
<tr><th scope="row">Dutch roll</th><td>−1.10&nbsp;± 6.72&nbsp;i</td><td>6.81</td><td>0.16</td><td>0.93</td><td>0.63</td></tr>
<tr><th scope="row">Spiral</th><td>−0.029</td><td>none</td><td>none</td><td>none</td><td>24</td></tr>
</tbody>
</table>

:::

The modes differ widely in speed. The roll is over in a tenth of a second and the spiral takes more than half a minute, so one record cannot show all of them.

:::{tip} Small aircraft are quick
Aircraft of the same shape swing faster when they are smaller. The period goes with the square root of the size. The Navion, a light aircraft with a span of 10.2 m whose data appear on page 10.2, has a Dutch roll of 2.7 s (Teper, 1969). Its span is about seven times that of the example and $\sqrt{10.2/1.43} = 2.7$, so scaled up the Dutch roll of the example would take $0.93 \times 2.7 = 2.5$ s. It is the same motion, but the pilot on the ground has about a third of the time to react to it.
:::

## What sets each mode, and what improves it

:::{table} The five modes: what you see, what sets them, and the design change that helps.
:label: tbl-mr-design

| Mode | What you see | What sets it | Change that improves it | What the change costs |
| --- | --- | --- | --- | --- |
| Short period | the nose returns after a gust or a pull | static margin, tail area and arm, pitch inertia | center of gravity forward, or more tail | more elevator to trim and to flare, weight |
| Phugoid | slow exchange of height and speed | drag, slope of the propeller thrust | rarely worth a design change, because the pilot holds the speed | more drag, if you add drag to damp it |
| Roll | how quickly a roll starts and stops | roll damping of the wing, roll inertia | heavy items near the centerline, larger ailerons for a higher roll rate | servo torque, adverse yaw |
| Dutch roll | the tail wags and the wings rock | fin area and arm, dihedral | larger fin or longer arm, less dihedral | weight, more rudder in a crosswind, a slower spiral |
| Spiral | the bank slowly grows or dies out | dihedral effect against the fin | more dihedral | less damping of the Dutch roll |

:::

The last two rows work against each other. {numref}`tbl-mr-fin` shows this for the example. Twice the dihedral brings the wings level more than twice as fast and takes damping from the Dutch roll. A fin 20% larger does the opposite.

:::{table} Two design changes and their effect on the Dutch roll and on the spiral of the example aircraft, camera on board, from the complete linear model.
:label: tbl-mr-fin

| Design | Dutch roll frequency, rad/s | Dutch roll damping ratio | Dutch roll, time to half, s | Spiral, time to half, s |
| --- | ---: | ---: | ---: | ---: |
| As designed, dihedral 2° | 6.8 | 0.15 | 0.69 | 36 |
| Dihedral 4° | 7.0 | 0.13 | 0.76 | 14 |
| Fin area 20% larger | 7.8 | 0.16 | 0.57 | 54 |

:::

## How an error in a derivative changes a mode

The derivatives are estimates. Before you compare with a record, find out how much an error in one of them matters. For the example, one derivative at a time was changed by 30% and the eigenvalues were solved again.

:::{table} The effect of a 30% error in one derivative on the mode it matters to most, for the example aircraft with the camera on board.
:label: tbl-mr-errors

| Derivative | What it changes | 30% smaller | As estimated | 30% larger |
| --- | --- | --- | --- | --- |
| pitch stiffness, $C_{M_\alpha}$ | short period frequency, rad/s | 12.1 | 13.7 | 15.1 |
| pitch damping, $C_{M_q}$ | short period damping ratio | 0.59 | 0.65 | 0.71 |
| roll damping, $C_{l_p}$ | roll time constant, s | 0.084 | 0.060 | 0.047 |
| yaw stiffness, $C_{n_\beta}$ | Dutch roll frequency, rad/s | 5.9 | 6.8 | 7.7 |
| yaw damping, $C_{n_r}$ | Dutch roll damping ratio | 0.11 | 0.15 | 0.18 |
| dihedral effect, $C_{l_\beta}$ | spiral | doubles in 77 s | halves in 36 s | halves in 15 s |

:::

The frequencies change less than the derivatives, because they go with the square root of the stiffness. The damping ratio of the Dutch roll changes more. You cannot trust the predicted sign of the spiral, because an ordinary error in the dihedral effect turns a stable spiral into an unstable one.

## What good handling looks like

The numbers above only help if you know which values pilots like. The usual source is the military specification MIL-F-8785C, written for piloted aircraft. {numref}`tbl-mr-limits` gives its best level for small, light aircraft in cruise, as tabulated by Capello et al. (2012), who compared it with a small uncrewed aircraft.

:::{table} Limits of the best level of MIL-F-8785C for small, light aircraft in cruise (Capello et al., 2012) and the example aircraft.
:label: tbl-mr-limits

| Mode | Quantity | Limit | Camera on board | Camera removed |
| --- | --- | --- | ---: | ---: |
| Short period | damping ratio | 0.30 to 2.00 | 0.651 | 0.745 |
| Phugoid | damping ratio | at least 0.04 | 0.27 | 0.35 |
| Roll | time constant, s | at most 1.4 | 0.060 | 0.060 |
| Dutch roll | damping ratio | at least 0.08 | 0.15 | 0.16 |
| Dutch roll | damping ratio times natural frequency, rad/s | at least 0.15 | 1.0 | 1.1 |
| Dutch roll | natural frequency, rad/s | at least 0.4 | 6.84 | 6.81 |
| Spiral | time to double, s | at least 20 | stable | stable |

:::

An older edition of the federal rules for small airplanes, 14 CFR 23.181, requires a Dutch roll that shrinks to one tenth of its size in seven cycles, which is a damping ratio of about 0.05.

:::{warning} Use these limits with care
These limits describe what a pilot sitting inside a full-size aircraft wants. Your pilot stands on the ground, sees the aircraft from far away, and feels no acceleration. Your aircraft also moves several times faster. Almost any small aircraft meets the limit of 1.4 s in roll, so meeting it shows little. Capello et al. (2012) point out that the frequency limits of the short period do not suit small aircraft either, which is why the table leaves them out. Use the damping ratios to find a mode that is far outside the limits, and let the pilot judge the rest.
:::

## Choosing the input

:::{prf:definition} Step and doublet
:label: def-inputs

A {term}`step input` moves a control quickly to a new position and holds it there. A {term}`doublet` moves it to one side, then for the same time to the other side, and returns it to where it started.
:::

The two halves of a doublet cancel. The aircraft comes back near the condition where it started, and only its own motion is left. That is why you fly a doublet on each control in A10. How long you hold each side depends on what you want to see:

- **To see a swing, time the doublet to the mode.** A doublet puts most of its energy at the frequency of a mode when each half lasts about 0.37 of the period of that mode. For the Dutch roll of the example that is $0.37 \times 0.93 = 0.34$ s on each side, a quick left and right of the stick. A longer half, up to half a period, gives a larger swing, but it also pushes the slower modes more.
- **To see where a quick motion ends, hold each side until the motion is over.** The roll and the short period of a small aircraft die out before they complete a cycle. Hold the control longer than they last, and each half of the doublet works as a step. In the example 0.3 s is enough for the roll and 0.5 s for the short period. Holding the elevator for 1 s on each side also gives the phugoid a push that you can read later.

:::{table} The three doublets of A10 and one more run for the spiral. All start from trimmed, level flight at cruise speed. The times are for the example aircraft.
:label: tbl-mr-inputs

| Input | Hold each side | What it shows | What to record | How long |
| --- | --- | --- | --- | --- |
| Elevator doublet | 1 s | first half: overshoot and settling time of the short period; after the release: the phugoid | elevator, angle of attack, pitch rate, airspeed | 60 s |
| Aileron doublet | 0.3 s | first half: steady roll rate and time constant of the roll; then {term}`adverse yaw` | ailerons, roll rate, sideslip | 5 s |
| Rudder doublet | 0.34 s | the Dutch roll, and the sign of the {term}`dihedral effect` | rudder, yaw rate, roll rate, sideslip | 5 s |
| Bank of 5° to 10°, then controls centered | not a doublet | the spiral | bank angle | 60 s |

:::

Follow these rules to get a record you can read:

- **Turn the stabilization off.** In ArduPilot use the mode `MANUAL`. In `STABILIZE` or `FBWA` the autopilot moves the surfaces to stop exactly the motion you want to see, and you would measure the autopilot.
- **Set the wind and the turbulence to zero** in the simulator. In flight, fly early in the morning.
- **Trim first.** Wait until speed, height, and attitude are steady with the stick centered, and record five seconds of that before the input.
- **Keep the input small.** In the example, 2° of elevator changes the angle of attack by 2° and the airspeed by 1.6 m/s, 3° of aileron gives 42 degrees per second, and a 3° rudder doublet gives 7° of sideslip. Then repeat with twice the input. If the response does not double, you have left the linear range.
- **Release and wait.** After the input the controls stay still. Every correction by the pilot spoils the decay.
- **Record the surface, not only the stick.** Time starts when the surface moves.
- **Record fast enough.** Twenty points in one cycle draw a smooth curve. For the short period of the example this means $20/0.60 = 33$ points per second.

:::{warning} Check the rate of your log
The log that FlightGear writes has 2 values per second, with the motion cut to one decimal. That is enough for the phugoid and for the spiral, but not for the other three modes. Use the log of ArduPilot, which has the attitude (message `ATT`) at up to 25 values per second when fast attitude logging is selected, the rotation rates `GyrX`, `GyrY`, and `GyrZ` in rad/s (message `IMU`), and estimates of angle of attack and sideslip (message `AOA`).
:::

## Reading the Dutch roll

{numref}`fig-mr-dutch` shows the yaw rate of the example after a rudder doublet. The first swings belong to the input. Start reading after the rudder is back in the center.

:::{figure} figures/p104-rudder-doublet.svg
:label: fig-mr-dutch
:alt: Two plots against time from 0 to 5 seconds. In the upper one the rudder goes to plus 3 degrees for 0.34 seconds, to minus 3 degrees for 0.34 seconds, and back to zero, where it stays, labeled controls held still. In the lower one the yaw rate swings between about plus 38 and minus 35 degrees per second and then dies out inside a dash-dot envelope. Three minima are marked with dots: minus 34.8 at 1.00 seconds, minus 13.5 at 1.93 seconds, and minus 5.3 at 2.86 seconds.
:width: 85%

Computed yaw rate of the example aircraft after a rudder doublet of 3° in cruise, from the six equations of motion. The three marked minima are one cycle apart. The time between them gives the period and their ratio gives the damping.
:::

**Period.** Measure over as many cycles as you can and divide. Two cycles take

$$
T = \frac{2.86 - 1.00}{2} = 0.93\ \text{s}
$$

:::{prf:definition} Logarithmic decrement
:label: def-decrement

The {term}`logarithmic decrement` $\delta$ is the natural logarithm of the ratio of two peaks on the same side that are one cycle apart. If the peaks $x_0$ and $x_n$ are $n$ cycles apart,

$$
\delta = \frac{1}{n}\ln\frac{x_0}{x_n} \qquad\qquad \zeta = \frac{\delta}{\sqrt{4\pi^2 + \delta^2}}
$$

For a damping ratio below about 0.3, $\zeta \approx \delta/(2\pi)$ is close enough.
:::

From the first two minima

$$
\delta = \ln\frac{34.8}{13.5} = 0.95 \qquad\qquad \zeta = \frac{0.95}{\sqrt{4\pi^2 + 0.95^2}} = 0.15
$$

The first and the third minima give almost the same number: $\ln(34.8/5.3)/2 = 0.94$. Use this as a test. If the decrement changes from cycle to cycle, the motion is not a single mode, or somebody touched the controls. The natural frequency is

$$
\omega_n = \frac{2\pi}{0.93\sqrt{1 - 0.15^2}} = 6.8\ \text{rad/s}
$$

## Reading the phugoid

Hold the elevator up for one second, down for one second, and let go. {numref}`fig-mr-elevator` shows the example with 2° of elevator. The pitching is over half a second after the release. The airspeed swings for most of a minute.

The speed before the input is never perfectly steady in a real record, so do not measure the peaks from it. Use the swings between one extreme and the next. Leave out the first dip, which belongs to the input. The three extremes $x_1$, $x_2$, and $x_3$ after it are half a cycle apart, and the logarithmic decrement is

:::{math}
:label: eq-mr-swings
\delta = 2\,\ln\frac{|x_1 - x_2|}{|x_2 - x_3|}
:::

:::{figure} figures/p104-elevator-doublet.svg
:label: fig-mr-elevator
:alt: Three plots against time. The first shows the elevator at minus 2 degrees for one second, plus 2 degrees for one second, and then zero, labeled controls held still. The second, over the same four seconds, shows the change of the angle of attack. It rises to a first peak of 2.08 degrees at 0.30 seconds and settles at 1.96 degrees, goes to about minus 2 degrees in the second half, and returns to zero after the release with one small overshoot. The third shows the airspeed for fifty seconds. It dips to 22.4 meters per second, rises to an extreme marked 1, 24.91 at 6.70 seconds, falls to 2, 23.62 at 13.26 seconds, rises to 3, 24.16 at 19.79 seconds, and settles at 24.
:width: 85%

Computed response of the example aircraft to an elevator doublet of 2° in cruise, from the six equations of motion. One input shows the short period in the first second and the phugoid in the first minute. The numbered points are the three extremes used to read the phugoid.
:::

In the example the extremes are 24.91, 23.62, and 24.16 m/s, at 6.70, 13.26, and 19.79 s. The first and the third are one cycle apart:

$$
T = 19.79 - 6.70 = 13.1\ \text{s}
$$

$$
\delta = 2\,\ln\frac{1.29}{0.54} = 1.74 \qquad\qquad \zeta = \frac{1.74}{\sqrt{4\pi^2 + 1.74^2}} = 0.27
$$

Both agree with the eigenvalue. Leave the throttle where it is during the whole record. If the swings are too small for your log, repeat the run with a larger input.

:::{tip} A single step is not enough
If you move the elevator and keep it there, the aircraft swings about a new speed, and the period of the phugoid grows with speed. After a step of 0.5° up the example settles at 22.1 m/s, and the period is about one second shorter than in cruise. After 0.5° down it settles at 26.4 m/s, and the period is about one second longer.
:::

## Reading the short period

The short period of a stable small aircraft is usually so well damped that there are no cycles to count. If your record does show two peaks on the same side, use the logarithmic decrement as for the Dutch roll. If not, two other numbers describe it. The overshoot $\text{OS}$ is how far the motion goes past its final value, as a fraction of that value. The {term}`settling time` $t_s$ is the time until the motion stays within 5% of the final value. Compute both from your natural frequency and damping ratio before you look at the record:

:::{math}
:label: eq-mr-settle
\text{OS} = \exp\left(\frac{-\pi\,\zeta}{\sqrt{1 - \zeta^2}}\right) \qquad\qquad t_s \approx \frac{3}{\zeta\,\omega_n}
:::

The 3 is there because $e^{-3} = 0.05$. For the example, with the values of {numref}`tbl-mr-modes`,

$$
\text{OS} = \exp\left(\frac{-\pi \times 0.651}{\sqrt{1 - 0.651^2}}\right) = 0.068 \qquad\qquad t_s = \frac{3}{0.651 \times 13.70} = 0.34\ \text{s}
$$

Now read the record. While the elevator is held up, the first half of the doublet is a step, and the angle of attack in the second plot of {numref}`fig-mr-elevator` does what the formulas describe. It peaks at 2.08° and falls back to 1.96°:

$$
\text{OS} = \frac{2.08 - 1.96}{1.96} = 0.061
$$

After 0.35 s it stays within 5% of 1.96°. The overshoot is 6% where you computed 7%, and the settling time is 0.35 s where you computed 0.34 s. These differences are within the accuracy of reading the record.

You can also go the other way, from the record to the frequency and the damping ratio. With the time $t_p$ from the start of the input to the peak,

:::{math}
:label: eq-mr-overshoot
\zeta = \frac{-\ln(\text{OS})}{\sqrt{\pi^2 + \ln^2(\text{OS})}} \qquad\qquad \omega_n = \frac{\pi}{t_p\sqrt{1 - \zeta^2}}
:::

The peak comes after 0.30 s, and $-\ln(0.061) = 2.80$, so

$$
\zeta = \frac{2.80}{\sqrt{\pi^2 + 2.80^2}} = 0.67 \qquad\qquad \omega_n = \frac{\pi}{0.30\sqrt{1 - 0.67^2}} = 14.1\ \text{rad/s}
$$

Read the final value soon after the peak. A second later the phugoid has begun and the curve drifts away.

This reading is difficult, because an overshoot of 0.12° is hard to see in a log. If you cannot see one, do not invent a number: write "damping ratio above 0.6" and report the settling time. There is also a second way. Solve the linear model in MATLAB with the recorded elevator as the input, draw the response over the record, and change $C_{M_\alpha}$ and $C_{M_q}$ until the two curves agree. The result is a measurement of the two derivatives.

:::{warning} The pitch rate overshoots more
The nose has to turn faster than the flight path to build the angle of attack, so the pitch rate goes far past its final value. In the example it reaches 19 degrees per second and falls back to 12. Equations [](#eq-mr-settle) and [](#eq-mr-overshoot) hold for the angle of attack, and for the load factor, which follows it. If your log has only the pitch rate, draw the pitch rate of the linear model over it.
:::

## Reading the roll

Compute the steady roll rate first. In a steady roll the ailerons and the roll damping balance, as on [page 5.5](../chapter-5/control-surfaces.md), and with 3° of aileron the example should roll at

$$
p = \frac{2V}{b}\,\frac{C_{l_{\delta_a}}}{-C_{l_p}}\,\delta_a = \frac{2 \times 24}{1.43} \times \frac{0.261}{0.567} \times 3^\circ = 46\ \text{degrees per second}
$$

{numref}`fig-mr-roll` shows the record. The first 0.3 s are the first half of the aileron doublet. In the figure the ailerons stay there for a full second, so that you can see what follows. The roll rate builds up and levels off, and the time constant is the time to 63% of the level value.

:::{figure} figures/p104-roll-step.svg
:label: fig-mr-roll
:alt: The roll rate against time in the second after a step of 3 degrees of aileron. It rises steeply, reaches 26 degrees per second after 0.05 seconds, where a dot is marked as 63 percent, and levels off at 42 degrees per second after 0.2 seconds. It then falls to about 34 at 0.57 seconds and rises again, with the note that the Dutch roll starts and changes the roll rate.
:width: 80%

Computed roll rate of the example aircraft after a step of 3° of aileron in cruise. The time constant is read at 63% of the level part. The slower wave that follows is the Dutch roll, started by the adverse yaw of the ailerons.
:::

The rate levels off at 42 degrees per second, 9% below the calculation, because the aircraft starts to slip and to yaw before the roll has settled. The value $0.63 \times 42 = 26$ is reached after 0.05 s, and the eigenvalue gives 0.060 s. The record cannot be read more closely. Two more things limit this measurement in practice. At 25 points per second there is one point in 0.04 s. A real servo also needs a few hundredths of a second to move the aileron, so in flight you measure the servo as much as the aircraft. Report the time constant as "less than 0.1 s" if that is what your record supports.

The steady roll rate is the more useful number for the pilot and the easier one to read. If it is far from the calculation, look at $C_{l_{\delta_a}}$ first.

## Reading the spiral

Bank the aircraft by a few degrees, center the ailerons and the rudder, and watch the bank angle ({numref}`fig-mr-spiral`). Wait two or three seconds for the roll and the Dutch roll to finish. If the bank angle shrinks, the spiral is stable.

:::{figure} figures/p104-spiral.svg
:label: fig-mr-spiral
:alt: The bank angle in degrees against time for 60 seconds with the controls centered, starting at 5 degrees. The solid curve, labeled all terms of the dihedral effect, stable, falls to 3.2 degrees at 20 seconds and to 1.5 degrees at 60 seconds. The dashed and dotted curve, labeled without the fin term, unstable, grows to 15 degrees at 60 seconds.
:width: 85%

Computed bank angle of the example aircraft released from a bank of 5°. The two curves differ only in the contribution of the fin to the dihedral effect. The spiral of the example is stable, but not by much.
:::

In the record the bank is 3.20° at 20 s and 1.79° at 50 s, so the time to half amplitude is

$$
t_{1/2} = \frac{30 \times \ln 2}{\ln(3.20/1.79)} = 36\ \text{s}
$$

The second curve leaves out the fin term of $C_{l_\beta}$, as an estimate from the wing alone does. The same aircraft then appears unstable. A slowly growing bank is not dangerous for a pilot who watches, because each small correction starts it again from zero. It matters when nobody is watching, as in automatic flight. Before you call a spiral unstable, check that the aircraft is trimmed in roll: a wing that is heavier on one side, or the torque of the propeller, gives the same record.

## Comparing theory and record

:::{table} The modes of the example aircraft with the camera on board: formulas of page 10.3, eigenvalues of the linear model, and values read from the records of this page.
:label: tbl-mr-compare

| Quantity | Formula | Eigenvalue | Record |
| --- | ---: | ---: | ---: |
| Short period, natural frequency, rad/s | 13.83 | 13.70 | 14.1 |
| Short period, damping ratio | 0.648 | 0.651 | 0.67 |
| Short period, overshoot, % | 7 | 7 | 6 |
| Short period, settling time, s | 0.33 | 0.34 | 0.35 |
| Phugoid, period, s | 13.2 | 13.1 | 13.1 |
| Phugoid, damping ratio | 0.28 | 0.27 | 0.27 |
| Roll, time constant, s | 0.062 | 0.060 | 0.05 |
| Roll, steady rate with 3° of aileron, degrees per second | 46 | none | 42 |
| Dutch roll, natural frequency, rad/s | 6.47 | 6.84 | 6.8 |
| Dutch roll, damping ratio | 0.19 | 0.15 | 0.15 |
| Spiral, time to half, s | stable | 36 | 36 |

:::

Here the record comes from the same derivatives as the eigenvalues, so the small differences are the errors of reading. In your case the simulator computes its own derivatives, and the differences will be larger. Work through them in this order:

1. **The frequency of the short period.** It depends on $C_{M_\alpha}$, the inertia, and the speed. If it is off by 10%, the stiffness is off by 20% or more. Compare the static margins first, then $I_{yy}$.
2. **The frequency of the Dutch roll.** Compare $C_{n_\beta}$ and $I_{zz}$.
3. **The damping ratios.** Compare the rate derivatives. Then check that the stabilization was off.
4. **The period of the phugoid.** It depends mostly on the speed. If it is wrong, first check the airspeed of the record.
5. **A wrong sign anywhere.** Stop the comparison, because an aircraft whose sideslip does not make it roll away from the wind, or whose elevator works backward, has a mistake in its files.

:::{admonition} Your RFP
:class: rfp

- Which of your modes is the least damped, and in which loading?
- Which log will you use, how many points per second does it hold, and is that enough for your Dutch roll?
- How many cycles of your phugoid fit between two turns of the course, and how will you record it?
- Which design change would you make first if the pilot complained about the tail wagging?
:::

:::{important} Summary
- The complete linear model gives five modes. Read frequency, damping ratio, period, and time to half amplitude from each eigenvalue.
- Fly small doublets from trimmed flight, with the stabilization off and a fast log. Read the Dutch roll with the logarithmic decrement, the phugoid from the swings of the airspeed, the short period from its overshoot and settling time, the roll from its steady rate, and the spiral from the bank angle.
- More dihedral helps the spiral and hurts the Dutch roll, and a larger fin does the opposite. Do not trust the sign of a computed spiral.
:::

:::{exercise} For discussion
:label: ex-modes-and-records

1. A record of the yaw rate shows peaks of 20, 14, and 13 degrees per second on the same side, one cycle apart. What do you suspect?
2. Your team flies only one elevator step, nose up, and reports a phugoid 10% shorter than predicted. Is the prediction wrong?
3. The autopilot log has 10 attitude points per second. Which of the five modes of the example can you measure with it?
4. A teammate wants to double the fin to stop the tail from wagging. Use {numref}`tbl-mr-fin` and Chapter 5 to list everything that changes.
5. How would you measure the damping of the short period in flight, without an angle-of-attack sensor?
:::

## References

- ArduPilot. *Downloading and Analyzing Data Logs in Mission Planner*. ArduPilot Documentation. <https://ardupilot.org/plane/docs/common-downloading-and-analyzing-data-logs-in-mission-planner.html>
- ArduPilot. *Onboard Message Log Messages*. ArduPilot Documentation. <https://ardupilot.org/plane/docs/logmessages.html>
- Capello, E., Guglieri, G., Marguerettaz, P., & Quagliotti, F. (2012). Preliminary assessment of flying and handling qualities for mini-UAVs. *Journal of Intelligent & Robotic Systems*, 65(1-4), 43-61. DOI 10.1007/s10846-011-9565-5.
- Caughey, D. A. (2011). *Introduction to Aircraft Stability and Control: Course Notes for M&AE 5070*. Cornell University.
- Etkin, B., & Reid, L. D. (1996). *Dynamics of Flight: Stability and Control* (3rd ed.). Wiley.
- Federal Aviation Administration. (2011). *Dynamic stability*, 14 CFR 23.181.
- Nelson, R. C. (1998). *Flight Stability and Automatic Control* (2nd ed.). McGraw-Hill.
- Teper, G. L. (1969). *Aircraft Stability and Control Data* (NASA CR-96008). National Aeronautics and Space Administration.

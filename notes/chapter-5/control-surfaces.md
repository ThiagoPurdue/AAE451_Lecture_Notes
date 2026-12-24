---
title: "5.5 The vertical tail, the rudder, and the ailerons"
short_title: 5.5 Control surfaces
---

Pages 5.3 and 5.4 addressed longitudinal stability and trim, where the horizontal tail holds the trimmed pitch attitude and the elevator adjusts it. An aircraft must also remain stable and controllable about its lateral-directional axes: yaw (nose left or right) and roll (bank left or right). This page sizes the vertical tail, rudder, and ailerons, verifies each surface against flight requirements, and assembles the complete set of stability and control derivatives developed across Chapter 5.

:::{note} Key takeaways
- Size the vertical tail initially using a volume coefficient, then verify directional stiffness: $C_{n_\beta}$ must be positive, ideally between 0.05 and 0.15 per radian.
- Size the rudder to hold a steady crosswind-landing sideslip with control travel remaining for gusts.
- Size the ailerons against wing roll damping to achieve a target roll rate at 1.3 times the stall speed.
- Dihedral and high-wing placement create a restoring roll moment in sideslip; lateral stiffness $C_{l_\beta}$ must be negative, ideally between −0.15 and −0.05 per radian.
:::

## Names, signs, and starting values

Lateral-directional analyses follow standard flight-mechanics sign conventions (Nelson, 1998):

- {term}`Sideslip angle` $\beta$ is the angle between the aircraft velocity vector and its plane of symmetry, positive when the relative wind arrives from the right (nose left of the flight path).
- Yawing moment ($C_n$) and rolling moment ($C_l$) coefficients are nondimensionalized by $q\,S\,b$ (dynamic pressure times wing area and span). Positive $C_n$ yaws the nose right; positive $C_l$ rolls the right wing down.
- Roll rate $p$ is positive when rolling right wing down.
- {term}`Rudder` deflection $\delta_r$ is positive with trailing edge left, which yaws the nose left.
- Aileron deflection $\delta_a$ is the average deflection of the two surfaces, positive when commanding a right roll (right aileron up, left aileron down).

As before, superscripts W, T, and V denote coefficients of the wing, horizontal tail, and vertical tail referenced to each surface's own area.

:::{warning} One symbol, two meanings
Flight mechanics literature uses $C_l$ for both aircraft rolling moment coefficient and 2D airfoil section lift coefficient. On this page, rolling moment derivatives always carry a subscript denoting the motion or control variable ($C_{l_p}$, $C_{l_\beta}$, $C_{l_{\delta_a}}$); the sole airfoil section quantity is the section {term}`lift-curve slope` $C_{l_\alpha}$.
:::

Initial sizing starts from empirical baseline ranges. {numref}`tbl-cs-starting` lists practical starting values for small radio-controlled aircraft drawn from design experience; the analytical checks below determine whether these baseline dimensions are adequate.

:::{table} Starting values for the vertical tail, the rudder, and the ailerons of a small radio-controlled aircraft. In each range, the low end suits a calm trainer and the high end an agile aircraft.
:label: tbl-cs-starting

| Quantity | Range | Remark |
| --- | --- | --- |
| Vertical tail volume coefficient | 0.02 to 0.08 | Start between 0.03 and 0.05. The example needs 0.07 |
| Aspect ratio of the vertical tail | 1.2 to 1.8 | A rectangular outline is the easiest to build |
| Rudder chord, share of the tail chord | 0.30 to 0.45 | Over the full height of the tail |
| Rudder travel, each way | 25° to 35° | |
| Length of one aileron, share of the wingspan | 0.20 to 0.40 | Placed near the tip |
| Aileron chord, share of the wing chord | 0.15 to 0.30 | |
| Aileron travel, each way | 10° to 25° | |
| Roll rate at 1.3 times the stall speed | 90 to 300 degrees per second | 90 to 150 for a trainer |

:::

## Sizing the vertical tail

The vertical tail governs yaw stability and control just as the horizontal tail governs pitch, and sizing follows the same two-step sequence: choose a starting volume coefficient, then verify directional stiffness. Total vertical tail area $S_v$ includes both the fixed fin and hinged rudder.

:::{prf:definition} Vertical tail volume coefficient
:label: def-vertical-tail-volume

The vertical {term}`tail volume coefficient` is

$$
V_V = \frac{S_v\, l_v}{S\, b}
$$

where $S_v$ is vertical tail area, $l_v$ is the moment arm from the wing aerodynamic center to the vertical tail aerodynamic center, $S$ is wing area, and $b$ is wingspan.
:::

Although the aircraft yaws about its center of gravity, the small offset between center of gravity and wing aerodynamic center is neglected when measuring $l_v$. Whereas the horizontal tail volume coefficient ([page 5.3](static-stability.md)) normalizes by mean aerodynamic chord to match pitching-moment scaling, $V_V$ normalizes by wingspan to match yawing-moment scaling.

Selecting $V_V$, moment arm $l_v$, and vertical tail {term}`aspect ratio` $\text{AR}_v$ fixes fin area, height $h_v$, and chord $c_v$:

:::{math}
:label: eq-cs-fin-size
S_v = \frac{V_V\, S\, b}{l_v} \qquad h_v = \sqrt{\text{AR}_v\, S_v} \qquad c_v = \frac{S_v}{h_v}
:::

For reference, Raymer (2018, Table 6.4) cites $V_V = 0.04$ for single-engine general aviation aircraft, squarely inside the starting range of {numref}`tbl-cs-starting`.

**Example.** The [sample survey aircraft](../chapter-1/needs-and-conops.md#example-aircraft) has $S = 0.314$ m² and $b = 1.43$ m. Its vertical tail uses $\text{AR}_v = 1.5$ and shares the horizontal tail arm $l_v = 0.55$ m. Although the first trial used $V_V = 0.05$, the directional stiffness check below shows that value is too small, so the design increases $V_V$ to 0.07:

$$
S_v = \frac{0.07 \times 0.314 \times 1.43}{0.55} = 0.0571\ \text{m}^2
$$

$$
h_v = \sqrt{1.5 \times 0.0571} = 0.293\ \text{m} \qquad c_v = \frac{0.0571}{0.293} = 0.195\ \text{m}
$$

This vertical tail equals 18% of wing area. Always sketch the sized tail to scale on the airframe ({numref}`fig-cs-fin-sizing`): if a tail looks visibly undersized or oversized compared with similar aircraft, investigate before moving on.

:::{figure} figures/p55-fin-sizing.svg
:label: fig-cs-fin-sizing
:alt: Two drawings of the example aircraft, to scale. On the left, the aircraft from above with its nose to the left: a tapered wing of wingspan b equal to 1.43 meters, and a dimension for the arm l v equal to 0.55 meters, from the quarter-chord line of the wing to a dot at the quarter chord of the vertical tail. On the right, the tail from the left side, enlarged: a rectangular vertical tail of chord c v equal to 0.195 meters and height h v equal to 0.293 meters stands on the fuselage, with its rear part, the rudder, hatched. A note gives the area of the vertical tail, S v equal to 0.0571 square meters.
:width: 95%

Scaled drawing of the vertical tail sized with $V_V = 0.07$ on the sample survey aircraft (horizontal tail shown in section inside the aft fuselage). Plotting the empennage to scale provides a quick visual sanity check before computing derivatives.
:::

## Yaw stiffness

If a lateral gust pushes the nose left while the aircraft's inertia keeps it moving along its prior track, the relative wind arrives from the right, placing the aircraft in a positive sideslip ({numref}`fig-cs-sideslip`).

Acting like a vertical wing mounted aft of the center of gravity, the vertical tail experiences an angle of attack equal to the sideslip and generates a restoring side force that weathercocks the nose back into the relative wind. Greater restoring moment per degree of sideslip corresponds to higher directional stiffness.

:::{figure} figures/p55-sideslip.svg
:label: fig-cs-sideslip
:alt: The example aircraft seen from above with its nose to the left, so that the right wing is toward the top. The velocity V starts at the center of gravity and points forward and toward the right wing, at the positive sideslip angle beta from the dashed extension of the centerline, and an open arrow shows the relative wind arriving from ahead and from the right. A force arrow at the vertical tail points toward the left wing, labeled side force on the vertical tail. A curved arrow ahead of the left wing shows the positive yawing moment that turns the nose into the wind.
:width: 75%

Sideslip schematic (drawn at 20°). Relative wind from the right produces a leftward side force on the aft vertical tail, generating a restoring positive yawing moment that weathercocks the nose into the wind.
:::

{term}`Yaw stiffness`, $C_{n_\beta}$, is the derivative of yawing moment coefficient with respect to sideslip angle (per radian). Static directional stability requires $C_{n_\beta} > 0$, reflecting two competing contributions:

:::{math}
:label: eq-cs-cnbeta
C_{n_\beta} = \eta_v\left(1 + \frac{d\sigma}{d\beta}\right) V_V\, C_{L_\alpha}^{V} - \frac{2\,\mathcal{V}_f}{S\,b}
:::

**Vertical tail contribution.** The stabilizing fin term equals $V_V$ times the fin lift-curve slope $C_{L_\alpha}^{V}$ (computed via Helmbold's equation from [page 5.1](wing-design.md#lift-curve-slope)), scaled by a tail flow factor accounting for wing-fuselage {term}`sidewash` $\sigma$ and local dynamic-pressure ratio $\eta_v$. Nelson (1998) gives the empirical correlation

:::{math}
:label: eq-cs-sidewash
\eta_v\left(1 + \frac{d\sigma}{d\beta}\right) = 0.724 + 3.06\,\frac{S_v / S}{1 + \cos\Lambda_{c/4}} - 0.4\,\frac{z_w}{d_f} + 0.009\,\text{AR}
:::

where $\Lambda_{c/4}$ is wing quarter-chord sweep, AR is wing aspect ratio, $z_w$ is wing-root height above the fuselage centerline, and $d_f$ is fuselage diameter at the wing. (Nelson defines $z_w$ positive downward, flipping the sign on that term.) Larger fin area increases this factor, whereas a high wing reduces it.

**Fuselage contribution.** An isolated fuselage is directionally unstable: once yawed out of the wind, aerodynamic side forces push it further off heading. The second term in [](#eq-cs-cnbeta) estimates this destabilizing contribution from fuselage volume $\mathcal{V}_f$, which the vertical tail must overcome.

Merely achieving $C_{n_\beta} > 0$ is not sufficient. Following Gudmundsson (2014), the target for $C_{n_\beta}$ is between 0.05 and 0.15 per radian: below 0.05 the aircraft wanders directionally, while above 0.15 it becomes overly stiff and resists steady sideslips during crosswind landings.

**Example.** For a symmetric vertical tail airfoil ($C_{l_\alpha} = 2\pi$ per rad) with $\text{AR}_v = 1.5$, $\pi\,\text{AR}_v / C_{l_\alpha} = 0.75$ and Helmbold's equation gives

$$
C_{L_\alpha}^{V} = \frac{\pi \times 1.5}{1 + \sqrt{1 + 0.75^2}} = 2.09\ \text{per rad}
$$

With an unswept wing ($\cos\Lambda_{c/4} = 1$), $z_w = 0.055$ m, $d_f = 0.12$ m, and $\text{AR} = 6.5$, [](#eq-cs-sidewash) yields

$$
\eta_v\left(1 + \frac{d\sigma}{d\beta}\right) = 0.724 + \frac{3.06 \times 0.0571}{2 \times 0.314} - 0.4 \times \frac{0.055}{0.12} + 0.009 \times 6.5 = 0.877
$$

The factor falls below 1 because of the high-wing configuration. The stabilizing vertical tail term is then $0.877 \times 0.07 \times 2.09 = 0.1283$.

Approximating fuselage volume as a cylinder with hemispherical ends (1.05 m long, 0.12 m diameter):

$$
\mathcal{V}_f = \pi \times 0.12^2 \left(\frac{1.05}{4} - \frac{0.12}{12}\right) = 0.01142\ \text{m}^3
$$

Because the tapered fuselage of [page 5.2](drag-buildup.md) has slightly less volume than a capped cylinder, this estimate is conservative for vertical tail sizing. The destabilizing fuselage term is

$$
\frac{2 \times 0.01142}{0.314 \times 1.43} = 0.0509
$$

giving a net yaw stiffness of

$$
C_{n_\beta} = 0.1283 - 0.0509 = 0.0774\ \text{per rad}
$$

well within the target range.

By contrast, evaluating the initial trial value $V_V = 0.05$ shrinks fin area to 0.0408 m², drops the flow factor in [](#eq-cs-sidewash) to 0.798, and cuts the tail term to $0.798 \times 0.05 \times 2.09 = 0.0834$. Net yaw stiffness then falls to $0.0834 - 0.0509 = 0.0325$ per radian, below the minimum bound because the fuselage cancels more than half the tail's contribution while the high wing reduces flow effectiveness. Always compute both terms explicitly for your own airframe.

## The rudder

The hinged trailing section of the vertical tail provides directional control in flight and holds sideslip during crosswind approaches, the latter typically sizing the rudder.

**Rudder power.** Rudder deflection alters vertical tail side force just like a change in local angle of attack scaled by control effectiveness $\tau_r$ ([page 5.4](trim.md#control-effectiveness)):

$$
\tau = 0.85\left[1 - \frac{\theta_f - \sin\theta_f}{\pi}\right] \qquad\text{with}\qquad \cos\theta_f = 2\,\frac{c_f}{c} - 1
$$

The resulting yawing moment derivative per radian of rudder deflection is

:::{math}
:label: eq-cs-cndr
C_{n_{\delta_r}} = -V_V\, C_{L_\alpha}^{V}\,\tau_r
:::

The negative sign reflects the sign convention (positive trailing-edge-left deflection yaws the nose left). Here the tail flow factor is taken as 1 because sidewash is associated with sideslip and tail dynamic pressure is approximated by freestream speed.

**Crosswind check.** During a wings-level or slip-to-land crosswind approach, the aircraft tracks the runway centerline with its nose aligned along the runway while a crosswind $V_w$ blows perpendicularly across it ({numref}`fig-cs-crosswind`). Relative to the airmass, the aircraft flies in a steady sideslip:

$$
\tan\beta = \frac{V_w}{V}
$$

where $V$ is groundspeed along the runway. The rudder must cancel the weathercocking moment produced by $C_{n_\beta}$:

:::{math}
:label: eq-cs-crosswind
C_{n_\beta}\,\beta + C_{n_{\delta_r}}\,\delta_r = 0 \qquad\text{so}\qquad \delta_r = -\frac{C_{n_\beta}}{C_{n_{\delta_r}}}\,\beta
:::

The sample aircraft is checked against a crosswind equal to 0.3 of approach speed along the runway (meaning airspeed is a few percent above runway groundspeed). Required rudder deflection must remain comfortably within mechanical travel limits so reserve authority remains for gusts.

:::{figure} figures/p55-crosswind.svg
:label: fig-cs-crosswind
:alt: The example aircraft seen from above on a dashed runway centerline, nose to the left, with two open arrows for a crosswind that blows across the runway from the side of the right wing. A velocity triangle starts at the center of gravity: the speed V along the runway, the crosswind speed V w at a right angle to it, and the velocity through the air, which points forward and toward the right wing at the sideslip angle beta. Below, the section of the vertical tail from above, enlarged: the relative wind arrives at the sideslip angle of 16.7 degrees from the chord line, and the hatched rudder is turned by the rudder angle delta r of 14.7 degrees, trailing edge away from the wind. A note says that both angles are positive as drawn.
:width: 95%

Crosswind landing geometry for the sample survey aircraft at $V_w/V = 0.3$ (angles to scale). Maintaining runway heading produces a 16.7° sideslip, countered by 14.7° of downwind rudder deflection.
:::

**Example.** Choosing a rudder chord fraction of 0.35 and ±25° travel gives $\cos\theta_f = 2 \times 0.35 - 1 = -0.30$, so $\theta_f = 1.8755$ rad and $\sin\theta_f = 0.9539$:

$$
\tau_r = 0.85\left[1 - \frac{1.8755 - 0.9539}{\pi}\right] = 0.601
$$

$$
C_{n_{\delta_r}} = -0.07 \times 2.09 \times 0.601 = -0.0879\ \text{per rad}
$$

At $V_w/V = 0.3$, sideslip is $\beta = {16.7}^\circ$. Because the derivative ratio is dimensionless,

$$
\delta_r = \frac{0.0774}{0.0879} \times 16.7 = {14.7}^\circ
$$

consuming 59% of available rudder travel and leaving 10.3° in reserve for gusts. Because steady sideslip also produces a rolling moment via dihedral effect, aileron crosswind authority is verified below using [](#eq-cs-aileron-slip).

## The ailerons

{term}`Ailerons <Aileron>` are differentially deflected trailing-edge control surfaces located along the outboard wing. Deflecting one aileron downward increases lift on that wing while deflecting the opposite aileron upward reduces lift, rolling the aircraft toward the raised aileron.

### Where to put them

Because a wing strip at spanwise station $y$ generates rolling moment proportional to its moment arm $y$, outboard sections deliver far more roll authority per unit area than inboard sections; ailerons are placed near the wingtips ({numref}`fig-cs-ailerons`).

:::{figure} figures/p55-aileron-planform.svg
:label: fig-cs-ailerons
:alt: The example aircraft seen from above, to scale, nose to the left, with a dash-dot centerline. On each half of the tapered wing a hatched strip along the trailing edge near the tip marks an aileron of 0.25 of the chord, and two notes say that a positive aileron angle moves the right aileron up and the left aileron down. Two dimensions from the centerline give the inboard end of an aileron, y 1 equal to 0.393 meters, and its outboard end, y 2 equal to 0.679 meters. A narrow filled strip crosses the right wing inside the aileron span, at the arm y from the centerline, labeled strip at y, chord c of y, width d y.
:width: 90%

Scaled aileron layout on the sample survey aircraft. Each chordwise strip across the aileron span contributes rolling moment weighted by its spanwise arm $y$, favoring outboard placement.
:::

### Roll damping

During a roll, the downgoing wing meets the airflow from below, increasing its local angle of attack and lift, while the upgoing wing sees a reduced angle of attack and less lift ({numref}`fig-cs-helix`). This aerodynamic resistance, called {term}`roll damping`, grows proportionally with roll rate.

Combining forward airspeed $V$ with wingtip vertical velocity $p\,b/2$ traces a helical path whose angle, $p\,b/(2V)$ in radians, is the wingtip {term}`helix angle` and equals the induced angle-of-attack increment at the tip.

:::{figure} figures/p55-roll-helix.svg
:label: fig-cs-helix
:alt: Two drawings. Above, the example aircraft seen from behind, rolling to the right at the roll rate p, positive as drawn: the right wing tip moves down and the left wing tip moves up, each at the tip speed p b over 2. A long lift arrow on the right wing is labeled more lift, a short one on the left wing less lift, and a curved arrow under the fuselage shows the damping moment, opposite to the roll. Below, the path of the right wing tip seen from the left side: the tip moves forward at the airspeed V and down at p b over 2, so its path slopes down at the helix angle, p b over 2 V, which is 9.21 degrees in the example.
:width: 70%

Roll damping mechanism (with the sample helix angle drawn to scale). Downward motion increases angle of attack and lift on the descending wing while decreasing both on the rising wing, generating an opposing roll-damping moment.
:::

The roll damping derivative $C_{l_p}$ expresses rolling moment coefficient per radian of helix angle. Integrating stripwise across a straight-tapered wing yields

:::{math}
:label: eq-cs-clp
C_{l_p} = -\frac{C_{L_\alpha}^\text{roll}}{12}\;\frac{1 + 3\lambda}{1 + \lambda}
\qquad\text{with}\qquad
C_{L_\alpha}^\text{roll} = \frac{C_{l_\alpha}}{1 + \dfrac{2\,C_{l_\alpha}}{\pi\,\text{AR}}}
:::

where $\lambda$ is {term}`taper ratio` and $C_{L_\alpha}^\text{roll}$ is the effective wing lift-curve slope in antisymmetric roll. Because one wing gains lift while the other loses lift, finite-span effects reduce the effective slope more strongly than in symmetric flight, introducing the factor of 2 in the denominator. For a rectangular wing ($\lambda = 1$), $C_{l_p}$ simplifies to $-C_{L_\alpha}^\text{roll}/6$.

### Aileron power and the roll rate

{term}`Aileron power`, $C_{l_{\delta_a}}$, is the rolling moment coefficient per radian of aileron deflection. Integrating chordwise strips along the aileron span from $y_1$ to $y_2$ gives

:::{math}
:label: eq-cs-clda
C_{l_{\delta_a}} = \frac{2\,C_{L_\alpha}^\text{roll}\,\tau_a}{S\,b}\int_{y_1}^{y_2} c(y)\,y\,dy
:::

where $\tau_a$ is aileron control effectiveness. For a straight-tapered wing with root chord $c_r$, local chord is

$$
c(y) = c_r\left[1 - (1 - \lambda)\,\frac{2\,y}{b}\right]
$$

evaluating to the closed-form integral

:::{math}
:label: eq-cs-integral
\int_{y_1}^{y_2} c\,y\,dy = c_r\left[\frac{y_2^2 - y_1^2}{2} - \frac{2\,(1 - \lambda)\,(y_2^3 - y_1^3)}{3\,b}\right]
:::

Both [](#eq-cs-clp) and [](#eq-cs-integral) assume linear taper from root to tip; if your planform includes a constant-chord center section or crank, integrate numerically over the actual chord distribution.

Holding a steady aileron deflection accelerates the aircraft in roll until roll damping balances aileron moment:

:::{math}
:label: eq-cs-helix
C_{l_{\delta_a}}\,\delta_a + C_{l_p}\,\frac{p\,b}{2V} = 0 \qquad\text{so}\qquad \frac{p\,b}{2V} = -\frac{C_{l_{\delta_a}}}{C_{l_p}}\,\delta_a
:::

Thus a fixed aileron deflection fixes the helix angle, while the dimensional roll rate $p$ scales directly with airspeed $V$. Accordingly, verify roll performance at low speed, specifically approach speed ($1.3\,V_s$, where $V_s$ is {term}`stall speed`). For a target approach roll rate $p_\text{req}$ ({numref}`tbl-cs-starting`), the minimum required aileron power is

:::{math}
:label: eq-cs-clda-req
C_{l_{\delta_a},\text{req}} = \frac{p_\text{req}\,b}{2V}\;\frac{-C_{l_p}}{\delta_a}
:::

### Example

On the sample survey aircraft, each aileron occupies 0.25 of local chord and spans from 0.55 to 0.95 of the 0.715 m half-span: $y_1 = 0.55 \times 0.715 = 0.393$ m and $y_2 = 0.95 \times 0.715 = 0.679$ m, giving an aileron length of 0.286 m. Maximum deflection is ±20°, and the design target is 120 deg/s at approach speed ($1.3 \times 12$ m/s, using the 12 m/s stall-speed limit from [Chapter 2](../chapter-2/design-point.md)). Wing parameters are $\text{AR} = 6.5$, $\lambda = 0.60$, $c_r = 0.274$ m, and $C_{l_\alpha} = 6.29$ per radian.

**Step 1: roll lift slope and roll damping.**

$$
C_{L_\alpha}^\text{roll} = \frac{6.29}{1 + \frac{2 \times 6.29}{\pi \times 6.5}} = 3.89\ \text{per rad}
$$

$$
C_{l_p} = -\frac{3.89}{12} \times \frac{1 + 3 \times 0.6}{1 + 0.6} = -0.567\ \text{per rad}
$$

**Step 2: control effectiveness.** For $c_f/c = 0.25$, $\cos\theta_f = 2 \times 0.25 - 1 = -0.50$, giving $\theta_f = 2.0944$ rad and $\sin\theta_f = 0.8660$:

$$
\tau_a = 0.85\left[1 - \frac{2.0944 - 0.8660}{\pi}\right] = 0.518
$$

**Step 3: spanwise integral.** With $1 - \lambda = 0.4$,

$$
\begin{aligned}
\int_{y_1}^{y_2} c\,y\,dy &= 0.274\,\Big[\frac{0.679^2 - 0.393^2}{2} \\
&\;\;\;\; - \frac{2 \times 0.4 \times (0.679^3 - 0.393^3)}{3 \times 1.43}\Big] \\
&= 0.02911\ \text{m}^3
\end{aligned}
$$

**Step 4: aileron power.**

$$
C_{l_{\delta_a}} = \frac{2 \times 3.89 \times 0.518 \times 0.02911}{0.314 \times 1.43} = 0.261\ \text{per rad}
$$

**Step 5: steady roll rate.** From [](#eq-cs-helix), full deflection yields a helix angle of

$$
\frac{p\,b}{2V} = \frac{0.261}{0.567} \times 20 = {9.21}^\circ
$$

or 0.161 rad. At approach speed ($1.3 \times 12$ m/s), the predicted roll rate is

$$
p = 9.21 \times \frac{2 \times 1.3 \times 12}{1.43} = 201\ \text{deg/s}
$$

**Step 6: verification against target.** From [](#eq-cs-clda-req), achieving 120 deg/s requires

$$
C_{l_{\delta_a},\text{req}} = \frac{120 \times 1.43}{2 \times 1.3 \times 12} \times \frac{0.567}{20} = 0.156\ \text{per rad}
$$

The strip-theory value of 0.261 per radian exceeds this requirement by a factor of 1.7.

:::{warning} Strip theory gives too much aileron power
Do not treat that factor of 1.7 as comfortable margin. Strip theory analyzes each spanwise element independently, neglecting spanwise lift roll-off near the wingtips and hinge-gap flow leakage. For small aircraft, strip-theory aileron power typically overpredicts flight reality by a factor of 1.3 to 2: dividing 201 deg/s by 1.3 yields 155 deg/s, while dividing by 2 drops roll rate to roughly 100 deg/s, below target.
:::

If roll authority proves marginal, increase aileron span or chord, shift the surfaces farther outboard, expand deflection limits, or seal the hinge gaps.

Note also that the downgoing aileron increases drag on the rising wing, yawing the nose away from the turn ({term}`adverse yaw`). Differential aileron throws (for example, 25° up and 15° down) mitigate adverse yaw at minimal roll-authority cost, with the rudder coordinating the remainder.

## Roll due to sideslip

The final lateral-directional check evaluates roll stability in sideslip. Raising the wingtips above the root (dihedral) creates a restoring rolling moment away from any sideslip, known as the {term}`dihedral effect`.

In a positive right sideslip, the crossflow component of relative wind approaches from the right. Viewed from aft ({numref}`fig-cs-dihedral`), this lateral flow strikes the upward-angled right wing from beneath, raising its angle of attack by roughly $\beta\,\Gamma$ (where $\Gamma$ is dihedral angle) while lowering the left wing's angle of attack by the same amount. The resulting lift asymmetry raises the right wing, rolling the aircraft away from the sideslip.

:::{figure} figures/p55-dihedral.svg
:label: fig-cs-dihedral
:alt: Two drawings. Above, the example aircraft seen from behind, with both wing panels raised toward the tips by the dihedral angle gamma, and an open arrow under the right panel for the sideways part of the relative wind, which arrives from the right in a positive sideslip. A long lift arrow on the right panel is labeled more lift and a short one on the left panel less lift, and a curved arrow over the fuselage shows the rolling moment, negative, which raises the right wing. Below, the round fuselage section at the wing, enlarged, with two dimensions: the fuselage diameter d f, and the height z w of the wing root above the centerline of the fuselage.
:width: 85%

Dihedral effect schematic (drawn at 10° dihedral). Lateral crossflow increases angle of attack on the windward wing panel, generating a restoring rolling moment away from the sideslip; the lower inset defines fuselage diameter $d_f$ and wing-root height $z_w$.
:::

Because positive sideslip must produce a negative rolling moment, lateral static stability requires $C_{l_\beta} < 0$. The geometric dihedral contribution follows in three steps:

1. Each wing half of area $S/2$ sees an angle-of-attack shift of $\pm\beta\,\Gamma$, producing a lift change $\pm q\,\tfrac{S}{2}\,C_{L_\alpha}^{W}\,\beta\,\Gamma$ (with $\Gamma$ in radians).
2. Each lift increment acts near the half-wing area centroid at spanwise distance $\bar y$ from the centerline ([page 5.1](wing-design.md)), yielding a net rolling moment $-2\,q\,\tfrac{S}{2}\,C_{L_\alpha}^{W}\,\beta\,\Gamma\,\bar y$.
3. Dividing by $q\,S\,b\,\beta$ yields the nondimensional derivative.

Including wing vertical placement on the fuselage gives

:::{math}
:label: eq-cs-clbeta
C_{l_\beta} \approx -C_{L_\alpha}^{W}\,\Gamma\,\frac{\bar y}{b} + \Delta C_{l_\beta}
\qquad\text{with}\qquad
\frac{\bar y}{b} = \frac{1}{6}\,\frac{1 + 2\lambda}{1 + \lambda}
:::

For a rectangular wing, $\bar y/b = 1/4$, whereas taper shifts area inboard and reduces the dihedral derivative slightly.

The second term captures wing-fuselage crossflow interference. In a sideslip, flow passing around the fuselage curves upward on the windward upper flank and downward on the windward lower flank. A high wing meets this upwash at its windward root and gains restoring lift, mimicking additional geometric dihedral. For a high wing, USAF DATCOM (Hoak and Finck, 1978) estimates

:::{math}
:label: eq-cs-wing-position
\Delta C_{l_\beta} = -1.2\,\sqrt{\text{AR}}\;\frac{z_w}{b}\;\frac{2\,d_f}{b}
:::

per radian, using the same $z_w$ and $d_f$ defined in [](#eq-cs-sidewash). A low wing incurs the same magnitude with opposite (destabilizing) sign, which is why low-wing aircraft require greater geometric dihedral ([page 4.2](../chapter-4/configuration-options.md)).

Following Gudmundsson (2014), the target for $C_{l_\beta}$ is between −0.15 and −0.05 per radian: weaker dihedral effect leaves the aircraft reluctant to level out after bank disturbances, while excessive dihedral effect makes it overly sensitive to crosswind gusts.

**Example.** The sample wing has 2° of dihedral (0.0349 rad), $C_{L_\alpha}^{W} = 4.78$ per rad ([page 5.3](static-stability.md)), and $\bar y = 0.328$ m ([page 5.1](wing-design.md)), giving a dihedral term of

$$
-4.78 \times 0.0349 \times \frac{0.328}{1.43} = -0.0383
$$

With $z_w = 0.055$ m and $d_f = 0.12$ m, the high-wing interference magnitude is

$$
1.2 \times \sqrt{6.5} \times \frac{0.055}{1.43} \times \frac{2 \times 0.12}{1.43} = 0.0197
$$

Combining both contributions yields

$$
C_{l_\beta} = -0.0383 - 0.0197 = -0.058\ \text{per rad}
$$

for the wing alone, which lies inside the target band near the gentle end, with geometric dihedral supplying 66% of the total and the high-wing mount contributing the equivalent of about 1.0° of dihedral. For this fuselage geometry, any geometric dihedral between 1.6° and 6.8° keeps $C_{l_\beta}$ within bounds. The side force of the vertical tail acts above the center of gravity and adds a third, stabilizing term, which [page 10.2](../chapter-10/estimating-derivatives.md) computes for the flight simulator.

**Crosswind aileron check.** During the steady crosswind sideslip analyzed earlier, the dihedral effect tries to roll the aircraft away from the wind, so the ailerons must hold the wings level:

:::{math}
:label: eq-cs-aileron-slip
C_{l_\beta}\,\beta + C_{l_{\delta_a}}\,\delta_a = 0 \qquad\text{so}\qquad \delta_a = -\frac{C_{l_\beta}}{C_{l_{\delta_a}}}\,\beta
:::

Substituting $C_{l_{\delta_a}} = 0.261$ per rad and $\beta = 16.7^\circ$ gives

$$
\delta_a = \frac{0.058}{0.261} \times 16.7 = {3.7}^\circ
$$

Positive deflection pushes the upwind (right) wing down against the dihedral effect. Accounting for the 1.3 to 2 strip-theory overprediction noted earlier puts the realistic deflection between 4.8° and 7.4°, still leaving generous margin inside the 20° travel limit.

## The derivatives as a set

Every stability and control check in this chapter relied on a rate of change of an aerodynamic coefficient with respect to an angle, rotation rate, or surface deflection: the aircraft's stability and control derivatives. [Chapter 10](../chapter-10/aerodynamic-model.md) completes the set and uses it to predict how the aircraft moves.

:::{prf:definition} Stability derivative and control derivative
:label: def-stability-derivative

A {term}`stability derivative` is the partial derivative of an aircraft force or moment coefficient with respect to a motion variable (angle or angular rate) about a trimmed state; a control derivative is the corresponding partial derivative with respect to a control-surface deflection. All angles are in radians.
:::

Near trim, aerodynamic coefficients are approximated by linear Taylor expansions, such as the pitching-moment equation:

$$
C_M \approx C_{M_0} + C_{M_\alpha}\,\alpha + C_{M_q}\,\frac{q\,\bar c}{2V} + C_{M_{\delta_e}}\,\delta_e
$$

(In this section $q$ denotes pitch rate in rad/s, distinct from dynamic pressure $q$ elsewhere in the chapter.) These derivatives fall into three physical groups:

- **Static derivatives** ($\alpha$, $\beta$): measure aerodynamic stiffness, or the restoring moment generated when displaced from trimmed airflow.
- **Rate derivatives** ($p$, $q$, $r$, nondimensionalized as $p\,b/(2V)$, $q\,\bar c/(2V)$, and $r\,b/(2V)$): measure aerodynamic damping opposing angular rotation.
- **Control derivatives** ($\delta_e$, $\delta_a$, $\delta_r$): measure control authority per radian of surface deflection.

### Three more rate derivatives

With roll damping already established, the remaining three rate derivatives arise from tail surfaces sweeping through the airflow during aircraft rotation:

:::{math}
:label: eq-cs-rates
\begin{aligned}
C_{M_q} &= -2\,V_H\,\frac{l_t}{\bar c}\,C_{L_\alpha}^{T} \\
C_{M_{\dot\alpha}} &= C_{M_q}\,\frac{d\varepsilon}{d\alpha} \\
C_{n_r} &= -2\,V_V\,\frac{l_v}{b}\,C_{L_\alpha}^{V}
\end{aligned}
:::

- **Pitch damping ($C_{M_q}$):** pitching moves the horizontal tail vertically through the air, altering its local angle of attack and producing lift that opposes the rotation.
- **Downwash lag ($C_{M_{\dot\alpha}}$):** wing downwash takes finite convective time to travel the tail arm $l_t$, so during rapid changes in $\alpha$ the tail momentarily encounters downwash from the preceding angle of attack.
- **Yaw damping ($C_{n_r}$):** yawing sweeps the vertical tail laterally, generating a side force that resists the rotation (with tail flow factor taken as 1, as in rudder power).

Notice that tail arm enters each damping derivative squared (once inside the volume coefficient and once explicitly), so shortening a tail arm degrades damping rapidly.

**Example.** Using the horizontal tail parameters from [page 5.3](static-stability.md) ($V_H = 0.541$, $l_t/\bar c = 2.46$, $C_{L_\alpha}^{T} = 3.88$ per rad, $d\varepsilon/d\alpha = 0.468$):

$$
C_{M_q} = -2 \times 0.541 \times 2.46 \times 3.88 = -10.33
$$

$$
C_{M_{\dot\alpha}} = -10.33 \times 0.468 = -4.83
$$

$$
C_{n_r} = -2 \times 0.07 \times \frac{0.55}{1.43} \times 2.09 = -0.1125
$$

### The set of the example, and its checks

{numref}`tbl-cs-derivatives` compiles all stability and control derivatives for the sample survey aircraft (elevator derivatives appear on [page 5.4](trim.md)).

:::{table} Stability and control derivatives of the invented survey aircraft, per radian. The pitch stiffness is the one of page 5.3 at the two centers of gravity of the example.
:label: tbl-cs-derivatives

| Derivative | Symbol | Value | Check |
| --- | --- | ---: | --- |
| Pitch stiffness, camera on board, center of gravity at 0.27 | $C_{M_\alpha}$ | −1.012 | Negative |
| Pitch stiffness, camera removed, center of gravity at 0.30 | $C_{M_\alpha}$ | −0.855 | Negative |
| Yaw stiffness | $C_{n_\beta}$ | 0.0774 | Positive, inside 0.05 to 0.15 |
| Roll due to sideslip | $C_{l_\beta}$ | −0.058 | Negative, inside −0.15 to −0.05 |
| Pitch damping | $C_{M_q}$ | −10.33 | Negative |
| Downwash lag | $C_{M_{\dot\alpha}}$ | −4.83 | Negative |
| Roll damping | $C_{l_p}$ | −0.567 | Negative |
| Yaw damping | $C_{n_r}$ | −0.1125 | Negative |
| Aileron power | $C_{l_{\delta_a}}$ | 0.261 | Above the 0.156 that the roll rate needs |
| Rudder power | $C_{n_{\delta_r}}$ | −0.0879 | Holds the crosswind with 14.7° of 25° |

:::

Verify signs first:

- $C_{M_\alpha} < 0$: statically stable in pitch.
- $C_{n_\beta} > 0$: statically stable in yaw (weathercocks into the wind).
- $C_{l_\beta} < 0$: statically stable in roll (dihedral effect rolls away from sideslip).
- $C_{M_q}$, $C_{l_p}$, and $C_{n_r} < 0$: positive aerodynamic damping in pitch, roll, and yaw.

An incorrect sign indicates either a physical instability or an algebraic error that must be resolved before fabrication. Next compare magnitudes against the target bands; any value falling outside its reference band by a factor of 2 warrants investigation.

Because pitch stiffness depends directly on CG location, always report $C_{M_\alpha}$ paired with its loading state, as {numref}`tbl-cs-derivatives` illustrates.

Hand-calculated geometric derivatives typically agree with flight test within 20 to 50%, adequate for initial sizing and sign verification. Keep two systematic biases in mind: {term}`strip theory` overpredicts aileron power as noted above, and low Reynolds numbers reduce real lift-curve slopes and control effectiveness below high-Reynolds-number textbook estimates.

Once the outer mold line is defined, cross-check the complete derivative set with a vortex-lattice code such as AVL (Drela and Youngren, n.d.).

:::{admonition} Your RFP
:class: rfp

The RFP caps wingspan at 150 cm and requires recording roll rate during flight testing. Your team specifies its own design crosswind and target roll rate. Assignment A5B applies the methods on this page.

- Which vertical tail volume coefficient did you choose initially, and does the tail look well proportioned when drawn to scale on your airframe?
- What values do you obtain for the tail flow factor and fuselage term in $C_{n_\beta}$, and does net yaw stiffness lie inside the target band?
- What design crosswind did your team select, and how much rudder and aileron travel remain in reserve during a steady crosswind approach?
- What target roll rate and speed did you specify, and by what factor does your strip-theory aileron power exceed the required value?
- Does your wing planform have a straight taper from root to tip; if not, how will you evaluate the roll-damping and aileron-power integrals?
- How much of your $C_{l_\beta}$ comes from geometric dihedral versus wing vertical placement?
:::

:::{important} Summary
- Choose a preliminary vertical tail size from a volume coefficient, then verify that net yaw stiffness (including tail flow factor and fuselage destabilization) lies within 0.05 to 0.15 per radian.
- Verify rudder and aileron deflections in a steady crosswind approach, and check aileron power against a target roll rate at 1.3 times the stall speed, remembering that strip theory overpredicts roll authority.
- Confirm the sign and magnitude of every stability and control derivative, always quoting $C_{M_\alpha}$ with its corresponding center-of-gravity location.
:::

:::{exercise} For discussion
:label: ex-control-surfaces

1. Holding vertical tail area constant, a team lengthens the vertical tail arm by 20%. By what percentage does the vertical tail term of yaw stiffness increase, and by what percentage does yaw damping $C_{n_r}$ increase?
2. Suppose the sample ailerons are shifted inboard to span from 0.30 to 0.70 of the half-span while keeping the same chord fraction. Without evaluating numbers, determine whether steady roll rate increases or decreases and identify which term in [](#eq-cs-integral) governs the change.
3. A low-wing aircraft with zero geometric dihedral exhibits a positive $C_{l_\beta}$. Explain the aerodynamic cause and propose two configuration changes that would make $C_{l_\beta}$ negative.
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-5.html
:label: quiz-chapter-5
:width: 100%
:enumerated: false

Quiz on Chapter 5: eight questions, one at a time, with the explanation after each answer. It is not graded and nothing is recorded.
:::

## References

- Drela, M., & Youngren, H. (n.d.). *AVL: Athena Vortex Lattice* [Computer software]. Massachusetts Institute of Technology. https://web.mit.edu/drela/Public/web/avl/
- Gudmundsson, S. (2014). *General Aviation Aircraft Design: Applied Methods and Procedures*. Butterworth-Heinemann.
- Hoak, D. E., & Finck, R. D. (1978). *USAF Stability and Control DATCOM* (AFWAL-TR-83-3048). Air Force Wright Aeronautical Laboratories.
- Nelson, R. C. (1998). *Flight Stability and Automatic Control* (2nd ed.). McGraw-Hill. Chapters 2, 3, and 5.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 6.

---
title: "5.5 The vertical tail, the rudder, and the ailerons"
short_title: 5.5 Control surfaces
---

Pages 5.3 and 5.4 dealt with pitch. The horizontal tail holds the nose where the trim puts it, and the elevator moves it. The aircraft also turns about two other axes: it yaws, nose to the left or to the right, and it rolls, one wing down. This page sizes the vertical tail, the rudder, and the ailerons, and checks each of them against a requirement. It ends with the full set of derivatives that the chapter has produced.

:::{note} What to take from this page
- The vertical tail is sized with a volume coefficient and then checked. The yawing moment per unit of sideslip, $C_{n_\beta}$, has to be positive, between 0.05 and 0.15 per radian.
- The rudder has to hold the sideslip of a crosswind landing with travel to spare.
- The ailerons work against the roll damping of the wing. Their size is checked with a roll rate at 1.3 times the stall speed.
- Dihedral and a high wing roll the aircraft away from a sideslip. The rolling moment per unit of sideslip, $C_{l_\beta}$, has to be negative, between −0.15 and −0.05 per radian.
:::

## Names, signs, and starting values

We need names and signs for the motions of this page. They follow the usual convention of flight mechanics (Nelson, 1998).

- The {term}`sideslip angle` $\beta$ is the angle between the velocity of the aircraft and its plane of symmetry. It is positive when the aircraft moves toward its right wing, so that the air arrives from the right.
- The yawing moment and the rolling moment are made into coefficients with $q\,S\,b$, the dynamic pressure times the wing area times the span. The yawing moment coefficient $C_n$ is positive when it turns the nose to the right. The rolling moment coefficient $C_l$ is positive when it rolls the right wing down.
- The roll rate $p$ is positive with the right wing going down.
- The {term}`rudder` angle $\delta_r$ is positive with the trailing edge to the left. A positive angle turns the nose to the left.
- The aileron angle $\delta_a$ is the mean of the angles of the two ailerons. It is positive when it rolls the aircraft to the right: right aileron up, left aileron down.

As on the earlier pages, a superscript W, T, or V marks a coefficient of the wing, the horizontal tail, or the vertical tail, on its own area.

:::{warning} One symbol, two meanings
Books write $C_l$ for the rolling moment coefficient of the aircraft and also for the lift coefficient of an airfoil section. On this page the rolling moment always carries the subscript of its cause, as in $C_{l_p}$, $C_{l_\beta}$, and $C_{l_{\delta_a}}$. The only section quantity is the {term}`lift-curve slope` of the airfoil, $C_{l_\alpha}$.
:::

Each surface starts from a first choice of its size. {numref}`tbl-cs-starting` collects the first choices that we use in this course for a small radio-controlled aircraft. They come from experience with aircraft of this size, not from a published source. The checks of this page decide whether a value stays.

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

The vertical tail does for yaw what the horizontal tail does for pitch, and we size it the same way: a volume coefficient first, a check afterward. The vertical tail has a fixed part, the fin, and a hinged part, the rudder. Its area $S_v$ counts both.

:::{prf:definition} Vertical tail volume coefficient
:label: def-vertical-tail-volume

The vertical {term}`tail volume coefficient` is

$$
V_V = \frac{S_v\, l_v}{S\, b}
$$

where $S_v$ is the area of the vertical tail and $l_v$ is its arm, from the aerodynamic center of the wing to that of the vertical tail. $S$ is the wing area and $b$ the wingspan.
:::

The aircraft turns about its center of gravity, which lies close to the aerodynamic center of the wing. The arm is measured from the aerodynamic center, and the small distance between the two points is neglected.

The horizontal tail volume coefficient of [page 5.3](static-stability.md) divides by the mean aerodynamic chord, because pitching moments are scaled with it. Yawing moments are scaled with the span, so $V_V$ divides by the span.

Choose a volume coefficient, an arm, and an {term}`aspect ratio` $\text{AR}_v$ for the tail. The area, the height $h_v$, and the chord $c_v$ follow:

:::{math}
:label: eq-cs-fin-size
S_v = \frac{V_V\, S\, b}{l_v} \qquad h_v = \sqrt{\text{AR}_v\, S_v} \qquad c_v = \frac{S_v}{h_v}
:::

Raymer (2018), Table 6.4, lists a vertical tail volume coefficient of 0.04 for a single-engine general aviation aircraft. This lies inside the starting range of {numref}`tbl-cs-starting`.

**Example.** The invented survey aircraft has a wing area of 0.314 m² and a span of 1.43 m. Its vertical tail has an aspect ratio of 1.5 and an arm of 0.55 m, which is also the arm of its horizontal tail. Our first choice for the volume coefficient was 0.05. The check of the next section shows that this is too little for this aircraft, so the example uses 0.07. All of these values are invented for these notes.

$$
S_v = \frac{0.07 \times 0.314 \times 1.43}{0.55} = 0.0571\ \text{m}^2
$$

$$
h_v = \sqrt{1.5 \times 0.0571} = 0.293\ \text{m} \qquad c_v = \frac{0.0571}{0.293} = 0.195\ \text{m}
$$

The vertical tail has 18% of the wing area. Now draw the aircraft with the tail you sized ({numref}`fig-cs-fin-sizing`). A tail that looks too small or too large next to aircraft of the same kind deserves a second look.

:::{figure} figures/p55-fin-sizing.svg
:label: fig-cs-fin-sizing
:alt: Two drawings of the example aircraft, to scale. On the left, the aircraft from above with its nose to the left: a tapered wing of wingspan b equal to 1.43 meters, and a dimension for the arm l v equal to 0.55 meters, from the quarter-chord line of the wing to a dot at the quarter chord of the vertical tail. On the right, the tail from the left side, enlarged: a rectangular vertical tail of chord c v equal to 0.195 meters and height h v equal to 0.293 meters stands on the fuselage, with its rear part, the rudder, hatched. A note gives the area of the vertical tail, S v equal to 0.0571 square meters.
:width: 95%

Computed for the invented survey aircraft: the vertical tail that a volume coefficient of 0.07 gives, drawn to scale on the aircraft. The section inside the fuselage outline is the horizontal tail. Seen next to the wing and the fuselage, the tail shows whether its size is plausible before any derivative is computed.
:::

## Yaw stiffness

Suppose a gust pushes the nose to the left. The aircraft still moves along its old path, so the air now arrives from the right of the nose. The aircraft is in a sideslip ({numref}`fig-cs-sideslip`).

The vertical tail is a small wing that stands on the fuselage. In a sideslip it is at an angle of attack, and its lift is a side force. This force acts behind the center of gravity and turns the nose back into the wind, as a weathervane turns. The stronger this moment is for each degree of sideslip, the stiffer the aircraft is in yaw.

:::{figure} figures/p55-sideslip.svg
:label: fig-cs-sideslip
:alt: The example aircraft seen from above with its nose to the left, so that the right wing is toward the top. The velocity V starts at the center of gravity and points forward and toward the right wing, at the positive sideslip angle beta from the dashed extension of the centerline, and an open arrow shows the relative wind arriving from ahead and from the right. A force arrow at the vertical tail points toward the left wing, labeled side force on the vertical tail. A curved arrow ahead of the left wing shows the positive yawing moment that turns the nose into the wind.
:width: 75%

Schematic, with the sideslip drawn at 20°. The air meets the vertical tail from the side, and the side force behind the center of gravity turns the nose into the wind.
:::

The {term}`yaw stiffness` is the slope $C_{n_\beta}$, the change of the yawing moment coefficient per radian of sideslip. A positive sideslip has to give a positive yawing moment, nose to the right, so a stable aircraft has $C_{n_\beta} > 0$. Two parts of the aircraft contribute:

:::{math}
:label: eq-cs-cnbeta
C_{n_\beta} = \eta_v\left(1 + \frac{d\sigma}{d\beta}\right) V_V\, C_{L_\alpha}^{V} - \frac{2\,\mathcal{V}_f}{S\,b}
:::

**The vertical tail.** Its term is the volume coefficient times its lift-curve slope $C_{L_\alpha}^{V}$. The slope comes from Helmbold's relation of [page 5.1](wing-design.md#lift-curve-slope) with the aspect ratio of the tail. The factor in front corrects for the flow at the tail. The wing and the fuselage turn the air sideways there by the {term}`sidewash` angle $\sigma$, and they change its speed, which the ratio $\eta_v$ counts. Nelson (1998) gives an estimate of the whole factor:

:::{math}
:label: eq-cs-sidewash
\eta_v\left(1 + \frac{d\sigma}{d\beta}\right) = 0.724 + 3.06\,\frac{S_v / S}{1 + \cos\Lambda_{c/4}} - 0.4\,\frac{z_w}{d_f} + 0.009\,\text{AR}
:::

Here $\Lambda_{c/4}$ is the sweep angle of the quarter-chord line of the wing and AR is the aspect ratio of the wing. $z_w$ is the height of the wing root above the centerline of the fuselage, and $d_f$ is the diameter of the fuselage at the wing. Nelson measures $z_w$ downward, so the term has a plus sign in that book. A larger tail raises the factor, and a high wing lowers it.

**The fuselage.** A body alone is unstable in yaw: once its nose is off the wind, the air pushes it farther off. The second term estimates this from the volume of the fuselage $\mathcal{V}_f$. The vertical tail has to outweigh it.

A positive sign is the minimum. Gudmundsson (2014) gives 0.05 to 0.15 per radian as the range of general aviation aircraft, and in this course we use the same range for a small aircraft. Below it the nose wanders. Above it the aircraft resists the sideslip that a crosswind landing needs.

**Example.** The vertical tail has a symmetric section with a slope of $2\pi$ per radian. With an aspect ratio of 1.5, the ratio $\pi\,\text{AR}_v / C_{l_\alpha}$ is 0.75, and Helmbold's relation gives

$$
C_{L_\alpha}^{V} = \frac{\pi \times 1.5}{1 + \sqrt{1 + 0.75^2}} = 2.09\ \text{per rad}
$$

The wing has no sweep, so $\cos\Lambda_{c/4} = 1$. Its root is 0.055 m above the centerline of the fuselage, the fuselage is 0.12 m in diameter, and the aspect ratio of the wing is 6.5. The factor of [](#eq-cs-sidewash) is

$$
\eta_v\left(1 + \frac{d\sigma}{d\beta}\right) = 0.724 + \frac{3.06 \times 0.0571}{2 \times 0.314} - 0.4 \times \frac{0.055}{0.12} + 0.009 \times 6.5 = 0.877
$$

It is below 1 because the wing is high. The term of the vertical tail is $0.877 \times 0.07 \times 2.09 = 0.1283$.

For the volume, we take the fuselage as a cylinder with rounded ends, 1.05 m long and 0.12 m in diameter:

$$
\mathcal{V}_f = \pi \times 0.12^2 \left(\frac{1.05}{4} - \frac{0.12}{12}\right) = 0.01142\ \text{m}^3
$$

The body of [page 5.2](drag-buildup.md), with its tapered nose and tail, holds a little less than this, so the estimate is on the safe side for the vertical tail. The fuselage term in [](#eq-cs-cnbeta) is

$$
\frac{2 \times 0.01142}{0.314 \times 1.43} = 0.0509
$$

Together,

$$
C_{n_\beta} = 0.1283 - 0.0509 = 0.0774\ \text{per rad}
$$

This is inside the range.

With the first choice of 0.05, the same steps give less. The area of the vertical tail is then 0.0408 m², the factor of [](#eq-cs-sidewash) drops to 0.798, and the tail term is $0.798 \times 0.05 \times 2.09 = 0.0834$. The yaw stiffness is $0.0834 - 0.0509 = 0.0325$ per radian, below the range. The fuselage takes back more than half of what that tail gives, and the high wing lowers the factor of the flow. This is why the example uses 0.07. Compute both terms for your own aircraft.

## The rudder

The rudder is the hinged rear part of the vertical tail. It yaws the aircraft when the pilot commands it, and it holds a sideslip when the flight needs one. The crosswind landing is the case that sizes it.

**Rudder power.** A deflected rudder changes the lift of the vertical tail as a change of its angle of attack would, by the fraction $\tau_r$ of the rudder angle. This is the control effectiveness of [page 5.4](trim.md#control-effectiveness), for a hinged part of chord $c_f$ on a section of chord $c$:

$$
\tau = 0.85\left[1 - \frac{\theta_f - \sin\theta_f}{\pi}\right] \qquad\text{with}\qquad \cos\theta_f = 2\,\frac{c_f}{c} - 1
$$

The yawing moment per radian of rudder is the volume coefficient times the lift-curve slope of the vertical tail times $\tau_r$:

:::{math}
:label: eq-cs-cndr
C_{n_{\delta_r}} = -V_V\, C_{L_\alpha}^{V}\,\tau_r
:::

The minus sign follows from the sign convention: a positive angle, trailing edge to the left, turns the nose to the left. The factor of the flow at the tail is taken as 1 here: the sidewash belongs to the sideslip, and the speed of the air at the tail is taken as the flight speed.

**The crosswind check.** In a crosswind landing the aircraft follows the runway with its nose along the runway, while the air moves across it at the speed $V_w$ ({numref}`fig-cs-crosswind`). Through the air, the aircraft then moves partly sideways, against the wind. It flies in a steady sideslip:

$$
\tan\beta = \frac{V_w}{V}
$$

where $V$ is the speed along the runway. The yaw stiffness turns the nose toward the wind, and the rudder has to cancel that moment:

:::{math}
:label: eq-cs-crosswind
C_{n_\beta}\,\beta + C_{n_{\delta_r}}\,\delta_r = 0 \qquad\text{so}\qquad \delta_r = -\frac{C_{n_\beta}}{C_{n_{\delta_r}}}\,\beta
:::

The example uses a crosswind of 0.3 of the speed along the runway. The speed through the air is then a few percent higher than the speed along the runway. The rudder angle has to lie inside the travel with room to spare, because gusts add to the steady wind.

:::{figure} figures/p55-crosswind.svg
:label: fig-cs-crosswind
:alt: The example aircraft seen from above on a dashed runway centerline, nose to the left, with two open arrows for a crosswind that blows across the runway from the side of the right wing. A velocity triangle starts at the center of gravity: the speed V along the runway, the crosswind speed V w at a right angle to it, and the velocity through the air, which points forward and toward the right wing at the sideslip angle beta. Below, the section of the vertical tail from above, enlarged: the relative wind arrives at the sideslip angle of 16.7 degrees from the chord line, and the hatched rudder is turned by the rudder angle delta r of 14.7 degrees, trailing edge away from the wind. A note says that both angles are positive as drawn.
:width: 95%

Computed for the invented survey aircraft: a crosswind of 0.3 of the speed along the runway, with both angles to scale. The aircraft slips at 16.7°, and the rudder holds the nose on the runway heading with its trailing edge turned 14.7° toward the downwind side.
:::

**Example.** The rudder has 0.35 of the chord of the vertical tail and moves 25° each way. For this chord fraction, $\cos\theta_f = 2 \times 0.35 - 1 = -0.30$, which gives $\theta_f = 1.8755$ rad and $\sin\theta_f = 0.9539$.

$$
\tau_r = 0.85\left[1 - \frac{1.8755 - 0.9539}{\pi}\right] = 0.601
$$

$$
C_{n_{\delta_r}} = -0.07 \times 2.09 \times 0.601 = -0.0879\ \text{per rad}
$$

With $V_w/V = 0.3$, the sideslip is $\beta = {16.7}^\circ$. The ratio of the two derivatives is the same in degrees and in radians:

$$
\delta_r = \frac{0.0774}{0.0879} \times 16.7 = {14.7}^\circ
$$

The rudder uses 59% of its travel, and 10.3° are left for gusts. The same sideslip also rolls the aircraft, and the ailerons have to hold the wings level. The section on the roll due to sideslip checks that with [](#eq-cs-aileron-slip).

## The ailerons

The {term}`ailerons <Aileron>` are hinged parts of the trailing edge near the two wing tips. They move in opposite directions. The wing with the aileron down gains lift, the other wing loses lift, and the aircraft rolls toward the aileron that is up.

### Where to put them

A strip of wing at the distance $y$ from the centerline rolls the aircraft with the arm $y$. A strip near the tip therefore counts for more than the same strip near the root, and the ailerons go outboard ({numref}`fig-cs-ailerons`).

:::{figure} figures/p55-aileron-planform.svg
:label: fig-cs-ailerons
:alt: The example aircraft seen from above, to scale, nose to the left, with a dash-dot centerline. On each half of the tapered wing a hatched strip along the trailing edge near the tip marks an aileron of 0.25 of the chord, and two notes say that a positive aileron angle moves the right aileron up and the left aileron down. Two dimensions from the centerline give the inboard end of an aileron, y 1 equal to 0.393 meters, and its outboard end, y 2 equal to 0.679 meters. A narrow filled strip crosses the right wing inside the aileron span, at the arm y from the centerline, labeled strip at y, chord c of y, width d y.
:width: 90%

Computed for the invented survey aircraft: the ailerons to scale. Each strip of the wing in front of an aileron rolls the aircraft with its distance $y$ from the centerline as the arm, so the outboard strips count most.
:::

### Roll damping

When the aircraft rolls, the wing that goes down meets the air from below. Its angle of attack grows, and with it its lift. On the wing that goes up the lift drops ({numref}`fig-cs-helix`). Both changes oppose the roll. This is {term}`roll damping`, and it grows with the roll rate.

The wing tip moves forward at the airspeed $V$ and down at $p\,b/2$, so its path through the air is a helix. The angle of that path, $p\,b/(2V)$ in radians, is the {term}`helix angle`. It is also the change of the angle of attack at the tip.

:::{figure} figures/p55-roll-helix.svg
:label: fig-cs-helix
:alt: Two drawings. Above, the example aircraft seen from behind, rolling to the right at the roll rate p, positive as drawn: the right wing tip moves down and the left wing tip moves up, each at the tip speed p b over 2. A long lift arrow on the right wing is labeled more lift, a short one on the left wing less lift, and a curved arrow under the fuselage shows the damping moment, opposite to the roll. Below, the path of the right wing tip seen from the left side: the tip moves forward at the airspeed V and down at p b over 2, so its path slopes down at the helix angle, p b over 2 V, which is 9.21 degrees in the example.
:width: 70%

Schematic, with the helix angle of the example to scale. The wing tip that goes down meets the air at a larger angle of attack, which adds lift on that side. The two changes in lift make the damping moment, which opposes the roll.
:::

The roll damping derivative $C_{l_p}$ is the rolling moment coefficient per radian of helix angle. Adding up the strips of a wing with a straight taper from root to tip gives

:::{math}
:label: eq-cs-clp
C_{l_p} = -\frac{C_{L_\alpha}^\text{roll}}{12}\;\frac{1 + 3\lambda}{1 + \lambda}
\qquad\text{with}\qquad
C_{L_\alpha}^\text{roll} = \frac{C_{l_\alpha}}{1 + \dfrac{2\,C_{l_\alpha}}{\pi\,\text{AR}}}
:::

Here $\lambda$ is the {term}`taper ratio` and $C_{L_\alpha}^\text{roll}$ is the lift-curve slope of the wing in roll. In a roll one wing lifts more and the other less. For this lift distribution the finite span lowers the slope more than it does for the lift of the whole wing, which is the reason for the factor 2. For a rectangular wing the result is one sixth of the slope.

### Aileron power and the roll rate

The {term}`aileron power` $C_{l_{\delta_a}}$ is the rolling moment coefficient per radian of aileron. We add up the strips in front of one aileron, from its inboard end $y_1$ to its outboard end $y_2$, each with its chord $c(y)$ and its arm $y$:

:::{math}
:label: eq-cs-clda
C_{l_{\delta_a}} = \frac{2\,C_{L_\alpha}^\text{roll}\,\tau_a}{S\,b}\int_{y_1}^{y_2} c(y)\,y\,dy
:::

$\tau_a$ is the control effectiveness for the chord fraction of the aileron. For a wing with a straight taper and the root chord $c_r$, the chord is

$$
c(y) = c_r\left[1 - (1 - \lambda)\,\frac{2\,y}{b}\right]
$$

and the integral is

:::{math}
:label: eq-cs-integral
\int_{y_1}^{y_2} c\,y\,dy = c_r\left[\frac{y_2^2 - y_1^2}{2} - \frac{2\,(1 - \lambda)\,(y_2^3 - y_1^3)}{3\,b}\right]
:::

[](#eq-cs-clp) and [](#eq-cs-integral) hold for a straight taper only. If the planform of your wing has a break, do both integrals over the real chord.

With the ailerons held, the roll rate grows until the damping moment balances the moment of the ailerons:

:::{math}
:label: eq-cs-helix
C_{l_{\delta_a}}\,\delta_a + C_{l_p}\,\frac{p\,b}{2V} = 0 \qquad\text{so}\qquad \frac{p\,b}{2V} = -\frac{C_{l_{\delta_a}}}{C_{l_p}}\,\delta_a
:::

The ailerons set a helix angle. The roll rate that goes with it grows with the speed, so the check is made at a low speed: 1.3 times the {term}`stall speed`, the speed of the approach. Choose a roll rate $p_\text{req}$ for that speed ({numref}`tbl-cs-starting`). The aileron power it needs is

:::{math}
:label: eq-cs-clda-req
C_{l_{\delta_a},\text{req}} = \frac{p_\text{req}\,b}{2V}\;\frac{-C_{l_p}}{\delta_a}
:::

### Example

Each aileron of the survey aircraft has 0.25 of the wing chord and runs from 0.55 to 0.95 of the half span. The half span is 0.715 m, so $y_1 = 0.55 \times 0.715 = 0.393$ m and $y_2 = 0.95 \times 0.715 = 0.679$ m. Each aileron is 0.286 m long. The ailerons move 20° each way. The target is 120 degrees per second at the approach speed, 1.3 times the stall speed limit. That limit is 12 m/s, the requirement of the example in [Chapter 2](../chapter-2/design-point.md). The wing has an aspect ratio of 6.5, a taper ratio of 0.60, a root chord of 0.274 m, and an airfoil with a slope of 6.29 per radian.

**Step 1, the slope in roll and the roll damping.**

$$
C_{L_\alpha}^\text{roll} = \frac{6.29}{1 + \frac{2 \times 6.29}{\pi \times 6.5}} = 3.89\ \text{per rad}
$$

$$
C_{l_p} = -\frac{3.89}{12} \times \frac{1 + 3 \times 0.6}{1 + 0.6} = -0.567\ \text{per rad}
$$

**Step 2, the control effectiveness.** $\cos\theta_f = 2 \times 0.25 - 1 = -0.50$ gives $\theta_f = 2.0944$ rad and $\sin\theta_f = 0.8660$.

$$
\tau_a = 0.85\left[1 - \frac{2.0944 - 0.8660}{\pi}\right] = 0.518
$$

**Step 3, the integral.** With $1 - \lambda = 0.4$,

$$
\begin{aligned}
\int_{y_1}^{y_2} c\,y\,dy &= 0.274\,\Big[\frac{0.679^2 - 0.393^2}{2} \\
&\;\;\;\; - \frac{2 \times 0.4 \times (0.679^3 - 0.393^3)}{3 \times 1.43}\Big] \\
&= 0.02911\ \text{m}^3
\end{aligned}
$$

**Step 4, the aileron power.**

$$
C_{l_{\delta_a}} = \frac{2 \times 3.89 \times 0.518 \times 0.02911}{0.314 \times 1.43} = 0.261\ \text{per rad}
$$

**Step 5, the roll rate.** The helix angle at the full aileron angle, from [](#eq-cs-helix), is

$$
\frac{p\,b}{2V} = \frac{0.261}{0.567} \times 20 = {9.21}^\circ
$$

which is 0.161 rad. At the approach speed of $1.3 \times 12$ m/s the roll rate is

$$
p = 9.21 \times \frac{2 \times 1.3 \times 12}{1.43} = 201\ \text{deg/s}
$$

**Step 6, the check.** From [](#eq-cs-clda-req), the target of 120 degrees per second needs

$$
C_{l_{\delta_a},\text{req}} = \frac{120 \times 1.43}{2 \times 1.3 \times 12} \times \frac{0.567}{20} = 0.156\ \text{per rad}
$$

The ailerons give 0.261 per radian, which is 1.7 times what the target needs.

:::{warning} Strip theory gives too much aileron power
Do not read the factor of 1.7 as a margin. The integral treats each strip of the wing as if it were alone. On a real wing the lift falls off toward the tip, where the ailerons are, and the hinge gaps leak. In this course we take the aileron power computed in this way as 1.3 to 2 times too high, from experience with small aircraft. Divided by 1.3, the roll rate of the example is 155 degrees per second. Divided by 2, it is about 100, below the target.
:::

If the ailerons are too weak, make them longer or wider, move them outboard, give them more travel, or seal the hinge gaps.

The aileron that goes down adds drag on the wing that rises, so the nose yaws away from the turn. This is {term}`adverse yaw`. Ailerons that move more up than down, for example 25° up and 15° down, reduce it at a small cost in aileron power, and the rudder corrects the rest.

## Roll due to sideslip

The last check is about what the aircraft does in roll when it slips sideways. A wing with dihedral rolls the aircraft out of a sideslip. This is the {term}`dihedral effect`.

Suppose the aircraft slips to the right, so that a part of the relative wind arrives from the right. Seen from behind ({numref}`fig-cs-dihedral`), this sideways flow meets the right panel from below, because the panel rises toward its tip. The angle of attack of the right panel grows by about $\beta\,\Gamma$, where $\Gamma$ is the dihedral angle, and that of the left panel drops by the same amount. The right wing gains lift, the left wing loses lift, and the aircraft rolls to the left, away from the sideslip.

:::{figure} figures/p55-dihedral.svg
:label: fig-cs-dihedral
:alt: Two drawings. Above, the example aircraft seen from behind, with both wing panels raised toward the tips by the dihedral angle gamma, and an open arrow under the right panel for the sideways part of the relative wind, which arrives from the right in a positive sideslip. A long lift arrow on the right panel is labeled more lift and a short one on the left panel less lift, and a curved arrow over the fuselage shows the rolling moment, negative, which raises the right wing. Below, the round fuselage section at the wing, enlarged, with two dimensions: the fuselage diameter d f, and the height z w of the wing root above the centerline of the fuselage.
:width: 85%

Schematic, with the dihedral drawn at 10°. The sideways flow of a sideslip meets the windward panel from below, so that panel gains lift and the aircraft rolls away from the sideslip. The lower drawing shows the two lengths of the wing position term.
:::

A positive sideslip gives a negative rolling moment, so a stable aircraft has $C_{l_\beta} < 0$. The size of the dihedral term follows from the same picture, in three steps.

1. Each half of the wing has the area $S/2$. Its angle of attack changes by $\beta\,\Gamma$, so its lift changes by $q\,\tfrac{S}{2}\,C_{L_\alpha}^{W}\,\beta\,\Gamma$, up on the right and down on the left. Here $q$ is the dynamic pressure, $\Gamma$ is in radians, and $C_{L_\alpha}^{W}$ is the lift-curve slope of the wing.
2. Each change acts at the centroid of the area of its half wing, which is at the distance $\bar y$ of the mean aerodynamic chord from the centerline ([page 5.1](wing-design.md)). The two changes together give the rolling moment $-2\,q\,\tfrac{S}{2}\,C_{L_\alpha}^{W}\,\beta\,\Gamma\,\bar y$.
3. Divide by $q\,S\,b$ and by $\beta$.

With a second term for the position of the wing on the fuselage, the estimate is

:::{math}
:label: eq-cs-clbeta
C_{l_\beta} \approx -C_{L_\alpha}^{W}\,\Gamma\,\frac{\bar y}{b} + \Delta C_{l_\beta}
\qquad\text{with}\qquad
\frac{\bar y}{b} = \frac{1}{6}\,\frac{1 + 2\lambda}{1 + \lambda}
:::

For a rectangular wing $\bar y / b$ is one quarter, and the dihedral term is one quarter of the slope times $\Gamma$. Taper moves the area inboard and makes the term smaller.

The second term is the position of the wing on the fuselage. In a sideslip the air flows around the fuselage, up on the windward side above the centerline and down below it. A high wing meets the upward flow at its windward root and gains lift there, so a high wing acts like extra dihedral. For a high wing, DATCOM (Hoak and Finck, 1978) estimates

:::{math}
:label: eq-cs-wing-position
\Delta C_{l_\beta} = -1.2\,\sqrt{\text{AR}}\;\frac{z_w}{b}\;\frac{2\,d_f}{b}
:::

per radian, where $z_w$ is the height of the wing root above the centerline of the fuselage and $d_f$ is the diameter of the fuselage at the wing, as in [](#eq-cs-sidewash). For a low wing the term has the same size and the opposite sign. This is why low wings are built with more dihedral, as the wing position cards of [page 4.2](../chapter-4/configuration-options.md) show.

Gudmundsson (2014) gives −0.15 to −0.05 per radian as the range of $C_{l_\beta}$ for general aviation aircraft, and in this course we use the same range for a small aircraft. With less, the aircraft does not right itself after a disturbance. With more, every gust from the side rolls it.

**Example.** The wing of the survey aircraft has 2° of dihedral, which is 0.0349 rad, and a lift-curve slope of 4.78 per radian ([page 5.3](static-stability.md)). Its mean aerodynamic chord is 0.328 m from the centerline ([page 5.1](wing-design.md)). The dihedral term is

$$
-4.78 \times 0.0349 \times \frac{0.328}{1.43} = -0.0383
$$

The wing root is 0.055 m above the centerline of the fuselage, and the fuselage is 0.12 m in diameter. The size of the wing position term is

$$
1.2 \times \sqrt{6.5} \times \frac{0.055}{1.43} \times \frac{2 \times 0.12}{1.43} = 0.0197
$$

$$
C_{l_\beta} = -0.0383 - 0.0197 = -0.058\ \text{per rad}
$$

This is inside the range, near its weak end, and 66% of it comes from the dihedral. The high wing alone is worth about 1.0° of dihedral on this aircraft. With this wing position, any dihedral between 1.6° and 6.8° keeps $C_{l_\beta}$ inside the range.

**The ailerons in the crosswind.** In the steady sideslip of the crosswind landing, this moment rolls the aircraft away from the wind, and the ailerons have to cancel it:

:::{math}
:label: eq-cs-aileron-slip
C_{l_\beta}\,\beta + C_{l_{\delta_a}}\,\delta_a = 0 \qquad\text{so}\qquad \delta_a = -\frac{C_{l_\beta}}{C_{l_{\delta_a}}}\,\beta
:::

With the aileron power of 0.261 per radian and the sideslip of 16.7°,

$$
\delta_a = \frac{0.058}{0.261} \times 16.7 = {3.7}^\circ
$$

The angle is positive: the ailerons push the right wing, the one toward the wind, down against the dihedral effect. Strip theory gives too much aileron power, by the factor of 1.3 to 2 of the warning above, so the real angle is between 4.8° and 7.4°. The travel is 20°, and the ailerons hold this crosswind with room to spare.

## The derivatives as a set

Every check of this chapter used a slope, such as the pitching moment against the angle of attack. These slopes are the stability and control derivatives of the aircraft.

:::{prf:definition} Stability derivative and control derivative
:label: def-stability-derivative

A {term}`stability derivative` is the change of a force or moment coefficient of the aircraft per unit change of one motion variable, an angle or a rate, with the others held. A control derivative is the same for the angle of one control surface. Angles are in radians.
:::

Near a trimmed flight condition, each coefficient is taken as a sum of such terms. For the pitching moment:

$$
C_M \approx C_{M_0} + C_{M_\alpha}\,\alpha + C_{M_q}\,\frac{q\,\bar c}{2V} + C_{M_{\delta_e}}\,\delta_e
$$

In this section $q$ is the pitch rate, in radians per second. On the other pages of the chapter $q$ is the dynamic pressure. The derivatives come in three families:

- **Static**, with the angles $\alpha$ and $\beta$. They measure stiffness: how hard the aircraft pushes back when it is turned away from the airflow.
- **Rate**, with the roll, pitch, and yaw rates $p$, $q$, and $r$, written without units as $p\,b/(2V)$, $q\,\bar c/(2V)$, and $r\,b/(2V)$. They measure damping.
- **Control**, with the control angles $\delta_e$, $\delta_a$, and $\delta_r$. They measure control power.

### Three more rate derivatives

The roll damping is already in hand. The other three rate derivatives all come from a tail that swings through the air when the aircraft rotates:

:::{math}
:label: eq-cs-rates
\begin{aligned}
C_{M_q} &= -2\,V_H\,\frac{l_t}{\bar c}\,C_{L_\alpha}^{T} \\
C_{M_{\dot\alpha}} &= C_{M_q}\,\frac{d\varepsilon}{d\alpha} \\
C_{n_r} &= -2\,V_V\,\frac{l_v}{b}\,C_{L_\alpha}^{V}
\end{aligned}
:::

- **Pitch damping, $C_{M_q}$.** A pitch rate moves the horizontal tail up or down through the air. Its angle of attack changes, and the change in lift opposes the rotation.
- **Downwash lag, $C_{M_{\dot\alpha}}$.** The downwash at the tail was made by the wing a moment earlier, the time the air takes to travel the tail arm. When the angle of attack changes, the tail is in the old downwash for that moment.
- **Yaw damping, $C_{n_r}$.** A yaw rate swings the vertical tail sideways, and its side force opposes the rotation. As for the rudder power, the factor of the flow at the tail is taken as 1.

In each of them the tail arm appears twice, once inside the volume coefficient and once on its own. A short tail arm costs damping quickly.

**Example.** [Page 5.3](static-stability.md) gives the horizontal tail of the survey aircraft: $V_H = 0.541$, $l_t/\bar c = 2.46$, $C_{L_\alpha}^{T} = 3.88$ per radian, and a downwash slope $d\varepsilon/d\alpha = 0.468$.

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

{numref}`tbl-cs-derivatives` collects the derivatives of the survey aircraft. The elevator derivatives are on [page 5.4](trim.md).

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

Check the signs first:

- $C_{M_\alpha} < 0$: the aircraft is stable in pitch.
- $C_{n_\beta} > 0$: the nose turns into the wind.
- $C_{l_\beta} < 0$: the aircraft rolls away from a sideslip.
- $C_{M_q}$, $C_{l_p}$, and $C_{n_r}$ are negative: every rotation is damped.

A wrong sign is either an unstable aircraft or a mistake in the calculation, and it has to be found before the aircraft is built. Then compare the sizes with the ranges. A value that is outside a range by a factor of 2 needs an explanation.

The pitch stiffness depends on the center of gravity, so state it with the loading it belongs to. The table shows how much it changes between the two loadings of the example.

These estimates come from the geometry alone. In this course we expect them to be within 20 to 50% of what a flight test gives. That is enough to size the surfaces and to check the signs. Two errors have a known direction. {term}`Strip theory` gives too much aileron power, as shown above. Also, at the low Reynolds numbers of a small aircraft the lift-curve slopes and the control effectiveness are lower than the textbook values.

Once the geometry is drawn, a vortex-lattice program such as AVL (Drela and Youngren, n.d.) computes the whole set from it. Use it as a cross-check of the hand estimates.

:::{admonition} Your RFP
:class: rfp

The RFP limits the wingspan to 150 cm, and it lists the roll rate among the quantities to record in the flight test. Your team chooses the crosswind and the roll rate that the aircraft is designed for. Assignment A5B uses the methods of this page.

- What vertical tail volume coefficient do you start from? What does your aircraft look like with that tail drawn on it?
- How large are the factor of the flow at the tail and the fuselage term of your yaw stiffness? Is the yaw stiffness inside the range?
- Which crosswind do you design for, and how much rudder travel and aileron travel are left at that crosswind?
- Which roll rate do you ask for, and at which speed? By what factor does your computed aileron power exceed what that roll rate needs?
- Does your wing have a straight taper from root to tip? If it does not, how do you compute the two integrals?
- How much of your $C_{l_\beta}$ comes from the dihedral and how much from the wing position?
:::

:::{important} Summary
- A volume coefficient gives the first size of the vertical tail. The yaw stiffness, with the factor of the flow at the tail and the fuselage term, decides whether that size stays.
- The rudder and the ailerons are checked in a crosswind landing, and the ailerons also with a roll rate at 1.3 times the stall speed. Aileron power from strip theory is too high, so a result near the target is not enough.
- Check the sign of every derivative, then its size against the ranges, and state the pitch stiffness with its center of gravity.
:::

:::{exercise} For discussion
:label: ex-control-surfaces

1. A team moves its vertical tail aft and makes the arm 20% longer, with the same tail area. By how much does the tail term of the yaw stiffness change? By how much does the yaw damping change?
2. The ailerons of the example are moved inboard, to run from 0.30 to 0.70 of the half span, with the same chord fraction. Without computing, does the roll rate go up or down? Which term of [](#eq-cs-integral) tells you?
3. A low-wing aircraft with no dihedral comes out with a positive $C_{l_\beta}$. Explain why, and name two changes that would make it negative.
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

---
title: "5.3 The tail and static stability"
short_title: 5.3 Static stability
---

A wing by itself does not maintain a steady angle of attack; after a gust, it continues pitching away from equilibrium. This page introduces the horizontal tail and establishes how to size it, examining what causes an aircraft to return to its trimmed angle of attack, where the center of gravity must lie, and how much tail area is required across all flight loadings.

:::{note} Key takeaways
- An aircraft is statically stable in pitch when its pitching moment becomes more nose-down as angle of attack increases, a restoring effect supplied by the horizontal tail.
- The neutral point is the center-of-gravity station where pitch stability vanishes; static margin is the nondimensional distance from the center of gravity aft to the neutral point.
- Because center-of-gravity location shifts with payload and battery placement, specify static margin as a target band and verify every loading condition against it.
- The scissor plot maps required tail area ratio against center-of-gravity position for stability, stall recovery, and takeoff rotation, ensuring the selected tail encloses every loading condition.
:::

## What the horizontal tail does

The horizontal tail performs three primary functions:

- **Stability:** returns the aircraft toward its trimmed angle of attack after a disturbance (covered on this page).
- **Trim:** balances aerodynamic pitching moments so the aircraft holds the lift coefficient required for a given airspeed ([page 5.4](trim.md)).
- **Control:** changes angle of attack and airspeed through {term}`elevator` deflection ([page 5.4](trim.md)).

[Page 4.2](../chapter-4/configuration-options.md) compared competing empennage layouts. This page analyzes a conventional horizontal tail mounted at the aft end of the fuselage, characterized by five design parameters ({numref}`tbl-tail-parameters`).

:::{table} Horizontal tail design parameters and baseline values for the sample survey aircraft.
:label: tbl-tail-parameters

| Parameter | Symbol | Role in design | Example |
| --- | --- | --- | --- |
| Area | $S_t$ | Together with tail arm, sets tail moment authority | 0.22 of the wing area |
| Tail arm | $l_t$ | Distance between the wing and tail aerodynamic centers | 0.55 m |
| {term}`Aspect ratio` | $\text{AR}_t$ | Sets tail span, lift-curve slope, and stall angle | 4 |
| Airfoil | | Governs tail lift slope and stall behavior | Symmetric, 9% thick |
| Incidence | $i_t$ | Angle between tail chord and fuselage reference line; shifts trim elevator angle across all speeds ([page 5.4](trim.md)) | 0° |

:::

Two standard conventions guide initial sizing. Because the tail must generate lift both upward and downward, symmetric airfoils are the default choice. Raymer (2018, Chapter 4) recommends horizontal tail aspect ratios between 3 and 5; keeping tail aspect ratio below wing aspect ratio ensures the tail stalls at a higher angle of attack and remains effective after the main wing stalls.

The sample wing has an area of 0.314 m² ([page 5.1](wing-design.md)). Assuming a rectangular horizontal tail, its span $b_t$ and chord $\bar c_t$ follow directly from the area ratio and aspect ratio:

$$
S_t = 0.22 \times 0.314 = 0.0691\ \text{m}^2
$$

$$
b_t = \sqrt{4 \times 0.0691} = 0.526\ \text{m} \qquad \bar c_t = \frac{0.0691}{0.526} = 0.131\ \text{m}
$$

The area ratio of 0.22 is a starting choice; the remainder of this page verifies whether it satisfies all stability and control limits.

## How each part changes the pitching moment

Pitching moments are taken about the center of gravity, with nose-up moments defined as positive.

:::{prf:definition} Static stability in pitch
:label: def-static-stability

An aircraft is {term}`statically stable <Static stability>` in pitch when an increase in angle of attack produces a nose-down restoring pitching moment about the center of gravity, meaning the pitching-moment slope $C_{M_\alpha}$ (also called pitch stiffness) is negative.
:::

Each major component contributes to $C_{M_\alpha}$:

- **Wing.** Wing lift acts at the {term}`aerodynamic center`, near the quarter-chord. Because the center of gravity sits aft of that point on most aircraft, increasing angle of attack adds lift ahead of the center of gravity and creates a nose-up moment. The wing is destabilizing.
- **Fuselage and nose-mounted propeller.** Both produce a nose-up moment that increases with angle of attack, so both are also destabilizing.
- **Horizontal tail.** Located well aft of the center of gravity, the tail generates additional upward lift as angle of attack rises, producing a restoring nose-down moment. The tail is stabilizing.

The complete aircraft is stable when the tail's stabilizing contribution outweighs the destabilizing contributions of the rest of the airframe. {numref}`fig-moment-contributions` plots the wing and tail moment curves for the sample aircraft.

:::{figure} figures/p53-moment-contributions.svg
:label: fig-moment-contributions
:alt: Plot of the pitching moment coefficient about the center of gravity against the angle of attack, from minus 4 to 14 degrees, with three straight lines. The wing line is negative and rises slowly, from minus 0.08 to minus 0.05. The tail line falls steeply, from 0.14 to minus 0.20. The dashed line for wing and tail together falls from 0.06 to minus 0.25 and crosses zero at a square marked trim, at an angle of attack of minus 0.4 degrees.
:width: 80%

Wing, tail, and combined pitching-moment curves for the sample survey aircraft (camera installed, elevator neutral). The tail moment drops more than ten times faster than the wing moment rises, producing a negative net slope; trim occurs where the combined curve crosses zero.
:::

Three features of {numref}`fig-moment-contributions` are worth noting:

- The wing line has a shallow positive slope because, with the camera installed, the center of gravity lies only 0.02 of the chord behind the wing aerodynamic center.
- The wing curve stays negative everywhere due to the nose-down camber moment of the airfoil.
- The tail curve is positive at low angles of attack, where the tail generates a download to counter wing camber and hold the nose up.

## Moments about the center of gravity

To evaluate stability quantitatively, the derivation sums pitching moments about the center of gravity. {numref}`fig-moment-arms` defines the forces and moment arms: wing lift $L^{W}$ and section moment $M_\text{ac}^{W}$ act at the wing aerodynamic center, while tail lift $L^{T}$ acts at the tail aerodynamic center a distance $l_t$ aft of the wing aerodynamic center.

:::{figure} figures/p53-moment-arms.svg
:label: fig-moment-arms
:alt: Side view of a small high-wing aircraft, nose to the left. A tall upward force arrow, the wing lift, starts at the wing aerodynamic center, with a curved arrow in the nose-up direction next to it, the wing moment, and an upward force arrow less than half as tall, the tail lift, starts at the tail aerodynamic center. The center of gravity is marked in the fuselage, a short distance behind the wing lift. Below the aircraft, a short dimension line shows the wing-lift moment arm, from the wing aerodynamic center to the center of gravity, and a long one shows the tail arm, from the wing aerodynamic center to the tail aerodynamic center.
:width: 80%

Force and moment-arm schematic (not to scale; the wing-lift moment arm is exaggerated for clarity). Because wing lift acts close ahead of the center of gravity while tail lift acts far aft, a modest tail force balances a large wing force. Forces and moments are drawn in their positive sign conventions; across most flight conditions, tail lift is negative (a download).
:::

Summing moments about the center of gravity (nose up positive) gives

:::{math}
:label: eq-moment-sum
M_\text{cg} = M_\text{ac}^{W} + L^{W}\,(x_\text{cg} - x_\text{ac}) - L^{T}\,\left[\,l_t - (x_\text{cg} - x_\text{ac})\,\right]
:::

Three simplifying assumptions apply here: the symmetric tail airfoil has zero aerodynamic pitching moment about its own aerodynamic center, dynamic pressure at the tail equals freestream dynamic pressure, and fuselage and propeller pitching moments are omitted.

Following the notation of [page 5.1](wing-design.md), superscripts $W$ and $T$ denote coefficients referenced to wing or horizontal tail area, while unadorned symbols refer to the complete aircraft.

Dividing [](#eq-moment-sum) by $q\,S\,\bar c$, where $q$ is dynamic pressure, $S$ is wing area, and $\bar c$ is {term}`mean aerodynamic chord` ([page 5.1](wing-design.md)), yields

:::{math}
:label: eq-pitching-moment
C_M = C_{m_0} + C_L\,(\bar x_\text{cg} - \bar x_\text{ac}) - V_H\,C_L^{T}
\qquad\text{with}\qquad
C_L = C_L^{W} + \frac{S_t}{S}\,C_L^{T}
:::

Here $C_{m_0}$ is the airfoil zero-lift pitching moment coefficient about its aerodynamic center, $\bar x_\text{cg}$ and $\bar x_\text{ac}$ are stations nondimensionalized by $\bar c$ from the leading edge, and $V_H$ captures the geometric sizing of the horizontal tail.

:::{prf:definition} Tail volume coefficient
:label: def-tail-volume

The horizontal {term}`tail volume coefficient` is the product of tail area and {term}`tail arm` normalized by wing area and mean aerodynamic chord:

$$
V_H = \frac{S_t\,l_t}{S\,\bar c}
$$
:::

A smaller tail on a longer moment arm produces the same $V_H$ and static moment authority as a larger tail on a shorter arm. For the sample aircraft, with $\bar c$ = 0.224 m:

$$
\frac{l_t}{\bar c} = \frac{0.55}{0.224} = 2.46 \qquad V_H = 0.22 \times 2.46 = 0.541
$$

## Lift-curve slopes and downwash

Pitch stability depends on how rapidly wing and tail lift vary with angle of attack, governed by the finite-surface lift-curve slopes (in per radian) from [page 5.1](wing-design.md#lift-curve-slope).

For the sample wing ($C_{l_\alpha} = 6.29$, aspect ratio 6.5, and Oswald efficiency 0.973 from [page 5.2](drag-buildup.md)), lifting-line theory gives

$$
C_{L_\alpha}^{W} = \frac{6.29}{1 + 6.29/(\pi \times 0.973 \times 6.5)} = 4.78
$$

For the low-aspect-ratio horizontal tail, Helmbold's equation applies, with a thin symmetric section slope of $2\pi$ per radian. With $\pi\,\text{AR}_t/C_{l_\alpha} = 4/2 = 2$,

$$
C_{L_\alpha}^{T} = \frac{\pi \times 4}{1 + \sqrt{1 + 2^{2}}} = 3.88
$$

### The downwash factor

The horizontal tail operates in the wake of the lifting wing, which deflects the oncoming flow downward by the {term}`downwash` angle $\varepsilon$ ({numref}`fig-downwash`). Consequently, the tail meets the local flow at an angle of attack $\alpha - \varepsilon + i_t$.

:::{figure} figures/p53-downwash.svg
:label: fig-downwash
:alt: Side view of a wing section and, behind and below it, a smaller tail section, both tilted nose up by the same angle. A level open arrow at the left is the free stream, and its line passes under the wing, bends downward behind it, and ends in a second open arrow that reaches the leading edge of the tail from slightly above. At the wing, the angle between the free stream direction and the chord line is the angle of attack alpha. Behind the tail, three lines show the free stream direction, the direction of the flow at the tail, and the chord line: the angle between the first two is the downwash angle epsilon, and the angle between the last two, the tail angle alpha minus epsilon, is smaller than alpha.
:width: 95%

Wing downwash schematic (angles exaggerated for visibility). Wing lift deflects the wake downward by $\varepsilon$, reducing the tail's effective angle of attack relative to the wing (shown with zero tail incidence, so both chord lines are parallel).
:::

For an elliptically loaded wing, lifting-line theory gives a downwash angle of $C_L^{W}/(\pi\,\text{AR})$ at the wing and twice that value far downstream. Because a real tail lies between those limits, the downwash angle is written as

:::{math}
:label: eq-downwash
\varepsilon = \frac{\kappa\,C_L^{W}}{\pi\,\text{AR}}
\qquad\text{so that}\qquad
\frac{d\varepsilon}{d\alpha} = \frac{\kappa\,C_{L_\alpha}^{W}}{\pi\,\text{AR}}
\qquad\text{with}\qquad 1 \le \kappa \le 2
:::

This chapter uses $\kappa = 2$ throughout, which maximizes downwash and gives a conservative lower bound on static stability:

$$
\frac{d\varepsilon}{d\alpha} = \frac{2 \times 4.78}{\pi \times 6.5} = 0.468
$$

Thus the downwash slope $d\varepsilon/d\alpha$ removes nearly half of every degree of angle-of-attack change before the flow reaches the tail. Referenced to aircraft angle of attack, the effective tail lift-curve slope is

$$
C_{L_\alpha}^{T}\left(1 - \frac{d\varepsilon}{d\alpha}\right) = 3.88 \times (1 - 0.468) = 2.064
$$

where $1 - 0.468 = 0.532$ is the fraction of angle-of-attack change retained at the tail.

## The neutral point

Differentiating [](#eq-pitching-moment) with respect to angle of attack yields the aircraft lift-curve slope

$$
C_{L_\alpha} = C_{L_\alpha}^{W} + \frac{S_t}{S}\,C_{L_\alpha}^{T}\left(1 - \frac{d\varepsilon}{d\alpha}\right) = 4.78 + 0.22 \times 2.064 = 5.234
$$

and the aircraft pitch stiffness

:::{math}
:label: eq-cm-alpha
C_{M_\alpha} = C_{L_\alpha}\,(\bar x_\text{cg} - \bar x_\text{ac}) - C_{L_\alpha}^{T}\left(1 - \frac{d\varepsilon}{d\alpha}\right) V_H
:::

The first term is positive whenever the center of gravity lies aft of the wing aerodynamic center and increases as the center of gravity moves aft. The second term is the stabilizing tail contribution, always negative; for the sample aircraft,

$$
C_{L_\alpha}^{T}\left(1 - \frac{d\varepsilon}{d\alpha}\right) V_H = 2.064 \times 0.541 = 1.117
$$

The [survey aircraft](../chapter-1/needs-and-conops.md#example-aircraft) operates in two loading configurations: with the camera installed, $\bar x_\text{cg} = 0.27$, and with the camera removed, $\bar x_\text{cg} = 0.30$:

$$
\text{camera on board:}\qquad C_{M_\alpha} = 5.234 \times (0.27 - 0.25) - 1.117 = -1.012
$$

$$
\text{camera removed:}\qquad C_{M_\alpha} = 5.234 \times (0.30 - 0.25) - 1.117 = -0.855
$$

Both slopes are negative, confirming static pitch stability in both loadings, though stability decreases when the camera is removed and the center of gravity shifts aft.

Shifting the center of gravity far enough aft drives $C_{M_\alpha}$ to zero.

:::{prf:definition} Neutral point
:label: def-neutral-point

The {term}`neutral point` is the center-of-gravity location where pitch stiffness vanishes ($C_{M_\alpha} = 0$). Placing the center of gravity ahead of the neutral point makes the aircraft statically stable; placing it behind makes the aircraft statically unstable.
:::

Setting [](#eq-cm-alpha) to zero and solving for $\bar x_\text{cg}$ gives the stick-fixed neutral point:

:::{math}
:label: eq-neutral-point
\bar x_n = \bar x_\text{ac} + \frac{C_{L_\alpha}^{T}\left(1 - \dfrac{d\varepsilon}{d\alpha}\right) V_H}{C_{L_\alpha}^{W} + \dfrac{S_t}{S}\,C_{L_\alpha}^{T}\left(1 - \dfrac{d\varepsilon}{d\alpha}\right)}
:::

For the sample aircraft,

$$
\bar x_n = 0.25 + \frac{1.117}{5.234} = 0.463
$$

Without a tail, the neutral point sits at the wing aerodynamic center (0.25); adding the horizontal tail shifts it aft by $1.117/5.234 = 0.213$ of the chord, placing it $0.463 \times 224 = 104$ mm aft of the mean aerodynamic chord leading edge ({numref}`fig-neutral-point`).

Crucially, the neutral point is a purely aerodynamic property determined by the wing, tail, and tail arm; it does not depend on center-of-gravity location.

:::{figure} figures/p53-neutral-point.svg
:label: fig-neutral-point
:alt: A wing section drawn along the mean aerodynamic chord, with a scale in fractions of that chord from 0 at the leading edge to 1 at the trailing edge. Four points are marked on the chord line: the aerodynamic center of the wing at 0.25, an open circle, the center of gravity with the camera on board at 0.27, a square, the center of gravity with the camera removed at 0.30, a triangle, and the neutral point at 0.463, a diamond. Two dimension lines below the section run from each center of gravity back to the neutral point: a static margin of 0.193 with the camera on board and of 0.163 with the camera removed.
:width: 85%

Longitudinal stations along the mean aerodynamic chord for the sample survey aircraft (14% generic airfoil outline, ticked in tenths of chord). Both loading centers of gravity lie just behind the wing aerodynamic center and well ahead of the neutral point, with static margins shown below.
:::

## The static margin

:::{prf:definition} Static margin
:label: def-static-margin

The {term}`static margin` is the distance from the center of gravity aft to the neutral point, expressed as a fraction of mean aerodynamic chord:

$$
\text{SM} = \bar x_n - \bar x_\text{cg}
$$

A positive static margin indicates static pitch stability.
:::

For the two sample loadings:

$$
\text{camera on board:}\qquad \text{SM} = 0.463 - 0.27 = 0.193
$$

$$
\text{camera removed:}\qquad \text{SM} = 0.463 - 0.30 = 0.163
$$

In physical dimensions on a small aircraft, these margins are tight: $0.193 \times 224 = 43$ mm and $0.163 \times 224 = 37$ mm. Removing the camera shifts the center of gravity aft by 0.03 of the chord, or $0.03 \times 224 = 6.7$ mm.

Combining [](#eq-cm-alpha) and [](#eq-neutral-point) shows that static margin also equals the negative ratio of pitch stiffness to aircraft {term}`lift-curve slope`:

:::{math}
:label: eq-static-margin
\text{SM} = -\frac{C_{M_\alpha}}{C_{L_\alpha}} = -\frac{dC_M}{dC_L}
:::

Both forms match identically: $1.012/5.234 = 0.193$ and $0.855/5.234 = 0.163$.

### How much margin

Static margin involves a direct design trade-off between stability and maneuverability ({numref}`tbl-margin-effects`).

:::{table} Handling and drag trade-offs between low and high static margins.
:label: tbl-margin-effects

| Characteristic | Low static margin | High static margin |
| --- | --- | --- |
| Gust response | Recovers slowly, or diverges if negative | Recovers crisply |
| Pilot handling | Pitch-sensitive, demanding to fly manually | Stable, but sluggish to pitch inputs |
| Elevator authority | Small deflections required | Large deflections needed to trim slowly and rotate at takeoff |
| Trim drag | Small tail balancing load | Larger tail download and higher trim drag ([page 5.4](trim.md)) |

:::

For small remotely piloted aircraft in this course, a practical starting target is a static margin between 0.10 and 0.20.

Always design to a band rather than a single point for two reasons: center-of-gravity location shifts across payload and battery configurations, and the calculated neutral point carries modeling uncertainty (fuselage and propeller contributions were neglected and move the true neutral point forward, while the downwash factor was assumed).

Applying the 0.10 to 0.20 band to the sample aircraft restricts the center of gravity to

$$
0.463 - 0.20 = 0.263 \qquad\text{to}\qquad 0.463 - 0.10 = 0.363
$$

Both sample loadings fall inside this 0.10-chord window, which spans $0.10 \times 224 = 22$ mm on the wing.

:::{warning} A static margin belongs to one center of gravity
Any mass change or component relocation shifts the center of gravity, altering both $C_{M_\alpha}$ and static margin. Recompute them for every loading after every layout revision; carrying forward a static margin from an earlier design iteration is invalid.
:::

## Stability and trim on one line

Plotting pitching moment against lift coefficient with the elevator held neutral gives a straight line of slope $-\text{SM}$, directly from [](#eq-static-margin):

$$
C_M = C_M\big|_{C_L = 0} - \text{SM}\;C_L
$$

{numref}`fig-cm-lines` displays these curves for both loadings, highlighting two essential requirements:

- **Slope sets stability.** A downward-sloping line indicates static stability, with steeper slopes corresponding to greater stability; when the center of gravity reaches the neutral point, the line becomes horizontal.
- **Intercept sets trim.** The aircraft trims where the line crosses $C_M = 0$. For trim to occur at a positive lift coefficient, the zero-lift pitching moment $C_M|_{C_L = 0}$ must be positive (nose up).

Together, steady trimmed flight at positive lift requires both a negative slope and a positive zero-lift pitching moment.

:::{figure} figures/p53-cm-lines.svg
:label: fig-cm-lines
:alt: Plot of the pitching moment coefficient, from minus 0.25 to 0.1, against the lift coefficient, on an axis from 0 to 1.6. Two straight lines start at the same point, labeled 0.051 at zero lift, and fall as far as a lift coefficient of 1.4. The dashed line for the camera on board has a slope of minus 0.193 and crosses zero at a square, at a lift coefficient of 0.264, and the dotted line for the camera removed has a slope of minus 0.163 and crosses zero at a triangle, at 0.313. A level thin dashed line at 0.051 shows the case of the center of gravity at the neutral point.
:width: 80%

Neutral-elevator pitching-moment lines for both loadings of the sample survey aircraft. Both share the same zero-lift pitching moment, while the forward-CG loading exhibits a steeper slope; each curve crosses $C_M = 0$ at its neutral-elevator trim lift coefficient.
:::

In the example, $C_M|_{C_L = 0} = 0.051$ for both loadings because at zero net lift the aerodynamic forces form a pure couple, independent of reference point. The neutral-elevator trim lift coefficients are

$$
\text{camera on board:}\quad C_L = \frac{0.051}{0.193} = 0.264
\qquad\qquad
\text{camera removed:}\quad C_L = \frac{0.051}{0.163} = 0.313
$$

To trim at any other airspeed, the elevator shifts these lines vertically without altering their slope. [Page 5.4](trim.md) derives $C_M|_{C_L = 0}$ from airfoil camber and mounting incidences and solves for trim elevator deflection across the flight envelope.

## The scissor plot

Minimum static margin establishes the aft center-of-gravity limit, while two additional requirements constrain the tail sizing. A {term}`scissor plot` displays all three constraints together as required tail area ratio $S_t/S$ versus center-of-gravity station, named for the crossing forward-limit and aft-limit curves that resemble scissor blades.

### Stability

Substituting $\bar x_n = \bar x_\text{cg} + \text{SM}$ and $V_H = (S_t/S)(l_t/\bar c)$ into [](#eq-neutral-point) and solving for $S_t/S$ gives

:::{math}
:label: eq-scissor-stability
\frac{S_t}{S} = \frac{C_{L_\alpha}^{W}\,(\bar x_\text{cg} - \bar x_\text{ac} + \text{SM})}{C_{L_\alpha}^{T}\left(1 - \dfrac{d\varepsilon}{d\alpha}\right)\left(\dfrac{l_t}{\bar c} - \bar x_\text{cg} + \bar x_\text{ac} - \text{SM}\right)}
:::

This curve gives the tail area needed to achieve static margin SM at a given $\bar x_\text{cg}$. Shifting the center of gravity aft demands a larger tail; equivalently, for a fixed tail size, this curve defines the aft CG limit. Plot it at the minimum allowable static margin of the target band.

### Stall recovery

At stall, the aircraft should pitch nose-down naturally without pilot intervention. Requiring a nose-down recovery moment $C_{M_\text{rec}}$ at maximum lift yields

:::{math}
:label: eq-scissor-stall
\frac{S_t}{S} = \frac{C_{m_0} + C_{L_\text{max}}\,(\bar x_\text{cg} - \bar x_\text{ac}) - C_{M_\text{rec}}}{C_{L_\text{rec}}^{T}\left(\dfrac{l_t}{\bar c} - \bar x_\text{cg} + \bar x_\text{ac}\right)}
:::

with

$$
C_{L_\text{rec}}^{T} = C_{L_\alpha}^{T}\,\alpha_\text{stall}
\qquad\text{and}\qquad
C_{M_\text{rec}} = C_{m_0} - C_{L_\text{max}}\,\text{SM}
$$

Here $C_{L_\text{rec}}^{T}$ is the upward tail lift coefficient during recovery, and $C_{M_\text{rec}}$ is chosen to match the pitching moment of an aircraft with static margin SM at its {term}`maximum lift coefficient`. With that choice, $C_{m_0}$ cancels:

$$
\frac{S_t}{S} = \frac{C_{L_\text{max}}\,(\bar x_\text{cg} - \bar x_\text{ac} + \text{SM})}{C_{L_\text{rec}}^{T}\left(\dfrac{l_t}{\bar c} - \bar x_\text{cg} + \bar x_\text{ac}\right)}
$$

This shares the exact algebraic form of [](#eq-scissor-stability), replacing the slope ratio $C_{L_\alpha}^{W} / [C_{L_\alpha}^{T}(1 - d\varepsilon/d\alpha)]$ with $C_{L_\text{max}}/C_{L_\text{rec}}^{T}$ and widening the denominator bracket by SM. Whenever $C_{L_\text{max}}/C_{L_\text{rec}}^{T}$ is smaller than the lift-slope ratio, as in the example below, the stall-recovery curve lies everywhere beneath the stability curve and is not active; like stability, it slopes upward as the center of gravity moves aft.

Note that $C_{L_\text{rec}}^{T}$ is an idealized assumption placing the tail at the wing stall angle with zero downwash and assuming no tail stall.

### Takeoff rotation

At liftoff speed, the elevator must generate enough nose-up moment to rotate the aircraft about its main landing gear. While a detailed analysis sums all forces and moments directly about the main wheel contact point, a preliminary screen retains the aerodynamic terms of [](#eq-pitching-moment) and groups the remaining ground moments into a single allowance $C_{M_\text{rot}}$. The tail must generate a download to overcome wing camber moment, forward-CG wing lift moment, and $C_{M_\text{rot}}$:

:::{math}
:label: eq-scissor-rotation
\frac{S_t}{S} = \frac{C_{m_0} + C_{L_\text{rot}}\,(\bar x_\text{cg} - \bar x_\text{ac}) - C_{M_\text{rot}}}{C_{L_\text{rot}}^{T}\left(\dfrac{l_t}{\bar c} - \bar x_\text{cg} + \bar x_\text{ac}\right)}
:::

Three parameters enter this check:

- $C_{L_\text{rot}}$ is the aircraft lift coefficient at liftoff speed. Taking liftoff speed as 1.2 times {term}`stall speed` (as in Chapter 2) gives $C_{L_\text{max}}/1.2^{2}$, the peak lift coefficient reached during rotation (higher than the ground-roll value of 0.5 used in Chapter 2).
- $C_{L_\text{rot}}^{T}$ is the tail lift coefficient at full up-elevator deflection, negative because the tail pushes downward; typical preliminary values lie between $-0.5$ and $-0.8$.
- $C_{M_\text{rot}}$ is the additional nose-up moment coefficient needed to overcome aircraft weight acting ahead of the main wheels, thrust-line offset, and rolling friction. Depending on main-gear placement, preliminary design uses values between 0.1 and 0.2.

Unlike the stability curve, takeoff rotation slopes downward as the center of gravity moves aft: a more forward CG demands a larger tail. For a given tail size, this curve establishes the forward CG limit on the scissor plot.

### The scissor plot of the example

Using the SD7062 data from [page 5.1](wing-design.md) ($C_{m_0} = -0.08$, stall angle 15.8°), aircraft $C_{L_\text{max}} = 1.4$, $C_{L_\text{rot}}^{T} = -0.65$, and $C_{M_\text{rot}} = 0.10$:

$$
C_{L_\text{rot}} = \frac{1.4}{1.2^{2}} = 0.972
\qquad\qquad
C_{L_\text{rec}}^{T} = 3.88 \times 0.276 = 1.07
$$

where 0.276 rad is the stall angle. Because a thin symmetric tail airfoil cannot actually sustain $C_L^{T} = 1.07$ without stalling, a real tail requires slightly more area than this idealized recovery curve indicates.

Comparing the two ratios governing stall recovery versus stability:

$$
\frac{1.4}{1.07} = 1.31
\qquad\text{and}\qquad
\frac{4.78}{2.064} = 2.32
$$

Since 1.31 is smaller, the stall-recovery boundary stays below the stability boundary across the entire CG range.

Evaluating two representative points confirms the curves. For the aft loading (camera removed) at $\text{SM} = 0.10$, [](#eq-scissor-stability) yields

$$
\frac{S_t}{S} = \frac{4.78 \times (0.30 - 0.25 + 0.10)}{2.064 \times (2.46 - 0.30 + 0.25 - 0.10)} = 0.15
$$

For the forward loading (camera installed), [](#eq-scissor-rotation) yields

$$
\frac{S_t}{S} = \frac{-0.08 + 0.972 \times (0.27 - 0.25) - 0.10}{-0.65 \times (2.46 - 0.27 + 0.25)} = 0.10
$$

{numref}`tbl-scissor-needs` summarizes the required tail area ratios for both loading conditions.

:::{table} Tail area ratio that each limit needs for the two loadings of the invented survey aircraft. The chosen ratio is above all of them.
:label: tbl-scissor-needs

| Limit | Camera on board, $\bar x_\text{cg}$ = 0.27 | Camera removed, $\bar x_\text{cg}$ = 0.30 |
| --- | ---: | ---: |
| Stability, static margin 0.10 | 0.12 | 0.15 |
| Stall recovery | 0.06 | 0.08 |
| Takeoff rotation | 0.10 | 0.08 |
| Chosen tail area ratio | 0.22 | 0.22 |

:::

:::{figure} figures/p53-scissor.svg
:label: fig-scissor
:alt: Scissor plot of the tail area ratio, from 0 to 0.4, against the position of the center of gravity, from minus 0.1 to 0.65 of the mean aerodynamic chord. The takeoff rotation curve falls from 0.28 at the left to zero near 0.44, the stability curve for a static margin of 0.10 rises from zero at 0.15 and leaves the top of the plot at 0.51, the stall recovery curve rises more slowly below it and reaches the chosen ratio at 0.52, and the region above the three curves is shaded. A horizontal bar at the chosen tail area ratio of 0.22 runs from the rotation curve at 0.04 to the stability curve at 0.363, a dashed curve for a static margin of 0.20 crosses it at 0.263, and the two loadings are marked just above it, a square at 0.27 and a triangle at 0.30. The rotation and stability curves cross at the smallest tail, 0.11 at 0.26.
:width: 85%

Scissor plot for the sample survey aircraft. Any tail inside the shaded feasible region satisfies all three constraints; at the chosen ratio of 0.22, the allowable CG range spans the horizontal bar, with both flight loadings falling cleanly between the 0.20 and 0.10 static-margin boundaries.
:::

Reading {numref}`fig-scissor` along the horizontal bar at $S_t/S = 0.22$:

- **Forward limit:** takeoff rotation at $\bar x_\text{cg} = 0.04$. ([Page 5.4](trim.md) evaluates a second forward limit based on elevator travel at $C_{L_\text{max}}$, which sits farther aft at 0.09; both loadings still lie well behind it.)
- **Aft limit:** minimum static margin of 0.10 at $\bar x_\text{cg} = 0.363$.
- **Stall recovery:** restricts CG only aft of 0.52, behind the stability boundary, so it is non-binding.
- **Target static-margin band:** static margin stays between 0.10 and 0.20 for CG positions from 0.263 to 0.363, enclosing both loadings (0.27 and 0.30).

The rotation and stability boundaries intersect at $S_t/S = 0.11$ and $\bar x_\text{cg} = 0.26$, marking the theoretical minimum tail area. That point leaves zero allowable CG travel, which is impractical for any aircraft carrying variable payloads or facing millimeter-level CG uncertainty. Size the tail well above the intersection to guarantee margin across all loading states.

Because the scissor plot only maps constraint boundaries, you can also size the tail from another criterion, such as low-speed trim authority at forward CG ([page 5.4](trim.md)), and verify compliance on the scissor plot afterward.

## Area or arm

The scissor plot gives an area for one tail arm. The arm is also a choice, and several pairs of area and arm give the same neutral point. Writing $V_H = (S_t/S)(l_t/\bar c)$ in [](#eq-neutral-point) and solving for the area ratio gives

:::{math}
:label: eq-area-or-arm
\frac{S_t}{S} = \frac{C_{L_\alpha}^{W}\,\Delta\bar x}{C_{L_\alpha}^{T}\left(1 - \dfrac{d\varepsilon}{d\alpha}\right)\left(\dfrac{l_t}{\bar c} - \Delta\bar x\right)}
\qquad\text{with}\qquad \Delta\bar x = \bar x_n - \bar x_\text{ac}
:::

For the sample aircraft $\Delta\bar x$ is 0.213, small next to $l_t/\bar c$. The area is then nearly proportional to $1/l_t$, and the product $S_t\,l_t$ stays almost the same. {numref}`tbl-area-or-arm` compares three pairs.

:::{table} Three horizontal tails that give the sample aircraft the same neutral point, 0.463. The fuselage grows or shrinks with the arm.
:label: tbl-area-or-arm

| Tail arm $l_t$ (m) | $S_t/S$ | $V_H$ | Wetted area of the tail (m²) | Fuselage length (m) | Pitch damping, $C_{M_q}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.45 | 0.27 | 0.55 | 0.18 | 0.95 | −8.6 |
| 0.55, present design | 0.22 | 0.54 | 0.14 | 1.05 | −10.3 |
| 0.70 | 0.17 | 0.53 | 0.11 | 1.20 | −12.8 |

:::

The static margin is the same in the three rows. The choice depends on everything else:

- **Wetted area.** The tail with the longer arm is smaller, and so are its drag and its mass. The longer fuselage adds area: 0.15 m more length at the full diameter of 0.12 m adds 0.06 m² of surface, almost twice what the tail saves. A long arm reduces the wetted area on a slender tail boom and increases it on a wide fuselage.
- **Bending of the fuselage.** In steady flight the balance of moments fixes the load of the tail times its arm ([page 5.4](trim.md)), so a longer arm needs a smaller load. In a maneuver the load is proportional to $S_t$, and its moment at the wing to $S_t\,l_t$. In both cases the moment at the wing stays nearly the same. A longer boom carries it over a longer distance, and for a boom of the same section the tail deflects with $l_t^2$ under that moment.
- **Damping in pitch.** The tail arm counts twice. A rotation at the rate $q$ moves the tail at the speed $q\,l_t$, and the force that this creates acts at the arm $l_t$, so $C_{M_q} = -2\,V_H\,(l_t/\bar c)\,C_{L_\alpha}^{T}$ ([page 5.5](control-surfaces.md)). At the same static margin, the aircraft with the longer arm has more aerodynamic damping in pitch. How fast an oscillation dies also depends on the pitch inertia, which grows with a longer fuselage ([page 8.6](../chapter-8/mass-properties.md)).
- **Mass and storage.** The mass of the tail falls with its area while its arm grows, so its own moment about the center of gravity changes little. The extra length of the fuselage and of the servo cables is new mass far aft. The complete fuselage must also fit in the storage box, assembled or in pieces.

Do not hold only $V_H$ and expect everything else to follow. Put each pair in your analysis with its own areas, masses, and lengths before you compare.

:::{admonition} Your RFP
:class: rfp

The RFP payload consists of 520 g cubes, with at least 1 cube carried in flight. Assignment A5B applies the methods on this page.

- Where are the payload cubes located relative to the empty-aircraft center of gravity, and how far does the CG shift when they are removed?
- How much longitudinal adjustment does your battery bay allow, and how much CG travel does that provide?
- What flight loading conditions will your aircraft experience, and what is the static margin of each?
- Which target static-margin band has your team selected, and why?
- On your scissor plot, which constraints establish your forward and aft CG limits, and do all loading conditions fall safely inside them?
- Which combinations of tail area and tail arm give your aircraft the same static margin, and how long can the fuselage be before it no longer fits in the storage volume of the RFP?
:::

:::{important} Summary
- The horizontal tail generates the negative $C_{M_\alpha}$ required for pitch stability, though wing downwash reduces its effective angle of attack (by nearly half in the sample aircraft).
- The neutral point is determined by wing, tail, and tail-arm geometry; static margin is the nondimensional distance from the CG aft to the neutral point and must be rechecked across all loadings after any mass or layout change.
- On the scissor plot, takeoff rotation bounds the forward CG limit and minimum static margin bounds the aft limit; choose a tail area large enough to accommodate all loadings (and verify the low-speed elevator trim limit from [page 5.4](trim.md)).
- At the same static margin, a longer arm needs a smaller tail and gives more damping in pitch, at the cost of a longer fuselage.
:::

:::{exercise} For discussion
:label: ex-static-stability

1. A team slides its battery forward to increase static margin. Name two adverse consequences: identify which curve on the scissor plot captures the first, and explain why low-speed elevator deflection ([page 5.4](trim.md)) increases for the second.
2. Two horizontal tails share the same volume coefficient $V_H$, but one has twice the area and half the tail arm of the other. Using [](#eq-neutral-point) and inspecting the denominator, determine which configuration places the neutral point farther aft.
3. The example adopts a downwash factor $\kappa = 2$. Does the neutral point move forward or aft if $\kappa = 1$, and which assumption is safer for preliminary design?
4. An aircraft has a downward-sloping $C_M$ versus $C_L$ curve, but its zero-lift pitching moment is negative. What happens if the pilot releases the elevator in flight?
:::

## References

- Gudmundsson, S. (2014). *General Aviation Aircraft Design: Applied Methods and Procedures*. Butterworth-Heinemann. Chapter 11.
- Nelson, R. C. (1998). *Flight Stability and Automatic Control* (2nd ed.). McGraw-Hill. Chapter 2.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapters 4 and 16.

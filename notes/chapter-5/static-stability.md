---
title: "5.3 The tail and static stability"
short_title: 5.3 Static stability
---

A wing alone does not hold its angle of attack. After a gust it would keep pitching. This page adds the horizontal tail and sizes it. It shows what makes an aircraft return to its angle of attack, where the center of gravity has to be for that, and how large the tail has to be for every loading the aircraft flies with.

:::{note} What to take from this page
- An aircraft is statically stable in pitch when its pitching moment falls as its angle of attack rises. The horizontal tail provides this.
- The neutral point is the center-of-gravity position at which the stability is lost. The static margin is the distance from the center of gravity back to the neutral point, as a fraction of the mean aerodynamic chord.
- The center of gravity moves with the loading. The static margin is chosen as a band, and every loading is checked against it.
- The scissor plot gives the tail area that stability, stall recovery, and takeoff rotation need at each center-of-gravity position. The tail is chosen so that every loading lies inside the three limits.
:::

## What the horizontal tail does

The horizontal tail has three jobs.

- **Stability.** It returns the aircraft to its angle of attack after a disturbance. This page covers it.
- **Trim.** It balances the pitching moments, so the aircraft holds the lift coefficient of its speed ([page 5.4](trim.md)).
- **Control.** Its {term}`elevator` changes the angle of attack ([page 5.4](trim.md)).

[Page 4.2](../chapter-4/configuration-options.md) compared the tail arrangements. This page takes a horizontal tail at the end of the fuselage, behind the wing. The team chooses five things ({numref}`tbl-tail-parameters`).

:::{table} What the team chooses for the horizontal tail. The last column holds the values of the invented survey aircraft of these notes.
:label: tbl-tail-parameters

| Parameter | Symbol | What it sets | Example |
| --- | --- | --- | --- |
| Area | $S_t$ | With the arm, the size of the moment the tail can produce | 0.22 of the wing area |
| Tail arm | $l_t$ | The distance from the aerodynamic center of the wing to that of the tail | 0.55 m |
| {term}`Aspect ratio` | $\text{AR}_t$ | The span of the tail and the lift it gains per degree | 4 |
| Airfoil | | The lift per degree and the stall of the tail | Symmetric, 9% thick |
| Incidence | $i_t$ | The angle of the tail chord to the reference line of the fuselage, which shifts the elevator angle of every speed ([page 5.4](trim.md)) | 0° |

:::

Two starting points help. The tail has to lift both up and down, so a symmetric airfoil is the usual choice. Raymer (2018), Chapter 4, gives aspect ratios of 3 to 5 for horizontal tails. An aspect ratio lower than that of the wing makes the tail stall at a higher angle, so the tail still works when the wing has stalled.

The wing area of the example is 0.314 m² ([page 5.1](wing-design.md)). The tail of the example is rectangular. Its span $b_t$ and its chord $\bar c_t$ follow from the area ratio and the aspect ratio:

$$
S_t = 0.22 \times 0.314 = 0.0691\ \text{m}^2
$$

$$
b_t = \sqrt{4 \times 0.0691} = 0.526\ \text{m} \qquad \bar c_t = \frac{0.0691}{0.526} = 0.131\ \text{m}
$$

The area ratio of 0.22 is a choice. The rest of this page checks it.

## How each part changes the pitching moment

The pitching moment is taken about the center of gravity, and nose up is positive.

:::{prf:definition} Static stability in pitch
:label: def-static-stability

An aircraft is {term}`statically stable <Static stability>` in pitch when a rise in its angle of attack changes the pitching moment about its center of gravity in the nose-down direction. The slope of the pitching moment coefficient with the angle of attack, $C_{M_\alpha}$, is then negative. We call this slope the pitch stiffness.
:::

Each part of the aircraft adds to this slope.

- **The wing.** Its lift acts at its {term}`aerodynamic center`, near the quarter chord. On most aircraft the center of gravity is behind that point. More angle of attack then gives more lift ahead of the center of gravity and a larger nose-up moment. The wing works against stability.
- **The fuselage and a propeller on the nose.** Both add a nose-up moment that grows with the angle of attack. They also work against stability.
- **The tail.** It sits far behind the center of gravity. More angle of attack gives more lift on the tail and a nose-down moment. The tail works for stability.

The aircraft is stable when the tail outweighs the rest. {numref}`fig-moment-contributions` shows the wing and the tail of the example.

:::{figure} figures/p53-moment-contributions.svg
:label: fig-moment-contributions
:alt: Plot of the pitching moment coefficient about the center of gravity against the angle of attack, from minus 4 to 14 degrees, with three straight lines. The wing line is negative and rises slowly, from minus 0.08 to minus 0.05. The tail line falls steeply, from 0.14 to minus 0.20. The dashed line for wing and tail together falls from 0.06 to minus 0.25 and crosses zero at a square marked trim, at an angle of attack of minus 0.4 degrees.
:width: 80%

Computed for the invented survey aircraft with the camera on board and the elevator neutral: the moment of the wing rises with the angle of attack, the moment of the tail falls more than ten times as fast, and their sum falls. The aircraft trims where the sum is zero. The sum is drawn dashed, with a square, as the loading with the camera on board is in the figures that follow.
:::

We read three things from the figure.

- The wing line rises, but slowly. With the camera on board, the center of gravity is only 0.02 of the chord behind the aerodynamic center of the wing.
- The wing line is below zero. A cambered airfoil has a nose-down moment at every angle.
- The tail line is above zero at low angles. There the tail pushes down and holds the nose up against the camber of the wing.

## Moments about the center of gravity

To find where the aircraft is stable we need its pitching moment about the center of gravity. {numref}`fig-moment-arms` shows the forces and the distances. The wing lift $L^{W}$ and the wing moment $M_\text{ac}^{W}$ act at the aerodynamic center of the wing. The tail lift $L^{T}$ acts at the aerodynamic center of the tail, a distance $l_t$ behind that of the wing.

:::{figure} figures/p53-moment-arms.svg
:label: fig-moment-arms
:alt: Side view of a small high-wing aircraft, nose to the left. A tall upward force arrow, the wing lift, starts at the aerodynamic center of the wing, with a curved arrow in the nose-up direction next to it, the wing moment, and an upward force arrow less than half as tall, the tail lift, starts at the aerodynamic center of the tail. The center of gravity is marked in the fuselage, a short distance behind the wing lift. Below the aircraft, a short dimension line shows the arm of the wing lift, from the aerodynamic center of the wing to the center of gravity, and a long one shows the tail arm, from the aerodynamic center of the wing to that of the tail.
:width: 80%

Schematic, not to scale: the arm of the wing lift is drawn many times longer than on the example aircraft, so that it can be seen. The wing lift acts ahead of the center of gravity and the tail lift far behind it, so a small tail force balances a large wing force. Each force and the moment are drawn in their positive direction. In most of the flight the tail lift is negative, a download.
:::

Add the moments about the center of gravity, nose up positive:

:::{math}
:label: eq-moment-sum
M_\text{cg} = M_\text{ac}^{W} + L^{W}\,(x_\text{cg} - x_\text{ac}) - L^{T}\,\left[\,l_t - (x_\text{cg} - x_\text{ac})\,\right]
:::

This sum makes three simplifications. The tail section is symmetric, so the tail has no moment of its own. The air reaches the tail with the dynamic pressure of the free stream. The fuselage and the propeller are left out.

The notation is that of [page 5.1](wing-design.md). A superscript $W$ or $T$ marks the wing or the horizontal tail, on its own area, and a coefficient with no superscript belongs to the whole aircraft.

Divide [](#eq-moment-sum) by $q\,S\,\bar c$, with the dynamic pressure $q$, the wing area $S$, and the {term}`mean aerodynamic chord` $\bar c$ of [page 5.1](wing-design.md):

:::{math}
:label: eq-pitching-moment
C_M = C_{m_0} + C_L\,(\bar x_\text{cg} - \bar x_\text{ac}) - V_H\,C_L^{T}
\qquad\text{with}\qquad
C_L = C_L^{W} + \frac{S_t}{S}\,C_L^{T}
:::

Here $C_{m_0}$ is the section pitching moment coefficient, about the aerodynamic center, from the airfoil data. The positions $\bar x_\text{cg}$ and $\bar x_\text{ac}$ are fractions of the mean aerodynamic chord, measured from its leading edge. The last term holds the size of the tail.

:::{prf:definition} Tail volume coefficient
:label: def-tail-volume

The {term}`tail volume coefficient` of the horizontal tail is the tail area times the {term}`tail arm`, divided by the wing area times the mean aerodynamic chord:

$$
V_H = \frac{S_t\,l_t}{S\,\bar c}
$$
:::

A small tail on a long arm and a large tail on a short arm give the same $V_H$ and the same moment. For the example, with $\bar c$ = 0.224 m:

$$
\frac{l_t}{\bar c} = \frac{0.55}{0.224} = 2.46 \qquad V_H = 0.22 \times 2.46 = 0.541
$$

## Lift-curve slopes and downwash

Stability depends on how fast the two lifts grow with the angle of attack. The slopes come from the two relations of [page 5.1](wing-design.md#lift-curve-slope), per radian.

The wing of the example has a section slope of 6.29, an aspect ratio of 6.5, and an Oswald efficiency of 0.973 ([page 5.2](drag-buildup.md)). The lifting-line relation gives

$$
C_{L_\alpha}^{W} = \frac{6.29}{1 + 6.29/(\pi \times 0.973 \times 6.5)} = 4.78
$$

The tail has a low aspect ratio, so we use Helmbold's relation. For a thin symmetric section we take the slope $2\pi$ per radian. The ratio $\pi\,\text{AR}_t/C_{l_\alpha}$ is then $4/2 = 2$, and

$$
C_{L_\alpha}^{T} = \frac{\pi \times 4}{1 + \sqrt{1 + 2^{2}}} = 3.88
$$

### The downwash factor

The tail does not meet the same airflow as the wing. A wing that lifts turns the air behind it downward ({numref}`fig-downwash`). The angle of this turn is the {term}`downwash` angle $\varepsilon$. The tail meets the air at the angle $\alpha - \varepsilon + i_t$.

:::{figure} figures/p53-downwash.svg
:label: fig-downwash
:alt: Side view of a wing section and, behind and below it, a smaller tail section, both tilted nose up by the same angle. A level open arrow at the left is the free stream, and its line passes under the wing, bends downward behind it, and ends in a second open arrow that reaches the leading edge of the tail from slightly above. At the wing, the angle between the free stream direction and the chord line is the angle of attack alpha. Behind the tail, three lines show the free stream direction, the direction of the flow at the tail, and the chord line: the angle between the first two is the downwash angle epsilon, and the angle between the last two, the tail angle alpha minus epsilon, is smaller than alpha.
:width: 95%

Schematic, with the angles drawn larger than in flight. The open arrows are the air. The wing turns the flow down by the downwash angle, so the tail meets the flow at a smaller angle than the wing does. The two chords are drawn parallel, which is a tail with no incidence. The three lines behind the tail repeat the direction of the free stream, the direction of the flow at the tail, and the chord line.
:::

Lifting-line theory gives the downwash of a wing with an elliptical lift distribution: $C_L^{W}/(\pi\,\text{AR})$ at the wing itself, and twice that far behind it. A tail lies between the two. We write

:::{math}
:label: eq-downwash
\varepsilon = \frac{\kappa\,C_L^{W}}{\pi\,\text{AR}}
\qquad\text{so that}\qquad
\frac{d\varepsilon}{d\alpha} = \frac{\kappa\,C_{L_\alpha}^{W}}{\pi\,\text{AR}}
\qquad\text{with}\qquad 1 \le \kappa \le 2
:::

The examples of this chapter use the downwash factor $\kappa = 2$. It gives the larger downwash and the smaller stability, so the estimate is on the safe side.

$$
\frac{d\varepsilon}{d\alpha} = \frac{2 \times 4.78}{\pi \times 6.5} = 0.468
$$

We call $d\varepsilon/d\alpha$ the downwash slope. Close to half of every degree of angle of attack does not reach the tail. Measured against the angle of attack of the aircraft, the tail gains lift with the slope

$$
C_{L_\alpha}^{T}\left(1 - \frac{d\varepsilon}{d\alpha}\right) = 3.88 \times (1 - 0.468) = 2.064
$$

and $1 - 0.468 = 0.532$ is the share of the angle that the tail keeps.

## The neutral point

Take the slope of [](#eq-pitching-moment) with the angle of attack. The lift of the aircraft grows with

$$
C_{L_\alpha} = C_{L_\alpha}^{W} + \frac{S_t}{S}\,C_{L_\alpha}^{T}\left(1 - \frac{d\varepsilon}{d\alpha}\right) = 4.78 + 0.22 \times 2.064 = 5.234
$$

and the pitching moment with

:::{math}
:label: eq-cm-alpha
C_{M_\alpha} = C_{L_\alpha}\,(\bar x_\text{cg} - \bar x_\text{ac}) - C_{L_\alpha}^{T}\left(1 - \frac{d\varepsilon}{d\alpha}\right) V_H
:::

The first term is positive when the center of gravity is behind the aerodynamic center of the wing. It grows as the center of gravity moves aft. The second term is the tail. It is always negative, and for the example it is

$$
C_{L_\alpha}^{T}\left(1 - \frac{d\varepsilon}{d\alpha}\right) V_H = 2.064 \times 0.541 = 1.117
$$

The survey aircraft flies with two loadings. With the camera on board, the center of gravity is at 0.27 of the mean aerodynamic chord. With the camera removed, it is at 0.30. These two positions are invented for the example.

$$
\text{camera on board:}\qquad C_{M_\alpha} = 5.234 \times (0.27 - 0.25) - 1.117 = -1.012
$$

$$
\text{camera removed:}\qquad C_{M_\alpha} = 5.234 \times (0.30 - 0.25) - 1.117 = -0.855
$$

Both slopes are negative, so the aircraft is stable with both loadings. It is less stable with the camera removed, because the center of gravity is farther aft.

Move the center of gravity far enough aft and the slope reaches zero.

:::{prf:definition} Neutral point
:label: def-neutral-point

The {term}`neutral point` is the position of the center of gravity at which the pitching moment no longer changes with the angle of attack, $C_{M_\alpha} = 0$. With the center of gravity ahead of the neutral point the aircraft is stable. With the center of gravity behind it the aircraft is unstable.
:::

Set [](#eq-cm-alpha) to zero and solve for the position:

:::{math}
:label: eq-neutral-point
\bar x_n = \bar x_\text{ac} + \frac{C_{L_\alpha}^{T}\left(1 - \dfrac{d\varepsilon}{d\alpha}\right) V_H}{C_{L_\alpha}^{W} + \dfrac{S_t}{S}\,C_{L_\alpha}^{T}\left(1 - \dfrac{d\varepsilon}{d\alpha}\right)}
:::

For the example

$$
\bar x_n = 0.25 + \frac{1.117}{5.234} = 0.463
$$

The wing alone has its neutral point at its aerodynamic center, at 0.25. The tail moves it aft by $1.117/5.234 = 0.213$ of the chord. On this wing it is $0.463 \times 224 = 104$ mm behind the leading edge of the mean aerodynamic chord ({numref}`fig-neutral-point`).

The neutral point depends on the wing, the tail, and the tail arm. It does not depend on where the center of gravity is.

:::{figure} figures/p53-neutral-point.svg
:label: fig-neutral-point
:alt: A wing section drawn along the mean aerodynamic chord, with a scale in fractions of that chord from 0 at the leading edge to 1 at the trailing edge. Four points are marked on the chord line: the aerodynamic center of the wing at 0.25, an open circle, the center of gravity with the camera on board at 0.27, a square, the center of gravity with the camera removed at 0.30, a triangle, and the neutral point at 0.463, a diamond. Two dimension lines below the section run from each center of gravity back to the neutral point: a static margin of 0.193 with the camera on board and of 0.163 with the camera removed.
:width: 85%

Computed for the invented survey aircraft, to scale along the mean aerodynamic chord, with a tick at every tenth of it: both centers of gravity lie just behind the aerodynamic center of the wing and well ahead of the neutral point. The distance from each one back to the neutral point is its static margin. The outline is a generic section 14% thick.
:::

## The static margin

:::{prf:definition} Static margin
:label: def-static-margin

The {term}`static margin` is the distance from the center of gravity back to the neutral point, as a fraction of the mean aerodynamic chord:

$$
\text{SM} = \bar x_n - \bar x_\text{cg}
$$

A positive static margin means a stable aircraft.
:::

For the two loadings of the example:

$$
\text{camera on board:}\qquad \text{SM} = 0.463 - 0.27 = 0.193
$$

$$
\text{camera removed:}\qquad \text{SM} = 0.463 - 0.30 = 0.163
$$

These are small distances on a small aircraft: $0.193 \times 224 = 43$ mm and $0.163 \times 224 = 37$ mm. Removing the camera moves the center of gravity by 0.03 of the chord, which is $0.03 \times 224 = 6.7$ mm.

The static margin is also the pitch stiffness divided by the {term}`lift-curve slope`, with the sign changed. Combine [](#eq-cm-alpha) and [](#eq-neutral-point):

:::{math}
:label: eq-static-margin
\text{SM} = -\frac{C_{M_\alpha}}{C_{L_\alpha}} = -\frac{dC_M}{dC_L}
:::

The two forms agree: $1.012/5.234 = 0.193$ and $0.855/5.234 = 0.163$.

### How much margin

The static margin is a design choice. {numref}`tbl-margin-effects` shows what it trades.

:::{table} What a low and a high static margin do to the aircraft.
:label: tbl-margin-effects

| What changes | Low static margin | High static margin |
| --- | --- | --- |
| After a gust | Returns slowly, or not at all below zero | Returns quickly |
| For the pilot | Sensitive in pitch, hard to fly by hand | Steady, but slow to respond |
| Elevator | Small deflections | Large deflections to trim at low speed and to raise the nose at takeoff |
| Drag | Small tail load | Larger tail download, so more trim drag ([page 5.4](trim.md)) |

:::

In this course we start with a static margin between 0.10 and 0.20 for a small aircraft flown by a pilot on the ground.

Choose a band, for two reasons. The center of gravity moves between loadings: with and without payload, and with each battery position. The neutral point is also an estimate. The fuselage and the propeller were left out, and both move it forward. The downwash factor was assumed.

The example adopts the band from 0.10 to 0.20. The center of gravity then has to stay between

$$
0.463 - 0.20 = 0.263 \qquad\text{and}\qquad 0.463 - 0.10 = 0.363
$$

Both loadings are inside. The band is 0.10 of the chord long, which is $0.10 \times 224 = 22$ mm on this wing.

:::{warning} A static margin belongs to one center of gravity
Every change of a mass or of its position moves the center of gravity, and $C_{M_\alpha}$ and the static margin move with it. Compute them again after each change, for every loading. A static margin copied from an earlier version of the design is wrong.
:::

## Stability and trim on one line

Plot the pitching moment against the lift coefficient with the elevator held neutral. By [](#eq-static-margin) the result is a straight line with the slope $-\text{SM}$:

$$
C_M = C_M\big|_{C_L = 0} - \text{SM}\;C_L
$$

{numref}`fig-cm-lines` shows the line for each loading of the example. We read two things from it.

**The slope gives the stability.** A line that falls belongs to a stable aircraft, and a steeper line to a more stable one. With the center of gravity at the neutral point the line is level.

**The intercept gives the trim.** The aircraft trims where the line crosses zero. For that crossing to lie at a positive lift coefficient, the moment at zero lift has to be positive, nose up.

Only one combination gives an aircraft that flies steadily with positive lift: a negative slope and a positive moment at zero lift.

:::{figure} figures/p53-cm-lines.svg
:label: fig-cm-lines
:alt: Plot of the pitching moment coefficient, from minus 0.25 to 0.1, against the lift coefficient, on an axis from 0 to 1.6. Two straight lines start at the same point, labeled 0.051 at zero lift, and fall as far as a lift coefficient of 1.4. The dashed line for the camera on board has a slope of minus 0.193 and crosses zero at a square, at a lift coefficient of 0.264, and the dotted line for the camera removed has a slope of minus 0.163 and crosses zero at a triangle, at 0.313. A level thin dashed line at 0.051 shows the case of the center of gravity at the neutral point.
:width: 80%

Computed for the invented survey aircraft with the elevator neutral: the two loadings start from the same moment at zero lift, and the loading with the larger static margin has the steeper line. Each line crosses zero at the lift coefficient where that loading trims.
:::

In the example the moment at zero lift is 0.051 for both loadings. At zero lift the forces on the aircraft form a pure moment, and a pure moment is the same about every point. The two lines cross zero at

$$
\text{camera on board:}\quad C_L = \frac{0.051}{0.193} = 0.264
\qquad\qquad
\text{camera removed:}\quad C_L = \frac{0.051}{0.163} = 0.313
$$

These are the lift coefficients at which the aircraft flies with the elevator neutral. At any other speed the elevator shifts the line up or down. [Page 5.4](trim.md) computes the moment at zero lift from the airfoil and the incidences, and the elevator angle for every speed.

## The scissor plot

The static margin fixes the aft side of the center-of-gravity range. Two more requirements limit the tail. The {term}`scissor plot` puts the three on one diagram: the tail area ratio $S_t/S$ that each one needs, against the position of the center of gravity. The name comes from the two curves that cross like the blades of scissors.

### Stability

Put $\bar x_n = \bar x_\text{cg} + \text{SM}$ and $V_H = (S_t/S)(l_t/\bar c)$ into [](#eq-neutral-point) and solve for the area ratio:

:::{math}
:label: eq-scissor-stability
\frac{S_t}{S} = \frac{C_{L_\alpha}^{W}\,(\bar x_\text{cg} - \bar x_\text{ac} + \text{SM})}{C_{L_\alpha}^{T}\left(1 - \dfrac{d\varepsilon}{d\alpha}\right)\left(\dfrac{l_t}{\bar c} - \bar x_\text{cg} + \bar x_\text{ac} - \text{SM}\right)}
:::

This is the tail that gives the static margin SM with the center of gravity at $\bar x_\text{cg}$. The farther aft the center of gravity, the larger the tail. For a given tail the curve is the aft limit of the center of gravity. We draw it for the lowest margin of the band.

### Stall recovery

At the stall the nose has to come down without help from the pilot. At the maximum lift coefficient the tail has to supply a nose-down moment:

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

Here $C_{L_\text{rec}}^{T}$ is the lift coefficient of the tail in the recovery. It is positive, because the tail lifts. $C_{M_\text{rec}}$ is the nose-down moment the recovery needs. We take the moment that an aircraft with the static margin SM has at its {term}`maximum lift coefficient`. With that choice the section moment $C_{m_0}$ cancels:

$$
\frac{S_t}{S} = \frac{C_{L_\text{max}}\,(\bar x_\text{cg} - \bar x_\text{ac} + \text{SM})}{C_{L_\text{rec}}^{T}\left(\dfrac{l_t}{\bar c} - \bar x_\text{cg} + \bar x_\text{ac}\right)}
$$

This has the form of [](#eq-scissor-stability). The ratio $C_{L_\text{max}}/C_{L_\text{rec}}^{T}$ stands in place of the ratio of the two lift-curve slopes, $C_{L_\alpha}^{W}$ over $C_{L_\alpha}^{T}(1 - d\varepsilon/d\alpha)$, and the bracket of the denominator is larger by SM. When the first ratio is the smaller of the two, as in the example below, the curve lies below the stability curve at every center of gravity. It then does not size the tail, and we draw it as a check. Like the stability curve, it rises as the center of gravity moves aft.

The value of $C_{L_\text{rec}}^{T}$ is an assumption. It puts the tail at the stall angle of the wing section, with no downwash and with no stall of the tail itself.

### Takeoff rotation

At the liftoff speed the elevator has to raise the nose, and the aircraft rotates about its main wheels. A complete check takes the moments about the wheels. This page uses a first screen. It keeps the terms of [](#eq-pitching-moment) and puts every other moment into one number, $C_{M_\text{rot}}$. The tail pushes down, against the nose-down moment of the wing camber and against the lift of the wing when the center of gravity is ahead of it:

:::{math}
:label: eq-scissor-rotation
\frac{S_t}{S} = \frac{C_{m_0} + C_{L_\text{rot}}\,(\bar x_\text{cg} - \bar x_\text{ac}) - C_{M_\text{rot}}}{C_{L_\text{rot}}^{T}\left(\dfrac{l_t}{\bar c} - \bar x_\text{cg} + \bar x_\text{ac}\right)}
:::

Three numbers enter.

- $C_{L_\text{rot}}$ is the lift coefficient of the aircraft at the liftoff speed. With a liftoff speed of 1.2 times the {term}`stall speed`, as in Chapter 2, it is $C_{L_\text{max}}/1.2^{2}$. This is the largest lift coefficient the wing reaches during the rotation. On the ground roll it is lower, 0.5 in Chapter 2.
- $C_{L_\text{rot}}^{T}$ is the lift coefficient of the tail with the elevator fully up. It is negative, because the tail pushes down. In this course we use values between $-0.5$ and $-0.8$.
- $C_{M_\text{rot}}$ is the nose-up moment that the rotation needs on top of the terms written out. It stands for the weight, which acts ahead of the main wheels, for a thrust line above or below the wheels, and for the friction of the wheels. It depends on where the main wheels are. In this course we use values from 0.1 to 0.2.

This curve falls as the center of gravity moves aft. A forward center of gravity needs a larger tail. For a given tail the curve is the forward limit of the center of gravity on this plot.

### The scissor plot of the example

The example uses the airfoil data of [page 5.1](wing-design.md), $C_{m_0} = -0.08$ and a stall angle of 15.8°, with a maximum lift coefficient of 1.4 of the aircraft. For the rotation it takes a tail lift coefficient $C_{L_\text{rot}}^{T}$ of $-0.65$ and a moment $C_{M_\text{rot}}$ of 0.10. Then

$$
C_{L_\text{rot}} = \frac{1.4}{1.2^{2}} = 0.972
\qquad\qquad
C_{L_\text{rec}}^{T} = 3.88 \times 0.276 = 1.07
$$

where 0.276 is the stall angle in radians. A tail lift coefficient of 1.07 is more than a thin symmetric section reaches before it stalls, so a real tail needs more area than this curve gives.

The two ratios that set the stall recovery curve against the stability curve are

$$
\frac{1.4}{1.07} = 1.31
\qquad\text{and}\qquad
\frac{4.78}{2.064} = 2.32
$$

The first is the smaller, so the stall recovery curve is the lower one.

We check two points of the curves. With the camera removed and a static margin of 0.10, [](#eq-scissor-stability) gives

$$
\frac{S_t}{S} = \frac{4.78 \times (0.30 - 0.25 + 0.10)}{2.064 \times (2.46 - 0.30 + 0.25 - 0.10)} = 0.15
$$

With the camera on board, [](#eq-scissor-rotation) gives

$$
\frac{S_t}{S} = \frac{-0.08 + 0.972 \times (0.27 - 0.25) - 0.10}{-0.65 \times (2.46 - 0.27 + 0.25)} = 0.10
$$

{numref}`tbl-scissor-needs` lists what each limit needs with each loading.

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

Computed for the invented survey aircraft: a tail in the shaded region meets the three limits. The chosen tail allows the center of gravity to lie anywhere on the bar. Both loadings, marked just above the bar, are on it between the dashed curve and the stability curve.
:::

Read {numref}`fig-scissor` along the bar at the chosen ratio of 0.22.

- **Forward limit.** Takeoff rotation, at $\bar x_\text{cg}$ = 0.04. This is the forward limit on this plot. [Page 5.4](trim.md) checks a second one, the elevator travel at the maximum lift coefficient. For the example that limit is farther aft, at 0.09, and both loadings are behind it.
- **Aft limit.** Stability with the lowest margin of the band, at 0.363.
- **Stall recovery.** It would limit the center of gravity at 0.52, behind the stability limit, as the two ratios showed. It does not decide this design.
- **The band.** The static margin is between 0.10 and 0.20 with the center of gravity from 0.263 to 0.363. Both loadings, at 0.27 and 0.30, are in that range.

The two curves cross at a tail area ratio of 0.11, with the center of gravity at 0.26. That is the smallest tail that meets the three limits. It allows one position of the center of gravity and no other. An aircraft with two loadings, or with a center of gravity that is known to a few millimeters only, cannot use it. The tail has to be larger than the crossing, by enough to give every loading a place on the bar.

The scissor plot gives limits only. A team can size the tail from another requirement, such as the elevator travel at the forward center of gravity ([page 5.4](trim.md)), and then check the result on this plot.

:::{admonition} Your RFP
:class: rfp

The payload of the RFP is made of cubes of 520 g each, and the aircraft carries at least 1. Assignment A5B uses the methods of this page.

- Where are the cubes, measured from the center of gravity of the empty aircraft? How far does the center of gravity move when they are taken out?
- How far can your battery slide in your fuselage, and how far does that move the center of gravity?
- Which loadings does your aircraft fly with? What is the static margin of each one?
- Which band of static margin does your team adopt, and why?
- On your scissor plot, which requirement sets the forward limit and which sets the aft limit? Is every loading between them?
:::

:::{important} Summary
- The tail makes the pitching moment fall as the angle of attack rises. The downwash of the wing takes away part of the angle of attack at the tail, about half of it in the example.
- The neutral point follows from the wing, the tail, and the tail arm. The static margin is the distance from the center of gravity back to it. Adopt a band for it and check every loading, again after each change of a mass or of its position.
- On the scissor plot, takeoff rotation limits the forward center of gravity and stability limits the aft one. Choose a tail that leaves a range between them for every loading. The elevator travel of [page 5.4](trim.md) can set a forward limit farther aft.
:::

:::{exercise} For discussion
:label: ex-static-stability

1. A team moves its battery forward to raise the static margin. Name two things that get worse. One shows on a curve of the scissor plot: which curve? The other is the elevator travel at low speed, which [page 5.4](trim.md) checks: why does it grow?
2. Two tails have the same tail volume coefficient. One has twice the area of the other and half the arm. Which neutral point is farther aft? Use [](#eq-neutral-point), and look at the denominator.
3. The example takes the downwash factor as 2. Does the neutral point move forward or aft if the factor is 1? Which assumption would you design with, and why?
4. The line of pitching moment against lift coefficient of an aircraft falls, and its moment at zero lift is negative. What happens when the pilot lets go of the elevator?
:::

## References

- Gudmundsson, S. (2014). *General Aviation Aircraft Design: Applied Methods and Procedures*. Butterworth-Heinemann. Chapter 11.
- Nelson, R. C. (1998). *Flight Stability and Automatic Control* (2nd ed.). McGraw-Hill. Chapter 2.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapters 4 and 16.

---
title: "8.6 Mass properties: center of gravity and moments of inertia"
short_title: 8.6 Mass properties
---

Every page of this chapter has used a weight and a {term}`center of gravity`. [Chapter 3](../chapter-3/takeoff-weight.md) estimated the takeoff weight from mass fractions before any part existed. [Chapter 5](../chapter-5/static-stability.md) sized the tail for an assumed center of gravity. With the structure now sized on pages 8.2 to 8.4, the propulsion chosen in Chapter 6, and the avionics placed in Chapter 7, every item on board has a mass and a position. This page adds them up. It checks three things: whether the mass agrees with Chapter 3, whether the center of gravity keeps the {term}`static margin` inside the band Chapter 5 designed for, and what {term}`moments of inertia <Moment of inertia>` the dynamic models of Chapter 10 need.

:::{note} Key takeaways
- The weight build-up lists every item with its mass, the position of its own center of gravity, and the source of the number; the center of gravity is the mass-weighted mean of the positions, checked in fractions of the mean aerodynamic chord against the static margin band for every loading.
- An item moves the center of gravity in proportion to its mass error and its distance from the center of gravity, so a far, uncertain item is the one to weigh first.
- Moments of inertia need each item's own inertia as well as its point mass; for the wing, its own inertia is most of the roll inertia.
- The equations of motion use body axes, with the origin at the center of gravity, $x$ forward, and $z$ down; only the products of inertia $I_{xy}$ and $I_{yz}$ change sign from the layout axes.
:::

## The weight build-up

:::{prf:definition} Center of gravity
:label: def-center-of-gravity

The **center of gravity** of an aircraft is the point through which its weight acts. For a list of items of mass $m_i$ whose own centers of gravity are at $(x_i, y_i, z_i)$, it is the mass-weighted mean of their positions.
:::

The weight build-up is the list from which the mass properties are computed (Raymer, 2018). It has one row per item, with its mass, the position of its own center of gravity in the {term}`reference datum` of [Chapter 7](../chapter-7/avionics-and-placement.md) ($x$ aft from the fuselage nose, $y$ toward the right wing, $z$ up from the fuselage centerline), and the source of the mass. There are three kinds of source.

- **Datasheet.** A part bought with a published mass: the motor of Chapter 6 and the avionics of Chapter 7.
- **Sized.** A part whose mass is computed from its size: the wing {term}`spar`, the {term}`keel`, and the landing gear, whose sections were chosen on pages 8.2 to 8.4; the battery, whose mass Chapter 6 found from its energy and an assumed specific energy; and the wiring, whose lengths and gauges Chapter 7 scheduled.
- **Estimate.** A part not designed in detail yet, such as the foam wing panels, the fuselage shell, and the tails. Its mass is a judgment until the part is built and weighed.

The camera and its mount, 0.70 kg, are the payload of [page 3.3](../chapter-3/takeoff-weight.md). The 25 g camera tray of the list is not part of that mount: it is fuselage structure, the floor the mount bolts to, so it stays on board when the camera is removed. {numref}`tbl-mp-items` is the build-up of the example aircraft, 31 items, with the camera on board.

:::{table} Weight build-up of the example aircraft with the camera on board. Positions are those of each item's own center of gravity in the reference datum of Chapter 7.
:label: tbl-mp-items

| Item | Group | Mass, g | Position $x$, m | Position $y$, m | Position $z$, m | Source |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Wing panels | structure | 760.0 | 0.334 | 0.000 | 0.074 | estimate |
| Wing spar | structure | 64.7 | 0.300 | 0.000 | 0.060 | page 8.2 |
| Wing mount | structure | 25.0 | 0.300 | 0.000 | 0.036 | estimate |
| Horizontal tail | structure | 50.0 | 0.870 | 0.000 | 0.000 | estimate |
| Vertical tail | structure | 40.0 | 0.879 | 0.000 | 0.207 | estimate |
| Fuselage, front | structure | 430.0 | 0.250 | 0.000 | 0.000 | estimate |
| Fuselage, tailcone | structure | 160.0 | 0.775 | 0.000 | 0.000 | estimate |
| Keel | structure | 143.9 | 0.506 | 0.000 | −0.052 | page 8.4 |
| Firewall and motor mount | structure | 45.0 | 0.062 | 0.000 | 0.000 | estimate |
| Battery tray and strap | structure | 25.0 | 0.154 | 0.000 | −0.005 | estimate |
| Hatch | structure | 40.0 | 0.250 | 0.000 | 0.058 | estimate |
| Camera tray | structure | 25.0 | 0.277 | 0.000 | −0.044 | estimate |
| Hardware and glue | structure | 100.0 | 0.300 | 0.000 | 0.000 | estimate |
| Nose gear | landing gear | 59.7 | 0.050 | 0.000 | −0.125 | page 8.3 |
| Main gear | landing gear | 121.1 | 0.400 | 0.000 | −0.110 | page 8.3 |
| Motor | propulsion | 170.0 | 0.035 | 0.000 | 0.000 | Chapter 6 |
| Propeller | propulsion | 30.0 | −0.010 | 0.000 | 0.000 | estimate |
| Battery | battery | 326.0 | 0.154 | 0.000 | 0.015 | Chapter 6 |
| Camera | payload | 700.0 | 0.277 | 0.000 | −0.015 | page 3.3 |
| Speed controller | avionics | 48.0 | 0.092 | 0.000 | −0.034 | Chapter 7 |
| Power module | avionics | 20.0 | 0.150 | 0.000 | −0.030 | Chapter 7 |
| Flight controller | avionics | 34.6 | 0.400 | 0.000 | 0.000 | Chapter 7 |
| Receiver | avionics | 6.0 | 0.470 | 0.000 | −0.020 | Chapter 7 |
| GPS unit | avionics | 32.0 | 0.545 | 0.000 | 0.067 | Chapter 7 |
| Airspeed sensor | avionics | 2.6 | 0.330 | 0.350 | 0.067 | Chapter 7 |
| Pitot probe | avionics | 9.0 | 0.215 | 0.350 | 0.067 | Chapter 7 |
| Right aileron servo | avionics | 14.0 | 0.350 | 0.536 | 0.074 | Chapter 7 |
| Left aileron servo | avionics | 14.0 | 0.350 | −0.536 | 0.074 | Chapter 7 |
| Elevator servo | avionics | 14.0 | 0.715 | 0.022 | 0.000 | Chapter 7 |
| Rudder servo | avionics | 22.0 | 0.760 | −0.024 | 0.000 | Chapter 7 |
| Wiring | avionics | 59.7 | 0.230 | 0.000 | 0.000 | Chapter 7 |

:::

The mass and the center of gravity follow from the list:

:::{math}
:label: eq-mp-cg
M = \sum_i m_i, \qquad x_\text{cg} = \frac{\sum_i m_i\, x_i}{M}, \qquad y_\text{cg} = \frac{\sum_i m_i\, y_i}{M}, \qquad z_\text{cg} = \frac{\sum_i m_i\, z_i}{M}
:::

A spreadsheet or a short script does this, but group the items first: a total by group shows at once where the mass is ({numref}`tbl-mp-groups`).

:::{table} The weight build-up by group, camera on board.
:label: tbl-mp-groups

| Group | Mass, g | Share of the total, % | Center of gravity of the group, $x$, m |
| --- | ---: | ---: | ---: |
| Structure | 1,908.5 | 53.1 | 0.376 |
| Landing gear | 180.9 | 5.0 | 0.284 |
| Propulsion | 200.0 | 5.6 | 0.028 |
| Battery | 326.0 | 9.1 | 0.154 |
| Payload (camera) | 700.0 | 19.5 | 0.277 |
| Avionics | 275.9 | 7.7 | 0.343 |
| Total | 3,591.3 | | 0.3098 |

:::

The structure is half the mass, and it sits aft of the center of gravity; the motor, the battery, and the speed controller in the nose balance it. The build-up gives 3.591 kg with the camera on board and 2.891 kg without it. Chapter 3 estimated 3.594 kg, so the build-up is 0.1% lighter. The wing and tail loads of pages 8.1 and 8.2 use the heavier Chapter 3 weight with the loaded center of gravity of this page, so they stand as computed and are slightly conservative. The landing gear of page 8.3 and the fuselage of page 8.4 use the build-up itself.

Chapter 3 also assumed how much of the takeoff weight is {term}`empty weight`: everything except the battery and the payload ([page 3.1](../chapter-3/empty-weight.md)). From the groups, the empty mass is $m_e$ = 1,908.5 + 180.9 + 200.0 + 275.9 = 2,565.3 g, so the {term}`empty weight fraction` is $W_e/W_0$ = 2.565/3.591 = 0.714. Chapter 3 assumed 0.72, which is 0.72 × 3.594 = 2.588 kg. The empty weight came out 23 g under the assumption, and the battery of [Chapter 6](../chapter-6/motor-and-battery.md) slightly above its allocation, so the totals nearly agree. Keep both fractions: as page 3.1 says, the bottom-up value does not replace the assumed one.

The loads of pages 8.2 to 8.4 were computed with the center of gravity of this list, and the spar and keel they sized are rows of it. This is a loop: a heavier part moves the center of gravity, which changes the loads, which can change the part. Repeat the loads, the sizing, and the build-up until the weight and the center of gravity stop changing. In the example one pass is enough, because the loads computed with this list pick the same spar and keel.

The performance analysis of [Chapter 9](../chapter-9/level-flight.md) starts from this build-up: every speed, distance, and energy there is computed at the loaded weight and center of gravity of this page, and the payload sweep of [page 9.3](../chapter-9/mission-and-payload.md) starts from the weight without payload.

## The center of gravity and the static margin

The center of gravity is at $x$ = 0.3098 m with the camera on board and at $x$ = 0.3178 m with the camera removed. Sideways it is 1.1 mm and 1.3 mm right of the centerline, because the pitot probe and the airspeed sensor sit on the right wing at $y$ = 0.35 m. The offset is small, and it should not be zero, since these two items are off the centerline. Vertically it is 11.0 mm and 17.2 mm above the fuselage centerline. Removing the camera moves the center of gravity aft and up, because the camera sits forward of it and below it.

Static margin is measured along the {term}`mean aerodynamic chord`, so we convert. The mean aerodynamic chord is $\bar c$ = 0.224 m long and its leading edge is at $x_\text{LEMAC}$ = 0.244 m, so

:::{math}
:label: eq-mp-xbar
\bar x_\text{cg} = \frac{x_\text{cg} - x_\text{LEMAC}}{\bar c}
:::

:::{math}
\begin{aligned}
\text{camera on board:}\qquad \bar x_\text{cg} &= \frac{0.3098 - 0.244}{0.224} \\
&= 0.294
\end{aligned}
:::

:::{math}
\begin{aligned}
\text{camera removed:}\qquad \bar x_\text{cg} &= \frac{0.3178 - 0.244}{0.224} \\
&= 0.329
\end{aligned}
:::

With the {term}`neutral point` of Chapter 5 at 0.463 of the mean aerodynamic chord, the {term}`static margin` is

:::{math}
\begin{aligned}
\text{camera on board:}\qquad \text{SM} &= 0.463 - 0.294 \\
&= 0.169
\end{aligned}
:::

:::{math}
\begin{aligned}
\text{camera removed:}\qquad \text{SM} &= 0.463 - 0.329 \\
&= 0.134
\end{aligned}
:::

Chapter 5 assumed the center of gravity at 27% and 30% of the mean aerodynamic chord, for static margins of 0.193 and 0.163. The build-up puts it 2.4 and 2.9 percentage points further aft. The band of Chapter 5 is a static margin from 0.10 to 0.20. Its forward limit is 0.20 of the mean aerodynamic chord ahead of the neutral point, at 26.3% ($x$ = 0.3029 m), and its aft limit is at 36.3% ($x$ = 0.3253 m). Both loadings are inside it ({numref}`fig-mp-limits`). The camera-on-board loading sits 3.1 percentage points behind the forward limit, and the camera-removed loading 3.4 percentage points ahead of the aft limit. Too far forward costs elevator authority at the flare; too far aft costs stability. A forward move also loads the structure: it raises the {term}`balance load`, the download on the tail of [page 8.2](wing-and-tail.md), and with it the bending of the keel of [page 8.4](fuselage-and-margins.md) and, where the tail is not stalled, of the tail spar, so a center of gravity that moves after the structure is sized sends you back to those pages.

:::{figure} figures/p86-cg-layout.svg
:label: fig-mp-layout
:alt: Side view of the example aircraft, nose to the left, over a position scale from 0 to 1.0 meters from the nose, with each of the 31 items of the weight build-up drawn as a gold disc at its center of gravity, its area proportional to its mass, and a key of 100 and 500 grams. The largest discs are the wing panels above the fuselage at about 0.33 meters, the camera and the front part of the fuselage near 0.25 to 0.28 meters, the battery near 0.15 meters, and the tailcone near 0.78 meters, with the motor and propeller at the nose and the tails and the GPS unit small and aft. The horizontal tail sits on the fuselage centerline in the tailcone. The center of gravity with the camera on board is a quartered circle at 0.3098 meters, just behind the wing's leading edge, with a dash-dot station line down to its label below the wheels.
:width: 90%

The weight build-up drawn on the example aircraft, computed. Each item is a disc whose area is proportional to its mass; the heavy items cluster near the wing, and the tailcone, the one large item far aft, has the largest moment about the center of gravity, its mass times its arm.
:::

:::{figure} figures/p86-cg-limits.svg
:label: fig-mp-limits
:alt: A dot plot of positions on the mean aerodynamic chord, in percent, from 20 to 50, with dash-dot lines at the forward limit, 26.3 percent and static margin 0.20, and at the aft limit, 36.3 percent and static margin 0.10, and a shaded bar between them for the band. With the camera on board, a square marks 29.4 percent from this page and 27 percent from Chapter 5. With the camera removed, a triangle marks 32.9 percent from this page and 30 percent from Chapter 5. A diamond marks the neutral point at 46.3 percent.
:width: 85%

The centers of gravity from the weight build-up against the static margin band, computed. Both loadings are inside the band, aft of the positions Chapter 5 assumed; the camera-on-board loading is the one closer to its limit.
:::

## Which item moves the center of gravity

Before the parts are weighed, every mass in the list is uncertain. If the mass of item $i$ at $x_i$ changes by $\Delta m$, the center of gravity moves by

:::{math}
:label: eq-mp-shift
\Delta x_\text{cg} = \frac{\Delta m\, (x_i - x_\text{cg})}{M + \Delta m}
:::

The shift grows with the error and with the distance of the item from the center of gravity. An item at the center of gravity can be wrong by any amount without moving it.

For the example we assume round, invented uncertainties by source: ±20% for an estimate, ±10% for a sized part, and ±3% for a datasheet part. {numref}`fig-mp-sensitivity` shows the shift each of them causes. The tailcone dominates: an estimate of 160 g at $x$ = 0.775 m, 0.465 m behind the center of gravity. If it comes out 20% light, 32 g,

:::{math}
\begin{aligned}
\Delta x_\text{cg} &= \frac{-32 \times 0.465}{3{,}591 - 32} \\
&= -0.0042\ \text{m}
\end{aligned}
:::

a move of 4.2 mm forward, or $100 \times 4.2/224 = 1.9$% of the mean aerodynamic chord. That uses most of the 3.1 percentage points between the camera-on-board loading and the forward limit: the tailcone alone would have to be 52.7 g light, 33% of its estimate, to reach it. No single item reaches the limit inside its assumed uncertainty, but the errors add. The tailcone and both tails, all 20% light at once, move the center of gravity 3.2 percentage points forward, past the limit. Weigh the tailcone and the tails as soon as they are built. When a part is weighed, replace its estimate and rerun the center of gravity, the static margin, and the inertia tensor together.

The battery is the item usually moved to adjust the center of gravity. Its effect is $m_\text{batt}/M$ = 326/3,591 = 0.091 per unit of travel, so moving it 10 mm moves the center of gravity 0.91 mm. Moving the battery 76 mm forward would bring the camera-on-board loading onto the forward limit; moving it aft gains margin from that limit at the cost of the aft one.

:::{figure} figures/p86-cg-sensitivity.svg
:label: fig-mp-sensitivity
:alt: A horizontal bar chart of the shift of the center of gravity, camera on board, in percent of the mean aerodynamic chord, aft positive, from minus 3.5 to 2.5, for the eight items with the largest effect, each bar spanning the shift for the item lighter and heavier by its uncertainty. The tailcone bar is by far the widest, from about minus 1.9 to plus 1.8, and stops short of a dash-dot line at about minus 3.1 labeled forward limit. Then come the horizontal tail, the front part of the fuselage, the battery, and the vertical tail, each about plus or minus 0.6 to 0.7, the wing panels, about plus or minus 0.45, and the keel and the firewall and mount, about plus or minus 0.3. A key shows a gold swatch for an estimate at plus or minus 20 percent and a white swatch for a sized part at plus or minus 10 percent; the battery and keel bars are white.
:width: 85%

Shift of the center of gravity, camera on board, for the uncertainty of each item's mass, computed. The tailcone, an estimate far aft, comes closest to the forward limit, but no single item reaches it.
:::

## Moments of inertia

The weight and the center of gravity settle the static questions. The dynamic questions (how fast the aircraft rolls, pitches, and yaws in response to a moment) also need the distribution of the mass.

:::{prf:definition} Moments and products of inertia
:label: def-moment-of-inertia

The **moments of inertia** of the aircraft about axes through its center of gravity are

$$
I_{xx} = \sum_i m_i\left(y_i^2 + z_i^2\right), \qquad I_{yy} = \sum_i m_i\left(x_i^2 + z_i^2\right), \qquad I_{zz} = \sum_i m_i\left(x_i^2 + y_i^2\right)
$$

with the coordinates measured from the center of gravity ($I_{xx}$ in roll, $I_{yy}$ in pitch, $I_{zz}$ in yaw). The **products of inertia** are $I_{xy} = \sum m_i x_i y_i$, $I_{xz} = \sum m_i x_i z_i$, and $I_{yz} = \sum m_i y_i z_i$. A product of inertia is zero when the mass is symmetric about a plane normal to one of its two axes; left-right symmetry makes $I_{xy}$ and $I_{yz}$ zero.
:::

These sums treat each item as a point. An item also has a moment of inertia about its own center of gravity, its own inertia, and the parallel axis theorem adds the two:

:::{math}
:label: eq-mp-parallel
I_{xx} = \sum_i \left[ I_{xx,i}^\text{own} + m_i\left(y_i^2 + z_i^2\right) \right]
:::

and similarly for the other two axes. To find each item's own inertia, model it as a simple solid of its outer size. A slender rod of length $L$ about an axis through its middle has $m L^2/12$. A box of sides $a$ and $b$ about the axis through its center normal to both has $m(a^2 + b^2)/12$. The example models every item as a uniform box of the size in the avionics register of Chapter 7 or of its drawing.

Leaving out the items' own inertia is a common error, and for roll it is a large one. With point masses alone the example has $I_{xx}$ = 0.0189 kg·m²; with each item's own inertia added it has 0.1651 kg·m², so the point masses are low by a factor of

:::{math}
\frac{0.1651}{0.0189} = 8.7
:::

The reason is the wing. Its point mass sits on the centerline, almost at the height of the center of gravity, so it adds almost nothing to the roll inertia, yet its mass is spread over the whole span. Approximated as a rod of 0.760 kg over the 1.43 m span, the wing's own roll inertia in kg·m² is

:::{math}
\begin{aligned}
I_\text{wing} &= \frac{0.760 \times 1.43^2}{12} \\
&= 0.1295
\end{aligned}
:::

which is $100 \times 0.1295/0.1651 = 78$% of the roll inertia by itself. The rod spreads the mass evenly along the span. A tapered wing with its mass in proportion to the local chord carries less of it at the tips; integrating along the span with the taper ratio $\lambda$ gives

:::{math}
I_\text{wing} = m \left(\frac{b}{2}\right)^2 \frac{1/3 - (1 - \lambda)/4}{1 - (1 - \lambda)/2}
:::

which for the example's $\lambda$ = 0.6 is 0.1133 kg·m², 12.5% less than the rod. The example keeps the uniform rod, so its roll inertia is on the high side. Across all items, the items' own inertia is $100 \times 0.1463/0.1651 = 88.6$% of $I_{xx}$ ({numref}`fig-mp-split`). In pitch and yaw the long arms of the tails and the tailcone make the point-mass part larger.

:::{figure} figures/p86-inertia-split.svg
:label: fig-mp-split
:alt: A horizontal stacked bar chart of the three moments of inertia about the center of gravity, camera on board, in kilogram square meters, from 0 to 0.40, each bar with a white part for the point masses and a gold part for the items' own inertia. Roll, I x x, is 0.1651 in total, own inertia 89 percent, with a short white part. Pitch, I y y, is 0.1575, own inertia 20 percent, mostly white. Yaw, I z z, is 0.3004, own inertia 58 percent.
:width: 85%

The moments of inertia split into the point-mass part and the items' own inertia, computed. Roll inertia is almost all the spanwise spread of the wing; a point-mass model would get it wrong by a factor of 8.7.
:::

{numref}`tbl-mp-contrib` gives, for the eight items that add most to the yaw inertia, each item's share of the three moments of inertia.

:::{table} The eight largest contributions to the moments of inertia about the center of gravity, camera on board, each as a percentage of its moment of inertia (point mass and own inertia together, in layout axes). The shares are rounded, so a column may not add up to exactly 100. The last row gives the moments of inertia themselves.
:label: tbl-mp-contrib

| Item | Mass, g | Roll, $I_{xx}$, % | Pitch, $I_{yy}$, % | Yaw, $I_{zz}$, % |
| --- | ---: | ---: | ---: | ---: |
| Wing panels | 760.0 | 80.3 | 4.3 | 44.3 |
| Fuselage, tailcone | 160.0 | 0.2 | 24.7 | 12.9 |
| Horizontal tail | 50.0 | 0.7 | 10.0 | 5.6 |
| Keel | 143.9 | 0.4 | 9.9 | 5.0 |
| Vertical tail | 40.0 | 1.1 | 9.5 | 4.4 |
| Motor | 170.0 | 0.0 | 8.2 | 4.3 |
| Wing spar | 64.7 | 6.8 | 0.1 | 3.7 |
| Fuselage, front | 430.0 | 0.7 | 7.0 | 3.7 |
| The other 23 items | 1,772.8 | 9.8 | 26.4 | 16.2 |
| Whole aircraft, moment of inertia in kg·m² | 3,591.3 | 0.1651 | 0.1575 | 0.3004 |

:::

## Layout axes and body axes

The weight build-up is written in the reference datum of Chapter 7, which we call the layout axes: origin at the nose, $x$ aft, $z$ up. The equations of motion of Chapter 10 are written in body axes (Etkin & Reid, 1996; Nelson, 1998): origin at the center of gravity, $x$ forward along the fuselage, $y$ toward the right wing, and $z$ down ({numref}`fig-mp-axes`). The two sets of axes differ by a shift to the center of gravity and a half turn about the $y$ axis, which changes the signs of $x$ and $z$ and leaves $y$ alone.

:::{figure} figures/p86-axes.svg
:label: fig-mp-axes
:alt: Side view outline of the example aircraft, nose to the left. Beside the nose, a pair of axis arrows labeled layout axes, origin at the nose, drawn beside the aircraft, with x pointing aft, to the right, z pointing up, and a circle with a cross at the origin for y, into the page. At the center of gravity, marked with a quartered circle, a second pair labeled body axes, origin at the center of gravity, with x pointing forward, to the left, and z pointing down.
:width: 85%

Schematic. Layout axes and body axes; in both, $y$ points into the page, toward the right wing. A half turn about $y$ takes one into the other, so $x$ and $z$ change sign together.
:::

The moments of inertia are sums of squares and do not change. Neither does $I_{xz}$, because both of its factors change sign. The products $I_{xy}$ and $I_{yz}$ each have one factor that changes sign, so they change sign. For the example, with the camera on board and in body axes, $I_{xz}$ = 0.00573 kg·m², $I_{xy}$ = 0.00039 kg·m², and $I_{yz}$ = −0.00023 kg·m². The product $I_{xz}$ is positive mainly because the vertical tail sits aft of and above the center of gravity and the nose gear forward of and below it. The keel and the main gear, aft and below, contribute with the opposite sign. The horizontal tail, on the fuselage centerline close to the height of the center of gravity, adds little. The other two products are small because the aircraft is nearly symmetric left to right.

## The inertia tensor

The moments and products together form the inertia tensor. With the products defined as the positive sums above, as in Etkin and Reid (1996), the tensor carries them with a minus sign:

:::{math}
:label: eq-mp-tensor
\mathbf{I} = \begin{bmatrix} I_{xx} & -I_{xy} & -I_{xz} \\ -I_{xy} & I_{yy} & -I_{yz} \\ -I_{xz} & -I_{yz} & I_{zz} \end{bmatrix}
= \begin{bmatrix} 0.1651 & -0.0004 & -0.0057 \\ -0.0004 & 0.1575 & 0.0002 \\ -0.0057 & 0.0002 & 0.3004 \end{bmatrix} \text{kg}{\cdot}\text{m}^2
:::

Some texts and some simulation codes define the products with the minus sign already inside. Before you hand your numbers to a simulator, find out which convention it uses; a wrong sign of $I_{xz}$ couples roll and yaw the wrong way.

:::{prf:definition} Principal axes and radius of gyration
:label: def-principal-axes

The **principal axes** of inertia are the three perpendicular axes about which all products of inertia are zero. The moments about them, the **principal moments**, are the eigenvalues of the inertia tensor. The **radius of gyration** about an axis is $k = \sqrt{I/M}$: the distance at which the whole mass, placed at one point, would have the same moment of inertia.
:::

The principal moments of the example are 0.1575, 0.1649, and 0.3007 kg·m². The $y$ axis is nearly a principal axis, so 0.1575 is $I_{yy}$ to the printed digits. In the plane of symmetry, the principal axis nearest the body $x$ axis is turned from it by the angle $\varepsilon$ with

:::{math}
\begin{aligned}
\tan 2\varepsilon &= \frac{2 I_{xz}}{I_{zz} - I_{xx}} = \frac{2 \times 0.00573}{0.3004 - 0.1651} \\
&= 0.085
\end{aligned}
:::

so $\varepsilon$ = 2.4°, with the forward end of the principal axis below the body $x$ axis.

Three checks catch the common errors in an inertia tensor.

1. **All principal moments are positive.** A zero or negative one means a sign error or a missing own inertia.
2. **Each moment is no larger than the sum of the other two.** For the example, $I_{xx} + I_{yy} - I_{zz} = 0.1651 + 0.1575 - 0.3004 = 0.0222$ kg·m², which equals $2 \sum m_i \left(z_i^2 + h_i^2/12\right)$, with $h_i$ the height of item $i$: twice the second moment of the mass about the plane of $x$ and $y$. It is small because the mass lies close to that plane: for a flat plate, $I_{zz} = I_{xx} + I_{yy}$ exactly.
3. **Each radius of gyration is shorter than the distance from its axis to the farthest mass.** With the camera on board, $k_x = \sqrt{0.1651/3.591} = 0.214$ m, under the 0.720 m from the roll axis to the wing tips; $k_y$ = 0.209 m, under the 0.750 m to the top of the vertical tail; and $k_z$ = 0.289 m, under the 0.743 m to the aft end of the tailcone. The distances are to the corners of the boxes that model the items.

The two loadings are compared in {numref}`tbl-mp-loadings`. Removing the camera takes 19.5% of the mass away and almost none of the inertia, so all three radii of gyration grow.

:::{table} Mass properties of the example aircraft in its two loadings. Moments and products of inertia about the center of gravity, in body axes.
:label: tbl-mp-loadings

<table>
<thead>
<tr><th scope="col">Quantity</th><th scope="col">Camera on board</th><th scope="col">Camera removed</th></tr>
</thead>
<tbody>
<tr><th scope="row">Mass, kg</th><td>3.591</td><td>2.891</td></tr>
<tr><th scope="row">Center of gravity, x, m</th><td>0.3098</td><td>0.3178</td></tr>
<tr><th scope="row">Center of gravity, % of the mean aerodynamic chord</th><td>29.4</td><td>32.9</td></tr>
<tr><th scope="row">Static margin</th><td>0.169</td><td>0.134</td></tr>
<tr><th scope="row">Roll moment of inertia, kg·m²</th><td>0.1651</td><td>0.1642</td></tr>
<tr><th scope="row">Pitch moment of inertia, kg·m²</th><td>0.1575</td><td>0.1554</td></tr>
<tr><th scope="row">Yaw moment of inertia, kg·m²</th><td>0.3004</td><td>0.2988</td></tr>
<tr><th scope="row">Product of inertia, x and z, kg·m²</th><td>0.00573</td><td>0.00499</td></tr>
<tr><th scope="row">Radii of gyration, roll, pitch, yaw, m</th><td>0.214, 0.209, 0.289</td><td>0.238, 0.232, 0.321</td></tr>
<tr><th scope="row">Own inertia, share of roll inertia, %</th><td>88.6</td><td>88.9</td></tr>
</tbody>
</table>

:::

:::{admonition} Your RFP
:class: rfp

Assignment A8 applies the methods on this page.

- Does your weight build-up list every item, with its mass, its position, and its source? Which rows are still estimates?
- How do the total and the empty weight fraction compare with your Chapter 3 estimates, and which weight did your structural loads use?
- Did you rerun the loads, the sizing, and the build-up until the weight and the center of gravity stopped changing?
- Where is your center of gravity, in fractions of the mean aerodynamic chord, for every loading the RFP flights require, with and without the payload?
- Is every loading inside your static margin band, and how far is the closest one from its limit?
- Which items of your list could move the center of gravity past a limit if their masses were wrong, alone or together, and when will you weigh them?
- Did you include each item's own inertia, and which axes and sign convention does your simulator expect for the products of inertia?
- Do your principal moments and radii of gyration pass the three checks?
:::

:::{important} Summary
- The weight build-up lists every item with its mass, position, and source; $M = \sum m_i$ and $x_\text{cg} = \sum m_i x_i / M$, converted to a fraction of the mean aerodynamic chord and checked against the static margin band of Chapter 5 for every loading.
- An error $\Delta m$ in an item at $x_i$ moves the center of gravity by $\Delta m\,(x_i - x_\text{cg})/(M + \Delta m)$; weigh the far, uncertain items first.
- Moments of inertia need each item's own inertia as well as its point mass, most of all in roll; in body axes $I_{xy}$ and $I_{yz}$ change sign and $I_{xz}$ keeps it, and the principal moments must be positive, each no larger than the sum of the other two.
:::

:::{exercise} For discussion
:label: ex-mass-properties

1. Use [](#eq-mp-shift) to find the nose weight, placed at $x$ = 0, that would move the camera-removed loading to the middle of the static margin band. What does that weight do to the camera-on-board loading?
2. The camera is the second heaviest item, yet removing it barely changes the moments of inertia. Explain why from where the camera sits, and estimate how far from the center of gravity it would have to sit to change $I_{yy}$ by 10%.
3. A team computes $I_{xx}$ from point masses only and enters it into a simulator. Will the simulated aircraft roll faster or slower than the real one for the same aileron input?
4. A simulator expects the products of inertia defined with the minus sign inside. Which entries of {numref}`tbl-mp-loadings` would you enter with a changed sign, and in which axes?
5. Instead of moving the battery, a team moves the camera tray forward or aft. Which of the two loadings does that move, which does it leave in place, and how does that differ from moving the battery?
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-8.html
:label: quiz-chapter-8
:width: 100%
:enumerated: false

Quiz on Chapter 8: eight questions, one at a time, with the explanation after each answer. It is not graded and nothing is recorded.
:::

## References

- Etkin, B., & Reid, L. D. (1996). *Dynamics of Flight: Stability and Control* (3rd ed.). Wiley.
- Nelson, R. C. (1998). *Flight Stability and Automatic Control* (2nd ed.). McGraw-Hill.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics.

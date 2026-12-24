---
title: "8.6 Mass properties: center of gravity and moments of inertia"
short_title: 8.6 Mass properties
---

Every preceding page in this chapter relied on an aircraft weight and {term}`center of gravity`. [Chapter 3](../chapter-3/takeoff-weight.md) estimated takeoff weight from historical mass fractions before any parts were sized, and [Chapter 5](../chapter-5/static-stability.md) sized the tail for an assumed center-of-gravity range. Now that the primary structure is sized (pages 8.2 to 8.4), propulsion is selected (Chapter 6), and avionics are placed (Chapter 7), every onboard component has a specific mass and coordinate location. This page assembles the complete mass-properties model to answer three questions: whether total mass agrees with Chapter 3, whether the center of gravity keeps the {term}`static margin` inside the Chapter 5 target band across all loadings, and what {term}`moments of inertia <Moment of inertia>` are needed for the dynamic stability models of Chapter 10.

:::{note} Key takeaways
- A weight build-up tabulates every component's mass, individual center-of-gravity coordinates, and data source; the aircraft center of gravity is their mass-weighted mean, expressed as a fraction of mean aerodynamic chord and checked against the static-margin band for every loading.
- Center-of-gravity sensitivity to a component's mass error scales with both the mass uncertainty and its moment arm, so distant estimated components should be weighed first.
- Accurate moments of inertia require both each component's self-inertia and its parallel-axis point-mass term; omitting wing self-inertia severely underpredicts roll inertia.
- Flight-dynamics equations use body axes centered at the center of gravity ($x$ forward, $z$ down); converting from layout axes reverses the sign of $I_{xy}$ and $I_{yz}$ while leaving $I_{xz}$ and all three moments of inertia unchanged.
:::

## The weight build-up

:::{prf:definition} Center of gravity
:label: def-center-of-gravity

The **center of gravity** of an aircraft is the point through which its resultant weight acts. For a collection of components with masses $m_i$ and individual centers of gravity at $(x_i, y_i, z_i)$, it is the mass-weighted average of their positions.
:::

All mass properties derive from the component weight build-up (Raymer, 2018). Each row records one component's mass, its center-of-gravity coordinates in the [Chapter 7](../chapter-7/avionics-and-placement.md) {term}`reference datum` ($x$ positive aft from the nose, $y$ positive toward the right wing, $z$ positive upward from the fuselage centerline), and its data source, which falls into three categories:

- **Datasheet.** Purchased hardware with a published manufacturer mass, such as the Chapter 6 motor and Chapter 7 avionics.
- **Sized.** Components whose mass follows from engineering sizing: the wing {term}`spar`, {term}`keel`, and landing gear from pages 8.2 to 8.4, the Chapter 6 battery sized from mission energy and specific energy, and the Chapter 7 wiring harness.
- **Estimate.** Subassemblies not yet detailed, such as foam wing panels, fuselage shells, and tail surfaces, whose masses remain preliminary until fabricated and weighed.

The 0.70 kg camera and mount make up the removable payload from [page 3.3](../chapter-3/takeoff-weight.md). By contrast, the 25 g camera tray is permanent fuselage structure (the structural floor to which the mount bolts) and stays installed when the camera is removed. {numref}`tbl-mp-items` lists all 31 components of the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) with the camera installed.

:::{table} Component weight build-up for the example aircraft with the camera installed. Coordinates give each component's center of gravity in the Chapter 7 reference datum.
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

Total mass and center-of-gravity coordinates follow directly by summation:

:::{math}
:label: eq-mp-cg
M = \sum_i m_i, \qquad x_\text{cg} = \frac{\sum_i m_i\, x_i}{M}, \qquad y_\text{cg} = \frac{\sum_i m_i\, y_i}{M}, \qquad z_\text{cg} = \frac{\sum_i m_i\, z_i}{M}
:::

Although a spreadsheet or short script computes these sums directly, grouping components by subsystem first immediately reveals how mass is distributed across the aircraft ({numref}`tbl-mp-groups`).

:::{table} Weight build-up summarized by subsystem with the camera installed.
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

Structure accounts for just over half of total mass and sits aft of the aircraft center of gravity, balanced by the motor, battery, and speed controller in the nose. The build-up totals 3.591 kg with the camera installed and 2.891 kg without it, which is 0.1% lighter than the 3.594 kg Chapter 3 estimate. Because the wing and tail loads of pages 8.1 and 8.2 used the slightly heavier Chapter 3 weight together with this page's loaded center of gravity, those analyses remain slightly conservative and do not require revision; the landing-gear (page 8.3) and fuselage (page 8.4) analyses use this weight build-up directly.

Chapter 3 also assumed an {term}`empty weight` (everything except battery and payload; [page 3.1](../chapter-3/empty-weight.md)). Summing the non-battery, non-payload groups gives $m_e$ = 1,908.5 + 180.9 + 200.0 + 275.9 = 2,565.3 g, yielding an {term}`empty weight fraction` of $W_e/W_0$ = 2.565/3.591 = 0.714. Chapter 3 assumed 0.72, corresponding to 0.72 × 3.594 = 2.588 kg. Empty mass came out 23 g below that target while the [Chapter 6](../chapter-6/motor-and-battery.md) battery came out slightly above its allocation, so the total weights nearly match. Record both values: as noted on page 3.1, the bottom-up build-up checks the conceptual estimate rather than retroactively overwriting it.

The structural analyses on pages 8.2 to 8.4 used the center of gravity from this build-up, and the resulting spar and keel masses appear as rows in {numref}`tbl-mp-items`. This coupling is iterative: a heavier structural member shifts the center of gravity, which alters the applied loads and can change member sizing. Repeat the load, sizing, and weight build-up cycle until total mass and center of gravity converge. In the example, one iteration suffices because recomputing loads with the updated build-up selects the same spar and keel sections.

The performance analysis of [Chapter 9](../chapter-9/level-flight.md) starts from this build-up: every speed, distance, and energy there is computed at the loaded weight and center of gravity of this page, and the payload sweep of [page 9.3](../chapter-9/mission-and-payload.md) starts from the weight without payload. Once the aircraft is finished, the weights measured on [page 11.1](../chapter-11/before-the-flight.md#the-finished-aircraft-on-the-scales) replace these estimates.

## The budget of Chapter 3

[Page 3.3](../chapter-3/takeoff-weight.md#one-line-for-each-owner) divided the empty mass into lines, one for each owner, and kept a reserve. {numref}`tbl-mp-budget` compares each line with the build-up.

:::{table} The empty mass of the example aircraft against the budget of page 3.3.
:label: tbl-mp-budget

| Line | Budget (g) | Build-up (g) | Difference (g) |
| --- | ---: | ---: | ---: |
| Wing, with its spar and mount | 802 | 849.7 | +47.7 |
| Horizontal and vertical tail | 91 | 90.0 | −1.0 |
| Fuselage, keel, trays, and hatches | 854 | 868.9 | +14.9 |
| Landing gear | 155 | 180.9 | +25.9 |
| Motor and propeller | 207 | 200.0 | −7.0 |
| Avionics, servos, and speed controller | 207 | 216.2 | +9.2 |
| Cables and connectors | 52 | 59.7 | +7.7 |
| Screws, glue, and tape | 91 | 100.0 | +9.0 |
| Reserve | 129 | | 106 used, 23 left |

:::

The empty mass is under its target, but little reserve is left. The lines together went 106 g over, and the reserve covered all of it. The 23 g that are left are 1.3% of the 1,730 g that are still estimates in {numref}`tbl-mp-items`. A build rarely comes that close to its estimates.

An overrun is covered in one of three ways, and the owner of the line has to state which one: from the reserve, by another line that gives up the same mass, or by a requirement that the team decides to relax. The wing took the largest part here, so its owner is the first to state whether a lighter panel exists or whether the team accepts the 48 g.

## The center of gravity and the static margin

Longitudinally, the center of gravity lies at $x$ = 0.3098 m with the camera installed and at $x$ = 0.3178 m with the camera removed. Laterally, it sits 1.1 mm and 1.3 mm right of the centerline because the pitot probe and airspeed sensor are mounted on the right wing at $y$ = 0.35 m; this small offset is expected given those asymmetric sensors. Vertically, it sits 11.0 mm and 17.2 mm above the fuselage centerline. Because the camera is mounted forward of and below the aircraft center of gravity, removing it shifts the center of gravity aft and upward.

Because static margin is defined as a fraction of {term}`mean aerodynamic chord`, $x_\text{cg}$ is expressed in chord fractions. With $\bar c$ = 0.224 m and leading edge at $x_\text{LEMAC}$ = 0.244 m,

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

With the Chapter 5 {term}`neutral point` at 0.463 of the mean aerodynamic chord, the resulting {term}`static margin` is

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

Chapter 5 assumed center-of-gravity locations of 27% and 30% mean aerodynamic chord (static margins of 0.193 and 0.163), so the weight build-up places the center of gravity 2.4 and 2.9 percentage points farther aft. Chapter 5 specifies a target static-margin band from 0.10 to 0.20, corresponding to a forward limit 0.20 of the mean aerodynamic chord ahead of the neutral point at 26.3% ($x$ = 0.3029 m) and an aft limit at 36.3% ($x$ = 0.3253 m). Both loadings fall inside this band ({numref}`fig-mp-limits`), with the camera-installed case 3.1 percentage points aft of the forward limit and the camera-removed case 3.4 percentage points ahead of the aft limit. Moving too far forward erodes elevator authority during landing flare, whereas moving too far aft degrades pitch stability. A forward shift also increases structural loads by raising the tail {term}`balance load` ([page 8.2](wing-and-tail.md)), which increases bending in the fuselage keel ([page 8.4](fuselage-and-margins.md)) and, for unstalled tail conditions, in the tail spar, so any late center-of-gravity shift requires revisiting those sizing pages.

:::{figure} figures/p86-cg-layout.svg
:label: fig-mp-layout
:alt: Side view of the example aircraft, nose to the left, over a position scale from 0 to 1.0 meters from the nose, with each of the 31 items of the weight build-up drawn as a gold disc at its center of gravity, its area proportional to its mass, and a key of 100 and 500 grams. The largest discs are the wing panels above the fuselage at about 0.33 meters, the camera and the front part of the fuselage near 0.25 to 0.28 meters, the battery near 0.15 meters, and the tailcone near 0.78 meters, with the motor and propeller at the nose and the tails and the GPS unit small and aft. The horizontal tail sits on the fuselage centerline in the tailcone. The center of gravity with the camera on board is a quartered circle at 0.3098 meters, just behind the wing's leading edge, with a dash-dot station line down to its label below the wheels.
:width: 90%

Mass distribution of the example aircraft from the weight build-up. Each disc has area proportional to component mass; major masses cluster near the wing, while the tailcone, as the single substantial mass far aft, exerts the largest moment (mass times arm) about the center of gravity.
:::

:::{figure} figures/p86-cg-limits.svg
:label: fig-mp-limits
:alt: A dot plot of positions on the mean aerodynamic chord, in percent, from 20 to 50, with dash-dot lines at the forward limit, 26.3 percent and static margin 0.20, and at the aft limit, 36.3 percent and static margin 0.10, and a shaded bar between them for the band. With the camera on board, a square marks 29.4 percent from this page and 27 percent from Chapter 5. With the camera removed, a triangle marks 32.9 percent from this page and 30 percent from Chapter 5. A diamond marks the neutral point at 46.3 percent.
:width: 85%

Computed center-of-gravity stations compared against the Chapter 5 static-margin band. Both loadings remain within the allowable band, slightly aft of the preliminary Chapter 5 assumptions, with the camera-installed configuration closer to its limit.
:::

## Which item moves the center of gravity

Until physical hardware is weighed, every tabulated mass carries uncertainty. If component $i$ at station $x_i$ changes in mass by $\Delta m$, the aircraft center of gravity shifts by

:::{math}
:label: eq-mp-shift
\Delta x_\text{cg} = \frac{\Delta m\, (x_i - x_\text{cg})}{M + \Delta m}
:::

The shift scales with both the mass error and the component's moment arm from the center of gravity; a component located directly at the center of gravity causes zero shift regardless of its mass error.

To quantify sensitivity, the example assigns representative uncertainty bands by source: ±20% for estimates, ±10% for sized components, and ±3% for datasheet items. {numref}`fig-mp-sensitivity` ranks the resulting center-of-gravity shifts. The tailcone dominates because it is an estimated 160 g mass located at $x$ = 0.775 m, 0.465 m aft of the center of gravity. If it comes out 20% lighter than estimated (by 32 g),

:::{math}
\begin{aligned}
\Delta x_\text{cg} &= \frac{-32 \times 0.465}{3{,}591 - 32} \\
&= -0.0042\ \text{m}
\end{aligned}
:::

shifting the center of gravity 4.2 mm forward, or $100 \times 4.2/224 = 1.9$% of the mean aerodynamic chord. That single error consumes more than half of the 3.1 percentage-point margin to the forward limit; the tailcone alone would need to be 52.7 g light (33% below estimate) to reach that boundary. While no individual component breaches a limit within its assumed uncertainty, errors in the same direction accumulate: if the tailcone and both tails all come out 20% light together, the center of gravity shifts 3.2 percentage points forward, past the limit. Weigh the tailcone and tail surfaces as soon as they are built, replace each estimate with its measured value, and recompute center of gravity, static margin, and the inertia tensor together.

In practice, teams trim the center of gravity by sliding the battery. Its shift ratio is $m_\text{batt}/M$ = 326/3,591 = 0.091, so every 10 mm of battery travel shifts the aircraft center of gravity by 0.91 mm. Sliding the battery 76 mm forward would push the camera-installed configuration onto the forward limit; moving it aft opens margin from the forward limit while tightening margin against the aft limit.

:::{figure} figures/p86-cg-sensitivity.svg
:label: fig-mp-sensitivity
:alt: A horizontal bar chart of the shift of the center of gravity, camera on board, in percent of the mean aerodynamic chord, aft positive, from minus 3.5 to 2.5, for the eight items with the largest effect, each bar spanning the shift for the item lighter and heavier by its uncertainty. The tailcone bar is by far the widest, from about minus 1.9 to plus 1.8, and stops short of a dash-dot line at about minus 3.1 labeled forward limit. Then come the horizontal tail, the front part of the fuselage, the battery, and the vertical tail, each about plus or minus 0.6 to 0.7, the wing panels, about plus or minus 0.45, and the keel and the firewall and mount, about plus or minus 0.3. A key shows a gold swatch for an estimate at plus or minus 20 percent and a white swatch for a sized part at plus or minus 10 percent; the battery and keel bars are white.
:width: 85%

Computed center-of-gravity shift (camera installed) for each component's assumed mass uncertainty. As an estimated mass far aft, the tailcone has the largest effect, though no single component reaches the forward limit on its own.
:::

## Moments of inertia

Total weight and center-of-gravity location govern static balance and stability. Dynamic response (how rapidly the aircraft accelerates in roll, pitch, and yaw under an applied moment) depends on how that mass is distributed.

:::{prf:definition} Moments and products of inertia
:label: def-moment-of-inertia

The **moments of inertia** of the aircraft about axes through its center of gravity are

$$
I_{xx} = \sum_i m_i\left(y_i^2 + z_i^2\right), \qquad I_{yy} = \sum_i m_i\left(x_i^2 + z_i^2\right), \qquad I_{zz} = \sum_i m_i\left(x_i^2 + y_i^2\right)
$$

with the coordinates measured from the center of gravity ($I_{xx}$ in roll, $I_{yy}$ in pitch, $I_{zz}$ in yaw). The **products of inertia** are $I_{xy} = \sum m_i x_i y_i$, $I_{xz} = \sum m_i x_i z_i$, and $I_{yz} = \sum m_i y_i z_i$. A product of inertia is zero when the mass is symmetric about a plane normal to one of its two axes; left-right symmetry makes $I_{xy}$ and $I_{yz}$ zero.
:::

Those sums treat every component as a point mass. Each component also has a moment of inertia about its own center of gravity (its self-inertia), which the parallel-axis theorem combines with the point-mass term:

:::{math}
:label: eq-mp-parallel
I_{xx} = \sum_i \left[ I_{xx,i}^\text{own} + m_i\left(y_i^2 + z_i^2\right) \right]
:::

with analogous expressions for $I_{yy}$ and $I_{zz}$. Estimate each component's self-inertia by approximating it as a simple uniform solid matching its outer envelope: a slender rod of length $L$ about its midpoint has $m L^2/12$, and a rectangular prism of sides $a$ and $b$ about the perpendicular central axis has $m(a^2 + b^2)/12$. In this example, every component is modeled as a uniform box using its dimensions from the Chapter 7 avionics register or layout drawings.

Omitting self-inertia is a common modeling error, and in roll the resulting error is severe. Point masses alone yield $I_{xx}$ = 0.0189 kg·m², whereas including self-inertia gives 0.1651 kg·m², meaning a point-mass model underpredicts roll inertia by a factor of

:::{math}
\frac{0.1651}{0.0189} = 8.7
:::

The wing drives this difference. Its centroid lies on the plane of symmetry near the height of the aircraft center of gravity, contributing almost nothing as a point mass, yet its actual mass extends across the entire span. Modeled as a uniform 0.760 kg rod spanning 1.43 m, the wing's self-inertia in roll (in kg·m²) is

:::{math}
\begin{aligned}
I_\text{wing} &= \frac{0.760 \times 1.43^2}{12} \\
&= 0.1295
\end{aligned}
:::

accounting by itself for $100 \times 0.1295/0.1651 = 78$% of the aircraft's total roll inertia. A uniform rod distributes mass evenly along the span, whereas a tapered wing whose mass per unit span scales with local chord concentrates less mass near the tips. Integrating along the span for taper ratio $\lambda$ gives

:::{math}
I_\text{wing} = m \left(\frac{b}{2}\right)^2 \frac{1/3 - (1 - \lambda)/4}{1 - (1 - \lambda)/2}
:::

For the example's taper ratio $\lambda$ = 0.6, this yields 0.1133 kg·m², 12.5% below the uniform-rod estimate; retaining the uniform-rod model keeps the roll-inertia estimate slightly conservative. Across all components, self-inertia accounts for $100 \times 0.1463/0.1651 = 88.6$% of $I_{xx}$ ({numref}`fig-mp-split`). In pitch and yaw, long moment arms to the tailcone and tail surfaces make the point-mass contribution much larger.

:::{figure} figures/p86-inertia-split.svg
:label: fig-mp-split
:alt: A horizontal stacked bar chart of the three moments of inertia about the center of gravity, camera on board, in kilogram square meters, from 0 to 0.40, each bar with a white part for the point masses and a gold part for the items' own inertia. Roll, I x x, is 0.1651 in total, own inertia 89 percent, with a short white part. Pitch, I y y, is 0.1575, own inertia 20 percent, mostly white. Yaw, I z z, is 0.3004, own inertia 58 percent.
:width: 85%

Computed moments of inertia broken into point-mass and component self-inertia contributions. Roll inertia is dominated by the wing's spanwise mass distribution; omitting self-inertia underestimates $I_{xx}$ by a factor of 8.7.
:::

{numref}`tbl-mp-contrib` lists the percentage share of all three moments of inertia for the eight components that contribute most to yaw inertia.

:::{table} Eight largest component contributions to moments of inertia about the center of gravity with the camera installed (combined point-mass and self-inertia shares in layout axes). Rounded percentages may not sum to exactly 100; the bottom row reports total aircraft moments of inertia.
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

The weight build-up uses the Chapter 7 reference datum, referred to here as layout axes (origin at the nose, $x$ aft, $z$ up). By contrast, the flight-dynamics equations of [Chapter 10](../chapter-10/motion-theory.md) use aircraft body axes (Etkin & Reid, 1996; Nelson, 1998): origin at the center of gravity, $x$ forward along the fuselage, $y$ toward the right wing, and $z$ downward ({numref}`fig-mp-axes`). Transforming from layout axes to body axes requires translating the origin to the center of gravity and rotating by a half-turn about the $y$ axis, which reverses the signs of $x$ and $z$ while leaving $y$ unchanged.

:::{figure} figures/p86-axes.svg
:label: fig-mp-axes
:alt: Side view outline of the example aircraft, nose to the left. Beside the nose, a pair of axis arrows labeled layout axes, origin at the nose, drawn beside the aircraft, with x pointing aft, to the right, z pointing up, and a circle with a cross at the origin for y, into the page. At the center of gravity, marked with a quartered circle, a second pair labeled body axes, origin at the center of gravity, with x pointing forward, to the left, and z pointing down.
:width: 85%

Schematic comparing layout axes and body axes; in both frames, $y$ points into the page toward the right wing. Rotating by a half-turn about $y$ reverses $x$ and $z$ simultaneously.
:::

Because moments of inertia are sums of squares, they remain unchanged under this rotation, and $I_{xz}$ also keeps its sign because both $x$ and $z$ negate together. The products $I_{xy}$ and $I_{yz}$, however, reverse sign because only one of their coordinates changes sign. In body axes with the camera installed, the example aircraft has $I_{xz}$ = 0.00573 kg·m², $I_{xy}$ = 0.00039 kg·m², and $I_{yz}$ = −0.00023 kg·m². Here $I_{xz}$ is positive primarily because the vertical tail lies aft and above the center of gravity while the nose gear lies forward and below it; the keel and main gear (aft and below) contribute with the opposite sign, and the horizontal tail sits near the center-of-gravity vertical plane so it contributes very little. Both $I_{xy}$ and $I_{yz}$ remain small because the aircraft is nearly symmetric left to right.

## The inertia tensor

Together, the moments and products of inertia form the inertia tensor. Using the positive-sum convention defined above (Etkin & Reid, 1996), the off-diagonal terms enter the matrix with negative signs:

:::{math}
:label: eq-mp-tensor
\mathbf{I} = \begin{bmatrix} I_{xx} & -I_{xy} & -I_{xz} \\ -I_{xy} & I_{yy} & -I_{yz} \\ -I_{xz} & -I_{yz} & I_{zz} \end{bmatrix}
= \begin{bmatrix} 0.1651 & -0.0004 & -0.0057 \\ -0.0004 & 0.1575 & 0.0002 \\ -0.0057 & 0.0002 & 0.3004 \end{bmatrix} \text{kg}{\cdot}\text{m}^2
:::

Some textbooks and flight simulators absorb the minus sign directly into the product-of-inertia definitions. Always verify your simulator's sign convention before entering inertia values; flipping the sign of $I_{xz}$ reverses roll-yaw inertial coupling. [Page 10.5](../chapter-10/using-a-simulator.md) shows the signs that the course simulator reads.

:::{prf:definition} Principal axes and radius of gyration
:label: def-principal-axes

The **principal axes** of inertia are the three mutually orthogonal axes about which all products of inertia vanish; the moments of inertia about those axes, called the **principal moments**, are the eigenvalues of the inertia tensor. The **radius of gyration** about an axis is $k = \sqrt{I/M}$, representing the radial distance at which concentrating the aircraft's entire mass produces the same moment of inertia.
:::

For the example aircraft, the principal moments of inertia are 0.1575, 0.1649, and 0.3007 kg·m². Because the $y$ axis is nearly a principal axis, 0.1575 kg·m² matches $I_{yy}$ to four decimal places. In the plane of symmetry, the principal axis closest to the body $x$ axis is inclined by an angle $\varepsilon$ given by

:::{math}
\begin{aligned}
\tan 2\varepsilon &= \frac{2 I_{xz}}{I_{zz} - I_{xx}} = \frac{2 \times 0.00573}{0.3004 - 0.1651} \\
&= 0.085
\end{aligned}
:::

giving $\varepsilon$ = 2.4°, with the forward end of the principal axis tilted below the body $x$ axis.

Three physical consistency checks catch the most common errors in an inertia tensor:

1. **All principal moments are positive.** A zero or negative eigenvalue indicates a sign error or an omitted self-inertia term.
2. **Triangle inequality.** No moment of inertia can exceed the sum of the other two. Here $I_{xx} + I_{yy} - I_{zz} = 0.1651 + 0.1575 - 0.3004 = 0.0222$ kg·m², which equals $2 \sum m_i \left(z_i^2 + h_i^2/12\right)$ where $h_i$ is component height (twice the vertical second moment of mass about the $xy$ plane). This residual is small because most mass lies near the horizontal plane; for a flat plate, $I_{zz} = I_{xx} + I_{yy}$ identically.
3. **Radii of gyration stay within the airframe envelope.** Every radius of gyration must be smaller than the distance from its axis to the farthest component corner. With the camera installed, $k_x = \sqrt{0.1651/3.591} = 0.214$ m (well within the 0.720 m roll-axis distance to the wing tips), $k_y$ = 0.209 m (within 0.750 m to the vertical-tail tip), and $k_z$ = 0.289 m (within 0.743 m to the aft end of the tailcone).

{numref}`tbl-mp-loadings` compares both loading configurations. Because removing the camera eliminates 19.5% of total mass while reducing the moments of inertia very little, all three radii of gyration increase.

:::{table} Comparison of example-aircraft mass properties across both loading configurations (moments and products of inertia about the center of gravity in body axes).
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

## From the mass table to a parts list and a plan

The rows of the mass table are the parts you have to buy or make. Extend each row with the material and size, the quantity in the aircraft, the quantity you have to buy, the supplier with the address of the page, the price, and the owner. The table is then a **{term}`bill of materials`**, and it gives two totals. The cost of what flies is lower than the cost of what you buy, because glue, film, and screws come in whole packs and propellers need spares. State which of the two you compare with the limit of the RFP.

**Cost against mass.** The two spars of [page 8.2](wing-and-tail.md#comparing-concepts-for-the-wing-structure) are an example. Suppose that the carbon tube costs 30 dollars and the wood for the other spar 8 dollars (invented prices). The tube weighs 65 g and the wood spar 76 g, so 22 dollars buy 11 g, and each gram saved costs $22/11 = 2$ dollars. Compare that number with the other places where the same money saves mass, and with the hours that the wood spar needs. With a price per gram, two owners can compare their proposals on the same scale.

**The step that delays the others.** Write each step of the construction with its duration and with what must be finished before it starts ({numref}`tbl-mp-plan`), then add the times along each chain.

:::{table} Building plan of the example aircraft, simplified, with invented durations.
:label: tbl-mp-plan

| Step | Duration (days) | Can start after |
| --- | ---: | --- |
| A. Order the parts and wait for them | 7 | |
| B. Build the wing panels on the spar | 3 | A |
| C. Build the fuselage with its keel | 4 | A |
| D. Fit the landing gear, the motor, and the tails | 2 | C |
| E. Install the avionics and the wiring | 3 | D |
| F. Join the wing, balance, check the controls | 1 | B and E |

:::

The chain A, C, D, E, F takes $7 + 4 + 2 + 3 + 1 = 17$ days, and the chain A, B, F takes $7 + 3 + 1 = 11$. The aircraft is ready after 17 days, and a delay of the fuselage moves that day while the wing can be 6 days late without any effect. Step A, the order of the parts, is in both chains, so place the order first and finish the sizing of long-delivery parts before the rest.

**A small test before the final parts.** An allowable from a table is an assumption about your material and your glue. Choose the joint or the member with the smallest margin and test a sample of it. For the spar, a piece of tube on two supports 0.40 m apart, loaded in the middle, carries the moment $F L/4$. It reaches the ultimate moment of the wing root at

:::{math}
F = \frac{4 \times 33.84}{0.40} = 338\ \text{N}
:::

which is the weight of 34 kg. Load it in steps to the limit load first, take the load away, and look for a permanent bend. Then go on to the ultimate load, and never fly the piece you tested.

:::{admonition} Your RFP
:class: rfp

Assignment A8 asks for the weight build-up and the center of gravity of your aircraft, Assignment A9 for the cost and the building plan, and Assignment A10 for the moments of inertia.

- Which lines of your Chapter 3 budget are over, how is each overrun covered, and how much reserve is left for the parts you have not weighed?
- What do the parts of your aircraft cost against the limit of the RFP, and which step of your building plan delays all the others?
- Which sample will you test before you cut the final parts, and what load must it carry?
- Does your weight build-up include every onboard component with its mass, coordinates, and data source, and which rows remain estimates?
- How do your built-up total mass and empty weight fraction compare with your Chapter 3 estimates, and which weight did your structural load calculations use?
- Have you iterated loads, structural sizing, and the weight build-up until total weight and center of gravity converged?
- Where does your center of gravity lie (in fractions of mean aerodynamic chord) for every RFP flight loading, both with and without payload?
- Does every loading fall within your static-margin band, and how much margin remains to the nearest limit?
- Which estimated components could shift your center of gravity past a limit if their masses deviate, individually or in combination, and when will your team weigh them?
- Did you include component self-inertia, and which coordinate axes and product-of-inertia sign convention does your simulator require?
- Do your principal moments and radii of gyration pass all three consistency checks?
:::

:::{important} Summary
- The weight build-up tabulates every component's mass, coordinates, and source; total mass $M = \sum m_i$ and center of gravity $x_\text{cg} = \sum m_i x_i / M$ are converted to fractions of mean aerodynamic chord and checked against the Chapter 5 static-margin band for every loading.
- A mass error $\Delta m$ at station $x_i$ shifts the center of gravity by $\Delta m\,(x_i - x_\text{cg})/(M + \Delta m)$, so prioritize weighing distant, estimated components first.
- Compare each line with the budget of Chapter 3 and state how each overrun is covered. The same table becomes the bill of materials, and the longest chain of steps sets the day the aircraft is ready.
- Moments of inertia require both point-mass terms and component self-inertia (especially for wing roll inertia); transforming to body axes reverses the signs of $I_{xy}$ and $I_{yz}$ while preserving $I_{xz}$, and the resulting principal moments must be positive and satisfy the triangle inequality.
:::

:::{exercise} For discussion
:label: ex-mass-properties

1. Using [](#eq-mp-shift), calculate the nose ballast placed at $x$ = 0 needed to center the camera-removed loading in the middle of the static-margin band. How does adding that ballast affect the camera-installed loading?
2. Although the camera is the second-heaviest component on board, removing it barely alters the moments of inertia. Explain why based on its location, and estimate how far from the center of gravity it would have to sit to change $I_{yy}$ by 10%.
3. A team computes $I_{xx}$ using point masses alone and enters that value into a flight simulator. For the same aileron deflection, will the simulated aircraft roll faster or slower than the physical aircraft?
4. Suppose a flight simulator defines products of inertia with the minus sign absorbed inside. Which entries of {numref}`tbl-mp-loadings` would require a sign flip, and in which coordinate frame?
5. Rather than sliding the battery, a team shifts the camera tray forward or aft. Which of the two loading configurations shifts, which stays fixed, and how does that behavior differ from relocating the battery?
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

---
title: "8.4 The fuselage, the joints, and the margins"
short_title: 8.4 Fuselage and margins
---

The fuselage carries everything that is not wing or tail. In flight the wing lifts it near its middle while the masses at both ends pull down, so it bends like a beam; on the ground the gear lifts it instead. We find its shear and bending moment in five cases: the pull-up at the {term}`maneuvering speed`, the pull-up at the {term}`dive speed`, full elevator at the dive speed, and the hard landing on three wheels and with the nose wheel clear. Then we size the {term}`keel`, check three joints, and collect every margin of the example aircraft. The loads come from pages [8.1](loads-and-vn-diagram.md) to [8.3](landing-gear.md) and the masses from [page 8.6](mass-properties.md).

:::{note} Key takeaways
- The fuselage is a free-free beam: the wing lift, the tail load, the gear reactions, and the inertia loads of its masses balance one another, so the shear and the bending moment must return to zero at the tail.
- Check the pull-up at both $V_A$ and $V_D$, because the tail download grows with the dynamic pressure. Check full elevator at $V_D$ too: it pitches the aircraft and, on a small aircraft, bends the fuselage hardest.
- Size the keel for bending at ultimate load, check it in shear, and check that it fits. A deeper section is lighter, but only if there is room for it.
- Check each joint in the load case of the members it joins, then collect every margin of the aircraft in one table, tightest first.
:::

## The fuselage as a free-free beam

In flight the fuselage has no support, so it is a {term}`free-free beam`, and its loads balance one another: the wing lift $L_w$ and the wing's pitching moment $M_{ac}$ at the wing mount, the tail load $L_t$ at the tail, and an {term}`inertia load <Inertia load>` $-n m_i g$ at every mass $m_i$, at the {term}`load factor` $n$, as in every flight load case (Raymer, 2018). With $x$ aft from the nose and forces positive up, the shear at a station is the sum of the forces ahead of it, and the bending moment is their moment about the station plus every couple ahead of it:

:::{math}
:label: eq-fm-shear-moment
V(x) = \sum_{x_i < x} F_i, \qquad M(x) = \sum_{x_i < x} F_i\, (x - x_i) + \sum_{x_j < x} C_j
:::

A positive $M$ turns the part ahead of the station nose-up. In the pull-up $M$ is negative: the ends bend down, the keel at the bottom is in compression, and the top is in tension. Both sums reach zero at the tail end; a beam that does not close has a missing load, a wrong sign, or a wrong station.

The fuselage and the gear are sized for the weight build-up of [page 8.6](mass-properties.md): 3.591 kg with the camera, $W$ = 35.231 N, {term}`center of gravity` at $x_{cg}$ = 0.30983 m. The wing and tail loads of pages 8.1 and 8.2 use the Chapter 3 weight, 35.26 N, which is 0.1% heavier. Use one weight per member and say which.

### The masses along the fuselage

{numref}`tbl-fm-mass` lists the 9 heaviest items and lumps the 22 others at their combined center of gravity. An item longer than 0.3 m (the shell, the keel, the glue) is spread over 41 points along its length; the wing's own mass acts at its center of gravity, because the lift also holds up the wing itself.

:::{table} Masses of the example aircraft with the camera, from the weight build-up of page 8.6, and their inertia loads in newtons, positive up: in the pull-up at $n^+$, with full elevator at $V_D$, and in the hard landing on three wheels at the {term}`landing load factor` $n_L$. A range of stations means the item is spread along that length.
:label: tbl-fm-mass

| Item | Mass, g | Station $x$, m | Pull-up, N | Full elevator, N | Landing, N |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wing panels | 760.0 | 0.334 | −28.33 | −3.39 | −30.46 |
| Camera | 700.0 | 0.277 | −26.09 | −12.04 | −28.06 |
| Fuselage, front | 430.0 | 0.000 to 0.500 | −16.03 | −10.01 | −17.24 |
| Battery | 326.0 | 0.154 | −12.15 | −14.63 | −13.07 |
| Motor | 170.0 | 0.035 | −6.34 | −12.18 | −6.81 |
| Fuselage, tailcone | 160.0 | 0.500 to 1.050 | −5.96 | 15.17 | −6.41 |
| Keel | 143.9 | 0.062 to 0.950 | −5.36 | 4.94 | −5.77 |
| Main gear | 121.1 | 0.400 | −4.52 | 1.27 | −4.86 |
| Hardware and glue | 100.0 | 0.000 to 0.600 | −3.73 | −1.20 | −4.01 |
| 22 other items | 680.3 | 0.333 | −25.36 | −3.17 | −27.27 |
| Total | 3,591.3 | | −133.88 | −35.23 | −143.96 |

:::

## The pull-up at $V_A$ and at $V_D$

The positive limit load factor, $n^+$ = 3.8, holds from $V_A$ = 22.31 m/s to $V_D$ = 42.625 m/s ([page 8.1](loads-and-vn-diagram.md)), so the inertia loads are the same at every speed on that line. What changes is the pitching moment of the wing,

:::{math}
:label: eq-fm-mac
M_{ac} = q S \bar c\, C_{m_0}
:::

and with it the {term}`balance load` $L_t$, the tail load that holds the aircraft in pitch. Taking moments about the center of gravity, with the wing lift at the aerodynamic center $x_{ac}$ and the tail load at $x_t$ ([page 8.2](wing-and-tail.md)),

:::{math}
:label: eq-fm-balance
L_t = \frac{n W (x_{cg} - x_{ac}) + M_{ac}}{x_t - x_{ac}}, \qquad L_w = n W - L_t
:::

At $V_D$, with $q$ = 1,112.85 Pa, the wing area 0.314 m², the {term}`mean aerodynamic chord` 0.224 m, and $C_{m_0}$ = −0.08:

:::{math}
\begin{aligned}
M_{ac} &= 1{,}112.85 \times 0.314 \times 0.224 \times (−0.08) = −6.262\ \text{N}{\cdot}\text{m} \qquad \\
nW &= 3.8 \times 35.231 = 133.88\ \text{N} \qquad \\
L_t &= \frac{133.88 \times (0.30983 − 0.300) + (−6.262)}{0.850 − 0.300} = −8.99\ \text{N} \qquad \\
L_w &= 133.88 − (−8.99) = 142.87\ \text{N}
\end{aligned}
:::

Check the balance about the center of gravity, nose-up positive: $142.87 \times 0.00983 + 8.99 \times 0.54017 + (−6.262) = 0.00$ N·m. At $V_D$ the dynamic pressure is 3.65 times that at $V_A$ and the tail download 12.4 times ({numref}`tbl-fm-flight`). Ahead of the wing the two pull-ups are identical; at the wing the moment steps by the couple $M_{ac}$. The largest moment at $V_D$ is 1.46 times that at $V_A$, and with full elevator at $V_D$ it is 1.86 times. A fuselage checked only at $V_A$ is sized for about two thirds of the pull-up's load at $V_D$ and about half of the load that governs.

## Full elevator at $V_D$

[Page 8.2](wing-and-tail.md) sized the horizontal tail for full nose-up elevator at $V_D$, where the tail stalls and its load is capped at $q_D S_t \eta\, C_{L_\text{max},t}$ = 69.21 N. The fuselage carries that load forward. The certification rules call this case a checked maneuver: a sudden aft movement of the pitch control above $V_A$, checked by a forward one before the load factor passes $n^+$. For the nose-up part they pair the pitch acceleration with $n$ = 1.0, not with $n^+$, for the horizontal tail and its supporting structure (Federal Aviation Administration [FAA], 2016, § 23.423).

We take the moment in the pitch-up when the wing lift, at a larger angle of attack, has made up the tail download while the tail is still stalled: then $n$ = 1.0. Earlier, with the wing lift still at its trimmed value, the fuselage is loaded less, so this pairing is conservative. The balance load at 1 g, −10.76 N, plus the elevator increment exceeds the stall cap, so $L_t$ = −69.21 N. Page 8.2 gives −10.75 N for the same balance load because it uses the Chapter 3 weight. The forces balance; the moments about the center of gravity do not (nose-up positive):

:::{math}
\begin{aligned}
L_w &= W - L_t = 35.231 − (−69.21) = 104.44\ \text{N} \qquad \\
M_{cg} &= L_w (x_{cg} - x_{ac}) - L_t (x_t - x_{cg}) + M_{ac} \qquad \\
&= 104.44 \times 0.00983 + 69.21 \times 0.54017 + (−6.262) = 32.15\ \text{N}{\cdot}\text{m}
\end{aligned}
:::

The unbalanced moment pitches the aircraft nose up with the acceleration

:::{math}
:label: eq-fm-pitch
\ddot{\theta} = \frac{M_{cg}}{I_{yy}}, \qquad I_{yy} = \sum_i m_i (x_i - x_{cg})^2
:::

where $I_{yy}$ is the {term}`moment of inertia` in pitch, taken over the beam's own point masses so that their inertia loads balance $M_{cg}$ exactly: 0.14290 kg·m². Page 8.6's $I_{yy}$, 0.1575 kg·m², is 10% larger, because it also counts the heights of the masses and each item's inertia about its own center. With the smaller value the acceleration and the fuselage moment are larger, which is conservative. Then $\ddot{\theta} = 32.15 / 0.14290 = 225.0$ rad/s². A mass ahead of the center of gravity then accelerates up and a mass behind it down, so each point carries

:::{math}
:label: eq-fm-checked
F_i = -m_i g + m_i \ddot{\theta} (x_i - x_{cg}) = -m_i g\, n_i, \qquad n_i = 1 - \frac{\ddot{\theta} (x_i - x_{cg})}{g}
:::

The term $m_i \ddot{\theta} (x_i - x_{cg})$ is negative ahead of the center of gravity, where it adds to the weight, and positive behind it. The local load factor $n_i$ is zero at $x = 0.30983 + 9.81 / 225.0 = 0.353$ m; for the motor and the horizontal tail,

:::{math}
n_\text{motor} = 1 - \frac{225.0 \times (0.035 - 0.30983)}{9.81} = 7.30, \qquad n_\text{tail} = 1 - \frac{225.0 \times (0.86965 - 0.30983)}{9.81} = −11.84
:::

so the motor is loaded at almost twice $n^+$, and the 50 g tail is pushed up with 5.8 N. The full-elevator column of {numref}`tbl-fm-mass` sums to −35.23 N, the weight alone, because the acceleration terms cancel about the center of gravity. The largest moment, −18.437 N·m just behind the wing, is 1.28 times that of the pull-up at $V_D$, so this case governs the keel in bending. Just ahead of the tail the shear is 48.58 N.

The rule's formula for the acceleration gives 4.1 rad/s² at our $V_D$; the tail's design load gives 55 times more, because the aircraft is small. For the same shape, speed, and mass per unit volume, the tail's moment grows with the cube of the size. The pitch inertia, the mass times the square of the {term}`radius of gyration`, grows with the fifth power, so half the size pitches four times harder. To lower this case and the tail case of page 8.2 together, limit the elevator travel at high speed, with a dual rate on the transmitter (a switch that reduces the travel) or a limit in the flight controller.

:::{table} The three flight cases of the example aircraft, in newtons and newton meters. The shear is read just ahead of and just behind the wing, at $x$ = 0.300 m.
:label: tbl-fm-flight

| Quantity | Pull-up at $V_A$ | Pull-up at $V_D$ | Full elevator at $V_D$ |
| --- | ---: | ---: | ---: |
| Load factor $n$ | 3.8 | 3.8 | 1.0 |
| Dynamic pressure $q$, Pa | 304.81 | 1,112.85 | 1,112.85 |
| Wing pitching moment $M_{ac}$ | −1.715 | −6.262 | −6.262 |
| Tail load $L_t$ | −0.72 | −8.99 | −69.21 |
| Wing lift $L_w$ | 134.60 | 142.87 | 104.44 |
| Pitch acceleration $\ddot{\theta}$, rad/s² | 0 | 0 | 225.0 |
| Shear just ahead of the wing | −70.70 | −70.70 | −72.24 |
| Shear just behind the wing | 60.08 | 68.34 | 30.96 |
| Largest bending moment, just behind the wing | −9.907 | −14.454 | −18.437 |

:::

## The hard landing

[Page 8.3](landing-gear.md) lands the aircraft at $n_L$ = 4.086, from a {term}`sink rate` of 0.6 m/s, in two attitudes. The reactions take no credit for wing lift, so together they carry $R = n_L W$ = 143.96 N.

**On three wheels,** every mass pulls down at $n_L$, and the lever rule between the nose wheel at $x_n$ = 0.050 m and the main wheels at $x_m$ = 0.400 m splits $R$:

:::{math}
\begin{aligned}
F_\text{main} &= \frac{143.96 \times (0.30983 − 0.050)}{0.400 − 0.050} = 106.9\ \text{N} \qquad \\
F_n &= \frac{143.96 \times (0.400 − 0.30983)}{0.400 − 0.050} = 37.1\ \text{N}
\end{aligned}
:::

Between the wheels the fuselage sags (a positive moment, 1.772 N·m near $x$ = 0.17 m). The largest moment, −6.138 N·m, is at the main wheels, and the largest shear, −78.97 N, just ahead of them, where the main reaction enters as a point load.

**With the nose wheel clear,** the whole reaction acts at the main wheels, behind the center of gravity, and pitches the aircraft nose down. As with full elevator, the beam's own pitch inertia takes the unbalanced moment:

:::{math}
\begin{aligned}
M_{cg} &= R\, (x_{cg} - x_m) = 143.96 \times (0.30983 − 0.400) = −12.98\ \text{N}{\cdot}\text{m} \qquad \\
\ddot{\theta} &= \frac{M_{cg}}{I_{yy}} = \frac{−12.98}{0.14290} = −90.8\ \text{rad/s}^2
\end{aligned}
:::

Each mass carries $-n_L m_i g + m_i \ddot{\theta} (x_i - x_{cg})$, so the masses ahead of the center of gravity get lighter as the nose drops and those behind it heavier. The largest shear, −96.45 N, is just ahead of the main wheels, and the largest moment, −13.026 N·m, is at them; both are larger than on three wheels, and this landing sets the largest shear of the fuselage.

The spin-up drag of page 8.3, 25% of the reaction or 35.99 N, acts at the ground, below the beam. Moved to the beam's axis, it adds a nose-down couple, and the deceleration of each mass a couple about the axis. The pitch acceleration becomes −150.3 rad/s² and the largest moment −17.47 N·m, at the main wheels, still under the −18.437 N·m of full elevator at $V_D$; the largest shear does not grow.

{numref}`fig-fm-loads` draws three of the load sets, and {numref}`fig-fm-shear-moment` gives the shear and the moment of four.

:::{figure} figures/p84-loads.svg
:label: fig-fm-loads
:width: 80%
:alt: Three horizontal bars represent the fuselage, nose on the left, with pointed blocks for the inertia loads. In the pull-up at the dive speed the blocks point down, a long wing lift pushes up, and a short tail load pushes down. With full elevator a long tail load pushes down, a curved arrow shows the nose-up pitch acceleration, and a framed inset draws the loads behind 0.353 meters ten times larger, all pointing up. In the hard landing on three wheels a short nose wheel arrow and a long main wheel arrow hold the bar up.

The fuselage as a free-free beam, computed. Each pointed block is an inertia load summed over 50 mm, pointing in its direction and drawn to the scale of the reactions; the tail load of the pull-up is drawn longer than its scale. With full elevator the stalled horizontal tail pushes the tailcone down and the aircraft pitches up about its center of gravity (the quartered circle), so the inertia loads grow ahead of it and turn upward behind $x$ = 0.353 m. The gray frame draws those upward loads 10 times larger.
:::

:::{figure} figures/p84-shear-moment.svg
:label: fig-fm-shear-moment
:width: 85%
:alt: Shear and bending moment against the station from nose to tail, in four load cases. The shear is largest, −96.45 newtons, just ahead of the main gear in the landing with the nose wheel clear. The moment is largest, −18.437 newton meters, just behind the wing with full elevator at the dive speed, and every curve returns to zero at the tail.

Shear and bending moment along the fuselage of the example, computed. Full elevator at $V_D$ (black) bends the fuselage hardest, just behind the wing; the hard landing with the nose wheel clear (blue, dashed) gives the largest shear, just ahead of the main gear. The two cases that govern are drawn heavier. Filled markers are the values quoted in the text.
:::

At the tail, every case leaves a residual of 0.000 in N and in N·m.

## The keel

The example's fuselage is a balsa shell, 2 mm thick, with a spruce keel along its bottom from the firewall at $x$ = 0.062 m to $x$ = 0.950 m, 0.888 m long. The keel is let into the shell: the shell is cut along its bottom centerline, the keel's flat underside forms the bottom of the fuselage, and its two lower edges lie on the outer skin. We let the keel carry all the bending and shear, which is conservative. At {term}`ultimate load`, with the {term}`factor of safety` 1.5,

:::{math}
:label: eq-fm-keel
\sigma = \frac{1.5\, M}{Z}, \qquad Z = \frac{b h^2}{6}, \qquad \tau = 1.5 \times \frac{1.5\, V}{b h}
:::

where $Z$ is the {term}`section modulus`, $b$ the width, $h$ the depth, and $1.5\,V/(bh)$ the largest shear stress of a rectangle. The estimated allowables of the spruce are 40 MPa in bending and 5 MPa in shear.

The keel must also fit. At the camera, near the largest moment, the outer skin has the radius $R$ = 60 mm and the underside of the camera tray is $d_\text{tray}$ = 45 mm below the axis ({numref}`fig-fm-keel-section`). With its lower edges on the skin, a strip of width $b$ has the room

:::{math}
:label: eq-fm-room
h_\text{room} = \sqrt{R^2 - (b/2)^2} - d_\text{tray}
:::

for its depth, so a wider strip has less room. For the selected 30 × 12 mm strip, $h_\text{room} = \sqrt{60^2 - 15^2} - 45 = 13.1$ mm, which leaves 1.1 mm under the tray, and $Z = 30 \times 12^2 / 6 = 720$ mm³. The stresses and the {term}`margin of safety` (M.S.) are

:::{math}
\begin{aligned}
\sigma &= \frac{1.5 \times 18.437 \times 1{,}000}{720} = 38.41\ \text{MPa} \qquad \\
\text{M.S.} &= \frac{40}{38.41} - 1 = 0.041 \qquad \\
\tau &= \frac{1.5 \times 1.5 \times 96.45}{30 \times 12} = 0.603\ \text{MPa}
\end{aligned}
:::

with a shear margin of 7.29. {numref}`tbl-fm-keel` repeats the check for each candidate.

:::{table} Keel candidates of the example aircraft, spruce, at ultimate load. The room is the depth available under the camera tray, from {eq}`eq-fm-room`. The bending uses the largest moment (full elevator at $V_D$) and the shear the largest shear (the hard landing with the nose wheel clear).
:label: tbl-fm-keel

| Section, mm | Mass, g | Room, mm | $\sigma$, MPa | M.S. bending | $\tau$, MPa | M.S. shear |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 20 × 12 | 95.9 | 14.2 | 57.61 | −0.306 | 0.904 | 4.53 |
| 24 × 12 | 115.1 | 13.8 | 48.01 | −0.167 | 0.753 | 5.64 |
| 30 × 12 | 143.9 | 13.1 | 38.41 | 0.041 | 0.603 | 7.29 |
| 12 × 20 | 95.9 | 14.7 | 34.57 | 0.157 | 0.904 | 4.53 |

:::

Bending decides the section; every candidate passes in shear. The 2 lighter strips that fit fail in bending, so 30 × 12 is the lightest strip that passes and fits. The 12 × 20 strip has less area, so it is 48.0 g lighter, and it is stronger, because depth enters the section modulus squared: $Z = 12 \times 20^2 / 6 = 800$ mm³ and $\sigma = 1.5 \times 18.437 \times 1{,}000 / 800 = 34.57$ MPa. But it is 20 mm deep, and a 12 mm wide strip has 14.7 mm of room. The keel's 143.9 g is in the weight build-up, so a change of keel moves the center of gravity, and the beam must be rerun.

:::{figure} figures/p84-keel-section.svg
:label: fig-fm-keel-section
:width: 100%
:alt: A cross section of the round fuselage seen from behind, with the camera on a flat tray and the keel let into the bottom of the shell. To the right, four candidates sit in cuts of the shell under a dash-dot line at the underside of the tray: 20 by 12 and 24 by 12 hatched as too weak, 12 by 20 hatched and above the line, too deep, and 30 by 12 shaded as selected, with 13.1 millimeters of room.

The keel of the example at the camera, seen from behind, and the candidates to the same scale, lightest first, computed. The lightest strip that passes in strength, 12 × 20, is too deep for the room under the camera tray. Shaded passes every check; hatched fails one.
:::

## The joints

A joint can fail before the members it connects, so we check each joint at ultimate load in the load case of those members ({numref}`fig-fm-joints`). The allowables, the bolt spacings, and the glue-line height are invented for the example; take yours from a test of the joint as you build it.

:::{figure} figures/p84-joints.svg
:label: fig-fm-joints
:width: 90%
:alt: Three schematic joints side by side. Left, the wing root from the left side with two vertical bolts, the fuselage hanging below, the wing's pitching moment, and a pull on the aft bolt. Middle, the tailcone from behind with the stabilizer through it, half the tail load on each side, and a vertical glue line on each side. Right, the fuselage from behind with a two-bolt plate on each side at the root of a main leg, the leg's moment, and a pull on one bolt.

Schematic. The three joints of the example, each to its own scale: the wing bolts in tension, the tail glue lines in shear, and the bolts of each main leg's plate carrying the leg's root moment as a couple.
:::

**Wing bolts.** The wing is held by 2 nylon bolts on the centerline, 100 mm apart along the chord. The fuselage hangs from the wing, so the bolts share $L_w - nW_\text{wing}$, and the couple $M_{ac}$ adds a pull of $M_{ac}/s$ on one bolt, where $s$ is the bolt spacing. The nose-down couple lifts the trailing edge, so the aft bolt is the worse one, and it carries

:::{math}
:label: eq-fm-bolt
P = 1.5 \left(\frac{L_w - nW_\text{wing}}{2} + \frac{|M_{ac}|}{s}\right)
:::

The wing panels and the {term}`spar <Spar>` weigh 824.7 g ($W_\text{wing}$ = 8.090 N). In the pull-up at $V_D$:

:::{math}
\begin{aligned}
L_w - nW_\text{wing} &= 142.87 - 3.8 \times 8.090 = 112.13\ \text{N} \qquad \\
P &= 1.5 \times \left(\frac{112.13}{2} + \frac{6.262}{0.100}\right) = 178.0\ \text{N} \qquad \\
\text{M.S.} &= \frac{900}{178.0} - 1 = 4.06
\end{aligned}
:::

against an estimated 900 N per bolt. The wing's own weight acts behind the bolts' midpoint and pushes the trailing edge down, so leaving it out of the couple is conservative. The same bolt carries 103.6 N in the pull-up at $V_A$ and 166.2 N with full elevator at $V_D$, where $n$ = 1.0; at $V_D$ the couple is more than half of the bolt load.

**Tail slot.** The horizontal tail passes through a slot in the tailcone on its centerline and is glued where it meets the shell. We take the two glue lines as vertical faces, each 20 mm high along the root chord of 131 mm, so the design tail load of [page 8.2](wing-and-tail.md), $L_t$ = −69.21 N for full elevator at $V_D$, loads them in shear:

:::{math}
\begin{aligned}
\tau &= \frac{1.5 \times 69.21}{2 \times 131 \times 20} = 0.0198\ \text{MPa} \qquad \\
\text{M.S.} &= \frac{1}{0.0198} - 1 = 49.5
\end{aligned}
:::

against an estimated 1 MPa, the shear strength of the balsa beside the glue. Glue lines laid flat, on the top and bottom of the stabilizer, are loaded in peel instead, where glue is weak, and this check does not apply.

**Gear plates.** Each main leg is clamped to its own plywood plate on the side of the fuselage at the leg's root, 30 mm below the axis and 52 mm off the centerline, as on page 8.3. The plate's two bolts, 40 mm apart, react that leg's root moment as a couple. The moment is largest in the hard landing with the nose wheel clear and with spin-up drag, 10.638 N·m from [page 8.3](landing-gear.md):

:::{math}
\begin{aligned}
P &= \frac{1.5 \times 10.638}{0.040} = 399\ \text{N} \qquad \\
\text{M.S.} &= \frac{1{,}500}{399} - 1 = 2.76
\end{aligned}
:::

against an estimated 1,500 N per bolt. A landing on one main wheel puts the same reaction on one leg (FAA, 2016, § 23.483), so this check covers it. Bolt shear, bearing of the bolts in the plywood, and bending of the plate are not checked here; check them on your own joint. The plate passes its load to the keel through the shell and its formers, which this page does not check. Nor does the page check the nose block, the joint that carries the nose leg into the fuselage; size yours for the nose wheel load of the hard landing on three wheels.

## The margins of the whole aircraft

{numref}`tbl-fm-margins` collects every margin of safety of the example aircraft from pages 8.2 to 8.4: 14 rows, one per member and failure mode, each at its governing load case.

:::{table} Margins of safety of the example aircraft, tightest first, at ultimate load (factor of safety 1.5). The wing and the tail use the Chapter 3 weight; the fuselage and the gear use the weight build-up of page 8.6.
:label: tbl-fm-margins

| Member | Section | Load case | Failure mode | M.S. |
| --- | --- | --- | --- | ---: |
| Wing spar | carbon tube 10 × 8 mm | pull-up at $V_D$ | bending | 0.028 |
| Keel | spruce 30 × 12 mm | full elevator at $V_D$ | bending | 0.041 |
| Main leg | music wire 5 mm | hard landing, nose wheel clear, with spin-up drag | bending, yield | 0.154 |
| Wing spar | carbon tube 10 × 8 mm | pull-up at $V_D$ | torsion with transverse shear | 0.250 |
| Fin spar | carbon tube 6 × 4 mm | full rudder at $V_D$ | bending | 0.747 |
| Horizontal tail spar | carbon tube 6 × 4 mm | full elevator at $V_D$ | bending | 0.762 |
| Tailcone shell | balsa, 2 mm | full rudder at $V_D$ | torsion with transverse shear | 2.08 |
| Main leg to fuselage | plate bolts | hard landing, nose wheel clear, with spin-up drag | tension | 2.76 |
| Wing to fuselage | nylon bolts | pull-up at $V_D$ | tension | 4.06 |
| Nose leg | music wire 5 mm | hard landing, three wheels, with spin-up drag | bending, yield | 5.23 |
| Keel | spruce 30 × 12 mm | hard landing, nose wheel clear | transverse shear | 7.29 |
| Tailcone shell | balsa, 2 mm | full rudder at $V_D$ | lateral bending | 9.81 |
| Nose leg | music wire 5 mm | hard landing, three wheels | column buckling | 15.1 |
| Horizontal tail to fuselage | glue lines | full elevator at $V_D$ | shear | 49.5 |

:::

- **Every margin is zero or more,** so the example passes in every case it analyzes.
- **The three tightest rows are the members whose lightest passing section sits close to its limit:** the wing spar, the keel, and the main leg.
- **A small margin on an estimated allowable needs a test.** A margin of 0.028 is smaller than the scatter of a wood or a carbon tube allowable; bend-test the spar and the keel, or choose the next section. Where stiffness, handling, or the smallest practical size sets a part, as on the nose leg and the glue lines, a large margin is expected.

## Load cases usually missed

Three cases that break model aircraft are not analyzed in the example.

- **Rolling pull-up.** Full aileron in a pull-up at $V_A$ makes the lift unequal on the two wing halves, so one panel carries more root bending than in the symmetric pull-up; with a spar margin of 0.028, that panel needs its own check. Two bolts on the centerline cannot pass the rolling moment, so the seat of the wing mount carries it in bearing; check its edges too.
- **Wingtip ground handling.** An aircraft carried by one wingtip, or a landing that catches a tip, loads the wing joint with a small force on a lever of half the span, in a direction the flight cases do not.
- **One-wheel and side-load landings.** A landing on one main wheel adds a rolling moment that the fuselage carries in torsion through the shell and the gear plates (FAA, 2016, § 23.483). A landing with drift adds a side force at the wheels.

Nor is the keel checked for buckling, though the pull-up puts it in compression.

:::{admonition} Your RFP
:class: rfp

Assignment A8 applies the methods on this page.

- Which members of your fuselage carry its bending and shear in each load case, and does your beam return to zero at the tail?
- Do the bolts and glue lines of your wing and tail carry their loads in tension and shear or in peel?
- Which loads does the soft-field landing add to your fuselage and gear mount?
- Which joints come apart so the aircraft fits the storage box, and does each keep its margin after many assemblies?
- What is your margin table, tightest first, and which allowables in it are estimates you will test?
:::

:::{important} Summary
- Treat the fuselage as a free-free beam loaded by its masses and by the wing and tail or the gear; the shear and the moment must return to zero at the tail.
- Check the pull-up at $V_A$ and $V_D$, full elevator at $V_D$, and the landing with the nose wheel clear, where a pitch acceleration adds inertia loads that grow with the distance from the center of gravity. Size the keel for the largest moment, check it in shear, and check that it fits.
- Check every joint in the load case of the members it joins, collect every margin in one table, tightest first, and test the small margins that rest on estimates.
:::

:::{exercise} For discussion
:label: ex-fuselage-margins

1. Your shear curve ends at 2 N at the tail but your moment curve ends at zero (invented values). Which of the three mistakes named on this page can produce that pattern, and where along the fuselage would you look?
2. Your team wants the lighter 12 × 20 keel. Which layout changes would make room for it, and what does each cost?
3. How far apart must the wing bolts be for the couple term to fall below the lift share in the pull-up at $V_D$, and what limits the spacing?
4. Your transmitter limits the elevator to half its travel above $V_A$. With that travel at $V_D$, is the tail load still capped by the stall, and which load case then governs the keel?
5. Your stabilizer is glued with flat glue lines on its top and bottom. Sketch a change that puts the glue in shear, and say what it costs in mass and in assembly for the storage box.
:::

## References

- Federal Aviation Administration. (2016). *Airworthiness Standards: Normal, Utility, Acrobatic, and Commuter Category Airplanes*, 14 CFR Part 23, §§ 23.423 and 23.483.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics.

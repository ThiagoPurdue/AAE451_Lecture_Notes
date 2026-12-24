---
title: "8.4 The fuselage, the joints, and the margins"
short_title: 8.4 Fuselage and margins
---

The fuselage connects the wing and empennage while housing the payload, propulsion, avionics, and landing gear. In flight, wing lift supports the fuselage near mid-length while inertial loads at the nose and tail pull downward, bending it like a beam; on the ground, landing-gear reactions replace wing lift. This page computes fuselage shear and bending-moment distributions across five load cases: a pull-up at {term}`maneuvering speed`, a pull-up at {term}`dive speed`, full elevator deflection at dive speed, a three-wheel hard landing, and a main-gear-only hard landing (nose wheel clear). It then sizes the {term}`keel`, verifies three primary joints, and assembles a complete margin table for the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) using loads from pages [8.1](loads-and-vn-diagram.md) through [8.3](landing-gear.md) and component masses from [page 8.6](mass-properties.md).

:::{note} Key takeaways
- Model the fuselage as a free-free beam: wing lift, tail loads, gear reactions, and distributed inertial loads are self-equilibrating, so both shear force and bending moment must close to zero at the tail.
- Evaluate pull-up loads at both $V_A$ and $V_D$, because balancing tail download grows with dynamic pressure. Also check full elevator deflection at $V_D$, which induces high pitch acceleration and typically produces the largest fuselage bending moment on small aircraft.
- Size the keel for ultimate bending moment, verify transverse shear strength, and confirm internal clearance; a deeper cross section saves mass only if it fits within the fuselage envelope.
- Check every structural joint under the governing load cases of the members it connects, then compile all aircraft margins into a single summary table ordered from lowest to highest.
:::

## The fuselage as a free-free beam

In flight, the fuselage has no external fixed supports, so it is modeled as a {term}`free-free beam` in dynamic equilibrium: wing lift $L_w$ and wing pitching moment $M_{ac}$ at the wing attachment, tail load $L_t$ at the empennage, and an {term}`inertia load <Inertia load>` $-n m_i g$ at each component mass $m_i$ for {term}`load factor` $n$ (Raymer, 2018). Measuring $x$ aft from the nose with upward forces positive, shear force at any station equals the sum of all forces ahead of it, and bending moment equals their moment about that station plus any concentrated couples ahead of it:

:::{math}
:label: eq-fm-shear-moment
V(x) = \sum_{x_i < x} F_i, \qquad M(x) = \sum_{x_i < x} F_i\, (x - x_i) + \sum_{x_j < x} C_j
:::

A positive bending moment $M$ tends to rotate the forward fuselage section nose-up (sagging). During a positive pull-up, $M$ is negative (hogging): the nose and tail droop downward, placing the bottom keel in compression and the upper fuselage in tension. Both sums must return to zero at the aft end; any nonzero residual indicates a missing load, sign error, or station mismatch.

Fuselage and landing-gear loads use the detailed weight build-up from [page 8.6](mass-properties.md): 3.591 kg with the camera installed ($W$ = 35.231 N), with the {term}`center of gravity` at $x_{cg}$ = 0.30983 m. By contrast, wing and tail analyses on pages 8.1 and 8.2 used the Chapter 3 estimate of 35.26 N (0.1% heavier). Keep weight assumptions consistent for each structural member and document which value is used.

### The masses along the fuselage

{numref}`tbl-fm-mass` lists the 9 heaviest components individually and groups the remaining 22 items at their combined center of gravity. Any component longer than 0.3 m (fuselage shell, keel, and hardware/glue) is distributed across 41 equally spaced stations along its length; wing mass acts at its own center of gravity, since wing lift supports the wing's own weight as well as the fuselage.

:::{table} Component masses for the example aircraft (camera installed, from page 8.6) and their corresponding inertial loads in newtons (positive upward) for the pull-up at $n^+$, full elevator at $V_D$, and three-wheel hard landing at {term}`landing load factor` $n_L$. Station ranges indicate items distributed uniformly along that length.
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

The positive limit load factor, $n^+$ = 3.8, applies across the upper flight envelope from $V_A$ = 22.31 m/s to $V_D$ = 42.625 m/s ([page 8.1](loads-and-vn-diagram.md)), so inertial loads remain identical at every speed in between. What changes with airspeed is the wing pitching moment,

:::{math}
:label: eq-fm-mac
M_{ac} = q S \bar c\, C_{m_0}
:::

along with the {term}`balance load` $L_t$ required at the tail to trim the aircraft in pitch. Taking moments about the center of gravity, with wing lift at aerodynamic center $x_{ac}$ and tail load at $x_t$ ([page 8.2](wing-and-tail.md)),

:::{math}
:label: eq-fm-balance
L_t = \frac{n W (x_{cg} - x_{ac}) + M_{ac}}{x_t - x_{ac}}, \qquad L_w = n W - L_t
:::

At $V_D$, using $q$ = 1,112.85 Pa, wing area 0.314 m², {term}`mean aerodynamic chord` 0.224 m, and $C_{m_0}$ = −0.08:

:::{math}
\begin{aligned}
M_{ac} &= 1{,}112.85 \times 0.314 \times 0.224 \times (−0.08) = −6.262\ \text{N}{\cdot}\text{m} \qquad \\
nW &= 3.8 \times 35.231 = 133.88\ \text{N} \qquad \\
L_t &= \frac{133.88 \times (0.30983 − 0.300) + (−6.262)}{0.850 − 0.300} = −8.99\ \text{N} \qquad \\
L_w &= 133.88 − (−8.99) = 142.87\ \text{N}
\end{aligned}
:::

Verifying pitch equilibrium about the center of gravity (nose-up positive): $142.87 \times 0.00983 + 8.99 \times 0.54017 + (−6.262) = 0.00$ N·m. At $V_D$, dynamic pressure is 3.65 times higher than at $V_A$, multiplying tail download by 12.4 ({numref}`tbl-fm-flight`). Forward of the wing, both pull-up distributions are identical; at the wing station, the bending moment jumps by $M_{ac}$. Peak bending moment at $V_D$ reaches 1.46 times the $V_A$ value, and full elevator at $V_D$ pushes it to 1.86 times. Checking the fuselage only at $V_A$ would capture roughly two-thirds of the $V_D$ pull-up moment and only about half of the governing bending load.

## Full elevator at $V_D$

[Page 8.2](wing-and-tail.md) sized the horizontal tail for full nose-up elevator at $V_D$, where tail stall caps the aerodynamic load at $q_D S_t \eta\, C_{L_\text{max},t}$ = 69.21 N. The fuselage must react that load forward to the wing. Certification rules classify this condition as a checked maneuver: an abrupt aft pitch input above $V_A$, arrested by a forward input before load factor exceeds $n^+$. For the nose-up phase, Part 23 pairs the resulting pitch acceleration with a 1 g load factor ($n$ = 1.0) rather than $n^+$ when sizing the horizontal tail and its supporting structure (Federal Aviation Administration [FAA], 2016, § 23.423).

The load case is evaluated at the instant during pitch-up when increasing wing angle of attack has raised wing lift enough to offset the tail download while the tail remains stalled, maintaining $n$ = 1.0. Earlier in the maneuver, while wing lift is still at its trimmed value, fuselage loading is lower, so this instant is conservative. Because the 1 g balance load (−10.76 N) plus the elevator increment exceeds the stall cap, the tail load is set to $L_t$ = −69.21 N (page 8.2 reports −10.75 N for this balance load using the Chapter 3 weight). Vertical forces are in equilibrium, leaving a net unbalanced pitching moment about the center of gravity (nose-up positive):

:::{math}
\begin{aligned}
L_w &= W - L_t = 35.231 − (−69.21) = 104.44\ \text{N} \qquad \\
M_{cg} &= L_w (x_{cg} - x_{ac}) - L_t (x_t - x_{cg}) + M_{ac} \qquad \\
&= 104.44 \times 0.00983 + 69.21 \times 0.54017 + (−6.262) = 32.15\ \text{N}{\cdot}\text{m}
\end{aligned}
:::

This unbalanced moment produces a nose-up pitch acceleration of

:::{math}
:label: eq-fm-pitch
\ddot{\theta} = \frac{M_{cg}}{I_{yy}}, \qquad I_{yy} = \sum_i m_i (x_i - x_{cg})^2
:::

where $I_{yy}$ is the pitch {term}`moment of inertia`, computed from the longitudinal beam masses alone so their inertial reactions balance $M_{cg}$ exactly, giving 0.14290 kg·m². The full three-dimensional $I_{yy}$ from page 8.6 (0.1575 kg·m²) is 10% larger because it includes vertical offsets and each component's self-inertia; using the smaller longitudinal value produces higher pitch acceleration and larger bending moments, which is conservative. With $\ddot{\theta} = 32.15 / 0.14290 = 225.0$ rad/s², components forward of the center of gravity accelerate upward while aft components accelerate downward, so each mass experiences a combined inertial force of

:::{math}
:label: eq-fm-checked
F_i = -m_i g + m_i \ddot{\theta} (x_i - x_{cg}) = -m_i g\, n_i, \qquad n_i = 1 - \frac{\ddot{\theta} (x_i - x_{cg})}{g}
:::

The rotational term $m_i \ddot{\theta} (x_i - x_{cg})$ is negative forward of the center of gravity, adding to weight, and positive aft of it. Local load factor $n_i$ passes through zero at $x = 0.30983 + 9.81 / 225.0 = 0.353$ m; evaluating it at the motor and horizontal tail gives

:::{math}
n_\text{motor} = 1 - \frac{225.0 \times (0.035 - 0.30983)}{9.81} = 7.30, \qquad n_\text{tail} = 1 - \frac{225.0 \times (0.86965 - 0.30983)}{9.81} = −11.84
:::

As a result, the motor experiences nearly twice $n^+$, while the 50 g horizontal tail experiences an upward inertial force of 5.8 N. In {numref}`tbl-fm-mass`, the full-elevator inertial loads sum to −35.23 N (aircraft weight alone) because the pitch-acceleration terms sum to zero about the center of gravity. Peak bending moment reaches −18.437 N·m just aft of the wing, 1.28 times the $V_D$ pull-up moment, making this the governing bending case for the keel; shear just ahead of the tail is 48.58 N.

The Part 23 empirical formula predicts a pitch acceleration of only 4.1 rad/s² at the example's $V_D$, whereas the stalled tail load produces 55 times more because of scale effects. At constant geometry, airspeed, and density, aerodynamic tail moment scales with length cubed, while pitch inertia (mass times the square of the {term}`radius of gyration`) scales with the fifth power of length, so halving aircraft size quadruples pitch acceleration. To reduce both this fuselage load and the tail load on page 8.2 simultaneously, restrict elevator travel at high airspeed using a transmitter dual-rate switch or a speed-scheduled flight-controller limit.

:::{table} Flight load cases for the example aircraft (forces in N, moments in N·m). Shear values are evaluated immediately forward and aft of the wing station at $x$ = 0.300 m.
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

[Page 8.3](landing-gear.md) established a {term}`sink rate` of 0.6 m/s and a landing load factor of $n_L$ = 4.086 across two touchdown attitudes. Taking no credit for wing lift, the total ground reaction is $R = n_L W$ = 143.96 N.

**Three-wheel hard landing.** Every component experiences a downward inertial load at $n_L$, and static moment balance between the nose wheel ($x_n$ = 0.050 m) and main wheels ($x_m$ = 0.400 m) divides $R$:

:::{math}
\begin{aligned}
F_\text{main} &= \frac{143.96 \times (0.30983 − 0.050)}{0.400 − 0.050} = 106.9\ \text{N} \qquad \\
F_n &= \frac{143.96 \times (0.400 − 0.30983)}{0.400 − 0.050} = 37.1\ \text{N}
\end{aligned}
:::

Between the nose and main wheels, the fuselage sags to a positive bending moment of 1.772 N·m near $x$ = 0.17 m. Peak bending moment (−6.138 N·m) occurs at the main-wheel station, and peak shear (−78.97 N) occurs immediately forward of the main wheels where the point reaction enters.

**Main-gear-only hard landing (nose wheel clear).** The full ground reaction acts at the main wheels behind the center of gravity, pitching the nose downward. As in the full-elevator case, longitudinal pitch inertia reacts this unbalanced moment:

:::{math}
\begin{aligned}
M_{cg} &= R\, (x_{cg} - x_m) = 143.96 \times (0.30983 − 0.400) = −12.98\ \text{N}{\cdot}\text{m} \qquad \\
\ddot{\theta} &= \frac{M_{cg}}{I_{yy}} = \frac{−12.98}{0.14290} = −90.8\ \text{rad/s}^2
\end{aligned}
:::

Each component carries an inertial load of $-n_L m_i g + m_i \ddot{\theta} (x_i - x_{cg})$, relieving inertial loads forward of the center of gravity while increasing them aft as the nose pitches down. Peak shear reaches −96.45 N just forward of the main wheels, and peak bending moment reaches −13.026 N·m at the main-wheel station. Both exceed the three-wheel values, making this landing the governing shear case for the fuselage.

Including the 25% spin-up drag from page 8.3 (35.99 N acting at ground level below the fuselage centerline) adds a nose-down pitching couple when transferred to the beam axis, along with longitudinal deceleration couples from off-axis masses. Pitch acceleration increases in magnitude to −150.3 rad/s² and peak bending moment at the main wheels reaches −17.47 N·m, which still stays below the −18.437 N·m peak from full elevator at $V_D$; peak vertical shear is unchanged.

{numref}`fig-fm-loads` illustrates three of these load distributions, and {numref}`fig-fm-shear-moment` compares shear and bending moment across four cases.

:::{figure} figures/p84-loads.svg
:label: fig-fm-loads
:width: 80%
:alt: Three horizontal bars represent the fuselage, nose on the left, with pointed blocks for the inertia loads. In the pull-up at the dive speed the blocks point down, a long wing lift pushes up, and a short tail load pushes down. With full elevator a long tail load pushes down, a curved arrow shows the nose-up pitch acceleration, and a framed inset draws the loads behind 0.353 meters ten times larger, all pointing up. In the hard landing on three wheels a short nose wheel arrow and a long main wheel arrow hold the bar up.

Computed free-body load distributions along the fuselage. Each arrow block represents inertial loads summed over a 50 mm bin, drawn to the same scale as the external reactions (the pull-up tail load is enlarged for clarity). Under full elevator deflection, the stalled horizontal tail drives the tailcone down and pitches the aircraft nose-up about its center of gravity (quartered circle), amplifying downward inertial loads forward and reversing them upward aft of $x$ = 0.353 m (enlarged 10 times in the gray inset).
:::

:::{figure} figures/p84-shear-moment.svg
:label: fig-fm-shear-moment
:width: 85%
:alt: Shear and bending moment against the station from nose to tail, in four load cases. The shear is largest, −96.45 newtons, just ahead of the main gear in the landing with the nose wheel clear. The moment is largest, −18.437 newton meters, just behind the wing with full elevator at the dive speed, and every curve returns to zero at the tail.

Computed fuselage shear and bending-moment diagrams for the example aircraft. Full elevator at $V_D$ (solid black) produces the governing bending moment just aft of the wing, while the main-gear-only hard landing (dashed blue) produces the governing shear just ahead of the main gear. Governing curves are drawn heavier, with filled markers indicating the values quoted in the text.
:::

In all cases, both shear and bending moment close to a residual of 0.000 N and 0.000 N·m at the tail.

## The keel

The example fuselage consists of a 2 mm thick balsa shell stiffened along its bottom by a 0.888 m long spruce keel running from the firewall ($x$ = 0.062 m) to $x$ = 0.950 m. The keel is recessed flush into the bottom of the shell: the skin is slotted along the bottom centerline so the keel's flat underside forms the lower fuselage surface and its lower corners meet the outer skin. The analysis conservatively assumes the keel alone carries all fuselage bending and shear loads, neglecting the balsa skin. At {term}`ultimate load`, with a {term}`factor of safety` of 1.5,

:::{math}
:label: eq-fm-keel
\sigma = \frac{1.5\, M}{Z}, \qquad Z = \frac{b h^2}{6}, \qquad \tau = 1.5 \times \frac{1.5\, V}{b h}
:::

where $Z$ is the {term}`section modulus`, $b$ is width, $h$ is depth, and $1.5\,V/(bh)$ is the peak transverse shear stress in a rectangular section. Estimated spruce allowables are 40 MPa in bending and 5 MPa in shear.

The keel must also fit within the internal fuselage envelope. At the camera bay, near the peak bending moment, the outer skin radius is $R$ = 60 mm and the underside of the camera tray lies $d_\text{tray}$ = 45 mm below the centerline ({numref}`fig-fm-keel-section`). With its lower edges flush with the outer skin, a strip of width $b$ has an available vertical clearance of

:::{math}
:label: eq-fm-room
h_\text{room} = \sqrt{R^2 - (b/2)^2} - d_\text{tray}
:::

leaving less available depth for wider strips. For the selected 30 × 12 mm strip, $h_\text{room} = \sqrt{60^2 - 15^2} - 45 = 13.1$ mm, leaving 1.1 mm of clearance under the tray, with $Z = 30 \times 12^2 / 6 = 720$ mm³. The resulting ultimate stresses and {term}`margin of safety` (M.S.) are

:::{math}
\begin{aligned}
\sigma &= \frac{1.5 \times 18.437 \times 1{,}000}{720} = 38.41\ \text{MPa} \qquad \\
\text{M.S.} &= \frac{40}{38.41} - 1 = 0.041 \qquad \\
\tau &= \frac{1.5 \times 1.5 \times 96.45}{30 \times 12} = 0.603\ \text{MPa}
\end{aligned}
:::

giving a shear margin of 7.29. {numref}`tbl-fm-keel` summarizes this check across all four candidate sections.

:::{table} Spruce keel candidates for the example aircraft at ultimate load. Available depth is the clearance under the camera tray from {eq}`eq-fm-room`. Bending uses the peak moment (full elevator at $V_D$) and shear uses the peak shear (main-gear-only hard landing).
:label: tbl-fm-keel

| Section, mm | Mass, g | Available depth, mm | $\sigma$, MPa | M.S. bending | $\tau$, MPa | M.S. shear |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 20 × 12 | 95.9 | 14.2 | 57.61 | −0.306 | 0.904 | 4.53 |
| 24 × 12 | 115.1 | 13.8 | 48.01 | −0.167 | 0.753 | 5.64 |
| 30 × 12 | 143.9 | 13.1 | 38.41 | 0.041 | 0.603 | 7.29 |
| 12 × 20 | 95.9 | 14.7 | 34.57 | 0.157 | 0.904 | 4.53 |

:::

Bending governs keel sizing, as every candidate passes easily in shear. Because the 2 lighter sections that fit fail in bending, the 30 × 12 mm strip is the lightest candidate that satisfies both strength and clearance constraints. By contrast, the 12 × 20 mm strip has a smaller cross-sectional area, saving 48.0 g while raising strength because section modulus scales with depth squared ($Z = 12 \times 20^2 / 6 = 800$ mm³ and $\sigma = 1.5 \times 18.437 \times 1{,}000 / 800 = 34.57$ MPa). However, its 20 mm depth exceeds the 14.7 mm clearance available for a 12 mm wide strip. Because the 143.9 g keel is included in the weight build-up, changing its section shifts the center of gravity and requires rerunning the beam analysis.

:::{figure} figures/p84-keel-section.svg
:label: fig-fm-keel-section
:width: 100%
:alt: A cross section of the round fuselage seen from behind, with the camera on a flat tray and the keel recessed flush into the bottom of the shell. To the right, four candidates sit in slots in the shell under a dash-dot line at the underside of the tray: 20 by 12 and 24 by 12 hatched as too weak, 12 by 20 hatched and above the line, too deep, and 30 by 12 shaded as selected, with 13.1 millimeters of available depth.

Computed fuselage cross section at the camera bay (rear view) alongside the four keel candidates drawn to the same scale, ordered lightest first. The lightest section that meets strength requirements (12 × 20 mm) exceeds the clearance beneath the camera tray. Shaded sections pass all checks; hatched sections fail at least one.
:::

## The joints

Because joints frequently fail before the members they connect, each primary joint is verified at ultimate load under the governing load cases of its connecting members ({numref}`fig-fm-joints`). Joint allowables, bolt spacings, and glue-line height below are representative values for the example; determine your own allowables by testing sample joints built with your actual materials and adhesives.

:::{figure} figures/p84-joints.svg
:label: fig-fm-joints
:width: 90%
:alt: Three schematic joints side by side. Left, the wing root from the left side with two vertical bolts, the fuselage hanging below, the wing's pitching moment, and a pull on the aft bolt. Middle, the tailcone from behind with the stabilizer through it, half the tail load on each side, and a vertical glue line on each side. Right, the fuselage from behind with a two-bolt plate on each side at the root of a main leg, the leg's moment, and a pull on one bolt.

Schematic of the three example joints (not to a common scale): wing-attachment bolts in tension, tailcone glue joints in shear, and main-gear mounting-plate bolts reacting root bending moment as a force couple.
:::

**Wing bolts.** The wing attaches with 2 nylon bolts along the centerline, spaced 100 mm apart chordwise. Since the fuselage hangs from the wing, the bolts share the net lift transfer $L_w - nW_\text{wing}$, while the pitching-moment couple $M_{ac}$ adds a tensile force of $|M_{ac}|/s$ on one bolt, where $s$ is bolt spacing. The nose-down couple tends to lift the trailing edge, making the aft bolt critical with an ultimate tension of

:::{math}
:label: eq-fm-bolt
P = 1.5 \left(\frac{L_w - nW_\text{wing}}{2} + \frac{|M_{ac}|}{s}\right)
:::

The wing panels and {term}`spar <Spar>` have a combined mass of 824.7 g ($W_\text{wing}$ = 8.090 N). In the $V_D$ pull-up:

:::{math}
\begin{aligned}
L_w - nW_\text{wing} &= 142.87 - 3.8 \times 8.090 = 112.13\ \text{N} \qquad \\
P &= 1.5 \times \left(\frac{112.13}{2} + \frac{6.262}{0.100}\right) = 178.0\ \text{N} \qquad \\
\text{M.S.} &= \frac{900}{178.0} - 1 = 4.06
\end{aligned}
:::

compared with an estimated tensile allowable of 900 N per bolt. Because the wing's own center of gravity lies aft of the bolt midpoint, wing weight tends to hold the trailing edge down, making it conservative to omit it from the couple term. For comparison, the same aft bolt carries 103.6 N in the $V_A$ pull-up and 166.2 N under full elevator at $V_D$ ($n$ = 1.0); at $V_D$, the pitching-moment couple accounts for over half the total bolt load.

**Tail slot.** The horizontal stabilizer passes through a slot in the tailcone and is bonded where it meets the fuselage shell. Modeling the two vertical adhesive interfaces as 20 mm tall along the 131 mm root chord, the design tail load from [page 8.2](wing-and-tail.md) ($L_t$ = −69.21 N for full elevator at $V_D$) loads both glue lines in shear:

:::{math}
\begin{aligned}
\tau &= \frac{1.5 \times 69.21}{2 \times 131 \times 20} = 0.0198\ \text{MPa} \qquad \\
\text{M.S.} &= \frac{1}{0.0198} - 1 = 49.5
\end{aligned}
:::

compared with an estimated 1 MPa shear allowable for the adjacent balsa wood. Horizontal glue joints on the top and bottom surfaces of a stabilizer experience peel rather than shear; adhesives perform poorly in peel, so this calculation does not apply to that joint geometry.

**Gear plates.** Each main leg clamps to a plywood mounting plate on the fuselage side at its root, 30 mm below the centerline and 52 mm outboard, matching page 8.3. Two bolts spaced 40 mm apart react the leg's root moment as a force couple. Peak root moment occurs during the main-gear-only hard landing with spin-up drag, reaching 10.638 N·m ([page 8.3](landing-gear.md)):

:::{math}
\begin{aligned}
P &= \frac{1.5 \times 10.638}{0.040} = 399\ \text{N} \qquad \\
\text{M.S.} &= \frac{1{,}500}{399} - 1 = 2.76
\end{aligned}
:::

compared with an estimated 1,500 N tensile allowable per bolt. Because a one-wheel landing puts the same vertical reaction on a single leg (FAA, 2016, § 23.483), this calculation covers that condition as well. Bolt shear, plywood bearing stress, plate bending, and the load path from the plate through the shell and formers into the keel are omitted here and should be checked for your design. Likewise, size your nose-gear mounting block for the nose-wheel loads from the three-wheel hard landing.

## The margins of the whole aircraft

{numref}`tbl-fm-margins` compiles all 14 margins of safety computed for the example aircraft across pages 8.2 through 8.4, listing each member and failure mode under its governing load case.

:::{table} Summary of ultimate margins of safety for the example aircraft (factor of safety 1.5), ordered from lowest to highest. Wing and tail loads use the Chapter 3 weight; fuselage and landing-gear loads use the page 8.6 weight build-up.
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

- **All margins are non-negative,** so the example aircraft satisfies every analyzed load case.
- **The three lowest margins belong to primary load-bearing members sized to their lightest passing sections:** the wing spar, keel, and main landing-gear legs.
- **Small margins based on estimated allowables require coupon or component testing.** A 0.028 margin is smaller than the typical property scatter in wood or off-the-shelf carbon tubing; proof-test the wing spar and keel in bending, or step up to the next standard section. Conversely, large margins are expected wherever stiffness, handling loads, or minimum practical gauge dictate dimensions, as in the nose leg and tail glue lines.

## Load cases usually missed

Three failure-inducing load cases commonly encountered on small aircraft are omitted from the example above:

- **Rolling pull-up.** Full aileron deflection during a pull-up at $V_A$ creates asymmetric lift across the span, increasing root bending on one wing panel above the symmetric pull-up value; with a symmetric spar margin of only 0.028, this asymmetric case deserves its own check. Because two centerline bolts cannot react rolling moment, the wing-saddle edges carry it in bearing and should also be verified.
- **Wingtip ground handling.** Lifting the aircraft by a wingtip or catching a tip during landing applies a modest force across a half-span moment arm, loading the wing-to-fuselage joint in directions not covered by flight cases.
- **One-wheel and side-load landings.** Touching down on a single main wheel introduces a rolling moment that the fuselage must resist in torsion through the shell and mounting plates (FAA, 2016, § 23.483), while a crosswind or crabbed touchdown adds lateral side loads at the wheels.

The keel has also not been checked for compression buckling, even though positive pull-ups load its lower edge in compression.

:::{admonition} Your RFP
:class: rfp

Assignment A8 applies the methods on this page.

- Which structural members in your fuselage carry bending and shear in each load case, and do your shear and moment diagrams close to zero at the tail?
- Are your wing and tail fasteners and adhesive joints loaded in tension and shear, or are any loaded in peel?
- What additional loads does a soft-field landing impose on your fuselage and gear mounts?
- Which joints disassemble to fit the storage box, and does each retain its structural margin after repeated assembly?
- What does your aircraft margin table look like (ordered lowest to highest), and which estimated allowables will your team verify by test?
:::

:::{important} Summary
- Model the fuselage as a free-free beam loaded by component inertia alongside wing, tail, or landing-gear reactions; shear and bending moment must close to zero at the tail.
- Check pull-ups at $V_A$ and $V_D$, full elevator at $V_D$, and the main-gear-only hard landing, accounting for pitch-acceleration inertial loads that grow with distance from the center of gravity. Size the keel for peak bending moment, verify shear strength, and confirm internal clearance.
- Verify every joint under the governing load cases of its connecting members, tabulate all margins from lowest to highest, and test any low margin that depends on estimated material allowables.
:::

:::{exercise} For discussion
:label: ex-fuselage-margins

1. Suppose your fuselage shear diagram ends at 2 N at the tail while your bending-moment diagram closes to zero (assumed values). Which of the three beam-modeling errors discussed on this page can produce that pattern, and where along the fuselage would you inspect first?
2. Suppose your team wants to switch to the lighter 12 × 20 mm keel. What internal layout changes would create enough clearance for it, and what trade-offs does each introduce?
3. How far apart must the wing bolts be spaced for the pitching-moment couple term to drop below the lift-transfer term in the $V_D$ pull-up, and what limits maximum bolt spacing?
4. Suppose your transmitter limits elevator deflection to half travel above $V_A$. At $V_D$, is the horizontal tail load still capped by stall, and which load case then governs keel bending?
5. Suppose a horizontal stabilizer is bonded with flat glue joints along its top and bottom skins. Sketch a redesign that places the adhesive in shear, and identify its impact on mass and storage-box disassembly.
:::

## References

- Federal Aviation Administration. (2016). *Airworthiness Standards: Normal, Utility, Acrobatic, and Commuter Category Airplanes*, 14 CFR Part 23, §§ 23.423 and 23.483.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics.

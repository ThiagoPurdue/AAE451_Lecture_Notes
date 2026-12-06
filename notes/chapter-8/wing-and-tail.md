---
title: "8.2 The wing and the tail as beams"
short_title: 8.2 Wing and tail
---

[Page 8.1](loads-and-vn-diagram.md) found the {term}`load factors <Load factor>` and speeds at which the structure must carry its loads. This page turns them into the shear, bending moment, and torque along the wing and tail {term}`spars <Spar>`, and picks for each spar the lightest section that carries them. Each spar is a cantilever beam, fixed at its root and free at its tip.

:::{note} Key takeaways
- For the example, the positive limit at the dive speed governs the wing spar: the balance load on the tail, a download that raises the wing lift, and the torsion both grow with the dynamic pressure.
- Schrenk's approximation takes the spanwise lift as proportional to the mean of the planform chord and the chord of an ellipse of the same area. Integrating from the free tip, where shear, moment, and torque are zero, gives the loads at every station.
- A spar must be strong at ultimate load and stiff at limit load. Carbon and wood are checked in direct stress and in shear separately; choose the lightest candidate that passes every check.
- Full elevator and full rudder at the dive speed load the tails; the stall of a tail surface caps its load when the deflection asks for more lift than the surface can give, as it does for the example's elevator.
:::

## Which point of the envelope governs

The wing spar is checked at five points of the {term}`V-n diagram` ({numref}`fig-wt-points`): the corner at $V_A$ = 22.31 m/s, cruise at 1 g, the positive limit at $V_C$ = 24 m/s and at $V_D$ = 42.625 m/s, the pull-ups at those speeds, and the negative limit at $V_C$. As [page 8.1](loads-and-vn-diagram.md) showed, the load factor $n$ sets the lift and with it the bending, and the dynamic pressure $q$ sets the twisting moment of the airfoil, $q c^2 C_{m_0}$ per unit span. Points 1, 3, and 4 share the same load factor. The {term}`balance load`, a download, grows with $q$, so the wing lift, and with it the bending, is largest at point 4, which also twists the wing most. Point 4 governs.

:::{figure} figures/p82-five-points.svg
:label: fig-wt-points
:alt: A graph of load factor against equivalent airspeed with the shaded envelope of page 8.1 on the same axes. Five filled dots are labeled: 1, the corner at V A on the upper limit; 2, cruise at 1 g, inside the envelope at V C; 3, n plus at V C, just right of point 1; 4, n plus at V D, the right-hand corner; and 5, n minus at V C, on the lower limit. Dotted verticals name V A, V C, and V D along the speed axis.
:width: 85%

The five points of the example envelope where the wing loads are compared, computed. Points 1, 3, and 4 have the same load factor; point 4, at the {term}`dive speed`, bends the wing a little more and twists it most.
:::

The corner at $V_D$ and $n^-$ is not among the five. With the spar on the quarter chord, the torque does not depend on $n$, so that corner has the torque of point 4 and less bending, and point 4 covers it. A spar off the quarter chord adds a torque from the lift that changes sign with $n$, and then that corner must be checked too.

These are symmetric load cases: both halves of the wing carry the same lift. A rolling pull-up loads one half more than the other, and the deflected aileron adds a twisting moment of its own. This course checks the wing spar in the symmetric cases. If your aircraft will roll hard at high speed, check the half that carries more lift with the aileron's added torque, or hold a larger {term}`margin of safety` on the wing spar to cover it. Full aileron at $V_A$ also loads the wing attachment unequally; [page 8.4](fuselage-and-margins.md) lists it among the load cases usually missed and says what to check.

## The wing lift and the balance load

In flight the horizontal tail carries the load that holds the aircraft in pitch equilibrium at the load factor $n$, the balance load $L_t$, positive up. The wing then lifts $L_w = nW - L_t$. Taking moments about the {term}`center of gravity`, with the wing lift at the aerodynamic center $x_\text{ac}$, the balance load at the tail quarter chord $x_t$, and the pitching moment of the wing about its aerodynamic center, $q S \bar c\, C_{m_0}$, gives

:::{math}
:label: eq-wt-balance
L_t = \frac{nW\,(x_\text{cg} - x_\text{ac}) + q S \bar c\, C_{m_0}}{x_t - x_\text{ac}}
:::

The arm is $x_t - x_\text{ac}$, not $x_t - x_\text{cg}$, because the wing lift $nW - L_t$ itself depends on $L_t$; with that wing lift the formula is exact.

The loads of this page use the takeoff weight of page 3.3, $W$ = 35.26 N, and the loaded center of gravity of [page 8.6](mass-properties.md), $x_\text{cg}$ = 0.309835 m, the forward one, which needs the larger download. The wing's aerodynamic center is at 0.3 m and the tail arm $x_t - x_\text{ac}$ is 0.55 m. The wing of [page 5.1](../chapter-5/wing-design.md) has an area of 0.314 m², a {term}`mean aerodynamic chord` of 0.224 m, and the SD7062 airfoil with $C_{m_0}$ = −0.08. At point 4, $nW = 3.8 \times 35.26 = 133.988$ N, and the two moments are

:::{math}
133.988 \times (0.309835 - 0.3) = 1.3178\ \text{N}{\cdot}\text{m}, \qquad 1{,}112.85 \times 0.314 \times 0.224 \times (−0.08) = −6.2619\ \text{N}{\cdot}\text{m}
:::

:::{math}
L_t = \frac{1.3178 − 6.2619}{0.55} = −8.99\ \text{N}, \qquad L_w = 133.988 + 8.99 = 142.978\ \text{N}
:::

The tail pushes down, so at the dive speed the wing lifts 6.7% more than $nW$. The wing's own mass works the other way, and we estimate its size after the root moment below.

## The spanwise lift

To find the shear and bending moment along a beam, we need its load at every station. The lift of a wing is not uniform along its span: it falls to zero at the tip. Lifting-line theory gives the distribution, but for a straight wing without twist a simple approximation is close enough for sizing.

:::{prf:definition} Schrenk's approximation
:label: def-schrenk

**Schrenk's approximation** takes the spanwise distribution of lift as proportional to the mean of the planform chord $c(y)$ and the chord of an ellipse of the same area and span:

$$
c_s(y) = \frac{1}{2}\left[c(y) + \frac{4S}{\pi b}\sqrt{1 - \left(\frac{2y}{b}\right)^2}\,\right]
$$
:::

The planform chord alone would load the tips too much, and the ellipse would load them too little. Schrenk (1940) showed that the mean of the two comes close to the exact distribution for many planforms ({numref}`fig-wt-schrenk`). Washout moves lift inboard and lowers the root bending moment at $n^+$, so leaving it out is conservative there; at $n^-$ it raises the moment, so a wing with washout needs its negative point checked with the twist.

:::{figure} figures/p82-schrenk.svg
:label: fig-wt-schrenk
:alt: A graph of chord against the distance from the centerline, from the root to the tip at 0.715 m. A blue dashed straight line, the planform chord, falls from 0.274 m at the root to 0.164 m at the tip, and a vermilion dotted ellipse of the same area starts slightly higher at the root, crosses the planform line outboard of mid-span, and falls to zero at the tip. A heavy black curve, the Schrenk chord c s, lies midway between the two everywhere and ends at half the tip chord.
:width: 85%

{term}`Schrenk's approximation` for the example wing, computed. The Schrenk chord lies midway between the planform chord and the ellipse, so the tip keeps some load but less than the straight taper would give it.
:::

Each half of the wing carries half the wing lift, so the running load, the lift per unit span, is

:::{math}
:label: eq-wt-running
w(y) = k\, c_s(y), \qquad k = \frac{L_w}{2\int_0^{s} c_s\, dy}
:::

where $s = b/2$ is the semi-span. Twice the integral of the planform chord over the semi-span is the planform area, and the ellipse has the area $S$ by its definition, so the denominator is the mean of the two areas. With the root chord $c_r$ = 0.274 m and the taper ratio $\lambda$ = 0.60 of the example, the planform area is

:::{math}
c_r (1 + \lambda)\, s = 0.274 \times (1 + 0.60) \times 0.715 = 0.313456\ \text{m}^2
:::

slightly less than $S$ = 0.314 m², because page 5.1 rounds both the root chord and the area. At point 4,

:::{math}
2\int_0^{s} c_s\, dy = \frac{0.313456 + 0.314}{2} = 0.313728\ \text{m}^2, \qquad k = \frac{142.978}{0.313728} = 455.74\ \text{N/m}^2
:::

## The wing as a cantilever

With the load known, the shear $V$, the bending moment $M$, and the torque $T$ at the station $y$ are the sums of everything outboard of it:

:::{math}
:label: eq-wt-cantilever
V(y) = \int_y^{s} w\, d\eta, \qquad M(y) = \int_y^{s} V\, d\eta, \qquad T(y) = \int_y^{s} t\, d\eta
:::

where $t$ is the running torque, the torque per unit span. The integration runs from the tip, where nothing is attached: $V(s) = M(s) = T(s) = 0$. This closure condition is why we integrate from the tip: integrating from the root would need the root values, which are the unknowns.

The shear at the root is half the wing lift, $V_0 = L_w/2$:

:::{math}
V_0 = \frac{142.978}{2} = 71.49\ \text{N}
:::

The bending moment at the root is that shear times the spanwise centroid $\bar y$ of the load. Since the Schrenk load is the mean of two loads of nearly equal area, its centroid is very nearly the mean of their centroids: $s(1 + 2\lambda)/[3(1 + \lambda)]$ for the straight taper and $4s/(3\pi)$ for the ellipse. With $\lambda$ = 0.60,

:::{math}
\bar y_t = \frac{0.715 \times (1 + 2 \times 0.60)}{3 \times (1 + 0.60)} = 0.3277\ \text{m}, \qquad \bar y_e = \frac{4 \times 0.715}{3\pi} = 0.3035\ \text{m}
:::

:::{math}
\bar y = \frac{0.3277 + 0.3035}{2} = 0.3156\ \text{m}, \qquad M_0 = 71.49 \times 0.3156 = 22.56\ \text{N}{\cdot}\text{m}
:::

Use this hand check on your own wing before you trust a numerical integration.

**Inertia relief.** In a pull-up the wing's own mass pulls down on it with $n m g$ and relieves part of the bending. The wing panels of page 8.6 weigh 0.760 kg and the spar selected below 0.0647 kg, so $m_w = 0.760 + 0.0647 = 0.825$ kg. Spread along the span like the chord, half of it acts at $\bar y_t$ on each side:

:::{math}
\Delta M_0 = \frac{3.8 \times 0.825 \times 9.81}{2} \times 0.3277 = 5.04\ \text{N}{\cdot}\text{m}
:::

That is 22% of $M_0$. We leave the relief out, which is conservative: the wing is checked for more bending than it carries.

**The torque.** The lift acts on the quarter-chord line, and the airfoil adds a pitching moment about that line. The running torque about the spar is

:::{math}
:label: eq-wt-torque
t(y) = w(y)\, e(y) + q\, c(y)^2\, C_{m_0}
:::

where $e$ is the chordwise distance from the quarter chord to the spar, positive when the spar is aft of the quarter chord, and torque is positive nose up. The example's spar sits on the quarter-chord line, so $e = 0$ and only the airfoil moment twists the wing, nose down since $C_{m_0}$ is negative. The integral of $c^2$ over a straight taper is $s c_r^2 (1 + \lambda + \lambda^2)/3$, so

:::{math}
\int_0^{s} c^2\, dy = \frac{0.715 \times 0.274^2 \times (1 + 0.60 + {0.60}^2)}{3} = 0.03507\ \text{m}^3
:::

:::{math}
T_0 = 1{,}112.85 \times (−0.08) \times 0.03507 = −3.122\ \text{N}{\cdot}\text{m}
:::

at the dive speed. The same product gives −0.990 N·m at $V_C$ and −0.855 N·m at $V_A$. A spar aft of the quarter chord adds the term $w e$: a nose-up torque that grows with the load factor. At $n^+$ it partly cancels the airfoil moment; at $n^-$ it adds to it. Keep the spar on the quarter-chord line when the airfoil allows it, or carry the term through.

{numref}`fig-wt-loads` plots the four quantities along the semi-span and {numref}`tbl-wt-points` lists the balance load and the root values at the five points. The root moments come from the numerical integration of [](#eq-wt-cantilever).

:::{figure} figures/p82-wing-loads.svg
:label: fig-wt-loads
:alt: Four stacked graphs against the distance from the centerline, from 0 to 0.715 m: running load, shear, bending moment, and torque. In each, a black solid curve for point 4, n plus at V D, and a blue dashed curve for point 5, n minus at V C, close to zero at the tip; point 5 lies on the other side of the axis in the first three panels, and both torque curves are negative, nose down. Filled dots mark the root values of point 4 that the page checks: shear 71.49 N, bending moment 22.560 N·m, and torque minus 3.122 N·m.
:width: 85%

Running load, shear, bending moment, and torque along the semi-span of the example wing, computed. Every curve closes to zero at the free tip; bending follows the wing lift, while torque follows the dynamic pressure and is largest at the dive speed.
:::

:::{table} Balance load and root loads of the example wing at the five points of the envelope, at {term}`limit load`. The balance load is negative downward; torque is negative nose down.
:label: tbl-wt-points

| Point | $n$ | $q$, Pa | $L_t$, N | $V_0$, N | $M_0$, N·m | $T_0$, N·m |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Corner at $V_A$ | 3.8 | 304.81 | −0.72 | 67.36 | 21.255 | −0.855 |
| 2 Cruise, 1 g | 1 | 352.80 | −2.98 | 19.12 | 6.034 | −0.990 |
| 3 Positive limit at $V_C$ | 3.8 | 352.80 | −1.21 | 67.60 | 21.333 | −0.990 |
| 4 Positive limit at $V_D$ | 3.8 | 1,112.85 | −8.99 | 71.49 | 22.560 | −3.122 |
| 5 Negative limit at $V_C$ | −1.52 | 352.80 | −4.57 | −24.51 | −7.736 | −0.990 |

:::

## Stresses in a round spar

Three stresses act on the spar section at the root.

- **Bending stress** at the outer fiber, $\sigma_b = M/Z$, where $Z = I/(d_o/2)$ is the {term}`section modulus` of the tube of outer diameter $d_o$.
- **Torsional shear stress**, $\tau_T = T r/J$, where $r$ is the outer radius and $J$ the polar moment of area of the section. For a thin closed wall of thickness $t_w$ enclosing the area $A_m$, $\tau_T = T/(2 t_w A_m)$ ([page 8.5](shear-flow.md); Megson, 2017). It is nearly uniform around a thin wall.
- **Transverse shear stress** from the shear force, about $\tau_V = 2V/A$ for a thin round tube of area $A$. It is largest at the neutral axis, where the bending stress is zero, and there it adds to the torsional shear.

How the stresses combine depends on the material. For an isotropic metal, such as aluminum, combine bending and torsion at the outer fiber into the von Mises stress and compare it with the allowable direct stress:

:::{math}
:label: eq-wt-vm
\sigma_\text{vM} = \sqrt{\sigma_b^2 + 3\tau_T^2}
:::

A carbon tube with its fibers along its length, and wood along the grain, are not isotropic. They are strong along the fibers and much weaker in shear, which the resin or the bond between the fibers carries. Check them in direct stress and in shear separately: $\sigma_b$ against the allowable direct stress, and $\tau_T + \tau_V$ against the allowable shear stress.

For a round tube of outer diameter $d_o$ and inner diameter $d_i$ (a rod has $d_i = 0$):

:::{math}
:label: eq-wt-tube
A = \frac{\pi}{4}\left(d_o^2 - d_i^2\right), \qquad I = \frac{\pi}{64}\left(d_o^4 - d_i^4\right), \qquad Z = \frac{2I}{d_o}, \qquad J = 2I
:::

{numref}`tbl-wt-materials` lists the material values the example uses. Take yours from your supplier's data sheet or from a test of the material you buy: carbon tubes in particular vary widely with the fiber, the layup, and the maker.

:::{table} Material values of the examples of this chapter, round numbers invented for first sizing and set on the low side of typical handbook values. Wood and carbon are checked in direct stress and in shear separately; the metals with von Mises, which uses the direct stress only.
:label: tbl-wt-materials

| Material | $E$, GPa | Allowable direct stress, MPa | Allowable shear stress, MPa | Density, kg/m³ |
| --- | ---: | ---: | ---: | ---: |
| Spruce | 9 | 40 | 5 | 450 |
| Birch plywood | 9 | 30 | 4 | 680 |
| Balsa | 3.5 | 8 | 1 | 160 |
| Aluminum 6061-T6 | 69 | 240 | not used | 2,700 |
| Carbon tube | 110 | 600 | 60 | 1,600 |
| Music wire | 200 | 1,500 | not used | 7,850 |

:::

Each check gives a margin of safety at {term}`ultimate load` by [](#eq-ld-ms) of page 8.1, with $FS$ = 1.5. **Choose the lightest candidate that has a margin of safety of zero or more at ultimate load in every check and meets the stiffness limit at limit load.** A thin wall loaded in compression or shear must also be checked for buckling.

## Selecting the wing spar

We check the 10 × 8 mm carbon tube (outer and inner diameters) at point 4. Its section is

:::{math}
A = \frac{\pi}{4}(10^2 - 8^2) = 28.27\ \text{mm}^2, \qquad I = \frac{\pi}{64}(10^4 - 8^4) = 289.81\ \text{mm}^4
:::

:::{math}
Z = \frac{2 \times 289.81}{10} = 57.962\ \text{mm}^3, \qquad J = 2 \times 289.81 = 579.62\ \text{mm}^4
:::

At ultimate load, with the moment in N·mm (the factor 1000), the bending stress and its margin are

:::{math}
\sigma_b = \frac{1.5 \times 22.560 \times 1000}{57.962} = 583.8\ \text{MPa}, \qquad \text{M.S.} = \frac{600}{583.8} - 1 = 0.028
:::

With the outer radius of 5 mm, the torsional and the transverse shear at the neutral axis are

:::{math}
\tau_T = \frac{1.5 \times 3.122 \times 1000 \times 5}{579.62} = 40.40\ \text{MPa}, \qquad \tau_V = \frac{2 \times 1.5 \times 71.49}{28.27} = 7.59\ \text{MPa}
:::

:::{math}
\tau = 40.40 + 7.59 = 47.99\ \text{MPa}, \qquad \text{M.S.} = \frac{60}{47.99} - 1 = 0.250
:::

Bending governs. The tube's mass over the full wingspan is

:::{math}
m = 1{,}600 \times 28.27 \times 10^{-6} \times 1.43 = 0.0647\ \text{kg}
:::

**Stiffness.** A spar that is strong enough can still bend so far that the wing loses lift at its tips, the ailerons lose authority, or the covering wrinkles. The example limits the tip deflection at limit load to 12% of the semi-span, $0.12 \times 0.715 \times 1000 = 85.8$ mm, a value invented for the example. The deflection comes from integrating $M/EI$ twice from the root, where the slope and the deflection are zero, at the point of largest root moment, point 4. For the 10 × 8 tube, $EI = 110 \times 10^{9} \times 289.81 \times 10^{-12} = 31.88$ N·m², and the tip deflects 84.9 mm, 11.87% of the semi-span.

{numref}`tbl-wt-spar` and {numref}`fig-wt-spar` compare four candidate tubes. Point 4 governs every one of them.

:::{table} Wing spar candidates of the example, carbon tubes over the full wingspan of 1.43 m, lightest first. Stresses and margins at ultimate load at point 4; tip deflection at limit load as a share of the semi-span, against the limit of 12%.
:label: tbl-wt-spar

| Tube, mm | Mass, g | $\sigma_b$, MPa | M.S. bending | $\tau_T + \tau_V$, MPa | M.S. shear | Tip deflection, % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 8 × 6 | 50.3 | 984.8 | −0.391 | 77.90 | −0.230 | 25.03 |
| 10 × 8, selected | 64.7 | 583.8 | 0.028 | 47.99 | 0.250 | 11.87 |
| 12 × 10 | 79.1 | 385.3 | 0.557 | 32.87 | 0.826 | 6.53 |
| 10 × 6 | 115.0 | 396.0 | 0.515 | 31.67 | 0.895 | 8.05 |

:::

:::{figure} figures/p82-spar-selection.svg
:label: fig-wt-spar
:alt: Three bar charts side by side for the four carbon tubes, listed from lightest to heaviest, with the 10 by 8 mm tube labeled selected: bending margin of safety, shear margin of safety, and tip deflection as a percentage of the semi-span. Dash-dot lines mark a margin of zero in the first two charts and the 12% limit in the third. The 8 by 6 mm tube has hatched bars and fails all three checks; the other tubes have shaded bars that pass, and the selected tube, its bars framed by a heavy outline, is close to the limit in bending and in deflection. The values are those of the table above.
:width: 90%

Selection of the example wing spar, computed. Hatched bars fail and shaded bars pass; the heavy outline marks the selected tube, the lightest that passes every check, close to the limit in bending and in stiffness.
:::

The 10 × 8 tube is the lightest that passes every check. The 12 × 10 tube is lighter than the 10 × 6, stiffer, and stronger in bending: diameter buys bending strength and stiffness more cheaply than wall thickness, up to the depth of the airfoil at the spar and the buckling of a thin wall. The selected tube is close to its limit in bending and in stiffness, so any growth in weight or speed needs a new check.

## The horizontal tail: the symmetric case

The tail spars are sized by the largest control deflection at the highest speed. The example's elevator servo reaches full travel at $V_D$ only by spending its design factor ([page 8.1](loads-and-vn-diagram.md)), and the tail is sized for that case anyway. The horizontal tail carries two loads at once: the balance load $L_t$ of [](#eq-wt-balance), and the elevator increment, the lift of a full elevator deflection $\delta_e$:

:::{math}
:label: eq-wt-elevator
\Delta L = q\, S_t\, \eta\, C_{L_\alpha}^{T}\, \tau_e\, \delta_e
:::

Full nose-up elevator is checked from two states: level flight at 1 g, the pairing certification uses for a sudden pitch-up (Federal Aviation Administration [FAA], 2016, § 23.423(b)), and the positive limit $n^+$. The larger download governs. In the example it is level flight: the center of gravity lies aft of the wing's aerodynamic center, so at $n^+$ the larger wing lift ahead of it raises the tail load. The sum cannot exceed what the tail surface can lift before it stalls, $q S_t \eta C_{L_\text{max},t}$. We take $C_{L_\text{max},t}$ = 1.0, an invented value for a tail surface with its control deflected; use section data of your tail airfoil if you have it.

The tail of [page 5.3](../chapter-5/static-stability.md) has $S_t$ = 0.0691 m² and a span of 0.526 m; we take the tail efficiency $\eta$ = 0.90. With the tail lift-curve slope 3.88 per radian of [page 5.1](../chapter-5/wing-design.md), the elevator effectiveness 0.562 of [page 5.4](../chapter-5/trim.md#control-effectiveness), and full elevator, 25° trailing-edge up (0.4363 rad),

:::{math}
C_{L_\alpha}^{T}\, \tau_e\, |\delta_e| = 3.88 \times 0.562 \times 0.4363 = 0.951
:::

At the dive speed in level flight the balance load is

:::{math}
L_t = \frac{35.26 \times (0.309835 - 0.3) − 6.2619}{0.55} = \frac{0.3468 − 6.2619}{0.55} = −10.75\ \text{N}
:::

against −8.99 N at $n^+$, found above, and the elevator adds

:::{math}
\Delta L = −1{,}112.85 \times 0.0691 \times 0.90 \times 0.951 = −65.82\ \text{N}
:::

The sum, −76.57 N, is more than the tail can lift:

:::{math}
q_D S_t \eta\, C_{L_\text{max},t} = 1{,}112.85 \times 0.0691 \times 0.90 \times 1.0 = 69.21\ \text{N}
:::

so the tail stalls and the design load is −69.21 N, downward. The fuselage that carries the tail must carry the same load: [page 8.4](fuselage-and-margins.md) checks the {term}`keel` for it, in level flight at $V_D$ with full elevator, the case that governs the keel. {numref}`tbl-wt-tail` repeats the steps at $V_A$ and $V_C$. Full elevator alone asks for nearly the stall lift coefficient, and the balance load adds the rest ({numref}`fig-wt-cap`). The sum asks the tail for a lift coefficient of $20.52/18.96 = 1.08$ at $V_A$ and $76.57/69.21 = 1.11$ at $V_D$, so the stall caps the tail load at every speed.

:::{table} Horizontal tail load of the example with full elevator (25° trailing-edge up) from level flight, the pairing that governs, in newtons, at limit load. Negative loads are downward.
:label: tbl-wt-tail

| Speed | $q$, Pa | Balance, 1 g | Elevator | Sum | Stall cap | Design load |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $V_A$ | 304.81 | −2.49 | −18.03 | −20.52 | 18.96 | −18.96 |
| $V_C$ | 352.80 | −2.98 | −20.87 | −23.85 | 21.94 | −21.94 |
| $V_D$ | 1,112.85 | −10.75 | −65.82 | −76.57 | 69.21 | −69.21 |

:::

:::{figure} figures/p82-tail-cap.svg
:label: fig-wt-cap
:alt: A graph of the magnitude of the lift coefficient each tail surface is asked for, against equivalent airspeed from 20 to 45 m/s. A dash-dot horizontal line at 1.0 marks the stall of the surface, and the band above it is shaded gray and labeled beyond the stall of the surface, the load is capped. A solid curve for full elevator from level flight, trailing-edge up, runs inside the band from a filled dot at 1.08 at V A to one at 1.11 at V D, and a blue dashed line for full rudder lies at 0.548, well below the stall line. Dotted verticals mark V A, V C, and V D.
:width: 90%

Tail lift coefficient demanded by full control deflection in the example, computed. Full elevator from level flight asks for more than the tail surface can give at every speed, so the stall caps the horizontal tail load; full rudder stays below the stall and is not capped.
:::

Each half of the horizontal tail carries half the load. We assume an elliptical spanwise load, whose centroid lies $4 s_h/(3\pi)$ from the root of a panel of span $s_h$, here 0.263 m. The root moment of each half is

:::{math}
M_h = \frac{4}{3\pi} \times \frac{69.21}{2} \times 0.263 = 3.863\ \text{N}{\cdot}\text{m}
:::

The elevator's hinge moment and the offset of its lift from the spar also twist the tail spar; this page does not check that torsion.

## The vertical tail and the tailcone: the asymmetric case

Full rudder at the dive speed loads the fin sideways. With the fin of [page 5.5](../chapter-5/control-surfaces.md), area 0.0571 m², height $h_v$ = 0.293 m, lift-curve slope 2.09 per radian, and rudder effectiveness 0.601, full rudder of 25° asks for

:::{math}
C_{L_\alpha}^{V}\, \tau_r\, \delta_r = 2.09 \times 0.601 \times 0.4363 = 0.548
:::

below the stall lift coefficient of 1.0, so the cap does not bind. With the same tail efficiency $\eta$, the side load and its cap are

:::{math}
Y_v = 1{,}112.85 \times 0.0571 \times 0.90 \times 0.548 = 31.34\ \text{N}, \qquad Y_\text{cap} = 1{,}112.85 \times 0.0571 \times 0.90 \times 1.0 = 57.19\ \text{N}
:::

With an elliptical load along the fin height, the root moment of the fin spar is

:::{math}
M_v = \frac{4}{3\pi} \times 31.34 \times 0.293 = 3.897\ \text{N}{\cdot}\text{m}
:::

**Selecting the tail spars.** {numref}`tbl-wt-tailspar` checks four carbon sections against both root moments. The 6 × 4 tube is the lightest that passes, with margins of safety of 0.762 in the horizontal tail and 0.747 in the fin. At limit load its tip deflects 10.8 mm in the horizontal tail, 4.1% of the panel span, and 13.6 mm in the fin, 4.6% of its height, well inside the 12% the example allows the wing.

:::{table} Tail spar candidates of the example, carbon, bending at ultimate load. Mass per meter of spar.
:label: tbl-wt-tailspar

| Section, mm | Mass, g/m | $Z$, mm³ | $\sigma$ horizontal, MPa | M.S. horizontal | $\sigma$ fin, MPa | M.S. fin |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| rod 4 | 20.11 | 6.283 | 922.3 | −0.349 | 930.4 | −0.355 |
| tube 6 × 4 | 25.13 | 17.017 | 340.5 | 0.762 | 343.5 | 0.747 |
| rod 5 | 31.42 | 12.272 | 472.2 | 0.271 | 476.3 | 0.260 |
| tube 8 × 6 | 35.19 | 34.361 | 168.6 | 2.559 | 170.1 | 2.527 |

:::

**The tailcone.** The fin's side load passes through the fin root into the tailcone. It acts at the height $z_{cp}$ above the fuselage axis, so it twists the tailcone about that axis, shears it, and bends it sideways ({numref}`fig-wt-asym`). The centroid of an elliptical load lies $4h_v/(3\pi)$ above the fin root, which sits on the fuselage of radius 0.06 m:

:::{math}
z_{cp} = 0.06 + \frac{4 \times 0.293}{3\pi} = 0.1844\ \text{m}, \qquad T = 31.34 \times 0.1844 = 5.779\ \text{N}{\cdot}\text{m}
:::

:::{figure} figures/p82-tail-asym.svg
:label: fig-wt-asym
:alt: A rear view of the tail of the example aircraft. The fuselage is a circle with a thin wall, the horizontal tail a heavy horizontal line through its center, and the fin a thin shaded plate standing on top of the circle, with six arrows under a dashed elliptical envelope pushing on its left side, longest near the root. A heavy arrow from the fin toward the right, labeled resultant side load, Y v equal to 31.34 N, sits at a height z c p equal to 0.1844 m above the horizontal tail. A curved arrow below the fuselage, turning clockwise, is labeled T equal to 5.779 N·m.
:width: 70%

Schematic. The full-rudder load on the example tail, rear view, not to scale: the wall thickness is exaggerated. The side load acts well above the fuselage axis, so the fin twists the tailcone as well as bending it.
:::

We check the shell just aft of the wing, where the wing structure no longer stiffens it, at the trailing edge of the wing root, $x = 0.3 + 0.75 \times 0.274 = 0.5055$ m. The fin's quarter chord is at 0.85 m, so the arm is 0.3445 m and the lateral bending moment there is

:::{math}
M_l = 31.34 \times 0.3445 = 10.80\ \text{N}{\cdot}\text{m}
:::

We place the side load at the fin's quarter chord. The rudder's share acts further aft, which lengthens this arm; carry it there if your bending margin is thin.

The shell is a closed circular tube of balsa, $t_w$ = 2 mm thick, of outer radius 60 mm and mean radius 59 mm. Its enclosed area, its section modulus as a thin ring, and its wall area are

:::{math}
A_m = \pi \times 59^2 = 10{,}936\ \text{mm}^2, \qquad Z_s = \pi \times 59^2 \times 2 = 21{,}872\ \text{mm}^3, \qquad A_\text{ring} = 2\pi \times 59 \times 2 = 741.4\ \text{mm}^2
:::

Balsa is wood, so the shell is checked in shear and in direct stress separately. At ultimate load the torsional shear is uniform around the ring, and the transverse shear of the side load, largest at the top and bottom of the ring, adds to it there:

:::{math}
\tau_T = \frac{1.5 \times 5.779 \times 1000}{2 \times 2 \times 10{,}936} = 0.198\ \text{MPa}, \qquad \tau_V = \frac{2 \times 1.5 \times 31.34}{741.4} = 0.127\ \text{MPa}
:::

:::{math}
\tau = 0.198 + 0.127 = 0.325\ \text{MPa}, \qquad \sigma = \frac{1.5 \times 10.80 \times 1000}{21{,}872} = 0.741\ \text{MPa}
:::

Against the balsa allowables of {numref}`tbl-wt-materials`, 8 MPa direct and 1 MPa in shear, the margin of safety is $1/0.325 - 1 = 2.08$ in shear and $8/0.741 - 1 = 9.8$ in bending. Shear governs. These checks do not cover buckling: a thin wall can buckle in shear or compression at a stress well below its material allowable. If your design relies on a shell, build a short test section and twist it to the ultimate torque.

:::{admonition} Your RFP
:class: rfp

Assignment A8 applies the methods on this page.

- At which points of your V-n diagram do you check the wing, and which one governs your wing spar? Is it the same point for bending and for torsion?
- What balance load does your horizontal tail carry at each point, and how much does it change your wing lift?
- Where does your wing spar sit along the chord, and what torque does the lift add if it is not on the quarter chord?
- What are the root shear, bending moment, and torque of your wing, and does your hand check of the root moment agree with your integration?
- Which material values do you use, where do they come from, and how do you check your spar material in shear?
- Which spar candidates did you compare, which did you select, and what are its margins of safety at ultimate load and its tip deflection at limit load?
- What load does full elevator put on your horizontal tail at $V_D$, and is it capped by the stall of the tail?
- What side load does full rudder put on your fin at $V_D$, and which member carries its torsion and shear into the fuselage?
:::

:::{important} Summary
- The wing spar is a cantilever loaded by Schrenk's lift $w = k c_s(y)$, $k = L_w/(2\int_0^s c_s\,dy)$ with $L_w = nW - L_t$, integrated from the free tip; bending follows $n$ and the balance load, torque follows $q$, so the positive limit at $V_D$ governs.
- Check carbon and wood in direct stress and in shear separately, with the torsional and transverse shear added at the neutral axis; von Mises is for isotropic metals. Take the lightest section with a margin of safety of zero or more at ultimate load in every check that also meets the stiffness limit at limit load.
- The horizontal tail carries the balance load plus the full-elevator increment, from level flight or at $n^+$, whichever is the larger download, capped by the tail's stall; the fin's side load at $V_D$ bends its spar and twists and shears the tailcone.
:::

:::{exercise} For discussion
:label: ex-wing-tail

1. Two wings have the same area, span, and load factor, one rectangular and one tapered. Which one has the larger root bending moment, and why?
2. Your spar must move from the quarter chord to 35% of the chord to clear a servo. Estimate the root torque of the example wing at point 4 and at the corner at $V_D$ and $n^-$, and say which one sizes the shear check of the spar.
3. Your wing airfoil is thinner than the example's at the spar. How does that change the choice among the candidates of {numref}`tbl-wt-spar`?
4. The horizontal tail load of the example is capped at every speed. What would change in the tail spar sizing if a team used a tail airfoil with a higher stall lift coefficient?
5. A team builds the tailcone from a rolled sheet of balsa with one glued seam along its length. What does the seam do to the shell's ability to carry the fin's torsion?
:::

## References

- Federal Aviation Administration. (2016). *Airworthiness Standards: Normal, Utility, Acrobatic, and Commuter Category Airplanes*, 14 CFR Part 23, § 23.423.
- Megson, T. H. G. (2017). *Aircraft Structures for Engineering Students* (6th ed.). Butterworth-Heinemann.
- Schrenk, O. (1940). *A simple approximation method for obtaining the spanwise lift distribution* (Technical Memorandum No. 948). National Advisory Committee for Aeronautics.

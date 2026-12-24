---
title: "8.2 The wing and the tail as beams"
short_title: 8.2 Wing and tail
---

[Page 8.1](loads-and-vn-diagram.md) established the {term}`load factors <Load factor>` and airspeeds bounding the flight envelope. This page converts those flight conditions into shear force, bending moment, and torque distributions along the wing and tail {term}`spars <Spar>`, then selects the lightest cross-section for each spar that satisfies strength and stiffness requirements. Each spar is modeled as a cantilever beam fixed at the root and free at the tip.

:::{note} Key takeaways
- For the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft), the positive limit at dive speed governs the wing spar because both the downward tail balance load (which increases required wing lift) and airfoil torsion scale with dynamic pressure.
- Schrenk's approximation models spanwise lift as proportional to the average of the planform chord and an equal-area elliptical chord distribution. Integrating inboard from the free tip, where shear, moment, and torque are zero, yields internal loads at every station.
- Spars must pass strength checks at ultimate load and deflection limits at limit load. Anisotropic materials (carbon and wood) are checked separately in direct stress and shear; select the lightest candidate passing every check.
- Full elevator and rudder deflections at dive speed govern tail spar loads, with aerodynamic stall capping the surface load whenever a control deflection demands more lift than the airfoil can generate (as occurs for the example elevator).
:::

## Which point of the envelope governs

The wing spar is evaluated at five points on the {term}`V-n diagram` ({numref}`fig-wt-points`): the corner at $V_A$ = 22.31 m/s, 1 g cruise, positive limit pull-ups at $V_C$ = 24 m/s and $V_D$ = 42.625 m/s, and negative limit at $V_C$. As established on [page 8.1](loads-and-vn-diagram.md), load factor $n$ governs wing lift and bending while dynamic pressure $q$ governs section pitching torque ($q c^2 C_{m_0}$ per unit span). Although points 1, 3, and 4 share the same load factor, the downward tail {term}`balance load` grows with $q$, so required wing lift, bending moment, and torsional moment all peak at point 4.

:::{figure} figures/p82-five-points.svg
:label: fig-wt-points
:alt: A graph of load factor against equivalent airspeed with the shaded envelope of page 8.1 on the same axes. Five filled dots are labeled: 1, the corner at V A on the upper limit; 2, cruise at 1 g, inside the envelope at V C; 3, n plus at V C, just right of point 1; 4, n plus at V D, the right-hand corner; and 5, n minus at V C, on the lower limit. Dotted verticals name V A, V C, and V D along the speed axis.
:width: 85%

Five V-n envelope points evaluated for the example wing. Points 1, 3, and 4 share the same load factor, but point 4 at {term}`dive speed` produces both the highest bending moment and the highest torsion.
:::

The ($V_D$, $n^-$) corner is omitted here because placing the spar on the quarter-chord line makes torque independent of $n$, so that corner has the same torque as point 4 with lower bending. If your spar sits off the quarter chord, lift introduces a torque term that reverses sign with $n$, requiring you to check ($V_D$, $n^-$) as well.

These five cases represent symmetric flight where both wing halves carry equal lift. A rolling pull-up loads one wing more heavily and adds aileron-induced torsion. This course sizes the wing spar using symmetric cases; if your aircraft will roll aggressively at high speed, analyze the higher-loaded wing half with aileron torsion included or keep extra {term}`margin of safety` on the wing spar. Full aileron at $V_A$ also introduces asymmetric wing-root loads, addressed on [page 8.4](fuselage-and-margins.md).

## The wing lift and the balance load

In pitch equilibrium at load factor $n$, the horizontal tail supplies a balance load $L_t$ (positive upward), so the wing carries $L_w = nW - L_t$. Summing moments about the {term}`center of gravity`, with wing lift acting at aerodynamic center $x_\text{ac}$, tail load at tail quarter chord $x_t$, and wing zero-lift pitching moment $q S \bar c\, C_{m_0}$, yields

:::{math}
:label: eq-wt-balance
L_t = \frac{nW\,(x_\text{cg} - x_\text{ac}) + q S \bar c\, C_{m_0}}{x_t - x_\text{ac}}
:::

The denominator is $x_t - x_\text{ac}$ rather than $x_t - x_\text{cg}$ because wing lift $nW - L_t$ itself contains $L_t$; with that substitution, the relation is exact.

Using the conceptual takeoff weight $W$ = 35.26 N (page 3.3) and the forward loaded CG $x_\text{cg}$ = 0.309835 m ([page 8.6](mass-properties.md), which demands the larger download), with wing aerodynamic center at 0.3 m, tail arm $x_t - x_\text{ac}$ = 0.55 m, wing area 0.314 m², {term}`mean aerodynamic chord` 0.224 m, and SD7062 pitching moment $C_{m_0}$ = −0.08 ([page 5.1](../chapter-5/wing-design.md)), point 4 gives $nW = 3.8 \times 35.26 = 133.988$ N and

:::{math}
133.988 \times (0.309835 - 0.3) = 1.3178\ \text{N}{\cdot}\text{m}, \qquad 1{,}112.85 \times 0.314 \times 0.224 \times (−0.08) = −6.2619\ \text{N}{\cdot}\text{m}
:::

:::{math}
L_t = \frac{1.3178 − 6.2619}{0.55} = −8.99\ \text{N}, \qquad L_w = 133.988 + 8.99 = 142.978\ \text{N}
:::

Because the tail pushes downward, the wing must generate 6.7% more lift than $nW$ at dive speed. Wing self-weight acts in the opposite direction to relieve bending, as estimated after the root moment below.

## The spanwise lift

Computing shear and bending distributions along a wing requires knowing lift per unit span at every station. Lift is not uniform across the span; it drops toward zero at the tips. While lifting-line theory solves this exactly, a simple geometric approximation is sufficiently accurate for straight, untwisted wings during preliminary sizing.

:::{prf:definition} Schrenk's approximation
:label: def-schrenk

**Schrenk's approximation** takes spanwise lift to be proportional to the average of the local planform chord $c(y)$ and an equal-area, equal-span elliptical chord distribution:

$$
c_s(y) = \frac{1}{2}\left[c(y) + \frac{4S}{\pi b}\sqrt{1 - \left(\frac{2y}{b}\right)^2}\,\right]
$$
:::

Using the planform chord alone overpredicts tip loading, while an ellipse alone underpredicts it for lightly tapered wings; Schrenk (1940) showed that their average closely approximates exact spanwise lift for conventional planforms ({numref}`fig-wt-schrenk`). Because washout shifts lift inboard and reduces root bending at $n^+$, omitting twist is conservative for positive maneuvers, though wings with washout should include twist when checking $n^-$.

:::{figure} figures/p82-schrenk.svg
:label: fig-wt-schrenk
:alt: A graph of chord against the distance from the centerline, from the root to the tip at 0.715 m. A blue dashed straight line, the planform chord, falls from 0.274 m at the root to 0.164 m at the tip, and a vermilion dotted ellipse of the same area starts slightly higher at the root, crosses the planform line outboard of mid-span, and falls to zero at the tip. A heavy black curve, the Schrenk chord c s, lies midway between the two everywhere and ends at half the tip chord.
:width: 85%

{term}`Schrenk's approximation` for the example wing. Averaging the tapered planform chord and equal-area ellipse shifts lift inboard relative to a purely geometric distribution.
:::

Each wing half carries half the total wing lift, giving running load (lift per unit span)

:::{math}
:label: eq-wt-running
w(y) = k\, c_s(y), \qquad k = \frac{L_w}{2\int_0^{s} c_s\, dy}
:::

where $s = b/2$ is the semi-span. Since twice the semi-span integral of $c(y)$ equals planform area and the ellipse integrates to $S$, the denominator is the average of the two areas. With root chord $c_r$ = 0.274 m and taper ratio $\lambda$ = 0.60, trapezoidal planform area is

:::{math}
c_r (1 + \lambda)\, s = 0.274 \times (1 + 0.60) \times 0.715 = 0.313456\ \text{m}^2
:::

slightly below $S$ = 0.314 m² due to rounding on page 5.1. At point 4,

:::{math}
2\int_0^{s} c_s\, dy = \frac{0.313456 + 0.314}{2} = 0.313728\ \text{m}^2, \qquad k = \frac{142.978}{0.313728} = 455.74\ \text{N/m}^2
:::

## The wing as a cantilever

Integrating the distributed loads inboard from the free tip yields shear $V$, bending moment $M$, and torque $T$ at any spanwise station $y$:

:::{math}
:label: eq-wt-cantilever
V(y) = \int_y^{s} w\, d\eta, \qquad M(y) = \int_y^{s} V\, d\eta, \qquad T(y) = \int_y^{s} t\, d\eta
:::

where $t$ is running torque per unit span. Integrating from the free tip takes advantage of the known zero boundary conditions $V(s) = M(s) = T(s) = 0$ without needing the unknown root reactions beforehand.

Root shear equals half the wing lift, $V_0 = L_w/2$:

:::{math}
V_0 = \frac{142.978}{2} = 71.49\ \text{N}
:::

Root bending moment equals root shear multiplied by the spanwise lift centroid $\bar y$. Because the Schrenk distribution averages two nearly equal-area shapes, its centroid is closely approximated by averaging the trapezoidal centroid $s(1 + 2\lambda)/[3(1 + \lambda)]$ and elliptical centroid $4s/(3\pi)$. For $\lambda$ = 0.60,

:::{math}
\bar y_t = \frac{0.715 \times (1 + 2 \times 0.60)}{3 \times (1 + 0.60)} = 0.3277\ \text{m}, \qquad \bar y_e = \frac{4 \times 0.715}{3\pi} = 0.3035\ \text{m}
:::

:::{math}
\bar y = \frac{0.3277 + 0.3035}{2} = 0.3156\ \text{m}, \qquad M_0 = 71.49 \times 0.3156 = 22.56\ \text{N}{\cdot}\text{m}
:::

Always perform this closed-form hand check to validate numerical integration on your own wing.

**Inertia relief.** During a pull-up, wing self-weight pulls downward with force $n m_w g$, partially relieving root bending. Combining the 0.760 kg wing panels (page 8.6) with the 0.0647 kg spar selected below gives $m_w = 0.760 + 0.0647 = 0.825$ kg. Distributed proportionally to chord, half acts at $\bar y_t$ on each wing panel:

:::{math}
\Delta M_0 = \frac{3.8 \times 0.825 \times 9.81}{2} \times 0.3277 = 5.04\ \text{N}{\cdot}\text{m}
:::

Although inertia relief reduces bending by 22%, omitting it is conservative and simplifies preliminary sizing.

**Wing torque.** Lift acts along the quarter-chord line alongside the airfoil zero-lift pitching moment, producing running torque about the spar:

:::{math}
:label: eq-wt-torque
t(y) = w(y)\, e(y) + q\, c(y)^2\, C_{m_0}
:::

where $e$ is the chordwise offset from quarter chord to spar (positive when the spar is aft of quarter chord) and nose-up torque is positive. Because the example spar sits on the quarter-chord line ($e = 0$), only airfoil pitching moment twists the wing (nose down for negative $C_{m_0}$). Integrating $c^2$ over a linear taper gives $s c_r^2 (1 + \lambda + \lambda^2)/3$:

:::{math}
\int_0^{s} c^2\, dy = \frac{0.715 \times 0.274^2 \times (1 + 0.60 + {0.60}^2)}{3} = 0.03507\ \text{m}^3
:::

:::{math}
T_0 = 1{,}112.85 \times (−0.08) \times 0.03507 = −3.122\ \text{N}{\cdot}\text{m}
:::

at dive speed, compared with −0.990 N·m at $V_C$ and −0.855 N·m at $V_A$. Moving the spar aft of quarter chord introduces $w e$, a nose-up torque that partially cancels negative $C_{m_0}$ at $n^+$ but adds to it at $n^-$. Place the spar on the quarter chord where airfoil depth allows, or retain the $w e$ term across all load cases.

{numref}`fig-wt-loads` plots spanwise distributions along the semi-span, and {numref}`tbl-wt-points` lists numerically integrated root loads across all five envelope points.

:::{figure} figures/p82-wing-loads.svg
:label: fig-wt-loads
:alt: Four stacked graphs against the distance from the centerline, from 0 to 0.715 m: running load, shear, bending moment, and torque. In each, a black solid curve for point 4, n plus at V D, and a blue dashed curve for point 5, n minus at V C, close to zero at the tip; point 5 lies on the other side of the axis in the first three panels, and both torque curves are negative, nose down. Filled dots mark the root values of point 4 that the page checks: shear 71.49 N, bending moment 22.560 N·m, and torque minus 3.122 N·m.
:width: 85%

Spanwise running load, shear, bending moment, and torque along the example wing semi-span. All curves close to zero at the free tip; bending peaks with wing lift and torque peaks with dynamic pressure at dive speed.
:::

:::{table} Tail balance load and wing root loads at the five envelope points (limit load; negative balance load downward, negative torque nose down).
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

Three stress components act at the spar root:

- **Bending stress** at the outer fiber: $\sigma_b = M/Z$, where $Z = I/(d_o/2)$ is the {term}`section modulus` for outer diameter $d_o$.
- **Torsional shear stress**: $\tau_T = T r/J$, where $r$ is outer radius and $J$ is polar moment of area. For a thin-walled closed section of thickness $t_w$ enclosing area $A_m$, Bredt-Batho theory gives nearly uniform shear $\tau_T = T/(2 t_w A_m)$ ([page 8.5](shear-flow.md); Megson, 2017).
- **Transverse shear stress**: approximately $\tau_V = 2V/A$ for a thin-walled round tube of cross-sectional area $A$, peaking at the neutral axis (where bending stress vanishes) and adding directly to torsional shear.

The failure criterion depends on material isotropy. For isotropic metals such as aluminum, combine outer-fiber bending and torsional shear into von Mises stress and compare against allowable direct stress:

:::{math}
:label: eq-wt-vm
\sigma_\text{vM} = \sqrt{\sigma_b^2 + 3\tau_T^2}
:::

Unidirectional carbon tubes and wood are strongly anisotropic: high strength along the fibers or grain, but much lower shear strength governed by the resin matrix or inter-fiber bond. Check direct bending stress ($\sigma_b$) and combined shear stress ($\tau_T + \tau_V$) separately against their respective material allowables.

For a round tube with outer diameter $d_o$ and inner diameter $d_i$ ($d_i = 0$ for a solid rod):

:::{math}
:label: eq-wt-tube
A = \frac{\pi}{4}\left(d_o^2 - d_i^2\right), \qquad I = \frac{\pi}{64}\left(d_o^4 - d_i^4\right), \qquad Z = \frac{2I}{d_o}, \qquad J = 2I
:::

{numref}`tbl-wt-materials` lists conservative baseline properties used in this chapter's examples. Always obtain allowables for your own aircraft from supplier datasheets or coupon tests, especially for carbon tubes whose properties vary widely with fiber type, layup, and manufacturer.

:::{table} Illustrative conservative material properties used for preliminary sizing in Chapter 8. Wood and carbon are evaluated separately in direct stress and shear; metals use von Mises stress against allowable direct stress.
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

Each strength check produces an {term}`ultimate load` margin of safety via [](#eq-ld-ms) with $FS$ = 1.5. **Select the lightest candidate with $\text{M.S.} \ge 0$ at ultimate load across every strength check that also satisfies the limit-load stiffness requirement.** Thin walls in compression or shear must also be checked for local buckling.

## Selecting the wing spar

Consider a 10 × 8 mm carbon tube (outer and inner diameters) at point 4. Its section properties are

:::{math}
A = \frac{\pi}{4}(10^2 - 8^2) = 28.27\ \text{mm}^2, \qquad I = \frac{\pi}{64}(10^4 - 8^4) = 289.81\ \text{mm}^4
:::

:::{math}
Z = \frac{2 \times 289.81}{10} = 57.962\ \text{mm}^3, \qquad J = 2 \times 289.81 = 579.62\ \text{mm}^4
:::

Converting moment to N·mm (factor of 1000), ultimate bending stress and margin of safety are

:::{math}
\sigma_b = \frac{1.5 \times 22.560 \times 1000}{57.962} = 583.8\ \text{MPa}, \qquad \text{M.S.} = \frac{600}{583.8} - 1 = 0.028
:::

With outer radius 5 mm, ultimate torsional and transverse shear stresses at the neutral axis are

:::{math}
\tau_T = \frac{1.5 \times 3.122 \times 1000 \times 5}{579.62} = 40.40\ \text{MPa}, \qquad \tau_V = \frac{2 \times 1.5 \times 71.49}{28.27} = 7.59\ \text{MPa}
:::

:::{math}
\tau = 40.40 + 7.59 = 47.99\ \text{MPa}, \qquad \text{M.S.} = \frac{60}{47.99} - 1 = 0.250
:::

Bending is the tighter constraint. Total tube mass across the 1.43 m full wingspan is

:::{math}
m = 1{,}600 \times 28.27 \times 10^{-6} \times 1.43 = 0.0647\ \text{kg}
:::

**Stiffness check.** Even a sufficiently strong spar can flex enough to degrade tip lift, reduce aileron effectiveness, or wrinkle wing skins. The example imposes an illustrative limit-load tip deflection cap of 12% of semi-span ($0.12 \times 0.715 \times 1000 = 85.8$ mm). Integrating $M/EI$ twice outboard from the clamped root (zero slope and deflection) at point 4 with $EI = 110 \times 10^{9} \times 289.81 \times 10^{-12} = 31.88$ N·m² yields a tip deflection of 84.9 mm (11.87% of semi-span).

{numref}`tbl-wt-spar` and {numref}`fig-wt-spar` compare four candidate carbon tubes, all governed by point 4.

:::{table} Carbon wing-spar candidates for the 1.43 m example wingspan, ordered from lightest to heaviest (ultimate stresses and margins at point 4; limit-load tip deflection as a percentage of semi-span against a 12% cap).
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

Comparison of carbon wing-spar candidates. Hatched bars fail and shaded bars pass; the heavy outline marks the selected 10 × 8 mm tube, the lightest section passing all checks.
:::

The 10 × 8 mm tube is the lightest passing option. Notice that the 12 × 10 mm tube is lighter, stiffer, and stronger in bending than the thicker-walled 10 × 6 mm tube: increasing outer diameter provides bending strength and stiffness more weight-efficiently than thickening the wall, up to airfoil thickness and wall-buckling limits. Because the selected 10 × 8 mm tube sits close to both bending and deflection limits, any increase in weight or speed requires re-evaluation.

### Where the material works

Material far from the neutral axis carries the moment, and material near it adds mass. Two short derivations show how much mass the depth saves.

**A thin tube.** With a mean diameter $d$ and a wall $t_w$ much smaller than $d$, the section modulus is $Z = \pi d^2 t_w/4$. Setting the bending stress $M/Z$ equal to the allowable $\sigma$ gives the wall, and the wall gives the mass per meter for a material of density $\rho_m$:

:::{math}
:label: eq-wt-thin-tube
t_w = \frac{4M}{\pi\,\sigma\,d^2} \qquad\qquad \frac{m}{b} = \rho_m\,\pi\,d\,t_w = \frac{4\,\rho_m\,M}{\sigma\,d}
:::

**Two caps.** With the centroids of the caps a distance $h$ apart, each cap carries the force $M/h$ and needs the area $M/(\sigma h)$:

:::{math}
:label: eq-wt-caps
\frac{m}{b} = \frac{2\,\rho_m\,M}{\sigma\,h}
:::

At the same strength, both masses fall as one over the depth. At the same depth and material, the caps need half the mass of the tube, because all of their material sits at the full distance. In both, the material enters as $\rho_m/\sigma$. Carbon has the best strength for its density, and a deep spar of a weaker material can match it. {numref}`tbl-wt-thin` shows the first relation for the ultimate moment of the example, 33.84 N·m.

:::{table} Thin carbon tubes of the same bending strength for the example wing.
:label: tbl-wt-thin

| Mean diameter (mm) | Wall (mm) | Mass over the span (g) |
| ---: | ---: | ---: |
| 9 | 0.89 | 57 |
| 14 | 0.37 | 37 |
| 20 | 0.18 | 26 |

:::

The selected 10 × 8 mm tube has a mean diameter of 9 mm and weighs 65 g, more than the first row, because its wall is not thin and tubes come in whole sizes.

The diameter cannot grow without limit. A wall of 0.18 mm dents in the hand, and in compression it buckles locally long before the material reaches its strength. The joint with the fuselage needs a wall that a screw or a glue line can load. The tube has to fit in the airfoil at the station where it ends, and stock tubes come in few sizes. The design stops at the first of these limits.

### Comparing concepts for the wing structure

Before you refine one spar, compare concepts that carry the load in different ways. {numref}`tbl-wt-concepts` sizes three of them for the same loads, those of point 4:

1. the 10 × 8 mm carbon tube selected above;
2. one spar with two spruce caps of 8 × 6 mm and a 4 mm balsa web, 34 mm deep at the root and tapered with the chord;
3. the box with two spars of [page 8.5](shear-flow.md), closed by the covering film.

For the second one, the caps are 28 mm apart at the root, and [](#eq-wt-caps) gives an area of

:::{math}
\frac{M}{\sigma\,h} = \frac{1.5 \times 22.560 \times 1000}{40 \times 28} = 30.2\ \text{mm}^2
:::

in each one. The outer fiber lies farther out than the centroid of the cap and carries more stress, so the example uses the next useful strip, 8 × 6 mm. With $I$ = 19,104 mm⁴ for the two caps, the ultimate stress at the outer fiber, 17 mm from the axis, is

:::{math}
\sigma_b = \frac{1.5 \times 22.560 \times 1000 \times 17}{19{,}104} = 30.1\ \text{MPa}, \qquad \text{M.S.} = \frac{40}{30.1} - 1 = 0.33
:::

The web carries the shear with 0.96 MPa at ultimate load, just under the 1 MPa of balsa.

:::{table} Three concepts for the primary structure of the example wing at the same loads. Mass of the members that carry bending, over the full span.
:label: tbl-wt-concepts

| Concept | Mass (g) | Smallest margin in bending | Tip deflection (% of semi-span) | Torque | Building and repair |
| --- | ---: | ---: | ---: | --- | --- |
| Carbon tube | 65 | 0.03 | 11.9 | Carried by the tube | Bought; replaced when broken; slides out for storage |
| One spar, spruce and balsa | 76 | 0.33 | 2.7 | Needs a closed skin | Cut and glued; repaired with a splice; needs a joint to come apart |
| Two-spar box | 92 | 0.11 | 2.2 | Carried by the box | Most parts and most time; easy to patch; two joints to come apart |

:::

The wood spar weighs only 11 g more than the carbon tube, although the strength of spruce for its density is less than a quarter of that of carbon. The reason is the depth: 34 mm against 10 mm in an airfoil that offers 38 mm. The wood wing also deflects much less. The tube is better in the number of parts, in building time, and in torque, which it carries without help from the skin.

A table like this one gives most of the comparison. Add the cost and the hours of your own team, and read the two columns of words with care: a wing that does not come apart may not fit in the storage volume, and then the concept is rejected whatever its mass is.

## The horizontal tail: the symmetric case

Tail spars are governed by full control deflection at dive speed. Although the example elevator servo cannot hold full travel at $V_D$ without consuming its safety factor ([page 8.1](loads-and-vn-diagram.md)), sizing the horizontal tail for full deflection remains structurally conservative. Total horizontal tail load sums the balance load $L_t$ ([](#eq-wt-balance)) and the incremental lift from full elevator deflection $\delta_e$:

:::{math}
:label: eq-wt-elevator
\Delta L = q\, S_t\, \eta\, C_{L_\alpha}^{T}\, \tau_e\, \delta_e
:::

Check full nose-up elevator from both 1 g level flight (the sudden pull-up condition in Federal Aviation Administration [FAA], 2016, § 23.423(b)) and the positive maneuver limit $n^+$, taking whichever gives the larger download. Here 1 g level flight governs because the CG lies aft of the wing aerodynamic center, so increasing wing lift at $n^+$ actually makes the tail balance load less negative. Total tail load cannot exceed the aerodynamic stall limit $q S_t \eta C_{L_\text{max},t}$; the example assumes $C_{L_\text{max},t}$ = 1.0 for a deflected tail surface (use published section data if available).

From [page 5.3](../chapter-5/static-stability.md), the horizontal tail has $S_t$ = 0.0691 m² and span 0.526 m, with tail efficiency $\eta$ = 0.90, lift-curve slope 3.88 per radian ([page 5.1](../chapter-5/wing-design.md)), elevator effectiveness 0.562 ([page 5.4](../chapter-5/trim.md#control-effectiveness)), and full deflection 25° trailing-edge up (0.4363 rad):

:::{math}
C_{L_\alpha}^{T}\, \tau_e\, |\delta_e| = 3.88 \times 0.562 \times 0.4363 = 0.951
:::

At dive speed in 1 g level flight, the balance load is

:::{math}
L_t = \frac{35.26 \times (0.309835 - 0.3) − 6.2619}{0.55} = \frac{0.3468 − 6.2619}{0.55} = −10.75\ \text{N}
:::

(compared with −8.99 N at $n^+$), and full elevator adds

:::{math}
\Delta L = −1{,}112.85 \times 0.0691 \times 0.90 \times 0.951 = −65.82\ \text{N}
:::

Their sum (−76.57 N) exceeds the tail stall capacity:

:::{math}
q_D S_t \eta\, C_{L_\text{max},t} = 1{,}112.85 \times 0.0691 \times 0.90 \times 1.0 = 69.21\ \text{N}
:::

Aerodynamic stall caps the design tail load at −69.21 N downward. That same load reacts into the fuselage and governs the {term}`keel` check on [page 8.4](fuselage-and-margins.md). {numref}`tbl-wt-tail` repeats these calculations at $V_A$ and $V_C$. Because full elevator alone demands nearly $C_{L_\text{max},t}$ before adding balance load ({numref}`fig-wt-cap`), required lift coefficients reach $20.52/18.96 = 1.08$ at $V_A$ and $76.57/69.21 = 1.11$ at $V_D$, capping the load at every speed.

:::{table} Horizontal tail limit loads (newtons, negative downward) under full elevator (25° trailing-edge up) from 1 g level flight.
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

Demanded tail lift coefficients under full control deflection across airspeed. Full elevator from level flight exceeds tail stall across the speed range and is capped, whereas full rudder remains below stall.
:::

Each horizontal tail half carries half the total load. Modeling an elliptical spanwise distribution places the centroid at $4 s_h/(3\pi)$ outboard of the root for semi-span $s_h$ = 0.263 m, giving root bending moment

:::{math}
M_h = \frac{4}{3\pi} \times \frac{69.21}{2} \times 0.263 = 3.863\ \text{N}{\cdot}\text{m}
:::

Elevator hinge moments and lift-to-spar offsets also twist the tail spar, though torsion is omitted in this preliminary check.

## The vertical tail and the tailcone: the asymmetric case

Full rudder deflection at dive speed applies a lateral load to the vertical fin. Using fin parameters from [page 5.5](../chapter-5/control-surfaces.md) (area 0.0571 m², height $h_v$ = 0.293 m, lift-curve slope 2.09 per radian, rudder effectiveness 0.601), full 25° rudder demands

:::{math}
C_{L_\alpha}^{V}\, \tau_r\, \delta_r = 2.09 \times 0.601 \times 0.4363 = 0.548
:::

which stays well below the 1.0 stall limit. With tail efficiency $\eta$ = 0.90, lateral fin load and stall cap are

:::{math}
Y_v = 1{,}112.85 \times 0.0571 \times 0.90 \times 0.548 = 31.34\ \text{N}, \qquad Y_\text{cap} = 1{,}112.85 \times 0.0571 \times 0.90 \times 1.0 = 57.19\ \text{N}
:::

Assuming an elliptical spanwise load along fin height gives a fin root bending moment of

:::{math}
M_v = \frac{4}{3\pi} \times 31.34 \times 0.293 = 3.897\ \text{N}{\cdot}\text{m}
:::

**Selecting the tail spars.** {numref}`tbl-wt-tailspar` evaluates four carbon candidates against both tail root moments. The 6 × 4 mm tube is the lightest passing section, providing ultimate margins of 0.762 (horizontal tail) and 0.747 (fin), with limit-load tip deflections of 10.8 mm (4.1% of panel span) and 13.6 mm (4.6% of fin height), well within the 12% wing limit.

:::{table} Carbon tail-spar candidates checked in ultimate bending (mass listed per meter of spar length).
:label: tbl-wt-tailspar

| Section, mm | Mass, g/m | $Z$, mm³ | $\sigma$ horizontal, MPa | M.S. horizontal | $\sigma$ fin, MPa | M.S. fin |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| rod 4 | 20.11 | 6.283 | 922.3 | −0.349 | 930.4 | −0.355 |
| tube 6 × 4 | 25.13 | 17.017 | 340.5 | 0.762 | 343.5 | 0.747 |
| rod 5 | 31.42 | 12.272 | 472.2 | 0.271 | 476.3 | 0.260 |
| tube 8 × 6 | 35.19 | 34.361 | 168.6 | 2.559 | 170.1 | 2.527 |

:::

**Tailcone torsion and bending.** Because fin side load acts at height $z_{cp}$ above the fuselage centerline, it introduces torsion, transverse shear, and lateral bending into the tailcone ({numref}`fig-wt-asym`). For an elliptical distribution starting at the 0.06 m fuselage radius:

:::{math}
z_{cp} = 0.06 + \frac{4 \times 0.293}{3\pi} = 0.1844\ \text{m}, \qquad T = 31.34 \times 0.1844 = 5.779\ \text{N}{\cdot}\text{m}
:::

:::{figure} figures/p82-tail-asym.svg
:label: fig-wt-asym
:alt: A rear view of the tail of the example aircraft. The fuselage is a circle with a thin wall, the horizontal tail a heavy horizontal line through its center, and the fin a thin shaded plate standing on top of the circle, with six arrows under a dashed elliptical envelope pushing on its left side, longest near the root. A heavy arrow from the fin toward the right, labeled resultant side load, Y v equal to 31.34 N, sits at a height z c p equal to 0.1844 m above the horizontal tail. A curved arrow below the fuselage, turning clockwise, is labeled T equal to 5.779 N·m.
:width: 70%

Rear-view schematic of the full-rudder load on the example tail (wall thickness exaggerated). Because the resultant side load acts above the fuselage centerline, it twists the tailcone while bending it laterally.
:::

The tailcone is checked just aft of the wing root trailing edge ($x = 0.3 + 0.75 \times 0.274 = 0.5055$ m), where wing structure no longer supports the shell. With the fin quarter chord at 0.85 m, the 0.3445 m moment arm produces lateral bending moment

:::{math}
M_l = 31.34 \times 0.3445 = 10.80\ \text{N}{\cdot}\text{m}
:::

Placing the load at the fin quarter chord is standard for preliminary sizing; if your lateral bending margin is tight, account for the rudder's more aft center of pressure.

The balsa tailcone is a closed circular shell with wall thickness $t_w$ = 2 mm, outer radius 60 mm, and mean radius 59 mm, giving enclosed area, thin-ring section modulus, and wall area

:::{math}
A_m = \pi \times 59^2 = 10{,}936\ \text{mm}^2, \qquad Z_s = \pi \times 59^2 \times 2 = 21{,}872\ \text{mm}^3, \qquad A_\text{ring} = 2\pi \times 59 \times 2 = 741.4\ \text{mm}^2
:::

Checking balsa separately in shear and direct stress at ultimate load, uniform torsional shear adds to peak transverse shear at the top and bottom of the ring:

:::{math}
\tau_T = \frac{1.5 \times 5.779 \times 1000}{2 \times 2 \times 10{,}936} = 0.198\ \text{MPa}, \qquad \tau_V = \frac{2 \times 1.5 \times 31.34}{741.4} = 0.127\ \text{MPa}
:::

:::{math}
\tau = 0.198 + 0.127 = 0.325\ \text{MPa}, \qquad \sigma = \frac{1.5 \times 10.80 \times 1000}{21{,}872} = 0.741\ \text{MPa}
:::

Against the balsa allowables in {numref}`tbl-wt-materials` (8 MPa direct, 1 MPa shear), ultimate margins are $1/0.325 - 1 = 2.08$ in shear and $8/0.741 - 1 = 9.8$ in bending, making shear the tighter check. Remember that material stress checks do not address shell buckling, which can occur well below material allowables in thin walls; for shell-based designs, build a short specimen and proof-test it to ultimate torque.

:::{admonition} Your RFP
:class: rfp

Assignment A8 applies the methods on this page:

- Which V-n envelope points do you evaluate for your wing, and which point governs bending and torsion?
- What horizontal-tail balance load occurs at each point, and by what percentage does it change required wing lift?
- Where is your wing spar located along the chord, and what additional torque arises if it lies off the quarter chord?
- Compute your wing root shear, bending moment, and torque, and confirm that your hand-calculated centroid check agrees with numerical integration.
- Document your material properties, their sources, and whether your spar requires separate shear checks.
- Compare at least three concepts for the wing structure at the same loads. Report the mass, the tip deflection, the way each one carries torque, the cost, the building time, and the way the wing comes apart for storage.
- Compare candidate spar sections, identify your selection, and report its ultimate margins of safety and limit-load tip deflection.
- Compute horizontal-tail load under full elevator at $V_D$, and check whether tail stall caps it.
- Compute fin side load under full rudder at $V_D$, and identify which structure carries its torsion and shear into the fuselage.
:::

:::{important} Summary
- Model the wing spar as a cantilever under Schrenk's spanwise load $w = k c_s(y)$ with $k = L_w/(2\int_0^s c_s\,dy)$ and $L_w = nW - L_t$, integrated inboard from the free tip; because both balance download and airfoil torsion increase with $q$, positive limit load at $V_D$ governs.
- Check anisotropic carbon and wood separately in bending and combined shear ($\tau_T + \tau_V$ at the neutral axis), reserving von Mises stress for isotropic metals; select the lightest section achieving $\text{M.S.} \ge 0$ at ultimate load and meeting limit-load stiffness criteria.
- At the same strength, the mass of a spar falls as one over its depth, until local buckling, joints, or the airfoil limit the depth. Compare concepts at the same loads before you refine one.
- Size the horizontal tail for balance load plus full elevator (from 1 g or $n^+$, whichever yields the larger download), capped by tail stall; size the fin spar and tailcone for full-rudder side load and torsion at $V_D$.
:::

:::{exercise} For discussion
:label: ex-wing-tail

1. Two wings have identical area, span, and load factor, one rectangular and one tapered. Which experiences the larger root bending moment, and why?
2. Suppose servo clearance forces the example wing spar aft from quarter chord to 35% chord. Estimate root torque at point 4 and at ($V_D$, $n^-$), and identify which case governs spar shear.
3. If your wing airfoil is thinner at the spar than the example's, how does that constrain selection among the candidates in {numref}`tbl-wt-spar`?
4. In the example, tail stall caps horizontal-tail load at all speeds. How would tail-spar sizing change if a team adopted a tail airfoil with a higher stall lift coefficient?
5. Suppose a team forms the tailcone from rolled balsa with a single longitudinal glued seam. How does that seam affect torsional stiffness and strength under fin loading?
:::

## References

- Federal Aviation Administration. (2016). *Airworthiness Standards: Normal, Utility, Acrobatic, and Commuter Category Airplanes*, 14 CFR Part 23, § 23.423.
- Megson, T. H. G. (2017). *Aircraft Structures for Engineering Students* (6th ed.). Butterworth-Heinemann.
- Schrenk, O. (1940). *A simple approximation method for obtaining the spanwise lift distribution* (Technical Memorandum No. 948). National Advisory Committee for Aeronautics.

---
title: "5.2 The drag build-up and the clean polar"
short_title: 5.2 Drag build-up
---

The constraint diagram and weight estimate both relied on an assumed {term}`drag polar`, using preliminary values for {term}`zero-lift drag coefficient` and Oswald efficiency before the aircraft geometry existed. With the wing from [page 5.1](wing-design.md) and an initial fuselage layout, both quantities can now be computed from the actual shape. This page builds up parasite drag component by component and constructs the resulting clean drag polar.

:::{note} Key takeaways
- Zero-lift drag is summed component by component as flat-plate skin friction times form factor, interference factor, and wetted area, normalized by wing area.
- Each component has its own Reynolds number based on its characteristic length.
- Fixed landing gear drag is estimated from empirical drag areas rather than friction formulas, and on a small aircraft it often forms a major share of parasite drag.
- Compare the resulting clean polar with the Chapter 2 assumptions and iterate earlier sizing steps with the updated values.
:::

## Two kinds of drag

The total subsonic drag coefficient splits into two terms:

$$
C_D = C_{D_0} + k\, C_L^2 \qquad k = \frac{1}{\pi\, e\, \text{AR}}
$$

{term}`Parasite drag`, $C_{D_0}$, is present even at zero lift; it arises from skin friction over wetted surfaces, pressure (form) drag behind thick or bluff bodies, and aerodynamic interference at component junctions. {term}`Induced drag`, $k\,C_L^2$, is the drag due to lift ([page 5.1](wing-design.md)). Wave drag, the third classical component, appears only near transonic speeds.

Chapter 2 treated $C_{D_0}$ as a single assumed parameter. Building it up from component geometry gives an itemized budget so that if drag comes out too high, the table immediately shows which component to redesign.

## The build-up

For each streamlined component $i$ (wing, tails, fuselage), parasite drag starts from flat-plate skin friction and applies two geometric corrections:

$$
C_{D_0} = \frac{1}{S}\sum_i C_{f,i}\; \text{FF}_i\; Q_i\; S_{\text{wet},i} \;+\; C_{D,\text{gear}} \;+\; C_{D,\text{misc}}
$$

- $C_f$ is the flat-plate {term}`skin friction coefficient` evaluated at the component's {term}`Reynolds number`.
- FF is the {term}`form factor`, accounting for thickness-induced pressure drag beyond flat-plate friction.
- $Q$ is the {term}`interference factor`, accounting for extra drag at component junctions.
- $S_\text{wet}$ is the {term}`wetted area` exposed to the airflow (larger than planform area because a wing has both upper and lower surfaces).
- $S$ is the reference wing area used to nondimensionalize every term onto a common basis.

Landing gear drag and miscellaneous drag are added afterward using empirical methods.

## Skin friction

Flat-plate skin friction depends on Reynolds number and boundary-layer state (Raymer, 2018, Chapter 12):

$$
C_f^{\text{turb}} = \frac{0.455}{\left(\log_{10} \text{Re}\right)^{2.58}}
\qquad
C_f^{\text{lam}} = \frac{1.328}{\sqrt{\text{Re}}}
\qquad
\text{Re} = \frac{V\, l}{\nu}
$$

Each component uses its own characteristic length $l$: mean aerodynamic chord for lifting surfaces and overall length for the fuselage. Consequently, each component has a distinct Reynolds number and skin friction coefficient.

A boundary layer begins laminar with low shear stress and transitions to turbulent flow some distance aft of the leading edge. On a smooth plate, transition occurs near a Reynolds number of 500,000, but surface roughness, propeller slipstream, and structural vibration trigger transition earlier. Because exact transition locations are uncertain on a built-up small aircraft, the buildup assumes fully turbulent flow everywhere, giving a conservative drag estimate.

:::{figure} figures/p52-skin-friction.svg
:label: fig-skin-friction
:alt: Line plot of the skin friction coefficient, from 0 to 0.010, against Reynolds number on a logarithmic axis from 30,000 to 5,000,000. A solid curve for turbulent flow falls from 0.0095 to 0.0034, and a dashed curve for laminar flow lies below it and falls from 0.0077 to 0.0006. A vertical dashed line marks transition near 500,000. Four points on the turbulent curve mark the parts of the example: the horizontal tail at 215,000, the vertical tail at 321,000, the wing at 368,000, and the fuselage at 1,730,000.
:width: 85%

Flat-plate skin friction curves at cruise speed for the sample survey aircraft, with all four major components plotted on the turbulent curve. Shorter components operate at lower Reynolds numbers and higher skin friction coefficients.
:::

## Wetted area and form factor

**Wing and tails.** Wetted area covers both faces of the exposed planform, plus roughly 2% for airfoil surface curvature:

$$
S_\text{wet} \approx 2 \times 1.02 \times S_\text{exposed}
$$

Exposed area excludes the center section enclosed by the fuselage ({numref}`fig-wetted-area`). The form factor depends on airfoil thickness ratio $t/c$ and the chordwise location of maximum thickness $(x/c)_m$, which is near 0.30 for most low-speed sections (Raymer, 2018, Chapter 12):

$$
\text{FF} = 1 + \frac{0.6}{(x/c)_m}\,\frac{t}{c} + 100\left(\frac{t}{c}\right)^{4}
$$

Thicker sections incur greater pressure drag, with the final term rising as the fourth power of thickness ratio. Raymer's full expression includes an additional Mach-and-sweep factor that is set to 1 for an unswept low-speed wing, which is slightly conservative.

**Fuselage.** Before the fuselage is lofted in CAD, approximate it as a body of revolution with length $l_f$, maximum diameter $d_f$, and fineness ratio $f = l_f / d_f$. Wetted area (Torenbeek, 1982) and form factor (Raymer, 2018, Chapter 12) are then

$$
S_\text{wet} = \pi\, d_f\, l_f \left(1 - \frac{2}{f}\right)^{2/3}\left(1 + \frac{1}{f^2}\right)
\qquad
\text{FF} = 1 + \frac{60}{f^3} + \frac{f}{400}
$$

Short, stubby fuselages carry high form factors, while long, slender bodies add wetted area. Once your fuselage exists in CAD, extract its exact wetted area and use that consistent value in all subsequent calculations.

:::{figure} figures/p52-wetted-area.svg
:label: fig-wetted-area
:alt: The example aircraft seen from above, to scale, with the nose to the left. The fuselage is 1.05 m long and 0.12 m in diameter, and the tapered wing lies across it near the front. The two wing panels outside the fuselage are shaded and labeled exposed wing area, and the strip of the wing over the fuselage is not shaded and is labeled not counted. A rectangular horizontal tail near the end of the fuselage is shaded and labeled all exposed, and the vertical tail is seen on edge as a short line.
:width: 75%

Scaled plan view of the sample survey aircraft with simplified fuselage outline. Wing wetted area counts both surfaces of the shaded exposed panels, while both tail surfaces are treated as fully exposed.
:::

## Interference and small items

At component junctions, adjacent boundary layers merge and flow decelerates in the corner, adding drag captured by the interference factor $Q$ ({numref}`tbl-interference`). An unfilleted low wing creates an acute corner on the suction side of the airfoil where the flow is already prone to separation, adding 10 to 40% interference drag.

:::{table} Interference factors (Raymer, 2018, Chapter 12).
:label: tbl-interference

| Part | Factor $Q$ |
| --- | ---: |
| High wing or mid wing | 1.0 |
| Low wing without fillets | 1.1 to 1.4 |
| One vertical tail, horizontal tail on the fuselage | 1.04 to 1.05 |
| V-tail | 1.03 |
| H-tail | 1.08 |
| Fuselage | 1.0 |

:::

The component formulas omit hinge and hatch gaps, antennas, servo horns, pushrods, and exposed fasteners. For propeller-driven aircraft, miscellaneous drag from these excrescences is typically taken as 5 to 10% of the summed component drag (Raymer, 2018, Chapter 12).

## The landing gear

Wheels and struts are bluff bodies dominated by pressure drag, so flat-plate friction formulas do not apply. Instead, the buildup uses empirical drag areas normalized by frontal area ({numref}`tbl-gear-drag`). Summing the drag areas and dividing by wing area yields the landing gear drag coefficient:

$$
C_{D,\text{gear}} = \frac{1}{S}\sum_j \left(\frac{D/q}{A_\text{front}}\right)_{\!j} A_{\text{front},j}
$$

Frontal area is the projected area seen from directly ahead: diameter times width for a wheel, and length times width for a strut ({numref}`fig-gear-areas`).

:::{table} Drag area divided by frontal area for landing gear items, after Raymer (2018), Table 12.6.
:label: tbl-gear-drag

| Item | Drag area per frontal area |
| --- | ---: |
| Wheel and tire | 0.25 |
| Streamlined wheel and tire | 0.18 |
| Wheel and tire in a fairing | 0.13 |
| Streamlined strut | 0.05 |
| Round strut or wire | 0.30 |
| Flat spring leg | 1.40 |
| Fork or irregular fitting | 1.0 to 1.4 |

:::

:::{figure} figures/p52-gear-areas.svg
:label: fig-gear-areas
:alt: Front view of one wheel under a fuselage. A thin vertical strut goes from the fuselage down to the wheel, which stands on the ground and is taller than it is wide. Dimension lines mark the strut length, the wheel diameter, and the wheel width, and a leader marks the strut width.
:width: 45%

Schematic. The frontal area of the wheel is its diameter times its width. The frontal area of the strut is its length times its width.
:::

In {numref}`tbl-gear-drag`, a streamlined strut generates one-sixth the drag of a circular strut, while a flat spring leg incurs the highest drag penalty.

:::{warning} The table is for full-size aircraft
Circular-strut drag depends strongly on Reynolds number. A 5 mm wire strut at 24 m/s operates at Re = 8,200, well below critical transition; flow separates early, raising its frontal-area drag coefficient to roughly 1.1 (Hoerner, 1965), more than three times the full-scale tabular value. Use 1.1 for round wire gear struts on small aircraft.
:::

## The example

This section assembles the parasite drag buildup for the [sample survey aircraft](../chapter-1/needs-and-conops.md#example-aircraft) at its 24 m/s cruise speed. From [page 5.1](wing-design.md), the wing has an area of 0.314 m², root chord 0.274 m, mean aerodynamic chord 0.224 m, and thickness ratio 0.14. The fuselage is 1.05 m long with a 0.12 m diameter. Horizontal and vertical tail areas (sized on pages 5.3 and 5.5) are 0.0691 m² and 0.0571 m², each with a thickness ratio of 0.09.

**Wing.** At cruise, the Reynolds number based on mean aerodynamic chord is 368,000 ([page 5.1](wing-design.md)):

$$
C_f = \frac{0.455}{\left(\log_{10} 368{,}000\right)^{2.58}} = 0.00543
$$

$$
\text{FF} = 1 + \frac{0.6}{0.30} \times 0.14 + 100 \times {0.14}^{4} = 1.318
$$

The fuselage encloses $0.12 \times 0.274 = 0.0329$ m² of the wing planform, leaving

$$
S_\text{wet} = 2 \times 1.02 \times (0.314 - 0.12 \times 0.274) = 0.5735\ \text{m}^2
$$

For a high wing, $Q = 1.00$, giving a wing contribution of

$$
\frac{0.00543 \times 1.318 \times 1.00 \times 0.5735}{0.314} = 0.01307
$$

Under fully laminar flow, $C_f$ would drop to 0.00219 (40% of the turbulent value); the actual wing lies between these bounds.

**Fuselage.** With fineness ratio $1.05 / 0.12 = 8.75$,

$$
S_\text{wet} = \pi \times 0.12 \times 1.05 \times \left(1 - \frac{2}{8.75}\right)^{2/3} \times \left(1 + \frac{1}{{8.75}^{2}}\right) = 0.3373\ \text{m}^2
$$

$$
\text{FF} = 1 + \frac{60}{{8.75}^{3}} + \frac{8.75}{400} = 1.111
$$

{numref}`tbl-buildup` summarizes all four major airframe components.

:::{table} Drag build-up of the invented survey aircraft at 24 m/s, with turbulent flow on every part.
:label: tbl-buildup

| Part | Length (m) | Reynolds number | Friction, $C_f$ | Form factor, FF | Factor $Q$ | Wetted area (m²) | Contribution to $C_{D_0}$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Wing | 0.224 | 368,000 | 0.00543 | 1.318 | 1.00 | 0.5735 | 0.01307 |
| Horizontal tail | 0.131 | 215,000 | 0.00606 | 1.187 | 1.05 | 0.1410 | 0.00339 |
| Vertical tail | 0.195 | 321,000 | 0.00558 | 1.187 | 1.05 | 0.1165 | 0.00258 |
| Fuselage | 1.05 | 1,730,000 | 0.00404 | 1.111 | 1.00 | 0.3373 | 0.00482 |

:::

The four airframe components sum to $0.01307 + 0.00339 + 0.00258 + 0.00482 = 0.02386$.

**Landing gear.** The aircraft uses tricycle gear with three wheels mounted on round wire struts ({numref}`tbl-gear-example`). Wheels use the tabular factor of 0.25, while the thin wire struts use 1.10.

:::{table} Drag area of the landing gear of the invented survey aircraft.
:label: tbl-gear-example

| Item | Number | Size seen from the front (mm) | Frontal area (mm²) | Drag area per frontal area | Drag area (mm²) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wheels | 3 | 70 × 24 | 5,040 | 0.25 | 1,260 |
| Main struts | 2 | 160 × 5 | 1,600 | 1.10 | 1,760 |
| Nose strut | 1 | 130 × 5 | 650 | 1.10 | 715 |
| Total | | | | | 3,735 |

:::

With a wing area of 314,000 mm²,

$$
C_{D,\text{gear}} = \frac{3{,}735}{314{,}000} = 0.01189
$$

**Miscellaneous items.** Taking 5% of the component sum gives $0.05 \times 0.02386 = 0.00119$.

**Total.**

$$
C_{D_0} = 0.02386 + 0.01189 + 0.00119 = 0.0369
$$

In aerodynamics, drag is commonly quoted in drag counts, where 1 count equals 0.0001. This aircraft has 369 counts of zero-lift drag, 119 of which come from the landing gear alone. {numref}`fig-buildup-bars` ranks the contributions from largest to smallest.

:::{figure} figures/p52-buildup-bars.svg
:label: fig-buildup-bars
:alt: Horizontal bar chart of the contribution of each part to the zero-lift drag coefficient, largest first. Wing 0.01307, 35%. Landing gear 0.01189, 32%. Fuselage 0.00482, 13%. Horizontal tail 0.00339, 9%. Vertical tail 0.00258, 7%. Small items 0.00119, 3%. The shares are rounded.
:width: 80%

Zero-lift drag breakdown for the sample survey aircraft. Three thin wire struts and three small wheels generate more than twice the drag of the entire fuselage.
:::

Always state explicitly what your $C_{D_0}$ includes. Here it already incorporates the fixed landing gear and miscellaneous drag; adding a separate landing gear term in a later takeoff or climb calculation would double-count it.

## The Oswald efficiency

Induced drag depends on the {term}`Oswald efficiency` $e$, which is notoriously difficult to predict accurately because it bundles non-elliptical spanwise loading, fuselage interference across the center section, and the growth of profile drag with angle of attack. One purely geometric approximation is (Corke, 2003, Chapter 4)

$$
e = 0.98\left[1 - \left(\frac{d_f}{b}\right)^{2}\right]
$$

For the sample aircraft,

$$
e = 0.98 \times \left[1 - \left(\frac{0.12}{1.43}\right)^{2}\right] = 0.973
$$

:::{warning} This relation is optimistic
Corke's formula accounts only for the spanwise cutout occupied by the fuselage. In practice, complete-aircraft Oswald efficiency typically falls between 0.70 and 0.85, well below 0.973. The example carries 0.973 forward to stay consistent with the equation, but in your own design report always specify the correlation used and verify how performance shifts when $e$ is placed within the typical 0.70 to 0.85 range.
:::

## The clean polar

Substituting $e$ gives the induced drag factor:

$$
k = \frac{1}{\pi \times 0.973 \times 6.5} = 0.0503
$$

The resulting {term}`clean polar` is $C_D = 0.0369 + 0.0503\, C_L^2$ ({numref}`fig-clean-polar`). In these notes, "clean" means excluding {term}`trim drag`: the tail's parasite drag is already counted, while the extra drag from tail balancing loads is added on [page 5.4](trim.md). (In full-scale textbooks, "clean" typically denotes retracted gear and flaps; here the fixed landing gear is already included in the clean polar.)

Two operating points on the polar are central to performance analysis. The first is maximum {term}`lift-to-drag ratio` and its corresponding lift coefficient. Drag over lift is $C_D/C_L = C_{D_0}/C_L + k C_L$. The first part falls with $C_L$ and the second part grows, so there is a minimum where the derivative $-C_{D_0}/C_L^2 + k$ is zero:

$$
C_L = \sqrt{\frac{C_{D_0}}{k}} = \sqrt{\pi\, e\, \text{AR}\, C_{D_0}}, \qquad \left(\frac{L}{D}\right)_\text{max} = \frac{1}{2\sqrt{k\,C_{D_0}}} = \frac{1}{2}\sqrt{\frac{\pi\, e\, \text{AR}}{C_{D_0}}}
$$

For the sample aircraft,

$$
\left(\frac{L}{D}\right)_\text{max} = \frac{1}{2\sqrt{0.0503 \times 0.0369}} = 11.61
\qquad
C_L = \sqrt{\frac{0.0369}{0.0503}} = 0.86
$$

At $(L/D)_\text{max}$, induced drag equals parasite drag; geometrically, this is the point where a tangent line from the origin touches the polar.

The second is the cruise operating point. At 24 m/s, dynamic pressure is $0.5 \times 1.225 \times {24}^{2} = 352.8$ Pa; with a wing loading of 112.3 N/m²,

$$
C_L = \frac{112.3}{352.8} = 0.318
\qquad
C_D = 0.0369 + 0.0503 \times {0.318}^{2} = 0.0420
$$

Cruise lift-to-drag ratio is $0.318 / 0.0420 = 7.6$. Induced drag contributes only $0.0503 \times {0.318}^{2} = 0.0051$, meaning parasite drag accounts for 88% of cruise drag. Because the aircraft cruises well above its best-$L/D$ speed, reducing $C_{D_0}$ improves cruise efficiency far more effectively than increasing aspect ratio.

:::{figure} figures/p52-clean-polar.svg
:label: fig-clean-polar
:alt: Line plot of drag coefficient, from 0 to 0.16, against lift coefficient, from 0 to 1.6. The clean polar is a parabola that starts at the zero-lift drag of 0.0369 and rises to 0.135 at a lift coefficient of 1.4. A dashed straight line from the origin touches the polar at one point, the best lift-to-drag ratio of 11.61 at a lift coefficient of 0.86. An open marker at a lift coefficient of 0.318 shows the cruise at 24 m/s, with a lift-to-drag ratio of 7.6.
:width: 85%

Clean drag polar of the sample survey aircraft. The shallowest ray from the origin intersecting the polar is tangent at the point of maximum lift-to-drag ratio.
:::

## Back to the earlier chapters

The drag polar assumed in Chapters 2 and 3 can now be audited against the geometry-based buildup ({numref}`tbl-polar-compare`).

:::{table} The drag polar of the invented survey aircraft: assumed in Chapter 2, and built up on this page.
:label: tbl-polar-compare

| Quantity | Assumed in Chapter 2 | From this page |
| --- | ---: | ---: |
| Zero-lift drag coefficient, $C_{D_0}$ | 0.032 | 0.0369 |
| Oswald efficiency, $e$ | 0.78 | 0.973 |
| Induced drag factor, $k$ | 0.06278 | 0.0503 |
| Best lift-to-drag ratio | 11.16 | 11.61 |

:::

Zero-lift drag came out 15% higher than assumed, driven primarily by the fixed landing gear. Maximum lift-to-drag ratio still rose slightly only because of the optimistic Oswald efficiency, the parameter with the highest uncertainty. Combining the built-up $C_{D_0}$ of 0.0369 with the Chapter 2 efficiency of 0.78 drops $(L/D)_\text{max}$ to 10.39, below the initial assumption.

Aircraft sizing is iterative. Updating the drag polar shifts the Chapter 2 design point, which alters the Chapter 3 battery and takeoff weight, which in turn changes wing area, Reynolds numbers, and wetted areas. Iterate these steps until all sizing parameters converge; scripting the buildup makes each pass quick and repeatable.

:::{admonition} Your RFP
:class: rfp

Assignment A5 applies the methods on this page.

- Which components of your aircraft are exposed to the freestream? Is the payload carried internally or externally?
- What is the cruise Reynolds number of each major component?
- What is the frontal area of your landing gear, and what percentage of $C_{D_0}$ does it produce? How does the RFP soft-field landing requirement affect wheel diameter and landing gear drag?
- Which Oswald efficiency correlation did you apply, and how do your results change if $e$ falls within the typical 0.70 to 0.85 range?
- How do your computed $C_{D_0}$ and $e$ compare with your constraint-diagram assumptions, and which earlier calculations must you update?
:::

:::{important} Summary
- Estimate zero-lift drag by summing $C_f \cdot \text{FF} \cdot Q \cdot S_\text{wet}$ over all streamlined components, dividing by wing area $S$, and adding landing gear and miscellaneous drag.
- Document clearly what $C_{D_0}$ includes, and maintain a single consistent wetted area per component across all analyses.
- Use the clean polar to find $(L/D)_\text{max}$ and cruise drag, then compare both polar coefficients with your earlier assumptions and iterate the sizing loop.
:::

:::{exercise} For discussion
:label: ex-drag-buildup

1. Why does the horizontal tail in the example have a higher skin friction coefficient than the main wing?
2. Suppose the team replaces the round wire struts in the example with streamlined struts of equal frontal area. Using {numref}`tbl-gear-drag`, by how many drag counts does $C_{D_0}$ drop, and why is that reduction likely optimistic at the struts' actual Reynolds number?
3. A team reports $C_{D_0} = 0.020$ for a small aircraft with fixed landing gear. Name three items you would audit first in their drag buildup.
4. The sample aircraft cruises at $C_L = 0.318$ while its maximum $L/D$ occurs at $C_L = 0.86$. Would it fly faster or slower to reach $(L/D)_\text{max}$, and why might a mission still dictate cruising at the higher speed?
:::

## References

- Corke, T. C. (2003). *Design of Aircraft*. Prentice Hall. Chapter 4.
- Hoerner, S. F. (1965). *Fluid-Dynamic Drag*. Published by the author. Chapter 3.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 12.
- Torenbeek, E. (1982). *Synthesis of Subsonic Airplane Design*. Delft University Press. Appendix B.

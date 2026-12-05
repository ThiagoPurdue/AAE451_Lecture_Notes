---
title: "5.2 The drag build-up and the clean polar"
short_title: 5.2 Drag build-up
---

The constraint diagram and the weight estimate both used a {term}`drag polar` that we assumed: a {term}`zero-lift drag coefficient` and an Oswald efficiency that we estimated before the aircraft had a shape. The wing of [page 5.1](wing-design.md) and a first fuselage are enough to compute them. This page adds up the drag of the aircraft part by part and draws the polar that results.

:::{note} What to take from this page
- The zero-lift drag is estimated one part at a time: skin friction, times a form factor, times an interference factor, times the wetted area of the part.
- Each part has its own Reynolds number, on its own length.
- The landing gear has no formula. Its drag comes from measured drag areas, and on a small aircraft it is a large share.
- The result is the clean polar. Compare it with the values assumed in Chapter 2, then run the earlier steps again with the new values.
:::

## Two kinds of drag

The drag coefficient of the aircraft has two parts:

$$
C_D = C_{D_0} + k\, C_L^2 \qquad k = \frac{1}{\pi\, e\, \text{AR}}
$$

{term}`Parasite drag`, $C_{D_0}$, is there with or without lift. It comes from the friction of the air on every surface, from the pressure behind thick or blunt shapes, and from the junctions where two parts meet. {term}`Induced drag`, $k\,C_L^2$, is the drag that comes with lift ([page 5.1](wing-design.md)). A third kind, wave drag, appears only near the speed of sound.

Chapter 2 took $C_{D_0}$ as one assumed number. Here we build it from the geometry. The sum has one line per part, so when the drag is too high, the table shows which part to work on.

## The build-up

For a part $i$ of the aircraft, such as the wing or the fuselage, the drag is the friction on a flat plate of the same area, corrected twice:

$$
C_{D_0} = \frac{1}{S}\sum_i C_{f,i}\; \text{FF}_i\; Q_i\; S_{\text{wet},i} \;+\; C_{D,\text{gear}} \;+\; C_{D,\text{misc}}
$$

- $C_f$ is the {term}`skin friction coefficient` of a flat plate at the {term}`Reynolds number` of the part.
- FF is the {term}`form factor`. It adds the pressure drag that a shape with thickness has and a flat plate does not.
- $Q$ is the {term}`interference factor`. It adds the drag of the junction with the neighboring part.
- $S_\text{wet}$ is the {term}`wetted area`, the area of the part that the air touches. It is larger than the planform area: a wing has two sides.
- $S$ is the wing area. Every term is divided by it, so that all parts use the same reference.

The landing gear and the small items come last, each with its own method.

## Skin friction

The friction on a flat plate depends on the Reynolds number and on the state of the boundary layer (Raymer, 2018, Chapter 12):

$$
C_f^{\text{turb}} = \frac{0.455}{\left(\log_{10} \text{Re}\right)^{2.58}}
\qquad
C_f^{\text{lam}} = \frac{1.328}{\sqrt{\text{Re}}}
\qquad
\text{Re} = \frac{V\, l}{\nu}
$$

Each part has its own length $l$: the mean aerodynamic chord for the wing and each tail, the full length for the fuselage. Each part then has its own Reynolds number and its own $C_f$.

A boundary layer starts laminar, with low friction, and turns turbulent some distance along the surface. On a smooth plate the change comes near a Reynolds number of 500,000, counted from the leading edge. A rough surface, the propeller wash, and vibration bring it forward. We do not know where it happens on a real aircraft, so we take the flow as turbulent everywhere. The estimate is then on the high side, which is the safe side for a drag estimate.

:::{figure} figures/p52-skin-friction.svg
:label: fig-skin-friction
:alt: Line plot of the skin friction coefficient, from 0 to 0.010, against Reynolds number on a logarithmic axis from 30,000 to 5,000,000. A solid curve for turbulent flow falls from 0.0095 to 0.0034, and a dashed curve for laminar flow lies below it and falls from 0.0077 to 0.0006. A vertical dashed line marks transition near 500,000. Four points on the turbulent curve mark the parts of the example: the horizontal tail at 215,000, the vertical tail at 321,000, the wing at 368,000, and the fuselage at 1,730,000.
:width: 85%

Computed for the invented survey aircraft at its cruise speed: flat-plate skin friction, with the four parts of the build-up on the turbulent curve. A short part has a low Reynolds number and a high friction coefficient.
:::

## Wetted area and form factor

**Wing and tails.** The wetted area is both sides of the exposed planform, with about 2% more for the curvature of the airfoil:

$$
S_\text{wet} \approx 2 \times 1.02 \times S_\text{exposed}
$$

The exposed area leaves out the part of the planform that lies inside the fuselage ({numref}`fig-wetted-area`). The form factor depends on the thickness ratio of the airfoil, $t/c$, and on where along the chord the airfoil is thickest, $(x/c)_m$, which is near 0.30 for most low-speed sections (Raymer, 2018, Chapter 12):

$$
\text{FF} = 1 + \frac{0.6}{(x/c)_m}\,\frac{t}{c} + 100\left(\frac{t}{c}\right)^{4}
$$

A thicker section has more pressure drag. The last term grows with the fourth power of the thickness. Raymer's relation has one more factor, for the Mach number and the sweep. We take it as 1 for a straight wing at these speeds, which is on the high side.

**Fuselage.** Until the shape of the fuselage is drawn, take it as a round body with a cylindrical middle and a tapered nose and tail, of length $l_f$ and largest diameter $d_f$. With the fineness ratio $f = l_f / d_f$, the wetted area (Torenbeek, 1982) and the form factor (Raymer, 2018, Chapter 12) are

$$
S_\text{wet} = \pi\, d_f\, l_f \left(1 - \frac{2}{f}\right)^{2/3}\left(1 + \frac{1}{f^2}\right)
\qquad
\text{FF} = 1 + \frac{60}{f^3} + \frac{f}{400}
$$

A short, thick fuselage has a high form factor, and a long, thin one has more wetted area. Once your fuselage exists in CAD, measure its wetted area there and use that one value in every later calculation.

:::{figure} figures/p52-wetted-area.svg
:label: fig-wetted-area
:alt: The example aircraft seen from above, to scale, with the nose to the left. The fuselage is 1.05 m long and 0.12 m in diameter, and the tapered wing lies across it near the front. The two wing panels outside the fuselage are shaded and labeled exposed wing area, and the strip of the wing over the fuselage is not shaded and is labeled not counted. A rectangular horizontal tail near the end of the fuselage is shaded and labeled all exposed, and the vertical tail is seen on edge as a short line.
:width: 75%

Computed for the invented survey aircraft: the plan view to scale, with the outline of the fuselage simplified. The wetted area of the wing counts the two shaded panels, on both sides. The tails are taken as fully exposed.
:::

## Interference and small items

Where two parts meet, their boundary layers merge and the flow in the corner slows down. The interference factor $Q$ accounts for it ({numref}`tbl-interference`). A low wing without fillets forms a narrow corner with the fuselage on its upper side, where the flow is already close to separating. That costs between 10 and 40%.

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

The formulas leave out gaps at hinges and hatches, antennas, servo arms, pushrods, and screw heads. The drag of these small items is taken as 5 to 10% of the sum of the parts for a propeller aircraft (Raymer, 2018, Chapter 12).

## The landing gear

A wheel and a strut are blunt bodies. Their drag is pressure drag, and no friction formula describes it. We use measured values instead. Each item has a drag area per unit of frontal area ({numref}`tbl-gear-drag`). The sum of the drag areas, divided by the wing area, is the contribution of the landing gear:

$$
C_{D,\text{gear}} = \frac{1}{S}\sum_j \left(\frac{D/q}{A_\text{front}}\right)_{\!j} A_{\text{front},j}
$$

The frontal area is what you see from the front: diameter times width for a wheel, length times width for a strut ({numref}`fig-gear-areas`).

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

In the table a streamlined strut has one sixth of the drag of a round one, and a flat spring leg is the worst item.

:::{warning} The table is for full-size aircraft
The drag of a round strut depends on its Reynolds number. A wire of 5 mm at 24 m/s has a Reynolds number of 8,200. At that Reynolds number the flow leaves a round cylinder early, and its drag coefficient on the frontal area is about 1.1 (Hoerner, 1965), more than three times the value of the table. Use 1.1 for the round wire struts of a small aircraft.
:::

## The example

We build up the drag of the invented survey aircraft at its cruise speed of 24 m/s. The wing is the one of [page 5.1](wing-design.md): 0.314 m² with a root chord of 0.274 m, a mean aerodynamic chord of 0.224 m, and an airfoil with a thickness ratio of 0.14. The fuselage is 1.05 m long and 0.12 m in diameter. The horizontal tail has 0.0691 m² and the vertical tail 0.0571 m², both with a thickness ratio of 0.09. The two tails are sized on pages 5.3 and 5.5. All these numbers are invented for the example.

**Wing.** The Reynolds number on the mean aerodynamic chord is 368,000 ([page 5.1](wing-design.md)).

$$
C_f = \frac{0.455}{\left(\log_{10} 368{,}000\right)^{2.58}} = 0.00543
$$

$$
\text{FF} = 1 + \frac{0.6}{0.30} \times 0.14 + 100 \times {0.14}^{4} = 1.318
$$

The fuselage covers $0.12 \times 0.274 = 0.0329$ m² of the planform:

$$
S_\text{wet} = 2 \times 1.02 \times (0.314 - 0.12 \times 0.274) = 0.5735\ \text{m}^2
$$

The wing is on top of the fuselage, so $Q = 1.00$:

$$
\frac{0.00543 \times 1.318 \times 1.00 \times 0.5735}{0.314} = 0.01307
$$

With laminar flow the friction coefficient would be 0.00219, which is 40% of the turbulent value. The real wing lies between the two.

**Fuselage.** The fineness ratio is $1.05 / 0.12 = 8.75$.

$$
S_\text{wet} = \pi \times 0.12 \times 1.05 \times \left(1 - \frac{2}{8.75}\right)^{2/3} \times \left(1 + \frac{1}{{8.75}^{2}}\right) = 0.3373\ \text{m}^2
$$

$$
\text{FF} = 1 + \frac{60}{{8.75}^{3}} + \frac{8.75}{400} = 1.111
$$

{numref}`tbl-buildup` has all four parts.

:::{table} Drag build-up of the invented survey aircraft at 24 m/s, with turbulent flow on every part.
:label: tbl-buildup

| Part | Length (m) | Reynolds number | Friction, $C_f$ | Form factor, FF | Factor $Q$ | Wetted area (m²) | Contribution to $C_{D_0}$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Wing | 0.224 | 368,000 | 0.00543 | 1.318 | 1.00 | 0.5735 | 0.01307 |
| Horizontal tail | 0.131 | 215,000 | 0.00606 | 1.187 | 1.05 | 0.1410 | 0.00339 |
| Vertical tail | 0.195 | 321,000 | 0.00558 | 1.187 | 1.05 | 0.1165 | 0.00258 |
| Fuselage | 1.05 | 1,730,000 | 0.00404 | 1.111 | 1.00 | 0.3373 | 0.00482 |

:::

The four parts add up to $0.01307 + 0.00339 + 0.00258 + 0.00482 = 0.02386$.

**Landing gear.** The example has three wheels on round wire struts ({numref}`tbl-gear-example`). The wheels take the value of the table, and the wire struts take 1.10.

:::{table} Drag area of the landing gear of the invented survey aircraft.
:label: tbl-gear-example

| Item | Number | Size seen from the front (mm) | Frontal area (mm²) | Drag area per frontal area | Drag area (mm²) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wheels | 3 | 70 × 24 | 5,040 | 0.25 | 1,260 |
| Main struts | 2 | 160 × 5 | 1,600 | 1.10 | 1,760 |
| Nose strut | 1 | 130 × 5 | 650 | 1.10 | 715 |
| Total | | | | | 3,735 |

:::

The wing area is 314,000 mm², so

$$
C_{D,\text{gear}} = \frac{3{,}735}{314{,}000} = 0.01189
$$

**Small items.** We take 5% of the sum of the parts: $0.05 \times 0.02386 = 0.00119$.

**Total.**

$$
C_{D_0} = 0.02386 + 0.01189 + 0.00119 = 0.0369
$$

Aerodynamicists count drag in units of 0.0001, called drag counts. The aircraft has 369 counts, and 119 of them come from the landing gear. {numref}`fig-buildup-bars` puts the parts in order.

:::{figure} figures/p52-buildup-bars.svg
:label: fig-buildup-bars
:alt: Horizontal bar chart of the contribution of each part to the zero-lift drag coefficient, largest first. Wing 0.01307, 35%. Landing gear 0.01189, 32%. Fuselage 0.00482, 13%. Horizontal tail 0.00339, 9%. Vertical tail 0.00258, 7%. Small items 0.00119, 3%. The shares are rounded.
:width: 80%

Computed for the invented survey aircraft: zero-lift drag by part. Three thin struts and three small wheels have more than twice the drag of the whole fuselage.
:::

State what your $C_{D_0}$ contains. This one contains the landing gear and the small items. A later calculation that adds the landing gear again counts it twice.

## The Oswald efficiency

The induced drag needs the {term}`Oswald efficiency` $e$. It is hard to estimate. It covers everything that makes the induced drag larger than that of an ideal wing: a lift distribution that is not elliptical, the fuselage in the middle of the wing, and the friction and pressure drag that grow as the angle of attack rises. One relation that needs only the geometry is (Corke, 2003, Chapter 4)

$$
e = 0.98\left[1 - \left(\frac{d_f}{b}\right)^{2}\right]
$$

For the example,

$$
e = 0.98 \times \left[1 - \left(\frac{0.12}{1.43}\right)^{2}\right] = 0.973
$$

:::{warning} This relation is optimistic
The relation counts only the span that the fuselage takes away from the wing. In this course we take 0.70 to 0.85 as the usual range of the Oswald efficiency of a complete aircraft. The value of 0.973 is above that range. The example keeps it, because the relation gives it. In your own work, state which relation you used, and show what your results become with a value from the usual range.
:::

## The clean polar

With $e$ we have the second coefficient of the polar:

$$
k = \frac{1}{\pi \times 0.973 \times 6.5} = 0.0503
$$

The {term}`clean polar` of the example is $C_D = 0.0369 + 0.0503\, C_L^2$ ({numref}`fig-clean-polar`). In these notes clean means without {term}`trim drag`. The tail is in the build-up as a surface with friction, and the force it needs to balance the aircraft is not counted yet. [Page 5.4](trim.md) adds it. Many books use the word for an aircraft with the landing gear and the flaps retracted. Here the fixed landing gear is in the clean polar.

Two points of the polar go into the performance estimates. The first is the best {term}`lift-to-drag ratio` and the lift coefficient at which the aircraft reaches it:

$$
\left(\frac{L}{D}\right)_\text{max} = \frac{1}{2\sqrt{0.0503 \times 0.0369}} = 11.61
\qquad
C_L = \sqrt{\frac{0.0369}{0.0503}} = 0.86
$$

At this point the induced drag equals the zero-lift drag. On the plot it is where a line from the origin touches the polar.

The second is the cruise point. At 24 m/s the dynamic pressure is $0.5 \times 1.225 \times {24}^{2} = 352.8$ Pa, and with the wing loading of 112.3 N/m²,

$$
C_L = \frac{112.3}{352.8} = 0.318
\qquad
C_D = 0.0369 + 0.0503 \times {0.318}^{2} = 0.0420
$$

The lift-to-drag ratio in cruise is $0.318 / 0.0420 = 7.6$. The induced part is $0.0503 \times {0.318}^{2} = 0.0051$, so the zero-lift drag is 88% of the cruise drag. The aircraft cruises well above the speed of its best lift-to-drag ratio, and at that speed a lower $C_{D_0}$ helps far more than a higher aspect ratio.

:::{figure} figures/p52-clean-polar.svg
:label: fig-clean-polar
:alt: Line plot of drag coefficient, from 0 to 0.16, against lift coefficient, from 0 to 1.6. The clean polar is a parabola that starts at the zero-lift drag of 0.0369 and rises to 0.135 at a lift coefficient of 1.4. A dashed straight line from the origin touches the polar at one point, the best lift-to-drag ratio of 11.61 at a lift coefficient of 0.86. An open marker at a lift coefficient of 0.318 shows the cruise at 24 m/s, with a lift-to-drag ratio of 7.6.
:width: 85%

Computed for the invented survey aircraft: the clean polar. The line from the origin with the lowest slope that still reaches the polar touches it at the best lift-to-drag ratio.
:::

## Back to the earlier chapters

Chapters 2 and 3 were computed with an assumed polar, and we can now check it. {numref}`tbl-polar-compare` compares the polar of this page with the one assumed in Chapter 2.

:::{table} The drag polar of the invented survey aircraft: assumed in Chapter 2, and built up on this page.
:label: tbl-polar-compare

| Quantity | Assumed in Chapter 2 | From this page |
| --- | ---: | ---: |
| Zero-lift drag coefficient, $C_{D_0}$ | 0.032 | 0.0369 |
| Oswald efficiency, $e$ | 0.78 | 0.973 |
| Induced drag factor, $k$ | 0.06278 | 0.0503 |
| Best lift-to-drag ratio | 11.16 | 11.61 |

:::

The zero-lift drag came out 15% above the assumption, and the landing gear is the largest reason. The best lift-to-drag ratio still came out higher, because of the Oswald efficiency, the number we trust least. With the build-up $C_{D_0}$ of 0.0369 and the assumed efficiency of 0.78, the best lift-to-drag ratio is 10.39, below the value of Chapter 2.

The design is a loop. The constraint diagram of Chapter 2 and the battery of Chapter 3 were computed with the assumed polar. With a new polar the design point moves, the takeoff weight changes, and the wing area with it. The wing area changes the Reynolds numbers and the wetted areas of this page. Run the steps again with the new values until the numbers stop moving. Write the build-up as code, so that each pass is short.

:::{admonition} Your RFP
:class: rfp

Assignment A5 uses the methods of this page.

- Which parts of your aircraft are in the airflow? Is the payload inside the fuselage or outside?
- What is the Reynolds number of each part at your cruise speed?
- What does your landing gear look like from the front, and what is its share of the drag? The RFP asks for a landing on a soft field. What does that do to the size of your wheels, and to their drag?
- Which relation did you use for the Oswald efficiency, and what happens to your results with a value from the usual range?
- How do your $C_{D_0}$ and your $e$ compare with the values in your constraint diagram? What do you run again?
:::

:::{important} Summary
- The zero-lift drag is the sum over the parts of friction coefficient, form factor, interference factor, and wetted area, divided by the wing area, plus the landing gear and the small items.
- Say what your zero-lift drag contains, and keep one wetted area for each part.
- The clean polar gives the best lift-to-drag ratio and the cruise point. Compare both coefficients with the earlier assumptions and repeat the earlier steps.
:::

:::{exercise} For discussion
:label: ex-drag-buildup

1. In the example the horizontal tail has a higher friction coefficient than the wing. Why?
2. The team replaces the round wire struts of the example with streamlined struts of the same frontal area. By how many drag counts does the zero-lift drag fall with the value of the table? Is that answer optimistic at the Reynolds number of these struts?
3. A team finds a zero-lift drag coefficient of 0.020 for an aircraft with a fixed landing gear. Name three things you would check in its build-up.
4. The cruise of the example is at a lift coefficient of 0.318, and its best lift-to-drag ratio is at 0.86. Does the aircraft have to fly faster or slower to reach it? Why might the team still cruise where it does?
:::

## References

- Corke, T. C. (2003). *Design of Aircraft*. Prentice Hall. Chapter 4.
- Hoerner, S. F. (1965). *Fluid-Dynamic Drag*. Published by the author. Chapter 3.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 12.
- Torenbeek, E. (1982). *Synthesis of Subsonic Airplane Design*. Delft University Press. Appendix B.

---
title: "8.5 Built-up structure: boom idealization and shear flow"
short_title: 8.5 Built-up structure and shear flow
---

Pages 8.2 to 8.4 sized the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) in its baseline construction: a single {term}`spar` carries wing bending and shear, and a {term}`keel` carries the fuselage loads. Many small aircraft instead use built-up construction, where the wing forms a torsion box of two spars, {term}`ribs <Rib>`, and {term}`stringers <Stringer>` wrapped in covering film, and the fuselage consists of {term}`frames <Frame>` and longerons (fuselage stringers) under the same film without a keel. The applied loads remain unchanged; only the cross-sectional model changes. This page applies boom-and-panel idealization first to the root of an alternative built-up wing under the governing root loads from [page 8.2](wing-and-tail.md), and then to a ring frame in a built-up fuselage. All dimensions and material properties for this built-up structure, including the covering film, are representative values assumed for these notes; the baseline example aircraft retains its spar-and-foam wing.

:::{note} Key takeaways
- A built-up cross section is idealized into discrete booms carrying bending direct stress and thin panels between them carrying constant shear flow.
- Covering film contributes a small effective area to booms on the tension side and nothing on the compression side; in shear it acts as a tension field that pulls stiffeners laterally and adds axial compression.
- Closed-cell shear flow is found in two stages: cut the cell to compute the open-section shear flow around the perimeter, then superpose a constant closing flow so the internal shear flows match the applied moment.
- Every panel, stiffener, rib, and frame requires a positive margin of safety at ultimate load; between ribs, a stringer acts simultaneously as a column and as a beam under the film's lateral pull, so the rib pitch must satisfy both failure modes.
:::

## Same loads, another idealization

The analysis proceeds in ten steps ({numref}`fig-sf-workflow`): steps 1 to 5 determine the bending direct stresses, steps 6 and 7 determine the {term}`shear flow`, and steps 8 to 10 check component margins of safety.

:::{figure} figures/p85-workflow.svg
:label: fig-sf-workflow
:alt: Flow chart of ten numbered boxes in two columns, read down the left column and then the right. Left column: 1, loads V, M, T at the station; 2, idealize the section into booms and panels; 3, boom areas, stiffener and film share; 4, centroid and second moments of the booms; 5, direct stress in each boom. Right column: 6, cut and walk, the open-section flow q b; 7, close the cell, q s 0 and T over 2A; 8, panels in shear, stiffeners as columns; 9, ribs collect, frames diffuse; 10, one margin per component. Boxes 1 and 10, the input and the result, are shaded.
:width: 80%

Schematic of the ten-step boom idealization procedure; shaded boxes indicate the input loads and final margins. The applied loads come from the beam analysis of pages 8.1 and 8.2; only the cross-section model is new.
:::

The central quantity linking these steps is shear flow.

:::{prf:definition} Shear flow
:label: def-shear-flow

The **shear flow** $q$ in a thin wall is the shear force carried per unit length of the wall, $q = \tau t$, where $\tau$ is the shear stress and $t$ is the wall thickness. Its units are N/mm. Along any panel that carries no direct stress, $q$ is constant.
:::

## The alternative wing box

The wing box uses two spars at 15% and 60% of the chord, located 41.1 mm and 164.4 mm aft of the leading edge on the 274 mm root chord ({numref}`fig-sf-section`). Each spar consists of 6 × 3 mm spruce caps joined by a 3 mm vertical-grain balsa web. A single 4 × 4 mm spruce stringer runs along each skin at 37.5% chord, midway between the spars. Vertical-grain balsa ribs 2 mm thick maintain the airfoil contour, starting at a trial rib pitch of 80 mm. A 0.040 mm polyester covering film (called the film below) closes the box. Measured between outer airfoil surfaces, the box is 35.0 mm deep at the front spar and 25.4 mm deep at the rear spar; because the {term}`booms <Boom>` sit at the cap centroids, the idealized web heights are slightly smaller. {numref}`tbl-sf-materials` summarizes the assumed material properties.

:::{figure} figures/p85-section.svg
:label: fig-sf-section
:alt: The SD7062 airfoil at the root, leading edge on the left, with a chord dimension of 274 millimeters below it. The front spar at 15 percent and the rear spar at 60 percent of the chord each have two small gold spruce caps of 6 by 3 millimeters joined by a light balsa web 3 millimeters thick with its grain vertical. Two small gold squares on the top and bottom surface at 37.5 percent of the chord, midway between the spars, are the spruce stringers of 4 by 4 millimeters. The outline of the airfoil is the covering film, 0.040 millimeters thick.
:width: 85%

Scale schematic of the alternative built-up wing box at the root using assumed dimensions. Spruce members (gold) carry bending direct stress; the balsa webs and covering film carry shear.
:::

:::{table} Assumed material properties for the alternative wing box (representative values for these notes).
:label: tbl-sf-materials

| Part | Material | Size | Modulus, MPa | Allowable, MPa |
| --- | --- | --- | ---: | ---: |
| Spar caps, stringers | spruce | caps 6 × 3 mm, stringers 4 × 4 mm | $E$ = 9,000 | 40 in tension and compression |
| Spar webs, ribs | balsa, grain vertical | webs 3 mm, ribs 2 mm | $G$ = 150 | 1.0 in shear |
| Covering | polyester film | 0.040 mm | $E$ = 3,500; as a complete {term}`tension field`, $G = E/4$ = 875 | 80 in tension |

:::

The applied loads are the governing root loads from [page 8.2](wing-and-tail.md): the positive limit {term}`load factor` of 3.8 at {term}`dive speed` $V_D$, computed with the Chapter 3 weight as in pages 8.1 and 8.2. At {term}`limit load`, the outboard wing produces a root shear $V_z$ = 71.489 N, an upward-tip bending moment $M$ = 22.560 N·m, and a nose-down pitching moment $T_{cm}$ = −3.122 N·m about the quarter-chord line (integrated from the airfoil section moments outboard of the root). The root lift per unit span is $w$ = 126.1 N/m. All structural checks are evaluated at {term}`ultimate load`, 1.5 times limit load.

## Booms and panels

Stiffeners (spar caps and stringers) carry the spanwise normal stress, or direct stress. Thin skins perform poorly in compression: metal skins buckle at low stress, and covering film wrinkles almost immediately. The idealization lumps all direct-stress-carrying area into discrete points and models the intervening walls as pure shear panels ({numref}`fig-sf-idealized`).

:::{prf:definition} Boom and panel
:label: def-boom

A **boom** is a concentrated area located at a stiffener that carries all direct stress at that station around the cross section. A **panel** is the thin wall connecting two adjacent booms; it carries a constant shear flow and no direct stress. Booms are numbered sequentially around the perimeter in the integration direction used below, with panel $k$ spanning from boom $k$ to boom $k + 1$.
:::

:::{figure} figures/p85-idealized.svg
:label: fig-sf-idealized
:alt: The wing box as six gold discs, the booms, numbered 1 to 3 along the top from the front spar to the rear spar and 4 to 6 back along the bottom, joined by six panels whose numbers are boxed. Arrowheads show the walk, clockwise, and the front web has a gap labeled cut; the two webs are heavy lines and the four film panels thin. A small open circle inside the box is the centroid, with a y axis pointing aft and a z axis pointing up. A vertical dash-dot line at 0.317 of the chord is the shear center, and a heavy upward arrow below the box at the quarter chord is the shear V z on the lift line.
:width: 90%

Schematic of the idealized wing box showing six booms (plain numbers), six panels (boxed numbers), the cut in the front web, and the clockwise integration direction. Because lift acts along the quarter-chord ahead of both the {term}`shear center` and centroid, it twists the box while bending it.
:::

A skin capable of carrying direct stress contributes part of its cross-sectional area to the booms at its two ends. For a panel of thickness $t_k$ and length $b_k$ between booms $i$ and $j$, the effective area of boom $i$ is (Megson, 2017)

:::{math}
:label: eq-sf-boom
B_i = A_{\text{st},i} + \sum_k \frac{t_k b_k}{6}\left(2 + \frac{\sigma_j}{\sigma_i}\right)
:::

where $A_{\text{st},i}$ is the stiffener area at boom $i$, the sum runs over all adjacent panels, and $\sigma_j/\sigma_i$ is the direct-stress ratio across each panel. A panel under uniform stress assigns half of its area to each boom; a panel with one end on the neutral axis assigns one-third of its area to the opposite boom.

Because covering film behaves differently from rigid metal skin, five modeling rules apply:

- **Compression side.** The film wrinkles immediately and carries no compression, so the boom area equals the stiffener area alone.
- **Tension side.** The film contributes its share from [](#eq-sf-boom), weighted by the modulus ratio $E_\text{film}/E_\text{st}$ = 3,500/9,000 = 0.389.
- **Webs.** With vertical grain, a balsa shear web has negligible spanwise stiffness and contributes no boom area.
- **Shear.** In the four skin panels, the film carries shear as a tension field: it wrinkles along the compression diagonal and transmits shear through tension along the opposite diagonal (Bruhn, 1973).
- **Across the neutral axis.** For a film panel spanning the neutral axis, only its tension length $b_t$ is effective, adding $t\, b_t/3$ multiplied by $E_\text{film}/E_\text{st}$ to the tension-side boom. None of the wing-box panels cross the neutral axis, though fuselage panels do.

Because the neutral axis depends on the boom areas and the stress ratios depend on the neutral axis, the solution is iterative. Starting from the stiffener areas alone (18 mm² per spar cap, 16 mm² per stringer), compute the boom stresses, add the tension-side film contributions, and repeat. The first pass places the centroid 9.48 mm above the chord line, the second shifts it to 9.21 mm, and a third produces no further change. For boom 6 (the lower front spar cap), panel 5 (length 61.69 mm) is the only adjacent film panel, with stress ratio $\sigma_5/\sigma_6$ = 0.9003:

:::{math}
\begin{aligned}
B_6 &= 18 + \frac{0.040 \times 61.69}{6}\,(2 + 0.9003) \times 0.389 \\
&= 18.46\ \text{mm}^2
\end{aligned}
:::

The film increases any boom area by at most 5.9% ({numref}`tbl-sf-booms`). Airfoil camber already makes the cross section unsymmetric about a horizontal axis, and including tension-side film area on the bottom booms while leaving the top booms bare increases that asymmetry.

## Centroid, second moments, and direct stress

Because the booms carry all direct stress, the bending section properties depend solely on the boom areas and coordinates. The centroid lies at

:::{math}
:label: eq-sf-centroid
\bar{y} = \frac{\sum B_i\, y_i}{\sum B_i}, \qquad \bar{z} = \frac{\sum B_i\, z_i}{\sum B_i}
:::

and with $y_i$ and $z_i$ measured from the centroid ($y$ positive aft, $z$ positive upward), the second moments of area are

:::{math}
:label: eq-sf-second
I_{yy} = \sum B_i\, z_i^2, \qquad I_{zz} = \sum B_i\, y_i^2, \qquad I_{yz} = \sum B_i\, y_i z_i
:::

These are geometric section properties in mm⁴ rather than the mass moments of inertia of [page 8.6](mass-properties.md), which share the same symbols. For the example wing box, the centroid sits 102.78 mm aft of the leading edge (at 0.375 chord) and 9.21 mm above the chord line, giving $I_{yy}$ = 22,782 mm⁴, $I_{zz}$ = 277,404 mm⁴, and $I_{yz}$ = 2,278 mm⁴. Because $I_{yz}$ is nonzero, the unsymmetric bending formula applies (Megson, 2017):

:::{math}
:label: eq-sf-sigma
\sigma_i = \frac{M_y I_{zz} - M_z I_{yz}}{I_{yy} I_{zz} - I_{yz}^2}\, z_i + \frac{M_z I_{yy} - M_y I_{yz}}{I_{yy} I_{zz} - I_{yz}^2}\, y_i
:::

where $M_y$ and $M_z$ are the bending moments about the section $y$ and $z$ axes. When a section is symmetric about the $y$ axis ($I_{yz} = 0$) and $M_z = 0$, this expression reduces to $\sigma_i = M_y z_i / I_{yy}$. Positive lift bends the wing tips upward, putting the upper booms in compression. With $z$ positive upward, [](#eq-sf-sigma) yields compression at positive $z$ for a negative moment, so $M_y$ = −22,560 N·mm and $M_z = 0$. {numref}`tbl-sf-booms` lists the resulting boom stresses.

:::{table} Boom properties and direct stresses for the alternative wing box at the root. Coordinates are measured from the centroid ($y$ aft, $z$ up); compression is negative, and ultimate stress is 1.5 times limit.
:label: tbl-sf-booms

| Boom | Position | $y$, mm | $z$, mm | Area $B$, mm² | Stress at limit, MPa | Stress at ultimate, MPa |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | front spar cap, top | −61.68 | 15.17 | 18.00 | −15.53 | −23.30 |
| 2 | stringer, top | −0.03 | 17.97 | 16.00 | −17.81 | −26.71 |
| 3 | rear spar cap, top | 61.62 | 11.35 | 18.00 | −10.75 | −16.12 |
| 4 | rear spar cap, bottom | 61.62 | −11.07 | 18.52 | 11.47 | 17.21 |
| 5 | stringer, bottom | −0.03 | −14.70 | 16.94 | 14.56 | 21.85 |
| 6 | front spar cap, bottom | −61.68 | −16.83 | 18.46 | 16.18 | 24.26 |

:::

The top stringer experiences the highest direct stress because it sits farthest above the centroid. Using the symmetric bending formula would underestimate the compressive stress in boom 1 by 3%, since boom 1 sits far forward of the centroid:

:::{math}
\begin{aligned}
\sigma_1 &= \frac{M_y z_1}{I_{yy}} \\
&= \frac{-22{,}560 \times 15.17}{22{,}782} \\
&= -15.02\ \text{MPa}
\end{aligned}
:::

compared with −15.53 MPa from [](#eq-sf-sigma). Always use the unsymmetric form when your cross section is cambered or has unequal top and bottom boom areas.

## The open section: cut and walk

Force equilibrium alone cannot determine the shear flow in a closed cell because a constant circulating flow remains statically indeterminate. The first step makes the section statically determinate by cutting the front web (panel 6) and integrating clockwise around the cell starting from boom 1 ({numref}`fig-sf-idealized`): aft along the upper skin, down the rear web, forward along the lower skin, and up to the cut. The shear flow in the cut panel is zero. Passing each boom introduces a discrete jump in shear flow, while the flow stays constant across each panel. For vertical shear $V_z$ with zero horizontal shear, the open-section shear flow in panel $k$ is (Megson, 2017)

:::{math}
:label: eq-sf-qb
q_{b,k} = -\frac{V_z}{I_{yy} I_{zz} - I_{yz}^2} \sum_{i \le k} B_i \left(I_{zz} z_i - I_{yz} y_i\right)
:::

where $q$ is positive in the clockwise integration direction. For a symmetric section, this simplifies to $q_{b,k} = -(V_z/I_{yy}) \sum_{i \le k} B_i z_i$. Because $y_i$ and $z_i$ are measured from the centroid, summing over all six booms yields zero, verifying that the shear flow returns to zero at the cut. The open-section column of {numref}`tbl-sf-panels` lists these values: every $q_b$ is negative (counterclockwise), peaking in magnitude at −2.402 N/mm in the rear web.

## Closing the cell

Because the actual cell is closed, a constant closing shear flow $q_{s,0}$ is superposed around the entire perimeter so that the internal shear flows match the applied moment about a chosen reference point. Taking moments about the centroid, a constant flow $q$ along a straight panel generates a moment $q\,2A_k$, where $A_k$ is the triangular area swept from the reference point to that panel (positive clockwise). Summing over the cell gives $\sum q_k\, 2A_k$, and letting $2A = \sum 2A_k$ denote twice the enclosed cell area, moment equivalence yields

:::{math}
:label: eq-sf-close
\sum_k \left(q_{b,k} + q_{s,0}\right) 2A_k = T_O
\quad\Longrightarrow\quad
q_{s,0} = -\frac{\sum_k q_{b,k}\, 2A_k}{2A} + \frac{T_O}{2A}
:::

where $T_O$ is the applied moment about the reference point (positive nose up). The first term, $q_{s,0,V}$, closes the cell for $V_z$ acting through the centroid; the second term, $q_T = T_O/2A$, is the pure-torsion flow from Bredt's formula.

The panels are approximated as straight segments between boom centers; the actual film follows the airfoil contour and encloses 4,264 mm² between the spars, 15.5% more than the 3,691 mm² straight-panel polygon (for a curved skin in detailed design, use the true enclosed area). Using the straight-panel box, $2A$ = 7,382.0 mm² and $\sum q_{b,k}\, 2A_k$ = −8,703 N·mm, giving

:::{math}
\begin{aligned}
q_{s,0,V} &= \frac{8{,}703}{7{,}382.0} \\
&= 1.179\ \text{N/mm}
\end{aligned}
:::

The vertical shear acts along the quarter-chord lift line, 68.50 mm aft of the leading edge. That lies 102.78 − 68.50 = 34.28 mm ahead of the centroid, producing a nose-up moment $V_z\, e$ about the centroid with moment arm $e$. The total applied moment about the centroid and the torsional shear flow are

:::{math}
\begin{aligned}
T_O &= V_z\, e + T_{cm} \\
&= 71.489 \times 34.28 + (-3{,}122) \\
&= -671\ \text{N}{\cdot}\text{mm}
\end{aligned}
:::

:::{math}
\begin{aligned}
q_T &= \frac{-671}{7{,}382.0} \\
&= -0.091\ \text{N/mm}
\end{aligned}
:::

Adding $q_{s,0,V} + q_T$ to each open-section flow $q_b$ produces the closed-cell shear flows in {numref}`tbl-sf-panels` and {numref}`fig-sf-flows`.

:::{table} Panel geometry and limit-load shear flows for the alternative wing box at the root. Positive shear flows run clockwise in {numref}`fig-sf-idealized`; $2A_k$ is twice the area swept from the centroid to each panel.
:label: tbl-sf-panels

| Panel | From boom to boom | Length, mm | Twice the swept area, mm² | Open-section flow, N/mm | Total flow, N/mm |
| --- | --- | ---: | ---: | ---: | ---: |
| 1, top skin, front | 1 to 2 | 61.71 | 1,107.9 | −0.886 | 0.202 |
| 2, top skin, rear | 2 to 3 | 62.00 | 1,107.5 | −1.789 | −0.701 |
| 3, rear web | 3 to 4 | 22.42 | 1,381.3 | −2.402 | −1.314 |
| 4, bottom skin, rear | 4 to 5 | 61.76 | 905.8 | −1.728 | −0.640 |
| 5, bottom skin, front | 5 to 6 | 61.69 | 905.9 | −0.946 | 0.142 |
| 6, front web (the cut) | 6 to 1 | 31.99 | 1,973.6 | 0.000 | 1.088 |

:::

:::{figure} figures/p85-shear-flow.svg
:label: fig-sf-flows
:alt: Two drawings of the wing box at the same scale, the open section above and the closed cell below, with a light strip outside each panel whose width is proportional to the shear flow, the value beside it in newtons per millimeter, and an arrowhead on the wall for its direction. Open section: the front web is cut and carries zero, and every other flow runs against the walk, 0.886 and 1.789 forward along the top, 2.402 up the rear web, and 1.728 and 0.946 aft along the bottom. Closed cell: 1.088 up the front web, 0.202 aft and 0.701 forward along the top, 1.314 up the rear web, and 0.640 aft and 0.142 forward along the bottom.
:width: 80%

Computed limit-load shear flow in the alternative wing box at the root for the cut open section (top) and closed cell (bottom). Strip width is proportional to shear-flow magnitude, with arrowheads showing direction. Closing the cell redistributes shear from the rear web into the front web so both webs carry upward shear.
:::

Verify every closed-cell shear-flow solution with three equilibrium checks before sizing components:

1. **Vertical resultant equals $V_z$.** The front and rear webs carry 1.088 × 31.99 = 34.81 N and 1.314 × 22.42 = 29.46 N, totaling 64.27 N, while the inclined upper and lower skins carry the remaining 71.489 − 64.27 = 7.22 N.
2. **Horizontal resultant equals zero.** Horizontal force components in the upper and lower skins cancel identically.
3. **Internal moment equals applied moment.** Summing the moments of all six panel flows about the centroid recovers $T_O$ = −671 N·mm.

All three checks close for the flows in {numref}`tbl-sf-panels` within rounding of the printed digits. A single sign error during the open-section walk breaks the vertical-equilibrium check, so always run all three checks.

## The shear center

While bending direct stress is referenced to the centroid, torsional twist depends on a second section property, the shear center.

:::{prf:definition} Shear center
:label: def-shear-center

The **shear center** of a section is the point through which a shear force must act for the section to bend without twisting. A shear acting anywhere else adds a torque equal to the shear times its distance from the shear center.
:::

To locate the shear center, apply a unit shear $V_z$ = 1 at an unknown chordwise station and enforce zero twist. Because a closed cell's twist rate is proportional to $\oint q\, ds/(Gt)$, setting the twist integral to zero determines the closing flow $q_{s,0}$, and taking moments about the centroid gives the shear-center coordinate (Megson, 2017):

:::{math}
:label: eq-sf-sc
q_{s,0} = -\frac{\sum_k q_{b,k}\, b_k / (G_k t_k)}{\sum_k b_k / (G_k t_k)}, \qquad V_z\, \xi_s = -\left(\sum_k q_{b,k}\, 2A_k + 2A\, q_{s,0}\right)
:::

where $b_k$ is the length of panel $k$, $G_k t_k$ is its shear stiffness, and $\xi_s$ is the chordwise distance of the shear center aft of the centroid. When all panels share the same material, $G$ cancels; here it does not. A balsa web has $G t$ = 450 N/mm, whereas the covering film, using the effective shear modulus $G = E/4$ of a complete tension field (Bruhn, 1973), has $G t$ = 35.0 N/mm. Because the film is far more flexible in shear than the balsa webs, the shear center shifts toward the deeper front web. For the example box, the shear center sits 86.97 mm aft of the leading edge (at 0.317 chord), 15.8 mm ahead of the centroid at 0.375 chord.

Twisting of the wing box is driven by the torque about the shear center. Because the quarter-chord lift line lies 86.97 − 68.50 = 18.47 mm ahead of the shear center,

:::{math}
\begin{aligned}
T_\text{sc} &= V_z\, e_\text{sc} + T_{cm} \\
&= 71.489 \times 18.47 + (-3{,}122) \\
&= -1{,}802\ \text{N}{\cdot}\text{mm}
\end{aligned}
:::

which is nose down because the cambered airfoil's nose-down pitching moment outweighs the nose-up moment from lift. Note that the panel shear flows are independent of the reference point: recomputing them about the shear center using $T_\text{sc}$ yields the exact same six values.

## Panel checks

A balsa web resists shear flow through shear stress $\tau = q/t$, whereas a tension-field film resists it through diagonal tensile stress equal to twice the nominal shear stress, $2q/t$ (Bruhn, 1973). Check the webs against balsa's shear allowable and the film against its tensile allowable, computing a {term}`margin of safety` (M.S.) for each. Among the webs, the rear web carries the highest shear flow:

:::{math}
\begin{aligned}
q_u &= 1.5 \times 1.314 \\
&= 1.971\ \text{N/mm}
\end{aligned}
:::

:::{math}
\begin{aligned}
\tau &= \frac{1.971}{3} \\
&= 0.657\ \text{MPa} \\
\text{M.S.} &= \frac{1.0}{0.657} - 1 \\
&= 0.52
\end{aligned}
:::

Among the skin panels, panel 2 (the aft upper skin) carries the highest limit shear flow at 0.701 N/mm:

:::{math}
\begin{aligned}
\sigma &= \frac{2 \times 1.5 \times 0.701}{0.040} \\
&= 52.6\ \text{MPa} \\
\text{M.S.} &= \frac{80}{52.6} - 1 \\
&= 0.52
\end{aligned}
:::

## The film pulls on the stiffeners

A tension field also transfers loads into the surrounding stiffeners. Its wrinkles form at an angle $\alpha$ to the span (45° in a complete tension field), imposing two secondary loads on each boundary member (Bruhn, 1973):

- **Lateral pull.** In the plane of the skin, the film pulls each bordering stiffener sideways with a distributed load $q \tan\alpha$ per unit span, equal to $q$ at 45° regardless of film thickness. A stringer between two film panels experiences the net difference of their lateral pulls; a spar cap experiences the chordwise pull of its single adjacent film panel because its web braces it only vertically.
- **Added axial compression.** The spanwise component of diagonal film tension is reacted as compression in the bordering members, adding $q\, b \cot\alpha/2$ to each of the two edge stiffeners.

For the upper stringer between panels 1 and 2 at ultimate load,

:::{math}
\begin{aligned}
w &= 1.5 \times (0.701 - 0.202) \\
&= 0.748\ \text{N/mm}
\end{aligned}
:::

:::{math}
\begin{aligned}
\Delta P &= \frac{1.5 \times (0.202 \times 61.71 + 0.701 \times 62.00)}{2} \\
&= 41.95\ \text{N}
\end{aligned}
:::

so the tension field adds 41.95/16 = 2.62 MPa of axial compression, raising the stringer's total axial compressive stress to 26.71 + 2.62 = 29.33 MPa.

## Stringers as columns and beams

The top stringer can buckle between ribs well before reaching spruce's 40 MPa material allowable. Modeled as pinned at adjacent ribs, a square stringer of width $a \times a$ buckles at the Euler critical stress

:::{math}
:label: eq-sf-euler
\sigma_{cr} = \frac{\pi^2 E}{(KL/r_g)^2} = \frac{\pi^2 E\, a^2}{12\,(KL)^2}
:::

where $L$ is the rib pitch, $K$ = 1 is the pinned-pinned effective-length factor, and $r_g = a/\sqrt{12}$ is the square section's {term}`radius of gyration`. At the initial trial rib pitch of 80 mm,

:::{math}
\begin{aligned}
\sigma_{cr} &= \frac{\pi^2 \times 9{,}000 \times 4^2}{12 \times 80^2} \\
&= 18.51\ \text{MPa} \\
\text{M.S.} &= \frac{18.51}{29.33} - 1 \\
&= -0.37
\end{aligned}
:::

indicating column buckling failure. Because $\sigma_{cr}$ scales as $1/L^2$, halving the rib pitch quadruples the buckling stress. Reducing the pitch to 60 mm raises $\sigma_{cr}$ to 32.90 MPa, giving a column margin of 32.90/29.33 − 1 = 0.12; pure column buckling alone would allow a pitch up to 63.5 mm. Once $\sigma_{cr}$ exceeds the material allowable, material compression governs instead, so the column margin is $\min(\sigma_{cr}, \sigma_\text{allow})/|\sigma| - 1$.

Between ribs, the stringer also acts as a beam under the lateral film pull $w$. Clamped continuously across consecutive ribs, it develops a fixed-end bending moment $M = wL^2/12$ at each rib, with {term}`section modulus` $Z = a^3/6$ = 4³/6 = 10.67 mm³. Because axial compression amplifies lateral bending deflection, the bending stress is magnified by $1/(1 - \sigma_\text{ax}/\sigma_{cr})$ (Bruhn, 1973). Letting $\sigma_\text{ax}$ denote the total axial compressive stress (including tension-field compression), the combined beam-column stress is

:::{math}
:label: eq-sf-beam-column
\sigma = \sigma_\text{ax} + \frac{M/Z}{1 - \sigma_\text{ax}/\sigma_{cr}}
:::

At a 60 mm pitch, the lateral pull produces $M/Z$ = 0.748 × 60²/(12 × 10.67) = 21.03 MPa while axial stress sits at 29.33/32.90 = 0.891 of the Euler stress, driving [](#eq-sf-beam-column) to 222.3 MPa. That close to its buckling load, bending deflection amplifies severely and the stringer fails by a wide margin; the top rear spar cap and bottom stringer also fail. Shortening the rib pitch reduces the combined stress rapidly: it crosses the material allowable at 35.5 mm ({numref}`fig-sf-column`), though at 40 mm it still reaches 44.8 MPa. Reducing the pitch to 30 mm gives $\sigma_{cr}$ = 131.59 MPa, $M/Z$ = 0.748 × 30²/(12 × 10.67) = 5.26 MPa, and $\sigma_\text{ax}/\sigma_{cr}$ = 29.33/131.59 = 0.223, yielding

:::{math}
\begin{aligned}
\sigma &= 29.33 + \frac{5.26}{1 - 0.223} \\
&= 36.10\ \text{MPa} \\
\text{M.S.} &= \frac{40}{36.10} - 1 \\
&= 0.11
\end{aligned}
:::

so the example uses a 30 mm rib pitch; lateral bending from the film's tension field governs the spacing well before pure column buckling does. The spar caps also act as columns between ribs, but because the spar webs brace them vertically, they can buckle only laterally across their 6 mm width, giving a critical stress of 296.1 MPa at a 30 mm pitch. Enlarging the stringer cross section is the alternative adjustment, since $Z$ scales with $a^3$ and $\sigma_{cr}$ scales with $a^2$. Selecting the rib pitch trades added rib mass against stringer mass along the span (Niu, 1988).

:::{figure} figures/p85-stringer-column.svg
:label: fig-sf-column
:alt: A graph of the margin of safety of the top stringer against rib pitch, 20 to 80 millimeters, with a dash-dot line at zero labeled M.S. = 0. A solid curve, the column, is flat at 0.36 and then falls through zero at 63.5 millimeters; a filled circle at 60 millimeters passes and an open circle at 80 fails. A dashed curve, the beam-column with the film's pull, falls steeply through zero at 35.5 millimeters; a filled circle at 30 millimeters passes and an open circle at 40 fails.
:width: 85%

Computed top-stringer margin of safety versus rib pitch (filled markers pass, open markers fail). In pure column buckling the stringer passes up to a 63.5 mm pitch, whereas lateral bending from the tension field restricts the beam-column pitch to 35.5 mm.
:::

## Ribs collect the air load

Each rib collects aerodynamic load over its tributary bay (the spanwise distance between adjacent ribs) and transfers it into the spars. At a 30 mm rib pitch, the root bay carries

:::{math}
\begin{aligned}
\Delta L &= w \times \text{pitch} = 126.1 \times 0.030 \\
&= 3.78\ \text{N}
\end{aligned}
:::

at limit load. A common rough estimate splits this bay load equally at 1.89 N per spar. However, bay lift acts at the quarter-chord, which by itself sends the front spar a fraction

:::{math}
\begin{aligned}
\frac{x_\text{rs} - 0.25}{x_\text{rs} - x_\text{fs}} &= \frac{0.60 - 0.25}{0.60 - 0.15} \\
&= 0.7778
\end{aligned}
:::

or 78% of the bay lift. The bay also carries a nose-down airfoil pitching moment at $V_D$:

:::{math}
\begin{aligned}
M_\text{bay} &= q_D\, c^2 C_{m_0} \times \text{pitch} = 1{,}112.85 \times 0.274^2 \times (-0.08) \times 30 \\
&= -200.5\ \text{N}{\cdot}\text{mm}
\end{aligned}
:::

Summing moments about the rear spar gives the front-spar reaction

:::{math}
\begin{aligned}
R_f &= \frac{\Delta L\,(x_\text{rs} - 0.25)\,c + M_\text{bay}}{(x_\text{rs} - x_\text{fs})\,c} = \frac{3.78 \times 95.90 + (-200.5)}{123.30} \\
&= 1.31\ \text{N}
\end{aligned}
:::

leaving 3.78 − 1.31 = 2.47 N (65% of the bay lift) on the rear spar because the nose-down pitching moment shifts load aft. The rib web is checked in shear at both spars. At the rear spar, across the 22.42 mm height between cap centers, the rib web carries 2.47/22.42 = 0.110 N/mm; at ultimate load in the 2 mm balsa web, $\tau$ = 1.5 × 0.110/2 = 0.0825 MPa, yielding a margin of 1.0/0.0825 − 1 = 11.12. A rib this lightly loaded is governed by fabrication and handling loads rather than flight loads. This worked example omits rib-cap bending under the bay load (roughly $\Delta L\, w_\text{box}/8$ across the box width $w_\text{box}$), cap-to-web glue joints, a sheeted leading-edge D-box, and thin-flange crippling, all of which must be checked on a complete wing design.

## A fuselage section

A built-up fuselage of frames, longerons, and covering film follows the same idealization, treating the longerons as booms (for example, six longerons evenly spaced around a circular cross section). Bending moment and shear come from the fuselage beam analysis of [page 8.4](fuselage-and-margins.md), where the tail {term}`balance load` bends the aft fuselage with its top in tension. Because the film contributes effective area only on the tension side, the neutral axis shifts away from the geometric center toward the tension side; iterate as for the wing box, applying the fifth film rule to panels crossing the neutral axis. Cut one panel, integrate around the perimeter with [](#eq-sf-qb), and close the cell. Side force on the vertical tail acts above the fuselage axis and applies a torque $T$ carried as a constant shear flow $T/2A$ (Megson, 2017). Each longeron acts as a beam-column spanning the frame pitch under the film's tension-field pull, just like a wing stringer. Check the governing station where bending moment, shear, and fin torque combine most severely.

## Frames diffuse concentrated loads

Without a keel, every concentrated load (wing, landing gear, tail, and motor) enters the fuselage through a structural frame. The frame diffuses that load into the skin as a shear flow, which then transfers it to the rest of the airframe. For a circular ring frame of radius $R$ loaded by a radial point force $P$ and reacted by the skin, the shear flow is (Bruhn, 1973)

:::{math}
:label: eq-sf-ring
q = \frac{P \sin\theta}{\pi R}
:::

where $\theta$ is measured around the circumference from the load point ({numref}`fig-sf-ring`). The shear flow vanishes at the load and peaks at the sides ($\theta$ = 90°). The ring frame also bends under this load, with its maximum bending moment at the load application point, a classical result stated here without derivation (Bruhn, 1973; Megson, 2017):

:::{math}
:label: eq-sf-ring-m
|M|_\text{max} = 0.239\, P R
:::

A numerical strain-energy solution gives 0.2387, matching the classical coefficient. As {numref}`fig-sf-ring-moment` shows, the bending moment reverses sign around the circumference, reaching −0.102 at 75° from the load and 0.080 at the bottom (in units of $P R$). In addition to bending, the ring carries a hoop force: taking moments about the center of the half-ring yields a hoop tension $N = 0.239\,P$ at the load point, sharing the same numerical coefficient for this loading.

:::{figure} figures/p85-ring-frame.svg
:label: fig-sf-ring
:alt: A circle, the ring frame, with a heavy arrow pulling straight up at the top, labeled P equals 112.12 newtons, the wing, and a radius R at the angle theta from the vertical. Outside the circle a light crescent on each side, zero at the top and the bottom and widest at the sides, is the shear flow of the film, labeled q equals 0.595 newtons per millimeter at the right side. Arrowheads in the crescents point down around the ring on both sides. Below the ring the formula reads skin flow, q equals P sine theta over pi R.
:width: 60%

Schematic of a ring frame loaded upward at the top by the wing reaction. The surrounding film reacts the load with a shear flow proportional to $\sin\theta$, vanishing at the top and bottom and peaking at the sides.
:::

:::{figure} figures/p85-ring-moment.svg
:label: fig-sf-ring-moment
:alt: A graph of the bending moment of the ring over P R against the angle from the load, from 0 to 360 degrees; positive values put the outer face in tension. The curve starts at 0.239 at the load, falls through zero to a minimum of minus 0.102 at 75 degrees, and rises through zero to 0.080 at the bottom, at 180 degrees. The second half is its mirror image, back to 0.239 at 360 degrees. Filled markers show the quoted values.
:width: 85%

Computed bending moment around the ring frame in units of $P R$ (positive when the outer face is in tension); markers indicate the values cited in the text. Peak bending occurs at the load point, governing the frame cross section, while peak skin shear flow occurs at the sides.
:::

Consider a built-up version of the example fuselage fitted with a 3 × 14 mm birch plywood ring frame of radius 60 mm (the fuselage radius) at the wing station. At the limit load factor, the wing pulls upward on this frame with the inertia weight of all non-wing components plus the tail download reacted by wing lift. Because the frame belongs to the fuselage, this check uses the [page 8.6](mass-properties.md) weight build-up rather than the Chapter 3 estimate: 35.23 N with the camera installed, of which the wing panels and spar contribute 8.09 N. At $V_D$, the tail balance load is $L_t$ = −8.99 N, the larger download of the two pull-up cases from [page 8.4](fuselage-and-margins.md). The full-elevator case at $V_D$ from that page governs the keel, but because it occurs at 1 g it pulls on this frame with only 96.35 N. For the governing pull-up,

:::{math}
\begin{aligned}
P &= n\,(W - W_\text{wing}) - L_t \\
&= 3.8 \times (35.23 - 8.09) - (-8.99) \\
&= 112.12\ \text{N}
\end{aligned}
:::

:::{math}
\begin{aligned}
q_\text{max} &= \frac{112.12}{\pi \times 60} \\
&= 0.595\ \text{N/mm}
\end{aligned}
:::

:::{math}
\begin{aligned}
|M|_\text{max} &= 0.239 \times 112.12 \times 60 \\
&= 1{,}608\ \text{N}{\cdot}\text{mm}
\end{aligned}
:::

:::{math}
\begin{aligned}
N &= 0.239 \times 112.12 \\
&= 26.8\ \text{N}
\end{aligned}
:::

At the load point, hoop tension adds directly to outer-face bending tension. With section modulus $Z = b h^2/6$ = 3 × 14²/6 = 98 mm³ and cross-sectional area $A$ = 3 × 14 = 42 mm², the ultimate tensile stress is

:::{math}
\begin{aligned}
\sigma &= 1.5 \times \left(\frac{1{,}608}{98} + \frac{26.8}{42}\right) \\
&= 25.57\ \text{MPa} \\
\text{M.S.} &= \frac{30}{25.57} - 1 \\
&= 0.17
\end{aligned}
:::

compared against an assumed 30 MPa bending allowable for birch plywood. Using the outer skin radius of 60 mm for $R$ is slightly conservative for the bending moment because the centroid of a 14 mm deep frame lies near a 53 mm radius. At the sides, the tension-field film stress reaches 2 × 1.5 × 0.595/0.040 = 44.6 MPa, giving a margin of 80/44.6 − 1 = 0.79. If the wing instead bolts to a solid plywood bulkhead, analyze the bulkhead as a plate and check bolt-hole bearing and tear-out.

## One margin per component

{numref}`tbl-sf-margins` and {numref}`fig-sf-margins` compile every ultimate-load check for the alternative wing box. With a 30 mm rib pitch, every component achieves a positive margin; the 40 mm top-stringer row is included to show the failing beam-column check that drove the final spacing.

:::{table} Ultimate-load margins of safety for the alternative wing box at the root with a 30 mm rib pitch (stresses and allowables in MPa). Each boom is checked as a beam-column under tension-field pull, and each film panel is checked at twice its nominal shear stress against its tensile allowable.
:label: tbl-sf-margins

| Component | Failure mode | Stress | Allowable | Margin of safety |
| --- | --- | ---: | ---: | ---: |
| Boom 1, front cap, top | compression and bending | 25.2 | 40.0 | 0.59 |
| Boom 2, stringer, top | compression and bending | 36.10 | 40.0 | 0.11 |
| Boom 3, rear cap, top | compression and bending | 22.6 | 40.0 | 0.77 |
| Boom 4, rear cap, bottom | tension and bending | 19.6 | 40.0 | 1.05 |
| Boom 5, stringer, bottom | tension and bending | 24.8 | 40.0 | 0.61 |
| Boom 6, front cap, bottom | tension and bending | 24.8 | 40.0 | 0.61 |
| Panel 1, top skin, front | film in tension field | 15.2 | 80.0 | 4.28 |
| Panel 2, top skin, rear | film in tension field | 52.6 | 80.0 | 0.52 |
| Panel 3, rear web | web in shear | 0.657 | 1.00 | 0.52 |
| Panel 4, bottom skin, rear | film in tension field | 48.0 | 80.0 | 0.67 |
| Panel 5, bottom skin, front | film in tension field | 10.6 | 80.0 | 6.53 |
| Panel 6, front web | web in shear | 0.544 | 1.00 | 0.84 |
| Stringer, top, ribs 30 mm apart | column buckling | 29.33 | 40.0 | 0.36 |
| Stringer, top, ribs 40 mm apart | compression and bending | 44.8 | 40.0 | −0.11 |
| Rib web at the rear spar | web in shear | 0.0825 | 1.00 | 11.12 |

:::

:::{figure} figures/p85-margins.svg
:label: fig-sf-margins
:alt: A horizontal bar chart of the margin of safety at ultimate for fifteen rows in three groups, with a dash-dot line at zero labeled M.S. = 0. Booms 1 to 6, as beam-columns, have 0.59, 0.11, 0.77, 1.05, 0.61, and 0.61, and panels 1 to 6 have 4.28, 0.52, 0.52, 0.67, 6.53, and 0.84. The top stringer as a column with ribs 30 millimeters apart has 0.36; with ribs 40 millimeters apart it has minus 0.11, a short hatched bar to the left of zero and the only failing row; the rib web at the rear spar has 11.12. The bars of 4.28, 6.53, and 11.12 are cut at 2.0 with a slash and carry their values.
:width: 80%

Computed ultimate-load margins of safety for the alternative wing box at a 30 mm rib pitch. Every built component passes, with the top stringer (boom 2) governing; the hatched bar shows the same stringer failing at a 40 mm pitch.
:::

Each failure mode points directly to a sizing parameter. Identify the controlling variable in its governing equation, adjust it, rerun the full margin table, and note which rows shift:

- **Boom stress.** Increase cap area or box depth so $I_{yy} = \sum B z^2$ grows and direct stress drops.
- **Web or film shear.** Thicken the web ($\tau = q/t$) or deepen the box to enlarge the enclosed cell area.
- **Stiffener column or beam-column.** Reduce the rib or frame pitch (raising $\sigma_{cr} \propto 1/L^2$ while cutting film-induced bending $\propto L^2$) or enlarge the stiffener cross section.
- **Rib web.** Deepen the rib, thicken the web, or shorten the rib pitch.
- **Frame bending.** Deepen the frame ($Z \propto h^2$) or add a second frame to share the concentrated load $P$.

Choose the lightest modification that produces a positive margin at ultimate load, and document the installed part.

:::{admonition} Your RFP
:class: rfp

Assignment A8 applies these methods if your team designs a built-up wing box or a frame-and-longeron fuselage.

- Which structural members carry direct stress, and which carry shear only? Which skins or coverings receive boom-area credit, and on which side of the neutral axis?
- How did you number your booms and panels, where did you place the cut, and which integration direction did you follow?
- Do your closed-cell shear flows satisfy all three equilibrium checks, and what are the numerical residuals?
- Where does your wing box's shear center lie relative to the lift line and centroid, and what torque about the shear center do your applied loads generate?
- What is the unsupported length of each stringer or longeron, what lateral and axial loads does your covering impose on it, and does it pass as a beam-column at ultimate load?
- How did you distribute bay air loads between spars, and how does each concentrated load enter your fuselage structure?
- Which row of your margin table is lowest, and which design variable would you modify if its margin turned negative?
:::

:::{important} Summary
- Only the cross-sectional model changes: discrete booms carry direct bending stress, panels carry constant shear flow $q = \tau t$, and covering film contributes boom area (weighted by $E_\text{film}/E_\text{st}$) only on the tension side while transmitting shear as a tension field.
- Closed-cell shear flow follows three steps: cut the cell to compute open-section flow $q_b$, close the cell with a constant flow from moment equivalence plus $T/2A$, and verify vertical force, horizontal force, and moment equilibrium; wing twist is driven by torque about the shear center.
- Check webs at $q/t$, tension-field film at $2q/t$, and stiffeners as beam-columns over the rib or frame pitch including lateral film pull and added axial compression; report an ultimate-load margin of safety for every boom, panel, rib, and frame.
:::

:::{exercise} For discussion
:label: ex-shear-flow

1. Suppose the rear spar of the example box moves from 60% to 70% chord. Which of the ten analysis steps change, and which margin rows would you expect to increase or decrease?
2. Suppose you erroneously credit the covering film on the compression side with its full boom share instead of zero. In which direction do the boom areas, neutral axis, and top-stringer margin shift, and why is that assumption unconservative?
3. Your closed-cell shear flows produce a vertical resultant 8% above $V_z$. Identify two places in the open-section integration where a sign error could cause that discrepancy.
4. A second fuselage frame placed a short distance aft of the first shares the wing reaction. How would you distribute $P$ between the two frames, and what load does the skin panel between them now carry?
5. A circular fuselage cross section has six identical longerons spaced evenly under covering film, bent with its top in tension by the tail balance load. Which booms receive tension-side film credit, which way does the neutral axis shift, and which panels cross it? If you then add a side load on the vertical tail, in which panels do the shear and torsional flows add?
6. Hold the rib pitch at 60 mm and instead size a larger square spruce stringer that passes the beam-column check. Which option weighs less over the full wing span: enlarging the stringer or adding extra ribs?
:::

## References

- Bruhn, E. F. (1973). *Analysis and Design of Flight Vehicle Structures*. Jacobs Publishing.
- Megson, T. H. G. (2017). *Aircraft Structures for Engineering Students* (6th ed.). Butterworth-Heinemann.
- Niu, M. C. Y. (1988). *Airframe Structural Design*. Conmilit Press.

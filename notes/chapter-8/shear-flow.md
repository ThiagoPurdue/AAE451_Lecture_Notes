---
title: "8.5 Built-up structure: boom idealization and shear flow"
short_title: 8.5 Built-up structure and shear flow
---

Pages 8.2 to 8.4 sized the example aircraft as it is built: one {term}`spar` is the beam of the wing, and a {term}`keel` is the beam of the fuselage. Many model aircraft are built up instead. The wing is a box of two spars, {term}`ribs <Rib>`, and {term}`stringers <Stringer>` under a covering film, and the fuselage is a set of {term}`frames <Frame>` and longerons (the stringers of a fuselage) under the same film, with no keel. The loads stay the same; only the model of the cross section changes. This page applies the method to the wing root of an alternative built-up wing for the example aircraft, under the governing root loads of [page 8.2](wing-and-tail.md), and then to one ring frame of a built-up fuselage. Every size and material property of this structure is invented for these notes, and so are the properties of the film. The example aircraft keeps its spar-and-foam wing.

:::{note} Key takeaways
- A built-up section is idealized into booms, which carry the direct stress of bending, and panels between them, which carry a constant shear flow.
- A covering film adds a small area to the booms on the tension side and none on the compression side; it carries shear as a tension field, which pulls the stiffeners sideways and compresses them.
- The shear flow of a closed cell is found in two steps: cut the cell and walk around it to get the open-section flow, then add one constant flow so the flows give the same moment as the loads.
- Every panel, stiffener, rib, and frame gets one margin of safety at ultimate load; a stringer between ribs is a column and, under the film's pull, a beam, and the rib pitch must satisfy both.
:::

## Same loads, another idealization

The method has ten steps ({numref}`fig-sf-workflow`). Steps 1 to 5 find the direct stress of bending, steps 6 and 7 the {term}`shear flow`, and steps 8 to 10 the checks.

:::{figure} figures/p85-workflow.svg
:label: fig-sf-workflow
:alt: Flow chart of ten numbered boxes in two columns, read down the left column and then the right. Left column: 1, loads V, M, T at the station; 2, idealize the section into booms and panels; 3, boom areas, stiffener and film share; 4, centroid and second moments of the booms; 5, direct stress in each boom. Right column: 6, cut and walk, the open-section flow q b; 7, close the cell, q s 0 and T over 2A; 8, panels in shear, stiffeners as columns; 9, ribs collect, frames diffuse; 10, one margin per component. Boxes 1 and 10, the input and the result, are shaded.
:width: 80%

Schematic. The ten steps of the boom idealization; the shaded boxes are the input and the result. The loads come from the beam analysis of pages 8.1 and 8.2; only the model of the section is new.
:::

The quantity that ties the steps together is the shear flow.

:::{prf:definition} Shear flow
:label: def-shear-flow

The **shear flow** $q$ in a thin wall is the shear force carried per unit length of the wall, $q = \tau t$, where $\tau$ is the shear stress and $t$ the wall thickness. It is measured in N/mm. In a wall that carries no direct stress, $q$ is constant along the wall.
:::

## The alternative wing box

The box has two spars at 15% and 60% of the chord, at 41.1 mm and 164.4 mm from the leading edge of the 274 mm root chord ({numref}`fig-sf-section`). Each spar has spruce caps of 6 × 3 mm and a balsa web of 3 mm with its grain vertical. One spruce stringer of 4 × 4 mm runs along each of the top and bottom skins, at 37.5% of the chord, midway between the spars. Balsa ribs 2 mm thick hold the airfoil shape; their spacing, the rib pitch, starts at a trial value of 80 mm. A polyester covering film of 0.040 mm closes the box; we call it the film from here on. The box is 35.0 mm deep at the front spar and 25.4 mm deep at the rear spar, outside to outside; the {term}`booms <Boom>` sit at the cap centers, so the webs are shorter. {numref}`tbl-sf-materials` lists the assumed properties.

:::{figure} figures/p85-section.svg
:label: fig-sf-section
:alt: The SD7062 airfoil at the root, leading edge on the left, with a chord dimension of 274 millimeters below it. The front spar at 15 percent and the rear spar at 60 percent of the chord each have two small gold spruce caps of 6 by 3 millimeters joined by a light balsa web 3 millimeters thick with its grain vertical. Two small gold squares on the top and bottom surface at 37.5 percent of the chord, midway between the spars, are the spruce stringers of 4 by 4 millimeters. The outline of the airfoil is the covering film, 0.040 millimeters thick.
:width: 85%

Schematic. The root section of the alternative built-up wing box, to scale. All sizes are invented for this page. Spruce members, in gold, carry the direct stress of bending; the balsa webs and the film carry shear.
:::

:::{table} Assumed materials of the alternative box (invented values for these notes).
:label: tbl-sf-materials

| Part | Material | Size | Modulus, MPa | Allowable, MPa |
| --- | --- | --- | ---: | ---: |
| Spar caps, stringers | spruce | caps 6 × 3 mm, stringers 4 × 4 mm | $E$ = 9,000 | 40 in tension and compression |
| Spar webs, ribs | balsa, grain vertical | webs 3 mm, ribs 2 mm | $G$ = 150 | 1.0 in shear |
| Covering | polyester film | 0.040 mm | $E$ = 3,500; as a complete {term}`tension field`, $G = E/4$ = 875 | 80 in tension |

:::

The loads are those of the governing point of [page 8.2](wing-and-tail.md), the positive limit {term}`load factor` of 3.8 at the {term}`dive speed` $V_D$, computed with the Chapter 3 weight, as the wing and tail loads of pages 8.1 and 8.2 are. At the root, at {term}`limit load`, the semi-span puts on the section a shear $V_z$ = 71.489 N, a bending moment $M$ = 22.560 N·m that bends the tips up, and a pitching moment $T_{cm}$ = −3.122 N·m (nose down) about the quarter-chord line, the sum of the airfoil section moments outboard of the root. The lift per unit span at the root is $w$ = 126.1 N/m. All checks are made at {term}`ultimate load`, 1.5 times limit.

## Booms and panels

A stiffener (a spar cap or a stringer) carries direct stress, the normal stress along the span. A thin skin is a poor column: it buckles at a small compressive stress, and a film wrinkles at almost none. We therefore lump the direct-stress area into points and let the walls between them carry only shear ({numref}`fig-sf-idealized`).

:::{prf:definition} Boom and panel
:label: def-boom

A **boom** is a point area at a stiffener that carries all the direct stress at that point of the section. A **panel** is the wall between two neighboring booms; it carries a constant shear flow and no direct stress. Booms are numbered in order around the section, in the direction of the walk used below, and panel $k$ runs from boom $k$ to boom $k + 1$.
:::

:::{figure} figures/p85-idealized.svg
:label: fig-sf-idealized
:alt: The wing box as six gold discs, the booms, numbered 1 to 3 along the top from the front spar to the rear spar and 4 to 6 back along the bottom, joined by six panels whose numbers are boxed. Arrowheads show the walk, clockwise, and the front web has a gap labeled cut; the two webs are heavy lines and the four film panels thin. A small open circle inside the box is the centroid, with a y axis pointing aft and a z axis pointing up. A vertical dash-dot line at 0.317 of the chord is the shear center, and a heavy upward arrow below the box at the quarter chord is the shear V z on the lift line.
:width: 90%

Schematic. The idealized section: six booms (plain numbers), six panels (boxed numbers), the cut in the front web, and the walk. The lift acts on the quarter chord, ahead of both the {term}`shear center` and the centroid, so it twists the box as well as bending it.
:::

A skin that carries direct stress adds part of its area to the booms at its two ends. For a panel of thickness $t_k$ and length $b_k$ between boom $i$ and boom $j$, the share of boom $i$ is (Megson, 2017)

:::{math}
:label: eq-sf-boom
B_i = A_{\text{st},i} + \sum_k \frac{t_k b_k}{6}\left(2 + \frac{\sigma_j}{\sigma_i}\right)
:::

where $A_{\text{st},i}$ is the area of the stiffener at boom $i$, the sum runs over the panels beside it, and $\sigma_j/\sigma_i$ is the ratio of the direct stresses at the two ends of the panel. A panel with equal stress at both ends gives each boom half its area; a panel with one end on the neutral axis gives the other end a third.

A covering film needs its own rules. We use five on this page.

- **Compression side.** The film wrinkles and carries nothing, so the boom is the stiffener alone.
- **Tension side.** The film carries its share of [](#eq-sf-boom), reduced by the ratio of its modulus to that of the stiffener, $E_\text{film}/E_\text{st}$ = 3,500/9,000 = 0.389.
- **Webs.** A balsa web with its grain vertical is soft along the span and adds nothing.
- **Shear.** The film carries shear in the four skin panels as a tension field: it wrinkles along one diagonal and carries the shear as tension along the other (Bruhn, 1973).
- **Across the neutral axis.** A film panel with one end in tension and the other in compression counts only its tension length $b_t$: it adds $t\, b_t/3$, times $E_\text{film}/E_\text{st}$, to the boom at its tension end. No panel of this wing box crosses the neutral axis; the panels of a fuselage do.

The neutral axis depends on the boom areas, and the stress ratios depend on the neutral axis, so we iterate. We start from the stiffeners alone (18 mm² for a cap, 16 mm² for a stringer), compute the stresses, add the film shares on the tension side, and repeat. The first pass puts the centroid 9.48 mm above the chord line, the second 9.21 mm, and a third changes nothing. For boom 6, the bottom cap of the front spar, the only film panel beside it is panel 5, 61.69 mm long, and the stress ratio is $\sigma_5/\sigma_6$ = 0.9003:

:::{math}
\begin{aligned}
B_6 &= 18 + \frac{0.040 \times 61.69}{6}\,(2 + 0.9003) \times 0.389 \\
&= 18.46\ \text{mm}^2
\end{aligned}
:::

The film adds at most 5.9% to a boom ({numref}`tbl-sf-booms`). The camber of the airfoil already makes the section unsymmetric about a horizontal axis; bare booms on top and slightly larger booms below add to that.

## Centroid, second moments, and direct stress

With the booms carrying all the direct stress, the section properties come from the boom areas alone. The centroid is at

:::{math}
:label: eq-sf-centroid
\bar{y} = \frac{\sum B_i\, y_i}{\sum B_i}, \qquad \bar{z} = \frac{\sum B_i\, z_i}{\sum B_i}
:::

and, with $y_i$ and $z_i$ measured from it ($y$ aft, $z$ up), the second moments of area are

:::{math}
:label: eq-sf-second
I_{yy} = \sum B_i\, z_i^2, \qquad I_{zz} = \sum B_i\, y_i^2, \qquad I_{yz} = \sum B_i\, y_i z_i
:::

These are section properties in mm⁴, not the mass moments of inertia of [page 8.6](mass-properties.md), which use the same symbols. For the box, the centroid is 102.78 mm from the leading edge, at 0.375 of the chord, and 9.21 mm above the chord line, with $I_{yy}$ = 22,782 mm⁴, $I_{zz}$ = 277,404 mm⁴, and $I_{yz}$ = 2,278 mm⁴. Because $I_{yz}$ is not zero, we use the general form of the bending stress (Megson, 2017):

:::{math}
:label: eq-sf-sigma
\sigma_i = \frac{M_y I_{zz} - M_z I_{yz}}{I_{yy} I_{zz} - I_{yz}^2}\, z_i + \frac{M_z I_{yy} - M_y I_{yz}}{I_{yy} I_{zz} - I_{yz}^2}\, y_i
:::

where $M_y$ and $M_z$ are the bending moments about the $y$ and $z$ axes of the section. For a section symmetric about the $y$ axis, $I_{yz} = 0$, and with $M_z = 0$ the formula reduces to $\sigma_i = M_y z_i / I_{yy}$. Lift bends the tips up and compresses the top of the box. With $z$ up, [](#eq-sf-sigma) gives compression at positive $z$ for a negative moment, so $M_y$ = −22,560 N·mm and $M_z = 0$. {numref}`tbl-sf-booms` gives the stress in every boom.

:::{table} Booms of the alternative box at the root. Coordinates from the centroid, $y$ aft and $z$ up; stresses negative in compression; ultimate is 1.5 times limit.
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

The top stringer carries the largest stress because it sits highest above the centroid. The symmetric form would be 3% unconservative for boom 1, which sits far forward of the centroid:

:::{math}
\begin{aligned}
\sigma_1 &= \frac{M_y z_1}{I_{yy}} \\
&= \frac{-22{,}560 \times 15.17}{22{,}782} \\
&= -15.02\ \text{MPa}
\end{aligned}
:::

against −15.53 MPa from [](#eq-sf-sigma). Use the general form whenever your section has camber or unequal booms top and bottom.

## The open section: cut and walk

Equilibrium alone does not fix the shear flow in a closed cell: one constant flow around it stays unknown. We first cut the cell. We cut the front web (panel 6) and walk around the cell from boom 1, clockwise in {numref}`fig-sf-idealized`: aft along the top, down the rear web, forward along the bottom, and up the front web. The flow in the cut panel is zero. Each boom we pass changes the flow by its share of the shear, and between booms the flow stays constant. For a vertical shear $V_z$ and no horizontal shear, the open-section flow in panel $k$ is (Megson, 2017)

:::{math}
:label: eq-sf-qb
q_{b,k} = -\frac{V_z}{I_{yy} I_{zz} - I_{yz}^2} \sum_{i \le k} B_i \left(I_{zz} z_i - I_{yz} y_i\right)
:::

with $q$ positive along the walk. For a symmetric section it reduces to $q_{b,k} = -(V_z/I_{yy}) \sum_{i \le k} B_i z_i$. The sum over all six booms is zero, because $y_i$ and $z_i$ are measured from the centroid, so the walk returns to zero flow at the cut. The open-section column of {numref}`tbl-sf-panels` lists the result: every $q_b$ is negative, so in the cut section the flow runs against the walk, and it is largest in the rear web, −2.402 N/mm.

## Closing the cell

The cut is not real. To close it we add one constant flow $q_{s,0}$ all around the cell, chosen so that the flows give the same moment about a reference point as the loads do. Take moments about the centroid. A constant flow $q$ along a straight panel has a moment $q\,2A_k$, where $A_k$ is the area swept from the reference point over the panel, positive for the clockwise walk. The moment of the whole cell is then $\sum q_k\, 2A_k$, and with $2A = \sum 2A_k$, twice the area of the cell, the condition

:::{math}
:label: eq-sf-close
\sum_k \left(q_{b,k} + q_{s,0}\right) 2A_k = T_O
\quad\Longrightarrow\quad
q_{s,0} = -\frac{\sum_k q_{b,k}\, 2A_k}{2A} + \frac{T_O}{2A}
:::

gives the closing flow. Here $T_O$ is the moment of the loads about the reference point, positive nose up. The first term, $q_{s,0,V}$, is the closing flow for $V_z$ acting through the centroid; the second, $q_T = T_O/2A$, is the flow of pure torsion (Bredt's formula).

The panels are taken straight between the boom centers, but the film follows the airfoil and encloses 4,264 mm² between the spars, 15.5% more than the 3,691 mm² of the straight panels; for a curved skin, use the enclosed area. For the box, $2A$ = 7,382.0 mm² and $\sum q_{b,k}\, 2A_k$ = −8,703 N·mm, so

:::{math}
\begin{aligned}
q_{s,0,V} &= \frac{8{,}703}{7{,}382.0} \\
&= 1.179\ \text{N/mm}
\end{aligned}
:::

The shear acts on the lift line, the quarter chord, at 68.50 mm from the leading edge. That is 102.78 − 68.50 = 34.28 mm ahead of the centroid, so the shear has a nose-up moment $V_z\, e$ about it, with $e$ that arm. The moment of the loads about the centroid and the flow of torsion are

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

Adding $q_{s,0,V} + q_T$ to every $q_b$ gives the total flows of {numref}`tbl-sf-panels` and {numref}`fig-sf-flows`.

:::{table} Panels of the alternative box at the root, limit load. Flows positive along the walk (clockwise in {numref}`fig-sf-idealized`); $2A_k$ is twice the area swept from the centroid over the panel.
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

Shear flow in the root section of the alternative box at limit load, computed. The open section is above and the closed cell below; strip width is proportional to the flow. The values are magnitudes; the arrowheads give the direction. Closing the cell moves flow from the rear web into the front web, and both webs then carry the shear upward.
:::

Check every closed-cell solution three ways before using it.

1. **Vertical resultant equals $V_z$.** The two vertical webs carry 1.088 × 31.99 = 34.81 N and 1.314 × 22.42 = 29.46 N, together 64.27 N. The sloping skins carry the other 71.489 − 64.27 = 7.22 N.
2. **Horizontal resultant equals zero.** The top and bottom skins carry equal and opposite horizontal forces.
3. **Moment equals the moment of the loads.** The moment of the six total flows about the centroid is $T_O$ = −671 N·mm.

All three hold for the flows of {numref}`tbl-sf-panels` to the rounding of the printed values. A sign error in one term of the walk breaks the first check, so do not skip it.

## The shear center

The centroid is the reference for the direct stress. Twist depends on a second point, the shear center.

:::{prf:definition} Shear center
:label: def-shear-center

The **shear center** of a section is the point through which a shear force must act for the section to bend without twisting. A shear acting anywhere else adds a torque equal to the shear times its distance from the shear center.
:::

To find it, apply a unit shear $V_z$ = 1 at an unknown chordwise position and require zero twist. The rate of twist of a closed cell is proportional to $\oint q\, ds/(Gt)$, so zero twist gives the closing flow, and moments about the centroid give the position (Megson, 2017):

:::{math}
:label: eq-sf-sc
q_{s,0} = -\frac{\sum_k q_{b,k}\, b_k / (G_k t_k)}{\sum_k b_k / (G_k t_k)}, \qquad V_z\, \xi_s = -\left(\sum_k q_{b,k}\, 2A_k + 2A\, q_{s,0}\right)
:::

where $b_k$ is the length of panel $k$, $G_k t_k$ its shear stiffness, and $\xi_s$ the distance of the shear center aft of the centroid. When every panel is of one material, $G$ cancels. Here it does not: a balsa web has $G t$ = 450 N/mm, and the film, with the effective shear modulus of a complete tension field, $G = E/4$ (Bruhn, 1973), has $G t$ = 35.0 N/mm. Because the film panels are soft in shear, the shear center lies toward the stiff webs. For the box the shear center is 86.97 mm from the leading edge, at 0.317 of the chord, 15.8 mm ahead of the centroid at 0.375 of the chord.

The torque that twists the box is the torque about the shear center. The lift line is 86.97 − 68.50 = 18.47 mm ahead of it, so

:::{math}
\begin{aligned}
T_\text{sc} &= V_z\, e_\text{sc} + T_{cm} \\
&= 71.489 \times 18.47 + (-3{,}122) \\
&= -1{,}802\ \text{N}{\cdot}\text{mm}
\end{aligned}
:::

nose down: the pitching moment of the cambered airfoil outweighs the nose-up moment of the lift. The flows do not depend on the reference point: built about the shear center with $T_\text{sc}$, they are the same six numbers.

## Panel checks

A balsa web carries its flow as shear stress, $\tau = q/t$. A film carries it as tension at twice the shear stress, $2q/t$ (Bruhn, 1973). Check the webs against the shear allowable of balsa and the film against its tensile allowable; each check gives a {term}`margin of safety`, M.S. The rear web carries the most:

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

The most loaded film panel is panel 2, the rear part of the top skin, with 0.701 N/mm at limit:

:::{math}
\begin{aligned}
\sigma &= \frac{2 \times 1.5 \times 0.701}{0.040} \\
&= 52.6\ \text{MPa} \\
\text{M.S.} &= \frac{80}{52.6} - 1 \\
&= 0.52
\end{aligned}
:::

## The film pulls on the stiffeners

A tension field also loads the members around the film. Its wrinkles run at an angle $\alpha$ to the span, 45° in a complete tension field, and pull on the members at their ends (Bruhn, 1973):

- **A sideways pull** on each edge member, in the plane of the skin, of $q \tan\alpha$ per unit span: at 45° the shear flow itself, whatever the film's thickness. A stringer between two film panels feels the difference of their pulls; a spar cap feels the chordwise pull of its one film panel, since its web braces it only in the plane of the web.
- **An added compression.** The field's tension along the span is reacted by the edge members: each panel adds $q\, b \cot\alpha/2$ to each of its two.

For the top stringer at ultimate, between panels 1 and 2,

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

so the film adds 41.95/16 = 2.62 MPa of compression, and the stringer carries 26.71 + 2.62 = 29.33 MPa.

## Stringers as columns and beams

The top stringer fails long before it reaches the 40 MPa allowable of spruce, first as a column between two ribs. Pinned at both ribs, a stringer of square section $a \times a$ buckles at the Euler stress

:::{math}
:label: eq-sf-euler
\sigma_{cr} = \frac{\pi^2 E}{(KL/r_g)^2} = \frac{\pi^2 E\, a^2}{12\,(KL)^2}
:::

where $L$ is the rib pitch, $K$ = 1 the effective-length factor of pinned ends, and $r_g = a/\sqrt{12}$ the {term}`radius of gyration` of the square section. With the first rib pitch of 80 mm,

:::{math}
\begin{aligned}
\sigma_{cr} &= \frac{\pi^2 \times 9{,}000 \times 4^2}{12 \times 80^2} \\
&= 18.51\ \text{MPa} \\
\text{M.S.} &= \frac{18.51}{29.33} - 1 \\
&= -0.37
\end{aligned}
:::

and the stringer buckles. Because $\sigma_{cr}$ varies as $1/L^2$, halving the rib pitch quadruples it. Ribs 60 mm apart give $\sigma_{cr}$ = 32.90 MPa, a margin of 32.90/29.33 − 1 = 0.12 as a column, and the column alone would allow a pitch of 63.5 mm. When the Euler stress rises above the allowable of the material, the allowable governs instead, so the column margin is $\min(\sigma_{cr}, \sigma_\text{allow})/|\sigma| - 1$.

Between the ribs the stringer is also a beam under the sideways pull $w$. Held by continuous ribs at both ends, it bends with $M = wL^2/12$ at the ribs, and its {term}`section modulus` is $Z = a^3/6$ = 4³/6 = 10.67 mm³. Because the stringer is in compression, its bending deflection adds to itself, and the bending stress grows by the factor $1/(1 - \sigma_\text{ax}/\sigma_{cr})$ (Bruhn, 1973). With $\sigma_\text{ax}$ the direct stress including the film's compression, the combined stress is

:::{math}
:label: eq-sf-beam-column
\sigma = \sigma_\text{ax} + \frac{M/Z}{1 - \sigma_\text{ax}/\sigma_{cr}}
:::

At 60 mm the pull alone gives $M/Z$ = 0.748 × 60²/(12 × 10.67) = 21.03 MPa, and the stringer is at 29.33/32.90 = 0.891 of its Euler stress, so [](#eq-sf-beam-column) gives 222.3 MPa. Close to its Euler stress the stringer bends without limit; it fails by far, and the rear cap on top and the bottom stringer fail too. The combined stress falls quickly as the ribs close up. It reaches the allowable at a pitch of 35.5 mm ({numref}`fig-sf-column`), and at 40 mm it is still 44.8 MPa. Ribs 30 mm apart give $\sigma_{cr}$ = 131.59 MPa, $M/Z$ = 0.748 × 30²/(12 × 10.67) = 5.26 MPa, and $\sigma_\text{ax}/\sigma_{cr}$ = 29.33/131.59 = 0.223, so

:::{math}
\begin{aligned}
\sigma &= 29.33 + \frac{5.26}{1 - 0.223} \\
&= 36.10\ \text{MPa} \\
\text{M.S.} &= \frac{40}{36.10} - 1 \\
&= 0.11
\end{aligned}
:::

and the ribs go 30 mm apart. The film's pull, not the column, sets the rib pitch. The spar caps are columns too, but their webs brace them in the plane of the web, so they buckle sideways, across their 6 mm width, at 296.1 MPa with ribs 30 mm apart. A larger stringer is the other fix: $Z$ grows with $a^3$ and $\sigma_{cr}$ with $a^2$. Closer ribs cost rib weight, and a larger stringer costs stringer weight along the whole span; choosing the pitch trades one against the other (Niu, 1988).

:::{figure} figures/p85-stringer-column.svg
:label: fig-sf-column
:alt: A graph of the margin of safety of the top stringer against rib pitch, 20 to 80 millimeters, with a dash-dot line at zero labeled M.S. = 0. A solid curve, the column, is flat at 0.36 and then falls through zero at 63.5 millimeters; a filled circle at 60 millimeters passes and an open circle at 80 fails. A dashed curve, the beam-column with the film's pull, falls steeply through zero at 35.5 millimeters; a filled circle at 30 millimeters passes and an open circle at 40 fails.
:width: 85%

The top stringer against the rib pitch, computed. A filled marker passes, an open one fails. As a column it passes up to a pitch of 63.5 mm, but the film's pull bends it between the ribs, and as a beam-column it passes only up to 35.5 mm.
:::

## Ribs collect the air load

A rib collects the air load of its bay, the length of wing between it and the next rib, and passes it into the spars. With ribs 30 mm apart, the bay at the root carries

:::{math}
\begin{aligned}
\Delta L &= w \times \text{pitch} = 126.1 \times 0.030 \\
&= 3.78\ \text{N}
\end{aligned}
:::

at limit. A common simplification splits this load equally, 1.89 N into each spar. The lift of the bay acts on the quarter chord, though, which alone would give the front spar the share

:::{math}
\begin{aligned}
\frac{x_\text{rs} - 0.25}{x_\text{rs} - x_\text{fs}} &= \frac{0.60 - 0.25}{0.60 - 0.15} \\
&= 0.7778
\end{aligned}
:::

or 78% of the bay load. The bay also carries its share of the section pitching moment, nose down, at $V_D$:

:::{math}
\begin{aligned}
M_\text{bay} &= q_D\, c^2 C_{m_0} \times \text{pitch} = 1{,}112.85 \times 0.274^2 \times (-0.08) \times 30 \\
&= -200.5\ \text{N}{\cdot}\text{mm}
\end{aligned}
:::

Moments about the rear spar then give the front spar

:::{math}
\begin{aligned}
R_f &= \frac{\Delta L\,(x_\text{rs} - 0.25)\,c + M_\text{bay}}{(x_\text{rs} - x_\text{fs})\,c} = \frac{3.78 \times 95.90 + (-200.5)}{123.30} \\
&= 1.31\ \text{N}
\end{aligned}
:::

and the rear spar the rest, 3.78 − 1.31 = 2.47 N, 65% of the bay load: the nose-down moment moves the load aft. Check the rib web at both spars. At the rear spar, between cap centers 22.42 mm apart, it carries 2.47/22.42 = 0.110 N/mm; at ultimate in the 2 mm web, $\tau$ = 1.5 × 0.110/2 = 0.0825 MPa, a margin of 1.0/0.0825 − 1 = 11.12. A rib this lightly loaded is sized by the loads of building and handling. This page leaves out the rib's own caps, which bend under the bay load (about $\Delta L\, w_\text{box}/8$ over the box width $w_\text{box}$), the glue line between each cap and its web, a sheeted leading edge (a D-box), and the crippling of thin flanges; a real wing needs each of them.

## A fuselage section

A fuselage of frames and longerons under film is idealized the same way, with the longerons as booms; take six, evenly spaced around a circular section. The bending moment and shear come from the fuselage beam of [page 8.4](fuselage-and-margins.md), where the {term}`balance load` bends the fuselage behind the wing with its top in tension. The film counts on the tension side only, so the neutral axis moves toward the tension side, away from the center; iterate as for the wing, with the fifth film rule for the panels that cross it. Cut one panel, walk around the circle with [](#eq-sf-qb), and close the cell. A side load on the fin, above the fuselage axis, adds a torque $T$ that the cell carries as the constant flow $T/2A$ (Megson, 2017). Each longeron is a column over the frame pitch, pulled by the film as a stringer is. Check the most loaded panel where the bending moment, the shear, and the fin torque together are largest.

## Frames diffuse concentrated loads

In such a fuselage, with no keel, every concentrated load (the wing, the landing gear, the tail, and the motor) enters through a frame. The frame passes the load into the film as a shear flow, which the film carries to the rest of the structure. For a ring frame of radius $R$ loaded by a force $P$ at one point and reacted by the film, the flow is (Bruhn, 1973)

:::{math}
:label: eq-sf-ring
q = \frac{P \sin\theta}{\pi R}
:::

where $\theta$ is measured around the frame from the load ({numref}`fig-sf-ring`). The flow is zero at the load and largest at the sides, $\theta$ = 90°. The frame itself is in bending. Its largest moment is at the load point, a classical result we quote without derivation (Bruhn, 1973; Megson, 2017):

:::{math}
:label: eq-sf-ring-m
|M|_\text{max} = 0.239\, P R
:::

A numerical solution of the ring by the energy method returns 0.2387, the same value. The moment changes sign around the ring: {numref}`fig-sf-ring-moment` shows −0.102 at 75° from the load and 0.080 at the bottom, both in units of $P R$. The frame also carries a hoop force. At the load point, the moments about the center of the half ring between the load and the bottom give a hoop tension $N = 0.239\,P$, the same coefficient for this load case.

:::{figure} figures/p85-ring-frame.svg
:label: fig-sf-ring
:alt: A circle, the ring frame, with a heavy arrow pulling straight up at the top, labeled P equals 112.12 newtons, the wing, and a radius R at the angle theta from the vertical. Outside the circle a light crescent on each side, zero at the top and the bottom and widest at the sides, is the shear flow of the film, labeled q equals 0.595 newtons per millimeter at the right side. Arrowheads in the crescents point down around the ring on both sides. Below the ring the formula reads skin flow, q equals P sine theta over pi R.
:width: 60%

Schematic. A ring frame pulled up at the top by the wing. The film holds it with a shear flow proportional to the sine of the angle from the load: zero at the top and bottom, largest at the sides.
:::

:::{figure} figures/p85-ring-moment.svg
:label: fig-sf-ring-moment
:alt: A graph of the bending moment of the ring over P R against the angle from the load, from 0 to 360 degrees; positive values put the outer face in tension. The curve starts at 0.239 at the load, falls through zero to a minimum of minus 0.102 at 75 degrees, and rises through zero to 0.080 at the bottom, at 180 degrees. The second half is its mirror image, back to 0.239 at 360 degrees. Filled markers show the quoted values.
:width: 85%

Bending moment along the ring frame, in units of $P R$, positive with the outer face in tension, computed. The markers are the quoted values. The largest moment is at the load, so the frame is sized there, while the film is sized at the sides, where the flow is largest.
:::

Suppose a built-up version of the example fuselage had a birch plywood ring frame at the wing, of radius 60 mm (the fuselage radius) and section 3 × 14 mm. At the limit load factor the wing pulls on this frame with the weight of everything except the wing itself, plus the download of the tail, which the wing lift also carries. A frame is part of the fuselage, so it takes the weight build-up of [page 8.6](mass-properties.md) instead of the Chapter 3 weight: 35.23 N with the camera on board, of which the wing panels and spar are 8.09 N. At $V_D$ the balance load is $L_t$ = −8.99 N, the larger download of the two pull-ups of [page 8.4](fuselage-and-margins.md). The case of full elevator at $V_D$ on that page, which governs the keel, pulls on this frame with only 96.35 N, because it is flown at 1 g. Then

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

The hoop tension adds to the bending stress on the outer face at the load point. With the section modulus $Z = b h^2/6$ = 3 × 14²/6 = 98 mm³ and the area $A$ = 3 × 14 = 42 mm², the stress at ultimate is

:::{math}
\begin{aligned}
\sigma &= 1.5 \times \left(\frac{1{,}608}{98} + \frac{26.8}{42}\right) \\
&= 25.57\ \text{MPa} \\
\text{M.S.} &= \frac{30}{25.57} - 1 \\
&= 0.17
\end{aligned}
:::

against an invented bending allowable of 30 MPa for birch plywood. Taking $R$ as the skin radius, 60 mm, is conservative for the moment: the centroid of a frame 14 mm deep lies near 53 mm. The film at the sides carries 2 × 1.5 × 0.595/0.040 = 44.6 MPa in its tension field, a margin of 80/44.6 − 1 = 0.79. A plywood bulkhead bolted to the wing is a plate, not a ring: check the bearing and tear-out at its bolt holes instead.

## One margin per component

{numref}`tbl-sf-margins` and {numref}`fig-sf-margins` collect the checks of the box at ultimate. With ribs 30 mm apart every check passes; the row of the top stringer with ribs 40 mm apart is kept to show the failure that set the pitch.

:::{table} Margins of safety of the alternative box at the root, at ultimate load, with ribs 30 mm apart. Stresses and allowables in MPa; each boom is checked as a beam-column with the film's pull, and the film at twice its shear stress, against its tensile allowable.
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

Margins of safety of the alternative box with ribs 30 mm apart, computed. Every check of the box as built passes at ultimate load, and the top stringer, boom 2, is the tightest; the hatched row is the same stringer with ribs 40 mm apart, the failure that set the pitch.
:::

Each failure mode has its own fix. Find the variable in its equation, change it, then rerun every row and report which rows moved.

- **Boom stress.** A larger or deeper cap: $\sigma$ falls as $I_{yy} = \sum B z^2$ grows.
- **Web or film shear.** A thicker web, $\tau = q/t$, or a deeper box with a larger cell area.
- **Stiffener column or beam-column.** Closer ribs or frames, since $\sigma_{cr}$ grows with $1/L^2$ and the bending of the film's pull falls with $L^2$, or a larger section.
- **Rib web.** A deeper rib, a thicker web, or a shorter pitch.
- **Frame bending.** A deeper frame, since $Z$ grows with $h^2$, or a second frame sharing $P$.

Pick the lightest change that brings the margin above zero at ultimate, and report the part you install.

:::{admonition} Your RFP
:class: rfp

Assignment A8 applies the methods on this page if your team builds up a wing box or a fuselage of frames and longerons.

- Which members of your structure carry direct stress, and which only shear? Which skins or coverings do you credit, and on which side of the neutral axis?
- How did you number your booms and panels, where did you cut, and in which direction did you walk?
- Do your closed-cell flows pass the three equilibrium checks, and what are the residuals?
- Where is the shear center of your box relative to the lift line and the centroid, and what torque about it do your loads produce?
- What is the column length of each stringer or longeron, what pull does your covering put on it, and does it hold at ultimate as a beam-column?
- How did you split the bay load into the spars, and where does each concentrated load enter your fuselage?
- Which row of your margin table is tightest, and which variable would you change to fix it?
:::

:::{important} Summary
- Only the section model changes: booms carry the direct stress, panels a constant shear flow $q = \tau t$, and a film adds its boom share, times $E_\text{film}/E_\text{st}$, on the tension side only and carries shear as a tension field.
- Cut, walk, and close: $q_b$ from the boom terms, then one constant flow from moment equivalence plus $T/2A$; check both resultants and the moment, and take the twist from the torque about the shear center.
- Check webs at $q/t$ and film at $2q/t$, and every stiffener as a beam-column over the rib pitch, with the film's pull and compression; every boom, panel, rib, and frame gets one margin at ultimate.
:::

:::{exercise} For discussion
:label: ex-shear-flow

1. Move the rear spar of the example box from 60% to 70% of the chord. Which of the ten steps change, and which margin rows would you expect to loosen or tighten?
2. Credit the film on the compression side with its full share instead of none. In which direction do the boom areas, the neutral axis, and the margin of the top stringer move, and why is that credit unsafe?
3. Your closed-cell flows give a vertical resultant 8% above $V_z$. Name two places in the walk where a sign error would produce that.
4. A second frame, a short distance behind the first, shares the wing reaction. How would you split $P$ between the two frames, and what does the film between them now carry?
5. A fuselage section has six identical longerons evenly spaced around a circle under film, and the balance load bends it with its top in tension. Which booms take a film share, which way does the neutral axis move, and which panels cross it? Then add a side load on the fin: in which panels do the flows of the shear and of the torque add?
6. Keep the ribs 60 mm apart and size a square stringer that passes as a beam-column instead. Which weighs less over the span, the larger stringer or the extra ribs?
:::

## References

- Bruhn, E. F. (1973). *Analysis and Design of Flight Vehicle Structures*. Jacobs Publishing.
- Megson, T. H. G. (2017). *Aircraft Structures for Engineering Students* (6th ed.). Butterworth-Heinemann.
- Niu, M. C. Y. (1988). *Airframe Structural Design*. Conmilit Press.

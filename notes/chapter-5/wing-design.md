---
title: "5.1 Wing design"
short_title: 5.1 Wing design
---

Chapters 2 and 3 established a design wing loading and takeoff weight, which together fix the wing area. This page turns that area into concrete wing geometry: span, chords, airfoil section, and mounting angles on the fuselage. These choices feed directly into the drag buildup on [page 5.2](drag-buildup.md) and the tail sizing on [page 5.3](static-stability.md).

:::{note} Key takeaways
- Wing area and aspect ratio determine wingspan; adding the taper ratio then fixes root chord, tip chord, and mean aerodynamic chord.
- At a fixed wing area, the mass of the spar grows with the aspect ratio to the power 1.5, because the span grows while the wing gets thinner.
- Airfoil data apply to a 2D section at a specific Reynolds number. Compute your wing's Reynolds number before consulting published polars.
- Greater airfoil camber increases lift at the cost of a stronger nose-down pitching moment that the horizontal tail must balance.
- A finite wing has a lower lift-curve slope than its 2D airfoil section. Use lifting-line theory for high-aspect-ratio wings and Helmbold's relation for low-aspect-ratio surfaces.
:::

## What the team chooses

The wing must support the aircraft weight down to the stall speed. Generating lift incurs two aerodynamic penalties: induced drag and a nose-down pitching moment that the horizontal tail must trim. Each parameter in {numref}`tbl-wing-parameters` balances lift against drag, trim moment, structural weight, or manufacturing complexity. Evaluate every parameter against your mission requirements: stall speed, takeoff distance, cruise speed, and endurance.

:::{table} The parameters of a wing and what each one sets.
:label: tbl-wing-parameters

| Parameter | Symbol | What it sets |
| --- | --- | --- |
| Wing area | $S$ | Stall speed and takeoff distance, through the wing loading |
| {term}`Aspect ratio` | AR | Induced drag, lift-curve slope, span, and spar weight |
| Taper ratio | $\lambda$ | Lift distribution along the span, weight, and building effort |
| Airfoil | | Maximum lift, drag, pitching moment, and the way the wing stalls |
| Twist | | Where along the span the stall begins |
| Dihedral angle | $\Gamma$ | Roll stability |
| Incidence angle | $i_w$ | Angle of the fuselage in cruise |
| Vertical position | | Roll stability, interference drag, and where the spar crosses the fuselage |

:::

Throughout this chapter, superscripts W, T, and V denote coefficients for the wing, horizontal tail, and vertical tail referenced to each surface's own area; coefficients without a superscript refer to the complete aircraft. Lowercase subscripts denote 2D airfoil section quantities: $C_l$ is the section lift coefficient, whereas $C_L$ is the aircraft lift coefficient.

## From the wing area to the planform

The {term}`planform` is the top-view outline of the wing. For a straight-tapered wing, three parameters fix it completely: wing area, aspect ratio, and {term}`taper ratio`.

**Area.** Wing area equals takeoff weight divided by design-point wing loading:

$$
S = \frac{W_0}{W/S}
$$

**Span.** Combined with the aspect ratio assumed in Chapter 2, wing area fixes the wingspan:

$$
b = \sqrt{\text{AR}\; S}
$$

A higher aspect ratio lowers induced drag, as shown later on this page, but creates a longer, more slender wing. The main spar must then carry the same lift over a longer moment arm within a shallower section depth, increasing structural weight. An RFP span limit often settles this trade-off: once wing area is set by wing loading, a limit on span directly caps aspect ratio.

**Chords.** Taper ratio is the ratio of tip chord to root chord, $\lambda = c_t / c_r$. For a straight taper, wing area equals span times the average chord, giving

$$
c_r = \frac{2S}{b\,(1 + \lambda)} \qquad c_t = \lambda\, c_r
$$

**Mean aerodynamic chord.** Stability and trim calculations require a single representative chord for the entire wing.

:::{prf:definition} Mean aerodynamic chord
:label: def-mac

The {term}`mean aerodynamic chord` $\bar{c}$ is the chord of an equivalent rectangular wing having the same area and pitching moment as the tapered wing. For a straight taper,

$$
\bar{c} = \frac{2}{3}\, c_r\, \frac{1 + \lambda + \lambda^2}{1 + \lambda}
\qquad
\bar{y} = \frac{b}{6}\, \frac{1 + 2\lambda}{1 + \lambda}
$$

where $\bar{y}$ is its spanwise distance from the centerline.
:::

Longitudinal positions along the aircraft, including center-of-gravity location, are expressed as fractions of $\bar{c}$ aft of its leading edge. The wing {term}`Reynolds number` is also based on $\bar{c}$.

**The example.** For the [sample survey aircraft](../chapter-1/needs-and-conops.md#example-aircraft), takeoff weight is 35.26 N and wing loading is 112.3 N/m² ([page 3.3](../chapter-3/takeoff-weight.md)), with an aspect ratio of 6.5 and a selected taper ratio of 0.60.

$$
S = \frac{35.26}{112.3} = 0.314\ \text{m}^2
\qquad
b = \sqrt{6.5 \times 0.314} = 1.43\ \text{m}
$$

$$
c_r = \frac{2 \times 0.314}{1.43 \times (1 + 0.60)} = 0.274\ \text{m}
\qquad
c_t = 0.60 \times 0.274 = 0.164\ \text{m}
$$

$$
\bar{c} = \frac{2}{3} \times 0.274 \times \frac{1 + 0.60 + {0.60}^{2}}{1 + 0.60} = 0.224\ \text{m}
$$

$$
\bar{y} = \frac{1.43}{6} \times \frac{1 + 2 \times 0.60}{1 + 0.60} = 0.328\ \text{m}
$$

{numref}`fig-planform` shows the resulting planform to scale.

:::{figure} figures/p51-planform.svg
:label: fig-planform
:alt: Plan view of a wing with a straight taper, drawn to scale with the leading edge at the top. An arrow marks the direction of flight, toward the top. The wingspan is 1.43 m. The root chord at the centerline is 0.274 m and the tip chord is 0.164 m. A dashed quarter-chord line runs straight from tip to tip. On the right half a line across the wing marks the mean aerodynamic chord of 0.224 m, at 0.328 m from the centerline.
:width: 80%

Scaled planform of the sample survey aircraft, viewed from above with the nose toward the top. The mean aerodynamic chord lies inboard of the half-span midpoint because the inner portion of a tapered wing carries more area.
:::

## The Reynolds number

Before consulting airfoil tables, calculate the wing Reynolds number. It expresses the ratio of inertial to viscous forces in the airflow and governs boundary-layer behavior over the section:

$$
\text{Re} = \frac{V\,\bar{c}}{\nu}
$$

Here $V$ is airspeed and $\nu$ is the kinematic viscosity of air, $1.46 \times {10}^{-5}$ m²/s at sea level in the standard atmosphere. {numref}`tbl-reynolds` lists the Reynolds number of the sample wing across three flight conditions.

:::{table} Reynolds number of the example wing, on its mean aerodynamic chord of 0.224 m.
:label: tbl-reynolds

| Condition | Speed (m/s) | Reynolds number |
| --- | ---: | ---: |
| Stall speed limit | 12 | 184,000 |
| Survey | 16 | 245,000 |
| Cruise | 24 | 368,000 |

:::

Small uncrewed aircraft fly at Reynolds numbers of a few hundred thousand, whereas light crewed aircraft operate at several million. Airfoil tables compiled for full-scale aircraft do not apply directly here: in this lower regime, section maximum lift coefficient falls and minimum drag rises as Reynolds number decreases. Relying on higher-Reynolds-number data produces optimistic predictions on both counts.

A single wing also covers a broad Reynolds-number range across its flight envelope. The sample wing operates from 184,000 at the stall speed limit to 368,000 in cruise, a factor of two. Use maximum-lift data near the stall Reynolds number and drag data near the cruise Reynolds number; if all available data come from a single Reynolds number, state which direction the resulting error shifts performance at the opposite end of the envelope.

## Choosing an airfoil

### Camber and thickness

{numref}`fig-airfoil-sections` compares three sections from the NACA four-digit series (Abbott & von Doenhoff, 1959). The first digit gives maximum {term}`camber` as a percentage of chord, the second gives the chordwise location of maximum camber in tenths of chord, and the final two digits give maximum thickness as a percentage of chord.

:::{figure} figures/p51-airfoils.svg
:label: fig-airfoil-sections
:alt: Three airfoil outlines, one above the other, each with its chord line. The first, NACA 0009, is symmetric and 9% thick. The second, NACA 2412, is 12% thick and has a dashed camber line that rises to 2% of the chord. The third, NACA 4415, is 15% thick and its dashed camber line rises to 4% of the chord.
:width: 70%

Three NACA four-digit airfoil sections plotted to scale. The camber line runs midway between upper and lower surfaces; increasing camber raises lift at a given angle of attack while increasing the nose-down pitching moment.
:::

A symmetric airfoil produces zero lift and zero pitching moment at zero angle of attack, making it the standard choice for tail surfaces that must generate forces in either direction. Adding camber shifts the lift curve upward, giving positive lift at zero angle of attack and a higher maximum lift coefficient, while introducing a nose-down pitching moment that grows with camber. Greater thickness provides more structural depth for the main spar and generally promotes gentler stall behavior, at the expense of slightly higher profile drag.

An ideal airfoil would combine high maximum lift, low drag, and a small pitching moment, though no single section maximizes all three. Stall behavior matters as much as peak lift: an airfoil that stalls abruptly leaves the pilot little warning near the ground, so trading away some maximum lift for docile stall characteristics is often worthwhile.

### Published data

{numref}`tbl-airfoils` summarizes eight airfoils commonly used on small aircraft, computed with XFOIL at a Reynolds number of 200,000 and published on Airfoil Tools (Drela, 1989; Airfoil Tools, n.d.).

:::{table} Section coefficients of eight airfoils at a Reynolds number of 200,000, predicted by XFOIL (Ncrit = 9). The values are read from the polars of Airfoil Tools. Lift and moment at zero angle of attack. The moment is about the quarter-chord point, which is taken as the aerodynamic center. The slope is per radian.
:label: tbl-airfoils

| Airfoil | Lift at zero angle, $C_{l_0}$ | Moment, $C_{m_0}$ | Slope, $C_{l_\alpha}$ | Maximum lift, $C_{l_\text{max}}$ | Stall angle (deg) | Maximum $L/D$ | Minimum drag, $C_{d_\text{min}}$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Selig S1223 | 1.19 | −0.271 | 7.31 | 2.29 | 13.0 | 73.6 | 0.0176 |
| Eppler E423 | 1.11 | −0.241 | 5.85 | 2.00 | 12.5 | 73.7 | 0.0192 |
| Selig S1210 | 1.05 | −0.245 | 6.50 | 1.96 | 14.5 | 86.3 | 0.0123 |
| Eppler 205 | 0.36 | −0.066 | 6.08 | 1.20 | 13.5 | 75.6 | 0.0094 |
| NACA 2412 | 0.29 | −0.061 | 6.54 | 1.33 | 14.2 | 66.6 | 0.0098 |
| SD7062 | 0.43 | −0.080 | 6.29 | 1.59 | 15.8 | 70.0 | 0.0113 |
| Clark Y | 0.44 | −0.095 | 6.10 | 1.40 | 12.5 | 73.2 | 0.0101 |
| MH 32 | 0.33 | −0.073 | 6.13 | 1.16 | 10.5 | 72.3 | 0.0090 |

:::

Interpret the table with three caveats:

**Section values differ from full-aircraft performance.** The lift-to-drag column gives the peak ratio of an isolated 2D airfoil, between 67 and 86. A complete aircraft adds fuselage, tail, landing gear, and induced drag, so its maximum lift-to-drag ratio is several times lower (computed on [page 5.2](drag-buildup.md)). Never compare section $L/D$ directly against whole-aircraft $L/D$.

**Predictions apply to a single Reynolds number.** Coupled panel and boundary-layer codes are least reliable near stall, where flow separation dominates (Drela, 1989). Treat predicted maximum lift coefficients as comparative estimates for ranking candidates. Check 200,000 against your own wing's Reynolds numbers and generate polars at your actual flight conditions whenever they differ substantially.

**High lift carries a pitching-moment penalty.** {numref}`fig-airfoil-data` plots maximum lift coefficient against zero-lift pitching moment. The three highest-lift sections produce 2.5 to 4.4 times the nose-down pitching moment of the other five. Balancing that moment requires a larger downward tail force, which increases wing lift demand and creates the trim drag analyzed on [page 5.4](trim.md). Account for trim drag before choosing a heavily cambered airfoil.

:::{figure} figures/p51-airfoil-data.svg
:label: fig-airfoil-data
:alt: Scatter plot of maximum lift coefficient, from 1.0 to 2.5, against pitching moment coefficient at zero angle of attack, from minus 0.30 to 0, for eight airfoils. Three airfoils form a group at the upper left: Selig S1223 at minus 0.271 and 2.29, Eppler E423 at minus 0.241 and 2.00, Selig S1210 at minus 0.245 and 1.96. Five form a group at the lower right, between minus 0.095 and minus 0.061 in moment and between 1.16 and 1.59 in lift: Clark Y, MH 32, Eppler 205, NACA 2412, and SD7062, the airfoil of the example, which has the highest lift of that group at 1.59.
:width: 85%

XFOIL predictions at Re = 200,000 from Airfoil Tools ({numref}`tbl-airfoils`). The candidates separate into two clusters: high-lift sections with large nose-down moments, and moderate-lift sections with small pitching moments.
:::

### From the section to the wing

A finite 3D wing cannot reach the full maximum lift coefficient of its 2D section. Because the spanwise lift distribution is nonuniform, one region stalls while the remainder of the wing is still below its local maximum. A standard preliminary estimate for an unswept, high-aspect-ratio wing is (Raymer, 2018, Chapter 12)

$$
C_{L_\text{max}} \approx 0.9\; C_{l_\text{max}}
$$

### From the wing to the aircraft

The lift that holds the aircraft up is the lift of the wing and the lift of the tail. When the tail pushes down at high lift, as it does on the survey aircraft ([page 5.4](trim.md)), the aircraft has less lift than its wing:

$$
C_{L_\text{max}} \approx C_{L_\text{max}}^{W} + \frac{S_t}{S}\,C_L^{T}
$$

$C_L^{T}$ is the lift coefficient of the tail that trims the aircraft at that condition, negative for a download. [Page 5.4](trim.md) computes it. For the survey aircraft with the camera on board it is −0.096, and the tail has 0.22 of the wing area, so the download takes away $0.22 \times 0.096 = 0.021$. The maximum lift coefficient of the aircraft is then $1.43 - 0.021 = 1.41$, which still covers the 1.4 assumed in Chapter 2.

Work in this order: take the section value at the Reynolds number of the stall, multiply by 0.9, and subtract the tail download. Then compare the result with the value assumed in the constraint diagram. The estimate stays uncertain until a flight test measures the stall speed, and [page 9.4](../chapter-9/validation.md) shows how much depends on it.

### A weighted matrix for the example

Because airfoil selection trades multiple competing criteria, the {term}`weighted decision matrix` from [page 4.3](../chapter-4/selecting-a-concept.md) applies directly. The survey aircraft example uses three criteria tied to mission requirements:

- maximum lift coefficient, weight 0.40, because stall speed governs wing area;
- pitching moment closer to zero, weight 0.30, because tail size and trim drag grow with nose-down camber moment;
- minimum drag coefficient, weight 0.30, because cruise occurs at low lift coefficient where profile drag dominates.

These weights are illustrative for the example. Section maximum $L/D$ is omitted because it occurs at a single angle of attack far from the aircraft's cruise operating point.

Each column is normalized from 0 (worst candidate) to 1 (best candidate) and multiplied by its weight ({numref}`tbl-airfoil-trade`).

:::{table} Weighted matrix of the eight airfoils for the invented survey aircraft. Each criterion is scaled from 0 (worst candidate) to 1 (best candidate). The weights are 0.40, 0.30, and 0.30.
:label: tbl-airfoil-trade

| Airfoil | Maximum lift | Moment closer to zero | Minimum drag | Weighted score |
| --- | ---: | ---: | ---: | ---: |
| SD7062 | 0.38 | 0.91 | 0.77 | 0.66 |
| NACA 2412 | 0.15 | 1.00 | 0.92 | 0.64 |
| Clark Y | 0.21 | 0.84 | 0.89 | 0.60 |
| Eppler 205 | 0.04 | 0.98 | 0.96 | 0.60 |
| MH 32 | 0.00 | 0.94 | 1.00 | 0.58 |
| Selig S1210 | 0.71 | 0.12 | 0.68 | 0.52 |
| Selig S1223 | 1.00 | 0.00 | 0.16 | 0.45 |
| Eppler E423 | 0.74 | 0.14 | 0.00 | 0.34 |

:::

SD7062 ranks first, leading NACA 2412 by 0.02. Because a margin that narrow is inconclusive, both are checked against the Chapter 2 assumption of $C_{L_\text{max}} = 1.4$, which requires a section maximum lift coefficient of at least $1.4 / 0.9 = 1.56$:

- SD7062: $0.9 \times 1.59 = 1.43$, meeting the assumed value.
- NACA 2412: $0.9 \times 1.33 = 1.20$, falling short; using this airfoil would require a larger wing to meet the stall speed requirement and a revised constraint diagram.

The survey aircraft example proceeds with SD7062, whose section parameters appear in {numref}`tbl-airfoils` and whose maximum thickness is 14% of chord.

Notice how sensitive rankings are to criterion weights: adding section lift-to-drag ratio as a fourth criterion (weights of 0.35 for maximum lift, 0.25 for lift-to-drag ratio, 0.20 for pitching moment, and 0.20 for minimum drag) moves Selig S1210 into first place. Always document your criteria and weights alongside the chosen airfoil.

## Aspect ratio and the lift-curve slope

(lift-curve-slope)=
### The slope of a finite wing

Wingtip vortices induce downward velocity (downwash) across the wing, tilting the local lift vector aft to create {term}`induced drag` and reducing the effective angle of attack. Induced drag is given by

$$
C_{D_i} = k\, C_L^2 \qquad k = \frac{1}{\pi\, e\, \text{AR}}
$$

where $e$ is the {term}`Oswald efficiency` estimated on [page 5.2](drag-buildup.md). Raising aspect ratio lowers $k$ and improves {term}`lift-to-drag ratio`.

The reduction in effective angle of attack also lowers the wing's {term}`lift-curve slope`, so a finite wing generates less lift per degree than its 2D section. Two standard relations connect finite-wing slope to section slope $C_{l_\alpha}$ in per radian (Anderson, 2017, Chapter 5).

For high-aspect-ratio wings (roughly $\text{AR} > 4$), lifting-line theory gives

$$
C_{L_\alpha}^{W} = \frac{C_{l_\alpha}}{1 + \dfrac{C_{l_\alpha}}{\pi\, e\, \text{AR}}}
$$

Here $e$ is the span efficiency factor for lift (written $1/(1+\tau)$ in Anderson), which stays close to 1 for tapered wings. The example below uses the Oswald efficiency from page 5.2; if you adopt a lower complete-aircraft Oswald efficiency on page 5.2, keep this lift-slope span efficiency near 1.

For any aspect ratio, including low-aspect-ratio tail surfaces, Helmbold's equation applies:

$$
C_{L_\alpha} = \frac{\pi\, \text{AR}}{1 + \sqrt{1 + \left(\dfrac{\pi\, \text{AR}}{C_{l_\alpha}}\right)^{2}}}
$$

{numref}`fig-lift-slope` compares both equations for a thin-airfoil section slope of $2\pi = 6.28$ per radian. They agree closely at high aspect ratio, whereas lifting-line theory overpredicts the slope at low aspect ratio, even exceeding the slender-wing limit $\pi\,\text{AR}/2$ below $\text{AR} = 2$. This chapter uses lifting-line theory for the main wing and Helmbold's equation for both tail surfaces.

:::{figure} figures/p51-lift-slope.svg
:label: fig-lift-slope
:alt: Line plot of lift-curve slope per radian, from 0 to 7, against aspect ratio, from 0 to 10. A horizontal dashed line marks the section value of 2 pi, 6.28. A solid curve, Helmbold, rises from 0 at an aspect ratio of 0 to 5.2 at 10. A dashed curve, lifting line, lies above it and reaches 5.2 at 10. A short dash-dot line through the origin, slender wing, crosses the lifting-line curve at an aspect ratio of 2. Points mark the vertical tail at an aspect ratio of 1.5 with a slope of 2.1 and the horizontal tail at 4 with 3.9, both on the Helmbold curve, and the wing at 6.5 with 4.8 on the lifting-line curve.
:width: 85%

Finite-wing lift-curve slope from lifting-line theory and Helmbold's equation ($C_{l_\alpha} = 2\pi$ per rad, span efficiency 1). Markers show the three lifting surfaces of the sample aircraft on the relation used for each; low-aspect-ratio surfaces gain substantially less lift per degree than their 2D sections.
:::

**The example.** SD7062 has a section slope of 6.29 per radian. Using the Oswald efficiency of 0.973 from page 5.2,

$$
C_{L_\alpha}^{W} = \frac{6.29}{1 + 6.29/(\pi \times 0.973 \times 6.5)} = 4.78\ \text{per radian}
$$

which is 24% lower than the 2D section value. The horizontal tail has an aspect ratio of 4 and a symmetric section with $C_{l_\alpha} = 2\pi$:

$$
C_{L_\alpha}^{T} = \frac{\pi \times 4}{1 + \sqrt{1 + {2}^{2}}} = 3.88\ \text{per radian}
$$

With $e = 1$, lifting-line theory would overpredict this tail slope at 4.19 per radian.

### Aspect ratio and the stall angle

A lower lift-curve slope brings an important benefit: a low-aspect-ratio surface requires a larger angle of attack to reach its maximum lift coefficient, so it stalls later. Horizontal tails are deliberately given lower aspect ratios than main wings so that the tail remains unstalled and retains pitch control after the wing stalls.

### What the span costs the spar

A higher aspect ratio makes the wing longer and thinner at the same time, and both make the spar heavier. You can find how much without knowing any detail of the structure.

The bending moment at the root is a force times an arm. Each half of the wing carries half of the lift, $n W/2$, where $n$ is the {term}`load factor`. With an elliptical distribution, that force acts at 0.42 of the half-span $b/2$ from the root. The exact number does not matter here. The arm is a fixed share of the span, so

$$
M \propto n\,W\,b
$$

The spar resists the moment with two caps, one at the top and one at the bottom of the airfoil, a distance $h$ apart. Each cap carries the force $M/h$. If $\sigma$ is the highest stress allowed in the material, the area of the caps is

$$
A \propto \frac{M}{\sigma\,h}
$$

The caps run along the whole span, so their mass is proportional to $A\,b$:

$$
m_\text{spar} \propto \frac{n\,W\,b^2}{\sigma\,h}
$$ (eq-spar-mass)

The depth $h$ is the thickness ratio of the airfoil times the root chord, and the root chord is proportional to $S/b$. At a fixed wing area and airfoil, $h$ falls as the span grows, and the mass of the spar follows

$$
m_\text{spar} \propto \frac{n\,W\,b^3}{\sigma\,S} \propto \text{AR}^{1.5}
$$

{numref}`tbl-span-cost` applies this to the survey aircraft.

:::{table} Three aspect ratios for the survey aircraft at the same wing area of 0.314 m², taper ratio, and airfoil. The mass of the spar is relative to the present design, with a load that stays the same.
:label: tbl-span-cost

| Aspect ratio | Span (m) | Root chord (m) | Depth at the root (mm) | Induced drag factor, $k$ | Relative spar mass |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 5.0 | 1.25 | 0.314 | 44 | 0.0654 | 0.67 |
| 6.5, present design | 1.43 | 0.274 | 38 | 0.0503 | 1.00 |
| 8.0 | 1.58 | 0.248 | 35 | 0.0409 | 1.37 |

:::

Going from 6.5 to 8 lowers induced drag by a fifth and makes the spar 37% heavier. Three points matter when you use this relation:

- **Scale only the spar.** The skin, the ribs, and the glue follow the wing area more than the span. State which share of the wing mass is spar, and scale that share.
- **The relation assumes that the spar uses the depth.** A tube with a fixed outer diameter does not get thinner with the chord. Its mass follows $b^2$, which is 1.23 in the last row in place of 1.37. A tube much smaller than the airfoil does not use the depth that a thick section provides.
- **The load rises with the weight.** A heavier spar makes a heavier aircraft, which bends the spar more. [Page 4.4](../chapter-4/comparing-designs.md) sizes the survey aircraft with this effect and finds the aspect ratio of the lightest one.

A thicker airfoil gives the depth back at the cost of profile drag, and a lower taper ratio does the same with a longer root chord. If a span limit sets your wing, read the table from the bottom to the top: the shorter wing has more induced drag and a lighter spar.

## Taper, twist, dihedral, incidence, and sweep

**Taper.** An elliptical spanwise lift distribution minimizes induced drag. A straight-tapered planform with a taper ratio near 0.45 comes within about 1% of that minimum without requiring curved edges (Raymer, 2018, Chapter 4). Taper also shifts structural mass inboard toward the root, lowering wing weight and roll inertia. On small aircraft, however, strong taper narrows the tip chord, lowering the local Reynolds number at the tips and encouraging tip stall, while also requiring every rib to have a different size. A rectangular wing (taper ratio 1) is simplest to build at the cost of roughly 7% higher induced drag than an elliptical wing. The example uses 0.60.

**Twist.** {term}`Washout` twists the wing so the tips sit at a lower angle of attack than the root, ensuring the root stalls first. Keeping the outboard wing unstalled preserves aileron authority through stall entry and prevents abrupt wing drop. A few degrees of washout are usually sufficient (Raymer, 2018, Chapter 4), at the cost of a slight reduction in peak lift. Tapered wings benefit more from washout than rectangular wings. In a model with one wing incidence, a twist that grows linearly from the root to the tip acts as the twist at the mean aerodynamic chord. On the example wing that chord lies at 0.46 of the half-span, so 2° of washout has the effect of an incidence $2 \times 0.46 = 0.9$° lower.

**Dihedral.** Positive {term}`dihedral` angles the wingtips upward relative to the root so that sideslip generates a restoring rolling moment. [Page 5.5](control-surfaces.md) quantifies this effect and gives target design ranges. Wing vertical placement interacts with dihedral: a high wing adds effective dihedral while a low wing subtracts from it, as summarized on [page 4.2](../chapter-4/configuration-options.md).

**Incidence.** Wing {term}`incidence` is the angle between the root chord and the fuselage reference line, typically chosen so the fuselage flies level in cruise for minimum drag. Together, wing and tail incidence determine the trim elevator deflection across the speed range ([page 5.4](trim.md)).

**Sweep.** At small-aircraft airspeeds, sweep provides no drag reduction. Keep the quarter-chord line unswept unless center-of-gravity placement requires shifting the wing aerodynamic center. A sweep angle $\Lambda$ of the quarter-chord line moves the aerodynamic center aft of the root quarter chord by $\bar{y} \tan \Lambda$. On the example wing, 5° of sweep moves it by $0.328 \times \tan {5}^\circ = 0.029$ m, or 13% of the mean aerodynamic chord, a large part of the static margin that [page 5.3](static-stability.md) sets. In the stability analysis, use the station of the quarter chord of the mean aerodynamic chord, not that of the root chord.

:::{admonition} Your RFP
:class: rfp

The RFP caps wingspan at 150 cm. Assignment A5 applies the methods on this page.

- What wing area do your design point and takeoff weight yield, and what is the maximum aspect ratio allowed by the span limit?
- If the span limit constrains your design, would you reduce aspect ratio or increase wing loading, and what are the penalties of each choice?
- What share of your wing mass is spar, and which aspect ratio is best once that share follows the span?
- What are your wing Reynolds numbers at stall, cruise, and maximum speed, and how do they compare with 200,000?
- Which criteria govern your airfoil trade study, and which requirement supports each criterion?
- Does your selected airfoil achieve the aircraft maximum lift coefficient assumed in your constraint diagram?
:::

:::{important} Summary
- Wing area, aspect ratio, and taper ratio define a straight-tapered planform; the mean aerodynamic chord provides the reference length for Reynolds number and longitudinal station measurements.
- Select the airfoil via a weighted matrix using data matched to your Reynolds number, and verify that the 3D wing meets the constraint-diagram maximum lift coefficient.
- Compute finite-wing lift-curve slope from lifting-line theory for the main wing and from Helmbold's equation for low-aspect-ratio tail surfaces.
- Let the spar mass follow the span when you compare aspect ratios, and subtract the tail download when you go from the wing to the aircraft.
:::

:::{exercise} For discussion
:label: ex-wing-design

1. Holding wing area constant, a team increases aspect ratio from 6 to 8. How do wingspan, mean aerodynamic chord, and cruise Reynolds number change?
2. Two candidate airfoils have maximum lift coefficients of 1.6 and 2.0, but the second has three times the nose-down pitching moment of the first. Identify two additional quantities you need before determining which yields the lighter aircraft.
3. Your airfoil polars are computed at Re = 200,000, while your wing stalls at Re = 120,000. Is your predicted stall speed optimistic or conservative?
4. Explain why a horizontal tail with aspect ratio 3 stalls at a higher angle of attack than a wing with aspect ratio 7 using the same airfoil section.
5. A team is limited to a span of 1.5 m. It can keep the wing area and accept the aspect ratio that results, or raise the aspect ratio by making the wing smaller. For each choice, say what happens to the stall speed, the depth of the root, and the mass of the spar.
:::

## References

- Abbott, I. H., & von Doenhoff, A. E. (1959). *Theory of Wing Sections*. Dover.
- Anderson, J. D. (2017). *Fundamentals of Aerodynamics* (6th ed.). McGraw-Hill. Chapter 5.
- Airfoil Tools. (n.d.). *Airfoil database and polars*. http://airfoiltools.com
- Drela, M. (1989). XFOIL: An analysis and design system for low Reynolds number airfoils. In T. J. Mueller (Ed.), *Low Reynolds Number Aerodynamics*. Springer.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapters 4 and 12.

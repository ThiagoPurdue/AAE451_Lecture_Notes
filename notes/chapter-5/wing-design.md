---
title: "5.1 Wing design"
short_title: 5.1 Wing design
---

Chapters 2 and 3 gave a wing loading and a takeoff weight, and so a wing area. This page turns it into a shape: a span, a set of chords, an airfoil, and the angles at which the wing is set on the fuselage. The values chosen here are the inputs of the drag estimate on [page 5.2](drag-buildup.md) and of the tail sizing on [page 5.3](static-stability.md).

:::{note} What to take from this page
- The wing area and the aspect ratio give the span. The taper ratio then gives the root chord, the tip chord, and the mean aerodynamic chord.
- Airfoil data belong to a section at one Reynolds number. Compute the Reynolds number of your wing before you read a table.
- An airfoil with more camber gives more lift and a larger nose-down pitching moment. The tail has to balance it.
- A finite wing has a lower lift-curve slope than its airfoil. Two relations give it, one for a wing of high aspect ratio and one for any aspect ratio.
:::

## What the team chooses

The wing has to carry the weight at the stall speed. Lift comes with two costs: drag, and a nose-down pitching moment that the tail has to balance. Each parameter of {numref}`tbl-wing-parameters` trades lift against one of these costs, or against weight and building effort. Judge each choice against your requirements: stall speed, takeoff distance, cruise speed, and endurance.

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

A coefficient in this chapter carries a marker that says what it belongs to. A superscript W, T, or V marks the wing, the horizontal tail, or the vertical tail, each on its own area. No marker means the whole aircraft. A lowercase subscript letter marks an airfoil section: $C_l$ is the lift coefficient of a section and $C_L$ that of the aircraft.

## From the wing area to the planform

The {term}`planform` is the outline of the wing seen from above. Three numbers fix a wing with a straight taper: the area, the aspect ratio, and the {term}`taper ratio`.

**Area.** The wing area is the takeoff weight divided by the wing loading of the design point:

$$
S = \frac{W_0}{W/S}
$$

**Span.** The aspect ratio was assumed in Chapter 2. With the area it gives the wingspan:

$$
b = \sqrt{\text{AR}\; S}
$$

A higher aspect ratio lowers the induced drag, as the last section of this page shows. It also makes the wing longer and narrower. The spar has to carry the same lift on a longer arm with less depth, so it gets heavier. A span limit in the RFP can decide the question. With the area fixed by the wing loading, a limit on the span is a limit on the aspect ratio.

**Chords.** The taper ratio is the tip chord divided by the root chord, $\lambda = c_t / c_r$. For a straight taper the area is the span times the average of the two chords, so

$$
c_r = \frac{2S}{b\,(1 + \lambda)} \qquad c_t = \lambda\, c_r
$$

**Mean aerodynamic chord.** Stability and trim need one chord that stands for the whole wing.

:::{prf:definition} Mean aerodynamic chord
:label: def-mac

The {term}`mean aerodynamic chord` $\bar{c}$ is the chord of a rectangular wing that has the same area and the same pitching moment as the real wing. For a straight taper,

$$
\bar{c} = \frac{2}{3}\, c_r\, \frac{1 + \lambda + \lambda^2}{1 + \lambda}
\qquad
\bar{y} = \frac{b}{6}\, \frac{1 + 2\lambda}{1 + \lambda}
$$

where $\bar{y}$ is its distance from the centerline.
:::

Positions along the aircraft, such as the center of gravity, are written as fractions of $\bar{c}$ from its leading edge. The {term}`Reynolds number` of the wing is also based on it.

**The example.** The invented survey aircraft of these notes has a takeoff weight of 35.26 N and a wing loading of 112.3 N/m² ([page 3.3](../chapter-3/takeoff-weight.md)). Its aspect ratio is 6.5. We choose a taper ratio of 0.60. These numbers are invented for the example.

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

{numref}`fig-planform` shows the result to scale.

:::{figure} figures/p51-planform.svg
:label: fig-planform
:alt: Plan view of a wing with a straight taper, drawn to scale with the leading edge at the top. An arrow marks the direction of flight, toward the top. The wingspan is 1.43 m. The root chord at the centerline is 0.274 m and the tip chord is 0.164 m. A dashed quarter-chord line runs straight from tip to tip. On the right half a line across the wing marks the mean aerodynamic chord of 0.224 m, at 0.328 m from the centerline.
:width: 80%

Computed for the invented survey aircraft: the planform to scale, seen from above with the nose toward the top of the figure. The mean aerodynamic chord lies inboard of the middle of the half span, because the inner part of a tapered wing has more area.
:::

## The Reynolds number

Before we open a table of airfoil data we need the Reynolds number of the wing. It compares the inertia of the air with its viscosity, and it sets how the boundary layer on the airfoil behaves:

$$
\text{Re} = \frac{V\,\bar{c}}{\nu}
$$

Here $V$ is the airspeed and $\nu$ is the kinematic viscosity of air, $1.46 \times {10}^{-5}$ m²/s at sea level in the standard atmosphere. {numref}`tbl-reynolds` gives the Reynolds number of the example wing at three speeds.

:::{table} Reynolds number of the example wing, on its mean aerodynamic chord of 0.224 m.
:label: tbl-reynolds

| Condition | Speed (m/s) | Reynolds number |
| --- | ---: | ---: |
| Stall speed limit | 12 | 184,000 |
| Survey | 16 | 245,000 |
| Cruise | 24 | 368,000 |

:::

A small aircraft flies at Reynolds numbers of a few hundred thousand. A light crewed aircraft flies at several million. Airfoil data from a textbook on crewed aircraft do not apply here. In this range the maximum lift coefficient of a section falls and its drag rises as the Reynolds number goes down. Data taken at a Reynolds number above yours are optimistic on both counts.

The same wing covers a range. The example goes from 184,000 at the stall speed limit to 368,000 in cruise, a factor of two. Use maximum lift data near the value at the stall and drag data near the cruise value. When all your data come from one Reynolds number, say which way the error runs at the other end.

## Choosing an airfoil

### Camber and thickness

{numref}`fig-airfoil-sections` shows three sections of the NACA four-digit family (Abbott & von Doenhoff, 1959). The first digit is the {term}`camber` in percent of the chord, the second is the position of the maximum camber in tenths of the chord, and the last two are the thickness in percent of the chord.

:::{figure} figures/p51-airfoils.svg
:label: fig-airfoil-sections
:alt: Three airfoil outlines, one above the other, each with its chord line. The first, NACA 0009, is symmetric and 9% thick. The second, NACA 2412, is 12% thick and has a dashed camber line that rises to 2% of the chord. The third, NACA 4415, is 15% thick and its dashed camber line rises to 4% of the chord.
:width: 70%

Computed from the NACA four-digit equation, to scale: three sections. The camber line is halfway between the upper and the lower surface. More camber gives more lift at the same angle and a larger nose-down pitching moment.
:::

A symmetric section has no lift and no pitching moment at zero angle of attack. Tails use symmetric sections, because a tail has to push in both directions. Camber shifts the lift curve upward. A cambered section lifts at zero angle of attack and reaches a higher maximum lift coefficient. It also has a nose-down pitching moment at every angle, and that moment grows with the camber. A thicker section leaves more depth for the spar and usually stalls more gently, at the cost of some drag.

We want high maximum lift, low drag, and a small pitching moment. No airfoil has all three. The way the section stalls counts as much as its maximum lift coefficient. An airfoil that loses its lift suddenly gives the pilot no warning near the ground. It is worth giving up some maximum lift for a gentle stall.

### Published data

{numref}`tbl-airfoils` lists eight airfoils that are used on small aircraft. The values were computed with XFOIL at a Reynolds number of 200,000 and are published on Airfoil Tools (Drela, 1989; Airfoil Tools, n.d.).

:::{table} Section coefficients of eight airfoils at a Reynolds number of 200,000, predicted by XFOIL (Ncrit = 9). The values are read from the polars of Airfoil Tools. Lift and moment at zero angle of attack. The moment is about the quarter-chord point, which we take as the aerodynamic center. The slope is per radian.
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

Read the table with three cautions.

**These are section values.** The lift-to-drag column is the best ratio of an airfoil alone, between 67 and 86. The aircraft has a fuselage, a tail, a landing gear, and induced drag. Its best lift-to-drag ratio is several times lower ([page 5.2](drag-buildup.md) finds it for the example). Do not compare the two numbers.

**They are predictions at one Reynolds number.** A method of this kind is least reliable near the stall, where the flow separates (Drela, 1989). Treat the maximum lift values as estimates and use them to rank candidates. Compare 200,000 with the Reynolds numbers of your own wing, and get polars at your values when they differ.

**The moment column has a cost.** {numref}`fig-airfoil-data` plots two columns against each other. The three sections with the highest lift carry a pitching moment 2.5 to 4.4 times that of the other five. The tail balances this moment with a downward force, and the wing has to lift that force as well. The drag of doing so is the trim drag of [page 5.4](trim.md). Count the trim drag before you choose a high-lift section.

:::{figure} figures/p51-airfoil-data.svg
:label: fig-airfoil-data
:alt: Scatter plot of maximum lift coefficient, from 1.0 to 2.5, against pitching moment coefficient at zero angle of attack, from minus 0.30 to 0, for eight airfoils. Three airfoils form a group at the upper left: Selig S1223 at minus 0.271 and 2.29, Eppler E423 at minus 0.241 and 2.00, Selig S1210 at minus 0.245 and 1.96. Five form a group at the lower right, between minus 0.095 and minus 0.061 in moment and between 1.16 and 1.59 in lift: Clark Y, MH 32, Eppler 205, NACA 2412, and SD7062, the airfoil of the example, which has the highest lift of that group at 1.59.
:width: 85%

Predicted by XFOIL at a Reynolds number of 200,000, from the polars of Airfoil Tools (the data of {numref}`tbl-airfoils`). The airfoils fall into two groups: high lift with a large nose-down moment, and moderate lift with a small moment.
:::

### From the section to the wing

A finite wing does not reach the maximum lift coefficient of its airfoil. The lift is not uniform along the span, so one part of the wing stalls while the rest is still below its maximum. A first estimate for an unswept wing of high aspect ratio is (Raymer, 2018, Chapter 12)

$$
C_{L_\text{max}} \approx 0.9\; C_{l_\text{max}}
$$

This is the check that ties the airfoil to Chapter 2. The constraint diagram assumed a maximum lift coefficient for the aircraft. The airfoil has to deliver it.

### A weighted matrix for the example

An airfoil choice is a comparison of candidates on several criteria, so the {term}`weighted decision matrix` of [page 4.3](../chapter-4/selecting-a-concept.md) fits. The criteria come from the requirements. For the survey aircraft we take three:

- maximum lift coefficient, weight 0.40, because the stall speed sets the wing area;
- pitching moment closer to zero, weight 0.30, because the tail and the trim drag grow with it;
- minimum drag coefficient, weight 0.30, because the aircraft cruises at a low lift coefficient, where the drag of the section counts most.

The weights are invented for the example. We leave the lift-to-drag column out. It is a section value at one angle, and the aircraft cruises far from that angle.

Each column is scaled from 0 for the worst candidate to 1 for the best, then multiplied by its weight ({numref}`tbl-airfoil-trade`).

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

SD7062 comes first, 0.02 ahead of NACA 2412. A gap that small does not decide anything, so we check both against the assumption of Chapter 2, a maximum lift coefficient of 1.4 for the aircraft. The section needs $1.4 / 0.9 = 1.56$.

- SD7062: $0.9 \times 1.59 = 1.43$. It delivers the assumed value.
- NACA 2412: $0.9 \times 1.33 = 1.20$. It does not. With this airfoil the stall speed requirement needs a larger wing, and the constraint diagram has to be redrawn.

The example continues with SD7062. Its section values are in {numref}`tbl-airfoils`, and its thickness is 14% of the chord.

The order depends on the criteria. Add the section lift-to-drag ratio as a fourth criterion, with weights of 0.35 for maximum lift, 0.25 for lift-to-drag ratio, 0.20 for moment, and 0.20 for drag, and Selig S1210 comes first. State your criteria and your weights with the choice.

## Aspect ratio and the lift-curve slope

(lift-curve-slope)=
### The slope of a finite wing

The wing tips shed vortices that push the air behind the wing downward. This downwash tilts the lift backward, which is the {term}`induced drag`, and it lowers the angle of attack of the wing. The drag is

$$
C_{D_i} = k\, C_L^2 \qquad k = \frac{1}{\pi\, e\, \text{AR}}
$$

with the {term}`Oswald efficiency` $e$ of [page 5.2](drag-buildup.md). A higher aspect ratio gives a lower $k$ and a higher {term}`lift-to-drag ratio`.

The lower angle of attack shows up as a lower {term}`lift-curve slope`. A wing gains less lift per degree than its airfoil does. Two relations give the slope of a wing from the slope of its section, $C_{l_\alpha}$, per radian (Anderson, 2017, Chapter 5).

For a wing of high aspect ratio, above about 4, lifting-line theory gives

$$
C_{L_\alpha}^{W} = \frac{C_{l_\alpha}}{1 + \dfrac{C_{l_\alpha}}{\pi\, e\, \text{AR}}}
$$

Here $e$ is the span efficiency of the lift, which Anderson writes as $1/(1+\tau)$. It is close to 1 for a tapered wing. We use the Oswald efficiency of page 5.2 for it. If you lower the Oswald efficiency on page 5.2, keep this $e$ near 1.

For any aspect ratio, including the low values of tail surfaces, Helmbold's relation gives

$$
C_{L_\alpha} = \frac{\pi\, \text{AR}}{1 + \sqrt{1 + \left(\dfrac{\pi\, \text{AR}}{C_{l_\alpha}}\right)^{2}}}
$$

{numref}`fig-lift-slope` compares them for a section slope of $2\pi = 6.28$ per radian, the value of thin airfoil theory. At high aspect ratio the two agree. At low aspect ratio the lifting-line value is too high. A slender wing has a slope of $\pi\,\text{AR}/2$, and below an aspect ratio of 2 the lifting-line curve lies above that limit. We use the lifting-line relation for the wing and Helmbold's relation for the two tails.

:::{figure} figures/p51-lift-slope.svg
:label: fig-lift-slope
:alt: Line plot of lift-curve slope per radian, from 0 to 7, against aspect ratio, from 0 to 10. A horizontal dashed line marks the section value of 2 pi, 6.28. A solid curve, Helmbold, rises from 0 at an aspect ratio of 0 to 5.2 at 10. A dashed curve, lifting line, lies above it and reaches 5.2 at 10. A short dash-dot line through the origin, slender wing, crosses the lifting-line curve at an aspect ratio of 2. Points mark the vertical tail at an aspect ratio of 1.5 with a slope of 2.1 and the horizontal tail at 4 with 3.9, both on the Helmbold curve, and the wing at 6.5 with 4.8 on the lifting-line curve.
:width: 85%

Computed for a section slope of $2\pi$ per radian and a span efficiency of 1: lift-curve slope of a finite wing from the two relations. The points mark the three surfaces of the example, each on the relation the example uses for it. A surface of low aspect ratio gains much less lift per degree than its airfoil.
:::

**The example.** The section slope of SD7062 is 6.29 per radian. With the Oswald efficiency of 0.973 from page 5.2,

$$
C_{L_\alpha}^{W} = \frac{6.29}{1 + 6.29/(\pi \times 0.973 \times 6.5)} = 4.78\ \text{per radian}
$$

which is 24% below the section value. The horizontal tail of the example has an aspect ratio of 4 and a symmetric section with a slope of $2\pi$:

$$
C_{L_\alpha}^{T} = \frac{\pi \times 4}{1 + \sqrt{1 + {2}^{2}}} = 3.88\ \text{per radian}
$$

With $e = 1$, the lifting-line relation would give 4.19 for this tail, which is too high.

### Aspect ratio and the stall angle

A lower slope has one useful side. A surface of low aspect ratio needs a larger angle of attack to reach its maximum lift, so it stalls later. This is why the horizontal tail gets a lower aspect ratio than the wing. The tail has to keep working after the wing has stalled, so that the pilot can lower the nose.

## Taper, twist, dihedral, incidence, and sweep

**Taper.** A wing with an elliptical lift distribution along the span has the least induced drag. A straight taper with a ratio near 0.45 comes within about 1% of it without a curved outline (Raymer, 2018, Chapter 4). Taper also moves structure and mass toward the root, which makes the wing lighter and quicker in roll. It has two costs on a small aircraft. The tip chord is short, so the tip flies at a lower Reynolds number and tends to stall first. Every rib also has a different size. A rectangular wing, with a taper ratio of 1, is the easiest to build and has about 7% more induced drag than the elliptical wing. The example uses 0.60.

**Twist.** {term}`Washout` is a twist of the wing that sets the tip at a lower angle of attack than the root. The root then stalls first. The ailerons, which are near the tips, keep working through the stall, and the aircraft does not drop a wing. A few degrees are enough (Raymer, 2018, Chapter 4). The price is a small loss of lift. A tapered wing needs washout more than a rectangular one.

**Dihedral.** With {term}`dihedral`, the tips are higher than the root. When the aircraft slips sideways, dihedral rolls it back toward level. [Page 5.5](control-surfaces.md) estimates this effect and gives a range for it. The height of the wing on the fuselage acts in the same way: a high wing adds to the effect and a low wing takes away from it, as the cards of [page 4.2](../chapter-4/configuration-options.md) describe.

**Incidence.** The {term}`incidence` is the angle between the chord of the wing root and the reference line of the fuselage. Choose it so that the fuselage is level in cruise, where it has the least drag. The incidences of the wing and of the tail together decide the elevator angle at each speed, which [page 5.4](trim.md) computes.

**Sweep.** At the speeds of a small aircraft sweep brings no gain in drag. Keep the quarter-chord line straight unless the layout needs the wing moved.

:::{admonition} Your RFP
:class: rfp

The RFP limits the wingspan to 150 cm. Assignment A5 uses the methods of this page.

- What wing area do your design point and your takeoff weight give? With the span limit, what is the highest aspect ratio you can have?
- If the span limit holds you back, which do you give up: aspect ratio or wing loading? What does each choice cost?
- What are the Reynolds numbers of your wing at the stall speed, in cruise, and at the maximum speed? How do they compare with 200,000?
- Which criteria do you use to compare airfoils, and which requirement stands behind each one?
- Does your airfoil deliver the maximum lift coefficient that your constraint diagram assumed?
:::

:::{important} Summary
- Area, aspect ratio, and taper ratio fix the planform. The mean aerodynamic chord is the reference length for the Reynolds number and for every position along the aircraft.
- Choose the airfoil with a weighted matrix on data at your Reynolds number, then check that it delivers the maximum lift coefficient assumed in the constraint diagram.
- The lift-curve slope of the wing comes from lifting-line theory, and that of the tails from Helmbold's relation.
:::

:::{exercise} For discussion
:label: ex-wing-design

1. A team raises its aspect ratio from 6 to 8 at the same wing area. What happens to the span, to the mean aerodynamic chord, and to the Reynolds number in cruise?
2. Two airfoils have maximum lift coefficients of 1.6 and 2.0. The second has three times the pitching moment of the first. Name two things you need to know before you can say which one gives the lighter aircraft.
3. Your airfoil data are at a Reynolds number of 200,000 and your wing stalls at 120,000. Is your stall speed estimate optimistic or pessimistic?
4. Why does a tail with an aspect ratio of 3 stall at a larger angle of attack than a wing with an aspect ratio of 7 and the same airfoil?
:::

## References

- Abbott, I. H., & von Doenhoff, A. E. (1959). *Theory of Wing Sections*. Dover.
- Anderson, J. D. (2017). *Fundamentals of Aerodynamics* (6th ed.). McGraw-Hill. Chapter 5.
- Airfoil Tools. (n.d.). *Airfoil database and polars*. http://airfoiltools.com
- Drela, M. (1989). XFOIL: An analysis and design system for low Reynolds number airfoils. In T. J. Mueller (Ed.), *Low Reynolds Number Aerodynamics*. Springer.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapters 4 and 12.

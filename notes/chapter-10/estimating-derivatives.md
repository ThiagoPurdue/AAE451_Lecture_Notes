---
title: "10.2 Estimating the derivatives"
short_title: 10.2 The derivatives
---

[Page 10.1](aerodynamic-model.md) named the derivatives and said what each one does. The next step needs their values. Chapter 5 already computed about half of them, because static stability and control sizing cannot be done without them. This page adds the rest: the rate derivatives and the small control terms.

The method is the {term}`component build-up`. Look at one part of the aircraft, find the small angle that a motion gives to the air at that part, turn the angle into a force with the lift-curve slope of the part, and multiply by the arm. The same four steps give almost every derivative on this page. You can do them by hand with the drawings and a calculator, and in A10 you do so for two derivatives.

:::{note} Key takeaways
- A rotation moves each part of the aircraft through the air, so it changes the angle of attack of that part. Most of the rate derivatives follow from this.
- The vertical tail alone gives nine terms. They all come from one side force with two arms: $l_v$ behind the wing, and $z_v$ above the center of gravity.
- The fin sits above the center of gravity. This makes $C_{l_\beta}$ more negative and $C_{l_r}$ more positive.
- Trust the pitch derivatives most. The ones that depend on the flow at the fin, on the fuselage, or on the drag of the ailerons can be wrong by a third or more.
:::

## What Chapter 5 already gives

{numref}`tbl-ed-blocks` lists the building blocks of the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft), with the page that computed each one. The two loadings are camera on board and camera removed. In cruise at 24 m/s they need lift coefficients of 0.318 and 0.256.

:::{table} Building blocks for the derivatives of the example aircraft. Angles are in radians.
:label: tbl-ed-blocks

| Quantity | Symbol | Value | Page |
| --- | --- | ---: | --- |
| Lift-curve slope of the wing | $C_{L_\alpha}^{W}$ | 4.78 | 5.3 |
| Lift-curve slope of the wing in roll | $C_{L_\alpha}^\text{roll}$ | 3.89 | 5.5 |
| Lift-curve slope of the horizontal tail | $C_{L_\alpha}^{T}$ | 3.88 | 5.3 |
| Lift-curve slope of the vertical tail | $C_{L_\alpha}^{V}$ | 2.09 | 5.5 |
| Downwash slope | $d\varepsilon/d\alpha$ | 0.468 | 5.3 |
| Horizontal tail volume coefficient and arm in chords | $V_H$, $l_t/\bar c$ | 0.541, 2.46 | 5.3 |
| Vertical tail volume coefficient | $V_V$ | 0.07 | 5.5 |
| Flow factor at the vertical tail, sideslip only | $\eta_v(1 + d\sigma/d\beta)$ | 0.877 | 5.5 |
| Control effectiveness of the elevator, rudder, and ailerons | $\tau_e$, $\tau_r$, $\tau_a$ | 0.562, 0.601, 0.518 | 5.4, 5.5 |
| Induced drag factor of the wing | $k$ | 0.0503 | 5.4 |

:::

The static derivatives and control powers of Chapter 5 stay as they are, except for the pitching moments, which page 10.1 [moved to the real centers of gravity](aerodynamic-model.md#moving-the-moments).

## The horizontal tail in a pitch rate

Suppose the nose rises at the rate $q$. The horizontal tail sits at the arm $l_t$ behind the wing. The arm $l_t$ is measured from the quarter chord of the wing, as in Chapter 5, and the center of gravity is close to that point. The tail therefore moves down at the speed $q\,l_t$ ({numref}`fig-ed-pitch`). The tail then meets air that comes up from below, and its angle of attack grows by

$$
\Delta\alpha_t = \frac{q\,l_t}{V} = 2\,\frac{l_t}{\bar c}\;\hat q
$$

The 2 comes from the definition $\hat q = q\,\bar c/(2V)$, and it is often forgotten.

:::{figure} figures/p102-pitch-rate.svg
:label: fig-ed-pitch
:alt: Side view of the example aircraft, nose to the left, with the horizontal tail section shaded. A curved arrow ahead of the nose shows the pitch rate q, nose up. An arrow from the tail points down, labeled the tail moves down at the speed q times l t. A heavier arrow points up from the tail, labeled extra lift, nose down, against the rotation. A dimension line above the aircraft marks the tail arm l t, from the quarter chord of the wing to the tail.
:width: 75%

Schematic, to scale, of the example aircraft in a pitch rate. The tail moves down, meets the air from below, and makes extra lift. The lift pushes the nose back down, so the moment always opposes the rotation.
:::

The extra lift of the tail is $C_{L_\alpha}^{T}\,\Delta\alpha_t$ on the area $S_t$. Referred to the wing area, it gives the first derivative. Multiplied by the arm, it gives the second:

:::{math}
:label: eq-ed-pitch
C_{L_q} = 2\,V_H\,C_{L_\alpha}^{T} \qquad\qquad C_{M_q} = -2\,V_H\,\frac{l_t}{\bar c}\,C_{L_\alpha}^{T}
:::

$$
C_{L_q} = 2 \times 0.541 \times 3.88 = 4.20
$$

and $C_{M_q}$ = −10.33 from page 5.5. The wing adds a small amount of damping that the estimate leaves out, so the real value is a little more negative.

The derivative $C_{M_{\dot\alpha}}$ belongs to the same tail. When the angle of attack of the wing changes, its downwash needs the time $l_t/V$ to travel back. During that time the tail still sees the old downwash, which is an error in its angle of attack of $(d\varepsilon/d\alpha)\,\dot\alpha\,l_t/V$. This error has the same form as the angle of the pitch rate, times the downwash slope. Page 5.5 found $C_{M_{\dot\alpha}}$ = −4.83.

**Drag.** The drag changes with the angle of attack because it changes with the lift: $C_{D_\alpha} = (dC_D/dC_L)\,C_{L_\alpha}$. The slope of the trimmed polar in cruise is 0.0316 with the camera and 0.0251 without it, so $C_{D_\alpha}$ is $0.0316 \times 5.234 = 0.17$ and $0.0251 \times 5.234 = 0.13$.

## The vertical tail: one force, nine terms

The vertical tail is a small wing standing on its root. Any motion that gives it an angle of attack makes a side force. The side force acts at two arms. The distance $l_v$ behind the quarter chord of the wing, which is close to the center of gravity, makes a yawing moment. The height $z_v$ above the center of gravity makes a rolling moment.

Three things give the fin an angle: a sideslip, a yaw rate, and the rudder. Three angles times one force and two moments make nine terms. One number collects the size of the fin, its side-force slope referred to the wing area:

$$
a_v = \frac{S_v}{S}\,C_{L_\alpha}^{V}
$$

with $S_v/S = 0.0571/0.314 = 0.1818$, so $a_v = 0.1818 \times 2.09 = 0.380$.

**The height of the fin.** The force acts near the mid-height of the fin. The fin stands on the fuselage, and the center of gravity is a little above the centerline of the fuselage, so

:::{math}
:label: eq-ed-zv
z_v = \frac{d_f}{2} + \frac{h_v}{2} - z_\text{cg}
:::

With the camera on board, $z_v = 0.060 + 0.1465 - 0.0110 = 0.1955$ m, and without it $z_v = 0.060 + 0.1465 - 0.0172 = 0.1893$ m. In spans, $z_v/b = 0.1955/1.43 = 0.1367$ and $0.1893/1.43 = 0.1324$. The arm in yaw is $l_v/b = 0.55/1.43 = 0.3846$.

:::{table} The nine terms of the vertical tail. The first column gives the angle at the fin that each motion makes, positive when the air comes from the right. The two moment columns are the side force times an arm.
:label: tbl-ed-fin

| Motion and the angle it gives the fin | Side force $C_Y$ | Roll: side force times $z_v/b$ | Yaw: side force times $-l_v/b$ |
| --- | --- | --- | --- |
| Sideslip: $\eta_v(1 + d\sigma/d\beta)\,\beta$ | $C_{Y_\beta} = -a_v\,\eta_v(1 + d\sigma/d\beta)$ | negative, in $C_{l_\beta}$ | positive, in $C_{n_\beta}$ |
| Yaw rate: $-2\,(l_v/b)\,\hat r$ | $C_{Y_r} = 2\,a_v\,l_v/b$ | positive, in $C_{l_r}$ | negative, $C_{n_r}$ |
| Rudder: $-\tau_r\,\delta_r$ | $C_{Y_{\delta_r}} = a_v\,\tau_r$ | positive, $C_{l_{\delta_r}}$ | negative, $C_{n_{\delta_r}}$ |

:::

**Sideslip.** Air from the right pushes the fin to the left. The side force is negative, and with the flow factor of page 5.5

$$
C_{Y_\beta}^{V} = -0.380 \times 0.877 = -0.3333
$$

The force acts above the center of gravity and to the left, so it rolls the aircraft to the left. This is a second dihedral effect that comes with every fin:

$$
C_{l_\beta}^{V} = -0.3333 \times 0.1367 = -0.0456
$$

Page 5.5 found −0.058 from the wing alone. That is the part you set with the dihedral, and the page left the fin out. Both act on the aircraft, so the total is their sum:

$$
C_{l_\beta} = -0.058 - 0.0456 = -0.104
$$

In the course code, the row `Cl_beta` of the derivative table holds the wing part alone, and the stability report prints the fin part on a separate line. Add the two before you use the value on pages 10.3 to 10.5, and say in your deck which one your table shows.

The fin makes 44% of the total. The total is still inside the band of −0.15 to −0.05 that page 5.5 recommends, and [page 10.4](modes-and-records.md) shows that this derivative decides whether the spiral is stable. Without the camera the arm is a little shorter: $-0.3333 \times 0.1324 = -0.0441$, and $C_{l_\beta} = -0.058 - 0.0441 = -0.102$. The yawing moment of the same force is the first term of $C_{n_\beta}$ on page 5.5.

**Yaw rate.** {numref}`fig-ed-yaw` shows a yaw rate to the right. The fin moves to the left at the speed $r\,l_v$, so it meets air from the left, which gives a side force to the right:

$$
C_{Y_r} = 2 \times 0.3846 \times 0.380 = 0.292
$$

:::{figure} figures/p102-yaw-rate.svg
:label: fig-ed-yaw
:alt: Two views of the example aircraft in a yaw rate to the right. From above, nose to the left and right wing at the top, a curved arrow ahead of the nose turns toward the right wing, labeled yaw rate r, nose right. At the vertical tail a thin arrow points to the bottom of the page, labeled the fin moves left at r times l v, and a heavy arrow points to the top, labeled side force to the right. From behind, the same side force points to the right from the middle of the fin. A dimension on the left marks the height of the fin z v between the center of gravity and the line of the force, and a curved arrow under the right wing shows a rolling moment, right wing down.
:width: 100%

Schematic, to scale, of the example aircraft in a yaw rate to the right. The side force on the fin points to the right. Behind the center of gravity it turns the nose back to the left, which is the yaw damping. Above the center of gravity it lowers the right wing, so the fin term of $C_{l_r}$ is positive.
:::

:::{warning} The sign of the fin term of $C_{l_r}$
In a yaw rate to the right the side force on the fin points to the right, and it acts above the center of gravity. It lowers the right wing. The rolling moment is positive, and the fin adds to $C_{l_r}$. Some notes and slides print this term with a minus sign. Check yours with {numref}`fig-ed-yaw`.
:::

**Rudder.** A positive rudder has its trailing edge to the left, which pushes the fin to the right. The effectiveness $\tau_r$ scales its side force:

$$
C_{Y_{\delta_r}} = 0.380 \times 0.601 = 0.228
$$

The rolling moment is $C_{l_{\delta_r}} = 0.228 \times 0.1367 = 0.031$ with the camera and $0.228 \times 0.1324 = 0.030$ without it. The yawing moment is the rudder power of page 5.5, −0.0879.

## The fuselage in a sideslip

A sideslip also pushes on the side of the fuselage. For a rough estimate, multiply the side area of the fuselage by a coefficient. For a cylinder with rounded ends, 1.05 m long and 0.12 m in diameter, the side area is 0.1229 m². With a coefficient of 0.40 per radian,

$$
C_{Y_\beta}^\text{fuselage} = -\frac{0.40 \times 0.1229}{0.314} = -0.157
$$

and the total is $C_{Y_\beta} = -0.3333 - 0.157 = -0.490$. The 0.40 is a starting value of this course. Slender-body theory gives less than half of it for a round fuselage, and a fuselage with flat sides gives more. The effect of the fuselage on $C_{n_\beta}$ is larger and already counted on page 5.5.

## The wing in a roll rate and in a yaw rate

**Roll damping.** The down-going wing gains angle of attack and the up-going wing loses it. Page 5.5 integrated this along the span and found $C_{l_p}$ = −0.567.

**Rolling moment due to yaw rate.** When the nose swings to the right, the left wing moves forward and the right wing falls back. A strip at the distance $y$ from the centerline sees the speed $V - r\,y$. The left wing flies faster and lifts more, and the right wing drops. The moment grows with the lift the wing carries. For an elliptic lift distribution the integral over the span gives $C_L/4$, and for a uniform one $C_L/3$. The estimate takes the elliptic value and adds the fin term:

:::{math}
:label: eq-ed-clr
C_{l_r} = \frac{C_L}{4} + C_{Y_r}\,\frac{z_v}{b}
:::

With the camera, $0.318/4 = 0.0795$ from the wing and $0.292 \times 0.1367 = 0.0399$ from the fin make $C_{l_r}$ = 0.119. Without it, $0.256/4 = 0.0640$ and $0.292 \times 0.1324 = 0.0387$ make 0.103. This derivative depends on the speed, through the lift coefficient. In the approach, at a high lift coefficient, it is about two times larger than in cruise.

**Yawing moment due to roll rate.** In a roll to the right, the right wing goes down and meets the air from below. Lift is perpendicular to the local air, so on that wing it tilts forward, and on the other wing it tilts back. The pair turns the nose to the left. For an elliptic distribution

:::{math}
:label: eq-ed-cnp
C_{n_p} = -\frac{C_L}{8}
:::

which gives $-0.318/8 = -0.040$ and $-0.256/8 = -0.032$. The fin opposes this moment. In a roll to the right the top of the fin moves to the right, and that gives a side force to the left and a positive yawing moment. Caughey (2011) estimates this part as $(8/3\pi)(h_v/b)\,V_V\,C_{L_\alpha}^{V}$. For the example fin that is about +0.025, more than half of the wing term with the opposite sign. Keep the wing term alone, as the course code does, and put $C_{n_p}$ on the list of values not to trust.

## The ailerons and adverse yaw

Aileron power came from strip theory on page 5.5: $C_{l_{\delta_a}}$ = 0.261 per radian, with the warning that small aircraft often reach only 1/1.3 to 1/2 of it.

The wing half with the aileron down makes more lift, and so more induced drag. Its drag coefficient grows with $k C_L^2$, so a lift change $\Delta C_L$ on one half adds a drag of $2\,k\,C_L\,\Delta C_L$, and the other half loses as much. The two drags act at the same arms as the two lifts. The yawing moment is then the rolling moment times $2kC_L$, against the turn:

:::{math}
:label: eq-ed-cnda
C_{n_{\delta_a}} = -2\,k\,C_L\,C_{l_{\delta_a}}
:::

$$
C_{n_{\delta_a}} = -2 \times 0.0503 \times 0.318 \times 0.261 = -0.008
$$

and −0.007 without the camera. This formula applies the induced drag relation of the whole wing to the strips with the ailerons. Lifting-line theory gives about 1.5 times as much for this wing, and the aileron hinge adds {term}`parasite drag` that neither method counts. Expect a real aircraft to need more rudder in a turn entry than this number predicts.

## The complete table

{numref}`tbl-ed-all` gives the derivatives required in A10 for the example, next to the published values of the Navion. The table of the course code also lists $C_{L_0}$, $C_{D_0}$, $K$, and $C_{M_0}$, and it has no row for $C_{D_\alpha}$. The Navion is a four-seat airplane of 2,750 lb. Its derivatives in level flight at sea level and $C_L$ = 0.41 were published by Teper (1969). It is about 350 times heavier than the example, and still most of the values are close. Dimensionless derivatives depend on proportions, and the two aircraft have similar proportions.

:::{table} Derivatives of the example aircraft in cruise at 24 m/s, per radian, with the usual range for a light conventional aircraft with a tail and the published values of the Navion. The usual ranges are screening values of this course.
:label: tbl-ed-all

| Derivative | Camera on board | Camera removed | Usual range | Navion |
| --- | ---: | ---: | --- | ---: |
| $C_{L_\alpha}$ | 5.23 | 5.23 | 4 to 6 | 4.44 |
| $C_{L_q}$ | 4.20 | 4.20 | none | not listed |
| $C_{L_{\delta_e}}$ | 0.48 | 0.48 | none | 0.355 |
| $C_{D_\alpha}$ | 0.17 | 0.13 | none | 0.330 |
| $C_{M_\alpha}$ | −0.887 | −0.701 | −1.6 to −0.3 | −0.683 |
| $C_{M_q}$ | −10.33 | −10.33 | −25 to −5 | −9.96 |
| $C_{M_{\dot\alpha}}$ | −4.83 | −4.83 | −8 to −1 | −4.36 |
| $C_{M_{\delta_e}}$ | −1.16 | −1.14 | −1.6 to −0.5 | not listed |
| $C_{Y_\beta}$ | −0.490 | −0.490 | −1.0 to −0.2 | −0.564 |
| $C_{Y_r}$ | 0.292 | 0.292 | none | not listed |
| $C_{Y_{\delta_r}}$ | 0.228 | 0.228 | none | 0.157 |
| $C_{l_\beta}$ | −0.104 | −0.102 | −0.15 to −0.05 | −0.074 |
| $C_{l_p}$ | −0.567 | −0.567 | −0.60 to −0.30 | −0.410 |
| $C_{l_r}$ | 0.119 | 0.103 | 0.05 to 0.25 | 0.107 |
| $C_{l_{\delta_a}}$ | 0.261 | 0.261 | 0.10 to 0.30 | 0.134 |
| $C_{l_{\delta_r}}$ | 0.031 | 0.030 | none | 0.0118 |
| $C_{n_\beta}$ | 0.0774 | 0.0774 | 0.05 to 0.15 | 0.0701 |
| $C_{n_p}$ | −0.040 | −0.032 | none | −0.0575 |
| $C_{n_r}$ | −0.1125 | −0.1125 | −0.25 to −0.05 | −0.125 |
| $C_{n_{\delta_a}}$ | −0.008 | −0.007 | −0.030 to −0.003 | −0.0035 |
| $C_{n_{\delta_r}}$ | −0.0879 | −0.0879 | −0.12 to −0.04 | −0.0717 |

:::

{numref}`fig-ed-ranges` places the same values inside their ranges. The course code draws this chart for your aircraft. A value outside its range is a reason to look for an error, although sometimes the aircraft is only unusual. A value inside its range can still be wrong.

:::{figure} figures/p102-ranges.svg
:label: fig-ed-ranges
:alt: A dot plot of fourteen derivatives, one per row, each on a bar that stands for its usual range, from 0 at the low end to 1 at the high end. The row labels give the range. Squares mark the example with the camera on board, triangles with the camera removed, and open circles the Navion. All markers lie inside their bars. The two loadings differ visibly only for the pitch stiffness, near 0.55 and 0.69, the roll due to yaw rate, near 0.35 and 0.26, and the adverse yaw, near 0.80 and 0.86. The example is near the strong end for roll damping, near 0.1 where the low end is minus 0.60, and for aileron power, near 0.8. The Navion is close to the example in pitch damping, yaw stiffness, and yaw damping, and far from it in lift-curve slope, roll damping, and aileron power.
:width: 85%

Computed derivatives of the example aircraft, and the published ones of the Navion (Teper, 1969), inside their usual ranges. The two loadings share most values. Only the pitch stiffness and the two terms that grow with the lift coefficient move.
:::

## How to check a value by hand

A hand check must be independent of the code. If you retype the formula with the intermediate results of the code, you repeat its errors. Go back to the drawing:

1. Choose a derivative that matters for your design, and write its formula from this page or from Chapter 5.
2. Measure the lengths and areas on your own CAD model or drawing, and compute the slopes and volume coefficients again.
3. Compute the value with units, keep four digits until the end, and compare with the code.
4. A difference under about 2% is rounding. If it is larger, find the input that differs. It is often an area (exposed against total), an arm (from the leading edge against the quarter chord), or degrees against radians.

Good candidates are $C_{M_q}$ for the pitch plane, because the arm enters twice, and the sum of wing and fin in $C_{l_\beta}$ for the lateral plane.

## Which values to trust least

Fletcher (1971) compared several estimation methods with wind tunnel tests of two aircraft models. The lift-curve slope came within 10%, and the pitch derivatives were reasonable. The lateral-directional derivatives were often far off, and most of the differences between the methods came from the effectiveness of the vertical tail. The scatter was largest for $C_{l_\beta}$ and $C_{Y_\beta}$. The ranking for the example, the least certain first, follows the same pattern:

1. **$C_{n_p}$.** It is the sum of two effects of similar size and opposite sign, so even its sign is not certain.
2. **$C_{n_{\delta_a}}$.** The formula leaves out the profile drag of the ailerons, and lifting-line theory gives a value 1.5 times larger.
3. **$C_{l_\beta}$.** It has three parts, and two of them come from empirical relations. The wing height term and the fin term depend on the flow around the fuselage.
4. **$C_{Y_\beta}$.** A third of it comes from an assumed coefficient for the fuselage.
5. **$C_{l_{\delta_a}}$.** Strip theory gives too much, by a factor of 1.3 to 2.

An uncertain value is a problem only if it changes how the aircraft flies. The first two are the least certain, but an error of 30% in either one hardly changes the motion. An error of 30% in $C_{l_\beta}$ can change the sign of the spiral. Page 10.4 shows how to find out which errors matter for your aircraft.

:::{admonition} Your RFP
:class: rfp

- Which two derivatives will you check by hand, and from which drawing will you take the lengths?
- Where is the aerodynamic center of your fin above the center of gravity, with and without the payload?
- Which of your values lie outside the usual range, and what about your aircraft explains it?
- Which three derivatives do you trust least, and would your aircraft fly differently if they were wrong by 30%?
:::

:::{important} Summary
- A rotation gives each part of the aircraft a local angle of attack. That angle, the lift-curve slope, and an arm give the derivative.
- The fin makes one side force with two arms. In a sideslip it adds to the dihedral effect, and in a yaw rate it adds a positive rolling moment.
- $C_{l_r}$, $C_{n_p}$, and $C_{n_{\delta_a}}$ grow with the lift coefficient, so they are larger in the approach than in cruise. The pitching moments change with the center of gravity.
:::

:::{exercise} For discussion
:label: ex-estimating-derivatives

1. Your fin moves 100 mm closer to the wing with the same area. By what fraction do $C_{n_\beta}$ (fin part), $C_{Y_r}$, and $C_{n_r}$ change?
2. Repeat {numref}`tbl-ed-fin` for a fin that hangs below the fuselage. Which signs change?
3. The example flies its approach near a lift coefficient of 0.83. Estimate $C_{l_r}$, $C_{n_p}$, and $C_{n_{\delta_a}}$ there. What does this mean for the use of the rudder in the turn to final?
4. A simulator computes $C_{l_p}$ from the lift-curve slope of the wing in level flight, 4.78, in place of the slope in roll, 3.89. What roll rate error does this give for the same aileron?
5. The Navion has half the aileron power of the example. Give two geometric reasons this could be so, and say how you would check them.
:::

## References

- Caughey, D. A. (2011). *Introduction to Aircraft Stability and Control: Course Notes for M&AE 5070*. Cornell University.
- Fletcher, H. S. (1971). *Comparison of Several Methods for Estimating Low-Speed Stability Derivatives for Two Airplane Configurations* (NASA TN D-6531). National Aeronautics and Space Administration.
- Nelson, R. C. (1998). *Flight Stability and Automatic Control* (2nd ed.). McGraw-Hill.
- Teper, G. L. (1969). *Aircraft Stability and Control Data* (NASA CR-96008). National Aeronautics and Space Administration.

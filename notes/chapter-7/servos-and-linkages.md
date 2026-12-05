---
title: "7.2 Servos and linkages"
short_title: 7.2 Servos and linkages
---

[Page 7.1](avionics-and-placement.md) gave every servo a place in the airframe. This page checks whether each servo is strong enough. The air pushes a deflected control surface back toward neutral, and the servo has to hold the surface against that push at the maximum level speed. We compute the push, pass it through the linkage, and compare it with the torque the servo has at the voltage it is fed.

:::{note} What to take from this page
- The air load on a deflected surface makes a hinge moment. It grows with the square of the speed and with the square of the chord of the surface.
- Thin airfoil theory gives the hinge moment coefficient from the camber of the airfoil, the angle of the surface, and the angle of attack.
- The linkage divides the hinge moment by its ratio. A larger ratio uses more servo travel, and the travel sets its limit.
- The torque of a servo depends on its supply voltage. The check compares the torque required with the torque available at the voltage of the servo rail, at the maximum level speed.
:::

## The hinge moment

We start with the load that the servo works against. When a control surface is deflected, the pressure on it changes, and the new load acts behind the hinge line. It turns the surface back toward neutral ({numref}`fig-sv-hinge`).

:::{prf:definition} Hinge moment
:label: def-hinge-moment

The {term}`hinge moment` $H$ is the moment of the air load on a control surface about its hinge line. It is positive when it turns the trailing edge the same way as a positive angle of the surface.
:::

:::{figure} figures/p72-hinge-geometry.svg
:label: fig-sv-hinge
:alt: A symmetric airfoil section with its nose to the left and an open arrow for the air arriving from the left at the speed V. The rear part of the section is a hatched control surface, turned trailing edge down by the angle delta about the hinge line at its front, and a dashed outline shows its neutral position. A thin curved arrow at the trailing edge shows the positive sense of delta and of H, trailing edge down. A force arrow on the surface, labeled air load on the surface, points up and aft, and a heavy curved arrow below the hinge shows its moment about the hinge line turning the surface back up toward neutral, so here H is negative. Two dimensions give the chord of the surface, c f, from the hinge line to the trailing edge, and the chord of the section, c.
:width: 100%

Schematic. The air load on the deflected surface acts behind the hinge line, so its moment about the hinge turns the surface back toward neutral. With the trailing edge down, a positive angle, the hinge moment is negative. The servo holds the surface against this moment.
:::

We write the hinge moment with a coefficient, in the same way as lift and drag. The reference area is the area of the surface, its span $b_f$ times its mean chord $c_f$ aft of the hinge line. The reference length is the same chord $c_f$:

:::{math}
:label: eq-sv-hinge
H = C_h\, q\, S_f\, c_f = C_h\, q\, b_f\, c_f^{\,2}
:::

Here $q = \tfrac{1}{2}\rho V^2$ is the dynamic pressure and $C_h$ is the hinge moment coefficient. Two things follow before we know $C_h$. The dynamic pressure contains the speed squared. Twice the speed gives 4 times the hinge moment. The chord is squared as well, so twice the chord at the same span also gives 4 times the hinge moment.

## Hinge moment coefficients from thin airfoil theory

Now we need the coefficient. For small angles it is a sum of three terms. One comes from the camber of the airfoil, one from the angle $\delta$ of the surface, and one from the angle of attack $\alpha$ of the wing or the tail that carries it, measured from the chord line of the section:

:::{math}
:label: eq-sv-ch
C_h = C_{h_0} + C_{h_\delta}\,\delta + C_{h_\alpha}\,\alpha
:::

Both angles are in radians. The angle of the surface is positive with the trailing edge down, as in Chapter 5, and for the rudder with the trailing edge to the left.

Thin airfoil theory gives the two slopes for a plain surface with a sealed gap (Glauert, 1927; Abbott & von Doenhoff, 1959). They depend only on the chord fraction $c_f/c$, the chord of the surface over the chord of the section. {numref}`fig-sv-coefficients` plots them, and {numref}`tbl-sv-coefficients` lists them at round chord fractions.

:::{figure} figures/p72-hinge-coefficients.svg
:label: fig-sv-coefficients
:alt: A graph of two hinge moment coefficients per radian, with the sign changed, against the chord of the surface over the chord of the section from 0.10 to 0.50. The solid curve for the angle of the surface rises slowly from 0.88 to 1.07. The dashed curve for the angle of attack rises from 0.34 to 0.86. On both curves a circle marks the aileron at 0.25, a square the elevator at 0.30, and a triangle the rudder at 0.35.
:width: 85%

Computed from thin airfoil theory (Glauert, 1927), with the three surfaces of the invented survey aircraft marked: the two slopes of the hinge moment coefficient, with the sign changed. The term of the angle of the surface changes little with the chord fraction, so the size of a hinge moment comes mostly from the chord itself in [](#eq-sv-hinge).
:::

:::{table} Hinge moment coefficients of a plain control surface from thin airfoil theory, per radian, referred to the area and the chord of the surface.
:label: tbl-sv-coefficients

| $c_f/c$ | Angle of the surface, $C_{h_\delta}$ | Angle of attack, $C_{h_\alpha}$ |
| ---: | ---: | ---: |
| 0.15 | −0.903 | −0.427 |
| 0.20 | −0.923 | −0.499 |
| 0.25 | −0.944 | −0.565 |
| 0.30 | −0.965 | −0.627 |
| 0.35 | −0.988 | −0.687 |
| 0.40 | −1.013 | −0.745 |

:::

Both slopes are negative. A surface deflected trailing edge down is pushed up, and a surface on a wing at a positive angle of attack is also pushed up.

The first term, $C_{h_0}$, is the hinge moment of the section at zero angle of attack with the surface at neutral. A symmetric section has none, so it is zero for the tails. A cambered section carries lift at zero angle of attack, and part of that load sits on the surface and pushes its trailing edge up, so $C_{h_0}$ is negative. Thin airfoil theory gives it from the shape of the mean line (Glauert, 1927). The wing of the example uses the SD7062 airfoil, with $C_{l_0}$ = 0.43 ([page 5.1](../chapter-5/wing-design.md)). The example stands in a NACA four-digit mean line with its highest camber at 40% of the chord, and takes the camber, 3.8% of the chord, that gives the same lift at zero angle of attack in thin airfoil theory. For the aileron, with a chord fraction of 0.25, this gives $C_{h_0}$ = −0.120.

Three limits of this theory belong in your report.

- It has no boundary layer. On a real section the boundary layer thickens over the surface and changes the load there. If you find section data or a test for your airfoil and your surface, compare it with the theory and report the difference.
- It is for a section. Near the tip of a wing or a tail the load is lower.
- Its camber term in the example comes from a mean line matched to the lift of the airfoil, not from the mean line of the airfoil itself. Section data or a panel code gives this term for your airfoil.

The surface is also assumed plain. A surface with its hinge line set back from its nose, or with a balance area ahead of the hinge, has a lower hinge moment. The table does not apply to it.

## The three surfaces of the example

We now apply [](#eq-sv-hinge) to the example. Chapter 5 sized its three control surfaces. The check uses the largest angle of each one at the maximum level speed, the highest speed the aircraft can keep in level flight at full throttle. The speed is highest on a fully charged pack, so we use that value. [Page 6.3](../chapter-6/matching.md) computes it, and for the example it is 34.1 m/s.

We work the elevator first. It runs over the whole span of the horizontal tail, 0.526 m, and its chord is 0.30 of the tail chord, which gives 0.0393 m. It travels 25° up and 15° down.

**Step 1, the dynamic pressure.** With the sea level density of 1.225 kg/m³,

:::{math}
q = \tfrac{1}{2} \times 1.225 \times 34.1^2 = 712.2\ \text{Pa}
:::

**Step 2, the angles.** The larger angle is 25° up, so $\delta$ is −25°, which is −0.4363 rad. The second angle is the angle of attack of the tail in level flight at this speed. The trim calculation of [page 5.4](../chapter-5/trim.md), with the camera on board, gives −2.71°, which is −0.0473 rad. The tail flies at a small negative angle because it carries a download.

**Step 3, the coefficient.** The tail has a symmetric section, so $C_{h_0}$ = 0. With the slopes for a chord fraction of 0.30,

:::{math}
C_h = (-0.965)(-0.4363) + (-0.627)(-0.0473) = 0.4507
:::

The elevator angle gives most of it. The sign is positive: the air pushes the trailing edge down, back toward neutral.

**Step 4, the hinge moment.**

:::{math}
H = 0.4507 \times 712.2 \times 0.526 \times 0.0393^2 = 0.261\ \text{N}{\cdot}\text{m}
:::

Servo datasheets use the centimeter, so we continue in N·cm: the hinge moment of the elevator is 26.1 N·cm.

{numref}`tbl-sv-hinge` repeats the steps for the other two surfaces. The vertical tail flies at zero angle of attack in straight flight. The aileron row is for one aileron, and each aileron has its own servo. Its angle of attack is that of the wing in trimmed level flight at this speed, from the same trim calculation: −1.65°, which is −0.0288 rad. It is negative because the cambered wing needs little lift at 34.1 m/s and gives some at zero angle.

The aileron travels 20° each way, and the camber term sets which limit to take. It pushes the trailing edge up, and so does an aileron that goes down, so the two add when $\delta$ is +20°, which is 0.3491 rad:

:::{math}
C_h = -0.120 + (-0.944)(0.3491) + (-0.565)(-0.0288) = -0.4333
:::

The camber term is 28% of this coefficient. Without it the aileron would need the up-going limit and would have 16.2 N·cm, so the camber adds 25% to the hinge moment of the aileron.

:::{table} Hinge moments of the three control surfaces of the example at the maximum level speed of 34.1 m/s. The angle $\delta$ is the travel limit that gives the larger moment, and $H$ is the size of the moment.
:label: tbl-sv-hinge

| Surface | $c_f/c$ | Span $b_f$, m | Chord $c_f$, mm | $C_{h_0}$ | $C_{h_\delta}$ | $C_{h_\alpha}$ | $\delta$, degrees | $\alpha$, degrees | $C_h$ | $H$, N·cm |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Aileron (one) | 0.25 | 0.286 | 48.0 | −0.120 | −0.944 | −0.565 | 20 | −1.65 | −0.4333 | 20.3 |
| Elevator | 0.30 | 0.526 | 39.3 | 0 | −0.965 | −0.627 | −25 | −2.71 | 0.4507 | 26.1 |
| Rudder | 0.35 | 0.293 | 68.2 | 0 | −0.988 | −0.687 | ±25 | 0 | 0.4311 | 41.8 |

:::

The rudder has the largest hinge moment. Its area, 0.0200 m², is about the same as the 0.0207 m² of the elevator. Its chord is 1.74 times the elevator chord, and its hinge moment is 1.6 times as large. When one surface needs a heavier servo than the others, try a surface of the same area with a smaller chord. Its hinge moment is lower. Check the control power of the new surface with the methods of Chapter 5.

At the cruise speed of 24 m/s the three hinge moments are 10.5, 12.6, and 20.8 N·cm, about half of the values in the table. The servo is sized at the maximum level speed.

## The linkage

The servo does not sit on the hinge line. A {term}`pushrod` connects an arm on the servo to a {term}`control horn` on the surface ({numref}`fig-sv-linkage`). The two radii set how much torque the servo needs.

:::{figure} figures/p72-linkage.svg
:label: fig-sv-linkage
:alt: A servo on the left with a short servo arm standing on its output shaft, and on the right a control surface hinged to the rear of a wing or tail, with a longer control horn standing on the surface at the hinge line. A straight pushrod, square to both arms, joins the hole at the tip of the servo arm to the hole at the tip of the control horn, and two opposed arrows on it show the force F that it carries. A curved arrow at the shaft shows the servo torque, and a curved arrow at the hinge shows the hinge moment H. A dimension r s gives the radius of the servo arm, from the shaft to its hole, and a dimension r h gives the radius of the control horn, from the hinge line to its hole.
:width: 70%

Schematic. The pushrod carries the same force at both ends. The control horn has a larger radius than the servo arm, so the servo needs less torque than the hinge moment and turns through a larger angle than the surface.
:::

The pushrod carries one force $F$. At neutral, with the pushrod square to both arms, it balances the hinge moment at the surface, $F\,r_h = H$, and it needs the torque $F\,r_s$ at the servo. So the servo torque is the hinge moment divided by the ratio of the two radii. Away from neutral both arms lean, and the servo needs $H \cos\theta / (G \cos\delta)$, where $\theta$ is the angle of the servo. The servo turns farther than the surface, so this is less than at neutral, and the relation at neutral is on the safe side.

:::{prf:definition} Linkage ratio
:label: def-linkage-ratio

The {term}`linkage ratio` is the radius of the control horn divided by the radius of the servo arm, $G = r_h/r_s$. At neutral the servo needs the hinge moment divided by $G$. For small angles $G$ is also the angle the servo turns divided by the angle the surface turns.
:::

A real linkage loses some torque to friction in the hinges and to bending of the pushrod. We count this with a linkage efficiency $\eta$. We also multiply by a design factor $K$, a factor of safety on the hinge moment, because the hinge moment is an estimate and a servo held at its stall torque does not move:

:::{math}
:label: eq-sv-torque
T_\text{req} = \frac{H\,K}{G\,\eta}
:::

The example uses $\eta$ = 0.90 and $K$ = 1.5, both invented for these notes.

The ratio has a limit, because a larger ratio uses more servo travel. The pushrod moves its two holes by the same distance, so $r_s \sin\theta = r_h \sin\delta$, or

:::{math}
:label: eq-sv-travel
\sin\theta = G\,\sin\delta
:::

The servos of the example turn 60° each way. Near the end of its travel the arm lies almost along the pushrod and moves it little, so the example keeps 5° in reserve and lets the servo turn at most 55°. An elevator that travels 25° then allows a ratio of at most $\sin 55° / \sin 25° = 1.94$. With the whole 60° it would be $\sin 60° / \sin 25° = 2.05$, and the small-angle rule, $60/25 = 2.4$, would allow a linkage that runs out of travel. State the two radii in your report, next to the rated torque.

## The torque a servo has

Now we need the other side of the comparison. A datasheet gives the {term}`stall torque` of a servo, the torque at which it stops turning, at two supply voltages. {numref}`tbl-sv-servos` lists the two servos of the example. Both datasheets are invented.

:::{table} The two servos of the example, with invented data in the form of a datasheet.
:label: tbl-sv-servos

| Quantity | Small servo | Large servo |
| --- | ---: | ---: |
| Mass, g | 14 | 22 |
| Stall torque at 4.8 V, kgf·cm | 2.6 | 5.0 |
| Stall torque at 6.0 V, kgf·cm | 3.1 | 6.0 |
| Stall current at 6.0 V, A | 0.7 | 0.9 |
| Time for 60° without load at 6.0 V, s | 0.12 | 0.14 |
| Travel each way, degrees | 60 | 60 |

:::

The stall current and the time hold at 6.0 V, and the example uses them as they are. At a lower voltage the stall current is a little lower, which is on the safe side for the supply, and the servo is a little slower, which is not.

First, the unit. Datasheets give torque in kgf·cm, the weight of one kilogram on an arm of one centimeter, and 1 kgf·cm is 9.81 N·cm.

Second, the voltage. The torque of a servo rises with its supply voltage, and the number printed on the package is the one at the higher voltage. The {term}`servo rail` of the example is at 5.0 V where the BEC of the speed controller makes it ([page 7.3](power-and-wiring.md)). The leads lose a little of this voltage on the way to each servo, and page 7.3 checks each servo again at the voltage that reaches it. Here we use the 5.0 V. Between the two voltages of the datasheet we read the torque on a straight line. For the small servo,

:::{math}
T = 2.6 + (3.1 - 2.6) \times \frac{5.0 - 4.8}{6.0 - 4.8} = 2.68\ \text{kgf}{\cdot}\text{cm}
:::

which is $2.68 \times 9.81 = 26.3$ N·cm. At 6.0 V the same servo has 30.4 N·cm, so the rail gives 13% less. The same line gives the large servo 5.17 kgf·cm at the rail, which is 50.7 N·cm, against 58.9 N·cm at 6.0 V ({numref}`fig-sv-voltage`).

:::{figure} figures/p72-servo-voltage.svg
:label: fig-sv-voltage
:alt: A graph of stall torque in newton centimeters against supply voltage from 4.5 to 6.3 volts. A dashed gray line with diamonds for the small servo joins its two datasheet points, 25.5 at 4.8 volts and 30.4 at 6.0 volts, and a dash-dot gray line with triangles for the large servo joins 49.1 and 58.9. A vertical dashed line marks the servo rail at 5.0 volts. There an open marker reads 26.3 for the small servo, 13 percent less than at 6.0 volts, and 50.7 for the large servo, 14 percent less.
:width: 85%

Computed for the invented survey aircraft: stall torque of the two servos against the supply voltage. The filled markers are the datasheet values and the open markers are the values at the 5.0 V of the servo rail, the ones the check uses. At the rail each servo has 13 to 14% less torque than at 6.0 V.
:::

## The servo check

We have the torque each servo needs and the torque it has. The check is their ratio at the maximum level speed, written as a torque margin:

:::{math}
:label: eq-sv-margin
\text{torque margin} = \frac{T_\text{avail}}{T_\text{req}} - 1
:::

The {term}`torque margin` is a {term}`margin of safety` as on [page 7.1](avionics-and-placement.md), with the design factor $K$ in the place of the factor of safety, and we write it in percent.

The elevator shows why the voltage matters. Its first linkage had a servo arm of 10 mm and a control horn of 15 mm, a ratio of 1.5, which turns the servo 39.3° for full up elevator. The small servo then needs

:::{math}
T_\text{req} = \frac{26.1 \times 1.5}{1.5 \times 0.90} = 29.0\ \text{N}{\cdot}\text{cm}
:::

Against the 30.4 N·cm at 6.0 V this passes, with a torque margin of 5%. Against the 26.3 N·cm that the servo has at the servo rail it fails, with a torque margin of −9%. A team that uses the 6.0 V torque accepts a linkage that fails at 5.0 V.

The example fixes it with the linkage. A control horn of 19 mm gives a ratio of 1.9, inside the limit of 1.94, and

:::{math}
T_\text{req} = \frac{26.1 \times 1.5}{1.9 \times 0.90} = 22.9\ \text{N}{\cdot}\text{cm}
:::

The torque margin is now $26.3/22.9 - 1 = 0.15$, or 15%. From [](#eq-sv-travel) the servo now turns 53.4° for full up elevator, inside the 55° the example allows. {numref}`tbl-sv-check` lists the check of all three surfaces.

:::{table} The servo check of the example at the maximum level speed of 34.1 m/s, with the torque available at the 5.0 V of the servo rail. The servo angle is at the largest surface angle, and the last column is the speed at which the torque margin is zero.
:label: tbl-sv-check

| Surface | Servo | Arm $r_s$, mm | Horn $r_h$, mm | Ratio $G$ | Torque required, N·cm | Torque available, N·cm | Torque margin | Servo angle, degrees | Speed at zero margin, m/s |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Aileron (one) | small | 10 | 16 | 1.6 | 21.1 | 26.3 | 25% | 33.2 | 38.3 |
| Elevator | small | 10 | 19 | 1.9 | 22.9 | 26.3 | 15% | 53.4 | 36.5 |
| Rudder | large | 10 | 19 | 1.9 | 36.7 | 50.7 | 38% | 53.4 | 40.0 |

:::

The hinge moment grows with the square of the speed, so every torque margin shrinks as the aircraft flies faster. {numref}`fig-sv-torque` plots the torque required against the airspeed. The last column of the table is the speed where each curve reaches the torque of its servo. For the three surfaces this is 1.12, 1.07, and 1.17 times the maximum level speed.

:::{figure} figures/p72-torque-speed.svg
:label: fig-sv-torque
:alt: A graph of the torque at the servo in newton centimeters against airspeed from 25 to 48 meters per second. Three curves rise roughly with the square of the speed: a dotted curve with triangles for the rudder, the highest, a dashed curve with squares for the elevator, and a solid curve with circles for the aileron. Two horizontal gray lines show the torque available at 5.0 volts: 26.3 for the small servo of the aileron and the elevator, and 50.7 for the large servo of the rudder. A vertical dashed line marks the maximum level speed of 34.1 meters per second, where filled markers read 36.7 for the rudder, 22.9 for the elevator, and 21.1 for the aileron. Open markers show where each curve reaches the line of its servo: the elevator at 36.5, the aileron at 38.3, and the rudder at 40.0 meters per second.
:width: 85%

Computed for the invented survey aircraft: torque required at the largest angle of each surface against the airspeed, with the design factor of 1.5 included. The filled markers are the check at the maximum level speed, and the open markers are the speeds where the torque margin is zero. Every torque margin is gone within 7 to 17% above the maximum level speed.
:::

An aircraft can fly faster than its maximum level speed in a dive, and Chapter 8 sets a dive speed for the structure. When you have it, compare it with the last column. Past its speed of zero margin a servo still holds its surface until the hinge moment has grown by the design factor, which takes about $\sqrt{1.5} = 1.22$ times that speed. For the elevator of the example that is about $1.22 \times 36.5 = 44.5$ m/s. Above it the servo stalls and the surface is pushed back toward neutral. A surface whose speed is below the dive speed needs a stronger servo, a larger linkage ratio, or a smaller angle at high speed.

The check takes each surface at its largest angle, and for the elevator that is an upper bound. Full up elevator at 34.1 m/s would pull the wing to its maximum lift coefficient of 1.4, a load factor of $712.2 \times 0.314 \times 1.4 / 35.26 = 8.9$, with the weight of 35.26 N and the wing area of 0.314 m². A pilot does not hold full elevator at that speed.

For the rudder the largest angle is not an upper bound. In straight flight the fin is at zero angle of attack, but a side gust of 5 m/s at 34.1 m/s turns the flow at the fin by 8.3°. With full rudder against that gust the coefficient rises to 0.531, and the rudder servo needs 45.3 N·cm. Its torque margin falls to 12%, still positive.

## Speed and travel

The ratio that lowers the torque also slows the surface and uses servo travel. We check both.

The datasheet gives the time for the servo to turn 60° without load. The small servo takes 0.12 s, which is $60/0.12 = 500$ degrees per second, and the large servo turns at $60/0.14 = 429$ degrees per second. The servo turns through its own angles, from [](#eq-sv-travel): for the elevator of the example, 53.4° for 25° up and 29.5° for 15° down. The elevator moves through its whole travel in

:::{math}
t = \frac{53.4 + 29.5}{500} = 0.17\ \text{s}
:::

The ailerons take 0.13 s and the rudder 0.25 s. These are times without load. Under load a servo turns slower, and at its stall torque it stops.

The travel is the column of servo angles of {numref}`tbl-sv-check`. The elevator servo and the rudder servo turn 53.4° of the 55° the example allows. If the travel needed is more than the servo has, the surface does not reach its limit, and the control power of Chapter 5 is not reached. Check the angle of each surface on the finished aircraft with an angle gauge, in both directions.

:::{admonition} Your RFP
:class: rfp

Assignment A7 uses the methods of this page.

- What is the maximum level speed of your aircraft, and which angle of each surface gives the larger hinge moment at that speed?
- Which of your surfaces has the largest hinge moment? Is it the one with the largest area or the one with the largest chord?
- Which servo arm and which control horn does each of your surfaces use? How much of the travel of the servo does the largest angle take?
- At which voltage is your servo rail, and what torque does each servo have at that voltage?
- What is the torque margin of each servo at the maximum level speed, and at which speed is it zero?
- Does your hinge moment include the camber of your airfoil? How does your method compare with section data or a test, if you have one?
:::

:::{important} Summary
- The hinge moment is $C_h\,q\,b_f\,c_f^{\,2}$. Thin airfoil theory gives the coefficient from the camber of the airfoil, the angle of the surface, and the angle of attack.
- The servo needs the hinge moment divided by the linkage ratio and the linkage efficiency, times a design factor. The ratio is limited by the travel of the servo, through $\sin\theta = G \sin\delta$ and a reserve of travel.
- The torque available is read at the voltage of the servo rail. The check gives a torque margin at the maximum level speed and the speed where it is zero.
:::

:::{exercise} For discussion
:label: ex-servos-linkages

1. A servo is rated 2.2 kgf·cm at 6.0 V and 1.8 kgf·cm at 4.8 V. Your servo rail is at 5.0 V. What torque do you have, in N·cm?
2. You move the pushrod to a hole twice as far from the servo shaft. What happens to the torque the servo needs for the same hinge moment? What happens to the travel of the surface?
3. The rudder of the example keeps its area and gets a chord fraction of 0.25 on a taller tail. Without computing, does its hinge moment go up or down, and which term of [](#eq-sv-hinge) sets it?
4. A team finds a torque margin of 40% at its cruise speed and stops there. Its maximum level speed is 1.5 times its cruise speed. What is the torque margin at the maximum level speed, if the angle of attack term is small?
:::

## References

- Abbott, I. H., & von Doenhoff, A. E. (1959). *Theory of Wing Sections*. Dover. Chapter 8.
- Glauert, H. (1927). *Theoretical relationships for an aerofoil with hinged flap* (Reports and Memoranda No. 1095). Aeronautical Research Committee.

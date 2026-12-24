---
title: "7.2 Servos and linkages"
short_title: 7.2 Servos and linkages
---

[Page 7.1](avionics-and-placement.md) established where each servo sits in the airframe. This page verifies that each servo provides sufficient torque. Aerodynamic pressure opposes any deflected control surface, generating a restoring hinge moment that the servo must overcome at maximum level airspeed. The sections below compute that aerodynamic moment, transfer it through the control linkage, and compare the required torque against the servo's available torque at actual supply voltage.

:::{note} Key takeaways
- Deflecting a control surface produces an aerodynamic hinge moment that scales with airspeed squared and control-surface chord squared.
- Thin airfoil theory predicts the hinge-moment coefficient from airfoil camber, surface deflection, and local angle of attack.
- Mechanical linkage ratio reduces required servo torque at the expense of greater servo rotation angle, making servo travel the binding limit on ratio.
- Servo torque varies directly with supply voltage; always evaluate torque margin at the servo-rail voltage and maximum level airspeed.
:::

## The hinge moment

When a control surface deflects into the airstream, the pressure distribution shifts so that the resultant aerodynamic force acts aft of the hinge line, tending to push the surface back toward neutral ({numref}`fig-sv-hinge`).

:::{prf:definition} Hinge moment
:label: def-hinge-moment

The {term}`hinge moment` $H$ is the aerodynamic moment acting on a control surface about its hinge axis. By convention, $H$ is positive when it tends to deflect the trailing edge in the positive deflection direction.
:::

:::{figure} figures/p72-hinge-geometry.svg
:label: fig-sv-hinge
:alt: A symmetric airfoil section with its nose to the left and an open arrow for the air arriving from the left at the speed V. The rear part of the section is a hatched control surface, turned trailing edge down by the angle delta about the hinge line at its front, and a dashed outline shows its neutral position. A thin curved arrow at the trailing edge shows the positive sense of delta and of H, trailing edge down. A force arrow on the surface, labeled air load on the surface, points up and aft, and a heavy curved arrow below the hinge shows its moment about the hinge line turning the surface back up toward neutral, so here H is negative. Two dimensions give the chord of the surface, c f, from the hinge line to the trailing edge, and the chord of the section, c.
:width: 100%

Schematic hinge-moment geometry. Aerodynamic loading on a downward-deflected control surface acts aft of the hinge line, producing a restoring (negative) hinge moment that the servo must hold.
:::

In analogy with lift and drag, hinge moment is expressed via a dimensionless coefficient referenced to control-surface area $S_f = b_f c_f$ (span times mean chord aft of the hinge line) and reference length $c_f$:

:::{math}
:label: eq-sv-hinge
H = C_h\, q\, S_f\, c_f = C_h\, q\, b_f\, c_f^{\,2}
:::

where $q = \tfrac{1}{2}\rho V^2$ is dynamic pressure and $C_h$ is the hinge-moment coefficient. Even before evaluating $C_h$, two strong scaling laws are clear: doubling airspeed increases hinge moment by a factor of 4 (through $q$), and doubling control-surface chord at constant span likewise increases hinge moment by a factor of 4.

## Hinge moment coefficients from thin airfoil theory

For small deflections and angles of attack, $C_h$ expands linearly into contributions from airfoil camber, surface deflection $\delta$, and local section angle of attack $\alpha$ (measured from the chord line):

:::{math}
:label: eq-sv-ch
C_h = C_{h_0} + C_{h_\delta}\,\delta + C_{h_\alpha}\,\alpha
:::

Both angles are expressed in radians, with positive deflection trailing-edge down (consistent with Chapter 5) and trailing-edge left for the rudder.

Classical thin airfoil theory provides analytical expressions for the derivatives $C_{h_\delta}$ and $C_{h_\alpha}$ of a plain, sealed-gap control surface as functions solely of the chord ratio $E = c_f/c$ (Glauert, 1927; Abbott & von Doenhoff, 1959). In this theory the chordwise position is $x = \tfrac{c}{2}(1 - \cos\theta)$, and the pressure difference across the section is a series with the coefficients $A_0, A_1, A_2, \ldots$ Taking the moment of the pressure behind the hinge, at $\cos\theta_h = 2E - 1$, gives

:::{math}
:label: eq-sv-integral
C_h = -\frac{1}{E^2}\int_{\theta_h}^{\pi} \left(\cos\theta_h - \cos\theta\right)\left[A_0\,(1 + \cos\theta) + \sin\theta\sum_{k=1}^{\infty} A_k \sin k\theta\right] d\theta
:::

For one radian of angle of attack, $A_0 = 1$ and the other coefficients are zero. For one radian of deflection,

$$
A_0 = \frac{\pi - \theta_h}{\pi} \qquad\qquad A_k = \frac{2\sin k\theta_h}{k\,\pi}
$$

The integral is evaluated numerically, and you do not need to repeat it. {numref}`fig-sv-coefficients` plots both derivatives, and {numref}`tbl-sv-coefficients` tabulates them at standard chord ratios.

:::{figure} figures/p72-hinge-coefficients.svg
:label: fig-sv-coefficients
:alt: A graph of two hinge moment coefficients per radian, with the sign changed, against the chord of the surface over the chord of the section from 0.10 to 0.50. The solid curve for the angle of the surface rises slowly from 0.88 to 1.07. The dashed curve for the angle of attack rises from 0.34 to 0.86. On both curves a circle marks the aileron at 0.25, a square the elevator at 0.30, and a triangle the rudder at 0.35.
:width: 85%

Thin-airfoil hinge-moment derivatives (plotted with sign reversed; Glauert, 1927) with the three control surfaces of the example aircraft indicated. Because $C_{h_\delta}$ varies weakly with $c_f/c$, hinge-moment magnitude is governed primarily by $c_f^{\,2}$ in [](#eq-sv-hinge).
:::

:::{table} Thin-airfoil hinge-moment derivatives (per radian) for a plain control surface, referenced to control-surface area and chord.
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

Both derivatives are negative: deflecting a trailing edge downward produces an upward restoring load, and pitching a wing to positive angle of attack likewise tends to float a neutral control surface upward.

The zero-lift term $C_{h_0}$ represents the hinge moment at $\alpha = 0$ and $\delta = 0$. It vanishes for symmetric tail airfoils, whereas a cambered wing section generates positive lift at zero angle of attack, putting an upward trailing-edge load on the aileron and making $C_{h_0}$ negative. Thin airfoil theory evaluates $C_{h_0}$ from the camber line (Glauert, 1927). The example wing uses the SD7062 airfoil with $C_{l_0}$ = 0.43 ([page 5.1](../chapter-5/wing-design.md)). Approximating it with a NACA four-digit mean line peaking at 40% chord and matching $C_{l_0}$ in thin airfoil theory requires 3.8% camber, yielding $C_{h_0}$ = −0.120 for the 25%-chord aileron.

Document three modeling limitations of thin airfoil theory in your design report:

- **Inviscid assumption.** Boundary-layer thickening near the trailing edge alters pressure recovery over the control surface. Whenever wind-tunnel section data or test measurements exist for your airfoil, compare them against theory and report the difference.
- **Two-dimensional formulation.** Three-dimensional tip relief reduces actual loads near wingtips and tail tips.
- **Camber-line approximation.** In this example, $C_{h_0}$ uses an equivalent NACA mean line matched to $C_{l_0}$ rather than the exact airfoil camber line; use published section data or a panel code for your own wing airfoil.

Finally, {numref}`tbl-sv-coefficients` applies strictly to plain flaps hinged at their leading edge. Aerodynamically balanced surfaces (with setback hinges or nose overhang) experience smaller hinge moments and cannot be sized from this table.

## The three surfaces of the example

This section evaluates [](#eq-sv-hinge) for the three control surfaces of the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) sized in Chapter 5, checking each at its maximum deflection and at maximum level airspeed (the highest steady speed achievable at full throttle). Because level speed peaks on a fully charged battery pack, the check uses the full-pack value of 34.1 m/s computed on [page 6.3](../chapter-6/matching.md).

Starting with the elevator: it spans the full 0.526 m horizontal tail, with chord fraction 0.30 ($c_f = 0.0393$ m) and deflection limits of 25° up and 15° down.

**Step 1: Dynamic pressure.** At sea-level density (1.225 kg/m³),

:::{math}
q = \tfrac{1}{2} \times 1.225 \times 34.1^2 = 712.2\ \text{Pa}
:::

**Step 2: Governing angles.** Maximum deflection is 25° trailing-edge up ($\delta$ = −25° = −0.4363 rad). From the [page 5.4](../chapter-5/trim.md) trim solution with the camera installed, the horizontal tail operates at an angle of attack of −2.71° (−0.0473 rad) in level flight at 34.1 m/s, reflecting the tail download required for pitch trim.

**Step 3: Hinge-moment coefficient.** Because the tail airfoil is symmetric ($C_{h_0}$ = 0), applying the $c_f/c = 0.30$ derivatives yields

:::{math}
C_h = (-0.965)(-0.4363) + (-0.627)(-0.0473) = 0.4507
:::

Elevator deflection dominates the coefficient; the positive sign confirms that airflow pushes the trailing edge downward back toward neutral.

**Step 4: Hinge moment.**

:::{math}
H = 0.4507 \times 712.2 \times 0.526 \times 0.0393^2 = 0.261\ \text{N}{\cdot}\text{m}
:::

Converting to the N·cm convention used in servo sizing gives 26.1 N·cm.

{numref}`tbl-sv-hinge` summarizes the same procedure for all three surfaces. In straight flight, the vertical tail operates at zero angle of attack. The aileron row evaluates a single surface (each aileron has its own dedicated servo), using the trimmed wing angle of attack at 34.1 m/s from page 5.4: −1.65° (−0.0288 rad), negative because the cambered wing produces lift even at zero angle of attack.

Although the aileron travels ±20°, airfoil camber breaks symmetry: both $C_{h_0}$ and downward deflection push the trailing edge upward, so they reinforce at $\delta = +20^\circ$ (0.3491 rad):

:::{math}
C_h = -0.120 + (-0.944)(0.3491) + (-0.565)(-0.0288) = -0.4333
:::

Camber accounts for 28% of this total. Neglecting $C_{h_0}$ would flip the governing limit to trailing-edge up and underpredict hinge moment at 16.2 N·cm; camber thus adds 25% to the governing aileron load.

:::{table} Control-surface hinge moments for the example aircraft at maximum level speed (34.1 m/s). Deflection $\delta$ is the travel limit producing the largest moment magnitude $H$.
:label: tbl-sv-hinge

| Surface | $c_f/c$ | Span $b_f$, m | Chord $c_f$, mm | $C_{h_0}$ | $C_{h_\delta}$ | $C_{h_\alpha}$ | $\delta$, degrees | $\alpha$, degrees | $C_h$ | $H$, N·cm |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Aileron (one) | 0.25 | 0.286 | 48.0 | −0.120 | −0.944 | −0.565 | 20 | −1.65 | −0.4333 | 20.3 |
| Elevator | 0.30 | 0.526 | 39.3 | 0 | −0.965 | −0.627 | −25 | −2.71 | 0.4507 | 26.1 |
| Rudder | 0.35 | 0.293 | 68.2 | 0 | −0.988 | −0.687 | ±25 | 0 | 0.4311 | 41.8 |

:::

The rudder generates the largest hinge moment by a wide margin. Even though its 0.0200 m² area nearly matches the elevator's 0.0207 m², its chord is 1.74 times larger, making its hinge moment 1.6 times greater. Whenever a single control surface forces an oversized servo, consider redesigning the surface for equal area with a higher aspect ratio (smaller chord), then re-verify control authority using Chapter 5 methods.

### Narrow or wide

For a given area, $H = C_h\,q\,S_f\,c_f$ is proportional to the chord. A surface with twice the span and half the chord of another has the same area and about half the hinge moment, because $C_h$ changes little.

In a design, the control power has to stay the same, and that is a different comparison. A narrow surface turns the flow less, so it needs more area. {numref}`tbl-sv-narrow` compares three ailerons with the same roll control power. They end at the same station near the tip, and their inboard ends move.

:::{table} Three ailerons with the roll control power of the example, at 34.1 m/s and full travel. The effectiveness $\tau$ is the one of Chapter 5.
:label: tbl-sv-narrow

| $c_f/c$ | $\tau$ | Span of one aileron (m) | Mean chord $c_f$ (mm) | $H$ (N·cm) |
| ---: | ---: | ---: | ---: | ---: |
| 0.15 | 0.41 | 0.39 | 30 | 9.9 |
| 0.25, present design | 0.52 | 0.29 | 48 | 20.3 |
| 0.35 | 0.60 | 0.24 | 66 | 34.4 |

:::

The narrow aileron needs 0.49 of the torque of the present one, and the wide one 1.7 times as much. The narrow one also leaves more of the wing section in front of the hinge for a rear spar. Its disadvantage is its length: it takes trailing edge away from the flaps, needs more hinges, and twists more between its horn and its far end. Make this comparison before you buy a stronger servo.

For comparison, hinge moments at the 24 m/s cruise speed drop roughly in half to 10.5, 12.6, and 20.8 N·cm. Always size servos at maximum level speed rather than cruise.

## The linkage

Rather than driving the hinge directly, each servo connects to a {term}`control horn` on the surface through a {term}`pushrod` ({numref}`fig-sv-linkage`). The ratio of control-horn radius to servo-arm radius governs mechanical advantage.

:::{figure} figures/p72-linkage.svg
:label: fig-sv-linkage
:alt: A servo on the left with a short servo arm standing on its output shaft, and on the right a control surface hinged to the rear of a wing or tail, with a longer control horn standing on the surface at the hinge line. A straight pushrod, square to both arms, joins the hole at the tip of the servo arm to the hole at the tip of the control horn, and two opposed arrows on it show the force F that it carries. A curved arrow at the shaft shows the servo torque, and a curved arrow at the hinge shows the hinge moment H. A dimension r s gives the radius of the servo arm, from the shaft to its hole, and a dimension r h gives the radius of the control horn, from the hinge line to its hole.
:width: 70%

Schematic control linkage. Because the pushrod transmits a single axial force $F$ between both arms, a longer control horn reduces required servo torque while increasing required servo rotation angle.
:::

At neutral deflection, with the pushrod perpendicular to both arms, force equilibrium requires $F\,r_h = H$ at the control surface and torque $F\,r_s$ at the servo shaft, dividing required servo torque by $r_h/r_s$. Away from neutral, both arms rotate and required servo torque becomes $H \cos\theta / (G \cos\delta)$, where $\theta$ is the servo angle. Because $\theta > \delta$ whenever $G > 1$, the off-neutral factor $\cos\theta/\cos\delta$ is less than unity, making the neutral-position relation conservative.

:::{prf:definition} Linkage ratio
:label: def-linkage-ratio

The {term}`linkage ratio` $G = r_h/r_s$ is the control-horn radius divided by the servo-arm radius. At neutral, required servo torque equals $H/G$, and for small angles, $G$ approximates the ratio of servo travel to surface deflection.
:::

Accounting for hinge friction and pushrod compliance through a linkage efficiency $\eta$, and multiplying by a design factor $K$ to keep the servo operating well below stall and cover aerodynamic uncertainty, gives required servo torque:

:::{math}
:label: eq-sv-torque
T_\text{req} = \frac{H\,K}{G\,\eta}
:::

The example adopts representative values of $\eta$ = 0.90 and $K$ = 1.5.

Mechanical advantage cannot be increased indefinitely because higher $G$ consumes more servo travel. Equating linear pushrod displacement at both ends gives $r_s \sin\theta = r_h \sin\delta$, or

:::{math}
:label: eq-sv-travel
\sin\theta = G\,\sin\delta
:::

The example servos rotate up to 60° in each direction. Because kinematic efficiency degrades as the arm aligns with the pushrod near extreme travel, the example reserves 5° and caps servo rotation at 55°. For a 25° up-elevator limit, the maximum allowable linkage ratio is $\sin 55° / \sin 25° = 1.94$ (compared with $\sin 60° / \sin 25° = 2.05$ using full travel, while the naive small-angle estimate $60/25 = 2.4$ would run out of travel before reaching 25°). Always report both $r_s$ and $r_h$ alongside rated servo torque.

## The torque a servo has

Servo datasheets specify {term}`stall torque` (the torque at which the output shaft stops rotating) at two standard supply voltages. {numref}`tbl-sv-servos` provides representative specifications for the two servo classes used in the example.

:::{table} Representative datasheet specifications for the two servos used in the example aircraft.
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

Stall current and transit time are quoted at 6.0 V and retained directly here. At lower supply voltage, actual stall current drops slightly (conservative for power-supply sizing), whereas transit speed slows slightly (non-conservative).

Two common pitfalls arise when reading servo datasheets:

- **Units.** Hobby servo datasheets quote torque in kgf·cm (one kilogram-force at a 1 cm moment arm), where $1\ \text{kgf}{\cdot}\text{cm} = 9.81\ \text{N}{\cdot}\text{cm}$.
- **Supply voltage.** Available torque scales with supply voltage, and packaging typically advertises the 6.0 V rating. In the example, the speed controller's BEC regulates the {term}`servo rail` to 5.0 V ([page 7.3](power-and-wiring.md), which also accounts for voltage drop in the wires). Interpolating linearly between the 4.8 V and 6.0 V ratings for the small servo gives

:::{math}
T = 2.6 + (3.1 - 2.6) \times \frac{5.0 - 4.8}{6.0 - 4.8} = 2.68\ \text{kgf}{\cdot}\text{cm}
:::

or $2.68 \times 9.81 = 26.3$ N·cm, which is 13% below the 30.4 N·cm rating at 6.0 V. The same interpolation yields 5.17 kgf·cm (50.7 N·cm) for the large servo at 5.0 V, versus 58.9 N·cm at 6.0 V ({numref}`fig-sv-voltage`).

:::{figure} figures/p72-servo-voltage.svg
:label: fig-sv-voltage
:alt: A graph of stall torque in newton centimeters against supply voltage from 4.5 to 6.3 volts. A dashed gray line with diamonds for the small servo joins its two datasheet points, 25.5 at 4.8 volts and 30.4 at 6.0 volts, and a dash-dot gray line with triangles for the large servo joins 49.1 and 58.9. A vertical dashed line marks the servo rail at 5.0 volts. There an open marker reads 26.3 for the small servo, 13 percent less than at 6.0 volts, and 50.7 for the large servo, 14 percent less.
:width: 85%

Linearly interpolated stall torque versus supply voltage for both example servos. At the 5.0 V servo rail (open markers), available torque is 13 to 14% below the 6.0 V rating.
:::

## The servo check

Comparing available torque against required torque at maximum level speed defines the {term}`torque margin`:

:::{math}
:label: eq-sv-margin
\text{torque margin} = \frac{T_\text{avail}}{T_\text{req}} - 1
:::

Expressing this as a percentage gives the direct counterpart to structural {term}`margin of safety` from [page 7.1](avionics-and-placement.md), with design factor $K$ replacing $FS$.

The elevator illustrates why checking at actual rail voltage matters. An initial linkage with $r_s = 10$ mm and $r_h = 15$ mm ($G = 1.5$, requiring 39.3° of servo rotation at full up elevator) demands

:::{math}
T_\text{req} = \frac{26.1 \times 1.5}{1.5 \times 0.90} = 29.0\ \text{N}{\cdot}\text{cm}
:::

Against the 6.0 V rating (30.4 N·cm), this appears to pass with a 5% margin. Against the actual 5.0 V capability (26.3 N·cm), however, it fails at −9%. Relying on the headline 6.0 V specification would pass an undersized linkage.

Increasing the control horn to 19 mm raises the linkage ratio to 1.9 (within the 1.94 travel limit) and lowers required torque to

:::{math}
T_\text{req} = \frac{26.1 \times 1.5}{1.9 \times 0.90} = 22.9\ \text{N}{\cdot}\text{cm}
:::

yielding a positive torque margin of $26.3/22.9 - 1 = 0.15$ (15%) while requiring 53.4° of servo travel via [](#eq-sv-travel), still inside the 55° allowance. {numref}`tbl-sv-check` presents the final sizing check for all three surfaces.

:::{table} Servo sizing check for the example aircraft at maximum level speed (34.1 m/s) and 5.0 V rail voltage. Servo angle corresponds to maximum deflection; the final column lists the airspeed at which torque margin reaches zero.
:label: tbl-sv-check

| Surface | Servo | Arm $r_s$, mm | Horn $r_h$, mm | Ratio $G$ | Torque required, N·cm | Torque available, N·cm | Torque margin | Servo angle, degrees | Speed at zero margin, m/s |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Aileron (one) | small | 10 | 16 | 1.6 | 21.1 | 26.3 | 25% | 33.2 | 38.3 |
| Elevator | small | 10 | 19 | 1.9 | 22.9 | 26.3 | 15% | 53.4 | 36.5 |
| Rudder | large | 10 | 19 | 1.9 | 36.7 | 50.7 | 38% | 53.4 | 40.0 |

:::

Because hinge moments grow with airspeed squared, torque margins erode rapidly above maximum level speed ({numref}`fig-sv-torque`). Zero margin is reached at 1.12, 1.07, and 1.17 times maximum level speed for the aileron, elevator, and rudder respectively.

:::{figure} figures/p72-torque-speed.svg
:label: fig-sv-torque
:alt: A graph of the torque at the servo in newton centimeters against airspeed from 25 to 48 meters per second. Three curves rise roughly with the square of the speed: a dotted curve with triangles for the rudder, the highest, a dashed curve with squares for the elevator, and a solid curve with circles for the aileron. Two horizontal gray lines show the torque available at 5.0 volts: 26.3 for the small servo of the aileron and the elevator, and 50.7 for the large servo of the rudder. A vertical dashed line marks the maximum level speed of 34.1 meters per second, where filled markers read 36.7 for the rudder, 22.9 for the elevator, and 21.1 for the aileron. Open markers show where each curve reaches the line of its servo: the elevator at 36.5, the aileron at 38.3, and the rudder at 40.0 meters per second.
:width: 85%

Required servo torque (including design factor 1.5) versus airspeed at maximum surface deflection. Filled markers show the 34.1 m/s design check; open markers indicate zero-margin speeds, occurring just 7 to 17% above maximum level speed.
:::

Because an aircraft can exceed maximum level speed in a dive, compare the final column of {numref}`tbl-sv-check` against the structural dive speed established in [Chapter 8](../chapter-8/loads-and-vn-diagram.md). Beyond its zero-margin speed, a servo still resists blowback until the hinge moment grows by the remaining design factor $K = 1.5$, occurring at roughly $\sqrt{1.5} = 1.22$ times the zero-margin speed (about $1.22 \times 36.5 = 44.5$ m/s for the elevator). Above that stall speed, airloads force the surface back toward neutral. Any surface whose capability falls short of dive speed needs a stronger servo, a higher linkage ratio, or reduced high-speed travel limits (dual rates).

The physical conservatism differs between elevator and rudder checks. For the elevator, full 25° up deflection at 34.1 m/s is an upper bound: pulling the wing to $C_{L,\max} = 1.4$ at $q = 712.2$ Pa would generate a load factor of $712.2 \times 0.314 \times 1.4 / 35.26 = 8.9$ (given weight 35.26 N and wing area 0.314 m²), far beyond normal pilot inputs. For the rudder, by contrast, zero sideslip is not the worst case: a 5 m/s lateral gust at 34.1 m/s induces an 8.3° fin angle of attack, raising $C_h$ under opposing full rudder to 0.531 and increasing required rudder torque to 45.3 N·cm. Even under that gust, the large servo retains a positive 12% torque margin.

## Speed and travel

Increasing linkage ratio reduces torque demand but also slows control-surface actuation and consumes servo travel; verify both.

Datasheets specify unloaded transit time over 60°: 0.12 s ($60/0.12 = 500$ deg/s) for the small servo and 0.14 s ($60/0.14 = 429$ deg/s) for the large servo. Using the servo angles from [](#eq-sv-travel), the elevator servo rotates 53.4° for 25° up and 29.5° for 15° down, giving a full lock-to-lock unloaded transit time of

:::{math}
t = \frac{53.4 + 29.5}{500} = 0.17\ \text{s}
:::

Corresponding unloaded lock-to-lock times are 0.13 s for the ailerons and 0.25 s for the rudder. Bear in mind that actuation slows under aerodynamic load and drops to zero at stall torque.

Finally, verify total travel from {numref}`tbl-sv-check`: both elevator and rudder servos use 53.4° of their 55° allowance. If required servo rotation exceeds physical travel, the control surface cannot achieve its design deflection and fails to deliver the control power assumed in Chapter 5. Measure actual surface throws in both directions with a deflection gauge once linkages are installed.

:::{admonition} Your RFP
:class: rfp

Assignment A7 applies the methods on this page.

- What is your aircraft's maximum level airspeed, and which deflection limit produces the governing hinge moment for each surface?
- Which control surface experiences the largest hinge moment, and is that driven by surface area or chord?
- For that surface, what would a narrower one with the same control power do to the torque, the servo, and the structure in front of the hinge?
- What servo-arm and control-horn radii do you specify for each surface, and how much of each servo's available travel is used at full deflection?
- What is your servo-rail voltage, and what interpolated stall torque does each servo produce at that voltage?
- What is each servo's torque margin at maximum level airspeed, and at what airspeed does that margin drop to zero?
- Did you include airfoil camber ($C_{h_0}$) for your wing control surfaces, and how do your thin-airfoil predictions compare with any available section data or tests?
:::

:::{important} Summary
- Control-surface hinge moment is $H = C_h\,q\,b_f\,c_f^{\,2}$, with $C_h$ estimated via thin airfoil theory from camber, surface deflection, and local angle of attack.
- At the same control power, a narrow surface with a long span needs much less servo torque than a wide one.
- Required servo torque equals $H K / (G \eta)$, where linkage ratio $G = r_h / r_s$ is bounded by servo travel through $\sin\theta = G \sin\delta$ with a travel reserve.
- Always interpolate available servo torque at actual servo-rail voltage, check torque margins at maximum level airspeed, and record the speed where torque margin vanishes.
:::

:::{exercise} For discussion
:label: ex-servos-linkages

1. A servo is rated at 2.2 kgf·cm at 6.0 V and 1.8 kgf·cm at 4.8 V. What stall torque (in N·cm) is available on a 5.0 V servo rail?
2. Suppose you relocate a pushrod to a servo-arm hole twice as far from the output shaft. How do required servo torque and available surface deflection change for a fixed hinge moment?
3. Suppose the example rudder keeps the same area on a taller vertical tail with chord fraction 0.25 instead of 0.35. Without calculating, does its hinge moment increase or decrease, and which factor in [](#eq-sv-hinge) drives the change?
4. A team verifies a 40% torque margin at cruise speed and stops there. If maximum level airspeed is 1.5 times cruise speed and angle-of-attack effects are small, what is the actual torque margin at maximum level speed?
:::

## References

- Abbott, I. H., & von Doenhoff, A. E. (1959). *Theory of Wing Sections*. Dover. Chapter 8.
- Glauert, H. (1927). *Theoretical relationships for an aerofoil with hinged flap* (Reports and Memoranda No. 1095). Aeronautical Research Committee.

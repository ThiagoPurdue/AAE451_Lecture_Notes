---
title: "8.3 Landing gear placement and sizing"
short_title: 8.3 Landing gear
---

This page first establishes wheel placement geometrically relative to the {term}`center of gravity`, because discovering a placement error later forces a layout change. Next, it sizes the gear legs for landing loads. The [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) uses the {term}`tricycle gear <Tricycle landing gear>` shown on [page 5.2](../chapter-5/drag-buildup.md): a music-wire nose leg and two music-wire main legs fitted with 70 mm wheels. [Page 8.4](fuselage-and-margins.md) traces those landing loads into the fuselage structure.

:::{note} Key takeaways
- Establish wheel geometry relative to the center of gravity before sizing the legs for loads. Measure every placement angle in the ground frame at both loading extremes: tip-back is critical at the aft center of gravity, whereas nose-wheel load, takeoff rotation, and overturn are critical at the forward center of gravity.
- Tricycle gear geometry must satisfy a tip-back angle of at least 15° and at least 2° above the tail-down angle, a nose-wheel load within a stated range, an overturn angle of 63° or less, a rotation speed below liftoff speed, and adequate propeller clearance. Tip-back drives the main wheels aft, while nose-wheel load and rotation speed drive them forward.
- Landing load factor depends on touchdown sink rate and leg stiffness: stiffer legs deflect less and transmit higher impact loads.
:::

## What the landing gear must do

Landing gear must perform five primary functions, each corresponding to a design check on this page or the next.

1. **Stand** without tipping aft, forward, or sideways at any loading.
2. **Roll and steer** with sufficient weight on the steerable wheel.
3. **Rotate** for takeoff and land at a high pitch attitude without striking the tail or propeller.
4. **Absorb** touchdown impact energy like a spring between the ground and the airframe.
5. **Transfer** ground loads into primary structure through the gear attachments.

Three RFP requirements affect the gear directly: soft-field landing, the 25 m takeoff roll, and disassembly to fit inside the storage box.

## Tricycle or tail-dragger

A tricycle landing gear places the center of gravity ahead of the main wheels and uses a steerable nose wheel. A {term}`tail-dragger` places the center of gravity behind the main wheels and supports the tail with a small wheel or skid ({numref}`fig-lg-configurations`).

:::{figure} figures/p83-configurations.svg
:label: fig-lg-configurations
:alt: The example aircraft from the left side, drawn twice: level on its tricycle gear with the center of gravity ahead of the main wheels, and tail down on an assumed tail-dragger gear with the main wheels ahead of the center of gravity and a small tail wheel.
:width: 90%

Schematic comparison of landing gear layouts for the example aircraft: top, its tricycle gear; bottom, an assumed tail-dragger layout with the main wheels at $x$ = 0.232 m ahead of the center of gravity, resting on a tail wheel. The vertical fin is cropped for clarity.
:::

- **Tricycle.** Stable on the ground and steered by the nose wheel, landing at a flat attitude. On a soft field, however, the nose wheel can dig in.
- **Tail-dragger.** Lighter, with greater propeller clearance and better suitability for rough ground. Because the center of gravity sits aft of the main wheels, any yaw perturbation during ground roll tends to diverge unless actively corrected, risking a ground loop.

This section works through the tricycle layout in full for the example aircraft; the [tail-dragger criteria](#lg-taildragger) follow at the end of the placement section.

## The design variables

{numref}`tbl-lg-variables` lists the main geometric parameters you can adjust and which placement criteria each governs.

:::{table} Landing gear design variables and the placement criteria they affect.
:label: tbl-lg-variables

| Variable | Tricycle | Tail-dragger |
| --- | --- | --- |
| Main wheel station, $x_m$ | {term}`Tip-back angle`, nose-wheel load, {term}`rotation speed` | Tip-forward angle, tail-wheel load, ground loop |
| Second wheel station, $x_n$ or tail wheel | Nose-wheel load (via wheelbase), overturn | Tail-wheel load, three-point attitude |
| Track, $t$ | {term}`Overturn angle` | Overturn angle, ground loop |
| Leg height, $h$ | Center-of-gravity height, {term}`tail-down angle`, propeller clearance | Center-of-gravity height, three-point attitude, propeller clearance with tail raised |
| Tire radius, $r_t$ | Adds directly to leg height in all criteria above and governs soft-field sinkage | Same effect |
:::

For geometric placement, leg height and tire radius act together as a single vertical offset, so select the tires before laying out the gear.

For the example aircraft, coordinates are measured with $x$ aft from the nose and $z$ upward from the fuselage centerline. The fuselage radius is 0.060 m. The nose leg drops 130 mm below the fuselage, with its axle trailing the leg by a 20 mm rake. Each main leg attaches to the fuselage side at $z$ = −0.030 m and drops 160 mm to its axle. With 70 mm diameter wheels, all three axles lie at $z$ = −0.190 m and the ground plane sits at $z$ = −0.225 m. The nose wheel is positioned at $x_n$ = 0.050 m, the main wheels at $x_m$ = 0.400 m, and the track is 0.38 m, using 5 mm music-wire legs. Both the nose-leg rake and main-leg root height are representative values chosen for this example; any other assumed gear values are noted where introduced.

## The ground frame and the height of the center of gravity

Measure every placement angle in the ground frame. If the nose and main legs place the fuselage at unequal heights above the ground, the aircraft rests at a static pitch attitude $\theta_g$; rotate the geometry into a horizontal ground frame before measuring placement angles. In the example, all three axles lie at the same elevation, so $\theta_g$ = 0. Under static weight, the main legs deflect 2.9 mm, pitching the aircraft 0.46° nose-up; this small static deflection is neglected. Center-of-gravity height above the ground appears in most placement criteria:

:::{math}
:label: eq-lg-hcg
h_{cg} = z_{cg} - z_\text{ground}
:::

{numref}`tbl-lg-loadings` lists both loading configurations from [page 8.6](mass-properties.md); verify every placement criterion for both.

:::{table} Example aircraft loading configurations on the ground.
:label: tbl-lg-loadings

| Loading | Mass, kg | Weight, N | $x_{cg}$, m | $z_{cg}$, m | $h_{cg}$, m |
| --- | ---: | ---: | ---: | ---: | ---: |
| Camera on board | 3.591 | 35.23 | 0.30983 | 0.01096 | 0.23596 |
| Camera removed | 2.891 | 28.36 | 0.31778 | 0.01724 | 0.24224 |
:::

## Tip-back and tail-down

:::{prf:definition} Tip-back angle and tail-down angle
:label: def-lg-tipback

The **tip-back angle** $\alpha_{tb}$ is the angle at the main wheel contact between the vertical and the line to the center of gravity. The **tail-down angle** $\alpha_{td}$ is the angle the aircraft can rotate about the main wheel contact before the lowest aft point of the fuselage touches the ground.
:::

:::{math}
:label: eq-lg-tipback
\begin{gathered}
\alpha_{tb} = \arctan\frac{x_m - x_{cg}}{h_{cg}} \ge 15^\circ \\
\alpha_{tb} \ge \alpha_{td} + 2^\circ \\
\alpha_{td} = \arctan\frac{z_\text{tail}}{x_\text{tail} - x_m}
\end{gathered}
:::

where $x_\text{tail}$ and $z_\text{tail}$ locate the lowest aft fuselage point, with $z_\text{tail}$ measured above the ground. With insufficient tip-back margin, the aircraft can tip onto its tail when loaded aft or rolled over a bump; if tip-back falls below the tail-down angle, the center of gravity passes behind the main wheels before the tail contacts the ground, causing the aircraft to fall onto its tail (Raymer, 2018). When the liftoff pitch attitude $\alpha_\text{TO}$ is known, also enforce $\alpha_{tb} \ge \alpha_\text{TO} + 5^\circ$ so takeoff rotation cannot tip the aircraft back.

For the example aircraft with the camera removed, the main wheels sit aft of the center of gravity by

:::{math}
\begin{aligned}
x_m - x_{cg} &= 0.400 - 0.31778 \\
&= 0.08222 \text{ m}
\end{aligned}
:::

giving a tip-back angle of $\arctan(0.08222/0.24224)$ = 18.7°. With the camera installed, the moment arm increases to 0.09017 m and the tip-back angle to 20.9°. The tail-down angle is set where the rounded aft tailcone begins, at $x_\text{tail}$ = 0.990 m and 0.165 m above the ground (0.590 m behind the main wheels), giving $\arctan(0.165/0.590)$ = 15.62°. A tangent line from the main-wheel contact touches the rounded tailcone slightly farther aft at a slightly smaller angle, so using this corner point is conservative. The minimum required tip-back angle is the larger of 15° and 15.62° + 2° = 17.62°, which the camera-removed aircraft clears by about one degree ({numref}`fig-lg-tipback`).

:::{figure} figures/p83-tipback.svg
:label: fig-lg-tipback
:alt: The example aircraft from the left side on its tricycle gear, camera removed. From the main wheel contact, the line to the center of gravity makes the tip-back angle, 18.7°, with the vertical, and the line to the lowest aft point of the fuselage makes the tail-down angle, 15.62°, with the ground. The center of gravity is 0.242 m above the ground.
:width: 100%

Computed tip-back geometry at the most aft center of gravity (camera removed). The example aircraft clears the minimum tip-back angle by about one degree. Here $h_{cg}$ is the center-of-gravity height above the ground, and the vertical fin is cropped.
:::

The tail-down angle must also be larger than the attitude of the aircraft at liftoff, or the tail strikes the ground during rotation. At the liftoff lift coefficient of 0.972, the trim solution of [page 5.4](../chapter-5/trim.md) gives an angle of attack of 7.9° at the fuselage reference line. The runway is level and the aircraft has not started to climb, so the attitude is the same 7.9°, and 7.7° of clearance remain. A landing at the maximum lift coefficient needs 13.0° on the straight lift curve of page 5.4, which would leave 2.6°. The real curve bends over before the stall. The airfoil of the example reaches its maximum lift at 15.8° ([page 5.1](../chapter-5/wing-design.md)), and a wing needs a larger angle than its airfoil. The attitude at the stall is then at or above the tail-down angle of 15.62°, and a landing held to the full stall can put the tail on the ground first. For this aircraft the landing flare, not the takeoff, sets the clearance that the tail needs.

Longer gear legs penalize tip-back margin in two ways: they increase $h_{cg}$, which lowers $\alpha_{tb}$, and they elevate the tail, which raises $\alpha_{td}$ and pushes up the required $\alpha_{tb}$.

## The nose wheel load

Taking static moments about the main wheels gives the fraction of aircraft weight carried by the nose wheel:

:::{math}
:label: eq-lg-nose
\frac{F_n}{W} = \frac{x_m - x_{cg}}{x_m - x_n}
:::

Too little nose-wheel load compromises ground steering, whereas too much prevents takeoff rotation. For transport aircraft, the standard guideline is 8 to 15% (Raymer, 2018; Sadraey, 2013), though on a small aircraft with a short wheelbase this band is often unattainable. Enforcing a 15° tip-back angle alone places the main wheels aft of the aft center of gravity by

:::{math}
\begin{aligned}
h_{cg}\tan 15^\circ &= 0.24224 \times \tan 15^\circ \\
&= 0.0649 \text{ m}
\end{aligned}
:::

putting them at $x_m = 0.31778 + 0.0649 = 0.383$ m with a wheelbase $b = x_m - x_n$ of 0.333 m. The nose wheel already carries $0.0649/0.333 = 0.195$ (19.5%) of the weight even before the tail-down constraint moves the main wheels farther aft. For the example aircraft, the adopted allowable range is 8 to 30%, and the takeoff rotation check below verifies the upper bound. The nose wheel carries $0.09017/0.350$ = 0.258 (25.8%) of the weight with the camera installed and 23.5% with the camera removed. In your report, state the range you adopt and justify it.

## The overturn angle

During a sharp ground turn, a tricycle aircraft tends to roll sideways about the tip-over axis connecting the nose wheel and one main wheel.

:::{prf:definition} Overturn angle
:label: def-lg-overturn

The **overturn angle** $\phi$ is the angle, viewed along the tip-over axis through the nose wheel and one main wheel, between the ground and the line from that axis to the center of gravity.
:::

:::{math}
:label: eq-lg-overturn
\begin{gathered}
d = \frac{(t/2)(x_{cg} - x_n)}{\sqrt{b^2 + (t/2)^2}} \\
\phi = \arctan\frac{h_{cg}}{d} \le 63^\circ
\end{gathered}
:::

where $d$ is the horizontal plan-view distance from the center of gravity to the tip-over axis, and $b$ is the wheelbase ({numref}`fig-lg-overturn`). The standard upper limit is 63° (Raymer, 2018).

:::{figure} figures/p83-overturn.svg
:label: fig-lg-overturn
:alt: Two views. On the left, the wheel triangle from above, with the wheelbase of 0.350 m, the half track of 0.190 m, and the tip-over axis through the nose wheel and the right main wheel, at the distance d from the center of gravity. On the right, the view along the axis, where an arc marks the overturn angle, 62.2°, between the ground and the line to the center of gravity, 0.1278 m inboard of the axis.
:width: 95%

Computed overturn geometry for the example aircraft (camera removed). Viewed along the tip-over axis, the center of gravity sits high and only a short distance inboard. Widening the track or lowering the center of gravity reduces the overturn angle.
:::

For the example aircraft with the camera removed, the tip-over axis length is $\sqrt{0.350^2 + 0.190^2}$ = 0.3982 m and

:::{math}
\begin{aligned}
d &= \frac{0.190 \times 0.26778}{0.3982} \\
&= 0.1278 \text{ m} \qquad \\
\phi &= \arctan\frac{0.24224}{0.1278} \\
&= {62.2}^\circ
\end{aligned}
:::

With the camera installed, the forward shift brings the center of gravity closer to the tip-over axis, giving $d$ = 0.1240 m and $\phi$ = 62.3°, which is the governing case. Both loadings satisfy the 63° limit. At the camera-installed loading, the minimum passing track is 0.365 m, only 15 mm narrower than the current design, so any track reduction for storage-box fit requires rechecking overturn.

## Takeoff rotation

At rotation speed, full nose-up elevator must lift the nose wheel off the ground. [Page 5.3](../chapter-5/static-stability.md) screened takeoff rotation using a simplified allowance for ground moments; this section sums all pitching moments about the main-wheel contact ({numref}`fig-lg-rotation`).

:::{prf:definition} Rotation speed
:label: def-lg-rotation

The **rotation speed** $V_R$ is the lowest ground-roll speed at which full nose-up elevator produces a net nose-up pitching moment about the main-wheel contact, lifting the nose wheel off the ground. It must not exceed the liftoff speed $V_\text{TO}$.
:::

:::{math}
:label: eq-lg-rotation
\begin{aligned}
M_\text{up} = &-W(x_m - x_{cg}) + L_w(x_m - x_{ac}) + M_{ac} \\
&- L_t(x_t - x_m) - T h_T + (D + ma)\,h_{cg} \\[4pt]
V_R = &\min\{V : M_\text{up} \ge 0\} \le V_\text{TO}
\end{aligned}
:::

Nose-up moments are positive. Weight, the nose-down aerodynamic moment $M_{ac}$ of a cambered wing, and thrust acting at height $h_T$ above the ground all pitch the nose down. Wing lift at $x_{ac}$, tail download ($L_t$ negative), and the combined drag and inertia force $D + ma$ at the center of gravity pitch the nose up. At $V_R$, the nose-wheel reaction drops to zero, and rolling friction $\mu N$ acts along the ground plane, so neither produces a moment about the main-wheel contact.

:::{figure} figures/p83-rotation-fbd.svg
:label: fig-lg-rotation
:alt: The example aircraft from the left side on its gear with the forces at the rotation speed: thrust, weight, drag with inertia force, wing lift, the wing pitching moment as a curved arrow, the tail download, and the main wheel reaction and friction. Dimensions give the heights and arms of the moment equation.
:width: 90%

Computed free-body diagram at rotation speed (camera installed), with moments summed about the main-wheel contact. Because thrust and the combined drag and inertia force act at nearly the same height, their large moments nearly cancel. Force vectors share a common scale except for tail download and rolling friction, which are enlarged for visibility; the vertical fin is cropped.
:::

With the camera installed, the example aircraft rotates at 13.56 m/s, corresponding to a dynamic pressure of 112.56 Pa. At the ground-roll lift coefficient of 0.5 from [page 2.3](../chapter-2/design-point.md), the wing generates 17.67 N of lift. With a section pitching-moment coefficient of −0.08,

:::{math}
\begin{aligned}
M_{ac} &= q S \bar{c}\, C_{m_0} \\
&= 112.56 \times 0.314 \times 0.224 \times (-0.08) \\
&= -0.633 \text{ N}{\cdot}\text{m}
\end{aligned}
:::

The horizontal tail operates at a lift coefficient of −0.65 ([page 5.3](../chapter-5/static-stability.md)), producing a 5.056 N download over its 0.0691 m² area. Consistent with page 5.3, the tail force is evaluated at free-stream dynamic pressure without the in-flight tail efficiency factor used on [page 8.2](wing-and-tail.md), although full-throttle {term}`propeller wash` actually increases dynamic pressure over the tail on the ground. At full throttle, thrust is 17.76 N along a thrust line 0.225 m above the ground. The main wheels carry a vertical reaction of $N = W - L_w - L_t$ = 22.6 N, giving a rolling friction force of 1.81 N for $\mu$ = 0.08 ([page 2.3](../chapter-2/design-point.md)). Subtracting 1.75 N of aerodynamic drag and 1.81 N of rolling friction leaves the net accelerating force $ma = 17.76 - 1.75 - 1.81 = 14.20$ N, for a combined drag and inertia force of 15.95 N ({numref}`tbl-lg-rotation`).

:::{table} Pitching moments about the main-wheel contact at rotation speed for the example aircraft (camera installed, nose-up positive).
:label: tbl-lg-rotation

| Term | Force, N | Arm, m | Moment, N·m |
| --- | ---: | ---: | ---: |
| Weight, $W$ | 35.23 | 0.09017 | −3.177 |
| Wing lift, $L_w$ | 17.67 | 0.100 | 1.767 |
| Wing pitching moment, $M_{ac}$ | | | −0.633 |
| Tail force, $L_t$ | −5.056 | 0.450 | 2.275 |
| Thrust, $T$ | 17.76 | 0.225 | −3.997 |
| Drag and inertia, $D + ma$ | 15.95 | 0.23596 | 3.764 |
| Net | | | 0.000 |
:::

Thrust and drag-plus-inertia are the two largest terms, yet they nearly cancel to a net −0.23 N·m. Wing pitching moment equals 20% of the weight moment, so omitting $M_{ac}$ artificially lowers $V_R$. The example aircraft rotates below its 14.4 m/s liftoff speed.

## The window of main wheel stations

Moving the main wheels aft improves tip-back margin, but increases both nose-wheel load and rotation speed. {numref}`fig-lg-station` plots all three criteria as functions of main-wheel station, each evaluated at its governing loading.

:::{figure} figures/p83-station-trade.svg
:label: fig-lg-station
:alt: Three stacked graphs against the main wheel station, with a shaded band for the window that passes. The tip-back angle, camera removed, crosses its floor at the forward end of the window; with the camera on board, the nose wheel load crosses its upper bound at the aft end, and the rotation speed reaches the liftoff speed a little further aft.
:width: 85%

Computed feasible range of main-wheel stations. The minimum tip-back angle sets the forward limit, and the upper nose-wheel load limit sets the aft limit just before rotation speed reaches liftoff speed. Filled circles mark the chosen station and the intersection of each curve with its limit.
:::

The feasible range spans from 0.394 m (where camera-removed tip-back reaches its minimum) to 0.421 m (where camera-installed nose-wheel load reaches 30%), leaving a 27 mm window. Takeoff rotation alone would permit placement up to 0.422 m. Evaluate all three criteria simultaneously; optimizing them sequentially pushes the main wheels into a region that violates another constraint.

## Clearances

Physical clearances also constrain gear geometry and should be checked before finalizing wheel stations.

- **Propeller to ground.** The 279 mm propeller sits on a thrust line 225 mm above the ground, so its tip clears level ground by 85.3 mm against a representative 50 mm minimum requirement. On a soft field with grass up to 10 cm tall, however, the propeller tip will still sweep through the grass. Always verify tip clearance in a nose-down attitude with the nose leg compressed; here the nose axle deflects by 0.3 mm under landing load.
- **Nose wheel to propeller disk.** The nose wheel must sit aft of the propeller disk plane by a clearance $c_\text{prop}$ ([](#eq-lg-xn)).
- **Wing tip to ground.** For low-wing aircraft, check tip clearance when rolling on uneven ground.
- **Structure.** Each leg must attach to load-bearing structure and clear the {term}`spar`, payload, and battery.

:::{math}
:label: eq-lg-xn
\begin{aligned}
x_n &\ge x_\text{prop} + r_t + c_\text{prop} \\
&= −0.020 + 0.035 + 0.020 \\
&= 0.035 \text{ m}
\end{aligned}
:::

Both the propeller disk location (0.020 m ahead of the nose) and the 20 mm clearance are assumed values for this example. Placing the nose wheel at 0.050 m satisfies [](#eq-lg-xn).

(lg-taildragger)=
## The tail-dragger criteria

Tail-dragger placement follows the same geometric approach, but placing the main wheels ahead of the center of gravity changes the specific criteria ({numref}`tbl-lg-compare`; Raymer, 2018).

:::{table} Placement criteria for tricycle and tail-dragger landing gear.
:label: tbl-lg-compare

| Criterion | Tricycle | Tail-dragger |
| --- | --- | --- |
| Center of gravity relative to main wheels | Tip-back of at least 15° at aft center of gravity | Tip-forward of 16° to 25° across full center-of-gravity range |
| Attitude for rotation or landing | Tip-back at least 2° above tail-down | Three-point attitude at least 2° below stall angle |
| Steering-wheel load | Nose wheel 8 to 15% as a guideline; state adopted range | Tail wheel a few percent up to about 15% |
| Lateral stability | Overturn of 63° or less about nose-to-main axis | Overturn of 63° or less about main-to-tail axis |
| Takeoff | Rotation speed below liftoff speed | Tail lifts early; verify propeller clearance with tail raised |
| Clearances | Propeller, nose wheel to disk, structure | Propeller with tail raised, structure |
:::

Ground-loop tendency depends on main-wheel station and track ({numref}`tbl-lg-variables`), though it cannot be captured by a single geometric angle and is omitted from the table.

## The landing load factor

:::{prf:definition} Sink rate and landing load factor
:label: def-lg-landing

The {term}`sink rate` $V_\text{sink}$ is the vertical speed of the aircraft at touchdown. The {term}`landing load factor` $n_L$ is the peak vertical inertia load factor at the center of gravity during touchdown.
:::

Assuming the wing continues to support aircraft weight during touchdown, the gear absorbs only vertical kinetic energy. With $N_\text{legs}$ legs of vertical stiffness $k$ at the wheel, each deflecting by $\delta$,

:::{math}
:label: eq-lg-nl
\begin{gathered}
\tfrac{1}{2} m V_\text{sink}^2 = N_\text{legs}\,\tfrac{1}{2} k\,\delta^2 \\
n_L = 1 + \frac{N_\text{legs}\, k\,\delta}{m g} = 1 + \frac{V_\text{sink}}{g}\sqrt{\frac{N_\text{legs}\, k}{m}}
\end{gathered}
:::

This energy-balance model assumes undamped linear-spring legs, a rigid airframe, and purely vertical descent, while neglecting tire compliance and gear mass. Because a stiffer leg deflects less and increases $n_L$, any stiffness increase required to meet a deflection limit requires recomputing the landing load.

**Stiff or soft.** The two lines of [](#eq-lg-nl) show the trade. The load factor above 1 grows with $\sqrt{k}$, and the deflection $\delta = V_\text{sink}\sqrt{m/(N_\text{legs} k)}$ falls with $\sqrt{k}$. Their product does not contain the stiffness:

:::{math}
(n_L - 1)\,\delta = \frac{V_\text{sink}^2}{g} = \frac{0.6^2}{9.81} = 0.0367\ \text{m}
:::

A gear that adds only 3 g has to deflect $36.7/3 = 12$ mm, and one that adds 2 g has to deflect $36.7/2 = 18$ mm. The static deflection under the weight adds to this, and every millimeter of deflection reduces the clearance of the propeller and of the belly. A soft gear protects the wing mount, the battery tray, and the avionics, and needs longer legs. A stiff gear keeps the clearance and sends the load into the structure. The sink rate enters squared, so a gentler approach helps more than either.

Certification standards for crewed airplanes set the design descent velocity (sink rate) at $4.4\,(W/S)^{1/4}$ ft/s (with $W/S$ in lb/ft²), bounded between 7 and 10 ft/s (2.1 to 3.0 m/s), with a minimum inertia {term}`load factor` of 2.67 (Federal Aviation Administration [FAA], 2016, § 23.473). A small uncrewed aircraft on grass lands more gently; the example uses an assumed design sink rate of 0.6 m/s. Whenever possible, determine your team's design sink rate from flight-test logs.

### The stiffness of an inclined leg

Viewed from the rear, each main leg runs downward and outboard from its root on the fuselage side, 52.0 mm from the centerline, to the axle ({numref}`fig-lg-leg`). It spans $a_y$ = 138.0 mm laterally and drops $h$ = 160 mm vertically, for a total length of $\ell$ = 211.3 mm.

:::{figure} figures/p83-main-leg.svg
:label: fig-lg-leg
:alt: The fuselage from behind with two straight main legs running down and outboard to the wheels. Dimensions give the lateral arm a y and the drop h, and the left leg is labeled with its length l. An arrow gives the vertical load and a dot in a circle the drag load, toward the viewer, and dashed lines show the leg and its wheel under load.
:width: 80%

Computed rear view of a main landing-gear leg, modeled as a cantilever fixed at its root. The vertical load acts with moment arm $a_y$ and the aft drag load acts over the full length $\ell$; neither induces torsion in the wire. Dashed lines show the deflected leg and wheel at limit landing load, drawn to scale.
:::

A vertical force $F$ at the wheel produces a bending moment increasing linearly from zero at the wheel to $F a_y$ at the root. Applying the unit-load method yields the vertical wheel deflection and stiffness:

:::{math}
:label: eq-lg-k
\begin{gathered}
\delta_v = \frac{F a_y^2\, \ell}{3 E I} \\
k = \frac{3 E I}{\ell\, a_y^2}
\end{gathered}
:::

For the 5 mm music wire with $E$ = 200 GPa, flexural rigidity is $EI$ = 6.136 N·m² and vertical stiffness is $k$ = 4,572 N/m. The standard cantilever formula $k = 3EI/\ell^3$ assumes a force perpendicular to the leg axis and underestimates an inclined leg's stiffness by a factor of $(\ell/a_y)^2$ = 2.34. That approximation yields $k$ = 1,951 N/m and a landing load factor of 3.02, which is 26% too low. Always apply [](#eq-lg-k) to inclined legs.

With the camera installed ($m$ = 3.591 kg) and two main legs absorbing the touchdown:

:::{math}
\begin{aligned}
\sqrt{\frac{N_\text{legs}\, k}{m}} &= \sqrt{\frac{2 \times 4{,}572}{3.591}} \\
&= 50.46 \qquad \\
n_L &= 1 + \frac{0.6}{9.81} \times 50.46 \\
&= 4.086
\end{aligned}
:::

## Reactions at the landing load factor

Total ground reaction in this hard landing is $R = n_L W$ = 144.0 N. Without the camera, $n_L$ rises to 4.439, but the total reaction drops to 125.9 N, so the camera-installed configuration governs leg sizing. Certification rules specify two landing attitudes for tricycle gear (FAA, 2016, § 23.479).

- **Hard landing on three wheels.** All three wheels touch down simultaneously. Static moment balance splits $R$ according to [](#eq-lg-reactions), placing $F_\text{main}$ = 106.9 N on the two main wheels and $F_n$ = 37.1 N on the nose wheel. This case governs nose-leg sizing.
- **Hard landing with the nose wheel clear.** The entire reaction is carried by the main wheels, putting $F_v = n_L W/2$ = 71.98 N on each leg. This case governs main-leg sizing.

:::{math}
:label: eq-lg-reactions
\begin{gathered}
F_\text{main} = R\,\frac{x_{cg} - x_n}{b} \\
F_n = R\,\frac{x_m - x_{cg}}{b}
\end{gathered}
:::

Spin-up drag acts simultaneously with the vertical load while each tire accelerates to landing speed: at least 25% of the vertical reaction, or $F_d$ = 17.99 N at each main axle here. Certification standards also specify a one-wheel landing case, applying a single main-wheel reaction to evaluate asymmetric airframe torsion (FAA, 2016, § 23.483).

This calculation conservatively takes no credit for wing lift in computing the ground reaction. Part 23 permits assuming wing lift up to two-thirds of aircraft weight during touchdown (FAA, 2016, § 23.473), under which the same energy balance yields a ground reaction of 3.44 $W$ and an inertia load factor of 4.104. Conversely, if wing lift drops to zero completely, the gear must also absorb gravitational work over its deflection stroke, raising the ground reaction to 4.24 $W$, about 4% above $n_L W$.

## Sizing the main legs

At its root, each main leg experiences two orthogonal bending moments, one from the vertical load acting over arm $a_y$ and one from the spin-up drag acting over full length $\ell$, which combine vectorially:

:::{math}
:label: eq-lg-root
\begin{gathered}
M = \sqrt{(F_v a_y)^2 + (F_d\,\ell)^2} \\
\sigma = \frac{FS\, M}{Z}, \qquad Z = \frac{\pi d^3}{32}
\end{gathered}
:::

Compare stress at {term}`ultimate load` (using {term}`factor of safety` $FS$) against material yield strength, since permanent yielding renders the leg unserviceable. Vertical deflection at {term}`limit load`, $\delta = F_v/k$, must also remain within a chosen fraction of leg height; this example caps deflection at 25%, or 40 mm.

For the 5 mm leg, $F_v a_y$ = 9.9357 N·m and $F_d \ell$ = 3.8025 N·m, so the resultant root moment, ultimate bending stress, and {term}`margin of safety` (M.S.) are

:::{math}
\begin{aligned}
M &= \sqrt{9.9357^2 + 3.8025^2} \\
&= 10.638 \text{ N}{\cdot}\text{m} \qquad \\
\sigma &= \frac{1.5 \times 10.638}{12.27} \times 1{,}000 \\
&= 1{,}300 \text{ MPa} \qquad \\
\text{M.S.} &= \frac{1{,}500}{1{,}300} - 1 \\
&= 0.15
\end{aligned}
:::

using $Z$ = 12.27 mm³ and a music-wire yield strength of 1,500 MPa. Under limit load, the leg deflects $\delta = 71.98/4{,}572 = 0.0157$ m (15.74 mm, or 9.8% of its height). {numref}`tbl-lg-struts` compares three candidate wire diameters.

:::{table} Music-wire main-leg candidates at the 0.6 m/s design sink rate (camera installed). Margins of safety are evaluated at ultimate load; deflections are at limit load against a 40 mm maximum.
:label: tbl-lg-struts

| Wire diameter, mm | Stiffness $k$, N/m | Load factor $n_L$ | Stress at ultimate, MPa | Margin of safety | Deflection, mm | Mass of one leg, g |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 1,873 | 2.975 | 1,849 | −0.189 | 27.99 | 20.8 |
| 5 | 4,572 | 4.086 | 1,300 | 0.154 | 15.74 | 32.6 |
| 6 | 9,480 | 5.444 | 1,003 | 0.496 | 10.12 | 46.9 |
:::

Even though the 4 mm wire produces the lowest landing load factor, it still yields under ultimate load. The 5 mm wire is selected as the lightest candidate that passes both stress and deflection checks; its listed mass covers the full 211.3 mm leg length.

:::{figure} figures/p83-sink-rate.svg
:label: fig-lg-sink
:alt: Two stacked graphs against the sink rate, for main legs of 4, 5, and 6 millimeter wire. The landing load factor rises in straight lines, steepest for the stiffest wire. Each margin of safety falls and crosses zero, at 0.43, 0.72, and 0.96 m/s from the thinnest wire to the thickest.
:width: 85%

Computed landing load factor and main-leg margin of safety versus sink rate. Stiffer wire generates a higher load factor yet reaches zero margin at a higher sink rate, because section modulus grows faster than impact load. Filled markers indicate the selected leg at the design sink rate and the sink rate where each candidate reaches M.S. = 0.
:::

The 5 mm leg reaches zero margin at 0.72 m/s, only 20% above the design sink rate, compared with 0.96 m/s for the 6 mm wire and 0.43 m/s for the 4 mm wire. If your flight logs show harder touchdowns, size the main legs for the measured sink rate ([page 11.2](../chapter-11/from-log-to-value.md#the-landing) shows how to read it).

## The nose leg

The example aircraft uses a vertical 5 mm music-wire nose leg, 130 mm long, with a 20 mm aft axle rake. In the three-wheel hard landing, the nose wheel carries 37.09 N vertically plus 25% spin-up drag, or 9.27 N aft at the axle. The vertical load puts the wire in compression and induces a 0.742 N·m bending moment through the rake arm, while the drag load produces a 1.205 N·m bending moment over the full 130 mm leg length in the same plane and sense:

:::{math}
\begin{aligned}
\sigma &= 1.5 \left(\frac{37.09 \times 20 + 9.27 \times 130}{12.27} + \frac{37.09}{19.63}\right) \\
&= 240.8 \text{ MPa}
\end{aligned}
:::

using a wire cross-sectional area of 19.63 mm². The resulting margin of safety is 5.23, with spin-up drag contributing most of the bending stress. Modeled as a fixed-free Euler column clamped at the mounting block and free at the axle,

:::{math}
P_\text{cr} = \frac{\pi^2 E I}{4 L^2} = 896 \text{ N}
:::

which gives a buckling margin of 15.1 against an ultimate compressive load of 1.5 × 37.09 N. A nose-first impact on rough ground would impose much higher loads and is not analyzed here.

## Wheels and the attachment

- **Wheels and tires.** Size tires for both static wheel load and runway surface; soft fields call for larger, wider tires to prevent sinkage (Currey, 1988). Account for wheel mass as well: the example's three wheels weigh an estimated 18 g each including collars, representing 30% of the 181 g total gear mass.
- **Attachment.** Every leg must transfer its loads into a mounting plate or block fastened to primary structure; screwing a leg directly into foam or a thin printed shell provides no reliable {term}`load path`. [Page 8.4](fuselage-and-margins.md) analyzes the example's main-gear mounting plates and tabulates all landing-gear margins.

:::{admonition} Your RFP
:class: rfp

Assignment A7 asks for the position of the landing gear, and Assignment A8 for the strength of its legs.

- Which gear layout does your team select, and how does it handle soft-field landings?
- How tall is the grass on your soft field, and does your propeller tip clear it?
- What are your tip-back, tail-down, and overturn angles at each loading in the ground frame, and which loading governs each?
- What nose-wheel load range do you adopt, and does your aircraft rotate below the liftoff speed for the 25 m takeoff?
- What feasible window of main-wheel stations do your criteria leave, and where within it do you place the wheels?
- At which attitude does your aircraft lift off and land, and how much clearance does the tail keep?
- What design sink rate and landing load factor do you use, and at what sink rate does your main leg reach zero margin?
- How do the legs tie into primary structure, and can they be removed so the aircraft fits inside the storage box?
:::

:::{important} Summary
- Establish wheel geometry in the ground frame at both loading extremes, checking tip-back, tail-down, nose-wheel load, overturn, takeoff rotation, and clearances together.
- The landing load factor is $n_L = 1 + (V_\text{sink}/g)\sqrt{N_\text{legs} k/m}$, where an inclined leg has vertical stiffness $k = 3EI/(\ell a_y^2)$. The product of the load factor above 1 and the deflection is $V_\text{sink}^2/g$, whatever the stiffness is.
- Size each main leg for the vector sum of its root bending moments (ultimate stress against yield) and limit deflection under limit load, noting the sink rate at which margin reaches zero.
:::

:::{exercise} For discussion
:label: ex-landing-gear

1. Your team switches to wheels 20 mm larger in diameter for soft-field operations. Which placement check fails first?
2. In the example aircraft, the feasible main-wheel window is 27 mm wide. Name two design changes that would widen it, and identify which criterion each affects.
3. Suppose your aircraft's rotation speed exceeds its liftoff speed. List three changes that reduce rotation speed and note the trade-off of each.
4. On a soft field, the nose wheel digs in during landing rollout. What additional load does this put on the nose leg and its mount, and how would you estimate it?
5. Flight logs show touchdowns up to 1.0 m/s. Which checks on this page and on page 8.4 must be repeated, and what wire diameter would the main legs require?
:::

## References

- Currey, N. S. (1988). *Aircraft Landing Gear Design: Principles and Practices*. American Institute of Aeronautics and Astronautics.
- Federal Aviation Administration. (2016). *Airworthiness Standards: Normal, Utility, Acrobatic, and Commuter Category Airplanes*, 14 CFR Part 23, §§ 23.473, 23.479, and 23.483.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics.
- Sadraey, M. H. (2013). *Aircraft Design: A Systems Engineering Approach*. Wiley.

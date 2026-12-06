---
title: "8.3 Landing gear placement and sizing"
short_title: 8.3 Landing gear
---

We first place the wheels by geometry against the {term}`center of gravity`, because a placement error found later means moving the gear. Then we size the legs for the landing loads. The example aircraft has the {term}`tricycle gear <Tricycle landing gear>` drawn on [page 5.2](../chapter-5/drag-buildup.md): a nose leg and two main legs of music wire on 70 mm wheels. [Page 8.4](fuselage-and-margins.md) carries the landing loads into the fuselage.

:::{note} Key takeaways
- Place the gear by geometry against the center of gravity, then size it for loads. Measure every placement angle from the ground, at both loadings: tip-back is worst at the aft center of gravity, and the nose wheel load, rotation, and overturn at the forward one.
- A tricycle gear needs a tip-back angle of at least 15° and at least 2° above the tail-down angle, a nose wheel load inside a stated band, an overturn angle of 63° or less, a rotation speed below the liftoff speed, and propeller clearance. Tip-back pushes the main wheels aft; nose wheel load and rotation speed push them forward.
- The landing load factor comes from the sink rate and the stiffness of the legs. A stiffer leg deflects less and takes a larger load.
:::

## What the landing gear must do

The gear has five jobs, and each becomes a check on this page or the next.

1. **Stand** without tipping back, forward, or sideways, at every loading.
2. **Roll and steer** with enough weight on the steering wheel.
3. **Rotate** for takeoff, and land at a high angle without striking the tail or the propeller.
4. **Absorb** the touchdown as a spring between the ground and the airframe.
5. **Carry** these loads into the primary structure through its attachment.

Three items of the RFP act on the gear directly: the soft-field landing, the 25 m takeoff, and the storage box the disassembled aircraft must fit in.

## Tricycle or tail-dragger

A tricycle landing gear puts the center of gravity ahead of the main wheels and adds a steerable nose wheel. A {term}`tail-dragger` puts the center of gravity behind the main wheels and carries the tail on a small wheel or skid ({numref}`fig-lg-configurations`).

:::{figure} figures/p83-configurations.svg
:label: fig-lg-configurations
:alt: The example aircraft from the left side, drawn twice: level on its tricycle gear with the center of gravity ahead of the main wheels, and tail down on an invented tail-dragger gear with the main wheels ahead of the center of gravity and a small tail wheel.
:width: 90%

Schematic. The two layouts of the example: top, on its tricycle gear; bottom, on an invented tail-dragger gear, with the main wheels at $x$ = 0.232 m, ahead of the center of gravity, resting on its tail wheel. The fin is cut short.
:::

- **Tricycle.** Stable on the ground and steered by the nose wheel; it lands at a flat attitude. On a soft field the nose wheel can dig in.
- **Tail-dragger.** Lighter, with more room for the propeller, and suited to rough ground. A yaw on the ground grows unless the pilot corrects it; left alone, it swings the aircraft around (a ground loop).

We work the tricycle in full, the layout of the example; the [tail-dragger criteria](#lg-taildragger) follow the placement.

## The design variables

{numref}`tbl-lg-variables` lists what you can change and which criteria each change moves.

:::{table} The design variables of the gear and the criteria they move.
:label: tbl-lg-variables

| Variable | Tricycle | Tail-dragger |
| --- | --- | --- |
| Main wheel station, $x_m$ | {term}`Tip-back angle`, nose wheel load, {term}`rotation speed` | Tip-forward angle, tail wheel load, ground loop |
| Second wheel station, $x_n$ or the tail wheel | Nose wheel load (through the wheelbase), overturn | Tail wheel load, three-point attitude |
| Track, $t$ | {term}`Overturn angle` | Overturn angle, ground loop |
| Leg height, $h$ | Height of the center of gravity, {term}`tail-down angle`, propeller clearance | Height of the center of gravity, three-point attitude, propeller clearance with the tail up |
| Tire radius, $r_t$ | Adds to the leg height in every criterion above, and sets how far the tire sinks into a soft field | The same |
:::

For placement, the leg height and the tire radius act as one variable, so choose the tire before you place the gear.

The example's positions are measured from the nose, $x$ aft and $z$ up from the fuselage centerline. The fuselage radius is 0.060 m. The nose leg drops 130 mm below the fuselage, with its axle trailing the leg by a rake of 20 mm. Each main leg starts on the side of the fuselage at $z$ = −0.030 m and drops 160 mm to its axle. The wheels are 70 mm in diameter, so all three axles sit at $z$ = −0.190 m and the ground is at $z$ = −0.225 m. The nose wheel is at $x_n$ = 0.050 m, the main wheels at $x_m$ = 0.400 m, and the track is 0.38 m. The legs are 5 mm music wire. The rake and the root height are invented for the example, and the page marks each other invented gear value where it appears.

## The ground frame and the height of the center of gravity

Every placement angle is measured from the ground. If the legs give unequal heights, the aircraft stands at a ground attitude $\theta_g$; rotate the layout into a frame with the ground horizontal before you measure anything. In the example the three axles are at one height, so $\theta_g$ = 0. Standing, the main legs sag 2.9 mm under the weight, which tilts the aircraft 0.46° nose-up; the example neglects it. The height of the center of gravity above the ground enters most of the criteria:

:::{math}
:label: eq-lg-hcg
h_{cg} = z_{cg} - z_\text{ground}
:::

{numref}`tbl-lg-loadings` gives the two loadings of the example from [page 8.6](mass-properties.md). Check every criterion at both.

:::{table} The two loadings of the example aircraft standing on its gear.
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

where $x_\text{tail}$ and $z_\text{tail}$ locate the lowest aft point, $z_\text{tail}$ its height above the ground. With too little tip-back the aircraft sits on its tail when loaded aft or rolled over a bump; with tip-back below tail-down, the center of gravity passes over the main wheels before the tail touches, and the aircraft falls back onto its tail (Raymer, 2018). If you know the attitude at liftoff, $\alpha_\text{TO}$, also keep $\alpha_{tb} \ge \alpha_\text{TO} + 5^\circ$, so the rotation for takeoff cannot tip the aircraft back.

For the example, camera removed, the main wheels are behind the center of gravity by

:::{math}
\begin{aligned}
x_m - x_{cg} &= 0.400 - 0.31778 \\
&= 0.08222 \text{ m}
\end{aligned}
:::

and the tip-back angle is $\arctan(0.08222/0.24224)$ = 18.7°. With the camera on board the arm is 0.09017 m and the angle 20.9°. The tail-down angle is set where the rounded aft end of the fuselage begins, at $x_\text{tail}$ = 0.990 m and 0.165 m above the ground, 0.590 m behind the main wheels: $\arctan(0.165/0.590)$ = 15.62°. The line from the main wheel contact touches the rounded end a little further round, at a slightly smaller angle, so this point is conservative. The tip-back floor is the larger of 15° and 15.62° + 2° = 17.62°, and the aircraft without its camera clears it by about one degree ({numref}`fig-lg-tipback`).

:::{figure} figures/p83-tipback.svg
:label: fig-lg-tipback
:alt: The example aircraft from the left side on its tricycle gear, camera removed. From the main wheel contact, the line to the center of gravity makes the tip-back angle, 18.7°, with the vertical, and the line to the lowest aft point of the fuselage makes the tail-down angle, 15.62°, with the ground. The center of gravity is 0.242 m above the ground.
:width: 100%

The tip-back angle at the most aft center of gravity, camera removed, computed. The example clears the tip-back floor by about one degree. $h_{cg}$ is the height of the center of gravity above the ground, and the fin is cut short.
:::

Taller legs hurt this criterion twice. They raise $h_{cg}$, which lowers $\alpha_{tb}$, and they lift the tail, which raises $\alpha_{td}$ and the floor $\alpha_{tb}$ must clear.

## The nose wheel load

The lever rule about the main wheels gives the share of the weight on the nose wheel at rest:

:::{math}
:label: eq-lg-nose
\frac{F_n}{W} = \frac{x_m - x_{cg}}{x_m - x_n}
:::

Too little load and the aircraft cannot steer; too much and it cannot rotate. For transport aircraft the guideline is 8 to 15% (Raymer, 2018; Sadraey, 2013). On a small aircraft it can be out of reach. A tip-back of 15° alone puts the main wheels behind the aft center of gravity by

:::{math}
\begin{aligned}
h_{cg}\tan 15^\circ &= 0.24224 \times \tan 15^\circ \\
&= 0.0649 \text{ m}
\end{aligned}
:::

at $x_m = 0.31778 + 0.0649 = 0.383$ m, where the wheelbase $b = x_m - x_n$ is 0.333 m. The nose wheel then carries $0.0649/0.333 = 0.195$ of the weight, 19.5%, before the tail-down floor adds anything. The example adopts a band of 8 to 30%; the rotation check below confirms the upper bound. Its nose wheel carries $0.09017/0.350$ = 0.258 of the weight with the camera on board, 25.8%, and 23.5% with the camera removed. State the band you adopt and why.

## The overturn angle

A tricycle tips over sideways, in a fast turn on the ground, about the line through the nose wheel and one main wheel.

:::{prf:definition} Overturn angle
:label: def-lg-overturn

The **overturn angle** $\phi$ is the angle, seen along the tip-over axis through the nose wheel and one main wheel, between the ground and the line from the axis to the center of gravity.
:::

:::{math}
:label: eq-lg-overturn
\begin{gathered}
d = \frac{(t/2)(x_{cg} - x_n)}{\sqrt{b^2 + (t/2)^2}} \\
\phi = \arctan\frac{h_{cg}}{d} \le 63^\circ
\end{gathered}
:::

where $d$ is the distance in plan from the center of gravity to the axis, and $b$ is the wheelbase ({numref}`fig-lg-overturn`). The limit of 63° is the usual one (Raymer, 2018).

:::{figure} figures/p83-overturn.svg
:label: fig-lg-overturn
:alt: Two views. On the left, the wheel triangle from above, with the wheelbase of 0.350 m, the half track of 0.190 m, and the tip-over axis through the nose wheel and the right main wheel, at the distance d from the center of gravity. On the right, the view along the axis, where an arc marks the overturn angle, 62.2°, between the ground and the line to the center of gravity, 0.1278 m inboard of the axis.
:width: 95%

The overturn angle of the example, camera removed, computed. Seen along the tip-over axis, the center of gravity sits high and only a short distance inboard. A wider track or a lower center of gravity reduces the overturn angle.
:::

For the example with the camera removed, the axis is $\sqrt{0.350^2 + 0.190^2}$ = 0.3982 m long and

:::{math}
\begin{aligned}
d &= \frac{0.190 \times 0.26778}{0.3982} \\
&= 0.1278 \text{ m} \qquad \\
\phi &= \arctan\frac{0.24224}{0.1278} \\
&= {62.2}^\circ
\end{aligned}
:::

With the camera on board, the forward center of gravity is closer to the axis: $d$ = 0.1240 m and $\phi$ = 62.3°, the larger angle. Both pass. At that loading the narrowest track that passes is 0.365 m, only 15 mm less than the example's; a narrower track to fit the storage box needs this check again.

## Takeoff rotation

At the rotation speed the elevator must lift the nose wheel off the ground. [Page 5.3](../chapter-5/static-stability.md) screened this with one allowance for the ground moments. Here we sum every moment about the main wheel contact ({numref}`fig-lg-rotation`).

:::{prf:definition} Rotation speed
:label: def-lg-rotation

The **rotation speed** $V_R$ is the lowest speed on the ground roll at which full nose-up elevator gives a nose-up moment about the main wheel contact, so the nose wheel lifts off. It must not exceed the liftoff speed $V_\text{TO}$.
:::

:::{math}
:label: eq-lg-rotation
\begin{aligned}
M_\text{up} = &-W(x_m - x_{cg}) + L_w(x_m - x_{ac}) + M_{ac} \\
&- L_t(x_t - x_m) - T h_T + (D + ma)\,h_{cg} \\[4pt]
V_R = &\min\{V : M_\text{up} \ge 0\} \le V_\text{TO}
\end{aligned}
:::

Nose-up moments are positive. The weight, the nose-down $M_{ac}$ of a cambered airfoil, and the thrust on a line $h_T$ above the ground hold the nose down. The wing lift at $x_{ac}$, the tail download ($L_t$ negative), and the drag and inertia force $ma$ at the center of gravity lift it. The nose wheel reaction is zero at $V_R$ and the rolling friction $\mu N$ acts in the ground plane, so neither has an arm.

:::{figure} figures/p83-rotation-fbd.svg
:label: fig-lg-rotation
:alt: The example aircraft from the left side on its gear with the forces at the rotation speed: thrust, weight, drag with inertia force, wing lift, the wing pitching moment as a curved arrow, the tail download, and the main wheel reaction and friction. Dimensions give the heights and arms of the moment equation.
:width: 90%

The free body at the rotation speed, camera on board, with moments about the main wheel contact, computed. The thrust and the drag and inertia force lie at nearly one height, so their large moments nearly cancel. Forces are to one scale except the tail download and the friction, drawn longer, and the fin is cut short.
:::

With the camera on board, the example rotates at 13.56 m/s, where the dynamic pressure is 112.56 Pa. The wing at the ground-roll lift coefficient of 0.5 from [page 2.3](../chapter-2/design-point.md) lifts 17.67 N. With the section moment coefficient −0.08,

:::{math}
\begin{aligned}
M_{ac} &= q S \bar{c}\, C_{m_0} \\
&= 112.56 \times 0.314 \times 0.224 \times (-0.08) \\
&= -0.633 \text{ N}{\cdot}\text{m}
\end{aligned}
:::

The tail works at the lift coefficient −0.65 of [page 5.3](../chapter-5/static-stability.md), a download of 5.056 N on its 0.0691 m² area. Like page 5.3, we take the tail force at the free-stream dynamic pressure, without the tail efficiency that [page 8.2](wing-and-tail.md) applies in flight, though on the ground at full throttle the {term}`propeller wash` raises the dynamic pressure at the tail. Full throttle gives 17.76 N on a thrust line 0.225 m above the ground. The main wheels carry $N = W - L_w - L_t$ = 22.6 N, and the rolling friction, with $\mu$ = 0.08 from [page 2.3](../chapter-2/design-point.md), is 1.81 N. The thrust left after the drag of 1.75 N and the friction accelerates the aircraft, $ma = 17.76 - 1.75 - 1.81 = 14.20$ N, so the drag and inertia force is 15.95 N ({numref}`tbl-lg-rotation`).

:::{table} The moments about the main wheel contact at the rotation speed of the example, camera on board, nose-up positive.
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

The thrust and inertia terms are the largest and nearly cancel, −0.23 N·m together. The wing pitching moment is 20% of the weight term; leaving it out makes $V_R$ too low. The example rotates below its liftoff speed of 14.4 m/s.

## The window of main wheel stations

Moving the main wheels aft raises the tip-back angle, which helps, and the nose wheel load and the rotation speed, which hurt. {numref}`fig-lg-station` draws the three criteria against the main wheel station, each at the loading that governs it.

:::{figure} figures/p83-station-trade.svg
:label: fig-lg-station
:alt: Three stacked graphs against the main wheel station, with a shaded band for the window that passes. The tip-back angle, camera removed, crosses its floor at the forward end of the window; with the camera on board, the nose wheel load crosses its upper bound at the aft end, and the rotation speed reaches the liftoff speed a little further aft.
:width: 85%

The window of main wheel stations, computed. The tip-back floor opens it and the nose wheel load band closes it, before the rotation speed reaches the liftoff speed. Filled circles mark the installed station and where each curve meets its bound.
:::

The window runs from 0.394 m, where the tip-back angle without the camera meets its floor, to 0.421 m, where the nose wheel load with the camera on board reaches 30%: 27 mm wide. Rotation alone would allow 0.422 m. Search the three criteria together; placed one at a time, each pushes the main wheels to a station that fails another.

## Clearances

The clearances also bound the placement, so list them before you choose the main wheel station.

- **Propeller to ground.** The example's 279 mm propeller sits on a thrust line 225 mm above the ground, so its tip clears level ground by 85.3 mm against an invented requirement of 50 mm. On a soft field with grass up to 10 cm tall, the tip runs in the grass. Check it nose-down with the nose leg compressed; the example's nose axle drops 0.3 mm under the landing load.
- **Nose wheel to propeller disk.** The nose wheel must stay behind the disk plane by a clearance $c_\text{prop}$ ([](#eq-lg-xn)).
- **Wing tip to ground**, for a low wing rolling on uneven ground.
- **Structure.** Each leg attaches to load-carrying structure and clears the {term}`spar`, the payload, and the battery.

:::{math}
:label: eq-lg-xn
\begin{aligned}
x_n &\ge x_\text{prop} + r_t + c_\text{prop} \\
&= −0.020 + 0.035 + 0.020 \\
&= 0.035 \text{ m}
\end{aligned}
:::

The disk plane, 0.020 m ahead of the nose, and the 20 mm clearance are invented. The nose wheel at 0.050 m passes.

(lg-taildragger)=
## The tail-dragger criteria

A tail-dragger is placed with the same method, but its main wheels sit ahead of the center of gravity and the checks change ({numref}`tbl-lg-compare`; Raymer, 2018).

:::{table} The placement criteria of the two gear layouts.
:label: tbl-lg-compare

| Criterion | Tricycle | Tail-dragger |
| --- | --- | --- |
| Center of gravity against the main wheels | Tip-back of at least 15° at the aft center of gravity | Tip-forward of 16° to 25°, both ends of the range of centers of gravity |
| Attitude for rotation or landing | Tip-back above tail-down by 2° | Three-point attitude below the stall angle by 2° |
| Load on the steering wheel | Nose wheel 8 to 15% as a guideline; state the band you adopt | Tail wheel a few percent to about 15% |
| Sideways | Overturn of 63° or less about the nose-to-main axis | Overturn of 63° or less about the main-to-tail axis |
| Takeoff | Rotation speed below the liftoff speed | The tail lifts early; propeller clearance with the tail up |
| Clearances | Propeller, nose wheel to disk, structure | Propeller with the tail up, structure |
:::

The ground loop depends on the main wheel station and the track ({numref}`tbl-lg-variables`) but has no single angle to check, so it is not in the table.

## The landing load factor

:::{prf:definition} Sink rate and landing load factor
:label: def-lg-landing

The {term}`sink rate` $V_\text{sink}$ is the vertical speed of the aircraft at touchdown. The {term}`landing load factor` $n_L$ is the vertical inertia load factor at the center of gravity at the peak of the touchdown.
:::

If the wing still carries the weight during the touchdown, the gear absorbs only the kinetic energy of the vertical motion. With $N_\text{legs}$ legs of vertical stiffness $k$ at the wheel, each deflecting by $\delta$,

:::{math}
:label: eq-lg-nl
\begin{gathered}
\tfrac{1}{2} m V_\text{sink}^2 = N_\text{legs}\,\tfrac{1}{2} k\,\delta^2 \\
n_L = 1 + \frac{N_\text{legs}\, k\,\delta}{m g} = 1 + \frac{V_\text{sink}}{g}\sqrt{\frac{N_\text{legs}\, k}{m}}
\end{gathered}
:::

The model also takes the legs as linear springs without damping, the airframe as rigid, and the sink as purely vertical, and it neglects the tires and the mass of the legs and wheels. A stiffer leg deflects less and raises $n_L$; if a deflection limit forces a stiffer leg, compute the load again.

The certification rules for crewed airplanes set the descent velocity (the sink rate) at $4.4\,(W/S)^{1/4}$ ft/s, with $W/S$ in lb/ft², held between 7 and 10 ft/s (2.1 to 3.0 m/s), and no inertia {term}`load factor` below 2.67 (Federal Aviation Administration [FAA], 2016, § 23.473). A small uncrewed aircraft on grass lands more gently; the example designs for 0.6 m/s, an invented value. Measure yours from flight logs.

### The stiffness of an inclined leg

Seen from behind, each main leg runs from its root on the side of the fuselage, 52.0 mm from the centerline, down and outboard to the axle ({numref}`fig-lg-leg`). It reaches outboard by $a_y$ = 138.0 mm while it drops $h$ = 160 mm, and its length is $\ell$ = 211.3 mm.

:::{figure} figures/p83-main-leg.svg
:label: fig-lg-leg
:alt: The fuselage from behind with two straight main legs running down and outboard to the wheels. Dimensions give the lateral arm a y and the drop h, and the left leg is labeled with its length l. An arrow gives the vertical load and a dot in a circle the drag load, toward the viewer, and dashed lines show the leg and its wheel under load.
:width: 80%

A main leg seen from behind, computed. It is a cantilever from its root. The vertical load bends it with the arm $a_y$ and the drag load, aft, with the full length $\ell$; neither twists the wire. The dashed leg and wheel are under the limit landing load, to scale.
:::

A vertical force $F$ at the wheel bends the leg with a moment that grows from zero at the wheel to $F a_y$ at the root. The unit-load method gives the deflection at the wheel and the stiffness:

:::{math}
:label: eq-lg-k
\begin{gathered}
\delta_v = \frac{F a_y^2\, \ell}{3 E I} \\
k = \frac{3 E I}{\ell\, a_y^2}
\end{gathered}
:::

For the 5 mm wire, with $E$ = 200 GPa, $EI$ = 6.136 N·m², and $k$ = 4,572 N/m. The common cantilever form $k = 3EI/\ell^3$ treats the force as if it were across the leg and makes an inclined leg softer by $(\ell/a_y)^2$ = 2.34. It gives $k$ = 1,951 N/m and a landing load factor of 3.02, 26% low. Use [](#eq-lg-k) for any leg that is not horizontal.

With the camera on board, $m$ = 3.591 kg, and two main legs taking the touchdown:

:::{math}
\begin{aligned}
\sqrt{\frac{N_\text{legs}\, k}{m}} &= \sqrt{\frac{2 \times 4{,}572}{3.591}} \\
&= 50.46 \qquad \\
n_L &= 1 + \frac{0.6}{9.81} \times 50.46 \\
&= 4.086
\end{aligned}
:::

## Reactions at the landing load factor

The total ground reaction in this hard landing is $R = n_L W$ = 144.0 N. Without the camera, $n_L$ is higher, 4.439, but $R$ is smaller, 125.9 N, so the loading with the camera governs the legs. A tricycle is checked in two landing attitudes (FAA, 2016, § 23.479).

- **Hard landing on three wheels.** All three wheels touch together. The lever rule splits $R$ by [](#eq-lg-reactions): $F_\text{main}$ = 106.9 N on the two main wheels and $F_n$ = 37.1 N on the nose wheel. The nose leg is sized for this case.
- **Hard landing with the nose wheel clear.** The whole reaction goes to the main wheels, $F_v = n_L W/2$ = 71.98 N on each. The main legs are sized for this case.

:::{math}
:label: eq-lg-reactions
\begin{gathered}
F_\text{main} = R\,\frac{x_{cg} - x_n}{b} \\
F_n = R\,\frac{x_m - x_{cg}}{b}
\end{gathered}
:::

Spin-up drag acts with the vertical load while the tire accelerates to the landing speed: at least 25% of the vertical reaction, here $F_d$ = 17.99 N at each main axle. The rules also check a landing on one main wheel, with the reaction of that side, for the whole airplane (FAA, 2016, § 23.483).

The example takes no credit for wing lift in the ground reaction, which is conservative against the rules. They allow a lift of up to two thirds of the weight through the touchdown (FAA, 2016, § 23.473); the same energy balance then gives a ground reaction of 3.44 $W$ and an inertia load factor of 4.104. If the wing lifts nothing, the gear also absorbs the work of the weight over its stroke, and the reaction is 4.24 $W$, about 4% more than $n_L W$.

## Sizing the main legs

The root of a main leg carries two perpendicular bending moments, the vertical load on the arm $a_y$ and the drag load on the full length $\ell$, which add as a vector sum:

:::{math}
:label: eq-lg-root
\begin{gathered}
M = \sqrt{(F_v a_y)^2 + (F_d\,\ell)^2} \\
\sigma = \frac{FS\, M}{Z}, \qquad Z = \frac{\pi d^3}{32}
\end{gathered}
:::

The stress at {term}`ultimate load`, with the {term}`factor of safety` $FS$, is compared with the yield stress, because a bent leg has failed. The deflection at {term}`limit load`, $\delta = F_v/k$, must stay below a stated share of the leg height; the example allows an invented 25%, which is 40 mm.

For the 5 mm leg, $F_v a_y$ = 9.9357 N·m and $F_d \ell$ = 3.8025 N·m, so the root moment, the stress, and the {term}`margin of safety` (M.S.) are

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

with $Z$ = 12.27 mm³ and the music wire yield of 1,500 MPa. The leg deflects $\delta = 71.98/4{,}572 = 0.0157$ m, 15.74 mm, 9.8% of its height. {numref}`tbl-lg-struts` compares the three wire sizes.

:::{table} Main leg candidates of music wire at the design sink rate, 0.6 m/s, camera on board. The margin of safety is at ultimate load; the deflection is at limit load against a limit of 40 mm.
:label: tbl-lg-struts

| Wire diameter, mm | Stiffness $k$, N/m | Load factor $n_L$ | Stress at ultimate, MPa | Margin of safety | Deflection, mm | Mass of one leg, g |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 1,873 | 2.975 | 1,849 | −0.189 | 27.99 | 20.8 |
| 5 | 4,572 | 4.086 | 1,300 | 0.154 | 15.74 | 32.6 |
| 6 | 9,480 | 5.444 | 1,003 | 0.496 | 10.12 | 46.9 |
:::

The 4 mm wire takes the smallest load factor and still yields. We select the 5 mm wire, the lightest that passes both checks; its mass is computed over its full length, 211.3 mm.

:::{figure} figures/p83-sink-rate.svg
:label: fig-lg-sink
:alt: Two stacked graphs against the sink rate, for main legs of 4, 5, and 6 millimeter wire. The landing load factor rises in straight lines, steepest for the stiffest wire. Each margin of safety falls and crosses zero, at 0.43, 0.72, and 0.96 m/s from the thinnest wire to the thickest.
:width: 85%

The landing load factor and the margin of the main leg against the sink rate, computed. A stiffer wire takes a larger load factor but reaches zero margin at a higher sink rate, because its strength grows faster than its load. Filled markers on the design sink rate give the selected leg's load factor and margin; those on the line M.S. = 0, the sink rate at which each leg reaches zero margin.
:::

The 5 mm leg reaches zero margin at 0.72 m/s, only 20% above the design sink rate; the 6 mm leg at 0.96 m/s and the 4 mm leg at 0.43 m/s. If your logs show faster touchdowns, size the leg for the sink rate you measure.

## The nose leg

The example's nose leg is a vertical 5 mm wire, 130 mm long, with the axle trailing by the 20 mm rake. In the hard landing on three wheels the nose wheel carries 37.09 N, and its spin-up drag is 25% of that, 9.27 N, aft at the axle. The vertical load compresses the wire and bends it with the rake as the arm, 0.742 N·m. The drag bends it with the full 130 mm as the arm, 1.205 N·m, in the same plane and the same sense:

:::{math}
\begin{aligned}
\sigma &= 1.5 \left(\frac{37.09 \times 20 + 9.27 \times 130}{12.27} + \frac{37.09}{19.63}\right) \\
&= 240.8 \text{ MPa}
\end{aligned}
:::

with the wire area 19.63 mm². The margin is 5.23, and the drag takes most of it. As a column fixed at its block and free at the axle,

:::{math}
P_\text{cr} = \frac{\pi^2 E I}{4 L^2} = 896 \text{ N}
:::

against an ultimate load of 1.5 × 37.09 N, a margin of 15.1. A nose-first landing on rough ground loads the leg much harder, and the example does not analyze it.

## Wheels and the attachment

- **Wheels and tires.** Size them from the static load per wheel and the surface; a soft field needs a wide, large tire (Currey, 1988). Weigh them too: the example's three wheels, 18 g each with their collars (invented), are 30% of the 181 g gear.
- **Attachment.** Each leg reacts into a plate or block bolted to primary structure; a leg screwed into foam or a printed shell has no {term}`load path`. [Page 8.4](fuselage-and-margins.md) checks the plates of the example's main legs and collects every gear margin.

:::{admonition} Your RFP
:class: rfp

Assignment A8 applies the methods on this page.

- Which gear layout does your team choose, and how does it suit the soft-field landing?
- How tall is the grass of your soft field, and does your propeller tip clear it?
- What are your tip-back, tail-down, and overturn angles at each loading, in the ground frame, and which loading governs each?
- What nose wheel load band do you adopt, and does your aircraft rotate below the liftoff speed of your 25 m takeoff?
- Which window of main wheel stations do your criteria leave, and where in it do you put the wheels?
- What sink rate and landing load factor do you design for, and at what sink rate does your main leg reach zero margin?
- How do the legs attach to primary structure, and do they come off so the aircraft fits the storage box?
:::

:::{important} Summary
- Place the gear in the ground frame at both loadings, checking all criteria at once: tip-back, tail-down, nose wheel load, overturn, rotation speed, and clearances.
- The landing load factor is $n_L = 1 + (V_\text{sink}/g)\sqrt{N_\text{legs} k/m}$, and an inclined leg has the stiffness $k = 3EI/(\ell a_y^2)$.
- Size each main leg for the vector sum of its root moments, at ultimate against yield, with a deflection limit at limit load, and note the sink rate at which it fails.
:::

:::{exercise} For discussion
:label: ex-landing-gear

1. Your team moves to wheels 20 mm larger in diameter for the soft field. Which placement check fails first?
2. The example's window of main wheel stations is 27 mm wide. Name two changes that would widen it, and the criterion each moves.
3. Your aircraft rotates above its liftoff speed. List three changes that lower the rotation speed and what each costs.
4. On the soft field the nose wheel digs in during the landing roll. Which load does that put on the nose leg and its mount, and how would you estimate it?
5. Your flight logs show touchdowns at up to 1.0 m/s. Which checks on this page and on page 8.4 do you repeat, and what wire diameter would the main leg need?
:::

## References

- Currey, N. S. (1988). *Aircraft Landing Gear Design: Principles and Practices*. American Institute of Aeronautics and Astronautics.
- Federal Aviation Administration. (2016). *Airworthiness Standards: Normal, Utility, Acrobatic, and Commuter Category Airplanes*, 14 CFR Part 23, §§ 23.473, 23.479, and 23.483.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics.
- Sadraey, M. H. (2013). *Aircraft Design: A Systems Engineering Approach*. Wiley.

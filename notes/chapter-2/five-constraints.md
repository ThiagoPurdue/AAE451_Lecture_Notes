---
title: "2.2 The five constraints"
short_title: 2.2 Five constraints
---

The constraint diagram needs one equation for each performance requirement. This page derives five of them: stall speed, cruise speed, climb, sustained turn, and takeoff. Each one starts from the forces on the aircraft in one flight condition and ends as a relation between the power loading $W/P$ and the wing loading $W/S$.

:::{note} What to take from this page
- The stall speed limits the wing loading and needs no power. The other four requirements limit the power loading.
- Every power constraint comes from the same equation, $W/P = \eta_p / (V \cdot T/W)$, with the thrust-to-weight ratio that its flight condition needs.
- Each constraint has its own shape: a vertical line, a line through the origin, a horizontal line, a curve with a maximum, and a curve that falls.
- A requirement gives one number of each constraint. The rest are assumptions, and three of the constraints come with a check on them.
:::

## What the power constraints share

Four of the five requirements need power, and the same two relations serve all four.

The first is the definition of the {term}`propeller efficiency` from [page 2.1](constraint-diagram.md), $\eta_p = T V / P$. Solve it for the power, divide the weight by it, and the power loading is

:::{math}
:label: eq-wp-general
\frac{W}{P} = \frac{\eta_p}{V\,(T/W)}
:::

Each power constraint then needs two things: the speed $V$ of its flight condition and the thrust-to-weight ratio $T/W$ at that speed. We take the full-throttle shaft power $P$ as one number, the same at every speed.

The second is the {term}`drag polar`, which gives the drag coefficient $C_D$ of the whole aircraft from its lift coefficient $C_L$:

:::{math}
:label: eq-polar
C_D = C_{D_0} + k\,C_L^2 \qquad k = \frac{1}{\pi\,\text{AR}\,e}
:::

Here $C_{D_0}$ is the {term}`zero-lift drag coefficient`, AR is the {term}`aspect ratio` of the wing, and $e$ is the Oswald efficiency factor. The first term is the parasite drag and the second is the induced drag, the drag that comes with the lift. We also write $q = \tfrac12 \rho V^2$ for the dynamic pressure, with $\rho$ the air density.

## Stall speed

The {term}`stall speed` $V_s$ is the lowest speed at which the wing can carry the weight in level flight. A low stall speed gives a slow approach and a short landing, so most sets of requirements limit it.

:::{figure} figures/p22-level-forces.svg
:label: fig-level-forces
:alt: Side view of a small high-wing aircraft with a propeller at the nose, flying level to the left. A quartered circle marks the center of gravity. Lift, L, acts straight up from it and weight, W, straight down, with the same length. Thrust, T, acts forward from the nose and drag, D, backward from the tail, with the same length. A separate arrow shows the velocity, V, pointing left.
:width: 70%

Schematic of steady level flight. The lift equals the weight and the thrust equals the drag. The drag is drawn larger than it is: the lift is about ten times the drag.
:::

In steady level flight the lift equals the weight ({numref}`fig-level-forces`). At the stall speed the wing works at its {term}`maximum lift coefficient` $C_{L_\text{max}}$, so $W = \tfrac12 \rho V_s^2 S\,C_{L_\text{max}}$. Divide by the wing area:

:::{math}
:label: eq-stall
\frac{W}{S} = \tfrac12\,\rho\,V_s^2\,C_{L_\text{max}}
:::

There is no power in [](#eq-stall). The stall requirement fixes one value of the wing loading, and it plots as a vertical line. A design to the right of the line has less wing than the stall speed needs. A higher $C_{L_\text{max}}$ moves the line to the right and allows a smaller wing.

A landing distance requirement works the same way. The landing roll grows with the square of the touchdown speed, so it also limits the wing loading and adds a second vertical line.

:::{warning} Two things to get right in the stall constraint
The maximum lift coefficient is that of the whole aircraft with its tail trimmed. It is lower than the maximum lift coefficient of the airfoil section alone, and a section value used here gives a wing that is too small.

The stall speed in [](#eq-stall) is a target that you choose now. The stall speed of the aircraft you build is a result that you compute later, and the two will differ. Give them two different names in your files.
:::

## Cruise speed

In cruise the aircraft is again in level flight, so the thrust equals the drag. The thrust-to-weight ratio is the drag divided by the weight:

$$
\frac{T}{W} = \frac{q\,S\,C_D}{W} = \frac{q\,C_D}{W/S}
$$

At cruise speed the lift coefficient is low and the induced drag is small. We take it as one tenth of the parasite drag, $k\,C_L^2 = 0.1\,C_{D_0}$, so that $C_D = 1.1\,C_{D_0}$.

The diagram uses the power at full throttle, and an aircraft does not cruise at full throttle. If the cruise uses a fraction $\Phi$ of the full-throttle power, often taken as 0.75, the power in use is $\Phi P$. Put $T/W$ and $\Phi P$ in [](#eq-wp-general), with $q = \tfrac12 \rho V_\text{cr}^2$:

:::{math}
:label: eq-cruise
\frac{W}{P} = \left[\frac{\eta_p\,\Phi}{\tfrac12\,\rho\,V_\text{cr}^3\,(1.1\,C_{D_0})}\right]\frac{W}{S}
:::

Everything in the bracket is a constant, so the cruise constraint is a straight line through the origin. A design above it has too little power to hold the cruise speed $V_\text{cr}$. The speed is cubed: at the same drag coefficient, a cruise 10% faster needs a third more power, and the line turns down toward the horizontal axis.

:::{tip} Check the induced drag
After you choose a wing loading, compute the cruise lift coefficient $C_L = (W/S)/q$ and the ratio $k\,C_L^2 / C_{D_0}$. If it is above 0.2, replace [](#eq-cruise) by the turn constraint [](#eq-turn) with a load factor of 1 and the factor $\Phi$. That is level flight with the full drag polar.
:::

## Climb

A climb requirement asks the aircraft to gain height along a path that rises at the climb angle $\gamma$ above the horizon.

:::{figure} figures/p22-climb-forces.svg
:label: fig-climb-forces
:alt: Side view of the same aircraft climbing to the upper left. Ahead of the nose, a dashed line along the flight path and a horizontal line, the horizon, leave the same point, and the angle between them is gamma. Lift, L, acts from the center of gravity perpendicular to the flight path. Weight, W, acts straight down. Thrust, T, acts forward along the flight path and is almost twice as long as the drag, D, which acts backward along it.
:width: 80%

Schematic of a steady climb, with the climb angle drawn larger than a usual one. The weight is no longer perpendicular to the flight path, so the thrust has to balance the drag and a part of the weight.
:::

Resolve the forces of {numref}`fig-climb-forces` along the flight path and perpendicular to it. We take the thrust along the flight path, which is close enough at small angles of attack.

$$
T = D + W \sin\gamma \qquad L = W \cos\gamma
$$

For a small climb angle $\cos\gamma$ is close to 1 and $L = W$, so the drag is $D = W / (L/D)$. Divide the first equation by the weight:

$$
\frac{T}{W} = \frac{1}{L/D} + \sin\gamma
$$

The first term is the thrust that level flight would need. The second is the extra thrust that lifts the weight. Put this in [](#eq-wp-general):

:::{math}
:label: eq-climb-general
\frac{W}{P} = \frac{\eta_p}{V\left(\dfrac{1}{L/D} + \sin\gamma\right)}
:::

The {term}`lift-to-drag ratio` $L/D$ depends on the climb speed $V$. We climb at the speed for minimum power in level flight, which gives the highest rate of climb when the thrust power does not change with the speed. With the drag polar of [](#eq-polar), the maximum lift-to-drag ratio and the speed where it occurs are

$$
\left(\frac{L}{D}\right)_\text{max} = \frac{1}{2\sqrt{C_{D_0}\,k}} \qquad
V_{(L/D)_\text{max}} = \sqrt{\frac{2}{\rho}\,\frac{W}{S}\,\sqrt{\frac{k}{C_{D_0}}}}
$$

The speed for minimum power is $3^{-1/4} = 0.7598$ of that speed, and the lift-to-drag ratio there is $\sqrt{3}/2 = 0.8660$ of the maximum. Rounded to 0.76 and 0.866, they give the climb constraint:

:::{math}
:label: eq-climb
\frac{W}{P} = \frac{\eta_p}{V\left(\dfrac{1}{0.866\,(L/D)_\text{max}} + \sin\gamma\right)}
\qquad V = 0.76\,V_{(L/D)_\text{max}}
:::

The minimum-power speed depends on the wing loading. We evaluate it once, at the wing loading of the stall limit, and use that speed and its lift-to-drag ratio everywhere. This is an approximation that holds near the stall limit, and it makes the climb constraint a horizontal line. If the climb line forms a corner of your design space far from the stall limit, compute it again with the lift-to-drag ratio at that wing loading.

The requirement may state the climb angle directly. A rate of climb $RC$ gives it through $\sin\gamma = RC / V$. A height $h$ to gain over a ground distance $d$ gives it through $\tan\gamma = h / d$.

:::{warning} Check the climb speed against the liftoff speed
The ratio of the minimum-power speed to the stall speed does not depend on the wing loading:

$$
\frac{V}{V_s} = 0.76\,\sqrt{C_{L_\text{max}}\,\sqrt{k / C_{D_0}}}
$$

For a small aircraft with fixed landing gear it is usually close to 1. The aircraft leaves the ground at its liftoff speed, 1.1 to 1.3 times the stall speed, and a climb slower than that is too close to the stall. If the minimum-power speed is below the liftoff speed, climb at the liftoff speed or faster. Compute $C_L = (W/S)/q$ and $L/D = C_L / (C_{D_0} + k\,C_L^2)$ at that speed, and use [](#eq-climb-general).
:::

## Sustained turn

On a course with turns, or a survey flown in parallel lines, the aircraft turns at a given radius without losing speed or height. This is a sustained turn.

:::{figure} figures/p22-turn-forces.svg
:label: fig-turn-forces
:alt: The same aircraft seen from behind, with its wing, tailplane, and landing gear, banked to the right. The fin is not drawn. The right wing is below a horizontal line, the horizon, and the left wing is above it by the angle phi. Lift, L, acts from the center of gravity perpendicular to the wing, tilted to the right of the vertical by the same angle phi. Two dashed lines form a right triangle with it: L cosine phi, vertical, and L sine phi, horizontal. Weight, W, acts straight down and has the length of the vertical side.
:width: 60%

Schematic of a level turn seen from behind. The vertical part of the lift, $L \cos\phi$, carries the weight and the horizontal part, $L \sin\phi$, turns the aircraft.
:::

In a level turn the aircraft is banked at the angle $\phi$ ({numref}`fig-turn-forces`). The vertical part of the lift still has to carry the weight, so the lift itself is larger than the weight. The ratio is the {term}`load factor` $n$:

$$
n = \frac{L}{W} = \frac{1}{\cos\phi}
$$

The horizontal part of the lift bends the flight path into a circle. At the speed $V$, the turn radius $R$ and the rate of turn $\omega$ are

$$
R = \frac{V^2}{g\,\sqrt{n^2 - 1}} \qquad \omega = \frac{V}{R}
$$

with $g$ the acceleration of gravity. A requirement usually gives the radius and leaves the speed to the team. Solve the first relation for the load factor:

:::{math}
:label: eq-load-factor
n = \sqrt{1 + \left(\frac{V^2}{R\,g}\right)^2}
:::

In the turn the wing produces the lift $nW$, so its lift coefficient is $C_L = nW/(qS)$. The thrust equals the drag, with the induced drag at that higher lift coefficient:

$$
\frac{T}{W} = q\left[\frac{C_{D_0}}{W/S} + k\left(\frac{n}{q}\right)^2 \frac{W}{S}\right]
$$

Put this in [](#eq-wp-general):

:::{math}
:label: eq-turn
\frac{W}{P} = \frac{\eta_p}{q\,V\left[\dfrac{C_{D_0}}{W/S} + k\left(\dfrac{n}{q}\right)^2 \dfrac{W}{S}\right]}
:::

The wing loading appears twice, and the two terms pull in opposite directions. At a low wing loading the wing is large and the parasite drag dominates. At a high wing loading the wing is small, it works at a high lift coefficient, and the induced drag dominates. So the turn constraint is a curve with a maximum, at

$$
\left(\frac{W}{S}\right)^{*} = \frac{q}{n}\sqrt{\frac{C_{D_0}}{k}}
$$

A design above the curve cannot hold the turn without slowing down.

:::{warning} Check that the wing can reach the load factor
The wing stalls in the turn when $nW$ exceeds its maximum lift, so the load factor is limited to $n \le q\,C_{L_\text{max}} / (W/S)$. Check this at the wing loading of your design point. The plot does not show this limit.
:::

## Takeoff

The takeoff requirement gives a distance $S_\text{TO}$. The aircraft has to go from rest to its liftoff speed within it. The motion is along the ground, so we need the forces of the ground roll.

:::{figure} figures/p22-ground-roll-forces.svg
:label: fig-ground-roll-forces
:alt: Side view of the aircraft on its wheels on a ground line, rolling to the left. Thrust, T, acts forward from the nose. Drag, D, acts backward from the tail. Lift, L, acts up from the center of gravity and is shorter than the weight, W, which acts down. Under the main wheel an arrow pointing up to the ground line is the wheel load, W minus L. From the same point an arrow pointing backward along the ground line is the friction, mu times W minus L. A separate arrow shows the velocity, V, pointing left.
:width: 80%

Schematic of the takeoff ground roll, with the forces of the ground shown at the main wheel. The friction is drawn several times larger than it is. The thrust works against the drag and against the friction on the part of the weight that the wing does not carry yet.
:::

During the roll the wing already makes some lift $L$, and the wheels carry the rest of the weight, $W - L$ ({numref}`fig-ground-roll-forces`). The ground resists the rolling wheels with a friction force $\mu\,(W - L)$, where $\mu$ is the rolling friction coefficient of the surface. Newton's second law along the ground, for an aircraft of mass $m = W/g$, is

$$
m\,\frac{dV}{dt} = T - D - \mu\,(W - L)
$$

Write the lift and the drag with their coefficients during the roll, $C_{L_G}$ and $C_{D,\text{TO}}$, and divide by the weight:

:::{math}
:label: eq-roll
\frac{1}{g}\,\frac{dV}{dt} = \frac{T}{W} - \mu - \frac{q\,C_{D_G}}{W/S}
\qquad C_{D_G} = C_{D,\text{TO}} - \mu\,C_{L_G}
:::

The coefficient $C_{D_G}$ collects the two terms that grow with the speed. The drag slows the aircraft, and the lift takes weight off the wheels and reduces the friction. The drag coefficient of the roll is $C_{D,\text{TO}} = C_{D_0} + k\,C_{L_G}^2$, plus the drag of anything extended for the takeoff and not already in $C_{D_0}$.

The {term}`ground roll` is the distance covered while the speed grows from zero to the liftoff speed $V_\text{TO}$. In a short time $dt$ the aircraft covers $ds = V\,dt$, so

$$
S_\text{TO} = \int_0^{V_\text{TO}} \frac{V\,dV}{dV/dt}
$$

To integrate, we take the thrust as constant during the roll. With [](#eq-roll) the result is

$$
S_\text{TO} = \frac{W/S}{\rho\,g\,C_{D_G}}\;
\ln\!\left[\frac{T/W - \mu}{T/W - \mu - C_{D_G}/C_{L_R}}\right]
$$

where $C_{L_R}$ is the lift coefficient at liftoff (R for rotation, when the pilot raises the nose). The aircraft lifts off at $V_\text{TO} = 1.1\,V_s$ to $1.3\,V_s$, a margin above the stall, so

$$
C_{L_R} = \frac{C_{L_\text{max}}}{(V_\text{TO}/V_s)^2} \qquad
V_\text{TO} = \sqrt{\frac{2}{\rho\,C_{L_R}}\,\frac{W}{S}}
$$

Solve the result for the thrust-to-weight ratio, and use [](#eq-wp-general) at the liftoff speed:

:::{math}
:label: eq-takeoff
\frac{T}{W} = \mu + \frac{C_{D_G}/C_{L_R}}{1 - \exp\!\left(-\dfrac{\rho\,g\,C_{D_G}\,S_\text{TO}}{W/S}\right)}
\qquad \frac{W}{P} = \frac{\eta_p}{V_\text{TO}\,(T/W)}
:::

A design above this curve has too little power to lift off within $S_\text{TO}$.

**It falls as the wing loading rises.** A smaller wing needs a higher liftoff speed, and the aircraft has to reach it in the same distance.

**It has a simple form.** When the exponent in [](#eq-takeoff) is small, the equation reduces to $T/W \approx \mu + V_\text{TO}^2 / (2\,g\,S_\text{TO})$. The second term is the acceleration, in units of $g$, that takes the aircraft from rest to $V_\text{TO}$ in the distance $S_\text{TO}$. Use it to check your numbers. $C_{D_G}$ can be negative when $\mu\,C_{L_G}$ is large, and [](#eq-takeoff) still holds. When it is zero, use the simple form.

**The ground roll has its own propeller efficiency.** In [](#eq-takeoff) the thrust is constant and equal to $\eta_p P / V_\text{TO}$. The value of $\eta_p$ that reproduces the real roll is the mean thrust of the roll, times the liftoff speed, divided by the shaft power. It needs the thrust curve of your propeller. For a first diagram, use the propeller efficiency at the liftoff speed and full throttle. A fixed-pitch propeller usually gives more thrust at lower speeds, so this first value is on the safe side. Both values are lower than the cruise efficiency, and a value that is too high gives a motor that is too small.

**You may meet another form.** It has a factor 0.6 in the exponent. That is [](#eq-takeoff) with $0.6\,S_\text{TO}$ in place of $S_\text{TO}$: the same liftoff speed in a shorter distance, with 1.67 times the acceleration. In these notes $S_\text{TO}$ is the whole ground roll. Check how your requirement measures the distance, and say which form you used.

**The ground roll can be integrated numerically.** Small time steps in [](#eq-roll) give the same answer for a constant thrust, and also work with a thrust that changes with the speed.

:::{warning} Do not count the same drag twice
If your $C_{D_0}$ already includes a fixed landing gear, do not add the landing gear again in $C_{D,\text{TO}}$. Write down what your $C_{D_0}$ contains before you add anything to it.
:::

## The five shapes

{numref}`fig-constraint-shapes` shows each constraint alone and then all five together, for the example of the next page. {numref}`tbl-constraints` lists what each one needs.

:::{figure} figures/p22-constraint-shapes.svg
:label: fig-constraint-shapes
:alt: Six small plots of power loading, from 0 to 0.40 newtons per watt, against wing loading, from 0 to 160 newtons per square meter. In each of the first five the allowed side is shaded and hash marks are on the other side. Panel 1, stall speed: a vertical line near 124, allowed to its left. Panel 2, cruise speed: a straight line rising from the origin, allowed below. Panel 3, climb: a horizontal line near 0.18, allowed below. Panel 4, sustained turn: a curve that rises steeply, peaks near 0.32 at a wing loading near 94, and falls slowly, allowed below. Panel 5, takeoff: a curve that falls from the top of the plot near a wing loading of 32 to about 0.06 at 160, allowed below. Panel 6: the five lines together. The region below all of them and left of the stall limit is shaded, and a dot marks where the takeoff curve meets the stall limit.
:width: 85%

Computed for an invented example aircraft, with the equations of this page. With the climb evaluated once at the stall limit, only the takeoff curve falls over the whole range of wing loading.
:::

:::{table} What each constraint looks like, what the requirement gives, and what the team has to assume.
:label: tbl-constraints

| Constraint | Shape on the diagram | Given by the requirement | The team assumes |
| --- | --- | --- | --- |
| Stall speed | Vertical line | $V_s$ | $C_{L_\text{max}}$ |
| Cruise speed | Straight line through the origin | $V_\text{cr}$ | $\eta_p$, $\Phi$, $C_{D_0}$ |
| Climb | Horizontal line | $\gamma$, or a rate of climb | $\eta_p$, the climb speed, $C_{D_0}$, AR, $e$ |
| Sustained turn | Curve with a maximum | $R$ or $\omega$ | $\eta_p$, the turn speed, $C_{D_0}$, AR, $e$ |
| Takeoff | Curve that falls | $S_\text{TO}$ | $\eta_p$, $\mu$, $V_\text{TO}/V_s$, $C_{L_G}$, $C_{D,\text{TO}}$ |

:::

The propeller efficiency is in four of the five rows, each time with the value of that flight condition. The zero-lift drag coefficient is the least certain number at this stage, and the cruise line is inversely proportional to it.

:::{table} Symbols of this chapter.
:label: tbl-symbols

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $W/S$ | Wing loading: takeoff weight over wing area | N/m² |
| $W/P$ | Power loading: takeoff weight over shaft power at full throttle | N/W |
| $\rho$ | Air density | kg/m³ |
| $q$ | Dynamic pressure, $\tfrac12 \rho V^2$ | Pa |
| $V_s$, $V_\text{cr}$, $V_\text{TO}$ | Stall speed, cruise speed, liftoff speed | m/s |
| $\eta_p$ | Propeller efficiency, $TV/P$ | none |
| $\Phi$ | Fraction of the full-throttle power used in cruise | none |
| $C_{L_\text{max}}$ | Maximum lift coefficient of the whole aircraft | none |
| $C_{D_0}$ | Zero-lift drag coefficient | none |
| $k$ | Induced drag factor, $1/(\pi\,\text{AR}\,e)$ | none |
| AR, $e$ | Aspect ratio, Oswald efficiency factor | none |
| $\gamma$ | Climb angle | degrees |
| $\phi$ | Bank angle | degrees |
| $n$ | Load factor, $L/W$ | none |
| $R$, $\omega$ | Turn radius, rate of turn | m, rad/s |
| $\mu$ | Rolling friction coefficient | none |
| $S_\text{TO}$ | Takeoff ground roll | m |
| $C_{L_G}$, $C_{L_R}$ | Lift coefficient during the ground roll, and at liftoff | none |
| $C_{D,\text{TO}}$, $C_{D_G}$ | Drag coefficient during the ground roll, and that coefficient less $\mu\,C_{L_G}$ | none |

:::

:::{admonition} Your RFP
:class: rfp

The RFP asks for a takeoff from the paved runway within 25 m of the start line, a climb to 30 m, and 3 full laps. The landing is on a soft field: packed dirt, possibly wet, with grass up to 10 cm tall.

- Which of the five constraints has its number in the RFP? For the others, what value will your team use, and where does it come from?
- The RFP gives a height to climb to. It gives no angle, no rate, and no distance. What at your flying site decides how steeply the aircraft has to climb?
- The takeoff roll is on pavement. Which input of the takeoff constraint depends on the surface, and what value will you use?
- Which line of your diagram, if any, does the soft-field landing affect?
- The laps need turns. What radius and what speed will you design the turn for, and can the wing reach that load factor?
- The RFP counts the takeoff as complete when all ground contact points are off the ground. Does [](#eq-takeoff) measure the same distance?
:::

:::{important} Summary
- The stall speed limits the wing loading: $W/S = \tfrac12 \rho V_s^2 C_{L_\text{max}}$.
- Cruise, climb, turn, and takeoff each limit the power loading, from $W/P = \eta_p / (V \cdot T/W)$ with their own speed, thrust-to-weight ratio, and propeller efficiency.
- Check three things that the plot does not show: the induced drag in cruise, the climb speed against the liftoff speed, and the load factor against the maximum lift.
:::

:::{exercise} For discussion
:label: ex-five-constraints

1. The cruise speed requirement goes up by 20%. By what factor does the slope of the cruise line change, and does the design space grow or shrink?
2. A team uses the maximum lift coefficient of its airfoil section in the stall constraint. Which way does the stall limit move compared with the correct one, and what will the flight test show?
3. In [](#eq-turn), which term grows when the wing loading doubles, and which one shrinks? What does each of them represent?
4. Use the simple form of the takeoff constraint. If the takeoff distance is halved, what happens to the thrust-to-weight ratio that the acceleration needs?
:::

:::{seealso} Reading
Sadraey (2013), Chapter 4, Gudmundsson (2014), Chapter 3, and Raymer (2018), Chapter 5, derive constraints of this kind. Check which ratio each book plots: power loading, power-to-weight ratio, or thrust-to-weight ratio.
:::

## References

- Gudmundsson, S. (2014). *General Aviation Aircraft Design: Applied Methods and Procedures*. Butterworth-Heinemann. Chapter 3.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapter 5.
- Sadraey, M. H. (2013). *Aircraft Design: A Systems Engineering Approach*. Wiley. Chapter 4.

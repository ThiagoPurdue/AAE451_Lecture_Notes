---
title: "8.1 The load path and the V-n diagram"
short_title: 8.1 Loads and the V-n diagram
---

Chapters 5 to 7 fixed the shape of the example aircraft, its propulsion, and the place of every item inside it. Before it flies, we must show that the airframe carries the loads of flight and landing without breaking or bending too far. This page finds those loads. It follows each load from where it starts to where it is balanced, and it draws the {term}`V-n diagram`, the chart of the {term}`equivalent airspeeds <Equivalent airspeed>` and {term}`load factors <Load factor>` the structure must carry. [Page 8.2](wing-and-tail.md) uses the diagram to size the wing and tail {term}`spars <Spar>`.

:::{note} Key takeaways
- Structural design answers three questions in order: which loads act, which members and joints carry each load, and whether each member is strong and stiff enough.
- Loads are specified at limit load, the largest load the aircraft is expected to meet in service. Members are checked at ultimate load, 1.5 times limit load, and every margin of safety in this chapter is quoted at ultimate.
- The V-n diagram bounds the load factor against equivalent airspeed with the stall lines, the limit load factors, and the dive speed. Gust lines are drawn over it and checked at the lightest flying weight too.
- Different corners of the envelope load different members: a high load factor bends the wing, and a high dynamic pressure twists it and loads the tails and the fuselage.
:::

## The role of structural design

Structural design answers three questions, and each depends on the one before it.

1. **Loads.** Which loads act on the aircraft, and how large they are at the worst point of the flight envelope and at touchdown. This page and [page 8.3](landing-gear.md) find them.
2. **Load path.** Which member carries each load, through which joints, to the place where it is balanced by other loads.
3. **Sizing.** Whether each member is strong enough at {term}`ultimate load` and stiff enough at {term}`limit load`, and which is the lightest section that does both. Pages 8.2 to 8.4 size the members, and [page 8.4](fuselage-and-margins.md) collects every margin. [Page 8.5](shear-flow.md) treats the thin-walled sections, and [page 8.6](mass-properties.md) builds the mass properties the loads use.

## The load path

In flight nothing holds the aircraft. The lift on the wing is balanced by the weight and the inertia of every item on board and by the load on the tails. The fuselage is the beam where these loads meet. On the ground the reaction at the wheels takes the place of the lift.

:::{prf:definition} Load path
:label: def-load-path

The **load path** of a load is the chain of members and joints that carries it from where it is applied to where it is balanced by other loads.
:::

{numref}`fig-ld-path` traces the four sources of load in the example aircraft.

- **Air on the wing.** The pressure acts on the covering, the covering passes it to the {term}`ribs <Rib>` or the foam core, and the spar collects it and carries it to the root. The wing mount, two nylon bolts in the example, passes it into the fuselage.
- **Air on the tails.** The tail spars collect the tail loads. The horizontal tail passes through a slot in the tailcone, the fuselage shell aft of the wing, and glue lines along the slot and at the fin root pass the loads into it.
- **Mass items.** In a maneuver at load factor $n$, every item of mass $m$ pulls on its mount with the force $n m g$. This is the {term}`inertia load` that [page 7.1](../chapter-7/avionics-and-placement.md) applied to the avionics mounts. Trays, straps, and screws carry it into the fuselage.
- **Ground at touchdown.** The wheels and the gear legs carry the ground reaction into the plates of the main gear and the nose block.

:::{figure} figures/p81-load-path.svg
:label: fig-ld-path
:alt: A flow diagram in four rows with the column headings source of load, member that carries it, joint, and fuselage beam. The rows are air on the wing, air on the tails, mass items, and the ground at touchdown, each with the member and the joint the text lists. An arrow runs along each row from source to member to joint. Every row ends in one tall shaded box on the right, the keel and fuselage shell, the beam where every path meets.
:width: 90%

Schematic. The {term}`load path` of the example aircraft. Every load, whether aerodynamic, inertial, or from the ground, ends in the same fuselage beam, which carries the sum of all of them.
:::

The fuselage is in equilibrium with all four sources of load at once. In a pull-up, the lift at the wing mount pushes the fuselage up near its middle, while the inertia of the motor and battery in the nose and the {term}`balance load` on the tail pull it down at the ends. The fuselage bends like a beam supported near its middle and loaded at both ends. [Page 8.4](fuselage-and-margins.md) computes that bending.

Two rules follow from the load path.

- **Every load ends in a checked member.** Chapter 7 already asked for this: a servo glued to an unsupported skin has no checked load path. Trace each heavy item to the {term}`keel` or a {term}`frame` before you size anything.
- **Joints are checked as members.** A strong spar with a weak mount fails at the mount. [Page 8.4](fuselage-and-margins.md) checks the wing bolts, the glue lines of the tail slot, and the plates of the main gear.

## The structure at this stage

At the preliminary design stage, we idealize the primary structure as a few simple members, each with a section we can check by hand ({numref}`fig-ld-structure`):

- one spar in the wing, a round carbon tube on the quarter-chord line;
- one spar in each tail surface;
- one keel, a spruce strip let into the bottom of the fuselage shell, from the firewall to the tail;
- the landing gear legs of music wire.

The analysis counts a covering as structure only where it is designed and checked as structure. The film on the wing and the front fuselage shell hold the aerodynamic shape, and the analysis gives them no load. This is conservative for the members, which carry the whole load. Over the short distance from the wing mount and the plates of the main gear down to the keel, the front fuselage shell and its frames do carry load; the example does not check them, so check yours. If a later change makes the covering carry load, check it. In the example one shell is designed as structure: the balsa tailcone is the only path for the torsion of the fin into the fuselage, so [page 8.2](wing-and-tail.md) checks it. [Page 8.5](shear-flow.md) shows how a closed shell carries shear and torsion.

:::{figure} figures/p81-structure.svg
:label: fig-ld-structure
:alt: A side view of the example aircraft to scale, nose to the left, with the fuselage shell drawn as a thin gray outline. The members that carry load are drawn heavy: the rear fuselage shell from the wing trailing edge to the tail, the fin spar, the gear legs, and a dark strip for the keel along the bottom of the fuselage from the firewall to near the tail. The wing spar and the horizontal tail spar appear end on as black dots inside their sections, with the horizontal tail on the fuselage centerline. A gray label marks the front fuselage shell, which holds the shape.
:width: 90%

Schematic. The primary structure of the example aircraft, side view to scale, spar marks enlarged. The structure is idealized as one wing spar, two tail spars, one keel, and the gear legs; of the shells, only the rear fuselage shell, the tailcone, carries load.
:::

## Limit and ultimate loads

The loads of this chapter are stated at two levels.

:::{prf:definition} Limit load and ultimate load
:label: def-limit-ultimate

The **limit load** is the largest load the aircraft is expected to meet in service: the load on the boundary of its V-n diagram (defined below) or at its hardest design landing. The structure must carry it without permanent deformation.

The **ultimate load** is the limit load multiplied by the {term}`factor of safety`, 1.5 for this course as in civil aircraft certification. The structure must carry it without failure.
:::

The factor of 1.5 covers what the analysis leaves out: scatter in material strength, small errors in the loads, and workmanship. Never reduce it to make a member pass.

Every check in this chapter compares the stress at ultimate load with the allowable stress of the material. The {term}`margin of safety` is

:::{math}
:label: eq-ld-ms
\text{M.S.} = \frac{\sigma_\text{allow}}{FS\, \sigma_\text{limit}} - 1 \ge 0
:::

where $\sigma_\text{limit}$ is the stress at limit load and $FS$ = 1.5. A margin of zero means the member just carries the ultimate load. A margin of +0.10 means 10% more than the ultimate load, not 10% more than the limit load. Stiffness is a separate check, made at limit load: [page 8.2](wing-and-tail.md) limits the deflection of the wing tip.

## Equivalent airspeed

The air loads depend on the dynamic pressure $q = \frac{1}{2}\rho V^2$, not on the airspeed alone. The same true airspeed at a field at higher elevation, where the air is thinner, gives a smaller load. To draw one diagram that holds at every altitude, we plot it against equivalent airspeed.

:::{prf:definition} Equivalent airspeed
:label: def-eas

The **equivalent airspeed** $V_E$ is the airspeed at sea-level density $\rho_0$ that gives the same dynamic pressure as the true airspeed $V$ at the density $\rho$:

$$
V_E = V \sqrt{\frac{\rho}{\rho_0}}, \qquad q = \tfrac{1}{2}\rho V^2 = \tfrac{1}{2}\rho_0 V_E^2
$$
:::

An airspeed sensor measures a pressure difference, so at the low speeds of this course it reads close to equivalent airspeed. The example flies near sea level with $\rho$ = 1.225 kg/m³, so its equivalent and true airspeeds are the same.

## The V-n diagram

:::{prf:definition} V-n diagram
:label: def-vn

The **V-n diagram** is the plot of load factor $n$ against equivalent airspeed $V_E$ whose boundary encloses every combination the structure must carry at limit load. The region inside is the **flight envelope**, or maneuver envelope. It is bounded by the stall lines, the positive and negative limit load factors, and the dive speed.
:::

The construction follows the certification rules for small airplanes (Federal Aviation Administration [FAA], 2016a), as design texts present them (Raymer, 2018), with the changes this course makes for a small uncrewed aircraft. We build the diagram of the example aircraft in five steps. {numref}`fig-ld-steps` shows the first four, and {numref}`fig-ld-vn` the fifth. {numref}`tbl-ld-inputs` lists what the diagram needs.

:::{table} Inputs of the V-n diagram of the example aircraft. The inverted maximum lift coefficient and the operational gusts are invented for the example.
:label: tbl-ld-inputs

| Quantity | Symbol | Value | Source |
| --- | :---: | ---: | --- |
| Takeoff weight | $W$ | 35.26 N | [page 3.3](../chapter-3/takeoff-weight.md) |
| Wing loading | $W/S$ | 112.3 N/m² | [page 3.3](../chapter-3/takeoff-weight.md) |
| Air density | $\rho$ | 1.225 kg/m³ | sea level |
| Maximum lift coefficient | $C_{L_\text{max}}$ | 1.4 | [Chapter 2](../chapter-2/design-point.md) |
| Inverted maximum lift coefficient | $C_{L_\text{min}}$ | −0.7 | invented |
| Design cruise speed | $V_C$ | 24 m/s | [Chapter 2](../chapter-2/design-point.md) |
| Maximum level speed | $V_\text{max}$ | 34.1 m/s | [page 6.3](../chapter-6/matching.md) |
| {term}`Mean aerodynamic chord` | $\bar c$ | 0.224 m | [page 5.1](../chapter-5/wing-design.md) |
| Wing lift-curve slope | $C_{L_\alpha}^{W}$ | 4.78 per radian | [page 5.1](../chapter-5/wing-design.md) |
| Operational gusts at $V_C$ and $V_D$ | $U$ | 4.5 and 2.25 m/s | invented |

:::

The V-n diagram, and the wing and tail loads of [page 8.2](wing-and-tail.md), use the takeoff weight of page 3.3. [Page 8.6](mass-properties.md) weighs the aircraft item by item. The fuselage and gear checks use that build-up, and so does the gust check at the lightest flying weight below.

:::{figure} figures/p81-vn-steps.svg
:label: fig-ld-steps
:alt: Four graphs of load factor against equivalent airspeed from 0 to 46 m/s, on the same scales. Panel 1 draws the stall lines from V S and V S minus, dotted where the load factor is below 1 in magnitude; panel 2 adds the limit load factors n plus and n minus as level lines from the stall lines. Panel 3 closes them with a vertical at V D and marks V A, V C, V max, V N E, and V D with dotted verticals. Panel 4 adds the dashed certification gust lines, which bend at V C and lie far outside the envelope, and the green dash-dot-dot operational gust lines, which stay inside it.
:width: 90%

The V-n diagram of the example aircraft in its first four steps, computed. Each panel draws in black what its step adds to the gray lines of the steps before it; panel 4 adds the certification gust lines (steel, dashed), far outside the envelope, and the operational gust lines (green), inside it.
:::

### Step 1: the stall lines

A wing at speed $V_E$ can produce at most the lift $q S C_{L_\text{max}}$. The largest load factor it can pull is

:::{math}
:label: eq-ld-stall
n_\text{stall} = \frac{q\, C_{L_\text{max}}}{W/S} = \frac{\rho_0 V_E^2\, C_{L_\text{max}}}{2\, W/S}
:::

a parabola in $V_E$. The inverted wing gives the same parabola, downward, with $C_{L_\text{min}}$, the most negative lift coefficient the wing reaches before it stalls inverted. A cambered airfoil reaches less lift inverted than upright. Take your value from published section data of your airfoil at negative angles of attack, with the three-dimensional correction of [page 5.1](../chapter-5/wing-design.md).

Each stall line meets $|n| = 1$ at a stall speed. We find

:::{math}
V_S = \sqrt{\frac{2 \times 112.3}{1.225 \times 1.4}} = 11.44\ \text{m/s}, \qquad V_S^- = \sqrt{\frac{2 \times 112.3}{1.225 \times 0.7}} = 16.18\ \text{m/s}
:::

The stall lines are part of the envelope only where $|n| \ge 1$. Below its stall speed the aircraft cannot fly level, so this course closes the envelope there with a vertical line from the stall line down to the axis, at $V_S$ above and at $V_S^-$ below.

### Step 2: the limit load factors

The positive limit load factor comes from the certification rule for normal-category airplanes (FAA, 2016a, § 23.337(a)(1)). The rule sets a minimum: $n^+$ may not be less than

:::{math}
:label: eq-ld-nfar
n^+ = 2.1 + \frac{24{,}000}{W + 10{,}000}
:::

with the design takeoff weight $W$ in pounds, except that it need not be more than 3.8. The transport-category rule never goes below 2.5 (FAA, 2016b, § 25.337(b)). This course takes $n^+$ from the formula, with that cap of 3.8 and that floor of 2.5. For the example, $W = 35.26/4.448 = 7.927$ lb, and

:::{math}
n^+ = 2.1 + \frac{24{,}000}{7.927 + 10{,}000} = 4.498
:::

For any aircraft of this size the formula gives more than 3.8, so the cap applies: $n^+$ = 3.8. The negative limit is $-0.4$ times the positive one (FAA, 2016a, § 23.337(b)), so $n^-$ = −0.4 × 3.8 = −1.52.

Choosing the limit load factor fixes how hard the aircraft may be flown. At the {term}`dive speed` the stall line lies far above 3.8, so a hard pull could exceed the limit, and only the pilot, the elevator travel, or the flight controller keeps the load factor below it. If your mission or your pilot needs a higher load factor, raise $n^+$ above 3.8 and record why: the rule sets a minimum, not a maximum. Otherwise, limit the elevator travel or set a load-factor limit in the flight controller so the aircraft cannot exceed $n^+$. Certification allows a limit below the formula only with design features of this kind, which make the limit impossible to exceed in flight (FAA, 2016a, § 23.337(c)).

At ultimate load, the load factors are $1.5 \times 3.8 = 5.70$ and, inverted, −2.28.

### Step 3: the design speeds

Four speeds fix the rest of the envelope.

- **{term}`Maneuvering speed` $V_A$.** The speed where the stall line meets $n^+$. Below $V_A$ the wing stalls before it reaches the limit, so a full pull cannot overload it. Above $V_A$ it can.
- **Design cruise speed $V_C$.** The cruise speed of [Chapter 2](../chapter-2/design-point.md), 24 m/s.
- **Dive speed $V_D$.** The highest speed the structure is designed for. Certification requires $V_D \ge 1.25\,V_C$ (FAA, 2016a, § 23.335(b)(1)). This course takes $V_D = 1.25 \max(V_C, V_\text{max})$, because a light electric aircraft can fly faster than its design cruise speed in level flight.
- **{term}`Never-exceed speed` $V_{NE}$.** The speed the pilot must not pass. Certification sets it at no more than $0.9\,V_D$ (FAA, 2016a, § 23.1505(a)), and this course takes $V_{NE} = 0.9\,V_D$. The gap lets the aircraft recover from an upset at $V_{NE}$ before it reaches $V_D$.

For the maneuvering speed, setting [](#eq-ld-stall) equal to $n^+$ gives $V_A = V_S\sqrt{n^+}$:

:::{math}
V_A = \sqrt{\frac{2 \times 3.8 \times 112.3}{1.225 \times 1.4}} = 22.31\ \text{m/s}
:::

The same step on the inverted side gives $V_A^-$ = 19.95 m/s, where the inverted stall line meets $n^-$. At $V_A$ the dynamic pressure is $q_A = n^+ (W/S)/C_{L_\text{max}}$:

:::{math}
q_A = \frac{3.8 \times 112.3}{1.4} = 304.81\ \text{Pa}
:::

For the dive speed, $1.25 \times 24 = 30$ m/s would lie below the maximum level speed of 34.1 m/s: the example would pass its dive speed at full throttle in level flight. So the maximum level speed governs:

:::{math}
V_D = 1.25 \times 34.1 = 42.625\ \text{m/s}, \qquad V_{NE} = 0.9 \times 42.625 = 38.36\ \text{m/s}
:::

The dynamic pressures at cruise and at the dive speed are

:::{math}
q_C = \frac{1}{2} \times 1.225 \times 24^2 = 352.80\ \text{Pa}, \qquad q_D = \frac{1}{2} \times 1.225 \times 42.625^2 = 1{,}112.85\ \text{Pa}
:::

$q_D$ is more than three times $q_C$, and the air loads on the tails and the twisting moment on the wing grow in proportion to $q$.

The control surfaces need a check of their own at these speeds. [Page 7.2](../chapter-7/servos-and-linkages.md) found the airspeed at which each servo's torque margin reaches zero: 38.3 m/s for the aileron, 36.5 m/s for the elevator, and 40.0 m/s for the rudder. All three lie below $V_D$, and the aileron and the elevator below $V_{NE}$ too. Past that speed a servo holds full deflection only by spending its design factor, and page 7.2 puts the stall of the elevator servo near 44.5 m/s. So full elevator at $V_D$, the design case of the horizontal tail on [page 8.2](wing-and-tail.md), is a load the example's servos cannot produce with their design factor intact. Sizing the structure for it is conservative, but the elevator servo, the first to run out, needs one of the remedies of page 7.2: a stronger servo, a higher linkage ratio, or less travel at high speed.

### Step 4: the gust lines

A vertical gust of speed $U$ meets the wing at speed $V$ and raises its angle of attack by about $U/V$. The lift grows by $\frac{1}{2}\rho V^2 S\, C_{L_\alpha}^{W}\, U/V$, so the load factor grows by an amount proportional to $V U$. The gust builds up over a distance, and the aircraft starts to rise before the gust reaches its peak, which relieves part of the load. Certification accounts for this with the {term}`gust alleviation factor` $K_g$ (FAA, 2016a, § 23.341(c)):

:::{math}
:label: eq-ld-gust
n = 1 \pm \frac{K_g\, \rho_0\, U\, V_E\, C_{L_\alpha}^{W}}{2\, W/S}, \qquad K_g = \frac{0.88\,\mu}{5.3 + \mu}, \qquad \mu = \frac{2\, W/S}{\rho\, \bar c\, C_{L_\alpha}^{W}\, g}
:::

Here $\mu$ is the mass ratio of the aircraft, and $U$ and $V_E$ are equivalent airspeeds. $C_{L_\alpha}^{W}$ is the lift-curve slope of the wing alone, which the rule allows when the tail gust load is treated as a separate case. $W/S$ is the wing loading at the weight of each load case. For the example,

:::{math}
\mu = \frac{2 \times 112.3}{1.225 \times 0.224 \times 4.78 \times 9.81} = 17.46, \qquad K_g = \frac{0.88 \times 17.46}{5.3 + 17.46} = 0.675
:::

The rule uses the mean geometric chord, $S/b$ = 0.2196 m, where the example uses its mean aerodynamic chord, a little longer on a tapered wing. With $S/b$, $K_g$ would be 0.678, so the example's gust loads are about 0.5% low: slightly unconservative.

Notice the wing loading in the denominator of [](#eq-ld-gust). A low wing loading makes the same gust produce a large load factor.

**Certification gusts.** The rule asks for gusts of 50 ft/s (15.24 m/s) at $V_C$ and 25 ft/s (7.62 m/s) at $V_D$, up and down (FAA, 2016a, § 23.333(c)). At $V_C$ the up gust adds

:::{math}
\Delta n = \frac{0.675 \times 1.225 \times 15.24 \times 24 \times 4.78}{2 \times 112.3} = 6.44
:::

so the gust lines reach 7.44 and −5.44 at $V_C$. At $V_D$ the smaller gust gives 6.72 and −4.72. Between $V_C$ and $V_D$ the rule joins the two points with straight lines (FAA, 2016a, § 23.333(c)(2)(ii)).

These gust speeds were set for crewed airplanes with wing loadings many times larger, and they lie far outside the example's envelope. Even the ultimate load factor, 5.70, is below them. A gust cannot push the wing past its stall line, though. At $V_C$ the stall line is at

:::{math}
n_\text{stall} = \frac{352.80 \times 1.4}{112.3} = 4.40
:::

and the inverted one at −2.20, so the stall lines cap the cruise gusts above the limit load factor and below the ultimate load factor. At $V_D$ the stall line lies far above the gust, so nothing caps the 6.72, which is past the ultimate load factor. A small aircraft designed to the certification gusts would be much heavier than its maneuvers require.

**Operational gusts.** This course designs instead for the gusts of the flying field where the aircraft will fly; estimate yours from the wind and gust records near your field. The example assumes 4.5 m/s at $V_C$ and half of that, 2.25 m/s, at $V_D$. The same equation gives 2.90 and −0.90 at $V_C$, and 2.69 and −0.69 at $V_D$, inside the envelope at both speeds. Halving the gust at $V_D$ is a convention this course carries over from certification, not a property of the air: a gust at the field does not depend on how fast the aircraft flies. Held at 4.5 m/s, the gust at $V_D$ gives 4.38, above $n^+$.

Carrying the 4.5 m/s gust line past $V_C$ until it reaches $n^+$ gives the operational gust limit $V_{NO}$, the speed above which that gust would exceed the limit load factor. Solving [](#eq-ld-gust) for $V_E$ with $n - 1 = 2.8$:

:::{math}
V_{NO} = \frac{2 \times 112.3 \times 2.8}{0.675 \times 1.225 \times 4.5 \times 4.78} = 35.36\ \text{m/s}
:::

The example's $V_{NO}$ lies above its maximum level speed and below $V_{NE}$. Above $V_{NO}$ the aircraft is flown only in smooth air. Certification uses the same symbol for the maximum structural cruising speed, which may not exceed $V_C$ (FAA, 2016a, § 23.1505(b)); this course's $V_{NO}$ is a different speed, set by the gust of your own field.

**The lightest flying weight.** The gust load factor grows as the wing loading falls, so the gust check is repeated at the lightest weight the aircraft flies. Without its payload the example weighs 28.36 N ([page 8.6](mass-properties.md)), so $W/S = 28.36/0.314 = 90.32$ N/m², and

:::{math}
\mu = \frac{2 \times 90.32}{1.225 \times 0.224 \times 4.78 \times 9.81} = 14.04, \qquad K_g = \frac{0.88 \times 14.04}{5.3 + 14.04} = 0.639
:::

:::{math}
n = 1 + \frac{0.639 \times 1.225 \times 4.5 \times 24 \times 4.78}{2 \times 90.32} = 3.24, \qquad V_{NO} = \frac{2 \times 90.32 \times 2.8}{0.639 \times 1.225 \times 4.5 \times 4.78} = 30.04\ \text{m/s}
:::

This $V_{NO}$ lies below the maximum level speed of 34.1 m/s. Flown without its payload at full throttle in gusty air, the example can pass $n^+$: at $V_\text{max}$ the gust gives 4.18. Its wing still lifts less than it is sized for, $4.18 \times 28.36 = 118.5$ N against $3.8 \times 35.26 = 134.0$ N, but every item on board meets the higher load factor. For the example this is a caution: without the payload, fly below 30.04 m/s in gusty air.

### Step 5: the assembled envelope

{numref}`fig-ld-vn` assembles the envelope by the conventions of Assignment A8:

- a vertical at $V_D$ closing the envelope, and the inside shaded;
- the operational gust lines, $V_{NO}$, and the certification gust lines drawn over the envelope, the certification lines capped by the stall line at $V_C$;
- the design speeds named along the speed axis.

This course holds $n^-$ out to $V_D$. The normal-category rule lets it taper to zero between $V_C$ and $V_D$ (FAA, 2016a, § 23.333(b)(3)); holding it is conservative and simpler to draw.

:::{figure} figures/p81-vn-diagram.svg
:label: fig-ld-vn
:alt: A graph of load factor against equivalent airspeed from 0 to 46 m/s with the shaded envelope of the example, bounded by the stall lines, n plus equal to 3.8 from V A to V D, a vertical at V D, and n minus equal to minus 1.52; its corners are listed in the table below. Dotted extensions of the stall lines run just past V C, where filled squares mark the certification gusts capped by stall, the upper one labeled 4.40. Dashed certification gust lines run from n equal to 1 at zero speed to 7.44 and minus 5.44 at V C and on to 6.72 and minus 4.72 at V D, while the green operational gust lines stay inside the envelope and a dotted extension of the upper one meets n plus at a filled green dot labeled V N O equal to 35.36 m/s. Dotted verticals name V S, V A, V C, V max, V N E, and V D along the bottom.
:width: 85%

The V-n diagram of the example aircraft, computed. The operational gusts, 4.5 m/s at $V_C$ and 2.25 m/s at $V_D$, stay inside the envelope. The certification gusts, 15.24 m/s at $V_C$ and 7.62 m/s at $V_D$, set for airplanes of much higher wing loading, lie far outside it: at $V_C$ the stall lines cap them, at 4.40 and −2.20 (filled squares); at $V_D$ nothing does.
:::

{numref}`tbl-ld-vn` collects the corners and speeds.

:::{table} Corners and speeds of the V-n diagram of the example aircraft, at limit load.
:label: tbl-ld-vn

| Point | Equivalent airspeed, m/s | Load factor |
| --- | ---: | ---: |
| Stall, $V_S$ | 11.44 | 1 |
| Maneuvering speed, $V_A$ | 22.31 | 3.8 |
| Design cruise speed, $V_C$ | 24 | 3.8 |
| Operational gust limit without payload, $V_{NO}$ | 30.04 | 3.8 |
| Operational gust limit, $V_{NO}$ | 35.36 | 3.8 |
| Never-exceed speed, $V_{NE}$ | 38.36 | 3.8 |
| Dive speed, $V_D$ | 42.625 | 3.8 and −1.52 |
| Inverted maneuvering speed, $V_A^-$ | 19.95 | −1.52 |
| Inverted stall, $V_S^-$ | 16.18 | −1 |

:::

## Which corner loads which member

Each point of the envelope is a load case. Each member is sized by the point of the envelope, the control deflection, or the landing that loads it hardest ({numref}`tbl-ld-corners`).

:::{table} The load case that sizes each member of the example aircraft, and the page that checks it.
:label: tbl-ld-corners

| Member | Load case | What it causes | Page |
| --- | --- | --- | --- |
| Wing spar | the pull-up at $n^+$ at $V_D$ | bending with the largest wing lift, and the largest torsion | [8.2](wing-and-tail.md) |
| Horizontal tail spar | full elevator from level flight at $V_A$, $V_C$, and $V_D$ | bending | [8.2](wing-and-tail.md) |
| Fin spar and tailcone | full rudder at $V_D$ | bending; torsion, shear, and lateral bending of the tailcone | [8.2](wing-and-tail.md) |
| Landing gear | hard landing | bending of the legs | [8.3](landing-gear.md) |
| Keel and joints | full elevator at $V_D$ (the checked maneuver, at 1 g), the pull-up at $n^+$ at $V_D$, and the hard landings on three wheels and with the nose wheel clear | bending and shear, joint loads | [8.4](fuselage-and-margins.md) |
| Mounts of mass items | $n^+$ and $n^-$ | inertia loads | [7.1](../chapter-7/avionics-and-placement.md) |

:::

A common view is that the corner at $V_A$ governs the wing, because it combines the highest load factor with the stall. Along the $n^+$ line the load factor is the same, but the balance load, a download on the tail, grows with $q$, so the wing lift, and with it the bending, is largest at $V_D$ ([page 8.2](wing-and-tail.md)). Torsion is largest at $V_D$ too, so $V_D$ governs. The negative limit loads the wing in reverse. It rarely sizes a spar, but check that your mounts and your covering can take a load in that direction. [Page 7.1](../chapter-7/avionics-and-placement.md) checked the avionics mounts with an assumed load factor larger than $n^+$, so those checks stand, for the gust at the lightest flying weight as well.

:::{admonition} Your RFP
:class: rfp

Assignment A8 applies the methods on this page.

- Draw the load path of your aircraft. Does every load end in a member or a joint that your report checks?
- Which shells or coverings of your aircraft carry load, and how do you check them?
- What positive and negative limit load factors do you adopt, and why do they suit the way your aircraft will be flown?
- What inverted maximum lift coefficient do you use, and where does it come from?
- What are your $V_S$, $V_A$, $V_C$, $V_D$, and $V_{NE}$? Is your maximum level speed safely below $V_D$, and at what speed does each of your servos reach zero torque margin?
- What operational gust do you assume at your flying field? Where does its line meet $n^+$ at your takeoff weight and at your lightest flying weight, and how do those speeds compare with your maximum level speed?
- Which point of your envelope loads each primary member?
:::

:::{important} Summary
- Trace every load through checked joints to a checked member; loads are stated at limit load and members checked at ultimate load, 1.5 times limit, where a margin of safety of zero or more passes.
- The V-n diagram, in equivalent airspeed, is built from the stall lines, $n^+$ from the certification formula with its cap of 3.8 and a floor of 2.5, $n^- = -0.4\,n^+$, $V_A$, $V_C$, $V_D = 1.25 \max(V_C, V_\text{max})$, and $V_{NE} = 0.9\,V_D$, with the gust lines checked at the takeoff weight and at the lightest flying weight.
- Bending of the wing follows $n$ and the balance load, and torsion follows $q$, so the wing is loaded most at $n^+$ at $V_D$, and the tails and the fuselage by full control deflection at $V_D$; the hard landing loads the gear and sets the largest fuselage shear.
:::

:::{exercise} For discussion
:label: ex-loads-vn

1. Two aircraft have the same wing, the same airfoil, and the same speeds, but one weighs twice as much. By what factor does its gust increment at $V_C$ change once the change of $K_g$ with the mass ratio is included? Use [](#eq-ld-gust).
2. A team sets $V_D = 1.25\,V_C$ although its maximum level speed is above $1.25\,V_C$. What does the pilot risk at full throttle, and which members are most affected?
3. The certification gust at $V_C$ is capped by the stall line in the example. Would it still be capped if the wing loading were twice as large? Use [](#eq-ld-stall) and [](#eq-ld-gust).
4. Your flying field sits well above sea level. Does the stall speed in equivalent airspeed change? Does the speed over the ground at touchdown change?
5. The analysis of the example gives the front fuselage shell no load away from the wing mount and the gear plates. Name one way a builder could make it carry load elsewhere without anyone checking it, and what could go wrong.
:::

## References

- Federal Aviation Administration. (2016a). *Airworthiness Standards: Normal, Utility, Acrobatic, and Commuter Category Airplanes*, 14 CFR Part 23, §§ 23.333, 23.335, 23.337, 23.341, and 23.1505.
- Federal Aviation Administration. (2016b). *Airworthiness Standards: Transport Category Airplanes*, 14 CFR Part 25, § 25.337.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics.

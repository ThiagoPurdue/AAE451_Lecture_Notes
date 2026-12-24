---
title: "8.1 The load path and the V-n diagram"
short_title: 8.1 Loads and the V-n diagram
---

Chapters 5 through 7 established the geometry, propulsion system, and internal component layout of the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft). Before flight testing, we must verify that the airframe can withstand flight and landing loads without failing or deflecting excessively. This page defines those loads by tracing each load from its point of application to where it reacts into the structure, then constructing the {term}`V-n diagram` of {term}`equivalent airspeeds <Equivalent airspeed>` and {term}`load factors <Load factor>` that the structure must sustain. [Page 8.2](wing-and-tail.md) uses this diagram to size the wing and tail {term}`spars <Spar>`.

:::{note} Key takeaways
- Structural design addresses three questions in sequence: what loads act on the aircraft, which structural members and joints carry them, and whether each member is strong and stiff enough.
- Design loads are defined at limit load, the maximum load expected in service. Strength is verified at ultimate load (1.5 times limit load), and every margin of safety in this chapter is evaluated at ultimate load.
- The V-n diagram bounds load factor versus equivalent airspeed using stall lines, limit load factors, and dive speed, with gust lines overlaid and checked at both takeoff weight and minimum flying weight.
- Different envelope corners govern different components: high load factors drive wing bending, whereas high dynamic pressure drives wing torsion as well as tail and fuselage loads.
:::

## The role of structural design

Structural design answers three sequential questions, each building on the last:

1. **Loads.** Determine the aerodynamic, inertial, and ground loads acting on the aircraft at the most severe points of the flight envelope and at touchdown (covered here and on [page 8.3](landing-gear.md)).
2. **Load path.** Trace which structural members and joints transfer each load until it is balanced by opposing loads.
3. **Sizing.** Verify that every member has sufficient strength at {term}`ultimate load` and adequate stiffness at {term}`limit load`, selecting the lightest cross-section meeting both criteria. Pages 8.2 through 8.4 size primary members, [page 8.4](fuselage-and-margins.md) compiles all margins of safety, [page 8.5](shear-flow.md) covers thin-walled closed sections, and [page 8.6](mass-properties.md) develops the mass properties used by the load calculations.

## The load path

In flight, the aircraft has no external support: wing lift is balanced by the weight and inertia of onboard components together with aerodynamic tail loads, all reacting through the fuselage beam. On the ground, landing-gear reactions replace wing lift.

:::{prf:definition} Load path
:label: def-load-path

The **load path** is the chain of structural members and joints that transfers an applied load from its origin to the point where opposing loads balance it.
:::

{numref}`fig-ld-path` traces the four primary load sources in the example aircraft:

- **Wing aerodynamic loads.** Air pressure acts on the skin, transfers into the {term}`ribs <Rib>` or foam core, and feeds into the main spar, which carries it to the root. The wing attachment (two nylon bolts in the example) transfers these forces into the fuselage.
- **Tail aerodynamic loads.** Tail spars collect horizontal and vertical tail loads. The horizontal tail passes through a slot in the tailcone (the fuselage shell aft of the wing), and bonded joints along that slot and at the fin root transfer loads into the tailcone.
- **Inertial loads from mass items.** During a maneuver at load factor $n$, each component of mass $m$ applies an {term}`inertia load` $n m g$ to its mount (as applied to avionics mounts on [page 7.1](../chapter-7/avionics-and-placement.md)). Trays, straps, and fasteners carry these loads into the fuselage.
- **Touchdown ground loads.** Wheels and gear legs transmit ground impact reactions into the main-gear mounting plates and nose-gear block.

:::{figure} figures/p81-load-path.svg
:label: fig-ld-path
:alt: A flow diagram in four rows with the column headings source of load, member that carries it, joint, and fuselage beam. The rows are air on the wing, air on the tails, mass items, and the ground at touchdown, each with the member and the joint the text lists. An arrow runs along each row from source to member to joint. Every row ends in one tall shaded box on the right, the keel and fuselage shell, the beam where every path meets.
:width: 90%

Schematic {term}`load path` for the example aircraft. Aerodynamic, inertial, and ground loads all terminate in the fuselage beam, which resists their combined forces and moments.
:::

The fuselage sits in equilibrium under all four load sources simultaneously. During a pull-up, upward wing lift acts near mid-fuselage while nose-component inertia (motor and battery) and downward tail {term}`balance load` pull down at the ends, bending the fuselage like a beam supported near its center and loaded at both tips ([page 8.4](fuselage-and-margins.md)).

Two practical design rules follow directly from tracing load paths:

- **Every load must terminate in an analyzed structural member.** As emphasized in Chapter 7, bonding a servo or heavy item to unsupported skin leaves an unverified load path. Trace every major mass item to the {term}`keel` or a structural {term}`frame` before sizing components.
- **Check joints as rigorously as primary members.** A strong spar attached to a weak mount fails at the joint. [Page 8.4](fuselage-and-margins.md) checks the wing bolts, tail-slot bond lines, and main-gear mounting plates.

## The structure at this stage

At preliminary design, we idealize the primary airframe into simple structural members amenable to hand analysis ({numref}`fig-ld-structure`):

- a single main wing spar (round carbon tube along the quarter-chord line);
- a single spar in each tail surface;
- a fuselage keel (spruce strip recessed along the bottom of the fuselage from firewall to tail);
- music-wire landing gear legs.

Coverings and skins are credited as load-bearing structure only when explicitly designed and analyzed as such. In the example, wing film and the forward fuselage shell maintain aerodynamic contour and are assumed to carry no structural load, which is conservative for the primary members. Over the short load path connecting the wing mount and main-gear plates down to the keel, the forward fuselage shell and frames do carry local loads; although not checked in the example, your team should verify those local paths (and any covering that later takes load). One shell in the example is explicitly structural: the balsa tailcone provides the sole torsional load path from the vertical fin into the fuselage and is analyzed on [page 8.2](wing-and-tail.md), with thin-walled shear and torsion theory detailed on [page 8.5](shear-flow.md).

:::{figure} figures/p81-structure.svg
:label: fig-ld-structure
:alt: A side view of the example aircraft to scale, nose to the left, with the fuselage shell drawn as a thin gray outline. The members that carry load are drawn heavy: the rear fuselage shell from the wing trailing edge to the tail, the fin spar, the gear legs, and a dark strip for the keel along the bottom of the fuselage from the firewall to near the tail. The wing spar and the horizontal tail spar appear end on as black dots inside their sections, with the horizontal tail on the fuselage centerline. A gray label marks the front fuselage shell, which holds the shape.
:width: 90%

Scale side view of the idealized primary structure of the example aircraft (spar markers enlarged): main wing spar, two tail spars, fuselage keel, landing-gear legs, and structural balsa tailcone.
:::

## Limit and ultimate loads

Structural loads are evaluated at two distinct levels:

:::{prf:definition} Limit load and ultimate load
:label: def-limit-ultimate

**Limit load** is the maximum load expected in service, corresponding to the boundary of the V-n diagram (defined below) or the most severe design landing. The structure must withstand limit loads without permanent deformation.

**Ultimate load** equals the limit load multiplied by the {term}`factor of safety` (1.5 in this course, matching civil aircraft certification). The structure must withstand ultimate loads without failure.
:::

The 1.5 safety factor accounts for material strength scatter, modeling approximations, and fabrication variability; never reduce it to make a marginal component pass.

Every strength check in this chapter compares ultimate stress against material allowable stress using the {term}`margin of safety`:

:::{math}
:label: eq-ld-ms
\text{M.S.} = \frac{\sigma_\text{allow}}{FS\, \sigma_\text{limit}} - 1 \ge 0
:::

where $\sigma_\text{limit}$ is the stress at limit load and $FS$ = 1.5. A margin of 0.00 means the member carries ultimate load with zero reserve; a margin of +0.10 provides 10% reserve above ultimate load (not above limit load). Stiffness is checked separately at limit load, such as the wingtip deflection limit on [page 8.2](wing-and-tail.md).

## Equivalent airspeed

Aerodynamic forces scale with dynamic pressure $q = \frac{1}{2}\rho V^2$ rather than true airspeed alone, so flying at the same true airspeed at a higher-elevation airfield produces lower aerodynamic loads. Plotting the flight envelope against equivalent airspeed makes a single diagram valid across altitudes.

:::{prf:definition} Equivalent airspeed
:label: def-eas

**Equivalent airspeed** $V_E$ is the sea-level airspeed (at standard density $\rho_0$) producing the same dynamic pressure as true airspeed $V$ at ambient density $\rho$:

$$
V_E = V \sqrt{\frac{\rho}{\rho_0}}, \qquad q = \tfrac{1}{2}\rho V^2 = \tfrac{1}{2}\rho_0 V_E^2
$$
:::

Because pitot-static airspeed sensors measure dynamic pressure, they read close to equivalent airspeed at low Mach numbers. For the example aircraft operating near sea level ($\rho$ = 1.225 kg/m³), equivalent and true airspeeds are identical.

## The V-n diagram

:::{prf:definition} V-n diagram
:label: def-vn

The **V-n diagram** plots load factor $n$ versus equivalent airspeed $V_E$, enclosing every combination the structure must withstand at limit load. The enclosed region is the **flight envelope** (or maneuver envelope), bounded by positive and negative stall lines, limit load factors, and dive speed.
:::

We construct the diagram following small-airplane certification standards (Federal Aviation Administration [FAA], 2016a; Raymer, 2018), adapted for small uncrewed aircraft. The construction proceeds in five steps ({numref}`fig-ld-steps` shows steps 1 through 4 and {numref}`fig-ld-vn` shows the completed diagram) using the inputs in {numref}`tbl-ld-inputs`.

:::{table} V-n diagram inputs for the example aircraft (inverted maximum lift coefficient and operational gust speeds are illustrative assumptions).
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

The V-n diagram and the wing and tail analyses on [page 8.2](wing-and-tail.md) use the conceptual takeoff weight from page 3.3. The component mass buildup on [page 8.6](mass-properties.md) supplies weights for the fuselage and gear analyses as well as the minimum-weight gust check below.

:::{figure} figures/p81-vn-steps.svg
:label: fig-ld-steps
:alt: Four graphs of load factor against equivalent airspeed from 0 to 46 m/s, on the same scales. Panel 1 draws the stall lines from V S and V S minus, dotted where the load factor is below 1 in magnitude; panel 2 adds the limit load factors n plus and n minus as level lines from the stall lines. Panel 3 closes them with a vertical at V D and marks V A, V C, V max, V N E, and V D with dotted verticals. Panel 4 adds the dashed certification gust lines, which bend at V C and lie far outside the envelope, and the green dash-dot-dot operational gust lines, which stay inside it.
:width: 90%

First four construction steps of the example V-n diagram. Each panel highlights its new additions in black over prior lines in gray; panel 4 overlays certification gust lines (steel, dashed) outside the envelope and operational gust lines (green) inside it.
:::

### Step 1: the stall lines

At equivalent airspeed $V_E$, maximum available wing lift is $q S C_{L_\text{max}}$, giving the parabolic stall boundary

:::{math}
:label: eq-ld-stall
n_\text{stall} = \frac{q\, C_{L_\text{max}}}{W/S} = \frac{\rho_0 V_E^2\, C_{L_\text{max}}}{2\, W/S}
:::

Inverted flight produces a downward parabola governed by $C_{L_\text{min}}$, the most negative lift coefficient prior to inverted stall. Cambered airfoils achieve lower maximum lift inverted than upright; obtain $C_{L_\text{min}}$ from negative-angle-of-attack section data adjusted for finite wing aspect ratio ([page 5.1](../chapter-5/wing-design.md)).

Setting $|n| = 1$ yields upright and inverted stall speeds:

:::{math}
V_S = \sqrt{\frac{2 \times 112.3}{1.225 \times 1.4}} = 11.44\ \text{m/s}, \qquad V_S^- = \sqrt{\frac{2 \times 112.3}{1.225 \times 0.7}} = 16.18\ \text{m/s}
:::

Only the portions where $|n| \ge 1$ bound level flight, so vertical lines drop from the stall curves to the horizontal axis at $V_S$ and $V_S^-$ to close the left edge of the envelope.

### Step 2: the limit load factors

Normal-category certification rules (FAA, 2016a, § 23.337(a)(1)) set a minimum positive limit load factor of

:::{math}
:label: eq-ld-nfar
n^+ = 2.1 + \frac{24{,}000}{W + 10{,}000}
:::

with design takeoff weight $W$ in pounds, capped at 3.8, while transport-category rules enforce a minimum floor of 2.5 (FAA, 2016b, § 25.337(b)). In this course, we use this relation with the 3.8 cap and 2.5 floor. For the example aircraft, $W = 35.26/4.448 = 7.927$ lb, giving

:::{math}
n^+ = 2.1 + \frac{24{,}000}{7.927 + 10{,}000} = 4.498
:::

Because any small uncrewed aircraft yields a value above 3.8, the cap governs: $n^+$ = 3.8. The negative limit load factor is $-0.4\,n^+$ (FAA, 2016a, § 23.337(b)), giving $n^-$ = −0.4 × 3.8 = −1.52.

Selecting $n^+$ establishes the operational maneuver limit. Above maneuvering speed, the stall boundary lies well above 3.8, meaning an abrupt control input could exceed limit load unless prevented by pilot discipline, mechanical elevator stops, or flight-controller load-factor limiting. Because the regulation sets a minimum rather than a ceiling, raise $n^+$ above 3.8 (with written justification) if your mission or pilot requires harder maneuvers; otherwise, limit elevator travel or configure a controller load-factor cap. Certification permits values below the formula only when aircraft design features physically prevent exceeding the limit in flight (FAA, 2016a, § 23.337(c)).

At ultimate load ($FS = 1.5$), the load factors are $1.5 \times 3.8 = 5.70$ upright and −2.28 inverted.

### Step 3: the design speeds

Four characteristic airspeeds complete the maneuver boundary:

- **{term}`Maneuvering speed` $V_A$.** The speed where the upright stall parabola intersects $n^+$. Below $V_A$, the wing stalls before reaching limit load, preventing structural overload from a full pull-up; above $V_A$, full elevator can exceed $n^+$.
- **Design cruise speed $V_C$.** The nominal cruise speed from [Chapter 2](../chapter-2/design-point.md) (24 m/s).
- **Dive speed $V_D$.** The maximum structural design speed. Certification requires $V_D \ge 1.25\,V_C$ (FAA, 2016a, § 23.335(b)(1)); because small electric aircraft often achieve level speeds exceeding $V_C$, this course defines $V_D = 1.25 \max(V_C, V_\text{max})$.
- **{term}`Never-exceed speed` $V_{NE}$.** The maximum operational speed the pilot must not exceed, capped at $0.9\,V_D$ (FAA, 2016a, § 23.1505(a)). Setting $V_{NE} = 0.9\,V_D$ preserves margin to recover from an upset before reaching $V_D$.

Equating [](#eq-ld-stall) to $n^+$ yields $V_A = V_S\sqrt{n^+}$:

:::{math}
V_A = \sqrt{\frac{2 \times 3.8 \times 112.3}{1.225 \times 1.4}} = 22.31\ \text{m/s}
:::

On the negative side, the inverted stall parabola intersects $n^-$ at $V_A^-$ = 19.95 m/s. Dynamic pressure at $V_A$ is $q_A = n^+ (W/S)/C_{L_\text{max}}$:

:::{math}
q_A = \frac{3.8 \times 112.3}{1.4} = 304.81\ \text{Pa}
:::

For dive speed, $1.25 \times 24 = 30$ m/s would fall below the 34.1 m/s maximum level speed, allowing the aircraft to exceed $V_D$ in level full-throttle flight. Maximum level speed governs:

:::{math}
V_D = 1.25 \times 34.1 = 42.625\ \text{m/s}, \qquad V_{NE} = 0.9 \times 42.625 = 38.36\ \text{m/s}
:::

Corresponding dynamic pressures at cruise and dive speed are

:::{math}
q_C = \frac{1}{2} \times 1.225 \times 24^2 = 352.80\ \text{Pa}, \qquad q_D = \frac{1}{2} \times 1.225 \times 42.625^2 = 1{,}112.85\ \text{Pa}
:::

Because $q_D$ exceeds $3\,q_C$, tail aerodynamic loads and wing pitching moments grow by more than a factor of three between cruise and dive speed.

Control-surface actuation should be cross-checked against these speeds. On [page 7.2](../chapter-7/servos-and-linkages.md), servo torque margins dropped to zero at 38.3 m/s (aileron), 36.5 m/s (elevator), and 40.0 m/s (rudder): all below $V_D$, with aileron and elevator also below $V_{NE}$. Above those speeds, servos can hold full deflection only by eating into their safety factor, and the elevator servo stalls near 44.5 m/s. Sizing the horizontal tail for full elevator at $V_D$ ([page 8.2](wing-and-tail.md)) is structurally conservative, while the elevator servo itself calls for one of the page 7.2 remedies: a higher-torque servo, higher mechanical advantage, or speed-scheduled travel limits.

### Step 4: the gust lines

Encountering a sharp-edged vertical gust $U$ at airspeed $V$ increases wing angle of attack by roughly $U/V$, adding lift $\frac{1}{2}\rho V^2 S\, C_{L_\alpha}^{W}\, U/V$ and shifting load factor in proportion to $V U$. Because real gusts develop over a finite distance and the aircraft begins plunging before peak gust velocity arrives, certification applies the {term}`gust alleviation factor` $K_g$ (FAA, 2016a, § 23.341(c)):

:::{math}
:label: eq-ld-gust
n = 1 \pm \frac{K_g\, \rho_0\, U\, V_E\, C_{L_\alpha}^{W}}{2\, W/S}, \qquad K_g = \frac{0.88\,\mu}{5.3 + \mu}, \qquad \mu = \frac{2\, W/S}{\rho\, \bar c\, C_{L_\alpha}^{W}\, g}
:::

where $\mu$ is aircraft mass ratio, $U$ and $V_E$ are equivalent airspeeds, $C_{L_\alpha}^{W}$ is the wing-alone lift-curve slope (permitted when tail gusts are analyzed separately), and $W/S$ is the wing loading for the load case being checked. For the example aircraft at takeoff weight:

:::{math}
\mu = \frac{2 \times 112.3}{1.225 \times 0.224 \times 4.78 \times 9.81} = 17.46, \qquad K_g = \frac{0.88 \times 17.46}{5.3 + 17.46} = 0.675
:::

Note that the regulation uses mean geometric chord ($S/b$ = 0.2196 m) rather than mean aerodynamic chord (slightly longer on a tapered wing). Using $S/b$ gives $K_g = 0.678$, making the example gust increments about 0.5% lower (slightly unconservative).

Because $W/S$ sits in the denominator of [](#eq-ld-gust), low wing loading amplifies gust load factors.

**Certification gusts.** Part 23 specifies vertical gusts of 50 ft/s (15.24 m/s) at $V_C$ and 25 ft/s (7.62 m/s) at $V_D$, upward and downward (FAA, 2016a, § 23.333(c)). At $V_C$, the upward gust increment is

:::{math}
\Delta n = \frac{0.675 \times 1.225 \times 15.24 \times 24 \times 4.78}{2 \times 112.3} = 6.44
:::

giving gust load factors of 7.44 and −5.44 at $V_C$, and 6.72 and −4.72 at $V_D$, connected by straight segments between $V_C$ and $V_D$ (FAA, 2016a, § 23.333(c)(2)(ii)).

Because these gust velocities were established for crewed aircraft with much higher wing loadings, they fall far outside the example maneuver envelope and even exceed the ultimate load factor (5.70). However, a gust cannot drive wing lift past stall. At $V_C$, the stall boundary reaches

:::{math}
n_\text{stall} = \frac{352.80 \times 1.4}{112.3} = 4.40
:::

upright and −2.20 inverted, capping cruise gusts between limit and ultimate load. At $V_D$, the stall line lies well above 6.72, leaving the gust uncapped beyond ultimate load. Designing a small uncrewed aircraft to crewed certification gusts would impose severe structural weight penalties far beyond maneuver needs.

**Operational gusts.** Instead, this course evaluates realistic gusts expected at the flying field, estimated from local wind records. Using illustrative gusts of 4.5 m/s at $V_C$ and 2.25 m/s at $V_D$, [](#eq-ld-gust) gives 2.90 and −0.90 at $V_C$, and 2.69 and −0.69 at $V_D$, remaining inside the maneuver envelope at both speeds. Halving the gust at $V_D$ follows certification convention rather than atmospheric physics, since field gusts do not depend on airspeed; holding 4.5 m/s out to $V_D$ would reach 4.38, exceeding $n^+$.

Extending the 4.5 m/s gust line past $V_C$ until it intersects $n^+$ defines the operational gust speed limit $V_{NO}$, above which that gust exceeds limit load. Solving [](#eq-ld-gust) for $V_E$ at $n - 1 = 2.8$ yields

:::{math}
V_{NO} = \frac{2 \times 112.3 \times 2.8}{0.675 \times 1.225 \times 4.5 \times 4.78} = 35.36\ \text{m/s}
:::

For the loaded example, $V_{NO}$ sits between $V_\text{max}$ and $V_{NE}$, restricting flight above $V_{NO}$ to smooth air. While Part 23 uses the symbol $V_{NO}$ for maximum structural cruising speed capped at $V_C$ (FAA, 2016a, § 23.1505(b)), here it denotes the field-gust limit speed.

**Minimum flying weight.** Because gust load factors increase as wing loading decreases, repeat the gust check at minimum flying weight. Without payload, the example weighs 28.36 N ([page 8.6](mass-properties.md)), giving $W/S = 28.36/0.314 = 90.32$ N/m² and

:::{math}
\mu = \frac{2 \times 90.32}{1.225 \times 0.224 \times 4.78 \times 9.81} = 14.04, \qquad K_g = \frac{0.88 \times 14.04}{5.3 + 14.04} = 0.639
:::

:::{math}
n = 1 + \frac{0.639 \times 1.225 \times 4.5 \times 24 \times 4.78}{2 \times 90.32} = 3.24, \qquad V_{NO} = \frac{2 \times 90.32 \times 2.8}{0.639 \times 1.225 \times 4.5 \times 4.78} = 30.04\ \text{m/s}
:::

At minimum weight, $V_{NO}$ drops below the 34.1 m/s maximum level speed, so full-throttle flight in gusty air without payload can reach 4.18 g. Although total wing lift remains below the sized takeoff value ($4.18 \times 28.36 = 118.5$ N vs. $3.8 \times 35.26 = 134.0$ N), every onboard component mount experiences the higher load factor, creating an operational restriction: fly below 30.04 m/s in gusty conditions when unloaded.

### Step 5: the assembled envelope

{numref}`fig-ld-vn` presents the complete V-n diagram following Assignment A8 conventions:

- a shaded maneuver envelope closed vertically at $V_D$;
- operational gust lines, $V_{NO}$, and certification gust lines overlaid (with certification gusts capped by stall at $V_C$);
- characteristic design speeds labeled along the airspeed axis.

Although Part 23 allows $n^-$ to taper to zero between $V_C$ and $V_D$ (FAA, 2016a, § 23.333(b)(3)), holding $n^-$ constant to $V_D$ is both conservative and simpler to construct.

:::{figure} figures/p81-vn-diagram.svg
:label: fig-ld-vn
:alt: A graph of load factor against equivalent airspeed from 0 to 46 m/s with the shaded envelope of the example, bounded by the stall lines, n plus equal to 3.8 from V A to V D, a vertical at V D, and n minus equal to minus 1.52; its corners are listed in the table below. Dotted extensions of the stall lines run just past V C, where filled squares mark the certification gusts capped by stall, the upper one labeled 4.40. Dashed certification gust lines run from n equal to 1 at zero speed to 7.44 and minus 5.44 at V C and on to 6.72 and minus 4.72 at V D, while the green operational gust lines stay inside the envelope and a dotted extension of the upper one meets n plus at a filled green dot labeled V N O equal to 35.36 m/s. Dotted verticals name V S, V A, V C, V max, V N E, and V D along the bottom.
:width: 85%

Completed V-n diagram for the example aircraft. Operational gusts (4.5 m/s at $V_C$, 2.25 m/s at $V_D$) remain inside the envelope, whereas Part 23 certification gusts (15.24 m/s at $V_C$, 7.62 m/s at $V_D$) lie far outside, capped by stall at $V_C$ (4.40 and −2.20, filled squares) and uncapped at $V_D$.
:::

{numref}`tbl-ld-vn` summarizes all envelope corners and characteristic speeds.

:::{table} Limit-load corners and characteristic speeds of the example V-n diagram.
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

## Choosing the limit load factor

The formula of step 2 gives the least value that a rule accepts for a crewed airplane. The value you design to is your decision, and it has a cost: the bending moment of the wing grows with $n^+$, and at the same depth so does the mass of the spar. {numref}`tbl-ld-choice` compares three values for the survey aircraft. The bank angle is the one of a level turn, $\phi = \arccos(1/n^+)$, and the gust is the one that brings the aircraft to $n^+$ at $V_C$, from [](#eq-ld-gust) solved for $U$.

:::{table} What a limit load factor allows the survey aircraft to do at takeoff weight, and what it costs.
:label: tbl-ld-choice

| $n^+$ | $V_A$ (m/s) | Bank angle in a level turn (°) | Gust at $V_C$ (m/s) | Spar mass relative to 3.8 |
| ---: | ---: | ---: | ---: | ---: |
| 2.8 | 19.15 | 69 | 4.3 | 0.74 |
| 3.8 | 22.31 | 75 | 6.6 | 1.00 |
| 5.0 | 25.59 | 78 | 9.5 | 1.32 |

:::

The choice depends on the gust, because all three values allow a steeper turn than this aircraft needs. With 2.8, a gust of 4.3 m/s at cruise already uses the whole limit, and the flying field of the example expects 4.5 m/s. With 5.0, the spar is a third heavier and protects against a gust that would keep the aircraft on the ground.

**Pull-up or gust.** Both load factors at a given airspeed grow when the wing loading falls, for different reasons:

- In a pull-up at $C_{L_\text{max}}$, the wing gives its largest lift, $q\,S\,C_{L_\text{max}}$, whatever the weight is. The load factor is that lift over the weight, $q\,C_{L_\text{max}}/(W/S)$. At 24 m/s, going from 112.3 to 80 N/m² raises it from 4.40 to 6.17, a factor of 1.40.
- A gust adds a lift proportional to $U\,V\,S$. The increment of the load factor is that lift over the weight. For the operational gust of 4.5 m/s at 24 m/s, the same change raises it from 1.90 to 2.44, a factor of 1.28. The factor is smaller because a lighter aircraft follows the gust sooner, which is what $K_g$ describes.

The pilot or the flight controller can limit a pull-up, but nobody can limit a gust. A large wing for a low stall speed therefore gives an aircraft that responds more to the wind, and it needs a higher $n^+$ or a lower speed in rough air.

## Which corner loads which member

Each envelope corner, control deflection, or touchdown condition defines a structural load case, and each component is sized by whichever case generates its highest loads ({numref}`tbl-ld-corners`).

:::{table} Governing load cases for each primary structural member of the example aircraft.
:label: tbl-ld-corners

| Member | Governing load case | Primary loading | Page |
| --- | --- | --- | --- |
| Wing spar | pull-up at $n^+$ and $V_D$ | maximum wing lift (bending) and maximum torsion | [8.2](wing-and-tail.md) |
| Horizontal tail spar | full elevator from level flight at $V_A$, $V_C$, and $V_D$ | bending | [8.2](wing-and-tail.md) |
| Fin spar and tailcone | full rudder at $V_D$ | fin bending; tailcone torsion, shear, and lateral bending | [8.2](wing-and-tail.md) |
| Landing gear | hard landing | gear-leg bending | [8.3](landing-gear.md) |
| Keel and joints | full elevator at $V_D$ (checked maneuver at 1 g), pull-up at $n^+$ and $V_D$, and hard landings (three-point and main-gear-only) | fuselage bending, shear, and joint loads | [8.4](fuselage-and-margins.md) |
| Mass-item mounts | $n^+$ and $n^-$ | inertial loads | [7.1](../chapter-7/avionics-and-placement.md) |

:::

A common misconception is that the $V_A$ corner always governs wing bending because it pairs $n^+$ with stall. Along the constant-$n^+$ boundary, however, the downward tail balance load increases with $q$, raising required wing lift and root bending moment at $V_D$ ([page 8.2](wing-and-tail.md)). Wing torsion also peaks at $V_D$, so the $V_D$ corner governs both bending and torsion. Negative load factors rarely size a symmetric spar, though mounts and wing skins should still be checked for reverse loading. Because [page 7.1](../chapter-7/avionics-and-placement.md) sized avionics mounts using an assumed load factor exceeding both $n^+$ and the unloaded gust factor, those mount checks remain valid.

:::{admonition} Your RFP
:class: rfp

Assignment A8 applies the methods on this page:

- Diagram the load paths of your aircraft. Does every load terminate in a checked structural member or joint?
- Which skins or shells carry structural load in your design, and how are they analyzed?
- What positive and negative limit load factors do you select, which gust and which maneuver do they cover, and what does the next higher value cost in spar mass?
- What inverted maximum lift coefficient do you use, and what is its source?
- Compute $V_S$, $V_A$, $V_C$, $V_D$, and $V_{NE}$. Does your maximum level speed stay safely below $V_D$, and at what airspeed does each servo reach zero torque margin?
- What operational field gust do you assume? Where does the gust line cross $n^+$ at takeoff weight and at minimum flying weight, and how do those speeds compare with $V_\text{max}$?
- Identify which flight-envelope corner or landing case governs each primary structural member.
:::

:::{important} Summary
- Trace every load through checked joints to a checked primary member; specify loads at limit load and verify strength at ultimate load ($1.5\times$ limit) with $\text{M.S.} \ge 0$.
- Construct the V-n diagram in equivalent airspeed from stall boundaries, $n^+$ (certification formula with 3.8 cap and 2.5 floor), $n^- = -0.4\,n^+$, $V_A$, $V_C$, $V_D = 1.25 \max(V_C, V_\text{max})$, and $V_{NE} = 0.9\,V_D$, checking gusts at both takeoff and minimum flying weights.
- The limit load factor is a decision: a higher value covers a stronger gust and a harder maneuver, and the mass of the spar grows in proportion. A lower wing loading raises both the pull-up and the gust load factor at a given airspeed.
- Wing bending scales with $n$ and tail balance load while torsion scales with $q$, making $n^+$ at $V_D$ critical for the wing; full control deflections at $V_D$ govern the tails and fuselage bending, while hard landing governs gear loads and peak fuselage shear.
:::

:::{exercise} For discussion
:label: ex-loads-vn

1. Two aircraft share the same wing geometry, airfoil, and speeds, but one weighs twice as much as the other. Using [](#eq-ld-gust), by what factor does its gust load-factor increment at $V_C$ change once the mass-ratio effect on $K_g$ is included?
2. A team sets $V_D = 1.25\,V_C$ even though its maximum level speed exceeds $1.25\,V_C$. What structural risk arises at full throttle, and which components are most affected?
3. In the example, stall caps the certification gust at $V_C$. Would stall still cap it if wing loading were doubled? Check with [](#eq-ld-stall) and [](#eq-ld-gust).
4. If your flying field sits well above sea level, does stall speed in equivalent airspeed change? Does touchdown ground speed change?
5. The example analysis assumes the forward fuselage shell carries no load away from the wing mount and gear plates. Describe one fabrication detail that could inadvertently route load into that shell without analysis, and explain the potential failure mode.
:::

## References

- Federal Aviation Administration. (2016a). *Airworthiness Standards: Normal, Utility, Acrobatic, and Commuter Category Airplanes*, 14 CFR Part 23, §§ 23.333, 23.335, 23.337, 23.341, and 23.1505.
- Federal Aviation Administration. (2016b). *Airworthiness Standards: Transport Category Airplanes*, 14 CFR Part 25, § 25.337.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics.

---
title: "7.1 The avionics and where they go"
short_title: 7.1 Avionics and placement
---

[Chapter 6](../chapter-6/propellers.md) sized the motor, propeller, and battery. To fly and collect data, the aircraft also requires a receiver for pilot commands, a flight controller, sensors, servos, and wiring, collectively called the {term}`avionics`. This page catalogs each component, assigns it a physical position in the airframe, and verifies every placement quantitatively. [Page 7.2](servos-and-linkages.md) sizes the servos and linkages, and [page 7.3](power-and-wiring.md) addresses power distribution and wiring.

:::{note} Key takeaways
- Every command and sensor signal routes through the flight controller; no receiver or sensor connects directly to a servo or another sensor.
- An avionics register records each component's mass, installed envelope, and coordinates relative to a single reference datum, citing manufacturer datasheets or layout drawings.
- Express every placement guideline as a quantitative check with a computed value, limit, and pass/fail result, and verify three-axis clearance between every pair of components.
- Every mounted component requires a defined fastener or bond, a continuous structural load path, and a positive margin of safety.
:::

## The control chain

This page starts with signal flow across the avionics suite. On the ground, the pilot moves the transmitter sticks, sending commands over a radio link to the airborne {term}`receiver`, which relays them to the {term}`flight controller`. Using its internal inertial sensors together with two external sensors, a Global Positioning System (GPS) unit for position and ground speed and a {term}`pitot probe` feeding an airspeed sensor, the flight controller computes target control-surface deflections and throttle commands. Each {term}`servo` converts its command into surface deflection through a mechanical linkage, while the {term}`speed controller` modulates motor power ({numref}`fig-av-chain`).

:::{figure} figures/p71-control-chain.svg
:label: fig-av-chain
:alt: A block diagram that reads from top to bottom. At the top, on the ground, is the transmitter in the hands of the pilot, and a dashed arrow, the radio link, crosses a dashed boundary down to the receiver in the aircraft. The receiver, the GPS unit, and the airspeed sensor fed by the pitot probe each have an arrow down to one wide box, the flight controller, which measures the motion of the aircraft and computes the commands. From the flight controller one arrow goes down to the four servos and their linkages and on to the ailerons, the elevator, and the rudder, and a second arrow goes to the speed controller and on to the motor and the propeller.
:width: 70%

Schematic signal-flow diagram. Every onboard signal enters or leaves the flight controller; the transmitter stays on the ground, and the dashed radio link is the only wireless connection.
:::

Neither the receiver nor the external sensors connect directly to servos or to one another. Routing all signals through the flight controller keeps the [page 7.3](power-and-wiring.md) wiring diagram clean and simplifies fault isolation during ground testing.

The same avionics suite also logs flight-test data. Because the RFP requires teams to record GPS altitude, ground speed, airspeed, accelerations, and turn and roll rates, poor sensor placement directly degrades your flight-test dataset.

## The register

Before laying out the fuselage and wings, compile an {term}`avionics register`: a master table recording each installed component's mass, installed dimensions, coordinates, and power rail.

The course supplies six core items listed in the RFP:

- 2.4 GHz transmitter
- 2.4 GHz receiver
- Pixhawk 6C flight controller and included cables
- Power module for Pixhawk
- GPS antenna
- Digital airspeed sensor

Throughout these notes, the GPS antenna is called the GPS unit. Your team supplies the servos, speed controller, and pitot probe (if not included in the kit). Because the transmitter stays on the ground, it is omitted from the aircraft register.

Source every mass and dimension directly from the manufacturer's datasheet or product specification page, and record the URL. Values taken from third-party resellers, analogous parts, or memory are only preliminary estimates; even a few grams of error across multiple components can shift the center of gravity noticeably on a small aircraft. Once hardware arrives, weigh and measure every component and update the register.

Datasheets list bare case dimensions, whereas layout planning requires installed envelopes. Account for connector plug lengths, cable bend radii, and servo mounting tabs; otherwise components will not fit where the layout places them. The example adds a representative 15 mm connector allowance at each end of the flight controller and 8 mm at each end of the power module:

:::{math}
L_\text{flight controller} = 84.8 + 2 \times 15 = 114.8\ \text{mm}
\qquad\qquad
L_\text{power module} = 25 + 2 \times 8 = 41\ \text{mm}
:::

Similarly, servo lengths include mounting tabs: 33 mm for the small servo (23 mm case) and 41 mm for the large servo (30 mm case).

{numref}`tbl-av-register` presents the complete register for the [example survey aircraft](../chapter-1/needs-and-conops.md#example-aircraft). Four entries use published Holybro specifications: the Pixhawk 6C flight controller, PM02 V3 power module, M9N GPS unit, and MS5525DSO airspeed sensor (Holybro, n.d.-a, n.d.-b, n.d.-c, n.d.-d). The receiver, speed controller, four servos, pitot probe, and all coordinates are representative values created for these notes. Always verify the exact revision of hardware you receive against its current datasheet.

:::{table} Avionics register for the example survey aircraft. Dimensions are length ($x$), width ($y$), and height ($z$); coordinates locate each component's box center in the reference datum below. Item numbers correspond to figure labels on this page.
:label: tbl-av-register

| No. | Item | Mass, g | Size, mm | $x$, m | $y$, m | $z$, m | Supply |
| ---: | --- | ---: | --- | ---: | ---: | ---: | --- |
| 1 | Speed controller | 48 | 55 × 27 × 12 | 0.092 | 0 | −0.034 | battery supply |
| 2 | Power module | 20 | 41 × 25 × 10 | 0.150 | 0 | −0.030 | battery supply |
| 3 | Flight controller | 34.6 | 114.8 × 44 × 12.4 | 0.400 | 0 | 0 | controller rail |
| 4 | Receiver | 6 | 30 × 20 × 8 | 0.470 | 0 | −0.020 | controller rail |
| 5 | GPS unit | 32 | 50 × 50 × 14.4 | 0.545 | 0 | 0.067 | controller rail |
| 6 | Airspeed sensor | 2.6 | 22 × 20 × 11.4 | 0.330 | 0.350 | 0.067 | controller rail |
| 7 | Pitot probe | 9 | 100 × 6 × 6 | 0.215 | 0.350 | 0.067 | none |
| 8 | Right aileron servo | 14 | 33 × 24 × 12 | 0.350 | 0.536 | 0.074 | servo rail |
| 9 | Left aileron servo | 14 | 33 × 24 × 12 | 0.350 | −0.536 | 0.074 | servo rail |
| 10 | Elevator servo | 14 | 33 × 24 × 12 | 0.715 | 0.022 | 0 | servo rail |
| 11 | Rudder servo | 22 | 41 × 28 × 13 | 0.760 | −0.024 | 0 | servo rail |

:::

These 11 components total 216.2 g, or 6.0% of the 3.594 kg takeoff mass, excluding wiring. [Page 7.3](power-and-wiring.md) estimates harness mass and defines the {term}`servo rail` and {term}`controller rail` listed in the final column.

## One datum for every position

Every placement check compares two locations, such as a sensor relative to a spar, a servo relative to a fuselage wall, or the flight controller relative to the center of gravity. Such comparisons are meaningful only when all coordinates share a single origin, axis orientation, and component reference point.

:::{prf:definition} Reference datum
:label: def-reference-datum

The {term}`reference datum` defines the origin and three coordinate axes used to measure every position in the aircraft. Established once, it is shared across the avionics layout, weight build-up, wiring schedule, and computer-aided design (CAD) model.
:::

For the example aircraft, $x$ is measured positive aft from the fuselage nose, $y$ positive toward the right wing from the plane of symmetry, and $z$ positive upward from the fuselage centerline (in top views with the nose pointing left, the right wing lies toward the top of the page). Each coordinate locates the geometric center of the component's bounding box. The fuselage is modeled as a 1.05 m cylinder, 120 mm in outer diameter with a 2 mm wall and rounded nose and tail, so centerline components have $y = 0$ and $z = 0$. The high wing sits atop the fuselage with its quarter-chord at $x$ = 0.300 m and wing root at $z$ = 0.055 m; 2° of dihedral raises wing-mounted components by $|y| \tan 2°$, explaining why the outboard aileron servos sit higher than the airspeed sensor in {numref}`tbl-av-register`.

Non-avionics items, namely the motor, battery, camera, wing spar, and wing mount, also occupy fuselage and wing volume ({numref}`tbl-av-boxes`) and must be included in all clearance checks.

:::{table} Non-avionics bounding boxes for the example aircraft in the same reference datum (representative dimensions and coordinates).
:label: tbl-av-boxes

| Box | Size, mm | $x$, m | $y$, m | $z$, m | What it is |
| --- | --- | ---: | ---: | ---: | --- |
| Motor | 45 × 36 × 36 | 0.035 | 0 | 0 | propulsion, [Chapter 6](../chapter-6/propellers.md) |
| Battery | 138 × 43 × 30 | 0.154 | 0 | 0.015 | propulsion, [Chapter 6](../chapter-6/propellers.md) |
| Camera | 90 × 56 × 56 | 0.277 | 0 | −0.015 | the payload, 700 g |
| Wing spar | 10 × 1,430 × 10 | 0.300 | 0 | 0.060 | carbon spar of the wing |
| Wing mount | 70 × 60 × 14 | 0.300 | 0 | 0.036 | block that holds the wing to the fuselage |

:::

From Chapter 5, the center of gravity sits at $x$ = 0.304 m with the camera installed and 0.311 m without it. Because the 0.224 m mean aerodynamic chord starts at $x$ = 0.244 m, these positions correspond to 27% and 30% of the mean aerodynamic chord.

Maintain a single source of truth for component coordinates: if placement scripts and CAD models store separate copies, they will diverge after the first design revision without warning. {numref}`fig-av-layout` illustrates the fuselage layout generated directly from the register.

:::{figure} figures/p71-layout.svg
:label: fig-av-layout
:alt: The example aircraft from the left side, to scale, nose to the left, over an axis of the position x from 0 at the nose to 1.0 meters. Inside the fuselage, from the nose, are the motor, the battery with the speed controller, number 1, and the power module, number 2, below it, all drawn dark, and then the camera, a large white box under the wing. Two vertical lines at the center of gravity symbol mark the center of gravity with and without the camera, and a dimension of 0.096 meters runs from the forward one to the flight controller, number 3, behind the camera, with the receiver, number 4, behind it and lower. The GPS unit, number 5, sits on top of the fuselage just behind the trailing edge of the wing, and the elevator servo, number 10, and the rudder servo, number 11, lie ahead of the tails. A gray frame around the wing root, with the wing spar and the hatched wing mount inside it, marks the detail of a later figure.
:width: 100%

Scale left-side fuselage layout for the example survey aircraft; item numbers match {numref}`tbl-av-register`. Throughout this chapter, dark shading marks battery-supply components, light shading marks servo-rail or controller-rail components, and white marks unpowered items (pitot probe and payload camera). Because the camera occupies the center-of-gravity bay, the flight controller (3) sits 0.096 m aft of the forward CG. The gray box indicates the detail region in {numref}`fig-av-pair`, while wing-mounted items (6 to 8, with left aileron servo 9 mirroring 8) appear in {numref}`fig-av-zones`.
:::

## What limits a position

Avionics placement is governed by four physical constraints beyond raw volume:

1. **Propeller wash and wing flowfield.** Immediately aft of the propeller, accelerated flow forms a cylindrical {term}`propeller wash` roughly equal to the disk diameter; a pitot probe placed inside it reads artificially high airspeed. Mount the probe outboard of the slipstream, far enough ahead of the wing leading edge to clear local upwash and stagnation effects, and well inboard of the wingtip to avoid tip vortices and ground contact during wing-low landings.
2. **Sky visibility.** Satellite signals reaching the GPS unit are weak. Mount it on the upper surface of the aircraft with an unobstructed view of the sky, free of overhead wings or carbon structure.
3. **High-current propulsion wiring.** The battery, speed controller, motor, and connecting wires carry tens of amperes, generating magnetic fields that bias the GPS compass and switching noise that degrades receiver sensitivity. Keep both the GPS unit and receiver well separated from high-current components.
4. **Structural interference and RF shielding.** Spars, wing mounts, and landing gear bulkheads claim fixed structural volume, while carbon fiber and metal attenuate radio signals and must stay clear of receiver and GPS antennas.

Three additional rules apply specifically to the flight controller. First, mount it near the center of gravity so its accelerometers are minimally affected by rotational accelerations; if a payload occupies the CG bay, enter the exact offset in the flight-controller firmware so it can compensate mathematically. ArduPilot takes the offset in the parameters `INS_POS1_X`, `INS_POS1_Y`, and `INS_POS1_Z`, and that of the GPS antenna in `GPS1_POS_X`, `GPS1_POS_Y`, and `GPS1_POS_Z`, in meters from the center of gravity (ArduPilot, n.d.). The axes differ: in ArduPilot $x$ is positive forward and $z$ positive down, both opposite to the register of this page. The flight controller of the example, 0.096 m behind the center of gravity, has `INS_POS1_X` = −0.096. The ArduPilot page notes that the offsets have little effect when all the sensors are within about 15 cm of each other. Second, align the forward reference arrow on the case with the nose (or program the exact mounting rotation in firmware). Third, isolate the case on vibration-damping foam pads to attenuate motor and propeller vibrations.

Finally, design for physical access. Batteries come out for charging, wings detach for transport, and flight controllers need USB access during preflight setup. Position every frequently disconnected plug and service port where hands can reach them easily through a hatch.

{numref}`fig-av-zones` maps these exclusion zones onto the example aircraft, where the 0.28 m propeller creates a slipstream extending 0.14 m to either side of the centerline.

:::{figure} figures/p71-zones.svg
:label: fig-av-zones
:alt: The example aircraft from above, to scale, nose to the left, over the same position axis as the side view, with the right wing toward the top and the left wing cut at a break line. A gray band as wide as the propeller, 0.28 meters, runs from the propeller to the tail: the propeller wash. A dash-dot rectangle around the nose marks the space within 150 millimeters of the items on the battery supply, which are drawn dark. The pitot probe, number 7, points forward from the right wing, 0.21 meters outside the propeller wash, with its tip 0.36 chords, 0.080 meters, ahead of the leading edge. The front of the flight controller, number 3, is inside the dash-dot rectangle, and the receiver, number 4, and the GPS unit, number 5, lie on the fuselage behind it, with the two tail servos, numbers 10 and 11, farther aft and the airspeed sensor, number 6, and the right aileron servo, number 8, in the wing behind the carbon wing spar.
:width: 100%

Scale top-view exclusion zones for the example aircraft along the same $x$-axis as {numref}`fig-av-layout`. The GPS unit (5) and receiver (4) clear the dash-dot high-current zone, while the pitot probe (7) sits well outside the propeller wash. Thin dashed lines indicate aileron and elevator hinge lines.
:::

### Where each discipline wants the same item

Most positions are a compromise, because the disciplines want the same box in different places. Write the conflicts down before you draw a layout. {numref}`tbl-av-conflicts` does it for the items that cause most of the discussion.

:::{table} Where the disciplines want the same item, for the invented survey aircraft.
:label: tbl-av-conflicts

| Item | One side | The other side | What the example does |
| --- | --- | --- | --- |
| Battery | Balance: as far forward as needed, with room to slide | Operation: behind a hatch that a hand reaches from behind the propeller | In the nose, above the speed controller, with a hatch on top |
| Speed controller | Wiring: next to the battery and the motor | Compass and receiver: far from the high current | Under the battery, 232 mm or more from both |
| Flight controller | Sensors: at the center of gravity | Payload: the same place, so that its removal does not move the balance | 0.096 m behind, with the offset in the firmware |
| Pitot probe | Airspeed: far out on the wing, ahead of it | Assembly: no cable or tube across the wing joint | On the wing, with one more connector to mate |
| Tail servos | Control: close to the surface, with a short stiff pushrod | Balance and wiring: forward, where they do not pull the center of gravity aft | Ahead of the tail, with long cables |

:::

For an item with a wide gap between the two sides, draw a second layout. A battery far aft of the motor, for example, needs longer heavy cables and can sit under a hatch that is easy to reach.

Put a number on the balance side of each conflict. When an item of mass $m$ moves by a distance $d$, the center of gravity of an aircraft of mass $M$ moves by $m\,d/M$ in the same direction, and the static margin changes by that shift divided by the mean aerodynamic chord. [Page 8.6](../chapter-8/mass-properties.md) works it out for the battery of the example.

## Each rule is a check with a number

Qualitative statements such as "the GPS unit is far from power wiring with a clear view of the sky" cannot be verified automatically and easily become outdated after a layout change. Instead, formalize every placement guideline as a quantitative check with three elements: a computed value, an explicit limit, and a pass/fail outcome.

{numref}`tbl-av-checks` lists all 11 placement checks for the example aircraft. Note that these numerical limits are illustrative choices rather than universal standards; establish your own limits from component datasheets and instructor guidance, and document them explicitly.

:::{table} Quantitative placement checks for the example aircraft. Position-to-feature distances are in meters; box-to-box clearances (defined below) are in millimeters.
:label: tbl-av-checks

| No. | Check | Value | Limit | Result |
| ---: | --- | ---: | --- | --- |
| 1 | Pitot probe outside the edge of the propeller disk | 0.21 m | at least 0.05 m | passes |
| 2 | Tip of the pitot probe ahead of the leading edge, in local chords | 0.36 | at least 0.30 | passes |
| 3 | Pitot probe inboard of the wing tip | 0.365 m | at least 0.10 m | passes |
| 4 | GPS unit behind the trailing edge of the wing | 0.014 m | at least 0 m | passes |
| 5 | GPS unit from the nearest item on the battery supply | 297 mm | at least 150 mm | passes |
| 6 | Receiver from the nearest item on the battery supply | 232 mm | at least 150 mm | passes |
| 7 | GPS unit from the carbon wing spar | 215 mm | at least 50 mm | passes |
| 8 | Receiver from the carbon wing spar | 150 mm | at least 50 mm | passes |
| 9 | Flight controller from the farther end of the center of gravity range | 0.096 m | at most 0.10 m | passes |
| 10 | Smallest clearance between any two boxes | 9.0 mm | at least 5 mm | passes |
| 11 | Smallest room between a box inside the fuselage and the wall | 6.7 mm | at least 5 mm | passes |

:::

Every entry derives directly from the register and airframe geometry. With the pitot probe at $y = 0.35$ m and the propeller disk ending at 0.14 m, Check 1 gives $0.35 - 0.14 = 0.21$ m. With the probe tip at $x$ = 0.165 m, local leading edge at 0.245 m, and local chord 0.220 m, Check 2 gives $(0.245 - 0.165)/0.220 = 0.36$ chords. Given the 0.715 m half-span, Check 3 yields 0.365 m inboard of the tip.

With the front of the GPS unit at $x$ = 0.520 m and the wing-root trailing edge at 0.506 m, Check 4 passes by only $0.520 - 0.506 = 0.014$ m, making it a critical margin to re-verify after any wing or fuselage adjustment.

Check 9 evaluates distance from the flight controller to the farther extreme of the CG envelope (here the forward CG): $0.400 - 0.304 = 0.096$ m. Using the closer aft CG would yield 0.089 m and could mask an excessive offset at the opposite loading extreme.

Check 11 inspects all 9 boxes housed inside the fuselage (fuselage avionics plus motor, battery, and camera), measuring the radial gap from each box's outermost corner to the inner fuselage wall at both front and rear ends to capture nose and tail taper. The camera has the tightest wall clearance at 6.7 mm, ensuring room for installation and preventing fuselage deflection from crushing internal hardware during a hard landing.

Whenever any check fails, document the failure, revise the layout, and re-run the entire suite, since relocating a single component alters clearances to every neighboring item.

## Pairs of boxes in three dimensions

Checks against fixed geometric boundaries (such as slipstream edges, trailing edges, or spars) cannot detect physical collisions between two components. Pairwise interference checks across all bounding boxes are required to catch those overlaps.

Represent each component as an axis-aligned box centered at $(x, y, z)$ with dimensions $L$, $W$, and $H$. Along the $x$-axis, the separation between boxes 1 and 2 is the center-to-center distance minus half the sum of their lengths:

:::{math}
:label: eq-av-gap
s_x = |x_1 - x_2| - \frac{L_1 + L_2}{2}
:::

Separations $s_y$ and $s_z$ follow analogously from widths and heights. A negative value denotes overlap along that axis. Because two boxes intersect physically only when they overlap along all three axes simultaneously, a single positive gap guarantees separation, and the conservative pair clearance is the largest of the three gaps:

:::{math}
:label: eq-av-clearance
s = \max\,(s_x,\; s_y,\; s_z)
:::

True Euclidean distance between two separated boxes is never less than $s$, making this check conservative.

Consider the battery and camera in the example: both lie on the centerline with centers separated by 123 mm in $x$ and 30 mm in $z$. Using their bounding-box dimensions,

:::{math}
\begin{aligned}
s_x &= 123 - 114 = 9.0\ \text{mm} \\
s_y &= 0 - 49.5 = -49.5\ \text{mm} \\
s_z &= 30 - 43 = -13.0\ \text{mm}
\end{aligned}
:::

Although they overlap in width and height, 9.0 mm of longitudinal gap keeps them clear. Among all 119 pairs checked (14 components against one another, plus each against the wing spar and wing mount), this is the tightest clearance (Check 10 of {numref}`tbl-av-checks`).

This pairwise check caught a real packaging clash in the example layout. Initially, the flight controller was placed on a shelf above the camera at $x$ = 0.308 m, directly over the center of gravity, where Checks 1 through 9 all passed. At $z$ = 0.016 m, however, its gaps to the camera were −71.4 mm, −50.0 mm, and −3.2 mm along $x$, $y$, and $z$. All three were negative, revealing a 3.2 mm vertical overlap ({numref}`fig-av-pair`). Relocating the flight controller aft of the camera resolved the interference, providing 20.6 mm clearance to the camera and 22.8 mm to the wing mount.

:::{figure} figures/p71-pair-check.svg
:label: fig-av-pair
:alt: A detail of the side view between 0.18 and 0.45 meters from the nose, to scale, the frame marked in the side view of the layout. The wing root section sits on top of the fuselage, with the wing spar as a black square inside it and the hatched wing mount below it, and the camera is a large box under the wing mount. A dashed outline between the camera and the wing mount is the first position of the flight controller; its lower edge lies inside the camera, and the shared strip is cross-hatched with the note s z equals minus 3.2 millimeters, shared height. The final position of the flight controller is a filled box behind the camera on the centerline, running out of the right edge of the detail, with a dimension s x of 20.6 millimeters between the two.
:width: 90%

Scale side-view detail (from the gray frame in {numref}`fig-av-layout`) comparing the initial and final flight-controller locations. In the initial layout, the flight controller clears the wing mount but overlaps the camera by 3.2 mm, a collision invisible to single-boundary checks.
:::

## Attachment and load path

Every component must remain securely retained during maneuvers and hard landings. For each item in the register, document three details:

1. **Fastener or bond.** Specify the exact attachment hardware and size (for example, two mounting screws, a retention strap, or four foam-tape pads).
2. **Load path.** Trace forces continuously from the component into primary structure (for instance, from servo screws into a plywood rail, from the rail into adjacent wing ribs, and from ribs into the main spar) so the load terminates in a member analyzed in [Chapter 8](../chapter-8/loads-and-vn-diagram.md). A servo glued directly to unsupported skin lacks a valid load path.
3. **Margin of safety.** Verify that mount capacity exceeds factored design load.

Mount loads consist of up to two components. First, inertial loading during maneuvers or landings pulls on a component of mass $m$ with force $n\,m\,g$, where $n$ is the design {term}`load factor` and $g$ = 9.81 m/s². Second, servo mounts carry an additional actuator reaction: at maximum {term}`stall torque` $T$, the pushrod acting at arm radius $r_s$ exerts force $F = T/r_s$ on the servo arm ({numref}`fig-av-mount`).

The servo transfers this pushrod force to its two mounting screws in two ways: each screw resists $F/2$ in shear, and because the pushrod acts at height $h + r_s$ above the mounting rails (where $h$ is the output-shaft height above the rails), the resulting overturning moment $F\,(h + r_s) = T\,(1 + h/r_s)$ produces an equal-and-opposite pull-out/compression couple across screws spaced distance $a$ apart.

:::{figure} figures/p71-servo-mount.svg
:label: fig-av-mount
:alt: A servo seen from the side, held by two screws through its mounting tabs into a plywood strip on each side of its case. The servo arm stands on the output shaft near one end of the top of the case. At the hole of the arm a force arrow points left: the pushrod force on the arm, F equals T over r s. On the right, two dimensions give the height h from the top of the strips to the shaft and the radius r s from the shaft to the hole. Below the strips, at the left screw a force arrow points down and at the right screw a force arrow of the same size points up, each labeled T times the quantity 1 plus h over r s, over a: these are the forces of the servo on the two strips. A dimension between the two screws reads a, and a note says that each strip also takes F over 2 along it at its screw.
:width: 60%

Schematic free-body diagram of a servo mount. Pushrod force $F$ acts at height $h + r_s$ above the mounting strips, generating an overturning screw couple $T(1 + h/r_s)/a$ in addition to $F/2$ shear per screw.
:::

Combining both pull-out loads on a single screw, multiplying by a {term}`factor of safety` $FS$, and comparing against mount capacity $P_\text{cap}$ gives

:::{math}
:label: eq-av-mount
P = FS \left( n\,m\,g + \frac{T\,(1 + h/r_s)}{a} \right)
\qquad\qquad
MS = \frac{P_\text{cap}}{P} - 1
:::

:::{prf:definition} Margin of safety
:label: def-margin-of-safety

The {term}`margin of safety` $MS$ equals allowable mount capacity divided by factored applied load, minus one. A mount passes whenever $MS \ge 0$.
:::

The example assumes $n$ = 6 and $FS$ = 1.5 as preliminary values until [Chapter 8](../chapter-8/loads-and-vn-diagram.md) establishes structural load factors. Allowable capacities should come from fastener datasheets or coupon pull tests; the capacities in {numref}`tbl-av-mounts` are representative values. Both the battery and flight controller rest on a plywood tray bonded to the fuselage wall.

For the 0.326 kg battery, inertial load is $6 \times 0.326 \times 9.81 = 19.2$ N, giving a factored load of $1.5 \times 19.2 = 28.8$ N. A retention strap rated at 60 N provides $MS = 60/28.8 - 1 = 1.08$, whereas hook-and-loop tape alone (20 N capacity) would fail at $20/28.8 - 1 = -0.31$. Because the battery is the heaviest item in the table, positive strap retention is essential.

For the 0.014 kg right aileron servo, stall torque at the 5.0 V servo rail is 26.3 N·cm ([page 7.2](servos-and-linkages.md)). With $r_s$ = 1.0 cm, representative shaft height $h$ = 0.8 cm, and screw spacing $a$ = 2.8 cm, pushrod force is $F = 26.3/1.0 = 26.3$ N and the overturning pull-out load is

:::{math}
\frac{26.3 \times (1 + 0.8/1.0)}{2.8} = 16.9\ \text{N}
:::

which dwarfs the 0.8 N inertial load. Conservatively assigning the entire inertial load to the tension screw yields $1.5 \times (0.8 + 16.9) = 26.6$ N; against a 40 N pull-out capacity, $MS = 40/26.6 - 1 = 0.50$. In shear, each screw resists $26.3/2 = 13.15$ N unfactored, or $1.5 \times 13.15 = 19.7$ N factored, giving $MS = 50/19.7 - 1 = 1.54$ against a representative 50 N shear capacity.

The larger rudder servo produces 50.7 N·cm at rail voltage, with $r_s$ = 1.0 cm, $h$ = 1.0 cm, and $a$ = 3.6 cm, and fastens into a hardwood block rated for 60 N pull-out. In shear, each screw resists $50.7/2 = 25.35$ N unfactored, or $1.5 \times 25.35 = 38.0$ N factored, yielding $MS = 50/38.0 - 1 = 0.32$.

:::{table} Representative mount checks for four items in the example aircraft ($n = 6$, $FS = 1.5$). Servo load is the overturning pull-out force $T(1 + h/r_s)/a$ on one screw; mount capacities are illustrative.
:label: tbl-av-mounts

| Item | Held by | Inertia load, N | Servo load, N | Load with the factor of safety, N | Capacity, N | Margin of safety |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Battery | a strap around the tray | 19.19 | 0 | 28.79 | 60 | 1.08 |
| Flight controller | four pads of foam tape on the tray | 2.04 | 0 | 3.06 | 12 | 2.93 |
| Right aileron servo | two screws into a plywood strip | 0.82 | 16.92 | 26.61 | 40 | 0.50 |
| Rudder servo | two screws into a hardwood block | 1.29 | 28.16 | 44.18 | 60 | 0.36 |

:::

For both servos, stall-torque loading exceeds inertial loading by more than a factor of 20 and completely governs mount design. Notice also the penalty of shaft height: mounting the servo flush at shaft level ($h$ = 0) would reduce screw pull-out to $T/a$.

Always compute margins of safety for the exact fastener size actually installed; if hardware changes during fabrication, re-run the check.

## Access and time

An aircraft can pass every clearance check and still take half an hour to prepare, because the battery plug sits behind the payload and a hand cannot reach it. The time to assemble an aircraft and to load it is a requirement like the others, and most of it depends on the layout.

Write the sequence from the closed case to an aircraft ready for takeoff, one line for each action, with the tool and the time. {numref}`tbl-av-setup` does it for the survey aircraft, which has to be ready in 12 minutes with one person and no tools ([page 1.3](../chapter-1/requirements.md)).

:::{table} Assembly sequence of the invented survey aircraft, timed on a mockup by one person without tools.
:label: tbl-av-setup

| Step | Action | Time (s) |
| ---: | --- | ---: |
| 1 | Take the fuselage and the wing panels out of the case, look for damage | 75 |
| 2 | Slide the spar in, join the wing panels, seat and lock the wing | 140 |
| 3 | Mate the three connectors that cross the wing joint | 110 |
| 4 | Strap the battery in its tray, check the center of gravity | 100 |
| 5 | Switch on the transmitter, plug the battery in from behind the propeller, close the hatch | 45 |
| 6 | Check the direction of every surface, the airspeed, and the GPS position | 130 |
| | **Total** | **600** |

:::

The total is 10 minutes, 2 minutes under the limit. The table also shows where the time goes: the wing joint and its connectors take 250 of the 600 seconds, 42% of the total. To reach the 8 minutes of the objective, the team has to change the wing joint, and moving boxes inside the fuselage would not help.

Three rules make the sequence short and safe:

- **What comes out most often is reached first.** Nothing should have to come out to reach the battery or the payload.
- **The battery is connected last, and no hand crosses the propeller arc.** Once the battery is connected, the motor can start. Draw the path of the hand from outside the hatch to the plug, and keep the whole path behind the propeller.
- **A hatch is a hole in the structure.** Size it for a hand that holds a plug, and give the loads of the missing skin to a frame around the opening or to a member inside.

Test the sequence before you build. Make the bay at full size from cardboard or foam, with blocks of the real dimensions, real plugs, and cables of the real stiffness. A person who did not draw the layout does the steps while another one takes the time. Change the layout wherever that person has to turn a part, remove it twice, or work by feel.

:::{admonition} Your RFP
:class: rfp

Assignment A7 applies the methods on this page.

- How much time does the RFP allow for assembly and for the installation of the payload and the battery, and which steps of your sequence use most of it?
- Which avionics items are RFP-supplied and which does your team procure? What sources back every mass and dimension in your register?
- What is your reference datum, and what point on each component do your coordinates represent? Do your layout, weight build-up, and CAD model pull from a single set of coordinates?
- Where does your propeller slipstream lie, and does your pitot probe clear it?
- Which placement check has the tightest margin, and what layout change would cause it to fail?
- Which pair of components has the smallest clearance, and along which axis are they separated?
- How far is your flight controller from the center of gravity across all loading configurations?
- How is each component fastened, what is its load path to primary structure, and what is its margin of safety?
:::

:::{important} Summary
- Record every avionics item's mass, installed envelope, and coordinates relative to a single reference datum in an avionics register backed by manufacturer datasheets.
- Express every placement guideline as a numerical check (value, limit, result), and verify pairwise 3D clearances so that every box pair maintains at least one positive axis gap.
- Write the assembly sequence with a time for each step, rehearse it on a full-size mockup, and connect the battery last, from behind the propeller.
- Size mounts for inertial loads and, on servos, stall-torque shear and overturning reactions; verify positive margins of safety for the actual installed fasteners.
:::

:::{exercise} For discussion
:label: ex-avionics-placement

1. A report states: "The receiver is mounted far from the motor." Rewrite this as a quantitative placement check with a value, limit, and result, specifying which coordinates are needed.
2. Two bounding boxes have axis gaps $s_x$ = −12 mm, $s_y$ = 3 mm, and $s_z$ = −20 mm. Do they collide, and what is their clearance?
3. Suppose the example battery shifts 20 mm aft to adjust center of gravity. Which checks in {numref}`tbl-av-checks` must be re-evaluated, and which fails first?
4. A 12 g servo with 30 N·cm stall torque is fastened by two screws 2.0 cm apart, with pushrod radius 1.2 cm and output shaft 0.9 cm above the mounting strips. For $n = 6$ and $FS = 1.5$, compute the factored pull-out load per screw, and determine the separate contributions of servo mass and shaft height.
:::

## References

- ArduPilot. (n.d.). *Sensor position offset compensation*. https://ardupilot.org/plane/docs/common-sensor-offset-compensation.html
- Holybro. (n.d.-a). *Pixhawk 6C: Technical specification*. https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification
- Holybro. (n.d.-b). *Power module comparison*. https://docs.holybro.com/power-module-and-pdb/power-module-comparison
- Holybro. (n.d.-c). *M9N GPS*. https://holybro.com/products/m9n-gps
- Holybro. (n.d.-d). *Digital air speed sensor (MS5525DSO)*. https://holybro.com/products/digital-air-speed-sensor-ms5525dso

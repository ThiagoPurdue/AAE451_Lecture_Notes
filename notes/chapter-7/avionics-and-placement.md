---
title: "7.1 The avionics and where they go"
short_title: 7.1 Avionics and placement
---

[Chapter 6](../chapter-6/propellers.md) selects the motor, the propeller, and the battery. The aircraft still needs the equipment that flies it: a receiver for the commands of the pilot, a flight controller, sensors, servos, and the wires between them. Together these are the {term}`avionics`. This page lists them, gives every item a position in the airframe, and checks each position with a number. [Page 7.2](servos-and-linkages.md) sizes the servos, and [page 7.3](power-and-wiring.md) covers the power supply and the wiring.

:::{note} What to take from this page
- Every signal passes through the flight controller. No other item connects two signals.
- The register lists every item with its mass, its size, and its position, each from the manufacturer or from your layout, in one datum.
- A placement rule is a check: a value, a limit, and a result. Items are also checked against each other, along three axes.
- Every item has a mount, a load path that ends in structure, and a margin of safety.
:::

## The control chain

We start with what the avionics do. The pilot moves the sticks of the transmitter on the ground. A radio link carries the commands to the {term}`receiver` in the aircraft, and the receiver passes them to the {term}`flight controller`. The flight controller measures the rotation and the acceleration of the aircraft with its own sensors. It also reads two sensors outside its case: a Global Positioning System (GPS) unit for the position and the speed over the ground, and an airspeed sensor fed by a {term}`pitot probe`. From the commands and the measurements it computes an angle for each control surface and a throttle setting. A {term}`servo` turns each angle into a motion of a surface through a linkage, and the {term}`speed controller` turns the throttle setting into motor power ({numref}`fig-av-chain`).

:::{figure} figures/p71-control-chain.svg
:label: fig-av-chain
:alt: A block diagram that reads from top to bottom. At the top, on the ground, is the transmitter in the hands of the pilot, and a dashed arrow, the radio link, crosses a dashed boundary down to the receiver in the aircraft. The receiver, the GPS unit, and the airspeed sensor fed by the pitot probe each have an arrow down to one wide box, the flight controller, which measures the motion of the aircraft and computes the commands. From the flight controller one arrow goes down to the four servos and their linkages and on to the ailerons, the elevator, and the rudder, and a second arrow goes to the speed controller and on to the motor and the propeller.
:width: 70%

Schematic. The arrows show the direction of the signal. Every signal enters or leaves the flight controller. The transmitter stays on the ground, and the radio link, dashed, is the only connection that is not a wire.
:::

The receiver does not drive a servo directly, and no sensor is wired to another sensor. This keeps the wiring diagram of [page 7.3](power-and-wiring.md) readable, and you know where to look when a signal is missing.

The same hardware also records the flight. The RFP requires each team to collect the GPS altitude, the ground speed, the airspeed, the accelerations, and the turn and roll rates during the flight test. All of these come from the flight controller and its two sensors, so a sensor in a bad place gives bad flight test data.

## The register

Before we can place anything, we need a list of what goes into the aircraft. The {term}`avionics register` is a table with one row for each item: its mass, its installed size, its position, and its supply.

The course provides part of the equipment. The RFP lists six items:

- 2.4 GHz transmitter
- 2.4 GHz receiver
- Pixhawk 6C flight controller and included cables
- Power module for Pixhawk
- GPS antenna
- Digital airspeed sensor

These notes call the GPS antenna the GPS unit. Your team adds the servos, the speed controller, and the pitot probe if the kit does not include it. The transmitter is not in the register.

Every mass and every size in the register comes from the product page or the datasheet of the manufacturer, with its web address. A value from a reseller, from a similar part, or from memory is an estimate. A few grams of error on each of several items add up, and in a small aircraft they move the center of gravity. When the hardware is in your hands, weigh it and measure it, and correct the register.

The datasheet gives the size of the case, and the register needs the installed size. A box with a cable plugged into one end needs the length of the connector and of the bend of the cable, and a servo needs its mounting tabs. Add them to the box, or the item will not fit where the register says it does. The example adds an invented allowance of 15 mm at each end of the flight controller and 8 mm at each end of the power module:

:::{math}
L_\text{flight controller} = 84.8 + 2 \times 15 = 114.8\ \text{mm}
\qquad\qquad
L_\text{power module} = 25 + 2 \times 8 = 41\ \text{mm}
:::

A servo is listed with its tabs: 33 mm for the small servo, whose case is 23 mm long, and 41 mm for the large one, whose case is 30 mm.

{numref}`tbl-av-register` is the register of the example, the invented survey aircraft of the earlier chapters. Four items use the published data of one Holybro product each: the Pixhawk 6C flight controller, the PM02 V3 power module, the M9N GPS unit, and the MS5525DSO airspeed sensor (Holybro, n.d.-a, n.d.-b, n.d.-c, n.d.-d). The receiver, the speed controller, the four servos, and the pitot probe are invented for these notes. So are all positions. Check the model you receive against its own datasheet.

:::{table} The avionics register of the example. Sizes are length along $x$, width along $y$, and height along $z$. A position is the center of the box of the item, in the datum of the next section. The numbers in the first column mark the items in the figures of this page.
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

The 11 items add up to 216.2 g, which is 6.0% of the takeoff mass of 3.594 kg. The wiring is not in this total. [Page 7.3](power-and-wiring.md) computes it and explains the last column, the {term}`servo rail` and the {term}`controller rail`.

## One datum for every position

A placement rule compares two positions: a sensor and a spar, a servo and a wall, the flight controller and the center of gravity. The comparison means something only when both positions are measured from the same origin, along the same axes, and to the same point of each item.

:::{prf:definition} Reference datum
:label: def-reference-datum

The {term}`reference datum` is the origin and the three axes from which every position in the aircraft is measured. It is stated once and used by the layout, the weight build-up, the wiring, and the computer-aided design (CAD) model.
:::

The example measures $x$ from the nose of the fuselage, positive aft. It measures $y$ from the plane of symmetry, positive toward the right wing, and $z$ from the centerline of the fuselage, positive up. The views from above in this chapter have the nose to the left, so the right wing, where $y$ is positive, is toward the top of the page. The position of an item is the center of its box. The fuselage of the example is a cylinder of 120 mm diameter with a wall of 2 mm and rounded ends, 1.05 m long, so an item on the centerline has $y = 0$ and $z = 0$. The wing sits on top of the fuselage with its quarter chord at $x$ = 0.300 m. An item in the wing at its root is at $z$ = 0.055 m, and the 2° of dihedral raise an item at a distance $y$ from the centerline by $|y| \tan 2°$. That is why the aileron servos in {numref}`tbl-av-register` are higher than the airspeed sensor.

The motor, the battery, the camera, the wing spar, and the wing mount also take room in and on the fuselage without being avionics ({numref}`tbl-av-boxes`). The placement checks below use them as they use the items of the register.

:::{table} The boxes of the example that are not avionics, in the same datum. All sizes and positions are invented.
:label: tbl-av-boxes

| Box | Size, mm | $x$, m | $y$, m | $z$, m | What it is |
| --- | --- | ---: | ---: | ---: | --- |
| Motor | 45 × 36 × 36 | 0.035 | 0 | 0 | propulsion, [Chapter 6](../chapter-6/propellers.md) |
| Battery | 138 × 43 × 30 | 0.154 | 0 | 0.015 | propulsion, [Chapter 6](../chapter-6/propellers.md) |
| Camera | 90 × 56 × 56 | 0.277 | 0 | −0.015 | the payload, 700 g |
| Wing spar | 10 × 1,430 × 10 | 0.300 | 0 | 0.060 | carbon spar of the wing |
| Wing mount | 70 × 60 × 14 | 0.300 | 0 | 0.036 | block that holds the wing to the fuselage |

:::

The center of gravity of Chapter 5 is at $x$ = 0.304 m with the camera on board and at 0.311 m without it. The mean aerodynamic chord of the wing is 0.224 m long and starts at $x$ = 0.244 m, so these are 27% and 30% of the mean aerodynamic chord.

Write each position once. If the placement check has one copy of a position and the CAD model has another, the two will differ after the first change, and nothing will warn you. {numref}`fig-av-layout` shows the items inside the fuselage at the positions of the register.

:::{figure} figures/p71-layout.svg
:label: fig-av-layout
:alt: The example aircraft from the left side, to scale, nose to the left, over an axis of the position x from 0 at the nose to 1.0 meters. Inside the fuselage, from the nose, are the motor, the battery with the speed controller, number 1, and the power module, number 2, below it, all drawn dark, and then the camera, a large white box under the wing. Two vertical lines at the center of gravity symbol mark the center of gravity with and without the camera, and a dimension of 0.096 meters runs from the forward one to the flight controller, number 3, behind the camera, with the receiver, number 4, behind it and lower. The GPS unit, number 5, sits on top of the fuselage just behind the trailing edge of the wing, and the elevator servo, number 10, and the rudder servo, number 11, lie ahead of the tails. A gray frame around the wing root, with the wing spar and the hatched wing mount inside it, marks the detail of a later figure.
:width: 100%

Computed for the invented survey aircraft: the layout from the left side, to scale. The numbers are the rows of {numref}`tbl-av-register`. In every figure of this chapter a dark box is on the battery supply, a light box is fed from the servo rail or the controller rail, and a white box has no supply: the pitot probe, and the camera, which is the payload. The camera takes the place at the center of gravity, so the flight controller (3) sits 0.096 m behind the forward one. The gray frame is the detail of {numref}`fig-av-pair`, and the items in the wing (6 to 8; the left aileron servo, 9, mirrors 8) appear in {numref}`fig-av-zones`.
:::

## What limits a position

An item cannot go wherever there is room. Four things in the aircraft limit where each one may sit.

1. **The propeller wash and the wing.** Behind the propeller the air moves faster than the aircraft flies, inside a tube about as wide as the propeller disk. A pitot probe in this tube reads too high. The probe goes outside the {term}`propeller wash`. The wing also changes the flow just ahead of its leading edge, so the tip of the probe sits ahead of it by a share of the local chord. Near the wing tip the flow turns around the tip, and the tip is the first part to touch the ground in a landing with a wing low, so the probe also stays inboard of the tip.
2. **The view of the sky.** The GPS unit receives weak signals from satellites above it. It goes on top of the aircraft, with no wing and no carbon above it.
3. **The battery supply.** The battery, the speed controller, the motor, and the wires between them carry tens of amperes. The current makes a magnetic field that disturbs the compass in the GPS unit, and the switching of the speed controller makes radio noise that reaches the receiver. Both items keep a distance from this group.
4. **The structure.** A spar, a wing mount, or a landing gear mount already has its place, and an avionics box cannot share it. Carbon and metal also block radio signals, so the antennas keep clear of them.

Three more rules are for the flight controller. Its accelerometers measure the motion of the point where it sits. Away from the center of gravity they also sense the rotation of the aircraft, so the flight controller goes close to the center of gravity. When it cannot sit there, enter its offset in the setup of the flight controller, which then corrects the measurement. Its sensors also need to know which way is forward: mount it with the arrow on its case pointing to the nose, or enter its turn in the setup. And the motor and the propeller shake the airframe, so the flight controller sits on soft pads that keep this vibration away from its sensors.

The last rule is access. The battery comes out for charging, the wing comes off for transport, and the flight controller needs its cable for the setup. Put each connector that is undone at an assembly, and each port you use on the ground, where a hand can reach it through a hatch.

{numref}`fig-av-zones` draws these zones on the example. The propeller has a diameter of 0.28 m, so the propeller wash reaches 0.14 m to each side of the centerline.

:::{figure} figures/p71-zones.svg
:label: fig-av-zones
:alt: The example aircraft from above, to scale, nose to the left, over the same position axis as the side view, with the right wing toward the top and the left wing cut at a break line. A gray band as wide as the propeller, 0.28 meters, runs from the propeller to the tail: the propeller wash. A dash-dot rectangle around the nose marks the space within 150 millimeters of the items on the battery supply, which are drawn dark. The pitot probe, number 7, points forward from the right wing, 0.21 meters outside the propeller wash, with its tip 0.36 chords, 0.080 meters, ahead of the leading edge. The front of the flight controller, number 3, is inside the dash-dot rectangle, and the receiver, number 4, and the GPS unit, number 5, lie on the fuselage behind it, with the two tail servos, numbers 10 and 11, farther aft and the airspeed sensor, number 6, and the right aileron servo, number 8, in the wing behind the carbon wing spar.
:width: 100%

Computed for the invented survey aircraft: the zones of the placement rules from above, to scale and on the position axis of {numref}`fig-av-layout`. The GPS unit (5) and the receiver (4) are outside the dash-dot zone of the battery supply, and the pitot probe (7) is outside the propeller wash. The thin dashed lines are the hinge lines of the aileron and the elevator.
:::

## Each rule is a check with a number

A sentence such as "the GPS unit is away from the wiring and sees the sky" cannot be tested. A reader has to take it on trust, and it stays in the report after the layout has changed. We write each rule as a check with three parts: a value computed from the positions, a limit, and the result. A check can be run again after every change.

{numref}`tbl-av-checks` lists the 11 checks of the example. The limits are choices made for this example. They are not published rules. Set your own from the datasheets of your items and from the advice of the teaching team, and state them.

:::{table} The placement checks of the example. A distance between two positions is in meters. A distance between two items is the clearance between their boxes, defined in the next section, in millimeters.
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

Each value follows from the register and the geometry. The pitot probe is 0.35 m from the centerline, and the propeller disk ends at 0.14 m, so check 1 gives $0.35 - 0.14 = 0.21$ m. The tip of the probe is at $x$ = 0.165 m. At the probe the leading edge is at 0.245 m and the chord is 0.220 m, so check 2 gives $(0.245 - 0.165)/0.220 = 0.36$ chords. The half span is 0.715 m, which gives the 0.365 m of check 3.

The front of the GPS unit is at $x$ = 0.520 m and the trailing edge of the wing root is at 0.506 m. Check 4 gives $0.520 - 0.506 = 0.014$ m. It passes by a small distance. Run this check again at every change of the layout.

Check 9 uses the end of the center of gravity range that is farther from the flight controller, the forward one: $0.400 - 0.304 = 0.096$ m. From the aft end it would be 0.089 m, and a check that took the nearer end would pass a flight controller that is too far from the other one.

Check 11 takes every box inside the fuselage: the 9 of them are the items of the register in the fuselage, the motor, the battery, and the camera. For each box it measures the distance from the corner farthest from the centerline to the inner wall, at both ends of the box, because the nose and the tail of the fuselage are rounded. The camera has the least room, 6.7 mm. A box that touches the wall cannot be slid in, and a hard landing presses the wall onto it.

When a check fails, report it, change the layout, and run all the checks again. Moving one item changes the distances to all the others.

## Pairs of boxes in three dimensions

The checks so far compare an item with a fixed line: the edge of the propeller wash, the trailing edge, a spar. Two items can each pass every such check and still be in the same place. So we also check every item against every other item.

Treat each item as a box with its center at $(x, y, z)$ and its sizes $L$, $W$, and $H$ along the three axes. Along $x$, two boxes 1 and 2 are apart by the distance of their centers minus half the sum of their lengths:

:::{math}
:label: eq-av-gap
s_x = |x_1 - x_2| - \frac{L_1 + L_2}{2}
:::

The gaps $s_y$ and $s_z$ follow in the same way with the widths and the heights. A negative gap means that the boxes overlap along that axis. Two boxes share space only when they overlap along all three axes. So one positive gap is enough to keep them apart, and the clearance of the pair is the largest of the three:

:::{math}
:label: eq-av-clearance
s = \max\,(s_x,\; s_y,\; s_z)
:::

The true distance between the two boxes is never smaller than $s$, so the check is on the safe side.

Take the battery and the camera of the example. Their centers are 123 mm apart along $x$ and 30 mm apart along $z$, and both are on the centerline. With the sizes given with the datum,

:::{math}
\begin{aligned}
s_x &= 123 - 114 = 9.0\ \text{mm} \\
s_y &= 0 - 49.5 = -49.5\ \text{mm} \\
s_z &= 30 - 43 = -13.0\ \text{mm}
\end{aligned}
:::

The two boxes overlap in width and in height, and 9.0 mm along the fuselage keep them apart. This is the tightest of the 119 pairs of the example: 14 boxes against each other (the 11 items, the motor, the battery, and the camera), and each of them against the wing spar and the wing mount. It is check 10 of {numref}`tbl-av-checks`.

The pair check changed the example. The first position tried for the flight controller was a shelf above the camera at $x$ = 0.308 m, right at the center of gravity. Checks 1 to 9 all pass there. At $z$ = 0.016 m the gaps to the camera are −71.4 mm, −50.0 mm, and −3.2 mm along $x$, $y$, and $z$. All three are negative, so the two boxes share 3.2 mm of height ({numref}`fig-av-pair`). The flight controller moved aft of the camera, to the position of the register, where it is 20.6 mm from the camera and 22.8 mm from the wing mount.

:::{figure} figures/p71-pair-check.svg
:label: fig-av-pair
:alt: A detail of the side view between 0.18 and 0.45 meters from the nose, to scale, the frame marked in the side view of the layout. The wing root section sits on top of the fuselage, with the wing spar as a black square inside it and the hatched wing mount below it, and the camera is a large box under the wing mount. A dashed outline between the camera and the wing mount is the first position of the flight controller; its lower edge lies inside the camera, and the shared strip is cross-hatched with the note s z equals minus 3.2 millimeters, shared height. The final position of the flight controller is a filled box behind the camera on the centerline, running out of the right edge of the detail, with a dimension s x of 20.6 millimeters between the two.
:width: 90%

Computed for the invented survey aircraft: the first and the final position of the flight controller, to scale, in the frame of {numref}`fig-av-layout`. In the first position the flight controller clears the wing mount and overlaps the camera, which no check against a fixed line would find.
:::

## Attachment and load path

Each item also has to stay in its position in a hard landing. For every item of the register we state three things.

1. **The attachment.** Name the fastener or the bond and its size: two screws, a strap, four pads of foam tape.
2. **The load path.** Follow the load from the item to the structure: from the screws to a plywood strip, from the strip to a rib, from the rib to the spar. The path has to end in a part that the structural analysis of Chapter 8 counts. A servo glued to a skin panel with nothing behind it has no load path.
3. **The margin.** Compare the load on the mount with the load the mount can carry.

The load on a mount has two parts. The first is the inertia of the item. In a maneuver or a landing an item of mass $m$ pulls on its mount with $n$ times its weight, $n\,m\,g$, where $n$ is the {term}`load factor` and $g$ = 9.81 m/s². The second part exists only for a servo. The servo holds its arm against the pushrod, and the largest torque it can make is its {term}`stall torque` $T$. The pushrod then pulls on the hole of the arm, a radius $r_s$ from the shaft, with the force $F = T/r_s$ ({numref}`fig-av-mount`).

The servo passes this force to its two screws in two ways. The screws share it as a shear force, $F/2$ each. And because the hole is a height $h + r_s$ above the strips, where $h$ is the height of the shaft, the force also tries to tip the servo over. The two screws, a distance $a$ apart, react this moment, $F\,(h + r_s) = T\,(1 + h/r_s)$, as a pair of equal and opposite forces.

:::{figure} figures/p71-servo-mount.svg
:label: fig-av-mount
:alt: A servo seen from the side, held by two screws through its mounting tabs into a plywood strip on each side of its case. The servo arm stands on the output shaft near one end of the top of the case. At the hole of the arm a force arrow points left: the pushrod force on the arm, F equals T over r s. On the right, two dimensions give the height h from the top of the strips to the shaft and the radius r s from the shaft to the hole. Below the strips, at the left screw a force arrow points down and at the right screw a force arrow of the same size points up, each labeled T times the quantity 1 plus h over r s, over a: these are the forces of the servo on the two strips. A dimension between the two screws reads a, and a note says that each strip also takes F over 2 along it at its screw.
:width: 60%

Schematic. The pushrod force $F$ acts at the hole of the arm, $h + r_s$ above the strips. Its moment puts a pair of forces $T(1 + h/r_s)/a$ on the two strips, one pulling a screw out and one pressing the other in, and each screw also carries $F/2$ in shear.
:::

We add the two loads that pull on a screw, multiply the sum by a {term}`factor of safety` $FS$, and compare it with the capacity of the mount, $P_\text{cap}$:

:::{math}
:label: eq-av-mount
P = FS \left( n\,m\,g + \frac{T\,(1 + h/r_s)}{a} \right)
\qquad\qquad
MS = \frac{P_\text{cap}}{P} - 1
:::

:::{prf:definition} Margin of safety
:label: def-margin-of-safety

The {term}`margin of safety` $MS$ is the load a part can carry divided by the load it has to carry, minus one. The load it has to carry includes the factor of safety. A part passes when its margin of safety is zero or positive.
:::

The example uses $n$ = 6 and $FS$ = 1.5 for its mounts. Both are assumptions until Chapter 8 gives the load factors of your aircraft. The capacity of a mount comes from the datasheet of the fastener or from a pull test on a sample. The capacities in {numref}`tbl-av-mounts` are invented. The battery and the flight controller of the example sit on a plywood tray glued to the wall of the fuselage.

For the battery of 0.326 kg, the inertia load is $6 \times 0.326 \times 9.81 = 19.2$ N. With the factor of safety the load is $1.5 \times 19.2 = 28.8$ N, and a strap that holds 60 N has a margin of $60/28.8 - 1 = 1.08$. Hook-and-loop tape alone, with a capacity of 20 N, would give $20/28.8 - 1 = -0.31$. The battery is the heaviest item of the table, and in the example it gets a strap.

The right aileron servo weighs 0.014 kg. Its stall torque at the 5.0 V of the servo rail is 26.3 N·cm ([page 7.2](servos-and-linkages.md)). Its arm has $r_s$ = 1.0 cm, its shaft is $h$ = 0.8 cm above the strips, and its two screws are $a$ = 2.8 cm apart; the height is invented. The pushrod force is $F = 26.3/1.0 = 26.3$ N, and the pair on the screws is

:::{math}
\frac{26.3 \times (1 + 0.8/1.0)}{2.8} = 16.9\ \text{N}
:::

against 0.8 N from the inertia of the servo. The check adds the whole inertia load to one screw, which is on the safe side: $1.5 \times (0.8 + 16.9) = 26.6$ N, and a capacity of 40 N gives $40/26.6 - 1 = 0.50$. In shear each screw carries $26.3/2 = 13.15$ N. With the factor of safety this is $1.5 \times 13.15 = 19.7$ N, and the example takes an invented shear capacity of 50 N for one screw: $50/19.7 - 1 = 1.54$.

The rudder servo is the large servo, with 50.7 N·cm at the rail voltage, the same 1.0 cm arm, $h$ = 1.0 cm, and $a$ = 3.6 cm. Its two screws go into a hardwood block that holds 60 N. In shear each carries $50.7/2 = 25.35$ N, and $1.5 \times 25.35 = 38.0$ N gives $50/38.0 - 1 = 0.32$.

:::{table} The mount checks of four items of the example, with a load factor of 6 and a factor of safety of 1.5. The servo load is the pair $T(1 + h/r_s)/a$ on one screw. The capacities are invented.
:label: tbl-av-mounts

| Item | Held by | Inertia load, N | Servo load, N | Load with the factor of safety, N | Capacity, N | Margin of safety |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Battery | a strap around the tray | 19.19 | 0 | 28.79 | 60 | 1.08 |
| Flight controller | four pads of foam tape on the tray | 2.04 | 0 | 3.06 | 12 | 2.93 |
| Right aileron servo | two screws into a plywood strip | 0.82 | 16.92 | 26.61 | 40 | 0.50 |
| Rudder servo | two screws into a hardwood block | 1.29 | 28.16 | 44.18 | 60 | 0.36 |

:::

For each servo of the example the stall torque gives more than 20 times the inertia load, so it sizes the mount. The height of the shaft adds to it: the same servo held at the level of its shaft, with $h$ = 0, would put only $T/a$ on its screws.

Compute the margin for the fastener that is installed, with its real size. If a different screw goes in, repeat the calculation.

:::{admonition} Your RFP
:class: rfp

Assignment A7 uses the methods of this page.

- Which items does the RFP provide, and which does your team add? Where does each mass and each size in your register come from?
- What is your datum, and to which point of an item does a position refer? Do your layout, your weight build-up, and your CAD model read the same positions?
- Where does the propeller wash of your aircraft run, and is your pitot probe outside it?
- Which of your placement checks passes by the smallest amount? Which change of the layout would make it fail?
- Which pair of items is the tightest in your aircraft, and along which axis are they apart?
- How far is your flight controller from the center of gravity, for each loading?
- How is each item held, where does its load go, and what is its margin of safety?
:::

:::{important} Summary
- The register lists the mass, the installed size, and the position of every item, each from the manufacturer or from the layout, in one datum.
- A placement rule is written as a value, a limit, and a result. Every pair of boxes is also checked, and two boxes are apart when one of their three gaps is positive.
- A mount carries the inertia of its item and, for a servo, the pushrod force at the stall torque: a shear on each screw and a pair of forces that grows with the height of the arm. Its margin of safety is computed for the fastener that is installed.
:::

:::{exercise} For discussion
:label: ex-avionics-placement

1. A team writes in its report: "The receiver is mounted far from the motor." Rewrite the sentence as a check with a value, a limit, and a result. Which positions do you need?
2. Two boxes have the gaps $s_x$ = −12 mm, $s_y$ = 3 mm, and $s_z$ = −20 mm. Do they share space? What is their clearance?
3. The battery of the example moves 20 mm aft to shift the center of gravity. Which checks of {numref}`tbl-av-checks` have to be run again, and which one fails first?
4. A servo with a stall torque of 30 N·cm is held by two screws 2.0 cm apart. Its mass is 12 g, its arm hole is 1.2 cm from the shaft, and the shaft is 0.9 cm above the strips. With a load factor of 6 and a factor of safety of 1.5, what load does each screw have to hold? How much of it comes from the mass of the servo, and how much from the height of the arm?
:::

## References

- Holybro. (n.d.-a). *Pixhawk 6C: Technical specification*. https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification
- Holybro. (n.d.-b). *Power module comparison*. https://docs.holybro.com/power-module-and-pdb/power-module-comparison
- Holybro. (n.d.-c). *M9N GPS*. https://holybro.com/products/m9n-gps
- Holybro. (n.d.-d). *Digital air speed sensor (MS5525DSO)*. https://holybro.com/products/digital-air-speed-sensor-ms5525dso

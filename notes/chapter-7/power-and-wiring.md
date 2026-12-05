---
title: "7.3 Power and wiring"
short_title: 7.3 Power and wiring
---

[Page 7.1](avionics-and-placement.md) placed the avionics and [page 7.2](servos-and-linkages.md) chose the servos. This page gives them power. We find where each item gets its power, check each supply at its worst case, and draw the wiring diagram. Then every wire in the diagram gets a gauge, a length, and a mass, and the wiring enters the weight build-up as one more item with a position.

:::{note} What to take from this page
- The battery voltage is too high for the avionics. Two supplies lower it: one for the servos and one for the flight controller and its sensors.
- Each supply is checked at its worst case. For the servo rail this is every servo stalled at the same time.
- A wiring diagram shows every item, every run of wire between two items, and the supply of each run. Every run has a length and a mass.
- The current sets the gauge of the short battery leads. The voltage drop sets the gauge of the long, thin runs.
:::

## Two supplies from one battery

We start with the voltages. The battery of the example has 4 cells in series. A lithium polymer cell is 3.7 V nominal and 4.2 V full ([page 6.2](../chapter-6/motor-and-battery.md)). The battery is $4 \times 3.7 = 14.8$ V nominal and $4 \times 4.2 = 16.8$ V full. The motor uses this voltage. The avionics cannot use it. The servos of the example accept 4.8 to 6.0 V, and the flight controller accepts at most 6 V at its power input (Holybro, n.d.-a).

Two parts lower the voltage, and each one supplies its own group of items ({numref}`fig-pw-supplies`).

:::{prf:definition} Battery eliminator circuit
:label: def-bec

A {term}`battery eliminator circuit`, or BEC, is a voltage regulator that makes a low, steady voltage for the avionics from the propulsion battery. It removes the need for a second battery. Most speed controllers have one built in.
:::

The first supply is the {term}`servo rail`. The BEC inside the speed controller makes 5.0 V and sends it to the row of servo pins on the flight controller. The flight controller does not power these pins. It only puts the signal on them. The second supply is the {term}`controller rail`. The {term}`power module` sits between the battery and the speed controller. It makes 5.2 V for the flight controller, and it measures the voltage and the current of the battery (Holybro, n.d.-b). The flight controller passes this supply on to the receiver, the Global Positioning System (GPS) unit, and the airspeed sensor through its ports.

:::{figure} figures/p73-supplies.svg
:label: fig-pw-supplies
:alt: A block diagram in three columns. In the left column thick solid arrows, the battery supply, go down from the battery at 14.8 volts through the power module and the speed controller with its BEC to the motor. In the middle is one box, the flight controller, divided into two parts: its ports at 5.2 volts above and its servo pins at 5.0 volts below. A dotted arrow, the controller rail, goes from the power module to the ports and on to the GPS unit, the airspeed sensor, and the receiver in the right column. A dashed arrow, the servo rail, goes from the speed controller to the servo pins of the flight controller and on to the four servos.
:width: 75%

Schematic. Three supplies in one aircraft: the battery supply for the motor, the servo rail from the BEC of the speed controller, and the controller rail from the power module. The arrows show the direction of the supply current. The two parts of the flight controller are not connected: the power module feeds the ports and the BEC feeds the servo pins.
:::

The current of a servo jumps each time the servo moves under load, and the voltage of its supply dips with it. The receiver and the flight controller restart if their voltage falls too far, and the aircraft has no control during a restart. Two rails keep the servo currents away from them.

## The worst case of each supply

A supply is sized for the largest current its items can draw. For the servo rail this is every servo held at its {term}`stall torque` at the same moment. It can happen: full aileron, full elevator, and full rudder at high speed, or a surface that is jammed. The datasheet gives the current of a stalled servo. The example has three small servos with 0.7 A each and one large servo with 0.9 A ([page 7.2](servos-and-linkages.md)):

:::{math}
I_\text{servo rail} = 3 \times 0.7 + 0.9 = 3.0\ \text{A}
:::

The BEC of the example is rated for 4.0 A, an invented value. The worst case uses 75% of it.

The controller rail gets the same check with the current of each item from its datasheet. {numref}`tbl-pw-loads` lists both rails. The power module gives 3.0 A at 5.2 V (Holybro, n.d.-b). The GPS unit takes less than 0.2 A (Holybro, n.d.-c), and the airspeed sensor takes 0.0014 A (Holybro, n.d.-d). The manufacturer does not publish the current of the flight controller, so the example assumes 0.5 A. The sum is

:::{math}
I_\text{controller rail} = 0.5 + 0.1 + 0.2 + 0.0014 = 0.80\ \text{A}
:::

which is 27% of the rating.

:::{table} The loads of the two supplies of the example at the worst case, with the voltage range of each item.
:label: tbl-pw-loads

| Supply | Item | Current, A | Voltage range of the item, V | Source of the current |
| --- | --- | ---: | --- | --- |
| Servo rail, 5.0 V | Right aileron servo | 0.7 | 4.8 to 6.0 | invented datasheet, stalled |
| Servo rail, 5.0 V | Left aileron servo | 0.7 | 4.8 to 6.0 | invented datasheet, stalled |
| Servo rail, 5.0 V | Elevator servo | 0.7 | 4.8 to 6.0 | invented datasheet, stalled |
| Servo rail, 5.0 V | Rudder servo | 0.9 | 4.8 to 6.0 | invented datasheet, stalled |
| Servo rail, 5.0 V | **Sum (rating 4.0 A)** | **3.0** | | |
| Controller rail, 5.2 V | Flight controller | 0.5 | up to 6 | assumed |
| Controller rail, 5.2 V | Receiver | 0.1 | 3.5 to 10 | invented |
| Controller rail, 5.2 V | GPS unit | 0.2 | 4.7 to 5.2 | published |
| Controller rail, 5.2 V | Airspeed sensor | 0.0014 | 4.75 to 5.25 | published |
| Controller rail, 5.2 V | **Sum (rating 3.0 A)** | **0.80** | | |

:::

**At its source, the voltage of each rail is inside the range of every item on it.** The GPS unit accepts 4.7 to 5.2 V, so the controller rail is at its upper limit. The manufacturer sells the two parts as a set. State this limit in your report. The voltage that reaches an item is lower, because its leads lose some of it. The section on the wiring schedule checks the servos at that voltage.

**The ports of the flight controller have their own limit.** The receiver, the GPS unit, and the airspeed sensor draw their current through the flight controller. Its ports have two current limiters of 1.5 A each: one for the TELEM1 and GPS2 ports together, and one for all the other ports together (Holybro, n.d.-a). The three items of the example are on the second one and take 0.30 A, which is 20% of it. A team that adds a telemetry radio or a second sensor repeats this sum.

## The total power and the average

The RFP limits the electrical power of the propulsion system to 1,000 W. We check the whole draw from the battery against that number, which is the stricter reading. The worst case is full throttle on a full battery with every servo stalled. [Page 6.3](../chapter-6/matching.md) gives the propulsion system of the example 638 W and 40.7 A at full throttle on a full battery. This page uses that worst case for the power limit, for the rating of the battery leads, and for the wiring. The servo rail adds $5.0 \times 3.0 = 15.0$ W and the controller rail adds $5.2 \times 0.80 = 4.2$ W:

:::{math}
P = 638 + 15.0 + 4.2 = 657\ \text{W}
:::

This is 66% of the limit, and the propulsion system is 638 W of it. The BEC and the power module also lose some power in making their voltages, so the battery supplies a little more than the two rails use. Next to the propulsion system this is small. {numref}`fig-pw-loads` puts the four worst cases of this page next to their ratings.

:::{figure} figures/p73-rail-loads.svg
:label: fig-pw-loads
:alt: A horizontal bar chart of four loads at the worst case, each as a percentage of its rating or its limit. Servo rail: 3.0 amperes of 4.0, 75 percent. Controller rail: 0.80 amperes of 3.0, 27 percent. Ports of the flight controller: 0.30 amperes of 1.5, 20 percent. Electrical power: 657 watts of 1,000, 66 percent. Every bar ends to the left of a dashed line at 100 percent.
:width: 80%

Computed for the invented survey aircraft: the load of each supply at its worst case, as a share of its rating, and the total electrical power as a share of the limit of the RFP. The servo rail is the supply closest to its rating.
:::

The worst case sizes the supplies. The energy of the flight needs the average, and the average is much lower, because a servo in cruise holds a small load and moves little. The example assumes 0.15 A for each servo on average, an invented value that you replace with a measurement on the bench. The four servos then take $4 \times 0.15 = 0.6$ A, which is $5.0 \times 0.6 = 3.0$ W. The controller rail takes its 4.2 W all the time. The average power of the avionics is $3.0 + 4.2 = 7.2$ W. Over the 731 s that the mission of Chapter 3 spends in the air,

:::{math}
E = \frac{7.2 \times 731}{3600} = 1.46\ \text{Wh}
:::

which is 3.0% of the 48.84 Wh of the battery of [page 6.2](../chapter-6/motor-and-battery.md). It is a small share, and it comes out of the {term}`energy margin` if the mission energy of Chapter 3 did not count it.

## A BEC or a separate pack

The servo rail can be supplied in two ways. State your choice and its reason in your report.

The first way is the BEC of the speed controller, as in the example. Its datasheet states the current, the voltage, and the type. The type matters. A linear BEC lowers the voltage by turning the difference into heat:

:::{math}
:label: eq-pw-linear
P_\text{heat} = (V_\text{battery} - V_\text{rail})\, I
:::

With the full battery of the example and the worst case of the servo rail, a linear BEC would have to shed

:::{math}
P_\text{heat} = (16.8 - 5.0) \times 3.0 = 35.4\ \text{W}
:::

and still $(16.8 - 5.0) \times 0.6 = 7.1$ W at the average current. That is more heat than the servos use as power. A linear BEC suits a battery with few cells, where the difference is a few volts. A switching BEC converts the voltage with little loss, and the example needs one. If your BEC is linear, compute [](#eq-pw-linear) and compare it with what the datasheet allows.

The second way is a small battery for the servo rail, often called a receiver pack. The servos then keep their power when the propulsion battery is empty. The cost is the mass of the pack, one more battery to charge and check, and a switch. With a BEC, the controls lose power when the propulsion battery is empty, so keep the energy margin of Chapter 3.

## The wiring diagram

Now we connect the items. A {term}`wiring diagram` shows every electrical item of the register as a box and every run of wire between two boxes as a line. {numref}`fig-pw-wiring` is the diagram of the example.

:::{figure} figures/p73-wiring-diagram.svg
:label: fig-pw-wiring
:alt: A wiring diagram in three columns, with lines that have no arrowheads. In the left column thick solid lines, the battery supply, join the battery, the power module, the speed controller, and the motor: runs R1, R2, and R3. In the middle is the flight controller, one tall box divided into its ports at 5.2 volts above and its servo pins at 5.0 volts below. Dotted lines, the controller rail, are run R4 from the power module to the ports and runs R5, R6, and R7 from the ports to the GPS unit, the airspeed sensor, and the receiver, and a double line, the tubing T1, joins the airspeed sensor to the pitot probe below it. Dashed lines, the servo rail, are run R8 from the speed controller to the servo pins and runs R9 to R12 from the servo pins to the two aileron servos, the elevator servo, and the rudder servo.
:width: 75%

Schematic. The wiring diagram of the example: 12 runs, R1 to R12, and the tubing T1. The number in a box is its row in the register of [page 7.1](avionics-and-placement.md). The line style of a run shows its supply, so the diagram also reads without color. Every run that is not on the battery supply has one end at the flight controller.
:::

A wiring diagram follows five rules.

- **Every item of the register appears once.** An item without a line has no power or no signal.
- **Every run has a name.** The example uses R1 to R12. The same names appear in the {term}`wiring schedule`, a table with one row for each run, in the weight build-up, and on a label on the lead or cable itself.
- **The supply of each run can be seen.** Here the line style shows it.
- **The port at each end is named, on the diagram or in the schedule.** A flight controller has many ports of the same shape.
- **The tubing counts.** The pitot probe has no wire, but its two tubes have a length and a route.

Four words name the parts of the wiring. A run is one connection of the diagram. A lead is the wires fixed to an item. A cable is a separate part with a connector at each end. A wire is one conductor.

Run R8 carries a signal one way and power the other. It is the three-wire throttle lead of the speed controller. Its signal wire carries the throttle command from the flight controller to the speed controller. Its other two wires carry the 5.0 V of the BEC the other way, onto the servo rail.

## The wire gauge

Each run now needs a wire. Hobby wire is sized by its {term}`wire gauge`, in American wire gauge (AWG). A larger number is a thinner wire. The standard gives the diameter of the conductor for each gauge (ASTM International, 2018). The area $A$ of the conductor gives its resistance for each meter of length,

:::{math}
:label: eq-pw-resistance
R' = \frac{\rho}{A}
:::

with the resistivity of copper, $\rho = 1.724 \times 10^{-8}$ Ω·m. {numref}`tbl-pw-wire` lists the gauges of the example. The last column is the mass of the copper alone, with a density of 8.89 g/cm³.

:::{table} Copper wire by gauge: diameter and area of the conductor, resistance, and mass of the copper for each meter.
:label: tbl-pw-wire

| Gauge, AWG | Diameter, mm | Area, mm² | Resistance, Ω/m | Copper, g/m |
| ---: | ---: | ---: | ---: | ---: |
| 12 | 2.053 | 3.31 | 0.00521 | 29.41 |
| 14 | 1.628 | 2.08 | 0.00828 | 18.50 |
| 20 | 0.812 | 0.518 | 0.0333 | 4.60 |
| 22 | 0.644 | 0.326 | 0.0530 | 2.89 |
| 24 | 0.511 | 0.205 | 0.0842 | 1.82 |
| 26 | 0.405 | 0.129 | 0.1339 | 1.14 |
| 28 | 0.321 | 0.081 | 0.2129 | 0.72 |

:::

A wire that is too thin fails in two ways, and each one sets the gauge of a different kind of run.

**The wire gets hot.** A current $I$ turns $I^2 R'$ into heat in each meter of conductor. This sets the gauge of the short leads between the battery, the power module, the speed controller, and the motor. The largest current of the example is the 40.7 A of [page 6.3](../chapter-6/matching.md), at full throttle on a full battery. In 12 AWG this makes $40.7^2 \times 0.00521 = 8.6$ W of heat in each meter of conductor. In 20 AWG it would be 55 W in each meter. The safe current of a wire depends on its insulation and on how it is cooled, so we take it from the manufacturer. The leads of the power module are 12 AWG, and the manufacturer rates them and their connector for 30 A continuous and 60 A for less than one minute (Holybro, n.d.-e). In the mission of page 6.3 the motor runs at full power in the warm-up on the ground, 41.7 s, and in the takeoff, 4.2 s: together $41.7 + 4.2 = 45.9$ s, inside the minute of the short rating. The climb draws 11.2 A from the battery, inside the continuous rating. Full throttle in level flight is not. At full throttle the current falls as the speed rises, and even at the maximum level speed of 34.1 m/s on a full battery the motor draws 30.2 A from the battery, above the 30 A continuous rating. So the example keeps full throttle to less than a minute at a time. Put that limit in your preflight checklist.

**The voltage at the far end is too low.** The current goes out through one wire and comes back through another, so a run of length $L$ has the resistance of $2L$ of wire.

:::{prf:definition} Voltage drop
:label: def-voltage-drop

The {term}`voltage drop` of a run is the voltage lost in its wires, $\Delta V = I\,R'\,2L$. The item at the end of the run receives the voltage of the supply minus the drop.
:::

This sets the gauge of the long runs of the two rails. The example allows each run a drop of 3% of the voltage of its rail, an invented limit. For the battery leads the drop is not the problem: a 20 AWG lead from the battery to the power module would lose only 1.8% and would still overheat.

## Every run has a length and a mass

The voltage drop needs the length of the run, and so does the mass. A wire does not go straight from one item to the next. It follows the fuselage wall, the spar, and the ribs. A first estimate uses the positions of the register of [page 7.1](avionics-and-placement.md). It goes along the three axes one after the other and adds a {term}`service loop`, a little slack so the connector can be pulled and the item taken out:

:::{math}
:label: eq-pw-length
L = |\Delta x| + |\Delta y| + |\Delta z| + L_\text{loop}
:::

The example uses a service loop of 0.05 m. When the computer-aided design (CAD) model has the real routes, measure them there.

We work one run, R9, from the flight controller to the right aileron servo.

**Step 1, the length.** The two positions differ by 0.050 m along the fuselage, 0.536 m along the wing, and 0.074 m in height:

:::{math}
L = 0.050 + 0.536 + 0.074 + 0.05 = 0.710\ \text{m}
:::

{numref}`fig-pw-routing` draws the runs of the example on the top view of the aircraft.

:::{figure} figures/p73-routing.svg
:label: fig-pw-routing
:alt: The example aircraft from above, to scale, with the runs of the schedule drawn in the line styles of the wiring diagram. Thick solid lines for the battery supply join the motor, the speed controller, the power module, and the battery in the nose, and a dotted line, run R4, and a dashed line, run R8, go aft from there to the flight controller; four more runs go on aft to the receiver, the GPS unit, and the two tail servos. Run R9 leaves the flight controller, goes 0.050 meters forward and 0.536 meters out along the right wing to the aileron servo, with a note that adds 0.074 meters up and 0.05 meters of service loop to give 0.710 meters, and run R6 goes the same way to the airspeed sensor. Small squares mark the four connections undone at each assembly, at the battery and where R6, R9, and R10 cross the wing joint. Two markers on the position axis show the center of gravity of the wiring at 0.230 meters and of the items at 0.374 meters.
:width: 100%

Computed for the invented survey aircraft: the runs of the schedule on the top view of {numref}`fig-av-zones`, each drawn along the axes as in [](#eq-pw-length). Runs that share a stretch of the fuselage are drawn side by side, and the length of a run is measured between the positions of its two items. Three runs cross the wing joint, and the heavy battery leads in the nose put the center of gravity of the wiring ahead of that of the items.
:::

**Step 2, the voltage drop.** The run carries the stall current of the servo, 0.7 A. In 26 AWG, with 0.1339 Ω/m,

:::{math}
\Delta V = 0.7 \times 0.1339 \times 2 \times 0.710 = 0.133\ \text{V}
:::

This is 2.7% of the 5.0 V of the rail, inside the limit. In 28 AWG the same run would lose 4.2%, so 26 AWG is the thinnest wire that passes.

**Step 3, the mass.** The lead has three wires: supply, ground, and signal. The example multiplies the mass of the copper by 1.6 for the insulation and the connectors, an invented factor. Replace it by weighing a meter of your own cable. With the area in mm², the length in m, and the density of copper in g/cm³, the product is in grams:

:::{math}
m = 3 \times 0.129 \times 0.710 \times 8.89 \times 1.6 = 3.9\ \text{g}
:::

{numref}`tbl-pw-schedule` lists the runs and their connections, and {numref}`tbl-pw-schedule-wire` repeats these steps for every run. The current of each run is the worst case of the items it supplies.

:::{table} The wiring schedule of the example, part 1: the connections. I2C is the inter-integrated circuit bus, a two-wire data connection.
:label: tbl-pw-schedule

| Run | From, port | To, port | Supply | Wires |
| --- | --- | --- | --- | ---: |
| R1 | Battery, main lead | Power module, input | battery supply | 2 |
| R2 | Power module, output | Speed controller, battery leads | battery supply | 2 |
| R3 | Speed controller, motor leads | Motor, three leads | battery supply | 3 |
| R4 | Power module, six-pin cable | Flight controller, power port 1 | controller rail | 6 |
| R5 | Flight controller, GPS port 1 | GPS unit, ten-pin cable | controller rail | 10 |
| R6 | Flight controller, I2C port | Airspeed sensor, four-pin cable | controller rail | 4 |
| R7 | Flight controller, receiver input | Receiver, signal lead | controller rail | 3 |
| R8 | Speed controller, throttle lead with the BEC | Flight controller, servo output 3 | servo rail | 3 |
| R9 | Flight controller, servo output 1 | Right aileron servo, servo lead | servo rail | 3 |
| R10 | Flight controller, servo output 5 | Left aileron servo, servo lead | servo rail | 3 |
| R11 | Flight controller, servo output 2 | Elevator servo, servo lead | servo rail | 3 |
| R12 | Flight controller, servo output 4 | Rudder servo, servo lead | servo rail | 3 |

:::

:::{table} The wiring schedule of the example, part 2: the wire of each run. The length follows from the positions of the register and a service loop of 0.05 m. Supplied is the length of the cable or lead that comes with the item. The drop is the voltage drop at the current of the table, in percent of the voltage of the supply.
:label: tbl-pw-schedule-wire

| Run | Gauge, AWG | Current, A | Length, m | Supplied, m | Drop, % | Mass, g |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| R1 | 12 | 40.7 | 0.099 | leads of the module | 0.3 | 9.3 |
| R2 | 12 | 40.7 | 0.112 | leads of the module | 0.3 | 10.5 |
| R3 | 14 | 40.7 | 0.141 | made to length | not computed | 12.5 |
| R4 | 26 | 0.8 | 0.330 | 0.35 | 1.4 | 3.6 |
| R5 | 28 | 0.2 | 0.262 | 0.27 | 0.4 | 3.0 |
| R6 | 28 | 0.0014 | 0.537 | 0.30 | 0.0 | 2.5 |
| R7 | 28 | 0.1 | 0.140 | 0.15 | 0.1 | 0.5 |
| R8 | 22 | 3.0 | 0.392 | 0.40 | 2.5 | 5.4 |
| R9 | 26 | 0.7 | 0.710 | 0.25 | 2.7 | 3.9 |
| R10 | 26 | 0.7 | 0.710 | 0.25 | 2.7 | 3.9 |
| R11 | 26 | 0.7 | 0.387 | 0.25 | 1.5 | 2.1 |
| R12 | 26 | 0.9 | 0.434 | 0.25 | 2.1 | 2.4 |

:::

The battery leads R1 and R2 come with the power module, and the example takes them as long as the runs. The schedule counts their copper, so if the mass of the module on your datasheet includes its leads, count them only once. The motor leads, R3, carry a three-phase current that the speed controller shapes, so the table gives them a gauge and a mass and no voltage drop. Their gauge, 14 AWG, is invented: use at least the gauge of the motor leads of your speed controller. The lengths of the supplied cables are invented, except the 0.27 m of the cable of the GPS unit (Holybro, n.d.-c). Measure the cables in your own kit.

The schedule gives the total mass of the wiring, 59.7 g, and four results that the diagram does not show.

**Which supplied cables are too short.** In the example five are: the cable of the airspeed sensor, with 0.30 m against 0.537 m, and the leads of all four servos, with 0.25 m each. Each one needs an extension cable, which is a part to buy and one more connector that can come loose. The tubing T1 needs 0.165 m of the 0.40 m in the kit (Holybro, n.d.-d).

Run R6 needs a second look. It carries data, not power, so its voltage drop does not matter, but the bus on it is meant for short cables, and a long extension can corrupt the readings of the airspeed sensor. Test the sensor on the bench with the extension in place. The other way is to put the airspeed sensor next to the flight controller and run longer tubing from the probe.

**Which gauge each run needs.** {numref}`fig-pw-drop` shows the voltage drop of three runs of the servo rail against the gauge. Run R8 supplies the rail. It carries the current of all four servos, and it needs 22 AWG. In 24 AWG it would lose 4.0%.

:::{figure} figures/p73-voltage-drop.svg
:label: fig-pw-drop
:alt: A graph of the voltage drop in percent of the rail voltage against the wire gauge, with five gauges from 20 to 28 AWG and thinner wire to the right. Three curves rise to the right: a gray dash-dot curve with diamonds for run R8, the supply of the servo rail, from 1.6 percent to 10.0 percent, a black solid curve with circles for the aileron servo, run R9, from 0.7 to 4.2 percent, and a dotted curve with triangles for the rudder servo, run R12, from 0.5 to 3.3 percent. A horizontal dashed line marks the limit of 3 percent. A filled marker on each curve shows the gauge of the schedule, the thinnest one below the limit: 22 AWG for R8 and 26 AWG for R9 and R12.
:width: 85%

Computed for the invented survey aircraft: voltage drop of three runs of the servo rail at their worst-case current, against the wire gauge. The filled marker is the gauge of the schedule. Run R8 carries the current of all four servos, so it needs 22 AWG where a servo lead needs 26 AWG.
:::

**What each servo receives.** Each run passes its own limit, but the current to a servo goes through two runs: R8, which supplies the rail, and its own lead. With every servo stalled, R8 loses 0.125 V and R9 loses 0.133 V, together 0.258 V. The right aileron servo then receives $5.0 - 0.258 = 4.74$ V, which is below the 4.8 V of its datasheet. Page 7.2 checked the servos at the 5.0 V of the BEC. {numref}`tbl-pw-path` repeats that check at the voltage that reaches each servo, with the torque read on the straight line of page 7.2, extended a little below 4.8 V.

:::{table} The servo check of page 7.2 at the voltage that reaches each servo, with every servo stalled. The torque required is the one at the maximum level speed of page 7.2.
:label: tbl-pw-path

| Run | Servo | Drop in R8, V | Drop in its own run, V | Voltage at the servo, V | Torque there, N·cm | Torque required, N·cm | Torque margin |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| R9 | Right aileron servo | 0.125 | 0.133 | 4.74 | 25.3 | 21.1 | 20% |
| R10 | Left aileron servo | 0.125 | 0.133 | 4.74 | 25.3 | 21.1 | 20% |
| R11 | Elevator servo | 0.125 | 0.073 | 4.80 | 25.5 | 22.9 | 11% |
| R12 | Rudder servo | 0.125 | 0.105 | 4.77 | 48.8 | 36.7 | 33% |

:::

Every torque margin is smaller than at 5.0 V, and the elevator keeps the smallest, 11%. In the side gust of 5 m/s of page 7.2 the rudder servo needs 45.3 N·cm and keeps 8%. All of them stay positive. In normal flight the currents are far lower and so are the drops, but the check is made at the worst case, and it checks a path as well as a run.

**Which connections are undone at each assembly.** The wing of the example comes off for transport, and the battery comes out for charging. That makes four connections to undo and remake each time: the battery lead, R1, and at the wing the cable of the airspeed sensor, R6, and the two aileron leads, R9 and R10 ({numref}`fig-pw-routing`). Each needs a connector that can be reached, a label, and a line in the assembly checklist. A lead plugged into the wrong output moves the wrong surface.

## The wiring in the weight build-up

The wiring is now an item like any other. It has a mass, 59.7 g, and a position. A run follows its route of [](#eq-pw-length): along the fuselage first, then across and up to its item, where the service loop also lies. The part along the fuselage has its center of gravity at its middle, and the rest of the run is at the station of the item at its end. The runs of the example together have their center of gravity at $x$ = 0.230 m ({numref}`fig-pw-routing`).

{numref}`fig-pw-buildup` puts the wiring next to the other avionics.

:::{figure} figures/p73-buildup.svg
:label: fig-pw-buildup
:alt: A horizontal bar chart of the mass of the avionics of the example in grams, largest first. The four servos together 64, the wiring 59.7, the speed controller 48, the flight controller 34.6, the GPS unit 32, the power module 20, the pitot probe 9, the receiver 6, and the airspeed sensor 2.6. The bar of the wiring is hatched to set it apart.
:width: 80%

Computed for the invented survey aircraft: the avionics weight build-up with the wiring. The wiring, hatched, is the second heaviest entry.
:::

The items of the register weigh 216.2 g. With the wiring the avionics weigh

:::{math}
m = 216.2 + 59.7 = 275.9\ \text{g}
:::

which is 7.7% of the takeoff mass of 3.594 kg. The wiring is 22% of this group. A team that leaves it out underestimates its avionics by 59.7 g.

The position matters as much as the mass. The items alone have their center of gravity at $x$ = 0.374 m. The wiring is farther forward, because the heavy battery leads are in the nose, and it moves the center of gravity of the group to 0.343 m. A single allowance for "wiring" can have the right mass at the wrong position. The schedule gives both, and Chapter 8 takes both into the weight build-up.

:::{admonition} Your RFP
:class: rfp

Assignment A7 uses the methods of this page.

- Which part supplies each of your items, and at which voltage? Is that voltage inside the range of every item on the supply?
- What is the sum of the stall currents of your servos, and what is the rating of their supply?
- Is your BEC linear or switching? If it is linear, how much heat does it shed with a full battery?
- What is the total electrical power at your worst case, and how does it compare with the limit of the RFP?
- Which of the supplied cables are shorter than your runs? What do you need to buy?
- Which run of your aircraft has the largest voltage drop, and what does the item at its end receive? What torque does each servo have at the voltage that reaches it?
- How many connections do you undo each time you assemble the aircraft, and where are they?
- What are the mass and the center of gravity of your wiring, and are both in your weight build-up?
:::

:::{important} Summary
- The servo rail and the controller rail are each checked at their worst case. The sum of the currents is compared with the rating, the voltage with the range of every item, and the total power with the limit of the RFP.
- The wiring diagram names every run and shows its supply. The wiring schedule gives each run its ports, gauge, current, length, voltage drop, and mass.
- The current sets the gauge of the battery leads and the voltage drop sets the gauge of the long runs. The wiring enters the weight build-up with its mass and its position.
:::

:::{exercise} For discussion
:label: ex-power-wiring

1. A team replaces its four servos with larger ones that stall at 1.5 A each. Its BEC is rated for 5 A. What do you tell the team?
2. The same aileron lead is made twice as long. What happens to its voltage drop and to its mass? Which gauge change brings the drop back to about where it was?
3. A linear BEC makes 5 V from a battery of 2 cells. Use [](#eq-pw-linear) to explain why the same part fails on a battery of 6 cells.
4. The wing of the example comes off for transport. Which runs cross the joint between the wing and the fuselage, and what does each one need there?
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-7.html
:label: quiz-chapter-7
:width: 100%
:enumerated: false

Quiz on Chapter 7: eight questions, one at a time, with the explanation after each answer. It is not graded and nothing is recorded.
:::

## References

- ASTM International. (2018). *Standard specification for standard nominal diameters and cross-sectional areas of AWG sizes of solid round wires used as electrical conductors* (ASTM B258-18).
- Holybro. (n.d.-a). *Pixhawk 6C: Technical specification*. https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification
- Holybro. (n.d.-b). *Power module comparison*. https://docs.holybro.com/power-module-and-pdb/power-module-comparison
- Holybro. (n.d.-c). *M9N GPS*. https://holybro.com/products/m9n-gps
- Holybro. (n.d.-d). *Digital air speed sensor (MS5525DSO)*. https://holybro.com/products/digital-air-speed-sensor-ms5525dso
- Holybro. (n.d.-e). *Connector and wire rating*. https://docs.holybro.com/power-module-and-pdb/power-module/connector-and-wire-rating

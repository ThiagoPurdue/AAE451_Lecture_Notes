---
title: "7.3 Power and wiring"
short_title: 7.3 Power and wiring
---

[Page 7.1](avionics-and-placement.md) positioned the avionics and [page 7.2](servos-and-linkages.md) sized the servos. This page handles electrical power distribution and wiring: tracing how each component is powered, verifying every supply rail under worst-case current draw, constructing the wiring diagram, and assigning wire gauges, lengths, and masses so the wiring harness enters the weight build-up with an accurate mass and center of gravity.

:::{note} Key takeaways
- Propulsion battery voltage exceeds avionics ratings, so two separate regulated rails step it down: one dedicated to servos, and one for the flight controller and sensors.
- Verify every power rail under worst-case current draw, assuming all servos stall simultaneously on the servo rail.
- A wiring diagram maps every component, wire run, and power rail; a wiring schedule adds port assignments, gauges, lengths, voltage drops, and masses.
- Thermal current ratings size short, high-current battery wires, whereas allowable voltage drop sizes long, small-gauge avionics runs.
:::

## Two supplies from one battery

Our [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) flies on a 4-cell lithium polymer battery: 3.7 V nominal and 4.2 V fully charged per cell ([page 6.2](../chapter-6/motor-and-battery.md)), giving $4 \times 3.7 = 14.8$ V nominal and $4 \times 4.2 = 16.8$ V full. While the motor operates directly off pack voltage, avionics cannot: our servos accept 4.8 to 6.0 V, and the flight controller power input is capped at 6 V (Holybro, n.d.-a).

Two independent voltage regulators step pack voltage down for distinct component groups ({numref}`fig-pw-supplies`).

:::{prf:definition} Battery eliminator circuit
:label: def-bec

A {term}`battery eliminator circuit` (BEC) is a voltage regulator that steps propulsion battery voltage down to a steady low voltage for avionics, eliminating the need for a dedicated receiver battery. Most hobby speed controllers integrate a BEC.
:::

The first regulated supply is the {term}`servo rail`: the speed controller's internal BEC supplies 5.0 V to the flight controller's servo output rail (the flight controller itself supplies only PWM control signals on those pins, not power). The second supply is the {term}`controller rail`: the {term}`power module` installed inline between battery and speed controller regulates 5.2 V for the flight controller while sensing pack voltage and current (Holybro, n.d.-b). Through its peripheral ports, the flight controller distributes this 5.2 V rail to the receiver, Global Positioning System (GPS) unit, and airspeed sensor.

:::{figure} figures/p73-supplies.svg
:label: fig-pw-supplies
:alt: A block diagram in three columns. In the left column thick solid arrows, the battery supply, go down from the battery at 14.8 volts through the power module and the speed controller with its BEC to the motor. In the middle is one box, the flight controller, divided into two parts: its ports at 5.2 volts above and its servo pins at 5.0 volts below. A dotted arrow, the controller rail, goes from the power module to the ports and on to the GPS unit, the airspeed sensor, and the receiver in the right column. A dashed arrow, the servo rail, goes from the speed controller to the servo pins of the flight controller and on to the four servos.
:width: 75%

Schematic power architecture showing three isolated power domains: battery supply (motor), servo rail (speed-controller BEC), and controller rail (power module). Arrows indicate current flow; internally, the flight controller keeps the peripheral ports electrically isolated from the servo output pins.
:::

Separating these two regulated rails prevents brownouts. Whenever a servo actuates against aerodynamic load, its current spikes and pulls rail voltage down briefly; if the flight controller or receiver shared that rail and experienced a voltage dip, it could reboot mid-flight, causing total loss of control.

## The worst case of each supply

Size each voltage regulator for peak simultaneous current draw. On the servo rail, the worst case occurs if all servos hit {term}`stall torque` simultaneously during aggressive full-deflection maneuvering or following a linkage jam. Summing datasheet stall currents for our 3 small servos (0.7 A each) and one large servo (0.9 A; [page 7.2](servos-and-linkages.md)) gives

:::{math}
I_\text{servo rail} = 3 \times 0.7 + 0.9 = 3.0\ \text{A}
:::

Against our representative 4.0 A BEC rating, worst-case load uses 75% of available capacity.

We apply the same summation to the controller rail using datasheet specifications ({numref}`tbl-pw-loads`). The power module supplies up to 3.0 A at 5.2 V (Holybro, n.d.-b). The GPS unit draws under 0.2 A (Holybro, n.d.-c), and the airspeed sensor draws 0.0014 A (Holybro, n.d.-d). Because the flight controller datasheet omits operating current, our example assumes 0.5 A alongside 0.1 A for the receiver:

:::{math}
I_\text{controller rail} = 0.5 + 0.1 + 0.2 + 0.0014 = 0.80\ \text{A}
:::

representing just 27% of the power module's 3.0 A rating.

:::{table} Worst-case current loads and allowable voltage ranges across both regulated rails for the example aircraft.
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

**Source voltage compatibility.** At the regulator outputs, both rails fall within every connected device's rating. Note that the GPS unit accepts 4.7 to 5.2 V, placing the 5.2 V controller rail right at its upper limit (Holybro sells the flight controller, power module, and GPS as a matched kit, though this boundary should still be noted in your report). Actual terminal voltage at each component is slightly lower due to losses in the wires, which we verify in the wiring schedule below.

**Flight-controller port current limits.** Peripheral devices draw power through internal current limiters on the flight controller board. The Pixhawk 6C uses two 1.5 A limiters: one serving TELEM1 and GPS2 jointly, and a second serving all remaining peripheral ports (Holybro, n.d.-a). Our three peripherals share the second limiter at 0.30 A (20% of its rating). Adding a telemetry radio or extra payload sensor requires re-checking the relevant limiter.

## The total power and the average

The RFP caps propulsion electrical power at 1,000 W. Adopting the conservative interpretation, we compare total battery power (propulsion plus avionics) against that 1,000 W ceiling under the worst case: full throttle on a fully charged pack with all servos stalled. From [page 6.3](../chapter-6/matching.md), peak full-pack propulsion draw is 638 W at 40.7 A (the same worst case used below for battery wire ratings). Adding $5.0 \times 3.0 = 15.0$ W for the servo rail and $5.2 \times 0.80 = 4.2$ W for the controller rail gives

:::{math}
P = 638 + 15.0 + 4.2 = 657\ \text{W}
:::

or 66% of the 1,000 W limit, overwhelmingly dominated by the propulsion system. Regulator conversion losses add a small increment at the battery terminals, negligible beside 638 W. {numref}`fig-pw-loads` compares all four worst-case electrical loads against their respective limits.

:::{figure} figures/p73-rail-loads.svg
:label: fig-pw-loads
:alt: A horizontal bar chart of four loads at the worst case, each as a percentage of its rating or its limit. Servo rail: 3.0 amperes of 4.0, 75 percent. Controller rail: 0.80 amperes of 3.0, 27 percent. Ports of the flight controller: 0.30 amperes of 1.5, 20 percent. Electrical power: 657 watts of 1,000, 66 percent. Every bar ends to the left of a dashed line at 100 percent.
:width: 80%

Worst-case electrical loading for the example aircraft expressed as a percentage of component ratings and the RFP power ceiling. Among all regulated supplies, the servo rail sits closest to its rated limit.
:::

While worst-case current sizes regulators, mission energy depends on average power, which is far lower because servos draw minimal current while holding cruise trim. Assuming a representative 0.15 A average per servo (replace with bench measurements once built), all 4 servos draw $4 \times 0.15 = 0.6$ A ($5.0 \times 0.6 = 3.0$ W). Adding the continuous 4.2 W controller rail gives 7.2 W average avionics power. Over the 731 s airborne mission from Chapter 3, avionics energy totals

:::{math}
E = \frac{7.2 \times 731}{3600} = 1.46\ \text{Wh}
:::

just 3.0% of the 48.84 Wh battery from [page 6.2](../chapter-6/motor-and-battery.md). Although modest, this consumption draws directly from your {term}`energy margin` unless accounted for in Chapter 3.

## A BEC or a separate pack

Two architectures can power the servo rail; justify your team's selection in your report.

The first option uses the speed controller's built-in BEC, as in our example. Check three datasheet parameters: current rating, output voltage, and regulator topology (linear versus switching). A linear BEC drops excess voltage purely as waste heat:

:::{math}
:label: eq-pw-linear
P_\text{heat} = (V_\text{battery} - V_\text{rail})\, I
:::

On a fully charged 4S pack under our 3.0 A worst-case servo load, a linear BEC would have to dissipate

:::{math}
P_\text{heat} = (16.8 - 5.0) \times 3.0 = 35.4\ \text{W}
:::

and $(16.8 - 5.0) \times 0.6 = 7.1$ W even during steady cruise, shedding more heat than the servos consume as useful power. Linear BECs are practical only on low-cell-count batteries with small voltage drops; a 4S aircraft requires a high-efficiency switching BEC. If your chosen speed controller uses a linear BEC, evaluate [](#eq-pw-linear) against its thermal limit.

The second option adds a dedicated small receiver battery solely for the servo rail. This preserves flight control authority if the main propulsion pack depletes or fails, at the cost of extra battery mass, an additional switch, and another pack to charge and inspect before flight. Relying on a BEC means control power ends if the propulsion battery runs dry, reinforcing the importance of the Chapter 3 energy margin.

## When a supply fails

For each supply, find what the aircraft does when that supply fails. Your report must cover two cases.

**The BEC fails.** The servo rail falls to zero. The flight controller has its own supply and goes on computing and recording, but no surface moves, and the air pushes each one toward its floating angle. No procedure recovers the aircraft from that point, so the protection has to be in the design: a BEC with a margin over the stall current of all servos, connectors that cannot shake loose, a horn and linkage with no servo stalled at the end of its travel, and a separate pack if the margin is small.

**The speed controller reaches its cutoff.** Lithium polymer cells are damaged when they are discharged too far. The speed controller measures the voltage of the pack and cuts the motor when it falls to a set value, the {term}`low-voltage cutoff`. One controller of 40 A offers 9 V for three cells and 12 V for four, and warns by pulsing the motor (Horizon Hobby, n.d.). The BEC in the controller goes on feeding the servos. The aircraft has control and no thrust, and it has to glide to the field.

The cutoff compares the voltage *under load*. The example sets 3.0 V per cell, 12.0 V in total. At that voltage the motor draws about 25 A at full throttle, which takes $25 \times 0.028 = 0.7$ V inside the pack. Full throttle reaches the cutoff when the pack at rest still has $12.0 + 0.7 = 12.7$ V, or 3.2 V per cell. A pilot who applies full power for a second attempt at the landing can reach the cutoff in this way.

Three measures in the design and the procedure prevent a cutoff in flight:

- Give the flight controller its own battery limits, above the cutoff. In ArduPilot, `BATT_LOW_VOLT` acts when the voltage stays below a value for a set time, `BATT_LOW_MAH` acts on the capacity that is left, and `BATT_FS_LOW_ACT` chooses the action, such as a return to the launch point (ArduPilot, n.d.). Both limits need a power module that measures correctly.
- Land by time, with the energy margin of [Chapter 3](../chapter-3/mission-energy.md) still in the pack, and write the voltage and the time on the flight card.
- Charge fully before a flight. Some controllers set the cutoff as a share of the voltage at power-up, and a partly charged pack then moves the cutoff down.

## The wiring diagram

A {term}`wiring diagram` depicts every electrical item from the avionics register as a labeled block and every wire bundle between components as a numbered run ({numref}`fig-pw-wiring`).

:::{figure} figures/p73-wiring-diagram.svg
:label: fig-pw-wiring
:alt: A wiring diagram in three columns, with lines that have no arrowheads. In the left column thick solid lines, the battery supply, join the battery, the power module, the speed controller, and the motor: runs R1, R2, and R3. In the middle is the flight controller, one tall box divided into its ports at 5.2 volts above and its servo pins at 5.0 volts below. Dotted lines, the controller rail, are run R4 from the power module to the ports and runs R5, R6, and R7 from the ports to the GPS unit, the airspeed sensor, and the receiver, and a double line, the tubing T1, joins the airspeed sensor to the pitot probe below it. Dashed lines, the servo rail, are run R8 from the speed controller to the servo pins and runs R9 to R12 from the servo pins to the two aileron servos, the elevator servo, and the rudder servo.
:width: 75%

Schematic wiring diagram for the example aircraft showing all 12 wire runs (R1 to R12) and pneumatic tubing (T1). Box numbers match the [page 7.1](avionics-and-placement.md) register, and line styles distinguish power domains without relying on color. Every non-propulsion run terminates at the flight controller.
:::

A clean wiring diagram observes five conventions:

- **Every register item appears exactly once.** Any unconnected block reveals a missing power or signal link.
- **Every run carries a unique identifier** (here R1 through R12) echoed identically in the {term}`wiring schedule` table, the weight build-up, and physical wire tags on the aircraft.
- **Power domains are visually distinct**, here differentiated by line style.
- **Port names are identified at both ends** (on the diagram or in the schedule), preventing misconnection among identical connectors on the flight controller.
- **Pneumatic tubing is included.** Although the pitot probe is unpowered, its twin pressure tubes require routing and length tracking.

To keep terminology unambiguous: a *run* is one logical connection on the diagram, a *cable* is a group of wires, either permanently attached to a component or detachable with connectors at both ends, and a *wire* is an individual conductor.

Note that run R8 is bidirectional: this three-wire speed-controller throttle cable sends the PWM throttle command from the flight controller to the speed controller on its signal wire while carrying 5.0 V BEC power back to the flight controller's servo rail on its power and ground wires.

## The wire gauge

Wire conductors are specified by {term}`wire gauge` in American Wire Gauge (AWG), where larger gauge numbers correspond to thinner conductors. ASTM standards define conductor diameter and cross-sectional area $A$ for each gauge (ASTM International, 2018), determining resistance per meter as

:::{math}
:label: eq-pw-resistance
R' = \frac{\rho}{A}
:::

where copper resistivity is $\rho = 1.724 \times 10^{-8}$ Ω·m. {numref}`tbl-pw-wire` tabulates resistance and bare copper mass per meter (at copper density 8.89 g/cm³) for gauges used in this example.

:::{table} Properties of standard copper wire gauges: conductor diameter, cross-sectional area, resistance per meter, and bare copper mass per meter.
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

Undersized wire fails in two distinct ways, each governing a different class of runs.

**Overheating.** Carrying current $I$ dissipates $I^2 R'$ watts per meter of conductor. Thermal limits govern short, high-current runs connecting the battery, power module, speed controller, and motor. At our 40.7 A full-pack peak ([page 6.3](../chapter-6/matching.md)), 12 AWG wire dissipates $40.7^2 \times 0.00521 = 8.6$ W/m, whereas 20 AWG wire would dissipate a destructive 55 W/m. Because allowable current depends on insulation temperature rating and airflow, rely on manufacturer ratings. Our power module uses 12 AWG wires rated with its connectors for 30 A continuous and 60 A for bursts under one minute (Holybro, n.d.-e). In our mission profile (page 6.3), full-power warm-up (41.7 s) plus takeoff (4.2 s) totals $41.7 + 4.2 = 45.9$ s, clearing the one-minute burst limit, while climb draws only 11.2 A continuously. [Page 9.3](../chapter-9/mission-and-payload.md#the-full-throttle-burst) computes the climb at full throttle instead, and the burst then uses almost all of the one-minute limit. Continuous full-throttle level flight would exceed the continuous rating, however: even at the 34.1 m/s full-pack maximum speed, battery current remains 30.2 A (above 30 A). Accordingly, our aircraft restricts full throttle to bursts under one minute, an operational limit that belongs on the preflight checklist.

**Excessive voltage drop.** Because current travels out along the supply conductor and returns along ground, a run of length $L$ introduces resistance across $2L$ of wire.

:::{prf:definition} Voltage drop
:label: def-voltage-drop

The {term}`voltage drop` across a two-conductor power run of length $L$ is $\Delta V = I\,R'\,2L$. The downstream component receives supply voltage minus $\Delta V$.
:::

### How the mass of a wire grows with its length

Suppose that a run may lose $\Delta V$. The definition of the voltage drop with [](#eq-pw-resistance) gives the area that the wire needs, and the area times the length gives the mass of the copper:

:::{math}
:label: eq-pw-wire-mass
A = \frac{2\,\rho\,L\,I}{\Delta V} \qquad\qquad m = N\,\rho_\text{Cu}\,A\,L = \frac{2\,N\,\rho\,\rho_\text{Cu}\,I\,L^2}{\Delta V}
:::

where $N$ is the number of conductors and $\rho_\text{Cu}$ the density of copper. The mass grows with the *square* of the length, because a longer wire is also a thicker wire. Run R9 below has a length of 0.710 m, carries 0.7 A, and may lose 3% of 5.0 V, or 0.15 V:

:::{math}
A = \frac{2 \times 1.724 \times 10^{-8} \times 0.710 \times 0.7}{0.15} \times {10}^{6} = 0.114\ \text{mm}^2
:::

The next standard gauge is 26 AWG. A run of twice the length would need 0.228 mm² and four times the copper.

When heating sets the wire, the area depends only on the current and the mass grows with $L$. Those are the heaviest wires of the aircraft. Moving the speed controller 100 mm farther from the battery adds 9.4 g of 12 AWG cable. For these reasons the battery, the power module, the speed controller, and the motor sit close together, and the long distances are left to the signal wires. A pack with more cells helps every power cable: for the same power the current falls with the voltage, and the allowed drop, a share of the voltage, grows with it.

### Which limit sizes which run

Voltage drop sizes long, low-current servo and sensor runs. Our example enforces an illustrative 3% per-run voltage-drop limit. By contrast, voltage drop rarely sizes short battery wires: a 20 AWG battery-to-power-module wire would experience only a 1.8% drop yet fail thermally long before voltage loss mattered.

## Every run has a length and a mass

Evaluating voltage drop and harness mass requires wire run lengths. Because wiring routes orthogonally along fuselage walls, wing spars, and ribs rather than straight through open air, we estimate initial run length from [page 7.1](avionics-and-placement.md) register coordinates via Manhattan distance plus a {term}`service loop` allowance for connector mating and component removal:

:::{math}
:label: eq-pw-length
L = |\Delta x| + |\Delta y| + |\Delta z| + L_\text{loop}
:::

Our example adds a 0.05 m service loop; once harness paths are modeled in computer-aided design (CAD), replace estimates with measured CAD route lengths.

We illustrate the calculation for run R9, linking the flight controller to the right aileron servo.

**Step 1: Length.** Coordinate offsets are 0.050 m longitudinally, 0.536 m spanwise, and 0.074 m vertically:

:::{math}
L = 0.050 + 0.536 + 0.074 + 0.05 = 0.710\ \text{m}
:::

{numref}`fig-pw-routing` maps all 12 routed runs onto the planform view.

:::{figure} figures/p73-routing.svg
:label: fig-pw-routing
:alt: The example aircraft from above, to scale, with the runs of the schedule drawn in the line styles of the wiring diagram. Thick solid lines for the battery supply join the motor, the speed controller, the power module, and the battery in the nose, and a dotted line, run R4, and a dashed line, run R8, go aft from there to the flight controller; four more runs go on aft to the receiver, the GPS unit, and the two tail servos. Run R9 leaves the flight controller, goes 0.050 meters forward and 0.536 meters out along the right wing to the aileron servo, with a note that adds 0.074 meters up and 0.05 meters of service loop to give 0.710 meters, and run R6 goes the same way to the airspeed sensor. Small squares mark the four connections undone at each assembly, at the battery and where R6, R9, and R10 cross the wing joint. Two markers on the position axis show the center of gravity of the wiring at 0.230 meters and of the items at 0.374 meters.
:width: 100%

Scale top-view wiring routing on the {numref}`fig-av-zones` layout using orthogonal paths from [](#eq-pw-length). Parallel fuselage runs are offset visually for clarity. Three runs cross the removable wing joint, and heavy nose propulsion wires pull the wiring CG well forward of the avionics-components CG.
:::

**Step 2: Voltage drop.** Under the 0.7 A stall current, 26 AWG wire (0.1339 Ω/m) drops

:::{math}
\Delta V = 0.7 \times 0.1339 \times 2 \times 0.710 = 0.133\ \text{V}
:::

or 2.7% of the 5.0 V rail, satisfying our 3% limit. Dropping to 28 AWG would lose 4.2%, making 26 AWG the lightest acceptable gauge.

**Step 3: Mass.** A servo cable contains three conductors (power, ground, and signal). Multiplying bare copper mass by an illustrative factor of 1.6 for insulation and connectors (replace this factor by weighing a sample length of your actual cable) gives, with area in mm², length in m, and copper density in g/cm³:

:::{math}
m = 3 \times 0.129 \times 0.710 \times 8.89 \times 1.6 = 3.9\ \text{g}
:::

{numref}`tbl-pw-schedule` and {numref}`tbl-pw-schedule-wire` complete this schedule for all 12 runs, using worst-case downstream current for each run.

:::{table} Wiring schedule for the example aircraft, Part 1: port-to-port connections and conductor counts. I2C denotes the two-wire Inter-Integrated Circuit data bus.
:label: tbl-pw-schedule

| Run | From, port | To, port | Supply | Wires |
| --- | --- | --- | --- | ---: |
| R1 | Battery, main cable | Power module, input | battery supply | 2 |
| R2 | Power module, output | Speed controller, battery wires | battery supply | 2 |
| R3 | Speed controller, motor wires | Motor, three wires | battery supply | 3 |
| R4 | Power module, six-pin cable | Flight controller, power port 1 | controller rail | 6 |
| R5 | Flight controller, GPS port 1 | GPS unit, ten-pin cable | controller rail | 10 |
| R6 | Flight controller, I2C port | Airspeed sensor, four-pin cable | controller rail | 4 |
| R7 | Flight controller, receiver input | Receiver, signal cable | controller rail | 3 |
| R8 | Speed controller, throttle cable with the BEC | Flight controller, servo output 3 | servo rail | 3 |
| R9 | Flight controller, servo output 1 | Right aileron servo, servo cable | servo rail | 3 |
| R10 | Flight controller, servo output 5 | Left aileron servo, servo cable | servo rail | 3 |
| R11 | Flight controller, servo output 2 | Elevator servo, servo cable | servo rail | 3 |
| R12 | Flight controller, servo output 4 | Rudder servo, servo cable | servo rail | 3 |

:::

:::{table} Wiring schedule for the example aircraft, Part 2: wire sizing, lengths, voltage drops, and masses. Required lengths derive from register coordinates plus a 0.05 m service loop; "Supplied" lists stock cable lengths; voltage drop is expressed as a percentage of rail voltage at the tabulated current.
:label: tbl-pw-schedule-wire

| Run | Gauge, AWG | Current, A | Length, m | Supplied, m | Drop, % | Mass, g |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| R1 | 12 | 40.7 | 0.099 | wires of the module | 0.3 | 9.3 |
| R2 | 12 | 40.7 | 0.112 | wires of the module | 0.3 | 10.5 |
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

Note two accounting details. First, R1 and R2 represent the power module's built-in 12 AWG wires; if your datasheet module mass already includes them, do not double-count them in the weight build-up. Second, R3 carries three-phase switched current to the brushless motor, so standard DC voltage drop does not apply; choose at least the factory motor wire gauge of your speed controller (14 AWG here as an illustrative value). Stock cable lengths in the table are representative except for the published 0.27 m GPS cable (Holybro, n.d.-c); measure the actual harnesses in your kit.

Beyond establishing total wiring mass (59.7 g), the completed schedule reveals four practical integration findings that a schematic diagram alone misses:

**Short stock cables requiring extensions.** Five runs exceed their stock lengths: the airspeed sensor cable (0.537 m required versus 0.30 m supplied) and all four servo cables (0.25 m supplied). Each requires procuring an extension harness and adds an inline connector that must be secured against unplugging. By contrast, pitot tubing T1 needs only 0.165 m of the 0.40 m kit supply (Holybro, n.d.-d).

Run R6 warrants particular care: although its tiny current makes DC voltage drop negligible, the I2C data bus was designed for short board-to-board runs, and long extensions can introduce noise or communication errors. Bench-test the airspeed sensor with the full extension installed, or mount the sensor beside the flight controller and route longer pneumatic tubing from the pitot probe instead.

**Gauge sizing on shared supply runs.** {numref}`fig-pw-drop` compares voltage drop versus wire gauge across three servo-rail runs. Because R8 feeds all four servos jointly, it requires 22 AWG to stay below 3% (24 AWG would drop 4.0%), whereas individual servo cables pass with 26 AWG.

:::{figure} figures/p73-voltage-drop.svg
:label: fig-pw-drop
:alt: A graph of the voltage drop in percent of the rail voltage against the wire gauge, with five gauges from 20 to 28 AWG and thinner wire to the right. Three curves rise to the right: a gray dash-dot curve with diamonds for run R8, the supply of the servo rail, from 1.6 percent to 10.0 percent, a black solid curve with circles for the aileron servo, run R9, from 0.7 to 4.2 percent, and a dotted curve with triangles for the rudder servo, run R12, from 0.5 to 3.3 percent. A horizontal dashed line marks the limit of 3 percent. A filled marker on each curve shows the gauge of the schedule, the thinnest one below the limit: 22 AWG for R8 and 26 AWG for R9 and R12.
:width: 85%

Worst-case voltage drop versus wire gauge across three servo-rail runs, with filled markers indicating the selected schedule gauges. Shared feed run R8 requires 22 AWG to hold combined four-servo drop below 3%, whereas individual servo cables pass at 26 AWG.
:::

**Cumulative end-to-end voltage at each servo.** Even when individual runs clear their 3% limit, losses accumulate in series. Under simultaneous four-servo stall, R8 drops 0.125 V and R9 drops 0.133 V (0.258 V combined), leaving only $5.0 - 0.258 = 4.74$ V at the right aileron servo, slightly below its 4.8 V datasheet minimum. {numref}`tbl-pw-path` repeats the page 7.2 torque check at these reduced terminal voltages (extrapolating the linear torque-voltage curve slightly below 4.8 V).

:::{table} Re-evaluation of the page 7.2 maximum-speed servo torque check at actual terminal voltage under simultaneous four-servo stall.
:label: tbl-pw-path

| Run | Servo | Drop in R8, V | Drop in its own run, V | Voltage at the servo, V | Torque there, N·cm | Torque required, N·cm | Torque margin |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| R9 | Right aileron servo | 0.125 | 0.133 | 4.74 | 25.3 | 21.1 | 20% |
| R10 | Left aileron servo | 0.125 | 0.133 | 4.74 | 25.3 | 21.1 | 20% |
| R11 | Elevator servo | 0.125 | 0.073 | 4.80 | 25.5 | 22.9 | 11% |
| R12 | Rudder servo | 0.125 | 0.105 | 4.77 | 48.8 | 36.7 | 33% |

:::

Every torque margin tightens compared with the nominal 5.0 V check: the elevator drops to 11%, and under the page 7.2 5 m/s lateral gust (45.3 N·cm required), rudder margin drops to 8%. All margins remain positive. Although normal cruise currents cause negligible drop, worst-case sizing must always check complete end-to-end power paths rather than isolated runs.

**Field assembly disconnects.** Because the wing detaches for transport and the battery comes out for charging, four connections are mated and unmated every flight day: battery run R1, plus wing-joint runs R6, R9, and R10 ({numref}`fig-pw-routing`). Each requires an accessible connector, clear physical labeling, and an explicit preflight checklist verification, since swapping two servo cables reverses or misroutes control surfaces.

## The wiring in the weight build-up

With lengths and gauges established, the wiring harness enters the weight build-up as a standard component with known mass (59.7 g) and center of gravity. Following the orthogonal route of [](#eq-pw-length), the longitudinal segment along the fuselage has its CG at its midpoint, while the transverse, vertical, and service-loop segments sit at the endpoint station. Weighting all 12 runs yields an overall wiring CG at $x$ = 0.230 m ({numref}`fig-pw-routing`).

{numref}`fig-pw-buildup` compares wiring mass against every other avionics component.

:::{figure} figures/p73-buildup.svg
:label: fig-pw-buildup
:alt: A horizontal bar chart of the mass of the avionics of the example in grams, largest first. The four servos together 64, the wiring 59.7, the speed controller 48, the flight controller 34.6, the GPS unit 32, the power module 20, the pitot probe 9, the receiver 6, and the airspeed sensor 2.6. The bar of the wiring is hatched to set it apart.
:width: 80%

Avionics mass breakdown for the example aircraft including wiring. At 59.7 g, the harness (hatched) is the second-heaviest entry behind the four servos combined.
:::

Adding wiring to the 216.2 g component register brings total avionics mass to

:::{math}
m = 216.2 + 59.7 = 275.9\ \text{g}
:::

or 7.7% of the 3.594 kg takeoff mass. Wiring alone represents 22% of the avionics group; omitting it underestimates empty mass by 59.7 g.

Location matters equally. While avionics components alone have a combined CG at $x$ = 0.374 m, heavy 12 AWG and 14 AWG propulsion wires in the nose pull the overall avionics CG forward to 0.343 m. A single lumped "wiring" allowance might approximate total mass while misplacing its CG. Using the wiring schedule supplies both mass and station directly to the [weight build-up of Chapter 8](../chapter-8/mass-properties.md).

:::{admonition} Your RFP
:class: rfp

Assignment A7 applies the methods on this page.

- Which regulator powers each avionics component and at what voltage? Does every rail stay inside every connected component's voltage rating?
- What is the combined stall current of all servos, and how does it compare with your servo-rail regulator rating?
- Is your BEC linear or switching? If linear, how much heat must it dissipate on a full battery?
- What does your aircraft do when the BEC fails, and at what resting voltage of the pack does full throttle reach the cutoff of your speed controller?
- What is total worst-case electrical power draw, and how much margin remains below the RFP power limit?
- Which stock cables fall short of your routed lengths, and what extensions must your team procure?
- Which run suffers the largest voltage drop, what terminal voltage reaches each servo under worst-case load, and what torque margin remains?
- Which connectors must be mated during field assembly, and how will your team access and label them?
- What are the mass and CG station of your wiring harness, and are both captured in your weight build-up?
:::

:::{important} Summary
- Verify both regulated rails (servo and controller) under worst-case current draw, checking current ratings, voltage compatibility, port limiters, and the overall RFP power cap.
- Know what each failure does: without the BEC no surface moves, and at the low-voltage cutoff the motor stops while the servos still work.
- Document every connection in a wiring diagram and wiring schedule specifying ports, wire gauges, currents, lengths, voltage drops, and masses.
- Size short high-current battery wires by thermal rating and long avionics runs by cumulative voltage drop, then feed the resulting harness mass and CG directly into the weight build-up.
:::

:::{exercise} For discussion
:label: ex-power-wiring

1. A team upgrades its four servos to higher-torque units that stall at 1.5 A each while retaining a 5 A BEC. What design issue arises, and how should they resolve it?
2. Doubling the length of an aileron servo cable changes both its voltage drop and mass. By what factors do they change, and how many AWG steps thicker are needed to restore roughly the original voltage drop?
3. A linear 5 V BEC works reliably on a 2-cell (2S) battery. Using [](#eq-pw-linear), explain why moving that same BEC to a 6-cell (6S) battery causes thermal failure.
4. For the example aircraft's removable wing, identify every run crossing the wing-fuselage joint and specify the mechanical and operational provisions each connection requires.
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-7.html
:label: quiz-chapter-7
:width: 100%
:enumerated: false

Quiz on Chapter 7: eight questions, one at a time, with the explanation after each answer. It is not graded and nothing is recorded.
:::

## References

- ArduPilot. (n.d.). *Plane failsafe function*. https://ardupilot.org/plane/docs/apms-failsafe-function.html
- ASTM International. (2018). *Standard specification for standard nominal diameters and cross-sectional areas of AWG sizes of solid round wires used as electrical conductors* (ASTM B258-18).
- Horizon Hobby. (n.d.). *40-Amp Pro switch-mode BEC brushless ESC (EFLA1040B): Instruction manual*. https://assets.horizonhobby.com/on/demandware.static/-/Sites-horizon-master/default/dw098b94d7/Manuals/EFLA1040B_Manual.pdf
- Holybro. (n.d.-a). *Pixhawk 6C: Technical specification*. https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification
- Holybro. (n.d.-b). *Power module comparison*. https://docs.holybro.com/power-module-and-pdb/power-module-comparison
- Holybro. (n.d.-c). *M9N GPS*. https://holybro.com/products/m9n-gps
- Holybro. (n.d.-d). *Digital air speed sensor (MS5525DSO)*. https://holybro.com/products/digital-air-speed-sensor-ms5525dso
- Holybro. (n.d.-e). *Connector and wire rating*. https://docs.holybro.com/power-module-and-pdb/power-module/connector-and-wire-rating

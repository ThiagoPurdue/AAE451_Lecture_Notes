---
title: "1.1 The aircraft design process"
short_title: 1.1 Design process
---

An aircraft begins as a customer need and ends as a flying vehicle. This page outlines the stages between the two for a small electric uncrewed aircraft like the one your team designs, builds, and flight tests in this course. It also introduces the broader uncrewed aircraft system, because the airframe is only one part of what your team delivers.

:::{note} Key takeaways
- Development moves through five phases: conceptual design, preliminary design, detail design, build, and flight test. Each phase locks in more of the design, and late changes are progressively more expensive.
- An uncrewed aircraft system includes the aircraft plus its ground control station, radio links, launch and recovery equipment, and support equipment.
- Conceptual design is iterative: sketch concepts, size the aircraft, analyze performance, check requirements, and repeat until estimates converge and all requirements are met.
- A system is organized into subsystems and components. Requirements flow down from the system to its parts, while testing builds upward from components to flight test.
:::

## From a request to an aircraft that flies

A customer defines its goals and constraints in a request for proposal ({term}`RFP <Request for proposal>`), and the design team responds with an aircraft. Between the RFP and flight, development progresses through the five phases in {numref}`fig-design-phases`.

:::{figure} figures/p11-design-phases.svg
:label: fig-design-phases
:alt: Five boxes in a row joined by arrows, from left to right. Conceptual design: choose the layout; find the weight, the wing area, and the power. Preliminary design: analyze the chosen layout in each discipline. Detail design: design every part that will be built. Build: make the parts; assemble, weigh, and balance. Flight test: measure; compare with the predictions.
:width: 100%

Schematic of the five aircraft development phases. Each phase fixes more of the design than the previous one, with the highest-impact decisions made earliest (design phases follow Raymer, 2018).
:::

- **{term}`Conceptual design`.** Starting from the requirements and a blank sheet, the team selects the overall layout (wing placement, tail configuration, and motor and battery locations) and establishes initial estimates of weight, wing area, and power. Multiple candidate concepts are evaluated and narrowed down.
- **{term}`Preliminary design`.** The overall layout is frozen, and each discipline (aerodynamics, stability and control, propulsion, structures, and performance) analyzes the same configuration in greater depth. Refined calculations replace early conceptual estimates, and the design is adjusted wherever discrepancies appear.
- **{term}`Detail design`.** Every physical part is fully defined, down to individual ribs, spars, joints, and wiring harnesses, producing drawings or CAD models ready for fabrication.
- **Build.** The team fabricates components, assembles the aircraft, and measures its actual weight and center of gravity. This weigh-in provides the first physical check against design predictions.
- **Flight test.** The aircraft flies, and the team measures takeoff distance, airspeeds, climb performance, and flight duration, comparing each result against predictions and requirements.

For a commercial transport aircraft, these phases span many years across dedicated engineering teams. For a small aircraft weighing a few kilograms, a single team completes all five phases in this course.

Two practical lessons follow from this sequence. First, the highest-impact decisions happen earliest, when design knowledge is lowest; layout and wing area are chosen in conceptual design before a single part is drawn. Second, changes become more expensive in each subsequent phase. Shifting the wing on a sketch takes a minute, whereas moving it after fabrication requires rebuilding the fuselage. Careful work on requirements and conceptual design prevents costly rework later.

## The uncrewed aircraft system

What your team delivers is more than an airframe. Without an onboard pilot, the aircraft relies on an operator at a ground station, radio links for command and telemetry, and ground support equipment before and after every flight.

:::{prf:definition} Uncrewed aircraft system
:label: def-uas

An {term}`uncrewed aircraft system` (UAS) consists of an uncrewed aircraft together with everything required to fly its mission: ground control station, radio links, launch and recovery equipment, and support equipment.
:::

U.S. aviation regulations use the term "unmanned" for the same concept. These notes use "uncrewed," retaining "unmanned" only when quoting regulations directly.

:::{figure} figures/p11-uas-elements.svg
:label: fig-uas-elements
:alt: A dashed boundary labeled uncrewed aircraft system (UAS) holds five boxes. At the top, the uncrewed aircraft (airframe, propulsion and battery, flight controller, sensors) with the payload box attached to its right side. Below it, the ground control station (pilot, transmitter, computer). An arrow labeled commands goes up from the ground control station to the aircraft, and an arrow labeled telemetry comes down. At the bottom left, launch and recovery equipment (launcher or net, if needed). At the bottom right, support equipment (charger, spare batteries, tools, transport case). A line under the boundary reads: outside the system, the flying site, the airspace and its rules, the weather, other aircraft.
:width: 90%

Schematic of the elements inside a small UAS boundary. Every element constrains the aircraft design, while external factors outside the boundary are fixed.
:::

{numref}`fig-uas-elements` shows the elements of a small UAS:

- **Uncrewed aircraft**: airframe, motor, propeller, battery, flight controller, sensors, and payload.
- **{term}`Ground control station`**: pilot, radio transmitter, and often a ground computer displaying aircraft position and telemetry.
- **Radio links**: uplink for control commands and downlink for telemetry (position, airspeed, battery voltage).
- **Launch and recovery equipment**: a catapult, net, or parachute for aircraft without landing gear. Because the course aircraft takes off and lands on its own gear, no external launch or recovery equipment is required.
- **Support equipment**: charger, spare batteries, field tools, and transport case.

Every system element constrains the airframe. The transport case limits maximum component length, and the radio link and visual line of sight limit operating range. Teams that design the airframe in isolation often discover these constraints too late.

External factors outside the system boundary, including the flying site, airspace rules, weather, and nearby traffic, cannot be altered by the team and must be captured in the requirements. For example, runway length and surface conditions directly constrain takeoff and landing distances.

Austin (2010) and Gundlach (2012) cover full UAS design in detail.

## What small means

In aviation regulation, "small" has a specific legal definition that determines which rules govern flight operations. In the United States, the Federal Aviation Administration (FAA) defines a small unmanned aircraft as one weighing less than 55 lb (about 25 kg) at takeoff, including all onboard and attached equipment (14 CFR 107.3, Part 107).

The U.S. Department of Defense classifies uncrewed aircraft into five groups based on gross takeoff weight ({numref}`tbl-uas-groups`).

:::{table} Weight limits of U.S. Department of Defense uncrewed aircraft groups (U.S. Department of Defense, 2011, Figure 1). Operating altitude and airspeed limits also apply but are not shown.
:label: tbl-uas-groups

| Group | Maximum gross takeoff weight |
| --- | --- |
| 1 | Up to 20 lb |
| 2 | 21 to 55 lb |
| 3 | Below 1,320 lb |
| 4 and 5 | Above 1,320 lb |

:::

The course RFP limits {term}`maximum takeoff weight` to 58.84 N, or 6 kg (13.2 lb), placing the aircraft in the FAA small unmanned aircraft category and DoD Group 1 by weight.

## What changes when the aircraft is small and electric

Most aircraft design textbooks focus on crewed, fuel-burning aircraft. The overall design process still applies to small electric aircraft, but several physical differences alter the equations and sizing trades:

- **Constant weight in flight.** A battery weighs the same whether charged or depleted. Unlike fuel-burning aircraft that grow lighter as fuel is consumed, electric aircraft require constant-weight sizing and range formulations.
- **Limited onboard energy.** Batteries have much lower specific energy than liquid fuel, so flights last minutes and the battery makes up a significant fraction of total weight.
- **Low Reynolds number aerodynamics.** Small chord lengths and low flight speeds place the wing well below crewed-aircraft Reynolds numbers. Airfoil data measured for full-scale aircraft do not apply; use data collected at the Reynolds number of your wing.
- **No onboard crew.** Instead of a cockpit and seats, the fuselage houses a flight controller, receiver, sensors, and wiring, all of which require volume, power, and careful placement to control the center of gravity.
- **Lightweight hand-built construction.** Airframes are fabricated from foam, balsa, plywood, carbon tubes, and 3D-printed plastic. Because flight loads are small, minimum part thicknesses are often governed by handling, cutting, and bonding rather than structural stress.
- **Rapid prototyping.** Low material cost and short build times allow your team to build, fly, measure, and refine an aircraft within the course, comparing analytical predictions directly against flight-test data.

## The conceptual design loop

Most lectures in this course cover conceptual design, which is inherently iterative ({numref}`fig-design-loop`).

:::{figure} figures/p11-design-loop.svg
:label: fig-design-loop
:alt: Flow chart from top to bottom. A start box, requirements and concept of operations, leads to step 1, sketch concepts and select one, then step 2, size it (weight, wing area, power), then step 3, analyze it (aerodynamics, propulsion, weights, stability, performance), then a decision diamond that asks whether it meets the requirements. The answer yes leads down to the end box, starting point of preliminary design. The answer no, change the design, leads back around the right side to step 2.
:width: 75%

Schematic of the conceptual design loop. Step 2 relies on initial estimates that Step 3 replaces with calculated values, iterating until predictions converge and requirements are satisfied.
:::

Starting from the requirements and concept of operations (covered on the next two pages), the loop proceeds through three steps:

1. **Sketch concepts and select one.** Develop several candidate layouts capable of flying the mission and compare them against the requirements.
2. **Size the aircraft.** Determine the weight, wing area, and power required to meet performance constraints.
3. **Analyze the design.** Compute aerodynamics, propulsion, component weights, stability, and mission performance for the sized aircraft.

Results from Step 3 are checked against every requirement. If any requirement is missed, the team modifies the design and returns to Step 2; once all requirements are met, the design moves into preliminary design. If no sizing satisfies the requirements, the team returns to Step 1 to explore a different concept or consults the customer about the limiting requirement.

The first pass through Step 2 depends on estimates: an empty weight fraction from historical data, a preliminary drag coefficient, and assumed motor and propeller efficiencies. Step 3 replaces each estimate with a calculated value. Whenever computed values diverge from earlier assumptions, sizing must be repeated until the numbers converge and all requirements are satisfied.

Sizing an aircraft only once leaves the sizing weight inconsistent with the component weight buildup, so neither model accurately reflects the aircraft you will build.

## Before the design starts

In industry, three studies precede conceptual design, and the same logic applies to a small UAS:

- **Market analysis.** Identify target users, expected demand, and competing solutions. A small imaging UAS competes not only with other drones, but also with crewed aircraft, satellites, and ground inspections.
- **Business case.** Compare development and recurring production costs against what customers are willing to pay.
- **Feasibility.** Verify that requirements are achievable within available technology, budget, and schedule. For an electric aircraft, the first feasibility check is whether a vehicle within the weight limit can carry the payload for the required mission duration.

In this course, the RFP handles much of the market and business framing by defining the customer, mission, and weight, size, power, and cost limits. Feasibility remains the team's responsibility: early in conceptual design, you must verify that a single aircraft can satisfy all constraints simultaneously.

## A system and its levels

Both the complete UAS ({numref}`fig-uas-elements`) and the aircraft inside it are engineering systems. Organizing them into levels clarifies where each requirement applies and who on the team owns each interface.

:::{prf:definition} System
:label: def-system

A {term}`system` is a collection of interacting parts that together perform a function none of the parts can accomplish alone.
:::

:::{figure} figures/p11-system-levels.svg
:label: fig-system-levels
:alt: Four rows joined by arrows pointing down, each with a level name and its examples. Level 1, system of systems: the uncrewed aircraft system at its flying site, with the aircraft, the ground control station, the radio links, and the support equipment. Level 2, system: the uncrewed aircraft. Level 3, subsystem: airframe, propulsion, electrical power, flight control and avionics, payload bay, landing gear. Level 4, component: wing, tail, fuselage, motor, propeller, battery, speed controller, servos, flight controller, wheels.
:width: 85%

Schematic of system hierarchy levels. Each level consists of parts from the level below, so a top-level requirement decomposes into multiple lower-level requirements.
:::

{numref}`fig-system-levels` divides a small UAS into four levels. Level 1 is the full UAS operating at its flying site alongside external systems outside the team's control. The aircraft sits at Level 2 (the system level). Your team designs Levels 2 through 4 and supplies the ground elements at Level 1.

Requirements flow downward through these levels. A system-level takeoff distance requirement decomposes into subsystem requirements: thrust from propulsion, lift from the airframe, and low rolling resistance from landing gear. Testing flows upward, beginning with component bench tests, moving to subsystem integration, and ending with full-system flight testing.

The hierarchy also highlights subsystem interfaces. Wherever two subsystems meet, their mechanical or electrical interfaces must match: motor mount to firewall, battery connector to speed controller, and servo arm to control horn. Assigning a single owner to each interface ensures both sides are designed to matching dimensions.

Sadraey (2013) presents an aircraft design methodology built around this systems perspective.

:::{admonition} Your RFP
:class: rfp

Read the entire RFP carefully before sketching any concepts, then answer these questions as a team:

- Who is the customer, and what mission must the aircraft perform?
- Which elements of {numref}`fig-uas-elements` are supplied under the RFP, and which must your team design or provide?
- The RFP caps maximum takeoff weight at 58.84 N (6 kg). What other limits does it impose, and which can be verified with a tape measure or scale before first flight?
- What requirements govern how the aircraft is stored, transported, and assembled for flight?
:::

:::{important} Summary
- Five development phases take an aircraft from requirements to flight test. Early conceptual decisions carry the largest impact, and changes grow more costly in every later phase.
- Your team delivers a complete UAS: ground control station, radio links, support equipment, and flying-site conditions all constrain the airframe.
- Conceptual design iterates between sizing and analysis until assumed values match computed results and every requirement is met.
:::

:::{exercise} For discussion
:label: ex-design-process

1. Choose a commercially available small uncrewed aircraft and list all elements of its UAS. Which elements are not onboard the aircraft?
2. During fabrication, a team discovers that the battery does not fit inside the fuselage. In which phase should this issue have been caught, and what check would have prevented it?
3. Give an example of a conceptual design decision that is expensive to change after fabrication and one that is inexpensive to change.
:::

## References

- Austin, R. (2010). *Unmanned Aircraft Systems: UAVS Design, Development and Deployment*. Wiley.
- Code of Federal Regulations, Title 14, Part 107, *Small Unmanned Aircraft Systems*. Section 107.3, Definitions. https://www.ecfr.gov/current/title-14/section-107.3
- Gundlach, J. (2012). *Designing Unmanned Aircraft Systems: A Comprehensive Approach*. American Institute of Aeronautics and Astronautics.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics.
- Sadraey, M. H. (2013). *Aircraft Design: A Systems Engineering Approach*. Wiley.
- U.S. Department of Defense (2011). *Unmanned Systems Integrated Roadmap FY2011-2036*, Reference Number 11-S-3613. Section 3.3, Figure 1.

---
title: "1.1 The aircraft design process"
short_title: 1.1 Design process
---

An aircraft starts as a request from someone who needs it and ends as a machine that flies. This page describes the steps between the two for a small electric uncrewed aircraft, the kind your team designs, builds, and flight tests in this course. It also defines the uncrewed aircraft system, because the aircraft is only one part of what your team delivers.

:::{note} What to take from this page
- The work goes through five phases: conceptual design, preliminary design, detail design, build, and flight test. Each phase decides more of the aircraft, and changes cost more in each later one.
- An uncrewed aircraft system is the aircraft together with its ground control station, its radio links, its launch and recovery equipment, and its support equipment.
- Conceptual design is a loop. We sketch, size, analyze, compare with the requirements, and repeat until the design meets them.
- A system is made of subsystems and components. Requirements are passed down from the system to its parts, and tests start at the parts and work up.
:::

## From a request to an aircraft that flies

A customer states what they need in a request for proposal ({term}`RFP <Request for proposal>`). The design team answers with an aircraft. Between the two, the work goes through the five phases of {numref}`fig-design-phases`.

:::{figure} figures/p11-design-phases.svg
:label: fig-design-phases
:alt: Five boxes in a row joined by arrows, from left to right. Conceptual design: choose the layout; find the weight, the wing area, and the power. Preliminary design: analyze the chosen layout in each discipline. Detail design: design every part that will be built. Build: make the parts; assemble, weigh, and balance. Flight test: measure; compare with the predictions.
:width: 100%

Schematic. Each phase decides more of the aircraft than the one before it. The choices with the largest effect are made at the left. The three design phases follow Raymer (2018).
:::

- **{term}`Conceptual design`.** We start with the requirements and a blank sheet. We choose the layout of the aircraft: where the wing goes, what tail it has, and where the motor and the battery sit. We also find the first values of its weight, its wing area, and its power. Several concepts are compared, and most are dropped.
- **{term}`Preliminary design`.** The layout no longer changes. Each discipline (aerodynamics, stability and control, propulsion, structures, and performance) analyzes the same aircraft in more depth. Better numbers replace the estimates of conceptual design, and the design is corrected where the two disagree.
- **{term}`Detail design`.** Every part that will be built is designed, down to each rib, spar, joint, and wire. The result is a set of drawings or CAD models that someone can build from.
- **Build.** The team makes the parts, assembles the aircraft, weighs it, and finds its center of gravity. The measured weight and balance are the first test of the design, because we can compare them with the predicted values.
- **Flight test.** The aircraft flies, and the team measures the takeoff distance, the speeds, the climb, and the flight time. Each measurement is compared with the prediction and with the requirement.

For a transport aircraft these phases take many years, and a separate group of engineers works on each one. For an aircraft of a few kilograms, one team goes through all five in this course.

Notice two things about the order. First, the choices with the largest effect on the aircraft come earliest, when we know the least about it. The layout and the wing area are chosen in conceptual design, before any part is drawn. Second, changes cost more in each later phase. Moving the wing on a sketch takes a minute. Moving it after the fuselage is built means building a new fuselage. This is why we spend time on the requirements and on conceptual design before we cut any material.

## The uncrewed aircraft system

We need a name for what your team delivers, because it is more than an airframe. An aircraft with no pilot on board cannot do its mission alone. Someone on the ground commands it through a radio link, and it needs equipment on the ground before and after each flight.

:::{prf:definition} Uncrewed aircraft system
:label: def-uas

An {term}`uncrewed aircraft system` (UAS) is an uncrewed aircraft and everything it needs to fly its mission. That is the ground control station, the radio links, the launch and recovery equipment, and the support equipment.
:::

The regulations of the United States use the word "unmanned" for the same thing. These notes use "uncrewed," and keep "unmanned" where a regulation is quoted.

:::{figure} figures/p11-uas-elements.svg
:label: fig-uas-elements
:alt: A dashed boundary labeled uncrewed aircraft system (UAS) holds five boxes. At the top, the uncrewed aircraft (airframe, propulsion and battery, flight controller, sensors) with the payload box attached to its right side. Below it, the ground control station (pilot, transmitter, computer). An arrow labeled commands goes up from the ground control station to the aircraft, and an arrow labeled telemetry comes down. At the bottom left, launch and recovery equipment (launcher or net, if needed). At the bottom right, support equipment (charger, spare batteries, tools, transport case). A line under the boundary reads: outside the system, the flying site, the airspace and its rules, the weather, other aircraft.
:width: 90%

Schematic. The aircraft is one of the elements inside the boundary, and each of the others sets limits on it. What lies outside the boundary cannot be changed by the team.
:::

{numref}`fig-uas-elements` shows the elements of a small UAS:

- **The uncrewed aircraft**: the airframe, the motor, the propeller, the battery, the flight controller, and the sensors. It carries the payload.
- **The {term}`ground control station`**: the pilot, the transmitter, and often a computer that shows where the aircraft is and how it is doing.
- **The radio links**: commands go up to the aircraft, and telemetry (position, speed, battery voltage) comes down.
- **Launch and recovery equipment**: a launcher, a net, or a parachute, for an aircraft with no landing gear. The aircraft of this course takes off and lands on its own landing gear, so it needs none.
- **Support equipment**: the charger, the spare batteries, the tools, and the case the aircraft travels in.

Each element sets limits on the aircraft. The transport case sets the length of the largest part. The radio link and the pilot's line of sight set how far the aircraft can go. If you design the airframe alone, you find these limits after the aircraft is built.

Outside the boundary are the things the system has to accept: the flying site, the airspace and its rules, the weather, and other aircraft. The team cannot change them, and the requirements have to account for them. The field, for example, sets the takeoff and landing distances.

Austin (2010) and Gundlach (2012) cover the design of the whole system in depth.

## What small means

The word "small" has a legal meaning, and it tells us which rules apply. In the United States, the Federal Aviation Administration (FAA) calls an unmanned aircraft small when it weighs less than 55 lb on takeoff, about 25 kg (14 CFR 107.3). The weight includes everything on board or attached to it. The definition is in Part 107, the part of the regulations on small unmanned aircraft systems.

The U.S. Department of Defense sorts uncrewed aircraft into five groups. {numref}`tbl-uas-groups` gives the weight limits of the groups.

:::{table} Weight limits of the uncrewed aircraft groups of the U.S. Department of Defense. Values from U.S. Department of Defense (2011), Figure 1. The groups also have limits on operating altitude and speed, which are not shown.
:label: tbl-uas-groups

| Group | Maximum gross takeoff weight |
| --- | --- |
| 1 | Up to 20 lb |
| 2 | 21 to 55 lb |
| 3 | Below 1,320 lb |
| 4 and 5 | Above 1,320 lb |

:::

The RFP of this course limits the {term}`maximum takeoff weight` to 58.84 N, a mass of 6 kg (13.2 lb). An aircraft at that limit is a "small unmanned aircraft" for the FAA, and it falls in Group 1 by weight.

## What changes when the aircraft is small and electric

Most aircraft design textbooks are written for aircraft that carry people and burn fuel. The method still applies to a small electric aircraft, but several things change, and they change the numbers.

- **The weight does not change in flight.** A battery weighs the same full and empty. An aircraft that burns fuel gets lighter as it flies, and the classic sizing and range equations are built on that. For an electric aircraft we use the forms written for a constant weight.
- **The energy on board is small.** A battery stores far less energy per kilogram than fuel. The flight lasts minutes, and the battery is a large share of the weight.
- **The wing works at a low Reynolds number.** The wing is small and slow, so its Reynolds number is far below that of a crewed aircraft. Airfoil data measured for crewed aircraft do not apply. We use data taken at the Reynolds number of our wing.
- **There is no crew on board.** The aircraft has no cockpit and no seats. In their place it carries a flight controller, a receiver, sensors, and wiring. They need space and power, and their position moves the center of gravity.
- **The structure is light and built by hand.** The parts are foam, balsa, plywood, carbon tubes, and printed plastic. The loads are small, so the thickness of many parts is set by what you can cut, handle, and glue.
- **A prototype is cheap and quick to build.** The team can build, fly, measure, and correct within the course. This is why the course ends with a flight test. You compare your predictions with measurements of your own aircraft.

## The conceptual design loop

Most of the lectures of this course apply to conceptual design, and conceptual design is a loop. {numref}`fig-design-loop` shows it.

:::{figure} figures/p11-design-loop.svg
:label: fig-design-loop
:alt: Flow chart from top to bottom. A start box, requirements and concept of operations, leads to step 1, sketch concepts and select one, then step 2, size it (weight, wing area, power), then step 3, analyze it (aerodynamics, propulsion, weights, stability, performance), then a decision diamond that asks whether it meets the requirements. The answer yes leads down to the end box, starting point of preliminary design. The answer no, change the design, leads back around the right side to step 2.
:width: 75%

Schematic. The sizing of step 2 uses estimates that the analysis of step 3 replaces. The loop is repeated until the two agree and the requirements are met.
:::

The loop starts from the requirements and the concept of operations, which are the subject of the next two pages. Then:

1. **Sketch concepts and select one.** The team draws several layouts that could do the mission and compares them against the requirements.
2. **Size it.** We find the weight, the wing area, and the power the aircraft needs to meet the requirements.
3. **Analyze it.** We compute the aerodynamics, the propulsion, the weights, the stability, and the performance of the sized aircraft.

The result of step 3 is compared with the requirements. If the aircraft does not meet them, we change the design and return to step 2. If it does, the design becomes the starting point of preliminary design. When no sizing meets the requirements, the team goes back to step 1 for another concept, or to the customer to discuss the requirement.

The first pass through step 2 uses estimates. They are an empty weight fraction from similar aircraft, a drag coefficient from a simple model, and an efficiency for the motor and the propeller. Step 3 replaces each estimate with a computed value. When a computed value differs from its estimate, the sizing is repeated with the new value. The loop ends when the numbers stop changing and the aircraft meets the requirements.

If you size the aircraft once and never go back, the weight in your sizing and the weight in your mass table will not agree. Neither one will describe the aircraft you build.

## Before the design starts

A company does three studies before it starts a design. They apply to a small UAS as much as to a transport aircraft.

- **The market.** Who would use the aircraft, how many they would buy, and what they use today. A small UAS that takes pictures competes with other small UAS, with crewed aircraft, with satellites, and with a person walking the field.
- **The business case.** What the development and each aircraft cost, compared with what the customer will pay.
- **Feasibility.** Whether the requirements can be met with the technology, the budget, and the time available. For an electric aircraft, the first check is often whether an aircraft of the allowed weight can carry the payload for the time the mission takes.

In this course the RFP does part of this work for you. It names the customer and the mission, and it sets the limits on weight, size, power, and cost. Feasibility stays with the team. Early in conceptual design you find out whether one aircraft can meet all of the limits at once.

## A system and its levels

The UAS of {numref}`fig-uas-elements` is a system, and so is the aircraft inside it. We need the idea of levels to say where a requirement applies and who on the team is responsible.

:::{prf:definition} System
:label: def-system

A {term}`system` is a set of parts that work together to do something that none of them does alone.
:::

:::{figure} figures/p11-system-levels.svg
:label: fig-system-levels
:alt: Four rows joined by arrows pointing down, each with a level name and its examples. Level 1, system of systems: the uncrewed aircraft system at its flying site, with the aircraft, the ground control station, the radio links, and the support equipment. Level 2, system: the uncrewed aircraft. Level 3, subsystem: airframe, propulsion, electrical power, flight control and avionics, payload bay, landing gear. Level 4, component: wing, tail, fuselage, motor, propeller, battery, speed controller, servos, flight controller, wheels.
:width: 85%

Schematic. Each level is made of the parts of the level below it, so a requirement written at one level becomes several requirements one level down.
:::

{numref}`fig-system-levels` shows four levels for a small UAS. Level 1 is the whole UAS at its flying site, where it operates next to other systems that you do not control. The aircraft is the system of level 2. Your team designs levels 2 to 4 and brings the ground elements of level 1.

Requirements go down the levels. A requirement on the system, such as a takeoff distance, becomes requirements on the subsystems: thrust from the propulsion, lift from the airframe, low rolling resistance from the landing gear. Tests go up. Components are tested first, then subsystems, then the whole system in flight.

The levels also show where the interfaces are. Where two subsystems meet, something has to match: the motor mount and the firewall, the battery connector and the speed controller, the servo and the control horn. Give each interface to one person on the team, so that both sides are designed to the same dimensions.

Sadraey (2013) builds an aircraft design method on this view of the aircraft as a system.

:::{admonition} Your RFP
:class: rfp

Read the RFP from start to end before you sketch anything. Then answer these questions as a team.

- Who is the customer, and what do they want to do with the aircraft?
- Which elements of {numref}`fig-uas-elements` does the RFP provide, and which does your team have to design or bring?
- The RFP limits the maximum takeoff weight to 58.84 N, a mass of 6 kg. Which other limits does it set? Which of them can you check with a tape measure or a scale before the first flight?
- What does the RFP say about how the aircraft is stored, carried, and made ready to fly?
:::

:::{important} Summary
- Five phases take the aircraft from the requirements to the flight test. The choices with the largest effect are made in conceptual design, and a change costs more in each later phase.
- Your team delivers an uncrewed aircraft system. The ground control station, the radio links, and the support equipment each set limits on the aircraft, and so does the flying site.
- Conceptual design repeats the sizing and the analysis until the estimates agree with the computed values and the aircraft meets the requirements.
:::

:::{exercise} For discussion
:label: ex-design-process

1. Pick a small uncrewed aircraft that is sold today. List the elements of its system. Which of them are not on the aircraft?
2. A team finds during the build that the battery does not fit in the fuselage. In which phase could this have been found, and what work would have found it?
3. Name one choice made in conceptual design that is expensive to change after the build, and one that is cheap to change.
:::

## References

- Austin, R. (2010). *Unmanned Aircraft Systems: UAVS Design, Development and Deployment*. Wiley.
- Code of Federal Regulations, Title 14, Part 107, *Small Unmanned Aircraft Systems*. Section 107.3, Definitions. https://www.ecfr.gov/current/title-14/section-107.3
- Gundlach, J. (2012). *Designing Unmanned Aircraft Systems: A Comprehensive Approach*. American Institute of Aeronautics and Astronautics.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics.
- Sadraey, M. H. (2013). *Aircraft Design: A Systems Engineering Approach*. Wiley.
- U.S. Department of Defense (2011). *Unmanned Systems Integrated Roadmap FY2011-2036*, Reference Number 11-S-3613. Section 3.3, Figure 1.

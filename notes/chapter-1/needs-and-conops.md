---
title: "1.2 Needs, mission statement, and concept of operations"
short_title: 1.2 Needs and CONOPS
---

Before we size an aircraft, we have to know who it is for, what they want to do with it, and how it will be operated. This page covers the stakeholders and their needs, the mission statement, the concept of operations, and the mission profile. The next page turns the needs into requirements.

:::{note} What to take from this page
- A stakeholder is anyone with an interest in the system. A need says what a stakeholder wants to be able to do, and it names no solution.
- The mission statement says in a few lines what the system is for.
- The concept of operations describes how the system is used, on the ground and in the air. A good way to start is the story of one day of operation.
- The mission profile shows the segments of the design mission in order, with numbered points.
:::

## The example of this chapter

We need an example to show each step, and it cannot be the aircraft of your RFP, because that work is yours. So this chapter uses an invented customer.

A cooperative of farmers wants pictures of its fields from the air during the growing season. Its agronomist (crop specialist) uses them to find a problem in the crop before it spreads. The cooperative asks for a small uncrewed aircraft system that one person can take to a field, fly, and bring back. We call the aircraft of this system the survey aircraft.

The customer and every number of this example are invented for these notes. Its mission, its limits, and its answers are different from those of your RFP.

## Stakeholders

The first step is to find out who cares about the aircraft, because each of them wants something different from it.

:::{prf:definition} Stakeholder
:label: def-stakeholder

A {term}`stakeholder` is a person or organization with an interest in the system: someone who pays for it, uses it, works on it, approves it, or is affected by it.
:::

The customer who signs the request is one stakeholder. For the survey aircraft the stakeholders are:

- The cooperative, which pays for the system and for each flight.
- The agronomist, who uses the pictures and never touches the aircraft.
- The pilot, who carries, assembles, flies, and repairs it.
- The neighbors of the fields, who see and hear it.
- The FAA, which sets the rules for the flight.

A team that listens only to the customer designs for the first of these. The pilot and the agronomist then find out what is missing when the aircraft is delivered.

## Needs

With the stakeholders listed, we write down what each one wants to be able to do. These are the needs, and everything that follows is traced back to them ({numref}`fig-needs-chain`).

:::{prf:definition} Need
:label: def-need

A {term}`need` states what a stakeholder wants to be able to do. It does not name a solution, and it does not have to carry a number.
:::

:::{figure} figures/p12-needs-chain.svg
:label: fig-needs-chain
:alt: Five boxes in a row joined by arrows, from left to right. Stakeholders: everyone with an interest in the aircraft. Needs: what each one wants to be able to do. Requirements: what the system shall do, with a value. Design: an aircraft sized to meet the requirements. Verification: evidence that each requirement is met.
:width: 100%

Schematic. Needs come before requirements, and each step can be followed back to the one on its left.
:::

Here are six needs for the survey aircraft:

- The agronomist needs pictures that show a crop problem in every field of the cooperative.
- The pilot needs to take the aircraft to a field alone.
- The pilot needs the aircraft ready to fly in a few minutes.
- The cooperative needs to fly from the farm tracks it already has.
- The cooperative needs each flight to cost little.
- The neighbors need the aircraft to be quiet over their houses.

None of these says what the aircraft looks like. Words such as "a few minutes" and "little" are fine in a need. The requirement that addresses the need will have the number.

Ulrich and Eppinger (2016) give five guidelines for writing a need, and {numref}`tbl-need-guidelines` applies them to the survey aircraft.

:::{table} Five guidelines for writing a need, after Ulrich and Eppinger (2016), with invented examples for the survey aircraft.
:label: tbl-need-guidelines

| Guideline | Instead of | Write |
| --- | --- | --- |
| Say what the system has to do, and leave out how | The aircraft has a camera on a stabilized mount | The agronomist needs sharp pictures in gusty air |
| Be as specific as the stakeholder was | The aircraft is easy to use | The pilot needs to assemble the aircraft without tools |
| Use positive phrasing | The aircraft does not need a paved runway | The cooperative needs to fly from its farm tracks |
| Write the need as something the system does or has | The pilot wants to save time | The pilot needs the aircraft ready to fly a few minutes after it leaves its case |
| Leave out "must" and "should" | The aircraft should be quiet | The neighbors need the aircraft to be quiet over their houses |

:::

The last guideline is there because "must" and "should" rank a need before the team has compared it with the others. The ranking is a separate step. The sentences in the table show the wording only. The six needs listed above are the set we take to the next page.

Needs and requirements are kept in two separate sets, and each requirement records the need it addresses. If a sentence in your set of needs implies a wingspan, a battery, or a layout, it is a requirement or a design choice, and it belongs somewhere else.

Group the needs by category, and record where each one came from: the customer's request, a talk with a stakeholder, or the team itself. For the survey aircraft, the needs about the pictures form one group. The needs about handling the aircraft on the ground form another.

## Mission statement

Once the needs are written, we state in a few lines what the system is for. This is the {term}`mission statement`. The whole team and the customer should be able to read it and agree.

A mission statement says:

- What the system does for the customer, and the main benefit.
- Who the customer and the other stakeholders are.
- Where and in what conditions the system operates.
- The assumptions and the limits the team works under.

For the survey aircraft:

> Give the agronomist of the farm cooperative pictures of all of its fields from the air, taken by one pilot in one working day. The uncrewed aircraft system travels by car, flies from the farm's own tracks, and is one the cooperative can afford to own and operate.

The statement names the customer, the two people who use the system, the benefit, where the system operates, and three limits. It does not say whether the aircraft has a fixed wing or rotors, how it is powered, or which camera it carries.

:::{warning} Keep the solution out of the mission statement
Do not describe the aircraft in the mission statement, even when you already have a layout in mind. A statement that names the layout closes the comparison of concepts before it starts. Write the purpose and the capabilities.
:::

## Concept of operations

The needs say what the stakeholders want. We also have to know how the system will be used, hour by hour, because the way it is used sets requirements that no stakeholder thinks to mention.

:::{prf:definition} Concept of operations
:label: def-conops

The {term}`concept of operations` (CONOPS) "describes how the system will be operated during the life cycle phases to meet stakeholder expectations" (NASA, 2016, Section 4.2.1.1).
:::

The CONOPS is written from the point of view of the operators. It guides the requirements and the layout. {numref}`tbl-conops-contents` lists what it covers for a small UAS.

:::{table} What a concept of operations covers for a small uncrewed aircraft system.
:label: tbl-conops-contents

| Topic | What it describes |
| --- | --- |
| Life of the system | How the aircraft is built, tested, stored between flights, repaired, and retired |
| Operational scenarios | The design mission, which is the most demanding one. The routine flights. What happens when something fails: the radio link is lost, the battery runs low, the wind rises above the limit |
| Ground operations | Transport, assembly, charging and installing the battery, loading the payload, the preflight checks, the time between two flights |
| Flight operations | The takeoff and landing surface. Who flies, and whether by hand or on autopilot. How far and how high the aircraft goes. How the pilot knows the state of the aircraft |
| Site and support | The size and surface of the field, the obstacles, the people nearby. The charger and its power source, the tools, the spare parts, the transport case |

:::

A useful way to start is to tell the story of one day in the life of the aircraft. {numref}`fig-conops-day` does this for the survey aircraft.

:::{figure} figures/p12-conops-day.svg
:label: fig-conops-day
:alt: Six numbered boxes joined by arrows, three in a top row and three in a bottom row, read left to right and top to bottom. Step 1: carry the aircraft to the field in its case. Step 2: assemble it and run the preflight checks. Step 3: take off from the farm track. Step 4: fly the survey lines on autopilot while the pilot watches. Step 5: land on the same track. Step 6: change the battery and download the pictures.
:width: 90%

Schematic of one day of the invented survey aircraft. Three of the six steps happen on the ground, and each of them sets a requirement on the aircraft as much as the flight does.
:::

Steps 1 to 6 of the figure each ask something of the aircraft ({numref}`tbl-day-requirements`).

:::{table} What each step of the day asks of the survey aircraft.
:label: tbl-day-requirements

| Step | What happens | What it asks of the aircraft |
| ---: | --- | --- |
| 1 | The pilot carries the aircraft to the field in its case | The length of the largest part, and a weight one person can carry |
| 2 | The pilot assembles it and runs the preflight checks | Joints that close without tools, and a short time to get ready |
| 3 | The aircraft takes off from the farm track | A takeoff distance and a landing gear that suit the track |
| 4 | It flies the survey lines on autopilot while the pilot watches | A speed, an altitude, and a flight time that cover the field, within sight of the pilot |
| 5 | It lands on the same track | A landing distance, and a structure built for a rough surface |
| 6 | The pilot changes the battery and downloads the pictures | A battery that can be reached and changed quickly |

:::

Notice that only steps 3 to 5 are flight. If the team writes requirements for the flight alone, the aircraft may fly well and still fail the customer because it does not fit in the car.

## Mission profile

The CONOPS describes the whole operation. For the sizing we need one more thing from it: the flight itself, cut into segments that we can compute one at a time.

:::{prf:definition} Mission profile
:label: def-mission-profile

The {term}`mission profile` is a sketch of the altitude of the aircraft along the mission. It shows the segments of the flight in order, with a number at the start and at the end of each one.
:::

:::{figure} figures/p12-survey-profile.svg
:label: fig-survey-profile
:alt: Mission profile drawn as altitude against distance along the mission, with points numbered 0 to 7. From 0 to 1, takeoff along the ground. From 1 to 2, climb. From 2 to 3, cruise out at constant altitude. From 3 to 4, survey at the same altitude. From 4 to 5, return at the same altitude. From 5 to 6, descent to the ground. From 6 to 7, landing along the ground.
:width: 90%

Schematic of the mission profile of the invented survey aircraft, not to scale. Each numbered segment is one flight condition, so each one can be given its own requirement and its own calculation.
:::

The profile of {numref}`fig-survey-profile` has 7 segments, between points 0 and 7: takeoff, climb, cruise out, survey, return, descent, and landing. The sizing uses these numbers. The weight at point 0 is the takeoff weight. The energy the battery must hold is the sum of the energy used in each segment, plus a reserve. The takeoff distance is a requirement on the first segment, and the rate of climb is a requirement on the second.

A profile leaves out what the aircraft does on the ground, so it does not replace the CONOPS. It shows one mission only. If the aircraft flies with and without its payload, or has a second mission, draw a profile for each case that could size the aircraft.

:::{admonition} Your RFP
:class: rfp

The RFP states its mission in words: a takeoff from the paved runway within 25 m, a climb to 30 m, 3 full laps, a stabilized approach, and a landing. The landing is on a soft field: packed dirt, possibly wet, with grass up to 10 cm tall. Assignment A1 asks for the stakeholder needs and for the requirements that address them.

- The RFP is written by one customer. Who else has an interest in the aircraft? Go through the definition of a stakeholder: who pays for it, uses it, works on it, approves it, or is affected by it.
- For each sentence of the RFP, does it state something the customer wants to be able to do, or a limit on the aircraft?
- Write one day in the life of your aircraft, from storage to the end of the last flight. Which steps does the RFP put a time limit on?
- Draw the mission profile of your aircraft with numbered points. Which segments does your aircraft fly that the RFP does not name?
:::

:::{important} Summary
- List the stakeholders first. Then write what each one needs to be able to do, without naming a solution.
- The mission statement gives the purpose, the customer, the operating conditions, and the limits in a few lines.
- The CONOPS covers the ground and the air. The mission profile cuts the flight into numbered segments for the sizing.
:::

:::{exercise} For discussion
:label: ex-needs-conops

1. A need written for the survey aircraft reads "The aircraft needs a wing that comes off." Which guideline of {numref}`tbl-need-guidelines` does it break, and what does the pilot need?
2. Add a failure to the day of {numref}`fig-conops-day`: the radio link is lost during step 4. What should the aircraft do, and what does that ask of its equipment?
3. The survey aircraft may also be asked to fly a short test flight with no camera. Sketch that profile. Could it size any part of the aircraft?
:::

## References

- NASA (2016). *NASA Systems Engineering Handbook*, NASA/SP-2016-6105 Rev 2. National Aeronautics and Space Administration. Section 4.2.1.1.
- Ulrich, K. T., and Eppinger, S. D. (2016). *Product Design and Development* (6th ed.). McGraw-Hill Education.

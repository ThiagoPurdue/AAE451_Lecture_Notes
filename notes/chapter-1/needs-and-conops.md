---
title: "1.2 Needs, mission statement, and concept of operations"
short_title: 1.2 Needs and CONOPS
---

Before sizing an aircraft, the team must understand who will use it, what mission it performs, and how it will be operated. This page introduces the example aircraft that these notes follow and its RFP, then stakeholders and their needs, the mission statement, the concept of operations, and the mission profile. The next page translates those needs into formal requirements.

:::{note} Key takeaways
- A stakeholder is anyone with an interest in the system. A stakeholder need states what a user wants to accomplish without prescribing a design solution.
- The mission statement summarizes the purpose, users, operating conditions, and boundaries of the system in a few sentences.
- The concept of operations describes how the system is used on the ground and in the air, often starting by walking through a typical day of operations.
- The mission profile breaks the design flight into numbered segments for performance and energy calculations.
:::

(example-aircraft)=
## The example aircraft and its RFP

To illustrate each step without giving away answers for your course RFP, these notes follow one invented aircraft from its RFP to its flight test. A farming cooperative wants aerial imagery of its fields during the growing season so its agronomist can detect crop stress before it spreads. It asks for a small uncrewed aircraft system that a single operator can transport to a field, fly, and retrieve. We call the result the example aircraft, or the survey aircraft. The customer and every number in this section are invented for these notes and differ from your course RFP.

**Mission.** The aircraft takes off from a farm track of dry, short grass, climbs to 100 m above the field, and flies 1,500 m to the field. It photographs the field on 10 parallel lines of 750 m spaced 80 m apart, 60 ha in all, then flies back and lands on the same track. The payload is the cooperative's camera and its mount, 0.70 kg.

**Requirements.** {numref}`tbl-ex-rfp-performance` lists the performance requirements and {numref}`tbl-ex-rfp-size` the limits on size, mass, and handling. A threshold must be met; a target is the value the customer would prefer ([page 1.3](requirements.md)).

:::{table} Performance requirements in the RFP of the example aircraft.
:label: tbl-ex-rfp-performance

| Requirement | Threshold | Target |
| --- | --- | --- |
| Area photographed in one flight | at least 40 ha | 60 ha |
| Takeoff distance from a farm track of dry, short grass, in no wind | at most 30 m | 20 m |
| Steady wind in which the survey can be flown | at least 8 m/s | 10 m/s |
| Stall speed | at most 12 m/s | none |
| Cruise speed to the field and back | 24 m/s | none |
| Climb angle after takeoff | at least 6° | none |
| Turn radius between two survey lines | at most 40 m | none |

:::

:::{table} Size, mass, and handling limits in the RFP of the example aircraft.
:label: tbl-ex-rfp-size

| Requirement | Threshold | Target |
| --- | --- | --- |
| Mass of the aircraft ready for flight, with the battery and the camera | at most 4.0 kg | 3.5 kg |
| Time from the case to ready for flight, by one person | at most 12 min | 8 min |
| Longest part, packed in its case | at most 1.2 m | none |

:::

**Operation.** One person carries the aircraft in a case that fits in a passenger car, assembles it without tools, and flies it under the FAA rules for small uncrewed aircraft (14 CFR Part 107, [page 1.1](design-process.md)). The cooperative also wants a low cost per flight and little noise over nearby homes, but the RFP gives no number for either.

## Stakeholders

The first step is identifying everyone affected by the system, since different stakeholders prioritize different qualities.

:::{prf:definition} Stakeholder
:label: def-stakeholder

A {term}`stakeholder` is any person or organization with an interest in the system: someone who funds, operates, maintains, regulates, or is affected by it.
:::

The paying customer is only one stakeholder. For the survey aircraft, the stakeholders include:

- The cooperative, which funds the system and pays for each flight.
- The agronomist, who analyzes the imagery without operating the aircraft.
- The pilot, who transports, assembles, flies, and maintains the system.
- Nearby residents, who see and hear the aircraft overhead.
- The FAA, which governs airspace and flight operations.

A team that listens only to the paying customer risks overlooking operational needs until delivery, when the pilot or agronomist uncovers missing capabilities.

## Needs

Once stakeholders are identified, we document what each one wants to accomplish. These stakeholder needs form the starting point to which every downstream requirement and design choice traces ({numref}`fig-needs-chain`).

:::{prf:definition} Need
:label: def-need

A {term}`need` states what a stakeholder wants to accomplish. It avoids prescribing a specific design solution and does not require a numerical value.
:::

:::{figure} figures/p12-needs-chain.svg
:label: fig-needs-chain
:alt: Five boxes in a row joined by arrows, from left to right. Stakeholders: everyone with an interest in the aircraft. Needs: what each one wants to be able to do. Requirements: what the system shall do, with a value. Design: an aircraft sized to meet the requirements. Verification: evidence that each requirement is met.
:width: 100%

Schematic traceability chain from stakeholders to verification. Needs precede requirements, and each stage traces back to the one before it.
:::

Six stakeholder needs for the survey aircraft are:

- The agronomist needs imagery that reveals crop problems across all cooperative fields.
- The pilot needs to transport the aircraft to a field alone.
- The pilot needs to prepare the aircraft for flight within a few minutes.
- The cooperative needs to operate from existing farm tracks.
- The cooperative needs low operating cost per flight.
- Nearby residents need low noise over their homes.

None of these statements dictates aircraft geometry. Qualitative phrases like "a few minutes" or "low operating cost" are acceptable in needs; quantitative limits come later in the requirements.

Ulrich and Eppinger (2016) provide five guidelines for phrasing needs, illustrated for the survey aircraft in {numref}`tbl-need-guidelines`.

:::{table} Five guidelines for writing stakeholder needs (after Ulrich and Eppinger, 2016), illustrated with the hypothetical survey aircraft.
:label: tbl-need-guidelines

| Guideline | Instead of | Write |
| --- | --- | --- |
| State what the system must accomplish, not how | The aircraft has a camera on a stabilized mount | The agronomist needs sharp imagery in gusty air |
| Match the stakeholder's level of specificity | The aircraft is easy to use | The pilot needs to assemble the aircraft without tools |
| Use positive phrasing | The aircraft does not need a paved runway | The cooperative needs to operate from existing farm tracks |
| Express the need as a system attribute or capability | The pilot wants to save time | The pilot needs the aircraft ready to fly within a few minutes of unpacking |
| Avoid "must" and "should" | The aircraft should be quiet | Nearby residents need the aircraft to be quiet over their homes |

:::

Avoiding "must" and "should" prevents prematurely ranking needs before comparing them as a complete set; prioritization happens in a separate step. The table illustrates phrasing only, while the six needs listed earlier are carried forward to the next page.

Keep needs and requirements in separate lists, recording which need each requirement addresses. Any statement in your needs list that implies a specific wingspan, battery type, or configuration belongs instead in requirements or design decisions.

Group needs by category and log the source of each one (RFP text, stakeholder interview, or engineering team). For the survey aircraft, imagery needs form one group while ground-handling needs form another.

## Mission statement

After capturing stakeholder needs, summarize the system's purpose in a concise {term}`mission statement` that both the team and customer can endorse.

A clear mission statement covers:

- What the system does for the customer and its primary benefit.
- Who the customer and key stakeholders are.
- Where and under what conditions the system operates.
- Major assumptions and constraints bounding the design.

For the survey aircraft:

> Provide the farm cooperative's agronomist with aerial imagery of all cooperative fields, collected by a single pilot within one workday. The uncrewed aircraft system fits inside a passenger vehicle, operates from existing farm tracks, and remains affordable for the cooperative to own and run.

This statement identifies the customer, primary users, core benefit, operating environment, and key constraints without specifying fixed-wing vs. rotorcraft, propulsion type, or camera hardware.

:::{warning} Keep the solution out of the mission statement
Do not describe a specific aircraft layout in the mission statement, even if your team already favors one. Naming a configuration too early cuts off concept exploration before it begins. Focus strictly on purpose and required capabilities.
:::

## Concept of operations

Beyond stating what stakeholders want, the team must map out how the system will be used in practice, because day-to-day operations uncover requirements that stakeholders rarely mention explicitly.

:::{prf:definition} Concept of operations
:label: def-conops

The {term}`concept of operations` (CONOPS) "describes how the system will be operated during the life cycle phases to meet stakeholder expectations" (NASA, 2016, Section 4.2.1.1).
:::

Written from the operators' perspective, the CONOPS guides both requirements and configuration choices ({numref}`tbl-conops-contents`).

:::{table} Typical contents of a concept of operations for a small uncrewed aircraft system.
:label: tbl-conops-contents

| Topic | What it describes |
| --- | --- |
| System life cycle | Fabrication, testing, storage between flights, maintenance, and retirement |
| Operational scenarios | The sizing (design) mission, routine flights, and off-nominal cases such as lost radio link, low battery, or high winds |
| Ground operations | Transport, assembly, battery charging and installation, payload loading, preflight checks, and turnaround time |
| Flight operations | Takeoff and landing surface, pilot role (manual vs. autonomous), range and altitude limits, and telemetry monitoring |
| Site and support | Field dimensions and surface, local obstacles and bystanders, charger power source, tools, spares, and transport case |

:::

A practical way to build a CONOPS is to trace a typical day of operations, as shown in {numref}`fig-conops-day` for the survey aircraft.

:::{figure} figures/p12-conops-day.svg
:label: fig-conops-day
:alt: Six numbered boxes joined by arrows, three in a top row and three in a bottom row, read left to right and top to bottom. Step 1: carry the aircraft to the field in its case. Step 2: assemble it and run the preflight checks. Step 3: take off from the farm track. Step 4: fly the survey lines on autopilot while the pilot watches. Step 5: land on the same track. Step 6: change the battery and download the pictures.
:width: 90%

Typical operating day for the hypothetical survey aircraft. Half of the six steps occur on the ground, and each drives aircraft requirements just as strongly as flight operations.
:::

Steps 1 through 6 each impose specific demands on the aircraft ({numref}`tbl-day-requirements`).

:::{table} Design implications of each operational step for the survey aircraft.
:label: tbl-day-requirements

| Step | Activity | Design implications |
| ---: | --- | --- |
| 1 | Pilot carries aircraft to the field in its case | Limits longest component dimension and total carried weight |
| 2 | Pilot assembles aircraft and runs preflight checks | Tool-free joints and fast assembly |
| 3 | Aircraft takes off from the farm track | Takeoff distance and landing gear suited to unpaved surfaces |
| 4 | Aircraft flies survey lines on autopilot under visual supervision | Airspeed, altitude, and endurance matched to field area within visual line of sight |
| 5 | Aircraft lands on the same track | Landing distance and landing gear rugged enough for rough terrain |
| 6 | Pilot swaps battery and downloads imagery | Accessible battery bay and quick turnaround |

:::

Only steps 3 through 5 involve flight. A team that writes requirements solely for airborne performance can build an aircraft that flies well yet fails operationally because it cannot fit in a car or takes too long to assemble.

## Mission profile

While the CONOPS covers ground and flight operations, aircraft sizing requires dividing the flight into distinct segments that can be analyzed sequentially.

:::{prf:definition} Mission profile
:label: def-mission-profile

The {term}`mission profile` is a plot of aircraft altitude versus mission progression, breaking the flight into ordered segments with numbered endpoints.
:::

:::{figure} figures/p12-survey-profile.svg
:label: fig-survey-profile
:alt: Mission profile drawn as altitude against distance along the mission, with points numbered 0 to 7. From 0 to 1, takeoff along the ground. From 1 to 2, climb. From 2 to 3, cruise out at constant altitude. From 3 to 4, survey at the same altitude. From 4 to 5, return at the same altitude. From 5 to 6, descent to the ground. From 6 to 7, landing along the ground.
:width: 90%

Mission profile for the hypothetical survey aircraft (not to scale). Each numbered segment corresponds to a single flight phase with its own requirements and performance calculations.
:::

The profile in {numref}`fig-survey-profile` contains 7 segments between points 0 and 7: takeoff, climb, outbound cruise, survey, return cruise, descent, and landing. Sizing calculations map directly onto these segments: weight at point 0 is takeoff weight, total battery energy equals the sum across all segments plus reserve, takeoff distance governs segment 0 to 1, and climb rate governs segment 1 to 2.

Because a mission profile omits ground handling, it complements rather than replaces the CONOPS. It also represents only a single mission; if the aircraft flies both loaded and unloaded or has a secondary mission, draw a separate profile for every case that could drive sizing.

:::{admonition} Your RFP
:class: rfp

The RFP describes its flight mission in words: takeoff from a paved runway within 25 m, climb to 30 m, 3 full laps, a stabilized approach, and landing on a soft field (packed dirt, potentially wet, with grass up to 10 cm tall). Assignment A1 asks for stakeholder needs and the requirements addressing them.

- Although the RFP comes from a single customer, who else has a stake in the aircraft? Review the stakeholder definition: who funds, operates, maintains, regulates, or is affected by it?
- For each sentence in the RFP, distinguish between a stakeholder need and a quantitative system constraint.
- Map out a full operating day for your aircraft, from storage to postflight pack-up. Which steps carry explicit RFP time limits?
- Sketch your mission profile with numbered endpoints. Which flight segments must your aircraft fly even if the RFP does not explicitly name them?
:::

:::{important} Summary
- Identify all stakeholders first, then document what each needs to accomplish without naming a design solution.
- Summarize system purpose, stakeholders, operating environment, and constraints in a concise mission statement.
- Use the CONOPS to capture ground and flight operations, and use the mission profile to divide the flight into numbered segments for sizing.
:::

:::{exercise} For discussion
:label: ex-needs-conops

1. A draft need for the survey aircraft reads, "The aircraft needs a removable wing." Which guideline in {numref}`tbl-need-guidelines` does this violate, and what is the underlying pilot need?
2. Introduce a failure into {numref}`fig-conops-day`: the radio link drops during Step 4. How should the aircraft respond, and what onboard capability does that require?
3. Suppose the survey aircraft also flies a short checkout flight without a camera. Sketch that mission profile. Could an unloaded checkout flight size any part of the aircraft?
:::

## References

- Code of Federal Regulations, Title 14, Part 107, *Small Unmanned Aircraft Systems*.
- NASA (2016). *NASA Systems Engineering Handbook*, NASA/SP-2016-6105 Rev 2. National Aeronautics and Space Administration. Section 4.2.1.1.
- Ulrich, K. T., and Eppinger, S. D. (2016). *Product Design and Development* (6th ed.). McGraw-Hill Education.

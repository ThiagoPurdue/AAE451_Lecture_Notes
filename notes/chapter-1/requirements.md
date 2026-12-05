---
title: "1.3 Requirements"
short_title: 1.3 Requirements
---

A need says what a stakeholder wants. A design team cannot size an aircraft to a wish. Each need is turned into requirements: statements that the finished aircraft meets or does not meet. This page shows how to write a requirement, trace it to a need, show that it is met, and keep track of all requirements through the project. The examples are for the invented survey aircraft of [page 1.2](needs-and-conops.md).

:::{note} What to take from this page
- A requirement is one "shall" statement. It has a value with a unit, or a state that is plainly met or not met, and the condition in which it applies.
- A good requirement is specific, measurable, achievable, relevant, and traceable.
- Each requirement has a threshold, and may have a target that is better than the threshold.
- Each requirement is verified by inspection, analysis, demonstration, or test, and the compliance matrix records where each one stands.
:::

## Writing a requirement

We start with the form of the sentence, because a requirement that is written loosely cannot be checked later.

:::{prf:definition} Requirement
:label: def-requirement

A {term}`requirement` is a statement of one thing the system shall do or one limit it shall respect, written so that we can show whether it is met.
:::

A requirement uses the word "shall" and follows one of two patterns:

> The system shall [do what] [comparison] [value] [unit] [under what condition].
>
> The system shall [be in what state] [under what condition].

One need of the survey aircraft was "The cooperative needs to fly from the farm tracks it already has." A requirement that addresses it is:

> The aircraft shall take off from dry, short grass within 30 m in no wind.

Every part of the first pattern is there. The action is the takeoff, the comparison is "within," the value and the unit are 30 m, and the condition is dry, short grass and no wind. If you leave out the condition, two people can test the same aircraft on two surfaces and get two answers.

The second pattern is for a requirement with no number. For the survey aircraft: "The camera lens shall be covered while the aircraft is in its case." It is plainly met or not met.

One need usually takes several requirements. The same need also asks for a landing distance and for a landing gear that suits the surface of the track. Expect to write more requirements than needs. When several requirements share a subject, such as the takeoff and the landing on the track, place them under one parent requirement.

{numref}`tbl-poor-good` shows four requirements that look reasonable and are not usable, with a better version of each. Areas are in hectares (ha).

:::{table} Poorly written requirements for the invented survey aircraft, and a better version of each.
:label: tbl-poor-good

| As first written | What is wrong | Better |
| --- | --- | --- |
| The aircraft shall be easy to assemble | "Easy" cannot be measured | The aircraft shall go from its case to ready for flight in 12 min or less, assembled by one person |
| The aircraft shall take off in a short distance and fly in strong wind | Two obligations in one sentence, and no values | Two requirements: a takeoff within 30 m, and a survey flown in a steady wind of up to 8 m/s |
| The aircraft shall carry two batteries | It names a solution | The aircraft shall photograph 40 ha or more in one flight |
| The aircraft shall weigh 4.0 kg or less | No condition: with or without the battery and the camera | The mass of the aircraft ready for flight, with its battery and its camera, shall be 4.0 kg or less |

:::

The third row is a common mistake. A requirement that names a part makes a design choice before the analysis that should make it. State what must be true of the aircraft and leave out how.

Some words cannot be measured: easy, light, fast, efficient, adequate, robust, good, quickly, minimal, user-friendly. A requirement that uses one of them is not finished.

NASA (2016, Appendix C) gives a checklist for writing a requirement. Apply three of its checks to every sentence:

- **No ambiguous terms**, such as "as appropriate," "and/or," or "but not limited to."
- **No description of operations.** A sentence that starts with "The pilot shall" says what a person does, and it belongs in the CONOPS. A requirement is about the system.
- **No value left blank.** When you do not know a value yet, write your best estimate and mark it TBR, to be resolved. Add the reason and the name of the person who will resolve it.

## What makes a requirement good

We need a test to apply to each requirement before it goes into the set. This course uses the word SMART ({numref}`tbl-smart`).

:::{table} The five qualities of a good requirement.
:label: tbl-smart

| Quality | What it means for a requirement |
| --- | --- |
| Specific | One obligation, stated without ambiguity, with the condition in which it applies. It says what must be true and leaves out how to get there |
| Measurable | It has a quantity with a unit, or a condition that is plainly met or not met |
| Achievable | It can be met within the limits of the RFP and with the budget, the materials, and the time the team has |
| Relevant | It addresses a stakeholder need |
| Traceable | It carries its source and its reason, and it can be followed forward to the evidence that shows it is met |

:::

You may know SMART from goal setting, where the T stands for time-bound. For requirements it stands for traceable.

Achievable and relevant need a comment. A requirement that no design could meet is an error in the requirement, and it has to go back to the customer. A requirement that addresses no need is either unnecessary or a sign that a need is missing from your list.

## Threshold and target

A single value leaves the team without room to trade one requirement against another. So a requirement often has two values.

:::{prf:definition} Threshold and target
:label: def-threshold-target

The {term}`threshold` is the value the system has to reach for the requirement to be met. The {term}`target` is the value the customer would like, and it is better than the threshold.
:::

For the takeoff of the survey aircraft, the threshold is 30 m and the target is 20 m. An aircraft that needs more than the threshold fails the requirement. Between the two values it is acceptable. At the target or better, more performance has little value for the customer, and the team should spend the margin on another requirement.

"Better" depends on the requirement. For a takeoff distance the target is below the threshold. For the area photographed in one flight it is above.

## Where the values come from

Every value in a requirement needs a source, and the team writes it down as the rationale of the requirement. There are four common sources:

- **The customer.** The RFP gives some values directly. These are fixed, and the rationale is "from the RFP."
- **The rules.** Regulations and the rules of the flying site limit the weight, the altitude, and where the aircraft may fly.
- **Similar aircraft.** A table of aircraft that fly a similar mission shows what is achievable: their weight, span, battery, speed, and flight time. If your requirement asks for twice what every similar aircraft does, check it before you design to it.
- **Analysis.** A first calculation turns a need into a number. The area the survey aircraft must photograph in one flight comes from the size of the fields and the number of flights the pilot can make in a day.

Write the rationale when you write the requirement. Later in the project a requirement will stand in the way of a design you want. You will then have to know whether it came from the customer and is fixed, or from your team and can be changed.

When two requirements pull in opposite directions, the team runs a trade study. It varies one design parameter, computes how each requirement responds, and picks the value with the best balance. A larger wing shortens the takeoff of the survey aircraft and adds mass. The compliance matrix at the end of this page shows where such a trade is needed.

## Traceability

The needs and the requirements are two sets, and the links between them are as useful as the sets. This is what the T of SMART asks for.

:::{prf:definition} Traceability
:label: def-traceability

{term}`Traceability` is the record of the links from each need to the requirements that address it, and from each requirement to the evidence that it is met.
:::

A {term}`traceability matrix` shows the links as a table: the needs on one side, the requirements on the other, and a mark where a requirement addresses a need. {numref}`tbl-trace` gives the same links as a list for five requirements of the survey aircraft.

:::{table} Each requirement of the invented survey aircraft with the need it addresses.
:label: tbl-trace

| Requirement | Need it addresses |
| --- | --- |
| Area photographed in one flight | The agronomist needs pictures of every field |
| Takeoff distance from a farm track | The cooperative needs to fly from its farm tracks |
| Time from the case to ready for flight | The pilot needs the aircraft ready in a few minutes |
| Mass of the aircraft ready for flight | The pilot needs to take the aircraft to a field alone |
| Wind in which the survey can be flown | The agronomist needs pictures of every field |

:::

Check the links in both directions. A need with no requirement is called an orphan: a stakeholder asked for something that the aircraft is not required to do. Here, the need for a low cost per flight has no requirement yet, and neither has the need of the neighbors. A requirement with no need is called gold-plated: it is a limit the team put on itself. It costs weight or performance, so either justify it or remove it.

## Verification

A requirement is written so that we can show it is met. We choose the method when we write it, because it changes what the team has to build and measure.

:::{prf:definition} Verification and validation
:label: def-verification

{term}`Verification` shows that the system meets each of its requirements. {term}`Validation` shows that the system does what the stakeholders need.
:::

The two are different. An aircraft can meet every requirement and still not serve the stakeholders, if a need was missed or a requirement was written with the wrong value.

There are four methods of verification (NASA, 2016, Section 5.3). {numref}`tbl-verification` gives each with an example for a small aircraft.

:::{table} The four methods of verification, with examples for a small uncrewed aircraft.
:label: tbl-verification

| Method | What the team does | Example |
| --- | --- | --- |
| Inspection | Looks at the finished aircraft or measures it, without operating it | The wingspan with a tape measure, the mass on a scale |
| Analysis | Shows by calculation or simulation that the requirement is met | The takeoff distance from the performance model, before the aircraft exists |
| Demonstration | Operates the aircraft and observes that it does what is asked, without taking detailed data | One person assembles the aircraft without tools |
| Test | Operates the aircraft in controlled conditions and records data to compare with the requirement | The takeoff distance from the flight log, on a measured track, with the wind recorded |

:::

Before the aircraft is built, analysis is the main method, with bench tests of parts such as the motor and the propeller. After the build, inspection is the cheapest method and test the most expensive. Use the simplest method that settles the requirement. A wingspan needs a tape measure, and a flight test adds nothing to it.

{numref}`fig-vee` puts verification and validation in the order of the project.

:::{figure} figures/p13-vee.svg
:label: fig-vee
:alt: Seven boxes arranged as a V. The left leg goes down: stakeholder needs, requirements, then design (sizing, analysis, drawings). At the bottom is the build. The right leg goes up: bench and ground tests, then inspection, demonstration, and flight test, then the customer accepts the aircraft. Three dashed horizontal lines join boxes at the same height. Stakeholder needs is joined to the customer accepts the aircraft, labeled validation, does it do what they need. Requirements is joined to inspection, demonstration, and flight test, labeled verification, is each one met. Design is joined to bench and ground tests, labeled do the parts work.
:width: 95%

Schematic. Each box on the right checks the box at the same height on the left, so the tests are planned when the requirements are written, long before the build.
:::

The left leg goes down from the needs to the design, and the right leg comes back up through the tests. Each test on the right faces what it checks on the left. Bench and ground tests show that the parts work as designed. Inspections, demonstrations, and flight tests of the finished aircraft verify the requirements. The customer, who accepts the aircraft or does not, validates it against the needs.

## The compliance matrix

By now the survey aircraft has a set of requirements, each with a threshold, a target, and a method. We need one place that shows where the design stands against all of them. That is the {term}`compliance matrix`.

{numref}`tbl-compliance` is the compliance matrix of the survey aircraft at the end of its first pass through the design loop. The current values come from analysis and estimates, because the aircraft is not built yet.

:::{table} Compliance matrix of the invented survey aircraft after the first design pass. Every value is invented for this example.
:label: tbl-compliance

| Requirement | Unit | Threshold | Target | Current | Status | Method |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Area photographed in one flight | ha | ≥ 40 | ≥ 60 | 46 | Meets threshold | Test |
| Takeoff distance from a farm track | m | ≤ 30 | ≤ 20 | 34 | Does not meet threshold | Test |
| Time from the case to ready for flight | min | ≤ 12 | ≤ 8 | 10 | Meets threshold | Demonstration |
| Mass of the aircraft ready for flight | kg | ≤ 4.0 | ≤ 3.5 | 3.8 | Meets threshold | Inspection |
| Wind in which the survey can be flown | m/s | ≥ 8 | ≥ 10 | 8 | Meets threshold | Test |

:::

Here is how we read it. Of the 5 requirements, 4 meet their threshold and 1 does not: the takeoff needs 34 m against a threshold of 30 m. The number of requirements at their target is 0. Of the 4 rows that meet their threshold, 3 have some room between the current value and the threshold. The wind row sits exactly on its threshold.

The matrix also shows what the next pass has to do. The takeoff has to come down by at least 4 m. A larger wing would do it, but it adds mass, and the mass has little room left. So the team needs a trade study on the wing area before it changes anything.

The matrix stays with the project to the end. The current values start as estimates, become computed values in preliminary design, and become measurements after the flight test. A column for the source of each current value makes it complete.

:::{admonition} Your RFP
:class: rfp

Assignment A1 asks for the requirements that address your stakeholder needs and for the traceability between the two sets.

- Some sentences of the RFP have a number and a unit. Which do not? For each of those, what would you observe or measure to show that it is met?
- Which values of the RFP are limits that you cannot cross? Where could your team set a target that is better than the limit, and what would that cost?
- Pick one of your needs. How many requirements does it take to cover it?
- For each of your requirements, which of the four methods will show that it is met, and in which phase of the project?
:::

:::{important} Summary
- Write each requirement as one "shall" statement with its condition, and with a value and a unit where it has a number. Record the need it addresses and the reason for its value.
- Decide the verification method when you write the requirement. Use the simplest method that settles it.
- Keep one compliance matrix from the first estimate to the flight test. A missed threshold tells you what the next design pass has to change.
:::

:::{exercise} For discussion
:label: ex-requirements

1. Rewrite this requirement so that it passes the five qualities of {numref}`tbl-smart`: "The aircraft shall be quiet and shall use a small propeller."
2. In {numref}`tbl-compliance`, the team finds a way to cut the mass to the target. Which other rows could change, and in which direction?
3. Give one requirement of a small uncrewed aircraft that only a flight test can verify, and one for which a flight test would be a waste.
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-1.html
:label: quiz-chapter-1
:width: 100%
:enumerated: false

Quiz on Chapter 1: eight questions, one at a time, with the explanation after each answer. It is not graded and nothing is recorded.
:::

## References

- NASA (2016). *NASA Systems Engineering Handbook*, NASA/SP-2016-6105 Rev 2. National Aeronautics and Space Administration. Section 5.3, Product Verification, and Appendix C, How to Write a Good Requirement.

---
title: "1.3 Requirements"
short_title: 1.3 Requirements
---

Stakeholder needs express goals in general terms, but an engineering team cannot size an aircraft from qualitative statements alone. Each need must be translated into formal requirements: verifiable statements that the finished aircraft either passes or fails. This page explains how to write requirements, trace them to needs, select verification methods, and track compliance through the project using the [survey aircraft of page 1.2](needs-and-conops.md#example-aircraft).

:::{note} Key takeaways
- A requirement is a single "shall" statement specifying a measurable value with units (or a verifiable binary state) and its operating condition.
- Well-written requirements are specific, measurable, achievable, relevant, and traceable (SMART).
- Each requirement defines a mandatory threshold and may also specify a more ambitious target.
- Every requirement is verified by inspection, analysis, demonstration, or test, and tracked in a compliance matrix.
:::

## Writing a requirement

Clear sentence structure matters because loosely worded requirements cannot be verified reliably later in the project.

:::{prf:definition} Requirement
:label: def-requirement

A {term}`requirement` specifies a single capability the system shall provide or a single constraint it shall meet, phrased so compliance can be objectively verified.
:::

Every requirement uses "shall" and follows one of two templates:

> The system shall [action] [comparison] [value] [unit] [under stated condition].
>
> The system shall [required state] [under stated condition].

Consider the survey aircraft need, "The cooperative needs to operate from existing farm tracks." A corresponding requirement is:

> The aircraft shall take off from dry, short grass within 30 m in no wind.

This statement includes every required element: the action (takeoff), comparison ("within"), value and unit (30 m), and test condition (dry, short grass, zero wind). Omitting the condition allows two engineers to test the same aircraft on different surfaces and reach conflicting conclusions.

The second template handles non-numerical requirements, such as: "The camera lens shall be covered while the aircraft is in its transport case." Compliance is directly observable as pass or fail.

A single stakeholder need often generates multiple requirements. Operating from farm tracks also implies requirements on landing distance and landing-gear durability, so expect more requirements than needs. Related requirements on the same topic, such as takeoff and landing performance, can be grouped under a common parent requirement.

{numref}`tbl-poor-good` contrasts four flawed requirements with usable revisions. Areas are given in hectares (ha).

:::{table} Examples of poorly written requirements for the hypothetical survey aircraft alongside improved versions.
:label: tbl-poor-good

| As first written | Problem | Improved requirement |
| --- | --- | --- |
| The aircraft shall be easy to assemble | "Easy" cannot be measured | The aircraft shall transition from packed case to flight-ready status in 12 min or less when assembled by a single person |
| The aircraft shall take off in a short distance and fly in strong wind | Combines two obligations and omits values | Split into two requirements: takeoff within 30 m, and survey flight in steady winds up to 8 m/s |
| The aircraft shall carry two batteries | Prescribes a design solution | The aircraft shall photograph 40 ha or more in a single flight |
| The aircraft shall weigh 4.0 kg or less | Missing configuration condition (with or without battery and camera) | Total aircraft mass ready for flight, including battery and camera, shall be 4.0 kg or less |

:::

The third row highlights a frequent error: naming a specific component locks in a design choice before analysis supports it. Specify what the aircraft must achieve, not how to build it.

Avoid vague, unmeasurable adjectives and adverbs such as easy, light, fast, efficient, adequate, robust, good, quickly, minimal, or user-friendly; any requirement relying on them needs revision.

NASA (2016, Appendix C) provides a requirement checklist. Apply three core checks to every statement:

- **Avoid ambiguous phrases** such as "as appropriate," "and/or," or "but not limited to."
- **Separate operations from system requirements.** Statements beginning with "The pilot shall" describe operator procedures and belong in the CONOPS rather than system requirements.
- **Never leave values blank.** If a number is still uncertain, enter your best estimate marked TBR (to be resolved), along with the reason and the team member responsible for finalizing it.

## What makes a requirement good

Before adding a requirement to the baseline, evaluate it against the SMART criteria ({numref}`tbl-smart`).

:::{table} The five SMART criteria for a well-written requirement.
:label: tbl-smart

| Quality | Meaning for engineering requirements |
| --- | --- |
| Specific | States a single unambiguous obligation and its operating condition, specifying what is required rather than how to achieve it |
| Measurable | Specifies a numerical value with units, or an objectively verifiable pass/fail state |
| Achievable | Feasible within RFP constraints and the team's budget, materials, and schedule |
| Relevant | Directly addresses at least one stakeholder need |
| Traceable | Documents its source and rationale and links forward to verification evidence |

:::

Unlike general goal setting, where T stands for time-bound, in systems engineering T stands for traceable.

Achievability and relevance deserve explicit review. An unachievable requirement indicates an error in the specification that must be discussed with the customer. Conversely, a requirement linked to no stakeholder need is either unnecessary or signals a missing need.

## Threshold and target

Using a single rigid limit leaves little room to trade competing metrics, so engineering requirements often specify two values.

:::{prf:definition} Threshold and target
:label: def-threshold-target

The {term}`threshold` is the minimum acceptable value required to pass. The {term}`target` is the desired value preferred by the customer and represents better performance than the threshold.
:::

For survey aircraft takeoff distance, the threshold is 30 m and the target is 20 m. Exceeding 30 m fails the requirement, values between 20 m and 30 m are acceptable, and improving beyond 20 m offers diminishing returns where design margin is better spent elsewhere.

Which direction counts as "better" depends on the metric: lower is better for takeoff distance, whereas higher is better for area photographed per flight.

## Where the values come from

Every numerical requirement should record its source in a written rationale. Four common sources are:

- **Customer specification.** Values stated explicitly in the RFP are fixed, with rationale "from the RFP."
- **Regulations and site rules.** Aviation regulations and airfield rules govern maximum weight, altitude, and operating area.
- **Comparable aircraft.** Data from existing aircraft flying similar missions establish realistic benchmarks for weight, wingspan, battery capacity, speed, and endurance. If a draft requirement demands twice the performance of comparable vehicles, double-check its feasibility.
- **Preliminary analysis.** Back-of-the-envelope calculations turn qualitative needs into numbers. For example, required survey area per flight follows from total field acreage and the number of flights feasible in a workday.

Record the rationale immediately. Later, when a requirement conflicts with an otherwise promising design, you will need to know whether that limit is customer-imposed or team-generated and negotiable.

When requirements conflict, run a trade study: vary a design parameter, evaluate how each metric responds, and select the best compromise. For the survey aircraft, increasing wing area shortens takeoff distance at the expense of added weight, a trade highlighted by the compliance matrix below.

## Requirements that pull in opposite directions

Read the requirements together before you choose any value. Make a table with one row for each requirement and one column for each discipline. Mark the disciplines that each requirement affects, and write the reason. Then write which design quantity each requirement pushes, and in which direction. Two requirements that push the same quantity in opposite directions are in conflict. {numref}`tbl-conflicts` lists five pairs for the survey aircraft. The limit on the longest packed part comes from the needs of [page 1.2](needs-and-conops.md).

:::{table} Pairs of requirements of the survey aircraft that disagree on one design quantity.
:label: tbl-conflicts

| Quantity | One requirement pushes it up | Another one pushes it down | Disciplines that have to agree |
| --- | --- | --- | --- |
| Wing area | Takeoff within 30 m | Mass of at most 4.0 kg | Aerodynamics, structures, weight |
| Wing loading | Survey in a wind of 8 m/s, which needs speed | Takeoff within 30 m | Performance, aerodynamics |
| Wingspan | At least 40 ha per flight, which needs low drag | Longest packed part of at most 1.5 m | Aerodynamics, structures, operation |
| Battery mass | At least 40 ha per flight, which needs energy | Mass of at most 4.0 kg | Propulsion, weight and balance |
| Joints in the wing | Longest packed part of at most 1.5 m | Ready to fly within 12 min | Structures, operation |

:::

A conflict does not mean that a requirement is wrong. It shows which disciplines have to agree before a value is fixed. [Page 4.4](../chapter-4/comparing-designs.md) shows how to settle such a conflict with numbers.

Most requirements are met by almost any reasonable aircraft of the class, and only a few shape it. A {term}`design driver` is a requirement that would change the best design if its limit changed. To find your design drivers, ask what you would build differently if a limit were 20% easier to meet. If you would build nothing differently, that requirement is not a design driver. For the survey aircraft the takeoff distance is a design driver, because it sets the power of the motor ([page 2.3](../chapter-2/design-point.md)). Write your list of design drivers now, and compare it with the results when the performance is known.

## Traceability

Maintaining explicit links between needs, requirements, and verification evidence is just as important as writing the lists themselves.

:::{prf:definition} Traceability
:label: def-traceability

{term}`Traceability` is the documented linkage from each stakeholder need to the requirements addressing it, and from each requirement to its verification evidence.
:::

A {term}`traceability matrix` presents these links in tabular form, mapping needs on one axis to requirements on the other. {numref}`tbl-trace` lists these links for five survey aircraft requirements.

:::{table} Traceability links between five survey aircraft requirements and the stakeholder needs they address.
:label: tbl-trace

| Requirement | Stakeholder need addressed |
| --- | --- |
| Area photographed per flight | Agronomist needs imagery of all cooperative fields |
| Takeoff distance from farm track | Cooperative needs to operate from existing farm tracks |
| Setup time from transport case to flight-ready | Pilot needs aircraft ready within a few minutes |
| Flight-ready aircraft mass | Pilot needs to transport aircraft to a field alone |
| Maximum steady wind for survey flight | Agronomist needs imagery of all cooperative fields |

:::

Check traceability in both directions. A stakeholder need with no linked requirement is an orphan need (here, low cost per flight and neighbor noise still lack requirements). A requirement linked to no stakeholder need is gold-plating: an arbitrary constraint that adds cost or weight and should be justified or removed.

## Verification

Assign a verification method when writing each requirement, since the choice dictates what tests and instrumentation the team must plan.

:::{prf:definition} Verification and validation
:label: def-verification

{term}`Verification` confirms that the system satisfies each specified requirement. {term}`Validation` confirms that the delivered system actually fulfills stakeholder needs.
:::

Verification and validation answer different questions: an aircraft can pass every requirement yet still fail validation if a key need was overlooked or a numerical limit was misstated.

NASA (2016, Section 5.3) defines four verification methods, summarized in {numref}`tbl-verification`.

:::{table} The four standard verification methods with examples for a small uncrewed aircraft.
:label: tbl-verification

| Method | Description | Example |
| --- | --- | --- |
| Inspection | Examining or measuring the built aircraft without operating it | Measuring wingspan with a tape measure or mass on a scale |
| Analysis | Demonstrating compliance through calculation or simulation | Predicting takeoff distance with a performance model prior to fabrication |
| Demonstration | Operating the system to observe required functionality without detailed instrumentation | Observing a single operator assemble the aircraft without tools |
| Test | Operating the system under controlled conditions while recording quantitative data | Measuring takeoff roll from flight logs on a marked runway with wind data |

:::

Prior to fabrication, verification relies primarily on analysis supplemented by component bench tests (such as motor and propeller testing). After fabrication, inspection is the least expensive method and flight testing the most expensive. Choose the simplest method that conclusively verifies the requirement; verifying wingspan takes a tape measure, not a flight test.

{numref}`fig-vee` shows how verification and validation fit across the project life cycle.

:::{figure} figures/p13-vee.svg
:label: fig-vee
:alt: Seven boxes arranged as a V. The left leg goes down: stakeholder needs, requirements, then design (sizing, analysis, drawings). At the bottom is the build. The right leg goes up: bench and ground tests, then inspection, demonstration, and flight test, then the customer accepts the aircraft. Three dashed horizontal lines join boxes at the same height. Stakeholder needs is joined to the customer accepts the aircraft, labeled validation, does it do what they need. Requirements is joined to inspection, demonstration, and flight test, labeled verification, is each one met. Design is joined to bench and ground tests, labeled do the parts work.
:width: 95%

Systems engineering V-model. Each verification stage on the right checks the corresponding definition stage on the left, allowing tests to be planned alongside requirements well before fabrication.
:::

The left leg descends from stakeholder needs through requirements to detail design, and the right leg ascends through integration and testing. Bench and ground tests verify component and subsystem designs; inspections, demonstrations, and flight tests verify system requirements; and customer acceptance validates the aircraft against stakeholder needs.

## The compliance matrix

Once requirements, thresholds, targets, and verification methods are defined, track current design status in a central {term}`compliance matrix`.

{numref}`tbl-compliance` shows the survey aircraft compliance matrix after the first conceptual design pass, where current values still come from preliminary analysis and estimates.

:::{table} Compliance matrix for the hypothetical survey aircraft after the first design pass (all values invented for illustration).
:label: tbl-compliance

| Requirement | Unit | Threshold | Target | Current | Status | Method |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Area photographed per flight | ha | ≥ 40 | ≥ 60 | 46 | Meets threshold | Test |
| Takeoff distance from farm track | m | ≤ 30 | ≤ 20 | 34 | Does not meet threshold | Test |
| Setup time from case to flight-ready | min | ≤ 12 | ≤ 8 | 10 | Meets threshold | Demonstration |
| Flight-ready aircraft mass | kg | ≤ 4.0 | ≤ 3.5 | 3.8 | Meets threshold | Inspection |
| Maximum steady wind for survey flight | m/s | ≥ 8 | ≥ 10 | 8 | Meets threshold | Test |

:::

Of the 5 requirements, 4 meet their threshold and 1 fails: predicted takeoff distance is 34 m against a 30 m threshold. The number of requirements meeting their target is 0. Among the 4 passing rows, 3 have margin above their threshold, while wind capability sits right on its limit.

The matrix also directs the next iteration. Takeoff distance must drop by at least 4 m. Enlarging the wing would shorten takeoff roll, but mass already has little margin remaining, so a wing-area trade study is needed before changing the layout.

Maintain this matrix throughout the project, updating current values from initial estimates to preliminary calculations and finally to physical measurements. Adding a column recording the source of each current value keeps the table auditable. [Page 11.3](../chapter-11/comparing-and-learning.md#met-not-met-or-not-shown-yet) shows this matrix after the first flights.

:::{admonition} Your RFP
:class: rfp

Assignment A1 asks for the requirements your aircraft must meet, with the need behind each one, and for the conflicts between them.

- Which RFP statements include numerical values and units, and which do not? For qualitative statements, what observable evidence will verify compliance?
- Which RFP limits are strict thresholds? Where might your team set an ambitious target, and what design penalty would it carry?
- Pick a single stakeholder need: how many separate requirements are needed to cover it completely?
- Which pairs of your requirements push one design quantity in opposite directions, and which three requirements do you expect to shape the aircraft most?
- For each requirement, identify the appropriate verification method and project phase.
:::

:::{important} Summary
- Write each requirement as a single "shall" statement specifying its condition and measurable value (with units), and document its parent need and rationale.
- Assign the simplest conclusive verification method when writing each requirement.
- Maintain a living compliance matrix from first sizing estimates through flight test so missed thresholds guide each design iteration.
:::

:::{exercise} For discussion
:label: ex-requirements

1. Rewrite the following draft requirement to satisfy all five SMART criteria ({numref}`tbl-smart`): "The aircraft shall be quiet and shall use a small propeller."
2. In {numref}`tbl-compliance`, suppose the team reduces aircraft mass to the 3.5 kg target. Which other rows are likely to change, and in which direction?
3. Name one small-UAS requirement that can only be verified through flight testing and one where flight testing would be unnecessary.
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-1.html
:label: quiz-chapter-1
:width: 100%
:enumerated: false

Chapter 1 self-check quiz: eight questions presented one at a time with immediate explanations. Ungraded and not recorded.
:::

## References

- NASA (2016). *NASA Systems Engineering Handbook*, NASA/SP-2016-6105 Rev 2. National Aeronautics and Space Administration. Section 5.3, Product Verification, and Appendix C, How to Write a Good Requirement.

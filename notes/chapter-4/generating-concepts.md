---
title: "4.1 Generating concepts"
short_title: 4.1 Generating concepts
---

The requirements define what the aircraft must do, not what it looks like. This page explains how to generate a broad set of design concepts before narrowing them down. [Page 4.2](configuration-options.md) reviews the layout options for each major subsystem, and [page 4.3](selecting-a-concept.md) shows how to evaluate and select among candidates.

:::{note} Key takeaways
- A concept defines the overall arrangement of the aircraft: its external geometry and the placement of its major components.
- Generate a wide set of concepts first and defer evaluation until afterward.
- Brainstorming gathers ideas from the entire team, while a morphological chart systematically builds concepts by selecting one option per functional row.
- Record each concept as a complete selection across every row of the chart and draw all candidates to the same scale.
:::

## What a concept is

Early in conceptual design, before detailed drawings or sizing calculations exist, we work with preliminary aircraft concepts.

:::{prf:definition} Concept
:label: def-concept

A {term}`concept` is an overall arrangement of the aircraft, specifying its general geometry and the placement of its main components and subsystems.
:::

The layout of those primary components defines the {term}`configuration`. It influences every calculation that follows, including drag, empty weight, and center-of-gravity location, as well as how the aircraft is manufactured and transported to the field.

## Why we want many concepts

Three realities shape concept generation:

- The first idea a team considers is rarely the best, so the initial set needs to be broad.
- Detailed analysis of many designs is impractical, so the set must be narrowed efficiently.
- Because little quantitative analysis is available at this stage, early screening relies heavily on engineering judgment.

Concept development accordingly proceeds in two phases ({numref}`fig-concept-process`). First, the team generates candidates without evaluating them. Next, it screens out concepts that violate hard constraints, compares the remaining candidates, and refines them. That comparison typically suggests new or hybrid configurations, which feed back into the candidate set.

:::{figure} figures/p41-process.svg
:label: fig-concept-process
:alt: Five boxes in a row joined by arrows, from left to right: requirements and concept of operations; generate many concepts; remove the concepts that break a limit; compare the rest and improve them; a few concepts to carry forward. A second arrow goes from the fourth box back to the second box and is labeled new and combined concepts.
:width: 100%

Schematic of the concept-generation loop. Comparing candidates often yields new and hybrid concepts that return to the set, so the pool expands and contracts before converging.
:::

## Brainstorming

Brainstorming is a practical method for gathering a large number of ideas in a short session. The whole team participates using the following sequence:

1. Start from a single guiding question. For the [survey aircraft of Chapter 1](../chapter-1/needs-and-conops.md#example-aircraft): "What could an aircraft look like that photographs the cooperative's fields and operates from its farm tracks?" The question must align with the mission statement, CONOPS, and requirements; otherwise, the session generates solutions to the wrong problem.
2. Have each team member work independently first, sketching ideas on cards (one idea per card, with only brief annotations).
3. Have members present one idea at a time while others build on it or combine it with their own sketches.
4. Cap the session at 30 minutes.

Teams generate a wider range of concepts when members approach the problem from different perspectives: aerodynamics, structures, propulsion, flight controls, manufacturing, flight operations, and customer needs.

Effective brainstorming follows five rules (Cross, 2008):

1. Defer all criticism during the session.
2. Aim for a large quantity of ideas.
3. Welcome unconventional ideas.
4. Present each idea concisely.
5. Combine and build on other members' ideas.

Rules 1 and 3 support rule 2: team members who expect immediate criticism stop contributing.

Assigning a moderator who enforces the rules without proposing ideas helps keep the session productive. A peer from outside the course can fill this role.

## The morphological chart

Brainstorming relies on whatever ideas occur to the team in the moment. A morphological chart is more systematic, requiring the team to examine each aircraft function in turn.

:::{prf:definition} Morphological chart
:label: def-morphological-chart

A {term}`morphological chart` is a matrix with one row for each function the aircraft must perform and columns listing alternative ways to accomplish that function. Selecting one option from each row defines a concept.
:::

Construct the chart in three steps:

1. List the primary functions of the aircraft, one per row. Because each function maps to a major component, each row also defines a configuration decision.
2. Populate each row with viable options. [Page 4.2](configuration-options.md) summarizes the standard choices for small fixed-wing aircraft.
3. Combine one option from each row to form complete concepts.

{numref}`tbl-chart` shows a morphological chart for the survey aircraft.

:::{table} Morphological chart of the invented survey aircraft.
:label: tbl-chart

| Function | Choice | Option 1 | Option 2 | Option 3 | Option 4 | Option 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Produce lift | Wing position | High | Mid | Low | | |
| Hold the parts together | Fuselage layout | Single fuselage | Pod and boom | Twin boom | None (flying wing) | |
| Keep the aircraft stable | Tail | Conventional | T-tail | V-tail | H-tail | None ({term}`elevons <Elevon>`) |
| Produce thrust | Propeller position | {term}`Tractor` on the nose | {term}`Pusher` behind the wing | Two tractors on the wing | | |
| Take off and land | Landing gear | {term}`Tricycle <Tricycle landing gear>` | {term}`Tail-dragger` | None (hand launch) | | |
| Take the pictures | Camera position | In the nose | In the belly | In a pod under the wing | | |

:::

The chart has 6 rows, giving a total number of combinations equal to the product of the option counts in each row:

$$
3 \times 4 \times 5 \times 3 \times 3 \times 3 = 1{,}620
$$

Evaluating 1,620 concepts is neither feasible nor useful, and many combinations are physically incompatible. A flying wing, for instance, has no tail to select, and twin booms exist primarily to clear a rear-mounted pusher propeller; pairing twin booms with a nose tractor adds joints and structural weight for little benefit. Use the chart as a structured source of ideas, selecting combinations that are mutually consistent and meaningfully different.

## From the chart to concepts

Record each concept as a complete selection across every row of the chart so its configuration choices are explicit. {numref}`tbl-concepts` lists four concepts for the survey aircraft, illustrated in {numref}`fig-concepts`.

:::{table} Four concepts of the invented survey aircraft, each as one option from every row of {numref}`tbl-chart`.
:label: tbl-concepts

| Concept | Wing position | Fuselage layout | Tail | Propeller position | Landing gear | Camera position |
| --- | --- | --- | --- | --- | --- | --- |
| A, Tractor | High | Single fuselage | Conventional | Tractor on the nose | Tail-dragger | In the belly |
| B, Pod and boom | High | Pod and boom | V-tail | Pusher behind the wing | Tricycle | In the nose |
| C, Twin boom | High | Twin boom | H-tail | Pusher behind the wing | Tricycle | In the nose |
| D, Flying wing | Mid | None (flying wing) | None (elevons) | Pusher behind the wing | None (hand launch) | In the belly |

:::

:::{figure} figures/p41-concepts.svg
:label: fig-concepts
:alt: Four small aircraft in a row, each drawn from above and, under that, from the left side, with the nose to the left and the propeller and the camera labeled. Concept A, Tractor: a propeller on the nose, a single fuselage with a conventional tail, two main wheels and a tail wheel, and the camera under the belly. Concepts B, Pod and boom, and C, Twin boom: a short pod with the camera in its nose, three wheels, and a propeller behind the wing, above one thin boom to a V-tail in B and between two booms to a tail with two fins in C. Concept D, Flying wing: a swept wing with a small center body, a propeller behind it, fins at the wing tips, the camera under the belly, and no tail and no wheels.
:width: 100%

Schematic of the four sample concepts, all drawn to the same wingspan. They differ in propeller and camera placement, tail support structure, and takeoff method.
:::

Three guidelines keep the candidate set useful:

- **Distinct concepts.** Two concepts are distinct only when they differ in ways that affect the engineering: load paths, mass distribution, assembly, or takeoff and landing behavior. Changing the wingtip shape on Concept A does not create a new concept.
- **Consistent scale and detail.** Draw every concept to the same scale and with the same level of detail. A more polished sketch can look unfairly appealing during comparison. A parametric CAD model is helpful here because it generates every layout from the same baseline parameters and updates cleanly when sizing changes.
- **Internal volume and access.** Before adding a concept to the set, verify that it accommodates the battery and payload and provides practical access to both. The sketches in {numref}`fig-concepts` locate the camera; a complete concept record should also show battery placement and access hatches.

## What goes wrong

Ulrich and Eppinger (2016) identify five common failure modes in concept generation:

- Considering only one or two concepts, often those proposed by the most vocal team members.
- Ignoring existing designs in related applications; for a small aircraft, that includes commercial uncrewed aircraft and radio-controlled models.
- Allowing only one or two members to participate, which undermines team buy-in later.
- Failing to combine strong partial solutions from different concepts.
- Overlooking an entire class of configurations, such as generating a set where every candidate uses a nose-mounted tractor propeller.

Sketch cards, a morphological chart, and a written record of each concept help prevent all five pitfalls.

:::{admonition} Your RFP
:class: rfp

Assignment A4 requires a morphological chart and distinct configurations drawn from it, each modeled in the course parametric CAD template. The RFP defines the mission, payload, operating field, and limits on size, weight, and power.

- Which functions must your aircraft perform according to your requirements and CONOPS, and what rows do they produce in your chart?
- Where can the payload, battery, and avionics be located in each concept, and how will your team access them?
- Does each concept provide sufficient volume for the battery and payload from your weight estimate?
- Does each concept differ from the others in ways that materially change the engineering?
- What existing small aircraft fly a similar mission, which configurations do they use, and are any of those configurations missing from your set?
:::

:::{important} Summary
- Generate a broad pool of concepts before evaluating or screening them.
- Brainstorm with the entire team under the five rules, then build a morphological chart with one row per function.
- Record each concept as one option from every row of the chart, and draw all concepts to the same scale and level of detail.
:::

:::{exercise} For discussion
:label: ex-generating-concepts

1. During brainstorming, each member sketches ideas individually before presenting to the group. What does the team risk losing if it skips that step?
2. Identify two additional incompatible combinations in {numref}`tbl-chart` and explain why each is impractical.
3. Compose a fifth concept for the survey aircraft from {numref}`tbl-chart` that is distinct from the four in {numref}`tbl-concepts`. Which engineering aspects does it change?
:::

## References

- Cross, N. (2008). *Engineering Design Methods: Strategies for Product Design* (4th ed.). Wiley.
- Ulrich, K. T., and Eppinger, S. D. (2016). *Product Design and Development* (6th ed.). McGraw-Hill Education. Chapter 7.

---
title: "4.1 Generating concepts"
short_title: 4.1 Generating concepts
---

The requirements say what the aircraft has to do. They do not say what it looks like. This page shows how a team produces many concepts before it chooses one. [Page 4.2](configuration-options.md) describes the options for each part of the layout, and [page 4.3](selecting-a-concept.md) shows how to choose among the candidates.

:::{note} What to take from this page
- A concept is one overall arrangement of the aircraft: what it looks like and where its main parts are.
- The team generates many concepts first and judges them afterward.
- Brainstorming collects ideas from the whole team. A morphological chart builds concepts from the functions of the aircraft, one option per row.
- Each concept is recorded as one option from every row of the chart and drawn at the same scale as the others.
:::

## What a concept is

We need a name for an aircraft that exists only as a sketch.

:::{prf:definition} Concept
:label: def-concept

A {term}`concept` is one overall arrangement of the aircraft: what it looks like, and where its main parts and subsystems are.
:::

The arrangement of the main parts is the {term}`configuration` of the concept. It affects every number we compute later: the drag, the empty weight, and the position of the center of gravity. It also determines how the aircraft is built and how it is carried to the field.

## Why we want many concepts

Three facts shape this step.

- The first concept a team thinks of is seldom the best one, so the set has to be wide.
- A team cannot analyze many concepts in detail, so the set has to shrink quickly.
- At this stage there is little analysis to choose with. The choice rests mostly on engineering judgment.

The work therefore has two parts ({numref}`fig-concept-process`). First the team generates concepts without judging them. Then it removes the concepts that break a limit, compares the rest, and improves them. The comparison usually suggests new concepts, and those go back into the set.

:::{figure} figures/p41-process.svg
:label: fig-concept-process
:alt: Five boxes in a row joined by arrows, from left to right: requirements and concept of operations; generate many concepts; remove the concepts that break a limit; compare the rest and improve them; a few concepts to carry forward. A second arrow goes from the fourth box back to the second box and is labeled new and combined concepts.
:width: 100%

Schematic. The comparison sends new and combined concepts back into the set, so the number of concepts goes down and up before it settles.
:::

## Brainstorming

Brainstorming is the best known way to collect many ideas in a short time. The whole team takes part, and a session runs like this:

1. Start from one question. For the survey aircraft of [Chapter 1](../chapter-1/needs-and-conops.md): "What could an aircraft look like that photographs the fields of the cooperative and flies from its farm tracks?" The question has to agree with the mission statement, the CONOPS, and the requirements. If it does not, the session produces concepts for the wrong problem.
2. Each member works alone first and sketches ideas on cards, one idea per card, with only a few words.
3. Each member then presents one idea at a time. The others build on it or combine it with their own.
4. Stop after 30 minutes at most.

A team produces more varied ideas when its members think about different things: aerodynamics, structures, propulsion, controls, building, flying, and the customer.

Brainstorming has five rules (Cross, 2008):

1. No criticism during the session.
2. A large number of ideas is the goal.
3. Unusual ideas are welcome.
4. Each idea is presented briefly.
5. Members combine and improve the ideas of others.

Rules 1 and 3 are there for rule 2, because a member who expects criticism stops offering ideas.

It helps to have a moderator who offers no ideas and only keeps the rules. A friend from outside the course can do this.

## The morphological chart

Brainstorming depends on what the members happen to think of. A morphological chart is more systematic. It makes the team look at each part of the aircraft in turn.

:::{prf:definition} Morphological chart
:label: def-morphological-chart

A {term}`morphological chart` is a table with one row for each function the aircraft has to perform. Along each row are the different ways of performing that function. One option from each row makes a concept.
:::

We build the chart in three steps:

1. List the main functions of the aircraft, one row per function. Each main function belongs to one main part of the aircraft, so the row also names the choice for that part.
2. Fill each row with the options that could perform the function. [Page 4.2](configuration-options.md) describes the usual options for a small aircraft.
3. Pick one option from each row. Each set of picks is a concept.

{numref}`tbl-chart` is a chart for the survey aircraft.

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

The chart has 6 rows, and the number of combinations is the product of the number of options in each row:

$$
3 \times 4 \times 5 \times 3 \times 3 \times 3 = 1{,}620
$$

No team can evaluate 1,620 concepts, and many of these combinations make no sense. A flying wing has no tail to choose. Twin booms are usually there to make room for a propeller behind the pod. With the propeller on the nose they add joints and parts for little gain. The chart is a source of concepts. The team picks the combinations that could work and that differ from each other.

## From the chart to concepts

Each concept is recorded as one option from every row of the chart, so that anyone can see which options it uses. {numref}`tbl-concepts` gives four concepts for the survey aircraft, and {numref}`fig-concepts` shows them.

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

Schematic of the four invented concepts, all drawn with the same wingspan. The four differ in where the propeller and the camera are, in what carries the tail, and in how they take off.
:::

Three rules keep the set useful.

- **Distinct concepts.** Two concepts are distinct when they differ in a way that changes the engineering: the structure, the position of the masses, the assembly, or the takeoff. Concept A with a different wing tip is still concept A.
- **One scale and one level of detail.** Draw every concept at the same scale, with the same parts shown. A concept that is drawn with more care than the others looks better than it is. A parametric CAD model helps here: it generates every concept from the same model with a different set of dimensions, and a concept can be generated again when the sizing changes.
- **Room for what the aircraft carries.** Before a concept joins the set, check that it has a place for the battery and for the payload, and that both can be reached. The sketches of {numref}`fig-concepts` mark the camera. A complete record also marks the battery and the hatch.

## What goes wrong

Ulrich and Eppinger (2016) list five ways in which concept generation fails:

- The team considers only one or two concepts, often those of its most assertive members.
- The team does not look at the concepts that others use for related and unrelated products. For a small aircraft, that means existing uncrewed aircraft and model aircraft.
- Only one or two members take part, and the rest of the team does not stand behind the result.
- Good partial solutions from different concepts are never combined.
- A whole category of solutions is never considered. A set in which every concept has its propeller on the nose is an example.

The cards, the chart, and the written record of each concept are there to prevent these failures.

:::{admonition} Your RFP
:class: rfp

Assignment A4 asks for a morphological chart and for distinct configurations drawn from it, each built in the parametric CAD model of the course. The RFP sets the mission, the payload, the field, and the limits on size, weight, and power.

- Which functions does your aircraft have to perform, according to your requirements and your CONOPS? Which rows does that give your chart?
- Where could the payload, the battery, and the avionics go in each of your concepts, and how are they reached?
- Does each of your concepts have room for the battery and the payload of your weight estimate?
- Does each of your concepts differ from the others in a way that changes the engineering?
- Which existing small aircraft fly a similar mission? Which configurations do they use, and which are missing from your set?
:::

:::{important} Summary
- Generate many concepts before judging any of them.
- Brainstorm with the whole team under the five rules, then build a morphological chart with one row per function.
- Record each concept as one option from every row of the chart, and draw all concepts at the same scale and level of detail.
:::

:::{exercise} For discussion
:label: ex-generating-concepts

1. In a brainstorming session each member sketches ideas alone before anyone presents one. What would the team lose if it skipped that step?
2. In {numref}`tbl-chart`, find two more combinations that make no sense and say why.
3. Compose a fifth concept for the survey aircraft from {numref}`tbl-chart` that is distinct from the four of {numref}`tbl-concepts`. In what way does it change the engineering?
:::

## References

- Cross, N. (2008). *Engineering Design Methods: Strategies for Product Design* (4th ed.). Wiley.
- Ulrich, K. T., and Eppinger, S. D. (2016). *Product Design and Development* (6th ed.). McGraw-Hill Education. Chapter 7.

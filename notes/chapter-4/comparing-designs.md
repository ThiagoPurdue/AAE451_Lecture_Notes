---
title: "4.4 Comparing designs with numbers"
short_title: 4.4 Comparing designs
---

[Page 4.3](selecting-a-concept.md) left two concepts on the table and asked for numbers. The same situation returns in every later chapter: a longer wing, a larger tail, another propeller, one more cell in the battery. This page shows how to compare such alternatives so that the comparison shows the cost of a change as well as its gain. The example is the aspect ratio of the [survey aircraft](../chapter-1/needs-and-conops.md#example-aircraft).

:::{note} Key takeaways
- A design decision has four parts: a question, at least three alternatives, the same results for each one, and a decision that states what gets worse.
- Changing one input at a time shows what that input does. It does not show whether to change it, because other parts of the aircraft must follow.
- Compare designs that meet the same requirements and carry every consequence of the change: masses, sizes, positions, and settings.
- An uncertain input matters for a decision only if it changes the order of the alternatives.
:::

## The four parts of a decision

:::{prf:definition} Trade study
:label: def-trade-study

A {term}`trade study` evaluates several designs that could meet the same requirements, compares them on the same results, and selects one of them (NASA, 2016, Section 4.4).
:::

Write four parts for every decision:

1. **The question**, with the requirement or the discipline that raises it. "Would a wing with a higher aspect ratio make the aircraft lighter?" is a question. "We studied the wing" is not.
2. **The alternatives.** Use at least three, and include the present design. The steps must be large enough to change the answer. An aspect ratio of 6.4 beside 6.5 teaches nothing.
3. **The evidence.** Report the same results for every alternative, from the same model with the same inputs.
4. **The decision and its cost.** Name what gets worse and why the team accepts it. If nothing gets worse, a consequence is probably missing.

Keeping the present design is a valid decision when the comparison supports it.

## One input at a time

A sensitivity study changes one input, holds all the others, and records the results. Page 2.3 did this for the design point, and [page 3.3](../chapter-3/takeoff-weight.md#when-an-assumption-changes) for the takeoff mass. Three rules make the study useful:

- Change each input by an amount that could really happen. A structure 10% heavier than planned is common; a zero-lift drag 50% lower is not.
- Report several results, because an input that barely moves one of them can move another one a lot.
- Order the inputs by the size of their effect. The first two are the ones to measure early.

This study answers "what does this input do?" It does not answer "should we change it?" In a real aircraft the other inputs do not stay where they were.

## Completing the change

Suppose the team asks whether a higher aspect ratio makes the survey aircraft lighter. A higher aspect ratio lowers induced drag, so the mission needs less energy and the battery shrinks. If the empty weight fraction stays at 0.72, the takeoff mass falls every time the aspect ratio rises, as the dashed line of {numref}`fig-aspect-ratio-mass` shows. An aspect ratio of 8 appears to save 90 g.

The empty weight fraction does not stay the same. The span grows, the lift acts farther from the root, and the wing becomes thinner at the same time. Page 5.1 shows that [the mass of the spar](../chapter-5/wing-design.md#what-the-span-costs-the-spar) then grows with the aspect ratio to the power 1.5, and with the weight it carries to the same power. The spar of the present design has a mass of 65 g. {numref}`tbl-aspect-ratio-mass` sizes the aircraft again with a spar that follows the wing.

:::{table} The survey aircraft sized at four aspect ratios, with the same wing loading, the same mission, and the same takeoff distance. The span, the battery, and the spar are those of the complete change.
:label: tbl-aspect-ratio-mass

| Aspect ratio | Span (m) | Battery (kg) | Spar (g) | Takeoff mass, aspect ratio alone (kg) | Takeoff mass, complete change (kg) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 5.0 | 1.26 | 0.34 | 44 | 3.75 | 3.64 |
| 6.5, present design | 1.43 | 0.31 | 65 | 3.59 | 3.59 |
| 8.0 | 1.59 | 0.29 | 89 | 3.50 | 3.63 |
| 10.0 | 1.81 | 0.28 | 131 | 3.43 | 3.74 |

:::

:::{figure} figures/p44-aspect-ratio.svg
:label: fig-aspect-ratio-mass
:alt: Plot of takeoff mass, from 3.3 to 4.0 kilograms, against aspect ratio, from 4.5 to 10. A dashed line, aspect ratio alone, falls all the way from 3.83 kilograms at 4.5 to 3.43 at 10. A solid line, aspect ratio and the spar that follows, falls from 3.68 to a flat minimum near 6.5 and rises to 3.74 at 10. The two lines cross at a dot, the present design, at an aspect ratio of 6.5 and 3.59 kilograms.
:width: 85%

Takeoff mass of the survey aircraft against aspect ratio, computed with the sizing of Chapter 3. With the aspect ratio alone, longer is always lighter. With the spar that the span requires, the lightest aircraft has an aspect ratio near 6.5.
:::

At an aspect ratio of 8 the complete change makes the aircraft 31 g heavier, not 90 g lighter. The spar gains 25 g, the battery loses 16 g, and the rest of the aircraft grows with the takeoff weight, as page 3.3 explained with the growth factor.

The first comparison was not wrong in its arithmetic. It answered another question, which is how heavy the aircraft would be if a longer spar weighed nothing.

Two conditions keep the comparison fair. All the designs in the table have the same wing loading, so they stall at the same speed, and each one has the motor power that gives the same takeoff distance. If one design meets a requirement and the other does not, the lighter one has not won anything.

(what-a-change-moves)=
## What a change moves in the other disciplines

{numref}`tbl-coupling` lists common changes and what follows from each one. Use it to complete a change before you compare, and to find the disciplines that have to answer. The last column gives the pages with the theory.

:::{table} What common changes improve, what they cost, and where the notes explain it. Each row assumes that everything else stays the same.
:label: tbl-coupling

| Change | What improves | What it costs, and what has to follow | Pages |
| --- | --- | --- | --- |
| Larger wing (lower wing loading) | Stall speed, takeoff distance, tighter turns | More wetted area and more power at high speed; a heavier wing; a larger tail for the same tail volume; larger load factor in a gust | [2.2](../chapter-2/five-constraints.md), [5.3](../chapter-5/static-stability.md), [8.1](../chapter-8/loads-and-vn-diagram.md) |
| Higher aspect ratio | Induced drag in the climb, the turns, and slow flight | A heavier spar in a thinner wing; a smaller chord and Reynolds number; a slower roll; a longer part to store | [5.1](../chapter-5/wing-design.md), [5.5](../chapter-5/control-surfaces.md), [8.2](../chapter-8/wing-and-tail.md) |
| Airfoil with more camber | Maximum lift, so a smaller wing or a lower stall speed | A stronger nose-down moment, so more tail download, more trim drag, and more torsion in the wing | [5.1](../chapter-5/wing-design.md), [5.4](../chapter-5/trim.md) |
| Larger horizontal tail or longer tail arm | Neutral point farther aft, so more static margin; more elevator power | Drag and mass; the mass is far aft, so the center of gravity moves aft and gives back part of the margin; a larger bending moment in the tail boom | [5.3](../chapter-5/static-stability.md), [8.2](../chapter-8/wing-and-tail.md), [8.6](../chapter-8/mass-properties.md) |
| Center of gravity farther forward | Static margin | More tail download, so more trim drag and a higher stall speed; more elevator to rotate and to fly slowly; more load on the nose wheel | [5.3](../chapter-5/static-stability.md), [5.4](../chapter-5/trim.md), [8.3](../chapter-8/landing-gear.md) |
| Propeller with a larger diameter | Thrust at low speed and efficiency | More torque, so more current unless the speed constant is lower; less ground clearance, so a longer and heavier landing gear | [6.1](../chapter-6/propellers.md), [6.3](../chapter-6/matching.md), [8.3](../chapter-8/landing-gear.md) |
| Propeller with a higher pitch | Thrust and efficiency at high speed | Less thrust per watt at the start of the takeoff, so a longer ground roll; more current | [6.1](../chapter-6/propellers.md), [6.3](../chapter-6/matching.md) |
| More cells at the same energy | Lower current, so lighter cables and less heat | A higher rotation speed, so a motor with a lower speed constant or a smaller propeller; other limits of the speed controller and the BEC | [3.3](../chapter-3/takeoff-weight.md), [6.2](../chapter-6/motor-and-battery.md), [7.3](../chapter-7/power-and-wiring.md) |
| Larger battery | Energy and highest current | More weight for every flight phase; the center of gravity moves toward the battery | [3.3](../chapter-3/takeoff-weight.md), [8.6](../chapter-8/mass-properties.md), [9.3](../chapter-9/mission-and-payload.md) |
| Shorter landing gear | Drag and mass | Less clearance for the propeller and for the tail at rotation | [5.2](../chapter-5/drag-buildup.md), [8.3](../chapter-8/landing-gear.md) |

:::

Read each row as a chain. A larger wing asks for a larger tail, the larger tail is heavier and sits far aft, the center of gravity moves aft, and the battery may have to move forward to restore the static margin. Stop when a step changes the results by less than you can build. Then compare.

## Which differences count

**Look at the shape before the number.** The solid line of {numref}`fig-aspect-ratio-mass` is flat near its minimum. Every aspect ratio from 5.1 to 8.0 gives a takeoff mass within 1% of the lightest aircraft, and 1% is less than the mass of the glue and the paint that nobody has weighed yet. In that range the takeoff mass does not decide. Roll rate, the depth for the spar, and the length of the packed wing do.

**Repeat the comparison with the least certain inputs at both ends of their range.** If the order of the alternatives stays the same, the decision is firm even though the numbers are not.

- With an empty weight fraction of 0.68 or 0.76 in place of 0.72, the present design has a takeoff mass of 2.98 kg or 4.52 kg. That is a large change, but the best aspect ratio only moves to 6.0 or 7.1. This input moves all the alternatives together.
- If the spar has half of the mass we assumed, the best aspect ratio is 8.6. If it has twice the mass, the best is 4.9. This input changes the order, so the mass of the spar is the number to find before the team fixes the span.

The same uncertain input can matter for one decision and not for another, so repeat the check for each decision.

## The effects table and the decision

Before the decision is final, show each discipline what the change means for it. {numref}`tbl-effects` does this for an aspect ratio of 8 in place of 6.5.

:::{table} Effects of raising the aspect ratio of the survey aircraft from 6.5 to 8. The replies are invented.
:label: tbl-effects

| Discipline | What changes | By how much | Reply |
| --- | --- | --- | --- |
| Aerodynamics | Induced drag factor; Reynolds number at the stall speed | −19%; from 184,000 to 167,000 | Needs airfoil data at the lower Reynolds number |
| Structures | Mass of the spar; depth of the wing at the root | +25 g; −9% | Needs the next larger tube, which still fits in the thinner root |
| Weight | Takeoff mass | +31 g | Accepted |
| Stability and control | Roll rate with ailerons of the same proportions | −10% | Accepted, the roll rate is above its limit |
| Operation | Longest packed part | from 1.43 m to 1.59 m, above the limit of 1.5 m | Not accepted: the wing needs a joint |

:::

The last reply changes the question. A wing joint adds mass, time at the field, and a place for a mistake, so the complete change is heavier than the table says. The team keeps an aspect ratio of 6.5 and writes down why: the takeoff mass is at its minimum, and the wing packs in one piece. It also writes what would reopen the question. If the wing gets a joint for another reason, or if the spar turns out much lighter than assumed, the comparison is run again.

:::{admonition} Your RFP
:class: rfp

Every assignment from A2 on asks for at least one decision of this kind, with its alternatives, its evidence, and its cost.

- For your last design decision, what were the three alternatives, and which one was the present design?
- Which masses, sizes, and positions have to change with your proposal? Did you change all of them before you compared?
- Do all your alternatives meet the RFP limits (6 kg takeoff weight, 150 cm wingspan, 1000 W electrical power)?
- Which of the differences you report are smaller than the uncertainty of your inputs?
- Which discipline pays for the change, and what does it ask in return?
:::

:::{important} Summary
- State the question, compare at least three alternatives on the same results, and write what the decision costs.
- Use one-at-a-time changes to find the inputs that matter, and complete changes to decide.
- Trace every change through the other disciplines with {numref}`tbl-coupling`, and compare designs that meet the same requirements.
- Test the order of the alternatives against the inputs you know least, and leave the decision to other results where the curve is flat.
:::

:::{exercise} For discussion
:label: ex-comparing-designs

1. A team compares two propellers and finds that the larger one shortens the ground roll by 3 m. Using {numref}`tbl-coupling`, list what the team has to change in the aircraft before that comparison is fair.
2. In {numref}`tbl-aspect-ratio-mass`, the aircraft with an aspect ratio of 5 is heavier with the aspect ratio alone than with the complete change. Explain why.
3. The survey aircraft would be flown from a van that can carry a one-piece wing of 1.7 m. Which entry of {numref}`tbl-effects` changes, and would you choose another aspect ratio?
4. Your team is not sure whether the zero-lift drag of its aircraft is 0.032 or 0.040. Describe how you would find out whether this matters for the choice between two battery sizes.
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-4.html
:label: quiz-chapter-4
:width: 100%
:enumerated: false

Quiz on Chapter 4: eight questions, one at a time, with the explanation after each answer. It is not graded and nothing is recorded.
:::

## References

- NASA (2016). *NASA Systems Engineering Handbook*, NASA/SP-2016-6105 Rev 2. National Aeronautics and Space Administration. Section 4.4, Design Solution Definition, and Section 6.8, Decision Analysis.

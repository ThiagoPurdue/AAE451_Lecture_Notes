---
title: "4.3 Selecting a concept"
short_title: 4.3 Selecting a concept
---

[Page 4.1](generating-concepts.md) left us with four concepts for the survey aircraft and no analysis of any of them. This page shows how a team narrows such a set to the one or two concepts it carries forward. It applies two methods, the Pugh matrix and the weighted decision matrix, to the survey aircraft.

:::{note} What to take from this page
- A concept that breaks a hard limit leaves the set before any scoring.
- Each criterion comes from a requirement or a need and has to separate the concepts.
- A Pugh matrix compares every concept with a datum, using +, S, and − and no weights. Its main product is better concepts.
- A weighted decision matrix gives each concept one weighted score. Its scores are judgments, so we test whether a change in one of them changes the order.
:::

## The gate comes first

Some requirements are hard limits: a maximum weight, a maximum wingspan, a maximum power, a takeoff from a given surface. A concept either meets a hard limit or it does not.

:::{prf:definition} Gate
:label: def-gate

The {term}`gate` is the check of every concept against the hard limits, made before the concepts are compared. A concept that breaks a limit leaves the set.
:::

Keep the hard limits out of the scoring. If a limit were one criterion among others, a concept that breaks it could still collect the highest total from its other qualities.

Some limits can be checked on a sketch, such as the way the aircraft takes off. Others need numbers. The wingspan follows from the wing area of the design point and the aspect ratio of the concept. The weight comes from the weight estimate, and the power from that weight and the power loading of the design point. Check those limits with the numbers you have, and check them again when the numbers change.

For the survey aircraft, one requirement of [page 1.3](../chapter-1/requirements.md) reads "The aircraft shall take off from dry, short grass within 30 m in no wind." Concept D, the flying wing, has no landing gear and is launched by hand. As written, the requirement does not say whether a hand launch counts, so the team asks the customer. The customer answers that the aircraft has to take off from the track on its own wheels, as the concept of operations of [page 1.2](../chapter-1/needs-and-conops.md) describes. The team adds those words to the requirement, and concept D does not pass the gate. Concepts A, B, and C pass.

For a concept that fails, record what would have to change for it to pass. Concept D would need wheels, and that makes a new concept for the set.

## Criteria

The concepts that pass the gate are compared against criteria. A {term}`criterion` is a quality on which a concept can be better or worse. Three rules apply:

- Each criterion comes from a requirement or a need, and the team records which one.
- Each criterion separates the concepts. If every concept does equally well on it, drop it or make it more specific.
- The list stays short enough to work through in one meeting, usually five to ten criteria.

{numref}`tbl-criteria` gives six criteria for the survey aircraft. Each one serves a need of [page 1.2](../chapter-1/needs-and-conops.md). Two of those needs, the cost of a flight and the noise over the houses, had no requirement on page 1.3. The team writes those two requirements now, so that every criterion can name the requirement it serves.

:::{table} Criteria for the invented survey aircraft, with the need each one serves.
:label: tbl-criteria

| Criterion | Need it serves | Why it separates the concepts |
| --- | --- | --- |
| Camera lens protected from dirt | Pictures that show a crop problem | The camera looks down, and a wheel ahead of the lens throws dirt on it |
| Few joints to assemble | Ready to fly in a few minutes | Each joint is time at the field and a place for a mistake |
| Short packed length | Taken to the field by one person | The longest part sets the size of the case |
| Rolls straight on the track | Fly from the farm tracks | A farm track is narrow, and a swerve during the ground roll ends in the crop |
| Low propeller noise | Quiet over the houses | A propeller in the wake of the wing is louder |
| Simple to build and repair | Each flight costs little | More parts cost more to make and to replace |

:::

## Pugh's method

We now have three concepts, six criteria, and no numbers. Pugh's method is made for this situation (Pugh, 1991).

:::{prf:definition} Pugh matrix and datum
:label: def-pugh-matrix

A {term}`Pugh matrix` has the criteria down the side and the concepts across the top. One concept is the {term}`datum <Datum concept>`. Every other concept is compared with the datum on each criterion and gets "+" (better), "−" (worse), or "S" (the same).
:::

"S" means not clearly better and not clearly worse. It is a judgment like the other two.

The method has ten steps (Clausing, 1994, after Pugh, 1991):

1. **Choose the criteria.** They come from the requirements and the needs. Assign no weights.
2. **Form the matrix.** Leave room for more columns, because new concepts will appear.
3. **Clarify the concepts.** Each concept is presented until every member understands it.
4. **Choose the datum.** Pick a concept that the team thinks is among the better ones. An existing aircraft can also be the datum. In this course, use one of your own concepts.
5. **Run the matrix.** Compare each concept with the datum, one cell at a time. Do not stay long on one cell, and write down every new idea that comes up.
6. **Count the +, the S, and the − of each concept.** Keep the three counts separate.
7. **Attack the negatives and build on the positives.** Change a promising concept to remove one of its −. Take a feature that earned a + and try it on another concept. Add each combined concept as a new column.
8. **Choose a new datum and run the matrix again.** A second datum tests the first result.
9. **Plan further work.** Some cells were hard to judge. Decide which analysis or test would settle them.
10. **Repeat** until a few strong concepts remain that the whole team supports.

The method has no weights and no single total, and both are missing on purpose. A concept with three + and three − is a different aircraft from a concept with six S. One total, with a point for each + and a point taken away for each −, would give both the same value. The three counts keep that difference in view. They also show which cells step 7 can improve.

### First run

The team expects concept B to do well, so B is the first datum ({numref}`tbl-pugh-1`).

:::{table} First run of the Pugh matrix for the invented survey aircraft. The datum is concept B, Pod and boom.
:label: tbl-pugh-1

<table>
<tr><th>Criterion</th><th>A, Tractor</th><th>C, Twin boom</th></tr>
<tr><th scope="row">Camera lens protected from dirt</th><td>−</td><td>S</td></tr>
<tr><th scope="row">Few joints to assemble</th><td>+</td><td>−</td></tr>
<tr><th scope="row">Short packed length</th><td>−</td><td>S</td></tr>
<tr><th scope="row">Rolls straight on the track</th><td>−</td><td>S</td></tr>
<tr><th scope="row">Low propeller noise</th><td>+</td><td>S</td></tr>
<tr><th scope="row">Simple to build and repair</th><td>+</td><td>−</td></tr>
<tr><th scope="row">Number of +</th><td>3</td><td>0</td></tr>
<tr><th scope="row">Number of S</th><td>0</td><td>4</td></tr>
<tr><th scope="row">Number of −</th><td>3</td><td>2</td></tr>
</table>

:::

The reasons behind the marks are recorded with the matrix:

- **Camera lens.** B and C carry the camera in the nose, ahead of every wheel. A carries it under the belly, behind the main wheels.
- **Joints.** A joins only the wing to the fuselage. B also joins the boom to the pod. C joins two booms and a tail.
- **Packed length.** The fuselage of A is one piece, as long as the aircraft. The booms of B and C come off.
- **Track.** B and C roll on a tricycle gear, which tends to roll straight. A is a tail-dragger, and a swerve on the ground tends to grow.
- **Noise.** The propellers of B and C work in the wake of the wing and the pod. The propeller of A works in undisturbed air.
- **Build and repair.** A has the fewest parts. C has the most.

The three counts of each column add up to 6, the number of criteria. Make this check on every column.

Concept A has as many − as +, and concept C has no +. The run still tells us where B is weak. Against A it is louder, it has one more joint, and it has more parts.

### A combined concept

Step 7 asks whether a − can be removed. The noise of B comes from its propeller, which sits behind the wing. Concept A is quiet because its propeller is ahead of everything. The team combines the two into concept E, Pylon tractor ({numref}`fig-hybrid`). It keeps the pod, the boom, the tail, and the nose camera of B. Its motor sits on a pylon above the wing, with the propeller ahead of the wing.

:::{figure} figures/p43-hybrid.svg
:label: fig-hybrid
:alt: Two side views of a small aircraft with a pod, a thin boom, a V-tail, and three wheels, nose to the left. In concept B, Pod and boom, the propeller is behind the wing, above the boom. In concept E, Pylon tractor, the motor sits on a pylon above the wing and the propeller is ahead of the wing. In both, the camera is in the nose.
:width: 100%

Schematic. Concept E keeps the pod, the boom, and the nose camera of concept B and moves the propeller into undisturbed air ahead of the wing.
:::

### Second run

For the second run the datum is concept A, and concept E has its own column ({numref}`tbl-pugh-2`).

:::{table} Second run of the Pugh matrix for the invented survey aircraft. The datum is concept A, Tractor.
:label: tbl-pugh-2

<table>
<tr><th>Criterion</th><th>B, Pod and boom</th><th>C, Twin boom</th><th>E, Pylon tractor</th></tr>
<tr><th scope="row">Camera lens protected from dirt</th><td>+</td><td>+</td><td>+</td></tr>
<tr><th scope="row">Few joints to assemble</th><td>−</td><td>−</td><td>−</td></tr>
<tr><th scope="row">Short packed length</th><td>+</td><td>+</td><td>+</td></tr>
<tr><th scope="row">Rolls straight on the track</th><td>+</td><td>+</td><td>+</td></tr>
<tr><th scope="row">Low propeller noise</th><td>−</td><td>−</td><td>S</td></tr>
<tr><th scope="row">Simple to build and repair</th><td>−</td><td>−</td><td>−</td></tr>
<tr><th scope="row">Number of +</th><td>3</td><td>3</td><td>3</td></tr>
<tr><th scope="row">Number of S</th><td>0</td><td>0</td><td>1</td></tr>
<tr><th scope="row">Number of −</th><td>3</td><td>3</td><td>2</td></tr>
</table>

:::

Concept E has the fewest −. It shares two of them with B: the boom joint and the parts that A does not have. The mark cannot show that the pylon adds more parts still. The weighted decision matrix will.

Concept C has the same marks as B in this run, and the first run showed it worse than B on two criteria and better on none. The two booms cause both −, so the team sees no way to remove them. The team drops C and keeps A, B, and E.

Step 9 applies to two cells. The team does not know how much quieter E is than B, or how much the pylon weighs. It plans a noise measurement of one motor and propeller, ahead of and behind a piece of wing, and a mass estimate of the pylon.

## The weighted decision matrix

The second method produces a number for each concept. It suits a short list, after the Pugh runs.

:::{prf:definition} Weighted decision matrix
:label: def-weighted-matrix

A {term}`weighted decision matrix` has the criteria down the side and the concepts across the top. Each criterion has a weight, each concept has a score on each criterion, and the weighted score of a concept is the sum of weight times score.
:::

We build it in four steps:

1. Give each criterion an importance $I_i$ from 0 to 10, and write down the reason. The weight of a criterion is its share of the total importance, so the weights add up to 1:

   $$
   w_i = \frac{I_i}{\sum_j I_j}
   $$ (eq-weight)

2. Define the scoring scale before scoring. Here a score goes from 1 to 5: 1 is poor, 3 is acceptable, and 5 is excellent.
3. Score each concept on each criterion, $s_{ik}$ for criterion $i$ and concept $k$, and write down the reason.
4. Compute the weighted score of each concept:

   $$
   J_k = \sum_i w_i\, s_{ik}
   $$ (eq-weighted-score)

A score is the same judgment as a Pugh mark, with a size. Two concepts with an S between them get the same score.

{numref}`tbl-weighted` is the matrix for concepts A, B, and E.

:::{table} Weighted decision matrix for the three remaining concepts of the invented survey aircraft. Every importance and every score is invented for this example.
:label: tbl-weighted

<table>
<tr><th>Criterion</th><th>Importance, <i>I</i></th><th>Weight, <i>w</i></th><th>A, Tractor</th><th>B, Pod and boom</th><th>E, Pylon tractor</th></tr>
<tr><th scope="row">Camera lens protected from dirt</th><td>9</td><td>0.231</td><td>2</td><td>5</td><td>5</td></tr>
<tr><th scope="row">Few joints to assemble</th><td>6</td><td>0.154</td><td>5</td><td>4</td><td>4</td></tr>
<tr><th scope="row">Short packed length</th><td>5</td><td>0.128</td><td>2</td><td>4</td><td>4</td></tr>
<tr><th scope="row">Rolls straight on the track</th><td>8</td><td>0.205</td><td>2</td><td>4</td><td>4</td></tr>
<tr><th scope="row">Low propeller noise</th><td>4</td><td>0.103</td><td>5</td><td>2</td><td>5</td></tr>
<tr><th scope="row">Simple to build and repair</th><td>7</td><td>0.179</td><td>5</td><td>4</td><td>2</td></tr>
<tr><th scope="row">Sum</th><td>39</td><td>1.000</td><td></td><td></td><td></td></tr>
<tr><th scope="row">Weighted score, <i>J</i></th><td></td><td></td><td>3.31</td><td>4.03</td><td>3.97</td></tr>
</table>

:::

The reasons behind the scores are recorded with the matrix, as they were for the marks:

- **Camera lens.** In B and E the camera is ahead of every wheel (5). In A it is behind the main wheels (2).
- **Joints.** A has one joint (5). B and E have two (4).
- **Packed length.** A packs at the full length of its fuselage (2). B and E pack with the boom off (4).
- **Track.** B and E roll on a tricycle gear (4). A is a tail-dragger, and a swerve on the track tends to grow (2).
- **Noise.** The propellers of A and E work in undisturbed air (5). The propeller of B works in the wake of the wing (2).
- **Build and repair.** A has the fewest parts (5). B adds a pod, a boom, and a motor mount (4). E adds a pylon with the motor wiring inside it (2).

For concept B, we use each importance and divide by their sum:

$$
\begin{aligned}
J_B &= \frac{9 \times 5 + 6 \times 4 + 5 \times 4 + 8 \times 4 + 4 \times 2 + 7 \times 4}{39} \\
&= \frac{157}{39} \\
&= 4.03
\end{aligned}
$$

The numerator is 155 for concept E and 129 for concept A. If you add the products of importance and score and do not divide, you get these numerators. They are the weighted scores times 39, so the order of the concepts is the same. The division keeps the result on the scoring scale, from 1 to 5.

Two checks catch most arithmetic mistakes in such a matrix:

- The weights add up to 1.
- A concept that scores the same value on every criterion gets that value as its weighted score. If a spreadsheet gives anything else, it is not applying the weights.

## How firm the result is

Concept B has the highest weighted score, 4.03, against 3.97 for E and 3.31 for A. Before we call B the winner, we look at the size of its lead: 0.05, which is 1.3% of the score of E.

Every score in the matrix is a judgment rounded to a whole point. One point on the first criterion alone moves a weighted score by its weight, 0.231. That is more than four times the lead of B over E. The matrix separates A from the other two. It does not separate B from E.

A second test is to change one importance and watch the order ({numref}`fig-sensitivity`). Concept E is weakest on "simple to build and repair," which has an importance of 7. At an importance of 6, B and E tie at 4.03, and below 6 concept E leads. An importance is not known to within one point.

:::{figure} figures/p43-sensitivity.svg
:label: fig-sensitivity
:alt: Line plot of the weighted score against the importance of the criterion simple to build and repair, from 0 to 10. The line of concept E, Pylon tractor, falls from 4.41 at an importance of 0 to 3.83 at 10, and the line of concept B, Pod and boom, stays close to 4.03; the two cross at an importance of 6, marked B and E tie at 4.03. The line of concept A, Tractor, rises from 2.94 to 3.43 and stays below the other two. A vertical dashed line marks the importance used in the matrix, 7, where the scores are 4.03 for B, 3.97 for E, and 3.31 for A.
:width: 80%

Computed for the invented example. One point less of importance on one criterion removes the lead of B: the two tie at 6, and below 6 concept E leads. Concept A stays third over the whole range.
:::

So the team carries B and E forward and lets the planned measurements decide. {numref}`tbl-forward` records each one with its gains and its costs. If one concept has to be named now, the team names B, gives the reason, keeps E as the alternative, and states which measurement would reverse the choice.

:::{table} The two concepts of the invented survey aircraft that are carried forward.
:label: tbl-forward

| Concept | Gains | Costs |
| --- | --- | --- |
| B, Pod and boom | Camera in the nose, ahead of the wheels. Tricycle gear, which rolls straight on the track. Fewer parts than E | Propeller in the wake of the wing and the pod, so more noise |
| E, Pylon tractor | Camera in the nose, ahead of the wheels. Tricycle gear, which rolls straight on the track. Propeller in undisturbed air, so less noise | A pylon to build, with its weight and drag. Thrust line far above the center of gravity, so the pitch trim changes with power |

:::

Write the costs as specifically as the gains. A team may select a concept that does not have the highest weighted score, if it gives the reason. Keep every concept and the matrix on file. When later analysis changes a score, score again.

## Controlled convergence

Look at how the number of concepts changed in the example ({numref}`fig-convergence`). It went down at the gate, up when the combined concept appeared, and down again in the second run and in the weighted decision matrix. This is what Pugh means by {term}`controlled convergence`: the team narrows the set and widens it again several times before it settles.

:::{figure} figures/p43-convergence.svg
:label: fig-convergence
:alt: Five columns of lettered discs, one column for each stage of the example, with the number of concepts above each column. Generated: A, B, C, and D, 4 concepts; after the gate: A, B, and C, 3; after the first run: A, B, C, and the new concept E, 4; after the second run: A, B, and E, 3; carried forward: B and E, 2. Dashed lines from A and from B to E are labeled combined into a new concept.
:width: 90%

Schematic of the invented example. The number of concepts falls, rises when concept E is combined from A and B, and falls again.
:::

Each run should leave the set with better concepts than it had before.

## Limits of the two methods

Both matrices record judgments so that the whole team can see and question them. They do not replace analysis.

- Look at how the features of a concept work together. The matrix judges them one row at a time.
- The concepts that remain are then compared with engineering analysis. Repeat the weight estimate for each one, and add the aerodynamics and the performance of the following chapters when you have them.

:::{admonition} Your RFP
:class: rfp

Assignment A4 asks you to compare your configurations in an evaluation matrix (a Pugh matrix or a weighted decision matrix) and to select one. The RFP states a maximum takeoff weight of 6 kg, a wingspan of 150 cm, an electrical propulsion power of 1000 W, and a budget of $400 for materials and components.

- Which statements of the RFP are limits that a concept either meets or does not meet? Which describe a quality that can be better or worse?
- Which of those limits can you check on a sketch, and which need the numbers of your constraint diagram and your weight estimate?
- Which requirement does each of your criteria serve? Does each criterion separate your concepts?
- Which concept is your datum, and why?
- If the importance of your least certain criterion changes by 2 points, does the order of your concepts change?
- Which analysis or test would settle the cells you are least sure of?
:::

:::{important} Summary
- Apply the hard limits as a gate, then compare the remaining concepts against criteria that come from the requirements and the needs.
- Run the Pugh matrix more than once, keep the three counts separate, and use each run to build better concepts.
- Check the arithmetic of a weighted decision matrix, and test whether its order holds after a small change in one importance or one score.
:::

:::{exercise} For discussion
:label: ex-selecting-a-concept

1. A team adds "meets the span limit" to its weighted decision matrix with an importance of 10. What can go wrong?
2. In {numref}`tbl-pugh-2`, concepts B and E differ in one row only. What does that row tell the team to find out? Which difference between B and E does the table not show?
3. The customer of the survey aircraft says that noise matters as much as a clean camera lens. Recompute the three weighted scores of {numref}`tbl-weighted` with an importance of 9 for the noise. Does the order change?
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-4.html
:label: quiz-chapter-4
:width: 100%
:enumerated: false

Quiz on Chapter 4: eight questions, one at a time, with the explanation after each answer. It is not graded and nothing is recorded.
:::

## References

- Clausing, D. (1994). *Total Quality Development: A Step-by-Step Guide to World-Class Concurrent Engineering*. ASME Press.
- Pugh, S. (1991). *Total Design: Integrated Methods for Successful Product Engineering*. Addison-Wesley.

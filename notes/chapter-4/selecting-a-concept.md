---
title: "4.3 Selecting a concept"
short_title: 4.3 Selecting a concept
---

[Page 4.1](generating-concepts.md) produced four concepts for the [survey aircraft](../chapter-1/needs-and-conops.md#example-aircraft) before any quantitative analysis. This page shows how to narrow a candidate pool to the one or two concepts worth carrying forward, applying both the Pugh matrix and the weighted decision matrix to the survey aircraft.

:::{note} Key takeaways
- Screen out any concept that violates a hard requirement before scoring begins.
- Derive every evaluation criterion from a requirement or customer need, and ensure it differentiates the candidates.
- A Pugh matrix compares each candidate against a datum using +, S, and − without weights; its primary value is sparking stronger hybrid concepts.
- A weighted decision matrix assigns each candidate a numerical score; because scores reflect judgment, run a sensitivity check to see whether small weight changes alter the ranking.
:::

## The gate comes first

Some requirements are hard constraints: maximum weight, maximum wingspan, maximum power, or takeoff from a specified surface. A concept either satisfies a hard constraint or it does not.

:::{prf:definition} Gate
:label: def-gate

A {term}`gate` is an initial pass-fail screen of every concept against hard requirements, conducted before comparative scoring. Any concept that violates a hard limit is eliminated.
:::

Keep hard constraints out of the scoring matrix. If a hard limit is entered as one criterion among several, a noncompliant concept could still achieve the highest total through strong scores elsewhere.

Some constraints can be checked directly from a sketch, such as the takeoff method. Others require preliminary numbers: wingspan follows from the design-point wing area and aspect ratio, weight from the weight buildup, and power from that weight and design-point power loading. Screen against the best numbers available now, and recheck whenever sizing numbers change.

For the survey aircraft, a requirement on [page 1.3](../chapter-1/requirements.md) states: "The aircraft shall take off from dry, short grass within 30 m in no wind." Concept D (the flying wing) has no landing gear and relies on hand launching. Because the requirement as written does not clarify whether hand launching is permitted, the team checks with the customer, who confirms that the aircraft must take off from the track on its own wheels, matching the concept of operations on [page 1.2](../chapter-1/needs-and-conops.md). The team clarifies the requirement accordingly; concept D fails the gate, while concepts A, B, and C advance.

Whenever a concept fails the gate, note what modification would allow it to pass. Concept D would require landing gear, which effectively creates a new candidate configuration.

## Criteria

Concepts that pass the gate are evaluated against selection criteria. A {term}`criterion` is an attribute on which one candidate can outperform another. Three rules guide criterion selection:

- Trace every criterion to a requirement or customer need, and document that link.
- Ensure every criterion differentiates the candidates; if all concepts perform equally well on a criterion, drop it or sharpen its definition.
- Keep the list compact enough to work through in a single session, typically five to ten criteria.

{numref}`tbl-criteria` lists six criteria for the survey aircraft, each tied to a need from [page 1.2](../chapter-1/needs-and-conops.md). Two of those needs (operating cost per flight and noise over neighboring houses) lacked formal requirements on page 1.3, so the team writes those two requirements now so every criterion traces directly to a requirement.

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

At this point we have three candidates, six criteria, and no quantitative analysis. Pugh's method is designed specifically for early qualitative screening (Pugh, 1991).

:::{prf:definition} Pugh matrix and datum
:label: def-pugh-matrix

A {term}`Pugh matrix` lists evaluation criteria along the rows and candidate concepts across the columns. One candidate is designated as the {term}`datum <Datum concept>`, and every other candidate is rated against it on each criterion as "+" (better), "−" (worse), or "S" (same).
:::

An "S" rating means neither clearly better nor clearly worse; it is an active engineering judgment just like "+" or "−".

The procedure follows ten steps (Clausing, 1994, after Pugh, 1991):

1. **Select the criteria** from the requirements and customer needs, without assigning weights.
2. **Construct the matrix**, leaving space for additional columns as hybrid concepts emerge.
3. **Clarify every concept** so all team members understand how each layout works.
4. **Select a datum**, choosing a candidate the team considers strong (an existing aircraft can also be used, though in this course use one of your own concepts).
5. **Evaluate each cell**, comparing every candidate against the datum one criterion at a time. Avoid bogging down on any single cell, and record new design ideas as they arise.
6. **Tally +, S, and − separately** for each concept.
7. **Attack weaknesses and combine strengths.** Modify promising concepts to eliminate "−" marks, transfer features that earned "+" marks onto other layouts, and enter each hybrid as a new column.
8. **Select a new datum and rerun the matrix** to verify that the first comparison was not skewed by the initial reference.
9. **Identify needed analysis or tests** for any cells that proved difficult to judge.
10. **Iterate** until a small set of strong, well-understood concepts remains with full team consensus.

The omission of weights and net totals is deliberate. A concept with three "+" and three "−" ratings is fundamentally different from one with six "S" ratings, yet summing +1 for each "+" and −1 for each "−" would give both a score of zero. Keeping the three tallies separate preserves that distinction and highlights exactly which weaknesses step 7 should address.

### First run

Because the team expects concept B to perform well, it selects B as the initial datum ({numref}`tbl-pugh-1`).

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

Document the rationale behind every rating alongside the matrix:

- **Camera lens.** Concepts B and C mount the camera in the nose ahead of all landing gear, whereas A places it under the belly behind the main wheels.
- **Joints.** Concept A requires only a wing-to-fuselage joint. Concept B adds a boom-to-pod joint, and C adds two boom joints plus tail attachments.
- **Packed length.** Concept A has a one-piece fuselage spanning the full aircraft length, while B and C have removable booms.
- **Track.** Concepts B and C use tricycle landing gear, which tracks straight, whereas tail-dragger A is prone to ground swerving.
- **Noise.** The pusher propellers on B and C operate in the wake of the wing and pod, whereas the tractor propeller on A operates in clean freestream air.
- **Build and repair.** Concept A has the lowest part count; C has the highest.

In every column, the three counts must sum to 6 (the total number of criteria), providing a quick arithmetic check.

Although concept A has equal "+" and "−" counts and concept C earns no "+", the matrix exposes where datum B is vulnerable: compared with A, it is louder, requires an extra structural joint, and has more parts.

### A combined concept

Step 7 asks whether any weakness can be designed out. Concept B's noise penalty stems from placing its pusher propeller in the wing wake, whereas A is quiet because its propeller operates in clean air ahead of the wing. Combining these features produces concept E, Pylon tractor ({numref}`fig-hybrid`), which retains B's pod, boom, V-tail, and nose camera while mounting the motor on an overhead pylon with a tractor propeller ahead of the wing.

:::{figure} figures/p43-hybrid.svg
:label: fig-hybrid
:alt: Two side views of a small aircraft with a pod, a thin boom, a V-tail, and three wheels, nose to the left. In concept B, Pod and boom, the propeller is behind the wing, above the boom. In concept E, Pylon tractor, the motor sits on a pylon above the wing and the propeller is ahead of the wing. In both, the camera is in the nose.
:width: 100%

Schematic comparing concepts B and E. Concept E retains B's pod, boom, and nose camera while moving the propeller into undisturbed air ahead of the wing.
:::

### Second run

For the second run, concept A becomes the datum and hybrid concept E enters as a new column ({numref}`tbl-pugh-2`).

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

Concept E has the fewest "−" ratings. Its two negatives are shared with B (the boom joint and higher part count than A), though a binary "−" mark cannot capture the fact that E's pylon adds even more structural complexity than B. The weighted decision matrix addresses that difference.

Concept C matches B in this run, and the first run already showed it lagging B on two criteria without outperforming it on any. Because both penalties stem directly from the twin booms and cannot be engineered away, the team eliminates C and retains A, B, and E.

Step 9 highlights two uncertainties: how much quieter E actually is compared with B, and how much the pylon weighs. The team schedules a bench noise test of a motor-propeller unit mounted ahead of and behind a wing section, along with a preliminary pylon mass estimate.

## The weighted decision matrix

Once Pugh screening narrows the candidates to a short list, a weighted decision matrix assigns each concept a numerical score.

:::{prf:definition} Weighted decision matrix
:label: def-weighted-matrix

A {term}`weighted decision matrix` assigns each evaluation criterion a normalized weight and scores every candidate on each criterion; a concept's overall weighted score is the sum of its weight-by-score products.
:::

Construct the matrix in four steps:

1. Assign each criterion an importance rating $I_i$ from 0 to 10 and record the justification. Normalize the ratings so the weights sum to 1:

   $$
   w_i = \frac{I_i}{\sum_j I_j}
   $$ (eq-weight)

2. Define the scoring scale before evaluating any concepts. Here we use a scale from 1 to 5, where 1 is poor, 3 is acceptable, and 5 is excellent.
3. Score each concept $k$ on each criterion $i$, denoted $s_{ik}$, and record the rationale.
4. Compute each concept's weighted score:

   $$
   J_k = \sum_i w_i\, s_{ik}
   $$ (eq-weighted-score)

Numerical scores express the same engineering judgment as Pugh ratings, but with magnitude; two concepts rated "S" against each other receive the same score.

{numref}`tbl-weighted` presents the weighted matrix for concepts A, B, and E.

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

As with the Pugh matrix, document the justification for every score:

- **Camera lens.** Concepts B and E mount the camera ahead of all wheels (5); A places it behind the main wheels (2).
- **Joints.** Concept A has one assembly joint (5); B and E have two (4).
- **Packed length.** Concept A packs at its full fuselage length (2); B and E pack shorter with removable booms (4).
- **Track.** Concepts B and E use tricycle gear (4); tail-dragger A tends to diverge in a ground swerve (2).
- **Noise.** The propellers on A and E run in undisturbed air (5); B's pusher runs in the wing wake (2).
- **Build and repair.** Concept A has the fewest parts (5); B adds a pod, boom, and motor mount (4); E adds a structural pylon with internal motor wiring (2).

For concept B, summing the importance-score products and dividing by the total importance gives:

$$
\begin{aligned}
J_B &= \frac{9 \times 5 + 6 \times 4 + 5 \times 4 + 8 \times 4 + 4 \times 2 + 7 \times 4}{39} \\
&= \frac{157}{39} \\
&= 4.03
\end{aligned}
$$

The corresponding numerators are 155 for concept E and 129 for concept A. Omitting the division by 39 preserves the exact ranking, since every unnormalized sum is simply 39 times the weighted score; dividing keeps the results on the original 1 to 5 scoring scale.

Two quick checks catch most spreadsheet errors:

- Confirm that the normalized weights sum to 1.
- Verify that a hypothetical concept receiving an identical score on every criterion produces that same value as its weighted total; any other output indicates a formula error in applying the weights.

## How firm the result is

Concept B leads with a weighted score of 4.03, followed by E at 3.97 and A at 3.31. Before declaring B the winner, examine the margin: B leads E by only 0.05, or 1.3% of E's score.

Every matrix score is a judgment rounded to an integer. A single-point change on the first criterion alone shifts a weighted score by its weight of 0.231, more than four times B's lead over E. The matrix clearly separates A from the other two, but it does not decisively separate B from E.

A second check varies a single importance rating and tracks the resulting ranking ({numref}`fig-sensitivity`). Concept E scores lowest on "simple to build and repair," which carries an importance of 7. Lowering that importance to 6 ties B and E at 4.03, and below 6 concept E takes the lead. Subjective importance weights are rarely known to within a single point.

:::{figure} figures/p43-sensitivity.svg
:label: fig-sensitivity
:alt: Line plot of the weighted score against the importance of the criterion simple to build and repair, from 0 to 10. The line of concept E, Pylon tractor, falls from 4.41 at an importance of 0 to 3.83 at 10, and the line of concept B, Pod and boom, stays close to 4.03; the two cross at an importance of 6, marked B and E tie at 4.03. The line of concept A, Tractor, rises from 2.94 to 3.43 and stays below the other two. A vertical dashed line marks the importance used in the matrix, 7, where the scores are 4.03 for B, 3.97 for E, and 3.31 for A.
:width: 80%

Sensitivity analysis for the survey aircraft example. Reducing the importance of "simple to build and repair" by one point eliminates B's lead: B and E tie at 6, and E leads below 6, while A remains third across the entire range.
:::

Accordingly, the team carries both B and E forward until the planned noise and mass measurements settle the trade-off. {numref}`tbl-forward` summarizes the advantages and drawbacks of both candidates. If a single baseline must be named immediately, the team selects B with documented rationale, retains E as the backup, and specifies what test outcome would trigger a switch.

:::{table} The two concepts of the invented survey aircraft that are carried forward.
:label: tbl-forward

| Concept | Advantages | Drawbacks |
| --- | --- | --- |
| B, Pod and boom | Nose-mounted camera ahead of all wheels; tricycle gear for straight ground tracking; fewer parts than E | Pusher propeller operates in the wing and pod wake, increasing noise |
| E, Pylon tractor | Nose-mounted camera ahead of all wheels; tricycle gear for straight ground tracking; propeller in clean freestream air for lower noise | Added pylon structure, weight, and drag; high thrust line above the center of gravity causes pitch trim to vary with throttle |

:::

Document drawbacks as specifically as advantages. A team may select a concept other than the top scorer provided it justifies the decision clearly. Archive all concepts and matrices so the scoring can be updated if later analysis revises any assumptions.

## Controlled convergence

Notice how the candidate pool changed across stages ({numref}`fig-convergence`): it shrank at the gate, expanded when the hybrid concept emerged, and shrank again through the second Pugh run and weighted matrix. This iterative narrowing and widening is what Pugh calls {term}`controlled convergence`.

:::{figure} figures/p43-convergence.svg
:label: fig-convergence
:alt: Five columns of lettered discs, one column for each stage of the example, with the number of concepts above each column. Generated: A, B, C, and D, 4 concepts; after the gate: A, B, and C, 3; after the first run: A, B, C, and the new concept E, 4; after the second run: A, B, and E, 3; carried forward: B and E, 2. Dashed lines from A and from B to E are labeled combined into a new concept.
:width: 90%

Controlled convergence in the survey aircraft example. The candidate pool narrows at the gate, expands when concept E combines features of A and B, and narrows again to two finalists.
:::

Each iteration should leave the design space stronger than before.

## Limits of the two methods

Decision matrices organize engineering judgment so the whole team can inspect and challenge it, but they never substitute for quantitative analysis.

- Evaluate how subsystems interact as a whole; a matrix inspects criteria one row at a time and can miss coupling effects.
- Follow up the surviving concepts with engineering analysis: update the weight buildup for each candidate and incorporate the aerodynamic and performance calculations developed in subsequent chapters.

:::{admonition} Your RFP
:class: rfp

Assignment A4 asks your team to compare candidate configurations using an evaluation matrix (a Pugh matrix or weighted decision matrix) and select a baseline. The RFP sets hard limits on maximum takeoff weight (6 kg), wingspan (150 cm), electrical propulsion power (1000 W), and materials and components budget ($400).

- Which RFP statements act as pass-fail constraints, and which represent attributes that vary by degree?
- Which hard limits can be verified on a sketch, and which require results from your constraint diagram and weight estimate?
- Which requirement does each selection criterion trace to, and does every criterion distinguish among your candidates?
- Which concept did you choose as your datum, and why?
- If the importance of your most uncertain criterion shifts by 2 points, does the concept ranking change?
- What targeted analysis or bench test would resolve your most uncertain matrix entries?
:::

:::{important} Summary
- Screen concepts against hard constraints at the gate before comparing survivors on criteria traced to requirements and customer needs.
- Run the Pugh matrix with more than one datum, keep +, S, and − tallies separate, and use the comparison to synthesize improved hybrid concepts.
- Verify the arithmetic of a weighted decision matrix and test ranking sensitivity to small changes in weights or scores.
:::

:::{exercise} For discussion
:label: ex-selecting-a-concept

1. A team enters "meets the wingspan limit" as a criterion in its weighted decision matrix with an importance of 10. What can go wrong?
2. In {numref}`tbl-pugh-2`, concepts B and E differ in only one row. What follow-up investigation does that row point to, and what key difference between B and E does the table fail to capture?
3. Suppose the survey aircraft customer states that low noise is just as important as protecting the camera lens. Recompute the three weighted scores in {numref}`tbl-weighted` with an importance of 9 for propeller noise. Does the ranking change?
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

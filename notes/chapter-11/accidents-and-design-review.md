---
title: "11.4 Accidents and the design review"
short_title: 11.4 Accidents and design review
---

Two questions are left after the comparison of [page 11.3](comparing-and-learning.md). If a flight ended in an accident, you need to know why, because a team that repairs the aircraft without knowing the cause can lose it in the same way again. With or without an accident, you also need to know which decisions of the design you would change today.

This page describes the investigation of an accident from the evidence to the corrective action. It then reviews the design of the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) with what the flight showed, and carries one change through every discipline. **The accident, its evidence, and the design change are invented.** The log of the accident was made by a simulation, like the flight of [page 11.2](from-log-to-value.md).

:::{note} Key takeaways
- Look after the people first. Then collect photographs, written accounts, and records before anybody moves the aircraft or explains the event.
- One event that is visible in two records puts the log, the video, and the account of the pilot on one time scale.
- Write what each possible cause would have left behind, then look for it. The root cause is a condition that the team could have changed.
- For each important decision, state what you expected, what happened, and what you would decide today.
- A design change is complete only when every discipline has answered it. For the example, larger wheels shorten the takeoff by 1.9 m, but only with shorter legs and a new station of the main wheels.
:::

## When a flight ends in an accident

Some test aircraft are lost, and this is expected in the course. What the team learns depends on the first hour. People want to know what happened, somebody has a theory within a minute, and evidence is picked up and thrown in a box.

The method below follows the investigation rules of NASA (2020) in a form that fits a student team. Always look after the people first: make sure that nobody is hurt, that the battery is safe, and that the motor cannot start. Then stop and collect the evidence.

In the United States, for a flight under Part 107, 14 CFR 107.9 requires the remote pilot to report some accidents to the FAA within 10 calendar days. These are accidents in which a person was seriously injured or lost consciousness, or with damage of more than 500 dollars to property other than the aircraft. Tell the teaching team about every accident on the same day.

### The evidence

1. **Photograph before you move anything:** the whole field from several sides, then the aircraft, then every loose part where it lies. Mark the positions on a sketch.
2. **Write down the accounts.** The pilot writes first, alone, before seeing the log or the video. Then each observer writes, also alone. What people remember changes after they have seen a recording or talked to each other.
3. **Secure the records:** the log, the video, the test card, the checklist, and the log of the transmitter if there is one. Work on copies.
4. **Inspect every linkage, servo, connector, joint, the battery, the receiver, and the propeller,** and write down what you find before you take anything apart. Move the surfaces by hand. Power the servos on the bench.
5. **Separate the damage of the impact from the damage before it.** Parts broken by the impact lie close together, and their break surfaces fit the direction of the impact. A part found far back along the flight path came off in the air. A pin that was pulled out by force is bent, and its hole is torn. A pin that slipped out is straight, and its hole is round.

### One time scale

The log, the video, and the pilot each have their own clock. One event that is visible in two of them ties them together. In the example, the motor run at the start is heard in the video at 14.2 s and seen in the current at log time 191.4 s. The offset is

$$
191.4 - 14.2 = 177.2\ \text{s}
$$

Check it with a second event. The impact is in the video at 171.0 s, which gives $171.0 + 177.2 = 348.2$ s. The log ends at 348.1 s. The two agree within a few frames of the video.

### The timeline

:::{prf:definition} Timeline
:label: def-timeline

A **{term}`timeline`** lists the events before, during, and after an accident in the order in which they happened. Every line has a time and the evidence that supports it. It contains no explanations.
:::

The accident of the example happened on a circuit at a height of 30 m ({numref}`tbl-ft-timeline` and {numref}`fig-ft-accident`).

:::{table} Timeline of the invented accident.
:label: tbl-ft-timeline

| Log time (s) | Log | Video | Account of the pilot |
| ---: | --- | --- | --- |
| 341.6 | level flight: 16.8 m/s, pitch 4.8°, load factor 1.00, height 30 m | normal | "Everything was normal." |
| 342.8 | pitch begins to fall, stick not moved; load factor drops to 0.53 | nose drops | "The nose went down by itself." |
| 342.9 | demanded and flown pitch differ by more than 3° | | |
| 343.4 | stick fully back; elevator command at its stop, 25° up | no change in the motion | "I pulled, and nothing happened." |
| 344.6 | throttle closed | motor sound stops | "I closed the throttle." |
| 348.1 | impact at 25.6 m/s, 14° nose down | impact at 171.0 s | |

:::

:::{figure} figures/p114-accident.svg
:label: fig-ft-accident
:alt: Five charts, one above the other, against log time from 341 to 348.5 seconds, with four numbered vertical dotted lines: 1 at 342.8 seconds, pitch begins to fall; 2 at 343.4, stick fully back; 3 at 344.6, throttle closed; 4 at 348.1, impact. Pitch: the demanded value, dashed, stays at 5 degrees and jumps to 25 at line 2, while the flown value, solid, falls from 5 through 0 to about minus 19 degrees and ends at minus 14. Up elevator command: rises from about 2 degrees just before line 1 to its stop at 25 degrees at line 2 and stays there. Load factor: 1 until line 1, then between 0.5 and 1.1; a dashed curve, the simulator with the elevator connected, rises to almost 2 after line 2. True airspeed: 17 meters per second, rising to about 26, always above a dash-dot line for the stall speed of 12.0. Height: 30 meters until line 2, then falling to 0 at line 4.
:width: 85%

Computed log of the invented accident. The command asks for full up elevator, and the aircraft does not answer. Line 1: pitch begins to fall. Line 2: stick fully back. Line 3: throttle closed. Line 4: impact.
:::

Line 1 is the time at which the pitch is 1.5° below its earlier value. The elevator command starts to rise a moment before it, because the stabilized mode of the flight controller tries to hold the pitch. From line 1 to the impact there are 5.3 s. The pilot had the stick fully back within 0.6 s.

### The possible causes

Before you test the cause you suspect, list the possible causes in five groups: aerodynamic, structural, mechanical, electrical, and operational. For each one, write what it would have left in the evidence **if it were true**, and then look for it.

:::{table} Possible causes of the invented accident, tested against the evidence.
:label: tbl-ft-causetable

| Possible cause | Group | Evidence expected if true | Found? | Evidence against |
| --- | --- | --- | --- | --- |
| Stall | aerodynamic | airspeed near 12.0 m/s, or a high load factor, before the nose drops | no | 16.8 m/s is 1.40 times the stall speed, at a load factor of 1.00 |
| Center of gravity out of its limits | aerodynamic | elevator command that drifts during the earlier laps; battery or camera out of place | no | elevator command steady; both found in their mounts |
| Wing or tail broke in the air | structural | a load peak before the event; parts along the flight path | no | all parts at the impact point; the tail is whole in the video |
| Elevator came loose from its servo | mechanical | command at its stop with no response; pushrod off the horn, without impact damage | **yes** | none |
| Elevator servo failed | electrical | servo dead or stripped on the bench | no | servo moves over its full travel on the bench |
| Servo supply failed | electrical | servo rail voltage drops | no | rail at 4.99 V or higher to the end |
| Battery or speed controller cut out | electrical | voltage or current falls to zero before the event | no | battery at 15.3 V or higher; current 6.8 A until the pilot closed the throttle |
| Radio link lost | electrical | link quality falls; failsafe flag | no | link quality 97% or higher; stick movements recorded to the end |
| Wrong command by the pilot | operational | stick forward before the nose drops | no | stick not moved until 343.4 s |

:::

The log shows that the command and the motion separated. It cannot show why, because the servo output is recorded and the angle of the surface is not. So the question is what the aircraft would have done with a working elevator. The team flew the same stick movement in the simulator. Half a second after the stick reached its stop, the simulator shows a load factor of 1.6 and the log shows 0.7, so the elevator did not move.

The inspection gives the reason. The clevis, the small fork that holds the pushrod on the control horn, was open and off the horn. Its pin was straight, and the hole in the horn was round, so the impact did not pull it off. The keeper, the ring that prevents the clevis from opening, was missing. It was found in the toolbox.

### The root cause

The pushrod came off the horn. This is the direct cause, but the investigation does not end with it. If the team stops here, the lesson is "attach the pushrod better," and the next team will forget it too. Keep asking what allowed it.

:::{prf:definition} Root cause and contributing factor
:label: def-root-cause

The **{term}`root cause`** is the earliest condition in the chain that the team could have changed and that, if changed, would have prevented the event.

A **{term}`contributing factor`** made the event more likely or its result worse, but removing it alone would not have prevented the event.
:::

- **Why did the pushrod come off?** The keeper was not on the clevis.
- **Why was the keeper missing?** The evening before, the pushrod was moved from the hole at 15 mm to the hole at 19 mm on the horn, to give the servo the torque margin of [page 7.2](../chapter-7/servos-and-linkages.md#the-servo-check). The clevis was closed, and the keeper was not put back.
- **Why did nobody notice?** The team had no rule for checking a control after a change. The preflight checklist covered the control directions only, and the directions were correct. A clevis without its keeper moves the surface normally on the ground.

**Root cause:** a flight control was changed, and neither a rule for changes nor the preflight checklist required an inspection of the connection afterward.

**Contributing factors:**

- At a height of 30 m the pilot had 5.3 s. From a greater height, the pilot could have tried to recover the pitch with the throttle.
- The work was done late in the evening by one person.

Confirm the result with the pilot and with the teaching team. If two causes fit the evidence equally well, rank them and state which missing evidence would decide between them.

**Compare with the design work.** Check whether the condition was analyzed. In the example, page 7.2 computed the torque margin of the servo, and page 8.4 the margins of the joints. Neither analysis included the clevis. The analysis assumed that the linkage stays connected, and the change that caused the loss was made to improve a margin.

### Corrective action and lessons

A corrective action has to change something, and "be more careful" changes nothing. The team must also be able to check that the action was done and that it works.

:::{table} The lesson of the invented accident, written so that another team can use it.
:label: tbl-ft-lesson

| Part | Text |
| --- | --- |
| What happened | The elevator pushrod came off its horn in level flight at 30 m. The aircraft pitched down and was destroyed. |
| Why | The keeper of the clevis was not put back after the pushrod was moved to another hole. No step of the procedure checked the connection. |
| What to change | After any work on a control, a second person pulls on each pushrod at both ends and signs the card. The clevis is replaced by one with a screw and a locknut. The first circuits are flown higher. |
| How to show that it works | Pull each connection with a spring scale to the pushrod load of page 7.2 times 1.5. Prepare the aircraft with one keeper missing, give it to a crew that does not know, and see whether the checklist finds it. |

:::

The same steps apply to a hard landing, to damage, and to an aircraft that did not take off. Only the timeline is shorter.

## The design review

The last question of the course is what you would do differently. A useful answer has a decision, a number, and a consequence.

### Three decisions

Take three decisions from the design log, where you wrote what you expected at the time.

:::{table} Three decisions of the example aircraft, looked at again after the flight.
:label: tbl-ft-decisions

| Decision | What was expected | What happened | Today |
| --- | --- | --- | --- |
| Wheels of 70 mm diameter (page 5.2) | small drag, and a rolling friction of 0.08 | 0.118 on the grass of the field; 33.7 m to take off in calm air ([page 11.3](comparing-and-learning.md)) | larger wheels, see below |
| Battery sized with a reserve for wind (page 6.2) | energy above the need of the survey | energy of three laps 15% above the as-built value, and still 54 ha in wind | the same battery |
| Tail structure drawn before anything was weighed (page 8.6) | 50 g for the horizontal tail and 160 g for the tailcone | 64 g and 189 g; center of gravity 8 mm farther aft | a test piece of each part, weighed, before the drawing is final |

:::

### What drove the design

In Assignment A1 you named three requirements as drivers of the design and listed the conflicts between them. Compare both with the facts you have now:

- Which constraint was active at the design point (page 2.3)?
- Which check had the smallest margin in the final design?
- Which requirement failed or came close in flight?

If the three answers name a requirement that is not on your A1 list, explain how it became important, and at which moment you could have seen it.

### One change through all disciplines

Your team chooses the change that would improve the aircraft most. {numref}`fig-ft-candidates` compares three possible changes for the example. All three start from the aircraft as built, with the friction and the drag measured in flight. That aircraft needs 33.7 m to take off in calm air on the field of the test and photographs 72 ha. The area is counted in whole survey lines of 6 ha, as on page 9.4, so a small gain or loss of energy does not always show in it.

:::{figure} figures/p114-candidates.svg
:label: fig-ft-candidates
:alt: Chart with the ground roll on the grass of the field on the horizontal axis, 28 to 36 meters, and the area photographed in calm air on the vertical axis, 60 to 84 hectares in steps of 6. A dash-dot vertical line marks 30 meters. A filled circle, as built, at 33.7 meters and 72 hectares. Arrows go from it to three open circles: 129 grams lighter, at 30.9 meters and 72 hectares; half the added drag, at 33.5 meters and 78 hectares; larger wheels, at 31.8 meters and 66 hectares.
:width: 80%

Computed for the example aircraft on the grass and in the air of the test day. Each grid line of the vertical axis is one survey line. Taking out the mass added in building shortens the takeoff most. Less drag adds one line, and larger wheels cost one.
:::

- **129 g lighter,** back to the designed mass: 30.9 m and 72 ha. The energy saved is not enough for one more line. The static margin returns to 0.169.
- **Half of the added drag** removed, by sealing the gaps: 33.5 m and 78 ha.
- **Wheels of 100 mm:** 31.8 m and 66 ha.

None of them alone reaches 30 m on this field. The example follows the wheels here, because they are a small part with consequences in almost every discipline. The team first tested the idea on the ground. A set of 100 mm wheels on the loaded aircraft needed a pull of 3.1 N in the same grass, so $\mu = 3.1 / 36.49 = 0.085$.

The three wheels add 36 g together and 2,160 mm² of frontal area. With the drag coefficient of 0.25 from page 5.2,

$$
\Delta C_{D_0} = \frac{0.25 \times 0.00216}{0.314} = 0.0017
$$

If only the wheels are entered in the input file, the takeoff improves, but the landing gear no longer passes its criteria. The aircraft stands 15 mm higher, so the tail-down angle grows from 15.7° to 17.0°. The tip-back angle has to be 2° larger, 19.0°. It is 18.7° with the camera and 16.4° without it. The overturn angle grows to 63.2°, above its limit of 63°. **The change is complete only after the answers of the other disciplines are in it.**

**The first answer** is to move the main wheels aft. Without the camera, the tip-back angle is large enough only from station 0.419 m. With the wheels there, the nose of the loaded aircraft lifts at 14.7 m/s, and the liftoff speed is 14.5 m/s. No station satisfies both criteria, so this answer does not work.

**The second answer** is to shorten the three legs by the 15 mm that the wheels add. The aircraft then stands at its old height. With the main wheels at 0.407 m, every criterion of page 8.3 passes in both loadings. {numref}`tbl-ft-effects` is the effects table for the complete change.

:::{table} Effects of the larger wheels on the example aircraft as built, with the friction and drag measured in flight. The fourth column includes the shorter legs and the new station of the main wheels.
:label: tbl-ft-effects

| Discipline | What changes | As built | With the change | Reply |
| --- | --- | ---: | ---: | --- |
| Weight and balance | mass (kg) | 3.720 | 3.753 | accepted, 4.0 kg allowed |
| Weight and balance | center of gravity (% of the chord) | 32.9 | 32.8 | accepted |
| Stability and control | static margin | 0.134 | 0.135 | accepted |
| Structures: placement | tip-back angle with the camera (deg) | 19.7 | 20.8 | needs the main wheels at 0.407 m |
| Structures: placement | tip-back angle without the camera (deg) | 17.2 | 18.3 | the same |
| Structures: placement | smallest tip-back angle allowed (deg) | 17.7 | 17.8 | needs legs 15 mm shorter |
| Structures: placement | overturn angle (deg) | 61.7 | 62.0 | accepted, 63 allowed |
| Structures: strength | margin of the main legs | 0.13 | 0.11 | accepted, a shorter leg is stiffer |
| Propulsion | propeller clearance (mm) | 85 | 85 | accepted |
| Aerodynamics | power on a survey line (W) | 98.2 | 100.9 | accepted |
| Performance | ground roll on the field (m) | 33.7 | 31.8 | not enough alone |
| Performance | area photographed in calm air (ha) | 72 | 66 | accepted, 40 ha needed |
| Performance | area photographed in an 8 m/s wind (ha) | 54 | 48 | accepted, 40 ha needed |
| Avionics | steering servo and cable of the nose leg | | shorter leg | check the travel of the steering |

:::

The change shortens the ground roll by 1.9 m and costs 2.7 W and one survey line, 6 ha. It does not close the takeoff requirement by itself. Together with the designed mass, the ground roll on this field would be 29 m and the area 72 ha, and that is the next comparison to run. In the course code, copy the structure of the aircraft as built, enter the change in the copy with everything that follows from it, and call `compareDesigns` with the two.

### A problem between two disciplines

Problems inside one discipline are found by the person who works on it. The problems that are found late lie between the work of two people, and the example has one. The structures team built the two tails and the tailcone $14 + 10 + 29 = 53$ g heavier than planned and reported a stronger tail. The center of gravity moved 8 mm aft. The gear had been placed for the designed center of gravity. Without the camera the tip-back angle was 18.7°, which is 1.1° more than the smallest angle allowed. On the aircraft as built it is 17.2°, which is 0.5° less than the 17.7° allowed. Nobody recalculated it. It was found after the flight, when the gear criteria were run again for the larger wheels. The new station of the main wheels corrects it.

Three habits help a team find such a problem earlier:

- Weigh each part on the day it is finished, and enter it in the input file that day.
- Give every shared quantity one owner and a limit. Here it is the station of the center of gravity, and the limit is the most aft position that every criterion accepts.
- When a shared quantity moves, rerun all checks that use it, not only your own.

### The relations

Name the relation whose prediction came closest to the flight and the one that was farthest from it, and give the reason for the second.

**Closest** is the time to 100 m, which follows from the rate of climb $(T - D)V/W$. For the aircraft as built the code gives 16.4 s, and the measured value is 16.4 s. Page 11.3 showed that part of this agreement is chance, because two differences cancel. The liftoff speed, which follows $\sqrt{W/\rho}$, agrees without a cancellation, with 14.4 m/s from the code and 14.6 m/s measured.

**Farthest** is the ground roll, with 30.3 m computed and 18.3 m measured. The relation is correct, but it was used for calm air and a nominal battery, and the aircraft took off in a headwind with a full pack. With the wind, the battery, the liftoff speed, and the friction of the test, the same equation gives 17.9 m. One input was wrong: the rolling friction of 0.08 came from a table, and the grass of the field had 0.118. A pull with a spring scale before the first flight would have shown it.

:::{admonition} Your RFP
:class: rfp

Assignment A11 asks for the investigation if you had an accident, and for a design review from every team.

- If a flight ended in an accident: did the pilot write down what happened before seeing the log? Which event ties the video to the log? Which possible causes can you exclude, and with what?
- Which three decisions of your design log mattered most in flight, and which numbers show it?
- Which requirements did you name as drivers in Assignment A1, and which ones shaped the aircraft?
- Which change would improve your aircraft most, and what did each discipline ask for in return?
- Which problem between two disciplines did you find late, and who could have seen it first?
- Which relation came closest to your flight, which one was farthest from it, and why?
:::

:::{important} Summary
- In an investigation, collect the evidence before the explanations, put everything on one time scale, and test every possible cause against what it would have left behind.
- The direct cause of the example was a pushrod that came off its horn. The root cause was a procedure without an inspection after a change to a control.
- A corrective action changes something, and you can show that it was done and that it works.
- A design review names decisions with numbers: what was expected, what happened, and what you would do today.
- A design change goes into the input file together with everything it changes in the other disciplines. The effects table shows what each discipline gains and loses.
:::

:::{exercise} For discussion
:label: ex-accidents-and-design-review

1. Write the timeline of an event you remember well, for example a failed laboratory session. Which of your lines are evidence, and which are explanations?
2. For the invented accident, suppose that the wreck had burned and the linkage could not be inspected. Which causes of {numref}`tbl-ft-causetable` could you still exclude, and what would you write as your conclusion?
3. A team writes "check the battery more carefully" as its corrective action. What would you ask them to write instead, and how could they show that it works?
4. Which member of your team would have to answer first if the battery of your aircraft became 100 g heavier? Who would have to answer last?
5. In {numref}`tbl-ft-effects`, which replies would change if the limit of the overturn angle were 60° instead of 63°? What would you try next?
:::

## Quiz

:::{iframe} ../quickcheck/quiz-chapter-11.html
:label: quiz-chapter-11
:width: 100%
:enumerated: false

Quiz on Chapter 11: eight questions, one at a time, with the explanation after each answer. It is not graded and nothing is recorded.
:::

## References

- ArduPilot. *Plane documentation*: "Diagnosing Some Common Problems Using Logs." https://ardupilot.org/plane/
- NASA (2020). *NASA Procedural Requirements for Mishap and Close Call Reporting, Investigating, and Recordkeeping*, NPR 8621.1D. National Aeronautics and Space Administration. Chapter 4 and Appendix A.
- 14 CFR 107.9, "Safety event reporting." Code of Federal Regulations.

---
title: "6.1 Propellers"
short_title: 6.1 Propellers
---

Chapters 2 and 3 needed a {term}`propeller efficiency` for every flight condition, and we assumed each one. Chapter 5 replaced the assumed drag polar with one computed from the geometry. This chapter does the same for the propulsion system of the invented survey aircraft: we choose a propeller, a motor, a battery, and a {term}`speed controller`, and we compute the thrust and the efficiencies they give. This page covers the propeller.

:::{note} What to take from this page
- A blade section is a small wing. Its angle of attack is its pitch angle minus the angle of the air, and the angle of the air grows with the flight speed.
- Four numbers describe a propeller at any size and speed: the advance ratio, the thrust coefficient, the power coefficient, and the efficiency.
- The coefficients come from published wind tunnel data. A chart reading gives the thrust and the shaft power at one flight speed and one rotation speed.
- At a fixed rotation speed the thrust falls as the aircraft flies faster, and it reaches zero at a speed set by the pitch.
:::

## The order of work

The propulsion system is sized in five steps ({numref}`fig-order-of-work`). The first three turn the design point of Chapter 2 into numbers to look for on a specification sheet: a shaft power, a battery power with its current, and a thrust for the takeoff. The fourth chooses candidate parts and checks each one against its limits. The fifth finds the rotation speed at which the motor and the propeller run together, and with it the thrust, the current, and the efficiencies in every flight condition.

The fifth step gives back two sets of efficiencies, and each one goes to a different earlier chapter. The constraint diagram of [Chapter 2](../chapter-2/constraint-diagram.md) needs the propeller efficiency at full throttle at the speed of each constraint, because each constraint sets the power that the system must be able to give. The energy of [Chapter 3](../chapter-3/mission-energy.md) needs the efficiency at the thrust required in each segment, because the battery is drained at the throttle setting that the segment is flown at.

:::{figure} figures/p61-order-of-work.svg
:label: fig-order-of-work
:alt: Flow chart of five numbered boxes in a column, joined by arrows from top to bottom. Box 1, shaft power from the design point. Box 2, battery power and current. Box 3, thrust for the takeoff. Box 4, candidate parts and their checks. Box 5, operating point and requirements. A brace marks boxes 1 to 4 as page 6.2 and box 5 as page 6.3. An arrow returns from box 5 to box 1 with the words repeat with the new weight and both sets of computed efficiencies.
:width: 70%

Schematic. The last step gives back a weight and two sets of efficiencies, and the first step starts again with them.
:::

Steps 1 to 4 are on [page 6.2](motor-and-battery.md) and step 5 is on [page 6.3](matching.md). Both use the way a propeller turns shaft power into thrust, so we start there.

## A propeller is a rotating wing

Cut a blade at some radius $r$ and look at the cut from the tip. You see an airfoil. It moves in two directions at once: forward with the aircraft at the flight speed $V$, and around the shaft at the speed $\omega r$, where $\omega$ is the rotation speed in rad/s. The air meets the section along the sum of these two velocities ({numref}`fig-blade-section`). In the figure the aircraft flies to the left and the section moves up the page.

Three angles describe the section:

- The {term}`pitch angle` $\beta$ is the angle between the chord line and the plane of rotation. It is built into the blade.
- The {term}`angle of the air` $\phi$ is the angle between the air relative to the section and the plane of rotation, with $\tan\phi = V/(\omega r)$.
- The angle of attack is the difference, $\alpha = \beta - \phi$.

We take a section at 50% of the radius of an 11 × 8.5 propeller, 0.2794 m in diameter, at 7,500 revolutions per minute (rpm). Its speed around the shaft is

$$
\omega r = \frac{2\pi \times 7{,}500}{60} \times 0.5 \times \frac{0.2794}{2} = 55 \text{ m/s}
$$

and its pitch angle, measured on the blade, is 26.2°. At a flight speed of 10 m/s the angle of the air is 10.3°, and the angle of attack is $26.2 - 10.3 = {15.9}^\circ$. At 24 m/s the angle of the air is 23.6°, and the angle of attack is $26.2 - 23.6 = {2.6}^\circ$.

:::{figure} figures/p61-blade-section.svg
:label: fig-blade-section
:alt: Two drawings of the same blade section, one above the other, seen from the blade tip with the plane of rotation vertical and the aircraft flying to the left. In each, the chord line makes a pitch angle of 26.2 degrees with the plane of rotation, and above the leading edge a triangle joins a vertical rotation velocity, a horizontal flight velocity, and an open arrow for the air relative to the section. At a flight speed of 10 m/s the angle of the air is 10.3 degrees and the angle of attack is 15.9 degrees. At 24 m/s the flight velocity is longer, the angle of the air is 23.6 degrees, and the angle of attack is 2.6 degrees.
:width: 55%

Computed for a section at half the radius of an 11 × 8.5 propeller at 7,500 rpm, with the pitch angle measured on the blade (Brandt et al., n.d.). The outline is a NACA 4410 airfoil, used for the drawing only. The blade does not change, so a higher flight speed leaves a smaller angle of attack.
:::

So the same blade at the same rotation speed works at a high angle of attack when the aircraft is slow and at a low one when it is fast. A section is a wing, and its lift falls with its angle of attack.

The lift of the section is at a right angle to the air that meets it, and its drag is along that air ({numref}`fig-blade-forces`). Neither one points along the shaft. The thrust is the part of the two forces along the shaft. The part in the plane of rotation resists the turning of the blade, and that force times the radius $r$ is the torque that the motor must supply. A smaller lift gives a smaller thrust, and this is why the thrust of a propeller falls as the aircraft speeds up.

:::{figure} figures/p61-blade-forces.svg
:label: fig-blade-forces
:alt: Drawing of one blade section seen from the blade tip, with the plane of rotation vertical and an open arrow for the air relative to the section coming from the upper left. The lift arrow leaves the section at a right angle to the air, to the left and a little down, and a shorter drag arrow points along the air. A dotted box splits their sum into two arrows. The thrust points to the left along the shaft, and the force in the plane of rotation points down and, times the radius, is the torque.
:width: 65%

Schematic. The thrust is the part of the lift and the drag along the shaft, and the part in the plane of rotation sets the torque.
:::

An angle of attack of 15.9° is near the stall of a thin section. The real angle is smaller. The propeller speeds up the air that goes through it, and this added speed, called the induced velocity, raises the angle of the air. The effect is largest at a low flight speed, where the inner sections of the blade would otherwise be stalled. We leave it out of the two drawings, because the measured data that we use below already contain it.

## Pitch and twist

The speed $\omega r$ grows from the hub to the tip, so the angle of the air is large near the hub and small near the tip. A blade with the same pitch angle everywhere would have its inner part at a negative angle of attack or its tip stalled. The blade is twisted to follow the air.

The {term}`pitch <Pitch (propeller)>` $p$ measures the twist. It is the distance the propeller would move forward in one turn if it cut through the air like a screw through wood. A section at radius $r$ travels $2\pi r$ around the shaft in one turn, so its pitch angle is given by

$$
\tan\beta = \frac{p}{2\pi r}
\qquad\text{or}\qquad
\frac{p}{D} = \pi\,\frac{r}{R_\text{tip}}\,\tan\beta
$$

where $R_\text{tip} = D/2$ is the tip radius and $D$ the diameter. A propeller is named by two numbers, its diameter and its pitch, both in inches. The propeller of our example is an 11 × 8.5. Its maker adds the letter E to the name for its electric series, and we leave the letter out. Its diameter is $11 \times 0.0254 = 0.2794$ m, and its pitch divided by its diameter is $8.5 / 11 = 0.773$.

{numref}`fig-blade-twist` compares this with the blade as it was measured. At 75% of the radius the measured pitch angle is 18.35°, which gives $\pi \times 0.75 \times \tan {18.35}^\circ = 0.782$. The pitch in the name describes the outer part of the blade well. Near the hub the blade is thick for strength and does not follow the rule.

:::{figure} figures/p61-blade-twist.svg
:label: fig-blade-twist
:alt: Plot of pitch angle in degrees, from 0 to 60, against position along the blade from hub to tip. Measured points, 18 in all, fall from 52 degrees at 20% of the radius to 13 degrees at the tip, and a solid curve for a constant pitch of 8.5 inches passes through them outboard of 30% of the radius. Callouts mark the section at half the radius, 26.2 degrees, and 18.35 degrees at 75% of the radius. The one point inboard of 20%, the thick section at the hub, lies below the curve.
:width: 85%

Blade geometry of the APC 11 × 8.5 thin electric propeller, from the UIUC Propeller Database (Brandt et al., n.d.), with the angle that a constant pitch of 8.5 inches gives. Outboard of 30% of the radius the two agree within 1°.
:::

## Four numbers for any propeller

The thrust $T$ and the shaft power $P$ of a propeller depend on its diameter, its rotation speed, the flight speed, and the air density $\rho$. Four ratios without units remove the size and the speed, so that one chart describes a whole family of propellers of the same shape (McCormick, 1995; Gudmundsson, 2014). In all of them $n$ is the rotation speed in revolutions per second (rev/s), the rpm divided by 60. The symbols $n$, $\phi$, $\beta$, $p$, $\omega$, $Q$, and $R$ have their propeller and motor meanings in this chapter, which are not those of the earlier chapters. On pages 6.2 and 6.3, $R$ is an electrical resistance.

:::{prf:definition} Advance ratio
:label: def-advance-ratio

The {term}`advance ratio` is the distance the aircraft moves forward in one turn of the propeller, divided by the propeller diameter:

$$
J = \frac{V}{n\,D}
$$
:::

The advance ratio sets the angle of the air at every section. At the tip, for example, $\tan\phi = V/(\pi n D) = J/\pi$. Two propellers of the same shape at the same $J$ have the same angles of attack along the blade, whatever their size.

:::{prf:definition} Thrust and power coefficients
:label: def-prop-coefficients

The {term}`thrust coefficient` and the {term}`power coefficient` are the thrust and the {term}`shaft power` divided by the air density and by powers of the rotation speed and the diameter:

$$
C_T = \frac{T}{\rho\,n^2 D^4}
\qquad\qquad
C_P = \frac{P}{\rho\,n^3 D^5}
$$
:::

The exponents have a physical reading. The blade moves at a speed in proportion to $nD$, so the pressure on it goes with $\rho\,(nD)^2$. The area it acts on goes with $D^2$. Force is pressure times area, which gives $\rho\,n^2 D^4$. Power is force times speed, one more factor $nD$, which gives $\rho\,n^3 D^5$.

The torque that the propeller needs from the shaft, $Q_p$, follows from the power, because $P = Q_p\,\omega$ and $\omega = 2\pi n$:

$$
Q_p = \frac{C_P\,\rho\,n^2 D^5}{2\pi}
$$

The fourth number is the propeller efficiency, the thrust power over the shaft power. Written with the three ratios it is

$$
\eta_p = \frac{T\,V}{P} = \frac{J\,C_T}{C_P}
$$

## Reading a propeller chart

The coefficients are measured. A propeller is run in a wind tunnel at a fixed rotation speed, the tunnel speed is raised in steps, and the thrust and the torque are recorded at each step. The UIUC Propeller Database holds such runs for many small propellers (Brandt et al., n.d.; Brandt & Selig, 2011). {numref}`fig-coefficients` shows 40 of the 41 published points of two runs of the 11 × 8.5 near 6,000 rpm, with the point measured at rest in a separate run at 6,122 rpm.

:::{figure} figures/p61-coefficients.svg
:label: fig-coefficients
:alt: Plot of the thrust coefficient and the power coefficient, from 0 to 0.12, against advance ratio from 0 to 1. The thrust coefficient, circles on a solid curve, starts at 0.1083 at rest, falls slowly at first and then steadily, and its curve, drawn dotted beyond the last point at 0.87, reaches zero at an advance ratio of 0.89. The power coefficient, squares on a dashed curve, starts at 0.0564, stays close to that value up to an advance ratio of 0.5, and then falls to 0.014 at the last point. A larger filled circle marks each value at rest, from the static run at 6,122 rpm.
:width: 90%

Wind tunnel data for the APC 11 × 8.5 thin electric propeller, from the UIUC Propeller Database (Brandt et al., n.d.): 40 of the 41 published points near 6,000 rpm, with a smooth curve fitted through each set. The power coefficient stays almost level over the first half of the range while the thrust coefficient falls.
:::

The curves in the figure are smooth fits through the points, so that a value can be read at any advance ratio. Three rules apply to such a fit:

- Plot it over the points.
- Do not use it beyond the last measured point, here $J$ = 0.87.
- Use the run that is closest to your own rotation speed, because the coefficients change a little with the Reynolds number of the blade.

The third rule cannot be met in full here. The runs near 6,000 rpm are the highest that the database has for this propeller, and the example of this chapter turns it between 5,400 and 9,400 rpm. Above 6,000 rpm our numbers extend the data in rotation speed. The lower runs show the size and the direction of the effect. At rest the thrust coefficient is 0.0960 at 1,973 rpm and 0.1083 at 6,122 rpm, 13% more. The highest efficiency measured is 0.69 in the run near 4,000 rpm, 0.71 near 5,000 rpm, and 0.74 near 6,000 rpm. By this trend, a propeller that turns faster than its data gives a little more thrust for the same shaft power than the chart gives, and one that turns slower gives less. At the best point of the run near 5,000 rpm the propeller needs about 4% more shaft power for the same thrust power than at the best point near 6,000 rpm, and the survey lines and the turns of the example are flown near 5,400 rpm. A static thrust test of your own propeller at your own rotation speed is the check.

**Reading one point.** We want the thrust and the shaft power of this propeller at 6,000 rpm and a flight speed of 15 m/s, at sea level ($\rho = 1.225\ \text{kg/m}^3$).

1. The rotation speed is $n = 6{,}000 / 60 = 100$ rev/s.
2. The advance ratio is

   $$
   J = \frac{15}{100 \times 0.2794} = 0.537
   $$

3. At this advance ratio the curves give $C_T = 0.0730$ and $C_P = 0.0543$.
4. With $D^4 = 0.2794^4 = 0.006094 \text{ m}^4$ and $D^5 = 0.2794^5 = 0.001703 \text{ m}^5$, the thrust and the shaft power are

   $$
   T = 0.0730 \times 1.225 \times 100^2 \times 0.006094 = 5.45 \text{ N}
   $$

   $$
   P = 0.0543 \times 1.225 \times 100^3 \times 0.001703 = 113.3 \text{ W}
   $$

5. The efficiency is

   $$
   \eta_p = \frac{0.537 \times 0.0730}{0.0543} = 0.72
   $$

As a check, the thrust power is 5.45 N times 15 m/s, or 81.8 W, which is 72% of the 113.3 W at the shaft.

## Efficiency and pitch

The efficiency is zero at both ends of the chart. At rest the propeller makes thrust, but the aircraft does not move, so no useful power comes out. At the other end the thrust itself is zero. The peak lies between the two, closer to the high end.

{numref}`fig-efficiency` adds a second propeller of the same diameter and less pitch, an 11 × 5.5, with a pitch of 0.50 of its diameter.

:::{figure} figures/p61-efficiency.svg
:label: fig-efficiency
:alt: Plot of propeller efficiency, from 0 to 1, against advance ratio from 0 to 1, for two propellers of 11 inch diameter. The propeller with a pitch of 8.5 inches, circles on a solid curve, rises to a peak of 0.74 at an advance ratio of 0.62 and falls to zero at 0.89. The propeller with a pitch of 5.5 inches, squares on a curve of long dashes, is the higher of the two below an advance ratio of 0.4, peaks at 0.63 at an advance ratio of 0.44, and falls to zero at 0.63. A callout marks where the two curves cross.
:width: 85%

Efficiency of the APC 11 × 8.5 and 11 × 5.5 thin electric propellers near 6,000 rpm, from the coefficients of the UIUC Propeller Database (Brandt et al., n.d.). More pitch moves the peak and the end of the curve to a higher advance ratio.
:::

The two curves cross. Below an advance ratio of about 0.4 the low-pitch propeller is more efficient, and a ground roll at full throttle is flown there: the aircraft of our example lifts off at $J$ = 0.33 ([page 6.3](matching.md)). Its climb, at a lower throttle setting and a lower rotation speed, is already above the crossing, at $J$ = 0.49. Above the crossing the high-pitch propeller is better: it peaks at 0.74 at $J$ = 0.62, against a peak of 0.63 at $J$ = 0.44. The low-pitch propeller has no thrust left at $J$ = 0.63, where the high-pitch propeller is at its best.

With a fixed pitch you choose one of the two.

## Thrust falls with flight speed

The chart also gives the thrust of the propeller over a range of flight speeds. {numref}`fig-thrust-speed` shows it for the 11 × 8.5 at three rotation speeds. The thrust at rest is the {term}`static thrust`.

:::{figure} figures/p61-thrust-speed.svg
:label: fig-thrust-speed
:alt: Plot of thrust in newtons, from 0 to 20, against flight speed from 0 to 40 m/s, for three rotation speeds, each curve labeled with its rotation speed and with a filled circle at the thrust at rest. At 5,000 rpm the thrust is 5.6 N at rest and reaches zero at 21 m/s. At 7,000 rpm it is 11.0 N at rest and reaches zero at 29 m/s. At 9,000 rpm it is 18.2 N at rest, 11.2 N at 24 m/s, and reaches zero at 37 m/s, where the last short part of each curve is drawn dotted as extrapolated.
:width: 85%

Computed from the coefficients of the APC 11 × 8.5 thin electric propeller (Brandt et al., n.d.), at sea level. Each curve is nearly level at low speed and then falls to zero, so the thrust in flight is well below the static thrust.
:::

**The static thrust grows with the square of the rotation speed.** From 5,000 to 9,000 rpm the rotation speed rises by a factor of 1.8 and the static thrust by $1.8^2 = 3.24$, from 5.6 N to 18.2 N. The shaft power grows with the cube. The square holds for a constant thrust coefficient, and all three curves use the coefficients measured near 6,000 rpm. With the coefficient measured at 5,027 rpm, 0.1031, the static thrust at 5,000 rpm is 5.3 N.

**The thrust in flight is well below the static thrust.** At 9,000 rpm the thrust at 24 m/s is 11.2 N, 38% less than at rest. The fitted curve reaches zero at $J$ = 0.89, just past the last point at $J$ = 0.87:

$$
V = 0.89 \times \frac{9{,}000}{60} \times 0.2794 = 37 \text{ m/s}
$$

No aircraft with this propeller at 9,000 rpm flies faster than that in level flight, whatever its drag.

These curves are for a fixed rotation speed. A motor slows down when the propeller needs more torque. [Page 6.2](motor-and-battery.md) describes the motor, and [page 6.3](matching.md) puts the two together.

## Choosing the diameter and the pitch

The diameter and the pitch are chosen for different reasons.

- **Diameter.** A larger propeller moves more air and speeds it up less, which wastes less energy for the same thrust. Take the largest diameter that fits. Three things limit it: the clearance to the ground and to the airframe, the rotation speed limit of the propeller, and the current that the motor can carry. The last two are on [page 6.2](motor-and-battery.md).
- **Pitch.** The pitch sets the advance ratio of the best efficiency and the flight speed at which the thrust runs out. A fast cruise needs more pitch, and a short takeoff needs less. Find the advance ratio of the segment that uses most of your energy and choose the pitch that puts the peak near it. Then check that the same propeller still gives enough thrust for the takeoff.

Compare candidates with data. Two propellers with the same name from two makers have different blade shapes, and their coefficients differ.

:::{admonition} Your RFP
:class: rfp

Assignment A6 uses the methods of this page.

- Which segment of your mission uses most of your energy, and at what advance ratio is it flown?
- Which flight condition needs the most thrust? Is it the takeoff within the distance of the RFP, the climb, or a turn on the course?
- What limits the diameter of your propeller? What clearance does the landing surface of the RFP need?
- For which of your candidate propellers is there measured data, and at what rotation speed was it measured?
:::

:::{important} Summary
- The angle of attack of a blade section is its pitch angle minus the angle of the air, so the thrust at a fixed rotation speed falls as the flight speed rises.
- The advance ratio, the thrust coefficient, and the power coefficient give the thrust, the shaft power, the torque, and the efficiency at any flight speed and rotation speed.
- Use measured coefficients, stay inside the measured range, and choose the pitch for the segment that uses most of the energy.
:::

:::{exercise} For discussion
:label: ex-propellers

1. The propeller of the example turns at 6,000 rpm. At what flight speed is its efficiency highest?
2. A propeller turns twice as fast at rest. By what factor does its thrust change? By what factor does its shaft power change? What does that do to the thrust per watt?
3. A blade is built with no twist. Describe the angle of attack near the hub and near the tip in cruise.
4. Your cruise falls at an advance ratio of 0.95 and the data of your propeller end at 0.87. What does that tell you about the propeller, before any calculation?
:::

## References

- Brandt, J. B., Deters, R. W., Ananda, G. K., Dantsker, O. D., & Selig, M. S. (n.d.). *UIUC Propeller Database, Volumes 1 to 4*. University of Illinois at Urbana-Champaign. https://m-selig.ae.illinois.edu/props/propDB.html
- Brandt, J. B., & Selig, M. S. (2011). *Propeller performance data at low Reynolds numbers* (AIAA Paper 2011-1255). 49th AIAA Aerospace Sciences Meeting.
- Gudmundsson, S. (2014). *General Aviation Aircraft Design: Applied Methods and Procedures*. Butterworth-Heinemann. Chapter 14.
- McCormick, B. W. (1995). *Aerodynamics, Aeronautics, and Flight Mechanics* (2nd ed.). Wiley. Chapter 6.

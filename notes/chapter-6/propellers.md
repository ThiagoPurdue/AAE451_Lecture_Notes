---
title: "6.1 Propellers"
short_title: 6.1 Propellers
---

Chapters 2 and 3 required an assumed {term}`propeller efficiency` for every flight condition. Chapter 5 replaced our initial drag polar estimate with one built from aircraft geometry. Here we do the same for the [example survey aircraft](../chapter-1/needs-and-conops.md#example-aircraft)'s propulsion system: selecting a propeller, motor, battery, and {term}`speed controller`, then computing the thrust and efficiencies they actually deliver. This page develops the propeller model.

:::{note} Key takeaways
- A propeller blade section behaves like a small rotating wing. Its angle of attack equals its pitch angle minus the angle of the air, which increases with flight speed.
- Four dimensionless quantities characterize a propeller across sizes and speeds: advance ratio, thrust coefficient, power coefficient, and efficiency.
- Thrust and power coefficients come from published wind-tunnel measurements, allowing us to compute thrust and shaft power at any flight speed and rotation speed.
- At constant rotation speed, thrust decreases as airspeed increases, eventually dropping to zero at a speed governed by blade pitch.
:::

## The order of work

Sizing the propulsion system follows a five-step sequence ({numref}`fig-order-of-work`). The first three steps convert the Chapter 2 design point into target specifications: required shaft power, battery power and current, and takeoff thrust. The fourth step selects candidate components and verifies their operating limits. The fifth determines the matched rotation speed of the motor and propeller, yielding thrust, current, and efficiencies across all flight conditions.

Step 5 returns two distinct sets of efficiencies, each feeding a different earlier chapter. The constraint diagram in [Chapter 2](../chapter-2/constraint-diagram.md) requires full-throttle propeller efficiency at each constraint speed, because each constraint dictates the peak power the propulsion system must deliver. By contrast, the mission energy calculation in [Chapter 3](../chapter-3/mission-energy.md) requires efficiencies at the thrust required for each segment, since the battery drains at the partial-throttle setting actually flown.

:::{figure} figures/p61-order-of-work.svg
:label: fig-order-of-work
:alt: Flow chart of five numbered boxes in a column, joined by arrows from top to bottom. Box 1, shaft power from the design point. Box 2, battery power and current. Box 3, thrust for the takeoff. Box 4, candidate parts and their checks. Box 5, operating point and requirements. A brace marks boxes 1 to 4 as page 6.2 and box 5 as page 6.3. An arrow returns from box 5 to box 1 with the words repeat with the new weight and both sets of computed efficiencies.
:width: 70%

Schematic. Step 5 returns updated component masses and two sets of computed efficiencies, which feed back into Step 1 for the next design iteration.
:::

Steps 1 to 4 are covered on [page 6.2](motor-and-battery.md) and Step 5 on [page 6.3](matching.md). Both depend on how a propeller converts shaft power into thrust, so we begin with blade aerodynamics.

## A propeller is a rotating wing

Consider a cross-section of a propeller blade at radius $r$, viewed from the tip. The cross-section is an airfoil moving simultaneously in two directions: forward with the aircraft at flight speed $V$, and tangentially around the shaft at speed $\omega r$, where $\omega$ is the angular velocity in rad/s. The relative wind meets the airfoil along the vector sum of these velocities ({numref}`fig-blade-section`). In the figure, the aircraft flies to the left while the blade section moves upward.

Three angles define the local aerodynamics:

- The {term}`pitch angle` $\beta$ is the geometric angle between the chord line and the plane of rotation, built directly into the blade.
- The {term}`angle of the air` $\phi$ is the angle between the relative wind and the plane of rotation, given by $\tan\phi = V/(\omega r)$.
- The local angle of attack is their difference, $\alpha = \beta - \phi$.

As an illustration, consider a blade section at 50% radius on an 11 × 8.5 propeller (0.2794 m diameter) turning at 7,500 revolutions per minute (rpm). Its tangential speed is

$$
\omega r = \frac{2\pi \times 7{,}500}{60} \times 0.5 \times \frac{0.2794}{2} = 55 \text{ m/s}
$$

and its measured geometric pitch angle is 26.2°. At a flight speed of 10 m/s, the angle of the air is 10.3°, giving an angle of attack of $26.2 - 10.3 = {15.9}^\circ$. At 24 m/s, the angle of the air increases to 23.6°, reducing the angle of attack to $26.2 - 23.6 = {2.6}^\circ$.

:::{figure} figures/p61-blade-section.svg
:label: fig-blade-section
:alt: Two drawings of the same blade section, one above the other, seen from the blade tip with the plane of rotation vertical and the aircraft flying to the left. In each, the chord line makes a pitch angle of 26.2 degrees with the plane of rotation, and above the leading edge a triangle joins a vertical rotation velocity, a horizontal flight velocity, and an open arrow for the air relative to the section. At a flight speed of 10 m/s the angle of the air is 10.3 degrees and the angle of attack is 15.9 degrees. At 24 m/s the flight velocity is longer, the angle of the air is 23.6 degrees, and the angle of attack is 2.6 degrees.
:width: 55%

Computed for a section at half the radius of an 11 × 8.5 propeller at 7,500 rpm, using the measured blade pitch angle (Brandt et al., n.d.). The NACA 4410 airfoil profile is illustrative only. Because the blade geometry is fixed, higher flight speed produces a lower angle of attack.
:::

At constant rotation speed, then, the blade operates at a high angle of attack during slow flight and a low angle of attack during fast flight. Because each section acts as a wing, its lift decreases as angle of attack drops.

Section lift acts perpendicular to the relative wind, while section drag acts parallel to it ({numref}`fig-blade-forces`). Neither force aligns directly with the shaft axis. Resolving both forces into axial and tangential components gives the section's contribution to propulsion: the component along the shaft is thrust, while the component in the plane of rotation opposes rotation and, multiplied by radius $r$, produces the torque the motor must overcome. Lower lift yields lower thrust, explaining why propeller thrust falls as airspeed increases.

:::{figure} figures/p61-blade-forces.svg
:label: fig-blade-forces
:alt: Drawing of one blade section seen from the blade tip, with the plane of rotation vertical and an open arrow for the air relative to the section coming from the upper left. The lift arrow leaves the section at a right angle to the air, to the left and a little down, and a shorter drag arrow points along the air. A dotted box splits their sum into two arrows. The thrust points to the left along the shaft, and the force in the plane of rotation points down and, times the radius, is the torque.
:width: 65%

Schematic. Resolving section lift and drag gives thrust along the shaft axis and tangential resistance in the plane of rotation, which determines shaft torque.
:::

An angle of attack of 15.9° approaches stall for a thin airfoil, though the actual local angle is somewhat smaller. Because the propeller accelerates airflow through the disk, the resulting induced velocity increases the angle of the air and reduces the effective angle of attack. This effect is strongest at low flight speeds, where inner blade sections would otherwise stall. We omit induced velocity from the two schematics above because the wind-tunnel measurements used below already capture it.

## Pitch and twist

Because tangential speed $\omega r$ increases linearly from hub to tip, the angle of the air is steep near the hub and shallow near the tip. An untwisted blade would operate at a negative angle of attack near the root or stall near the tip. Propeller blades are twisted from root to tip so every station operates at an effective angle of attack.

Geometric {term}`pitch <Pitch (propeller)>` $p$ characterizes this twist: it is the axial distance the propeller would advance in one revolution if it moved through a solid medium without slip, like a screw through wood. Since a section at radius $r$ travels a circumference $2\pi r$ per revolution, its pitch angle satisfies

$$
\tan\beta = \frac{p}{2\pi r}
\qquad\text{or}\qquad
\frac{p}{D} = \pi\,\frac{r}{R_\text{tip}}\,\tan\beta
$$

where $R_\text{tip} = D/2$ is the tip radius and $D$ is the diameter. Commercial small propellers are designated by diameter and pitch in inches. Our example propeller is an 11 × 8.5 (the manufacturer appends the letter E to denote its thin electric series, which we omit here). Its diameter is $11 \times 0.0254 = 0.2794$ m, and its pitch-to-diameter ratio is $8.5 / 11 = 0.773$.

{numref}`fig-blade-twist` compares this constant-pitch relation with measured blade geometry. At 75% radius, the measured pitch angle is 18.35°, giving $\pi \times 0.75 \times \tan {18.35}^\circ = 0.782$. The nominal pitch accurately describes the working outer portion of the blade, whereas the thick root sections near the hub depart from constant pitch for structural strength.

:::{figure} figures/p61-blade-twist.svg
:label: fig-blade-twist
:alt: Plot of pitch angle in degrees, from 0 to 60, against position along the blade from hub to tip. Measured points, 18 in all, fall from 52 degrees at 20% of the radius to 13 degrees at the tip, and a solid curve for a constant pitch of 8.5 inches passes through them outboard of 30% of the radius. Callouts mark the section at half the radius, 26.2 degrees, and 18.35 degrees at 75% of the radius. The one point inboard of 20%, the thick section at the hub, lies below the curve.
:width: 85%

Measured blade pitch distribution of the APC 11 × 8.5 thin electric propeller from the UIUC Propeller Database (Brandt et al., n.d.), compared with a constant-pitch curve of 8.5 inches. Outboard of 30% radius, the two agree within 1°.
:::

## Four numbers for any propeller

Propeller thrust $T$ and shaft power $P$ depend on diameter, rotation speed, flight speed, and air density $\rho$. Four dimensionless ratios eliminate explicit dependence on size and speed, so a single set of curves describes an entire family of geometrically similar propellers (McCormick, 1995; Gudmundsson, 2014). Throughout this chapter, $n$ denotes rotation speed in revolutions per second (rev/s), equal to rpm divided by 60. Note that the symbols $n$, $\phi$, $\beta$, $p$, $\omega$, $Q$, and $R$ take their propulsion meanings here rather than those used in earlier chapters; on pages 6.2 and 6.3, $R$ denotes electrical resistance.

:::{prf:definition} Advance ratio
:label: def-advance-ratio

The {term}`advance ratio` is the forward distance traveled in one propeller revolution, normalized by propeller diameter:

$$
J = \frac{V}{n\,D}
$$
:::

Advance ratio fixes the angle of the air at every radial station (at the tip, for instance, $\tan\phi = V/(\pi n D) = J/\pi$). Consequently, two geometrically similar propellers operating at the same $J$ share identical local angles of attack along the blade regardless of scale.

:::{prf:definition} Thrust and power coefficients
:label: def-prop-coefficients

The {term}`thrust coefficient` and {term}`power coefficient` normalize thrust and {term}`shaft power` by air density, rotation speed, and diameter:

$$
C_T = \frac{T}{\rho\,n^2 D^4}
\qquad\qquad
C_P = \frac{P}{\rho\,n^3 D^5}
$$
:::

The exponents follow directly from dimensional scaling. Blade speeds scale with $nD$, so aerodynamic pressures scale with $\rho\,(nD)^2$, while blade area scales with $D^2$. Multiplying pressure by area yields force scaling as $\rho\,n^2 D^4$, and multiplying force by characteristic speed $nD$ yields power scaling as $\rho\,n^3 D^5$.

Propeller shaft torque $Q_p$ follows immediately from shaft power, since $P = Q_p\,\omega$ and $\omega = 2\pi n$:

$$
Q_p = \frac{C_P\,\rho\,n^2 D^5}{2\pi}
$$

The fourth dimensionless quantity is propeller efficiency, defined as useful thrust power divided by shaft power:

$$
\eta_p = \frac{T\,V}{P} = \frac{J\,C_T}{C_P}
$$

## Reading a propeller chart

Propeller coefficients are obtained experimentally by testing a propeller in a wind tunnel at constant rotation speed, stepping tunnel airspeed upward, and recording thrust and torque at each step. The UIUC Propeller Database compiles wind-tunnel datasets for many small UAV propellers (Brandt et al., n.d.; Brandt & Selig, 2011). {numref}`fig-coefficients` plots 40 of the 41 published points from two runs of the 11 × 8.5 near 6,000 rpm, together with the static point measured in a separate run at 6,122 rpm.

:::{figure} figures/p61-coefficients.svg
:label: fig-coefficients
:alt: Plot of the thrust coefficient and the power coefficient, from 0 to 0.12, against advance ratio from 0 to 1. The thrust coefficient, circles on a solid curve, starts at 0.1083 at rest, falls slowly at first and then steadily, and its curve, drawn dotted beyond the last point at 0.87, reaches zero at an advance ratio of 0.89. The power coefficient, squares on a dashed curve, starts at 0.0564, stays close to that value up to an advance ratio of 0.5, and then falls to 0.014 at the last point. A larger filled circle marks each value at rest, from the static run at 6,122 rpm.
:width: 90%

Wind-tunnel data for the APC 11 × 8.5 thin electric propeller from the UIUC Propeller Database (Brandt et al., n.d.): 40 of the 41 published points near 6,000 rpm, with smooth curve fits. The power coefficient remains nearly flat across the lower half of the range while the thrust coefficient declines steadily.
:::

Smooth curves are fitted through the test data so that coefficients can be evaluated at any advance ratio. Three precautions apply when using these fits:

- Plot the fitted curve directly over the raw data points to verify the fit.
- Do not extrapolate past the highest measured advance ratio (here $J$ = 0.87).
- Select the wind-tunnel dataset closest to your operating rpm, because blade Reynolds number causes modest shifts in the coefficients.

We cannot fully satisfy the third rule in our example. The 6,000 rpm runs are the fastest available in the database for this propeller, whereas our example aircraft spins it between 5,400 and 9,400 rpm. Above 6,000 rpm, our calculations extend beyond the tested rpm range. Lower-speed runs indicate the magnitude and sign of the Reynolds-number trend: static thrust coefficient rises from 0.0960 at 1,973 rpm to 0.1083 at 6,122 rpm (a 13% increase), and peak efficiency increases from 0.69 near 4,000 rpm to 0.71 near 5,000 rpm and 0.74 near 6,000 rpm. Following this trend, a propeller spinning faster than its test data produces slightly more thrust per watt of shaft power than the chart predicts, while one spinning slower produces less. At peak efficiency near 5,000 rpm, the propeller requires about 4% more shaft power for the same thrust power than near 6,000 rpm, which is relevant because the survey lines and turns in our example operate near 5,400 rpm. A static bench test at your actual operating rpm provides the best verification.

**Worked example.** Find the thrust and shaft power of the 11 × 8.5 propeller at 6,000 rpm and a flight speed of 15 m/s at sea level ($\rho = 1.225\ \text{kg/m}^3$).

1. Convert rotation speed to revolutions per second: $n = 6{,}000 / 60 = 100$ rev/s.
2. Compute the advance ratio:

   $$
   J = \frac{15}{100 \times 0.2794} = 0.537
   $$

3. Read the coefficients from the fitted curves at $J = 0.537$: $C_T = 0.0730$ and $C_P = 0.0543$.
4. With $D^4 = 0.2794^4 = 0.006094 \text{ m}^4$ and $D^5 = 0.2794^5 = 0.001703 \text{ m}^5$, evaluate thrust and shaft power:

   $$
   T = 0.0730 \times 1.225 \times 100^2 \times 0.006094 = 5.45 \text{ N}
   $$

   $$
   P = 0.0543 \times 1.225 \times 100^3 \times 0.001703 = 113.3 \text{ W}
   $$

5. Compute propeller efficiency:

   $$
   \eta_p = \frac{0.537 \times 0.0730}{0.0543} = 0.72
   $$

As a consistency check, thrust power is $5.45\ \text{N} \times 15\ \text{m/s} = 81.8$ W, which is 72% of the 113.3 W delivered to the shaft.

## Efficiency and pitch

Propeller efficiency vanishes at both ends of the operating range. At rest ($J = 0$), the propeller generates thrust but produces zero useful power because flight speed is zero. At the high-$J$ limit, thrust itself drops to zero. Efficiency reaches a maximum between these extremes, skewed toward higher advance ratios.

{numref}`fig-efficiency` compares the 11 × 8.5 with a lower-pitch propeller of the same diameter, an 11 × 5.5 (pitch-to-diameter ratio 0.50).

:::{figure} figures/p61-efficiency.svg
:label: fig-efficiency
:alt: Plot of propeller efficiency, from 0 to 1, against advance ratio from 0 to 1, for two propellers of 11 inch diameter. The propeller with a pitch of 8.5 inches, circles on a solid curve, rises to a peak of 0.74 at an advance ratio of 0.62 and falls to zero at 0.89. The propeller with a pitch of 5.5 inches, squares on a curve of long dashes, is the higher of the two below an advance ratio of 0.4, peaks at 0.63 at an advance ratio of 0.44, and falls to zero at 0.63. A callout marks where the two curves cross.
:width: 85%

Efficiency of the APC 11 × 8.5 and 11 × 5.5 thin electric propellers near 6,000 rpm, computed from UIUC Propeller Database coefficients (Brandt et al., n.d.). Higher pitch shifts both peak efficiency and zero-thrust advance ratio upward.
:::

The two efficiency curves intersect near $J = 0.4$. Below that crossing, the low-pitch propeller is more efficient, which covers full-throttle ground roll (our example aircraft lifts off at $J$ = 0.33; see [page 6.3](matching.md)). Even during climb, however, reduced throttle and rpm place our aircraft above the crossing at $J$ = 0.49. Above $J = 0.4$, the higher-pitch propeller dominates, peaking at 0.74 at $J$ = 0.62 compared with 0.63 at $J$ = 0.44 for the 11 × 5.5. By $J$ = 0.63, where the 11 × 8.5 reaches peak efficiency, the 11 × 5.5 produces no thrust at all.

With a fixed-pitch propeller, selecting pitch always involves a trade-off between low-speed thrust and high-speed efficiency.

## Thrust falls with flight speed

The dimensionless chart also yields thrust versus airspeed at any constant rpm. {numref}`fig-thrust-speed` plots this relationship for the 11 × 8.5 at three rotation speeds, where zero-airspeed thrust is the {term}`static thrust`.

:::{figure} figures/p61-thrust-speed.svg
:label: fig-thrust-speed
:alt: Plot of thrust in newtons, from 0 to 20, against flight speed from 0 to 40 m/s, for three rotation speeds, each curve labeled with its rotation speed and with a filled circle at the thrust at rest. At 5,000 rpm the thrust is 5.6 N at rest and reaches zero at 21 m/s. At 7,000 rpm it is 11.0 N at rest and reaches zero at 29 m/s. At 9,000 rpm it is 18.2 N at rest, 11.2 N at 24 m/s, and reaches zero at 37 m/s, where the last short part of each curve is drawn dotted as extrapolated.
:width: 85%

Thrust versus flight speed at sea level for the APC 11 × 8.5 thin electric propeller, computed from UIUC coefficients (Brandt et al., n.d.). Thrust remains relatively flat at low speed before falling sharply to zero, leaving in-flight thrust well below static thrust.
:::

**Static thrust scales with rotation speed squared.** Increasing speed from 5,000 to 9,000 rpm (a factor of 1.8) raises static thrust by $1.8^2 = 3.24$, from 5.6 N to 18.2 N, while shaft power scales with the cube of rpm. This scaling assumes constant $C_T$, as all three curves use coefficients measured near 6,000 rpm; substituting the 5,027 rpm measurement ($C_T = 0.1031$) lowers the 5,000 rpm static thrust slightly to 5.3 N.

**In-flight thrust is substantially lower than static thrust.** At 9,000 rpm and 24 m/s, thrust drops to 11.2 N, 38% below static thrust. The fitted curve crosses zero at $J$ = 0.89 (just beyond the last measured point at $J$ = 0.87), corresponding to an airspeed of

$$
V = 0.89 \times \frac{9{,}000}{60} \times 0.2794 = 37 \text{ m/s}
$$

No aircraft turning this propeller at 9,000 rpm can exceed 37 m/s in level flight, regardless of how low its drag is.

Note that these curves assume constant rpm. In practice, a motor slows down as propeller torque increases. [Page 6.2](motor-and-battery.md) models the motor and battery, and [page 6.3](matching.md) couples them to the propeller.

## Choosing the diameter and the pitch

Diameter and pitch serve distinct roles in sizing:

- **Diameter.** A larger propeller accelerates a greater mass flow of air by a smaller velocity increment, reducing induced power losses for a given thrust. In general, choose the largest diameter permitted by three practical constraints: clearance to the ground and airframe, the propeller's maximum rpm limit, and the motor's current limit (covered on [page 6.2](motor-and-battery.md)).
- **Pitch.** Pitch sets the advance ratio for peak efficiency and the zero-thrust speed. Higher cruise speeds call for higher pitch, while short takeoffs favor lower pitch. Identify the advance ratio of the mission segment consuming the most energy, pick a pitch whose efficiency peak lies near that value, and then verify that takeoff thrust remains adequate.

### A larger diameter at the same power

At rest, thrust and shaft power follow from the two coefficients and the rotation speed:

$$
T = C_T\,\rho\,n^2 D^4 \qquad\qquad P = C_P\,\rho\,n^3 D^5
$$

To compare two propellers that receive the same power, eliminate $n$. The second relation gives $n = \left[P/(C_P\,\rho\,D^5)\right]^{1/3}$, and the first becomes

:::{math}
:label: eq-static-thrust-power
T = C_T\,\rho^{1/3}\left(\frac{P\,D}{C_P}\right)^{2/3}
:::

For the same power and similar blades, static thrust grows with $D^{2/3}$. We can check the relation with the static point of [page 6.3](matching.md), where the shaft of the example propeller receives 449 W:

$$
\frac{P\,D}{C_P} = \frac{449 \times 0.2794}{0.0564} = 2{,}224
\qquad
T = 0.1083 \times 1.070 \times 170.4 = 19.7\ \text{N}
$$

where 1.070 is ${1.225}^{1/3}$ and 170.4 is ${2{,}224}^{2/3}$. A similar propeller of 13 inches would give $(13/11)^{2/3} = 1.12$ times this thrust from the same power. The rotation speed falls as $D^{-5/3}$, to 0.76 of its value, and the torque rises to $1/0.76 = 1.32$ times.

A large, slow propeller gives more thrust for the takeoff, at a cost to three parts of the aircraft:

- **The motor** has to deliver more torque at a lower speed. Torque needs current, so the same motor runs hotter. A motor with a lower speed constant fits better, and it is usually heavier for the same current.
- **The landing gear** must keep the clearance. Two inches more diameter take 25 mm from it, and a longer leg is heavier.
- **The cruise** happens at another advance ratio. At the same flight speed, the change of $n\,D$ moves the propeller along its efficiency curve, so the pitch must be chosen again.

Always compare candidate propellers using measured data. Two propellers with the same nominal diameter and pitch from different manufacturers often have different planforms, airfoils, and coefficients.

:::{admonition} Your RFP
:class: rfp

Assignment A6 applies the methods on this page.

- Which mission segment consumes the most energy, and at what advance ratio is it flown?
- Which flight condition demands the highest thrust: takeoff within the RFP runway length, climb, or a turn?
- What limits your propeller diameter, and how much clearance does the RFP landing surface require?
- Which candidate propellers have published test data, and at what rpm were those data collected?
:::

:::{important} Summary
- Blade section angle of attack equals geometric pitch angle minus the angle of the air, causing thrust at fixed rpm to decrease as flight speed increases.
- Advance ratio, thrust coefficient, and power coefficient determine thrust, shaft power, torque, and efficiency at any flight speed and rpm.
- At the same shaft power and similar blades, static thrust grows with $D^{2/3}$ and the torque with $D^{5/3}$.
- Rely on measured wind-tunnel data, stay within the tested advance-ratio range, and match blade pitch to the highest-energy mission segment.
:::

:::{exercise} For discussion
:label: ex-propellers

1. The example propeller turns at 6,000 rpm. At what flight speed does it achieve peak efficiency?
2. A static propeller doubles its rotation speed. By what factors do thrust and shaft power change, and what happens to thrust per watt? Then keep the power and halve the diameter: what happens to the thrust?
3. Suppose a propeller blade is built with no twist. Describe the angle of attack near the hub and near the tip during cruise.
4. Your cruise point falls at $J = 0.95$, while your propeller's test data end at $J = 0.87$. What does this tell you about your propeller choice before running any further calculations?
:::

## References

- Brandt, J. B., Deters, R. W., Ananda, G. K., Dantsker, O. D., & Selig, M. S. (n.d.). *UIUC Propeller Database, Volumes 1 to 4*. University of Illinois at Urbana-Champaign. https://m-selig.ae.illinois.edu/props/propDB.html
- Brandt, J. B., & Selig, M. S. (2011). *Propeller performance data at low Reynolds numbers* (AIAA Paper 2011-1255). 49th AIAA Aerospace Sciences Meeting.
- Gudmundsson, S. (2014). *General Aviation Aircraft Design: Applied Methods and Procedures*. Butterworth-Heinemann. Chapter 14.
- McCormick, B. W. (1995). *Aerodynamics, Aeronautics, and Flight Mechanics* (2nd ed.). Wiley. Chapter 6.

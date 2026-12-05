---
title: "5.4 Trim and trim drag"
short_title: 5.4 Trim
---

A stable aircraft returns to the angle of attack at which its pitching moment is zero ([page 5.3](static-stability.md)). That angle has to be the one that gives the lift the flight needs, at every speed from the stall to the maximum speed. The elevator makes this possible. This page finds the elevator angle for each speed, checks that the elevator has enough travel, and counts the drag that the balance costs.

:::{note} What to take from this page
- The aircraft is trimmed when its pitching moment about the center of gravity is zero at the lift coefficient the speed needs. The two conditions give the angle of attack and the elevator angle.
- With a fixed tail, the elevator angle at each speed follows from the airfoil, the incidences of the wing and the tail, and the center of gravity. It is a result of the design.
- The forward center of gravity at the maximum lift coefficient needs the most up elevator. That case sizes the elevator.
- The tail load that balances the aircraft adds a little drag, and much more with a strongly cambered airfoil. Performance calculations use the trimmed polar.
:::

## The trim condition

In steady level flight the moments about the center of gravity balance and the lift carries the weight. For the pitch axis this gives two conditions:

:::{math}
:label: eq-trim-condition
C_M = 0 \qquad\text{and}\qquad C_L = \frac{W/S}{q}
:::

Here $q = \tfrac{1}{2}\rho V^2$ is the dynamic pressure. The second condition gives the lift coefficient that the speed needs: a low speed needs a high lift coefficient.

:::{prf:definition} Trim
:label: def-trim

An aircraft is {term}`trimmed <Trim>` in pitch when the pitching moment about its center of gravity is zero at the lift coefficient that the flight condition needs, with the controls held where they are.
:::

We have two unknowns to meet the two conditions: the angle of attack $\alpha$ and the {term}`elevator` angle $\delta_e$. The signs we use are these ({numref}`fig-trim-elevator-sign`):

- The angle of attack $\alpha$ is measured from the airflow to the reference line of the fuselage, positive nose up.
- The pitching moment coefficient $C_M$ is positive nose up.
- The elevator angle $\delta_e$ is positive with the trailing edge down. A positive angle adds lift on the tail. The tail is behind the center of gravity, so it gives a nose-down moment. A nose-up moment needs a negative angle, trailing edge up.

The angles are in radians in the equations. The text and the figures give them in degrees.

:::{figure} figures/p54-elevator-sign.svg
:label: fig-trim-elevator-sign
:alt: Side view of a symmetric tail section, with an open arrow for the airflow coming from the left. The rear part of the section, the elevator, is hatched and turned about a hinge so that its trailing edge points down, and the angle between the chord line of the tail and the chord line of the elevator is marked as the elevator angle delta e, positive trailing edge down. An arrow that points up from the fixed part is labeled added tail lift. One dimension spans the whole section, the chord of the tail section c, and a second one spans the elevator from the hinge to its trailing edge, the elevator chord c f.
:width: 85%

Schematic. The elevator is the rear part of the tail, turned about a hinge. A positive angle, trailing edge down, adds lift on the tail. The elevator is drawn with a chord of 0.30 of the chord of the tail section, at 15°.
:::

## Lift and moment of the whole aircraft

Below the stall, the lift and the pitching moment of the aircraft change in proportion to the angle of attack and to the elevator angle (Nelson, 1998):

:::{math}
:label: eq-trim-lines
\begin{aligned}
C_L &= C_{L_0} + C_{L_\alpha}\,\alpha + C_{L_{\delta_e}}\,\delta_e \\
C_M &= C_{M_0} + C_{M_\alpha}\,\alpha + C_{M_{\delta_e}}\,\delta_e
\end{aligned}
:::

Each line has three numbers: the value at zero angle of attack with the elevator neutral, the slope with the angle of attack, and the change per unit of elevator angle. We take them one group at a time.

**The slopes.** They are the ones of [page 5.3](static-stability.md). The wing and the tail both add lift, and the tail gets only the share $1 - d\varepsilon/d\alpha$ of a change in angle of attack, because of the {term}`downwash` of the wing:

$$
\begin{aligned}
C_{L_\alpha} &= C_{L_\alpha}^{W} + \frac{S_t}{S}\,C_{L_\alpha}^{T}\left(1 - \frac{d\varepsilon}{d\alpha}\right) \\
C_{M_\alpha} &= C_{L_\alpha}\left(\bar x_\text{cg} - \bar x_\text{ac}\right) - C_{L_\alpha}^{T}\left(1 - \frac{d\varepsilon}{d\alpha}\right) V_H
\end{aligned}
$$

**The values at zero angle of attack.** A cambered airfoil lifts at zero angle of attack. Its zero-lift angle is $\alpha_0 = -C_{l_0}/C_{l_\alpha}$, which is negative for positive camber. The wing is mounted at the {term}`incidence` $i_w$ to the reference line of the fuselage ({numref}`fig-trim-incidences`), so at $\alpha = 0$ it carries

$$
C_{L_0}^{W} = C_{L_\alpha}^{W}\left(i_w - \alpha_0\right)
$$

:::{figure} figures/p54-incidences.svg
:label: fig-trim-incidences
:alt: Side view of a fuselage with a wing section and a smaller tail section, and an open arrow for the airflow coming from the lower left. A dash-dot line along the fuselage is its reference line. The chord line of the wing is tilted leading edge up from the reference line by the wing incidence i w, and the chord line of the tail by the tail incidence i t. The angle of attack alpha is marked ahead of the nose, between the direction of the airflow and the reference line.
:width: 80%

Schematic. The incidence of a surface is the angle from the reference line of the fuselage to its chord line, positive with the leading edge up. The angle of attack is measured from the airflow to the same reference line. The three angles are drawn positive and larger than on a real aircraft.
:::

This lift already turns the airflow down by $\varepsilon_0 = \kappa\,C_{L_0}^{W}/(\pi\,\text{AR})$ at the tail, with the downwash factor $\kappa$ of page 5.3. The tail is mounted at the incidence $i_t$, so at $\alpha = 0$ it carries

$$
C_{L_0}^{T} = C_{L_\alpha}^{T}\left(i_t - \varepsilon_0\right)
$$

The lift and the moment of the aircraft at zero angle of attack are then

:::{math}
:label: eq-trim-zero
\begin{aligned}
C_{L_0} &= C_{L_0}^{W} + \frac{S_t}{S}\,C_{L_0}^{T} \\
C_{M_0} &= C_{m_0} + C_{L_0}\left(\bar x_\text{cg} - \bar x_\text{ac}\right) - C_{L_0}^{T}\,V_H
\end{aligned}
:::

The lowercase $C_{m_0}$ is the section pitching moment coefficient, about the aerodynamic center. We take it from the airfoil data of [page 5.1](wing-design.md). It is negative for positive camber.

Notice what sets $C_{L_0}$ and $C_{M_0}$: the camber of the airfoil, the two incidences, and the center of gravity. All of them are fixed when the aircraft is built. With a fixed tail, the elevator angle at each speed is then a result. If your team wants the elevator near neutral at the cruise speed, choose the tail incidence for it now and write it on the drawing.

(control-effectiveness)=
## The elevator and its effectiveness

A deflected elevator changes the camber of the tail section. For the lift, this does the same as a change in the angle of attack of the whole tail, by a fraction $\tau$ of the deflection.

:::{prf:definition} Control effectiveness
:label: def-control-effectiveness

The {term}`control effectiveness` $\tau$ of a hinged surface is the change in angle of attack of the whole lifting surface that gives the same lift as one unit of deflection of the hinged part. It is 0 for a surface with no effect and 1 for a surface that moves as a whole.
:::

For a hinged part of chord $c_f$ on a section of chord $c$,

:::{math}
:label: eq-trim-tau
\tau = 0.85\left[1 - \frac{\theta_f - \sin\theta_f}{\pi}\right]
\qquad\text{with}\qquad
\cos\theta_f = 2\,\frac{c_f}{c} - 1
:::

The bracket is the result of thin airfoil theory for a flapped section, with $\theta_f$ in radians (McCormick, 1995). The factor 0.85 is the value used in this course for the losses of a real surface: the boundary layer is thick over the rear of the section, and air leaks through the hinge gap. {numref}`fig-trim-effectiveness` shows the relation. The first part of the chord gives most of the effect. The same relation is used for the rudder and the ailerons on [page 5.5](control-surfaces.md).

:::{figure} figures/p54-effectiveness.svg
:label: fig-trim-effectiveness
:alt: Plot of the control effectiveness tau, from 0 to 1, against the chord of the control surface over the chord of the section, from 0 to 0.5. Two curves start at zero, rise steeply and then flatten. The upper one, thin airfoil theory, reaches 0.82 at a chord fraction of 0.5, and the lower one, with the factor 0.85, reaches 0.70. A point on the lower curve marks the elevator of the example, at a chord fraction of 0.30 and an effectiveness of 0.562.
:width: 85%

Computed for the invented survey aircraft: control effectiveness against the chord fraction of the control surface, from [](#eq-trim-tau). An elevator of 0.30 of the chord of the tail section already gives 0.562, and each further part of the chord adds less.
:::

The elevator adds tail lift, and that lift acts on the tail arm:

:::{math}
:label: eq-trim-elevator
\begin{aligned}
C_{L_{\delta_e}} &= \frac{S_t}{S}\,C_{L_\alpha}^{T}\,\tau_e \\
C_{M_{\delta_e}} &= C_{L_\alpha}^{T}\,\tau_e\left[\frac{S_t}{S}\left(\bar x_\text{cg} - \bar x_\text{ac}\right) - V_H\right]
\end{aligned}
:::

The first term in the bracket is small next to the tail volume coefficient $V_H$. The pitching moment per unit of elevator is close to $-V_H\,C_{L_\alpha}^{T}\,\tau_e$. A larger $V_H$ gives more stability and more elevator power.

## Solving for the trim angles

Trim is now two equations in two unknowns. Put $C_M = 0$ and the required $C_L$ into [](#eq-trim-lines). These are two linear equations in $\alpha$ and $\delta_e$. Their solution is

:::{math}
:label: eq-trim-solution
\begin{aligned}
\alpha_\text{trim} &= \frac{C_{M_0}\,C_{L_{\delta_e}} + C_{M_{\delta_e}}\left(C_L - C_{L_0}\right)}{\Delta} \\
\delta_{e,\text{trim}} &= -\,\frac{C_{M_0}\,C_{L_\alpha} + C_{M_\alpha}\left(C_L - C_{L_0}\right)}{\Delta} \\
\Delta &= C_{L_\alpha}\,C_{M_{\delta_e}} - C_{L_{\delta_e}}\,C_{M_\alpha}
\end{aligned}
:::

### Example: the survey aircraft at cruise

We trim the invented survey aircraft at its cruise speed of 24 m/s, with the camera on board. That is its forward center of gravity. {numref}`tbl-trim-inputs` collects what the earlier pages give. The elevator and the incidences are invented for this example.

:::{table} Inputs of the trim example. The section coefficients are published data for the SD7062 airfoil ([page 5.1](wing-design.md)). Every other value is invented or computed on pages 5.1 to 5.3.
:label: tbl-trim-inputs

| Quantity | Symbol | Value |
| --- | --- | ---: |
| Lift-curve slope of the wing | $C_{L_\alpha}^{W}$ | 4.78 per rad |
| Lift-curve slope of the tail | $C_{L_\alpha}^{T}$ | 3.88 per rad |
| Downwash slope | $d\varepsilon/d\alpha$ | 0.468 |
| Aspect ratio of the wing | AR | 6.5 |
| Tail area over wing area | $S_t/S$ | 0.22 |
| Tail volume coefficient | $V_H$ | 0.541 |
| Aerodynamic center of the wing | $\bar x_\text{ac}$ | 0.25 |
| Center of gravity, camera on board | $\bar x_\text{cg}$ | 0.27 |
| Center of gravity, camera removed | $\bar x_\text{cg}$ | 0.30 |
| Section lift coefficient at zero angle of attack | $C_{l_0}$ | 0.43 |
| Section lift-curve slope | $C_{l_\alpha}$ | 6.29 per rad |
| Section pitching moment coefficient, about the aerodynamic center | $C_{m_0}$ | −0.080 |
| Incidence of the wing and of the tail | $i_w$, $i_t$ | 0° |
| Elevator chord over chord of the tail section | $c_f/c$ | 0.30 |
| Elevator travel | none | 25° up, 15° down |

:::

**Step 1, the elevator effectiveness.** From [](#eq-trim-tau), $\cos\theta_f = 2 \times 0.30 - 1 = -0.40$. This gives $\theta_f = 1.982$ rad and $\sin\theta_f = 0.917$. Thin airfoil theory alone gives $1 - (1.982 - 0.917)/\pi = 0.661$, and with the factor

$$
\tau_e = 0.85\left[1 - \frac{1.982 - 0.917}{\pi}\right] = 0.562
$$

**Step 2, the values at zero angle of attack.** The zero-lift angle of the airfoil is $\alpha_0 = -0.43/6.29 = -0.0684$ rad, which is −3.92°. The wing incidence is zero, so at zero angle of attack the wing carries

$$
C_{L_0}^{W} = 4.78 \times \left[0 - (-0.0684)\right] = 0.327
$$

The downwash at the tail is then

$$
\varepsilon_0 = \frac{2 \times 0.327}{\pi \times 6.5} = 0.0320\ \text{rad}
$$

which is 1.83°. The tail incidence is zero, so the tail sits at a negative angle of attack and pushes down:

$$
C_{L_0}^{T} = 3.88 \times (0 - 0.0320) = -0.124
$$

For the aircraft, [](#eq-trim-zero) gives

$$
C_{L_0} = 0.327 + 0.22 \times (-0.124) = 0.300
$$

$$
C_{M_0} = -0.080 + 0.300 \times (0.27 - 0.25) - (-0.124) \times 0.541 = -0.0069
$$

**Step 3, the slopes and the elevator terms.** The two slopes are

$$
C_{L_\alpha} = 4.78 + 0.22 \times 3.88 \times (1 - 0.468) = 5.23
$$

$$
C_{M_\alpha} = 5.23 \times (0.27 - 0.25) - 3.88 \times (1 - 0.468) \times 0.541 = -1.012
$$

and [](#eq-trim-elevator) gives the two elevator terms:

$$
C_{L_{\delta_e}} = 0.22 \times 3.88 \times 0.562 = 0.480
$$

$$
C_{M_{\delta_e}} = 3.88 \times 0.562 \times \left[0.22 \times (0.27 - 0.25) - 0.541\right] = -1.170
$$

{numref}`tbl-trim-coefficients` collects the six numbers.

:::{table} Lift and pitching moment of the invented survey aircraft with the camera on board, about its center of gravity. The slopes are per radian.
:label: tbl-trim-coefficients

| Part of [](#eq-trim-lines) | Lift | Pitching moment |
| --- | ---: | ---: |
| Value at zero angle of attack, elevator neutral | 0.300 | −0.0069 |
| Slope with the angle of attack | 5.23 | −1.012 |
| Change with the elevator angle | 0.480 | −1.170 |

:::

**Step 4, the trim angles.** The cruise lift coefficient is 0.318 ([page 5.2](drag-buildup.md)). From [](#eq-trim-solution),

$$
\Delta = 5.23 \times (-1.170) - 0.480 \times (-1.012) = -5.633
$$

$$
\alpha_\text{trim} = \frac{(-0.0069)(0.480) + (-1.170)(0.318 - 0.300)}{-5.633} = 0.00433\ \text{rad}
$$

$$
\delta_{e,\text{trim}} = -\,\frac{(-0.0069)(5.23) + (-1.012)(0.318 - 0.300)}{-5.633} = -0.00964\ \text{rad}
$$

At cruise the fuselage flies 0.25° nose up, and the elevator is at −0.55°, a little trailing edge up.

The elevator is close to neutral here only because of the invented values of this example. With the elevator at zero, [](#eq-trim-solution) gives the one lift coefficient at which the aircraft trims by itself:

$$
C_L = 0.300 - \frac{(-0.0069)(5.23)}{-1.012} = 0.264
$$

With the wing loading of 112.3 N/m² and an air density of 1.225 kg/m³, that is a speed of

$$
V = \sqrt{\frac{2 \times 112.3}{1.225 \times 0.264}} = 26.4\ \text{m/s}
$$

The cruise speed is a little lower, so the cruise needs a little up elevator. Another airfoil or another incidence moves this speed. One degree of tail incidence does the work of $1/0.562 = 1.78$ degrees of elevator at every speed.

## The trim envelope

We need the elevator angle over the whole speed range and for every loading. {numref}`fig-trim-envelope` repeats the solution for lift coefficients from zero to $C_{L_\text{max}} = 1.4$, with the camera on board and with the camera removed.

:::{figure} figures/p54-trim-envelope.svg
:label: fig-trim-envelope
:alt: Plot of the elevator angle to trim, from minus 30 to plus 20 degrees, against the lift coefficient, from 0 to 1.6. Two straight lines start together at plus 2.7 degrees at zero lift and fall to the right: the steeper one, camera on board, ends in a square at minus 11.69 degrees at the maximum lift coefficient of 1.4, and the other, camera removed, ends in a triangle at minus 9.45 degrees. A second square on the steeper line marks the cruise, at minus 0.55 degrees. Horizontal lines mark the travel limits at 25 degrees up and 15 degrees down, and an arrow at the maximum lift coefficient shows 13.3 degrees left between the steeper line and the up limit.
:width: 85%

Computed for the invented survey aircraft: elevator to trim against lift coefficient for its two loadings, camera on board (center of gravity at 0.27) and camera removed (0.30). The forward center of gravity at the maximum lift coefficient needs the most up elevator, and 13.3° of travel are left there.
:::

We read three things from the figure.

**The lines are straight.** Each unit of lift coefficient takes the same elevator: 10.3° with the camera on board and 8.7° with the camera removed. The forward center of gravity has the larger {term}`static margin`, and it takes more elevator for the same change of speed.

**The lines meet at zero lift.** With no lift, the position of the center of gravity has no effect. Both loadings need 2.7° of down elevator there.

**The forward center of gravity at $C_{L_\text{max}}$ needs the most up elevator.** With the coefficients of {numref}`tbl-trim-coefficients`,

$$
\delta_{e,\text{trim}} = -\,\frac{(-0.0069)(5.23) + (-1.012)(1.4 - 0.300)}{-5.633} = -0.2040\ \text{rad}
$$

That is −11.69°. Of the 25° of up travel, $25 - 11.69 = 13.3$ degrees are left. With the camera removed the same point needs −9.45°.

This is the case that sizes the elevator. The aircraft flies at its maximum lift coefficient just before it touches down, with the nose high and the speed low. If the elevator reaches its stop before the wing reaches $C_{L_\text{max}}$, the aircraft cannot be slowed to its stall speed, and it lands faster than planned. The nose-up moment that rotates the aircraft at takeoff is a separate case, on [page 5.3](static-stability.md).

Keep some travel in reserve. A real elevator gives less than the straight line at large deflections, and the pilot needs travel to correct for gusts.

The elevator travel also gives a forward limit of the center of gravity. Each step forward takes more up elevator at $C_{L_\text{max}}$. In the example, the trim at $C_{L_\text{max}}$ takes the whole 25° of up travel with the center of gravity at 0.09 of the mean aerodynamic chord. With 5° kept in reserve, 20° can be used, and the limit is at 0.16. The scissor plot of [page 5.3](static-stability.md) shows takeoff rotation as its forward limit, at 0.04 for the tail of the example. The limit of the elevator travel is farther aft, so it is the one that holds here. The loading with the camera on board, at 0.27, is aft of both.

When the travel is short, the choices are these:

- A longer elevator chord. {numref}`fig-trim-effectiveness` shows how little each further part of the chord adds.
- A larger tail or a longer tail arm, which raises $V_H$. This also moves the {term}`neutral point` aft, so check the static margin again.
- A forward limit of the center of gravity that is farther aft.
- A tail incidence with the leading edge down. It moves every point of {numref}`fig-trim-envelope` toward down elevator by the same amount, so check the high-speed end.

## The trim diagram

The trim diagram shows the same solution in the form of [page 5.3](static-stability.md): the pitching moment against the lift coefficient, with the elevator held at one angle. Eliminate $\alpha$ from [](#eq-trim-lines). For a fixed elevator angle the moment is a straight line in $C_L$ with the slope

$$
\frac{dC_M}{dC_L} = \frac{C_{M_\alpha}}{C_{L_\alpha}} = \frac{-1.012}{5.23} = -0.193
$$

This is the static margin of page 5.3 for this loading, 0.193, with a minus sign. Each elevator angle gives one line, and the lines are parallel ({numref}`fig-trim-diagram`). The aircraft trims where a line crosses $C_M = 0$.

:::{figure} figures/p54-trim-diagram.svg
:label: fig-trim-diagram
:alt: Plot of the pitching moment coefficient, from minus 0.3 to plus 0.3, against the lift coefficient, from 0 to 1.6. Four parallel straight lines fall to the right, one for each elevator angle: plus 2 degrees, 0 degrees, minus 4 degrees, and minus 8 degrees, and more up elevator moves the line up. Squares mark where each line crosses zero moment: at lift coefficients of 0.07, 0.26, 0.65, and 1.04. The line of 0 degrees starts at a moment coefficient of plus 0.051 at zero lift, and a vertical line marks the maximum lift coefficient of 1.4.
:width: 85%

Computed for the invented survey aircraft with the camera on board: pitching moment about the center of gravity against lift coefficient, with the elevator held at four angles. The elevator moves the line up or down without changing its slope, and each line crosses zero at the one lift coefficient that this elevator angle trims.
:::

Take the line of the neutral elevator. At zero lift its moment is

$$
C_M = -0.0069 - \frac{(-1.012)(0.300)}{5.23} = 0.051
$$

It is positive, nose up, as page 5.3 requires of an aircraft that trims at a positive lift coefficient. The line falls to zero at $C_L = 0.264$, the lift coefficient we found above. More up elevator moves the line up and the trim point to a higher lift coefficient, which is a lower speed.

## Trim drag

Trimming changes the drag. To see why, we write the balance of moments with the lift of the wing and the lift of the tail. For a tail with a symmetric airfoil, the tail lift coefficient that balances the aircraft is

:::{math}
:label: eq-trim-tail-lift
C_L^{T} = \frac{C_{m_0} + C_L\left(\bar x_\text{cg} - \bar x_\text{ac}\right)}{V_H}
:::

A negative value is a download. The negative $C_{m_0}$ of the cambered wing needs one. With the center of gravity aft of the aerodynamic center, the lift acts ahead of it and gives a nose-up moment. This takes back part of the download as the lift coefficient grows.

The wing has to carry the weight and the download:

:::{math}
:label: eq-trim-wing-lift
C_L^{W} = C_L - \frac{S_t}{S}\,C_L^{T}
:::

The tail load changes the drag in three ways:

- The wing carries more lift than the weight needs, so its induced drag grows from $k\,C_L^2$ to $k\left(C_L^{W}\right)^2$.
- The tail has induced drag from its own lift.
- The tail works in the downwash of the wing. The air reaches it turned down by the angle $\varepsilon$, and the tail force is at a right angle to that air, so the force is tilted by $\varepsilon$. A download is tilted forward, and part of it pulls the aircraft forward. The lift of a tail that pushes up is tilted back, and part of it is drag.

The trimmed polar is the sum:

:::{math}
:label: eq-trim-polar
C_D = C_{D_0} + k\left(C_L^{W}\right)^2 + \frac{S_t}{S}\,\frac{\left(C_L^{T}\right)^2}{\pi\,e_t\,\text{AR}_t} + \frac{S_t}{S}\,C_L^{T}\,\varepsilon
\qquad\text{with}\qquad
\varepsilon = \frac{\kappa\,C_L^{W}}{\pi\,\text{AR}}
:::

Here $k$ is the induced drag factor of [page 5.2](drag-buildup.md) (many texts write $K$), $e_t$ and $\text{AR}_t$ are the Oswald efficiency and the aspect ratio of the tail, and $\varepsilon$ is the downwash angle at the tail. This term takes the downwash factor $\kappa = 2$ of [page 5.3](static-stability.md), the value far behind the wing, whatever value the stability estimate uses.

For a download the last term is negative, a forward force. In the example it cancels almost all of the extra induced drag of the wing. The stagger theorem of Munk (1923) gives the reason: the total induced drag of two lifting surfaces does not depend on how far one is behind the other. What is left depends on the Oswald efficiency of the aircraft. The example has a high one, so its trim drag is small. With a lower Oswald efficiency the trim drag is larger.

:::{prf:definition} Trim drag
:label: def-trim-drag

The {term}`trim drag` is the drag of the trimmed aircraft less the drag that the {term}`clean polar` gives at the same lift coefficient.
:::

**The example at cruise, camera on board.** With $C_L = 0.318$, the tail and the wing carry

$$
C_L^{T} = \frac{-0.080 + 0.318 \times (0.27 - 0.25)}{0.541} = -0.136
$$

$$
C_L^{W} = 0.318 - 0.22 \times (-0.136) = 0.348
$$

The tail pushes down, and the wing carries 0.348 where the weight alone needs 0.318. The downwash angle at the tail is

$$
\varepsilon = \frac{2 \times 0.348}{\pi \times 6.5} = 0.0341\ \text{rad}
$$

which is 1.95°. The induced drag of the wing is

$$
k\left(C_L^{W}\right)^2 = 0.0503 \times {0.348}^{2} = 0.00609
$$

On the clean polar the induced drag is

$$
k\,C_L^2 = 0.0503 \times {0.318}^{2} = 0.00509
$$

The download adds the difference to the drag of the wing:

$$
0.00609 - 0.00509 = 0.00100
$$

For the tail, of aspect ratio 4, we take $e_t = 0.75$. This is an assumed value of the example. The induced drag of the tail is

$$
\frac{0.22 \times (-0.136)^{2}}{\pi \times 0.75 \times 4} = 0.00043
$$

The tilt of the download gives

$$
\frac{S_t}{S}\,C_L^{T}\,\varepsilon = 0.22 \times (-0.136) \times 0.0341 = -0.00102
$$

This forward force takes back the 0.00100 that the download added on the wing. With $C_{D_0} = 0.0369$ from page 5.2,

$$
C_D = 0.0369 + 0.00609 + 0.00043 - 0.00102 = 0.0424
$$

The clean polar gives 0.0420 at this lift coefficient. The trim drag is

$$
\Delta C_D = 0.0424 - 0.0420 = 0.0004
$$

That is 4 drag counts, about 1% of the drag. The lift-to-drag ratio at cruise falls from 7.6 to

$$
\frac{C_L}{C_D} = \frac{0.318}{0.0424} = 7.5
$$

With the camera removed the download is smaller, and the trim drag at cruise is 0.0003.

{numref}`fig-trim-drag` shows the trim drag over the whole range of the lift coefficient.

:::{figure} figures/p54-trim-drag.svg
:label: fig-trim-drag
:alt: Plot of the trim drag coefficient, from 0 to 0.0006, against the lift coefficient, from 0 to 1.6. Two curves start together at 0.0005 at zero lift and fall to the right, up to the maximum lift coefficient of 1.4. The upper one, camera on board, has a square at the cruise lift coefficient of 0.318, where it is 0.0004, and it ends at 0.0003. The lower one, camera removed, has a triangle at the cruise, where it is 0.0003, and it ends at 0.00002.
:width: 85%

Computed for the invented survey aircraft: the trim drag coefficient against lift coefficient for the two loadings. It is the drag of the trimmed polar, from [](#eq-trim-polar), less the drag of the clean polar. The trim drag is largest at low lift coefficients, where the download is largest.
:::

For both loadings of the example the trimmed polar lies above the clean one at every lift coefficient up to $C_{L_\text{max}}$, by 0.0005 or less.

The maximum lift-to-drag ratio of the clean polar is $1/(2\sqrt{0.0503 \times 0.0369}) = 11.61$ ([page 5.2](drag-buildup.md)). On the {term}`trimmed polar` it is 11.55 with the camera on board, a loss of about 0.5%, and 11.58 with the camera removed. It is reached at $C_L = 0.86$, the same value as on the clean polar. The performance calculations of the later chapters use the trimmed polar of the loading that is flown.

The airfoil sets most of this cost. At zero lift the download is $C_{m_0}/V_H$:

$$
C_L^{T} = \frac{-0.080}{0.541} = -0.148
$$

An airfoil with more camber has a larger pitching moment. The section with the highest lift in the airfoil table of [page 5.1](wing-design.md) has $C_{m_0} = -0.271$. With that section on the same aircraft, the tail lift coefficient at cruise is

$$
C_L^{T} = \frac{-0.271 + 0.318 \times (0.27 - 0.25)}{0.541} = -0.489
$$

That is 3.6 times the download of the example. The trim drag grows with the square of the tail load: [](#eq-trim-polar) gives 0.0051, more than ten times the 0.0004 of the example.

Read [](#eq-trim-polar) as a first estimate. It takes the downwash from the simple relation of page 5.3 and uses one assumed efficiency for the tail. In the example the tail lift coefficient at $C_{L_\text{max}}$ is $(-0.080 + 1.4 \times (0.27 - 0.25))/0.541 = -0.096$ with the camera on board and −0.018 with the camera removed. The tail pushes down over the whole range. The download would reach zero at $C_{L_\text{max}}$ with the center of gravity at $0.25 + 0.080/1.4 = 0.307$. Aft of that point the tail lifts. In the example the trim drag stays zero or positive there, to four decimals. With a lower Oswald efficiency the equation can give a slightly negative trim drag when the tail lifts. Take that as the limit of a first estimate.

:::{admonition} Your RFP
:class: rfp

The RFP asks the aircraft to carry at least 1 payload cube of 520 g. Assignment A5B uses the methods of this page.

- Which of your loadings has the most forward center of gravity, and where is it on the mean aerodynamic chord?
- At that loading and at your maximum lift coefficient, how much elevator does the trim take, and how much travel is left?
- What is the pitching moment coefficient of your airfoil? What tail download does it need at your cruise speed?
- At which incidences are your wing and your tail mounted? What elevator angle follows at your cruise speed?
- How much does trimming lower your maximum lift-to-drag ratio, and for which loading is the loss larger?
:::

:::{important} Summary
- Trim is two conditions, zero pitching moment and the lift coefficient of the speed. They give the angle of attack and the elevator angle.
- The camber of the airfoil, the two incidences, and the center of gravity set the elevator angle at each speed. The elevator has to trim the forward center of gravity at the maximum lift coefficient with travel left.
- The tail load changes the drag in three ways: more induced drag on the wing, induced drag on the tail, and a tail force tilted by the downwash. For a tail that pushes down the sum is small, and it grows with the square of the tail load.
:::

:::{exercise} For discussion
:label: ex-trim

1. The center of gravity of an aircraft moves forward by 0.05 of the mean aerodynamic chord. What happens to the elevator angle at the maximum lift coefficient, and what happens to the trim drag at cruise?
2. A team mounts its tail with the leading edge 2° down. Which way does the line of {numref}`fig-trim-envelope` move? At which end of the speed range does the elevator gain travel, and at which end does it lose travel?
3. Two airfoils give the same maximum lift coefficient. One has twice the pitching moment coefficient of the other. Name two things that change on the aircraft with the first one.
4. With the elevator neutral, the example trims at 26.4 m/s. What would the pilot of this aircraft do with the pitch trim of the transmitter for a cruise at 20 m/s?
:::

## References

- McCormick, B. W. (1995). *Aerodynamics, Aeronautics, and Flight Mechanics* (2nd ed.). Wiley. Chapter 3.
- Munk, M. M. (1923). *The minimum induced drag of aerofoils* (NACA Report No. 121). National Advisory Committee for Aeronautics.
- Nelson, R. C. (1998). *Flight Stability and Automatic Control* (2nd ed.). McGraw-Hill. Chapter 2.

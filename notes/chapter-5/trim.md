---
title: "5.4 Trim and trim drag"
short_title: 5.4 Trim
---

A statically stable aircraft returns to the angle of attack where its net pitching moment vanishes ([page 5.3](static-stability.md)). For steady flight across the entire speed range from stall to maximum speed, that equilibrium angle must match the lift coefficient required by airspeed, which is the role of the elevator. This page determines the trim elevator deflection across the flight envelope, verifies elevator travel margins, and quantifies the drag penalty of trimming.

:::{note} Key takeaways
- Longitudinal trim requires zero pitching moment about the center of gravity at the lift coefficient dictated by airspeed; together these two conditions solve for angle of attack and elevator deflection.
- For a fixed horizontal stabilizer, trim elevator deflection at any speed is fixed by airfoil camber, wing and tail incidence angles, and center-of-gravity position.
- The forward center of gravity at maximum lift coefficient demands the largest up-elevator deflection and sizes the elevator.
- Balancing tail downloads introduce trim drag that grows sharply with airfoil camber; performance estimates should use the trimmed drag polar.
:::

## The trim condition

In steady, level flight, aerodynamic lift balances weight and net pitching moment about the center of gravity equals zero:

:::{math}
:label: eq-trim-condition
C_M = 0 \qquad\text{and}\qquad C_L = \frac{W/S}{q}
:::

where $q = \tfrac{1}{2}\rho V^2$ is dynamic pressure; slower airspeeds demand higher lift coefficients.

:::{prf:definition} Trim
:label: def-trim

An aircraft is {term}`trimmed <Trim>` in pitch when net pitching moment about its center of gravity is zero at the lift coefficient required for the flight condition, with control surfaces held fixed.
:::

Two unknowns satisfy these two equilibrium equations: angle of attack $\alpha$ and {term}`elevator` deflection $\delta_e$. This page follows standard flight-mechanics sign conventions ({numref}`fig-trim-elevator-sign`):

- Angle of attack $\alpha$ is measured from the freestream velocity to the fuselage reference line, positive nose up.
- Pitching moment coefficient $C_M$ is positive nose up.
- Elevator deflection $\delta_e$ is positive trailing edge down. Positive deflection increases tail lift, creating a nose-down pitching moment; a nose-up moment requires negative deflection (trailing edge up).

All angles enter the equations in radians, while prose and plots report them in degrees.

:::{figure} figures/p54-elevator-sign.svg
:label: fig-trim-elevator-sign
:alt: Side view of a symmetric tail section, with an open arrow for the airflow coming from the left. The rear part of the section, the elevator, is hatched and turned about a hinge so that its trailing edge points down, and the angle between the chord line of the tail and the chord line of the elevator is marked as the elevator angle delta e, positive trailing edge down. An arrow that points up from the fixed part is labeled added tail lift. One dimension spans the whole section, the chord of the tail section c, and a second one spans the elevator from the hinge to its trailing edge, the elevator chord c f.
:width: 85%

Elevator sign convention schematic. Deflecting the hinged trailing edge downward (positive $\delta_e$) increases tail lift and pitches the nose down; shown with chord fraction $c_f/c = 0.30$ deflected 15°.
:::

## Lift and moment of the whole aircraft

In the linear regime below stall, aircraft lift and pitching moment vary linearly with angle of attack and elevator deflection (Nelson, 1998):

:::{math}
:label: eq-trim-lines
\begin{aligned}
C_L &= C_{L_0} + C_{L_\alpha}\,\alpha + C_{L_{\delta_e}}\,\delta_e \\
C_M &= C_{M_0} + C_{M_\alpha}\,\alpha + C_{M_{\delta_e}}\,\delta_e
\end{aligned}
:::

Each expression contains three coefficients: the zero-angle-of-attack value (elevator neutral), the angle-of-attack slope, and the elevator control derivative.

**Angle-of-attack slopes.** These come directly from [page 5.3](static-stability.md), where wing {term}`downwash` reduces the angle-of-attack change experienced by the tail by the factor $1 - d\varepsilon/d\alpha$:

$$
\begin{aligned}
C_{L_\alpha} &= C_{L_\alpha}^{W} + \frac{S_t}{S}\,C_{L_\alpha}^{T}\left(1 - \frac{d\varepsilon}{d\alpha}\right) \\
C_{M_\alpha} &= C_{L_\alpha}\left(\bar x_\text{cg} - \bar x_\text{ac}\right) - C_{L_\alpha}^{T}\left(1 - \frac{d\varepsilon}{d\alpha}\right) V_H
\end{aligned}
$$

**Zero-angle-of-attack terms.** A cambered airfoil has a negative zero-lift angle $\alpha_0 = -C_{l_0}/C_{l_\alpha}$. Mounted at wing {term}`incidence` $i_w$ relative to the fuselage reference line ({numref}`fig-trim-incidences`), the wing produces the following lift at $\alpha = 0$:

$$
C_{L_0}^{W} = C_{L_\alpha}^{W}\left(i_w - \alpha_0\right)
$$

:::{figure} figures/p54-incidences.svg
:label: fig-trim-incidences
:alt: Side view of a fuselage with a wing section and a smaller tail section, and an open arrow for the airflow coming from the lower left. A dash-dot line along the fuselage is its reference line. The chord line of the wing is tilted leading edge up from the reference line by the wing incidence i w, and the chord line of the tail by the tail incidence i t. The angle of attack alpha is marked ahead of the nose, between the direction of the airflow and the reference line.
:width: 80%

Wing and tail incidence sign conventions (exaggerated for clarity). Incidence is measured from the fuselage reference line to each surface's chord line, positive leading edge up; angle of attack is measured from the oncoming airflow to the same reference line.
:::

That wing lift creates a zero-alpha downwash angle $\varepsilon_0 = \kappa\,C_{L_0}^{W}/(\pi\,\text{AR})$ at the tail (with $\kappa$ from page 5.3). Mounted at tail incidence $i_t$, the horizontal tail generates

$$
C_{L_0}^{T} = C_{L_\alpha}^{T}\left(i_t - \varepsilon_0\right)
$$

Combining wing and tail contributions yields the aircraft zero-angle-of-attack coefficients:

:::{math}
:label: eq-trim-zero
\begin{aligned}
C_{L_0} &= C_{L_0}^{W} + \frac{S_t}{S}\,C_{L_0}^{T} \\
C_{M_0} &= C_{m_0} + C_{L_0}\left(\bar x_\text{cg} - \bar x_\text{ac}\right) - C_{L_0}^{T}\,V_H
\end{aligned}
:::

Here lowercase $C_{m_0}$ is the airfoil zero-lift pitching moment coefficient about the aerodynamic center from [page 5.1](wing-design.md) (negative for positively cambered sections).

Both $C_{L_0}$ and $C_{M_0}$ are fixed by airfoil camber, mounting incidences, and CG location. Once a fixed stabilizer is built, trim elevator angle at every speed is determined automatically; if you want the elevator near neutral in cruise, select the tail incidence now and specify it on the fabrication drawings.

(control-effectiveness)=
## The elevator and its effectiveness

Deflecting an elevator modifies the effective camber of the horizontal tail, producing the same lift change as rotating the entire stabilizer by a fraction $\tau$ of the elevator angle.

:::{prf:definition} Control effectiveness
:label: def-control-effectiveness

The {term}`control effectiveness` $\tau$ of a hinged control surface is the equivalent change in whole-surface angle of attack per unit control deflection. It ranges from 0 (no effect) to 1 (an all-moving surface).
:::

For a hinged surface of chord $c_f$ on a lifting surface of total chord $c$,

:::{math}
:label: eq-trim-tau
\tau = 0.85\left[1 - \frac{\theta_f - \sin\theta_f}{\pi}\right]
\qquad\text{with}\qquad
\cos\theta_f = 2\,\frac{c_f}{c} - 1
:::

The bracketed term is the thin-airfoil theory result for a plain flap with $\theta_f$ in radians (McCormick, 1995), while the empirical factor 0.85 accounts for viscous losses from the thickened aft boundary layer and hinge-gap leakage. As {numref}`fig-trim-effectiveness` illustrates, modest chord fractions already deliver most of the available effectiveness, with diminishing returns at larger ratios. The same equation applies to the rudder and ailerons on [page 5.5](control-surfaces.md).

:::{figure} figures/p54-effectiveness.svg
:label: fig-trim-effectiveness
:alt: Plot of the control effectiveness tau, from 0 to 1, against the chord of the control surface over the chord of the section, from 0 to 0.5. Two curves start at zero, rise steeply and then flatten. The upper one, thin airfoil theory, reaches 0.82 at a chord fraction of 0.5, and the lower one, with the factor 0.85, reaches 0.70. A point on the lower curve marks the elevator of the example, at a chord fraction of 0.30 and an effectiveness of 0.562.
:width: 85%

Control effectiveness versus control-surface chord fraction from [](#eq-trim-tau). At $c_f/c = 0.30$, the sample elevator achieves $\tau = 0.562$, with progressively smaller gains from larger chord fractions.
:::

The elevator lift increment acts through the tail moment arm to produce the longitudinal control derivatives:

:::{math}
:label: eq-trim-elevator
\begin{aligned}
C_{L_{\delta_e}} &= \frac{S_t}{S}\,C_{L_\alpha}^{T}\,\tau_e \\
C_{M_{\delta_e}} &= C_{L_\alpha}^{T}\,\tau_e\left[\frac{S_t}{S}\left(\bar x_\text{cg} - \bar x_\text{ac}\right) - V_H\right]
\end{aligned}
:::

Because the first term inside the bracket is negligible compared with $V_H$, elevator pitch authority is closely approximated by $-V_H\,C_{L_\alpha}^{T}\,\tau_e$; increasing $V_H$ boosts both static stability and pitch control power.

## Solving for the trim angles

Substituting $C_M = 0$ and the required lift coefficient $C_L$ into [](#eq-trim-lines) gives two linear equations in $\alpha$ and $\delta_e$, with the closed-form solution

:::{math}
:label: eq-trim-solution
\begin{aligned}
\alpha_\text{trim} &= \frac{C_{M_0}\,C_{L_{\delta_e}} + C_{M_{\delta_e}}\left(C_L - C_{L_0}\right)}{\Delta} \\
\delta_{e,\text{trim}} &= -\,\frac{C_{M_0}\,C_{L_\alpha} + C_{M_\alpha}\left(C_L - C_{L_0}\right)}{\Delta} \\
\Delta &= C_{L_\alpha}\,C_{M_{\delta_e}} - C_{L_{\delta_e}}\,C_{M_\alpha}
\end{aligned}
:::

### Example: the survey aircraft at cruise

This section solves for cruise trim of the [example aircraft](../chapter-1/needs-and-conops.md#example-aircraft) at 24 m/s with the camera installed (the forward CG loading). {numref}`tbl-trim-inputs` gathers the parameters carried forward from pages 5.1 through 5.3 together with the assumed incidence and elevator parameters.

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

**Step 1: elevator effectiveness.** From [](#eq-trim-tau), $\cos\theta_f = 2 \times 0.30 - 1 = -0.40$, giving $\theta_f = 1.982$ rad and $\sin\theta_f = 0.917$. Thin-airfoil theory alone yields $1 - (1.982 - 0.917)/\pi = 0.661$; applying the 0.85 viscous factor gives

$$
\tau_e = 0.85\left[1 - \frac{1.982 - 0.917}{\pi}\right] = 0.562
$$

**Step 2: zero-angle-of-attack coefficients.** The airfoil zero-lift angle is $\alpha_0 = -0.43/6.29 = -0.0684$ rad (−3.92°). With zero wing incidence, wing lift at $\alpha = 0$ is

$$
C_{L_0}^{W} = 4.78 \times \left[0 - (-0.0684)\right] = 0.327
$$

The resulting downwash at the tail is

$$
\varepsilon_0 = \frac{2 \times 0.327}{\pi \times 6.5} = 0.0320\ \text{rad}
$$

or 1.83°. With zero tail incidence, the tail sees a negative local angle of attack and generates a download:

$$
C_{L_0}^{T} = 3.88 \times (0 - 0.0320) = -0.124
$$

Evaluating [](#eq-trim-zero) for the complete aircraft gives

$$
C_{L_0} = 0.327 + 0.22 \times (-0.124) = 0.300
$$

$$
C_{M_0} = -0.080 + 0.300 \times (0.27 - 0.25) - (-0.124) \times 0.541 = -0.0069
$$

**Step 3: slopes and control derivatives.** The angle-of-attack slopes are

$$
C_{L_\alpha} = 4.78 + 0.22 \times 3.88 \times (1 - 0.468) = 5.23
$$

$$
C_{M_\alpha} = 5.23 \times (0.27 - 0.25) - 3.88 \times (1 - 0.468) \times 0.541 = -1.012
$$

and [](#eq-trim-elevator) gives the elevator derivatives:

$$
C_{L_{\delta_e}} = 0.22 \times 3.88 \times 0.562 = 0.480
$$

$$
C_{M_{\delta_e}} = 3.88 \times 0.562 \times \left[0.22 \times (0.27 - 0.25) - 0.541\right] = -1.170
$$

{numref}`tbl-trim-coefficients` summarizes all six coefficients.

:::{table} Lift and pitching moment of the invented survey aircraft with the camera on board, about its center of gravity. The slopes are per radian.
:label: tbl-trim-coefficients

| Part of [](#eq-trim-lines) | Lift | Pitching moment |
| --- | ---: | ---: |
| Value at zero angle of attack, elevator neutral | 0.300 | −0.0069 |
| Slope with the angle of attack | 5.23 | −1.012 |
| Change with the elevator angle | 0.480 | −1.170 |

:::

**Step 4: trim angles.** At the cruise lift coefficient of 0.318 ([page 5.2](drag-buildup.md)), [](#eq-trim-solution) gives

$$
\Delta = 5.23 \times (-1.170) - 0.480 \times (-1.012) = -5.633
$$

$$
\alpha_\text{trim} = \frac{(-0.0069)(0.480) + (-1.170)(0.318 - 0.300)}{-5.633} = 0.00433\ \text{rad}
$$

$$
\delta_{e,\text{trim}} = -\,\frac{(-0.0069)(5.23) + (-1.012)(0.318 - 0.300)}{-5.633} = -0.00964\ \text{rad}
$$

In cruise, the fuselage flies 0.25° nose up with the elevator deflected −0.55° (slightly trailing edge up).

That near-neutral cruise deflection is specific to this example's parameters. Setting $\delta_e = 0$ in [](#eq-trim-solution) gives the neutral-elevator trim lift coefficient:

$$
C_L = 0.300 - \frac{(-0.0069)(5.23)}{-1.012} = 0.264
$$

With wing loading 112.3 N/m² and air density 1.225 kg/m³, this corresponds to an airspeed of

$$
V = \sqrt{\frac{2 \times 112.3}{1.225 \times 0.264}} = 26.4\ \text{m/s}
$$

Because cruise is slightly slower than 26.4 m/s, it requires a small amount of up elevator. Changing the airfoil or stabilizer incidence shifts this neutral-trim speed; each degree of tail incidence replaces $1/0.562 = 1.78$ degrees of elevator deflection across the entire speed range.

## The trim envelope

You must verify elevator authority across the full speed range and every loading condition. {numref}`fig-trim-envelope` sweeps [](#eq-trim-solution) from $C_L = 0$ to $C_{L_\text{max}} = 1.4$ for both loading states.

:::{figure} figures/p54-trim-envelope.svg
:label: fig-trim-envelope
:alt: Plot of the elevator angle to trim, from minus 30 to plus 20 degrees, against the lift coefficient, from 0 to 1.6. Two straight lines start together at plus 2.7 degrees at zero lift and fall to the right: the steeper one, camera on board, ends in a square at minus 11.69 degrees at the maximum lift coefficient of 1.4, and the other, camera removed, ends in a triangle at minus 9.45 degrees. A second square on the steeper line marks the cruise, at minus 0.55 degrees. Horizontal lines mark the travel limits at 25 degrees up and 15 degrees down, and an arrow at the maximum lift coefficient shows 13.3 degrees left between the steeper line and the up limit.
:width: 85%

Trim elevator deflection versus lift coefficient for both loadings of the sample survey aircraft (camera on board, CG at 0.27; camera removed, CG at 0.30). The forward CG at $C_{L_\text{max}}$ requires the largest up-elevator deflection, leaving 13.3° of travel in reserve.
:::

Three features of {numref}`fig-trim-envelope` are worth noting:

- **Linear slope.** Required elevator deflection changes linearly with $C_L$, at 10.3° per unit $C_L$ with the camera installed and 8.7° per unit $C_L$ with the camera removed. A more forward CG increases {term}`static margin` and demands more elevator per unit speed change.
- **Common zero-lift intercept.** At zero lift, CG location produces no moment arm, so both loadings converge at 2.7° of down elevator.
- **Sizing condition at forward CG and $C_{L_\text{max}}$.** Substituting $C_L = 1.4$ with the coefficients from {numref}`tbl-trim-coefficients` gives

$$
\delta_{e,\text{trim}} = -\,\frac{(-0.0069)(5.23) + (-1.012)(1.4 - 0.300)}{-5.633} = -0.2040\ \text{rad}
$$

or −11.69°, leaving $25 - 11.69 = 13.3$ degrees of the 25° up-elevator limit unused (with the camera removed, the same point requires −9.45°).

This low-speed, forward-CG case sizes the elevator. Just before touchdown, the aircraft flies near $C_{L_\text{max}}$ at high angle of attack and low airspeed; if the elevator hits its mechanical stop before the wing reaches $C_{L_\text{max}}$, the pilot cannot slow to the planned stall speed and must land faster than intended. (Takeoff rotation is a separate ground-roll sizing case evaluated on [page 5.3](static-stability.md).)

Always preserve a travel margin in reserve, because elevator effectiveness drops off nonlinearly at large deflections and the pilot needs extra authority for gust recovery.

Elevator authority also establishes a forward CG limit: shifting the CG forward increases the up-elevator deflection required at $C_{L_\text{max}}$. For the sample aircraft, full 25° up-elevator travel is exhausted at $\bar x_\text{cg} = 0.09$, and reserving 5° (leaving 20° usable) places the limit at 0.16. On the scissor plot of [page 5.3](static-stability.md), takeoff rotation placed the forward CG limit at 0.04; here elevator travel is the more restrictive forward limit, though the forward loading at 0.27 remains safely aft of both.

If trim travel is insufficient, four design adjustments are available:

- Increase elevator chord fraction, noting the diminishing returns in {numref}`fig-trim-effectiveness`.
- Increase horizontal tail area or tail arm to raise $V_H$ (recheck static margin, since this also shifts the {term}`neutral point` aft).
- Shift the forward CG limit aft.
- Set negative tail incidence (leading edge down), which shifts every point in {numref}`fig-trim-envelope` toward down elevator by a constant offset (recheck the high-speed end to ensure down-elevator travel remains sufficient).

## The trim diagram

Eliminating $\alpha$ from [](#eq-trim-lines) expresses the same trim equilibrium in the $C_M$-versus-$C_L$ format of [page 5.3](static-stability.md). At any fixed elevator deflection, pitching moment varies linearly with lift coefficient at slope

$$
\frac{dC_M}{dC_L} = \frac{C_{M_\alpha}}{C_{L_\alpha}} = \frac{-1.012}{5.23} = -0.193
$$

matching the negative of the static margin (0.193) for the camera-installed loading. Varying elevator deflection generates a family of parallel lines ({numref}`fig-trim-diagram`), each intersecting $C_M = 0$ at its corresponding trim lift coefficient.

:::{figure} figures/p54-trim-diagram.svg
:label: fig-trim-diagram
:alt: Plot of the pitching moment coefficient, from minus 0.3 to plus 0.3, against the lift coefficient, from 0 to 1.6. Four parallel straight lines fall to the right, one for each elevator angle: plus 2 degrees, 0 degrees, minus 4 degrees, and minus 8 degrees, and more up elevator moves the line up. Squares mark where each line crosses zero moment: at lift coefficients of 0.07, 0.26, 0.65, and 1.04. The line of 0 degrees starts at a moment coefficient of plus 0.051 at zero lift, and a vertical line marks the maximum lift coefficient of 1.4.
:width: 85%

Trim diagram for the sample survey aircraft (camera on board) across four elevator deflections. Deflecting the elevator translates the line vertically without changing its slope, shifting the zero-moment trim lift coefficient.
:::

For the neutral-elevator line ($\delta_e = 0$), the zero-lift intercept is

$$
C_M = -0.0069 - \frac{(-1.012)(0.300)}{5.23} = 0.051
$$

As required on page 5.3 for stable trim at positive lift, this intercept is positive (nose up), and the line crosses zero at $C_L = 0.264$. Additional up elevator shifts the line upward, trimming the aircraft at a higher lift coefficient and lower airspeed.

## Trim drag

Maintaining pitch equilibrium alters total aircraft drag. Writing moment balance directly in terms of wing and tail lift for a symmetric tail section gives the required tail lift coefficient:

:::{math}
:label: eq-trim-tail-lift
C_L^{T} = \frac{C_{m_0} + C_L\left(\bar x_\text{cg} - \bar x_\text{ac}\right)}{V_H}
:::

A negative value indicates a tail download, required whenever wing camber produces a negative $C_{m_0}$. When the CG lies aft of the aerodynamic center, wing lift creates a nose-up moment that partially offsets camber moment and reduces the download as $C_L$ rises. Setting the numerator to zero shows where the tail carries no load. With a negative $C_{m_0}$, the tail pushes down whenever

$$
\bar x_\text{cg} < \bar x_\text{ac} - \frac{C_{m_0}}{C_L}
$$

At cruise, that boundary is at $0.25 + 0.080/0.318 = 0.50$, behind the neutral point. The tail of a stable aircraft with this airfoil pushes down in cruise at every allowed center of gravity.

The incidence of the tail does not appear in [](#eq-trim-tail-lift). The balance of moments fixes the force of the tail, and the incidence sets only how much of that force comes from the angle of the stabilizer and how much from the {term}`elevator`. A different incidence changes the elevator angle in cruise, but this model gives the same trim drag at every incidence. A real tail with a deflected elevator has somewhat more profile drag than one with the elevator in line, so a tail incidence that puts the elevator near neutral in cruise is still a good choice. To reduce the trim drag itself, move the center of gravity or choose an airfoil with a smaller $C_{m_0}$.

To support both aircraft weight and any tail download, the main wing must generate

:::{math}
:label: eq-trim-wing-lift
C_L^{W} = C_L - \frac{S_t}{S}\,C_L^{T}
:::

Tail balancing loads modify total drag through three mechanisms:

- **Extra wing induced drag:** carrying the tail download raises wing lift from $C_L$ to $C_L^{W}$, increasing wing induced drag from $k\,C_L^2$ to $k\left(C_L^{W}\right)^2$.
- **Tail induced drag:** the horizontal tail incurs induced drag proportional to $(C_L^{T})^2$.
- **Downwash tilt of tail lift:** because the tail operates in airflow deflected downward by $\varepsilon$, its lift vector (normal to the local flow) tilts by $\varepsilon$. A downward tail force tilts forward, producing a small thrust component, whereas an upward tail force tilts aft and adds drag.

Summing all contributions gives the trimmed drag polar:

:::{math}
:label: eq-trim-polar
C_D = C_{D_0} + k\left(C_L^{W}\right)^2 + \frac{S_t}{S}\,\frac{\left(C_L^{T}\right)^2}{\pi\,e_t\,\text{AR}_t} + \frac{S_t}{S}\,C_L^{T}\,\varepsilon
\qquad\text{with}\qquad
\varepsilon = \frac{\kappa\,C_L^{W}}{\pi\,\text{AR}}
:::

Here $k$ is the wing induced drag factor from [page 5.2](drag-buildup.md) (often written $K$), $e_t$ and $\text{AR}_t$ are tail Oswald efficiency and aspect ratio, and $\varepsilon$ is the far-field downwash angle at the tail, evaluated with $\kappa = 2$ regardless of the $\kappa$ used in stability estimates.

For a tail download, the final term is negative (thrust-like) and in this example cancels nearly all of the wing's extra induced drag. This follows from Munk's stagger theorem (Munk, 1923), which states that total induced drag of a multi-surface lifting system is independent of longitudinal spacing. The residual trim drag depends largely on aircraft Oswald efficiency: because the sample aircraft uses a high $e$, its trim drag is very small, whereas a lower Oswald efficiency increases trim drag.

:::{prf:definition} Trim drag
:label: def-trim-drag

{term}`Trim drag` is the difference between the drag coefficient of the trimmed aircraft and that of the {term}`clean polar` at the same lift coefficient.
:::

**Cruise example (camera on board).** At $C_L = 0.318$, the required tail and wing lift coefficients are

$$
C_L^{T} = \frac{-0.080 + 0.318 \times (0.27 - 0.25)}{0.541} = -0.136
$$

$$
C_L^{W} = 0.318 - 0.22 \times (-0.136) = 0.348
$$

The tail generates a download, forcing the wing to carry $C_L^{W} = 0.348$ instead of 0.318. The local downwash angle at the tail is

$$
\varepsilon = \frac{2 \times 0.348}{\pi \times 6.5} = 0.0341\ \text{rad}
$$

or 1.95°. Wing induced drag rises to

$$
k\left(C_L^{W}\right)^2 = 0.0503 \times {0.348}^{2} = 0.00609
$$

compared with the clean-polar induced drag

$$
k\,C_L^2 = 0.0503 \times {0.318}^{2} = 0.00509
$$

an increment of

$$
0.00609 - 0.00509 = 0.00100
$$

Assuming a tail Oswald efficiency of $e_t = 0.75$ for $\text{AR}_t = 4$, tail induced drag is

$$
\frac{0.22 \times (-0.136)^{2}}{\pi \times 0.75 \times 4} = 0.00043
$$

while the forward tilt of the tail download contributes

$$
\frac{S_t}{S}\,C_L^{T}\,\varepsilon = 0.22 \times (-0.136) \times 0.0341 = -0.00102
$$

essentially canceling the 0.00100 penalty on the wing. Adding $C_{D_0} = 0.0369$ from page 5.2 gives

$$
C_D = 0.0369 + 0.00609 + 0.00043 - 0.00102 = 0.0424
$$

Compared with the clean-polar value of 0.0420, cruise trim drag is

$$
\Delta C_D = 0.0424 - 0.0420 = 0.0004
$$

just 4 drag counts, or roughly 1% of total drag. Cruise lift-to-drag ratio decreases slightly from 7.6 to

$$
\frac{C_L}{C_D} = \frac{0.318}{0.0424} = 7.5
$$

With the camera removed, the smaller tail download reduces cruise trim drag to 0.0003.

{numref}`fig-trim-drag` plots trim drag across the full lift-coefficient range.

:::{figure} figures/p54-trim-drag.svg
:label: fig-trim-drag
:alt: Plot of the trim drag coefficient, from 0 to 0.0006, against the lift coefficient, from 0 to 1.6. Two curves start together at 0.0005 at zero lift and fall to the right, up to the maximum lift coefficient of 1.4. The upper one, camera on board, has a square at the cruise lift coefficient of 0.318, where it is 0.0004, and it ends at 0.0003. The lower one, camera removed, has a triangle at the cruise, where it is 0.0003, and it ends at 0.00002.
:width: 85%

Trim drag coefficient versus lift coefficient for both loadings of the sample survey aircraft, computed as the difference between [](#eq-trim-polar) and the clean polar. Trim drag peaks at low lift coefficients where tail download is largest.
:::

Across the entire flight envelope up to $C_{L_\text{max}}$, the trimmed polar exceeds the clean polar by no more than 0.0005 for either loading.

Clean maximum lift-to-drag ratio is $1/(2\sqrt{0.0503 \times 0.0369}) = 11.61$ ([page 5.2](drag-buildup.md)). On the {term}`trimmed polar`, $(L/D)_\text{max}$ drops to 11.55 with the camera on board (about a 0.5% penalty) and 11.58 with the camera removed, still occurring at $C_L = 0.86$. Subsequent performance calculations should always use the trimmed polar for the active flight loading.

Airfoil camber drives most of this penalty. At zero lift, the required tail lift coefficient is $C_{m_0}/V_H$:

$$
C_L^{T} = \frac{-0.080}{0.541} = -0.148
$$

A heavily cambered section carries a far larger pitching moment. Using the highest-lift airfoil from [page 5.1](wing-design.md) ($C_{m_0} = -0.271$) on the same airframe raises cruise tail download to

$$
C_L^{T} = \frac{-0.271 + 0.318 \times (0.27 - 0.25)}{0.541} = -0.489
$$

which is 3.6 times larger. Because tail induced drag scales with the square of tail lift, [](#eq-trim-polar) gives a cruise trim drag of 0.0051, more than ten times the 0.0004 penalty of SD7062.

Treat [](#eq-trim-polar) as a preliminary estimate, since it relies on the simplified downwash model of page 5.3 and an assumed tail Oswald efficiency. In the sample aircraft, tail lift coefficient at $C_{L_\text{max}}$ is $(-0.080 + 1.4 \times (0.27 - 0.25))/0.541 = -0.096$ with the camera installed and −0.018 with the camera removed, so the tail produces a download throughout the envelope. Tail load would vanish at $C_{L_\text{max}}$ for $\bar x_\text{cg} = 0.25 + 0.080/1.4 = 0.307$, becoming an upload aft of that station. While trim drag remains nonnegative to four decimals here, using a lower wing Oswald efficiency can yield a slightly negative trim drag when the tail carries positive lift, reflecting the approximation limits of this model.

:::{admonition} Your RFP
:class: rfp

The RFP requires carrying at least 1 payload cube of 520 g. Assignment A5B applies the methods on this page.

- Which loading condition gives your most forward center of gravity, and where does it sit along the mean aerodynamic chord?
- At that forward CG and maximum lift coefficient, how much up-elevator deflection is required to trim, and how much travel remains in reserve?
- What is your airfoil's zero-lift pitching moment coefficient, and what tail download does it require in cruise?
- What wing and tail incidence angles have you specified, and what cruise elevator deflection results?
- By how much does trimming reduce your maximum lift-to-drag ratio, and which loading incurs the larger loss?
:::

:::{important} Summary
- Pitch trim imposes two conditions, $C_M = 0$ and $C_L = (W/S)/q$, solved simultaneously for trim angle of attack and elevator deflection.
- Airfoil camber, wing and tail incidences, and CG position determine trim elevator angle across the speed range; the forward-CG, $C_{L_\text{max}}$ condition sizes elevator travel.
- Tail trim loads alter total drag via extra wing induced drag, tail induced drag, and downwash tilt of the tail force; total trim drag is modest for moderate-camber wings but grows rapidly with strong camber.
:::

:::{exercise} For discussion
:label: ex-trim

1. If an aircraft's center of gravity shifts forward by 0.05 of the mean aerodynamic chord, how do up-elevator deflection at $C_{L_\text{max}}$ and trim drag at cruise change?
2. A team mounts its horizontal stabilizer with the leading edge 2° down (negative $i_t$). Which direction does the trim line in {numref}`fig-trim-envelope` shift, at which end of the speed envelope does elevator travel margin increase, and at which end does it decrease?
3. Two airfoils achieve identical maximum lift coefficients, but one has twice the zero-lift pitching moment of the other. Name two design or performance penalties incurred by choosing the higher-moment section.
4. With neutral elevator, the sample aircraft trims at 26.4 m/s. Which way must the pilot adjust transmitter pitch trim to cruise hands-off at 20 m/s?
:::

## References

- McCormick, B. W. (1995). *Aerodynamics, Aeronautics, and Flight Mechanics* (2nd ed.). Wiley. Chapter 3.
- Munk, M. M. (1923). *The minimum induced drag of aerofoils* (NACA Report No. 121). National Advisory Committee for Aeronautics.
- Nelson, R. C. (1998). *Flight Stability and Automatic Control* (2nd ed.). McGraw-Hill. Chapter 2.

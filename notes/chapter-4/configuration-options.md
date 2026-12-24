---
title: "4.2 Configuration options"
short_title: 4.2 Configuration options
---

Each row of a morphological chart requires viable options. This page reviews five primary layout choices for a small fixed-wing electric aircraft operating from a field: wing position, fuselage layout, tail arrangement, propeller placement, and landing gear. For each option, the page summarizes the main advantages and drawbacks following Raymer (2018) and Gudmundsson (2014).

:::{note} Key takeaways
- Each configuration decision has a handful of standard options, and every option involves trade-offs.
- The advantages and drawbacks listed here are general tendencies; the comparison on [page 4.3](selecting-a-concept.md) and later analysis confirm or overturn them for your specific aircraft.
- Configuration choices are coupled: selecting an option in one row can rule out options in other rows.
:::

## Wing position

The vertical position of the wing on the fuselage sets where the wing spar passes through the fuselage and where the landing gear can attach. The schematics show front views.

::::{grid} 1 3 3 3

:::{card}
:header: High wing
![Front view of a small aircraft with the wing across the top of the fuselage and the main wheels on legs from the fuselage.](figures/p42-wing-high.svg)

Advantages: Keeps the wing clear of the ground. In a sideslip, crossflow around the fuselage creates an upward velocity component over the windward wing root, producing a restoring roll moment equivalent to a few degrees of dihedral. A one-piece wing can mount on top of the fuselage and detach easily for transport.

Drawbacks: The landing gear must attach to the fuselage, limiting wheel track width. The wing also obstructs top-mounted fuselage access hatches.
:::

:::{card}
:header: Mid wing
![Front view of a small aircraft with the wing through the middle of the fuselage.](figures/p42-wing-mid.svg)

Advantages: Produces the lowest wing-fuselage interference drag.

Drawbacks: The main spar passes directly through the center of the fuselage where the payload and battery typically sit, so the wing is usually built in two halves with a spar joiner.
:::

:::{card}
:header: Low wing
![Front view of a small aircraft with the wing across the bottom of the fuselage, the wing tips higher than the wing root, and the main wheels on short legs under the wing.](figures/p42-wing-low.svg)

Advantages: Main landing gear can attach directly to the wing structure with shorter struts and a wider wheel track. The upper fuselage remains unobstructed for an access hatch.

Drawbacks: Fuselage crossflow in a sideslip is destabilizing in roll, so the wing requires more dihedral (wingtips raised above the root). Low ground clearance also exposes the wing to damage during rough landings.
:::

::::

## Fuselage layout

The fuselage houses the payload and supports the tail at a suitable moment arm behind the wing. The four layouts differ primarily in how they support the tail. The schematics show top views, nose to the left, with propellers omitted.

::::{grid} 1 2 2 4

:::{card}
:header: Single fuselage
![View from above of an aircraft with one fuselage from the nose to a conventional tail.](figures/p42-body-single.svg)

Advantages: Straightforward to build and provides a stiff tail support. The battery can be shifted longitudinally along the fuselage to adjust the center of gravity.

Drawbacks: Adds more wetted area and structural weight aft of the wing than a boom layout.
:::

:::{card}
:header: Pod and boom
![View from above of an aircraft with a short pod at the wing and a thin boom from the pod to the tail.](figures/p42-body-pod-boom.svg)

Advantages: Reduces wetted area and aft structural weight. The boom is an inexpensive, easily replaced tube.

Drawbacks: Heavy components must fit inside the short pod, leaving less room to shift the center of gravity. A slender boom can bend and twist under tail loads.
:::

:::{card}
:header: Twin boom
![View from above of an aircraft with a short pod at the wing and two booms from the wing to a tail between two fins.](figures/p42-body-twin-boom.svg)

Advantages: Leaves the space behind the pod clear for a pusher propeller, while the booms and tail shield the propeller from the ground and handling hazards.

Drawbacks: Requires two booms, additional joints, and more parts. The wing structure must carry the tail loads.
:::

:::{card}
:header: Flying wing
![View from above of a swept wing with a small center body, fins at the wing tips, and no fuselage and no tail.](figures/p42-body-flying-wing.svg)

Advantages: Fewest components, minimal wetted area, and a compact, durable airframe.

Drawbacks: Pitch trim requires reflexed trailing edges, which reduces maximum lift coefficient and demands more wing area for a given stall speed. The allowable center-of-gravity range is narrow, and internal payload volume is limited.
:::

::::

## Tail

The tail provides pitch and yaw stability and carries the elevator and rudder. The schematics show rear views of each configuration.

::::{grid} 1 2 2 4

:::{card}
:header: Conventional
![Tail seen from behind: a horizontal tail at the end of the fuselage and one fin above it.](figures/p42-tail-low.svg)

Advantages: Lightest tail structure. Behind a nose-mounted tractor propeller, the tail sits in the propeller slipstream and retains control authority at low airspeeds.

Drawbacks: The horizontal tail sits low, where it can encounter the wing wake and has limited ground clearance.
:::

:::{card}
:header: T-tail
![Tail seen from behind: one fin with the horizontal tail on top of it.](figures/p42-tail-t.svg)

Advantages: Places the horizontal tail well clear of the ground and above the normal wing wake.

Drawbacks: The vertical fin must carry horizontal tail loads, increasing structural weight. Because the tail sits outside the propeller slipstream, low-speed control authority is reduced. At high angles of attack, a stalled wing wake can blanket the horizontal tail and degrade pitch control.
:::

:::{card}
:header: V-tail
![Tail seen from behind: two surfaces that form a V above the end of the fuselage.](figures/p42-tail-v.svg)

Advantages: Uses two surfaces instead of three, reducing the number of joints, and keeps both surfaces clear of the ground.

Drawbacks: Each surface acts as both elevator and rudder, requiring control mixing. Achieving the same stability requires roughly the same total area as a conventional tail, so weight savings are small.
:::

:::{card}
:header: H-tail
![Tail seen from behind: a horizontal tail between the ends of two booms, with a fin at each end.](figures/p42-tail-h.svg)

Advantages: Replaces a single tall fin with two shorter fins, reducing overall storage height. On a twin-boom airframe it ties the boom ends together; on a single fuselage the fins mount at the horizontal tail tips.

Drawbacks: Adds more parts and structural joints than a single vertical fin.
:::

::::

An inverted V-tail, with two surfaces angling downward from twin booms, is also common on uncrewed aircraft.

## Propeller position

Propeller placement determines which surfaces sit in the slipstream, what lies ahead of the disk, and where the motor mass sits. The schematics show top views, nose to the left.

::::{grid} 1 3 3 3

:::{card}
:header: Tractor
![View from above of an aircraft with a single fuselage and a propeller on the nose.](figures/p42-prop-tractor.svg)

Advantages: Operates in undisturbed freestream air, making it efficient and relatively quiet. Placing the motor at the nose helps shift the center of gravity forward, and the slipstream over the tail enhances low-speed control authority.

Drawbacks: The fuselage sits in the high-velocity slipstream, increasing drag. The nose is occupied, preventing a forward-looking camera mount, and the propeller is vulnerable in a nose-over.
:::

:::{card}
:header: Pusher
![View from above of an aircraft with a short pod, a propeller behind the pod, and two booms from the wing to the tail, one on each side of the propeller.](figures/p42-prop-pusher.svg)

Advantages: Leaves the nose unobstructed for a camera or sensor, and keeps the forward fuselage in undisturbed airflow.

Drawbacks: Operates in the wake of the wing and pod, increasing noise and slightly reducing propulsive efficiency. Mounting the motor behind the wing shifts the center of gravity aft, structure is needed to carry the tail around the propeller, and ground clearance decreases during takeoff rotation.
:::

:::{card}
:header: Two on the wing
![View from above of an aircraft with a single fuselage and two propellers, one ahead of each side of the wing.](figures/p42-prop-twin.svg)

Advantages: Keeps the nose clear, adds blown lift over the wing at low speeds, and allows smaller propeller diameters with greater ground clearance.

Drawbacks: Requires two motors, two speed controllers, and extra wiring, adding weight and cost. An engine-out condition produces asymmetric thrust.
:::

::::

## Landing gear

The landing gear governs ground attitude, directional stability on the ground, steering, and propeller clearance. The schematics show side views on the ground, nose to the left.

::::{grid} 1 3 3 3

:::{card}
:header: Tricycle
![Side view of an aircraft standing level on a nose wheel and main wheels under the wing. A quartered circle marks the center of gravity, just ahead of the main wheels.](figures/p42-gear-tricycle.svg)

Advantages: With the center of gravity ahead of the main wheels, the aircraft is directionally stable on the ground and tends to track straight. It sits level and steers predictably.

Drawbacks: The nose leg absorbs high loads on rough surfaces and is heavy for its size. The main wheels must sit close behind the center of gravity so the elevator can rotate the nose for takeoff.
:::

:::{card}
:header: Tail-dragger
![Side view of an aircraft standing nose-up on main wheels under the front of the wing and a small tail wheel. A quartered circle marks the center of gravity, behind the main wheels.](figures/p42-gear-taildragger.svg)

Advantages: Lightest wheeled gear configuration. The nose-high ground attitude gives generous propeller clearance.

Drawbacks: With the center of gravity behind the main wheels, any ground swerve tends to diverge. Soft or rough turf can also cause the aircraft to nose over.
:::

:::{card}
:header: No landing gear
![Side view of an aircraft with no wheels, lying on its belly on the ground with its propeller stopped.](figures/p42-gear-none.svg)

Advantages: Lowest weight and drag, with no gear struts to break. The aircraft launches by hand or from a rail and lands on its belly.

Drawbacks: Depends on a human launcher or launch rail, and the belly and propeller absorb landing impact.
:::

::::

:::{admonition} Your RFP
:class: rfp

The RFP requires takeoff from a paved runway, with all ground contact points airborne within 25 m of the start line, and landing on a soft field of packed dirt (which may be wet) with grass up to 10 cm tall.

- What does the RFP takeoff requirement imply for your landing gear?
- How do the paved runway and soft-field landing affect each landing gear option in your chart?
- For each concept, which components will drag through the grass during landing?
:::

## How the choices depend on each other

Rows of a morphological chart are rarely independent. Three examples illustrate this coupling:

- A pusher propeller behind a pod requires structure to carry the tail past the disk: a low single boom, twin booms flanking the propeller, or a tailless flying wing.
- A flying wing eliminates the tail row and heavily constrains the fuselage layout.
- Wing vertical position dictates where the main landing gear attaches, which in turn sets the wheel track width.

When comparing concepts, evaluate every claimed advantage against a specific requirement; a benefit that serves no requirement carries no weight.

:::{admonition} Your RFP
:class: rfp

The RFP limits wingspan to 150 cm within a storage volume of 75 cm by 75 cm by 150 cm. Assembly from storage to flight-ready (excluding battery and payload) must take less than 5 minutes, and installing and securing the payload and battery must take less than 2 minutes. Each payload cube measures 50.8 mm on a side with a mass of 520 g.

- Which configuration choices determine whether and where your aircraft disassembles, and how many structural joints it needs?
- Where does the payload fit in each fuselage layout, and how can it be loaded within the allowed time?
- Which configuration options are constrained by the wingspan limit?
:::

:::{important} Summary
- Wing position, fuselage layout, tail arrangement, propeller placement, and landing gear each offer several standard options; selecting one per row defines a configuration.
- Every option carries both advantages and drawbacks. Document both for each candidate concept.
- Check every combination for compatibility, since an option in one row can preclude options in others.
:::

:::{exercise} For discussion
:label: ex-configuration-options

1. A team wants both a forward-looking nose camera and a quiet propeller. Which propeller placements on this page provide the first, which provide the second, and which provide both?
2. Why does a tail-dragger tend to diverge in a ground swerve while a tricycle gear tends to track straight?
3. A flying wing has the same weight and stall speed as an aircraft with a conventional tail. Which of the two needs more wing area, and why?
:::

## References

- Gudmundsson, S. (2014). *General Aviation Aircraft Design: Applied Methods and Procedures*. Butterworth-Heinemann. Chapter 4.
- Raymer, D. P. (2018). *Aircraft Design: A Conceptual Approach* (6th ed.). American Institute of Aeronautics and Astronautics. Chapters 4, 10, and 11.

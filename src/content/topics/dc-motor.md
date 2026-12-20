---
title: "The d.c. motor"
slug: dc-motor
canonical_syllabus: igcse-0625
chapter: electricity-magnetism
syllabi:
  - { code: "0625", section: "4.5", verified: true }
  - { code: "Edexcel", section: "6c", verified: false }
  - { code: "9702", section: "20.2", verified: true }
sim: dc-motor
sim_params: "i=2&b=0.3&n=50"
summary: "Open up a d.c. motor in 3D: watch the forces on the coil, see the split-ring commutator swap the current, and find out what makes it turn faster."
status: live
seeing: "The current in the two long sides of the coil flows in opposite directions, so the magnetic field pushes one side up and the other down. That pair of forces turns the coil. When the coil is vertical the forces point along it and give no turning effect, so the split ring swaps the current at exactly that moment and the coil keeps turning the same way."
try_this:
  - "Press **Play** and watch the torque graph. Where is the coil when the torque is biggest, and where is it when the torque drops to zero?"
  - "Press **How the split ring works**. Watch half A and half B: which brush does each touch, and what happens to the current in side A each time the coil passes vertical?"
  - "Press **Reverse current**, then **Swap magnets**. Predict which way the coil turns each time before you look."
  - "Set the current to 1 A, the field to 0.10 T and the turns to 10. Why doesn't it start? Change one slider at a time until it does."
exam_question:
  stem: "A d.c. motor has a coil that rotates between the poles of a magnet. Explain why a split-ring commutator is needed to keep the coil rotating in the same direction."
  marks: 3
  paper: "Paper 4"
  mark_scheme:
    - "The split ring reverses the current in the coil every half turn"
    - "It does this when the coil is vertical / perpendicular to the field"
    - "So the forces on each side of the coil keep turning it in the same direction (without it the coil would turn back and forth)"
common_mistake:
  wrong: "The coil stops when it is vertical because there is no force on it."
  why: "The forces are still there: the field and the current haven't changed. They just point along the coil instead of across it, so they have no turning effect. The coil's momentum carries it past this point."
questions:
  - level: easy
    stem: "State three ways to make a d.c. motor turn faster."
    marks: 3
    mark_scheme:
      - "Increase the current"
      - "Use a stronger magnetic field / stronger magnets"
      - "Increase the number of turns on the coil"
  - level: easy
    stem: "State two ways to reverse the direction in which a d.c. motor turns."
    marks: 2
    mark_scheme:
      - "Reverse the current (swap the connections to the supply)"
      - "Reverse the magnetic field (swap the magnets round)"
  - level: medium
    stem: "Explain why the coil of a d.c. motor turns when there is a current in it."
    marks: 3
    mark_scheme:
      - "The current in the coil is in a magnetic field, so there is a force on each side of the coil"
      - "The currents in the two sides are in opposite directions, so the forces are in opposite directions"
      - "The two forces turn the coil (they form a couple / produce a turning effect about the axle)"
  - level: medium
    stem: "Explain the job of the carbon brushes in a d.c. motor."
    marks: 2
    mark_scheme:
      - "They press against the split ring and connect the rotating coil to the supply"
      - "They let the coil keep turning without the wires getting twisted"
  - level: exam
    syllabus: "9702 only"
    stem: "A wire 5.0 cm long carries a current of 2.0 A at right angles to a uniform magnetic field of flux density 0.30 T. Calculate the force on the wire."
    marks: 2
    mark_scheme:
      - "F = BIL sin θ = 0.30 × 2.0 × 0.050 × sin 90°"
      - "F = 0.030 N"
  - level: exam
    syllabus: "9702 only"
    stem: "The wire in the previous question is one side of a coil with 50 turns, so the force on each side is 50 times bigger. Each side is 2.0 cm from the axle. Calculate the maximum torque on the coil."
    marks: 3
    mark_scheme:
      - "Force on each side = 50 × 0.030 = 1.5 N"
      - "Torque from each side = 1.5 × 0.020 = 0.030 N m"
      - "Total torque (two sides) = 0.060 N m"
past_papers:
  - { paper: "TODO", session: "TODO", question: "TODO", url: "", verified: false }
definitions:
  - { term: "Motor effect", definition: "A current-carrying conductor in a magnetic field feels a force, unless it lies parallel to the field." }
  - { term: "Fleming's left-hand rule", definition: "First finger: field (N to S). Second finger: current (+ to −). Thumb: the direction of the force (motion)." }
  - { term: "Split-ring commutator", definition: "A ring cut into two halves that turns with the coil. It reverses the current in the coil every half turn so the coil keeps turning the same way." }
  - { term: "Carbon brushes", definition: "Fixed contacts that press on the split ring and connect the turning coil to the supply." }
  - { term: "Turning effect (torque)", definition: "The moment of a force about the axle. In a motor it is biggest when the coil is parallel to the field and zero when the coil is perpendicular to it." }
  - { term: "Magnetic flux density (B)", definition: "The strength of a magnetic field. Unit: tesla (T). (9702)" }
equations:
  - { eq: "F = BIL", meaning: "Force on a wire at right angles to the field", syllabus: "9702" }
  - { eq: "F = BIL sin θ", meaning: "θ is the angle between the wire and the field", syllabus: "9702" }
  - { eq: "moment = force × perpendicular distance", meaning: "Turning effect of the force on each side of the coil" }
faq:
  - { q: "Why does the coil not stop when it is vertical?", a: "There is no turning effect at that instant, but the coil is already moving, so it keeps going past. The split ring swaps the current at that point, and the forces then turn it the same way again." }
  - { q: "What would happen without the split ring?", a: "The coil would turn until it was vertical, overshoot, then be pushed back. It would rock back and forth and settle, instead of spinning." }
  - { q: "Why is the force on the coil sides vertical in the simulator?", a: "The force is always at right angles to both the current and the field. Here the field runs left to right and the current runs along the coil sides, so the force is up or down whatever angle the coil is at." }
related: [half-life, momentum, lenzs-law]
notes_pdf: null
---

## The big idea

A wire carrying a current in a magnetic field feels a **force**. In a motor, the two long sides of the coil carry current in **opposite directions**, so one side is pushed up and the other is pushed down. Together they turn the coil about the axle.

## Which way is the force?

Use **Fleming's left-hand rule**:

| Finger | Points along |
|---|---|
| First finger | Field (N to S) |
| Second finger | Current (+ to −) |
| Thumb | Force (motion) |

Reverse either the current or the field and the force reverses. Reverse both and nothing changes.

## Why the split ring matters

Every half turn, when the coil is vertical, the split ring swaps which brush each end of the coil touches. That reverses the current in the coil, so the side that is now on the left is always pushed the same way. Without it, the coil would rock back and forth instead of spinning.

## Exam checklist

- Name the parts: **coil**, **magnets**, **split-ring commutator**, **carbon brushes**, **axle**.
- Faster motor: **more current**, **stronger field**, **more turns**.
- Reverse the motor: reverse the **current** or the **field**, not both.
- Turning effect is **biggest when the coil is horizontal** (parallel to the field) and **zero when it is vertical**.

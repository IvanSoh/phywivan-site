---
title: "Momentum: collisions on an air track"
slug: momentum
canonical_syllabus: igcse-0625
chapter: motion-forces-energy
syllabi:
  - { code: "0625", section: "1.6", verified: true }
  - { code: "Edexcel", section: "1c", verified: true }
  - { code: "9702", section: "3.3", verified: true }
sim: air-track
summary: "Crash two gliders on a 3D air track, or push them apart, and check that total momentum never changes."
status: live
seeing: "Each glider’s momentum is its mass multiplied by its velocity. In a collision the gliders push on each other with equal and opposite forces for the same time, so whatever momentum one loses, the other gains. The total stays the same whether they bounce, stick or push apart."
try_this:
  - "Give both gliders the same mass, with B at rest, and choose Elastic. What happens to A?"
  - "Choose Stick together. Use the momentum equation to predict the final velocity, then check it."
  - "Choose Explosion with masses of 1.0 kg and 2.0 kg. How do the two speeds compare?"
  - "Which quantity changes in the sticky collision: total momentum or total kinetic energy?"
exam_question:
  stem: "A 2.0 kg trolley moving at 3.0 m/s collides with a stationary 1.0 kg trolley. They stick together. Calculate their velocity just after the collision."
  marks: 3
  paper: "Paper 4"
  mark_scheme:
    - "Momentum before = 2.0 × 3.0 = 6.0 kg m/s"
    - "6.0 = (2.0 + 1.0) × v"
    - "v = 2.0 m/s in the original direction"
common_mistake:
  wrong: "Momentum is lost when objects stick together."
  why: "Total momentum is conserved in every collision with no outside force. It is kinetic energy that decreases when objects stick together."
questions:
  - level: easy
    stem: "Calculate the momentum of a 0.15 kg ball moving at 20 m/s."
    marks: 2
    mark_scheme:
      - "0.15 × 20"
      - "= 3.0 kg m/s"
  - level: easy
    stem: "State the principle of conservation of momentum."
    marks: 2
    mark_scheme:
      - "Total momentum before = total momentum after"
      - "If no external force acts on the system"
  - level: medium
    stem: "A resultant force of 12 N acts on a 3.0 kg object for 2.0 s. Calculate the change in its velocity."
    marks: 2
    mark_scheme:
      - "Impulse = 12 × 2.0 = 24 N s"
      - "Δv = 24 ÷ 3.0 = 8.0 m/s"
  - level: exam
    stem: "Explain, using momentum, how a car’s crumple zone reduces the force on a passenger in a crash."
    marks: 3
    mark_scheme:
      - "The change in momentum is the same"
      - "The crumple zone increases the time taken to stop"
      - "Force = change in momentum ÷ time, so the force is smaller"
definitions:
  - { term: "Momentum", definition: "Mass × velocity. A vector. Unit: kg m/s." }
  - { term: "Impulse", definition: "Force × time for which the force acts, equal to the change in momentum. Unit: N s." }
  - { term: "Resultant force", definition: "Change in momentum per unit time." }
equations:
  - { eq: "p = mv", meaning: "Momentum is mass multiplied by velocity" }
  - { eq: "FΔt = Δ(mv)", meaning: "Impulse equals change in momentum" }
  - { eq: "F = Δp ÷ Δt", meaning: "Resultant force is the rate of change of momentum" }
faq:
  - { q: "Why do I need plus and minus signs?", a: "Momentum is a vector. Choose one direction as positive, and give anything moving the other way a negative velocity." }
  - { q: "How can an explosion conserve momentum?", a: "Before it, everything is at rest, so the total is zero. Afterwards the two momenta are equal in size and opposite in direction, so they still add to zero." }
related: [motion, energy-stores, moments]
notes_pdf: null
---

## The big idea

**p = mv**. With no outside force, **total momentum before = total momentum after**.

## Method for collision questions

1. Choose a **positive direction**.
2. Write the total momentum **before**.
3. Write the total momentum **after**, with the unknown in it.
4. Set them equal and solve. A negative answer means the other direction.

## Exam checklist

- Impulse **FΔt = change in momentum**.
- Air bags, crumple zones and crash mats **increase the time**, so the force is smaller.
- Stick together: use the **combined mass** after the collision.

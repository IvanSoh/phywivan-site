---
title: "Projectile motion"
slug: projectiles
canonical_syllabus: a-level-9702
chapter: mechanics
syllabi:
  - { code: "9702", section: "2.1", verified: true }
sim: projectile-motion
summary: "Launch a ball, watch its two velocity components, and compare the path with and without air resistance."
status: live
seeing: "Gravity acts downwards only, so it changes the vertical velocity and leaves the horizontal velocity alone. The blue arrow stays the same length throughout. The yellow arrow shrinks to zero at the top and then grows downwards. Together they give a parabola."
try_this:
  - "Launch at 30° and at 60° with the same speed. Compare the ranges."
  - "What is the vertical velocity at the highest point? What is the total velocity there?"
  - "Predict the range for 18 m/s at 45°, then test it."
  - "Turn on air resistance. Is the path still symmetrical?"
exam_question:
  stem: "A ball is kicked from level ground at 18 m/s at 35° to the horizontal. Air resistance is negligible. Calculate the time it is in the air and its horizontal range."
  marks: 4
  paper: "Paper 2"
  mark_scheme:
    - "Vertical component = 18 sin 35° = 10.3 m/s"
    - "t = 2 × 10.3 ÷ 9.81 = 2.1 s"
    - "Horizontal component = 18 cos 35° = 14.7 m/s"
    - "Range = 14.7 × 2.1 = 31 m"
common_mistake:
  wrong: "At the top of its path the ball has zero velocity."
  why: "Only the vertical component is zero. The ball is still moving horizontally at u cos θ, and its acceleration is still 9.81 m/s² downwards."
questions:
  - level: easy
    stem: "State the horizontal and vertical accelerations of a projectile when air resistance is negligible."
    marks: 2
    mark_scheme:
      - "Horizontal: zero"
      - "Vertical: 9.81 m/s² downwards"
  - level: easy
    stem: "A stone is dropped from rest from a height of 20 m. Calculate the time to reach the ground."
    marks: 2
    mark_scheme:
      - "20 = ½ × 9.81 × t²"
      - "t = 2.0 s"
  - level: medium
    stem: "A ball is thrown horizontally at 12 m/s from a cliff 45 m high. Calculate how far from the base of the cliff it lands."
    marks: 3
    mark_scheme:
      - "45 = ½ × 9.81 × t²"
      - "t = 3.03 s"
      - "Distance = 12 × 3.03 = 36 m"
  - level: exam
    stem: "For the ball in the previous question, calculate its speed just before it lands."
    marks: 3
    mark_scheme:
      - "Vertical velocity = 9.81 × 3.03 = 29.7 m/s"
      - "√(12² + 29.7²)"
      - "= 32 m/s"
definitions:
  - { term: "Projectile", definition: "An object moving under gravity alone after it has been launched." }
  - { term: "Acceleration", definition: "Rate of change of velocity." }
equations:
  - { eq: "s = ut + ½at²", meaning: "For constant acceleration" }
  - { eq: "v² = u² + 2as", meaning: "For constant acceleration" }
  - { eq: "range = u cos θ × time", meaning: "Horizontal motion at constant velocity" }
faq:
  - { q: "Which angle gives the greatest range?", a: "45° on level ground with no air resistance. With air resistance the best angle is lower." }
  - { q: "Does a heavier ball travel further?", a: "Not if air resistance is negligible, because every mass has the same acceleration. With air resistance, a heavier ball of the same size is slowed less." }
related: [adding-vectors, motion, electric-deflection]
notes_pdf: null
---

## The big idea

Treat the horizontal and vertical motions **separately**. They share only the **time**.

| | Horizontal | Vertical |
|---|---|---|
| Acceleration | 0 | 9.81 m/s² down |
| Velocity | constant, u cos θ | changes, starts at u sin θ |
| Equation | distance = speed × time | suvat |

## Exam checklist

- Find the **time** from the vertical motion first.
- Choose a **positive direction** and keep to it.
- To find the final speed, **combine** the two components with Pythagoras.

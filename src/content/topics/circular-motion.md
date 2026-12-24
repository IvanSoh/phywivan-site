---
title: "Circular motion and centripetal force"
slug: circular-motion
canonical_syllabus: a-level-9702
chapter: circular-oscillations
syllabi:
  - { code: "9702", section: "12.2", verified: true }
sim: circular-motion
summary: "Whirl a ball on a string, change its speed and radius, then cut the string to see which way it goes."
status: live
seeing: "The speed is constant, but the direction of the velocity is always changing, so the ball is accelerating. The acceleration points to the centre, and so does the force that causes it: the tension in the string. Cut the string and the ball simply carries on along the tangent."
try_this:
  - "Cut the string and watch the path. Does the ball move outwards or along the tangent?"
  - "Double the angular speed. By what factor does the force change?"
  - "Keep ω fixed and double the radius. What happens to the force?"
  - "Calculate the force for the default settings with both formulas."
exam_question:
  stem: "A 0.15 kg ball moves in a horizontal circle of radius 0.60 m, completing 2.0 revolutions each second. Calculate the centripetal force."
  marks: 3
  paper: "Paper 4"
  mark_scheme:
    - "ω = 2π × 2.0 = 12.6 rad/s"
    - "F = mrω² = 0.15 × 0.60 × 12.6²"
    - "= 14 N"
common_mistake:
  wrong: "A centrifugal force throws the ball outwards."
  why: "There is no outward force on the ball. When the string breaks, the inward force disappears and the ball continues in a straight line along the tangent."
questions:
  - level: easy
    stem: "Define the radian."
    marks: 1
    mark_scheme:
      - "The angle at the centre of a circle subtended by an arc equal in length to the radius"
  - level: easy
    stem: "Calculate the angular speed of the minute hand of a clock."
    marks: 2
    mark_scheme:
      - "ω = 2π ÷ 3600"
      - "= 1.7 × 10⁻³ rad/s"
  - level: medium
    stem: "Explain why an object moving in a circle at constant speed is accelerating."
    marks: 2
    mark_scheme:
      - "Its direction is changing, so its velocity is changing"
      - "Acceleration is the rate of change of velocity"
  - level: exam
    stem: "A car of mass 900 kg goes round a flat bend of radius 50 m. The maximum frictional force is 6.0 kN. Calculate the greatest speed at which it can take the bend."
    marks: 3
    mark_scheme:
      - "mv² ÷ r = 6000"
      - "v² = 6000 × 50 ÷ 900"
      - "v = 18 m/s"
definitions:
  - { term: "Radian", definition: "The angle subtended at the centre of a circle by an arc equal in length to the radius." }
  - { term: "Angular speed", definition: "Angle turned through per unit time. Unit: rad/s." }
  - { term: "Centripetal acceleration", definition: "The acceleration of an object moving in a circle, directed towards the centre." }
equations:
  - { eq: "ω = 2π ÷ T", meaning: "Angular speed and period" }
  - { eq: "v = rω", meaning: "Linear and angular speed" }
  - { eq: "a = rω² = v² ÷ r", meaning: "Centripetal acceleration" }
  - { eq: "F = mrω² = mv² ÷ r", meaning: "Centripetal force" }
faq:
  - { q: "Does the centripetal force do any work?", a: "No. It is always at right angles to the velocity, so it changes the direction but not the speed." }
  - { q: "What provides the centripetal force?", a: "Whatever real force acts towards the centre: tension, friction, gravity, a magnetic force or the push of a surface." }
related: [satellites, simple-harmonic-motion, adding-vectors]
notes_pdf: null
---

## The big idea

Moving in a circle needs a **resultant force towards the centre**. It is not a new kind of force, just the name for the resultant of the real forces.

## Method

1. Draw the **real forces** on the object.
2. Find the resultant **towards the centre**.
3. Set it equal to **mv² ÷ r** or **mrω²**.

## Exam checklist

- Work in **radians**: one revolution = 2π rad.
- At the top of a vertical circle, weight points **towards** the centre; at the bottom it points **away**.
- Force and velocity are at **right angles**, so speed is constant.

---
title: "Adding vectors: resultant of two forces"
slug: adding-vectors
canonical_syllabus: a-level-9702
chapter: mechanics
syllabi:
  - { code: "9702", section: "1.4", verified: true }
sim: adding-forces
summary: "Set two forces and the angle between them, and see the resultant and its components drawn to scale."
status: live
seeing: "The red arrow is the resultant: the single force that has the same effect as the other two together. It is the diagonal of the parallelogram. Its size depends on the angle as well as on the two forces, from the sum when they point the same way to the difference when they are opposite."
try_this:
  - "Set 6 N and 8 N at 90°. Check the resultant with Pythagoras."
  - "Keep the sizes fixed and change only the angle. What are the largest and smallest resultants?"
  - "Turn on the components of F₂. Use them to calculate R for an angle of 60°."
  - "Find a setting of F₁, F₂ and angle that gives zero resultant."
exam_question:
  stem: "Forces of 5.0 N and 8.0 N act at a point with an angle of 60° between them. Calculate the magnitude of the resultant force."
  marks: 3
  paper: "Paper 2"
  mark_scheme:
    - "Component of 8.0 N along the 5.0 N force = 8.0 cos 60° = 4.0 N; at right angles = 8.0 sin 60° = 6.93 N"
    - "R = √((5.0 + 4.0)² + 6.93²)"
    - "R = 11 N (11.4 N)"
common_mistake:
  wrong: "5 N and 8 N always add to 13 N."
  why: "Only when they act in the same direction. Vectors must be added with their directions, so the resultant can be anything from 3 N to 13 N."
questions:
  - level: easy
    stem: "State the difference between a scalar and a vector quantity."
    marks: 1
    mark_scheme:
      - "A scalar has magnitude only; a vector has magnitude and direction"
  - level: easy
    stem: "A 20 N force acts at 30° above the horizontal. Calculate its horizontal and vertical components."
    marks: 2
    mark_scheme:
      - "Horizontal = 20 cos 30° = 17 N"
      - "Vertical = 20 sin 30° = 10 N"
  - level: medium
    stem: "A boat heads due north at 4.0 m/s in a current flowing due east at 3.0 m/s. Calculate the size and direction of its resultant velocity."
    marks: 3
    mark_scheme:
      - "√(4.0² + 3.0²) = 5.0 m/s"
      - "tan θ = 3.0 ÷ 4.0"
      - "θ = 37° east of north"
  - level: exam
    stem: "A picture of weight 12 N hangs from two strings, each at 40° to the horizontal. Calculate the tension in each string."
    marks: 3
    mark_scheme:
      - "Vertical equilibrium: 2T sin 40° = 12"
      - "T = 12 ÷ (2 × 0.643)"
      - "T = 9.3 N"
definitions:
  - { term: "Resultant", definition: "The single vector that has the same effect as two or more vectors acting together." }
  - { term: "Component", definition: "The effect of a vector in a particular direction." }
equations:
  - { eq: "Fx = F cos θ", meaning: "Component along the direction θ is measured from" }
  - { eq: "Fy = F sin θ", meaning: "Component at right angles to it" }
faq:
  - { q: "When can I use Pythagoras?", a: "Only when the two vectors are at right angles. Otherwise resolve them into perpendicular components first, or use the cosine rule." }
  - { q: "How do I subtract vectors?", a: "Reverse the direction of the vector you are subtracting, then add it." }
related: [projectiles, circular-motion]
notes_pdf: null
---

## The big idea

Vectors add **with their directions**. Draw them tip to tail, or resolve each one into two components at right angles.

## A reliable method

1. Choose two directions at right angles.
2. Resolve every vector into **F cos θ** and **F sin θ**.
3. Add the components in each direction.
4. **R = √(Rx² + Ry²)** and **tan θ = Ry ÷ Rx**.

## Exam checklist

- Three coplanar forces in equilibrium form a **closed triangle**.
- Measure θ from the direction you want the **cosine** component along.
- Always give a **direction** as well as a size.

---
title: "Charged particles in a uniform electric field"
slug: electric-deflection
canonical_syllabus: a-level-9702
chapter: fields
syllabi:
  - { code: "9702", section: "18.2", verified: true }
sim: electric-deflection
summary: "Fire electrons or protons between two charged plates and control how much the beam bends."
status: live
seeing: "Between the plates the field is the same everywhere, so each particle feels a constant force at right angles to the plates. It speeds up in that direction while its velocity along the plates stays the same. The path is a parabola, just like a ball thrown sideways."
try_this:
  - "Double the p.d. between the plates. What happens to the deflection?"
  - "Raise the accelerating p.d. Why does the beam bend less?"
  - "Swap the electron for a proton. Compare the direction and the size of the deflection."
  - "Move the plates closer together. What happens to the field strength?"
exam_question:
  stem: "Two parallel plates are 2.0 cm apart with a potential difference of 300 V between them. Calculate the field strength and the acceleration of an electron between the plates. e = 1.60 × 10⁻¹⁹ C, mₑ = 9.11 × 10⁻³¹ kg."
  marks: 4
  paper: "Paper 4"
  mark_scheme:
    - "E = V ÷ d = 300 ÷ 0.020"
    - "= 1.5 × 10⁴ V/m"
    - "a = eE ÷ m = 1.60 × 10⁻¹⁹ × 1.5 × 10⁴ ÷ 9.11 × 10⁻³¹"
    - "= 2.6 × 10¹⁵ m/s²"
common_mistake:
  wrong: "The force on the electron is greater near the positive plate."
  why: "In a uniform field the force is the same everywhere between the plates. Field lines that are parallel and evenly spaced show this."
questions:
  - level: easy
    stem: "Define electric field strength."
    marks: 1
    mark_scheme:
      - "Force per unit positive charge"
  - level: easy
    stem: "State the direction of the force on an electron in an electric field."
    marks: 1
    mark_scheme:
      - "Opposite to the direction of the field"
  - level: medium
    stem: "An electron is accelerated from rest through 2000 V. Calculate its final speed."
    marks: 3
    mark_scheme:
      - "eV = ½mv²"
      - "v = √(2 × 1.60 × 10⁻¹⁹ × 2000 ÷ 9.11 × 10⁻³¹)"
      - "= 2.7 × 10⁷ m/s"
  - level: exam
    stem: "A charged oil drop of mass 4.9 × 10⁻¹⁵ kg is held stationary between plates by a vertical field of 1.5 × 10⁵ V/m. Calculate the charge on the drop."
    marks: 3
    mark_scheme:
      - "qE = mg"
      - "q = 4.9 × 10⁻¹⁵ × 9.81 ÷ 1.5 × 10⁵"
      - "= 3.2 × 10⁻¹⁹ C"
definitions:
  - { term: "Electric field strength", definition: "Force per unit positive charge acting on a stationary point charge. Unit: N/C or V/m." }
  - { term: "Uniform electric field", definition: "A field with the same strength and direction at every point." }
equations:
  - { eq: "E = F ÷ q", meaning: "Definition of electric field strength" }
  - { eq: "E = ΔV ÷ Δd", meaning: "Uniform field between parallel plates" }
  - { eq: "qV = ½mv²", meaning: "Charge accelerated from rest through a p.d. V" }
faq:
  - { q: "Why can gravity be ignored?", a: "For an electron in a typical field, the electric force is more than 10¹⁰ times its weight." }
  - { q: "How is this like projectile motion?", a: "A constant force acts in one direction only. Replace g with qE ÷ m and the same equations work." }
related: [projectiles, capacitor-discharge]
notes_pdf: null
---

## The big idea

A uniform field gives a **constant force**, **F = qE**. A particle entering at right angles follows a **parabola**.

## Solving a deflection question

1. Field: **E = V ÷ d**.
2. Acceleration: **a = qE ÷ m**.
3. Time between the plates: **t = L ÷ v**.
4. Sideways shift: **y = ½at²**.

## Exam checklist

- Field lines go from **positive to negative**.
- Electrons move **against** the field direction.
- After the plates there is no force, so the path is a **straight line**.

---
title: "Upthrust and Archimedes’ principle"
slug: upthrust
canonical_syllabus: a-level-9702
chapter: mechanics
syllabi:
  - { code: "9702", section: "4.3", verified: true }
sim: upthrust-lab
summary: "Lower a metal cylinder into a liquid and watch the newton meter reading fall as the upthrust grows."
status: live
seeing: "The liquid pushes up on the bottom face harder than it pushes down on the top face, because pressure increases with depth. The difference is the upthrust. While the cylinder is going under, the upthrust grows. Once it is fully submerged, the difference in pressure stays the same."
try_this:
  - "Lower the cylinder 1 cm at a time. Is the upthrust proportional to the depth submerged?"
  - "Go deeper than 10 cm. Why does the reading stop changing?"
  - "Swap water for oil at the same depth. What happens to the newton meter?"
  - "Use the two pressures at 12 cm and the area of 20 cm² to calculate the upthrust yourself."
exam_question:
  stem: "A solid cube of side 0.050 m is fully submerged in oil of density 850 kg/m³. Calculate the upthrust on the cube."
  marks: 3
  paper: "Paper 2"
  mark_scheme:
    - "Volume = 0.050³ = 1.25 × 10⁻⁴ m³"
    - "F = ρgV = 850 × 9.81 × 1.25 × 10⁻⁴"
    - "= 1.0 N (1.04 N)"
common_mistake:
  wrong: "Upthrust gets bigger the deeper you go."
  why: "Only until the object is fully submerged. After that the pressures on the top and bottom faces rise by the same amount, so the upthrust stays constant."
questions:
  - level: easy
    stem: "State the origin of the upthrust on an object in a fluid."
    marks: 2
    mark_scheme:
      - "Pressure increases with depth"
      - "so the upward force on the lower surface is greater than the downward force on the upper surface"
  - level: easy
    stem: "Calculate the change in pressure over a depth of 3.0 m in water of density 1000 kg/m³."
    marks: 2
    mark_scheme:
      - "Δp = ρgΔh = 1000 × 9.81 × 3.0"
      - "= 2.9 × 10⁴ Pa"
  - level: medium
    stem: "A stone weighs 8.0 N in air and appears to weigh 5.0 N when fully submerged in water of density 1000 kg/m³. Calculate the volume of the stone."
    marks: 3
    mark_scheme:
      - "Upthrust = 3.0 N"
      - "V = 3.0 ÷ (1000 × 9.81)"
      - "= 3.1 × 10⁻⁴ m³"
  - level: exam
    stem: "A block of density 600 kg/m³ floats in water of density 1000 kg/m³. Determine the fraction of its volume that is submerged."
    marks: 3
    mark_scheme:
      - "Floating: weight = upthrust"
      - "600 g V = 1000 g V(submerged)"
      - "Fraction = 0.60"
definitions:
  - { term: "Upthrust", definition: "The upward force exerted by a fluid on an object, caused by the difference in pressure between its lower and upper surfaces." }
  - { term: "Archimedes’ principle", definition: "The upthrust on an object equals the weight of fluid it displaces." }
equations:
  - { eq: "Δp = ρgΔh", meaning: "Difference in pressure between two depths" }
  - { eq: "F = ρgV", meaning: "Upthrust, where ρ is the density of the fluid and V the volume submerged" }
faq:
  - { q: "Which density do I use?", a: "The density of the fluid, not the object. The volume is the part of the object that is under the surface." }
  - { q: "Why does a steel ship float?", a: "Its shape encloses a large volume of air, so it can displace a weight of water equal to its own weight before it is fully under." }
related: [liquid-pressure, density]
notes_pdf: null
---

## The big idea

Pressure in a fluid increases with depth: **Δp = ρgΔh**. That makes the push on the bottom of an object bigger than the push on the top. The difference is the **upthrust**, **F = ρgV**.

## Deriving F = ρgV

1. Force on the bottom minus force on the top = Δp × A.
2. Δp = ρgΔh, where Δh is the height of the object.
3. So F = ρgΔh × A = **ρgV**.

## Exam checklist

- ρ is the density of the **fluid**.
- Floating: **upthrust = weight**.
- Hanging and submerged: **tension + upthrust = weight**.

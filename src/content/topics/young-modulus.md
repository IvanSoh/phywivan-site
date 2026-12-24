---
title: "Stress, strain and Young modulus"
slug: young-modulus
canonical_syllabus: a-level-9702
chapter: mechanics
syllabi:
  - { code: "9702", section: "6.1", verified: true }
sim: young-modulus
summary: "Load steel, copper and aluminium wires, plot stress against strain, and take one past its elastic limit."
status: live
seeing: "At first the graph is a straight line: stress is proportional to strain, and the gradient is the Young modulus. Beyond the elastic limit the wire stretches much more easily and does not fully recover. If you then remove the load, it returns along a line parallel to the first part."
try_this:
  - "Find the Young modulus of steel and of copper from the graph. Which is stiffer?"
  - "Use a thicker steel wire with the same load. Does the extension change? Does the Young modulus?"
  - "Take copper past its elastic limit, then reduce the load. What extension is left?"
  - "How does doubling the diameter affect the stress for the same load?"
exam_question:
  stem: "A steel wire of length 2.5 m and cross-sectional area 1.2 × 10⁻⁷ m² is stretched by a 30 N load. The Young modulus of steel is 2.0 × 10¹¹ Pa. Calculate the extension."
  marks: 3
  paper: "Paper 2"
  mark_scheme:
    - "E = FL ÷ (Ax), so x = FL ÷ (AE)"
    - "x = 30 × 2.5 ÷ (1.2 × 10⁻⁷ × 2.0 × 10¹¹)"
    - "= 3.1 × 10⁻³ m"
common_mistake:
  wrong: "A thicker wire has a bigger Young modulus."
  why: "The Young modulus is a property of the material, not of the wire. A thicker wire stretches less because the stress in it is smaller."
questions:
  - level: easy
    stem: "Define stress and strain."
    marks: 2
    mark_scheme:
      - "Stress = force ÷ cross-sectional area"
      - "Strain = extension ÷ original length"
  - level: easy
    stem: "State the unit of strain."
    marks: 1
    mark_scheme:
      - "None: it is a ratio of two lengths"
  - level: medium
    stem: "A wire of diameter 0.50 mm carries a load of 40 N. Calculate the stress."
    marks: 2
    mark_scheme:
      - "A = π(0.25 × 10⁻³)² = 1.96 × 10⁻⁷ m²"
      - "Stress = 40 ÷ 1.96 × 10⁻⁷ = 2.0 × 10⁸ Pa"
  - level: exam
    stem: "A spring obeys Hooke’s law and extends by 4.0 cm under a load of 6.0 N. Calculate the elastic potential energy stored."
    marks: 2
    mark_scheme:
      - "E = ½Fx = ½ × 6.0 × 0.040"
      - "= 0.12 J"
definitions:
  - { term: "Stress", definition: "Force per unit cross-sectional area. Unit: Pa." }
  - { term: "Strain", definition: "Extension per unit original length. No unit." }
  - { term: "Young modulus", definition: "Stress ÷ strain, for a material that has not passed its limit of proportionality." }
  - { term: "Elastic deformation", definition: "Deformation that disappears when the load is removed." }
  - { term: "Plastic deformation", definition: "Deformation that remains after the load is removed." }
equations:
  - { eq: "σ = F ÷ A", meaning: "Stress" }
  - { eq: "ε = x ÷ L", meaning: "Strain" }
  - { eq: "E = σ ÷ ε = FL ÷ (Ax)", meaning: "Young modulus" }
  - { eq: "Eₚ = ½Fx = ½kx²", meaning: "Elastic potential energy, up to the limit of proportionality" }
faq:
  - { q: "Why use a long, thin wire in the experiment?", a: "A long, thin wire gives a larger extension for the same load, which reduces the percentage uncertainty in measuring it." }
  - { q: "Are the elastic limit and the limit of proportionality the same?", a: "No, though they are often close. The limit of proportionality is where the line stops being straight. The elastic limit is where the deformation stops being reversible." }
related: [power-efficiency, electric-current]
notes_pdf: null
---

## The big idea

**Stress** and **strain** take out the effect of the size of the wire, so **E = stress ÷ strain** depends only on the **material**.

## Reading a stress–strain graph

- Straight part: **gradient = Young modulus**.
- Curved part: **plastic** deformation has begun.
- Unloading line: **parallel** to the first part.

## Exam checklist

- Convert mm² to m²: multiply by **10⁻⁶**.
- Use the **radius**, not the diameter, in A = πr².
- Area under a **force–extension** graph = work done.

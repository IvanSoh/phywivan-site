---
title: "Ultrasound scanning"
slug: ultrasound
canonical_syllabus: a-level-9702
chapter: medical-astronomy
syllabi:
  - { code: "9702", section: "24.1", verified: true }
sim: ultrasound-scan
summary: "Send an ultrasound pulse through fat, muscle and bone, and use the echoes to measure depth."
status: live
seeing: "Part of the pulse reflects wherever the acoustic impedance changes. Fat and muscle are similar, so their boundary gives a weak echo. Muscle and bone are very different, so that echo is strong. The time for each echo to return tells you how deep the boundary is."
try_this:
  - "Take the gel away. What happens to the pulse?"
  - "Use the time of the first echo to calculate the thickness of the fat."
  - "Which boundary gives the stronger echo? Link this to the values of Z."
  - "Make the muscle thicker. Which echo moves on the graph?"
exam_question:
  stem: "The specific acoustic impedance of muscle is 1.70 × 10⁶ kg m⁻² s⁻¹ and of bone is 6.4 × 10⁶ kg m⁻² s⁻¹. Calculate the fraction of the ultrasound intensity reflected at a boundary between them."
  marks: 2
  paper: "Paper 4"
  mark_scheme:
    - "(6.4 − 1.70)² ÷ (6.4 + 1.70)²"
    - "= 0.34"
common_mistake:
  wrong: "Depth = speed × time."
  why: "The pulse travels to the boundary and back, so the depth is speed × time ÷ 2."
questions:
  - level: easy
    stem: "Define specific acoustic impedance."
    marks: 1
    mark_scheme:
      - "Density of the medium × speed of sound in it"
  - level: easy
    stem: "Explain why gel is used between the probe and the skin."
    marks: 2
    mark_scheme:
      - "Air and skin have very different acoustic impedances, so almost all the ultrasound would be reflected"
      - "Gel has an impedance close to that of skin, so most is transmitted"
  - level: medium
    stem: "An echo returns 52 µs after a pulse is sent into tissue in which the speed of sound is 1540 m/s. Calculate the depth of the boundary."
    marks: 2
    mark_scheme:
      - "1540 × 52 × 10⁻⁶ ÷ 2"
      - "= 0.040 m"
  - level: exam
    stem: "Outline how a piezoelectric transducer both produces and detects ultrasound."
    marks: 4
    mark_scheme:
      - "An alternating p.d. across the crystal makes it change shape and vibrate"
      - "At resonance, with a frequency above 20 kHz, it emits ultrasound"
      - "Returning ultrasound makes the crystal vibrate"
      - "This produces an alternating e.m.f. across the crystal"
definitions:
  - { term: "Specific acoustic impedance", definition: "Z = ρc, the product of the density of a medium and the speed of sound in it." }
  - { term: "Intensity reflection coefficient", definition: "The ratio of reflected intensity to incident intensity at a boundary." }
  - { term: "Piezoelectric effect", definition: "A p.d. appears across a crystal when it is deformed, and the crystal changes shape when a p.d. is applied." }
equations:
  - { eq: "Z = ρc", meaning: "Specific acoustic impedance" }
  - { eq: "Iᵣ ÷ I₀ = (Z₁ − Z₂)² ÷ (Z₁ + Z₂)²", meaning: "Fraction of intensity reflected at a boundary" }
  - { eq: "I = I₀ e^(−µx)", meaning: "Attenuation of ultrasound in matter" }
faq:
  - { q: "Why use high frequencies?", a: "A higher frequency means a shorter wavelength, which shows smaller details. But it is absorbed more, so it does not reach as deep." }
  - { q: "Why is ultrasound used for unborn babies?", a: "It is non-ionising, so it does not carry the cell-damage risk of X-rays." }
related: [sound, wave-properties]
notes_pdf: null
---

## The big idea

Ultrasound **reflects at boundaries** between materials with different **acoustic impedance**. The **time** gives the depth and the **strength** tells you about the materials.

## How much is reflected?

- Similar Z values: **little** reflection, most goes through.
- Very different Z values: **almost all** reflects.

## Exam checklist

- Depth = **ct ÷ 2**.
- Gel **matches impedances** and removes the air gap.
- Pulses, not a continuous wave, so that echoes can be **timed**.

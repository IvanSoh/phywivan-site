---
title: "Refraction and total internal reflection"
slug: refraction
canonical_syllabus: igcse-0625
chapter: waves
syllabi:
  - { code: "0625", section: "3.2.2", verified: true }
  - { code: "Edexcel", section: "3d", verified: true }
sim: light-block
summary: "Aim a laser into a semicircular block in 3D, find the critical angle, and see total internal reflection begin."
status: live
seeing: "The ray travels from the block into air, where it speeds up and bends away from the normal. As you increase the angle of incidence, the refracted ray gets closer to the flat face. At the critical angle it runs along the face. Beyond that, all of the light reflects back inside."
try_this:
  - "Set the angle to 0°. Does the ray bend?"
  - "For glass, increase the angle slowly until the refracted ray disappears. What is the critical angle?"
  - "Change to diamond. Is the critical angle bigger or smaller than for glass?"
  - "Use sin c = 1 ÷ n to check the critical angle for water."
exam_question:
  stem: "The refractive index of a type of glass is 1.52. Calculate the critical angle for light travelling from this glass into air."
  marks: 2
  paper: "Paper 4"
  mark_scheme:
    - "sin c = 1 ÷ 1.52 = 0.658"
    - "c = 41°"
common_mistake:
  wrong: "Total internal reflection can happen whenever light hits a boundary at a large angle."
  why: "The light must also be travelling from the denser medium (such as glass) towards the less dense one (such as air). Light going from air into glass always enters the glass."
questions:
  - level: easy
    stem: "State the law of reflection."
    marks: 1
    mark_scheme:
      - "Angle of incidence = angle of reflection"
  - level: easy
    stem: "A ray passes from air into glass at an angle to the normal. State which way it bends."
    marks: 1
    mark_scheme:
      - "Towards the normal"
  - level: medium
    stem: "Light enters a block from air at an angle of incidence of 40°. The angle of refraction is 25°. Calculate the refractive index."
    marks: 2
    mark_scheme:
      - "n = sin 40° ÷ sin 25°"
      - "= 1.5 (1.52)"
  - level: exam
    stem: "State the two conditions needed for total internal reflection, and give one use of it."
    marks: 3
    mark_scheme:
      - "Light travels from a more dense to a less dense medium"
      - "Angle of incidence is greater than the critical angle"
      - "Optical fibres (or endoscopes, prism periscopes)"
definitions:
  - { term: "Refractive index", definition: "The ratio of the speeds of a wave in two different regions." }
  - { term: "Critical angle", definition: "The angle of incidence in the denser medium for which the angle of refraction is 90°." }
  - { term: "Total internal reflection", definition: "When all the light is reflected at a boundary, because the angle of incidence is greater than the critical angle." }
equations:
  - { eq: "n = sin i ÷ sin r", meaning: "For light going from air into a medium" }
  - { eq: "n = 1 ÷ sin c", meaning: "Refractive index and critical angle" }
faq:
  - { q: "Why use a semicircular block?", a: "The ray aimed at the centre of the flat face crosses the curved side along a radius, so it does not bend there. You see refraction only at the flat face." }
  - { q: "Does refraction change the frequency?", a: "No. The speed and wavelength change, but the frequency stays the same." }
related: [wave-properties, electromagnetic-spectrum]
notes_pdf: null
---

## The big idea

Light **changes speed** when it enters a different material. If it meets the boundary at an angle, it **changes direction** too. That is refraction.

## Which way does it bend?

- Into a denser medium (air to glass): slows down, bends **towards** the normal.
- Into a less dense medium (glass to air): speeds up, bends **away from** the normal.
- Along the normal: **no change of direction**.

## Exam checklist

- **n = sin i ÷ sin r**, with angles measured from the **normal**.
- **n = 1 ÷ sin c**.
- Total internal reflection needs **dense to less dense** and **i greater than c**.

---
title: "Pressure in a liquid"
slug: liquid-pressure
canonical_syllabus: igcse-0625
chapter: motion-forces-energy
syllabi:
  - { code: "0625", section: "1.8", verified: true }
sim: liquid-pressure
summary: "Sink a pressure probe into a 3D tank, swap water for oil or mercury, and watch the jets from three holes show that pressure grows with depth."
status: live
seeing: "The probe reads the extra pressure from the liquid above it: Δp = ρgh. Go twice as deep and the pressure doubles. At any one depth the six arrows are the same length, because pressure in a liquid pushes equally in all directions. Liquid leaves the deepest hole fastest because the pressure there is greatest."
try_this:
  - "Move the probe from 20 cm to 40 cm deep in water. What happens to the reading? Predict the reading at 60 cm before you check."
  - "Keep the probe at 40 cm and switch from water to mercury. How many times bigger is the pressure, and why?"
  - "Look at the six arrows round the probe. Do they change length when you turn the tank? What does that tell you about pressure in a liquid?"
  - "Watch the three jets. Which hole has the fastest jet, and which jet lands furthest? Are they the same hole?"
exam_question:
  stem: "A diver is 12 m below the surface of the sea. The density of sea water is 1030 kg/m³. Calculate the pressure due to the water on the diver. (g = 9.8 N/kg)"
  marks: 2
  paper: "Paper 4"
  mark_scheme:
    - "Δp = ρgh = 1030 × 9.8 × 12"
    - "Δp = 1.2 × 10⁵ Pa (121 000 Pa)"
common_mistake:
  wrong: "A wider tank holds more water, so the pressure at the bottom is bigger."
  why: "Pressure in a liquid depends only on the depth, the density of the liquid and g. The width or shape of the container makes no difference."
questions:
  - level: easy
    stem: "State two factors that the pressure at a point in a liquid depends on."
    marks: 2
    mark_scheme:
      - "The depth below the surface"
      - "The density of the liquid (also accept g, the gravitational field strength)"
  - level: easy
    stem: "Explain why a dam is built thicker at the bottom than at the top."
    marks: 2
    mark_scheme:
      - "Pressure in the water increases with depth"
      - "So the force on the bottom of the dam is greatest, and the wall must be strongest there"
  - level: medium
    stem: "Calculate the pressure due to the water at the bottom of a swimming pool 2.5 m deep. Density of water = 1000 kg/m³, g = 9.8 N/kg."
    marks: 2
    mark_scheme:
      - "Δp = ρgh = 1000 × 9.8 × 2.5"
      - "Δp = 24 500 Pa"
  - level: exam
    stem: "The pressure due to a liquid 0.40 m below its surface is 3140 Pa. Calculate the density of the liquid. (g = 9.8 N/kg)"
    marks: 2
    mark_scheme:
      - "ρ = Δp ÷ (gh) = 3140 ÷ (9.8 × 0.40)"
      - "ρ = 800 kg/m³ (oil)"
past_papers:
  - { paper: "TODO", session: "TODO", question: "TODO", url: "", verified: false }
definitions:
  - { term: "Pressure", definition: "Force per unit area. Unit: pascal (Pa), where 1 Pa = 1 N/m²." }
  - { term: "Pressure in a liquid", definition: "Increases with depth and with the density of the liquid, and acts equally in all directions at a given depth." }
  - { term: "Atmospheric pressure", definition: "The pressure of the air above the liquid, about 101 kPa at sea level. The total pressure in the liquid is atmospheric pressure plus ρgh." }
equations:
  - { eq: "p = F ÷ A", meaning: "Pressure is force per unit area" }
  - { eq: "Δp = ρgh", meaning: "Change in pressure below the surface of a liquid" }
faq:
  - { q: "Why do the jets in the simulator not land in order of depth?", a: "The deepest jet leaves fastest, but it also starts closest to the floor, so it has less time to travel before it lands. How far a jet goes depends on both its speed and its height." }
  - { q: "Does the shape of the container change the pressure?", a: "No. Only the depth, the density of the liquid and g matter." }
related: [particle-model, momentum, energy-stores]
notes_pdf: null
---

## The big idea

The deeper you go in a liquid, the more liquid there is above you pushing down, so the **pressure increases with depth**. A denser liquid gives more pressure at the same depth.

## The equation

**Δp = ρgh**, where ρ is the density in kg/m³, g = 9.8 N/kg and h is the depth in metres. The answer is in pascals (Pa).

## Exam checklist

- Pressure in a liquid **increases with depth** and with **density**.
- At any depth it acts **equally in all directions**.
- Depth must be in **metres**: 40 cm = 0.40 m.
- Total pressure = **atmospheric pressure + ρgh**, if the question asks for it.

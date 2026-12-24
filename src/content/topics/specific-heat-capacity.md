---
title: "Measuring specific heat capacity"
slug: specific-heat-capacity
canonical_syllabus: igcse-0625
chapter: thermal-physics
syllabi:
  - { code: "0625", section: "2.2.2", verified: true }
  - { code: "Edexcel", section: "5c", verified: true }
  - { code: "9702", section: "14.3", verified: true }
sim: heat-capacity
summary: "Heat a block of aluminium, copper or iron in 3D, plot its temperature, and calculate its specific heat capacity."
status: live
seeing: "The heater supplies the same energy every second, so the temperature climbs steadily. Copper warms fastest because it needs the least energy per kilogram for each degree. Take the insulation off and some energy escapes to the room, so the calculated value of c is too high."
try_this:
  - "Run aluminium with the insulation on. Compare the measured value of c with the true value."
  - "Take the insulation off and run it again. Is the measured c too high or too low, and why?"
  - "Double the power of the heater from 30 W to 60 W. What happens to the temperature rise?"
  - "Which metal warms most in 10 minutes? Link this to its specific heat capacity."
exam_question:
  stem: "A 40 W heater warms a 0.80 kg metal block for 300 s. The temperature rises from 21 °C to 54 °C. Calculate the specific heat capacity of the metal."
  marks: 4
  paper: "Paper 4"
  mark_scheme:
    - "Energy = Pt = 40 × 300 = 12 000 J"
    - "Δθ = 54 − 21 = 33 °C"
    - "c = 12 000 ÷ (0.80 × 33)"
    - "= 450 J/(kg °C) (455)"
common_mistake:
  wrong: "A higher specific heat capacity means it heats up faster."
  why: "It means the opposite. A substance with a high c needs more energy for each degree, so it warms and cools slowly. Water is the best-known example."
questions:
  - level: easy
    stem: "State what is meant by specific heat capacity."
    marks: 2
    mark_scheme:
      - "Energy required per unit mass"
      - "per unit temperature increase"
  - level: easy
    stem: "State one way to reduce energy loss from the block in this experiment."
    marks: 1
    mark_scheme:
      - "Wrap it in an insulating material"
  - level: medium
    stem: "Calculate the energy needed to heat 2.0 kg of water from 20 °C to 100 °C. c = 4200 J/(kg °C)."
    marks: 2
    mark_scheme:
      - "2.0 × 4200 × 80"
      - "= 672 000 J (670 kJ)"
  - level: exam
    stem: "Explain, in terms of particles, why the temperature of a metal block rises when it is heated."
    marks: 2
    mark_scheme:
      - "Its internal energy increases"
      - "The average kinetic energy of its particles increases"
definitions:
  - { term: "Specific heat capacity", definition: "The energy required per unit mass per unit temperature increase. Unit: J/(kg °C)." }
  - { term: "Internal energy", definition: "The total energy of the particles in an object." }
equations:
  - { eq: "c = ΔE ÷ (mΔθ)", meaning: "Specific heat capacity" }
  - { eq: "ΔE = mcΔθ", meaning: "Energy needed for a temperature change" }
  - { eq: "E = Pt", meaning: "Energy supplied by the heater" }
faq:
  - { q: "Why is my measured value too high?", a: "Some of the energy from the heater warms the surroundings. You count it all as energy given to the block, so E is too big and c comes out too high." }
  - { q: "Why put oil in the thermometer hole?", a: "It fills the air gap, so the thermometer is in better thermal contact with the block." }
related: [particle-model, heat-transfer]
notes_pdf: null
---

## The big idea

**Specific heat capacity** tells you how much energy 1 kg needs for a rise of 1 °C: **c = ΔE ÷ (mΔθ)**.

## The experiment

1. Measure the **mass** of the block and its **starting temperature**.
2. Switch on the heater and time it. Energy = **power × time**.
3. Switch off and record the **highest** temperature reached.
4. Calculate **c = ΔE ÷ (mΔθ)**.

## Exam checklist

- Use **kilograms** and a temperature **change**, not a final temperature.
- Energy lost to the surroundings makes the measured c **too high**.
- Improve it with **insulation** and a lid.

---
title: "I–V characteristics: resistor, lamp and diode"
slug: iv-characteristics
canonical_syllabus: a-level-9702
chapter: electricity
syllabi:
  - { code: "9702", section: "9.3", verified: true }
sim: iv-characteristics
summary: "Turn the voltage up, down and backwards for three components and compare their I–V graphs."
status: live
seeing: "The resistor gives a straight line because its resistance is constant. The lamp gives a curve that flattens, because the filament gets hotter and its resistance rises. The diode lets almost no current through until the forward voltage reaches about 0.6 V, and blocks current in reverse."
try_this:
  - "Find the resistance of the lamp at 1 V and at 6 V. How does it change?"
  - "Reverse the voltage for the resistor and the lamp. Is each graph symmetrical?"
  - "Raise the voltage across the diode slowly from 0.4 V to 0.8 V. What happens to its resistance?"
  - "Compare the lamp and the resistor at 6 V. Which one has the smaller resistance?"
exam_question:
  stem: "The current in a filament lamp is 0.15 A at 1.5 V and 0.40 A at 12 V. Calculate the resistance at each voltage and explain the difference."
  marks: 4
  paper: "Paper 2"
  mark_scheme:
    - "At 1.5 V: 1.5 ÷ 0.15 = 10 Ω"
    - "At 12 V: 12 ÷ 0.40 = 30 Ω"
    - "The filament is hotter at the higher current"
    - "so its lattice ions vibrate more and the resistance is larger"
common_mistake:
  wrong: "The resistance is 1 ÷ the gradient of the I–V graph."
  why: "That works only for a straight line through the origin. For a curve, use R = V ÷ I with the values at that point."
questions:
  - level: easy
    stem: "State Ohm’s law."
    marks: 2
    mark_scheme:
      - "Current is proportional to potential difference"
      - "provided the temperature is constant"
  - level: easy
    stem: "Sketch or describe the I–V characteristic of a metallic conductor at constant temperature."
    marks: 1
    mark_scheme:
      - "A straight line through the origin"
  - level: medium
    stem: "A wire of length 1.8 m and cross-sectional area 2.0 × 10⁻⁷ m² has a resistance of 4.4 Ω. Calculate its resistivity."
    marks: 2
    mark_scheme:
      - "ρ = RA ÷ L = 4.4 × 2.0 × 10⁻⁷ ÷ 1.8"
      - "= 4.9 × 10⁻⁷ Ω m"
  - level: exam
    stem: "State how the resistance of a negative temperature coefficient thermistor and of a light-dependent resistor change with their surroundings."
    marks: 2
    mark_scheme:
      - "Thermistor: resistance decreases as temperature increases"
      - "LDR: resistance decreases as light intensity increases"
definitions:
  - { term: "Resistance", definition: "Potential difference ÷ current. Unit: Ω." }
  - { term: "Ohm’s law", definition: "The current in a metallic conductor is proportional to the potential difference across it, provided the temperature is constant." }
  - { term: "Resistivity", definition: "A property of a material, given by ρ = RA ÷ L. Unit: Ω m." }
equations:
  - { eq: "V = IR", meaning: "Definition of resistance" }
  - { eq: "R = ρL ÷ A", meaning: "Resistance of a uniform wire" }
  - { eq: "P = VI = I²R = V² ÷ R", meaning: "Power" }
faq:
  - { q: "Why does a metal’s resistance rise with temperature?", a: "The lattice ions vibrate more, so the conduction electrons collide with them more often." }
  - { q: "Is a filament lamp ohmic?", a: "No. Its temperature changes with the current, so V and I are not proportional." }
related: [electric-current, internal-resistance, rectification]
notes_pdf: null
---

## The big idea

An **I–V characteristic** shows how a component behaves. Resistance at any point is **V ÷ I**, read from the graph.

## Three shapes to know

| Component | Shape | Why |
|---|---|---|
| Resistor at constant temperature | Straight line through the origin | Constant R |
| Filament lamp | S-shaped curve that flattens | R rises as it heats up |
| Diode | Flat, then steep after about 0.6 V | Conducts one way only |

## Exam checklist

- Check which variable is on **which axis**.
- For a curve use **V ÷ I at the point**, not the gradient.
- Always mention **temperature** when explaining the lamp.

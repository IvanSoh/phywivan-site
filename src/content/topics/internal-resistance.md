---
title: "E.m.f. and internal resistance"
slug: internal-resistance
canonical_syllabus: a-level-9702
chapter: electricity
syllabi:
  - { code: "9702", section: "10.1", verified: true }
sim: internal-resistance
summary: "Look inside a cell, change the load, and see why the terminal voltage drops when the current rises."
status: live
seeing: "The cell gives each coulomb the same energy, its e.m.f. Some of that energy is transferred inside the cell, in its internal resistance. The more current you draw, the more is lost inside, so the voltmeter across the terminals reads less."
try_this:
  - "Open the switch. What does the voltmeter read, and why?"
  - "Lower R until it equals r. What happens to the power in R?"
  - "Use two points on the graph to find r from the gradient."
  - "Set r to 4 Ω. Would this cell be suitable for a car starter motor?"
exam_question:
  stem: "A battery of e.m.f. 12 V has a terminal potential difference of 10.8 V when it supplies a current of 2.4 A. Calculate its internal resistance."
  marks: 2
  paper: "Paper 2"
  mark_scheme:
    - "12 − 10.8 = 2.4 × r"
    - "r = 0.50 Ω"
common_mistake:
  wrong: "E.m.f. is the voltage across the terminals."
  why: "It is only when no current flows. With a current, the terminal p.d. is smaller by Ir."
questions:
  - level: easy
    stem: "Define electromotive force."
    marks: 1
    mark_scheme:
      - "Energy transferred per unit charge in driving charge round a complete circuit"
  - level: easy
    stem: "A cell of e.m.f. 1.5 V and internal resistance 0.50 Ω is connected to a 2.5 Ω resistor. Calculate the current."
    marks: 2
    mark_scheme:
      - "I = 1.5 ÷ (2.5 + 0.50)"
      - "= 0.50 A"
  - level: medium
    stem: "Explain why car headlamps dim when the starter motor is switched on."
    marks: 3
    mark_scheme:
      - "The starter motor draws a very large current"
      - "The p.d. across the internal resistance of the battery increases"
      - "so the terminal p.d., which is across the lamps, falls"
  - level: exam
    stem: "A graph of terminal p.d. against current for a cell is a straight line passing through (0, 1.60 V) and (0.80 A, 1.20 V). Determine the e.m.f. and the internal resistance."
    marks: 3
    mark_scheme:
      - "E.m.f. = intercept = 1.60 V"
      - "r = −gradient = 0.40 ÷ 0.80"
      - "= 0.50 Ω"
definitions:
  - { term: "Electromotive force (e.m.f.)", definition: "Energy transferred per unit charge by a source in driving charge round a complete circuit." }
  - { term: "Terminal potential difference", definition: "The p.d. across the terminals of a source, equal to the energy transferred per unit charge in the external circuit." }
  - { term: "Internal resistance", definition: "The resistance of the source itself." }
equations:
  - { eq: "E = I(R + r)", meaning: "For a complete circuit" }
  - { eq: "V = E − Ir", meaning: "Terminal potential difference" }
faq:
  - { q: "What are lost volts?", a: "The p.d. across the internal resistance, Ir. The energy is not really lost: it warms up the cell." }
  - { q: "When is the power in the load greatest?", a: "When the external resistance equals the internal resistance. The efficiency is then only 50 %." }
related: [circuits, iv-characteristics]
notes_pdf: null
---

## The big idea

A real source behaves like a perfect source of e.m.f. **E** in series with a small resistance **r**.

## The graph of V against I

**V = E − Ir** is a straight line:

- **intercept** on the V axis = e.m.f.
- **gradient** = −r

## Exam checklist

- With **no current**, terminal p.d. = e.m.f.
- Distinguish them by **energy**: e.m.f. is energy transferred **to** electrical by the source; p.d. is energy transferred **from** electrical in a component.
- Include **r** in the total resistance.

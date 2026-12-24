---
title: "Series and parallel circuits"
slug: circuits
canonical_syllabus: igcse-0625
chapter: electricity-magnetism
syllabi:
  - { code: "0625", section: "4.3.2", verified: true }
  - { code: "Edexcel", section: "2c", verified: true }
sim: series-parallel
summary: "Build a circuit with one, two or three lamps, switch between series and parallel, and unscrew a lamp to see what happens."
status: live
seeing: "In series there is one path, so the current is the same everywhere and the battery voltage is shared. In parallel each lamp has its own branch across the battery, so each gets the full voltage. The dots are more crowded where the branch currents join."
try_this:
  - "Start in series with 2 lamps, then add a third. What happens to the brightness?"
  - "Do the same in parallel. What is different?"
  - "Unscrew lamp L1 in series, then in parallel. Which circuit would you use for the lights at home?"
  - "In parallel, add the branch currents and compare with the battery current."
exam_question:
  stem: "Two resistors of 6.0 Ω and 3.0 Ω are connected in parallel to a 12 V battery. Calculate their combined resistance and the current from the battery."
  marks: 4
  paper: "Paper 4"
  mark_scheme:
    - "1/R = 1/6.0 + 1/3.0 = 0.50"
    - "R = 2.0 Ω"
    - "I = 12 ÷ 2.0"
    - "= 6.0 A"
common_mistake:
  wrong: "Adding another resistor always increases the total resistance."
  why: "Only in series. In parallel, a new branch gives the current another path, so the total resistance goes down. It is always less than the smallest resistor."
questions:
  - level: easy
    stem: "State one advantage of connecting lamps in parallel."
    marks: 1
    mark_scheme:
      - "If one fails the others stay on (or each gets the full supply voltage)"
  - level: easy
    stem: "Calculate the total resistance of 4.0 Ω, 6.0 Ω and 10 Ω in series."
    marks: 1
    mark_scheme:
      - "20 Ω"
  - level: medium
    stem: "Two identical lamps are in series with a 9.0 V battery. The current is 0.30 A. Calculate the resistance of each lamp."
    marks: 3
    mark_scheme:
      - "Total R = 9.0 ÷ 0.30 = 30 Ω"
      - "Shared equally between two lamps"
      - "15 Ω each"
  - level: exam
    stem: "A 12 V battery is connected across a 2.0 kΩ resistor and a 4.0 kΩ resistor in series. Calculate the potential difference across the 4.0 kΩ resistor."
    marks: 2
    mark_scheme:
      - "12 × 4.0 ÷ (2.0 + 4.0)"
      - "= 8.0 V"
definitions:
  - { term: "Series circuit", definition: "A circuit with only one path, so the current is the same at every point." }
  - { term: "Parallel circuit", definition: "A circuit with branches, each connected across the same two points." }
  - { term: "Potential divider", definition: "Two resistors in series that share the supply voltage in the ratio of their resistances." }
equations:
  - { eq: "R = R₁ + R₂", meaning: "Resistors in series" }
  - { eq: "1/R = 1/R₁ + 1/R₂", meaning: "Resistors in parallel" }
  - { eq: "R₁ ÷ R₂ = V₁ ÷ V₂", meaning: "Potential divider" }
faq:
  - { q: "Why do parallel lamps drain a battery faster?", a: "Each extra branch draws its own current, so the battery supplies a larger total current." }
  - { q: "What happens to the voltage across parallel branches?", a: "It is the same across every branch." }
related: [electric-current, electrical-safety]
notes_pdf: null
---

## The big idea

**Series:** one path. **Parallel:** more than one path.

## The rules side by side

| | Series | Parallel |
|---|---|---|
| Current | Same everywhere | Splits; branch currents add up |
| Voltage | Shared; adds up to the supply | Same across each branch |
| Resistance | R₁ + R₂ | Less than the smallest one |
| One lamp fails | All go out | The others stay on |

## Exam checklist

- Find the **total resistance** first, then the current.
- Two equal resistors in parallel: **half** of one of them.
- After **1/R**, remember to turn the answer upside down.

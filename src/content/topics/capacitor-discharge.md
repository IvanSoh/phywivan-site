---
title: "Discharging a capacitor"
slug: capacitor-discharge
canonical_syllabus: a-level-9702
chapter: fields
syllabi:
  - { code: "9702", section: "19.3", verified: true }
sim: capacitor-discharge
summary: "Charge a capacitor, let it discharge through a resistor in real time, and measure its time constant."
status: live
seeing: "As charge leaves the plates, the p.d. falls. A smaller p.d. drives a smaller current, so the charge leaves more and more slowly. The result is an exponential decay: in every time constant RC, the p.d. falls to 37 % of its value at the start of that time."
try_this:
  - "Discharge with the default values and read the p.d. after one time constant."
  - "Double R. What happens to the time constant and to the first current?"
  - "Halve the starting p.d. Does the time constant change? What about the energy stored?"
  - "How many time constants pass before less than 1 % is left?"
exam_question:
  stem: "A 220 µF capacitor is charged to 12 V and then discharged through a 47 kΩ resistor. Calculate the time constant and the p.d. after 15 s."
  marks: 4
  paper: "Paper 4"
  mark_scheme:
    - "τ = RC = 47 × 10³ × 220 × 10⁻⁶"
    - "= 10.3 s"
    - "V = 12 e^(−15 ÷ 10.3)"
    - "= 2.8 V"
common_mistake:
  wrong: "After one time constant the capacitor has lost 37 % of its charge."
  why: "It has 37 % left. It has lost 63 %."
questions:
  - level: easy
    stem: "Define capacitance."
    marks: 1
    mark_scheme:
      - "Charge per unit potential difference"
  - level: easy
    stem: "Calculate the charge on a 470 µF capacitor at 9.0 V."
    marks: 2
    mark_scheme:
      - "Q = CV = 470 × 10⁻⁶ × 9.0"
      - "= 4.2 × 10⁻³ C"
  - level: medium
    stem: "Capacitors of 3.0 µF and 6.0 µF are connected in series. Calculate their combined capacitance."
    marks: 2
    mark_scheme:
      - "1/C = 1/3.0 + 1/6.0"
      - "C = 2.0 µF"
  - level: exam
    stem: "A capacitor discharges through a 100 kΩ resistor. The p.d. falls from 10 V to 5.0 V in 6.9 s. Calculate the capacitance."
    marks: 3
    mark_scheme:
      - "5.0 = 10 e^(−6.9 ÷ RC), so 6.9 ÷ RC = ln 2"
      - "RC = 10 s"
      - "C = 10 ÷ 100 × 10³ = 1.0 × 10⁻⁴ F (100 µF)"
definitions:
  - { term: "Capacitance", definition: "Charge ÷ potential difference. Unit: farad (F)." }
  - { term: "Time constant", definition: "RC: the time for the charge, p.d. or current to fall to 1/e (about 37 %) of its original value." }
equations:
  - { eq: "C = Q ÷ V", meaning: "Definition of capacitance" }
  - { eq: "W = ½QV = ½CV²", meaning: "Energy stored" }
  - { eq: "x = x₀ e^(−t ÷ RC)", meaning: "Discharge, where x is Q, V or I" }
  - { eq: "τ = RC", meaning: "Time constant" }
faq:
  - { q: "Why is the energy ½QV and not QV?", a: "The p.d. rises from zero as the capacitor charges, so the average p.d. is only half of the final value." }
  - { q: "How do capacitors combine?", a: "The opposite way round to resistors: in parallel they add; in series the reciprocals add." }
related: [electric-deflection, rectification, half-life]
notes_pdf: null
---

## The big idea

The current depends on the p.d., and the p.d. depends on the charge that is left. So the rate of discharge falls as the charge falls: **exponential decay**.

## Getting τ from a graph

- Read the time at which V has fallen to **0.37 V₀**, or
- plot **ln V against t**: the gradient is **−1 ÷ RC**.

## Exam checklist

- **RC** is in seconds when R is in Ω and C is in F.
- The same equation works for **Q, V and I**.
- Energy is proportional to **V²**: half the p.d. means a **quarter** of the energy.

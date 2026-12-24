---
title: "Rectification and smoothing"
slug: rectification
canonical_syllabus: a-level-9702
chapter: electromagnetism
syllabi:
  - { code: "9702", section: "21.2", verified: true }
sim: rectifier
summary: "Send alternating current through one diode or a bridge of four, then smooth the output with a capacitor."
status: live
seeing: "A diode lets current through one way only. With one diode, half of each cycle is lost. In the bridge, two diodes conduct at a time and the pairs swap every half-cycle, so current always goes the same way through the load. A capacitor fills in the dips."
try_this:
  - "Follow the dots in each half-cycle of the bridge. Which two diodes conduct?"
  - "Add the capacitor and raise its value. What happens to the ripple?"
  - "Lower the load resistance. Why does the ripple get worse?"
  - "Compare the ripple for half-wave and full-wave with the same R and C."
exam_question:
  stem: "Explain how a capacitor connected across the load reduces the ripple in the output of a full-wave rectifier."
  marks: 3
  paper: "Paper 4"
  mark_scheme:
    - "The capacitor charges when the rectified p.d. rises towards its peak"
    - "As the input p.d. falls, the capacitor discharges through the load"
    - "so the p.d. across the load falls slowly until the next peak"
common_mistake:
  wrong: "In a bridge rectifier all four diodes conduct at once."
  why: "Only two conduct at any moment. The other two are reverse-biased, and the pairs swap over each half-cycle."
questions:
  - level: easy
    stem: "State what is meant by rectification."
    marks: 1
    mark_scheme:
      - "Converting alternating current into direct current"
  - level: easy
    stem: "An alternating supply has a peak voltage of 325 V. Calculate its r.m.s. voltage."
    marks: 2
    mark_scheme:
      - "325 ÷ √2"
      - "= 230 V"
  - level: medium
    stem: "The r.m.s. current in a 50 Ω resistor is 2.0 A. Calculate the mean power and the peak current."
    marks: 3
    mark_scheme:
      - "P = I²R = 2.0² × 50 = 200 W"
      - "Peak current = 2.0 × √2"
      - "= 2.8 A"
  - level: exam
    stem: "State and explain the effect on the ripple of increasing the load resistance in a smoothed supply."
    marks: 2
    mark_scheme:
      - "The time constant RC increases, so the capacitor discharges more slowly"
      - "The ripple is smaller"
definitions:
  - { term: "Rectification", definition: "The conversion of alternating current or voltage into direct current or voltage." }
  - { term: "Root-mean-square (r.m.s.) current", definition: "The steady direct current that gives the same mean power in a resistor as the alternating current." }
  - { term: "Smoothing", definition: "Reducing the variation in a rectified output, usually with a capacitor in parallel with the load." }
equations:
  - { eq: "I r.m.s. = I₀ ÷ √2", meaning: "For a sinusoidal current" }
  - { eq: "V r.m.s. = V₀ ÷ √2", meaning: "For a sinusoidal voltage" }
  - { eq: "mean P = ½P₀", meaning: "For a sinusoidal current in a resistor" }
faq:
  - { q: "Why not use a huge capacitor?", a: "It would give a very smooth output, but it recharges in short, very large bursts of current that can damage the diodes." }
  - { q: "Which way do the diodes point in a bridge?", a: "All of them point towards the positive output terminal and away from the negative one." }
related: [iv-characteristics, capacitor-discharge, dc-motor]
notes_pdf: null
---

## The big idea

Diodes make the current **one-way**. A capacitor makes the output **steadier**.

## Half-wave and full-wave

| | Half-wave | Full-wave (bridge) |
|---|---|---|
| Diodes | 1 | 4 |
| Uses | Half of each cycle | The whole cycle |
| Gap between peaks at 50 Hz | 20 ms | 10 ms |

## Exam checklist

- The capacitor goes **in parallel** with the load.
- Smaller ripple: **larger C** or **larger R**.
- r.m.s. = peak ÷ **√2**, for sine waves only.

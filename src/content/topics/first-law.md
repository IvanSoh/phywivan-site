---
title: "The first law of thermodynamics"
slug: first-law
canonical_syllabus: a-level-9702
chapter: thermal
syllabi:
  - { code: "9702", section: "16.2", verified: true }
sim: first-law
summary: "Heat, cool, squeeze and expand a gas in a cylinder, and keep account of q, W and ΔU at every step."
status: live
seeing: "There are two ways to change the internal energy of a gas: heat it, or do work on it. At fixed volume no work is done, so all the heating raises the internal energy. When the gas expands it does work on the piston, which takes some of that energy away."
try_this:
  - "Heat at fixed volume, reset, then heat at fixed pressure. Which needs more energy for the same rise in temperature?"
  - "Compress with no heating. Why does the temperature rise?"
  - "Compress at constant temperature. Where does the energy from the work go?"
  - "Go round a loop and come back to the starting point. What is the total change in internal energy?"
exam_question:
  stem: "A gas is supplied with 500 J of thermal energy and expands at a constant pressure of 1.0 × 10⁵ Pa. Its volume increases by 2.0 × 10⁻³ m³. Calculate the change in internal energy."
  marks: 3
  paper: "Paper 4"
  mark_scheme:
    - "Work done by the gas = pΔV = 1.0 × 10⁵ × 2.0 × 10⁻³ = 200 J"
    - "So W, the work done on the gas, is −200 J"
    - "ΔU = 500 − 200 = +300 J"
common_mistake:
  wrong: "W is always positive."
  why: "In ΔU = q + W, W is the work done on the gas. When the gas expands, it does work on its surroundings, so W is negative."
questions:
  - level: easy
    stem: "State what is meant by the internal energy of a system."
    marks: 2
    mark_scheme:
      - "The sum of the random distribution of kinetic and potential energies"
      - "of its molecules"
  - level: easy
    stem: "State the first law of thermodynamics in symbols and define each one."
    marks: 2
    mark_scheme:
      - "ΔU = q + W"
      - "ΔU: increase in internal energy; q: heating of the system; W: work done on the system"
  - level: medium
    stem: "Explain why the internal energy of an ideal gas depends only on its temperature."
    marks: 2
    mark_scheme:
      - "There are no forces between the molecules, so no potential energy"
      - "The internal energy is all kinetic, and mean kinetic energy is proportional to T"
  - level: exam
    stem: "A gas in an insulated cylinder is compressed quickly. The work done on it is 80 J. State and explain what happens to its temperature."
    marks: 3
    mark_scheme:
      - "No heating, so q = 0"
      - "ΔU = +80 J, so the internal energy increases"
      - "The temperature rises"
definitions:
  - { term: "Internal energy", definition: "The sum of a random distribution of kinetic and potential energies of the molecules of a system." }
  - { term: "First law of thermodynamics", definition: "The increase in internal energy of a system equals the thermal energy supplied to it plus the work done on it." }
equations:
  - { eq: "ΔU = q + W", meaning: "First law; W is the work done on the system" }
  - { eq: "W = pΔV", meaning: "Size of the work done when the volume changes at constant pressure" }
faq:
  - { q: "How do I decide the sign of W?", a: "Compressed: work is done on the gas, so W is positive. Expands: W is negative." }
  - { q: "What does the area on a p–V graph mean?", a: "The area under the path is the size of the work done." }
related: [ideal-gases, specific-heat-capacity]
notes_pdf: null
---

## The big idea

**ΔU = q + W.** Energy put in by heating plus energy put in by doing work equals the gain in internal energy.

## Four processes to know

| Process | What is zero | Result |
|---|---|---|
| Constant volume | W = 0 | ΔU = q |
| Constant pressure | nothing | W = −pΔV |
| Constant temperature (ideal gas) | ΔU = 0 | q = −W |
| No heating | q = 0 | ΔU = W |

## Exam checklist

- W is the work done **on** the gas.
- For an ideal gas, **ΔU depends only on ΔT**.
- Over a complete cycle, **ΔU = 0**.

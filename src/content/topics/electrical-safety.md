---
title: "Fuse and earth wire: a fault in a kettle"
slug: electrical-safety
canonical_syllabus: igcse-0625
chapter: electricity-magnetism
syllabi:
  - { code: "0625", section: "4.4", verified: true }
  - { code: "Edexcel", section: "2b", verified: true }
sim: fuse-earth
summary: "Create a fault in a 3D kettle and see how the fuse and the earth wire work together to keep you safe."
status: live
seeing: "In normal use, current flows in the live and neutral wires only. If the live wire touches the metal case and an earth wire is connected, a very large current flows to earth and melts the fuse. This cuts the kettle off from the live wire. Without the earth wire, the case stays live and dangerous."
try_this:
  - "With the earth wire connected, turn on the fault. What happens to the fuse?"
  - "Fit a new fuse, disconnect the earth wire and turn on the fault. Why does the fuse not blow?"
  - "Set the kettle to 2000 W and use a 3 A fuse. What happens in normal use?"
  - "Work out the best fuse for a 900 W kettle, then check it."
exam_question:
  stem: "A 230 V hairdryer has a power of 1100 W. Fuses of 3 A, 5 A and 13 A are available. Calculate the normal current and state which fuse should be used."
  marks: 3
  paper: "Paper 3"
  mark_scheme:
    - "I = 1100 ÷ 230"
    - "= 4.8 A"
    - "5 A fuse: just above the normal current"
common_mistake:
  wrong: "The fuse protects you from an electric shock by itself."
  why: "A fuse only blows when the current is too large. If there is no earth wire, a live case may not draw a large current, so the fuse stays intact and the case stays live."
questions:
  - level: easy
    stem: "State two electrical hazards in the home."
    marks: 2
    mark_scheme:
      - "One of: damaged insulation; overheating cables; damp conditions; overloaded plugs, sockets or extension leads"
      - "Any second hazard from the same list"
  - level: easy
    stem: "State in which wire a fuse must be placed."
    marks: 1
    mark_scheme:
      - "The live wire"
  - level: medium
    stem: "Explain why a double-insulated appliance does not need an earth wire."
    marks: 2
    mark_scheme:
      - "Its casing is plastic or another insulator, or no metal part can become live"
      - "So a fault cannot make the outside live"
  - level: exam
    stem: "The live wire touches the metal case of an earthed appliance. Explain how the user is protected."
    marks: 3
    mark_scheme:
      - "The earth wire gives a low-resistance path, so a large current flows"
      - "The large current melts the fuse (or trips the breaker)"
      - "This disconnects the live supply, so the case is no longer live"
definitions:
  - { term: "Fuse", definition: "A thin wire that melts and breaks the circuit if the current is greater than its rating." }
  - { term: "Earth wire", definition: "A low-resistance path from the metal case of an appliance to the ground." }
  - { term: "Circuit breaker (trip switch)", definition: "An automatic switch that opens the circuit when the current is too large. It can be reset." }
  - { term: "Double insulation", definition: "A design in which the outer casing cannot become live, so no earth wire is needed." }
equations:
  - { eq: "I = P ÷ V", meaning: "Normal current, used to choose a fuse" }
faq:
  - { q: "Why not always use a 13 A fuse?", a: "With too high a rating, the cable could overheat before the fuse blows. Choose the rating just above the normal current." }
  - { q: "Why is the switch in the live wire?", a: "Switching off then disconnects the appliance from the live supply, so it is safe to touch." }
related: [circuits, electric-current]
notes_pdf: null
---

## The big idea

The **fuse** and the **earth wire** work as a team. The earth wire lets a large current flow in a fault, and that current **melts the fuse** and cuts off the live supply.

## Choosing a fuse

1. Calculate the normal current: **I = P ÷ V**.
2. Choose the fuse rated **just above** it.

## Exam checklist

- Live is **brown**, neutral is **blue**, earth is **green and yellow**.
- Fuse and switch go in the **live** wire.
- Hazards: damaged insulation, overheating cables, damp conditions, too many plugs in one socket.

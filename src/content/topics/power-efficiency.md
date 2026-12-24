---
title: "Work, power and efficiency on a ramp"
slug: power-efficiency
canonical_syllabus: a-level-9702
chapter: mechanics
syllabi:
  - { code: "9702", section: "5.1", verified: true }
sim: ramp-efficiency
summary: "Haul a loaded trolley up a ramp and see how much of the work ends up as gravitational potential energy."
status: live
seeing: "At constant speed the pull of the cable equals the component of the weight down the slope plus friction. The work done against gravity is stored as gravitational potential energy. The work done against friction heats the surroundings. The energy bars show how the input is shared."
try_this:
  - "Set friction to zero. What is the efficiency, and why?"
  - "Make the ramp steeper with the same friction. Does the efficiency go up or down?"
  - "Double the speed. Which readings change and which stay the same?"
  - "Work out the power for the default settings, then check it."
exam_question:
  stem: "A motor pulls a 40 kg crate up a slope at 20° to the horizontal at a constant speed of 1.5 m/s. The frictional force is 50 N. Calculate the useful output power needed to move the crate."
  marks: 3
  paper: "Paper 2"
  mark_scheme:
    - "Component of weight = 40 × 9.81 × sin 20° = 134 N"
    - "Pull = 134 + 50 = 184 N"
    - "P = Fv = 184 × 1.5 = 280 W (276 W)"
common_mistake:
  wrong: "Constant speed means there is no force."
  why: "It means there is no resultant force. The motor must still pull to balance friction and the component of the weight down the slope."
questions:
  - level: easy
    stem: "Define work done by a force."
    marks: 1
    mark_scheme:
      - "Force × displacement in the direction of the force"
  - level: easy
    stem: "A lamp takes 40 J of electrical energy and gives out 34 J of light. Calculate its efficiency."
    marks: 1
    mark_scheme:
      - "34 ÷ 40 = 0.85 (85 %)"
  - level: medium
    stem: "A car travels at a constant 25 m/s against a total resistive force of 600 N. Calculate the output power of the engine."
    marks: 2
    mark_scheme:
      - "P = Fv = 600 × 25"
      - "= 15 kW"
  - level: exam
    stem: "A pump raises 12 kg of water each second through a height of 8.0 m. Its input power is 1.5 kW. Calculate its efficiency."
    marks: 3
    mark_scheme:
      - "Useful power = mgh per second = 12 × 9.81 × 8.0"
      - "= 942 W"
      - "Efficiency = 942 ÷ 1500 = 0.63 (63 %)"
definitions:
  - { term: "Work done", definition: "Force × displacement in the direction of the force. Unit: J." }
  - { term: "Power", definition: "Work done per unit time. Unit: W." }
  - { term: "Efficiency", definition: "Useful energy output ÷ total energy input." }
equations:
  - { eq: "W = Fs cos θ", meaning: "Work done when the force is at angle θ to the displacement" }
  - { eq: "P = W ÷ t", meaning: "Power" }
  - { eq: "P = Fv", meaning: "Power needed to keep a velocity v against a force F" }
faq:
  - { q: "Where does P = Fv come from?", a: "P = W ÷ t and W = Fs, so P = F × (s ÷ t) = Fv, for a constant force in the direction of motion." }
  - { q: "Can efficiency be more than 100 %?", a: "No. That would mean more useful energy came out than went in, which breaks the conservation of energy." }
related: [energy-stores, adding-vectors]
notes_pdf: null
---

## The big idea

Energy is conserved. **Total input = useful output + wasted energy**, and efficiency tells you what fraction was useful.

## Ramp questions, step by step

1. Resolve the weight: **mg sin θ** down the slope.
2. At constant speed, **pull = mg sin θ + friction**.
3. **Work done = pull × distance along the slope**.
4. Useful work = **mgh**, where h = distance × sin θ.

## Exam checklist

- Use the **distance along the slope** with the pull and the **vertical height** with mg.
- **P = Fv** needs the force and velocity in the same direction.
- Work at right angles to the motion is **zero**.

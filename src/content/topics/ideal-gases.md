---
title: "Ideal gases: pressure from moving particles"
slug: ideal-gases
canonical_syllabus: a-level-9702
chapter: thermal
syllabi:
  - { code: "9702", section: "15.3", verified: true }
sim: ideal-gas
summary: "Squeeze and heat a box of gas and link its pressure to the speed of the particles inside."
status: live
seeing: "Each particle that hits a wall has its momentum reversed, so the wall feels a tiny force. Billions of hits each second add up to a steady pressure. Heating the gas makes the particles faster. Shrinking the box makes the hits more frequent. Both raise the pressure."
try_this:
  - "Halve the volume at constant temperature. What happens to the pressure?"
  - "Double the temperature from 300 K to 600 K. Does the r.m.s. speed double?"
  - "Compare helium and argon at the same temperature. Which has more kinetic energy per particle?"
  - "Watch pV ÷ T while you change both sliders. What do you notice?"
exam_question:
  stem: "Calculate the root-mean-square speed of helium atoms at 300 K. The mass of a helium atom is 6.6 × 10⁻²⁷ kg and k = 1.38 × 10⁻²³ J/K."
  marks: 3
  paper: "Paper 4"
  mark_scheme:
    - "½m<c²> = (3/2)kT"
    - "<c²> = 3 × 1.38 × 10⁻²³ × 300 ÷ 6.6 × 10⁻²⁷ = 1.88 × 10⁶"
    - "r.m.s. speed = 1.4 × 10³ m/s"
common_mistake:
  wrong: "Doubling the Celsius temperature doubles the pressure."
  why: "The gas laws need kelvin. Going from 20 °C to 40 °C is only 293 K to 313 K, a rise of about 7 %."
questions:
  - level: easy
    stem: "State three assumptions of the kinetic theory of an ideal gas."
    marks: 3
    mark_scheme:
      - "Particles are in random motion"
      - "The volume of the particles is negligible compared with the volume of the gas"
      - "No forces between particles except during elastic collisions"
  - level: easy
    stem: "Calculate the amount, in mol, of an ideal gas at 1.0 × 10⁵ Pa and 300 K with a volume of 0.050 m³. R = 8.31 J/(K mol)."
    marks: 2
    mark_scheme:
      - "n = pV ÷ (RT) = 1.0 × 10⁵ × 0.050 ÷ (8.31 × 300)"
      - "= 2.0 mol"
  - level: medium
    stem: "Explain, in terms of particles, why the pressure of a gas rises when it is heated at constant volume."
    marks: 3
    mark_scheme:
      - "The particles have a greater mean speed"
      - "so they hit the walls more often"
      - "and each collision has a greater change in momentum, so the force is larger"
  - level: exam
    stem: "The r.m.s. speed of the molecules of a gas is 500 m/s at 300 K. Calculate the r.m.s. speed at 600 K."
    marks: 2
    mark_scheme:
      - "r.m.s. speed is proportional to √T"
      - "500 × √2 = 710 m/s"
definitions:
  - { term: "Ideal gas", definition: "A gas that obeys pV ∝ T, where T is the thermodynamic temperature." }
  - { term: "Mole", definition: "The amount of substance containing 6.02 × 10²³ particles." }
  - { term: "Root-mean-square speed", definition: "The square root of the mean of the squares of the speeds of the particles." }
equations:
  - { eq: "pV = nRT = NkT", meaning: "Equation of state of an ideal gas" }
  - { eq: "pV = ⅓Nm<c²>", meaning: "Kinetic theory" }
  - { eq: "Eₖ = (3/2)kT", meaning: "Mean translational kinetic energy of a particle" }
faq:
  - { q: "Why do all gases have the same mean kinetic energy at one temperature?", a: "Because (3/2)kT contains only the temperature. Lighter particles make up for their small mass by moving faster." }
  - { q: "Why use the mean square speed and not the mean speed?", a: "Pressure and kinetic energy both depend on the square of the speed, so the average of c² is what matters." }
related: [first-law, particle-model, specific-heat-capacity]
notes_pdf: null
---

## The big idea

**pV = nRT** describes the gas from the outside. **pV = ⅓Nm<c²>** describes it from the inside. Put them together and you get **½m<c²> = (3/2)kT**: temperature measures mean kinetic energy.

## Deriving pV = ⅓Nm<c²>

1. One particle hitting a wall: change in momentum = **2mc**.
2. Time between hits on that wall = **2L ÷ c**.
3. Force = mc² ÷ L, so pressure = mc² ÷ L³.
4. Add up N particles and share the motion between **three directions**.

## Exam checklist

- Temperature in **kelvin**, volume in **m³**, pressure in **Pa**.
- r.m.s. speed is proportional to **√T**.
- n is the number of **moles**; N is the number of **particles**.

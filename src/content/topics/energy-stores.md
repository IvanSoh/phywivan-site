---
title: "Energy on a track: KE and GPE"
slug: energy-stores
canonical_syllabus: igcse-0625
chapter: motion-forces-energy
syllabi:
  - { code: "0625", section: "1.7.1", verified: true }
sim: energy-track
summary: "Release a ball on a 3D track and watch gravitational potential energy turn into kinetic energy and back, with friction on or off."
status: live
seeing: "With no friction the ball rises back to its starting height: the total energy stays the same, it just moves between the gravitational potential (GPE) and kinetic (KE) stores. At the bottom all the GPE has become KE, so ½mv² = mgh and v = √(2gh). Turn friction on and some energy goes to the thermal store each pass, so the ball reaches a lower height every time."
try_this:
  - "Release the ball from 2.0 m with friction off. How high does it get on the other side? Read the total energy as it moves."
  - "Change the mass from 0.5 kg to 2 kg. Which energy values change, and does the speed at the bottom change?"
  - "Turn friction on. Watch the thermal bar. Where has the lost height gone?"
  - "Predict the speed at the bottom for a 1.0 m release using v = √(2gh), then check the readout."
exam_question:
  stem: "A ball of mass 0.20 kg is released from rest 1.8 m above the ground. Ignoring air resistance, calculate its speed just before it hits the ground. (g = 9.8 N/kg)"
  marks: 3
  paper: "Paper 4"
  mark_scheme:
    - "GPE lost = mgh = 0.20 × 9.8 × 1.8 = 3.53 J"
    - "KE gained = GPE lost, so ½ × 0.20 × v² = 3.53"
    - "v = 5.9 m/s"
common_mistake:
  wrong: "Energy is lost when friction acts."
  why: "Energy is never lost: it is transferred to the thermal store of the track, the ball and the surroundings. The total is conserved; only the useful kinetic and potential energy goes down."
questions:
  - level: easy
    stem: "Name the energy store that increases as a ball rolls down a slope."
    marks: 1
    mark_scheme:
      - "Kinetic energy store"
  - level: medium
    stem: "Calculate the kinetic energy of a 1500 kg car moving at 20 m/s."
    marks: 2
    mark_scheme:
      - "KE = ½mv² = 0.5 × 1500 × 20²"
      - "KE = 300 000 J"
  - level: medium
    stem: "A 50 kg student climbs stairs 3.0 m high. Calculate the gain in gravitational potential energy. (g = 9.8 N/kg)"
    marks: 2
    mark_scheme:
      - "ΔGPE = mgΔh = 50 × 9.8 × 3.0"
      - "ΔGPE = 1470 J"
  - level: exam
    stem: "Explain why the speed of an object falling from a height does not depend on its mass (ignore air resistance)."
    marks: 2
    mark_scheme:
      - "GPE lost = KE gained, so mgh = ½mv²"
      - "The mass cancels, giving v = √(2gh), which has no m in it"
past_papers:
  - { paper: "TODO", session: "TODO", question: "TODO", url: "", verified: false }
definitions:
  - { term: "Kinetic energy", definition: "The energy store of a moving object." }
  - { term: "Gravitational potential energy", definition: "The energy store of an object because of its height in a gravitational field." }
  - { term: "Conservation of energy", definition: "Energy cannot be created or destroyed, only transferred from one store to another." }
equations:
  - { eq: "KE = ½mv²", meaning: "Kinetic energy of a mass m moving at speed v" }
  - { eq: "ΔGPE = mgΔh", meaning: "Change in gravitational potential energy for a height change Δh" }
faq:
  - { q: "Why does the ball not roll in the simulator?", a: "To keep the physics simple the ball slides without spinning, so all its kinetic energy is in its forward motion. A real rolling ball also stores energy in its spin, so it goes a little slower." }
related: [momentum, liquid-pressure, density]
notes_pdf: null
---

## The big idea

Energy moves between **stores**, but the **total stays the same**. On a track, the ball's gravitational potential energy (GPE) turns into kinetic energy (KE) on the way down and back into GPE on the way up.

## The equations

- **KE = ½mv²** (m in kg, v in m/s, KE in J)
- **ΔGPE = mgΔh** (g = 9.8 N/kg, Δh in m)
- With no friction: **GPE lost = KE gained**.

## Exam checklist

- Name the **stores** at each point: top = GPE, bottom = KE.
- With friction, the "lost" energy is transferred to the **thermal store** of the surroundings.
- The speed at the bottom does **not** depend on mass: v = √(2gh).

---
title: "Simple harmonic motion"
slug: simple-harmonic-motion
canonical_syllabus: a-level-9702
chapter: circular-oscillations
syllabi:
  - { code: "9702", section: "17.1", verified: true }
sim: simple-harmonic
summary: "Watch a mass on a spring draw its own displacement, velocity and acceleration graphs, then add damping."
status: live
seeing: "The acceleration arrow always points back to the equilibrium position and is biggest at the ends. The velocity is biggest in the middle. On the graphs, acceleration is an upside-down copy of displacement, and velocity is a quarter of a cycle ahead of displacement."
try_this:
  - "Change the amplitude. Does the period change?"
  - "Make the mass four times bigger. What happens to the period?"
  - "Pause at the centre and at one end. Compare the kinetic and potential energies."
  - "Try the four kinds of damping. Which stops the mass soonest?"
exam_question:
  stem: "An object oscillates with simple harmonic motion of amplitude 4.0 cm and period 0.80 s. Calculate its maximum speed and its maximum acceleration."
  marks: 3
  paper: "Paper 4"
  mark_scheme:
    - "ω = 2π ÷ 0.80 = 7.85 rad/s"
    - "v₀ = ωx₀ = 7.85 × 0.040 = 0.31 m/s"
    - "a₀ = ω²x₀ = 7.85² × 0.040 = 2.5 m/s²"
common_mistake:
  wrong: "The acceleration is zero at the ends because the mass stops there."
  why: "The velocity is zero at the ends, but the acceleration is at its maximum: the restoring force is greatest where the displacement is greatest."
questions:
  - level: easy
    stem: "Define simple harmonic motion."
    marks: 2
    mark_scheme:
      - "Acceleration is proportional to displacement from a fixed point"
      - "and is always directed towards that point"
  - level: easy
    stem: "State the phase difference between displacement and velocity in simple harmonic motion."
    marks: 1
    mark_scheme:
      - "π/2 rad (90°)"
  - level: medium
    stem: "For the motion a = −25x, where a is in m/s² and x is in m, calculate the period."
    marks: 2
    mark_scheme:
      - "ω² = 25, so ω = 5.0 rad/s"
      - "T = 2π ÷ 5.0 = 1.3 s"
  - level: exam
    stem: "A 0.20 kg mass oscillates with angular frequency 10 rad/s and amplitude 0.050 m. Calculate its total energy."
    marks: 2
    mark_scheme:
      - "E = ½mω²x₀² = ½ × 0.20 × 10² × 0.050²"
      - "= 0.025 J"
definitions:
  - { term: "Simple harmonic motion", definition: "Oscillation in which the acceleration is proportional to the displacement from a fixed point and in the opposite direction to the displacement." }
  - { term: "Angular frequency", definition: "ω = 2πf = 2π ÷ T. Unit: rad/s." }
  - { term: "Damping", definition: "Loss of energy from an oscillating system because of resistive forces." }
  - { term: "Resonance", definition: "The maximum amplitude of forced oscillations, when the driving frequency equals the natural frequency of the system." }
equations:
  - { eq: "a = −ω²x", meaning: "Defining equation" }
  - { eq: "x = x₀ sin ωt", meaning: "Displacement, starting from the centre" }
  - { eq: "v = ±ω√(x₀² − x²)", meaning: "Velocity at displacement x" }
  - { eq: "E = ½mω²x₀²", meaning: "Total energy" }
faq:
  - { q: "When do I use sine and when cosine?", a: "Use sine if timing starts at the equilibrium position, and cosine if it starts at maximum displacement." }
  - { q: "What is critical damping good for?", a: "It returns a system to equilibrium in the shortest time without oscillating, which suits car suspension and needle instruments." }
related: [circular-motion, energy-stores, stationary-waves]
notes_pdf: null
---

## The big idea

If the restoring force is **proportional to displacement** and points **back to the centre**, the motion is simple harmonic: **a = −ω²x**.

## What happens where

| | At the centre | At the ends |
|---|---|---|
| Speed | maximum, ωx₀ | zero |
| Acceleration | zero | maximum, ω²x₀ |
| Kinetic energy | maximum | zero |
| Potential energy | minimum | maximum |

## Exam checklist

- The **minus sign** in a = −ω²x shows opposite directions.
- Period does **not** depend on amplitude.
- Set your calculator to **radians**.

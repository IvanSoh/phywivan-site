---
title: "The photoelectric effect"
slug: photoelectric-effect
canonical_syllabus: a-level-9702
chapter: quantum
syllabi:
  - { code: "9702", section: "22.2", verified: true }
sim: photoelectric
summary: "Shine light of different frequencies on three metals and find out why brighter light is not always enough."
status: live
seeing: "Light arrives in packets called photons, each with energy hf. An electron can escape only if a single photon gives it at least the work function. Below the threshold frequency nothing happens, however bright the light. Above it, any extra energy becomes kinetic energy."
try_this:
  - "Choose zinc and use visible light. Raise the number of photons to the maximum. Do any electrons leave?"
  - "For calcium, find the lowest frequency that releases electrons."
  - "Above the threshold, change only the number of photons. Does the maximum kinetic energy change?"
  - "Compare the graphs for the three metals. What stays the same?"
exam_question:
  stem: "Light of frequency 1.2 × 10¹⁵ Hz falls on a metal with a work function of 3.7 × 10⁻¹⁹ J. Calculate the maximum kinetic energy of the photoelectrons. h = 6.63 × 10⁻³⁴ J s."
  marks: 2
  paper: "Paper 4"
  mark_scheme:
    - "hf = 6.63 × 10⁻³⁴ × 1.2 × 10¹⁵ = 7.96 × 10⁻¹⁹ J"
    - "KEmax = 7.96 × 10⁻¹⁹ − 3.7 × 10⁻¹⁹ = 4.3 × 10⁻¹⁹ J"
common_mistake:
  wrong: "Brighter light gives faster electrons."
  why: "Brighter light of the same frequency means more photons each second, so more electrons. Each photon still has the same energy, so the maximum speed does not change."
questions:
  - level: easy
    stem: "State what is meant by a photon."
    marks: 1
    mark_scheme:
      - "A quantum (discrete packet) of electromagnetic energy"
  - level: easy
    stem: "Define work function energy."
    marks: 1
    mark_scheme:
      - "The minimum energy needed to remove an electron from the surface of a metal"
  - level: medium
    stem: "Calculate the energy, in eV, of a photon of wavelength 450 nm. h = 6.63 × 10⁻³⁴ J s, c = 3.00 × 10⁸ m/s."
    marks: 3
    mark_scheme:
      - "E = hc ÷ λ = 6.63 × 10⁻³⁴ × 3.00 × 10⁸ ÷ 450 × 10⁻⁹"
      - "= 4.42 × 10⁻¹⁹ J"
      - "÷ 1.60 × 10⁻¹⁹ = 2.8 eV"
  - level: exam
    stem: "State two observations of the photoelectric effect that the wave model of light cannot explain."
    marks: 2
    mark_scheme:
      - "There is a threshold frequency below which no electrons are emitted, whatever the intensity"
      - "Maximum kinetic energy depends on frequency and not on intensity (or: emission is instantaneous even at low intensity)"
definitions:
  - { term: "Photon", definition: "A quantum of electromagnetic energy." }
  - { term: "Work function energy", definition: "The minimum energy needed to remove an electron from the surface of a metal." }
  - { term: "Threshold frequency", definition: "The minimum frequency of radiation that causes emission of electrons from a surface." }
equations:
  - { eq: "E = hf = hc ÷ λ", meaning: "Energy of a photon" }
  - { eq: "hf = Φ + ½mv²max", meaning: "Photoelectric equation" }
  - { eq: "Φ = hf₀", meaning: "Work function and threshold frequency" }
faq:
  - { q: "Why do electrons come out with different speeds?", a: "Electrons at the surface need only the work function to escape. Those from deeper down lose more energy on the way out." }
  - { q: "What is the gradient of KEmax against f?", a: "The Planck constant h, for every metal. Only the intercept, −Φ, changes." }
related: [electromagnetic-spectrum, nuclear-atom]
notes_pdf: null
---

## The big idea

**One photon, one electron.** If hf is at least Φ, the electron escapes and keeps the rest as kinetic energy: **hf = Φ + ½mv²max**.

## Frequency and intensity do different jobs

| Change (above the threshold) | Electrons per second | Maximum kinetic energy |
|---|---|---|
| Higher intensity, same frequency | More | Same |
| Higher frequency, same intensity | Fewer photons arrive | Higher |

## Exam checklist

- 1 eV = **1.60 × 10⁻¹⁹ J**.
- Graph of KEmax against f: gradient **h**, x-intercept **f₀**, y-intercept **−Φ**.
- Always say a photon gives **all** its energy to **one** electron.

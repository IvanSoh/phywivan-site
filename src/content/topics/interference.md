---
title: Superposition and interference
slug: interference
canonical_syllabus: a-level-9702
chapter: waves
syllabi:
  - { code: "9702", section: "8.3", verified: true }
sim: double-slit
sim_params: "lam=650&a=0.50&D=2.0&ph=0&y=2.60"
summary: Two slits, one laser, a pattern of bright and dark fringes. Move the slits, the screen and the wavelength, track the path difference at any point, and master λ = ax/D.
status: live
seeing: "Light from the two slits spreads out and overlaps. Where crest meets crest the waves add (bright fringe); where crest meets trough they cancel (dark fringe). The top view is drawn larger than life so you can see the waves. The screen on the right is at real scale: drag P up and down and watch the path difference change by one whole wavelength from one bright fringe to the next."
try_this:
  - "With λ = 650 nm, a = 0.50 mm and D = 2.0 m, read the fringe separation x. Now double **D** to 3.0 m… then predict what happens if you halve **a** instead. Check it."
  - "Press **P to next bright fringe** three times. What happens to the path difference each time? What is it at the 3rd bright fringe?"
  - "Switch the sources to **Antiphase**. What is at the centre now, and why? Find the path difference at the new first bright fringe."
exam_question:
  stem: "Light of wavelength 590 nm passes through two slits 0.30 mm apart. Fringes are seen on a screen 1.8 m from the slits. Calculate the fringe separation."
  marks: 3
  paper: "Paper 2"
  mark_scheme:
    - "Convert to metres: λ = 590 × 10⁻⁹ m, a = 0.30 × 10⁻³ m"
    - "x = λD / a = (590 × 10⁻⁹ × 1.8) ÷ (0.30 × 10⁻³)"
    - "x = 3.5 × 10⁻³ m (3.5 mm)"
common_mistake:
  wrong: "x = 590 × 1.8 ÷ 0.30 = 3540."
  why: "Mixing nm, mm and m. Put every length in metres first (nm → × 10⁻⁹, mm → × 10⁻³), then the answer comes out in metres: 3.5 × 10⁻³ m."
questions:
  - level: easy
    stem: "State the principle of superposition."
    marks: 2
    mark_scheme:
      - "When two (or more) waves meet at a point"
      - "the resultant displacement is the sum of the individual displacements"
  - level: easy
    stem: "State what is meant by two sources being coherent."
    marks: 1
    mark_scheme:
      - "They have a constant phase difference (so they must have the same frequency)"
  - level: medium
    stem: "Two coherent sources S₁ and S₂ emit water waves in phase with wavelength 2.0 cm. A point P is 14.0 cm from S₁ and 17.0 cm from S₂. State and explain what is observed at P."
    marks: 3
    mark_scheme:
      - "Path difference = 17.0 − 14.0 = 3.0 cm"
      - "= 1.5 λ (an odd number of half wavelengths)"
      - "Waves arrive in antiphase: destructive interference, minimum (near-zero) amplitude at P"
  - level: medium
    stem: "In a double-slit experiment the distance across 10 fringe separations is 12.0 mm. The slits are 0.50 mm apart and the screen is 1.20 m away. Calculate the wavelength of the light."
    marks: 3
    mark_scheme:
      - "x = 12.0 ÷ 10 = 1.20 mm"
      - "λ = ax / D = (0.50 × 10⁻³ × 1.20 × 10⁻³) ÷ 1.20"
      - "λ = 5.0 × 10⁻⁷ m (500 nm)"
  - level: exam
    stem: "Two loudspeakers 1.5 m apart are connected to the same signal generator at 680 Hz. The speed of sound is 340 m s⁻¹. A student walks along a line parallel to the speakers, 8.0 m away. Calculate the distance between neighbouring loud points."
    marks: 3
    mark_scheme:
      - "λ = v ÷ f = 340 ÷ 680 = 0.50 m"
      - "x = λD / a = 0.50 × 8.0 ÷ 1.5"
      - "x = 2.7 m"
  - level: exam
    stem: "In a double-slit experiment with red light, state the effect on the fringe separation of: (a) halving the slit separation, (b) using blue light, (c) moving the screen further from the slits."
    marks: 3
    mark_scheme:
      - "(a) fringe separation doubles (x ∝ 1/a)"
      - "(b) fringes closer together: blue has a shorter wavelength (x ∝ λ)"
      - "(c) fringes further apart (x ∝ D)"
  - level: exam
    stem: "Explain why two separate filament lamps shining on the same screen do not produce an observable interference pattern."
    marks: 2
    mark_scheme:
      - "The lamps are not coherent: light is emitted in random bursts, so the phase difference is not constant"
      - "Any pattern changes far too quickly to be seen (lamps also emit many wavelengths)"
past_papers:
  - { paper: "TODO", session: "TODO", question: "TODO", url: "", verified: false }
definitions:
  - { term: "Principle of superposition", definition: "When two or more waves meet at a point, the resultant displacement is the sum of the individual displacements." }
  - { term: "Interference", definition: "The superposition of coherent waves, giving a pattern of regions with larger and smaller amplitude." }
  - { term: "Coherent", definition: "Waves or sources with a constant phase difference (and therefore the same frequency)." }
  - { term: "Monochromatic", definition: "Light of a single wavelength (single frequency)." }
  - { term: "Path difference", definition: "The difference in the distances travelled by two waves from their sources to a point." }
  - { term: "Phase difference", definition: "How far one wave is ahead of another in its cycle, in degrees or radians. One whole wavelength of path difference = 360° (2π rad)." }
  - { term: "Constructive interference", definition: "Waves arrive in phase (path difference nλ for in-phase sources), so the amplitude is a maximum." }
  - { term: "Destructive interference", definition: "Waves arrive in antiphase (path difference (n + ½)λ for in-phase sources), so the amplitude is a minimum." }
  - { term: "Fringe separation, x", definition: "The distance between the centres of two neighbouring bright (or dark) fringes." }
equations:
  - { eq: "λ = ax / D", meaning: "Double slit. a = slit separation, x = fringe separation, D = slits to screen. Valid when D ≫ a" }
  - { eq: "path difference = nλ", meaning: "Constructive (bright), sources in phase, n = 0, 1, 2 …" }
  - { eq: "path difference = (n + ½)λ", meaning: "Destructive (dark), sources in phase" }
  - { eq: "phase difference = (path difference ÷ λ) × 360°", meaning: "Convert a path difference into a phase difference" }
  - { eq: "v = fλ", meaning: "Find λ for sound or microwaves before using λ = ax/D" }
faq:
  - { q: "Why use a laser?", a: "A laser is monochromatic and coherent, so the fringes are sharp and steady. With a filament lamp you need a colour filter and a single slit in front of the double slit, so that both slits are lit by the same wavefront and stay coherent." }
  - { q: "Why measure across several fringes?", a: "One fringe separation is only a few millimetres, so the percentage uncertainty is large. Measuring across 10 fringes and dividing by 10 makes it much smaller." }
  - { q: "Does λ = ax/D always work?", a: "Only when the screen is far away compared with the slit separation (D ≫ a), so the angles are small. For light this is easily true; for sound and microwaves check it before trusting the answer." }
  - { q: "Why is the centre dark when the sources are in antiphase?", a: "At the centre the path difference is zero, so the waves arrive with the same phase difference they left with: 180°. Crest meets trough and they cancel." }
related: [stationary-waves, diffraction-grating, wave-properties]
notes_pdf: null
---

## The big idea

When two waves meet, their displacements **add** (the principle of superposition). If two sources keep a **constant phase difference**, the places where they add and cancel stay still, so you see a steady pattern: that is **interference**.

## Path difference decides everything

For two sources **in phase**:

| Path difference | Waves arrive | Result |
|---|---|---|
| 0, λ, 2λ … (nλ) | in phase | constructive: maximum (bright, loud) |
| ½λ, 1½λ … ((n + ½)λ) | in antiphase | destructive: minimum (dark, quiet) |

If the sources are in **antiphase**, swap the two rows.

## To see clear fringes you need

1. **Coherent** sources: constant phase difference.
2. Waves that **overlap**, so the slits must be narrow enough to diffract the light.
3. Similar **amplitudes**, so the dark fringes are really dark.
4. For light: **monochromatic** light makes sharp fringes.

## Young's double slit

**λ = ax / D**, so the fringe separation x = λD / a.

- Bigger λ or bigger D → fringes **further apart**.
- Bigger a → fringes **closer together**.
- All lengths in metres. Typical: λ ≈ 600 nm, a ≈ 0.5 mm, D ≈ 2 m, x ≈ 2–3 mm.

## Four ways to show two-source interference

- **Water waves:** two dippers on one vibrating bar in a ripple tank; you see still lines of calm water.
- **Sound:** two speakers on one signal generator; walk past them and hear loud and quiet spots.
- **Microwaves:** a transmitter, a double-slit metal plate and a detector moved along a line.
- **Light:** a laser through a double slit onto a screen.

**Safety:** never look along a laser beam, even a weak one. Its light is focused onto a tiny spot on your retina.

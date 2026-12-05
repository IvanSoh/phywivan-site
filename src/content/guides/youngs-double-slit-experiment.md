---
title: "Young's double-slit experiment explained: λ = ax/D"
description: How the double-slit experiment works, what each symbol in λ = ax/D means, how to measure the wavelength of light, and the unit mistakes to avoid.
slug: youngs-double-slit-experiment
published: 2026-12-05
level: A-Level
lab: { url: "/a-level-9702/waves/interference/?lam=635&a=0.25&D=1.5&ph=0&y=3.81", label: Double-slit interference lab }
related: [path-difference-and-phase-difference, a-level-physics-paper-5-planning, suvat-equations]
faq:
  - { q: "What does each symbol in λ = ax/D mean?", a: "λ is the wavelength, a is the distance between the centres of the two slits, x is the fringe separation and D is the distance from the slits to the screen." }
  - { q: "Why do the fringes get further apart when the screen moves away?", a: "x = λD/a, so the fringe separation is proportional to D. The same angles spread over a longer distance." }
  - { q: "Can I use λ = ax/D for sound or microwaves?", a: "Yes, as long as the screen (or detector line) is far away compared with the source separation, so the angles are small." }
---

Shine a laser through two narrow slits and you don't get two bright lines on the screen. You get a row of bright and dark **fringes**. That pattern is proof that light is a wave, and it gives you one of the most tested equations in A-Level Physics.

## What is happening

Each slit diffracts the light, so the two beams spread out and overlap. Because both slits are lit by the same laser, the two sources are **coherent**: they keep a constant phase difference.

- Where the waves arrive **in phase** (path difference 0, λ, 2λ …), they add up: a **bright fringe**.
- Where they arrive **in antiphase** (path difference ½λ, 1½λ …), they cancel: a **dark fringe**.

The full story of path difference is in [path difference and phase difference](/guides/path-difference-and-phase-difference/).

## The equation

**λ = ax / D**, which rearranges to **x = λD / a**

| Symbol | Meaning | Typical value |
|---|---|---|
| λ | wavelength of the light | 400–700 nm |
| a | slit separation (centre to centre) | 0.2–1 mm |
| x | fringe separation (bright to next bright) | 1–5 mm |
| D | slits to screen | 1–3 m |

It only works when D is much bigger than a, which is always true for light.

## Worked example

A red laser of wavelength 635 nm shines on two slits 0.25 mm apart. The screen is 1.5 m away. Find the fringe separation.

1. Convert to metres: λ = 635 × 10⁻⁹ m, a = 0.25 × 10⁻³ m.
2. x = λD / a = (635 × 10⁻⁹ × 1.5) ÷ (0.25 × 10⁻³)
3. x = 3.81 × 10⁻³ m ≈ **3.8 mm**

[Open this exact setup in the lab](/a-level-9702/waves/interference/?lam=635&a=0.25&D=1.5&ph=0&y=3.81). The point P sits on the first bright fringe, one fringe separation from the centre, where the path difference is exactly one wavelength.

## How the pattern changes

- **Longer wavelength** (red instead of blue): fringes further apart.
- **Screen further away** (bigger D): fringes further apart, and dimmer.
- **Slits closer together** (smaller a): fringes further apart.

A quick check: anything that makes x bigger is on the top of λD/a.

## Measuring the wavelength in the lab

1. Measure D with a metre rule or tape. It is large, so its percentage uncertainty is small.
2. Measure across **several fringes** (say 10 fringe separations) and divide. One fringe is only a few millimetres, so measuring many cuts the percentage uncertainty.
3. Take a from the slide's label or measure it with a travelling microscope.
4. λ = ax / D.

**Safety:** never look along the laser beam. Even a low-power laser can damage your retina.

## The mistake everyone makes

Writing x = 635 × 1.5 ÷ 0.25 and getting 3810. Mixing nanometres, millimetres and metres gives nonsense. Put **every length in metres** first, and the answer comes out in metres.

## Try it yourself

The [double-slit lab](/a-level-9702/waves/interference/) lets you change λ, a and D and watch the fringes move at real scale. Drag P along the screen and the path difference updates live. Try predicting x before you move a slider.

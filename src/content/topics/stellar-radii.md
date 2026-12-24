---
title: "Measuring the size of a star"
slug: stellar-radii
canonical_syllabus: a-level-9702
chapter: medical-astronomy
syllabi:
  - { code: "9702", section: "25.2", verified: true }
sim: star-radius
summary: "Change a star’s temperature and radius, and use its colour and luminosity to work out how big it is."
status: live
seeing: "A hotter star has its peak at a shorter wavelength, so it looks bluer. That peak gives the surface temperature. The total power depends on both the temperature and the size, so once you know the luminosity and the temperature, you can calculate the radius."
try_this:
  - "Raise the temperature. Which way does the peak move, and what happens to the colour?"
  - "Double the radius at the same temperature. What happens to the luminosity?"
  - "Double the temperature at the same radius. Compare the effect."
  - "Choose Sirius A. Use L and T to calculate its radius, then check it."
exam_question:
  stem: "A star has luminosity 9.6 × 10²⁷ W and surface temperature 9900 K. Calculate its radius. σ = 5.67 × 10⁻⁸ W m⁻² K⁻⁴."
  marks: 3
  paper: "Paper 4"
  mark_scheme:
    - "L = 4πσr²T⁴, so r² = L ÷ (4πσT⁴)"
    - "r² = 9.6 × 10²⁷ ÷ (4π × 5.67 × 10⁻⁸ × 9900⁴) = 1.40 × 10¹⁸"
    - "r = 1.2 × 10⁹ m"
common_mistake:
  wrong: "Red stars are hotter because red means hot."
  why: "For stars it is the other way round. Red stars are the coolest, with surfaces near 3000 K. Blue stars are the hottest."
questions:
  - level: easy
    stem: "Define the luminosity of a star."
    marks: 1
    mark_scheme:
      - "The total power of radiation emitted by the star"
  - level: easy
    stem: "State Wien’s displacement law."
    marks: 1
    mark_scheme:
      - "The wavelength of maximum intensity is inversely proportional to the thermodynamic temperature"
  - level: medium
    stem: "The Sun has a surface temperature of 5800 K and a peak wavelength of 500 nm. A star has a peak wavelength of 290 nm. Calculate its surface temperature."
    marks: 2
    mark_scheme:
      - "T = 5800 × 500 ÷ 290"
      - "= 1.0 × 10⁴ K"
  - level: exam
    stem: "A star of luminosity 3.8 × 10²⁶ W is 4.0 × 10¹⁷ m from the Earth. Calculate the radiant flux intensity at the Earth."
    marks: 2
    mark_scheme:
      - "F = L ÷ (4πd²) = 3.8 × 10²⁶ ÷ (4π × (4.0 × 10¹⁷)²)"
      - "= 1.9 × 10⁻¹⁰ W m⁻²"
definitions:
  - { term: "Luminosity", definition: "The total power of radiation emitted by a star. Unit: W." }
  - { term: "Radiant flux intensity", definition: "Power received per unit area at right angles to the radiation. Unit: W m⁻²." }
  - { term: "Standard candle", definition: "An astronomical object of known luminosity, used to find distances." }
equations:
  - { eq: "λmax ∝ 1 ÷ T", meaning: "Wien’s displacement law" }
  - { eq: "L = 4πσr²T⁴", meaning: "Stefan–Boltzmann law" }
  - { eq: "F = L ÷ (4πd²)", meaning: "Radiant flux intensity at distance d" }
faq:
  - { q: "How do astronomers find the luminosity?", a: "They measure the radiant flux intensity on Earth and the distance to the star, then use L = 4πd²F." }
  - { q: "Why can’t we measure the radius directly?", a: "Almost all stars are so far away that they look like points, even in large telescopes." }
related: [stars-and-universe, electromagnetic-spectrum]
notes_pdf: null
---

## The big idea

You cannot measure a star with a ruler, but its **light** gives you everything you need: colour gives **temperature**, brightness and distance give **luminosity**, and together they give **radius**.

## The three steps

1. Peak wavelength gives **T** (Wien): λmax × T is the same for every star.
2. Flux and distance give **L** (inverse square law): L = 4πd²F.
3. L and T give **r** (Stefan–Boltzmann): L = 4πσr²T⁴.

## Exam checklist

- T is in **kelvin**, and it is raised to the power **4**.
- Compare two stars with **ratios** to avoid needing constants.
- Hot stars are **blue**; cool stars are **red**.

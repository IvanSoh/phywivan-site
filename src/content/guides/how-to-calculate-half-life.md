---
title: How to calculate half-life (with worked examples)
description: Four ways to answer half-life questions in IGCSE and A-Level Physics, from counting half-lives to reading a decay graph, with worked examples.
slug: how-to-calculate-half-life
published: 2026-12-05
level: IGCSE and A-Level
lab: { url: /igcse-0625/nuclear-physics/half-life/, label: Radioactive decay and half-life lab }
related: [background-radiation-and-count-rate, igcse-physics-equations, how-to-revise-igcse-physics]
faq:
  - { q: "What is the definition of half-life?", a: "The time taken for half of the undecayed nuclei in a sample to decay, or for the activity (or count rate) to fall to half its value." }
  - { q: "Does half-life depend on the amount of material?", a: "No. A bigger sample of the same isotope has a higher activity, but exactly the same half-life." }
  - { q: "Do I subtract background radiation before halving?", a: "Yes. Always find the corrected count rate (measured minus background) first, then halve that." }
---

Half-life questions look different every year, but almost all of them are one of four types. Learn to spot the type and the method follows.

**Half-life** is the time taken for half of the undecayed nuclei in a sample to decay. The activity and the count rate halve in the same time, so the method is identical whichever quantity the question gives you.

## Type 1: count the half-lives

Use this when the time is a whole number of half-lives.

1. Number of half-lives = time ÷ half-life.
2. Halve the starting value that many times.

**Worked example.** A sample contains 80 g of a radioactive isotope with a half-life of 6 hours. How much is left after 24 hours?

- 24 ÷ 6 = 4 half-lives
- 80 → 40 → 20 → 10 → **5 g**

Writing the arrows is worth it: examiners can give method marks for them even if you slip at the end.

## Type 2: find the half-life from two values

Work out how many times the value has halved, then divide the time by that number.

**Worked example.** The activity of a source falls from 1200 Bq to 75 Bq in 20 days. Find the half-life.

- 1200 ÷ 75 = 16 = 2⁴, so it has halved 4 times
- Half-life = 20 ÷ 4 = **5 days**

## Type 3: read it from a decay graph

1. Read the starting value on the y-axis (N₀, activity or count rate).
2. Find half of it, go across to the curve, then down to the time axis.
3. Repeat from a different starting point, such as from ½N₀ down to ¼N₀. The time should be the same.
4. Average your readings and quote that as the half-life.

Draw the construction lines on the graph. They show the examiner your method, and they stop you reading the wrong gridline.

## Type 4: a time that isn't a whole number of half-lives (A-Level)

Use N = N₀ × (½)^(t / t½), or N = N₀e^(−λt) with λ = ln 2 ÷ t½.

**Worked example.** 1000 nuclei, half-life 5.0 minutes. How many are left after 12 minutes?

- N = 1000 × (½)^(12 ÷ 5.0) = 1000 × (½)^2.4
- N = **190 nuclei** (to 2 s.f.)

To find the time for the sample to fall to a given fraction, use logs. For example, iodine-131 has a half-life of about 8.0 days. To fall to 10 % takes t = 8.0 × log₂(10) ≈ **27 days**.

## Three mistakes that cost marks

- **Dividing by the number of half-lives.** After 4 half-lives you divide by 2⁴ = 16, not by 4.
- **Forgetting background radiation.** Subtract background from the measured count rate *before* halving. See [background radiation and count rate](/guides/background-radiation-and-count-rate/).
- **Thinking the sample is "used up" after two half-lives.** After 2 half-lives a quarter is still left. The curve never reaches zero in a fixed time.

## See it happen

In the [half-life lab](/igcse-0625/nuclear-physics/half-life/), hundreds of nuclei decay at random while the graph draws itself. Pause when the counter reaches half and read the timer. Then change the number of nuclei and watch how randomness smooths out as the sample gets larger.

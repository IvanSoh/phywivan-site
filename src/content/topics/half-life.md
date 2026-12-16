---
title: Radioactive decay and half-life
slug: half-life
canonical_syllabus: igcse-0625
chapter: nuclear-physics
syllabi:
  - { code: "0625", section: "5.2", verified: true }
  - { code: "Edexcel", section: "7b", verified: true }
  - { code: "9702", section: "23.2", verified: true }
sim: radioactive-decay
sim_params: "hl=4&n=400"
summary: Watch hundreds of nuclei decay at random, see why the number left always halves in the same time, and practise the half-life questions that come up in the exam.
status: live
seeing: "Every nucleus has the same chance of decaying in each second. With hundreds of nuclei, that randomness averages out, so the number left halves every half-life. That is why the curve is exponential, not a straight line."
try_this:
  - "Set the half-life to 4 s and press **Play**. Pause when the counter shows about 200. Does the timer read close to 4 s?"
  - "Reset with 100 nuclei, then with 900. Which curve follows the dashed line more closely, and why?"
  - "Before pressing **+1 half-life** three times, predict the fraction left. Then check."
exam_question:
  stem: "A radioactive source has an activity of 640 Bq. Its half-life is 3.0 days. Calculate its activity after 12 days."
  marks: 3
  paper: "Paper 4"
  mark_scheme:
    - "Number of half-lives = 12 ÷ 3.0 = 4"
    - "640 → 320 → 160 → 80 → 40"
    - "Activity = 40 Bq"
common_mistake:
  wrong: "640 ÷ 4 = 160 Bq."
  why: "Dividing by the number of half-lives instead of halving four times. Each half-life divides by 2, so four half-lives divide by 2⁴ = 16."
questions:
  - level: easy
    stem: "Define the term half-life."
    marks: 1
    mark_scheme:
      - "The time taken for half of the undecayed nuclei in a sample to decay (or for the activity / count rate to halve)"
  - level: easy
    stem: "A sample contains 800 undecayed nuclei. The half-life is 5 minutes. How many undecayed nuclei remain after 10 minutes?"
    marks: 2
    mark_scheme:
      - "10 min = 2 half-lives"
      - "800 → 400 → 200 nuclei"
  - level: medium
    stem: "The count rate from a source falls from 240 counts/min to 30 counts/min in 36 hours. Background radiation is negligible. Calculate the half-life."
    marks: 3
    mark_scheme:
      - "240 → 120 → 60 → 30"
      - "= 3 half-lives"
      - "Half-life = 36 ÷ 3 = 12 hours"
  - level: medium
    stem: "A detector measures 75 counts/min near a source. The background count rate is 15 counts/min. The half-life of the source is 2 hours. Predict the measured count rate after 4 hours."
    marks: 3
    mark_scheme:
      - "Corrected count rate = 75 − 15 = 60 counts/min"
      - "4 h = 2 half-lives, so 60 → 30 → 15 counts/min"
      - "Measured = 15 + 15 = 30 counts/min"
  - level: exam
    stem: "A radioactive tracer is injected into a patient so doctors can follow it with a detector outside the body. Explain why the tracer should have a short half-life, but not too short."
    marks: 3
    mark_scheme:
      - "Short: activity in the body falls quickly, so the patient receives a smaller dose / less exposure"
      - "Not too short: it must stay active long enough to be prepared, transported and injected"
      - "…and still be detectable for the length of the procedure"
  - level: exam
    syllabus: "9702 only"
    stem: "Iodine-131 has a half-life of 8.0 days. (a) Calculate its decay constant in s⁻¹. (b) Calculate the fraction of a sample remaining after 20 days."
    marks: 4
    mark_scheme:
      - "(a) λ = ln 2 ÷ t½ = 0.693 ÷ (8.0 × 86 400 s)"
      - "λ = 1.0 × 10⁻⁶ s⁻¹"
      - "(b) N/N₀ = (½)^(20/8.0) = 2^−2.5 (or e^(−λt))"
      - "Fraction remaining = 0.18"
past_papers:
  - { paper: "TODO", session: "TODO", question: "TODO", url: "", verified: false }
definitions:
  - { term: "Radioactive decay", definition: "The spontaneous and random emission of radiation (α, β or γ) from an unstable nucleus." }
  - { term: "Random", definition: "It is impossible to predict which nucleus will decay next, or when a particular nucleus will decay." }
  - { term: "Spontaneous", definition: "Decay is not affected by external conditions such as temperature, pressure or chemical state." }
  - { term: "Half-life", definition: "The time taken for half of the undecayed nuclei in a sample to decay, or for the activity to fall to half its value." }
  - { term: "Activity", definition: "The number of nuclei that decay per second. Unit: becquerel (Bq)." }
  - { term: "Becquerel (Bq)", definition: "One decay per second." }
  - { term: "Count rate", definition: "The number of counts recorded by a detector per unit time. It is less than the activity because the detector only catches some of the radiation." }
  - { term: "Background radiation", definition: "Radiation present all the time from natural sources (rocks, radon gas, cosmic rays) and artificial sources (medical, nuclear industry)." }
  - { term: "Corrected count rate", definition: "Measured count rate minus background count rate. Always correct before working out a half-life." }
  - { term: "Decay constant (λ)", definition: "The probability per unit time that a nucleus will decay. (9702)" }
equations:
  - { eq: "N = N₀ × (½)ⁿ,  n = t ÷ t½", meaning: "Number left after n half-lives" }
  - { eq: "corrected count rate = measured − background", meaning: "Remove background first" }
  - { eq: "A = λN", meaning: "Activity from decay constant and number of nuclei", syllabus: "9702" }
  - { eq: "N = N₀ e^(−λt)", meaning: "Exponential decay (also for A and count rate)", syllabus: "9702" }
  - { eq: "t½ = ln 2 ÷ λ ≈ 0.693 ÷ λ", meaning: "Half-life from decay constant", syllabus: "9702" }
faq:
  - { q: "Does half-life depend on how much material there is?", a: "No. A 1 g sample and a 1 kg sample of the same isotope have the same half-life. The larger sample just has a higher activity." }
  - { q: "Can heating a source change its half-life?", a: "No. Radioactive decay is spontaneous, so temperature, pressure and chemical reactions have no effect on it." }
  - { q: "Why doesn't the count drop to exactly half every time?", a: "Decay is random. With small numbers of nuclei the result fluctuates; with large numbers it follows the smooth curve closely." }
related: [beta-minus-decay, lenzs-law, momentum]
notes_pdf: null
---

## The big idea

Every unstable nucleus has the **same chance of decaying in each second**, and nothing you do to it changes that chance. You can't predict which nucleus goes next, but with millions of nuclei the randomness averages out, so the number left falls in a smooth, predictable **exponential** curve.

## Half-life in one picture

After each half-life, **half of whatever is left** decays:

| Half-lives passed | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Fraction left | 1 | ½ | ¼ | ⅛ | ¹⁄₁₆ |

The curve never reaches zero in a fixed time. It keeps halving.

## Reading half-life from a graph

1. Read the starting value (N₀, activity or corrected count rate).
2. Find half of it on the y-axis and read across to the curve, then down to the time axis.
3. Repeat from any other point: the time to halve is always the same. Use two or three readings and average them.

## Exam checklist

- Subtract **background** before halving.
- Count half-lives first (time ÷ half-life), then halve that many times.
- Activity, count rate and number of nuclei all halve in the same half-life.
- Say "**random**" (can't predict which/when) and "**spontaneous**" (not affected by conditions). They are different marks.

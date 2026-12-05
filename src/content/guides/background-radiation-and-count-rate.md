---
title: Background radiation and corrected count rate
description: What background radiation is, where it comes from, how to measure it, and how to correct a count rate before you work out a half-life.
slug: background-radiation-and-count-rate
published: 2026-12-05
level: IGCSE and A-Level
lab: { url: /igcse-0625/nuclear-physics/half-life/, label: Radioactive decay and half-life lab }
related: [how-to-calculate-half-life, igcse-physics-equations, how-to-revise-igcse-physics]
faq:
  - { q: "What is the corrected count rate?", a: "The measured count rate minus the background count rate. It is the part of the count that comes from the source alone." }
  - { q: "Why do readings from a radioactive source keep changing?", a: "Radioactive decay is random, so the number of decays each second varies. Take readings over a longer time, or repeat and average." }
  - { q: "What is the largest source of background radiation?", a: "For most people it is radon gas, which seeps out of rocks and soil. The exact share depends on where you live." }
---

A Geiger–Müller tube clicks even when there is no radioactive source anywhere near it. That is **background radiation**, the low level of ionising radiation that is around us all the time.

## Where it comes from

**Natural sources** (most of it):
- **Radon gas** from rocks and soil, usually the largest single source
- **Rocks and buildings** containing radioactive isotopes
- **Cosmic rays** from space
- **Food and drink**: small amounts of radioactive isotopes such as potassium-40

**Artificial sources:**
- **Medical** uses: X-rays, CT scans, radiotherapy
- Nuclear power, past weapons testing and accidents (a very small share)

## Why it matters in calculations

The detector cannot tell which counts come from your source and which come from the background. So before you do anything else:

**corrected count rate = measured count rate − background count rate**

Only the corrected count rate halves every half-life. The background stays the same.

## Worked example

The background count rate in a lab is 24 counts per minute. With a source in place, the detector reads 184 counts per minute. The half-life of the source is 3.0 hours. What will the detector read after 9.0 hours?

1. Corrected count rate = 184 − 24 = 160 counts/min
2. 9.0 h ÷ 3.0 h = 3 half-lives: 160 → 80 → 40 → 20 counts/min
3. Add the background back on: 20 + 24 = **44 counts/min**

The common wrong answer is 184 ÷ 8 = 23 counts/min, which is *less than the background on its own*. That is a useful check: a reading can never fall below the background.

## Measuring background radiation

1. Remove all sources from the room.
2. Count for a **long time**, for example 10 minutes, and divide to get counts per minute.
3. Repeat and take an average.

Counting for longer matters because decay is **random**: count for a short time and the result jumps about. The more counts you record, the smaller the effect of that randomness.

## Random and spontaneous

Two words that are worth separate marks:
- **Random:** you cannot predict which nucleus will decay next, or when.
- **Spontaneous:** decay is not affected by temperature, pressure or chemical changes.

## See randomness for yourself

Run the [half-life lab](/igcse-0625/nuclear-physics/half-life/) with 100 nuclei, then with 900. The bigger sample follows the theory curve much more closely, for the same reason that counting for longer gives a better background reading. Then practise the full method in [how to calculate half-life](/guides/how-to-calculate-half-life/).

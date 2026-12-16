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

<figure class="fig"><div class="figscroll"><svg viewBox="0 0 420 184" style="min-width:420px" role="img" aria-labelledby="background-radiation-and-count-rate-fig-title background-radiation-and-count-rate-fig-desc"><title id="background-radiation-and-count-rate-fig-title">Background and source in a detector reading</title><desc id="background-radiation-and-count-rate-fig-desc">Bar diagram of a detector reading split into background and source, at the start and after three half-lives.</desc><text x="86.0" y="47.0" class="fk" text-anchor="end" font-weight="500" font-size="13">At the start</text><rect x="96.0" y="30.0" width="28.8" height="26.0" rx="2" class="m fl"  stroke-width="1.5"/><rect x="124.8" y="30.0" width="192.0" height="26.0" rx="2" class="k fk"  stroke-width="1.5"/><text x="110.4" y="72.0" class="fm" text-anchor="middle" font-weight="400" font-size="13">24</text><text x="220.8" y="72.0" class="fk" text-anchor="middle" font-weight="600" font-size="13">160</text><text x="324.8" y="47.0" class="fa" text-anchor="start" font-weight="600" font-size="13">reads 184</text><text x="86.0" y="109.0" class="fk" text-anchor="end" font-weight="500" font-size="13">After 9.0 h</text><rect x="96.0" y="92.0" width="28.8" height="26.0" rx="2" class="m fl"  stroke-width="1.5"/><rect x="124.8" y="92.0" width="24.0" height="26.0" rx="2" class="k fk"  stroke-width="1.5"/><text x="110.4" y="134.0" class="fm" text-anchor="middle" font-weight="400" font-size="13">24</text><text x="136.8" y="134.0" class="fk" text-anchor="middle" font-weight="600" font-size="13">20</text><text x="156.8" y="109.0" class="fa" text-anchor="start" font-weight="600" font-size="13">reads 44</text><rect x="96.0" y="160.0" width="12.0" height="12.0" rx="2" class="m fl"  stroke-width="1.5"/><text x="114.0" y="171.0" class="fm" text-anchor="start" font-weight="400" font-size="13">background, stays the same</text><rect x="292.0" y="160.0" width="12.0" height="12.0" rx="2" class="k fk"  stroke-width="1.5"/><text x="310.0" y="171.0" class="fm" text-anchor="start" font-weight="400" font-size="13">source, halves</text><text x="232.8" y="109.0" class="fm" text-anchor="start" font-weight="400" font-size="13">160 → 80 → 40 → 20</text></svg></div><figcaption>Counts per minute in the worked example. Only the source’s share halves, so the reading can never fall below the background of 24.</figcaption></figure>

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

---
title: "Series and parallel circuits: the rules for current, voltage and resistance"
description: The rules for current, voltage and resistance in series and parallel circuits for IGCSE Physics, with worked examples and the common mistakes.
slug: series-and-parallel-circuits
published: 2026-12-15
level: IGCSE
lab: { url: "/play/?exp=circuits&level=2", label: Circuits challenge }
related: [igcse-physics-equations, physics-command-words, how-to-revise-igcse-physics]
faq:
  - { q: "Is current the same everywhere in a series circuit?", a: "Yes. There is only one path, so the same current flows through every component." }
  - { q: "Is voltage the same across parallel branches?", a: "Yes. Each branch is connected directly across the supply, so each has the full supply voltage across it." }
  - { q: "Does adding a resistor in parallel increase the total resistance?", a: "No. It gives the current another path, so the total resistance goes down and the current from the supply goes up." }
---

Almost every circuit question comes down to six rules: three for series, three for parallel. Learn them as a table and you can check any answer in seconds.

## The six rules

| | Series | Parallel |
|---|---|---|
| **Current** | the same everywhere | splits between branches; branch currents add up to the total |
| **Voltage** | shared between components; adds up to the supply | the same across every branch |
| **Resistance** | R = R₁ + R₂ | 1/R = 1/R₁ + 1/R₂ |

<figure class="fig"><div class="figscroll"><svg viewBox="0 0 420 196" style="min-width:420px" role="img" aria-labelledby="series-and-parallel-circuits-fig-title series-and-parallel-circuits-fig-desc"><title id="series-and-parallel-circuits-fig-title">Series and parallel circuits compared</title><desc id="series-and-parallel-circuits-fig-desc">Two 3 ohm resistors connected to a 6 volt battery, first in series and then in parallel, with currents and voltages labelled.</desc><text x="52.0" y="16.0" class="fk" text-anchor="start" font-weight="600" font-size="13">Series</text><rect x="52.0" y="46.0" width="140.0" height="96.0" rx="2" class="k" fill="none" stroke-width="1.5"/><rect x="43.0" y="85.0" width="18.0" height="18.0" rx="0" class="l fb"  stroke-width="0"/><line x1="41.0" y1="90.0" x2="63.0" y2="90.0" class="k" stroke-width="1.5"/><line x1="46.0" y1="98.0" x2="58.0" y2="98.0" class="k" stroke-width="4"/><text x="36.0" y="98.0" class="fk" text-anchor="end" font-weight="500" font-size="12">6 V</text><rect x="76.0" y="38.0" width="44.0" height="16.0" rx="2" class="k fb"  stroke-width="1.5"/><text x="98.0" y="32.0" class="fk" text-anchor="middle" font-weight="500" font-size="12">3 Ω</text><text x="98.0" y="72.0" class="fk" text-anchor="middle" font-weight="600" font-size="12">3 V</text><rect x="130.0" y="38.0" width="44.0" height="16.0" rx="2" class="k fb"  stroke-width="1.5"/><text x="152.0" y="32.0" class="fk" text-anchor="middle" font-weight="500" font-size="12">3 Ω</text><text x="152.0" y="72.0" class="fk" text-anchor="middle" font-weight="600" font-size="12">3 V</text><line x1="140.0" y1="142.0" x2="104.0" y2="142.0" class="a" stroke-width="1.5"/><path d="M104.0 142.0 L110.4 139.1 L110.4 144.9 Z" class="a fa" stroke-width="1"/><text x="122.0" y="160.0" class="fa" text-anchor="middle" font-weight="600" font-size="12">1 A everywhere</text><text x="262.0" y="16.0" class="fk" text-anchor="start" font-weight="600" font-size="13">Parallel</text><rect x="262.0" y="46.0" width="60.0" height="96.0" rx="2" class="k" fill="none" stroke-width="1.5"/><rect x="322.0" y="46.0" width="60.0" height="96.0" rx="2" class="k" fill="none" stroke-width="1.5"/><rect x="253.0" y="85.0" width="18.0" height="18.0" rx="0" class="l fb"  stroke-width="0"/><line x1="251.0" y1="90.0" x2="273.0" y2="90.0" class="k" stroke-width="1.5"/><line x1="256.0" y1="98.0" x2="268.0" y2="98.0" class="k" stroke-width="4"/><text x="246.0" y="98.0" class="fk" text-anchor="end" font-weight="500" font-size="12">6 V</text><rect x="314.0" y="72.0" width="16.0" height="44.0" rx="2" class="k fb"  stroke-width="1.5"/><text x="336.0" y="92.0" class="fk" text-anchor="start" font-weight="500" font-size="12">3 Ω</text><text x="336.0" y="108.0" class="fk" text-anchor="start" font-weight="600" font-size="12">2 A</text><rect x="374.0" y="72.0" width="16.0" height="44.0" rx="2" class="k fb"  stroke-width="1.5"/><text x="396.0" y="92.0" class="fk" text-anchor="start" font-weight="500" font-size="12">3 Ω</text><text x="396.0" y="108.0" class="fk" text-anchor="start" font-weight="600" font-size="12">2 A</text><line x1="306.0" y1="142.0" x2="274.0" y2="142.0" class="a" stroke-width="1.5"/><path d="M274.0 142.0 L280.4 139.1 L280.4 144.9 Z" class="a fa" stroke-width="1"/><text x="290.0" y="160.0" class="fa" text-anchor="middle" font-weight="600" font-size="12">4 A in total</text><text x="52.0" y="186.0" class="fm" text-anchor="start" font-weight="400" font-size="11.5">shared: 3 V + 3 V = 6 V</text><text x="262.0" y="186.0" class="fm" text-anchor="start" font-weight="400" font-size="11.5">6 V across each branch</text><line x1="226.0" y1="8.0" x2="226.0" y2="190.0" class="l" stroke-width="1"/></svg></div><figcaption>Two 3 Ω resistors on a 6 V battery. In series the current is the same and the voltage is shared. In parallel the voltage is the same and the current is shared.</figcaption></figure>

## Worked example 1: series

A 12 V battery is connected to a 4 Ω resistor and a 2 Ω resistor in series.

1. Total resistance = 4 + 2 = 6 Ω
2. Current = V ÷ R = 12 ÷ 6 = **2 A**, the same through both
3. Voltage across the 4 Ω resistor = I × R = 2 × 4 = **8 V**
4. Voltage across the 2 Ω resistor = 2 × 2 = **4 V**

Check: 8 + 4 = 12 V, the supply voltage. The **larger** resistor takes the **larger** share of the voltage.

## Worked example 2: parallel

The same 12 V battery is connected to a 6 Ω resistor and a 3 Ω resistor in parallel.

1. Each branch has the full **12 V** across it
2. Current in the 6 Ω branch = 12 ÷ 6 = **2 A**
3. Current in the 3 Ω branch = 12 ÷ 3 = **4 A**
4. Current from the battery = 2 + 4 = **6 A**

Total resistance = V ÷ I = 12 ÷ 6 = **2 Ω**. The formula agrees: 1/R = 1/6 + 1/3 = 1/2, so R = 2 Ω.

Notice that 2 Ω is **smaller than either resistor**. That is always true in parallel, and it is a quick way to spot a wrong answer.

## Why houses are wired in parallel

- Every lamp gets the full mains voltage, so adding one does not dim the others.
- Each lamp has its own switch.
- If one lamp fails, the rest stay on.

In series, one broken lamp would open the only path and switch everything off.

## Common mistakes

- **Stopping at 1/R.** In example 2, 1/R = 1/2 is not the answer. Turn it over: R = 2 Ω.
- **Using the supply voltage for one series resistor.** In series, find the current first, then use V = IR for each component.
- **Saying current is "used up".** The current is the same before and after a resistor. It is energy that is transferred, not charge that is lost.
- **Adding parallel resistors.** 6 Ω and 3 Ω in parallel is 2 Ω, not 9 Ω.

## Predict the ammeter reading

In the [circuits challenge](/play/?exp=circuits&level=2) you get a battery and two resistors, predict the current, then watch the meter. For the full list of electricity equations, see the [IGCSE equations list](/guides/igcse-physics-equations/).

---
title: "SUVAT equations explained: how to choose the right one"
description: The five SUVAT equations of motion for A-Level Physics, when you can use them, how to pick the right one, and worked examples including a ball thrown upwards.
slug: suvat-equations
published: 2026-12-05
level: A-Level
notes: a-level-kinematics
related: [a-level-physics-paper-5-planning, youngs-double-slit-experiment, igcse-physics-equations]
faq:
  - { q: "When can I use the SUVAT equations?", a: "Only when the acceleration is constant (uniform) and the motion is in a straight line. Treat the horizontal and vertical parts of a projectile separately." }
  - { q: "Why is g negative in some answers?", a: "SUVAT quantities are vectors. If you choose up as positive, the acceleration due to gravity is −9.81 m s⁻²." }
  - { q: "Which SUVAT equations are given in the data booklet?", a: "Check the formulae list printed with your paper. Learn the five equations anyway, because choosing the right one quickly is what saves time." }
---

SUVAT is named after the five quantities it links:

| Letter | Quantity | Unit |
|---|---|---|
| **s** | displacement | m |
| **u** | initial velocity | m s⁻¹ |
| **v** | final velocity | m s⁻¹ |
| **a** | acceleration | m s⁻² |
| **t** | time | s |

## The equations

1. **v = u + at** (no s)
2. **s = ½(u + v)t** (no a)
3. **s = ut + ½at²** (no v)
4. **v² = u² + 2as** (no t)
5. **s = vt − ½at²** (no u)

Each equation leaves out one quantity. That is how you choose.

<figure class="fig"><div class="figscroll"><svg viewBox="0 0 420 206" style="min-width:420px" role="img" aria-labelledby="suvat-equations-fig-title suvat-equations-fig-desc"><title id="suvat-equations-fig-title">Velocity-time graph behind the SUVAT equations</title><desc id="suvat-equations-fig-desc">Velocity-time graph rising from u to v in time t, with gradient a and area s.</desc><path d="M70 180 L70 128 L330 42 L330 180 Z" class="fl" opacity=".75"/><line x1="70.0" y1="180.0" x2="380.0" y2="180.0" class="m" stroke-width="1.5"/><line x1="70.0" y1="180.0" x2="70.0" y2="24.0" class="m" stroke-width="1.5"/><path d="M70.0 128.0 L330.0 42.0" class="k" fill="none" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/><line x1="70.0" y1="42.0" x2="330.0" y2="42.0" class="m" stroke-width="1" stroke-dasharray="3 3"/><line x1="330.0" y1="42.0" x2="330.0" y2="180.0" class="m" stroke-width="1" stroke-dasharray="3 3"/><text x="62.0" y="132.0" class="fk" text-anchor="end" font-weight="600" font-size="15">u</text><text x="62.0" y="46.0" class="fk" text-anchor="end" font-weight="600" font-size="15">v</text><text x="330.0" y="198.0" class="fk" text-anchor="middle" font-weight="600" font-size="15">t</text><text x="70.0" y="198.0" class="fm" text-anchor="middle" font-weight="400" font-size="13">0</text><text x="200.0" y="154.0" class="fk" text-anchor="middle" font-weight="600" font-size="14">area = s</text><text x="200.0" y="170.0" class="fm" text-anchor="middle" font-weight="400" font-size="12">displacement</text><line x1="150.0" y1="105.8" x2="230.0" y2="105.8" class="a" stroke-width="1.3"/><line x1="230.0" y1="105.8" x2="230.0" y2="83.6" class="a" stroke-width="1.3"/><text x="238.0" y="100.0" class="fa" text-anchor="start" font-weight="600" font-size="13">gradient = a</text><text x="62.0" y="20.0" class="fm" text-anchor="start" font-weight="400" font-size="13">velocity</text><text x="380.0" y="172.0" class="fm" text-anchor="end" font-weight="400" font-size="13">time</text></svg></div><figcaption>All five equations describe this one graph: the gradient is the acceleration a and the area under the line is the displacement s.</figcaption></figure>

## The method

1. Write down **s, u, v, a, t** in a column.
2. Fill in the three values the question gives you.
3. Mark the one you need to find.
4. Pick the equation that **leaves out the fifth one**, the quantity you neither know nor want.

Only use SUVAT when the **acceleration is constant** and the motion is in a **straight line**.

## Worked example 1: a car accelerating

A car moving at 4.0 m s⁻¹ accelerates at 2.5 m s⁻² for 6.0 s. Find its final speed and the distance travelled.

- u = 4.0, a = 2.5, t = 6.0; want v and s
- v = u + at = 4.0 + 2.5 × 6.0 = **19 m s⁻¹**
- s = ut + ½at² = 4.0 × 6.0 + ½ × 2.5 × 6.0² = 24 + 45 = **69 m**

## Worked example 2: braking

A car slows from 30 m s⁻¹ to rest in 75 m. Find the deceleration.

- u = 30, v = 0, s = 75; want a; **t is not needed**, so use v² = u² + 2as
- 0 = 30² + 2 × a × 75, so a = −900 ÷ 150 = **−6.0 m s⁻²**

The minus sign tells you the acceleration is opposite to the motion: the car is decelerating at 6.0 m s⁻².

## Worked example 3: a ball thrown upwards

A ball is thrown straight up at 15 m s⁻¹. Find the maximum height. (Take up as positive, g = 9.81 m s⁻².)

- u = +15, v = 0 at the top, a = −9.81; want s
- v² = u² + 2as gives 0 = 15² + 2(−9.81)s
- s = 225 ÷ 19.62 = **11 m** (to 2 s.f.)
- Time to the top: v = u + at gives t = 15 ÷ 9.81 = **1.5 s**

## Where students lose marks

- **Mixing signs.** Choose a positive direction at the start and stick to it.
- **Forgetting that v = 0 at the top** of a vertical throw. This is the hidden third value.
- **Using SUVAT for a projectile as a whole.** Split it into horizontal (constant velocity) and vertical (constant acceleration g) parts. The time t is the link between them.
- **Rounding too early.** Keep full values in your calculator until the last line.

Graphs, derivations of each equation, projectiles and measuring g are covered in the free [A-Level Kinematics notes](/notes/#a-level-kinematics).

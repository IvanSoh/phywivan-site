---
title: Earth and the Solar System
slug: solar-system
canonical_syllabus: igcse-0625
chapter: space-physics
syllabi:
  - { code: "0625", section: "6.1", verified: true }
  - { code: "Edexcel", section: "8", verified: false }
sim: solar-system
sim_params: "mode=planets&p=2&spd=40"
summary: Watch the eight planets orbit at their real periods, read off r, T and v = 2πr/T for any planet, then switch to an elliptical orbit and see why a comet speeds up near the Sun.
status: live
seeing: "The planets go round at their real periods: Mercury laps the Sun about four times for every one Earth orbit, while Neptune barely moves. The distances are squeezed so all eight fit on screen. Pick a planet to see its orbital radius, period and orbital speed: the further out the planet, the slower it moves and the longer its year. In Elliptical orbit mode, watch the energy bars: near the Sun, gravitational potential energy becomes kinetic energy."
try_this:
  - "Pick **Earth** and check v = 2πr/T for yourself: r = 149.6 million km, T = 365 days. Convert to metres and seconds first. Do you get 29.8 km/s?"
  - "Go from **Mercury** to **Neptune**. What happens to the orbital speed and the period as the orbits get bigger? Why does a planet further out move more slowly?"
  - "Switch to **Elliptical orbit** and set the eccentricity to 0, then 0.8. Where is the body fastest? Use the energy bars to explain why."
exam_question:
  stem: "The Earth orbits the Sun at an average distance of 1.5 × 10¹¹ m. One orbit takes 365 days. Calculate the average orbital speed of the Earth."
  marks: 3
  paper: "Paper 4"
  mark_scheme:
    - "T = 365 × 24 × 3600 = 3.15 × 10⁷ s"
    - "v = 2πr / T = (2π × 1.5 × 10¹¹) ÷ (3.15 × 10⁷)"
    - "v = 3.0 × 10⁴ m/s (30 km/s)"
common_mistake:
  wrong: "v = 2π × 1.5 × 10¹¹ ÷ 365 = 2.6 × 10⁹ m/s."
  why: "The period was left in days. Convert T to seconds (× 24 × 3600) so that the speed comes out in m/s. A planet moving at nearly 9 times the speed of light should tell you something went wrong."
questions:
  - level: easy
    stem: "Explain why we have day and night on Earth."
    marks: 2
    mark_scheme:
      - "The Earth rotates (spins) on its axis"
      - "once every 24 hours, so each side faces towards and then away from the Sun"
  - level: easy
    stem: "State the approximate time taken for the Moon to orbit the Earth, and for the Earth to orbit the Sun."
    marks: 2
    mark_scheme:
      - "Moon: about one month (approximately 27–29 days)"
      - "Earth: about one year (365 days)"
  - level: easy
    stem: "Explain why it is warmer in summer than in winter in places far from the equator."
    marks: 2
    mark_scheme:
      - "The Earth's axis is tilted"
      - "so in summer that hemisphere is tilted towards the Sun: the Sun is higher in the sky and days are longer"
  - level: medium
    stem: "Light travels at 3.0 × 10⁸ m/s. Mars is on average 2.3 × 10¹¹ m from the Sun. Calculate the time taken for light from the Sun to reach Mars, in minutes."
    marks: 3
    mark_scheme:
      - "t = distance ÷ speed = 2.3 × 10¹¹ ÷ 3.0 × 10⁸"
      - "t = 770 s"
      - "t = 13 minutes"
  - level: medium
    stem: "The four planets nearest the Sun are small and rocky. The four outer planets are large and gaseous. Explain how this difference arose when the Solar System formed."
    marks: 3
    mark_scheme:
      - "The Solar System formed from a cloud of gas and dust that collapsed under gravity (accretion)"
      - "Near the Sun it was hot, so only rock and metal could condense: small rocky planets"
      - "Further out it was cold, so gases could also be collected: large gas giants"
  - level: exam
    stem: "A comet moves in an elliptical orbit around the Sun. Explain, in terms of energy, why its speed is greatest when it is closest to the Sun."
    marks: 3
    mark_scheme:
      - "As the comet moves towards the Sun, it loses gravitational potential energy"
      - "this is converted into kinetic energy (total energy is conserved)"
      - "so kinetic energy, and therefore speed, is greatest where it is closest to the Sun"
  - level: exam
    stem: "Jupiter orbits the Sun at an average distance of 7.8 × 10¹¹ m with an orbital period of 11.9 years. Calculate its average orbital speed. (1 year = 3.15 × 10⁷ s)"
    marks: 3
    mark_scheme:
      - "T = 11.9 × 3.15 × 10⁷ = 3.75 × 10⁸ s"
      - "v = 2πr / T = (2π × 7.8 × 10¹¹) ÷ (3.75 × 10⁸)"
      - "v = 1.3 × 10⁴ m/s (13 km/s)"
past_papers:
  - { paper: "TODO", session: "TODO", question: "TODO", url: "", verified: false }
definitions:
  - { term: "Solar System", definition: "The Sun and everything that orbits it: eight planets, minor planets (including dwarf planets), moons, asteroids and comets." }
  - { term: "Orbit", definition: "The curved path of one body around another, kept in place by the gravitational force between them." }
  - { term: "Orbital period (T)", definition: "The time taken for one complete orbit." }
  - { term: "Average orbital speed", definition: "v = 2πr / T, where r is the average radius of the orbit and T is the orbital period." }
  - { term: "Day", definition: "The time for the Earth to rotate once on its axis: about 24 hours." }
  - { term: "Year", definition: "The time for the Earth to orbit the Sun once: about 365 days." }
  - { term: "Elliptical orbit", definition: "An orbit shaped like a stretched circle, with the Sun at one focus rather than at the centre. The orbiting body moves fastest when closest to the Sun." }
  - { term: "Accretion", definition: "The process in which gas, dust and rock clump together under gravity. The Solar System formed this way." }
  - { term: "Gravitational field strength", definition: "The force per unit mass on an object, in N/kg. At a planet's surface it depends on the planet's mass; around the Sun it gets weaker with distance." }
equations:
  - { eq: "v = 2πr / T", meaning: "Average orbital speed from orbit radius and period" }
  - { eq: "time = distance ÷ speed of light", meaning: "Time for light to travel from the Sun to a planet (c = 3.0 × 10⁸ m/s)" }
  - { eq: "1 year ≈ 365 × 24 × 3600 s ≈ 3.15 × 10⁷ s", meaning: "Convert periods into seconds" }
faq:
  - { q: "Why do outer planets have longer years?", a: "Two reasons: they have further to travel (a bigger 2πr), and the Sun's gravitational pull is weaker further out, so they also move more slowly." }
  - { q: "Is the Sun at the centre of an elliptical orbit?", a: "No. The Sun is at one focus of the ellipse, which is off-centre. That is why the distance to the Sun changes around the orbit." }
  - { q: "Why do we see phases of the Moon?", a: "The Moon reflects sunlight. As it orbits the Earth we see different amounts of its sunlit half, from new moon to full moon and back, about once a month." }
related: [stars-and-universe, half-life]
notes_pdf: null
---

## The Earth

- **Day and night:** the Earth **rotates on its axis** once every **24 hours**. The side facing the Sun has day.
- **Year:** the Earth **orbits the Sun** once in about **365 days**.
- **Seasons:** the Earth's axis is **tilted**. When your hemisphere tilts towards the Sun, the Sun is higher in the sky and days are longer, so it is summer.
- **The Moon** orbits the Earth about once a **month**. We see its **phases** because we see different amounts of its sunlit half as it moves round.

## The Solar System

| In order from the Sun | Type |
|---|---|
| Mercury, Venus, Earth, Mars | small, rocky inner planets |
| Jupiter, Saturn, Uranus, Neptune | large, gaseous outer planets |

The Solar System also contains **minor planets** (such as the dwarf planet Pluto), **moons**, **asteroids** and **comets**.

It formed about 4.6 billion years ago from a cloud of gas and dust that collapsed under gravity (**accretion**). Near the hot young Sun only rock and metal could condense; further out, gases could gather too, building the gas giants.

## Gravity holds it together

- The Sun contains **most of the mass** of the Solar System, so its gravitational pull keeps everything in orbit.
- The Sun's gravitational field gets **weaker with distance**. So planets further out move **more slowly** and have **longer** orbital periods.
- At a planet's surface, the gravitational field strength depends on the planet's **mass**.

## Orbital speed

**v = 2πr / T**

The distance round a circular orbit is 2πr; divide by the time taken. Always convert **r to metres** and **T to seconds**.

## Elliptical orbits

Comets, and to a lesser extent planets, follow **elliptical** orbits with the Sun at one **focus**. As the body moves closer to the Sun, gravitational potential energy is converted to **kinetic energy**, so it **speeds up**. Moving away, it slows down again. The total energy stays the same: this is **conservation of energy**.

## Light from the Sun

Light travels at 3.0 × 10⁸ m/s, so sunlight takes about **8 minutes** to reach the Earth. Use time = distance ÷ speed for any planet.

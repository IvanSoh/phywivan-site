---
title: "Satellites and geostationary orbits"
slug: satellites
canonical_syllabus: a-level-9702
chapter: fields
syllabi:
  - { code: "9702", section: "13.2", verified: true }
sim: satellite-orbits
summary: "Move a satellite to different heights and find the one orbit that stays above the same place on Earth."
status: live
seeing: "Gravity provides the centripetal force. Closer to the Earth the field is stronger, so the satellite must move faster. At 42.2 × 10⁶ m from the centre, one orbit takes exactly as long as one turn of the Earth, so the satellite stays above the same point on the equator."
try_this:
  - "Move from low orbit outwards. What happens to the speed and to the period?"
  - "Find the radius that gives a period of about 12 hours."
  - "Set the geostationary radius, then tilt the orbit. Does the satellite still stay above one place?"
  - "Double r from 10 to 20 × 10⁶ m. By what factor does g change?"
exam_question:
  stem: "Show that for a satellite in a circular orbit of radius r around a planet of mass M, T² = 4π²r³ ÷ (GM)."
  marks: 3
  paper: "Paper 4"
  mark_scheme:
    - "Gravitational force provides the centripetal force: GMm ÷ r² = mrω²"
    - "ω = 2π ÷ T"
    - "So GM ÷ r³ = 4π² ÷ T², which gives T² = 4π²r³ ÷ (GM)"
common_mistake:
  wrong: "There is no gravity in orbit, so astronauts float."
  why: "At 400 km up, g is still about 8.7 N/kg. Astronauts appear weightless because they and their spacecraft are falling around the Earth together with the same acceleration."
questions:
  - level: easy
    stem: "State Newton’s law of gravitation."
    marks: 2
    mark_scheme:
      - "Force is proportional to the product of the two masses"
      - "and inversely proportional to the square of their separation (point masses)"
  - level: easy
    stem: "State three features of a geostationary orbit."
    marks: 3
    mark_scheme:
      - "Above the equator"
      - "Moves west to east, in the same direction as the Earth’s rotation"
      - "Period of 24 hours"
  - level: medium
    stem: "The Earth has mass 5.97 × 10²⁴ kg. Calculate the gravitational field strength 1.0 × 10⁷ m from its centre. G = 6.67 × 10⁻¹¹ N m² kg⁻²."
    marks: 2
    mark_scheme:
      - "g = GM ÷ r² = 6.67 × 10⁻¹¹ × 5.97 × 10²⁴ ÷ (1.0 × 10⁷)²"
      - "= 4.0 N/kg"
  - level: exam
    stem: "Calculate the speed of a satellite in orbit 1.0 × 10⁷ m from the centre of the Earth."
    marks: 2
    mark_scheme:
      - "v = √(GM ÷ r) = √(3.98 × 10¹⁴ ÷ 1.0 × 10⁷)"
      - "= 6.3 × 10³ m/s"
definitions:
  - { term: "Gravitational field strength", definition: "Force per unit mass at a point in a gravitational field." }
  - { term: "Geostationary orbit", definition: "An equatorial orbit with a period of 24 hours, west to east, so the satellite stays above the same point on the Earth." }
equations:
  - { eq: "F = Gm₁m₂ ÷ r²", meaning: "Newton’s law of gravitation" }
  - { eq: "g = GM ÷ r²", meaning: "Field strength of a point mass" }
  - { eq: "T² = 4π²r³ ÷ (GM)", meaning: "Period of a circular orbit" }
faq:
  - { q: "Is the period exactly 24 hours?", a: "Exams use 24 hours. Measured against the stars, the Earth turns once in about 23.9 hours, which is the value used in the lab." }
  - { q: "Does the mass of the satellite matter?", a: "No. It cancels, so all satellites at the same radius have the same speed and period." }
related: [circular-motion, solar-system]
notes_pdf: null
---

## The big idea

For any circular orbit, **gravitational force = centripetal force**. Almost every orbit question starts with that one line.

## From the forces to the formula

- **GMm ÷ r² = mv² ÷ r** gives **v = √(GM ÷ r)**.
- **GMm ÷ r² = mrω²** gives **T² = 4π²r³ ÷ (GM)**.

## Exam checklist

- r is measured from the **centre** of the planet: add the radius to the height.
- Larger orbit: **slower** speed, **longer** period.
- Geostationary: **equatorial, west to east, 24 hours**.

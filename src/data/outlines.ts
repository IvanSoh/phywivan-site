// Full syllabus outlines, copied from the official documents.
// 0625: Cambridge IGCSE Physics 0625 syllabus 2026–2028 (subject content headings).
// 9702: Cambridge International AS & A Level Physics 9702 syllabus 2025–2027.
// Edexcel: Pearson Edexcel International GCSE Physics 4PH1 specification, topic sub-headings (a)–(d).
// `n` is the number as written in the syllabus; `subs` are the next level down.

import type { SyllabusKey } from './syllabi';

export interface Section { n: string; title: string; subs?: { n: string; title: string }[] }
export interface Chapter { n: string; title: string; level?: string; sections: Section[] }
export interface Outline { source: string; sourceUrl: string; chapters: Chapter[] }

const s = (n: string, title: string, subs?: [string, string][]): Section => ({ n, title, subs: subs?.map(([n, title]) => ({ n, title })) });

export const OUTLINES: Record<SyllabusKey, Outline> = {
  'igcse-0625': {
    source: 'Cambridge IGCSE Physics 0625 syllabus for 2026, 2027 and 2028',
    sourceUrl: 'https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-igcse-physics-0625/',
    chapters: [
      { n: '1', title: 'Motion, forces and energy', sections: [
        s('1.1', 'Physical quantities and measurement techniques'),
        s('1.2', 'Motion'),
        s('1.3', 'Mass and weight'),
        s('1.4', 'Density'),
        s('1.5', 'Forces', [['1.5.1', 'Effects of forces'], ['1.5.2', 'Turning effect of forces'], ['1.5.3', 'Centre of gravity']]),
        s('1.6', 'Momentum'),
        s('1.7', 'Energy, work and power', [['1.7.1', 'Energy'], ['1.7.2', 'Work'], ['1.7.3', 'Energy resources'], ['1.7.4', 'Power']]),
        s('1.8', 'Pressure'),
      ] },
      { n: '2', title: 'Thermal physics', sections: [
        s('2.1', 'Kinetic particle model of matter', [['2.1.1', 'States of matter'], ['2.1.2', 'Particle model'], ['2.1.3', 'Gases and the absolute scale of temperature']]),
        s('2.2', 'Thermal properties and temperature', [['2.2.1', 'Thermal expansion of solids, liquids and gases'], ['2.2.2', 'Specific heat capacity'], ['2.2.3', 'Melting, boiling and evaporation']]),
        s('2.3', 'Transfer of thermal energy', [['2.3.1', 'Conduction'], ['2.3.2', 'Convection'], ['2.3.3', 'Radiation'], ['2.3.4', 'Consequences of thermal energy transfer']]),
      ] },
      { n: '3', title: 'Waves', sections: [
        s('3.1', 'General properties of waves'),
        s('3.2', 'Light', [['3.2.1', 'Reflection of light'], ['3.2.2', 'Refraction of light'], ['3.2.3', 'Thin lenses'], ['3.2.4', 'Dispersion of light']]),
        s('3.3', 'Electromagnetic spectrum'),
        s('3.4', 'Sound'),
      ] },
      { n: '4', title: 'Electricity and magnetism', sections: [
        s('4.1', 'Simple phenomena of magnetism'),
        s('4.2', 'Electrical quantities', [['4.2.1', 'Electric charge'], ['4.2.2', 'Electric current'], ['4.2.3', 'Electromotive force and potential difference'], ['4.2.4', 'Resistance'], ['4.2.5', 'Electrical energy and electrical power']]),
        s('4.3', 'Electric circuits', [['4.3.1', 'Circuit diagrams and circuit components'], ['4.3.2', 'Series and parallel circuits'], ['4.3.3', 'Action and use of circuit components']]),
        s('4.4', 'Electrical safety'),
        s('4.5', 'Electromagnetic effects', [['4.5.1', 'Electromagnetic induction'], ['4.5.2', 'The a.c. generator'], ['4.5.3', 'Magnetic effect of a current'], ['4.5.4', 'Force on a current-carrying conductor'], ['4.5.5', 'The d.c. motor'], ['4.5.6', 'The transformer']]),
      ] },
      { n: '5', title: 'Nuclear physics', sections: [
        s('5.1', 'The nuclear model of the atom', [['5.1.1', 'The atom'], ['5.1.2', 'The nucleus']]),
        s('5.2', 'Radioactivity', [['5.2.1', 'Detection of radioactivity'], ['5.2.2', 'The three types of nuclear emission'], ['5.2.3', 'Radioactive decay'], ['5.2.4', 'Half-life'], ['5.2.5', 'Safety precautions']]),
      ] },
      { n: '6', title: 'Space physics', sections: [
        s('6.1', 'The Earth and the Solar System', [['6.1.1', 'The Earth'], ['6.1.2', 'The Solar System']]),
        s('6.2', 'Stars and the Universe', [['6.2.1', 'The Sun as a star'], ['6.2.2', 'Stars'], ['6.2.3', 'The Universe']]),
      ] },
    ],
  },
  'a-level-9702': {
    source: 'Cambridge International AS & A Level Physics 9702 syllabus for 2025, 2026 and 2027',
    sourceUrl: 'https://www.cambridgeinternational.org/programmes-and-qualifications/cambridge-international-as-and-a-level-physics-9702/',
    chapters: [
      { n: '1', title: 'Physical quantities and units', level: 'AS', sections: [s('1.1', 'Physical quantities'), s('1.2', 'SI units'), s('1.3', 'Errors and uncertainties'), s('1.4', 'Scalars and vectors')] },
      { n: '2', title: 'Kinematics', level: 'AS', sections: [s('2.1', 'Equations of motion')] },
      { n: '3', title: 'Dynamics', level: 'AS', sections: [s('3.1', "Momentum and Newton's laws of motion"), s('3.2', 'Non-uniform motion'), s('3.3', 'Linear momentum and its conservation')] },
      { n: '4', title: 'Forces, density and pressure', level: 'AS', sections: [s('4.1', 'Turning effects of forces'), s('4.2', 'Equilibrium of forces'), s('4.3', 'Density and pressure')] },
      { n: '5', title: 'Work, energy and power', level: 'AS', sections: [s('5.1', 'Energy conservation'), s('5.2', 'Gravitational potential energy and kinetic energy')] },
      { n: '6', title: 'Deformation of solids', level: 'AS', sections: [s('6.1', 'Stress and strain'), s('6.2', 'Elastic and plastic behaviour')] },
      { n: '7', title: 'Waves', level: 'AS', sections: [s('7.1', 'Progressive waves'), s('7.2', 'Transverse and longitudinal waves'), s('7.3', 'Doppler effect for sound waves'), s('7.4', 'Electromagnetic spectrum'), s('7.5', 'Polarisation')] },
      { n: '8', title: 'Superposition', level: 'AS', sections: [s('8.1', 'Stationary waves'), s('8.2', 'Diffraction'), s('8.3', 'Interference'), s('8.4', 'The diffraction grating')] },
      { n: '9', title: 'Electricity', level: 'AS', sections: [s('9.1', 'Electric current'), s('9.2', 'Potential difference and power'), s('9.3', 'Resistance and resistivity')] },
      { n: '10', title: 'D.C. circuits', level: 'AS', sections: [s('10.1', 'Practical circuits'), s('10.2', "Kirchhoff's laws"), s('10.3', 'Potential dividers')] },
      { n: '11', title: 'Particle physics', level: 'AS', sections: [s('11.1', 'Atoms, nuclei and radiation'), s('11.2', 'Fundamental particles')] },
      { n: '12', title: 'Motion in a circle', level: 'A Level', sections: [s('12.1', 'Kinematics of uniform circular motion'), s('12.2', 'Centripetal acceleration')] },
      { n: '13', title: 'Gravitational fields', level: 'A Level', sections: [s('13.1', 'Gravitational field'), s('13.2', 'Gravitational force between point masses'), s('13.3', 'Gravitational field of a point mass'), s('13.4', 'Gravitational potential')] },
      { n: '14', title: 'Temperature', level: 'A Level', sections: [s('14.1', 'Thermal equilibrium'), s('14.2', 'Temperature scales'), s('14.3', 'Specific heat capacity and specific latent heat')] },
      { n: '15', title: 'Ideal gases', level: 'A Level', sections: [s('15.1', 'The mole'), s('15.2', 'Equation of state'), s('15.3', 'Kinetic theory of gases')] },
      { n: '16', title: 'Thermodynamics', level: 'A Level', sections: [s('16.1', 'Internal energy'), s('16.2', 'The first law of thermodynamics')] },
      { n: '17', title: 'Oscillations', level: 'A Level', sections: [s('17.1', 'Simple harmonic oscillations'), s('17.2', 'Energy in simple harmonic motion'), s('17.3', 'Damped and forced oscillations, resonance')] },
      { n: '18', title: 'Electric fields', level: 'A Level', sections: [s('18.1', 'Electric fields and field lines'), s('18.2', 'Uniform electric fields'), s('18.3', 'Electric force between point charges'), s('18.4', 'Electric field of a point charge'), s('18.5', 'Electric potential')] },
      { n: '19', title: 'Capacitance', level: 'A Level', sections: [s('19.1', 'Capacitors and capacitance'), s('19.2', 'Energy stored in a capacitor'), s('19.3', 'Discharging a capacitor')] },
      { n: '20', title: 'Magnetic fields', level: 'A Level', sections: [s('20.1', 'Concept of a magnetic field'), s('20.2', 'Force on a current-carrying conductor'), s('20.3', 'Force on a moving charge'), s('20.4', 'Magnetic fields due to currents'), s('20.5', 'Electromagnetic induction')] },
      { n: '21', title: 'Alternating currents', level: 'A Level', sections: [s('21.1', 'Characteristics of alternating currents'), s('21.2', 'Rectification and smoothing')] },
      { n: '22', title: 'Quantum physics', level: 'A Level', sections: [s('22.1', 'Energy and momentum of a photon'), s('22.2', 'Photoelectric effect'), s('22.3', 'Wave-particle duality'), s('22.4', 'Energy levels in atoms and line spectra')] },
      { n: '23', title: 'Nuclear physics', level: 'A Level', sections: [s('23.1', 'Mass defect and nuclear binding energy'), s('23.2', 'Radioactive decay')] },
      { n: '24', title: 'Medical physics', level: 'A Level', sections: [s('24.1', 'Production and use of ultrasound'), s('24.2', 'Production and use of X-rays'), s('24.3', 'PET scanning')] },
      { n: '25', title: 'Astronomy and cosmology', level: 'A Level', sections: [s('25.1', 'Standard candles'), s('25.2', 'Stellar radii'), s('25.3', "Hubble's law and the Big Bang theory")] },
    ],
  },
  'edexcel-igcse': {
    source: 'Pearson Edexcel International GCSE Physics (4PH1) specification',
    sourceUrl: 'https://qualifications.pearson.com/en/qualifications/edexcel-international-gcses/international-gcse-physics-2017.html',
    chapters: [
      { n: '1', title: 'Forces and motion', sections: [s('1b', 'Movement and position'), s('1c', 'Forces, movement, shape and momentum')] },
      { n: '2', title: 'Electricity', sections: [s('2b', 'Mains electricity'), s('2c', 'Energy and voltage in circuits'), s('2d', 'Electric charge')] },
      { n: '3', title: 'Waves', sections: [s('3b', 'Properties of waves'), s('3c', 'The electromagnetic spectrum'), s('3d', 'Light and sound')] },
      { n: '4', title: 'Energy resources and energy transfers', sections: [s('4b', 'Energy transfers'), s('4c', 'Work and power'), s('4d', 'Energy resources and electricity generation')] },
      { n: '5', title: 'Solids, liquids and gases', sections: [s('5b', 'Density and pressure'), s('5c', 'Change of state'), s('5d', 'Ideal gas molecules')] },
      { n: '6', title: 'Magnetism and electromagnetism', sections: [s('6b', 'Magnetism'), s('6c', 'Electromagnetism'), s('6d', 'Electromagnetic induction')] },
      { n: '7', title: 'Radioactivity and particles', sections: [s('7b', 'Radioactivity'), s('7c', 'Fission and fusion')] },
      { n: '8', title: 'Astrophysics', sections: [s('8b', 'Motion in the universe'), s('8c', 'Stellar evolution'), s('8d', 'Cosmology')] },
    ],
  },
};

/** Does a topic's syllabus section (e.g. "6.1", "8b", "7b") belong to this outline section? */
export const sectionMatches = (topicSection: string, sectionN: string) => topicSection === sectionN;

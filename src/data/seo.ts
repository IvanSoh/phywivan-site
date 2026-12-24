// Search titles (what Google shows), worded the way students search. Page headings stay as they are.
export const TOPIC_TITLES: Record<string, string> = {
  measurement: 'Pendulum period experiment', motion: 'Speed–time graphs simulation', 'mass-and-weight': 'Mass and weight: W = mg lab',
  density: 'Density and floating simulation', moments: 'Principle of moments simulation', momentum: 'Momentum and collisions simulation',
  'energy-stores': 'Kinetic and potential energy lab', 'liquid-pressure': 'Pressure in liquids: p = ρgh lab', 'particle-model': 'Particle model and changes of state',
  'specific-heat-capacity': 'Specific heat capacity experiment', 'heat-transfer': 'Thermal conduction experiment', 'wave-properties': 'Ripple tank and diffraction lab',
  refraction: 'Total internal reflection lab', 'electromagnetic-spectrum': 'Electromagnetic spectrum', sound: 'Sound waves simulation',
  magnetism: 'Magnetic field lines in 3D', 'electric-current': 'Current and resistance simulation', circuits: 'Series and parallel circuits lab',
  'electrical-safety': 'Fuses and earth wires explained', 'dc-motor': 'D.C. motor simulation in 3D', 'nuclear-atom': 'Alpha scattering experiment',
  'half-life': 'Half-life simulation', 'solar-system': 'Solar System orbits simulation', 'stars-and-universe': 'Redshift and Hubble’s law lab',
  'adding-vectors': 'Adding vectors simulation', projectiles: 'Projectile motion simulation', upthrust: 'Upthrust and Archimedes’ principle',
  'power-efficiency': 'Work, power and efficiency lab', 'young-modulus': 'Young modulus experiment', interference: 'Double-slit interference lab',
  'iv-characteristics': 'I–V characteristics lab', 'internal-resistance': 'E.m.f. and internal resistance', 'circular-motion': 'Circular motion simulation',
  satellites: 'Geostationary orbits simulation', 'ideal-gases': 'Ideal gases simulation', 'first-law': 'First law of thermodynamics',
  'simple-harmonic-motion': 'Simple harmonic motion lab', 'electric-deflection': 'Charges in a uniform electric field', 'capacitor-discharge': 'Capacitor discharge simulation',
  rectification: 'Rectification and smoothing lab', 'photoelectric-effect': 'Photoelectric effect simulation', ultrasound: 'Ultrasound scanning explained',
  'stellar-radii': 'Stellar radii and Wien’s law',
};
// Study tips shown on each lab page.
export const TOPIC_GUIDES: Record<string, string[]> = {
  motion: ['distance-time-and-speed-time-graphs', 'suvat-equations'], projectiles: ['suvat-equations'], moments: ['principle-of-moments'], momentum: ['momentum-and-collisions'],
  'specific-heat-capacity': ['specific-heat-capacity'], 'wave-properties': ['transverse-vs-longitudinal-waves'], sound: ['transverse-vs-longitudinal-waves'],
  'electromagnetic-spectrum': ['transverse-vs-longitudinal-waves'], circuits: ['series-and-parallel-circuits'], 'electric-current': ['series-and-parallel-circuits'], 'internal-resistance': ['series-and-parallel-circuits'],
  'half-life': ['how-to-calculate-half-life', 'background-radiation-and-count-rate'], 'nuclear-atom': ['background-radiation-and-count-rate'],
  interference: ['youngs-double-slit-experiment', 'path-difference-and-phase-difference'], 'young-modulus': ['a-level-physics-paper-5-planning'], 'capacitor-discharge': ['a-level-physics-paper-5-planning'],
  density: ['igcse-physics-equations'], 'liquid-pressure': ['igcse-physics-equations'], 'energy-stores': ['igcse-physics-equations'], measurement: ['physics-command-words'], 'mass-and-weight': ['igcse-physics-equations'],
};
// Shorter search titles for study tips whose page heading is over 60 characters.
export const GUIDE_TITLES: Record<string, string> = {
  'momentum-and-collisions': 'Conservation of momentum, with worked examples',
  'series-and-parallel-circuits': 'Series and parallel circuits: the rules explained',
  'physics-command-words': 'Physics command words: state, describe, explain',
  'transverse-vs-longitudinal-waves': 'Transverse vs longitudinal waves: the difference',
};
// Shorter descriptions for the few topics whose page summary is over 165 characters.
export const TOPIC_DESCRIPTIONS: Record<string, string> = {
  interference: 'Move the slits and screen in a double-slit lab, watch the fringes change and practise λ = ax/D with exam-style A-Level 9702 questions.',
  'solar-system': 'Run the eight planets at their real periods, read orbital radius and speed, and practise IGCSE 0625 space physics questions with mark schemes.',
  'stars-and-universe': 'Measure galaxy redshift, plot a Hubble graph and estimate the age of the Universe. Free IGCSE space physics lab with notes and questions.',
};

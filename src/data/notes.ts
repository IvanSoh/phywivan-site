// Revision notes shown on the homepage and /notes/.
// Page previews live in /public/notes/preview/<slug>-<n>.webp (1000 px) and -sm.webp (480 px).
export interface Note {
  slug: string; title: string; level: string; chapter: string; pages: number;
  blurb: string; covers: string[]; pdf: string | null;
  topics?: string[]; // topic page slugs this pack covers
}

export const NOTES: Note[] = [
  {
    slug: 'igcse-thermal-physics', title: 'Thermal physics', level: 'IGCSE 0625', chapter: 'Topic 2', pages: 4,
    blurb: 'Particles, temperature and how thermal energy moves: all of Topic 2, with the wording examiners look for.',
    covers: ['States of matter and the particle model', 'Gas pressure, Boyle\'s law, specific heat capacity', 'Melting, boiling, conduction, convection, radiation', 'Summary: equations, definitions, say this not that'],
    pdf: null,
  },
  {
    slug: 'igcse-waves-and-sound', topics: ['wave-properties'], title: 'Waves and sound', level: 'IGCSE 0625', chapter: 'Topic 3A', pages: 4,
    blurb: 'What waves are, how they behave and how sound works. Syllabus sections 3.1 and 3.4.',
    covers: ['Transverse and longitudinal waves', 'v = fλ, the ripple tank, reflection, refraction, diffraction', 'Sound, speed of sound, echoes', 'Loudness, pitch, ultrasound and the summary'],
    pdf: null,
  },
  {
    slug: 'a-level-kinematics', title: 'Kinematics', level: 'A-Level 9702', chapter: 'Topic 2', pages: 4,
    blurb: 'Graphs, suvat, projectiles and measuring g, with derivations and data-booklet tags.',
    covers: ['Describing motion and the graphs to know', 'Deriving and using the suvat equations', 'Projectiles, free fall and measuring g', 'Summary: equations, definitions, graphs, key numbers'],
    pdf: null,
  },
];

// Only page 1 is published as a preview; the full PDF is sent after sign-up.
export const pageImg = (slug: string, n: number, small = false) => `/notes/preview/${slug}-${n}${small ? '-sm' : ''}.webp`;

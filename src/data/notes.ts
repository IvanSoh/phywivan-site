// Free revision notes shown on the homepage and /notes/. Put PDFs in /public/notes/ and set `pdf` to link them.
export interface Note { slug: string; title: string; level: string; chapter: string; pages: number; pdf: string | null }

export const NOTES: Note[] = [
  { slug: 'igcse-thermal-physics', title: 'Thermal physics', level: 'IGCSE 0625', chapter: 'Topic 2', pages: 4, pdf: null },
  { slug: 'igcse-waves-and-sound', title: 'Waves and sound', level: 'IGCSE 0625', chapter: 'Topic 3A', pages: 4, pdf: null },
  { slug: 'a-level-kinematics', title: 'Kinematics', level: 'A-Level 9702', chapter: 'AS Topic 2', pages: 4, pdf: null },
];

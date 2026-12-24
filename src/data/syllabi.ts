// Syllabus definitions. Chapter slugs are shared across syllabi where the topic is the same.

export type SyllabusKey = 'igcse-0625' | 'edexcel-igcse' | 'a-level-9702';

export interface Syllabus {
  key: SyllabusKey;
  code: string;        // as written in topic frontmatter `syllabi[].code`
  short: string;       // chip label
  title: string;
  board: string;
  chapters: { slug: string; title: string }[];
}

export const SYLLABI: Syllabus[] = [
  {
    key: 'igcse-0625',
    code: '0625',
    short: 'IGCSE 0625',
    title: 'Cambridge IGCSE Physics 0625',
    board: 'Cambridge',
    chapters: [
      { slug: 'motion-forces-energy', title: '1 Motion, forces and energy' },
      { slug: 'thermal-physics', title: '2 Thermal physics' },
      { slug: 'waves', title: '3 Waves' },
      { slug: 'electricity-magnetism', title: '4 Electricity and magnetism' },
      { slug: 'nuclear-physics', title: '5 Nuclear physics' },
      { slug: 'space-physics', title: '6 Space physics' },
    ],
  },
  {
    key: 'edexcel-igcse',
    code: 'Edexcel',
    short: 'Edexcel IGCSE',
    title: 'Pearson Edexcel International GCSE Physics',
    board: 'Edexcel',
    chapters: [
      { slug: 'forces-motion', title: '1 Forces and motion' },
      { slug: 'electricity', title: '2 Electricity' },
      { slug: 'waves', title: '3 Waves' },
      { slug: 'energy-resources', title: '4 Energy resources and energy transfers' },
      { slug: 'solids-liquids-gases', title: '5 Solids, liquids and gases' },
      { slug: 'magnetism-electromagnetism', title: '6 Magnetism and electromagnetism' },
      { slug: 'nuclear-physics', title: '7 Radioactivity and particles' },
      { slug: 'astrophysics', title: '8 Astrophysics' },
    ],
  },
  {
    key: 'a-level-9702',
    code: '9702',
    short: 'A-Level 9702',
    title: 'Cambridge International AS & A Level Physics 9702',
    board: 'Cambridge',
    chapters: [
      { slug: 'mechanics', title: 'Mechanics (AS)' },
      { slug: 'electricity', title: 'Electricity (AS)' },
      { slug: 'waves', title: 'Waves and superposition (AS)' },
      { slug: 'fields', title: 'Fields (A2)' },
      { slug: 'electromagnetism', title: 'Magnetic fields and electromagnetic induction (A2)' },
      { slug: 'nuclear-physics', title: 'Nuclear and particle physics' },
      { slug: 'thermal', title: 'Thermal physics and ideal gases (A2)' },
      { slug: 'circular-oscillations', title: 'Circular motion and oscillations (A2)' },
      { slug: 'quantum', title: 'Quantum physics (A2)' },
      { slug: 'medical-astronomy', title: 'Medical physics and astronomy (A2)' },
    ],
  },
];

export const byKey = (k: string) => SYLLABI.find((s) => s.key === k);
export const byCode = (c: string) => SYLLABI.find((s) => s.code === c);

/** Each syllabus is a line on the network. `cls` sets --lc for .lp / .stn. */
export const LINES: Record<SyllabusKey, { cls: string; code: string; name: string; board: string }> = {
  'igcse-0625': { cls: 'l-0625', code: '0625', name: 'IGCSE 0625', board: 'Cambridge IGCSE' },
  'edexcel-igcse': { cls: 'l-4ph1', code: '4PH1', name: 'Edexcel 4PH1', board: 'Edexcel International GCSE' },
  'a-level-9702': { cls: 'l-9702', code: '9702', name: 'A-Level 9702', board: 'Cambridge AS & A Level' },
};
export const LINE_ORDER: SyllabusKey[] = ['igcse-0625', 'edexcel-igcse', 'a-level-9702'];

// 3D labs hosted on phywivan.pro, shown in "Revise a topic" on the home page.
// Mr Ivan's Claude lesson artifacts are for his classes only: never link to them from the site.
export interface Lesson { topic: string; title: string; url: string; note?: string; sim?: string }

export const FEATURED: Lesson = {
  topic: '0625 · 1.8',
  title: 'Pressure in a liquid',
  url: '/igcse-0625/motion-forces-energy/liquid-pressure/',
  note: 'A 3D lab: sink a probe into a tank, swap water for oil or mercury, and watch the pressure change.',
};

export const LESSONS: Lesson[] = [
  { topic: '0625 · 1.4', title: 'Density: float or sink', url: '/igcse-0625/motion-forces-energy/density/', sim: 'float-or-sink' },
  { topic: '0625 · 4.3', title: 'Series and parallel circuits', url: '/igcse-0625/electricity-magnetism/circuits/', sim: 'series-parallel' },
  { topic: '0625 · 4.1', title: 'Magnetic fields in 3D', url: '/igcse-0625/electricity-magnetism/magnetism/', sim: 'magnetic-fields' },
  { topic: '0625 · 4.5', title: 'The d.c. motor, opened up', url: '/igcse-0625/electricity-magnetism/dc-motor/', sim: 'dc-motor' },
];

// Shown under the featured lab on the home page.
export const HOME_PICKS = ['Density: float or sink', 'Series and parallel circuits', 'Magnetic fields in 3D'];

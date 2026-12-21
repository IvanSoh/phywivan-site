// 3D labs hosted on phywivan.pro, shown in "Revise a topic" on the home page.
// Mr Ivan's Claude lesson artifacts are for his classes only: never link to them from the site.
export interface Lesson { topic: string; title: string; url: string; note?: string }

export const FEATURED: Lesson = {
  topic: '0625 · 1.8',
  title: 'Pressure in a liquid',
  url: '/igcse-0625/motion-forces-energy/liquid-pressure/',
  note: 'A 3D lab: sink a probe into a tank, swap water for oil or mercury, and watch the pressure change.',
};

export const LESSONS: Lesson[] = [
  { topic: '0625 · 1.4', title: 'Density: float or sink', url: '/igcse-0625/motion-forces-energy/density/' },
  { topic: '0625 · 1.7', title: 'Energy on a track: KE and GPE', url: '/igcse-0625/motion-forces-energy/energy-stores/' },
  { topic: '0625 · 3.1', title: 'Ripple tank: wavelength and diffraction', url: '/igcse-0625/waves/wave-properties/' },
  { topic: '0625 · 4.5', title: 'The d.c. motor, opened up', url: '/igcse-0625/electricity-magnetism/dc-motor/' },
];

// Shown under the featured lab on the home page.
export const HOME_PICKS = ['Density: float or sink', 'Energy on a track: KE and GPE', 'Ripple tank: wavelength and diffraction'];

// IGCSE 0625 interactive lessons (Claude artifacts). Each one must be shared as
// "Anyone with the link" in Claude before students can open it.
export interface Lesson { topic: string; title: string; url: string; note?: string }

export const FEATURED: Lesson = {
  topic: 'Topic 1',
  title: 'Forces, centre of gravity and pressure',
  url: 'https://claude.ai/artifact/KKiqivWU2cKdf3Z19aDthM',
  note: 'Interactive lesson, plus a 3D lab where you sink a probe into a liquid and watch the pressure change.',
};

export const LESSONS: Lesson[] = [
  { topic: 'Topic 1', title: 'Measurement, motion and density', url: 'https://claude.ai/artifact/Ky8Wdn8zbmhnr3VzCaGu2s' },
  { topic: 'Topic 1', title: 'Momentum', url: 'https://claude.ai/artifact/LXxWkEqT6Td5CRA2kFyFPH' },
  { topic: 'Topic 1', title: 'Energy, work and power', url: 'https://claude.ai/artifact/UUauEF7jwdJ4ZMomC6JPpD' },
  { topic: 'Topic 2', title: 'Thermal physics', url: 'https://claude.ai/artifact/KdC7k3qDwodS2FUJ2JT3ck' },
  { topic: 'Topic 3', title: 'Waves and sound', url: 'https://claude.ai/artifact/CGd4XRrQMtjhW2Z15gM3gm' },
  { topic: 'Topic 3', title: 'Light and the EM spectrum', url: 'https://claude.ai/artifact/8ehGyCwjQxssbncvohCRS6' },
  { topic: 'Topic 4', title: 'Magnetism and electromagnetism', url: 'https://claude.ai/artifact/9NwKedFrB3JCUAYqw2UYmC' },
  { topic: 'Topic 5', title: 'Radioactivity', url: 'https://claude.ai/artifact/2ooyJQoaLeSw7siGM7NwE1' },
  { topic: 'Topic 6', title: 'Space physics', url: 'https://claude.ai/artifact/87CsAsTtodLp8vp8c5jaot' },
];

// The three shown under the featured lesson on the home page; the rest stay one click away on /igcse-0625/.
export const HOME_PICKS = ['Measurement, motion and density', 'Energy, work and power', 'Waves and sound'];

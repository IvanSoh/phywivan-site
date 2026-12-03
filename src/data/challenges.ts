// Weekly challenge. Newest first. Post a new one every Monday; answer on Threads on Friday.
export interface Challenge { id: string; week: string; topic: string; stem: string; marks: number; answer: string[] }

export const CHALLENGES: Challenge[] = [
  {
    id: 'half-life-ratio',
    week: '2026-12-07',
    topic: 'Half-life',
    stem: 'Samples A and B start with the same number of nuclei. A has a half-life of 2 hours, B has a half-life of 6 hours. After 6 hours, what is the ratio of undecayed nuclei, A : B?',
    marks: 2,
    answer: ['A: 3 half-lives → 1/8 left; B: 1 half-life → 1/2 left', 'Ratio A : B = 1/8 : 1/2 = 1 : 4'],
  },
];

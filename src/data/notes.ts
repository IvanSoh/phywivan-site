// Free revision notes. Put PDFs in /public/notes/ and set `pdf` to deliver them by email.
export interface Note { slug: string; title: string; syllabus: string; chapter: string; pages: number; pdf: string | null }

export const NOTES: Note[] = [
  { slug: 'thermal-physics', title: 'Thermal physics', syllabus: '0625', chapter: 'Chapter 2', pages: 4, pdf: null },
  { slug: 'waves-and-sound', title: 'Waves and sound', syllabus: '0625', chapter: 'Chapter 3A', pages: 4, pdf: null },
  { slug: 'light-and-em', title: 'Light and the EM spectrum', syllabus: '0625', chapter: 'Chapter 3B', pages: 4, pdf: null },
];

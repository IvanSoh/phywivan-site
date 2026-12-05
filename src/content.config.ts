import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const markScheme = z.array(z.string());

const topics = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/topics' }),
  schema: z.object({
    title: z.string(),
    slug: z.string(),
    canonical_syllabus: z.enum(['igcse-0625', 'edexcel-igcse', 'a-level-9702']),
    chapter: z.string(),
    syllabi: z.array(
      z.object({ code: z.string(), section: z.string(), verified: z.boolean().default(false) }),
    ),
    sim: z.string().nullable().default(null),
    sim_params: z.string().default(''), // default query for the simulator, e.g. "hl=4&n=400"
    summary: z.string(),
    status: z.enum(['live', 'coming']),
    seeing: z.string().optional(), // "What you're seeing" paragraph under the simulator
    try_this: z.array(z.string()).default([]),
    exam_question: z
      .object({ stem: z.string(), marks: z.number(), paper: z.string(), mark_scheme: markScheme })
      .optional(),
    common_mistake: z.object({ wrong: z.string(), why: z.string() }).optional(),
    questions: z
      .array(
        z.object({
          level: z.enum(['easy', 'medium', 'exam']),
          stem: z.string(),
          marks: z.number(),
          syllabus: z.string().optional(), // e.g. "9702 only"
          mark_scheme: markScheme,
        }),
      )
      .default([]),
    past_papers: z
      .array(
        z.object({
          paper: z.string(),
          session: z.string(),
          question: z.string(),
          url: z.string(),
          verified: z.boolean().default(false),
        }),
      )
      .default([]),
    definitions: z.array(z.object({ term: z.string(), definition: z.string() })).default([]),
    equations: z
      .array(z.object({ eq: z.string(), meaning: z.string(), syllabus: z.string().optional() }))
      .default([]),
    faq: z.array(z.object({ q: z.string(), a: z.string() })).default([]),
    related: z.array(z.string()).default([]),
    notes_pdf: z.string().nullable().default(null),
  }),
});

const guides = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/guides' }),
  schema: z.object({
    title: z.string(),
    description: z.string(), // meta description, ~150 chars
    slug: z.string(),
    published: z.coerce.date(),
    updated: z.coerce.date().optional(),
    level: z.enum(['IGCSE', 'A-Level', 'IGCSE and A-Level']),
    lab: z.object({ url: z.string(), label: z.string() }).optional(),
    notes: z.string().optional(), // slug in src/data/notes.ts
    related: z.array(z.string()).default([]),
    faq: z.array(z.object({ q: z.string(), a: z.string() })).default([]),
  }),
});

export const collections = { topics, guides };

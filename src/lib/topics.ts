import { getCollection, type CollectionEntry } from 'astro:content';
import { byKey, byCode, SYLLABI } from '../data/syllabi';

export type Topic = CollectionEntry<'topics'>;

export const topicUrl = (t: Topic) => `/${t.data.canonical_syllabus}/${t.data.chapter}/${t.data.slug}/`;

let warned = false;
export async function allTopics() {
  const list = await getCollection('topics');
  if (!warned) {
    warned = true;
    const unverified = list.flatMap((t) =>
      t.data.syllabi.filter((s) => !s.verified).map((s) => `${t.data.slug}: ${s.code} § ${s.section}`),
    );
    if (unverified.length) {
      console.warn(
        `\n[phywivan] ${unverified.length} syllabus section codes are unverified. Check them against the official syllabus and set verified: true:\n  - ` +
          unverified.join('\n  - ') + '\n',
      );
    }
  }
  return list.sort((a, b) => a.data.title.localeCompare(b.data.title));
}

/** Topics that belong to a syllabus (via any syllabi[].code) */
export function inSyllabus(list: Topic[], key: string) {
  const s = byKey(key);
  if (!s) return [];
  return list.filter((t) => t.data.syllabi.some((x) => x.code === s.code));
}

export function chipLabel(code: string, section: string) {
  return `${code} · ${section}`;
}

export function searchIndex(list: Topic[]) {
  return list.map((t) => ({
    t: t.data.title,
    s: t.data.syllabi.map((x) => `${x.code} ${x.section}`).join(' '),
    codes: t.data.syllabi.map((x) => x.code),
    sec: Object.fromEntries(t.data.syllabi.map((x) => [x.code, x.section])),
    st: t.data.status,
    u: t.data.status === 'live' ? topicUrl(t) : null,
  }));
}

export { SYLLABI, byKey, byCode };

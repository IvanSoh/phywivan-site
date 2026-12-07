# Launch checklist

## Values only Ivan can supply (`src/config/site.ts`)
- [x] `whatsapp`: 60176618180
- [x] `emailFormAction`: FormSubmit → mrivansoh@gmail.com
- [ ] Activate FormSubmit: submit one notes form on the live site, click the confirmation link in Gmail, then swap the email in `emailFormAction` for the random alias FormSubmit sends.
- [ ] Later: move to MailerLite/Brevo when you want automatic PDF delivery and the weekly email (FormSubmit only forwards sign-ups to your inbox).
- [ ] `analytics.cloudflareToken`: Cloudflare Web Analytics token (pageviews).
- [ ] `analytics.plausibleDomain` (optional): custom events need a tool that records them, e.g. Plausible or GA4. Pageview-only analytics won't show sim interactions or sign-ups.
- [ ] `socials.youtube`: Mr Ivan Soh Physics channel URL.

## Content to add
- [ ] Optional: real results + 2–3 student/parent quotes (first name and school only, with permission) to add as a Results section on `/learn-with-ivan/`.
- [x] Page 1 previews for IGCSE Thermal physics, IGCSE Waves and sound, 9702 Kinematics (`public/notes/preview/`).
- [ ] Optional: put the PDFs in `public/notes/` and set `pdf` in `src/data/notes.ts` for direct download (currently sent by Ivan after email sign-up).
- [ ] Nuclear physics PDF for the half-life topic (`notes_pdf`).

## Must verify before launch
- [ ] Syllabus section numbers (the build prints the list). Check each against the current official syllabus and set `verified: true`:
  - half-life: Edexcel § 7, 9702 § 23.2 (0625 § 5.2 confirmed)
  - solar-system and stars-and-universe: Edexcel § 8 (0625 § 6.1 and 6.2 confirmed)
  - momentum 0625 § 1.6, energy-stores 0625 § 1.7, particle-model 0625 § 2.1, wave-properties 0625 § 3.1
  - beta-minus-decay 9702 § 23.1, lenzs-law 9702 § 20.5, potentiometer 9702 § 10.3
- [ ] Past-paper table for half-life: add real paper / session / question rows and links, then set `verified: true` per row. Until then the tab shows "being checked".
- [ ] Read the half-life and interference questions and mark schemes once as the teacher.
- [ ] Past-paper table for interference (9702 § 8.3): add real paper / session / question rows.
- [ ] Past-paper tables for space physics (0625 § 6.1 and 6.2): add real rows.
- [ ] Read the two space-physics topics' questions and mark schemes once as the teacher.
- [ ] Space physics PDF notes pack (for the Free notes page and the topic sidebars).

## Phase 2
- [ ] Add the three 9702 simulators (Beta-minus, Lenz, Potentiometer) to `public/sims/` with the postMessage glue (see README).
- [ ] Fill those three topics to the same standard as half-life, then `status: live`.
- [ ] 0625 Radioactivity deck → more nuclear topics.

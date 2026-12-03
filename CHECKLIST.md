# Launch checklist

## Values only Ivan can supply (`src/config/site.ts`)
- [ ] `whatsapp`: WhatsApp number, digits only, e.g. `60123456789`. Until then the trial form says "opens very soon".
- [ ] `emailFormAction`: form endpoint from Brevo or MailerLite. Until then email forms say "not connected yet".
- [ ] `analytics.cloudflareToken`: Cloudflare Web Analytics token (pageviews).
- [ ] `analytics.plausibleDomain` (optional): custom events need a tool that records them, e.g. Plausible or GA4. Pageview-only analytics won't show sim interactions or sign-ups.
- [ ] `socials.youtube`: Mr Ivan Soh Physics channel URL.

## Content to add
- [ ] Real results + 3 student/parent quotes (first name and school only, with permission): `/learn-with-ivan/` Results box and homepage proof strip.
- [ ] Photo of Ivan teaching: `/about/`.
- [ ] Free notes PDFs in `public/notes/` (Thermal, Waves 3A, Waves 3B, Nuclear physics) and the email provider's automation that sends them.
- [ ] Nuclear physics PDF for the half-life topic (`notes_pdf`).

## Must verify before launch
- [ ] Syllabus section numbers (the build prints the list). Check each against the current official syllabus and set `verified: true`:
  - half-life: 0625 § 5.2.4, Edexcel § 7, 9702 § 23.2
  - momentum 0625 § 1.6, energy-stores 0625 § 1.7, particle-model 0625 § 2.1, wave-properties 0625 § 3.1
  - beta-minus-decay 9702 § 23.1, lenzs-law 9702 § 20.5, potentiometer 9702 § 10.3
- [ ] Past-paper table for half-life: add real paper / session / question rows and links, then set `verified: true` per row. Until then the tab shows "being checked".
- [ ] Read the half-life questions and mark schemes once as the teacher.

## Phase 2
- [ ] Add the three 9702 simulators (Beta-minus, Lenz, Potentiometer) to `public/sims/` with the postMessage glue (see README).
- [ ] Fill those three topics to the same standard as half-life, then `status: live`.
- [ ] 0625 Radioactivity deck → more nuclear topics.

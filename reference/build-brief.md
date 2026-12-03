# Build brief: phywivan.pro (Phase 1)

You are building **phywivan.pro**, a free interactive physics resource site for Cambridge IGCSE 0625, Edexcel IGCSE and A-Level 9702 students, made by Mr Ivan Soh (physics teacher, VBest tuition centre, Selangor, Malaysia). Handle: #phywivan.

## Why the site exists
1. **Marketing funnel:** Threads posts link to individual simulator pages, which lead to free notes (email capture) and then to paid classes ("Learn with Ivan").
2. **Resource site:** compete with Physics & Maths Tutor on depth in physics only. Every topic gets a simulator, notes, graded questions, past-paper mapping and definitions, all in one teacher's consistent style.

## Reference prototype
`reference/prototype.html` in this repo is the approved prototype. Match its layout, components, copy tone and simulator behaviour. It is a single file with hash routing; rebuild it as a proper multi-page Astro site. Don't ship the prototype file itself.

## Stack (fixed)
- **Astro** (latest stable), static output, TypeScript, no UI framework unless a component really needs one
- Plain scoped CSS with design tokens. No Tailwind.
- Content in **Astro content collections** (markdown + frontmatter)
- Host: **Cloudflare Pages**, connected to this GitHub repo; custom domain **phywivan.pro**
- Node LTS; `npm run build` outputs to `dist/`

## Design system: "Quiet Monochrome" (non-negotiable)
- UI is black / white / grey only. **VBest navy `#34588b`** is the single brand accent (dark mode: `#86a6d6`). The simulators carry the colour.
- Hairline 1px borders, flat cards with 8px radius. No shadows, gradients or glassmorphism.
- System font stack including Noto Sans SC. Tabular numbers in figures and tables. Sentence case everywhere, no ALL-CAPS.
- Semantic green / red / amber only for meaning (text, dots, thin lines), never large fills.
- Hierarchy through weight and size, not colour.
- **Light mode by default**, with a dark toggle that is always visible; remember the choice in localStorage and respect `prefers-color-scheme` on first visit.
- 150–200ms fades only, no scroll animations; honour `prefers-reduced-motion`.
- 4px spacing grid; dense tables (36–40px rows).
- Mobile-first: most traffic comes from Threads on phones. Everything must work at 360px with no sideways scroll, and simulators must work by touch.
- Copy the tokens from the prototype's `:root` block into `src/styles/tokens.css`.

## Information architecture
```
/                               Home
/igcse-0625/                    Syllabus index (topics grouped by chapter)
/igcse-0625/[chapter]/[topic]/  Topic hub (main template)
/edexcel-igcse/ ...             Same structure
/a-level-9702/ ...              Same structure
/notes/                         All free notes
/challenge/                     Weekly challenge (current one + archive)
/learn-with-ivan/               Conversion page
/about/
/members/                       Placeholder only in Phase 1 (noindex)
```
One topic can belong to more than one syllabus (half-life sits in 0625, Edexcel and 9702). Keep **one canonical topic page** and list every syllabus code on it. Other syllabus indexes link to that canonical URL; never duplicate pages.

## Topic hub template (most important; the user has approved this layout)
Header: breadcrumb, syllabus chips (e.g. `0625 · 5.2`, `9702 · 23.2`), H1, one-line description, "Share this setup" button.

Five tabs. Each tab is a real anchored section, all rendered in the HTML for SEO; the tabs only toggle what is visible.
1. **Learn:** simulator, readout strip, controls, "What you're seeing", "Try this" (3 tasks), then one exam-style question with a hidden mark scheme and one common-mistake callout.
2. **Notes:** an on-page summary (key ideas, equations, diagrams) plus a "Get the 4-page PDF" email capture.
3. **Questions:** graded easy / medium / exam. Each question has its marks shown and a "Show mark scheme" reveal.
4. **Past papers:** a table of paper, session, question number and topic, with links to the official or public paper sources. **Do not host Cambridge or Edexcel PDFs.**
5. **Definitions:** key terms and equations, with a flashcard mode (flip card, next, shuffle).

Sidebar on desktop, stacked below the content on mobile:
- free notes email capture
- "Stuck on this topic?" card linking to Learn with Ivan
- 3 related tools

### Simulators
- Each simulator is a self-contained HTML file in `public/sims/<slug>/index.html`, embedded in the Learn tab with a responsive `<iframe>`.
- State comes in through URL params passed to the iframe (e.g. `?hl=4&n=400`). "Share this setup" copies `https://phywivan.pro/<topic-url>?hl=4&n=400`, and the topic page forwards its query string to the iframe.
- The simulator posts `{type:'sim-event', name:'interact'}` to the parent on first interaction, so analytics can count it.
- The simulator follows the parent's theme (light/dark), received by postMessage.
- **Phase 1:** port the radioactive-decay simulator from the prototype into `public/sims/radioactive-decay/`.

### Content schema (`src/content/topics/*.md` frontmatter)
```yaml
title: Radioactive decay and half-life
slug: half-life
canonical_syllabus: igcse-0625
chapter: nuclear-physics
syllabi:
  - { code: "0625", section: "5.2", verified: false }
  - { code: "9702", section: "23.2", verified: false }
  - { code: "Edexcel", section: "7", verified: false }
sim: radioactive-decay        # folder in public/sims, or null
summary: One line for the meta description and cards
status: live | coming
try_this: [ ... ]
exam_question: { stem, marks, mark_scheme: [ ... ] }
common_mistake: { wrong, why }
questions: [ { level, stem, marks, mark_scheme: [ ... ] } ]
past_papers: [ { paper, session, question, url } ]
definitions: [ { term, definition } ]
equations: [ { latex_or_text, meaning } ]
related: [ slug, slug, slug ]
notes_pdf: /notes/nuclear-physics.pdf   # or null
```
The markdown body = the Notes tab summary.

**Syllabus section numbers are unverified.** Add `verified: false` and show nothing different to visitors, but print a build-time warning listing every unverified code so they can be checked against the official syllabus later.

## Homepage
Copy the prototype:
- hero (headline, lead, topic search, live mini simulator)
- syllabus tabs with a topic list showing Live / Coming status
- this week's challenge with a reveal button
- "Learn with the person who built this"
- free notes cards
- closing CTA band
- footer

Search runs on the client over a JSON index of topics built at build time.

## Learn with Ivan
Copy the prototype: 3 class options, a Results section, a FAQ for parents, and a trial-booking form (name, syllabus + exam year, WhatsApp number).

## Forms and leads
- Put every external value in **one config file** `src/config/site.ts`: WhatsApp number, email-provider form endpoint, social links, analytics IDs. Use clearly marked `TODO` placeholders where the value isn't known yet.
- Email capture: plain HTML form posting to the endpoint in the config, so a provider (Brevo or MailerLite) can be plugged in later. Show the success state in-page.
- Trial form: on submit, open `https://wa.me/<number>?text=<prefilled message>` built from the fields. **No personal data in URLs except the WhatsApp text the student sends themselves.**
- No pop-ups on arrival, no login walls, no ads.

## Analytics
- Cloudflare Web Analytics snippet, with the token from the config.
- A tiny `track(name, props)` helper that is safe to call when no provider is set up. Events:
  - `sim_interact`
  - `answer_reveal`
  - `tab_view`
  - `notes_signup`
  - `whatsapp_click`
  - `share_setup`
  - `search`
- Keep UTM params when visitors move from page to page within the session, so a sign-up can be traced back to the Threads post that brought them.

## SEO
- Per-page title, meta description, canonical URL, Open Graph and Twitter tags.
- An auto-generated OG image per topic is welcome; if it takes too long, use one static OG image for now.
- JSON-LD:
  - `LearningResource` + `FAQPage` on topic hubs
  - `Person` for Ivan on /about and /learn-with-ivan
  - `BreadcrumbList` on every page
- `sitemap.xml` (via @astrojs/sitemap) and `robots.txt`, with /members disallowed.
- Clean URLs, lowercase, hyphenated. Lighthouse 95+ on mobile for Performance, Accessibility, Best Practices and SEO.

## Content rules
- **Copyright:** never copy Cambridge or Edexcel question text word for word. Write original questions in the exam's style, and label them "Original question in the style of Paper X".
- **Never invent** results, testimonials, student numbers, fees or credentials. Leave visible dashed-border placeholder boxes (as in the prototype) where real proof will go.
- Tone: warm but professional, clear and direct, written for a 15–18 year old. Parent-facing copy is slightly more formal.
- Accessibility: 44px tap targets, visible focus, semantic headings, alt text, and contrast that meets WCAG AA in both themes.

## Phase 1 scope (do this now, then stop)
1. Scaffold the Astro project, tokens, layout, header (with theme toggle) and footer.
2. Build the homepage, `/igcse-0625/` index, `/learn-with-ivan/`, `/about/` and `/notes/`.
3. Build the topic hub template and **one fully filled topic: half-life**, with all 5 tabs filled. Write the content with physics you are confident is correct: at least 6 graded questions with mark schemes, 8+ definitions, and a past-papers table. If you can't verify a past-paper reference, leave the table rows as a marked TODO rather than inventing them.
4. Create `status: coming` stub entries (topic list only, no hub page yet) for:
   - 0625: momentum, energy stores, particle model, wave properties
   - 9702: beta-minus decay, Lenz's law, potentiometer & internal resistance
   - The three 9702 simulators already exist as HTML files. I will add them to `public/sims/` myself in Phase 2.
5. Write `src/config/site.ts` with TODO placeholders, a README (how to add a topic, how to add a simulator, how to deploy) and a `CHECKLIST.md` listing every TODO.
6. Run `npm run build` and fix every error and warning except the unverified-syllabus list.
7. Check the built site at 360px, 768px and 1280px in light and dark mode. Use Playwright screenshots if available.
8. Commit with clear messages and push to `main`.
9. **Tell me exactly** which Cloudflare Pages settings to enter, and how to attach `phywivan.pro` as the custom domain.
   - Settings: framework preset, build command, output directory, Node version.
   - Then stop and wait for my review before Phase 2.

## Out of scope for Phase 1
Members area logic, payments, a CMS, multilingual pages, and building new simulators beyond porting radioactive decay.

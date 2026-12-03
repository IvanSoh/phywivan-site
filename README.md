# phywivan.co

Free interactive physics for Cambridge IGCSE 0625, Edexcel IGCSE and A-Level 9702, by Mr Ivan Soh.
Astro static site, deployed on Cloudflare Pages.

## Run it locally
```bash
npm install
npm run dev        # http://localhost:4321
npm run build      # outputs to dist/
```

## Where things live
| What | Where |
|---|---|
| All external settings (WhatsApp, email form, analytics, socials) | `src/config/site.ts` |
| Topics (one markdown file each) | `src/content/topics/*.md` |
| Topic schema (allowed fields) | `src/content.config.ts` |
| Syllabus chapters | `src/data/syllabi.ts` |
| Weekly challenge | `src/data/challenges.ts` (newest first) |
| Free notes list | `src/data/notes.ts`, PDFs in `public/notes/` |
| Simulators | `public/sims/<slug>/index.html` |
| Design tokens (Quiet Monochrome) | `src/styles/global.css` |
| Approved prototype + build brief | `reference/` |

## Add a topic
1. Copy `src/content/topics/half-life.md` to `src/content/topics/<slug>.md`.
2. Fill the frontmatter. `canonical_syllabus` + `chapter` + `slug` set the URL: `/<canonical_syllabus>/<chapter>/<slug>/`.
   List every syllabus the topic belongs to under `syllabi`. It appears in each syllabus index but has **one** page.
3. Write the Notes tab as the markdown body.
4. Set `status: live`. While `status: coming`, the topic shows in lists but gets no page.
5. `npm run build`. The build warns about any syllabus section with `verified: false`.

Question stems must be **original** (never copied from Cambridge/Pearson papers).

## Add a simulator
1. Put a self-contained HTML file at `public/sims/<slug>/index.html`.
2. Set `sim: <slug>` and `sim_params: "a=1&b=2"` (defaults) on the topic.
3. To plug into the page, the simulator should:
   - read its settings from URL params (so "Share this setup" links work),
   - `parent.postMessage({type:'sim-state', params:'a=1&b=2'}, '*')` whenever settings change,
   - `parent.postMessage({type:'sim-event', name:'interact'}, '*')` once on first interaction,
   - `parent.postMessage({type:'sim-height', h: document.body.scrollHeight}, '*')` when its height changes,
   - listen for `{type:'theme', theme:'light'|'dark'}` and set `data-theme` on `<html>`.
   `public/sims/radioactive-decay/index.html` is the reference implementation (about 20 lines of glue at the bottom).

## Deploy (Cloudflare Pages)
Workers & Pages → Create → Pages → Connect to Git → `IvanSoh/phywivan-site`

| Setting | Value |
|---|---|
| Framework preset | Astro |
| Build command | `npm run build` |
| Build output directory | `dist` |
| Environment variable | `NODE_VERSION` = `22` |

Then: project → Custom domains → Set up a custom domain → `phywivan.co` (and `www.phywivan.co` redirecting to it).
Every push to `main` redeploys automatically.

## Analytics events
`sim_interact`, `answer_reveal`, `tab_view`, `notes_signup`, `whatsapp_click`, `share_setup`, `search`, `cta_click`, `flashcards_open`.
Each event is pushed to `window.dataLayer`, and to Plausible if `plausibleDomain` is set. UTM tags from the landing URL are attached for the whole session.

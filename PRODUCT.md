# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users
Primary: IGCSE and A-Level physics students, aged 13 to 19, mostly in Malaysia and abroad, revising on their phones. Many arrive from Mr Ivan Soh's Threads posts or from search, landing on a single topic or guide. Secondary: parents deciding whether to book tuition with Mr Ivan.

## Product Purpose
phywivan.pro is a free physics lab: interactive simulators, notes, graded questions and mark schemes, mapped section by section to Cambridge IGCSE 0625, Edexcel International GCSE 4PH1 and Cambridge A-Level 9702. It is also the marketing front door for Mr Ivan Soh's tuition (Learn with Ivan, through VBest). Success means three things, all equally wanted: students use the labs and return (a free resource in the way Physics & Maths Tutor is), students leave an email for the free notes, and students or parents contact Mr Ivan on WhatsApp to book tuition.

## Positioning
Every topic is something you can play with, built and taught by the same working physics teacher, and mapped to the exact syllabus section and exam style. Past-paper sites give papers; this gives the experiment, the explanation and the exam question in one place.

## Operating Context
Visitors come from Threads (mobile, short attention), Google (a specific topic or equation), and Mr Ivan's own students. Most sessions are on phones. Content is added weekly: new labs, guides and notes.

## Capabilities and Constraints
- Astro static site on Cloudflare Workers, deployed from GitHub (IvanSoh/phywivan-site), domain phywivan.pro.
- Simulators are standalone HTML files under public/sims/, embedded in topic pages; they follow the page's light/dark theme by message.
- Each topic page: simulator, what you're seeing, try this, exam question, common mistake, graded questions with mark schemes, past papers, notes, definitions, equations, FAQ.
- Pages: home, syllabus pages (full syllabus outline with live/coming/planned sections), topic pages, guides, free notes (page-1 previews, email form via FormSubmit), past papers (official sources), Learn with Ivan (WhatsApp 017-661 8180), members (noindex).
- Home preview animation rotates between five sims on each load.
- Light and dark mode both required.

## Brand Commitments
- Name: phywivan; author shown as Mr Ivan Soh, physics teacher. Links to VBest (vbest.edu.my) and his VIP teacher profile.
- The user gave the redesign a free hand on the visual identity: only content, links and functions must stay. The user asked for a "more futuristic" look.

## Evidence on Hand
- Real: 4 live labs (half-life, superposition and interference, Earth and the Solar System, Stars and the Universe), 10 guides, 3 free notes PDFs with page-1 previews, full syllabus outlines.
- No testimonials, student results, review counts or student numbers exist. Do not invent any.

## Product Principles
1. Show the physics working before explaining it.
2. Every page maps to an exact syllabus section and exam style.
3. Free first; tuition is offered, never forced.
4. Phone first: a student on Threads must reach a working lab in one tap.
5. Never claim results, numbers or endorsements that are not real.

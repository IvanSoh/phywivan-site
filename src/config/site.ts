// Every external value the site needs lives here.
// Anything marked TODO is listed in CHECKLIST.md.

export const SITE = {
  name: 'phywivan',
  url: 'https://phywivan.pro',
  tagline: 'Physics you can play with, mapped to your exam.',
  description:
    'Free interactive physics simulators, notes and exam questions for Cambridge IGCSE 0625, Edexcel IGCSE and A-Level 9702. Built by Mr Ivan Soh.',
  author: {
    name: 'Ivan Soh',
    displayName: 'Mr Ivan Soh',
    jobTitle: 'Physics teacher and Branch Principal',
    worksFor: 'VBest',
    worksForUrl: 'https://www.vbest.edu.my',
    location: 'Selangor, Malaysia',
  },

  // WhatsApp number in international format, digits only, e.g. '60123456789'.
  whatsapp: 'TODO', // TODO: Ivan's WhatsApp number

  // Email capture. Paste the form action URL from Brevo or MailerLite.
  // While this is 'TODO', forms show a "not connected yet" message instead of posting.
  emailFormAction: 'TODO', // TODO: email provider form endpoint

  analytics: {
    // Cloudflare Web Analytics token (pageviews). Dashboard > Analytics & Logs > Web Analytics.
    cloudflareToken: 'TODO', // TODO
    // Optional: Plausible domain for custom events (sim_interact, notes_signup ...).
    // Leave '' to skip. Events are always pushed to window.dataLayer as well.
    plausibleDomain: '',
  },

  socials: {
    threads: 'https://www.threads.net/@mrivansoh',
    instagram: 'https://www.instagram.com/mrivansoh',
    tiktok: 'https://www.tiktok.com/@mr.ivan.soh',
    youtube: 'TODO', // TODO: Mr Ivan Soh Physics YouTube channel URL
  },
} as const;

export const isSet = (v: string) => !!v && v !== 'TODO';

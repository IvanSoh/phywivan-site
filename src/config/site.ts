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
    worksForUrl: 'https://vbest.edu.my',
    // Lists the VBest intensive booster classes.
    boosterUrl: 'https://www.vbest.edu.my/vbest-programs/',
    profileUrl: 'https://www.vip.edu.my/topic/teacher/mr-ivan/',
    location: 'Selangor, Malaysia',
  },

  // WhatsApp number in international format, digits only, e.g. '60123456789'.
  whatsapp: '60176618180',
  whatsappDisplay: '017-661 8180',
  // WhatsApp QR code, English pages only. Replace the file if the code is ever reset in WhatsApp.
  whatsappQr: '/img/whatsapp-qr.png',

  // WeChat ID for parents in China (WhatsApp is blocked there). Shown on /zh/ once filled in.
  wechat: '',
  // WeChat QR code image (Ivan Soh 苏老师). Replace the file if WeChat ever resets the code.
  wechatQr: '/img/wechat-qr.png',
  email: 'mrivansoh@gmail.com',

  // Trial class facts, shown on the Classes page. Leave '' until Ivan confirms each one.
  trial: { price: '', length: '', format: '' },

  // Email capture. Currently FormSubmit (free email relay): every sign-up is emailed to Ivan.
  // After the first submission FormSubmit emails an activation link, then a random alias:
  // replace the address below with https://formsubmit.co/ajax/<alias> to hide the email from page source.
  // To move to Brevo/MailerLite later, paste that provider's endpoint here.
  emailFormAction: 'https://formsubmit.co/ajax/mrivansoh@gmail.com',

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

// Pre-filled WhatsApp message for trial-class bookings (the main goal of the site).
export const waTrial = (where = '') =>
  `https://wa.me/${SITE.whatsapp}?text=${encodeURIComponent('Hi Mr Ivan, I would like to book a physics trial class.' + (where ? ` (${where})` : ''))}`;

export const isSet = (v: string) => !!v && v !== 'TODO';

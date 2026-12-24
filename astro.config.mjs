import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://phywivan.pro',
  trailingSlash: 'always',
  build: { format: 'directory' },
  integrations: [
    sitemap({ customPages: ['https://phywivan.pro/motor/'], filter: (page) => !page.includes('/members/') }),
  ],
});

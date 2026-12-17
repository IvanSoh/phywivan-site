// Site-wide behaviour: theme, analytics helper, UTM carry-over, reveals, forms, share, tracking.
declare global {
  interface Window { dataLayer?: unknown[]; plausible?: (n: string, o?: { props?: Record<string, unknown> }) => void; phyTrack: typeof track; }
}

const root = document.documentElement;
const $$ = <T extends Element = HTMLElement>(s: string, el: ParentNode = document) => [...el.querySelectorAll<T>(s)];

/* ---------- analytics (safe when no provider is configured) ---------- */
export function track(name: string, props: Record<string, unknown> = {}) {
  const p = { ...props, ...utm() };
  try { (window.dataLayer = window.dataLayer || []).push({ event: name, ...p }); } catch (_) {}
  try { window.plausible?.(name, { props: p }); } catch (_) {}
}
window.phyTrack = track;

/* ---------- UTM carry-over within the session ---------- */
const UTM_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content'];
function utm(): Record<string, string> {
  try { return JSON.parse(sessionStorage.getItem('pv-utm') || '{}'); } catch (_) { return {}; }
}
(() => {
  const q = new URLSearchParams(location.search);
  const found = Object.fromEntries(UTM_KEYS.filter((k) => q.get(k)).map((k) => [k, q.get(k)!]));
  if (Object.keys(found).length) { try { sessionStorage.setItem('pv-utm', JSON.stringify(found)); } catch (_) {} }
})();

/* ---------- toast ---------- */
let toastTimer = 0;
export function toast(msg: string) {
  const t = document.getElementById('toast');
  if (!t) return;
  t.textContent = msg;
  t.classList.add('on');
  clearTimeout(toastTimer);
  toastTimer = window.setTimeout(() => t.classList.remove('on'), 2400);
}

/* ---------- theme ---------- */
const isDark = () => root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
export function broadcastTheme() {
  const theme = isDark() ? 'dark' : 'light';
  $$<HTMLIFrameElement>('iframe[data-sim]').forEach((f) => f.contentWindow?.postMessage({ type: 'theme', theme }, '*'));
}
document.getElementById('theme-toggle')?.addEventListener('click', () => {
  const next = isDark() ? 'light' : 'dark';
  const apply = () => {
    root.dataset.theme = next;
    try { localStorage.setItem('pv-theme', next); } catch (_) {}
    broadcastTheme();
  };
  // 200 ms cross-fade where the browser supports it; instant otherwise or with reduced motion.
  const d = document as Document & { startViewTransition?: (cb: () => void) => unknown };
  if (d.startViewTransition && !matchMedia('(prefers-reduced-motion: reduce)').matches) d.startViewTransition(apply);
  else apply();
});

/* ---------- sim skeletons: fade each sim in once it has loaded ---------- */
const ready = (f: HTMLIFrameElement) => f.classList.add('ready');
$$<HTMLIFrameElement>('iframe[data-sim]').forEach((f) => {
  try { if (f.getAttribute('src') && f.contentDocument?.readyState === 'complete' && f.contentWindow?.location.href !== 'about:blank') ready(f); } catch (_) { ready(f); }
  f.addEventListener('load', () => { if (f.getAttribute('src')) ready(f); });
  window.setTimeout(() => ready(f), 4000);
});
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', broadcastTheme);

/* ---------- reveal answers ---------- */
$$<HTMLButtonElement>('[data-reveal]').forEach((b) => {
  const label = b.textContent;
  b.addEventListener('click', () => {
    const a = document.getElementById(b.dataset.reveal!);
    if (!a) return;
    const open = a.hidden;
    a.hidden = !open;
    b.setAttribute('aria-expanded', String(open));
    b.textContent = open ? 'Hide' : label;
    if (open) track('answer_reveal', { id: b.dataset.reveal });
  });
});

/* ---------- WhatsApp and social clicks ---------- */
// Any WhatsApp or social link without its own data-track still gets counted, with the page it was clicked on.
document.addEventListener('click', (e) => {
  const a = (e.target as HTMLElement).closest?.('a[href]') as HTMLAnchorElement | null;
  if (!a || a.dataset.track) return;
  if (/wa\.me|api\.whatsapp\.com/.test(a.href)) track('whatsapp_click', { where: location.pathname });
  else if (/threads\.net|instagram\.com|tiktok\.com|youtube\.com/.test(a.href)) track('social_click', { where: location.pathname, to: a.hostname });
});

/* ---------- generic click tracking ---------- */
$$('[data-track]').forEach((el) => el.addEventListener('click', () => track(el.dataset.track!, { where: el.dataset.trackWhere })));

/* ---------- forms ---------- */
function msg(form: HTMLFormElement, text: string, kind: 'ok' | 'warn') {
  const m = form.querySelector<HTMLElement>('.form-msg');
  if (!m) return;
  m.textContent = text;
  m.className = `form-msg ${kind}`;
}

$$<HTMLFormElement>('form[data-email-form]').forEach((f) => {
  f.addEventListener('submit', async (e) => {
    e.preventDefault();
    const action = f.dataset.action || '';
    if (!action || action === 'TODO') { msg(f, 'Thanks! Sign-ups open very soon. This form is not connected yet.', 'warn'); return; }
    const data = new FormData(f);
    if (data.get('_honey')) return; // bot
    Object.entries(utm()).forEach(([k, v]) => data.set(k, v));
    data.set('page', location.pathname);
    data.set('_subject', f.dataset.subject || `phywivan notes sign-up: ${f.dataset.topic || 'notes'}`);
    data.set('_template', 'table');
    const btn = f.querySelector<HTMLButtonElement>('button[type=submit]');
    if (btn) btn.disabled = true;
    try {
      const r = await fetch(action, { method: 'POST', body: data, headers: { Accept: 'application/json' } });
      if (!r.ok) throw new Error(String(r.status));
      msg(f, f.dataset.ok || "Done. Mr Ivan will send the PDF to your inbox.", 'ok');
      track(f.dataset.event || 'notes_signup', { topic: f.dataset.topic });
      f.reset();
    } catch (_) {
      msg(f, 'Something went wrong. Please try again in a minute.', 'warn');
    } finally {
      if (btn) btn.disabled = false;
    }
  });
});

$$<HTMLFormElement>('form[data-wa-form]').forEach((f) => {
  f.addEventListener('submit', (e) => {
    e.preventDefault();
    const num = f.dataset.wa || '';
    if (!num || num === 'TODO') { msg(f, 'WhatsApp booking opens very soon.', 'warn'); return; }
    const d = new FormData(f);
    const text = `Hi Mr Ivan, I'd like to book a trial class.\nStudent: ${d.get('name')}\nSyllabus and exam: ${d.get('syllabus')}`;
    track('whatsapp_click', { where: 'trial_form' });
    window.open(`https://wa.me/${num}?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
    msg(f, 'Opening WhatsApp…', 'ok');
  });
});

/* ---------- copy helper ---------- */
export async function copy(text: string, label = 'Copied') {
  try { await navigator.clipboard.writeText(text); toast(`${label}: ${text}`); } catch (_) { toast(text); }
}

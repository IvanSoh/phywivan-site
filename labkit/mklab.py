#!/usr/bin/env python3
"""Build a 3D lab artboard (.dc.html) for a VBEST chapter canvas from a small spec.

usage: mklab.py spec.py out.dc.html BLOB_URL
A spec module defines: PREFIX, NAME, TITLE, ARIA, DARK (bool), SIDE (None or panel title),
CAM (pos, target), STATE (JS object literal string), METHODS (JS class methods: setup, tick, vals, optional changed/side).
"""
import importlib.util, sys, html

spec_path, out, blob = sys.argv[1], sys.argv[2], sys.argv[3]
sp = importlib.util.spec_from_file_location('spec', spec_path); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
P = S.PREFIX
dark = getattr(S, 'DARK', False)
side = getattr(S, 'SIDE', None)
side_w = getattr(S, 'SIDE_W', 230)
side_h = getattr(S, 'SIDE_H', 110)
bg = '#0E1626' if dark else '#F7FAFD'
border = '#1E2C44' if dark else '#E7EEF7'
head_col, line_col = ('#FFFFFF', '#CBD9EC') if dark else ('#1C2A3E', '#3A4A60')
cam = S.CAM

side_html = '' if not side else f'''
    <div style="position:absolute;right:12px;top:12px;width:{side_w}px;max-width:calc(100% - 24px);background:#FFFFFF;border:1px solid #DEE6F0;border-radius:10px;padding:6px 8px">
      <canvas id="{P}-side" aria-label="{html.escape(side)}" style="display:block;width:100%;height:{side_h}px"></canvas>
    </div>'''

doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>3D lab: {html.escape(S.TITLE)}</title>
<script src="./support.js"></script>
<script src="{blob}"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@600;700;800&amp;family=Montserrat:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
*{{box-sizing:border-box}}
input[type=range]{{accent-color:#34588B;width:100%;height:28px;margin:0;cursor:pointer}}
button{{font-family:Montserrat,system-ui,sans-serif}}
button:focus-visible,input:focus-visible{{outline:3px solid rgba(52,88,139,.35);outline-offset:2px}}
</style>
</helmet>
<section aria-label="3D lab: {html.escape(S.TITLE)}" style="font-family:Montserrat,system-ui,sans-serif;color:#1C2A3E;background:#FFFFFF;border:1px solid #ECF1F8;border-radius:16px;box-shadow:0 2px 6px rgba(36,63,99,.07);padding:16px;display:flex;flex-direction:column;gap:14px">
  <div style="display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 14px">
    <span style="font:700 11.5px Montserrat,sans-serif;letter-spacing:.08em;color:#5A6A82">3D LAB</span>
    <h2 style="margin:0;font:800 22px/1.2 Poppins,sans-serif;letter-spacing:-.01em;color:#1C2A3E">{html.escape(S.TITLE)}</h2>
    <span style="font:500 13px Montserrat,sans-serif;color:#5A6A82">Drag the model to look round it.</span>
  </div>

  <div style="position:relative;width:100%;aspect-ratio:16 / 9;min-height:380px;border-radius:12px;border:1px solid {border};overflow:hidden;background:{bg}">
    <canvas id="{P}-gl" role="img" aria-label="{html.escape(S.ARIA)}" style="display:block;width:100%;height:100%;touch-action:pan-y"></canvas>
    <div style="position:absolute;left:14px;top:12px;max-width:min(56%,440px);pointer-events:none;display:flex;flex-direction:column;gap:2px">
      <span style="font:700 15px/1.35 Poppins,sans-serif;color:{head_col}">{{{{ statHead }}}}</span>
      <span style="font:500 13px/1.45 Montserrat,sans-serif;color:{line_col}">{{{{ statLine }}}}</span>
    </div>{side_html}
  </div>

  <div style="display:flex;flex-wrap:wrap;gap:8px">
    <sc-for list="{{{{ btns }}}}" as="bt" hint-placeholder-count="3">
      <button onClick="{{{{ bt.pick }}}}" style="{{{{ bt.style }}}}" aria-pressed="{{{{ bt.on }}}}">{{{{ bt.label }}}}</button>
    </sc-for>
  </div>
  <sc-if value="{{{{ hasBtns2 }}}}" hint-placeholder-val="{{{{ false }}}}">
    <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center">
      <span style="font:600 13px Montserrat,sans-serif;color:#243F63;margin-right:4px">{{{{ btns2Label }}}}</span>
      <sc-for list="{{{{ btns2 }}}}" as="b2" hint-placeholder-count="3">
        <button onClick="{{{{ b2.pick }}}}" style="{{{{ b2.style }}}}" aria-pressed="{{{{ b2.on }}}}">{{{{ b2.label }}}}</button>
      </sc-for>
    </div>
  </sc-if>
  <sc-if value="{{{{ hasToggles }}}}" hint-placeholder-val="{{{{ true }}}}">
    <div style="display:flex;flex-wrap:wrap;gap:8px">
      <sc-for list="{{{{ toggles }}}}" as="tg" hint-placeholder-count="3">
        <button onClick="{{{{ tg.pick }}}}" style="{{{{ tg.style }}}}" aria-pressed="{{{{ tg.on }}}}">{{{{ tg.label }}}}</button>
      </sc-for>
    </div>
  </sc-if>

  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px 22px">
    <sc-for list="{{{{ sliders }}}}" as="sl" hint-placeholder-count="2">
      <div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:4px">
          <label for="{{{{ sl.id }}}}" style="font:600 13px Montserrat,sans-serif;color:#243F63">{{{{ sl.label }}}}</label>
          <span style="font:700 12.5px Montserrat,sans-serif;color:#34588B;background:#EDF2F9;padding:3px 10px;border-radius:999px;font-variant-numeric:tabular-nums">{{{{ sl.show }}}}</span>
        </div>
        <input id="{{{{ sl.id }}}}" type="range" min="{{{{ sl.min }}}}" max="{{{{ sl.max }}}}" step="{{{{ sl.step }}}}" value="{{{{ sl.value }}}}" onChange="{{{{ sl.onChange }}}}" onInput="{{{{ sl.onChange }}}}"/>
      </div>
    </sc-for>
  </div>

  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px">
    <sc-for list="{{{{ readouts }}}}" as="r" hint-placeholder-count="4">
      <div style="{{{{ r.style }}}}">
        <div style="font:600 11.5px Montserrat,sans-serif;letter-spacing:.04em;color:#5A6A82">{{{{ r.label }}}}</div>
        <div style="font:700 19px/1.25 Poppins,sans-serif;color:#1C2A3E;margin-top:4px;font-variant-numeric:tabular-nums">{{{{ r.value }}}}</div>
        <div style="font:500 12px/1.4 Montserrat,sans-serif;color:#5A6A82;margin-top:3px">{{{{ r.note }}}}</div>
      </div>
    </sc-for>
  </div>
  <div style="font:500 12px/1.5 Montserrat,sans-serif;color:#5A6A82">{{{{ foot }}}}</div>
</section>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1100,"height":1000}}}}'>
class Component extends DCLogic {{
  state = Object.assign({{ run: true, statHead: '', statLine: '', tick: 0 }}, {S.STATE});

  /* ---------- shared kit ---------- */
  C() {{ return {{ ink: '#1C2A3E', dark: '#243F63', blue: '#34588B', light: '#5C7BA5', pale: '#8EA5C4', sub: '#5A6A82', line: '#DEE6F0', red: '#D03231', amber: '#E0A100', amberDk: '#7A5200', purple: '#9D7BEB', green: '#2E8B57', bg: '{bg}' }}; }}
  pill(on, solid) {{ return {{ minHeight: '44px', padding: '0 16px', borderRadius: '999px', border: '1px solid ' + (on ? '#34588B' : '#DEE6F0'), background: on && solid ? '#34588B' : on ? '#EDF2F9' : '#FFFFFF', color: on && solid ? '#FFFFFF' : on ? '#243F63' : '#3A4A60', font: '600 13px Montserrat, sans-serif', cursor: 'pointer' }}; }}
  card(hl) {{ return {{ background: hl ? '#EDF2F9' : '#FFFFFF', border: '1px solid ' + (hl ? '#CBD9EC' : '#ECF1F8'), borderRadius: '12px', padding: '12px 14px', boxShadow: '0 1px 3px rgba(36,63,99,.05)' }}; }}
  sup(n) {{ const m = {{ '-': '⁻', '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹' }}; return String(n).split('').map(ch => m[ch]).join(''); }}
  sci(v, d) {{ if (!v) return '0'; const e = Math.floor(Math.log10(Math.abs(v))), m = v / Math.pow(10, e); return m.toFixed(d == null ? 2 : d) + ' × 10' + this.sup(e); }}
  label(text, color, size, bg) {{
    const T = window.THREE, c = document.createElement('canvas'), x = c.getContext('2d'), px = 48;
    x.font = '700 ' + px + 'px Montserrat, system-ui, sans-serif'; const w = Math.ceil(x.measureText(text).width) + 28;
    c.width = w; c.height = px + 24; x.font = '700 ' + px + 'px Montserrat, system-ui, sans-serif';
    x.fillStyle = bg || {'"rgba(14,22,38,0.72)"' if dark else '"rgba(255,255,255,0.88)"'}; x.beginPath(); x.roundRect(0, 0, w, px + 24, 14); x.fill();
    x.fillStyle = color || {'"#E2EAF5"' if dark else '"#3A4A60"'}; x.textBaseline = 'middle'; x.fillText(text, 14, (px + 24) / 2 + 2);
    const tex = new T.CanvasTexture(c); tex.colorSpace = T.SRGBColorSpace;
    const sp = new T.Sprite(new T.SpriteMaterial({{ map: tex, depthTest: false, transparent: true }}));
    const k = (size || 0.2) / (px + 24); sp.scale.set(w * k, (px + 24) * k, 1); sp.renderOrder = 10; return sp;
  }}
  relabel(sp, text, color, size) {{ const n = this.label(text, color, size); sp.material.map.dispose(); sp.material.dispose(); sp.material = n.material; sp.scale.copy(n.scale); }}
  arrow(color, len) {{ const T = window.THREE; return new T.ArrowHelper(new T.Vector3(1, 0, 0), new T.Vector3(), len || 1, new T.Color(color).getHex(), 0.2, 0.12); }}
  std(col, rough, metal, extra) {{ return new window.THREE.MeshStandardMaterial(Object.assign({{ color: col, roughness: rough == null ? 0.6 : rough, metalness: metal || 0 }}, extra || {{}})); }}
  cv2d(id) {{
    const el = document.getElementById(id); if (!el) return null; const r = window.devicePixelRatio || 1, W = el.clientWidth, H = el.clientHeight; if (!W || !H) return null;
    if (el.width !== Math.round(W * r) || el.height !== Math.round(H * r)) {{ el.width = Math.round(W * r); el.height = Math.round(H * r); }}
    const x = el.getContext('2d'); x.setTransform(r, 0, 0, r, 0, 0); x.clearRect(0, 0, W, H); return {{ x, W, H }};
  }}
  view(pos, tgt) {{ const G = this.G, T = window.THREE; if (!G) return; const to = [new T.Vector3(...pos), new T.Vector3(...tgt)]; if (this.reduce) {{ G.cam.position.copy(to[0]); G.ctl.target.copy(to[1]); return; }} G.tw = {{ from: [G.cam.position.clone(), G.ctl.target.clone()], to, t: 0 }}; }}

  build() {{
    const T = window.THREE, cv = document.getElementById('{P}-gl'); if (!T || !cv) return false;
    const G = this.G = {{ T }};
    const r = G.renderer = new T.WebGLRenderer({{ canvas: cv, antialias: true }}); r.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); r.setClearColor(new T.Color('{bg}'));
    G.scene = new T.Scene(); G.cam = new T.PerspectiveCamera(32, 16 / 9, 0.05, 200); G.cam.position.set({cam[0][0]}, {cam[0][1]}, {cam[0][2]});
    G.ctl = new T.OrbitControls(G.cam, cv); G.ctl.target.set({cam[1][0]}, {cam[1][1]}, {cam[1][2]}); G.ctl.enableDamping = true; G.ctl.enableZoom = false; G.ctl.enablePan = false; G.ctl.update();
    G.scene.add(new T.HemisphereLight(0xffffff, 0x9aa8bb, {'0.6' if dark else '2.0'})); const sun = new T.DirectionalLight(0xffffff, {'1.2' if dark else '2.0'}); sun.position.set(4, 8, 6); G.scene.add(sun); G.sun = sun;
    G.tmp = new T.Vector3(); G.tmp2 = new T.Vector3();
    this.setup(G, T);
    G.ro = new ResizeObserver(() => this.resize()); G.ro.observe(cv); this.resize();
    return true;
  }}
  resize() {{ const G = this.G, cv = document.getElementById('{P}-gl'); if (!G || !cv) return; const w = cv.clientWidth, h = cv.clientHeight; if (!w || !h) return; G.renderer.setSize(w, h, false); G.cam.aspect = w / h; G.cam.fov = w < 560 ? 46 : 32; G.cam.updateProjectionMatrix(); }}
  frame(dt) {{
    const G = this.G; if (!G) return;
    this.tick(dt, G, G.T);
    if (G.tw) {{ const w = G.tw; w.t = Math.min(1, w.t + dt / 0.7); const e = w.t < 0.5 ? 2 * w.t * w.t : 1 - Math.pow(-2 * w.t + 2, 2) / 2; G.cam.position.lerpVectors(w.from[0], w.to[0], e); G.ctl.target.lerpVectors(w.from[1], w.to[1], e); if (w.t >= 1) G.tw = null; }}
    if (!G.camLocked) G.ctl.update(); G.renderer.render(G.scene, G.cam);
    if (this.side) {{ const g = this.cv2d('{P}-side'); if (g) this.side(g.x, g.W, g.H); }}
    this.P.ui = (this.P.ui || 0) + dt; if (this.P.ui > 0.25) {{ this.P.ui = 0; if (this.live) this.setState({{ tick: this.state.tick + 1 }}); }}
  }}
  componentDidMount() {{
    this._last = Object.assign({{}}, this.state); this.P = {{}}; this._fails = 0;
    this.reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    let tries = 0, last = performance.now();
    const loop = () => {{
      const now = performance.now(), dt = Math.min(0.05, Math.max(0, (now - last) / 1000)); last = now;
      if (!this.G) {{ if (window.THREE && document.getElementById('{P}-gl')) {{ try {{ this.build(); }} catch (e) {{ this.G = null; if (++this._fails > 3) return; }} }} else if (++tries > 600) return; }}
      else {{ try {{ this.frame(dt); }} catch (e) {{}} }}
      this._raf = requestAnimationFrame(loop);
    }};
    this._raf = requestAnimationFrame(loop);
  }}
  componentDidUpdate() {{ try {{ const s = this.state, ps = this._last || s; this._last = Object.assign({{}}, s); if (this.G && this.changed) this.changed(ps, s, this.G, this.G.T); }} catch (e) {{}} }}
  componentWillUnmount() {{
    cancelAnimationFrame(this._raf); const G = this.G; if (!G) return;
    try {{ G.ro.disconnect(); G.ctl.dispose(); G.scene.traverse(o => {{ if (o.geometry) o.geometry.dispose(); if (o.material) {{ (Array.isArray(o.material) ? o.material : [o.material]).forEach(m => {{ if (m.map) m.map.dispose(); m.dispose(); }}); }} }}); G.renderer.dispose(); }} catch (e) {{}}
    this.G = null;
  }}
  renderVals() {{
    const s = this.state, v = this.vals(s);
    const btns = (v.play === false ? [] : [{{ label: s.run ? 'Pause' : 'Play', on: true, pick: () => this.setState({{ run: !s.run }}), solid: true }}]).concat(v.btns || []);
    const style = (b) => Object.assign({{}}, b, {{ style: this.pill(!!b.on, !!b.solid) }});
    const tgl = (v.toggles || []).map(t => ({{ label: t.label, on: !!s[t.k], pick: () => this.setState({{ [t.k]: !s[t.k] }}), style: this.pill(!!s[t.k], false) }}));
    return {{
      statHead: v.statHead || '', statLine: v.statLine || '', foot: v.foot || '',
      btns: btns.map(style), toggles: tgl, hasToggles: tgl.length > 0, btns2: (v.btns2 || []).map(style), hasBtns2: !!(v.btns2 && v.btns2.length), btns2Label: v.btns2Label || '',
      sliders: (v.sliders || []).map(sl => ({{ id: '{P}-' + sl.k, label: sl.label, min: sl.min, max: sl.max, step: sl.step, value: s[sl.k], show: sl.show, onChange: e => {{ const val = parseFloat(e.target.value); this.setState(Object.assign({{ [sl.k]: val }}, sl.also || {{}})); }} }})),
      readouts: (v.readouts || []).map(r => ({{ label: r.label, value: r.value, note: r.note || '', style: this.card(!!r.hl) }}))
    }};
  }}

  /* ---------- this lab ---------- */
{S.METHODS}
}}
</script>
</body>
</html>
'''
open(out, 'w').write(doc)
print('wrote', out, len(doc))

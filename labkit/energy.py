PREFIX = 'en3d'
TITLE = 'Energy on a track: KE and GPE'
ARIA = 'A ball rolls on a curved track; bars show its kinetic and gravitational potential energy, and thermal energy when friction is on'
CAM = ((0, 2.6, 8.2), (0, 1.2, 0))
SIDE = 'Energy stores'
SIDE_W = 300
SIDE_H = 220
STATE = "{ h0: 2.0, m: 0.5, fric: false, run: true }"
METHODS = r'''
  // 1 scene unit = 1 m. Track: a smooth valley y(x) = h0 shape, from x=-3 to x=3.
  ty(x) { return 0.28 * x * x; }
  setup(G, T) {
    const c = this.C(); this.live = true;
    const pts = []; for (let i = 0; i <= 120; i++) { const x = -3.2 + 6.4 * i / 120; pts.push(new T.Vector3(x, this.ty(x), 0)); }
    const curve = new T.CatmullRomCurve3(pts);
    const track = new T.Mesh(new T.TubeGeometry(curve, 240, 0.05, 10, false), this.std(c.dark, 0.5)); G.scene.add(track);
    const rail2 = track.clone(); rail2.position.z = -0.22; G.scene.add(rail2);
    for (let i = 0; i <= 16; i++) { const x = -3.2 + 6.4 * i / 16, y = this.ty(x); const post = new T.Mesh(new T.BoxGeometry(0.04, y + 0.3, 0.04), this.std('#C9D3E0', 0.9)); post.position.set(x, (y - 0.3) / 2, -0.11); G.scene.add(post); }
    const floor = new T.Mesh(new T.BoxGeometry(8, 0.04, 2), this.std('#E3E9F1', 0.95)); floor.position.y = -0.32; G.scene.add(floor);
    G.ball = new T.Mesh(new T.SphereGeometry(0.16, 32, 20), this.std('#D03231', 0.35)); G.scene.add(G.ball);
    G.ref = this.label('h = 0 (lowest point)', c.sub, 0.15); G.ref.position.set(2.6, -0.1, 0.3); G.scene.add(G.ref);
    G.hline = new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(-3.4, 0, 0.12), new T.Vector3(3.4, 0, 0.12)]), new T.LineDashedMaterial({ color: c.light, dashSize: 0.1, gapSize: 0.08 })); G.hline.computeLineDistances(); G.scene.add(G.hline);
    G.hl = this.label('', c.dark, 0.16); G.scene.add(G.hl);
    this.reset();
  }
  reset() { const G = this.G; if (!G) return; const h = this.state.h0; // find x on left where ty(x) = h
    let lo = -3.2, hi = 0; for (let i = 0; i < 40; i++) { const mid = (lo + hi) / 2; if (this.ty(mid) > h) lo = mid; else hi = mid; }
    G.x = (lo + hi) / 2; G.v = 0; G.Eth = 0; G.trail = []; }
  tick(dt, G, T) {
    const s = this.state, g = 9.8, mu = s.fric ? 0.05 : 0, n = 20, h = Math.min(dt, 0.05) / n;
    for (let k = 0; k < n && s.run; k++) {
      const d = 1e-4, sl = (this.ty(G.x + d) - this.ty(G.x - d)) / (2 * d), cs = 1 / Math.sqrt(1 + sl * sl), sn = sl * cs;
      // rolling ignored: treat as sliding bead; acceleration along track
      let a = -g * sn; if (mu && Math.abs(G.v) > 1e-4) a -= Math.sign(G.v) * mu * g * cs;
      const v0 = G.v; G.v += a * h; if (mu && v0 !== 0 && Math.sign(G.v) !== Math.sign(v0) && Math.abs(sl) < mu) G.v = 0;
      const ds = G.v * h; G.x += ds * cs; if (mu) G.Eth += s.m * mu * g * cs * Math.abs(ds);
    }
    const y = this.ty(G.x); G.y = y;
    const d = 1e-4, sl = (this.ty(G.x + d) - this.ty(G.x - d)) / (2 * d), nx = -sl / Math.sqrt(1 + sl * sl), ny = 1 / Math.sqrt(1 + sl * sl);
    G.ball.position.set(G.x + nx * 0.2, y + ny * 0.2, -0.11);
    G.hl.position.set(G.x + 0.55, y / 2 + 0.1, 0.2); const ht = y.toFixed(2);
    if (this.P.ht !== ht) { this.P.ht = ht; this.relabel(G.hl, 'h = ' + ht + ' m', this.C().dark, 0.16); }
    if (!G.vline) { G.vline = new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(0, 0, 0), new T.Vector3(0, 1, 0)]), new T.LineBasicMaterial({ color: this.C().dark })); G.scene.add(G.vline); }
    G.vline.position.set(G.x, 0, 0.12); G.vline.scale.y = Math.max(0.001, y);
  }
  changed(ps, s) { if (ps.h0 !== s.h0 || ps.m !== s.m || ps.fric !== s.fric) this.reset(); }
  energies() { const G = this.G, s = this.state, g = 9.8; if (!G || G.y == null) return { gpe: s.m * g * s.h0, ke: 0, th: 0, tot: s.m * g * s.h0 };
    const gpe = s.m * g * G.y, ke = 0.5 * s.m * G.v * G.v; return { gpe, ke, th: G.Eth, tot: s.m * g * s.h0 }; }
  side(x, W, H) { const c = this.C(), E = this.energies(), tot = E.tot || 1; x.clearRect(0, 0, W, H);
    const bars = [['GPE', E.gpe, '#34588B'], ['KE', E.ke, '#D03231'], ['Thermal', E.th, '#E0A100'], ['Total', E.gpe + E.ke + E.th, '#1C2A3E']];
    const gap = 14, x0 = 12, bw = (W - 2 * x0 - 3 * gap) / 4, base = H - 34, top = 26; x.font = '600 12px Montserrat, sans-serif'; x.textAlign = 'center';
    x.fillStyle = c.sub; x.fillText('values in J', W / 2, 15);
    x.strokeStyle = '#C9D3E0'; x.beginPath(); x.moveTo(10, base + 0.5); x.lineTo(W - 10, base + 0.5); x.stroke();
    bars.forEach((b, i) => { const bx = x0 + i * (bw + gap), bh = Math.max(0, b[1] / tot) * (base - top);
      x.fillStyle = b[2]; x.fillRect(bx, base - bh, bw, bh); x.fillStyle = c.ink; x.fillText(b[1].toFixed(2), bx + bw / 2, base - bh - 5); x.fillStyle = c.sub; x.fillText(b[0], bx + bw / 2, base + 16); }); }
  vals(s) { const E = this.energies(), G = this.G, v = G ? Math.abs(G.v) : 0, vmax = Math.sqrt(2 * 9.8 * s.h0);
    return {
      statHead: s.fric ? 'With friction, some energy goes to the thermal store' : 'No friction: GPE and KE swap, the total stays the same',
      statLine: s.fric ? 'Each pass the ball reaches a lower height, because work done against friction heats the track and ball. Total energy is still conserved.' : 'The ball rises back to the same height on the other side. At the bottom all the GPE has become KE: ½mv² = mgh, so v = √(2gh).',
      btns: [{ label: 'Release again', pick: () => { this.reset(); this.setState({ run: true }); } }],
      toggles: [{ label: 'Friction on', k: 'fric' }],
      sliders: [{ k: 'h0', label: 'Release height h', min: 0.5, max: 2.4, step: 0.1, show: s.h0.toFixed(1) + ' m' }, { k: 'm', label: 'Mass m', min: 0.1, max: 2, step: 0.1, show: s.m.toFixed(1) + ' kg' }],
      readouts: [
        { label: 'GPE = mgh', value: E.gpe.toFixed(2) + ' J', note: 'g = 9.8 N/kg' },
        { label: 'KE = ½mv²', value: E.ke.toFixed(2) + ' J', note: 'v = ' + v.toFixed(2) + ' m/s' },
        { label: 'Thermal (friction)', value: E.th.toFixed(2) + ' J', note: s.fric ? 'grows each pass' : 'none' },
        { label: 'Total', value: (E.gpe + E.ke + E.th).toFixed(2) + ' J', note: 'starts at mgh₀ = ' + E.tot.toFixed(2) + ' J', hl: true },
        { label: 'Speed at bottom', value: (s.fric ? '< ' : '') + vmax.toFixed(2) + ' m/s', note: 'v = √(2gh), mass cancels' }
      ],
      foot: 'The ball is treated as sliding without rolling, so all its kinetic energy is in its forward motion. Change the mass: every energy value scales with m, but the speed at the bottom does not change.'
    };
  }
'''

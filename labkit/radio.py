PREFIX = 'ra3d'
TITLE = 'Alpha, beta and gamma: penetration and deflection'
ARIA = 'A radioactive source fires alpha, beta and gamma radiation towards sheets of paper, aluminium and lead; a magnetic field can bend the paths'
CAM = ((0.6, 5.6, 8.2), (0.6, -0.2, 0))
DARK = True
STATE = "{ a: true, b: true, g: true, paper: true, al: false, pb: false, field: false, run: true }"
METHODS = r'''
  // 1 scene unit = 2 cm. Source at x = -3. Paper at x = -0.6, aluminium (5 mm) at x = 1.0, lead (2 cm) at x = 2.6.
  setup(G, T) {
    const c = this.C(); this.live = true; G.ps = []; G.acc = 0; G.t = 0; G.count = { a: 0, b: 0, g: 0 };
    const bench = new T.Mesh(new T.BoxGeometry(9, 0.05, 3), this.std('#1A2433', 0.95)); bench.position.set(0.6, -0.5, 0); G.scene.add(bench);
    const src = new T.Mesh(new T.CylinderGeometry(0.22, 0.22, 0.5, 24), this.std('#8A96A8', 0.4, 0.6)); src.rotation.z = Math.PI / 2; src.position.set(-3.2, 0, 0); G.scene.add(src);
    const sl = this.label('source', '#C9D3E0', 0.16); sl.position.set(-3.2, 0.5, 0); G.scene.add(sl);
    const sheet = (x, w, col, name, op) => { const m = new T.Mesh(new T.BoxGeometry(w, 1.6, 1.8), new T.MeshStandardMaterial({ color: col, roughness: 0.6, metalness: name === 'paper' ? 0 : 0.5, transparent: true, opacity: op })); m.position.set(x, 0.3, 0); G.scene.add(m); const l = this.label(name, '#C9D3E0', 0.16); l.position.set(x, 1.35, 0); G.scene.add(l); return [m, l]; };
    G.sh = { paper: sheet(-0.6, 0.03, '#F4F1EA', 'paper', 0.85), al: sheet(1.0, 0.25, '#B9C2CC', 'aluminium 5 mm', 0.9), pb: sheet(2.6, 1.0, '#59616E', 'lead 2 cm', 0.95) };
    G.field = new T.Group(); for (let i = 0; i < 5; i++) for (let j = 0; j < 3; j++) { const d = new T.Mesh(new T.RingGeometry(0.05, 0.08, 16), new T.MeshBasicMaterial({ color: '#7FA8D8', side: 2 })); d.rotation.x = -Math.PI / 2; d.position.set(-2.4 + i * 0.4, -0.45, -0.6 + j * 0.6); G.field.add(d); }
    const fl = this.label('magnetic field (downwards)', '#7FA8D8', 0.15); fl.position.set(-1.6, -0.25, 1.1); G.field.add(fl); G.scene.add(G.field);
    G.det = new T.Mesh(new T.CylinderGeometry(0.18, 0.18, 0.6, 20), this.std('#D9DEE6', 0.5)); G.det.rotation.z = Math.PI / 2; G.det.position.set(4.6, 0, 0); G.scene.add(G.det);
    const dl = this.label('detector', '#C9D3E0', 0.16); dl.position.set(4.6, 0.5, 0); G.scene.add(dl);
    G.geo = { a: new T.SphereGeometry(0.07, 12, 8), b: new T.SphereGeometry(0.035, 8, 6), g: new T.BoxGeometry(0.16, 0.015, 0.015) };
    G.mat = { a: new T.MeshBasicMaterial({ color: '#FF6B5B' }), b: new T.MeshBasicMaterial({ color: '#5BC0FF' }), g: new T.MeshBasicMaterial({ color: '#F5D36B' }) };
    G.hits = []; G.rate = { a: 0, b: 0, g: 0 };
  }
  stopX(kind) { const s = this.state; // where this particle is absorbed (x), or Infinity
    if (kind === 'a') return s.paper ? -0.6 : -0.5; // alpha: about 5 cm of air, or one sheet of paper
    if (kind === 'b') return s.al ? 0.88 : (s.pb ? 2.1 : Infinity);
    return null; }
  spawn(kind) { const G = this.G, T = window.THREE; const m = new T.Mesh(G.geo[kind], G.mat[kind]); const sp = kind === 'a' ? 3 : (kind === 'b' ? 6 : 9);
    m.position.set(-2.95, (Math.random() - 0.5) * 0.12, (Math.random() - 0.5) * 0.12); G.scene.add(m);
    const p = { m, kind, vx: sp, vz: 0, stop: this.stopX(kind) };
    if (kind === 'g' && this.state.pb && Math.random() < 0.85) p.stop = 2.1 + Math.random(); // lead stops most gamma; some gets through
    G.ps.push(p); }
  tick(dt, G, T) {
    const s = this.state; if (!s.run) return; const h = Math.min(dt, 0.05) * 0.45;
    G.acc += h; while (G.acc > 0.06) { G.acc -= 0.06; ['a', 'b', 'g'].forEach(k => { if (s[k]) this.spawn(k); }); }
    const keep = [];
    for (const p of G.ps) { const x = p.m.position.x;
      if (s.field && x > -2.6 && x < -0.8) { // force F = qv × B; alpha bends a little, beta a lot the other way, gamma not at all
        const k = p.kind === 'a' ? -0.06 : (p.kind === 'b' ? 0.35 : 0); p.vz += k * p.vx * h * 3.2; }
      p.m.position.x += p.vx * h; p.m.position.z += p.vz * h; if (p.kind === 'g') p.m.rotation.y = Math.atan2(-p.vz, p.vx);
      const nx = p.m.position.x, gone = (p.stop != null && nx >= p.stop) || Math.abs(p.m.position.z) > 2.2 || nx > 4.4;
      if (nx > 4.3 && Math.abs(p.m.position.z) < 0.3) G.hits.push({ k: p.kind, t: G.t });
      if (gone) { G.scene.remove(p.m); } else keep.push(p); }
    G.ps = keep; G.t += h; G.hits = G.hits.filter(e => G.t - e.t < 2);
    ['paper', 'al', 'pb'].forEach(k => { G.sh[k][0].visible = G.sh[k][1].visible = s[k]; }); G.field.visible = s.field;
  }
  changed(ps, s) { if (this.G && ['paper', 'al', 'pb', 'field'].some(k => ps[k] !== s[k])) { const G = this.G; G.ps.forEach(p => G.scene.remove(p.m)); G.ps = []; G.hits = []; } }
  vals(s) { const G = this.G, hits = { a: 0, b: 0, g: 0 }; if (G) G.hits.forEach(e => hits[e.k]++);
    const reach = k => s[k] ? (hits[k] > 0 ? 'reaching the detector' : 'stopped') : 'off';
    return {
      statHead: s.field ? 'In a magnetic field alpha and beta bend opposite ways; gamma goes straight' : 'Each kind of radiation is stopped by a different material',
      statLine: s.field ? 'Alpha (+2 charge, heavy) bends only a little; beta (−1 charge, very light) bends a lot the other way. Gamma is an electromagnetic wave with no charge.' : 'Alpha: stopped by paper or a few cm of air. Beta: stopped by a few mm of aluminium. Gamma: only reduced by thick lead or concrete.',
      btns: [],
      toggles: [{ label: 'Alpha α', k: 'a' }, { label: 'Beta β', k: 'b' }, { label: 'Gamma γ', k: 'g' }, { label: 'Paper', k: 'paper' }, { label: 'Aluminium', k: 'al' }, { label: 'Lead', k: 'pb' }, { label: 'Magnetic field', k: 'field' }],
      sliders: [],
      readouts: [
        { label: 'Alpha α (helium nucleus)', value: reach('a'), note: 'most ionising, range ~5 cm in air' },
        { label: 'Beta β (fast electron)', value: reach('b'), note: 'moderately ionising' },
        { label: 'Gamma γ (EM wave)', value: reach('g'), note: 'least ionising, most penetrating', hl: true }
      ],
      foot: 'Distances are shrunk to fit: the gap from source to detector stands for about 15 cm. Particles are shown much slower than real. The field is drawn pointing down through the bench; flipping it would swap the directions alpha and beta bend.'
    };
  }
'''

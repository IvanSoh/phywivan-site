PREFIX = 'cd3d'
TITLE = 'Which rod conducts best?'
ARIA = 'Four rods of copper, aluminium, iron and glass are heated at one end; pins stuck on with wax drop off as the heat travels along'
CAM = ((0.6, 4.0, 7.2), (0.2, 0.75, 0.1))
STATE = "{ run: true, temps: true }"
METHODS = r'''
  // 20 cm rods (1 unit = 4 cm), hot end 300 °C, wax melts at 55 °C. 1-D heat equation with side losses, 30 x real time.
  rods() { return [['Copper', 1.11e-4, 1.9e-3, '#C77B4A', 'k = 400'], ['Aluminium', 9.7e-5, 2.7e-3, '#C3CBD5', 'k = 240'], ['Iron', 2.3e-5, 1.9e-3, '#7E8894', 'k = 80'], ['Glass', 3.4e-7, 3.2e-3, '#BFE0E6', 'k = 1']]; }
  setup(G, T) { const c = this.C(); this.live = true; G.N = 40; G.pinAt = [4, 8, 12, 16, 20]; G.R = [];
    const bench = new T.Mesh(new T.BoxGeometry(7.6, 0.08, 4), this.std('#DCE4EE', 0.9)); bench.position.set(0.3, -0.04, 0); G.scene.add(bench);
    const st = new T.Mesh(new T.BoxGeometry(0.12, 1.2, 3.4), this.std('#7E8A99', 0.5, 0.3)); st.position.set(1.6, 0.55, 0); G.scene.add(st);
    G.fl = []; this.rods().forEach((r, i) => { const z = -1.2 + i * 0.8, o = { T: new Float64Array(G.N).fill(20), seg: [], pins: [], col: new T.Color(r[3]) };
      for (let k = 0; k < G.N; k++) { const m = new T.Mesh(new T.CylinderGeometry(0.09, 0.09, 5 / G.N, 14), this.std(r[3], 0.45)); m.rotation.z = Math.PI / 2; m.position.set(-2.5 + 5 * (k + 0.5) / G.N, 1.25, z); G.scene.add(m); o.seg.push(m); }
      G.pinAt.forEach(cm => { const p = new T.Group(); const b = new T.Mesh(new T.CylinderGeometry(0.02, 0.012, 0.42, 8), this.std('#5A6A82', 0.3, 0.6)); b.position.y = -0.26; p.add(b); const w = new T.Mesh(new T.SphereGeometry(0.06, 12, 8), this.std('#F1E3B5', 0.9)); w.position.y = -0.08; p.add(w); p.position.set(-2.5 + cm / 4 - (cm === 20 ? 0.08 : 0), 1.2, z); G.scene.add(p); o.pins.push({ g: p, cm, down: false, v: 0 }); });
      const f = new T.Mesh(new T.ConeGeometry(0.17, 0.6, 20), new T.MeshBasicMaterial({ color: '#F5A623', transparent: true, opacity: 0.85 })); f.position.set(-2.6, 0.85, z); G.scene.add(f); G.fl.push(f); const bu = new T.Mesh(new T.CylinderGeometry(0.12, 0.16, 0.55, 20), this.std('#34588B', 0.6)); bu.position.set(-2.6, 0.28, z); G.scene.add(bu);
      const l = this.label(r[0], c.dark, 0.2); l.position.set(3.1, 1.3, z); G.scene.add(l); G.R.push(o); }); this.reset(); }
  reset() { const G = this.G; if (!G) return; G.t = 0; G.R.forEach(o => { o.T.fill(20); o.pins.forEach(p => { p.down = false; p.v = 0; p.at = null; p.g.position.y = 1.2; p.g.rotation.z = 0; }); }); }
  tick(dt, G, T) { const s = this.state, R = this.rods(), dx = 0.2 / G.N, h = 0.1; if (s.run && G.t < 1800) { G.acc = (G.acc || 0) + dt * 30; let n = 0; while (G.acc >= h && n < 20) { G.acc -= h; n++; G.t += h; G.R.forEach((o, i) => { const t = o.T, a = R[i][1] * h / (dx * dx), b = R[i][2] * h; let prev = 300; for (let k = 0; k < G.N; k++) { const cur = t[k], nx = k < G.N - 1 ? t[k + 1] : cur; t[k] = cur + a * (prev - 2 * cur + nx) - b * (cur - 20); prev = cur; } }); } if (n >= 20) G.acc = 0; }
    const hot = this._h || (this._h = new T.Color('#E8391D')); G.R.forEach((o, i) => { o.seg.forEach((m, k) => { const f = s.temps ? Math.min(1, Math.max(0, (o.T[k] - 20) / 240)) : 0; m.material.color.copy(o.col).lerp(hot, f); });
      o.pins.forEach(p => { const k = Math.min(G.N - 1, Math.round(p.cm / 20 * G.N) - 1); if (!p.down && o.T[k] > 55) { p.down = true; p.at = G.t; } if (p.down && p.g.position.y > 0.05) { p.v += 9.8 * dt; p.g.position.y = Math.max(0.05, p.g.position.y - p.v * dt); p.g.rotation.z = Math.min(1.5, p.g.rotation.z + dt * 4); } }); }); G.fl.forEach((f, i) => { f.visible = s.run || true; f.scale.y = 0.9 + 0.12 * Math.sin(performance.now() / 70 + i); }); }
  vals(s) { const G = this.G, R = this.rods(), t = G ? G.t : 0, dn = i => G ? G.R[i].pins.filter(p => p.down).length : 0, first = i => { const p = G && G.R[i].pins[0]; const q = G && G.R[i].pins[4]; return q && q.at ? 'all down after ' + q.at.toFixed(0) + ' s' : p && p.at ? 'first pin fell at ' + p.at.toFixed(0) + ' s' : 'no pins yet'; }; return {
      statHead: t < 20 ? 'Which pins will fall first?' : dn(2) >= 5 ? 'Every metal rod has lost its pins. Glass has lost ' + (dn(3) || 'none') : 'Copper wins: it is the best conductor here', statLine: 'In a metal, free electrons carry energy quickly from the hot end to the cold end. Glass has no free electrons, so it only passes energy on slowly by particle vibrations.',
      btns: [{ label: 'Start again', pick: () => { this.reset(); this.setState({ run: true }); } }], toggles: [{ label: 'Show hot parts in red', k: 'temps' }], sliders: [],
      readouts: R.map((r, i) => ({ label: r[0], value: dn(i) + ' of 5 pins down', note: first(i), hl: i === 0 })).concat([{ label: 'Time', value: Math.floor(t / 60) + ' min ' + Math.floor(t % 60) + ' s', note: 'shown 30 × faster' }]),
      foot: 'Fair test: the rods have the same length and thickness, the same heating, and pins at 4, 8, 12, 16 and 20 cm. The wax melts at 55 °C. Rods also lose energy to the air along their length.' }; }
'''

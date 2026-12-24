PREFIX = 'mt3d'
TITLE = 'A car journey and its speed–time graph'
ARIA = 'A car speeds up, travels at steady speed and brakes to a stop, leaving a marker on the road every second'
CAM = ((0, 4.6, 10.2), (0, 0.25, 0))
SIDE = 'Speed–time graph'
SIDE_W, SIDE_H = 300, 170
STATE = "{ a: 3, ts: 5, d: 5, run: true }"
METHODS = r'''
  // Stage 1: accelerate at a for 5 s. Stage 2: steady for ts. Stage 3: brake at d to rest.
  J() { const s = this.state, t1 = 5, v = s.a * t1, t2 = s.ts, t3 = v / s.d; return { v, t1, t2, t3, tot: t1 + t2 + t3, s1: v * t1 / 2, s2: v * t2, s3: v * t3 / 2, S: v * t1 / 2 + v * t2 + v * t3 / 2 }; }
  at(t) { const s = this.state, j = this.J(); if (t <= j.t1) return { v: s.a * t, x: s.a * t * t / 2, st: 0 }; if (t <= j.t1 + j.t2) return { v: j.v, x: j.s1 + j.v * (t - j.t1), st: 1 }; const u = Math.min(t, j.tot) - j.t1 - j.t2; return { v: Math.max(0, j.v - s.d * u), x: j.s1 + j.s2 + j.v * u - s.d * u * u / 2, st: 2 }; }
  setup(G, T) {
    const c = this.C(); this.live = true; G.t = 0; G.X0 = -5; G.XL = 10;
    const road = new T.Mesh(new T.BoxGeometry(12, 0.06, 1.7), this.std('#4A5568', 0.95)); road.position.y = -0.03; G.scene.add(road);
    const grass = new T.Mesh(new T.BoxGeometry(12, 0.04, 5), this.std('#DDE8D9', 0.95)); grass.position.y = -0.06; G.scene.add(grass);
    for (let i = 0; i < 12; i++) { const d = new T.Mesh(new T.BoxGeometry(0.5, 0.01, 0.05), new T.MeshBasicMaterial({ color: '#FFFFFF' })); d.position.set(-5.5 + i, 0.006, -0.55); G.scene.add(d); }
    G.car = new T.Group(); const body = new T.Mesh(new T.BoxGeometry(0.95, 0.24, 0.44), this.std('#D03231', 0.35)); body.position.y = 0.24; G.car.add(body);
    const cab = new T.Mesh(new T.BoxGeometry(0.5, 0.2, 0.38), this.std('#1C2A3E', 0.25)); cab.position.set(-0.05, 0.45, 0); G.car.add(cab);
    G.wh = []; [[-0.3, 0.2], [0.3, 0.2], [-0.3, -0.2], [0.3, -0.2]].forEach(p => { const w = new T.Mesh(new T.CylinderGeometry(0.11, 0.11, 0.08, 20), this.std('#16213A', 0.7)); w.rotation.x = Math.PI / 2; w.position.set(p[0], 0.11, p[1]); G.car.add(w); });
    G.scene.add(G.car); G.dots = []; for (let i = 0; i < 40; i++) { const m = new T.Mesh(new T.CylinderGeometry(0.07, 0.07, 0.03, 18), new T.MeshBasicMaterial({ color: '#F5B70A' })); m.visible = false; G.scene.add(m); G.dots.push(m); }
    G.va = this.arrow('#34588B'); G.scene.add(G.va); G.l0 = this.label('0 m', c.dark, 0.2); G.l0.position.set(-5, 0.2, 1.25); G.scene.add(G.l0); G.l1 = this.label('', c.dark, 0.2); G.scene.add(G.l1); this.scale();
  }
  scale() { const G = this.G; if (!G) return; const j = this.J(); this.relabel(G.l1, j.S.toFixed(0) + ' m', this.C().dark, 0.2); G.l1.position.set(5, 0.2, 1.25); G.dots.forEach((m, i) => { m.userData.t = i; m.visible = false; m.position.set(G.X0 + G.XL * this.at(i).x / j.S, 0.02, 0.62); }); G.t = 0; G.hold = 0; }
  tick(dt, G, T) { const s = this.state, j = this.J(); if (s.run) { if (G.t < j.tot) G.t = Math.min(j.tot, G.t + dt * 1.5); else { G.hold = (G.hold || 0) + dt; if (G.hold > 3) { G.t = 0; G.hold = 0; } } }
    const p = this.at(G.t), x = G.X0 + G.XL * p.x / j.S; G.car.position.set(x, 0, 0); G.dots.forEach(m => { m.visible = m.userData.t <= G.t && m.userData.t <= j.tot; });
    const L = 0.02 + p.v * 0.045; G.va.visible = p.v > 0.3; G.va.position.set(x + 0.55, 0.3, 0); G.va.setLength(L + 0.15, 0.14, 0.1); }
  changed(ps, s) { if (['a', 'ts', 'd'].some(k => ps[k] !== s[k])) this.scale(); }
  side(x, W, H) { const c = this.C(), j = this.J(), G = this.G, l = 34, r = W - 10, top = 18, bot = H - 24, vm = 27, tm = Math.max(12, j.tot), X = t => l + (r - l) * t / tm, Y = v => bot - (bot - top) * v / vm;
    x.font = '600 11px sans-serif'; x.fillStyle = c.sub; x.textAlign = 'left'; x.fillText('speed / m/s', 2, 11); x.textAlign = 'right'; x.fillText('time / s', r, H - 4);
    const cols = ['rgba(52,88,139,.28)', 'rgba(224,161,0,.30)', 'rgba(208,50,49,.25)'], n = 120; for (let i = 0; i < n; i++) { const a = G.t * i / n, b = G.t * (i + 1) / n, p = this.at((a + b) / 2); x.fillStyle = cols[p.st]; x.fillRect(X(a), Y(p.v), X(b) - X(a) + 0.4, bot - Y(p.v)); }
    x.strokeStyle = '#C9D3E0'; x.beginPath(); x.moveTo(l, top); x.lineTo(l, bot); x.lineTo(r, bot); x.stroke(); x.fillStyle = c.sub; x.textAlign = 'right'; [10, 20].forEach(v => x.fillText(v, l - 5, Y(v) + 4)); x.textAlign = 'center'; [5, 10, 15, 20].forEach(t => { if (t < tm) x.fillText(t, X(t), bot + 13); });
    x.strokeStyle = c.dark; x.lineWidth = 2; x.beginPath(); x.moveTo(X(0), Y(0)); x.lineTo(X(j.t1), Y(j.v)); x.lineTo(X(j.t1 + j.t2), Y(j.v)); x.lineTo(X(j.tot), Y(0)); x.stroke(); x.lineWidth = 1;
    const p = this.at(G.t); x.fillStyle = c.red; x.beginPath(); x.arc(X(G.t), Y(p.v), 4.5, 0, 7); x.fill(); }
  vals(s) { const j = this.J(), G = this.G, t = G ? G.t : 0, p = this.at(t);
    return { statHead: t >= j.tot ? 'Stopped: the whole area is the total distance' : ['Speeding up: the graph slopes up', 'Steady speed: the graph is flat', 'Slowing down: the graph slopes down'][p.st],
      statLine: ['The yellow markers are dropped every second. They get further apart as the car speeds up.', 'The markers are evenly spaced: the same distance every second. Acceleration is zero.', 'The markers get closer together. The gradient is negative: a deceleration.'][p.st],
      btns: [{ label: 'Start again', pick: () => { if (this.G) { this.G.t = 0; this.G.hold = 0; } this.setState({ run: true }); } }],
      sliders: [{ k: 'a', label: 'Acceleration (first 5 s)', min: 1, max: 5, step: 0.5, show: s.a.toFixed(1) + ' m/s²' }, { k: 'ts', label: 'Time at steady speed', min: 0, max: 10, step: 1, show: s.ts + ' s' }, { k: 'd', label: 'Deceleration when braking', min: 2, max: 8, step: 0.5, show: s.d.toFixed(1) + ' m/s²' }],
      readouts: [{ label: 'Time', value: t.toFixed(1) + ' s', note: 'of ' + j.tot.toFixed(1) + ' s' }, { label: 'Speed', value: p.v.toFixed(1) + ' m/s', note: 'top speed ' + j.v.toFixed(1) + ' m/s' }, { label: 'Distance = area', value: p.x.toFixed(0) + ' m', note: 'total ' + j.S.toFixed(0) + ' m', hl: true }, { label: 'Acceleration = gradient', value: (t >= j.tot ? 0 : [s.a, 0, -s.d][p.st]).toFixed(1).replace('-', '−') + ' m/s²', note: 'change in speed ÷ time' }],
      foot: 'The road is rescaled so every journey fits on the screen, so read the distance from the label at the end. The clock runs 1.5 times faster than real time.' }; }
'''

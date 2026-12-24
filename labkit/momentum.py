PREFIX = 'mo3d'
TITLE = 'Air track: collisions and explosions'
ARIA = 'Two gliders on an air track collide or push apart; bars show each glider\'s momentum and the total'
CAM = ((0, 2.2, 8.2), (0, 0.1, 0))
SIDE = 'Momentum (kg m/s)'
SIDE_W, SIDE_H = 300, 170
STATE = "{ mode: 'elastic', m1: 1.0, m2: 1.0, u1: 2.0, u2: 0.0, run: true }"
METHODS = r'''
  // 1 scene unit = 1 m. Track from -3 to 3 m. Speeds shown at half real time.
  setup(G, T) {
    const c = this.C(); this.live = true;
    const rail = new T.Mesh(new T.BoxGeometry(6.6, 0.12, 0.3), this.std('#B9C2CC', 0.4)); rail.position.y = -0.06; G.scene.add(rail);
    for (let i = -3; i <= 3; i += 0.25) { const h = new T.Mesh(new T.CylinderGeometry(0.012, 0.012, 0.01, 8), this.std(c.dark, 0.8)); h.position.set(i, 0.005, 0.08); G.scene.add(h); }
    [-3.35, 3.35].forEach(x => { const s = new T.Mesh(new T.BoxGeometry(0.1, 0.4, 0.4), this.std(c.dark, 0.7)); s.position.set(x, 0.12, 0); G.scene.add(s); });
    const base = new T.Mesh(new T.BoxGeometry(7.4, 0.05, 1.4), this.std('#E3E9F1', 0.95)); base.position.y = -0.4; G.scene.add(base);
    const mk = col => { const g = new T.Group(); const b = new T.Mesh(new T.BoxGeometry(1, 0.22, 0.42), this.std(col, 0.45)); b.position.y = 0.13; g.add(b); const top = new T.Mesh(new T.BoxGeometry(1, 0.04, 0.2), this.std('#ffffff', 0.6)); top.position.y = 0.26; g.add(top); G.scene.add(g); g.userData.body = b; return g; };
    G.g1 = mk('#34588B'); G.g2 = mk('#D03231');
    G.spring = new T.Mesh(new T.CylinderGeometry(0.05, 0.05, 1, 10), this.std('#E0A100', 0.4)); G.spring.rotation.z = Math.PI / 2; G.spring.position.y = 0.13; G.scene.add(G.spring);
    G.vel1 = this.arrow('#34588B'); G.vel2 = this.arrow('#D03231'); G.scene.add(G.vel1); G.scene.add(G.vel2);
    G.l1 = this.label('', '#34588B', 0.15); G.l2 = this.label('', '#D03231', 0.15); G.scene.add(G.l1); G.scene.add(G.l2);
    this.reset();
  }
  w(m) { return 0.45 + 0.25 * m; }
  reset() { const G = this.G; if (!G) return; const s = this.state;
    G.done = false; G.t = 0;
    if (s.mode === 'explode') { G.x1 = -this.w(s.m1) / 2 - 0.06; G.x2 = this.w(s.m2) / 2 + 0.06; G.v1 = 0; G.v2 = 0; G.fired = false; }
    else { G.x1 = -2.2; G.x2 = 0.8; G.v1 = s.u1; G.v2 = s.u2; }
    G.p0 = s.m1 * G.v1 + s.m2 * G.v2; G.ke0 = 0.5 * s.m1 * G.v1 * G.v1 + 0.5 * s.m2 * G.v2 * G.v2;
    G.g1.scale.x = this.w(s.m1); G.g2.scale.x = this.w(s.m2); this.P.lab = ''; }
  tick(dt, G, T) {
    const s = this.state, h = Math.min(dt, 0.05) * 0.5, w1 = this.w(s.m1), w2 = this.w(s.m2);
    if (s.run) {
      G.t += h;
      if (s.mode === 'explode' && !G.fired && G.t > 0.8) { // spring releases: total momentum stays zero
        G.fired = true; const J = 1.5; G.v1 = -J / s.m1; G.v2 = J / s.m2; }
      G.x1 += G.v1 * h; G.x2 += G.v2 * h;
      if (s.mode !== 'explode' && !G.done && G.x2 - G.x1 <= (w1 + w2) / 2) {
        const m1 = s.m1, m2 = s.m2, u1 = G.v1, u2 = G.v2;
        if (s.mode === 'elastic') { G.v1 = ((m1 - m2) * u1 + 2 * m2 * u2) / (m1 + m2); G.v2 = ((m2 - m1) * u2 + 2 * m1 * u1) / (m1 + m2); }
        else { const v = (m1 * u1 + m2 * u2) / (m1 + m2); G.v1 = v; G.v2 = v; G.stuck = true; }
        G.done = true; G.x1 = G.x2 - (w1 + w2) / 2;
      }
      if (s.mode === 'sticky' && G.done) { G.v1 = G.v2; G.x1 = G.x2 - (w1 + w2) / 2; }
      // stop at the end stops
      if (G.x1 - w1 / 2 < -3.3) { G.x1 = -3.3 + w1 / 2; G.v1 = 0; if (s.mode === 'sticky' && G.done) G.v2 = 0; }
      if (G.x2 + w2 / 2 > 3.3) { G.x2 = 3.3 - w2 / 2; G.v2 = 0; if (s.mode === 'sticky' && G.done) G.v1 = 0; }
      if (G.x1 + w1 / 2 > G.x2 - w2 / 2 + 1e-6 && G.done && s.mode === 'elastic') { G.x1 = G.x2 - (w1 + w2) / 2; if (G.v1 > G.v2) G.v1 = G.v2; }
    }
    G.g1.position.x = G.x1; G.g2.position.x = G.x2;
    G.spring.visible = s.mode === 'explode' && !G.fired; G.spring.scale.y = 0.14; G.spring.position.x = (G.x1 + G.x2) / 2;
    const setA = (a, x, v, y) => { a.visible = Math.abs(v) > 0.02; if (a.visible) { const L = Math.min(1.6, 0.3 + Math.abs(v) * 0.4); a.position.set(x - Math.sign(v) * L / 2, y, 0); a.setDirection(new T.Vector3(Math.sign(v), 0, 0)); a.setLength(L, 0.2, 0.12); } };
    setA(G.vel1, G.x1, G.v1, 0.6); setA(G.vel2, G.x2, G.v2, 0.6);
    G.l1.position.set(G.x1, 0.5, 0.35); G.l2.position.set(G.x2, 0.5, 0.35);
    const key = G.v1.toFixed(2) + '|' + G.v2.toFixed(2);
    if (this.P.lab !== key) { this.P.lab = key; this.relabel(G.l1, G.v1.toFixed(2) + ' m/s', '#34588B', 0.15); this.relabel(G.l2, G.v2.toFixed(2) + ' m/s', '#D03231', 0.15); }
  }
  changed(ps, s) { if (['mode', 'm1', 'm2', 'u1', 'u2'].some(k => ps[k] !== s[k])) { this.reset(); if (!s.run) this.setState({ run: true }); } }
  side(x, W, H) { const G = this.G, s = this.state; x.clearRect(0, 0, W, H); if (!G) return;
    const p1 = s.m1 * G.v1, p2 = s.m2 * G.v2, rows = [['A', p1, '#34588B'], ['B', p2, '#D03231'], ['Total', p1 + p2, '#1C2A3E']];
    const mid = W / 2 + 10, sc = (W / 2 - 30) / 4; x.font = '600 12px Montserrat, sans-serif';
    x.strokeStyle = '#9AA8BC'; x.beginPath(); x.moveTo(mid + 0.5, 6); x.lineTo(mid + 0.5, H - 8); x.stroke();
    rows.forEach((r, i) => { const y = 18 + i * 48, len = Math.max(-4, Math.min(4, r[1])) * sc; x.fillStyle = r[2]; x.fillRect(Math.min(mid, mid + len), y, Math.abs(len), 22);
      x.fillStyle = '#5A6A82'; x.textAlign = 'left'; x.fillText(r[0], 6, y + 15); x.fillStyle = '#1C2A3E'; x.textAlign = len >= 0 ? 'left' : 'right'; x.fillText(r[1].toFixed(2), mid + len + (len >= 0 ? 6 : -6), y + 15); });
    x.fillStyle = '#5A6A82'; x.textAlign = 'center'; x.fillText('← left   0   right →', mid, H - 2); }
  vals(s) { const G = this.G; const v1 = G ? G.v1 : 0, v2 = G ? G.v2 : 0, p = s.m1 * v1 + s.m2 * v2, ke = 0.5 * s.m1 * v1 * v1 + 0.5 * s.m2 * v2 * v2, p0 = G ? G.p0 : 0, ke0 = G ? G.ke0 : 0, ex = s.mode === 'explode';
    const heads = { elastic: 'Elastic collision: momentum and kinetic energy both conserved', sticky: 'The gliders stick together: momentum conserved, kinetic energy lost', explode: 'Explosion: the gliders start at rest, so total momentum stays zero' };
    const lines = { elastic: 'Equal masses swap velocities. Try a heavy glider hitting a light one, then the other way round.', sticky: 'Velcro pads join the gliders. Their common velocity is v = (m₁u₁ + m₂u₂) ÷ (m₁ + m₂). Kinetic energy goes to heat and sound.', explode: 'A compressed spring pushes them apart. The lighter glider moves faster: m₁v₁ = −m₂v₂.' };
    const sl = [{ k: 'm1', label: 'Mass of A (blue)', min: 0.5, max: 3, step: 0.5, show: s.m1.toFixed(1) + ' kg' }, { k: 'm2', label: 'Mass of B (red)', min: 0.5, max: 3, step: 0.5, show: s.m2.toFixed(1) + ' kg' }];
    if (!ex) sl.push({ k: 'u1', label: 'Starting velocity of A', min: 0, max: 3, step: 0.5, show: s.u1.toFixed(1) + ' m/s' }, { k: 'u2', label: 'Starting velocity of B', min: -2, max: 2, step: 0.5, show: s.u2.toFixed(1) + ' m/s' });
    return {
      statHead: heads[s.mode], statLine: lines[s.mode],
      btns: [{ label: 'Run again', pick: () => { this.reset(); this.setState({ run: true }); }, solid: true }, { label: 'Elastic', on: s.mode === 'elastic', pick: () => this.setState({ mode: 'elastic' }) }, { label: 'Stick together', on: s.mode === 'sticky', pick: () => this.setState({ mode: 'sticky' }) }, { label: 'Explosion', on: ex, pick: () => this.setState({ mode: 'explode' }) }],
      toggles: [], sliders: sl,
      readouts: [
        { label: 'p of A = m₁v₁', value: (s.m1 * v1).toFixed(2) + ' kg m/s', note: 'v₁ = ' + v1.toFixed(2) + ' m/s' },
        { label: 'p of B = m₂v₂', value: (s.m2 * v2).toFixed(2) + ' kg m/s', note: 'v₂ = ' + v2.toFixed(2) + ' m/s' },
        { label: 'Total momentum', value: p.toFixed(2) + ' kg m/s', note: 'before: ' + p0.toFixed(2), hl: true },
        { label: 'Total kinetic energy', value: ke.toFixed(2) + ' J', note: ex ? 'from the spring\'s elastic store' : 'before: ' + ke0.toFixed(2) + ' J' }
      ],
      foot: 'A glider stops when it reaches the buffer at the end of the track; the buffer is an outside force, so read the momentum just after the collision. Velocity to the right is positive, to the left negative. The air track removes friction, so no outside force acts along the track and total momentum is conserved. Motion is shown at half speed.'
    };
  }
'''

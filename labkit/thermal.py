PREFIX = 'th3d'
TITLE = 'Particles as a substance is heated'
ARIA = 'Particles of water in a box: vibrating in a solid lattice, sliding past each other as a liquid, moving fast and far apart as a gas'
SIDE = 'Heating curve: temperature against energy supplied'
SIDE_W, SIDE_H = 240, 130
CAM = ((4.2, 3.4, 6.4), (0, 1.0, 0))
STATE = "{ E: 5, run: false, bondsOn: true }"
METHODS = r'''
  // Heating curve for 1 kg-ish of water, in "energy units" 0–100:
  // 0–15 ice warms −30→0 °C, 15–35 melting at 0 °C, 35–55 water warms 0→100 °C, 55–85 boiling at 100 °C, 85–100 steam warms 100→130 °C
  curve(E) {
    if (E < 15) return { T: -30 + 30 * E / 15, liq: 0, gas: 0, phase: 'Solid (ice)' };
    if (E < 35) return { T: 0, liq: (E - 15) / 20, gas: 0, phase: 'Melting' };
    if (E < 55) return { T: 100 * (E - 35) / 20, liq: 1, gas: 0, phase: 'Liquid (water)' };
    if (E < 85) return { T: 100, liq: 1, gas: (E - 55) / 30, phase: 'Boiling' };
    return { T: 100 + 30 * (E - 85) / 15, liq: 1, gas: 1, phase: 'Gas (steam)' };
  }
  setup(G, T) {
    const c = this.C(); this.live = true;
    G.box = new T.LineSegments(new T.EdgesGeometry(new T.BoxGeometry(3, 3, 3)), new T.LineBasicMaterial({ color: c.light })); G.box.position.y = 1.5; G.scene.add(G.box);
    const floor = new T.Mesh(new T.BoxGeometry(3.3, 0.1, 3.3), this.std('#CBD5E2', 0.8)); floor.position.y = -0.05; G.scene.add(floor);
    G.flame = new T.Mesh(new T.ConeGeometry(0.35, 0.7, 24), new T.MeshBasicMaterial({ color: c.amber, transparent: true, opacity: 0.8 })); G.flame.position.y = -0.5; G.scene.add(G.flame);
    const n = 6, sp = 0.3; G.N = n * n * n; G.lat = []; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) for (let k = 0; k < n; k++) G.lat.push([(i - (n - 1) / 2) * sp, 0.2 + j * sp, (k - (n - 1) / 2) * sp]);
    G.inst = new T.InstancedMesh(new T.SphereGeometry(0.12, 14, 10), this.std(c.blue, 0.45), G.N); G.scene.add(G.inst);
    G.bonds = new T.LineSegments(new T.BufferGeometry(), new T.LineBasicMaterial({ color: c.pale, transparent: true, opacity: 0.6 })); G.scene.add(G.bonds);
    // each particle: position, velocity, a random phase, and its melting / boiling order
    G.pos = new Float32Array(G.N * 3); G.vel = new Float32Array(G.N * 3); G.ph = new Float32Array(G.N * 3);
    G.order = Array.from({ length: G.N }, (_, i) => i).sort(() => Math.random() - 0.5); G.rank = new Int32Array(G.N); G.order.forEach((p, r) => G.rank[p] = r);
    for (let i = 0; i < G.N; i++) { for (let k = 0; k < 3; k++) { G.pos[i * 3 + k] = G.lat[i][k]; G.ph[i * 3 + k] = Math.random() * 6.28; G.vel[i * 3 + k] = (Math.random() - 0.5); } }
    G.m4 = new T.Matrix4(); G.t = 0;
  }
  tick(dt, G, T) {
    const s = this.state; if (s.run) { const E = Math.min(100, s.E + dt * 3.5); if (Math.floor(E * 4) !== Math.floor(s.E * 4)) this.setState({ E: Math.round(E * 4) / 4 }); this.P.E = E; if (E >= 100) this.setState({ run: false }); }
    const E = this.P.E != null && s.run ? this.P.E : s.E, cu = this.curve(E), Tk = cu.T + 273, t = (G.t += dt);
    const amp = 0.012 + 0.03 * Math.max(0, Math.min(1, (cu.T + 30) / 30));
    const vl = 0.35 + 0.5 * Math.sqrt(Tk / 373), vg = 1.6 * Math.sqrt(Tk / 373), half = 1.38, bonds = [];
    for (let i = 0; i < G.N; i++) {
      const r = G.rank[i], liquid = r < cu.liq * G.N, gas = r < cu.gas * G.N, j = i * 3;
      if (!liquid) { for (let k = 0; k < 3; k++) G.pos[j + k] = G.lat[i][k] + amp * Math.sin(t * 9 + G.ph[j + k]); }
      else {
        const sp = gas ? vg : vl, top = gas ? 2.9 : 1.1;
        let L = Math.hypot(G.vel[j], G.vel[j + 1], G.vel[j + 2]) || 1;
        if (!gas) { G.vel[j] += (Math.random() - 0.5) * 2.5 * dt; G.vel[j + 1] += (Math.random() - 0.5) * 2.5 * dt - 1.2 * dt; G.vel[j + 2] += (Math.random() - 0.5) * 2.5 * dt; L = Math.hypot(G.vel[j], G.vel[j + 1], G.vel[j + 2]) || 1; }
        for (let k = 0; k < 3; k++) { G.vel[j + k] *= sp / L; G.pos[j + k] += G.vel[j + k] * dt; }
        const lim = [[-half, half], [0.12, top], [-half, half]];
        for (let k = 0; k < 3; k++) { if (G.pos[j + k] < lim[k][0]) { G.pos[j + k] = lim[k][0]; G.vel[j + k] = Math.abs(G.vel[j + k]); } if (G.pos[j + k] > lim[k][1]) { G.pos[j + k] = lim[k][1]; G.vel[j + k] = -Math.abs(G.vel[j + k]); } }
      }
      G.m4.makeTranslation(G.pos[j], G.pos[j + 1], G.pos[j + 2]); G.inst.setMatrixAt(i, G.m4);
    }
    G.inst.instanceMatrix.needsUpdate = true;
    // draw bonds between neighbouring particles that are still solid
    if (s.bondsOn) { const n = 6; for (let i = 0; i < G.N; i++) { if (G.rank[i] < cu.liq * G.N) continue; const a = Math.floor(i / 36), b = Math.floor(i / 6) % 6, cc = i % 6; [[1, 0, 0], [0, 1, 0], [0, 0, 1]].forEach(([dx, dy, dz]) => { if (a + dx >= n || b + dy >= n || cc + dz >= n) return; const q = (a + dx) * 36 + (b + dy) * 6 + cc + dz; if (G.rank[q] < cu.liq * G.N) return; bonds.push(G.pos[i * 3], G.pos[i * 3 + 1], G.pos[i * 3 + 2], G.pos[q * 3], G.pos[q * 3 + 1], G.pos[q * 3 + 2]); }); } }
    G.bonds.geometry.setAttribute('position', new T.Float32BufferAttribute(bonds, 3)); G.bonds.visible = !!s.bondsOn;
    G.flame.visible = s.run; G.flame.scale.y = 0.8 + 0.2 * Math.sin(t * 20);
  }
  side(x, W, H) {
    const c = this.C(), s = this.state, E = s.run && this.P.E != null ? this.P.E : s.E, l = 30, r = W - 8, top = 18, bot = H - 22;
    const X = e => l + (r - l) * e / 100, Y = T => bot - (bot - top) * (T + 30) / 160;
    x.font = '600 11px Montserrat, system-ui, sans-serif'; x.fillStyle = c.sub; x.textAlign = 'left'; x.fillText('temperature / °C', 2, 11);
    x.textAlign = 'right'; x.fillText('energy supplied →', W - 4, H - 4);
    x.strokeStyle = c.line; x.beginPath(); x.moveTo(l, top); x.lineTo(l, bot); x.lineTo(r, bot); x.stroke();
    [[0, '0'], [100, '100']].forEach(([T, t]) => { x.fillStyle = c.sub; x.textAlign = 'right'; x.fillText(t, l - 4, Y(T) + 4); x.strokeStyle = '#EEF2F7'; x.beginPath(); x.moveTo(l, Y(T)); x.lineTo(r, Y(T)); x.stroke(); });
    x.strokeStyle = c.dark; x.lineWidth = 2; x.beginPath(); for (let e = 0; e <= 100; e += 0.5) { const p = this.curve(e); e ? x.lineTo(X(e), Y(p.T)) : x.moveTo(X(e), Y(p.T)); } x.stroke(); x.lineWidth = 1;
    x.fillStyle = c.amberDk; x.textAlign = 'center'; x.fillText('melting', X(25), Y(0) - 6); x.fillText('boiling', X(70), Y(100) - 6);
    const p = this.curve(E); x.fillStyle = c.red; x.beginPath(); x.arc(X(E), Y(p.T), 4.5, 0, 7); x.fill();
  }
  vals(s) {
    const E = s.run && this.P && this.P.E != null ? this.P.E : s.E, cu = this.curve(E), plateau = cu.phase === 'Melting' || cu.phase === 'Boiling';
    const what = { 'Solid (ice)': ['Solid: particles vibrate about fixed positions', 'Strong forces hold them in a regular pattern. Heating makes them vibrate faster, so the temperature rises.'],
      'Melting': ['Melting: temperature stays at 0 °C', 'The energy goes into breaking the bonds between particles, not into making them move faster, so the temperature does not rise.'],
      'Liquid (water)': ['Liquid: particles slide past each other', 'Still close together, but no longer in fixed positions. Heating makes them move faster.'],
      'Boiling': ['Boiling: temperature stays at 100 °C', 'The energy separates the particles completely, so they escape as a gas. The temperature does not rise until all the water has boiled.'],
      'Gas (steam)': ['Gas: particles move fast and far apart', 'They move randomly in straight lines, hit the walls and each other, and fill the whole container.'] }[cu.phase];
    return {
      statHead: what[0], statLine: what[1],
      btns: [{ label: 'Start from ice', pick: () => { this.P.E = 0; this.setState({ E: 0, run: false }); } }],
      toggles: [{ label: 'Show bonds in the solid', k: 'bondsOn' }],
      sliders: [{ k: 'E', label: 'Energy supplied', min: 0, max: 100, step: 0.25, show: Math.round(E) + ' %', also: { run: false } }],
      readouts: [
        { label: 'State', value: cu.phase, note: plateau ? 'two states together' : 'one state', hl: true },
        { label: 'Temperature', value: cu.T.toFixed(0) + ' °C', note: plateau ? 'constant during a change of state' : 'rising as energy is supplied' },
        { label: 'Particles melted', value: Math.round(cu.liq * 100) + ' %', note: 'no longer in the solid pattern' },
        { label: 'Particles boiled off', value: Math.round(cu.gas * 100) + ' %', note: 'now in the gas' }
      ],
      foot: 'Model: 216 particles stand for the water. Energy supplied is shown as a percentage of the total, with the stages sized roughly like a real heating curve for water (melting takes less energy than boiling). In the gas, particles are drawn closer than they really are: a real gas is about 1000 times less dense than the liquid.'
    };
  }
  changed(ps, s, G) { if (ps.E !== s.E && !s.run) this.P.E = s.E; }
'''

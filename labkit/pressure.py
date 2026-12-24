PREFIX = 'pr3d'
TITLE = 'Pressure in a liquid'
ARIA = 'A tank of liquid with a pressure probe that can be lowered, and jets of liquid coming out of holes at different depths'
CAM = ((4.6, 3.4, 7.4), (0, 1.5, 0))
STATE = "{ depth: 0.8, probe: 0.4, liq: 'water', jetsOn: true, arrowsOn: true }"
METHODS = r'''
  liquids() { return { water: ['Water', 1000, '#5B9BD5'], sea: ['Sea water', 1030, '#3E8FA6'], oil: ['Oil', 800, '#E0B44A'], mercury: ['Mercury', 13600, '#A7B1BD'] }; }
  // 1 scene unit = 0.25 m, so the 3.6-unit tank is 0.90 m tall
  setup(G, T) {
    const c = this.C(); this.live = true; G.U = 4; G.W = 2.4; G.D = 1.6; G.H = 3.6;
    const floor = new T.Mesh(new T.BoxGeometry(9, 0.06, 4), this.std('#DCE4EE', 0.9)); floor.position.set(1.5, -0.03, 0); G.scene.add(floor);
    G.tank = new T.LineSegments(new T.EdgesGeometry(new T.BoxGeometry(G.W, G.H, G.D)), new T.LineBasicMaterial({ color: c.light })); G.tank.position.set(0, G.H / 2, 0); G.scene.add(G.tank);
    const glass = new T.Mesh(new T.BoxGeometry(G.W, G.H, G.D), new T.MeshBasicMaterial({ color: '#BFD3EA', transparent: true, opacity: 0.08, depthWrite: false })); glass.position.copy(G.tank.position); G.scene.add(glass);
    G.liqMat = new T.MeshStandardMaterial({ color: '#5B9BD5', transparent: true, opacity: 0.42, roughness: 0.2, depthWrite: false });
    G.liq = new T.Mesh(new T.BoxGeometry(G.W - 0.04, 1, G.D - 0.04), G.liqMat); G.scene.add(G.liq);
    // probe: a small disc on a rod, with pressure arrows in six directions
    G.probe = new T.Group(); G.scene.add(G.probe);
    G.probe.add(new T.Mesh(new T.SphereGeometry(0.09, 20, 14), this.std(c.dark, 0.4)));
    const rod = new T.Mesh(new T.CylinderGeometry(0.025, 0.025, 1, 10), this.std('#7E8A99', 0.4, 0.4)); G.scene.add(rod); G.rod = rod;
    G.arrows = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]].map(d => { const a = this.arrow(c.amber); a.setDirection(new T.Vector3(...d)); G.probe.add(a); return a; });
    G.pLab = this.label('', c.amberDk, 0.2); G.scene.add(G.pLab);
    G.dLab = this.label('', c.dark, 0.18); G.scene.add(G.dLab);
    G.depthLine = new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(), new T.Vector3()]), new T.LineDashedMaterial({ color: c.dark, dashSize: 0.06, gapSize: 0.05 })); G.scene.add(G.depthLine);
    // three holes in the side wall and their jets
    G.holes = [0.25, 0.5, 0.75]; G.holeM = G.holes.map(() => { const m = new T.Mesh(new T.CylinderGeometry(0.05, 0.05, 0.05, 14), this.std(c.ink)); m.rotation.z = Math.PI / 2; G.scene.add(m); return m; });
    G.NP = 360; G.jet = new T.InstancedMesh(new T.SphereGeometry(0.035, 8, 6), new T.MeshStandardMaterial({ color: '#5B9BD5', roughness: 0.3 }), G.NP); G.scene.add(G.jet);
    G.jp = new Float32Array(G.NP * 4); G.jv = new Float32Array(G.NP * 2); G.jh = new Int8Array(G.NP).fill(-1); G.next = 0; G.emit = 0; G.m4 = new T.Matrix4();
    this.place();
  }
  place() {
    const G = this.G, s = this.state, U = G.U, d = s.depth * U, pr = Math.min(s.probe, s.depth) * U, L = this.liquids()[s.liq];
    G.liq.scale.y = Math.max(0.001, d); G.liq.position.y = d / 2; G.liqMat.color.set(L[2]); G.jet.material.color.set(L[2]);
    G.probe.position.set(-0.3, d - pr, 0.1); G.rod.scale.y = pr + 0.6; G.rod.position.set(-0.3, d - pr + (pr + 0.6) / 2, 0.1);
    G.holes.forEach((f, i) => G.holeM[i].position.set(G.W / 2 + 0.01, d * (1 - f), 0.35));
    G.depthLine.geometry.setFromPoints([new G.T.Vector3(-0.75, d, 0.1), new G.T.Vector3(-0.75, d - pr, 0.1)]); G.depthLine.computeLineDistances();
    this.relabel(G.dLab, 'h = ' + (pr / U * 100).toFixed(0) + ' cm', this.C().dark, 0.18); G.dLab.position.set(-1.15, d - pr / 2, 0.1);
  }
  tick(dt, G, T) {
    const s = this.state, U = G.U, d = s.depth * U, L = this.liquids()[s.liq], g = 9.8;
    const p = L[1] * g * Math.min(s.probe, s.depth), len = 0.15 + Math.min(1.1, p / 30000);
    G.arrows.forEach(a => { a.visible = s.arrowsOn; a.setLength(len, 0.12, 0.08); a.position.set(0, 0, 0); });
    G.pLab.visible = s.arrowsOn; G.pLab.position.set(G.probe.position.x, G.probe.position.y + len + 0.22, G.probe.position.z);
    if (!this.P.pl || this.P.pl !== p.toFixed(0)) { this.P.pl = p.toFixed(0); this.relabel(G.pLab, (p / 1000).toFixed(2) + ' kPa', this.C().amberDk, 0.2); }
    // jets: speed out of a hole at depth h is about √(2gh) (the tank is kept topped up)
    if (s.jetsOn && s.run) { G.emit += dt * 140; while (G.emit > 1) { G.emit--; const h = G.next % 3, i = G.next++ % G.NP, hd = d * G.holes[h] / U; G.jh[i] = h; G.jp[i * 4] = G.W / 2 + 0.03; G.jp[i * 4 + 1] = d * (1 - G.holes[h]); G.jp[i * 4 + 2] = 0.35 + (Math.random() - 0.5) * 0.04; G.jv[i * 2] = Math.sqrt(2 * g * hd) * U * (0.96 + Math.random() * 0.04); G.jv[i * 2 + 1] = 0; } }
    for (let i = 0; i < G.NP; i++) {
      if (G.jh[i] < 0 || !s.jetsOn) { G.m4.makeScale(0, 0, 0); G.jet.setMatrixAt(i, G.m4); continue; }
      if (s.run) { G.jp[i * 4] += G.jv[i * 2] * dt * 0.5; G.jv[i * 2 + 1] -= g * U * dt * 0.5; G.jp[i * 4 + 1] += G.jv[i * 2 + 1] * dt * 0.5; } // shown at half speed
      if (G.jp[i * 4 + 1] < 0.02) G.jh[i] = -1;
      G.m4.makeTranslation(G.jp[i * 4], Math.max(0.02, G.jp[i * 4 + 1]), G.jp[i * 4 + 2]); G.jet.setMatrixAt(i, G.m4);
    }
    G.jet.instanceMatrix.needsUpdate = true;
  }
  changed(ps, s, G) {
    if (['depth', 'probe', 'liq'].some(k => ps[k] !== s[k])) { if (s.probe > s.depth) { this.setState({ probe: s.depth }); return; } this.place(); }
  }
  vals(s) {
    const L = this.liquids()[s.liq], h = Math.min(s.probe, s.depth), g = 9.8, p = L[1] * g * h;
    return {
      statHead: 'Pressure increases with depth', statLine: 'The deeper the probe, the more liquid there is above it pushing down. At any one depth the pressure acts equally in all directions, so all six arrows are the same length.',
      btns: Object.keys(this.liquids()).map(k => ({ label: this.liquids()[k][0], on: s.liq === k, pick: () => this.setState({ liq: k }), solid: true })),
      toggles: [{ label: 'Pressure arrows', k: 'arrowsOn' }, { label: 'Jets from the holes', k: 'jetsOn' }],
      sliders: [
        { k: 'depth', label: 'Depth of liquid in the tank', min: 0.2, max: 0.9, step: 0.05, show: (s.depth * 100).toFixed(0) + ' cm' },
        { k: 'probe', label: 'Depth of the probe h', min: 0, max: 0.9, step: 0.01, show: (h * 100).toFixed(0) + ' cm' }
      ],
      readouts: [
        { label: 'Δp = ρgh', value: (p / 1000).toFixed(2) + ' kPa', note: (p).toFixed(0) + ' Pa from the liquid', hl: true },
        { label: 'Density ρ', value: L[1] + ' kg/m³', note: L[0].toLowerCase() },
        { label: 'Depth h', value: (h * 100).toFixed(0) + ' cm', note: '= ' + h.toFixed(2) + ' m' },
        { label: 'Total pressure', value: ((101000 + p) / 1000).toFixed(1) + ' kPa', note: 'adding air pressure (about 101 kPa) on the surface' }
      ],
      foot: 'g = 9.8 N/kg. The tank is kept topped up so the jets keep the same speed. Liquid leaves the deepest hole fastest because the pressure there is greatest; how far each jet lands also depends on how high its hole is above the floor. The jets are shown at half speed. The shape and width of the tank do not change the pressure at a given depth.'
    };
  }
'''

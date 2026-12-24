PREFIX = 'de3d'
TITLE = 'Float or sink: density'
ARIA = 'A tank of liquid; a block of the chosen material is dropped in and either floats with part of it under the surface, or sinks'
CAM = ((3.6, 3.0, 6.2), (0, 1.1, 0))
STATE = "{ mat: 'pine', liq: 'water', a: 6 }"
METHODS = r'''
  mats() { return { cork: ['Cork', 0.24, '#B98B5E'], pine: ['Pine wood', 0.50, '#D9B27C'], ice: ['Ice', 0.92, '#DDEEFF'], pvc: ['PVC plastic', 1.40, '#8FA9C9'], alu: ['Aluminium', 2.70, '#B9C2CC'], iron: ['Iron', 7.87, '#6E7681'], gold: ['Gold', 19.3, '#E0B12F'] }; }
  liqs() { return { water: ['Water', 1.00, '#5B9BD5'], oil: ['Cooking oil', 0.92, '#E0C25A'], salt: ['Salt water', 1.03, '#3E8FA6'], mercury: ['Mercury', 13.6, '#A7B1BD'] }; }
  // 1 scene unit = 10 cm. Tank inside: 30 cm × 24 cm, liquid 18 cm deep before the block goes in.
  setup(G, T) {
    const c = this.C(); this.live = true; G.TW = 3; G.TD = 2.4; G.L0 = 1.8;
    const floor = new T.Mesh(new T.BoxGeometry(6, 0.06, 4), this.std('#DCE4EE', 0.9)); floor.position.y = -0.03; G.scene.add(floor);
    const tank = new T.LineSegments(new T.EdgesGeometry(new T.BoxGeometry(G.TW, 2.6, G.TD)), new T.LineBasicMaterial({ color: c.light })); tank.position.y = 1.3; G.scene.add(tank);
    G.liqMat = new T.MeshStandardMaterial({ color: '#5B9BD5', transparent: true, opacity: 0.38, roughness: 0.15, depthWrite: false });
    G.liq = new T.Mesh(new T.BoxGeometry(G.TW - 0.03, 1, G.TD - 0.03), G.liqMat); G.liq.renderOrder = 2; G.scene.add(G.liq);
    G.blockMat = this.std('#D9B27C', 0.7); G.block = new T.Mesh(new T.BoxGeometry(1, 1, 1), G.blockMat); G.scene.add(G.block);
    G.edges = new T.LineSegments(new T.EdgesGeometry(new T.BoxGeometry(1, 1, 1)), new T.LineBasicMaterial({ color: c.ink, transparent: true, opacity: 0.5 })); G.block.add(G.edges);
    G.lvl = this.label('', c.dark, 0.17); G.scene.add(G.lvl);
    G.mark = new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(-G.TW / 2 - 0.15, 0, G.TD / 2), new T.Vector3(-G.TW / 2, 0, G.TD / 2)]), new T.LineBasicMaterial({ color: c.dark })); G.scene.add(G.mark);
    this.drop();
  }
  drop() { const G = this.G; if (!G) return; const a = this.state.a / 10; G.y = G.L0 + 0.6; G.v = 0; G.block.scale.set(a, a, a); G.block.rotation.y = 0.35; this.P.settled = false; }
  level(sub) { const G = this.G, a = this.state.a / 10; return G.L0 + a * a * sub / (G.TW * G.TD); }
  tick(dt, G, T) {
    const s = this.state, M = this.mats()[s.mat], L = this.liqs()[s.liq], a = s.a / 10, g = 9.8;
    G.blockMat.color.set(M[2]); G.liqMat.color.set(L[2]);
    // simple vertical motion in SI units: weight down, upthrust up, drag
    const n = 8, h = dt / n;
    for (let k = 0; k < n && s.run; k++) {
      const lv = this.level(Math.max(0, Math.min(a, this.level(0) - G.y))), sub = Math.max(0, Math.min(a, lv - G.y));
      const m = M[1] * 1000 * Math.pow(a * 0.1, 3), Fb = L[1] * 1000 * g * a * a * sub * 0.001, W = m * g;
      const drag = (sub > 0 ? 6 : 0.4) * G.v * Math.sqrt(m) * 0.3;
      let acc = (Fb - W) / m - drag / m; G.v += acc * h; G.y += G.v * h * 10;
      if (G.y < 0) { G.y = 0; G.v = 0; }
    }
    const lv0 = this.level(0), sub = Math.max(0, Math.min(a, lv0 - G.y)), lv = this.level(sub);
    G.sub = sub; G.lv = lv;
    G.liq.scale.y = lv; G.liq.position.y = lv / 2;
    G.block.position.set(0, G.y + a / 2, 0);
    G.mark.position.y = lv; G.lvl.position.set(-G.TW / 2 - 0.55, lv, G.TD / 2);
    const rise = (lv - G.L0) * 100; // mm
    if (this.P.rise !== rise.toFixed(1)) { this.P.rise = rise.toFixed(1); this.relabel(G.lvl, 'level +' + rise.toFixed(1) + ' mm', this.C().dark, 0.17); }
  }
  changed(ps, s) { if (['mat', 'liq', 'a'].some(k => ps[k] !== s[k])) { this.drop(); if (!s.run) this.setState({ run: true }); } }
  vals(s) {
    const M = this.mats()[s.mat], L = this.liqs()[s.liq], a = s.a, V = a * a * a, m = M[1] * V, floats = M[1] < L[1], G = this.G;
    const frac = floats ? M[1] / L[1] : 1, subNow = G && G.sub != null ? G.sub / (a / 10) : 0;
    return {
      statHead: floats ? M[0] + ' floats in ' + L[0].toLowerCase() : M[0] + ' sinks in ' + L[0].toLowerCase(),
      statLine: floats ? 'Its density (' + M[1].toFixed(2) + ' g/cm³) is less than the liquid\'s (' + L[1].toFixed(2) + ' g/cm³), so it floats with ' + Math.round(frac * 100) + '% of its volume below the surface.' : 'Its density (' + M[1].toFixed(2) + ' g/cm³) is more than the liquid\'s (' + L[1].toFixed(2) + ' g/cm³), so it sinks.',
      btns: [{ label: 'Drop it in again', pick: () => { this.drop(); this.setState({ run: true }); } }].concat(Object.keys(this.mats()).map(k => ({ label: this.mats()[k][0], on: s.mat === k, pick: () => this.setState({ mat: k }) }))),
      btns2Label: 'Liquid:', btns2: Object.keys(this.liqs()).map(k => ({ label: this.liqs()[k][0], on: s.liq === k, pick: () => this.setState({ liq: k }), solid: true })),
      sliders: [{ k: 'a', label: 'Side of the cube', min: 2, max: 10, step: 1, show: a + ' cm' }],
      readouts: [
        { label: 'Density of block', value: M[1].toFixed(2) + ' g/cm³', note: (M[1] * 1000).toFixed(0) + ' kg/m³', hl: true },
        { label: 'Volume V = a³', value: V + ' cm³', note: 'a = ' + a + ' cm' },
        { label: 'Mass m = ρV', value: m >= 1000 ? (m / 1000).toFixed(2) + ' kg' : m.toFixed(0) + ' g', note: 'same density, bigger block: more mass' },
        { label: 'Below the surface', value: Math.round(subNow * 100) + ' %', note: floats ? 'settles at ' + Math.round(frac * 100) + '% = ρ block ÷ ρ liquid' : 'fully under' },
        { label: 'Liquid', value: L[0], note: L[1].toFixed(2) + ' g/cm³' }
      ],
      foot: 'Making the block bigger or smaller changes its mass and volume but not its density, so it never changes whether it floats. The rise in liquid level equals the volume under the surface divided by the tank\'s area (30 cm × 24 cm): this is the displacement method for measuring volume.'
    };
  }
'''

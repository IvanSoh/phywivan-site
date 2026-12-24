PREFIX = 'lv3d'
TITLE = 'Seesaw in 3D: the principle of moments'
ARIA = 'A plank balanced on a pivot with a weight on each side; the plank tips towards the side with the larger moment'
CAM = ((0.3, 3.0, 8.6), (0, 1.2, 0))
STATE = "{ wL: 6, dL: 40, wR: 4, dR: 50, run: true }"
METHODS = r'''
  // 1 scene unit = 20 cm along the plank (plank is 120 cm long, pivot at the middle).
  setup(G, T) {
    const c = this.C(); this.live = true; G.ang = 0; G.om = 0;
    const floor = new T.Mesh(new T.BoxGeometry(9, 0.06, 3), this.std('#E3E9F1', 0.95)); floor.position.y = -0.03; G.scene.add(floor);
    const piv = new T.Mesh(new T.ConeGeometry(0.42, 0.8, 3), this.std(c.dark, 0.6)); piv.position.y = 0.4; piv.rotation.y = Math.PI / 2; G.scene.add(piv);
    G.beam = new T.Group(); G.beam.position.y = 0.84; G.scene.add(G.beam);
    const plank = new T.Mesh(new T.BoxGeometry(6, 0.1, 0.7), this.std('#D9B27C', 0.7)); G.beam.add(plank);
    for (let i = -6; i <= 6; i++) { const t = new T.Mesh(new T.BoxGeometry(0.015, 0.012, i % 2 ? 0.18 : 0.34), new T.MeshBasicMaterial({ color: c.dark })); t.position.set(i * 0.5, 0.056, 0.17); G.beam.add(t); }
    const mkW = col => { const g = new T.Group(); const b = new T.Mesh(new T.BoxGeometry(0.5, 1, 0.5), this.std(col, 0.5)); b.position.y = 0.5; g.add(b); G.beam.add(g); g.userData.b = b; return g; };
    G.L = mkW('#34588B'); G.R = mkW('#D03231');
    G.aL = this.arrow('#E0A100'); G.aR = this.arrow('#E0A100'); G.scene.add(G.aL); G.scene.add(G.aR);
    G.lL = this.label('', '#34588B', 0.17); G.lR = this.label('', '#D03231', 0.17); G.scene.add(G.lL); G.scene.add(G.lR);
    G.dl = this.label('', c.sub, 0.15); G.dr = this.label('', c.sub, 0.15); G.beam.add(G.dl); G.beam.add(G.dr);
    this.place();
  }
  place() { const G = this.G, s = this.state; if (!G) return;
    const hL = 0.25 + s.wL * 0.06, hR = 0.25 + s.wR * 0.06;
    G.L.position.set(-s.dL / 20, 0.05, 0); G.L.userData.b.scale.y = hL; G.L.userData.b.position.y = hL / 2;
    G.R.position.set(s.dR / 20, 0.05, 0); G.R.userData.b.scale.y = hR; G.R.userData.b.position.y = hR / 2;
    this.relabel(G.lL, s.wL + ' N', '#34588B', 0.17); this.relabel(G.lR, s.wR + ' N', '#D03231', 0.17);
    this.relabel(G.dl, s.dL + ' cm', this.C().sub, 0.15); this.relabel(G.dr, s.dR + ' cm', this.C().sub, 0.15);
    G.dl.position.set(-s.dL / 40, -0.22, 0.45); G.dr.position.set(s.dR / 40, -0.22, 0.45); }
  tick(dt, G, T) {
    const s = this.state, h = Math.min(dt, 0.05); const net = s.wR * s.dR - s.wL * s.dL; // + means clockwise (right side down)
    const target = net === 0 ? 0 : -Math.sign(net) * 0.27;
    if (s.run) { G.om += ((target - G.ang) * 30 - G.om * 5) * h; G.ang += G.om * h; if (Math.abs(G.ang) > 0.27) { G.ang = Math.sign(G.ang) * 0.27; G.om = 0; } }
    G.beam.rotation.z = G.ang;
    const wpos = (grp, hh) => { const v = new T.Vector3(); grp.getWorldPosition(v); return v; };
    const pL = wpos(G.L), pR = wpos(G.R), hL = G.L.userData.b.scale.y, hR = G.R.userData.b.scale.y;
    const setA = (a, p, w, lab, hh) => { const Lh = 0.3 + w * 0.06; a.position.set(p.x, p.y + hh + 0.15 + Lh, 0); a.setDirection(new T.Vector3(0, -1, 0)); a.setLength(Lh, 0.14, 0.1); lab.position.set(p.x, p.y + hh + Lh + 0.4, 0); };
    setA(G.aL, pL, s.wL, G.lL, hL); setA(G.aR, pR, s.wR, G.lR, hR);
  }
  changed(ps, s) { if (['wL', 'dL', 'wR', 'dR'].some(k => ps[k] !== s[k])) this.place(); }
  vals(s) { const acw = s.wL * s.dL, cw = s.wR * s.dR, bal = acw === cw;
    return {
      statHead: bal ? 'Balanced: clockwise moment = anticlockwise moment' : (cw > acw ? 'The right side goes down: the clockwise moment is bigger' : 'The left side goes down: the anticlockwise moment is bigger'),
      statLine: 'Moment = force × perpendicular distance from the pivot. Try 6 N at 40 cm against 4 N: how far out must the 4 N weight go to balance? (Answer: 60 cm, since 6 × 40 = 4 × 60.)',
      btns: [{ label: 'Balance it for me', pick: () => { const d = Math.round(s.wL * s.dL / s.wR / 5) * 5; if (d <= 60) this.setState({ dR: d }); } }],
      toggles: [],
      sliders: [
        { k: 'wL', label: 'Left weight (blue)', min: 1, max: 10, step: 1, show: s.wL + ' N' },
        { k: 'dL', label: 'Left distance from pivot', min: 5, max: 60, step: 5, show: s.dL + ' cm' },
        { k: 'wR', label: 'Right weight (red)', min: 1, max: 10, step: 1, show: s.wR + ' N' },
        { k: 'dR', label: 'Right distance from pivot', min: 5, max: 60, step: 5, show: s.dR + ' cm' }
      ],
      readouts: [
        { label: 'Anticlockwise moment', value: acw + ' N cm', note: s.wL + ' N × ' + s.dL + ' cm' },
        { label: 'Clockwise moment', value: cw + ' N cm', note: s.wR + ' N × ' + s.dR + ' cm' },
        { label: 'Resultant moment', value: Math.abs(cw - acw) + ' N cm', note: bal ? 'zero: in equilibrium' : (cw > acw ? 'clockwise' : 'anticlockwise'), hl: true },
        { label: 'In N m', value: (Math.abs(cw - acw) / 100).toFixed(2) + ' N m', note: '100 N cm = 1 N m' }
      ],
      foot: 'The plank is uniform with its centre of gravity over the pivot, so its own weight has no moment. If the moments are not equal, however small the difference, the plank keeps turning until one end rests on the floor.'
    };
  }
'''

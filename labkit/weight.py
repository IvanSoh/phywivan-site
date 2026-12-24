PREFIX = 'mw3d'
TITLE = 'Mass and weight on other worlds'
ARIA = 'A block hangs from a newton meter while a ball is dropped beside it, on the Earth, the Moon, Mars or Jupiter'
CAM = ((0.6, 2.6, 8.8), (0.2, 1.95, 0))
STATE = "{ w: 'earth', m: 2, run: true }"
METHODS = r'''
  worlds() { return { earth: ['Earth', 9.8, '#CFE0CB', '#5E8F57'], moon: ['Moon', 1.6, '#D9DBDF', '#8A8F98'], mars: ['Mars', 3.7, '#E9C3A6', '#B5673A'], jupiter: ['Jupiter (cloud tops)', 24.8, '#EAD9BF', '#B08D5B'] }; }
  // Spring stretches 1.4 units at 124 N (5 kg on Jupiter). Ball drops 2 m = 3 units.
  setup(G, T) { const c = this.C(); this.live = true; G.ext = 0; G.vx = 0; G.bt = 0;
    G.gm = this.std('#CFE0CB', 0.95); const gr = new T.Mesh(new T.CylinderGeometry(3.6, 3.8, 0.16, 60), G.gm); gr.position.y = -0.08; G.scene.add(gr);
    const steel = () => this.std('#7E8A99', 0.4, 0.4); const post = new T.Mesh(new T.CylinderGeometry(0.06, 0.06, 4, 16), steel()); post.position.set(-2, 2, 0); G.scene.add(post);
    const arm = new T.Mesh(new T.CylinderGeometry(0.05, 0.05, 1.5, 16), steel()); arm.rotation.z = Math.PI / 2; arm.position.set(-1.3, 3.95, 0); G.scene.add(arm);
    const tube = new T.Mesh(new T.CylinderGeometry(0.17, 0.17, 1.3, 24, 1, true), new T.MeshStandardMaterial({ color: '#9FB6DC', transparent: true, opacity: 0.3, side: 2, depthWrite: false })); tube.position.set(-0.7, 3.25, 0); G.scene.add(tube);
    G.spr = new T.Mesh(this.coil(1), this.std(c.dark, 0.4, 0.3)); G.spr.position.set(-0.7, 3.95, 0); G.scene.add(G.spr);
    G.rod = new T.Mesh(new T.CylinderGeometry(0.018, 0.018, 0.5, 8), steel()); G.scene.add(G.rod);
    G.blk = new T.Mesh(new T.BoxGeometry(1, 1, 1), this.std('#34588B', 0.45)); G.scene.add(G.blk); G.ml = this.label('', '#FFFFFF', 0.2, 'rgba(24,49,83,.9)'); G.scene.add(G.ml);
    G.wa = this.arrow('#D03231'); G.wa.setDirection(new T.Vector3(0, -1, 0)); G.scene.add(G.wa); G.wl = this.label('', '#D03231', 0.2); G.scene.add(G.wl);
    G.ball = new T.Mesh(new T.SphereGeometry(0.14, 28, 18), this.std('#E0A100', 0.4)); G.scene.add(G.ball);
    const rl = new T.Mesh(new T.BoxGeometry(0.06, 3, 0.06), this.std('#C9D3E0', 0.8)); rl.position.set(2.15, 1.5, 0); G.scene.add(rl); const l = this.label('2 m drop', c.dark, 0.18); l.position.set(2.75, 1.6, 0); G.scene.add(l); this.place(); }
  coil(len) { const T = window.THREE, p = []; for (let i = 0; i <= 160; i++) { const a = i / 160 * 2 * Math.PI * 9; p.push(new T.Vector3(0.09 * Math.cos(a), -len * i / 160, 0.09 * Math.sin(a))); } return new T.TubeGeometry(new T.CatmullRomCurve3(p), 260, 0.014, 6); }
  place() { const G = this.G; if (!G) return; const s = this.state, w = this.worlds()[s.w], sz = 0.36 + 0.09 * s.m; G.blk.scale.set(sz, sz, sz); G.gm.color.set(w[2]); this.relabel(G.ml, s.m.toFixed(1) + ' kg', '#FFFFFF', 0.2); this.relabel(G.ml, s.m.toFixed(1) + ' kg', '#183153', 0.2); this.relabel(G.wl, 'W = ' + (s.m * w[1]).toFixed(1) + ' N', '#D03231', 0.2); G.bt = 0; }
  tick(dt, G, T) { const s = this.state, g = this.worlds()[s.w][1], W = s.m * g, tgt = W / 124 * 1.2; G.vx += ((tgt - G.ext) * 60 - G.vx * 7) * dt; G.ext += G.vx * dt;
    const L = 0.55 + G.ext, yb = 3.95 - L, sz = G.blk.scale.y; G.spr.scale.y = L; G.rod.position.set(-0.7, yb - 0.25, 0); G.blk.position.set(-0.7, yb - 0.5 - sz / 2, 0); G.ml.position.set(-0.7, yb - 0.5 - sz / 2, sz / 2 + 0.05);
    const al = 0.18 + W / 124 * 0.7; G.wa.position.set(-0.7 + sz / 2 + 0.12, yb - 0.5 - sz / 2, 0); G.wa.setLength(al, 0.13, 0.1); G.wl.position.set(-0.7 + sz / 2 + 0.75, yb - 0.5 - sz / 2, 0);
    if (s.run) G.bt += dt; const tf = Math.sqrt(4 / g); if (G.bt > tf + 1.2) G.bt = 0; const y = Math.min(2, 0.5 * g * Math.min(G.bt, tf) ** 2); G.ball.position.set(1.75, 0.14 + (2 - y) * 1.5, 0); }
  changed(ps, s) { if (ps.w !== s.w || ps.m !== s.m) this.place(); }
  vals(s) { const M = this.worlds(), w = M[s.w], W = s.m * w[1]; return {
      statHead: 'On ' + (s.w === 'moon' ? 'the Moon' : s.w === 'earth' ? 'the Earth' : M[s.w][0].split(' ')[0]) + ' the block weighs ' + W.toFixed(1) + ' N',
      statLine: 'Its mass is still ' + s.m.toFixed(1) + ' kg. Mass is the amount of matter; weight is the pull of gravity on that mass: W = mg.',
      btns: Object.keys(M).map(k => ({ label: M[k][0], on: s.w === k, pick: () => this.setState({ w: k }) })), sliders: [{ k: 'm', label: 'Mass of the block', min: 0.5, max: 5, step: 0.5, show: s.m.toFixed(1) + ' kg' }],
      readouts: [{ label: 'Mass', value: s.m.toFixed(1) + ' kg', note: 'the same everywhere' }, { label: 'Field strength g', value: w[1].toFixed(1) + ' N/kg', note: 'same number in m/s²' }, { label: 'Weight = mg', value: W.toFixed(1) + ' N', note: s.m.toFixed(1) + ' × ' + w[1].toFixed(1), hl: true }, { label: 'Time to fall 2 m', value: Math.sqrt(4 / w[1]).toFixed(2) + ' s', note: 'no air resistance' }],
      foot: 'Change the mass and watch the ball: the fall time stays the same, because every mass falls with acceleration g when there is no air resistance. Jupiter has no solid surface, so its value is for the cloud tops.' }; }
'''

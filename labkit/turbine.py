PREFIX = 'wt3d'
TITLE = 'Wind turbine: kinetic energy of the air to electrical energy'
ARIA = 'A three-bladed wind turbine on a tower; the blades spin faster as the wind speed rises, and the power output is shown'
CAM = ((7.5, 3.6, 10.5), (0, 3.0, 0))
SIDE = 'Power output'
SIDE_W, SIDE_H = 280, 170
STATE = "{ v: 8, L: 40, eff: 40, run: true }"
METHODS = r'''
  // Power in the wind through the swept area: P = ½ ρ A v³, ρ(air) = 1.2 kg/m³, A = π L². Cut-in 3 m/s, rated 13 m/s, cut-out 25 m/s.
  setup(G, T) {
    const c = this.C(); this.live = true; G.rot = 0; G.parts = [];
    const ground = new T.Mesh(new T.CircleGeometry(9, 48), this.std('#DDE8D9', 0.95)); ground.rotation.x = -Math.PI / 2; G.scene.add(ground);
    const tower = new T.Mesh(new T.CylinderGeometry(0.09, 0.2, 4.2, 24), this.std('#CBD5E1', 0.5)); tower.position.y = 2.1; G.scene.add(tower);
    const nac = new T.Mesh(new T.BoxGeometry(0.8, 0.32, 0.34), this.std('#CBD5E1', 0.45)); nac.position.set(-0.15, 4.3, 0); G.scene.add(nac);
    const gen = new T.Mesh(new T.CylinderGeometry(0.12, 0.12, 0.5, 20), this.std(c.dark, 0.5)); gen.rotation.z = Math.PI / 2; gen.position.set(-0.2, 4.3, 0); G.scene.add(gen);
    G.genl = this.label('generator', c.sub, 0.15); G.genl.position.set(-0.6, 4.75, 0.3); G.scene.add(G.genl);
    G.hub = new T.Group(); G.hub.position.set(0.32, 4.3, 0); G.scene.add(G.hub);
    const cone = new T.Mesh(new T.SphereGeometry(0.16, 20, 12), this.std('#EEF1F5', 0.4)); G.hub.add(cone);
    G.blades = new T.Group(); G.hub.add(G.blades);
    for (let i = 0; i < 3; i++) { const b = new T.Mesh(new T.BoxGeometry(0.03, 2.2, 0.16), this.std('#DCE3EC', 0.4)); b.position.y = 1.15; const arm = new T.Group(); arm.rotation.x = i * 2 * Math.PI / 3; arm.add(b); G.blades.add(arm); }
    G.pMat = new T.MeshBasicMaterial({ color: '#7FA8D8', transparent: true, opacity: 0.7 });
    for (let i = 0; i < 70; i++) { const p = new T.Mesh(new T.BoxGeometry(0.28, 0.012, 0.012), G.pMat); p.position.set(5 - Math.random() * 10, 1 + Math.random() * 6, (Math.random() - 0.5) * 5); G.scene.add(p); G.parts.push(p); }
    G.hist = [];
  }
  pw() { const s = this.state, v = s.v, A = Math.PI * s.L * s.L, Pw = 0.5 * 1.2 * A * v * v * v; let out = Pw * s.eff / 100;
    const rated = 0.5 * 1.2 * A * 13 * 13 * 13 * s.eff / 100;
    if (v < 3 || v > 25) out = 0; else if (v > 13) out = rated;
    return { A, Pw, out, rated, stopped: v < 3 || v > 25 }; }
  tick(dt, G, T) { const s = this.state, h = Math.min(dt, 0.05), k = this.pw();
    // tip speed about 6 × wind speed, shown slowed down; feathered above rated speed
    const vEff = k.stopped ? 0 : Math.min(s.v, 13); const target = vEff * 6 / s.L * 0.6;
    G.w = (G.w || 0) + (target - (G.w || 0)) * Math.min(1, h * 1.5); if (s.run) G.blades.rotation.x -= G.w * h * 6;
    for (const p of G.parts) { p.position.x -= s.v * h * 0.35 * (s.run ? 1 : 0); if (p.position.x < -5) p.position.x = 5; }
    G.pMat.opacity = 0.25 + Math.min(0.6, s.v / 25);
    G.t = (G.t || 0) + h; if (G.t > 0.1) { G.t = 0; G.hist.push(k.out); if (G.hist.length > 120) G.hist.shift(); } }
  side(x, W, H) { const G = this.G, k = this.pw(); x.clearRect(0, 0, W, H); if (!G) return;
    const max = Math.max(1, k.rated) * 1.15, b = H - 22; x.strokeStyle = '#C9D3E0'; x.beginPath(); x.moveTo(6, b + 0.5); x.lineTo(W - 6, b + 0.5); x.stroke();
    x.strokeStyle = '#D03231'; x.lineWidth = 2; x.beginPath(); G.hist.forEach((v, i) => { const px = 6 + (W - 12) * i / 119, py = b - (v / max) * (b - 14); i ? x.lineTo(px, py) : x.moveTo(px, py); }); x.stroke(); x.lineWidth = 1;
    x.fillStyle = '#5A6A82'; x.font = '600 11px Montserrat, sans-serif'; x.textAlign = 'right'; x.fillText('last 12 s', W - 8, H - 6); }
  fmtW(p) { return p >= 1e6 ? (p / 1e6).toFixed(2) + ' MW' : p >= 1e3 ? (p / 1e3).toFixed(1) + ' kW' : p.toFixed(0) + ' W'; }
  vals(s) { const k = this.pw();
    return {
      statHead: s.v < 3 ? 'Too little wind: the turbine does not turn' : s.v > 25 ? 'Storm: the turbine is stopped to protect it' : s.v > 13 ? 'Above rated speed: the blades are angled to limit the power' : 'Double the wind speed and the power goes up 8 times',
      statLine: 'Kinetic energy store of the moving air → kinetic energy of the blades → electrical energy from the generator. The power in the wind depends on v³, so wind speed matters far more than anything else.',
      btns: [],
      toggles: [],
      sliders: [
        { k: 'v', label: 'Wind speed v', min: 0, max: 28, step: 1, show: s.v + ' m/s' },
        { k: 'L', label: 'Blade length', min: 20, max: 80, step: 5, show: s.L + ' m' },
        { k: 'eff', label: 'Efficiency', min: 20, max: 59, step: 1, show: s.eff + ' %' }
      ],
      readouts: [
        { label: 'Swept area A = πL²', value: Math.round(k.A).toLocaleString() + ' m²' },
        { label: 'Power in the wind ½ρAv³', value: this.fmtW(k.Pw), note: 'ρ of air = 1.2 kg/m³' },
        { label: 'Electrical power out', value: this.fmtW(k.out), note: k.stopped ? 'turbine stopped' : (s.v > 13 ? 'held at the rated power' : s.eff + '% of the wind power'), hl: true },
        { label: 'Energy in 1 hour', value: (k.out * 3600 / 3.6e6).toFixed(0) + ' kWh', note: 'E = P t' }
      ],
      foot: 'No turbine can capture more than 59% of the wind\'s power, because the air must keep moving to get out of the way. Wind is renewable but unreliable: no wind, no electricity. Blades turn more slowly here than real so you can follow them.'
    };
  }
'''

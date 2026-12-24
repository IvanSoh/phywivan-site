PREFIX = 'sh3d'
TITLE = 'Measuring specific heat capacity'
ARIA = 'A metal block with an electric heater and a thermometer in it; the thermometer reading rises as energy is supplied'
CAM = ((2.8, 2.9, 6.6), (0, 1.15, 0))
SIDE = 'Temperature against time'
SIDE_W, SIDE_H = 290, 170
STATE = "{ mat: 'alu', P: 50, m: 1, lag: true, run: true }"
METHODS = r'''
  mats() { return { alu: ['Aluminium', 900, '#C3CBD5'], cu: ['Copper', 385, '#C77B4A'], fe: ['Iron', 450, '#7E8894'] }; }
  // Heater runs for 10 minutes, shown 30 times faster. Losses to the room: 0.05 W/K insulated, 0.6 W/K bare.
  setup(G, T) { const c = this.C(); this.live = true; const bench = new T.Mesh(new T.BoxGeometry(5.4, 0.1, 3), this.std('#DCE4EE', 0.9)); bench.position.y = -0.05; G.scene.add(bench);
    G.bm = this.std('#C3CBD5', 0.35, 0.35); G.blk = new T.Mesh(new T.CylinderGeometry(0.75, 0.75, 1.5, 48), G.bm); G.scene.add(G.blk);
    G.lagm = new T.Mesh(new T.CylinderGeometry(0.93, 0.93, 1.45, 48, 1, true, 0.4, 5.0), new T.MeshStandardMaterial({ color: '#F1D9A7', roughness: 1, side: 2 })); G.scene.add(G.lagm);
    G.htr = new T.Mesh(new T.CylinderGeometry(0.11, 0.11, 1.3, 20), this.std('#D03231', 0.5)); G.scene.add(G.htr);
    G.wires = [-0.05, 0.05].map(d => { const cv = new T.CatmullRomCurve3([new T.Vector3(-0.3 + d, 2.0, 0), new T.Vector3(-0.6 + d, 2.6, 0.1), new T.Vector3(-1.5, 1.9 + d, 0.3), new T.Vector3(-1.95, 0.75 + d, 0.3)]); const m = new T.Mesh(new T.TubeGeometry(cv, 40, 0.025, 8), this.std(d < 0 ? '#D03231' : '#1C2A3E', 0.6)); G.scene.add(m); return m; });
    const psu = new T.Mesh(new T.BoxGeometry(0.8, 0.7, 0.6), this.std('#34588B', 0.6)); psu.position.set(-2.1, 0.35, 0.2); G.scene.add(psu); const pl = this.label('power supply', c.dark, 0.16); pl.position.set(-2.1, 0.95, 0.5); G.scene.add(pl);
    const gl = new T.Mesh(new T.CylinderGeometry(0.06, 0.06, 2.0, 16), new T.MeshStandardMaterial({ color: '#DCEBFA', transparent: true, opacity: 0.45, depthWrite: false })); gl.position.set(0.32, 1.95, 0); G.scene.add(gl);
    G.hg = new T.Mesh(new T.CylinderGeometry(0.03, 0.03, 1, 12), new T.MeshBasicMaterial({ color: '#D03231' })); G.scene.add(G.hg); G.tl = this.label('', '#D03231', 0.22); G.scene.add(G.tl); this.reset(); }
  reset() { const G = this.G; if (!G) return; const s = this.state, k = Math.cbrt(s.m); G.t = 0; G.Tm = 20; G.pts = [[0, 20]]; G.blk.scale.set(k * 0.95, k * 0.95, k * 0.95); const h = 1.5 * k * 0.95; G.top = h; G.blk.position.y = h / 2; G.lagm.scale.copy(G.blk.scale); G.lagm.position.y = h / 2; G.htr.position.set(-0.3, h - 0.05 + 0.1, 0); G.bm.color.set(this.mats()[s.mat][2]); }
  tick(dt, G, T) { const s = this.state, c = this.mats()[s.mat][1]; if (s.run && G.t < 600) { const h = Math.min(dt * 30, 600 - G.t), k = s.lag ? 0.05 : 0.6; G.Tm += (s.P - k * (G.Tm - 20)) * h / (s.m * c); G.t += h; const l = G.pts[G.pts.length - 1]; if (G.t - l[0] > 6 || G.t >= 600) G.pts.push([G.t, G.Tm]); }
    G.lagm.visible = !!s.lag; const f = Math.min(1, (G.Tm - 20) / 120); G.bm.emissive.setRGB(0.35 * f, 0.06 * f, 0); const hh = 0.2 + 1.55 * (G.Tm - 0) / 190; G.hg.scale.y = hh; G.hg.position.set(0.32, 1.0 + hh / 2, 0); G.htr.material.emissive.setRGB(s.run && G.t < 600 ? 0.4 : 0, 0, 0);
    const tx = G.Tm.toFixed(1) + ' °C'; if (this.P.tx !== tx) { this.P.tx = tx; this.relabel(G.tl, tx, '#D03231', 0.22); } G.tl.position.set(1.0, 1.85, 0.3); }
  changed(ps, s) { if (['mat', 'P', 'm', 'lag'].some(k => ps[k] !== s[k])) this.reset(); }
  side(x, W, H) { const c = this.C(), G = this.G, s = this.state, l = 34, r = W - 10, top = 18, bot = H - 24, cc = this.mats()[s.mat][1], id = 20 + s.P * 600 / (s.m * cc), Tm = Math.max(60, Math.ceil(id / 20) * 20), X = t => l + (r - l) * t / 600, Y = v => bot - (bot - top) * v / Tm;
    x.font = '600 11px sans-serif'; x.fillStyle = c.sub; x.textAlign = 'left'; x.fillText('temperature / °C', 2, 11); x.textAlign = 'right'; x.fillText('time / min', r, H - 3); x.strokeStyle = '#C9D3E0'; x.beginPath(); x.moveTo(l, top); x.lineTo(l, bot); x.lineTo(r, bot); x.stroke();
    [20, Math.round(Tm / 2), Tm].forEach(v => x.fillText(v, l - 5, Y(v) + 4)); x.textAlign = 'center'; [2, 4, 6, 8].forEach(m => x.fillText(m, X(m * 60), bot + 13));
    x.setLineDash([4, 4]); x.strokeStyle = c.pale; x.beginPath(); x.moveTo(X(0), Y(20)); x.lineTo(X(600), Y(id)); x.stroke(); x.setLineDash([]); x.strokeStyle = c.red; x.lineWidth = 2.2; x.beginPath(); G.pts.concat([[G.t, G.Tm]]).forEach((p, i) => i ? x.lineTo(X(p[0]), Y(p[1])) : x.moveTo(X(p[0]), Y(p[1]))); x.stroke(); x.lineWidth = 1; x.fillStyle = c.pale; x.textAlign = 'left'; x.fillText('dashed: no energy lost', l + 8, top + 10); }
  vals(s) { const G = this.G, M = this.mats()[s.mat], t = G ? G.t : 0, Tm = G ? G.Tm : 20, E = s.P * t, dT = Tm - 20, cc = dT > 0.5 ? E / (s.m * dT) : 0; return {
      statHead: t >= 600 ? 'Heater off after 10 minutes: work out c' : 'Energy in = power × time', statLine: s.lag ? 'The insulation keeps most of the energy in the block, so the measured value of c is close to the true one.' : 'With no insulation, energy escapes to the room. The block warms less, so the measured value of c comes out too high.',
      btns: Object.keys(this.mats()).map(k => ({ label: this.mats()[k][0], on: s.mat === k, pick: () => this.setState({ mat: k }) })).concat([{ label: 'Start again', pick: () => { this.reset(); this.setState({ run: true }); } }]),
      toggles: [{ label: 'Insulation on', k: 'lag' }], sliders: [{ k: 'P', label: 'Heater power', min: 20, max: 60, step: 5, show: s.P + ' W' }, { k: 'm', label: 'Mass of the block', min: 0.6, max: 1.6, step: 0.1, show: s.m.toFixed(1) + ' kg' }],
      readouts: [{ label: 'Time', value: Math.floor(t / 60) + ' min ' + Math.floor(t % 60) + ' s', note: 'shown 30 × faster' }, { label: 'Energy supplied E = Pt', value: (E / 1000).toFixed(1) + ' kJ', note: s.P + ' W × ' + t.toFixed(0) + ' s' }, { label: 'Temperature rise Δθ', value: dT.toFixed(1) + ' °C', note: 'from 20 °C' }, { label: 'Measured c = E ÷ (mΔθ)', value: cc ? cc.toFixed(0) + ' J/(kg °C)' : '–', note: 'true value for ' + M[0].toLowerCase() + ': ' + M[1], hl: true }],
      foot: 'The simulation warms the whole block evenly. In a real experiment the temperature keeps rising for a short time after the heater is switched off, so you record the highest temperature reached.' }; }
'''

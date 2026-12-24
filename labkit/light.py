PREFIX = 'li3d'
TITLE = 'Semicircular block: refraction and total internal reflection'
ARIA = 'A laser ray enters a semicircular block through its curved side and meets the flat face at the centre; it refracts out or reflects totally, depending on the angle'
CAM = ((0, 7.2, 3.6), (0, 0, 0.5))
DARK = True
STATE = "{ mat: 'glass', ang: 30 }"
METHODS = r'''
  mats() { return { glass: ['Glass', 1.50, '#9FC4E8'], water: ['Water', 1.33, '#5B9BD5'], perspex: ['Perspex', 1.49, '#C7D8EE'], diamond: ['Diamond', 2.42, '#E8F1FF'] }; }
  // Block: flat face along the x-axis through the origin, curved side in z > 0. Ray enters along a radius, so it does not bend at the curved side.
  setup(G, T) {
    const c = this.C(); this.live = false;
    const table = new T.Mesh(new T.BoxGeometry(8, 0.05, 6), this.std('#1A2433', 0.95)); table.position.y = -0.2; G.scene.add(table);
    G.R = 1.6;
    const shape = new T.Shape(); shape.moveTo(-G.R, 0); shape.absarc(0, 0, G.R, Math.PI, 0, true); shape.lineTo(-G.R, 0);
    const geo = new T.ExtrudeGeometry(shape, { depth: 0.35, bevelEnabled: false, curveSegments: 64 }); geo.rotateX(Math.PI / 2); geo.translate(0, 0.175, 0);
    G.blockMat = new T.MeshPhysicalMaterial({ color: '#9FC4E8', transparent: true, opacity: 0.28, roughness: 0.05, depthWrite: false });
    G.block = new T.Mesh(geo, G.blockMat); G.scene.add(G.block);
    G.edge = new T.LineSegments(new T.EdgesGeometry(geo, 30), new T.LineBasicMaterial({ color: '#BFD6F2', transparent: true, opacity: 0.6 })); G.scene.add(G.edge);
    const nrm = new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(0, 0.02, -2.6), new T.Vector3(0, 0.02, 2.6)]), new T.LineDashedMaterial({ color: '#8FA3BF', dashSize: 0.1, gapSize: 0.08 })); nrm.computeLineDistances(); G.scene.add(nrm);
    G.nl = this.label('normal', '#8FA3BF', 0.15); G.nl.position.set(0.35, 0.1, -2.2); G.scene.add(G.nl);
    G.laser = new T.Mesh(new T.CylinderGeometry(0.09, 0.09, 0.5, 20), this.std('#2A2F38', 0.5, 0.4)); G.laser.rotation.x = Math.PI / 2; G.scene.add(G.laser);
    const beam = col => { const m = new T.Mesh(new T.CylinderGeometry(0.022, 0.022, 1, 10), new T.MeshBasicMaterial({ color: col, transparent: true })); G.scene.add(m); return m; };
    G.bIn = beam('#FF3B3B'); G.bOut = beam('#FF3B3B'); G.bRef = beam('#FF3B3B');
    G.l1 = this.label('', '#FFD9D9', 0.17); G.l2 = this.label('', '#FFD9D9', 0.17); G.scene.add(G.l1); G.scene.add(G.l2);
    this.place();
  }
  seg(m, a, b, op) { const T = window.THREE, d = new T.Vector3().subVectors(b, a), L = d.length(); m.position.copy(a).addScaledVector(d, 0.5); m.scale.set(1, L, 1); m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize()); m.material.opacity = op; m.visible = op > 0.01; }
  calc() { const s = this.state, n = this.mats()[s.mat][1], i = s.ang * Math.PI / 180, sr = n * Math.sin(i), crit = Math.asin(1 / n) * 180 / Math.PI;
    const tir = sr >= 1, r = tir ? null : Math.asin(sr);
    // share of light reflected (Fresnel, unpolarised), for the strength of the weak reflected ray
    let R = 1; if (!tir) { const ci = Math.cos(i), cr = Math.cos(r), rs = (n * ci - cr) / (n * ci + cr), rp = (n * cr - ci) / (n * cr + ci); R = (rs * rs + rp * rp) / 2; }
    return { n, i, r, tir, crit, R }; }
  place() { const G = this.G; if (!G) return; const T = window.THREE, k = this.calc(), y = 0, Rl = G.R;
    // incoming ray comes from inside the block side (z > 0) at angle i to the normal
    const dir = new T.Vector3(Math.sin(k.i), 0, Math.cos(k.i)); // from the centre out to the source
    const src = dir.clone().multiplyScalar(Rl + 0.9).setY(y), enter = dir.clone().multiplyScalar(Rl).setY(y), O = new T.Vector3(0, y, 0);
    G.laser.position.copy(dir.clone().multiplyScalar(Rl + 1.15)).setY(y); G.laser.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), dir.clone().negate()); G.laser.rotateX(0);
    this.seg(G.bIn, src, O, 1);
    const refl = new T.Vector3(-Math.sin(k.i), 0, Math.cos(k.i)).multiplyScalar(Rl).setY(y); this.seg(G.bRef, O, refl.clone().add(new T.Vector3(-Math.sin(k.i), 0, Math.cos(k.i)).multiplyScalar(1.2)), k.tir ? 1 : Math.max(0.12, Math.min(1, k.R * 3)));
    if (k.tir) this.seg(G.bOut, O, O, 0); else { const out = new T.Vector3(-Math.sin(k.r), 0, -Math.cos(k.r)).multiplyScalar(2.6).setY(y); this.seg(G.bOut, O, out, 1); }
    this.relabel(G.l1, 'i = ' + this.state.ang + '°', '#FFD9D9', 0.17); G.l1.position.set(0.55 * Math.sin(k.i / 2) + 0.15, 0.4, 0.7);
    this.relabel(G.l2, k.tir ? 'total internal reflection' : 'r = ' + (k.r * 180 / Math.PI).toFixed(1) + '°', '#FFD9D9', 0.17); G.l2.position.set(k.tir ? -1.3 : -0.6 * Math.sin(k.r) - 0.3, 0.4, k.tir ? 1.4 : -0.9);
    G.blockMat.color.set(this.mats()[this.state.mat][2]); }
  tick(dt, G, T) {}
  changed(ps, s) { if (ps.mat !== s.mat || ps.ang !== s.ang) this.place(); }
  vals(s) { const k = this.calc(), M = this.mats()[s.mat];
    return {
      statHead: k.tir ? 'Total internal reflection: no light leaves the flat face' : (s.ang === 0 ? 'Along the normal the ray passes straight through' : 'The ray refracts away from the normal as it leaves'),
      statLine: k.tir ? 'The angle of incidence (' + s.ang + '°) is greater than the critical angle (' + k.crit.toFixed(1) + '°), so all the light reflects back into the ' + M[0].toLowerCase() + '.' : 'Going from the ' + M[0].toLowerCase() + ' into air the ray speeds up and bends away from the normal. A weak reflected ray is always there too.',
      btns: Object.keys(this.mats()).map(key => ({ label: this.mats()[key][0], on: s.mat === key, pick: () => this.setState({ mat: key }) })),
      toggles: [],
      sliders: [{ k: 'ang', label: 'Angle of incidence i (inside the block)', min: 0, max: 80, step: 1, show: s.ang + '°' }],
      readouts: [
        { label: 'Refractive index n', value: k.n.toFixed(2), note: M[0] },
        { label: 'Angle of refraction r', value: k.tir ? 'none' : (k.r * 180 / Math.PI).toFixed(1) + '°', note: 'n sin i = sin r' },
        { label: 'Critical angle c', value: k.crit.toFixed(1) + '°', note: 'sin c = 1 ÷ n', hl: true },
        { label: 'Light reflected', value: (k.R * 100).toFixed(0) + ' %', note: k.tir ? 'all of it' : 'the rest refracts out' }
      ],
      foot: 'The ray aims at the centre of the flat face, so it crosses the curved surface along a radius and does not bend there. Find the critical angle by turning the slider until the refracted ray skims along the flat face at 90°. Optical fibres and prism periscopes use total internal reflection.'
    };
  }
'''

PREFIX = 'wv3d'
TITLE = 'Ripple tank: wavelength and diffraction'
ARIA = 'A ripple tank: a vibrating bar makes straight waves that pass through a gap in a barrier and spread out'
CAM = ((0, 8.2, 7.0), (0, -0.3, 0.6))
STATE = "{ f: 5, gap: 3, barrier: true, run: true }"
METHODS = r'''
  // Tank 6 m x 6 m in scene units; shown as 30 cm x 30 cm, so 1 unit = 5 cm. Wave speed 20 cm/s = 4 units/s.
  setup(G, T) {
    const c = this.C(); this.live = true; G.N = 110; G.S = 6; G.v = 4; G.t = 0;
    const geo = new T.PlaneGeometry(G.S, G.S, G.N, G.N); geo.rotateX(-Math.PI / 2); G.geo = geo;
    G.water = new T.Mesh(geo, new T.MeshStandardMaterial({ color: '#5B9BD5', roughness: 0.25, metalness: 0.05, flatShading: false })); G.scene.add(G.water);
    const rim = new T.LineSegments(new T.EdgesGeometry(new T.BoxGeometry(G.S, 0.5, G.S)), new T.LineBasicMaterial({ color: c.light })); rim.position.y = -0.1; G.scene.add(rim);
    const floor = new T.Mesh(new T.BoxGeometry(G.S, 0.04, G.S), this.std('#DCE4EE', 0.9)); floor.position.y = -0.36; G.scene.add(floor);
    G.dipper = new T.Mesh(new T.BoxGeometry(G.S - 0.2, 0.14, 0.12), this.std(c.dark, 0.5)); G.dipper.position.set(0, 0.05, -2.8); G.scene.add(G.dipper);
    G.bL = new T.Mesh(new T.BoxGeometry(1, 0.3, 0.1), this.std('#1C2A3E', 0.6)); G.bR = G.bL.clone(); G.scene.add(G.bL); G.scene.add(G.bR);
    G.lam = this.label('', c.dark, 0.17); G.scene.add(G.lam);
    G.bar = new T.Mesh(new T.BoxGeometry(1, 0.02, 0.02), new T.MeshBasicMaterial({ color: '#D03231' })); G.scene.add(G.bar);
    this.layout();
  }
  lambda() { return this.G.v / this.state.f; } // in units
  layout() { const G = this.G, s = this.state; if (!G) return; const g = s.gap * 0.2, half = G.S / 2; // gap in units (slider in cm, 1 unit = 5 cm)
    const wl = (half - g / 2); G.bL.scale.x = wl; G.bR.scale.x = wl; G.bL.position.set(-(g / 2 + wl / 2), 0.05, 0); G.bR.position.set(g / 2 + wl / 2, 0.05, 0);
    G.bL.visible = G.bR.visible = s.barrier; G.g = g;
    const n = Math.min(44, Math.max(6, Math.ceil(g / (this.lambda() / 3)))); G.src = []; for (let k = 0; k < n; k++) G.src.push(-g / 2 + g * (k + 0.5) / n); G.dx = g / n; G.gain = Math.min(3.5, Math.max(1, 2.4 * Math.sqrt(this.lambda() / g)));
    const lam = this.lambda(); G.bar.scale.x = lam; G.bar.position.set(1.8, 0.32, -1.6 - lam / 2 + 0.0); G.bar.rotation.y = Math.PI / 2;
    this.relabel(G.lam, 'λ = ' + (lam * 5).toFixed(1) + ' cm', '#D03231', 0.17); G.lam.position.set(2.35, 0.5, -1.6 - lam / 2); }
  tick(dt, G, T) {
    const s = this.state; if (s.run) G.t += Math.min(dt, 0.05) * 0.3;
    const pos = G.geo.attributes.position, k = 2 * Math.PI / this.lambda(), w = k * G.v, A = 0.07, z0 = -2.8, t = G.t, front = z0 + G.v * t;
    const n = G.src.length;
    for (let i = 0; i < pos.count; i++) { const x = pos.getX(i), z = pos.getZ(i); let y = 0;
      if (z < front) {
        if (!s.barrier || z <= 0) y = z < z0 ? 0 : A * Math.sin(k * (z - z0) - w * t);
        else { // Huygens: wavelets from points across the gap
          let sum = 0; const lam = 2 * Math.PI / k; for (let j = 0; j < n; j++) { const dx = x - G.src[j], r = Math.sqrt(dx * dx + z * z) + 1e-3; sum += (0.5 + 0.5 * z / r) * Math.sin(k * (r - z0) - w * t - Math.PI / 4) / Math.sqrt(lam * Math.max(r, lam)); }
          y = A * Math.min(1.6, Math.max(-1.6, sum * G.dx * G.gain)) * Math.min(1, (front - z) / 0.4 + 0.3);
        }
      }
      pos.setY(i, y); }
    pos.needsUpdate = true; G.geo.computeVertexNormals();
    G.dipper.position.y = 0.05 - 0.04 * Math.sin(w * t);
  }
  changed(ps, s) { if (ps.f !== s.f || ps.gap !== s.gap || ps.barrier !== s.barrier) this.layout(); }
  vals(s) { const lam = 20 / s.f, ratio = s.gap / lam;
    return {
      statHead: !s.barrier ? 'Straight waves: v = f λ' : (ratio <= 1.5 ? 'Gap about the size of the wavelength: strong diffraction' : 'Gap much wider than the wavelength: little diffraction'),
      statLine: !s.barrier ? 'Raise the frequency and the wavelength gets shorter, because the speed in this depth of water stays the same.' : 'The waves spread out after the gap. The spreading is greatest when the gap width is close to the wavelength. Wavelength, frequency and speed do not change through the gap.',
      btns: [],
      toggles: [{ label: 'Barrier with a gap', k: 'barrier' }],
      sliders: [{ k: 'f', label: 'Frequency f', min: 2, max: 10, step: 0.5, show: s.f.toFixed(1) + ' Hz' }, { k: 'gap', label: 'Gap width', min: 1, max: 20, step: 0.5, show: s.gap.toFixed(1) + ' cm' }],
      readouts: [
        { label: 'Wave speed v', value: '20 cm/s', note: 'set by the water depth' },
        { label: 'Wavelength λ = v ÷ f', value: lam.toFixed(1) + ' cm', note: 'red bar on the water', hl: true },
        { label: 'Gap ÷ wavelength', value: ratio.toFixed(2), note: ratio <= 1.5 ? 'strong spreading' : 'mostly straight through' },
        { label: 'Period T = 1 ÷ f', value: (1 / s.f).toFixed(2) + ' s' }
      ],
      foot: 'Tank shown as 30 cm across. The wave crests act like lenses in a real ripple tank and show as bright lines on the screen below. Motion is slowed down so the waves can be followed, and beyond a narrow gap the ripples are drawn taller than they really are so the spreading is easy to see.'
    };
  }
'''

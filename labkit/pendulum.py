PREFIX = 'pe3d'
TITLE = 'Timing a pendulum'
ARIA = 'A pendulum swings from a clamp stand while a stopwatch times a chosen number of complete swings'
CAM = ((1.2, 2.2, 8.2), (0, 1.75, 0))
STATE = "{ L: 1.0, n: 10, fast: false, res: null, run: true }"
METHODS = r'''
  // 1 scene unit = 0.5 m. Small swings, so T = 2*pi*sqrt(L/g) with g = 9.8.
  per() { return 2 * Math.PI * Math.sqrt(this.state.L / 9.8); }
  setup(G, T) {
    const c = this.C(); this.live = true; G.t = 0; G.py = 3.55; this.P.timing = false;
    const base = new T.Mesh(new T.BoxGeometry(3.4, 0.1, 1.4), this.std('#CBD5E2', 0.8)); base.position.set(-0.4, 0.05, 0); G.scene.add(base);
    const rod = new T.Mesh(new T.CylinderGeometry(0.05, 0.05, 3.8, 16), this.std('#7E8A99', 0.4, 0.4)); rod.position.set(-1.7, 1.95, 0); G.scene.add(rod);
    const arm = new T.Mesh(new T.CylinderGeometry(0.04, 0.04, 1.8, 16), this.std('#7E8A99', 0.4, 0.4)); arm.rotation.z = Math.PI / 2; arm.position.set(-0.85, G.py, 0); G.scene.add(arm);
    G.sw = new T.Group(); G.sw.position.y = G.py; G.scene.add(G.sw);
    G.str = new T.Mesh(new T.CylinderGeometry(0.012, 0.012, 1, 8), this.std(c.dark, 0.7)); G.sw.add(G.str);
    G.bob = new T.Mesh(new T.SphereGeometry(0.16, 32, 20), this.std('#D03231', 0.35)); G.sw.add(G.bob);
    const mk = new T.Line(new T.BufferGeometry().setFromPoints([new T.Vector3(0, 0.15, 0), new T.Vector3(0, G.py, 0)]), new T.LineDashedMaterial({ color: c.light, dashSize: 0.08, gapSize: 0.07 })); mk.computeLineDistances(); G.scene.add(mk);
    G.ll = this.label('', c.dark, 0.18); G.scene.add(G.ll); this.place();
  }
  place() { const G = this.G; if (!G) return; const l = this.state.L * 2; G.str.scale.y = l; G.str.position.y = -l / 2; G.bob.position.y = -l; this.relabel(G.ll, 'L = ' + this.state.L.toFixed(2) + ' m', this.C().dark, 0.18); G.ll.position.set(1.0, G.py - l / 2, 0); }
  tick(dt, G, T) {
    const s = this.state, p = this.P; if (s.run) { G.t += dt * (s.fast ? 4 : 1); }
    const Tp = this.per(); G.sw.rotation.z = 0.16 * Math.cos(2 * Math.PI * G.t / Tp);
    if (p.timing) { p.el = G.t - p.t0; if (p.el >= s.n * Tp) { p.timing = false; const err = (Math.random() < 0.5 ? -1 : 1) * (0.08 + Math.random() * 0.14); p.el = s.n * Tp + err; this.setState({ res: { t: p.el, n: s.n, L: s.L } }); } }
  }
  start() { const G = this.G; if (!G) return; G.t = 0; this.P.t0 = 0; this.P.el = 0; this.P.timing = true; this.setState({ res: null, run: true }); }
  changed(ps, s) { if (ps.L !== s.L) this.place(); if (ps.L !== s.L || ps.n !== s.n) { this.P.timing = false; if (s.res) this.setState({ res: null }); } }
  vals(s) { const p = this.P || {}, Tp = this.per(), r = s.res, el = p.timing ? p.el : r ? r.t : 0, cnt = p.timing ? Math.floor(p.el / Tp) : r ? r.n : 0;
    return {
      statHead: p.timing ? 'Timing: swing ' + Math.min(s.n, cnt + 1) + ' of ' + s.n : r ? 'Period = ' + r.t.toFixed(2) + ' ÷ ' + r.n + ' = ' + (r.t / r.n).toFixed(2) + ' s' : 'Time many swings, then divide',
      statLine: r ? (r.n < 5 ? 'Your reaction time is a big part of such a short reading. Try 10 or 20 swings.' : 'The reaction-time error is shared between ' + r.n + ' swings, so the period is much closer to the true value.') : 'One swing means there and back again. Press Start the stopwatch to time ' + s.n + (s.n === 1 ? ' swing.' : ' swings.'),
      btns: [{ label: p.timing ? 'Timing…' : 'Start the stopwatch', on: !!p.timing, pick: () => this.start() }],
      toggles: [{ label: 'Speed up × 4', k: 'fast' }],
      sliders: [{ k: 'L', label: 'Length of the pendulum', min: 0.2, max: 1.5, step: 0.05, show: s.L.toFixed(2) + ' m' }, { k: 'n', label: 'Number of swings timed', min: 1, max: 20, step: 1, show: String(s.n) }],
      readouts: [
        { label: 'Stopwatch', value: el.toFixed(2) + ' s', note: cnt + ' complete swings' },
        { label: 'Measured period', value: r ? (r.t / r.n).toFixed(2) + ' s' : '–', note: r ? r.t.toFixed(2) + ' s ÷ ' + r.n : 'time ÷ number of swings', hl: true },
        { label: 'True period', value: r ? Tp.toFixed(2) + ' s' : 'measure first', note: r ? 'difference ' + Math.abs(r.t / r.n - Tp).toFixed(3) + ' s' : 'shown after you time it' }
      ],
      foot: 'The stopwatch adds a random reaction-time error of about 0.1 to 0.2 s, like a real person. The bob is timed from the end of its swing here; in a real practical, time it as it passes a fiducial mark at the centre, where it moves fastest.'
    };
  }
'''

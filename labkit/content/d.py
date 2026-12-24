from c import ad,E,M,X
ad('15.3',slug='ideal-gases',title='Ideal gases: pressure from moving particles',ch='thermal',sim='ideal-gas',
 summary='Squeeze and heat a box of gas and link its pressure to the speed of the particles inside.',
 seeing='Each particle that hits a wall has its momentum reversed, so the wall feels a tiny force. Billions of hits each second add up to a steady pressure. Heating the gas makes the particles faster. Shrinking the box makes the hits more frequent. Both raise the pressure.',
 tr=['Halve the volume at constant temperature. What happens to the pressure?','Double the temperature from 300 K to 600 K. Does the r.m.s. speed double?','Compare helium and argon at the same temperature. Which has more kinetic energy per particle?','Watch pV ÷ T while you change both sliders. What do you notice?'],
 eq=('Calculate the root-mean-square speed of helium atoms at 300 K. The mass of a helium atom is 6.6 × 10⁻²⁷ kg and k = 1.38 × 10⁻²³ J/K.',3,'Paper 4',['½m<c²> = (3/2)kT','<c²> = 3 × 1.38 × 10⁻²³ × 300 ÷ 6.6 × 10⁻²⁷ = 1.88 × 10⁶','r.m.s. speed = 1.4 × 10³ m/s']),
 cm=('Doubling the Celsius temperature doubles the pressure.','The gas laws need kelvin. Going from 20 °C to 40 °C is only 293 K to 313 K, a rise of about 7 %.'),
 q=[(E,'State three assumptions of the kinetic theory of an ideal gas.',3,['Particles are in random motion','The volume of the particles is negligible compared with the volume of the gas','No forces between particles except during elastic collisions']),(E,'Calculate the amount, in mol, of an ideal gas at 1.0 × 10⁵ Pa and 300 K with a volume of 0.050 m³. R = 8.31 J/(K mol).',2,['n = pV ÷ (RT) = 1.0 × 10⁵ × 0.050 ÷ (8.31 × 300)','= 2.0 mol']),
    (M,'Explain, in terms of particles, why the pressure of a gas rises when it is heated at constant volume.',3,['The particles have a greater mean speed','so they hit the walls more often','and each collision has a greater change in momentum, so the force is larger']),
    (X,'The r.m.s. speed of the molecules of a gas is 500 m/s at 300 K. Calculate the r.m.s. speed at 600 K.',2,['r.m.s. speed is proportional to √T','500 × √2 = 710 m/s'])],
 de=[('Ideal gas','A gas that obeys pV ∝ T, where T is the thermodynamic temperature.'),('Mole','The amount of substance containing 6.02 × 10²³ particles.'),('Root-mean-square speed','The square root of the mean of the squares of the speeds of the particles.')],
 eqn=[('pV = nRT = NkT','Equation of state of an ideal gas'),('pV = ⅓Nm<c²>','Kinetic theory'),('Eₖ = (3/2)kT','Mean translational kinetic energy of a particle')],
 faq=[('Why do all gases have the same mean kinetic energy at one temperature?','Because (3/2)kT contains only the temperature. Lighter particles make up for their small mass by moving faster.'),('Why use the mean square speed and not the mean speed?','Pressure and kinetic energy both depend on the square of the speed, so the average of c² is what matters.')],
 rel=['first-law','particle-model','specific-heat-capacity'],
 body='''## The big idea

**pV = nRT** describes the gas from the outside. **pV = ⅓Nm<c²>** describes it from the inside. Put them together and you get **½m<c²> = (3/2)kT**: temperature measures mean kinetic energy.

## Deriving pV = ⅓Nm<c²>

1. One particle hitting a wall: change in momentum = **2mc**.
2. Time between hits on that wall = **2L ÷ c**.
3. Force = mc² ÷ L, so pressure = mc² ÷ L³.
4. Add up N particles and share the motion between **three directions**.

## Exam checklist

- Temperature in **kelvin**, volume in **m³**, pressure in **Pa**.
- r.m.s. speed is proportional to **√T**.
- n is the number of **moles**; N is the number of **particles**.''')
ad('16.2',slug='first-law',title='The first law of thermodynamics',ch='thermal',sim='first-law',
 summary='Heat, cool, squeeze and expand a gas in a cylinder, and keep account of q, W and ΔU at every step.',
 seeing='There are two ways to change the internal energy of a gas: heat it, or do work on it. At fixed volume no work is done, so all the heating raises the internal energy. When the gas expands it does work on the piston, which takes some of that energy away.',
 tr=['Heat at fixed volume, reset, then heat at fixed pressure. Which needs more energy for the same rise in temperature?','Compress with no heating. Why does the temperature rise?','Compress at constant temperature. Where does the energy from the work go?','Go round a loop and come back to the starting point. What is the total change in internal energy?'],
 eq=('A gas is supplied with 500 J of thermal energy and expands at a constant pressure of 1.0 × 10⁵ Pa. Its volume increases by 2.0 × 10⁻³ m³. Calculate the change in internal energy.',3,'Paper 4',['Work done by the gas = pΔV = 1.0 × 10⁵ × 2.0 × 10⁻³ = 200 J','So W, the work done on the gas, is −200 J','ΔU = 500 − 200 = +300 J']),
 cm=('W is always positive.','In ΔU = q + W, W is the work done on the gas. When the gas expands, it does work on its surroundings, so W is negative.'),
 q=[(E,'State what is meant by the internal energy of a system.',2,['The sum of the random distribution of kinetic and potential energies','of its molecules']),(E,'State the first law of thermodynamics in symbols and define each one.',2,['ΔU = q + W','ΔU: increase in internal energy; q: heating of the system; W: work done on the system']),
    (M,'Explain why the internal energy of an ideal gas depends only on its temperature.',2,['There are no forces between the molecules, so no potential energy','The internal energy is all kinetic, and mean kinetic energy is proportional to T']),
    (X,'A gas in an insulated cylinder is compressed quickly. The work done on it is 80 J. State and explain what happens to its temperature.',3,['No heating, so q = 0','ΔU = +80 J, so the internal energy increases','The temperature rises'])],
 de=[('Internal energy','The sum of a random distribution of kinetic and potential energies of the molecules of a system.'),('First law of thermodynamics','The increase in internal energy of a system equals the thermal energy supplied to it plus the work done on it.')],
 eqn=[('ΔU = q + W','First law; W is the work done on the system'),('W = pΔV','Size of the work done when the volume changes at constant pressure')],
 faq=[('How do I decide the sign of W?','Compressed: work is done on the gas, so W is positive. Expands: W is negative.'),('What does the area on a p–V graph mean?','The area under the path is the size of the work done.')],
 rel=['ideal-gases','specific-heat-capacity'],
 body='''## The big idea

**ΔU = q + W.** Energy put in by heating plus energy put in by doing work equals the gain in internal energy.

## Four processes to know

| Process | What is zero | Result |
|---|---|---|
| Constant volume | W = 0 | ΔU = q |
| Constant pressure | nothing | W = −pΔV |
| Constant temperature (ideal gas) | ΔU = 0 | q = −W |
| No heating | q = 0 | ΔU = W |

## Exam checklist

- W is the work done **on** the gas.
- For an ideal gas, **ΔU depends only on ΔT**.
- Over a complete cycle, **ΔU = 0**.''')
ad('17.1',slug='simple-harmonic-motion',title='Simple harmonic motion',ch='circular-oscillations',sim='simple-harmonic',
 summary='Watch a mass on a spring draw its own displacement, velocity and acceleration graphs, then add damping.',
 seeing='The acceleration arrow always points back to the equilibrium position and is biggest at the ends. The velocity is biggest in the middle. On the graphs, acceleration is an upside-down copy of displacement, and velocity is a quarter of a cycle ahead of displacement.',
 tr=['Change the amplitude. Does the period change?','Make the mass four times bigger. What happens to the period?','Pause at the centre and at one end. Compare the kinetic and potential energies.','Try the four kinds of damping. Which stops the mass soonest?'],
 eq=('An object oscillates with simple harmonic motion of amplitude 4.0 cm and period 0.80 s. Calculate its maximum speed and its maximum acceleration.',3,'Paper 4',['ω = 2π ÷ 0.80 = 7.85 rad/s','v₀ = ωx₀ = 7.85 × 0.040 = 0.31 m/s','a₀ = ω²x₀ = 7.85² × 0.040 = 2.5 m/s²']),
 cm=('The acceleration is zero at the ends because the mass stops there.','The velocity is zero at the ends, but the acceleration is at its maximum: the restoring force is greatest where the displacement is greatest.'),
 q=[(E,'Define simple harmonic motion.',2,['Acceleration is proportional to displacement from a fixed point','and is always directed towards that point']),(E,'State the phase difference between displacement and velocity in simple harmonic motion.',1,['π/2 rad (90°)']),
    (M,'For the motion a = −25x, where a is in m/s² and x is in m, calculate the period.',2,['ω² = 25, so ω = 5.0 rad/s','T = 2π ÷ 5.0 = 1.3 s']),
    (X,'A 0.20 kg mass oscillates with angular frequency 10 rad/s and amplitude 0.050 m. Calculate its total energy.',2,['E = ½mω²x₀² = ½ × 0.20 × 10² × 0.050²','= 0.025 J'])],
 de=[('Simple harmonic motion','Oscillation in which the acceleration is proportional to the displacement from a fixed point and in the opposite direction to the displacement.'),('Angular frequency','ω = 2πf = 2π ÷ T. Unit: rad/s.'),('Damping','Loss of energy from an oscillating system because of resistive forces.'),('Resonance','The maximum amplitude of forced oscillations, when the driving frequency equals the natural frequency of the system.')],
 eqn=[('a = −ω²x','Defining equation'),('x = x₀ sin ωt','Displacement, starting from the centre'),('v = ±ω√(x₀² − x²)','Velocity at displacement x'),('E = ½mω²x₀²','Total energy')],
 faq=[('When do I use sine and when cosine?','Use sine if timing starts at the equilibrium position, and cosine if it starts at maximum displacement.'),('What is critical damping good for?','It returns a system to equilibrium in the shortest time without oscillating, which suits car suspension and needle instruments.')],
 rel=['circular-motion','energy-stores','stationary-waves'],
 body='''## The big idea

If the restoring force is **proportional to displacement** and points **back to the centre**, the motion is simple harmonic: **a = −ω²x**.

## What happens where

| | At the centre | At the ends |
|---|---|---|
| Speed | maximum, ωx₀ | zero |
| Acceleration | zero | maximum, ω²x₀ |
| Kinetic energy | maximum | zero |
| Potential energy | minimum | maximum |

## Exam checklist

- The **minus sign** in a = −ω²x shows opposite directions.
- Period does **not** depend on amplitude.
- Set your calculator to **radians**.''')
ad('18.2',slug='electric-deflection',title='Charged particles in a uniform electric field',ch='fields',sim='electric-deflection',
 summary='Fire electrons or protons between two charged plates and control how much the beam bends.',
 seeing='Between the plates the field is the same everywhere, so each particle feels a constant force at right angles to the plates. It speeds up in that direction while its velocity along the plates stays the same. The path is a parabola, just like a ball thrown sideways.',
 tr=['Double the p.d. between the plates. What happens to the deflection?','Raise the accelerating p.d. Why does the beam bend less?','Swap the electron for a proton. Compare the direction and the size of the deflection.','Move the plates closer together. What happens to the field strength?'],
 eq=('Two parallel plates are 2.0 cm apart with a potential difference of 300 V between them. Calculate the field strength and the acceleration of an electron between the plates. e = 1.60 × 10⁻¹⁹ C, mₑ = 9.11 × 10⁻³¹ kg.',4,'Paper 4',['E = V ÷ d = 300 ÷ 0.020','= 1.5 × 10⁴ V/m','a = eE ÷ m = 1.60 × 10⁻¹⁹ × 1.5 × 10⁴ ÷ 9.11 × 10⁻³¹','= 2.6 × 10¹⁵ m/s²']),
 cm=('The force on the electron is greater near the positive plate.','In a uniform field the force is the same everywhere between the plates. Field lines that are parallel and evenly spaced show this.'),
 q=[(E,'Define electric field strength.',1,['Force per unit positive charge']),(E,'State the direction of the force on an electron in an electric field.',1,['Opposite to the direction of the field']),
    (M,'An electron is accelerated from rest through 2000 V. Calculate its final speed.',3,['eV = ½mv²','v = √(2 × 1.60 × 10⁻¹⁹ × 2000 ÷ 9.11 × 10⁻³¹)','= 2.7 × 10⁷ m/s']),
    (X,'A charged oil drop of mass 4.9 × 10⁻¹⁵ kg is held stationary between plates by a vertical field of 1.5 × 10⁵ V/m. Calculate the charge on the drop.',3,['qE = mg','q = 4.9 × 10⁻¹⁵ × 9.81 ÷ 1.5 × 10⁵','= 3.2 × 10⁻¹⁹ C'])],
 de=[('Electric field strength','Force per unit positive charge acting on a stationary point charge. Unit: N/C or V/m.'),('Uniform electric field','A field with the same strength and direction at every point.')],
 eqn=[('E = F ÷ q','Definition of electric field strength'),('E = ΔV ÷ Δd','Uniform field between parallel plates'),('qV = ½mv²','Charge accelerated from rest through a p.d. V')],
 faq=[('Why can gravity be ignored?','For an electron in a typical field, the electric force is more than 10¹⁰ times its weight.'),('How is this like projectile motion?','A constant force acts in one direction only. Replace g with qE ÷ m and the same equations work.')],
 rel=['projectiles','capacitor-discharge'],
 body='''## The big idea

A uniform field gives a **constant force**, **F = qE**. A particle entering at right angles follows a **parabola**.

## Solving a deflection question

1. Field: **E = V ÷ d**.
2. Acceleration: **a = qE ÷ m**.
3. Time between the plates: **t = L ÷ v**.
4. Sideways shift: **y = ½at²**.

## Exam checklist

- Field lines go from **positive to negative**.
- Electrons move **against** the field direction.
- After the plates there is no force, so the path is a **straight line**.''')
ad('19.3',slug='capacitor-discharge',title='Discharging a capacitor',ch='fields',sim='capacitor-discharge',
 summary='Charge a capacitor, let it discharge through a resistor in real time, and measure its time constant.',
 seeing='As charge leaves the plates, the p.d. falls. A smaller p.d. drives a smaller current, so the charge leaves more and more slowly. The result is an exponential decay: in every time constant RC, the p.d. falls to 37 % of its value at the start of that time.',
 tr=['Discharge with the default values and read the p.d. after one time constant.','Double R. What happens to the time constant and to the first current?','Halve the starting p.d. Does the time constant change? What about the energy stored?','How many time constants pass before less than 1 % is left?'],
 eq=('A 220 µF capacitor is charged to 12 V and then discharged through a 47 kΩ resistor. Calculate the time constant and the p.d. after 15 s.',4,'Paper 4',['τ = RC = 47 × 10³ × 220 × 10⁻⁶','= 10.3 s','V = 12 e^(−15 ÷ 10.3)','= 2.8 V']),
 cm=('After one time constant the capacitor has lost 37 % of its charge.','It has 37 % left. It has lost 63 %.'),
 q=[(E,'Define capacitance.',1,['Charge per unit potential difference']),(E,'Calculate the charge on a 470 µF capacitor at 9.0 V.',2,['Q = CV = 470 × 10⁻⁶ × 9.0','= 4.2 × 10⁻³ C']),
    (M,'Capacitors of 3.0 µF and 6.0 µF are connected in series. Calculate their combined capacitance.',2,['1/C = 1/3.0 + 1/6.0','C = 2.0 µF']),
    (X,'A capacitor discharges through a 100 kΩ resistor. The p.d. falls from 10 V to 5.0 V in 6.9 s. Calculate the capacitance.',3,['5.0 = 10 e^(−6.9 ÷ RC), so 6.9 ÷ RC = ln 2','RC = 10 s','C = 10 ÷ 100 × 10³ = 1.0 × 10⁻⁴ F (100 µF)'])],
 de=[('Capacitance','Charge ÷ potential difference. Unit: farad (F).'),('Time constant','RC: the time for the charge, p.d. or current to fall to 1/e (about 37 %) of its original value.')],
 eqn=[('C = Q ÷ V','Definition of capacitance'),('W = ½QV = ½CV²','Energy stored'),('x = x₀ e^(−t ÷ RC)','Discharge, where x is Q, V or I'),('τ = RC','Time constant')],
 faq=[('Why is the energy ½QV and not QV?','The p.d. rises from zero as the capacitor charges, so the average p.d. is only half of the final value.'),('How do capacitors combine?','The opposite way round to resistors: in parallel they add; in series the reciprocals add.')],
 rel=['electric-deflection','rectification','half-life'],
 body='''## The big idea

The current depends on the p.d., and the p.d. depends on the charge that is left. So the rate of discharge falls as the charge falls: **exponential decay**.

## Getting τ from a graph

- Read the time at which V has fallen to **0.37 V₀**, or
- plot **ln V against t**: the gradient is **−1 ÷ RC**.

## Exam checklist

- **RC** is in seconds when R is in Ω and C is in F.
- The same equation works for **Q, V and I**.
- Energy is proportional to **V²**: half the p.d. means a **quarter** of the energy.''')
ad('21.2',slug='rectification',title='Rectification and smoothing',ch='electromagnetism',sim='rectifier',
 summary='Send alternating current through one diode or a bridge of four, then smooth the output with a capacitor.',
 seeing='A diode lets current through one way only. With one diode, half of each cycle is lost. In the bridge, two diodes conduct at a time and the pairs swap every half-cycle, so current always goes the same way through the load. A capacitor fills in the dips.',
 tr=['Follow the dots in each half-cycle of the bridge. Which two diodes conduct?','Add the capacitor and raise its value. What happens to the ripple?','Lower the load resistance. Why does the ripple get worse?','Compare the ripple for half-wave and full-wave with the same R and C.'],
 eq=('Explain how a capacitor connected across the load reduces the ripple in the output of a full-wave rectifier.',3,'Paper 4',['The capacitor charges when the rectified p.d. rises towards its peak','As the input p.d. falls, the capacitor discharges through the load','so the p.d. across the load falls slowly until the next peak']),
 cm=('In a bridge rectifier all four diodes conduct at once.','Only two conduct at any moment. The other two are reverse-biased, and the pairs swap over each half-cycle.'),
 q=[(E,'State what is meant by rectification.',1,['Converting alternating current into direct current']),(E,'An alternating supply has a peak voltage of 325 V. Calculate its r.m.s. voltage.',2,['325 ÷ √2','= 230 V']),
    (M,'The r.m.s. current in a 50 Ω resistor is 2.0 A. Calculate the mean power and the peak current.',3,['P = I²R = 2.0² × 50 = 200 W','Peak current = 2.0 × √2','= 2.8 A']),
    (X,'State and explain the effect on the ripple of increasing the load resistance in a smoothed supply.',2,['The time constant RC increases, so the capacitor discharges more slowly','The ripple is smaller'])],
 de=[('Rectification','The conversion of alternating current or voltage into direct current or voltage.'),('Root-mean-square (r.m.s.) current','The steady direct current that gives the same mean power in a resistor as the alternating current.'),('Smoothing','Reducing the variation in a rectified output, usually with a capacitor in parallel with the load.')],
 eqn=[('I r.m.s. = I₀ ÷ √2','For a sinusoidal current'),('V r.m.s. = V₀ ÷ √2','For a sinusoidal voltage'),('mean P = ½P₀','For a sinusoidal current in a resistor')],
 faq=[('Why not use a huge capacitor?','It would give a very smooth output, but it recharges in short, very large bursts of current that can damage the diodes.'),('Which way do the diodes point in a bridge?','All of them point towards the positive output terminal and away from the negative one.')],
 rel=['iv-characteristics','capacitor-discharge','dc-motor'],
 body='''## The big idea

Diodes make the current **one-way**. A capacitor makes the output **steadier**.

## Half-wave and full-wave

| | Half-wave | Full-wave (bridge) |
|---|---|---|
| Diodes | 1 | 4 |
| Uses | Half of each cycle | The whole cycle |
| Gap between peaks at 50 Hz | 20 ms | 10 ms |

## Exam checklist

- The capacitor goes **in parallel** with the load.
- Smaller ripple: **larger C** or **larger R**.
- r.m.s. = peak ÷ **√2**, for sine waves only.''')
ad('22.2',slug='photoelectric-effect',title='The photoelectric effect',ch='quantum',sim='photoelectric',
 summary='Shine light of different frequencies on three metals and find out why brighter light is not always enough.',
 seeing='Light arrives in packets called photons, each with energy hf. An electron can escape only if a single photon gives it at least the work function. Below the threshold frequency nothing happens, however bright the light. Above it, any extra energy becomes kinetic energy.',
 tr=['Choose zinc and use visible light. Raise the number of photons to the maximum. Do any electrons leave?','For calcium, find the lowest frequency that releases electrons.','Above the threshold, change only the number of photons. Does the maximum kinetic energy change?','Compare the graphs for the three metals. What stays the same?'],
 eq=('Light of frequency 1.2 × 10¹⁵ Hz falls on a metal with a work function of 3.7 × 10⁻¹⁹ J. Calculate the maximum kinetic energy of the photoelectrons. h = 6.63 × 10⁻³⁴ J s.',2,'Paper 4',['hf = 6.63 × 10⁻³⁴ × 1.2 × 10¹⁵ = 7.96 × 10⁻¹⁹ J','KEmax = 7.96 × 10⁻¹⁹ − 3.7 × 10⁻¹⁹ = 4.3 × 10⁻¹⁹ J']),
 cm=('Brighter light gives faster electrons.','Brighter light of the same frequency means more photons each second, so more electrons. Each photon still has the same energy, so the maximum speed does not change.'),
 q=[(E,'State what is meant by a photon.',1,['A quantum (discrete packet) of electromagnetic energy']),(E,'Define work function energy.',1,['The minimum energy needed to remove an electron from the surface of a metal']),
    (M,'Calculate the energy, in eV, of a photon of wavelength 450 nm. h = 6.63 × 10⁻³⁴ J s, c = 3.00 × 10⁸ m/s.',3,['E = hc ÷ λ = 6.63 × 10⁻³⁴ × 3.00 × 10⁸ ÷ 450 × 10⁻⁹','= 4.42 × 10⁻¹⁹ J','÷ 1.60 × 10⁻¹⁹ = 2.8 eV']),
    (X,'State two observations of the photoelectric effect that the wave model of light cannot explain.',2,['There is a threshold frequency below which no electrons are emitted, whatever the intensity','Maximum kinetic energy depends on frequency and not on intensity (or: emission is instantaneous even at low intensity)'])],
 de=[('Photon','A quantum of electromagnetic energy.'),('Work function energy','The minimum energy needed to remove an electron from the surface of a metal.'),('Threshold frequency','The minimum frequency of radiation that causes emission of electrons from a surface.')],
 eqn=[('E = hf = hc ÷ λ','Energy of a photon'),('hf = Φ + ½mv²max','Photoelectric equation'),('Φ = hf₀','Work function and threshold frequency')],
 faq=[('Why do electrons come out with different speeds?','Electrons at the surface need only the work function to escape. Those from deeper down lose more energy on the way out.'),('What is the gradient of KEmax against f?','The Planck constant h, for every metal. Only the intercept, −Φ, changes.')],
 rel=['electromagnetic-spectrum','nuclear-atom'],
 body='''## The big idea

**One photon, one electron.** If hf is at least Φ, the electron escapes and keeps the rest as kinetic energy: **hf = Φ + ½mv²max**.

## Frequency and intensity do different jobs

| Change (above the threshold) | Electrons per second | Maximum kinetic energy |
|---|---|---|
| Higher intensity, same frequency | More | Same |
| Higher frequency, same intensity | Fewer photons arrive | Higher |

## Exam checklist

- 1 eV = **1.60 × 10⁻¹⁹ J**.
- Graph of KEmax against f: gradient **h**, x-intercept **f₀**, y-intercept **−Φ**.
- Always say a photon gives **all** its energy to **one** electron.''')
ad('24.1',slug='ultrasound',title='Ultrasound scanning',ch='medical-astronomy',sim='ultrasound-scan',
 summary='Send an ultrasound pulse through fat, muscle and bone, and use the echoes to measure depth.',
 seeing='Part of the pulse reflects wherever the acoustic impedance changes. Fat and muscle are similar, so their boundary gives a weak echo. Muscle and bone are very different, so that echo is strong. The time for each echo to return tells you how deep the boundary is.',
 tr=['Take the gel away. What happens to the pulse?','Use the time of the first echo to calculate the thickness of the fat.','Which boundary gives the stronger echo? Link this to the values of Z.','Make the muscle thicker. Which echo moves on the graph?'],
 eq=('The specific acoustic impedance of muscle is 1.70 × 10⁶ kg m⁻² s⁻¹ and of bone is 6.4 × 10⁶ kg m⁻² s⁻¹. Calculate the fraction of the ultrasound intensity reflected at a boundary between them.',2,'Paper 4',['(6.4 − 1.70)² ÷ (6.4 + 1.70)²','= 0.34']),
 cm=('Depth = speed × time.','The pulse travels to the boundary and back, so the depth is speed × time ÷ 2.'),
 q=[(E,'Define specific acoustic impedance.',1,['Density of the medium × speed of sound in it']),(E,'Explain why gel is used between the probe and the skin.',2,['Air and skin have very different acoustic impedances, so almost all the ultrasound would be reflected','Gel has an impedance close to that of skin, so most is transmitted']),
    (M,'An echo returns 52 µs after a pulse is sent into tissue in which the speed of sound is 1540 m/s. Calculate the depth of the boundary.',2,['1540 × 52 × 10⁻⁶ ÷ 2','= 0.040 m']),
    (X,'Outline how a piezoelectric transducer both produces and detects ultrasound.',4,['An alternating p.d. across the crystal makes it change shape and vibrate','At resonance, with a frequency above 20 kHz, it emits ultrasound','Returning ultrasound makes the crystal vibrate','This produces an alternating e.m.f. across the crystal'])],
 de=[('Specific acoustic impedance','Z = ρc, the product of the density of a medium and the speed of sound in it.'),('Intensity reflection coefficient','The ratio of reflected intensity to incident intensity at a boundary.'),('Piezoelectric effect','A p.d. appears across a crystal when it is deformed, and the crystal changes shape when a p.d. is applied.')],
 eqn=[('Z = ρc','Specific acoustic impedance'),('Iᵣ ÷ I₀ = (Z₁ − Z₂)² ÷ (Z₁ + Z₂)²','Fraction of intensity reflected at a boundary'),('I = I₀ e^(−µx)','Attenuation of ultrasound in matter')],
 faq=[('Why use high frequencies?','A higher frequency means a shorter wavelength, which shows smaller details. But it is absorbed more, so it does not reach as deep.'),('Why is ultrasound used for unborn babies?','It is non-ionising, so it does not carry the cell-damage risk of X-rays.')],
 rel=['sound','wave-properties'],
 body='''## The big idea

Ultrasound **reflects at boundaries** between materials with different **acoustic impedance**. The **time** gives the depth and the **strength** tells you about the materials.

## How much is reflected?

- Similar Z values: **little** reflection, most goes through.
- Very different Z values: **almost all** reflects.

## Exam checklist

- Depth = **ct ÷ 2**.
- Gel **matches impedances** and removes the air gap.
- Pulses, not a continuous wave, so that echoes can be **timed**.''')
ad('25.2',slug='stellar-radii',title='Measuring the size of a star',ch='medical-astronomy',sim='star-radius',
 summary='Change a star’s temperature and radius, and use its colour and luminosity to work out how big it is.',
 seeing='A hotter star has its peak at a shorter wavelength, so it looks bluer. That peak gives the surface temperature. The total power depends on both the temperature and the size, so once you know the luminosity and the temperature, you can calculate the radius.',
 tr=['Raise the temperature. Which way does the peak move, and what happens to the colour?','Double the radius at the same temperature. What happens to the luminosity?','Double the temperature at the same radius. Compare the effect.','Choose Sirius A. Use L and T to calculate its radius, then check it.'],
 eq=('A star has luminosity 9.6 × 10²⁷ W and surface temperature 9900 K. Calculate its radius. σ = 5.67 × 10⁻⁸ W m⁻² K⁻⁴.',3,'Paper 4',['L = 4πσr²T⁴, so r² = L ÷ (4πσT⁴)','r² = 9.6 × 10²⁷ ÷ (4π × 5.67 × 10⁻⁸ × 9900⁴) = 1.40 × 10¹⁸','r = 1.2 × 10⁹ m']),
 cm=('Red stars are hotter because red means hot.','For stars it is the other way round. Red stars are the coolest, with surfaces near 3000 K. Blue stars are the hottest.'),
 q=[(E,'Define the luminosity of a star.',1,['The total power of radiation emitted by the star']),(E,'State Wien’s displacement law.',1,['The wavelength of maximum intensity is inversely proportional to the thermodynamic temperature']),
    (M,'The Sun has a surface temperature of 5800 K and a peak wavelength of 500 nm. A star has a peak wavelength of 290 nm. Calculate its surface temperature.',2,['T = 5800 × 500 ÷ 290','= 1.0 × 10⁴ K']),
    (X,'A star of luminosity 3.8 × 10²⁶ W is 4.0 × 10¹⁷ m from the Earth. Calculate the radiant flux intensity at the Earth.',2,['F = L ÷ (4πd²) = 3.8 × 10²⁶ ÷ (4π × (4.0 × 10¹⁷)²)','= 1.9 × 10⁻¹⁰ W m⁻²'])],
 de=[('Luminosity','The total power of radiation emitted by a star. Unit: W.'),('Radiant flux intensity','Power received per unit area at right angles to the radiation. Unit: W m⁻².'),('Standard candle','An astronomical object of known luminosity, used to find distances.')],
 eqn=[('λmax ∝ 1 ÷ T','Wien’s displacement law'),('L = 4πσr²T⁴','Stefan–Boltzmann law'),('F = L ÷ (4πd²)','Radiant flux intensity at distance d')],
 faq=[('How do astronomers find the luminosity?','They measure the radiant flux intensity on Earth and the distance to the star, then use L = 4πd²F.'),('Why can’t we measure the radius directly?','Almost all stars are so far away that they look like points, even in large telescopes.')],
 rel=['stars-and-universe','electromagnetic-spectrum'],
 body='''## The big idea

You cannot measure a star with a ruler, but its **light** gives you everything you need: colour gives **temperature**, brightness and distance give **luminosity**, and together they give **radius**.

## The three steps

1. Peak wavelength gives **T** (Wien): λmax × T is the same for every star.
2. Flux and distance give **L** (inverse square law): L = 4πd²F.
3. L and T give **r** (Stefan–Boltzmann): L = 4πσr²T⁴.

## Exam checklist

- T is in **kelvin**, and it is raised to the power **4**.
- Compare two stars with **ratios** to avoid needing constants.
- Hot stars are **blue**; cool stars are **red**.''')

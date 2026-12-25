from a import add,E,M,X,T
add(slug='refraction',title='Refraction and total internal reflection',ch='waves',syl=[('0625','3.2.2'),('Edexcel','3d')],sim='light-block',
 summary='Aim a laser into a semicircular block in 3D, find the critical angle, and see total internal reflection begin.',
 seeing='The ray travels from the block into air, where it speeds up and bends away from the normal. As you increase the angle of incidence, the refracted ray gets closer to the flat face. At the critical angle it runs along the face. Beyond that, all of the light reflects back inside.',
 tr=['Set the angle to 0°. Does the ray bend?','For glass, increase the angle slowly until the refracted ray disappears. What is the critical angle?','Change to diamond. Is the critical angle bigger or smaller than for glass?','Use sin c = 1 ÷ n to check the critical angle for water.'],
 eq=('The refractive index of a type of glass is 1.52. Calculate the critical angle for light travelling from this glass into air.',2,'Paper 4',['sin c = 1 ÷ 1.52 = 0.658','c = 41°']),
 cm=('Total internal reflection can happen whenever light hits a boundary at a large angle.','The light must also be travelling from the denser medium (such as glass) towards the less dense one (such as air). Light going from air into glass always enters the glass.'),
 q=[(E,'State the law of reflection.',1,['Angle of incidence = angle of reflection']),(E,'A ray passes from air into glass at an angle to the normal. State which way it bends.',1,['Towards the normal']),
    (M,'Light enters a block from air at an angle of incidence of 40°. The angle of refraction is 25°. Calculate the refractive index.',2,['n = sin 40° ÷ sin 25°','= 1.5 (1.52)']),
    (X,'State the two conditions needed for total internal reflection, and give one use of it.',3,['Light travels from a more dense to a less dense medium','Angle of incidence is greater than the critical angle','Optical fibres (or endoscopes, prism periscopes)'])],
 de=[('Refractive index','The ratio of the speeds of a wave in two different regions.'),('Critical angle','The angle of incidence in the denser medium for which the angle of refraction is 90°.'),('Total internal reflection','When all the light is reflected at a boundary, because the angle of incidence is greater than the critical angle.')],
 eqn=[('n = sin i ÷ sin r','For light going from air into a medium'),('n = 1 ÷ sin c','Refractive index and critical angle')],
 faq=[('Why use a semicircular block?','The ray aimed at the centre of the flat face crosses the curved side along a radius, so it does not bend there. You see refraction only at the flat face.'),('Does refraction change the frequency?','No. The speed and wavelength change, but the frequency stays the same.')],
 rel=['wave-properties','electromagnetic-spectrum'],
 body='''## The big idea

Light **changes speed** when it enters a different material. If it meets the boundary at an angle, it **changes direction** too. That is refraction.

## Which way does it bend?

- Into a denser medium (air to glass): slows down, bends **towards** the normal.
- Into a less dense medium (glass to air): speeds up, bends **away from** the normal.
- Along the normal: **no change of direction**.

## Exam checklist

- **n = sin i ÷ sin r**, with angles measured from the **normal**.
- **n = 1 ÷ sin c**.
- Total internal reflection needs **dense to less dense** and **i greater than c**.''')
add(slug='electromagnetic-spectrum',title='The electromagnetic spectrum',ch='waves',syl=[('0625','3.3'),('Edexcel','3c'),('9702','7.4')],sim='em-spectrum',
 summary='Slide from radio waves to gamma rays and see how wavelength, frequency, uses and dangers change.',
 seeing='Every wave here is a transverse wave travelling at the same speed in a vacuum. As the wavelength gets shorter, the frequency gets higher. The marker on the strip shows where you are in the spectrum, and visible light is only a very narrow band.',
 tr=['Move from radio waves to gamma rays. What happens to the frequency?','Stay in the visible band and drag the slider slightly. Which colour has the longest wavelength?','Use f = v ÷ λ to check the frequency shown for one wavelength.','Which regions can cause mutations in cells? What do they have in common?'],
 eq=('A radio station broadcasts at a frequency of 1.0 × 10⁸ Hz. The speed of electromagnetic waves is 3.0 × 10⁸ m/s. Calculate the wavelength.',2,'Paper 4',['λ = 3.0 × 10⁸ ÷ 1.0 × 10⁸','= 3.0 m']),
 cm=('Radio waves are a kind of sound.','Radio waves are electromagnetic waves. They are transverse and can travel through a vacuum at 3.0 × 10⁸ m/s. A radio set changes the signal they carry into sound.'),
 q=[(E,'List the regions of the electromagnetic spectrum in order of increasing frequency.',2,['All seven in the correct order, 2 marks: radio, microwave, infrared, visible, ultraviolet, X-ray, gamma','If one adjacent pair is swapped, 1 mark only']),(E,'State one use of microwaves and one use of X-rays.',2,['Microwaves: satellite TV, mobile phones or microwave ovens','X-rays: medical scanning or security scanners']),
    (M,'State the harmful effect of too much exposure to infrared radiation and to ultraviolet radiation.',2,['Infrared: skin burns','Ultraviolet: damage to surface cells and eyes, leading to skin cancer and eye conditions']),
    (X,'Light from the Sun takes 500 s to reach the Earth. Calculate the distance from the Sun to the Earth.',2,['3.0 × 10⁸ × 500','= 1.5 × 10¹¹ m'])],
 de=[('Electromagnetic wave','A transverse wave that can travel through a vacuum, at 3.0 × 10⁸ m/s.'),('Frequency','The number of wavelengths that pass a point per unit time.')],
 eqn=[('v = fλ','Wave speed is frequency multiplied by wavelength')],
 faq=[('How do I remember the order?','Go from long to short wavelength: radio, microwave, infrared, visible, ultraviolet, X-ray, gamma. Many students make up a sentence using the first letters.'),('What is the speed of light in air?','It is approximately the same as in a vacuum: 3.0 × 10⁸ m/s.')],
 rel=['wave-properties','refraction','sound'],
 body='''## The big idea

All electromagnetic waves travel at the **same high speed in a vacuum**. They differ in **wavelength** and **frequency**, which gives them different uses and dangers.

## Uses and dangers

| Region | Uses | Too much exposure |
|---|---|---|
| Radio | Radio and TV, astronomy, RFID | – |
| Microwave | Satellite TV, mobile phones, ovens | Heats body cells inside |
| Infrared | Grills, remote controls, thermal imaging | Skin burns |
| Visible | Seeing, photography | – |
| Ultraviolet | Security marking, sterilising water | Skin cancer, eye conditions |
| X-ray | Medical and security scanning | Mutation or cell damage |
| Gamma | Sterilising, cancer treatment | Mutation or cell damage |

## Exam checklist

- Long wavelength means **low frequency**.
- Speed: **3.0 × 10⁸ m/s**.
- Red light has the longest visible wavelength and violet has the shortest.''')
add(slug='sound',title='Sound: a longitudinal wave you can see',ch='waves',syl=[('0625','3.4'),('Edexcel','3d')],sim='sound-wave',
 summary='See compressions and rarefactions travel through air, water and steel, and what happens to sound in a vacuum.',
 seeing='The loudspeaker pushes and pulls the particles next to it, and they pass the vibration on. Where particles bunch up there is a compression; where they spread out there is a rarefaction. Each particle only moves backwards and forwards, while the pattern travels to the microphone.',
 tr=['Follow the red particle. Does it ever reach the microphone?','Raise the frequency. What happens to the wavelength?','Raise the amplitude. What changes on the oscilloscope, and what would you hear?','Choose the vacuum. Why does the oscilloscope show a flat line?'],
 eq=('A student claps 85 m from a wall and hears the echo 0.50 s later. Calculate the speed of sound.',3,'Paper 3',['Distance travelled = 2 × 85 = 170 m','Speed = 170 ÷ 0.50','= 340 m/s']),
 cm=('The air travels from the loudspeaker to your ear.','The particles only vibrate about their positions. It is the energy, carried by the pattern of compressions and rarefactions, that travels to your ear.'),
 q=[(E,'State the approximate range of frequencies a person can hear.',1,['20 Hz to 20 000 Hz']),(E,'State what happens to the pitch and to the loudness when the amplitude of a sound increases.',2,['Pitch: no change','Loudness: increases']),
    (M,'A sound has a frequency of 680 Hz and travels at 340 m/s. Calculate its wavelength.',2,['340 ÷ 680','= 0.50 m']),
    (X,'A ship sends an ultrasound pulse to the sea bed. The echo returns after 0.40 s. The speed of sound in sea water is 1500 m/s. Calculate the depth of the water.',3,['Distance = 1500 × 0.40 = 600 m','This is there and back','Depth = 300 m'])],
 de=[('Longitudinal wave','A wave in which the vibration is parallel to the direction the wave travels.'),('Compression','A region where the particles are closer together and the pressure is higher.'),('Rarefaction','A region where the particles are further apart and the pressure is lower.'),('Ultrasound','Sound with a frequency higher than 20 kHz.')],
 eqn=[('v = fλ','Wave speed is frequency multiplied by wavelength'),('v = 2d ÷ t','Speed of sound from an echo, where d is the distance to the wall')],
 faq=[('Why does sound travel faster in steel than in air?','The particles in a solid are close together with strong forces between them, so they pass the vibration on more quickly.'),('What is the difference between pitch and loudness?','Pitch depends on frequency. Loudness depends on amplitude.')],
 rel=['wave-properties','electromagnetic-spectrum'],
 body='''## The big idea

Sound is a **longitudinal wave** made by vibrating objects. It needs a **medium**, so it cannot travel through a vacuum.

## Pitch and loudness

- Higher **frequency** means higher **pitch**.
- Larger **amplitude** means **louder** sound.

## Exam checklist

- Speed of sound in air: about **330 to 350 m/s**.
- Fastest in **solids**, then liquids, then gases.
- In echo questions the sound goes **there and back**, so use 2 × distance.
- Human hearing: **20 Hz to 20 kHz**. Above that is **ultrasound**.''')
add(slug='magnetism',title='Magnetic fields in 3D',ch='electricity-magnetism',syl=[('0625','4.1'),('Edexcel','6b')],sim='magnetic-fields',
 summary='Spin round bar magnets to see their field lines in 3D, and move two magnets together to see them attract or repel.',
 seeing='The lines show the direction of the force on a north pole, so outside the magnet they run from north to south. The compasses turn to point along the lines. Where the lines are close together, near the poles, the field is strongest.',
 tr=['Follow one compass at a time from the N pole round to the S pole. Which way does each needle point?','Choose N facing S and close the gap. What happens to the force arrows?','Choose N facing N. Find the place between the magnets where the field cancels.','Look at the magnet from the end. Is the field flat, or all the way round?'],
 eq=('Describe how to plot the magnetic field lines around a bar magnet using a small compass.',4,'Paper 3',['Place the magnet on paper and put the compass near one pole','Mark a dot at each end of the needle','Move the compass so its tail is at the last dot, and repeat until you reach the other pole','Join the dots and add an arrow from N to S']),
 cm=('Copper and aluminium are magnetic because they are metals.','Most metals are not magnetic. The common magnetic materials are iron, steel, nickel and cobalt.'),
 q=[(E,'State what happens when two like poles are brought together.',1,['They repel']),(E,'State which is used for the core of an electromagnet, soft iron or steel, and why.',2,['Soft iron','It loses its magnetism easily when the current is switched off']),
    (M,'Explain why an unmagnetised iron nail is attracted to either pole of a magnet.',2,['The magnet induces magnetism in the nail','The nearer end becomes the opposite pole, so it is attracted']),
    (X,'Describe a test to show that a steel bar is a permanent magnet and not just a magnetic material.',2,['Bring each end near one pole of a known magnet','If one end is repelled, the bar is a magnet'])],
 de=[('Magnetic field','A region in which a magnetic pole experiences a force.'),('Direction of a magnetic field','The direction of the force on a north pole at that point.'),('Induced magnetism','Magnetism produced in a magnetic material when it is near a magnet.')],
 eqn=[],
 faq=[('Can field lines cross?','No. A field line gives the direction of the force at that point, and there can be only one direction at each point.'),('Why is repulsion the only sure test for a magnet?','A magnet attracts both other magnets and unmagnetised iron. Only two magnets can repel each other.')],
 rel=['dc-motor','electric-current'],
 body='''## The big idea

A magnet has a **field** around it in every direction. Field lines run from **north to south** outside the magnet, and they are closest together where the field is **strongest**.

## Temporary and permanent magnets

| | Soft iron | Steel |
|---|---|---|
| Magnetises | Easily | With difficulty |
| Loses magnetism | Easily | Keeps it |
| Used for | Electromagnets | Permanent magnets |

## Exam checklist

- **Like poles repel, unlike poles attract.**
- Magnetic materials: iron, steel, nickel, cobalt.
- **Repulsion** is the only test that proves an object is a magnet.''')
add(slug='electric-current',title='Inside a wire: current and resistance',ch='electricity-magnetism',syl=[('0625','4.2'),('Edexcel','2c')],sim='inside-a-wire',
 summary='Look inside a wire and watch electrons drift as you change its voltage, length and thickness.',
 seeing='The blue electrons drift towards the positive terminal, the opposite way to conventional current. On the way they collide with the orange metal ions, which resist the flow. A longer wire has more collisions, so more resistance. A thicker wire gives the electrons more room, so less.',
 tr=['Double the voltage. What happens to the current?','Double the length from 40 cm to 80 cm. What happens to the resistance?','Double the diameter from 0.20 mm to 0.40 mm. Does the resistance halve?','Change to nichrome. Which wire would make the better heater element?'],
 eq=('A current of 0.40 A flows in a wire when the potential difference across it is 6.0 V. Calculate the resistance of the wire, and the charge that passes in 2.0 minutes.',4,'Paper 4',['R = V ÷ I = 6.0 ÷ 0.40','= 15 Ω','Q = It = 0.40 × 120','= 48 C']),
 cm=('Current gets used up as it goes round a circuit.','Charge is not used up. The current is the same before and after a component. It is energy that is transferred.'),
 q=[(E,'State the direction of conventional current and of electron flow in a circuit.',2,['Conventional current: positive to negative','Electrons: negative to positive']),(E,'Calculate the power of a lamp that takes 0.25 A from a 12 V supply.',2,['P = IV = 0.25 × 12','= 3.0 W']),
    (M,'A wire has a resistance of 8.0 Ω. State the resistance of a wire of the same material and thickness that is twice as long.',1,['16 Ω']),
    (X,'A wire has a resistance of 12 Ω. Another wire of the same material and length has twice the diameter. Calculate its resistance.',2,['Area is 4 times larger','R = 12 ÷ 4 = 3.0 Ω'])],
 de=[('Electric current','Charge passing a point per unit time. Unit: ampere (A).'),('Potential difference','Work done by a unit charge passing through a component. Unit: volt (V).'),('Electromotive force (e.m.f.)','Electrical work done by a source in moving a unit charge around a complete circuit. Unit: volt (V).')],
 eqn=[('I = Q ÷ t','Current is charge divided by time'),('R = V ÷ I','Resistance is potential difference divided by current'),('P = IV','Electrical power'),('E = IVt','Electrical energy transferred')],
 faq=[('Why does doubling the diameter give a quarter of the resistance?','Resistance depends on cross-sectional area. Doubling the diameter makes the area four times bigger, so the resistance is four times smaller.'),('Do electrons travel at the speed of light in a wire?','No. They drift slowly, typically a few millimetres per second or less. The lamp lights at once because the electrons everywhere in the circuit start to drift together.')],
 rel=['circuits','electrical-safety','magnetism'],
 body='''## The big idea

**Current** is a flow of charge. In a metal, the charge is carried by **free electrons**. **Resistance** measures how hard it is for them to get through: **R = V ÷ I**.

## What affects the resistance of a wire

- **Longer** wire: more resistance (R is proportional to length).
- **Thicker** wire: less resistance (R is inversely proportional to cross-sectional area).
- **Material**: copper is low, nichrome is high.
- **Temperature**: a hotter metal has a higher resistance.

## Exam checklist

- Ammeter in **series**, voltmeter in **parallel**.
- Convert minutes to **seconds** before using Q = It.
- 1 kWh is the energy transferred by 1 kW in 1 hour, equal to **3.6 × 10⁶ J**.''')
add(slug='circuits',title='Series and parallel circuits',ch='electricity-magnetism',syl=[('0625','4.3.2'),('Edexcel','2c')],sim='series-parallel',
 summary='Build a circuit with one, two or three lamps, switch between series and parallel, and unscrew a lamp to see what happens.',
 seeing='In series there is one path, so the current is the same everywhere and the battery voltage is shared. In parallel each lamp has its own branch across the battery, so each gets the full voltage. The dots are more crowded where the branch currents join.',
 tr=['Start in series with 2 lamps, then add a third. What happens to the brightness?','Do the same in parallel. What is different?','Unscrew lamp L1 in series, then in parallel. Which circuit would you use for the lights at home?','In parallel, add the branch currents and compare with the battery current.'],
 eq=('Two resistors of 6.0 Ω and 3.0 Ω are connected in parallel to a 12 V battery. Calculate their combined resistance and the current from the battery.',4,'Paper 4',['1/R = 1/6.0 + 1/3.0 = 0.50','R = 2.0 Ω','I = 12 ÷ 2.0','= 6.0 A']),
 cm=('Adding another resistor always increases the total resistance.','Only in series. In parallel, a new branch gives the current another path, so the total resistance goes down. It is always less than the smallest resistor.'),
 q=[(E,'State one advantage of connecting lamps in parallel.',1,['If one fails the others stay on (or each gets the full supply voltage)']),(E,'Calculate the total resistance of 4.0 Ω, 6.0 Ω and 10 Ω in series.',1,['20 Ω']),
    (M,'Two identical lamps are in series with a 9.0 V battery. The current is 0.30 A. Calculate the resistance of each lamp.',3,['Total R = 9.0 ÷ 0.30 = 30 Ω','Shared equally between two lamps','15 Ω each']),
    (X,'A 12 V battery is connected across a 2.0 kΩ resistor and a 4.0 kΩ resistor in series. Calculate the potential difference across the 4.0 kΩ resistor.',2,['12 × 4.0 ÷ (2.0 + 4.0)','= 8.0 V'])],
 de=[('Series circuit','A circuit with only one path, so the current is the same at every point.'),('Parallel circuit','A circuit with branches, each connected across the same two points.'),('Potential divider','Two resistors in series that share the supply voltage in the ratio of their resistances.')],
 eqn=[('R = R₁ + R₂','Resistors in series'),('1/R = 1/R₁ + 1/R₂','Resistors in parallel'),('R₁ ÷ R₂ = V₁ ÷ V₂','Potential divider')],
 faq=[('Why do parallel lamps drain a battery faster?','Each extra branch draws its own current, so the battery supplies a larger total current.'),('What happens to the voltage across parallel branches?','It is the same across every branch.')],
 rel=['electric-current','electrical-safety'],
 body='''## The big idea

**Series:** one path. **Parallel:** more than one path.

## The rules side by side

| | Series | Parallel |
|---|---|---|
| Current | Same everywhere | Splits; branch currents add up |
| Voltage | Shared; adds up to the supply | Same across each branch |
| Resistance | R₁ + R₂ | Less than the smallest one |
| One lamp fails | All go out | The others stay on |

## Exam checklist

- Find the **total resistance** first, then the current.
- Two equal resistors in parallel: **half** of one of them.
- After **1/R**, remember to turn the answer upside down.''')
add(slug='electrical-safety',title='Fuse and earth wire: a fault in a kettle',ch='electricity-magnetism',syl=[('0625','4.4'),('Edexcel','2b')],sim='fuse-earth',
 summary='Create a fault in a 3D kettle and see how the fuse and the earth wire work together to keep you safe.',
 seeing='In normal use, current flows in the live and neutral wires only. If the live wire touches the metal case and an earth wire is connected, a very large current flows to earth and melts the fuse. This cuts the kettle off from the live wire. Without the earth wire, the case stays live and dangerous.',
 tr=['With the earth wire connected, turn on the fault. What happens to the fuse?','Fit a new fuse, disconnect the earth wire and turn on the fault. Why does the fuse not blow?','Set the kettle to 2000 W and use a 3 A fuse. What happens in normal use?','Work out the best fuse for a 900 W kettle, then check it.'],
 eq=('A 230 V hairdryer has a power of 1100 W. Fuses of 3 A, 5 A and 13 A are available. Calculate the normal current and state which fuse should be used.',3,'Paper 3',['I = 1100 ÷ 230','= 4.8 A','5 A fuse: just above the normal current']),
 cm=('The fuse protects you from an electric shock by itself.','A fuse only blows when the current is too large. If there is no earth wire, a live case may not draw a large current, so the fuse stays intact and the case stays live.'),
 q=[(E,'State two electrical hazards in the home.',2,['One of: damaged insulation; overheating cables; damp conditions; overloaded plugs, sockets or extension leads','Any second hazard from the same list']),(E,'State in which wire a fuse must be placed.',1,['The live wire']),
    (M,'Explain why a double-insulated appliance does not need an earth wire.',2,['Its casing is plastic or another insulator, or no metal part can become live','So a fault cannot make the outside live']),
    (X,'The live wire touches the metal case of an earthed appliance. Explain how the user is protected.',3,['The earth wire gives a low-resistance path, so a large current flows','The large current melts the fuse (or trips the breaker)','This disconnects the live supply, so the case is no longer live'])],
 de=[('Fuse','A thin wire that melts and breaks the circuit if the current is greater than its rating.'),('Earth wire','A low-resistance path from the metal case of an appliance to the ground.'),('Circuit breaker (trip switch)','An automatic switch that opens the circuit when the current is too large. It can be reset.'),('Double insulation','A design in which the outer casing cannot become live, so no earth wire is needed.')],
 eqn=[('I = P ÷ V','Normal current, used to choose a fuse')],
 faq=[('Why not always use a 13 A fuse?','With too high a rating, the cable could overheat before the fuse blows. Choose the rating just above the normal current.'),('Why is the switch in the live wire?','Switching off then disconnects the appliance from the live supply, so it is safe to touch.')],
 rel=['circuits','electric-current'],
 body='''## The big idea

The **fuse** and the **earth wire** work as a team. The earth wire lets a large current flow in a fault, and that current **melts the fuse** and cuts off the live supply.

## Choosing a fuse

1. Calculate the normal current: **I = P ÷ V**.
2. Choose the fuse rated **just above** it.

## Exam checklist

- Live is **brown**, neutral is **blue**, earth is **green and yellow**.
- Fuse and switch go in the **live** wire.
- Hazards: damaged insulation, overheating cables, damp conditions, too many plugs in one socket.''')
add(slug='nuclear-atom',title='Alpha scattering: how we found the nucleus',ch='nuclear-physics',syl=[('0625','5.1'),('9702','11.1')],sim='alpha-scattering',
 summary='Fire alpha particles at a layer of atoms and see why a few of them bounced back and changed our picture of the atom.',
 seeing='Alpha particles are positively charged. Most miss the nuclei and go almost straight through, so the atom is mostly empty space. Those that pass close to a nucleus are repelled and change direction. A very few head almost straight at a nucleus and come back.',
 tr=['Count for a while with gold. Which group is the largest?','Change to aluminium, which has fewer protons in its nucleus. Are more or fewer particles deflected?','Switch to spread-out charge. Which result can this model not explain?','Turn the model round and look along the beam. How much of each atom is empty?'],
 eq=('In an alpha-scattering experiment, most alpha particles pass straight through gold foil and a very few bounce back. State what each result shows about the atom.',3,'Paper 4',['Most pass through: the atom is mostly empty space','A few bounce back: there is a very small, dense nucleus containing most of the mass','They are repelled, so the nucleus is positively charged']),
 cm=('Alpha particles bounce back because they hit the nucleus.','They do not need to touch it. The alpha particle and the nucleus are both positive, so the electric force between them pushes the alpha particle away.'),
 q=[(E,'State the relative charge of a proton, a neutron and an electron.',3,['Proton +1','Neutron 0','Electron −1']),(E,'An atom has a proton number of 11 and a nucleon number of 23. State the number of neutrons.',1,['12']),
    (M,'State what is meant by isotopes of an element.',2,['Atoms with the same number of protons','and different numbers of neutrons']),
    (X,'State what happens to the nuclei in nuclear fission and in nuclear fusion, and what is released in both.',3,['Fission: a large nucleus splits into smaller nuclei','Fusion: small nuclei join to form a larger nucleus','Energy is released in both'])],
 de=[('Proton number Z','The number of protons in a nucleus.'),('Nucleon number A','The total number of protons and neutrons in a nucleus.'),('Isotope','One of two or more atoms of an element with the same number of protons and different numbers of neutrons.')],
 eqn=[('neutrons = A − Z','Number of neutrons in a nucleus')],
 faq=[('Why was gold used?','Gold can be made into extremely thin foil, and its nucleus has a large charge.'),('Is the lab to scale?','No. Real nuclei are more than 10 000 times narrower than the atom. The nuclei are drawn much larger, so you see far more particles deflected than in the real experiment.')],
 rel=['half-life'],
 body='''## The big idea

An atom has a tiny, dense, **positively charged nucleus** with **electrons** around it. Most of the atom is **empty space**.

## What the results show

| Result | Conclusion |
|---|---|
| Most alpha particles go straight through | The atom is mostly empty space |
| Some are deflected | The nucleus is positively charged |
| Very few bounce back | The nucleus is very small and holds most of the mass |

## Exam checklist

- **Z** = protons. **A** = protons + neutrons.
- A neutral atom has equal numbers of **protons and electrons**.
- Isotopes have the **same Z, different A**.''')

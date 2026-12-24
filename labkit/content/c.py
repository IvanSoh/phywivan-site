import a
_keep=a.T; a.T=[]
from a import add,E,M,X
A='9702'
def ad(sec,**k): add(syl=[(A,sec)],**k)
ad('1.4',slug='adding-vectors',title='Adding vectors: resultant of two forces',ch='mechanics',sim='adding-forces',
 summary='Set two forces and the angle between them, and see the resultant and its components drawn to scale.',
 seeing='The red arrow is the resultant: the single force that has the same effect as the other two together. It is the diagonal of the parallelogram. Its size depends on the angle as well as on the two forces, from the sum when they point the same way to the difference when they are opposite.',
 tr=['Set 6 N and 8 N at 90°. Check the resultant with Pythagoras.','Keep the sizes fixed and change only the angle. What are the largest and smallest resultants?','Turn on the components of F₂. Use them to calculate R for an angle of 60°.','Find a setting of F₁, F₂ and angle that gives zero resultant.'],
 eq=('Forces of 5.0 N and 8.0 N act at a point with an angle of 60° between them. Calculate the magnitude of the resultant force.',3,'Paper 2',['Component of 8.0 N along the 5.0 N force = 8.0 cos 60° = 4.0 N; at right angles = 8.0 sin 60° = 6.93 N','R = √((5.0 + 4.0)² + 6.93²)','R = 11 N (11.4 N)']),
 cm=('5 N and 8 N always add to 13 N.','Only when they act in the same direction. Vectors must be added with their directions, so the resultant can be anything from 3 N to 13 N.'),
 q=[(E,'State the difference between a scalar and a vector quantity.',1,['A scalar has magnitude only; a vector has magnitude and direction']),(E,'A 20 N force acts at 30° above the horizontal. Calculate its horizontal and vertical components.',2,['Horizontal = 20 cos 30° = 17 N','Vertical = 20 sin 30° = 10 N']),
    (M,'A boat heads due north at 4.0 m/s in a current flowing due east at 3.0 m/s. Calculate the size and direction of its resultant velocity.',3,['√(4.0² + 3.0²) = 5.0 m/s','tan θ = 3.0 ÷ 4.0','θ = 37° east of north']),
    (X,'A picture of weight 12 N hangs from two strings, each at 40° to the horizontal. Calculate the tension in each string.',3,['Vertical equilibrium: 2T sin 40° = 12','T = 12 ÷ (2 × 0.643)','T = 9.3 N'])],
 de=[('Resultant','The single vector that has the same effect as two or more vectors acting together.'),('Component','The effect of a vector in a particular direction.')],
 eqn=[('Fx = F cos θ','Component along the direction θ is measured from'),('Fy = F sin θ','Component at right angles to it')],
 faq=[('When can I use Pythagoras?','Only when the two vectors are at right angles. Otherwise resolve them into perpendicular components first, or use the cosine rule.'),('How do I subtract vectors?','Reverse the direction of the vector you are subtracting, then add it.')],
 rel=['projectiles','circular-motion'],
 body='''## The big idea

Vectors add **with their directions**. Draw them tip to tail, or resolve each one into two components at right angles.

## A reliable method

1. Choose two directions at right angles.
2. Resolve every vector into **F cos θ** and **F sin θ**.
3. Add the components in each direction.
4. **R = √(Rx² + Ry²)** and **tan θ = Ry ÷ Rx**.

## Exam checklist

- Three coplanar forces in equilibrium form a **closed triangle**.
- Measure θ from the direction you want the **cosine** component along.
- Always give a **direction** as well as a size.''')
ad('2.1',slug='projectiles',title='Projectile motion',ch='mechanics',sim='projectile-motion',
 summary='Launch a ball, watch its two velocity components, and compare the path with and without air resistance.',
 seeing='Gravity acts downwards only, so it changes the vertical velocity and leaves the horizontal velocity alone. The blue arrow stays the same length throughout. The yellow arrow shrinks to zero at the top and then grows downwards. Together they give a parabola.',
 tr=['Launch at 30° and at 60° with the same speed. Compare the ranges.','What is the vertical velocity at the highest point? What is the total velocity there?','Predict the range for 18 m/s at 45°, then test it.','Turn on air resistance. Is the path still symmetrical?'],
 eq=('A ball is kicked from level ground at 18 m/s at 35° to the horizontal. Air resistance is negligible. Calculate the time it is in the air and its horizontal range.',4,'Paper 2',['Vertical component = 18 sin 35° = 10.3 m/s','t = 2 × 10.3 ÷ 9.81 = 2.1 s','Horizontal component = 18 cos 35° = 14.7 m/s','Range = 14.7 × 2.1 = 31 m']),
 cm=('At the top of its path the ball has zero velocity.','Only the vertical component is zero. The ball is still moving horizontally at u cos θ, and its acceleration is still 9.81 m/s² downwards.'),
 q=[(E,'State the horizontal and vertical accelerations of a projectile when air resistance is negligible.',2,['Horizontal: zero','Vertical: 9.81 m/s² downwards']),(E,'A stone is dropped from rest from a height of 20 m. Calculate the time to reach the ground.',2,['20 = ½ × 9.81 × t²','t = 2.0 s']),
    (M,'A ball is thrown horizontally at 12 m/s from a cliff 45 m high. Calculate how far from the base of the cliff it lands.',3,['45 = ½ × 9.81 × t²','t = 3.03 s','Distance = 12 × 3.03 = 36 m']),
    (X,'For the ball in the previous question, calculate its speed just before it lands.',3,['Vertical velocity = 9.81 × 3.03 = 29.7 m/s','√(12² + 29.7²)','= 32 m/s'])],
 de=[('Projectile','An object moving under gravity alone after it has been launched.'),('Acceleration','Rate of change of velocity.')],
 eqn=[('s = ut + ½at²','For constant acceleration'),('v² = u² + 2as','For constant acceleration'),('range = u cos θ × time','Horizontal motion at constant velocity')],
 faq=[('Which angle gives the greatest range?','45° on level ground with no air resistance. With air resistance the best angle is lower.'),('Does a heavier ball travel further?','Not if air resistance is negligible, because every mass has the same acceleration. With air resistance, a heavier ball of the same size is slowed less.')],
 rel=['adding-vectors','motion','electric-deflection'],
 body='''## The big idea

Treat the horizontal and vertical motions **separately**. They share only the **time**.

| | Horizontal | Vertical |
|---|---|---|
| Acceleration | 0 | 9.81 m/s² down |
| Velocity | constant, u cos θ | changes, starts at u sin θ |
| Equation | distance = speed × time | suvat |

## Exam checklist

- Find the **time** from the vertical motion first.
- Choose a **positive direction** and keep to it.
- To find the final speed, **combine** the two components with Pythagoras.''')
ad('4.3',slug='upthrust',title='Upthrust and Archimedes’ principle',ch='mechanics',sim='upthrust-lab',
 summary='Lower a metal cylinder into a liquid and watch the newton meter reading fall as the upthrust grows.',
 seeing='The liquid pushes up on the bottom face harder than it pushes down on the top face, because pressure increases with depth. The difference is the upthrust. While the cylinder is going under, the upthrust grows. Once it is fully submerged, the difference in pressure stays the same.',
 tr=['Lower the cylinder 1 cm at a time. Is the upthrust proportional to the depth submerged?','Go deeper than 10 cm. Why does the reading stop changing?','Swap water for oil at the same depth. What happens to the newton meter?','Use the two pressures at 12 cm and the area of 20 cm² to calculate the upthrust yourself.'],
 eq=('A solid cube of side 0.050 m is fully submerged in oil of density 850 kg/m³. Calculate the upthrust on the cube.',3,'Paper 2',['Volume = 0.050³ = 1.25 × 10⁻⁴ m³','F = ρgV = 850 × 9.81 × 1.25 × 10⁻⁴','= 1.0 N (1.04 N)']),
 cm=('Upthrust gets bigger the deeper you go.','Only until the object is fully submerged. After that the pressures on the top and bottom faces rise by the same amount, so the upthrust stays constant.'),
 q=[(E,'State the origin of the upthrust on an object in a fluid.',2,['Pressure increases with depth','so the upward force on the lower surface is greater than the downward force on the upper surface']),(E,'Calculate the change in pressure over a depth of 3.0 m in water of density 1000 kg/m³.',2,['Δp = ρgΔh = 1000 × 9.81 × 3.0','= 2.9 × 10⁴ Pa']),
    (M,'A stone weighs 8.0 N in air and appears to weigh 5.0 N when fully submerged in water of density 1000 kg/m³. Calculate the volume of the stone.',3,['Upthrust = 3.0 N','V = 3.0 ÷ (1000 × 9.81)','= 3.1 × 10⁻⁴ m³']),
    (X,'A block of density 600 kg/m³ floats in water of density 1000 kg/m³. Determine the fraction of its volume that is submerged.',3,['Floating: weight = upthrust','600 g V = 1000 g V(submerged)','Fraction = 0.60'])],
 de=[('Upthrust','The upward force exerted by a fluid on an object, caused by the difference in pressure between its lower and upper surfaces.'),('Archimedes’ principle','The upthrust on an object equals the weight of fluid it displaces.')],
 eqn=[('Δp = ρgΔh','Difference in pressure between two depths'),('F = ρgV','Upthrust, where ρ is the density of the fluid and V the volume submerged')],
 faq=[('Which density do I use?','The density of the fluid, not the object. The volume is the part of the object that is under the surface.'),('Why does a steel ship float?','Its shape encloses a large volume of air, so it can displace a weight of water equal to its own weight before it is fully under.')],
 rel=['liquid-pressure','density'],
 body='''## The big idea

Pressure in a fluid increases with depth: **Δp = ρgΔh**. That makes the push on the bottom of an object bigger than the push on the top. The difference is the **upthrust**, **F = ρgV**.

## Deriving F = ρgV

1. Force on the bottom minus force on the top = Δp × A.
2. Δp = ρgΔh, where Δh is the height of the object.
3. So F = ρgΔh × A = **ρgV**.

## Exam checklist

- ρ is the density of the **fluid**.
- Floating: **upthrust = weight**.
- Hanging and submerged: **tension + upthrust = weight**.''')
ad('5.1',slug='power-efficiency',title='Work, power and efficiency on a ramp',ch='mechanics',sim='ramp-efficiency',
 summary='Haul a loaded trolley up a ramp and see how much of the work ends up as gravitational potential energy.',
 seeing='At constant speed the pull of the cable equals the component of the weight down the slope plus friction. The work done against gravity is stored as gravitational potential energy. The work done against friction heats the surroundings. The energy bars show how the input is shared.',
 tr=['Set friction to zero. What is the efficiency, and why?','Make the ramp steeper with the same friction. Does the efficiency go up or down?','Double the speed. Which readings change and which stay the same?','Work out the power for the default settings, then check it.'],
 eq=('A motor pulls a 40 kg crate up a slope at 20° to the horizontal at a constant speed of 1.5 m/s. The frictional force is 50 N. Calculate the useful output power needed to move the crate.',3,'Paper 2',['Component of weight = 40 × 9.81 × sin 20° = 134 N','Pull = 134 + 50 = 184 N','P = Fv = 184 × 1.5 = 280 W (276 W)']),
 cm=('Constant speed means there is no force.','It means there is no resultant force. The motor must still pull to balance friction and the component of the weight down the slope.'),
 q=[(E,'Define work done by a force.',1,['Force × displacement in the direction of the force']),(E,'A lamp takes 40 J of electrical energy and gives out 34 J of light. Calculate its efficiency.',1,['34 ÷ 40 = 0.85 (85 %)']),
    (M,'A car travels at a constant 25 m/s against a total resistive force of 600 N. Calculate the output power of the engine.',2,['P = Fv = 600 × 25','= 15 kW']),
    (X,'A pump raises 12 kg of water each second through a height of 8.0 m. Its input power is 1.5 kW. Calculate its efficiency.',3,['Useful power = mgh per second = 12 × 9.81 × 8.0','= 942 W','Efficiency = 942 ÷ 1500 = 0.63 (63 %)'])],
 de=[('Work done','Force × displacement in the direction of the force. Unit: J.'),('Power','Work done per unit time. Unit: W.'),('Efficiency','Useful energy output ÷ total energy input.')],
 eqn=[('W = Fs cos θ','Work done when the force is at angle θ to the displacement'),('P = W ÷ t','Power'),('P = Fv','Power needed to keep a velocity v against a force F')],
 faq=[('Where does P = Fv come from?','P = W ÷ t and W = Fs, so P = F × (s ÷ t) = Fv, for a constant force in the direction of motion.'),('Can efficiency be more than 100 %?','No. That would mean more useful energy came out than went in, which breaks the conservation of energy.')],
 rel=['energy-stores','adding-vectors'],
 body='''## The big idea

Energy is conserved. **Total input = useful output + wasted energy**, and efficiency tells you what fraction was useful.

## Ramp questions, step by step

1. Resolve the weight: **mg sin θ** down the slope.
2. At constant speed, **pull = mg sin θ + friction**.
3. **Work done = pull × distance along the slope**.
4. Useful work = **mgh**, where h = distance × sin θ.

## Exam checklist

- Use the **distance along the slope** with the pull and the **vertical height** with mg.
- **P = Fv** needs the force and velocity in the same direction.
- Work at right angles to the motion is **zero**.''')
ad('6.1',slug='young-modulus',title='Stress, strain and Young modulus',ch='mechanics',sim='young-modulus',
 summary='Load steel, copper and aluminium wires, plot stress against strain, and take one past its elastic limit.',
 seeing='At first the graph is a straight line: stress is proportional to strain, and the gradient is the Young modulus. Beyond the elastic limit the wire stretches much more easily and does not fully recover. If you then remove the load, it returns along a line parallel to the first part.',
 tr=['Find the Young modulus of steel and of copper from the graph. Which is stiffer?','Use a thicker steel wire with the same load. Does the extension change? Does the Young modulus?','Take copper past its elastic limit, then reduce the load. What extension is left?','How does doubling the diameter affect the stress for the same load?'],
 eq=('A steel wire of length 2.5 m and cross-sectional area 1.2 × 10⁻⁷ m² is stretched by a 30 N load. The Young modulus of steel is 2.0 × 10¹¹ Pa. Calculate the extension.',3,'Paper 2',['E = FL ÷ (Ax), so x = FL ÷ (AE)','x = 30 × 2.5 ÷ (1.2 × 10⁻⁷ × 2.0 × 10¹¹)','= 3.1 × 10⁻³ m']),
 cm=('A thicker wire has a bigger Young modulus.','The Young modulus is a property of the material, not of the wire. A thicker wire stretches less because the stress in it is smaller.'),
 q=[(E,'Define stress and strain.',2,['Stress = force ÷ cross-sectional area','Strain = extension ÷ original length']),(E,'State the unit of strain.',1,['None: it is a ratio of two lengths']),
    (M,'A wire of diameter 0.50 mm carries a load of 40 N. Calculate the stress.',2,['A = π(0.25 × 10⁻³)² = 1.96 × 10⁻⁷ m²','Stress = 40 ÷ 1.96 × 10⁻⁷ = 2.0 × 10⁸ Pa']),
    (X,'A spring obeys Hooke’s law and extends by 4.0 cm under a load of 6.0 N. Calculate the elastic potential energy stored.',2,['E = ½Fx = ½ × 6.0 × 0.040','= 0.12 J'])],
 de=[('Stress','Force per unit cross-sectional area. Unit: Pa.'),('Strain','Extension per unit original length. No unit.'),('Young modulus','Stress ÷ strain, for a material that has not passed its limit of proportionality.'),('Elastic deformation','Deformation that disappears when the load is removed.'),('Plastic deformation','Deformation that remains after the load is removed.')],
 eqn=[('σ = F ÷ A','Stress'),('ε = x ÷ L','Strain'),('E = σ ÷ ε = FL ÷ (Ax)','Young modulus'),('Eₚ = ½Fx = ½kx²','Elastic potential energy, up to the limit of proportionality')],
 faq=[('Why use a long, thin wire in the experiment?','A long, thin wire gives a larger extension for the same load, which reduces the percentage uncertainty in measuring it.'),('Are the elastic limit and the limit of proportionality the same?','No, though they are often close. The limit of proportionality is where the line stops being straight. The elastic limit is where the deformation stops being reversible.')],
 rel=['power-efficiency','electric-current'],
 body='''## The big idea

**Stress** and **strain** take out the effect of the size of the wire, so **E = stress ÷ strain** depends only on the **material**.

## Reading a stress–strain graph

- Straight part: **gradient = Young modulus**.
- Curved part: **plastic** deformation has begun.
- Unloading line: **parallel** to the first part.

## Exam checklist

- Convert mm² to m²: multiply by **10⁻⁶**.
- Use the **radius**, not the diameter, in A = πr².
- Area under a **force–extension** graph = work done.''')
ad('9.3',slug='iv-characteristics',title='I–V characteristics: resistor, lamp and diode',ch='electricity',sim='iv-characteristics',
 summary='Turn the voltage up, down and backwards for three components and compare their I–V graphs.',
 seeing='The resistor gives a straight line because its resistance is constant. The lamp gives a curve that flattens, because the filament gets hotter and its resistance rises. The diode lets almost no current through until the forward voltage reaches about 0.6 V, and blocks current in reverse.',
 tr=['Find the resistance of the lamp at 1 V and at 6 V. How does it change?','Reverse the voltage for the resistor and the lamp. Is each graph symmetrical?','Raise the voltage across the diode slowly from 0.4 V to 0.8 V. What happens to its resistance?','Compare the lamp and the resistor at 6 V. Which one has the smaller resistance?'],
 eq=('The current in a filament lamp is 0.15 A at 1.5 V and 0.40 A at 12 V. Calculate the resistance at each voltage and explain the difference.',4,'Paper 2',['At 1.5 V: 1.5 ÷ 0.15 = 10 Ω','At 12 V: 12 ÷ 0.40 = 30 Ω','The filament is hotter at the higher current','so its lattice ions vibrate more and the resistance is larger']),
 cm=('The resistance is 1 ÷ the gradient of the I–V graph.','That works only for a straight line through the origin. For a curve, use R = V ÷ I with the values at that point.'),
 q=[(E,'State Ohm’s law.',2,['Current is proportional to potential difference','provided the temperature is constant']),(E,'Sketch or describe the I–V characteristic of a metallic conductor at constant temperature.',1,['A straight line through the origin']),
    (M,'A wire of length 1.8 m and cross-sectional area 2.0 × 10⁻⁷ m² has a resistance of 4.4 Ω. Calculate its resistivity.',2,['ρ = RA ÷ L = 4.4 × 2.0 × 10⁻⁷ ÷ 1.8','= 4.9 × 10⁻⁷ Ω m']),
    (X,'State how the resistance of a negative temperature coefficient thermistor and of a light-dependent resistor change with their surroundings.',2,['Thermistor: resistance decreases as temperature increases','LDR: resistance decreases as light intensity increases'])],
 de=[('Resistance','Potential difference ÷ current. Unit: Ω.'),('Ohm’s law','The current in a metallic conductor is proportional to the potential difference across it, provided the temperature is constant.'),('Resistivity','A property of a material, given by ρ = RA ÷ L. Unit: Ω m.')],
 eqn=[('V = IR','Definition of resistance'),('R = ρL ÷ A','Resistance of a uniform wire'),('P = VI = I²R = V² ÷ R','Power')],
 faq=[('Why does a metal’s resistance rise with temperature?','The lattice ions vibrate more, so the conduction electrons collide with them more often.'),('Is a filament lamp ohmic?','No. Its temperature changes with the current, so V and I are not proportional.')],
 rel=['electric-current','internal-resistance','rectification'],
 body='''## The big idea

An **I–V characteristic** shows how a component behaves. Resistance at any point is **V ÷ I**, read from the graph.

## Three shapes to know

| Component | Shape | Why |
|---|---|---|
| Resistor at constant temperature | Straight line through the origin | Constant R |
| Filament lamp | S-shaped curve that flattens | R rises as it heats up |
| Diode | Flat, then steep after about 0.6 V | Conducts one way only |

## Exam checklist

- Check which variable is on **which axis**.
- For a curve use **V ÷ I at the point**, not the gradient.
- Always mention **temperature** when explaining the lamp.''')
ad('10.1',slug='internal-resistance',title='E.m.f. and internal resistance',ch='electricity',sim='internal-resistance',
 summary='Look inside a cell, change the load, and see why the terminal voltage drops when the current rises.',
 seeing='The cell gives each coulomb the same energy, its e.m.f. Some of that energy is transferred inside the cell, in its internal resistance. The more current you draw, the more is lost inside, so the voltmeter across the terminals reads less.',
 tr=['Open the switch. What does the voltmeter read, and why?','Lower R until it equals r. What happens to the power in R?','Use two points on the graph to find r from the gradient.','Set r to 4 Ω. Would this cell be suitable for a car starter motor?'],
 eq=('A battery of e.m.f. 12 V has a terminal potential difference of 10.8 V when it supplies a current of 2.4 A. Calculate its internal resistance.',2,'Paper 2',['12 − 10.8 = 2.4 × r','r = 0.50 Ω']),
 cm=('E.m.f. is the voltage across the terminals.','It is only when no current flows. With a current, the terminal p.d. is smaller by Ir.'),
 q=[(E,'Define electromotive force.',1,['Energy transferred per unit charge in driving charge round a complete circuit']),(E,'A cell of e.m.f. 1.5 V and internal resistance 0.50 Ω is connected to a 2.5 Ω resistor. Calculate the current.',2,['I = 1.5 ÷ (2.5 + 0.50)','= 0.50 A']),
    (M,'Explain why car headlamps dim when the starter motor is switched on.',3,['The starter motor draws a very large current','The p.d. across the internal resistance of the battery increases','so the terminal p.d., which is across the lamps, falls']),
    (X,'A graph of terminal p.d. against current for a cell is a straight line passing through (0, 1.60 V) and (0.80 A, 1.20 V). Determine the e.m.f. and the internal resistance.',3,['E.m.f. = intercept = 1.60 V','r = −gradient = 0.40 ÷ 0.80','= 0.50 Ω'])],
 de=[('Electromotive force (e.m.f.)','Energy transferred per unit charge by a source in driving charge round a complete circuit.'),('Terminal potential difference','The p.d. across the terminals of a source, equal to the energy transferred per unit charge in the external circuit.'),('Internal resistance','The resistance of the source itself.')],
 eqn=[('E = I(R + r)','For a complete circuit'),('V = E − Ir','Terminal potential difference')],
 faq=[('What are lost volts?','The p.d. across the internal resistance, Ir. The energy is not really lost: it warms up the cell.'),('When is the power in the load greatest?','When the external resistance equals the internal resistance. The efficiency is then only 50 %.')],
 rel=['circuits','iv-characteristics'],
 body='''## The big idea

A real source behaves like a perfect source of e.m.f. **E** in series with a small resistance **r**.

## The graph of V against I

**V = E − Ir** is a straight line:

- **intercept** on the V axis = e.m.f.
- **gradient** = −r

## Exam checklist

- With **no current**, terminal p.d. = e.m.f.
- Distinguish them by **energy**: e.m.f. is energy transferred **to** electrical by the source; p.d. is energy transferred **from** electrical in a component.
- Include **r** in the total resistance.''')
ad('12.2',slug='circular-motion',title='Circular motion and centripetal force',ch='circular-oscillations',sim='circular-motion',
 summary='Whirl a ball on a string, change its speed and radius, then cut the string to see which way it goes.',
 seeing='The speed is constant, but the direction of the velocity is always changing, so the ball is accelerating. The acceleration points to the centre, and so does the force that causes it: the tension in the string. Cut the string and the ball simply carries on along the tangent.',
 tr=['Cut the string and watch the path. Does the ball move outwards or along the tangent?','Double the angular speed. By what factor does the force change?','Keep ω fixed and double the radius. What happens to the force?','Calculate the force for the default settings with both formulas.'],
 eq=('A 0.15 kg ball moves in a horizontal circle of radius 0.60 m, completing 2.0 revolutions each second. Calculate the centripetal force.',3,'Paper 4',['ω = 2π × 2.0 = 12.6 rad/s','F = mrω² = 0.15 × 0.60 × 12.6²','= 14 N']),
 cm=('A centrifugal force throws the ball outwards.','There is no outward force on the ball. When the string breaks, the inward force disappears and the ball continues in a straight line along the tangent.'),
 q=[(E,'Define the radian.',1,['The angle at the centre of a circle subtended by an arc equal in length to the radius']),(E,'Calculate the angular speed of the minute hand of a clock.',2,['ω = 2π ÷ 3600','= 1.7 × 10⁻³ rad/s']),
    (M,'Explain why an object moving in a circle at constant speed is accelerating.',2,['Its direction is changing, so its velocity is changing','Acceleration is the rate of change of velocity']),
    (X,'A car of mass 900 kg goes round a flat bend of radius 50 m. The maximum frictional force is 6.0 kN. Calculate the greatest speed at which it can take the bend.',3,['mv² ÷ r = 6000','v² = 6000 × 50 ÷ 900','v = 18 m/s'])],
 de=[('Radian','The angle subtended at the centre of a circle by an arc equal in length to the radius.'),('Angular speed','Angle turned through per unit time. Unit: rad/s.'),('Centripetal acceleration','The acceleration of an object moving in a circle, directed towards the centre.')],
 eqn=[('ω = 2π ÷ T','Angular speed and period'),('v = rω','Linear and angular speed'),('a = rω² = v² ÷ r','Centripetal acceleration'),('F = mrω² = mv² ÷ r','Centripetal force')],
 faq=[('Does the centripetal force do any work?','No. It is always at right angles to the velocity, so it changes the direction but not the speed.'),('What provides the centripetal force?','Whatever real force acts towards the centre: tension, friction, gravity, a magnetic force or the push of a surface.')],
 rel=['satellites','simple-harmonic-motion','adding-vectors'],
 body='''## The big idea

Moving in a circle needs a **resultant force towards the centre**. It is not a new kind of force, just the name for the resultant of the real forces.

## Method

1. Draw the **real forces** on the object.
2. Find the resultant **towards the centre**.
3. Set it equal to **mv² ÷ r** or **mrω²**.

## Exam checklist

- Work in **radians**: one revolution = 2π rad.
- At the top of a vertical circle, weight points **towards** the centre; at the bottom it points **away**.
- Force and velocity are at **right angles**, so speed is constant.''')
ad('13.2',slug='satellites',title='Satellites and geostationary orbits',ch='fields',sim='satellite-orbits',
 summary='Move a satellite to different heights and find the one orbit that stays above the same place on Earth.',
 seeing='Gravity provides the centripetal force. Closer to the Earth the field is stronger, so the satellite must move faster. At 42.2 × 10⁶ m from the centre, one orbit takes exactly as long as one turn of the Earth, so the satellite stays above the same point on the equator.',
 tr=['Move from low orbit outwards. What happens to the speed and to the period?','Find the radius that gives a period of about 12 hours.','Set the geostationary radius, then tilt the orbit. Does the satellite still stay above one place?','Double r from 10 to 20 × 10⁶ m. By what factor does g change?'],
 eq=('Show that for a satellite in a circular orbit of radius r around a planet of mass M, T² = 4π²r³ ÷ (GM).',3,'Paper 4',['Gravitational force provides the centripetal force: GMm ÷ r² = mrω²','ω = 2π ÷ T','So GM ÷ r³ = 4π² ÷ T², which gives T² = 4π²r³ ÷ (GM)']),
 cm=('There is no gravity in orbit, so astronauts float.','At 400 km up, g is still about 8.7 N/kg. Astronauts appear weightless because they and their spacecraft are falling around the Earth together with the same acceleration.'),
 q=[(E,'State Newton’s law of gravitation.',2,['Force is proportional to the product of the two masses','and inversely proportional to the square of their separation (point masses)']),(E,'State three features of a geostationary orbit.',3,['Above the equator','Moves west to east, in the same direction as the Earth’s rotation','Period of 24 hours']),
    (M,'The Earth has mass 5.97 × 10²⁴ kg. Calculate the gravitational field strength 1.0 × 10⁷ m from its centre. G = 6.67 × 10⁻¹¹ N m² kg⁻².',2,['g = GM ÷ r² = 6.67 × 10⁻¹¹ × 5.97 × 10²⁴ ÷ (1.0 × 10⁷)²','= 4.0 N/kg']),
    (X,'Calculate the speed of a satellite in orbit 1.0 × 10⁷ m from the centre of the Earth.',2,['v = √(GM ÷ r) = √(3.98 × 10¹⁴ ÷ 1.0 × 10⁷)','= 6.3 × 10³ m/s'])],
 de=[('Gravitational field strength','Force per unit mass at a point in a gravitational field.'),('Geostationary orbit','An equatorial orbit with a period of 24 hours, west to east, so the satellite stays above the same point on the Earth.')],
 eqn=[('F = Gm₁m₂ ÷ r²','Newton’s law of gravitation'),('g = GM ÷ r²','Field strength of a point mass'),('T² = 4π²r³ ÷ (GM)','Period of a circular orbit')],
 faq=[('Is the period exactly 24 hours?','Exams use 24 hours. Measured against the stars, the Earth turns once in about 23.9 hours, which is the value used in the lab.'),('Does the mass of the satellite matter?','No. It cancels, so all satellites at the same radius have the same speed and period.')],
 rel=['circular-motion','solar-system'],
 body='''## The big idea

For any circular orbit, **gravitational force = centripetal force**. Almost every orbit question starts with that one line.

## From the forces to the formula

- **GMm ÷ r² = mv² ÷ r** gives **v = √(GM ÷ r)**.
- **GMm ÷ r² = mrω²** gives **T² = 4π²r³ ÷ (GM)**.

## Exam checklist

- r is measured from the **centre** of the planet: add the radius to the height.
- Larger orbit: **slower** speed, **longer** period.
- Geostationary: **equatorial, west to east, 24 hours**.''')

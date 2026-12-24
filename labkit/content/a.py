# (level, stem, marks, [scheme])
E,M,X='easy','medium','exam'
T=[]
def add(**k): T.append(k)
add(slug='measurement',title='Timing a pendulum: measuring accurately',ch='motion-forces-energy',syl=[('0625','1.1')],sim='pendulum-timing',
 summary='Time a 3D pendulum with a stopwatch, and see why timing 20 swings gives a far better answer than timing one.',
 seeing='The pendulum takes the same time for every swing, but your stopwatch reading includes a reaction-time error of about 0.1 to 0.2 s. Time one swing and that error is a large part of the reading. Time 20 swings and divide by 20, and the error in the period is 20 times smaller.',
 tr=['Set the length to 1.00 m and time 1 swing. Compare the measured period with the true one.','Keep the length the same and time 20 swings. How much closer is your answer?','Make the pendulum four times longer, from 0.30 m to 1.20 m. What happens to the period?','Predict the period for 0.80 m, then test it.'],
 eq=('A student times 20 complete swings of a pendulum. The stopwatch reads 28.4 s. Calculate the period of the pendulum, and explain why the student did not time just one swing.',3,'Paper 3',['Period = 28.4 ÷ 20','= 1.42 s','Timing many swings makes the reaction-time error a smaller fraction of the reading']),
 cm=('One swing is from one side to the other.','One complete swing (one oscillation) is there and back again. If you count one side to the other as a swing, your period will be half the correct value.'),
 q=[(E,'Name a suitable instrument to measure the diameter of a thin wire and the length of a classroom.',2,['Diameter: micrometer screw gauge','Length: tape measure']),
    (E,'State whether each quantity is a scalar or a vector: mass, force, speed, velocity.',2,['Scalars: mass and speed','Vectors: force and velocity']),
    (M,'A stack of 250 sheets of paper is 2.6 cm thick. Calculate the thickness of one sheet in millimetres.',2,['2.6 cm = 26 mm','26 ÷ 250 = 0.10 mm (0.104 mm)']),
    (X,'Two forces act on an object at right angles: 6.0 N east and 8.0 N north. Calculate the size of the resultant force.',2,['√(6.0² + 8.0²)','= 10 N'])],
 de=[('Period','The time taken for one complete oscillation.'),('Scalar','A quantity with magnitude (size) only.'),('Vector','A quantity with both magnitude and direction.')],
 eqn=[('T = t ÷ n','Period = total time ÷ number of complete swings')],
 faq=[('Does a heavier bob swing more slowly?','No. For small swings the period depends on the length of the pendulum and on g, not on the mass of the bob.'),('What is a fiducial mark?','A fixed marker, such as a pin, placed at the centre of the swing. It gives you a clear point at which to start and stop timing.')],
 rel=['motion','mass-and-weight'],
 body='''## The big idea

When something is too small or too quick to measure well, **measure many and divide**. Time 20 swings and divide by 20. Measure 250 sheets of paper and divide by 250.

## Timing a pendulum well

- Use a **small swing** and let it settle before you start.
- Count **complete** swings: there and back again.
- Time it as it passes a **fiducial mark** at the centre, where it moves fastest.
- **Repeat** the timing and take a mean.

## Exam checklist

- Length: ruler or tape measure. Volume of a liquid: measuring cylinder. Time: stopwatch or digital timer.
- Average for a small value = **total ÷ number**.
- Scalars have size only. Vectors have **size and direction**.''')
add(slug='motion',title='Speed–time graphs: a car journey',ch='motion-forces-energy',syl=[('0625','1.2'),('Edexcel','1b')],sim='car-journey',
 summary='Drive a 3D car through a journey and watch its speed–time graph draw itself, with the distance shaded under the line.',
 seeing='The car drops a yellow marker every second. While it speeds up, the markers get further apart and the graph slopes upwards. At steady speed they are evenly spaced and the graph is flat. The shaded area under the graph is the distance travelled so far.',
 tr=['Raise the acceleration. What happens to the slope of the first part of the graph?','Set the time at steady speed to 0 s. What shape is the graph now?','Use the default values and work out the total distance from the area. Check it against the reading.','Brake harder. Does the car stop in a shorter distance?'],
 eq=('A car accelerates uniformly from rest to 12 m/s in 6.0 s, then travels at 12 m/s for 10 s. Calculate the acceleration and the total distance travelled.',4,'Paper 4',['a = 12 ÷ 6.0','= 2.0 m/s²','Distance = ½ × 6.0 × 12 + 10 × 12','= 36 + 120 = 156 m']),
 cm=('A flat line on a speed–time graph means the car has stopped.','A flat line means the speed is not changing: the car is at steady speed. The car has stopped only where the line is on the time axis. A flat line means "stopped" on a distance–time graph.'),
 q=[(E,'A cyclist travels 240 m in 30 s. Calculate the average speed.',2,['240 ÷ 30','= 8.0 m/s']),(E,'State what the gradient of a speed–time graph represents.',1,['Acceleration']),
    (M,'A train slows from 30 m/s to 10 m/s in 25 s. Calculate its acceleration.',2,['(10 − 30) ÷ 25','= −0.80 m/s²']),
    (X,'A skydiver falls through air. Explain, in terms of forces, why she reaches a terminal velocity.',3,['As her speed increases, air resistance increases','Air resistance becomes equal to her weight','Resultant force is zero, so there is no acceleration'])],
 de=[('Speed','Distance travelled per unit time.'),('Velocity','Speed in a given direction.'),('Acceleration','Change in velocity per unit time.')],
 eqn=[('v = s ÷ t','Speed is distance divided by time'),('a = Δv ÷ Δt','Acceleration is change in velocity divided by time taken')],
 faq=[('How do I find distance from a speed–time graph?','Find the area between the line and the time axis. Split it into triangles and rectangles and add them.'),('Can acceleration be negative?','Yes. A negative acceleration means the object is slowing down. It is also called a deceleration.')],
 rel=['measurement','momentum','mass-and-weight'],
 body='''## The big idea

On a **speed–time graph**, the **gradient** is the acceleration and the **area** under the line is the distance travelled.

## Reading the two graphs

| | Distance–time graph | Speed–time graph |
|---|---|---|
| Flat line | At rest | Steady speed |
| Straight sloping line | Steady speed | Constant acceleration |
| Gradient | Speed | Acceleration |
| Area | Not used | Distance |

## Exam checklist

- **a = Δv ÷ Δt**, in m/s².
- Triangle area = **½ × base × height**.
- Near the Earth, free fall has a constant acceleration of about **9.8 m/s²**.''')
add(slug='mass-and-weight',title='Mass and weight on other worlds',ch='motion-forces-energy',syl=[('0625','1.3'),('Edexcel','1c')],sim='mass-weight',
 summary='Hang a block from a newton meter on the Earth, the Moon, Mars and Jupiter, and see which quantity changes.',
 seeing='The newton meter measures the pull of gravity on the block, which is its weight. Move to the Moon and the spring stretches much less, because the gravitational field there is weaker. The block still contains the same amount of matter, so its mass does not change.',
 tr=['Move the 2.0 kg block from the Earth to the Moon. What changes and what stays the same?','Which mass weighs 14.8 N on Mars? Calculate it first, then check with the slider.','Change the mass on the Earth and watch the falling ball. Does the fall time change?','Compare the fall time on the Moon and on Jupiter.'],
 eq=('A rock has a mass of 3.0 kg. The gravitational field strength is 9.8 N/kg on the Earth and 1.6 N/kg on the Moon. Calculate the difference between its weight on the Earth and its weight on the Moon.',3,'Paper 3',['Weight on Earth = 3.0 × 9.8 = 29.4 N','Weight on Moon = 3.0 × 1.6 = 4.8 N','Difference = 24.6 N']),
 cm=('My weight is 55 kg.','Kilograms measure mass. Weight is a force, so it is measured in newtons. A 55 kg person weighs about 540 N on the Earth.'),
 q=[(E,'State the unit of mass and the unit of weight.',2,['Mass: kilogram (kg)','Weight: newton (N)']),(E,'Calculate the weight of a 0.50 kg bag on the Earth. Take g = 9.8 N/kg.',2,['W = mg = 0.50 × 9.8','= 4.9 N']),
    (M,'An astronaut weighs 128 N on the Moon, where g = 1.6 N/kg. Calculate the astronaut’s mass.',2,['m = W ÷ g = 128 ÷ 1.6','= 80 kg']),
    (X,'Define gravitational field strength, and state the quantity it is equivalent to for an object in free fall.',2,['Gravitational force per unit mass','Acceleration of free fall'])],
 de=[('Mass','A measure of the quantity of matter in an object at rest relative to the observer.'),('Weight','A gravitational force on an object that has mass.'),('Gravitational field strength','Force per unit mass. Unit: N/kg.')],
 eqn=[('W = mg','Weight is mass multiplied by gravitational field strength'),('g = W ÷ m','Gravitational field strength is weight divided by mass')],
 faq=[('Can an object have mass but no weight?','Yes. Far from any planet or star, the gravitational field is almost zero, so the object would have almost no weight. Its mass would be unchanged.'),('Why do all masses fall together?','A heavier object is pulled harder, but it also needs a bigger force to accelerate. The two effects cancel, so without air resistance everything falls with acceleration g.')],
 rel=['motion','density','moments'],
 body='''## The big idea

**Mass** is how much matter there is. **Weight** is the force of gravity on that matter: **W = mg**.

## Mass and weight compared

| | Mass | Weight |
|---|---|---|
| What it is | Quantity of matter | A gravitational force |
| Unit | kg | N |
| Changes from planet to planet? | No | Yes |
| Measured with | Balance | Newton meter |

## Exam checklist

- **W = mg**. On the Earth, g is about **9.8 N/kg**.
- 1 N/kg is equivalent to **1 m/s²**.
- Convert grams to kilograms before using W = mg.''')
add(slug='moments',title='Seesaw: the principle of moments',ch='motion-forces-energy',syl=[('0625','1.5.2'),('Edexcel','1c')],sim='seesaw',
 summary='Slide weights along a 3D seesaw until the clockwise and anticlockwise moments balance.',
 seeing='Each weight tries to turn the plank about the pivot. The turning effect, called the moment, is the force multiplied by its perpendicular distance from the pivot. When the two moments are equal the plank stays level. If one is bigger, that side goes down.',
 tr=['Put 6 N at 40 cm on the left. Where must a 4 N weight go on the right to balance it?','Double the distance of one weight. What happens to its moment?','Balance 10 N at 15 cm using the smallest weight you can.','Press "Balance it for me" and check the calculation yourself.'],
 eq=('A uniform metre rule is pivoted at its centre. A 2.0 N weight hangs 30 cm to the left of the pivot. Calculate the distance from the pivot at which a 3.0 N weight must hang to balance the rule.',3,'Paper 4',['Clockwise moment = anticlockwise moment','2.0 × 30 = 3.0 × d','d = 20 cm, to the right of the pivot']),
 cm=('The heavier weight always goes down.','The side with the bigger moment goes down. A light weight far from the pivot can balance or beat a heavy weight close to it.'),
 q=[(E,'State what is meant by the moment of a force.',1,['A measure of its turning effect']),(E,'A 15 N force acts at a perpendicular distance of 0.20 m from a pivot. Calculate the moment.',2,['15 × 0.20','= 3.0 N m']),
    (M,'Explain why a door handle is placed far from the hinges.',2,['The distance from the pivot is larger','So a smaller force gives the same moment']),
    (X,'State the two conditions for an object to be in equilibrium.',2,['No resultant force','No resultant moment'])],
 de=[('Moment','Force × perpendicular distance from the pivot. Unit: N m.'),('Principle of moments','When an object is in equilibrium, the total clockwise moment about any point equals the total anticlockwise moment about that point.'),('Equilibrium','The state in which there is no resultant force and no resultant moment.')],
 eqn=[('moment = F × d','d is the perpendicular distance from the pivot to the line of the force')],
 faq=[('Which distance do I use?','Use the perpendicular distance from the pivot to the line of action of the force, not the length of the object.'),('Why does the plank’s own weight not matter here?','The plank is uniform and pivoted at its centre, so its weight acts through the pivot. Its distance is zero, so its moment is zero.')],
 rel=['mass-and-weight','momentum'],
 body='''## The big idea

**Moment = force × perpendicular distance from the pivot.** An object balances when the clockwise and anticlockwise moments are equal.

## Solving a balance question

1. Mark the **pivot**.
2. List the **clockwise** and **anticlockwise** moments.
3. Set the totals **equal**.
4. Solve for the missing force or distance.

## Exam checklist

- Unit: **N m** (or N cm). Keep the same distance unit on both sides.
- Equilibrium needs **no resultant force** and **no resultant moment**.
- An object is more stable with a **low centre of gravity** and a **wide base**.''')
add(slug='momentum',title='Momentum: collisions on an air track',ch='motion-forces-energy',syl=[('0625','1.6'),('Edexcel','1c'),('9702','3.3')],sim='air-track',
 summary='Crash two gliders on a 3D air track, or push them apart, and check that total momentum never changes.',
 seeing='Each glider’s momentum is its mass multiplied by its velocity. In a collision the gliders push on each other with equal and opposite forces for the same time, so whatever momentum one loses, the other gains. The total stays the same whether they bounce, stick or push apart.',
 tr=['Give both gliders the same mass, with B at rest, and choose Elastic. What happens to A?','Choose Stick together. Use the momentum equation to predict the final velocity, then check it.','Choose Explosion with masses of 1.0 kg and 2.0 kg. How do the two speeds compare?','Which quantity changes in the sticky collision: total momentum or total kinetic energy?'],
 eq=('A 2.0 kg trolley moving at 3.0 m/s collides with a stationary 1.0 kg trolley. They stick together. Calculate their velocity just after the collision.',3,'Paper 4',['Momentum before = 2.0 × 3.0 = 6.0 kg m/s','6.0 = (2.0 + 1.0) × v','v = 2.0 m/s in the original direction']),
 cm=('Momentum is lost when objects stick together.','Total momentum is conserved in every collision with no outside force. It is kinetic energy that decreases when objects stick together.'),
 q=[(E,'Calculate the momentum of a 0.15 kg ball moving at 20 m/s.',2,['0.15 × 20','= 3.0 kg m/s']),(E,'State the principle of conservation of momentum.',2,['Total momentum before = total momentum after','If no external force acts on the system']),
    (M,'A resultant force of 12 N acts on a 3.0 kg object for 2.0 s. Calculate the change in its velocity.',2,['Impulse = 12 × 2.0 = 24 N s','Δv = 24 ÷ 3.0 = 8.0 m/s']),
    (X,'Explain, using momentum, how a car’s crumple zone reduces the force on a passenger in a crash.',3,['The change in momentum is the same','The crumple zone increases the time taken to stop','Force = change in momentum ÷ time, so the force is smaller'])],
 de=[('Momentum','Mass × velocity. A vector. Unit: kg m/s.'),('Impulse','Force × time for which the force acts, equal to the change in momentum. Unit: N s.'),('Resultant force','Change in momentum per unit time.')],
 eqn=[('p = mv','Momentum is mass multiplied by velocity'),('FΔt = Δ(mv)','Impulse equals change in momentum'),('F = Δp ÷ Δt','Resultant force is the rate of change of momentum')],
 faq=[('Why do I need plus and minus signs?','Momentum is a vector. Choose one direction as positive, and give anything moving the other way a negative velocity.'),('How can an explosion conserve momentum?','Before it, everything is at rest, so the total is zero. Afterwards the two momenta are equal in size and opposite in direction, so they still add to zero.')],
 rel=['motion','energy-stores','moments'],
 body='''## The big idea

**p = mv**. With no outside force, **total momentum before = total momentum after**.

## Method for collision questions

1. Choose a **positive direction**.
2. Write the total momentum **before**.
3. Write the total momentum **after**, with the unknown in it.
4. Set them equal and solve. A negative answer means the other direction.

## Exam checklist

- Impulse **FΔt = change in momentum**.
- Air bags, crumple zones and crash mats **increase the time**, so the force is smaller.
- Stick together: use the **combined mass** after the collision.''')
add(slug='particle-model',title='Particles as a substance is heated',ch='thermal-physics',syl=[('0625','2.1'),('Edexcel','5c')],sim='particles-heating',
 summary='Heat ice until it melts and boils, and watch what 216 particles do at every stage.',
 seeing='In the solid the particles vibrate about fixed positions. As energy is supplied they vibrate faster and the temperature rises. While the ice melts, the energy goes into separating particles from their neighbours, so the temperature stays constant. The same happens during boiling.',
 tr=['Press Play and watch the temperature while the ice melts. What does the graph do?','Drag the energy slider to the liquid stage. How is the arrangement different from the solid?','Compare the movement of the particles in the liquid and in the gas.','Which takes more energy here: melting or boiling?'],
 eq=('Describe the arrangement, separation and motion of the particles in a gas.',3,'Paper 3',['Random arrangement, with no pattern','Far apart compared with a liquid or solid','Move randomly at high speed in all directions']),
 cm=('Particles get bigger when a substance is heated.','The particles stay the same size. They move more and end up further apart, so the substance as a whole expands.'),
 q=[(E,'Name the change of state from gas to liquid, and from solid to liquid.',2,['Gas to liquid: condensation','Solid to liquid: melting']),(E,'State the temperature, in °C, at which particles have the least kinetic energy.',1,['−273 °C (absolute zero)']),
    (M,'Convert 27 °C to kelvin.',1,['27 + 273 = 300 K']),
    (X,'A fixed mass of gas has a volume of 60 cm³ at a pressure of 100 kPa. It is compressed at constant temperature to 20 cm³. Calculate the new pressure.',2,['100 × 60 = p × 20','p = 300 kPa'])],
 de=[('Absolute zero','The lowest possible temperature, −273 °C or 0 K, at which particles have the least kinetic energy.'),('Brownian motion','The random movement of microscopic particles caused by collisions with fast-moving molecules.'),('Gas pressure','The force per unit area caused by particles colliding with the walls of the container.')],
 eqn=[('pV = constant','For a fixed mass of gas at constant temperature'),('T (in K) = θ (in °C) + 273','Converting between Celsius and kelvin')],
 faq=[('Why does the temperature stay constant during melting?','The energy supplied is used to overcome the forces between particles, not to make them move faster. Temperature depends on how fast they move.'),('Why does heating a sealed gas raise its pressure?','The particles move faster, so they hit the walls harder and more often. That gives a larger force on each unit of area.')],
 rel=['specific-heat-capacity','heat-transfer','density'],
 body='''## The big idea

Everything is made of particles that are always moving. **Temperature** is linked to the average **kinetic energy** of the particles.

## The three states

| | Solid | Liquid | Gas |
|---|---|---|---|
| Arrangement | Regular pattern | Random | Random |
| Separation | Touching | Touching or very close | Far apart |
| Motion | Vibrate in place | Slide past each other | Fast and random |

## Exam checklist

- During a change of state the temperature is **constant**.
- **T (K) = θ (°C) + 273**.
- At constant temperature, **p₁V₁ = p₂V₂**.''')
add(slug='specific-heat-capacity',title='Measuring specific heat capacity',ch='thermal-physics',syl=[('0625','2.2.2'),('Edexcel','5c'),('9702','14.3')],sim='heat-capacity',
 summary='Heat a block of aluminium, copper or iron in 3D, plot its temperature, and calculate its specific heat capacity.',
 seeing='The heater supplies the same energy every second, so the temperature climbs steadily. Copper warms fastest because it needs the least energy per kilogram for each degree. Take the insulation off and some energy escapes to the room, so the calculated value of c is too high.',
 tr=['Run aluminium with the insulation on. Compare the measured value of c with the true value.','Take the insulation off and run it again. Is the measured c too high or too low, and why?','Double the power of the heater from 30 W to 60 W. What happens to the temperature rise?','Which metal warms most in 10 minutes? Link this to its specific heat capacity.'],
 eq=('A 40 W heater warms a 0.80 kg metal block for 300 s. The temperature rises from 21 °C to 54 °C. Calculate the specific heat capacity of the metal.',4,'Paper 4',['Energy = Pt = 40 × 300 = 12 000 J','Δθ = 54 − 21 = 33 °C','c = 12 000 ÷ (0.80 × 33)','= 450 J/(kg °C) (455)']),
 cm=('A higher specific heat capacity means it heats up faster.','It means the opposite. A substance with a high c needs more energy for each degree, so it warms and cools slowly. Water is the best-known example.'),
 q=[(E,'State what is meant by specific heat capacity.',2,['Energy required per unit mass','per unit temperature increase']),(E,'State one way to reduce energy loss from the block in this experiment.',1,['Wrap it in an insulating material']),
    (M,'Calculate the energy needed to heat 2.0 kg of water from 20 °C to 100 °C. c = 4200 J/(kg °C).',2,['2.0 × 4200 × 80','= 672 000 J (670 kJ)']),
    (X,'Explain, in terms of particles, why the temperature of a metal block rises when it is heated.',2,['Its internal energy increases','The average kinetic energy of its particles increases'])],
 de=[('Specific heat capacity','The energy required per unit mass per unit temperature increase. Unit: J/(kg °C).'),('Internal energy','The total energy of the particles in an object.')],
 eqn=[('c = ΔE ÷ (mΔθ)','Specific heat capacity'),('ΔE = mcΔθ','Energy needed for a temperature change'),('E = Pt','Energy supplied by the heater')],
 faq=[('Why is my measured value too high?','Some of the energy from the heater warms the surroundings. You count it all as energy given to the block, so E is too big and c comes out too high.'),('Why put oil in the thermometer hole?','It fills the air gap, so the thermometer is in better thermal contact with the block.')],
 rel=['particle-model','heat-transfer'],
 body='''## The big idea

**Specific heat capacity** tells you how much energy 1 kg needs for a rise of 1 °C: **c = ΔE ÷ (mΔθ)**.

## The experiment

1. Measure the **mass** of the block and its **starting temperature**.
2. Switch on the heater and time it. Energy = **power × time**.
3. Switch off and record the **highest** temperature reached.
4. Calculate **c = ΔE ÷ (mΔθ)**.

## Exam checklist

- Use **kilograms** and a temperature **change**, not a final temperature.
- Energy lost to the surroundings makes the measured c **too high**.
- Improve it with **insulation** and a lid.''')
add(slug='heat-transfer',title='Conduction race: which rod wins?',ch='thermal-physics',syl=[('0625','2.3.1'),('Edexcel','4b')],sim='conduction-rods',
 summary='Heat four rods at one end and watch wax-held pins drop as energy conducts along copper, aluminium, iron and glass.',
 seeing='Each pin is held on with wax that melts at 55 °C. The pins fall first from the rods that conduct best. Metals conduct well because free electrons move through them and carry energy quickly. Glass has no free electrons, so energy passes along it only by slow particle vibrations.',
 tr=['Predict the order in which the rods will lose all their pins, then watch.','Compare the times for copper and iron to lose their first pin.','Does the glass rod lose any pins in 10 minutes? Explain.','Turn off the red colouring. How would you judge the best conductor in a real experiment?'],
 eq=('Explain why metals are good thermal conductors.',3,'Paper 4',['Metals contain free (delocalised) electrons','The electrons gain kinetic energy at the hot end and move through the metal','They collide with particles further along and transfer energy to them']),
 cm=('Metal feels cold because its temperature is lower.','A metal spoon and a wooden spoon in the same room are at the same temperature. The metal feels colder because it conducts energy away from your hand faster.'),
 q=[(E,'Name the three methods of thermal energy transfer.',3,['Conduction','Convection','Radiation']),(E,'State the colour and texture of surface that is the best emitter of infrared radiation.',1,['Dull black']),
    (M,'Explain how a convection current forms in a pan of water heated from below.',3,['Water at the bottom is heated and expands','It becomes less dense and rises','Cooler, denser water sinks to take its place']),
    (X,'A vacuum flask keeps a drink hot. Explain how the vacuum and the silvered walls reduce energy transfer.',2,['The vacuum stops conduction and convection, which need particles','Silvered surfaces are poor emitters and good reflectors of infrared radiation'])],
 de=[('Conduction','Transfer of thermal energy through a material without the material itself moving.'),('Convection','Transfer of thermal energy in a liquid or gas by movement caused by differences in density.'),('Thermal radiation','Infrared radiation, emitted by all objects. It does not need a medium.')],
 eqn=[],
 faq=[('Why are gases poor conductors?','Their particles are far apart, so collisions that pass on energy happen much less often than in a solid or liquid.'),('How is this a fair test?','The rods have the same length, thickness and heating, and the pins are in the same places. Only the material changes.')],
 rel=['specific-heat-capacity','particle-model'],
 body='''## The big idea

Thermal energy moves from **hotter to colder**. In solids it travels by **conduction**. Metals are the best conductors because they have **free electrons**.

## Three ways to transfer thermal energy

| | Needs particles? | Where |
|---|---|---|
| Conduction | Yes | Mainly solids, best in metals |
| Convection | Yes | Liquids and gases |
| Radiation | No | Anywhere, even through a vacuum |

## Exam checklist

- For convection, always say **expands, less dense, rises**.
- **Dull black**: best absorber and emitter. **Shiny white or silver**: worst absorber and emitter, best reflector.
- Trapped air is a good insulator because it is a poor conductor and cannot form **convection currents**.''')

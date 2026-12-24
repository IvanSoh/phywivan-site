#!/bin/bash
S=/home/claude/phywivan-site/public/sims; cd /home/claude/labkit
while read a b t; do [ -f $a.py ] && python3 mkweb.py $a.py $S/$b/index.html "$t" >/dev/null && echo $b; done <<L
vectors adding-forces Adding two forces
projectile projectile-motion Projectile motion
upthrust upthrust-lab Upthrust
ramp ramp-efficiency Ramp and efficiency
stretch young-modulus Young modulus
ivchar iv-characteristics I-V characteristics
emfr internal-resistance Internal resistance
circle circular-motion Circular motion
orbits satellite-orbits Satellite orbits
gas ideal-gas Ideal gas
piston first-law First law of thermodynamics
shm simple-harmonic Simple harmonic motion
plates electric-deflection Electric field deflection
capdis capacitor-discharge Capacitor discharge
rectify rectifier Rectification and smoothing
photo photoelectric Photoelectric effect
ultra ultrasound-scan Ultrasound scan
star star-radius Star radius
L

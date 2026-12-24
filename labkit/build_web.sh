#!/bin/bash
# lab spec -> site sim folder
S=/home/claude/phywivan-site/public/sims; cd /home/claude/labkit
while read a b t; do python3 mkweb.py $a.py $S/$b/index.html "$t" >/dev/null && echo ok $b; done <<L
pendulum pendulum-timing Timing a pendulum
motion car-journey Car journey
weight mass-weight Mass and weight
lever seesaw Seesaw and moments
momentum air-track Air track collisions
thermal particles-heating Particles and heating
heating heat-capacity Specific heat capacity
conduction conduction-rods Conduction in rods
light light-block Refraction and total internal reflection
emspec em-spectrum Electromagnetic spectrum
sound sound-wave Sound wave
magnet magnetic-fields Magnetic fields
wire inside-a-wire Inside a wire
circuit series-parallel Series and parallel circuits
safety fuse-earth Fuse and earth wire
pressure liquid-pressure Pressure in a liquid
density float-or-sink Float or sink
energy energy-track Energy on a track
waves ripple-tank Ripple tank
rutherford alpha-scattering Alpha scattering
L

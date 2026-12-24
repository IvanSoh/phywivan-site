#!/bin/bash
# emu.sh <slug> <canvas project dir> <LabName> <blob id> [extra clicks...]
# Shows the lab artboard alone in the real viewer (local copy), prints errors, leaves screenshots under /opt/frame-emulator/run/look-*
slug=$1; src=$2; lab=$3; bid=$4; shift 4
TF=/opt/frame-emulator/run/type-eisrt9o4
T=$(mktemp -d -p /opt/frame-emulator/run); mkdir -p $T/project
cp "$src"/*.dc.html $T/project/
python3 -c "
import json;c=json.load(open('$src/canvas.json'));c['launch']={'view':'focused','file':'$lab.dc.html'};json.dump(c,open('$T/project/canvas.json','w'))"
chmod -R a+rX $T
sha=$(sha256sum /home/claude/three-iife/three-r186-orbit.min.js | cut -d' ' -f1)
U=$(/usr/bin/python3 -I /mnt/skills/examples/artifact-emulator/scripts/uploads.py <<EOF | python3 -c "import sys,json;print(json.load(sys.stdin)['uploads'])"
{"slug": "$slug", "source": "$T/project", "files": [{"id": "$bid", "from": "/home/claude/three-iife/three-r186-orbit.min.js", "sha256": "$sha"}]}
EOF
)
/usr/bin/python3 -I /mnt/skills/examples/artifact-emulator/scripts/auto_look.py see --type-files "$TF" --project "$T/project" --contract '0.2.47' --uploads "$U" "$@" 2>&1 | sed -n '/"errors"/,/"outline"/p' | grep -v "Google Fonts\|outline" | cut -c1-400
ls -td /opt/frame-emulator/run/look-* | head -1

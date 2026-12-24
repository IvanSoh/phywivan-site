#!/usr/bin/env python3
"""integrate.py <canvas_project_dir> <LabName> <blob_url> <js show expression> <title> [spec.py]
Builds the lab file (if spec given), adds the three.js head line, inserts the dc-import before </main>
behind a show flag, and adds a board entry to canvas.json."""
import json, sys, subprocess, os, re
d, name, blob, expr, title = sys.argv[1:6]
spec = sys.argv[6] if len(sys.argv) > 6 else None
if spec:
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'mklab.py'), spec, f'{d}/{name}.dc.html', blob], check=True)
m = f'{d}/Main.dc.html'; t = open(m).read()
flag = 'show3d' + name
def R(a, b):
    global t
    assert t.count(a) == 1, (a[:50], t.count(a)); t = t.replace(a, b)
if blob not in t:
    R('<script src="./support.js"></script>\n</head>', f'<script src="./support.js"></script>\n<script src="{blob}"></script>\n</head>')
if flag not in t:
    R('      </sc-if>\n    </main>', f'''      </sc-if>

      <sc-if value="{{{{ {flag} }}}}" hint-placeholder-val="{{{{ false }}}}">
        <dc-import name="{name}" hint-size="100%,1000px"></dc-import>
      </sc-if>
    </main>''')
    R('    return Object.assign({\n', f'    return Object.assign({{\n      {flag}: {expr},\n')
open(m, 'w').write(t)
c = json.load(open(f'{d}/canvas.json'))
key = f'{name}.dc.html'
if key not in c['boards']:
    right = max(b['x'] + b['w'] for b in c['boards'].values())
    c['boards'][key] = {"x": right + 80, "y": 0, "w": 1100, "h": 1000, "title": '3D lab: ' + title, "is_interactive": True}
    c['order'].append(key)
json.dump(c, open(f'{d}/canvas.json', 'w'), ensure_ascii=False)
# syntax check of both scripts
for f in (m, f'{d}/{name}.dc.html'):
    js = re.search(r'data-dc-script[^>]*>(.*?)</script>', open(f).read(), re.S).group(1)
    open('/tmp/_chk.js', 'w').write('class DCLogic{constructor(){this.props={};this.P={};}setState(o){Object.assign(this.state,o)}}\n' + js + '\nconst c=new Component(); c.P={}; c.renderVals();')
    r = subprocess.run(['node', '/tmp/_chk.js'], capture_output=True, text=True)
    print(os.path.basename(f), 'OK' if r.returncode == 0 else r.stderr[:600])

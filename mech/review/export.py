"""Builds site/review/model.json for the design review page from the model, parts.json and steps.json.
Run: python3 check.py && python3 export.py"""
import os, sys, json, base64, pickle, array
import model
from build123d import *
HERE = model.HERE; Q = 500     # positions stored as int16, 1/500 mm
sys.path[:0] = [os.path.join(HERE, '../pdr')]
info = json.load(open(os.path.join(HERE, 'parts.json'))); steps = json.load(open(os.path.join(HERE, 'steps.json')))
M = pickle.load(open(os.path.join(HERE, 'out/model.pkl'), 'rb')) if os.path.exists(os.path.join(HERE, 'out/model.pkl')) else model.build()
b64 = lambda a: base64.b64encode(a.tobytes()).decode()
def mesh(s):
    s.mesh(.06, .25); P, I = array.array('h'), array.array('H')
    for f in s.faces():
        v, t = f.tessellate(.06, .25); n = len(P)//3
        for q in v: P.extend((round(q.X*Q), round((q.Y-27)*Q), round((q.Z-43)*Q)))   # centred, so it fits int16
        for a in t: I.extend(n+i for i in a)
    assert len(P)//3 < 65536
    return P, I
DENS = {'Recycled PETG': 1.27e-3, 'Mild steel': 7.85e-3, 'Acrylic': 1.19e-3, 'Steel': 7.85e-3, 'Brass': 8.4e-3}
out, tris, W, G = {}, 0, 0, [0, 0, 0]
for k, ps in M.items():
    d = info['parts'][k]; pc = []
    for s, c in ps:
        P, I = mesh(s); tris += len(I)//3; x = s.center(CenterOf.MASS)
        pc.append({'c': c, 'p': b64(P), 'i': b64(I), 's': 1 if x.X > 0 else -1})
    vol = sum(s.volume for s, _ in ps); cm = [sum(s.volume*tuple(s.center(CenterOf.MASS))[i] for s, _ in ps)/vol for i in range(3)]
    g = d.pop('g_', None)
    if g is None: g = vol*DENS.get(d.get('mat'), 0)
    if g: d['w'] = round(g, 1 if g < 20 else None)
    if 'size' not in d and k not in ('contacts', 'pads'):
        one = ps[0][0] if d['q'] > 1 and d.get('mat') else Compound(children=[s for s, _ in ps])
        b = one.bounding_box().size; v = sorted((b.X, b.Y, b.Z), reverse=True); d['size'] = ' x '.join(f'{q:.1f}' for q in v) + (' each' if d['q'] > 1 and d.get('mat') else '')
    d['c'] = [round(q, 1) for q in cm]; W += g; G = [G[i]+g*cm[i] for i in range(3)]
    out[k] = pc
G = [q/W for q in G]
import balance_check as bc
W2, y, z = W+20, (G[1]*W+20*22)/(W+20), (G[2]*W+20*42)/(W+20)   # 20 g of wire and solder at the case centre
bal = bc.analyse('slope', (y, z), W2)
print(f'{tris} triangles; {W2:.0f} g with 20 g of wiring; centre y {y:.1f} z {z:.1f}'); print(bal)
info['total'] = round(W2); info['cg'] = [round(G[0]*W/W2, 1), round(y, 1), round(z, 1)]
info['steps'] = steps; info['mesh'] = out; info['q'] = Q
p = os.path.join(HERE, '../../site/review/model.json')
json.dump(info, open(p, 'w'), separators=(',', ':'), ensure_ascii=False); print(os.path.getsize(p)//1024, 'KB')

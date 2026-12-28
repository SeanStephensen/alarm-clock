"""Checks the review model: parts that overlap, parts outside the case, and whether each part
can slide into place in build order. Writes out/checks.json. Run: python3 check.py"""
import os, sys, json, itertools, pickle, subprocess
from build123d import *
import model
from model import box, HERE
# build order and the way each group goes in (unit vector, distance): the start is final - dir*dist
ORDER = json.load(open(os.path.join(HERE, 'steps.json')))
def bb(s):
    b = s.bounding_box(); return (b.min.X, b.max.X, b.min.Y, b.max.Y, b.min.Z, b.max.Z)
def hit(a, b, m=.05): return all(a[2*i]+m < b[2*i+1] and b[2*i]+m < a[2*i+1] for i in range(3))
def vol(a, b):
    r = a & b
    if r is None: return 0
    try: return r.volume
    except AttributeError: return sum(x.volume for x in r)
def clash(A, B, d=(0, 0, 0)):
    v = 0
    for s, _ in A:
        s = Pos(*d)*s if any(d) else s; p = bb(s)
        for t, _ in B:
            if hit(p, bb(t)): v += vol(s, t)
    return v
CACHE = os.path.join(HERE, 'out/model.pkl')
def pair(k): return k, round(clash(M[k[0]], M[k[1]]), 1)
def path(a):
    p, d, dist, inside, lift = a; worst = (0, None, 0)
    n = max(4, int(dist/8))
    for i in range(1, n+1):
        off = [-c*dist*i/n + (lift if k == 2 else 0) for k, c in enumerate(d)]
        for q in inside:
            v = clash(M[p], M[q], off)
            if v > worst[0]: worst = (round(v, 1), q, round(dist*i/n))
    return p, worst
def jobs():
    j, done = [], []
    for st in ORDER:
        dirs = st.get('dirs', {}); dist = st.get('dist', 60)
        for p in st['adds']:
            d = dirs.get(p, st.get('dir'))
            if d and p not in st.get('fixed', []): j.append((p, d, dist, st.get('bench') or done + st.get('fixed', []), st.get('lift', {}).get(p, 0)))
        for p in st.get('moves', []): j.append((p, st['dir'], dist, [q for q in done if q not in st['moves']], 0))
        done = done + st['adds']
    return j, done
def shard(i, n):
    j, _ = jobs(); ks = list(itertools.combinations(M, 2))
    json.dump([[r for r in map(pair, ks[i::n]) if r[1] > 1], [r for r in map(path, j[i::n]) if r[1][0] > 1]], open(CACHE+f'.{i}', 'w'))
if len(sys.argv) > 2:                      # a worker: forked OpenCascade hangs, so workers are fresh processes
    M = pickle.load(open(CACHE, 'rb')); shard(int(sys.argv[1]), int(sys.argv[2]))
elif __name__ == '__main__':
    M = model.build(); pickle.dump(M, open(CACHE, 'wb')); N = 4
    ps = [subprocess.Popen([sys.executable, __file__, str(i), str(N)]) for i in range(N)]
    assert not any(p.wait() for p in ps)
    ov, pt = [], []
    for i in range(N): a, b = json.load(open(CACHE+f'.{i}')); ov += a; pt += b; os.remove(CACHE+f'.{i}')
    print('OVERLAPS'); [print(' ', *k, v, 'mm3') for k, v in ov]
    print('BLOCKED ON THE WAY IN'); [print(' ', *r) for r in pt]
    print('not in any step:', set(M)-set(jobs()[1]))
    # inside the case: 2 mm wall check on the unsoftened shape
    room = offset(model.outer(soft=False), amount=-1.9)
    for n, ps_ in M.items():
        if n in ('face', 'body', 'cover', 'sticker', 'screws', 'screen', 'frame', 'top_lights', 'pads', 'fl_leds', 'steel_plate', 'steel_strip', 'inserts', 'light_bar'): continue
        out = sum(s.volume - vol(s, room) for s, _ in ps_)
        if out > 1: print('  into the wall:', n, round(out, 1), 'mm3')
    json.dump({'overlaps': ov, 'blocked': pt}, open(os.path.join(HERE, 'out/checks.json'), 'w'), indent=1)

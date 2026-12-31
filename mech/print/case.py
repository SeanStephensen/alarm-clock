"""Writes the printed parts of one clock from the review model: STL files in out/, sizes and weights.
For sizing, pricing and test prints. Release files come at the CDR. Run mech/review/check.py first, then
python3 case.py (needs build123d)."""
import os, sys, json, pickle
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, '../review')]
from build123d import *
PRINTED = {'face': 1, 'body': 1, 'frame': 1, 'cradles': 2, 'speaker_box': 1, 'collar': 1, 'rack': 1, 'light_bar': 1, 'light_mask': 1}
M = pickle.load(open(os.path.join(HERE, '../review/out/model.pkl'), 'rb')); info, g = {}, 0
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
for k in PRINTED:
    for i, (s, _) in enumerate(M[k]):
        n = k+('_'+'LR'[i] if len(M[k]) > 1 else ''); b = s.bounding_box().size; w = s.volume*1.27e-3; g += w
        assert len(s.solids()) == 1 and s.is_valid, n
        info[n] = dict(size=[round(q, 1) for q in b], grams=round(w, 1))
        print(f'{n:12} {b.X:6.1f} x {b.Y:5.1f} x {b.Z:5.1f} mm {w:6.1f} g'); export_stl(s, os.path.join(HERE, 'out', n+'.stl'), tolerance=.05, angular_tolerance=.15)
json.dump(info, open(os.path.join(HERE, 'out/case.json'), 'w'), indent=1); print(len(info), 'pieces,', round(g), 'g')

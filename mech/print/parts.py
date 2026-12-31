"""Printed test samples for Vak, and two base shapes (screen frame, battery cradle) that mech/review/model.py
starts from. The case itself is drawn in mech/review/model.py; case.py writes its print files.
Run from this folder: python3 parts.py (needs build123d). STL files go to out/ (not tracked)."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '../concept'), os.path.join(HERE, '../pdr')]
from build123d import *
from vak import outer

WALL = 2.0
SKIN = 0.8                 # case skin over the hidden lights (R-36, R-36b)
PETG = 1.27e-3             # g per mm3

def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0+x1)/2, (y0+y1)/2, (z0+z1)/2) * Box(x1-x0, y1-y0, z1-z0)
def rod(x, z, r, y0, y1):  # cylinder along y
    return Pos(x, (y0+y1)/2, z) * Rot(90, 0, 0) * Cylinder(r, y1-y0)

def build():
    body = outer()
    hard = outer(soft=False)
    room = offset(hard, amount=-WALL)
    room1 = offset(hard, amount=-1.0)

    # Screen frame: locates the 4.2 in e-paper (91 x 77) or the 4.4 in memory LCD (94.8 x 75.2)
    f = box(-47.4, 47.4, 3.6, 7.0, 5.2, 84.9)
    f -= box(-47.4, 47.4, 3.6, 5.3, 5.6, 85)         # panels: e-paper z 7.4-85, memory LCD z 5.6-81.4
    f += box(-47.4, -45.9, 3.6, 5.3, 5.2, 12) + box(45.9, 47.4, 3.6, 5.3, 5.2, 12)
    f -= box(-38, 38, 3, 8, 16, 70)                 # open middle: weight, ribbon
    frame = f & room1

    def cradle(sx):
        c = box(17.2, 37.3, 9, 29.8, 8.2, 79.8)
        c -= Pos(27.25, 20.2, 44) * Cylinder(9.4, 68.4) + box(17.85, 36.65, 20.2, 31, 9.8, 78.2)
        for z in (9.2, 78.8):                       # slots for bought metal contacts
            c -= box(22.5, 32, 16, 31, z-0.4, z+0.4)
        return c if sx > 0 else mirror(c, about=Plane.YZ)

    # Small flat sample to test touch and the light glow before the whole case is printed
    test = box(-40, 40, 0, 40, 0, 2) - box(-34, -2, 8, 32, SKIN, 3) + (box(-40, 40, 0, 40, 0, 12) - box(-38, 38, 2, 38, 0, 13))
    # Hexagon light test: three sizes across (4.5, 5.5, 6.5 mm), three skins down (0.6, 0.8, 1.0 mm), and a fourth
    # row with a plain thin strip for soft dots. Lay it top face down; a white bar with three lights rests on the
    # rails and moves from row to row, so the lights sit 2.3 mm under the skin, as in the clock.
    hx = lambda x, y, af, z0, z1: extrude(Pos(x, y, z0) * RegularPolygon(af/3**.5, 6, rotation=30), amount=z1-z0)
    ht = box(-23, 23, 0, 56, 0, 2) + box(-23, -21, 0, 56, 0, 5) + box(21, 23, 0, 56, 0, 5)
    mk = box(-20.6, 20.6, .5, 42, 0, .55)
    for x, af in ((-13, 4.5), (0, 5.5), (13, 6.5)):
        for y, sk in ((7, .6), (21, .8), (35, 1.0)): ht -= hx(x, y, af, sk, 3); mk -= hx(x, y, af, -1, 1)
    ht -= box(-20, 20, 44.5, 53.5, SKIN, 3)
    return {
        'hex_test': ht, 'hex_test_mask': mk, 'hex_test_bar': box(-22.8, 22.8, 0, 8, 0, 1),
        'frame': frame, 'cradle_R': cradle(1), 'cradle_L': cradle(-1), 'test_sample': test}

TESTS = ('test_sample', 'hex_test', 'hex_test_mask', 'hex_test_bar')

def main():
    parts = build(); info = {}
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    for n in TESTS:
        p = parts[n]
        b = p.bounding_box().size
        info[n] = dict(size=[round(b.X, 1), round(b.Y, 1), round(b.Z, 1)], grams=round(p.volume*PETG, 1), solids=len(p.solids()))
        print(f"{n:12} {b.X:6.1f} x {b.Y:5.1f} x {b.Z:5.1f} mm  {p.volume*PETG:5.1f} g  solids {len(p.solids())}")
        export_stl(p, os.path.join(HERE, 'out', n + '.stl'), tolerance=0.05, angular_tolerance=0.15)
    json.dump(info, open(os.path.join(HERE, 'out', 'sizes.json'), 'w'), indent=1)

if __name__ == '__main__':
    main()

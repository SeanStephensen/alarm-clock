"""Proposed split of the approved Vak case into printed parts (scoping, not a print release).
Builds each part inside the approved outer shape, checks that no two parts and no
packaged component overlap, and prints each part's bounding box and weight.
Run from this folder: python3 parts.py (needs build123d). STL files go to out/ (not tracked)."""
import os, sys, itertools, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '../concept'), os.path.join(HERE, '../pdr')]
from build123d import *
from vak import outer, port_cut, grille_cut, H, D
import package

WALL = 2.0
FLOOR = 1.65               # printed floor under the steel
SKIN = 0.8                 # case skin over the hidden lights (R-36, R-36b)
SEAM = 32.0                # front/back seam sits on the creases the shape already has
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

    shell = body - room - box(-44.1, 44.1, 1.95, 30.6, FLOOR, 3)   # seat for the steel floor plate
    half = box(-60, 60, -5, SEAM, -5, 95)
    front = shell & half
    front -= box(-45.3, 45.3, -1, 5, 8.9, 77.1)     # flush cover and light guide opening
    front -= box(-47.6, 47.6, 3.4, 7.2, 5, 85)  & room1  # 1 mm walls at the frame
    front -= box(-16.5, 16.5, 14.5, 23.5, 80, H-SKIN)
    for x in (-12, 12):                             # bosses for M2.5 threaded inserts
        b = box(x-3.4, x+3.4, 27.2, SEAM, 8.2, 14.6) + box(x-3.4, x+3.4, 30.7, SEAM, 1, 8.2)   # clears the steel
        front += b - rod(x, 11.2, 1.9, 27, 33)

    back = shell - half
    back -= port_cut()
    for c in grille_cut(): back -= c                # speaker holes and temperature vent, from the approved shape
    for x in (-28, 28):                             # thin skin over the back glow lights
        back -= box(x-6, x+6, 48, D-SKIN, 42, 53)
    # Temperature sensor pocket: covers the four vent holes, with a wall between it and the light above
    pocket = box(-34, -19, 45, 60, 33, 42) - box(-33, -20, 44, D-WALL, 34, 41)
    back += (pocket & hard) - box(-33, -20, 44, D+1, 34, 41)
    for x in (-12, 12):                             # screws, sunk below the resting flat
        back += (box(x-3.6, x+3.6, SEAM, 39, 5, 14.6) & body)
        back -= rod(x, 11.2, 1.4, 31, 60) + rod(x, 11.2, 2.6, 35, 60)
    for x in (-27, 27):                             # tabs that hook under the front's top wall
        back += box(x-6, x+6, 26, 36, 81.2, 82.9) & body

    def cradle(sx):
        c = box(17.2, 37.3, 9, 29.8, 8.2, 79.8)
        c -= Pos(27.25, 20.2, 44) * Cylinder(9.4, 68.4) + box(17.85, 36.65, 20.2, 31, 9.8, 78.2)
        for z in (9.2, 78.8):                       # slots for bought metal contacts
            c -= box(22.5, 32, 16, 31, z-0.4, z+0.4)
        return c if sx > 0 else mirror(c, about=Plane.YZ)

    tray = box(-16.6, 16.6, 9, 29.2, 33.2, 34.8) - box(-13, 13, 8, 30, 33, 35)   # ledges on the steel; clock board between
    for s in (-1, 1): tray += box(min(s*15.2, s*16.6), max(s*15.2, s*16.6), 9, 29.2, 33.2, 78.6)
    for y in (15.2, 22.2): tray += box(-16, 16, y, y+0.8, 38.7, 43) + box(-16, 16, y, y+0.8, 70, 74)

    # Speaker box: sealed, its inside is the speaker's rear volume; the speaker mounts in the open ring
    sb = box(-21, 21, 31, 44, 21, 61) - box(-19.8, 19.8, 32.2, 42.8, 22.2, 59.8) - rod(0, 41, 18.5, 42, 46)

    bar = box(-17.0, 17.0, 13, 25, 78.8, 83.9) - box(-16.1, 16.1, 14.6, 23.4, 80, 85)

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
        'front': front, 'back': back, 'frame': frame, 'cradle_R': cradle(1), 'cradle_L': cradle(-1),
        'tray': tray, 'speaker_box': sb, 'light_bar': bar, 'test_sample': test}

TESTS = ('test_sample', 'hex_test', 'hex_test_mask', 'hex_test_bar')
def vol(s):
    if s is None: return 0
    try: return s.volume
    except AttributeError: return sum(x.volume for x in s)

def main():
    parts = build(); info = {}
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    for n, p in parts.items():
        b = p.bounding_box().size
        info[n] = dict(size=[round(b.X, 1), round(b.Y, 1), round(b.Z, 1)], grams=round(p.volume*PETG, 1), solids=len(p.solids()))
        print(f"{n:12} {b.X:6.1f} x {b.Y:5.1f} x {b.Z:5.1f} mm  {p.volume*PETG:5.1f} g  solids {len(p.solids())}")
        export_stl(p, os.path.join(HERE, 'out', n + '.stl'), tolerance=0.05, angular_tolerance=0.15)
    json.dump(info, open(os.path.join(HERE, 'out', 'sizes.json'), 'w'), indent=1)
    print('all parts of one clock', round(sum(v['grams'] for k, v in info.items() if k not in TESTS)), 'g')
    names = [n for n in parts if n not in TESTS]; ok = True
    for a, b in itertools.combinations(names, 2):
        v = vol(parts[a] & parts[b])
        if v > 1: ok = False; print(f'OVERLAP {a} / {b}: {v:.0f} mm3')
    # Bought parts, from the packaging check. The panels, speaker and sensor sit inside a printed part here.
    bought = {n: q for n, q in package.PARTS.items() if q and not n.startswith(('screen', 'speaker', 'SHT45'))}
    bought['temperature sensor'] = (-31.5, -21.5, 45, 51.5, 34.5, 40.5)
    for n, q in bought.items():
        q = q[:6]
        c = box(*q)
        for a in names:
            if n.startswith('cell') and 'cradle' in a: continue
            v = vol(parts[a] & c)
            if v > 1: ok = False; print(f'OVERLAP {a} / {n}: {v:.0f} mm3')
    print('fit OK' if ok else 'overlaps above')

if __name__ == '__main__':
    main()

"""Packaging check for the PDR: real parts as boxes inside the approved 2A case.
Checks that every part (plus a 2 mm wall) sits inside the case and that no two parts
overlap, then finds the centre of weight and where the steel must sit to hit the
balance target. Part sizes and weights are datasheet or typical values; the
breadboard confirms them. Run: python3 package.py (needs build123d)."""
import sys, itertools
sys.path.insert(0, '../concept')
from vak import outer, L, H, D, RC
from build123d import Vector, CenterOf

WALL = 2.0
G_TARGET = (19.4, 31.1)          # y, z: on the 45 deg line from the rocker centre RC
SHELL_G = 100.0                   # printed PETG case, 2-2.4 mm walls, estimate

# name: (x0, x1, y0, y1, z0, z1, grams)
STEEL = 7.85e-3                   # g per mm3
def steel(x0, x1, y0, y1, z0, z1):
    return (x0, x1, y0, y1, z0, z1, round((x1-x0)*(y1-y0)*(z1-z0)*STEEL))

# The two panels of R-31 with 0.3 mm holder clearance top and bottom. The 91.0 x 77.0 mm
# e-paper is the taller one; the 94.8 x 75.2 mm memory LCD is wider, so the folded ends
# hold its top lower (about z 81.5). Each is checked on its own (2026-12-26 fix: the old
# single 71 mm box was too short for either panel).
SCREENS = {
 'e-paper 4.2 in':        (-45.5, 45.5, 3.6, 7.0, 7.4, 85.0, 30),
 'memory LCD 4.4 in':     (-47.4, 47.4, 3.6, 7.0, 5.6, 81.4, 30),
}

# name: (x0, x1, y0, y1, z0, z1, grams). The folded ends cut the top back corners,
# so the cells stand upright towards the front, inboard of the folds.
PARTS = {
 'screen + holder (either panel)': SCREENS['e-paper 4.2 in'],
 'cell L in holder':  (-37.5, -17, 9, 30, 8, 80, 54),
 'cell R in holder':  ( 17, 37.5, 9, 30, 8, 80, 54),
 # Speaker faces back; its sealed box (y 31-44, about 16 cm3 inside) is its rear volume.
 # Raised 5 mm (2026-12-26, issue 109) so its face lines up with the grille at z 46-62;
 # 10 mm higher gives a weak third rest. The air gap y 44-51.5 behind it stays open.
 'speaker 40 mm, facing back, shallow box': (-21, 21, 31, 44, 21, 61, 30),
 'MCU board (FeatherS3)': (-12, 12, 9, 15, 39, 78, 8),
 'charger board (BQ25895)': (-15, 15, 16, 22, 39, 62, 6),
 'amp + IMU + gauge + RTC + sensor boards': (-15, 15, 23, 29, 39, 76, 14),
 # (the old 'rear chamber' in the top back corner sat between the speaker and its grille,
 # on the wrong side of the cone, and is removed; that corner stays open air)
 'SHT45 in its own walled vent pocket, beside the USB-C port': (-33, -20, 45, 51.5, 34, 41, 2),
 'back glow LED left (RGBW 5050 on 10 mm board, facing back)': (-33, -23, 47.5, 49.6, 42, 52, 1),
 'back glow LED right (RGBW 5050 on 10 mm board, facing back)': (23, 33, 47.5, 49.6, 42, 52, 1),
 'USB-C breakout (mid-mount), behind the speaker': (-9, 9, 45.5, 51.5, 35.5, 43.5, 3),
 '7 lights strip under the top': (-16, 16, 15, 23, 80, 82, 3),
 'steel between the cells': steel(-15, 15, 9, 27, 8, 33),
 # Adafruit 5189 RTC (25.4 x 17.8 mm), flat on top of the steel between the cells, coin
 # cell facing the front cell bay side so it can be swapped when the case is opened (R-70)
 'RTC board + CR1220 (ELEC015)': (-12.7, 12.7, 9.5, 27.3, 33.5, 38.5, 3),
 # Floor weight, all mild steel from standard flat bar (owner prefers steel, 2026-12-26):
 # a 1/4 x 7/8 in plate behind the screen, a 1/8 x 1/4 in strip under it, and two
 # 1/4 x 1/2 in bars beside the cells (outboard), low down. The printed floor under them
 # is 1.65 mm. Gives both rests with more margin than the copper version, no third rest.
 'steel floor plate 1/4 x 7/8 in, 88 mm long': steel(-44, 44, 8.35, 30.55, 1.65, 8.0),
 'steel floor strip 1/8 x 1/4 in under the screen, 88 mm long': steel(-44, 44, 2.0, 8.35, 1.65, 4.83),
 'steel side bar left 1/4 x 1/2 in, 20 mm long': steel(-44.35, -38, 9, 29, 8, 20.7),
 'steel side bar right 1/4 x 1/2 in, 20 mm long': steel(38, 44.35, 9, 29, 8, 20.7),
 'wiring, screws, feet': None,     # spread, counted at the case centre
}
THIN_EXTRA = {n: 1.2 for n in ('steel floor plate 1/4 x 7/8 in, 88 mm long',
              'steel floor strip 1/8 x 1/4 in under the screen, 88 mm long',
              'steel side bar left 1/4 x 1/2 in, 20 mm long', 'steel side bar right 1/4 x 1/2 in, 20 mm long')}   # plate sits on the printed floor (z 0-2), hidden
WIRING_G = 20.0

THIN = {'screen + holder (either panel)': 0.8}     # the 94.8 mm memory LCD leaves about 1 mm
                                                  # of side wall at its top back corners (folds)
def corners(b, w=WALL):
    x0, x1, y0, y1, z0, z1 = b
    return [Vector(x, y, z) for x in (x0 - w, x1 + w) for y in (y0 - w, y1 + w)
            for z in (max(z0 - w, 0.01), z1 + w)]

def overlap(a, b):
    return all(a[2*i] < b[2*i+1] and b[2*i] < a[2*i+1] for i in range(3))

def main():
    case = outer()
    ok = True
    for n, p in PARTS.items():
        if p is None: continue
        out = [c for c in corners(p[:6], THIN.get(n, THIN_EXTRA.get(n, WALL))) if not case.is_inside(c)]
        if out:
            ok = False; print('DOES NOT FIT:', n, 'corners outside', len(out))
    items = [(n, p) for n, p in PARTS.items() if p]
    for (na, a), (nb, b) in itertools.combinations(items, 2):
        if overlap(a[:6], b[:6]):
            ok = False; print('OVERLAP:', na, '/', nb)
    cc = case.center(CenterOf.MASS)
    m = SHELL_G + WIRING_G; my = (SHELL_G + WIRING_G) * cc.Y; mz = (SHELL_G + WIRING_G) * cc.Z
    for n, p in items:
        g = p[6]; m += g; my += g * (p[2] + p[3]) / 2; mz += g * (p[4] + p[5]) / 2
    st = sum(p[6] for n, p in items if 'steel' in n or 'copper' in n)
    gy, gz = my/m, mz/m
    import math
    lean = math.degrees(math.atan2(gy - RC[0], RC[1] - gz))   # where the curve alone would settle
    print(f'total {m:.0f} g (weights {st} g), centre of weight y {gy:.1f} z {gz:.1f}; target y {G_TARGET[0]} z {G_TARGET[1]}')
    print(f'the curve alone would settle at {lean:.0f} deg; the 20 mm flat catches it at 45 deg')
    print('fit OK' if ok else 'fit problems above')

if __name__ == '__main__':
    for name, box in SCREENS.items():
        print('==', name)
        PARTS['screen + holder (either panel)'] = box
        main()

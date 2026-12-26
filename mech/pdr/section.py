"""Side section of the final case with every internal part, upright and at 45 deg.
Writes mech/out/vak_section_upright.svg and vak_section_45.svg. Run: python3 section.py"""
import sys, math
sys.path.insert(0, '../concept')
import vak
from balance_check import profile
from package import PARTS

G = (19.9, 31.4)          # from package.py
S = 5.0                   # px per mm
COL = {'screen': '#9DB8D2', 'cell': '#A9C9A4', 'speaker': '#CDB0C9', 'board': '#E6C98A',
       'USB': '#6E6E6E', 'lights': '#F0C46A', 'steel': '#9A9A9A', 'floor': '#E9E1D2'}
SHORT = {  # part name -> (label, colour, behind the section?)
 'screen + holder (either panel)': ('screen and front light (4.2 or 4.4 in)', 'screen', 0),
 'cell L in holder': ('2 cells 18650, one at each end', 'cell', 1),
 'speaker 40 mm, facing back, shallow box': ('speaker 40 mm in its box, facing back', 'speaker', 0),
 'MCU board (FeatherS3)': ('MCU board', 'board', 0),
 'charger board (BQ25895)': ('2 A charger board', 'board', 0),
 'amp + IMU + gauge + RTC + sensor boards': ('amp, motion, gauge, clock, temp boards', 'board', 0),
 'speaker rear chamber, in the 45 deg top back corner': ('speaker rear chamber (extra room)', 'speaker', 0),
 'back glow LED left (RGBW 5050 on 10 mm board, facing back)': ('2 back glow LEDs, one each side of the speaker', 'lights', 1),
 'USB-C breakout (mid-mount), behind the speaker': ('USB-C port, mid-mount', 'USB', 0),
 '7 lights strip under the top': ('7 lights under the pads', 'lights', 0),
 'steel between the cells': ('steel block between the cells', 'steel', 0),
 'steel floor plate, 6 mm, enclosed on a 2 mm printed floor': ('steel floor plate 6 mm', 'steel', 0),
}

def rot(p, a):
    a = math.radians(a)
    return (p[0]*math.cos(a) + p[1]*math.sin(a), -p[0]*math.sin(a) + p[1]*math.cos(a))

def draw(ang, fn):
    P = profile('slope')
    W, Hh = 980, 560
    rp = [rot(p, ang) for p in P]
    zmin = min(p[1] for p in rp); ymin = min(p[0] for p in rp)
    ox = 110 - ymin*S; base = Hh - 50
    T = lambda q: (ox + rot(q, ang)[0]*S, base - (rot(q, ang)[1] - zmin)*S)
    poly = lambda pts: ' '.join('%.1f,%.1f' % T(p) for p in pts)
    box = lambda y0, y1, z0, z1: [(y0, z0), (y1, z0), (y1, z1), (y0, z1)]
    o = [f'<rect width="{W}" height="{Hh}" fill="#FAF8F3"/>',
         f'<line x1="20" y1="{base}" x2="{W-20}" y2="{base}" stroke="#777" stroke-width="2"/>',
         f'<polygon points="{poly(P)}" fill="#FFFFFF" stroke="#5A4630" stroke-width="2.5" stroke-linejoin="round"/>']
    # printed floor skin under the plate
    o.append(f'<polygon points="{poly(box(2, 29, 0.0, 2))}" fill="{COL["floor"]}" stroke="#5A4630" stroke-width=".8"/>')
    labels = []
    for n, (lab, c, behind) in SHORT.items():
        x0, x1, y0, y1, z0, z1, g = PARTS[n]
        dash = ' stroke-dasharray="5 3"' if behind else ''
        op = '.45' if behind else '.9'
        o.append(f'<polygon points="{poly(box(y0, y1, z0, z1))}" fill="{COL[c]}" fill-opacity="{op}" stroke="#333" stroke-width=".9"{dash}/>')
        labels.append((T(((y0+y1)/2, (z0+z1)/2)), lab + (f', {g} g' if c in ('steel',) else '')))
    labels.append((T((1, 1)), 'printed floor 2 mm under the plate (no steel shows)'))
    # pads on the top
    a, b = T((4, vak.H)), T((28, vak.H))
    o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#2F4F3E" stroke-width="6"/>')
    labels.append((T((16, vak.H)), 'three touch pads on the top'))
    # centre of weight
    g = T(G)
    o.append(f'<line x1="{g[0]:.1f}" y1="{g[1]:.1f}" x2="{g[0]:.1f}" y2="{base}" stroke="#B5523B" stroke-width="2" stroke-dasharray="6 4"/>')
    o.append(f'<circle cx="{g[0]:.1f}" cy="{g[1]:.1f}" r="7" fill="#B5523B" stroke="#fff" stroke-width="2"/>')
    labels.append((g, 'centre of weight (545 g)'))
    # leader labels down the right side, sorted by height
    labels.sort(key=lambda t: t[0][1])
    lx = max(T(p)[0] for p in P) + 50; n = len(labels); top, bot = 40, base - 10
    for i, ((px, py), t) in enumerate(labels):
        ty = top + i*(bot - top)/(n - 1)
        o.append(f'<polyline points="{px:.1f},{py:.1f} {lx-20},{ty:.1f} {lx-6},{ty:.1f}" fill="none" stroke="#888" stroke-width=".8"/>')
        o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2" fill="#555"/>')
        o.append(f'<text x="{lx}" y="{ty+5:.1f}" font-size="15" font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif" fill="#222">{t}</text>')
    if ang == 0:  # main dimensions
        def dim(p, q, txt, off, horiz):
            p, q = T(p), T(q)
            if horiz:
                y = p[1] + off
                o.append(f'<line x1="{p[0]:.1f}" y1="{y:.1f}" x2="{q[0]:.1f}" y2="{y:.1f}" stroke="#2F4F3E" stroke-width="1.2" marker-start="url(#a)" marker-end="url(#a)"/>')
                o.append(f'<text x="{(p[0]+q[0])/2:.1f}" y="{y-6:.1f}" font-size="14" text-anchor="middle" fill="#2F4F3E" font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif">{txt}</text>')
            else:
                x = p[0] + off
                o.append(f'<line x1="{x:.1f}" y1="{p[1]:.1f}" x2="{x:.1f}" y2="{q[1]:.1f}" stroke="#2F4F3E" stroke-width="1.2" marker-start="url(#a)" marker-end="url(#a)"/>')
                o.append(f'<text x="{x-8:.1f}" y="{(p[1]+q[1])/2:.1f}" font-size="14" text-anchor="end" fill="#2F4F3E" font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif">{txt}</text>')
        dim((0, 0), (vak.D, 0), f'{vak.D:.1f} deep', 30, True)
        dim((0, vak.H), (vak.SLOPE[1][0], vak.H), f'top flat {vak.SLOPE[1][0]:.0f}', -14, True)
        dim((0, 0), (0, vak.H), f'{vak.H:.0f} high', -14, False)
        o.append('<defs><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,2 L10,5 L0,8" fill="#2F4F3E"/></marker></defs>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}">' + ''.join(o) + '</svg>'
    open(fn, 'w').write(svg)

if __name__ == '__main__':
    draw(0, '../out/vak_section_upright.svg')
    draw(45, '../out/vak_section_45.svg')
    print('written')

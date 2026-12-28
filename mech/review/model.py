"""Vak design review model: every part of one clock at its real size, in its place.
Sizes come from the makers' product pages (see parts.json for each source). Coordinates are
those of mech/concept/vak.py: x to the right seen from the front, y back, z up, in mm."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, p) for p in ('../print', '../pdr', '../concept')]
from build123d import *
import parts as pp
from vak import outer, port_cut, grille_cut, label_cut, H, D, PORT_Z
box = pp.box

SPZ = 40.6          # speaker centre height
SEAM = 7.6          # case split just behind the screen (see README: the 32 mm split traps the screen)
PCB, BLACK, GOLD = '#1f3d36', '#24262a', '#c8a24a'
CHIP, WHITE, METAL, STEEL = '#33363a', '#e9e8e3', '#b9bcbe', '#8d9499'
CASE, INNER, BLUE = '#e4e1d8', '#cfccc2', '#2c4a63'

def cyl_x(x0, x1, y, z, r): return Pos((x0+x1)/2, y, z)*Rot(0, 90, 0)*Cylinder(r, x1-x0)
def cyl_y(y0, y1, x, z, r): return pp.rod(x, z, r, y0, y1)
def cyl_z(z0, z1, x, y, r): return Pos(x, y, (z0+z1)/2)*Cylinder(r, z1-z0)

def board(w, h, holes=(), color=PCB, t=1.6, chips=(), conns=(), pads=()):
    """A circuit board lying flat: w along x, h along y, parts on top (+z). Origin at a corner.
    chips/conns: (x, y, w, h, tall, colour)."""
    b = box(0, w, 0, h, 0, t)
    for x, y in holes: b -= cyl_z(-1, t+1, x, y, 1.25)
    out = [(b, color)]
    for x, y, a, c, tall, col in list(chips)+list(conns): out.append((box(x, x+a, y, y+c, t, t+tall), col))
    if pads:
        s = None
        for x, y in pads:
            p = cyl_z(t, t+.08, x, y, .85) - cyl_z(t-.1, t+.2, x, y, .45); s = p if s is None else s+p
        out.append((s, GOLD))
    return out
def row(x0, y0, n, dx=2.54, dy=0): return [(x0+i*dx, y0+i*dy) for i in range(n)]
def place(ps, loc): return [(loc*s, c) for s, c in ps]
# board frames: (w along, h along, components towards)
def stand(x, y, z):      return Pos(x, y, z)*Rot(90, 0, 0)              # w=x, h=z, parts face -y (front)
def stand_back(x, y, z): return Pos(x, y, z)*Rot(0, 0, 180)*Rot(90, 0, 0)            # parts face +y, w runs to -x
def side_l(x, y, z):     return Pos(x, y, z)*Rot(0, 0, -90)*Rot(90, 0, 0)  # w runs to -y, parts face -x
def side_r(x, y, z):     return Pos(x, y, z)*Rot(0, 0, 90)*Rot(90, 0, 0)   # w runs to +y, parts face +x

def build():
    M = {}
    body = outer(); hard = outer(soft=False)
    room = offset(hard, amount=-2.0); room1 = offset(hard, amount=-1.0)
    old = pp.build()
    shell = body - room - box(-44.1, 44.1, 1.95, 30.6, 1.65, 3)
    fwd = box(-60, 60, -5, SEAM, -5, 95)

    frame = old['frame']
    # --- printed case -----------------------------------------------------------------
    face = shell & fwd
    face -= box(-45.3, 45.3, -1, 5, 8.9, 77.1)
    face -= box(-47.6, 47.6, 3.4, SEAM+1, 5, 85) & room1
    back = shell - fwd - port_cut() - label_cut()
    face -= label_cut()
    for c in grille_cut(): back -= c
    for x in (-28, 28): back -= box(x-6, x+6, 48, D-.8, 42, 53)
    back -= box(-41.4, 41.4, 14.5, 23.5, 80, H-.8) & room1            # thin skin over the 7 lights
    for s in (1, -1):
        x0, x1 = sorted((s*40.4, s*48.4))
        lug = (box(x0, x1, 2.2, 14, 1.7, 5.1) & offset(hard, amount=-1.9)) - cyl_z(0, 8, s*44.4, 4.9, 1.75)
        lug -= box(-60, 60, 8.1, 31, 1.6, 9)                             # clears the steel plate
        back += lug
        face -= cyl_z(-1, 3, s*44.4, 4.9, 1.45) + cyl_z(-1, .9, s*44.4, 4.9, 2.5)
    for s in (1, -1):                                 # tongues on the screen frame that slide under the body's top wall
        x0, x1 = sorted((s*22, s*34)); frame += box(x0, x1, 6.9, 13.5, 82.1, 83.7)
    face -= box(-38, 38, .7, 3.4, 7.8, 9)              # slot for the screen's edge LEDs
    M['face'] = [(face, CASE)]
    M['body'] = [(back, CASE)]
    for dy in (1, 2.2, 3.4): face -= Pos(0, dy, 0)*old['frame']      # straight way in for the frame and panel
    face -= box(-45.7, 45.7, 3.4, 9, 7.2, 84.6)
    M['face'] = [(face, CASE)]
    M['frame'] = [(frame, INNER)]
    flip = lambda s: mirror(s, about=Plane.XZ.offset(-19.4))
    M['cradles'] = [(flip(old['cradle_L']), INNER), (flip(old['cradle_R']), INNER)]
    # 2 mm larger than mech/print's box, which is exactly as wide as the 40 mm speaker
    M['speaker_box'] = [(box(-21.4, 21.4, 31, 44, 19.4, 61.8) - box(-20.2, 20.2, 32.2, 42.1, 20.6, 60.6) - cyl_y(41, 45, 0, SPZ, 20.15), INNER)]
    M['light_bar'] = [(box(-41, 41, 15.2, 22.8, 80.1, 81.0), INNER)]
    rack = box(-16.6, 16.6, 8, 30.6, 33.2, 34.4) + box(-16.6, 16.6, 29.6, 30.6, 33.2, 77.6) + box(-16.6, 16.6, 8, 30.6, 76.4, 77.6)
    rack -= box(-10, 10, 29, 31, 40, 70)
    M['rack'] = [(rack, INNER)]

    # --- screen -----------------------------------------------------------------------
    M['cover'] = [(box(-45.1, 45.1, 0, 3.3, 9.1, 76.9), '#cfd8d8')]
    M['fl_leds'] = [(sum((box(x-1.5, x+1.5, .8, 2.2, 7.9, 8.9) for x in range(-36, 37, 8)), Part()), '#e8d9a0')]
    M['screen'] = [(box(-45.5, 45.5, 3.7, 4.9, 7.4, 84.4), '#d9dad4'), (box(-42.4, 42.4, 3.6, 3.7, 11.2, 74.8), '#c3c5be'),
                   (box(-6, 6, 4.9, 5.05, 7.6, 14), '#b9782f')]

    # --- speaker, lights, touch ---------------------------------------------------------
    sp = cyl_y(42.2, 44, 0, SPZ, 20) - cyl_y(43, 45, 0, SPZ, 17.5)
    M['speaker'] = [(sp, METAL), (cyl_y(42.4, 43.4, 0, SPZ, 17.5), '#3b3d40'), (cyl_y(39, 42.2, 0, SPZ, 12), '#5a5d60')]
    leds = [(box(x-1.75, x+1.75, 17.25, 20.75, 81.0, 82.9), WHITE) for x in range(-39, 40, 13)]
    M['top_lights'] = leds
    M['glow_lights'] = [(box(x-5, x+5, 46.4, 47.5, 42, 52), WHITE) for x in (-28, 28)] + [(box(x-2.5, x+2.5, 47.5, 49.1, 44.5, 49.5), '#f4efdc') for x in (-28, 28)]
    slot = box(-60, 60, 14.4, 23.6, 80, 90)
    M['pads'] = [((box(a, b, 10, 28, 83.9, 84.0) & room) - slot if a != -12 else box(a, b, 10, 28, 83.9, 84.0) - slot, '#b87333') for a, b in ((-39, -17), (-12, 12), (17, 39))]

    # --- power ---------------------------------------------------------------------------
    cells = []
    for x in (-27.25, 27.25):
        cells += [(cyl_z(11.6, 75.8, x, 18.6, 9.15), '#7a4f8f'), (cyl_z(75.8, 76.6, x, 18.6, 3.2), METAL)]
    M['cells'] = cells
    M['contacts'] = [(box(s*27.25-4.5, s*27.25+4.5, 9.3, 22, z-.2, z+.2), METAL) for s in (1, -1) for z in (9.2, 78.8)]
    M['charger'] = place(board(33, 41, holes=((2.6, 2.6), (30.4, 2.6), (2.6, 38.4), (30.4, 38.4)),
        chips=((14, 17, 3.5, 3.5, .9, CHIP), (20, 22, 3, 2, 1.2, '#a08050'), (9, 22, 3, 2, 1.2, '#a08050')),
        conns=((12, 0, 9, 7.3, 3.2, METAL), (4.5, 30, 8, 7.5, 5.8, WHITE), (20.5, 30, 8, 7.5, 5.8, WHITE)),
        pads=row(5, 28, 10)), stand(-16.5, 15.6, 34.6))
    M['gauge'] = place(board(20.3, 25.7, color=BLUE, holes=((2.5, 2.5), (17.8, 2.5), (2.5, 23.2), (17.8, 23.2)),
        chips=((9, 12, 2, 2, .8, CHIP),), conns=((2, 15.5, 7.5, 7, 5.6, BLACK), (11, 15.5, 7.5, 7, 5.6, BLACK), (7, 0, 6, 4.3, 3, BLACK))), stand_back(41.8, 31, 8.6))
    M['boost'] = place(board(11.3, 17.8, chips=((3.5, 7, 4, 4, 2.2, '#3e4043'), (4, 3, 2.1, 1.6, .8, CHIP)), pads=row(1.9, 16, 4)), side_r(37.7, 8, 21.6))
    sw = place(board(17.75, 20.5, chips=((6, 9, 3, 3, 1, CHIP),), pads=row(2.5, 18.6, 6), holes=((2.5, 2.5), (15.2, 2.5))), stand_back(39.3, 31, 36.5))
    M['switch'] = sw
    M['fuses'] = [(cyl_x(37.7, 40.7, 15, z, 7), '#d6b43e') for z in (47, 62)]
    M['usb'] = place(board(20.4, 14.2, holes=((2.5, 11.7), (17.9, 11.7)), pads=row(3.8, 9.5, 6),
        conns=((5.73, -.2, 8.94, 7.3, 3.2, METAL),)), Pos(10.2, 51.6, 37.9)*Rot(0, 0, 180))

    # --- boards --------------------------------------------------------------------------
    feather = board(52.3, 22.9, color=BLACK, t=1.2, holes=((2.5, 2.5), (49.8, 2.5), (2.5, 20.4), (49.8, 20.4)),
        chips=((30, 5.5, 7, 7, .9, CHIP), (22, 6, 5, 6, .8, CHIP), (45.5, 8, 2.5, 7, 1.2, '#d8d5cc')),
        conns=((-.8, 7, 7.3, 8.94, 3.2, METAL), (9, 14, 8, 7.4, 5.4, WHITE), (18, 16.5, 6, 4.3, 3, WHITE), (18, 2, 6, 4.3, 3, WHITE)),
        pads=row(8, 1.3, 16)+row(18, 21.6, 12))
    # leaning on the inside of the 45 degree slope, parts facing down into the case
    r2 = 2**.5; v, u = 2.4, 12.0
    y0, z0 = (118-v*r2-u*r2)/2, (118-v*r2+u*r2)/2                    # lower back edge of the board
    M['feather'] = place(feather, Pos(26.15, y0, z0)*Rot(-45, 0, 0)*Rot(0, 180, 0)*Pos(0, -22.9, 0))
    M['adapter'] = place(board(22, 41, color='#23537a', chips=((9, 20, 5, 5, 1.5, '#3e4043'), (4, 28, 2.5, 2.5, 1, CHIP)),
        conns=((3.5, 1, 15, 5, 2, WHITE), (2, 36, 18, 3, 2.6, BLACK))), stand(-11, 21.4, 34.6))
    w = board(32, 40, color='#8a6a3a', conns=((3, 12, 19.3, 6.4, 4.2, CHIP), (24.5, 11, 3, 1.6, 1.6, '#cbb78f'), (24.5, 14, 3, 1.6, 1.6, '#cbb78f'), (24.5, 17, 3, 1.6, 1.6, '#cbb78f')))
    for i in range(3):
        x = .4+i*10.5
        w += [(box(x, x+10.2, 21, 30, 1.6, 6.1), CHIP), (box(x, x+10.2, 30, 36.5, 4.6, 5.9), METAL), (box(x+2, x+8.2, 19.2, 21, 3.4, 4.0), METAL)]
    M['wiring_board'] = place(w, stand(-16, 28.9, 34.6))
    M['amp'] = place(board(17.8, 19.4, color=BLUE, chips=((7, 9, 3, 3, .8, CHIP),), pads=row(2, 1.4, 6), holes=((2.5, 17), (15.3, 17))), side_l(-37.7, 25.8, 21.6))
    M['accel'] = place(board(20.3, 20.6, color=BLUE, chips=((8.6, 9, 3, 3, 1, CHIP),), pads=row(1.5, 1.4, 7), holes=((2.5, 18), (17.8, 18))), side_l(-37.7, 28.1, 42))
    M['rtc'] = place(board(17.8, 25.4, holes=((2.5, 2.5), (15.3, 2.5), (2.5, 22.9), (15.3, 22.9)),
        chips=((5, 3.5, 4, 5, 1.5, CHIP),), conns=((2.8, 9.5, 12.2, 13.5, 4.6, METAL), (6, 0, 6, 4.3, 3, BLACK), (6, 21.1, 6, 4.3, 3, BLACK))), stand_back(-21.4, 31, 8.8))
    M['sensor'] = place(board(17.7, 25.5, holes=((2.5, 2.5), (15.2, 2.5), (2.5, 23), (15.2, 23)),
        chips=((8.1, 12, 1.5, 1.5, .5, WHITE),), conns=((5.8, 0, 6, 4.3, 3, BLACK), (5.8, 21.2, 6, 4.3, 3, BLACK))), stand_back(-17.5, 44.4, 26.8))

    # --- steel, screws, sticker ------------------------------------------------------------
    M['steel_plate'] = [(box(-44, 44, 8.35, 30.55, 1.65, 8.0), STEEL)]
    M['steel_strip'] = [(box(-40, 40, 2.0, 8.3, 1.65, 4.83), STEEL)]
    M['steel_block'] = [(box(-15, 15, 9, 27, 8+i*6.35, 14.3+i*6.35) & box(-20, 20, 0, 30, 8, 33.2), STEEL) for i in range(4)]
    M['steel_bars'] = [(box(*sorted((s*38, s*44.35)), 9, 29, 8, 20.7), STEEL) for s in (1, -1)]
    M['screws'] = [(cyl_z(-.05, .9, s*44.4, 4.9, 2.25) + cyl_z(.9, 5.0, s*44.4, 4.9, 1.25), '#6f7478') for s in (1, -1)]
    M['inserts'] = [((cyl_z(2.05, 5.05, s*44.4, 4.9, 1.75) - cyl_z(2, 8, s*44.4, 4.9, 1.25)), '#c9a14a') for s in (1, -1)]
    hexa = lambda r, z0, z1: extrude(Pos(0, 16.5, z0)*RegularPolygon(r, 6, rotation=30), amount=z1-z0)
    M['sticker'] = [(hexa(13.4, .05, .28), WHITE)]
    return M

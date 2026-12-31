"""Vak design review model: every part of one clock at its real size, in its place.
Sizes come from the makers' product pages (see parts.json for each source). Coordinates are
those of mech/concept/vak.py: x to the right seen from the front, y back, z up, in mm."""
import os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, p) for p in ('../print', '../pdr', '../concept')]
from build123d import *
import parts as pp
from vak import outer, port_cut, grille_cut, label_cut, label_hex, H, D, PORT_Z, POCKET_W, POCKET_H, VENT_AF, _hex_cut
box = pp.box

FOAM = 1.8          # gap for the foam at the speaker and behind the screen frame: 4.8 mm open-cell strip, squeezed
SPY = 42.8          # front rim of the speaker, 1.2 mm further in than before so the cone can move
SPZ = 40.6          # speaker centre height
MOUTH = 53.1        # front of the USB-C socket: 0.5 mm inside the back face
GLOW_Z = 58         # back glow lights, moved up 11 mm to clear the temperature board
HEX_AF, HEX_Y = 5.5, 19.0   # top light hexagons: size across flats, and the line they sit on
STACK_Y, BAR = 8.4, 21.5   # front of the middle steel stack, length of the side bars: set by the balance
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

def hex_top(x, z0, z1, af=None): return extrude(Pos(x, HEX_Y, z0)*RegularPolygon((af or HEX_AF)/3**.5, 6, rotation=30), amount=z1-z0)
def slope(): 
    r2 = 2**.5; v, u = 2.4, 12.0
    return Pos(26.15, (118-v*r2-u*r2)/2, (118-v*r2+u*r2)/2)*Rot(-45, 0, 0)*Rot(0, 180, 0)*Pos(0, -22.9, 0)
def slope_mounts():
    m = None
    for x, y in ((2.5, 2.5), (49.8, 2.5), (2.5, 20.4), (49.8, 20.4)):      # board-side frame: z < 0 is the case wall
        q = cyl_z(-3, 0, x, y, 2.4) + cyl_z(-.1, 1.8, x, y, 1.1); m = q if m is None else m+q
    for y in (4.2, 16.2):                                                  # hooks past the USB end and the aerial end
        m += box(52.6, 54, y, y+3, -3, 2.4) + box(51.7, 54, y, y+3, 1.4, 2.4)
    for y in (3, 17): m += box(-1.7, -.3, y, y+3, -3, 2.4) + box(-1.7, .6, y, y+3, 1.4, 2.4)
    return slope()*m

def lips(edge0, edge1, z0, z1, y, t=1.6, d=.8):
    """Vertical slot for a board standing at y..y+t (parts to +y) between x=edge0 and edge1."""
    g = .2; a = box(edge0-1.0, edge0-g, y-.9, y+t+1.0, z0, z1) + box(edge0-1.0, edge0+d, y+t+g, y+t+1.0, z0, z1)
    b = box(edge1+g, edge1+1.0, y-.9, y+t+1.0, z0, z1) + box(edge1-d, edge1+1.0, y+t+g, y+t+1.0, z0, z1)
    return a+b+box(edge0-1, edge1+1, y-.9, y+t+1.0, z0-.5, z0-.05)

def build():
    M = {}
    body = outer(); hard = outer(soft=False)
    room = offset(hard, amount=-2.0); room1 = offset(hard, amount=-1.0)
    old = pp.build()
    shell = body - room - box(-44.1, 44.1, 1.95, 27.6, 1.65, 3)
    fwd = box(-60, 60, -5, SEAM, -5, 95)

    frame = old['frame']
    # --- printed case -----------------------------------------------------------------
    face = shell & fwd
    face -= box(-45.3, 45.3, -1, 5, 8.9, 77.1)
    face -= box(-47.6, 47.6, 3.4, SEAM+1, 5, 85) & room1
    back = shell - fwd - port_cut() - label_cut()
    for c in grille_cut(): back -= c
    for x in (-28, 28): back -= box(x-6, x+6, 48, D-.8, GLOW_Z-5.5, GLOW_Z+5.5)
    # USB-C opening: the wall closes up around the slim socket, leaving a 0.5 mm recess
    collar_fill = box(-POCKET_W/2-.5, POCKET_W/2+.5, 51.5, MOUTH, PORT_Z-POCKET_H/2-.5, PORT_Z+POCKET_H/2+.5)
    back += collar_fill - extrude(Plane(origin=(0, D+1, PORT_Z), x_dir=(1, 0, 0), z_dir=(0, -1, 0))*SlotCenterToCenter(9.3-3.6, 3.6), amount=9)
    back -= _hex_cut(12, PORT_Z, VENT_AF, 9)
    # temperature board: two posts with inserts at its inner holes, two plain pegs at the outer ones
    for x, z in ((-24.0, 29.3), (-36.7, 29.3), (-24.0, 49.8), (-36.7, 49.8)):
        back += (cyl_y(40.6, 52.5, x, z, 2.2) & hard) - cyl_y(40, 48, x, z, 1.05)
    # short duct from the vent holes to the sensor, so it reads room air rather than the air in the case
    back += (box(-34.6, -21.8, 41.4, 52, 35.6, 43.4) - box(-33.6, -22.6, 41, 51.7, 36.6, 42.4)) & hard
    back -= box(-39.7, -37, 38.7, 40.7, 38, 52.6)            # 0.6 mm relief for the board's corner
    # four pads that press the screen frame against the panel through foam
    for s in (1, -1):
        for z in (32, 62): back += box(*sorted((s*43.6, s*49.5)), 8.0+FOAM-1, 12, z, z+8) & offset(hard, amount=-.5)
    # main board: four pegs through its holes and a hook at each short edge, on the 45 degree slope
    # top lights: the wall stays 2 mm, thinned to 0.8 mm only in seven hexagon pockets (points front and back,
    # the same way round as the speaker holes when you look at the back)
    for x in range(-39, 40, 13): back -= hex_top(x, 80, H-.8)
    for s in (1, -1):
        x0, x1 = sorted((s*40.4, s*48.4))
        lug = (box(x0, x1, 2.2, 14, 1.7, 6.3) & offset(hard, amount=-1.9)) - cyl_z(0, 8, s*44.4, 4.9, 1.75) 
        lug -= box(-60, 60, 8.1, 31, 1.6, 9)                             # clears the steel plate
        back += lug
        face -= cyl_z(-1, 3, s*44.4, 4.9, 1.45) + cyl_z(-1, 1.2, s*44.4, 4.9, 2.5)
    for s in (1, -1):                                 # tongues on the screen frame that slide under the body's top wall
        x0, x1 = sorted((s*22, s*34)); frame += box(x0, x1, 6.9, 13.5, 82.1, 83.7)
    face -= box(-41.5, 41.5, .8, 3.5, 6.9, 9) + box(-41.5, 41.5, .8, 3.5, 76.9, 79.1)              # slot for the screen's edge LEDs
    M['face'] = [(face, CASE)]
    back += slope_mounts() & offset(hard, amount=-.5)
    back -= box(-60, 60, -1, SEAM, -1, 2.05)                          # the face's floor passes under the two lugs
    M['body'] = [(back, CASE)]
    for dy in (1, 2.2, 3.4): face -= Pos(0, dy, 0)*old['frame']      # straight way in for the frame and panel
    face -= box(-45.7, 45.7, 3.4, 9, 7.2, 84.6)
    M['face'] = [(face, CASE)]
    for s in (1, -1): frame -= cyl_z(5, 7.6, s*44.4, 4.9, 1.6) + box(*sorted((s*40, s*49)), 3, 8, 5, 6.5)      # room for the tips of the 6 mm case screws
    M['frame'] = [(frame, INNER)]
    flip = lambda s: mirror(s, about=Plane.XZ.offset(-19.4))
    # grooves on the outer faces: the side boards slide in from the front (amp, motion sensor; booster, fuses)
    def side(s, bands):
        g = None
        for z0, z1 in bands:
            for za, zb, lz0, lz1 in ((z0-.8, z0-.2, z0-.8, z0+.7), (z1+.2, z1+.8, z1-.7, z1+.8)):
                q = box(*sorted((s*37.2, s*40.3)), 8.5, 28.5, za, zb) + box(*sorted((s*39.5, s*40.3)), 8.5, 28.5, lz0, lz1); g = q if g is None else g+q
        return g
    M['cradles'] = [(flip(old['cradle_L']) + side(-1, ((21.6, 41), (42.9, 63.5))), INNER), (flip(old['cradle_R']) + side(1, ((21.6, 39.4),)) + (box(37.2, 41.6, 8, 23, 39.4, 70.4) - box(37.5, 41.7, 7.9, 22.2, 40.2, 54.6) - box(37.5, 41.7, 7.9, 22.2, 55.2, 69.6) - box(38, 42, 7.9, 24, 43, 66)), INNER)]
    # 2 mm larger than mech/print's box, which is exactly as wide as the 40 mm speaker
    wing = box(-41, -21.3, 30.1, 30.9, 8.2, 73) + box(21.3, 43.2, 30.1, 30.9, 8.2, 58)      # plates that carry the rear boards
    wing += lips(-39.2, -21.4, 8.8, 34.2, 31) + lips(21.5, 41.8, 8.6, 34.3, 31) + lips(21.5, 39.25, 36.5, 57, 31)
    wing -= box(-21.3, 21.3, 31, 44, 19, 62)
    wing &= offset(hard, amount=-2.2)
    # closed box behind the speaker. It reaches down to the new base curve, which wins back more air than moving
    # the speaker in costs. The speaker drops into a recess against a 1.2 mm ledge.
    lim = offset(hard, amount=-2.3)
    sb = (box(-21.4, 21.4, 30.7, SPY, 11.0, 61.8) & lim) - (box(-20.2, 20.2, 32.2, SPY-3, 12.2, 60.6) & offset(hard, amount=-3.5))
    sb -= cyl_y(SPY-4, SPY+1, 0, SPZ, 18.3) + cyl_y(SPY-1.8, SPY+1, 0, SPZ, 20.15)
    M['speaker_box'] = [(wing + sb, INNER)]
    M['light_bar'] = [(box(-41, 41, 15.2, 22.8, 80.1, 81.0), WHITE)]
    # flat black mask against the underside of the top: keeps each light inside its hexagon
    mask = box(-42.3, 42.3, 14.6, 23.4, 83.55, 83.95) & offset(hard, amount=-2.0)
    mask -= box(-60, -41.6, 10, 30, 80, 90) + box(41.6, 60, 10, 30, 80, 90)
    for x in range(-39, 40, 13): mask -= hex_top(x, 80, 90)
    M['light_mask'] = [(mask, '#26282a')]
    # sound collar: joins the speaker to the grille and carries the board with the USB-C socket and button
    ring = (box(-21.4, 21.4, SPY+FOAM, 51.4, 19.4, 62.6) - box(-20.2, 20.2, 44, 52, 20.6, 61.4)) & offset(hard, amount=-2.2)
    for s in (1, -1):
        ring += box(*sorted((s*18.4, s*21)), 46.5, 47.7, 35.2, 43.8) + box(*sorted((s*18.4, s*21)), SPY+FOAM, 46.6, 34.2, 35.3) + box(*sorted((s*18.4, s*21)), SPY+FOAM, 46.6, 43.7, 44.8)
    # flange that the foam seals against, clear of the moving cone; notched for the ends of the USB-C strip
    fl = box(-21.4, 21.4, SPY+FOAM, SPY+FOAM+1.2, 19.4, 62.6) - box(-18, 18, 44, 47, 22.6, 58.6)
    ring += fl
    ring -= box(-20.25, 20.25, 44, 46.45, 35.3, 43.7)
    M['collar'] = [(ring, INNER)]
    rack = box(-16.6, 16.6, 8, 30.6, 33.5, 34.4) + box(-16.6, 16.6, 29.6, 30.6, 33.5, 77.6) + box(-16.6, 16.6, 8, 30.6, 76.4, 77.6)
    rack -= box(-10, 10, 29, 31, 40, 70)
    for y, x0, x1, top in ((14.0, 11, 16.6, 75.9), (19.8, 8, 10.9, 75.9), (27.3, 12.5, 16.6, 75.0)):   # grooves for the three boards
        for s in (1, -1):
            a, b_ = sorted((s*x0, s*x1))
            for ya, yb in ((y-.9, y-.2), (y+1.8, y+2.5)): rack += box(a, b_, ya, yb, 34.3, 35.5) + box(a, b_, ya, yb, 74.8 if top > 75.5 else 73.8, 76.5)
    M['rack'] = [(rack, INNER)]

    # --- screen -----------------------------------------------------------------------
    M['cover'] = [(box(-45.1, 45.1, 0, 3.3, 9.1, 76.9), '#cfd8d8')]
    M['fl_leds'] = [(sum((cyl_x(x-12.5, x+12.5, 1.9, z, 1.0) for x in (-27, 0, 27)), Part()), c) for z, c in ((7.95, '#f0c479'), (78.05, '#e3ecf2'))]
    M['screen'] = [(box(-45.5, 45.5, 3.7, 4.9, 7.4, 84.4), '#d9dad4'), (box(-42.4, 42.4, 3.6, 3.7, 11.2, 74.8), '#c3c5be'),
                   (box(-6, 6, 4.9, 5.05, 7.6, 14), '#b9782f')]

    # --- speaker, lights, touch ---------------------------------------------------------
    sp = cyl_y(SPY-1.8, SPY, 0, SPZ, 20) - cyl_y(SPY-1, SPY+1, 0, SPZ, 17.5)
    M['speaker'] = [(sp, METAL), (cyl_y(SPY-1.6, SPY-.6, 0, SPZ, 17.5), '#3b3d40'), (cyl_y(SPY-5, SPY-1.8, 0, SPZ, 12), '#5a5d60')]
    leds = [(box(x-1.75, x+1.75, 17.25, 20.75, 81.0, 82.9), WHITE) for x in range(-39, 40, 13)]
    M['top_lights'] = leds
    M['glow_lights'] = [(box(x-5, x+5, 46.4, 47.5, GLOW_Z-5, GLOW_Z+5), WHITE) for x in (-28, 28)] + [(box(x-2.5, x+2.5, 47.5, 49.1, GLOW_Z-2.5, GLOW_Z+2.5), '#f4efdc') for x in (-28, 28)]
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
    M['fuses'] = [(cyl_x(37.7, 40.7, 15, z, 7), '#d6b43e') for z in (47.4, 62.4)]
    # USB-C socket (vertical, 6.84 mm tall) and power button share one 40 x 8 mm strip of prototype board
    y = MOUTH-6.84
    M['usb'] = [(box(-20, 20, y-1.6, y, 35.5, 43.5), PCB), (extrude(Plane(origin=(0, y, PORT_Z), x_dir=(1, 0, 0), z_dir=(0, 1, 0))*SlotCenterToCenter(8.94-3.26, 3.26), amount=6.84), METAL), (box(-4, 4, y-2.0, y-1.6, 38, 41), GOLD),
                (cyl_x(-14, -8, y+1.2, 37.6, 1.15) + cyl_x(-14, -8, y+1.2, 41.4, 1.15), '#cbb78f')]
    M['button'] = [(box(9, 15, y, y+3.5, PORT_Z-3, PORT_Z+3), CHIP), (cyl_y(y+3.5, y+4.3, 12, PORT_Z, 1.75), BLACK)]
    M['protection'] = [(box(-37.6, -30.6, 31.0, 34.0, 36.0, 72.7), '#3a6b4a')]

    # --- boards --------------------------------------------------------------------------
    feather = board(52.3, 22.9, color=BLACK, t=1.2, holes=((2.5, 2.5), (49.8, 2.5), (2.5, 20.4), (49.8, 20.4)),
        chips=((30, 5.5, 7, 7, .9, CHIP), (22, 6, 5, 6, .8, CHIP), (45.5, 8, 2.5, 7, 1.2, '#d8d5cc')),
        conns=((-.8, 7, 7.3, 8.94, 3.2, METAL), (9, 14, 8, 7.4, 5.4, WHITE), (18, 16.5, 6, 4.3, 3, WHITE), (18, 2, 6, 4.3, 3, WHITE)),
        pads=row(8, 1.3, 16)+row(18, 21.6, 12))
    # leaning on the inside of the 45 degree slope, parts facing down into the case
    M['feather'] = place(feather, slope())
    M['adapter'] = place(board(22, 41, color='#23537a', chips=((9, 20, 5, 5, 1.5, '#3e4043'), (4, 28, 2.5, 2.5, 1, CHIP)),
        conns=((3.5, 1, 15, 5, 2, WHITE), (2, 36, 18, 3, 2.6, BLACK))), stand(-11, 21.4, 34.6))
    w = board(32, 40, color='#8a6a3a', conns=((3, 12, 19.3, 6.4, 4.2, CHIP), (24.5, 11, 3, 1.6, 1.6, '#cbb78f'), (24.5, 14, 3, 1.6, 1.6, '#cbb78f'), (24.5, 17, 3, 1.6, 1.6, '#cbb78f')))
    for i in range(3):
        x = .4+i*10.5
        w += [(box(x, x+10.2, 21, 30, 1.6, 6.1), CHIP), (box(x, x+10.2, 30, 36.5, 4.6, 5.9), METAL), (box(x+2, x+8.2, 19.2, 21, 3.4, 4.0), METAL)]
    M['wiring_board'] = place(w, stand(-16, 28.9, 34.6))
    M['amp'] = place(board(17.8, 19.4, color=BLUE, chips=((7, 9, 3, 3, .8, CHIP),), pads=row(2, 1.4, 6), holes=((2.5, 17), (15.3, 17))), side_l(-37.7, 25.8, 21.6))
    M['accel'] = place(board(20.3, 20.6, color=BLUE, chips=((8.6, 9, 3, 3, 1, CHIP),), pads=row(1.5, 1.4, 7), holes=((2.5, 18), (17.8, 18))), side_l(-37.7, 28.1, 42.9))
    M['rtc'] = place(board(17.8, 25.4, holes=((2.5, 2.5), (15.3, 2.5), (2.5, 22.9), (15.3, 22.9)),
        chips=((5, 3.5, 4, 5, 1.5, CHIP),), conns=((2.8, 9.5, 12.2, 13.5, 4.6, METAL), (6, 0, 6, 4.3, 3, BLACK), (6, 21.1, 6, 4.3, 3, BLACK))), stand_back(-21.4, 31, 8.8))
    M['sensor'] = place(board(17.7, 25.5, holes=((2.5, 2.5), (15.2, 2.5), (2.5, 23), (15.2, 23)),
        chips=((8.1, 12, 1.5, 1.5, .5, WHITE),), conns=((5.8, 0, 6, 4.3, 3, BLACK), (5.8, 21.2, 6, 4.3, 3, BLACK))), stand_back(-21.5, 38.9, 26.8))

    # --- steel, screws, sticker ------------------------------------------------------------
    M['steel_plate'] = [(box(-44, 44, 8.35, 27.4, 1.65, 8.0), STEEL)]
    M['steel_strip'] = [(box(-40, 40, 2.0, 8.3, 1.65, 4.83), STEEL)]
    M['steel_block'] = [(box(-15, 15, STACK_Y, STACK_Y+19.05, 8+i*6.35, 14.35+i*6.35), STEEL) for i in range(4)]
    M['steel_bars'] = [(box(*sorted((s*38, s*44.35)), 8.4, 8.4+BAR, 8, 20.7), STEEL) for s in (1, -1)]
    M['screws'] = [(cyl_z(.2, 1.2, s*44.4, 4.9, 2.25) + cyl_z(1.2, 7.2, s*44.4, 4.9, 1.25), '#6f7478') for s in (1, -1)]
    M['board_screws'] = [(cyl_y(37.6, 38.9, -24.0, z, 2.25) + cyl_y(38.9, 44.9, -24.0, z, 1.25), '#6f7478') for z in (29.3, 49.8)]
    M['inserts'] = [((cyl_z(2.1, 6.1, s*44.4, 4.9, 1.75) - cyl_z(2, 8, s*44.4, 4.9, 1.25)), '#c9a14a') for s in (1, -1)]
    M['sticker'] = [(label_hex(11.3, .05, .28), WHITE)]
    # --- soft parts: foam shown squeezed to its fitted thickness, and the grille cloth
    g = .02
    gasket = box(-21.3, 21.3, SPY+g, SPY+FOAM-g, 19.5, 61.7) - box(-18, 18, 40, 47, 22.6, 58.6)
    M['foam'] = [(gasket, '#55595c')] + [(box(*sorted((s*43.8, s*47.2)), 7+g, 7+FOAM-g, z+.5, z+7.5), '#55595c') for s in (1, -1) for z in (32, 62)]
    M['cloth'] = [(box(-20.6, 20.6, 51.42, 51.54, 44.4, 62.4), '#1f2022')]
    return M

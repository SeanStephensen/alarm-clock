"""Checks what moves or gets pushed, through its whole travel: speaker cone, USB-C plug, power button,
and the clock rocking on a table. Writes out/travel.json. Run after check.py: python3 travel.py"""
import os, sys, json, math, pickle
import model
from model import box, cyl_y, HERE, SPY, SPZ, MOUTH, PORT_Z
sys.path[:0] = [os.path.join(HERE, '../rocker')]
import vak
from build123d import *
from motion import P as Rock
M = pickle.load(open(os.path.join(HERE, 'out/model.pkl'), 'rb'))
def near(s, skip=()):
    r = min((min(s.distance_to(t) for t, _ in ps), k) for k, ps in M.items() if k not in skip); return round(r[0], 2), r[1]
out = {}
# cone and surround, 35 mm across, moved out by 1.5 mm (a guess: the maker gives no figure)
out['cone_gap_at_rest'] = near(cyl_y(SPY-1.6, SPY-.6, 0, SPZ, 17.4), ('speaker',))
out['cone_gap_out_1.5'] = near(cyl_y(SPY-1.6, SPY+.9, 0, SPZ, 17.4), ('speaker',))
# plug tip 8.34 x 2.56 x 6.65 mm; its grip stops at the case back
back = Plane(origin=(0, vak.D+30, PORT_Z), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
tip = extrude(back*SlotCenterToCenter(8.34-2.56, 2.56), amount=30+6.2)
out['plug_path_gap'] = near(tip, ('usb',))
clip = cyl_y(MOUTH-6.84+3.3, vak.D+30, 12, PORT_Z, .5)      # 1 mm paperclip, button pushed 0.25 mm plus spare
out['paperclip_gap'] = near(clip, ('button', 'usb'))
r = Rock('', vak.REST, vak.b, vak.LIFT, vak.HEEL, D=vak.D, G=vak.G)
def table(t):                     # height of the table line in the tilted frame, and the contact point
    c = r.con(t); return -c[0]*math.sin(t)+c[1]*math.cos(t)
def low(pts, t): return min(-y*math.sin(t)+z*math.cos(t) for y, z in pts)-table(t)
D = vak.D; plugs = {'straight, 30 mm': [(D+30, 35.5)], 'right angle, 14 mm, cable up or sideways': [(D+14, 33.5)], 'right angle, 14 mm, cable down': [(D+8, 15), (D+14, 15)]}
out['plug_touches_table_at_deg'] = {}
for n, pts in plugs.items():
    a = next((d/2 for d in range(0, 121) if low(pts, math.radians(d/2)) < 0), None); out['plug_touches_table_at_deg'][n] = a
    out['plug_touches_table_at_deg'][n+', gap at rest'] = round(low(pts, r.rest), 1)
# nothing pokes out of the case and touches the table before the curve does, 0 to 60 degrees
worst = (9, '', 0)
for k, ps in M.items():
    if k in ('face', 'body'): continue
    pts = [(v.Y, v.Z) for s, _ in ps for v in s.vertices()]
    for d in range(0, 61, 5): worst = min(worst, (round(low(pts, math.radians(d)), 2), k, d))
out['lowest_part_above_table'] = worst
# room the clock needs behind it: how far the back edge moves past where it stands upright (rolls without slipping)
def reach(d):
    t = math.radians(d); c = r.con(t); x = r.b+r.R*(min(max(t, r.a1), r.a2)-r.a1)     # contact point on the table
    return max(x+(y-c[0])*math.cos(t)+(z-c[1])*math.sin(t) for y, z in ((D, 64.4), (32, 86), (D, r.Pc[1])))
out['reach_behind_upright_back_mm'] = {str(d): round(reach(d)-D) for d in (35, 45, 60)}
json.dump(out, open(os.path.join(HERE, 'out/travel.json'), 'w'), indent=1); print(json.dumps(out, indent=1))

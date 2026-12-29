from build123d import *
import math
# Rocker (owner, 2026-12-25): curve reshaped to balance at 45 deg with the real parts
# (centre of weight about 21.6 mm back, 37 mm up), plus a 20 mm flat at 45 deg so the
# back rest catches firmly. Approved 60 mm curve centred (0, 51.96) is superseded.
# 2026-12-25 (owner): slimmed to about 54 mm with a 6 mm steel floor plate lowering the
# centre of weight (about 19.4 mm back, 31.1 mm up). Rocker re-centred on the 45 deg line
# through it, still with the 20 mm flat at 45 deg. Top back: straight slope at exactly 45 deg (owner, 2026-12-26;
# stands vertical when rocked to 45 deg; replaces the steeper 52 mm slope of 2026-12-25). Soft 1.5 mm edges as elsewhere.
L,H=101.0,86.0
RC=(17.43,33.06); R=36.13          # rocker arc centre (y, z) and radius; tangent to the back
D=RC[0]+R                          # depth, about 53.6
b=32.0                             # flat base depth (behind the cells' corner)
FLAT=20.0                          # flat on the rocker, centred on the 45 deg point
cy=RC[1]                           # where the rocker meets the flat back (about 33 mm up)
SLOPE=((D,H-(D-32.0)),(32.0,H))     # 45 deg top back slope (owner, 2026-12-26): 32 mm back on the top to 64.4 mm up the back          # top back slope, from the back face up to the top
TOP='slope'                        # 'slope' (chosen) or 'round' (the earlier 1 in fillet, for reference)
ST=21.0; RF=25.4; EF=1.5
FB,FD=30.0,60.0                    # fold planes kept as approved: through the top front corner,
                                   # the base 30 mm back, and 21 mm in at 60 mm back (the slimmer
                                   # case just ends sooner), so the ends look the same
def _arc(a):                       # point on the rocker at angle a (deg) from straight down
    return (RC[0]+R*math.sin(math.radians(a)), RC[1]-R*math.cos(math.radians(a)))
_a0=math.degrees(math.asin((b-RC[0])/R)); _h=math.degrees(FLAT/2/R)
def _fillet(p0,v,p1,r):
    """tangent arc of radius r at corner v between segments p0-v and v-p1: (start, mid, end)"""
    import math as m
    a=(p0[0]-v[0],p0[1]-v[1]); c=(p1[0]-v[0],p1[1]-v[1])
    la=m.hypot(*a); lc=m.hypot(*c); a=(a[0]/la,a[1]/la); c=(c[0]/lc,c[1]/lc)
    ang=m.acos(max(-1,min(1,a[0]*c[0]+a[1]*c[1]))); t=r/m.tan(ang/2)
    s0=(v[0]+a[0]*t,v[1]+a[1]*t); s1=(v[0]+c[0]*t,v[1]+c[1]*t)
    bis=(a[0]+c[0],a[1]+c[1]); lb=m.hypot(*bis); bis=(bis[0]/lb,bis[1]/lb)
    dc=r/m.sin(ang/2); ctr=(v[0]+bis[0]*dc,v[1]+bis[1]*dc)
    mid=(ctr[0]-bis[0]*r,ctr[1]-bis[1]*r)
    return s0,mid,s1
def outer(soft=True):
    with BuildPart() as p:
        with BuildSketch(Plane.YZ) as s:
            with BuildLine():
                Line((0,0),(b,0))
                ThreePointArc((b,0),_arc((_a0+45-_h)/2),_arc(45-_h))
                Line(_arc(45-_h),_arc(45+_h))
                ThreePointArc(_arc(45+_h),_arc((45+_h+90)/2),(D,cy))
                (q0,q1)=SLOPE
                if TOP=='round':
                    Line((D,cy),(D,H-RF)); RadiusArc((D,H-RF),(D-RF,H),-RF); Line((D-RF,H),(0,H))
                else:
                    Line((D,cy),q0); Line(q0,q1); Line(q1,(0,H))
                Line((0,H),(0,0))
            make_face()
        extrude(amount=L/2,both=True)
    body=p.part
    for sg in (1,-1):
        p1=Vector(sg*L/2,0,H); p2=Vector(sg*L/2,FB,0); p3=Vector(sg*(L/2-ST),FD,H)
        n=(p2-p1).cross(p3-p1).normalized()
        if n.X*sg<0: n=-n
        pl=Plane(origin=p1,z_dir=n)
        body=body.split(pl,keep=Keep.BOTTOM)
    if soft:
        # soften every crease, skip tangent seams
        es=[]
        for e in body.edges():
            fs=[f for f in body.faces() if any(e.is_same(x) for x in f.edges())]
            if len(fs)!=2: continue
            pm=e.position_at(0.5)
            n0=fs[0].normal_at(pm); n1=fs[1].normal_at(pm)
            if abs(n0.dot(n1))>0.999: continue
            es.append(e)
        print("edges",len(es)); body=body.fillet(EF,es)
    return body
if __name__=='__main__':
    o=outer()
    print('volume',round(o.volume/1000,1),'cm3', 'centre', o.center(CenterOf.MASS))
    export_step(o,'vak_outer.step'); export_stl(o,'vak_outer.stl')

def plane_pt(y,z,sg=1):
    cut=ST*(y/FD+z*FB/(FD*H)-FB/FD)
    return Vector(sg*(L/2-cut),y,z)
def end_normal(sg=1):
    n=Vector(1,ST/FD,ST*FB/(FD*H)).normalized()
    return Vector(sg*n.X,n.Y,n.Z)
# USB-C on the back, centred, between the rocker and the 1 in round
# (working plan, 2026-12-25). The plug's overmold seats in a 2 mm pocket so the case,
# not the socket, takes a side load. Pocket size and depth get tuned on the first print.
PORT_Z=39.5               # low on the flat back (z 33-52), behind the speaker
POCKET_W,POCKET_H,POCKET_D=12.6,7.0,2.0
def port_cut():
    back=Plane(origin=(0,D,PORT_Z),x_dir=(1,0,0),z_dir=(0,-1,0))
    pocket=extrude(back.offset(-1)*RectangleRounded(POCKET_W,POCKET_H,2.0),amount=POCKET_D+1)
    slot=extrude(back*SlotCenterToCenter(8.94-3.26,3.26),amount=9)
    # hidden power button (R-58): 12 mm to the right of the port, a 2 mm hexagon to match the vent
    # (2026-12-29; it was drawn round before the hexagon holes were chosen). A paperclip is about 1 mm.
    pin=_hex_cut(12,PORT_Z,VENT_AF,9)
    return pocket+slot+pin
# Speaker grille and temperature vent (owner, 2026-12-26: hexagon holes). Hexagons point up,
# so they print without bridging. 2.6 mm across flats, 1.2 mm of plastic between holes;
# the vent uses the same shape at 2 mm, on the USB-C line, on the opposite side to the button.
GRILLE_Z,GRILLE_AF,GRILLE_WEB=53.9,2.6,1.2
VENT_AF,VENT_X=2.0,(-21.6,-24.8,-28.0,-31.2)
def _hex_cut(x,z,af,depth):
    pl=Plane(origin=(x,D+1,z),x_dir=(1,0,0),z_dir=(0,-1,0))
    return extrude(pl*RegularPolygon(af/math.sqrt(3),6,rotation=30),amount=depth+1)
def grille_points():
    p=GRILLE_AF+GRILLE_WEB
    return [((i-(10-j%2)/2)*p,GRILLE_Z+(j-2)*p*math.sqrt(3)/2) for j in range(5) for i in range(11-j%2)]
def grille_cut(depth=3.0):          # deeper than the 2 mm wall
    return [_hex_cut(x,z,GRILLE_AF,depth) for x,z in grille_points()]+\
           [_hex_cut(x,PORT_Z,VENT_AF,depth) for x in VENT_X]
# Base label (owner, 2026-12-26): a hexagon sticker, cut and lettered by hand, 26.8 mm point to
# point, under clear film. The recess is 0.3 mm deep so the stack ends flush
# or just below: paper label about 0.15 mm (Avery 8165 is 9 mil with its backing; backing share
# estimated) plus 3M 3850 clear tape 0.08 mm (3.1 mil). Measure the real stack before printing. It leaves 1.35 mm of the 1.65 mm floor over the steel; 0.4 mm is the limit.
LABEL_Y,LABEL_R,LABEL_DEPTH=16.5,13.9,0.3   # centre from the front, centre to point (0.5 mm of play)
def label_cut():
    pl=Plane(origin=(0,LABEL_Y,-1),x_dir=(1,0,0),z_dir=(0,0,1))
    h=RegularPolygon(LABEL_R,6,rotation=30)
    return extrude(pl*fillet(h.vertices(),0.8),amount=1+LABEL_DEPTH)
def concept():
    return outer()-port_cut()-grille_cut()-label_cut()
# dummy: steel flat-bar pocket, open at the base
POCKET=dict(x=41.0,y0=7.2,y1=27.0,z=57.5)
def dummy():
    o=outer()-port_cut()
    c=Box(POCKET['x'],POCKET['y1']-POCKET['y0'],POCKET['z']+1,align=(Align.CENTER,Align.MIN,Align.MIN))
    c=Pos(0,POCKET['y0'],-1)*c
    o=o-c
    # shallow marks: screen window outline and three touch pads, 0.4 mm deep
    win=Pos(0,0,43)*Rot(90,0,0)*(Rectangle(84.8+1.2,63.6+1.2)-Rectangle(84.8,63.6))
    o=o-extrude(Plane.XZ.offset(0.0)*Pos(0,43)*(Rectangle(86.0,64.8)-Rectangle(84.8,63.6)),amount=-0.4)
    for x in (-31,0,31):
        ring=Plane.XY.offset(H)*Pos(x,15)*(Circle(6.0)-Circle(5.2))
        o=o-extrude(ring,amount=-0.4)
    return o

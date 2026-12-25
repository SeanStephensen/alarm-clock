from build123d import *
import math
# Rocker (owner, 2026-12-25): curve reshaped to balance at 45 deg with the real parts
# (centre of weight about 21.6 mm back, 37 mm up), plus a 20 mm flat at 45 deg so the
# back rest catches firmly. Approved 60 mm curve centred (0, 51.96) is superseded.
L,H,D=101.0,86.0,60.0
RC=(18.6,40.0); R=41.4            # rocker arc centre (y, z) and radius; tangent to the back at z=40
b=RC[0]+math.sqrt(R*R-RC[1]**2)   # flat base depth, about 29.3
FLAT=20.0                          # flat on the rocker, centred on the 45 deg point
cy=RC[1]                           # where the rocker meets the flat back
ST=21.0; RF=25.4; EF=1.5
def _arc(a):                       # point on the rocker at angle a (deg) from straight down
    return (RC[0]+R*math.sin(math.radians(a)), RC[1]-R*math.cos(math.radians(a)))
_a0=math.degrees(math.asin((b-RC[0])/R)); _h=math.degrees(FLAT/2/R)
def outer(soft=True):
    with BuildPart() as p:
        with BuildSketch(Plane.YZ) as s:
            with BuildLine():
                l1=Line((0,0),(b,0))
                a1=ThreePointArc((b,0),_arc((_a0+45-_h)/2),_arc(45-_h))
                lf=Line(_arc(45-_h),_arc(45+_h))
                a1b=ThreePointArc(_arc(45+_h),_arc((45+_h+90)/2),(D,cy))
                l2=Line((D,cy),(D,H-RF))
                a2=RadiusArc((D,H-RF),(D-RF,H),-RF)
                l3=Line((D-RF,H),(0,H))
                l4=Line((0,H),(0,0))
            make_face()
        extrude(amount=L/2,both=True)
    body=p.part
    for sg in (1,-1):
        p1=Vector(sg*L/2,0,H); p2=Vector(sg*L/2,b,0); p3=Vector(sg*(L/2-ST),D,H)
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
    cut=ST*(y/D+z*b/(D*H)-b/D)
    return Vector(sg*(L/2-cut),y,z)
def end_normal(sg=1):
    n=Vector(1,ST/D,ST*b/(D*H)).normalized()
    return Vector(sg*n.X,n.Y,n.Z)
# USB-C on the back, centred, between the rocker and the 1 in round
# (working plan, 2026-12-25). The plug's overmold seats in a 2 mm pocket so the case,
# not the socket, takes a side load. Pocket size and depth get tuned on the first print.
PORT_Z=56.3               # unchanged by the new rocker (back flat now z 40-60.6)
POCKET_W,POCKET_H,POCKET_D=12.6,7.0,2.0
def port_cut():
    back=Plane(origin=(0,D,PORT_Z),x_dir=(1,0,0),z_dir=(0,-1,0))
    pocket=extrude(back.offset(-1)*RectangleRounded(POCKET_W,POCKET_H,2.0),amount=POCKET_D+1)
    slot=extrude(back*SlotCenterToCenter(8.94-3.26,3.26),amount=9)
    # hidden power button (R-58): 2 mm pinhole 12 mm to the right of the port
    pin=extrude(Plane(origin=(12,D,PORT_Z),x_dir=(1,0,0),z_dir=(0,-1,0))*Circle(1.0),amount=9)
    return pocket+slot+pin
def concept():
    return outer()-port_cut()
# dummy: steel flat-bar pocket, open at the base
POCKET=dict(x=41.0,y0=7.2,y1=27.0,z=57.5)
def dummy():
    o=concept()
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

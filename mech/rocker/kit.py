"""Printable rocking test kit: one weighted core and three slip-on outer shapes, 50 mm (2 in) wide.
Everything is a flat extrusion, so it prints on its side with no supports. Run: python3 kit.py"""
import math, os, json
from build123d import *
from shapely.geometry import Polygon, Point, box
from motion import A, B, C, G
W=50.0; WALL=1.6; GAP=0.35; CORE_W=46.0; FLOOR=2.0; PETG=1.27e-3
# Canadian quarter, 2000 and later (mint.ca): 23.88 mm across, 1.58 mm thick, 4.4 g
COIN_D,COIN_T,COIN_G=23.88,1.58,4.4
BORE=24.5                                     # leaves room for one or two turns of paper around the stack
LOW,HIGH=(20.0,15.6),(15.6,52.0)              # bore centres: mm back from the face, mm up
N_LOW,N_HIGH=27,13                            # one 40-coin roll
SP_WALL,SP_D=1.6,24.0
os.makedirs('out',exist_ok=True)
def face(s):
    with BuildSketch() as k:
        with BuildLine():
            Line((0,0),(s.b,0)); am=(s.a1+s.a2)/2
            ThreePointArc((s.b,0),s.pt(am),s.E)
            if s.E!=s.Pc: Line(s.E,s.Pc)
            Polyline(s.Pc,(s.D,64.4),(32,86),(0,86),(0,0))
        make_face()
    return k.sketch
def shell(s):
    # 0.4 mm bevel on both rims, so a squashed first layer can't stick out and change the roll
    o=face(s); i=offset(o,-WALL,kind=Kind.INTERSECTION); k=.4
    p=extrude(o,W)-extrude(i,W)
    I=Polygon(poly(s).buffer(-.5))
    rims=[e for e in p.edges() if abs(e.bounding_box().size.Z)<1e-6 and not I.contains(Point(*tuple(e@.5)[:2]))]      # outside only: the full inner width sticks to the bed
    return chamfer(rims,k)
def poly(s): return Polygon(s.poly(160)+[(s.D,64.4),(32,86),(0,86)])
def core2d():
    """outline, the two coin bores, the lightening pockets"""
    c=poly(A).intersection(poly(B)).intersection(poly(C)).buffer(-(WALL+GAP),join_style=2).simplify(.02)
    inner=c.buffer(-WALL,join_style=2)
    bores=[Point(p).buffer(BORE/2,64) for p in (LOW,HIGH)]
    solid=[Point(p).buffer(BORE/2+WALL,64) for p in (LOW,HIGH)]
    solid+=[box(p[0],p[1]-.8,60,p[1]+.8) for p in (LOW,HIGH)]          # a rib from each bore to the back wall
    rest=inner
    for q in solid: rest=rest.difference(q)
    pockets=[g for g in getattr(rest,'geoms',[rest]) if g.area>12]
    return c,bores,[g.buffer(-.4).buffer(.4).simplify(.03) for g in pockets]
def ex(p,h,z=0):
    pts=list(p.exterior.coords)[:-1]
    with BuildSketch() as k:
        with BuildLine(): Polyline(*pts,close=True)
        make_face()
    return Pos(0,0,z)*extrude(k.sketch,h)
def core():
    c,sl,ho=core2d(); s=ex(c,CORE_W)
    s=chamfer([e for e in s.edges() if e.bounding_box().max.Z<1e-6],.4)      # bevel, same reason
    for h in ho: s-=ex(h,CORE_W,FLOOR)
    for p in (LOW,HIGH): s-=Pos(p[0],p[1],FLOOR+CORE_W/2)*Cylinder(BORE/2,CORE_W)
    return s
def spacer_h(): return round((CORE_W-FLOOR-N_HIGH*COIN_T)/2-.3,1)
def spacer(): return Pos(0,0,spacer_h()/2)*(Cylinder(SP_D/2,spacer_h())-Cylinder(SP_D/2-SP_WALL,spacer_h()))
def balance(sh,co,n=(N_LOW,N_HIGH)):
    """whole slice: grams, balance point (back, up), swing radius squared"""
    it=[]
    for p in (sh,co):
        m=p.volume*PETG; c=p.center(CenterOf.MASS); I=p.matrix_of_inertia[2][2]*PETG/m; it.append((m,c.X,c.Y,I))
    for p,k in zip((LOW,HIGH),n): it.append((k*COIN_G,p[0],p[1],COIN_D**2/8))
    sp=2*spacer().volume*PETG; it.append((sp,*HIGH,(SP_D/2-.8)**2))
    M=sum(i[0] for i in it); y=sum(i[0]*i[1] for i in it)/M; z=sum(i[0]*i[2] for i in it)/M
    return M,y,z,sum(i[0]*(i[3]+(i[1]-y)**2+(i[2]-z)**2) for i in it)/M
if __name__=='__main__':
    co=core(); sp=spacer(); print('core g',round(co.volume*PETG,1),'solids',len(co.solids()),'spacer h',spacer_h(),'g',round(sp.volume*PETG,1))
    E=dict(tolerance=.004,angular_tolerance=.008)
    export_stl(co,'out/core.stl',tolerance=.02,angular_tolerance=.05); export_step(co,'out/core.step'); export_stl(sp,'out/spacer.stl',tolerance=.02,angular_tolerance=.05)
    for n,s in (('small-20',A),('middle-35',B),('large-45',C)):
        sh=shell(s); export_stl(sh,f'out/shape-{n}.stl',**E); export_step(sh,f'out/shape-{n}.step')
        clash=(sh&co); v=0 if clash is None else sum(x.volume for x in (clash if isinstance(clash,(list,ShapeList)) else [clash]))
        print(n,[round(x,1) for x in balance(sh,co)],'overlap',round(v,2),'solids',len(sh.solids()))
        if s is B:
            for k in ((27,12),(27,14),(26,13),(26,14),(25,13),(27,10),(27,16)): print('   coins',k,[round(x,1) for x in balance(sh,co,k)])
    json.dump(dict(low=LOW,high=HIGH,n=[N_LOW,N_HIGH],spacer=spacer_h()),open('out/kit.json','w'))

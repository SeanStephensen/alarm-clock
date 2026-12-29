"""Printable rocking test kit: one weighted core and three slip-on outer shapes, 50 mm (2 in) wide.
Everything is a flat extrusion, so it prints on its side with no supports. Run: python3 kit.py"""
import math, os, json
from build123d import *
from shapely.geometry import Polygon, Point, box
from motion import A, B, C, G
W=50.0; WALL=1.6; GAP=0.35; CORE_W=46.0; FLOOR=2.0; PETG=1.27e-3
BAR=(25.4,6.35,44.0); BAR_G=BAR[0]*BAR[1]*BAR[2]*7.85e-3
Y0,Z0,PITCH=4.4,4.9,8.0; SLOT=(26.0,6.8)     # ladder of slots for the steel
SHIFT=(.3,2.1,2.4)+(3.4,)*5+(1.5,0,0)      # each slot moved back this much, to put the balance point where the clock's is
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
    c=poly(A).intersection(poly(B)).intersection(poly(C)).buffer(-(WALL+GAP),join_style=2).simplify(.02)
    inner=c.buffer(-1.6,join_style=2); slots=[]; z=Z0
    while True:
        y=Y0+(SHIFT[len(slots)] if len(slots)<len(SHIFT) else 0); b=box(y,z,y+SLOT[0],z+SLOT[1])
        if not c.buffer(-1.19).contains(b): break
        slots.append(b); z+=PITCH
    holes=list(slots)
    back=inner
    for b in slots: back=back.difference(b.buffer(1.25,join_style=2))
    back=back.difference(box(0,0,Y0+SLOT[0]+1.2,90))      # open the empty back, keep two ribs
    for zc in (30,50): back=back.difference(box(0,zc-.7,60,zc+.7))
    holes+=[g for g in getattr(back,'geoms',[back]) if g.area>40]
    return c,slots,holes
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
    return s
def balance(sh,co,use,slots):
    """whole slice: grams, balance point, swing radius squared"""
    it=[]
    for p in (sh,co):
        m=p.volume*PETG; c=p.center(CenterOf.MASS); I=p.matrix_of_inertia[2][2]*PETG/m; it.append((m,c.X,c.Y,I))
    for i in use:
        c=slots[i].centroid; it.append((BAR_G,c.x,c.y,(BAR[0]**2+BAR[1]**2)/12))
    M=sum(i[0] for i in it); y=sum(i[0]*i[1] for i in it)/M; z=sum(i[0]*i[2] for i in it)/M
    return M,y,z,sum(i[0]*(i[3]+(i[1]-y)**2+(i[2]-z)**2) for i in it)/M,[round(i[0]) for i in it[:2]]
if __name__=='__main__':
    import itertools
    c,sl,ho=core2d(); co=core(); print('slots',len(sl),'core g',co.volume*PETG, 'solids',len(co.solids()))
    export_stl(co,'out/core.stl',tolerance=.004,angular_tolerance=.008); export_step(co,'out/core.step'); R={}
    for n,s in (('small-20',A),('middle-35',B),('large-45',C)):
        sh=shell(s); export_stl(sh,f'out/shape-{n}.stl',tolerance=.004,angular_tolerance=.008); export_step(sh,f'out/shape-{n}.step')
        best=min((abs(q[1]-G[0])+abs(q[2]-G[1])+abs(q[3]-714)/150,u,q) for u in itertools.combinations(range(len(sl)),4) for q in [balance(sh,co,u,sl)])
        clash=(sh&co); v=0 if clash is None else sum(x.volume for x in (clash if isinstance(clash,(list,ShapeList)) else [clash]))
        bb=sh.bounding_box(); print(n,'slots',best[1],[round(x,1) if not isinstance(x,list) else x for x in best[2]],'overlap',round(v,2),[round(x,1) for x in bb.size],'solids',len(sh.solids()))
        R[n]=dict(slots=best[1],g=best[2][0],y=best[2][1],z=best[2][2],k2=best[2][3])
        # what moving one piece does
        if s is B:
            u=list(best[1])
            for i in range(len(sl)):
                if i not in u:
                    q=balance(sh,co,u[:3]+[i],sl); print('   top piece in slot',i+1,'->',round(q[1],1),round(q[2],1))
    json.dump(dict(core=list(c.exterior.coords),slots=[list(b.exterior.coords) for b in sl],holes=[list(h.exterior.coords) for h in ho],res=R),open('out/kit.json','w'))

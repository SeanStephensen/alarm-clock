"""Rocker study: one arc from the base edge to a corner on the back, no flat on it.
y = mm back from the face, z = mm up. The clock pivots on the base edge, rolls on the arc,
then pivots on the back corner. Rigid 2D body on a hard table, no slip.
Energy is written as mm of lift of the centre of weight."""
import math
G=(20.2,31.4); M=0.578; W=M*9.81; H=86.0; D=53.6
def k2():
    """radius of gyration squared about G, from the parts of mech/pdr/package.py (boxes)"""
    import sys; sys.path[:0]=['../pdr','../concept']
    import package as p
    it=[v for v in p.PARTS.values() if v]
    m=sum(v[6] for v in it); I=0
    gy=sum(v[6]*(v[2]+v[3])/2 for v in it)/m; gz=sum(v[6]*(v[4]+v[5])/2 for v in it)/m
    for v in it: I+=v[6]*(((v[2]+v[3])/2-gy)**2+((v[4]+v[5])/2-gz)**2+((v[3]-v[2])**2+(v[5]-v[4])**2)/12)
    # printed case and wiring 120 g: a hollow 86 x 50 outline
    s=120; I+=s*((86**2+50**2)/12*1.5); m+=s
    return I/m
K2=800.0
class Rocker:
    def __init__(s,rest,b,d,G=G,depth=D,shape=None):
        s.G=G; s.b=b; s.D=depth; s.rest=rest; s.d=d
        if shape: s.C,s.R,s.zc=shape
        else:
            t=math.radians(rest)
            s.C=(G[0]-d*math.sin(t),G[1]+d*math.cos(t))
            s.R=math.hypot(b-s.C[0],s.C[1])
            q=s.R**2-(depth-s.C[0])**2
            s.zc=s.C[1]-math.sqrt(q) if q>0 else None
        s.a1=math.degrees(math.asin((b-s.C[0])/s.R)); s.a2=math.degrees(math.asin(min(1,(depth-s.C[0])/s.R)))
    def contact(s,t):
        a=math.radians(min(max(t,s.a1),s.a2)); 
        if t<=0: return (0,0) if t<0 else (s.G[0],0)
        return (s.C[0]+s.R*math.sin(a),s.C[1]-s.R*math.cos(a))
    def h(s,t):
        c=s.contact(t); r=math.radians(t); return (c[0]-s.G[0])*math.sin(r)+(s.G[1]-c[1])*math.cos(r)
    def peaks(s):
        t1=math.degrees(math.atan2(s.b-s.G[0],s.G[1])); t2=math.degrees(math.atan2(s.D-s.G[0],s.G[1]-s.zc))
        return t1,s.h(t1),t2,s.h(t2)
    def rot(s,p,t):
        r=math.radians(t); return (p[0]*math.cos(r)+p[1]*math.sin(r),-p[0]*math.sin(r)+p[1]*math.cos(r))
    def restpt(s):
        T=[i/20 for i in range(20*4,1700)]; t1,_,t2,_=s.peaks()
        return min((t for t in T if t1<t<t2),key=s.h)
    def report(s):
        t1,h1,t2,h2=s.peaks(); t0=s.restpt(); h0=s.h(t0); up=s.G[1]
        c=s.contact(t0); r2=(c[0]-s.G[0])**2+(c[1]-s.G[1])**2
        per=2*math.pi*math.sqrt((K2+r2)/1000/9.81/ s.d) if s.d else 0
        # largest static push/pull, at 78 mm up the face, square to the face
        def F(lo,hi,sg):
            best=0
            t=lo
            while t<hi:
                g=(s.h(t+.05)-s.h(t-.05))/.1*180/math.pi if t>.1 else s.b-s.G[0]
                c=s.contact(max(t,.01)); best=max(best,sg*W*g/(78-c[1])); t+=.1
            return best
        # nod from 0.5 N straight down on the centre pad (y 19)
        nod=None
        for i in range(0,600):
            t=t0+i/10; c=s.rot(s.contact(t),t); p=s.rot((19,H),t); g=s.rot(s.G,t)
            if t>=t2: break
            if .5*(p[0]-c[0])<=W*(c[0]-g[0]): nod=i/10;break
        # a straight 30 mm plug in the port (z 39.5): tilt at which it touches the table
        plug=None
        for i in range(0,900):
            t=i/10; f=s.rot(s.contact(t),t)[1]; e=min(s.rot((s.D+30,39.5-4),t)[1],s.rot((s.D+30,39.5+4),t)[1])
            if e<f: plug=t;break
        gap=lambda y,z:s.R-math.hypot(y-s.C[0],z-s.C[1]) if y>s.b or 1 else 9
        return dict(rest=round(t0,1),b=s.b,R=round(s.R,1),C=tuple(round(x,1) for x in s.C),zc=round(s.zc,1),a1=round(s.a1,1),a2=round(s.a2,1),
          leave=(round(t1,1),round(h1-up,2)),catch=round(h1-h0,2),h0=round(h0-up,2),top=(round(t2,1),round(h2-h0,2)),
          ratio=round(math.sqrt((h2-up)/(h1-up)),2),push=round(F(0,t1,1),2),pull=round(F(t1,t0,-1),2),over=round(F(t0,t2,1),2),T=round(per,2),nod=nod,plug=plug,
          plate=round(gap(30.55,1.65),1),collar=round(gap(48.5,19.4),1),batt=round(gap(35.6,8.7),1))
if __name__=='__main__':
    print('k2',k2())
    for rest in (15,20,25,30,35,40,45):
        for b in (26,28,30,32):
            for d in (15,25,40,70):
                try: r=Rocker(rest,b,d)
                except ValueError: continue
                if r.zc is None or r.a1<0 or r.zc>30: continue
                try: q=r.report()
                except Exception as e: continue
                if q['catch']<.2: continue
                print({k:v for k,v in q.items() if k not in('C',)}, 'd',d)

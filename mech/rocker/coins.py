"""Where stacks of quarters go so the slice has the clock's weight, balance and swing. Search only."""
import math,random,sys
import numpy as np
from shapely.geometry import Polygon,Point,LineString
from motion import A,B,C,G
QR,QT,QM=11.94,1.58,4.4          # Canadian quarter radius, thickness, grams
def out(s): return Polygon(s.poly(80)+[(s.D,64.4),(32,86),(0,86)])
WALL,GAP=2.0,.35
def solve(shapes,width,npk,M=578,seed=0,tries=300):
    core=out(shapes[0])
    for s in shapes[1:]: core=core.intersection(out(s))
    core=core.buffer(-(WALL+GAP))
    ok=core.buffer(-(QR+.25+1.0)); cap=int((width-3.2)/QT)
    sh=out(shapes[0]); ring=sh.difference(sh.buffer(-WALL)); mr=ring.area*width*1.27e-3; cr=ring.centroid
    rnd=random.Random(seed); best=None; minx,miny,maxx,maxy=ok.bounds
    from scipy.optimize import linprog
    for _ in range(tries):
        P=[]
        for _k in range(400):
            if len(P)==npk: break
            p=(rnd.uniform(minx,maxx),miny+(maxy-miny)*rnd.random()**1.5)
            q=ok.exterior.interpolate(ok.exterior.project(Point(p))) if rnd.random()<.75 or not ok.contains(Point(p)) else Point(p)
            if all(math.hypot(q.x-a[0],q.y-a[1])>2*QR+1.5 for a in P): P.append((q.x,q.y))
        if len(P)<npk: continue
        holes=core
        for p in P: holes=holes.difference(Point(p).buffer(QR+.25))
        web=holes; mc=web.area*.45*width*1.27e-3; cc=web.centroid     # core about 45 % solid
        need=M-mr-mc
        # counts: least squares on G and k2 with bounds
        r=np.array(P); 
        I0=mr*750+mc*((cc.x-G[0])**2+(cc.y-G[1])**2+600)
        k=((r-np.array(G))**2).sum(1)+QR**2/2
        A_=np.array([np.ones(npk)*30,(r[:,0]-G[0]),(r[:,1]-G[1]),k/40])
        b_=np.array([need*30,-(mr*(cr.x-G[0])+mc*(cc.x-G[0])),-(mr*(cr.y-G[1])+mc*(cc.y-G[1])),(714*M-I0)/40])
        from scipy.optimize import lsq_linear
        z=lsq_linear(A_,b_,(0,cap*QM))
        n=np.round(z.x/QM); m=n*QM; T=mr+mc+m.sum()
        gy=(mr*cr.x+mc*cc.x+m@r[:,0])/T; gz=(mr*cr.y+mc*cc.y+m@r[:,1])/T; k2=(I0+m@k)/T
        err=abs(T-M)/20+math.hypot(gy-G[0],gz-G[1])*2+abs(k2-714)/60
        if best is None or err<best[0]: best=(round(err,2),[(round(a,1),round(c,1)) for a,c in P],n.astype(int).tolist(),int(n.sum()),round(T),round(gy,1),round(gz,1),round(k2),round(mr),round(mc))
    return cap,best
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    J=[(s,w,n) for s in ('AB','ABC') for w in (50,65) for n in (4,5)]
    S=dict(A=A,B=B,C=C)
    with ProcessPoolExecutor() as ex:
        f=[(j,ex.submit(solve,[S[c] for c in j[0]],j[1],j[2])) for j in J]
        for j,q in f: print(j,q.result())

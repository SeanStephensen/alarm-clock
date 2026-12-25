import sys, math
sys.path.insert(0,'../concept')
import vak
from study import h, rests
def arcpts(c,R,a0,a1,n=80): return [(c[0]+R*math.sin(math.radians(a0+(a1-a0)*i/n)), c[1]-R*math.cos(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def arc3(p0,pm,p1,n=30):
    # circle through 3 points
    ax,ay=p0;bx,by=pm;cx,cy=p1
    d=2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    ux=((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by))/d
    uy=((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax))/d
    r=math.hypot(ax-ux,ay-uy); t0=math.atan2(ay-uy,ax-ux); t1=math.atan2(cy-uy,cx-ux)
    tm=math.atan2(by-uy,bx-ux)
    def between(a,b,m):
        d1=(m-a)%(2*math.pi); d2=(b-a)%(2*math.pi); return d1<d2
    if not between(t0,t1,tm): t1=t1-2*math.pi if t1>t0 else t1+2*math.pi
    return [(ux+r*math.cos(t0+(t1-t0)*i/n), uy+r*math.sin(t0+(t1-t0)*i/n)) for i in range(n+1)]
def profile(top):
    v=vak; P=[(0,0),(v.b,0)]+arcpts(v.RC,v.R,v._a0,45-v._h)+arcpts(v.RC,v.R,45+v._h,90)
    if top=='slope': P+=[v.SLOPE[0],v.SLOPE[1]]
    else:
        q0,q1=v.SLOPE_B; a=v._fillet((v.D,v.cy),q0,q1,v.RB_BACK); c=v._fillet(q0,q1,(0,v.H),v.RB_TOP)
        P+=arc3(*a)+arc3(*c)
    return P+[(0,v.H)]
def analyse(top,G,m):
    P=profile(top); W=m/1000*9.81; v=vak
    r=rests(P,G,lo=-5,hi=120)
    r45=[x for x in r if 40<=x[0]<=50][0]
    out={'rests':r,'back90':round(h(P,90,G)-r45[3],2),'upright_push':round(W*(v.b-G[0])/86,2)}
    th=math.radians(45); hh=v.FLAT/2/v.R
    e1=(v.RC[0]+v.R*math.sin(th-hh), v.RC[1]-v.R*math.cos(th-hh)); e2=(v.RC[0]+v.R*math.sin(th+hh), v.RC[1]-v.R*math.cos(th+hh))
    rot=lambda p:(p[0]*math.cos(th)+p[1]*math.sin(th), -p[0]*math.sin(th)+p[1]*math.cos(th))
    g,a,b=rot(G),rot(e1),rot(e2); zmin=min(rot(p)[1] for p in P)
    out['pull45']=round(W*abs(g[0]-a[0])/(rot((0,86))[1]-zmin),2)
    taps={}
    nd=(-math.sin(th),-math.cos(th))
    for py in (10,19,28):
        p=rot((py,86))
        down = W*abs(g[0]-b[0])/abs(p[0]-b[0]) if p[0]>b[0] else float('inf')
        sq=[]
        for e,nm in ((a,'forward'),(b,'back')):
            rx,rz=p[0]-e[0],p[1]-e[1]; mF=rx*nd[1]-rz*nd[0]; mG=-(g[0]-e[0])*W
            if mF*mG<0: sq.append((nm,round(abs(mG/mF),2)))
        taps[py]=(round(down,2),sq)
    out['taps45']=taps
    out['upright_pads_inside_base']= 28 < v.b
    out['swipe_side_N']=round(W*(50.5-3)/86,2)
    out['slide_N']=round(0.6*W,2)
    out['flat_offset_mm']=round((g[0]-(a[0]+b[0])/2),1)
    return out
if __name__=='__main__':
    for top,G,m in (('slope',(19.5,31.1),540),('blend',(19.6,31.2),540)):
        print(top, analyse(top,G,m))

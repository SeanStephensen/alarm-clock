import math
W=0.445*9.81
def arc(c,R,a0,a1,n=60):
    return [(c[0]+R*math.sin(math.radians(a0+(a1-a0)*i/n)), c[1]-R*math.cos(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
# --- parts (y0,y1,z0,z1,g,label)
def parts(speaker=(33,53,30,50), usb=(45,57,52.5,60.5)):
    return [((3.6,7,5,80),30,'screen + front light'),((9,30,4,80),108,'2 cells (ends)'),
     (speaker,30,'speaker box'),((9,15,35,78),8,'MCU board'),((16,22,35,62),6,'charger'),
     ((23,29,35,76),14,'amp, IMU, gauge, RTC, sensor'),(usb,3,'USB-C'),((15,23,80,82),3,'lights'),
     ((9,27,4,33),123,'steel')]
def perim_centroid(P):
    L=0;y=0;z=0
    for a,b in zip(P,P[1:]+P[:1]):
        l=math.dist(a,b); L+=l; y+=l*(a[0]+b[0])/2; z+=l*(a[1]+b[1])/2
    return L,(y/L,z/L)
L0=None
def G_of(P,pp,shell=100,wiring=20):
    global L0
    L,c=perim_centroid(P)
    if L0 is None: L0=L
    sm=shell*L/L0
    m=sm+wiring; my=(sm+wiring)*c[0]; mz=(sm+wiring)*c[1]   # wiring at shell centroid (approx)
    for b,g,_ in pp: m+=g; my+=g*(b[0]+b[1])/2; mz+=g*(b[2]+b[3])/2
    return m,(my/m,mz/m)
def h(P,th,G):
    u=(-math.sin(math.radians(th)),math.cos(math.radians(th)))
    return G[0]*u[0]+G[1]*u[1]-min(p[0]*u[0]+p[1]*u[1] for p in P)
def rests(P,G,lo=-5,hi=100,step=0.1):
    ths=[lo+i*step for i in range(int((hi-lo)/step))]
    H=[h(P,t,G) for t in ths]
    mins=[i for i in range(1,len(H)-1) if H[i]<=H[i-1] and H[i]<H[i+1]]
    maxs=[i for i in range(1,len(H)-1) if H[i]>=H[i-1] and H[i]>H[i+1]]
    out=[]
    for i in mins:
        lf=[H[j] for j in maxs if j<i]; lb=[H[j] for j in maxs if j>i]
        out.append((round(ths[i]),round(lf[-1]-H[i],2) if lf else None, round(lb[0]-H[i],2) if lb else None, round(H[i],1)))
    return out
def area(P):
    return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1])))/2
def inside(P,pt):
    # convex polygon, counter-clockwise check either orientation
    s=None
    for a,b in zip(P,P[1:]+P[:1]):
        cr=(b[0]-a[0])*(pt[1]-a[1])-(b[1]-a[1])*(pt[0]-a[0])
        if abs(cr)<1e-9: continue
        if s is None: s=cr>0
        elif (cr>0)!=s: return False
    return True
def fits(P,pp,wall=2.0):
    bad=[]
    for b,g,lab in pp:
        y0,y1,z0,z1=b
        for q in ((y0-wall,max(z0-wall,0.01)),(y1+wall,max(z0-wall,0.01)),(y1+wall,z1+wall),(y0-wall,z1+wall)):
            if not inside(P,q): bad.append(lab); break
    return bad
# --- profiles
def topback_round(R=25.4,D=60):
    c=(D-R,86-R); return [(D,86-R)]+arc(c,R,90,180,30)[1:]   # from back up over to top
def rocker_arcflat(C,R,D,flat=20):
    yb=C[0]+math.sqrt(R*R-C[1]**2); a0=math.degrees(math.asin((yb-C[0])/R)); hh=math.degrees(flat/2/R)
    aend=90 if D>=C[0]+R-1e-6 else math.degrees(math.asin((D-C[0])/R))
    pts=[(0,0),(yb,0)]+arc(C,R,a0,45-hh)+arc(C,R,45+hh,aend)
    if pts[-1][0]<D-1e-6 or aend<90: pts.append((D,pts[-1][1]))
    return pts
def profile(rocker,top):
    # rocker ends at back (D, z_r); top starts at (D, z_t) going over to (.,86); close at front
    P=rocker+[p for p in top]+[(0,86)]
    return P

import math
M=0.445*9.81  # N
G=(21.6,37.0)
def arcpts(c,R,a0,a1,n=400):
    return [(c[0]+R*math.sin(math.radians(a0+(a1-a0)*i/n)), c[1]-R*math.cos(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def topback(zb):
    pts=[(60,zb),(60,60.6)]
    for i in range(1,41):
        t=math.radians(90*i/40); pts.append((34.6+25.4*math.cos(t),60.6+25.4*math.sin(t)))
    return pts+[(0,86),(0,0)]
def profile(c,R,w=0,flat_ang=45):
    yb=c[0]+math.sqrt(R*R-c[1]**2)
    a0=math.degrees(math.asin((yb-c[0])/R))
    if w:
        h=math.degrees(w/2/R)
        pts=[(0,0),(yb,0)]+arcpts(c,R,a0,flat_ang-h)+arcpts(c,R,flat_ang+h,90)
    else: pts=[(0,0),(yb,0)]+arcpts(c,R,a0,90)
    return pts+topback(c[1]), yb
def h(pts,th,g=G):
    u=(-math.sin(math.radians(th)),math.cos(math.radians(th)))
    return (g[0]*u[0]+g[1]*u[1])-min(p[0]*u[0]+p[1]*u[1] for p in pts)
def analyse(name,c,R,w,g=G):
    pts,yb=profile(c,R,w)
    ths=[i*0.1 for i in range(-50,800)]
    H=[h(pts,t,g) for t in ths]
    mins=[ths[i] for i in range(1,len(H)-1) if H[i]<=H[i-1] and H[i]<H[i+1]]
    maxs=[ths[i] for i in range(1,len(H)-1) if H[i]>=H[i-1] and H[i]>H[i+1]]
    # report rests and barrier heights
    out=[]
    for m in mins:
        hm=h(pts,m,g)
        lo=[x for x in maxs if x<m]; hi=[x for x in maxs if x>m]
        bl=h(pts,lo[-1],g)-hm if lo else None; bh=h(pts,hi[0],g)-hm if hi else None
        out.append((round(m,1), None if bl is None else round(bl,2), None if bh is None else round(bh,2)))
    return yb,out,maxs
def press_threshold(c,R,w,g=G,pad=(19,86)):
    # at the 45 deg rest on a flat: vertical press on the pad needed to tip about either flat edge
    th=math.radians(45)
    h_=math.degrees(w/2/R)
    def P(a): return (c[0]+R*math.sin(math.radians(a)), c[1]-R*math.cos(math.radians(a)))
    e1,e2=P(45-h_),P(45+h_)   # front-lower edge, back-upper edge
    # horizontal world coordinate: x = y*cos(th) - z*sin(th)?? use projection on table direction t=(cos th, sin th)
    t=(math.cos(th),math.sin(th))
    X=lambda p:p[0]*t[0]+p[1]*t[1]
    xg,xp,x1,x2=X(g),X(pad),X(e1),X(e2)
    res={}
    for nm,xe in (('tip forward over front edge',x1),('tip back over back edge',x2)):
        arm_g=xg-xe; arm_p=xp-xe
        if arm_p*arm_g<0 or abs(arm_p)<1e-6: res[nm]=None; continue
        # press pushes down at pad; tips about edge if pad on the far side of the edge from G
        res[nm]=None
    # simpler: G must stay between edges; press F at xp moves combined centre: (M*xg+F*xp)/(M+F)
    lo,hi=min(x1,x2),max(x1,x2)
    for nm,xe in (('front edge',x1),('back edge',x2)):
        if (xp-xe)*(xg-xe)>=0 and not (lo<=xp<=hi):
            # pad beyond this edge on same side as G? then pressing pushes G past only if pad outside
            pass
        if not (lo<=xp<=hi) and ((xp<lo and xe==lo) or (xp>hi and xe==hi)):
            F=M*abs(xg-xe)/abs(xp-xe)
            res[nm]=round(F,2)
    return res, round(xg-lo,1), round(hi-xg,1)
cases=[('Approved curve',(0,51.96),60)]
for s in (3,4,5):
    c=(G[0]-s, G[1]+s); R=60-c[0]; cases.append((f'B s={s}',c,R))
for name,c,R in cases:
    for w in (0,10,16,20,24):
        yb,rests,maxs=analyse(name,c,R,w)
        extra=''
        if w: extra=press_threshold(c,R,w)
        print(f'{name:16} c=({c[0]:.1f},{c[1]:.1f}) R={R:.1f} base edge {yb:.1f} flat {w:2}: rests(angle, lift fwd, lift back) {rests} {extra}')
    print()

print('---- detail')
def world(p,th,pts):
    a=math.radians(th); u=(-math.sin(a),math.cos(a)); t=(math.cos(a),math.sin(a))
    zmin=min(q[0]*u[0]+q[1]*u[1] for q in pts)
    return (p[0]*t[0]+p[1]*t[1], p[0]*u[0]+p[1]*u[1]-zmin)
for name,c,R in cases:
    for w in (0,12,16,20):
        pts,yb=profile(c,R,w)
        F_up=M*(yb-G[0])/86   # horizontal push at the top to leave upright
        # from 45 rest: horizontal pull forward at top front corner, pivot front flat edge
        hh=math.degrees(w/2/R) if w else 0
        e1=(c[0]+R*math.sin(math.radians(45-hh)), c[1]-R*math.cos(math.radians(45-hh)))
        xg=world(G,45,pts)[0]; xe=world(e1,45,pts)[0]; zc=world((0,86),45,pts)[1]
        F45=M*max(xg-xe,0)/zc
        # tolerance: G shifted 2 mm in 4 directions, rest angle near 45?
        tol=[]
        for dg in ((2,0),(-2,0),(0,2),(0,-2)):
            g2=(G[0]+dg[0],G[1]+dg[1])
            ths=[i*0.1 for i in range(100,1300)]
            Hs=[h(pts,t,g2) for t in ths]
            mins=[round(ths[i]) for i in range(1,len(Hs)-1) if Hs[i]<=Hs[i-1] and Hs[i]<Hs[i+1]]
            tol.append(mins)
        print(f'{name:16} flat {w:2}: push to leave upright {F_up:.2f} N; pull at top to leave 45 {F45:.2f} N; rest angles with G moved 2 mm back/fwd/up/down {tol}')

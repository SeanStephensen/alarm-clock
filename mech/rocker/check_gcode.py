"""Reads the sliced sleeve: how closely the outermost printed line follows the designed curve, and where layers start."""
import sys,re,math
from shapely.geometry import Polygon,Point,LineString
from motion import B
f=sys.argv[1]; X=Y=Z=0; ext=False; L={}; cur=None; seam=[]; e0=False
ox,oy=110-53.6/2,110-43
for l in open(f):
    if l.startswith(';TYPE:'): ext=l.strip()==';TYPE:External perimeter'; cur=None; continue
    if l.startswith(';Z:'): Z=float(l[3:]); continue
    m=re.match(r'G1 ',l)
    if not m: continue
    d=dict((k,float(v)) for k,v in re.findall(r'([XYE])([-\d.]+)',l))
    x,y=d.get('X',X),d.get('Y',Y)
    if ext and 'E' in d and d['E']>0 and ('X' in d or 'Y' in d):
        if cur is None: cur=[(X-ox,Y-oy)]; L.setdefault(Z,[]).append(cur)
        cur.append((x-ox,y-oy))
    elif 'X' in d or 'Y' in d: cur=None
    X,Y=x,y
prof=Polygon(B.poly(400)+[(53.6,64.4),(32,86),(0,86)])
worst=0; starts=[]; dev=[]
for z,ps in sorted(L.items()):
    if z<1 or z>49: continue
    outer=max(ps,key=lambda p:LineString(p).envelope.area)
    starts.append(outer[0])
    for a,b in zip(outer,outer[1:]):
        for t in (0,.5):
            p=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
            th=math.atan2(p[0]-B.C[0],B.C[1]-p[1])
            if B.a1+.03<th<B.a2-.03 and p[1]<B.C[1]-30: dev.append(B.R-math.hypot(p[0]-B.C[0],p[1]-B.C[1]))
print('layers',len(starts),'line centre inside the curve: min',round(min(dev),3),'max',round(max(dev),3),'points',len(dev))
print('layer starts (back, up): x',round(min(s[0] for s in starts),1),round(max(s[0] for s in starts),1),'y',round(min(s[1] for s in starts),1),round(max(s[1] for s in starts),1))

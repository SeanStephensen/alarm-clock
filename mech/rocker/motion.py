"""Motion of the shape concepts: static numbers and a flick test, 2D rigid body, no slip.
heel = tilt (deg) where the arc ends in a straight heel up to the back face (None: arc runs to the back)."""
import math
from rock import G,W,K2 as _k
K2=714.0      # mm2, from the parts model (rock.k2)
g=9810.0
class P:
    def __init__(s,name,rest,b,d,heel=None,D=53.6,G=G):
        s.name,s.b,s.D,s.G,s.d=name,b,D,G,d; t=math.radians(rest)
        s.C=(G[0]-d*math.sin(t),G[1]+d*math.cos(t)); s.R=math.hypot(b-s.C[0],s.C[1])
        s.a1=math.asin((b-s.C[0])/s.R); full=math.asin((D-s.C[0])/s.R)
        s.a2=math.radians(heel) if heel else full
        s.E=s.pt(s.a2); s.Pc=(D,s.E[1]+(D-s.E[0])*math.tan(s.a2)) if heel else s.E
        s.rest=t
    def pt(s,a): return (s.C[0]+s.R*math.sin(a),s.C[1]-s.R*math.cos(a))
    def con(s,t):
        if t<0: return (0,0)
        if t<s.a1: return (s.b,0)
        if t<=s.a2: return s.pt(t)
        return s.Pc
    def h(s,t):
        c=s.con(t); return (c[0]-s.G[0])*math.sin(t)+(s.G[1]-c[1])*math.cos(t)
    def dh(s,t):
        c=s.con(t); return (c[0]-s.G[0])*math.cos(t)-(s.G[1]-c[1])*math.sin(t)
    def r2(s,t):
        c=s.con(t); return (c[0]-s.G[0])**2+(c[1]-s.G[1])**2
    def stat(s):
        up=s.G[1]; e1=math.hypot(s.b-s.G[0],up)-up
        rp=(s.Pc[0]-s.G[0],s.G[1]-s.Pc[1]); e2=math.hypot(*rp)-up; h0=s.h(s.rest)-up
        def F(a,b_,sg):
            return max(sg*W*s.dh(a+(b_-a)*i/800)/(78-s.con(a+(b_-a)*i/800)[1]) for i in range(1,800))
        t1=math.atan2(s.b-s.G[0],up); t2=math.atan2(*rp); r=math.degrees
        # room kept by the wall-side of the profile for inside parts (needs 2 mm)
        def gap(y,z):
            q=min((math.hypot(y-p[0],z-p[1]) for p in s.poly()))
            return q
        def rot(p,t): return (p[0]*math.cos(t)+p[1]*math.sin(t),-p[0]*math.sin(t)+p[1]*math.cos(t))
        nod=None
        for i in range(1,500):
            t=s.rest+math.radians(i/10); c=rot(s.con(t),t); p=rot((19,86),t); q=rot(s.G,t)
            if .5*(p[0]-c[0])<=W*(c[0]-q[0]): nod=i/10; break
        plug=None
        for i in range(0,900):
            t=math.radians(i/10); f=rot(s.con(t),t)[1]
            if rot((s.D+30,35.5),t)[1]<f: plug=i/10; break
        return dict(name=s.name,b=s.b,R=round(s.R,1),C=[round(x,1) for x in s.C],arc=(round(r(s.a1),1),round(r(s.a2),1)),corner=round(s.Pc[1],1),
          leave_deg=round(r(t1),1),leave=round(e1,2),rest_h=round(h0,2),catch=round(e1-h0,2),top_deg=round(r(t2),1),top_from_rest=round(e2-h0,2),
          ratio=round(math.sqrt(e2/e1),2),push=round(W*(s.b-s.G[0])/78,2),pull=round(F(t1,s.rest,-1),2),over=round(max(F(s.rest,s.a2,1),W*s.dh(s.a2+1e-4)/(78-s.Pc[1])),2),
          T=round(2*math.pi*math.sqrt((K2+s.r2(s.rest))/g/s.d),2),nod=nod,plug30=plug,plate=round(gap(30.55,1.65),1),collar=round(gap(48.5,19.4),1),batt=round(gap(35.6,8.7),1))
    def poly(s,n=300):
        return [(s.b*i/n,0) for i in range(n+1)]+[s.pt(s.a1+(s.a2-s.a1)*i/n) for i in range(n+1)]+[(s.E[0]+(s.Pc[0]-s.E[0])*i/60,s.E[1]+(s.Pc[1]-s.E[1])*i/60) for i in range(61)]+[(s.D,s.Pc[1]+(64.4-s.Pc[1])*i/200) for i in range(201)]
    def imp(s,p,q):
        a=(p[0]-s.G[0],p[1]-s.G[1]); b=(q[0]-s.G[0],q[1]-s.G[1])
        return (K2+a[0]*b[0]+a[1]*b[1])/(K2+b[0]**2+b[1]**2)
    def run(s,t,w,mu,tmax=30,dt=2e-4,trace=None):
        """returns (where it ends, seconds until still). w in rad/s"""
        T=0; still=0; swings=0
        while T<tmax:
            i=K2+s.r2(t); 
            dr=0
            if s.a1<=t<=s.a2:
                e=1e-4; dr=(s.r2(min(t+e,s.a2))-s.r2(max(t-e,s.a1)))/(min(t+e,s.a2)-max(t-e,s.a1))
            if t==0 and w==0: return 'upright',T
            f=-g*s.dh(t)-.5*dr*w*w; fr=mu*g if s.a1<t<s.a2 else 0
            if abs(w)<2e-3 and abs(f)<=fr and t>s.a1: return 'position 2',T
            w0=w; w+=(f-(math.copysign(fr,w) if w else math.copysign(min(fr,abs(f)),f)))/i*dt
            if w0*w<0 and abs(f)<=fr: w=0
            if w0*w<0: swings+=1
            t0=t; t+=w*dt; T+=dt
            if t0>0>=t or t0<0<=t:
                w*=s.imp((s.b,0),(0,0)) if w<0 else s.imp((0,0),(s.b,0))
                if abs(w)<.12: return 'upright',T
            if s.Pc!=s.E:
                if t0<=s.a2<t: w*=s.imp(s.E,s.Pc)
                if t0>s.a2>=t: w*=s.imp(s.Pc,s.E)
            if t>math.pi/2: return 'on its back',T
            if t<-1.2: return 'on its face',T
            if trace is not None: trace.append((T,math.degrees(t)))
        return '?',T
    def flick(s,x,mu):
        """push from upright at x times the slowest speed that leaves upright"""
        e=(math.hypot(s.b-s.G[0],s.G[1])-s.G[1]); w=x*math.sqrt(2*g*e/(K2+(s.b-s.G[0])**2+s.G[1]**2)); return s.run(1e-9,w,mu)
A=P('Small, 20',20,26,40); B=P('Middle, 35',35,29,25,45); C=P('Large, 45',45,30,25,55)
if __name__=='__main__':
    S=[P('15',15,24,40),P('15',15,23,70),A,B,C]
    for he in (40,42,45): S+=[P(f'heel{he} b29 30',30,29,25,he)]
    for he in (45,48): S+=[P(f'heel{he} b30 32',32,30,25,he),P(f'heel{he} b29 35',35,29,25,he)]
    S.append(P('45 heel 60',45,30,25,58))
    for s in S:
        print(s.stat())
        for mu in (.15,.5,1.0):
            o=[]; last=None
            for i in range(21,64):
                x=i/20; q=s.flick(x,mu)[0]
                if q!=last: o.append((x,q)); last=q
            # rocking time from a pull-and-release 10 deg off
            print('   mu',mu,o,'rock10',s.run(s.rest+math.radians(10),0,mu)[0:2])

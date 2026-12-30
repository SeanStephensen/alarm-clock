"""What a finger does: it moves the top of the clock at a steady speed and lets go. Which way does it end?"""
import math
from motion import P,A,B,C
def go(s,start,rel,v,mu):
    """finger speed v (m/s) at 78 mm up the face; let go at tilt rel (deg)"""
    t=math.radians(rel); c=s.con(t); w=v*1000/(78-c[1])*(1 if rel>start else -1)
    return s.run(t,w,mu,tmax=12,dt=5e-4)
if __name__=='__main__':
    for s in (A,B,C):
        q=s.stat(); print(s.name,q)
        for mu in (.15,.5):
            for nm,st,rel in (('from upright',0,q['leave_deg']+5),('from pos 2',math.degrees(s.rest),math.degrees(s.rest)+10),('pull back',math.degrees(s.rest),q['leave_deg']-2)):
                o=[];last=None;tm=[]
                for i in range(1,31):
                    r,T=go(s,st,rel,i*.02,mu)
                    if r!=last: o.append((round(i*.02,2),r,round(T,1))); last=r
                print('  ',mu,nm,o)

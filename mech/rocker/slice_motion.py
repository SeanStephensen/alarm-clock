"""The coin-weighted slice against the clock, on the same 35 degree curve: does the test tell the truth?"""
import math, motion, push
from motion import P
def one(name,G,k2):
    motion.K2=k2; s=P(name,35,29,25,45); s.G=G; h0=math.atan2(s.b-G[0],G[1])
    s.rest=min((math.radians(i/10) for i in range(int(math.degrees(h0)*10)+10,600)),key=s.h); r=math.degrees(s.rest); q=s.stat()
    lim=lambda st,rel,bad: next((round(v/100,2) for v in range(2,80,1) if push.go(s,st,rel,v/100,.3)[0] in bad),None)
    print(name,'rest',round(r,1),'swing',q['T'],'s; push speed that comes back upright',lim(0,q['leave_deg']+5,('upright','on its back')),'falls',lim(0,q['leave_deg']+5,('on its back',)),'m/s')
one('clock',(20.2,31.4),714); one('slice 27+13',(19.9,31.7),608); one('27+16',(19.7,32.7),602); one('27+10',(20.2,30.6),613)

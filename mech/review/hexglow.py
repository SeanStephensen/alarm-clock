"""Look of one top light through its hexagon: a simple diffuse ray simulation, and the picture used by the
Lights button on the review page. The skin is assumed to scatter light sideways by 0.45 x its thickness and the
case to be light coloured; the printed light test checks both. Run: python3 hexglow.py (numpy, scipy, Pillow)."""
import numpy as np, sys
from scipy.ndimage import gaussian_filter
PX=.1; X,Y=13.,9.2
def lamb(n,rng):
    u,v=rng.random(n),rng.random(n)*2*np.pi; r=np.sqrt(u); return np.stack([r*np.cos(v),r*np.sin(v),np.sqrt(1-u)],1)
def inhex(x,y,af): # points along y
    a=af/2; x=abs(x);y=abs(y); return (x<=a)&(x*.5+y*np.sqrt(3)/2<=a)
def sim(af,skin,well=1.2,gap=2.3,mask=.05,floor=.85,wellr=.8,n=600000,seed=1):
    """lights 1.9 tall on a white floor; ceiling (the mask) sits 'well' below the skin underside"""
    rng=np.random.default_rng(seed); zc=gap-well
    p=np.zeros((n,3)); p[:,:2]=(rng.random((n,2))-.5)*2.6; d=lamb(n,rng); w=np.ones(n)
    H=np.zeros((int(X/PX),int(Y/PX)))
    for b in range(30):
        # step: in cavity (z<zc) or in the well (z>=zc)
        inw=p[:,2]>=zc-1e-9
        up=d[:,2]>0
        tgt=np.where(up,np.where(inw,gap,zc),np.where(inw,zc,-1.9))
        t=(tgt-p[:,2])/np.where(d[:,2]==0,1e-9,d[:,2]); q=p+d*t[:,None]
        nw=w.copy(); nd=d.copy()
        # cavity: wrap in x, white side walls in y
        c=~inw
        oy=c&(abs(q[:,1])>Y/2)
        if oy.any():
            s=(np.sign(d[oy,1])*Y/2-p[oy,1])/d[oy,1]; q[oy]=p[oy]+d[oy]*s[:,None]; l=lamb(oy.sum(),rng); sg=-np.sign(d[oy,1]); nd[oy]=np.stack([l[:,0],l[:,2]*sg,l[:,1]],1); nw[oy]*=floor
        c&=~oy; q[:,0]=np.where(inw,q[:,0],(q[:,0]+X/2)%X-X/2)
        hx=inhex(q[:,0],q[:,1],af)
        a=c&up&~hx; l=lamb(a.sum(),rng); l[:,2]*=-1; nd[a]=l; nw[a]*=mask; q[a,2]=zc-1e-6
        a=c&up&hx; q[a,2]=zc                                 # goes into the well
        a=c&~up; nd[a]=lamb(a.sum(),rng); nw[a]*=floor
        # well
        k=inw&~hx                                            # hits the well wall: re-emit from there
        if k.any():
            lo=np.zeros(k.sum()); hi=t[k].copy()
            for _ in range(18):
                m=(lo+hi)/2; r=p[k]+d[k]*m[:,None]; i=inhex(r[:,0],r[:,1],af); lo=np.where(i,m,lo); hi=np.where(i,hi,m)
            r=p[k]+d[k]*lo[:,None]; r[:,:2]*=.995; ang=np.round(np.arctan2(r[:,1],r[:,0])/(np.pi/3))*np.pi/3; l=lamb(k.sum(),rng); nx,ny=-np.cos(ang),-np.sin(ang)
            nd[k]=np.stack([l[:,2]*nx-l[:,0]*ny,l[:,2]*ny+l[:,0]*nx,l[:,1]],1); q[k]=r; nw[k]*=wellr
        a=inw&hx&up
        ii=np.clip(((q[a,0]+X/2)/PX).astype(int),0,H.shape[0]-1); jj=np.clip(((q[a,1]+Y/2)/PX).astype(int),0,H.shape[1]-1); np.add.at(H,(ii,jj),w[a])
        l=lamb(a.sum(),rng); l[:,2]*=-1; nd[a]=l; nw[a]*=.55
        a=inw&hx&~up; q[a,2]=zc-1e-6
        p,d,w=q,nd,nw
    # skin scatters sideways about 0.45 x its thickness; light through the thick wall ignored here
    return gaussian_filter(H,.45*skin/PX), H.sum()/n
def stats(I,af):
    n,m=I.shape; g=lambda x,y:I[int((x+X/2)/PX),int((y+Y/2)/PX)]
    c=I[n//2-3:n//2+3,m//2-3:m//2+3].mean(); R=af/np.sqrt(3)
    corner=np.mean([g(.85*R*np.cos(a),.85*R*np.sin(a)) for a in np.pi/2+np.arange(6)*np.pi/3])   # inside a corner
    flat=np.mean([g(.85*R*np.cos(a),.85*R*np.sin(a)) for a in np.arange(6)*np.pi/3]) 
    out=np.mean([g((af/2+.7)*np.cos(a),(af/2+.7)*np.sin(a)) for a in np.arange(6)*np.pi/3])
    return [round(float(v/c),2) for v in(corner,flat,out)]
if __name__=='__main__':
    print('size skin | corner, mid-edge, 0.7 mm outside (centre = 1)')
    for af in (4.5,5.5,6.5):
        for sk in (.6,.8,1.0): I,e=sim(af,sk); print(af,sk,stats(I,af))
    from PIL import Image; import os
    I,e=sim(5.5,.8,n=4000000); I=(I+I[::-1]+I[:,::-1]+I[::-1,::-1])/4
    c=I[60:70,41:51].mean(); J=np.clip(I/c*1.3,0,1)**(1/2.2)          # a little over-exposed, as the eye sees it at night
    Image.fromarray((J.T[::-1]*255).astype('uint8')).resize((390,276),3).save(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../site/review/glow.png'))

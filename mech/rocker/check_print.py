"""Print checks on the files themselves: closed mesh, thinnest wall, overhangs, clearance, bed size."""
import trimesh, numpy as np, sys
from shapely.geometry import Polygon
from shapely.ops import unary_union
def layer(m,z):
    s=m.section([0,0,1],[0,0,z]); p,T=s.to_2D(to_2D=np.eye(4)); return unary_union(p.polygons_full)
M={n:trimesh.load(f'out/{n}.stl') for n in ('core','spacer','shape-small-20','shape-middle-35','shape-large-45')}
for n,m in M.items():
    f=m.face_normals; low=m.triangles_center[:,2]>.05
    over=m.area_faces[(f[:,2]<-.75)&low].sum()
    thin=None; L=layer(m,min(25,m.extents[2]/2))
    for w in np.arange(.4,3,.05):                         # widest disc that still covers the section
        lost=L.difference(L.buffer(-w/2+.001).buffer(w/2+.02)).buffer(-.03)
        if lost.area>.3: thin=round(float(w-.05),2); break
    print(n,'watertight',m.is_watertight,'consistent',m.is_winding_consistent,'bodies',m.body_count,'size',m.extents.round(1),'unsupported mm2',round(over,1),'thinnest wall',thin,'g',round(m.volume*1.27e-3,1))
c=layer(M['core'],25)
for n in [k for k in M if k.startswith('shape')]:
    s=layer(M[n],25); hole=Polygon(s.interiors[0]); o=Polygon(c.exterior)
    print(n,'core inside sleeve',hole.contains(o),'clearance',round(o.distance(hole.exterior),3))
b=[Polygon(i) for i in c.interiors]; b=sorted((x for x in b if abs(x.length**2/x.area-12.57)<.1),key=lambda x:x.centroid.y)
for x,k in zip(b,(27,13)): print('bore across',round(2*(x.area/3.14159)**.5,2),'for a 23.88 coin; depth',round(M['core'].extents[2]-2,1),'stack of',k,'=',round(k*1.58,1),'mm')

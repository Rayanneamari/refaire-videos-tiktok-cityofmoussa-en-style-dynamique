"""decale.py PLAN A B images dx:dy[:dz],… : cases de croisement VISIBLES entre les personnages A et B (noms de Char) si B est décalé de (dx,dy,dz) ; sert à choisir un écart avant de recalculer"""
import sys; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']; pl,ca,cb=sys.argv[1:4]; F=[int(x) for x in sys.argv[4].split(',')]; D=[(list(map(float,x.split(':')))+[0,0])[:3] for x in sys.argv[5].split(',')]; sys.argv=['x',pl,'rien']
import numpy as np, bl, run
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as wcv
X=run.contexte(pl); P=run.fn(X); bpy=bl.bpy; sc=bpy.context.scene; sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage=1080,1920,100
NON=('lant','pan','_f0','_f1','halo','glow')
def noms(c): return [o.name for o in bpy.data.objects if o.type=='MESH' and o.data is not None and len(o.data.polygons) and not o.hide_render and o.name.startswith(c+'_') and not any(q in o.name for q in NON)]
A,B=noms(ca),noms(cb)
def geo(n,dg):
    e=bpy.data.objects[n].evaluated_get(dg); m=e.to_mesh(); M=np.array(e.matrix_world); V=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',V); V=V.reshape(-1,3)@M[:3,:3].T+M[:3,3]; m.calc_loop_triangles(); t=np.empty(len(m.loop_triangles)*3,int); m.loop_triangles.foreach_get('vertices',t); e.to_mesh_clear(); return V,t.reshape(-1,3)
def fus(L):
    V=[];T=[];N=[];k=0
    for n,(v,t) in L: V.append(v); T.append(t+k); N+=[n]*len(t); k+=len(v)
    return np.vstack(V),np.vstack(T),N
for k in F:
    sc.frame_set(k+1); dg=bpy.context.evaluated_depsgraph_get(); GA=fus([(n,geo(n,dg)) for n in A]); GB=fus([(n,geo(n,dg)) for n in B]); ta=BVHTree.FromPolygons(GA[0].tolist(),GA[1].tolist()); cp=sc.camera.evaluated_get(dg).matrix_world.translation; L_=[]
    for d_ in D:
        tb=BVHTree.FromPolygons((GB[0]+np.array(d_)).tolist(),GB[1].tolist()); cas={}
        for i,j in ta.overlap(tb):
            c=Vector(GA[0][GA[1][i]].mean(0)); w=wcv(sc,sc.camera,c)
            if not(0<w.x<1 and 0<w.y<1): continue
            key=(int(w.x*135),int((1-w.y)*240)); q=GA[2][i][len(ca)+1:]+'/'+GB[2][j][len(cb)+1:]
            if key in cas: continue
            d=c-cp; L=d.length; d.normalize()
            if ta.ray_cast(cp,d,L-.015)[0] is None and tb.ray_cast(cp,d,L-.015)[0] is None: cas[key]=q
        h={}
        for q in cas.values(): h[q]=h.get(q,0)+1
        L_.append('%s %d %s'%(':'.join('%g'%x for x in d_[:3]),len(cas),' '.join('%s=%d'%x for x in sorted(h.items(),key=lambda x: -x[1])[:3])))
    print('IMAGE %d | '%k+' | '.join(L_),flush=True)

"""croise.py PLAN [pas] [seuil] : construit la scène sans la calculer et cherche les croisements VISIBLES de la caméra entre deux personnages,
et entre la tête (cheveux, plume, chapeau, bougie) d'un personnage et un objet. Mesure = nombre de cases de 8 pixels (image 1080×1920) sur la ligne de croisement."""
import sys; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']; pl=sys.argv[1]; pas=int(sys.argv[2]) if len(sys.argv)>2 else 8; seuil=int(sys.argv[3]) if len(sys.argv)>3 else 8; IM=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else None; sys.argv=['x',pl,'rien']
import numpy as np, bl, run, rig, time
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as wcv
NOMS=[]; _i=rig.Char.__init__
def init(s,name,build,**kw): NOMS.append(name); _i(s,name,build,**kw)
rig.Char.__init__=init
X=run.contexte(pl); P=run.fn(X); bpy=bl.bpy; sc=bpy.context.scene; sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage=1080,1920,100; n=P.n
SAUF=('halo','flame','flamme','fum','brume','jet','bf','fb','glow','rad','trait','lune','ciel','sol','etoile','poussi','haleine','gaine','vague','eau','vent','souf_','lueur','ondes','lsouf','eclat','etinc','neb')
TETE=('head','tif','feather','hat','chap','cand','joue','ear','jaw','nez','front')
NOMS=sorted(set(NOMS),key=len,reverse=True)
def proprio(o):
    for c in NOMS:
        if o.name.startswith(c+'_') or o.name==c: return c
    return None
def transparent(o):
    s=[q.material.name.lower() if q.material else '' for q in o.material_slots]; return bool(s) and all(any(x in q for x in ('halo','flame','fum','brume','eau','verre','glow','feu','lueur','souffle','vent','rayon','haze')) for q in s)
MESH=[o for o in bpy.data.objects if o.type=='MESH' and o.data is not None and len(o.data.polygons) and not transparent(o)]; OWN={o.name:proprio(o) for o in MESH}
def geo(o,dg):
    e=o.evaluated_get(dg); m=e.to_mesh(); M=np.array(e.matrix_world); V=np.empty(len(m.vertices)*3); m.vertices.foreach_get('co',V); V=V.reshape(-1,3)@M[:3,:3].T+M[:3,3]; m.calc_loop_triangles(); t=np.empty(len(m.loop_triangles)*3,int); m.loop_triangles.foreach_get('vertices',t); e.to_mesh_clear(); return V,t.reshape(-1,3)
def boite(o,dg):
    e=o.evaluated_get(dg); M=np.array(e.matrix_world); b=np.array([list(c) for c in e.bound_box])@M[:3,:3].T+M[:3,3]; return b.min(0),b.max(0)
def touche(a,b,e=0.): return bool((a[0]-e<b[1]).all() and (b[0]-e<a[1]).all())
TOT={}; t00=time.time()
for k in (IM or range(0,n,pas)):
    sc.frame_set(k+1); dg=bpy.context.evaluated_depsgraph_get(); cam=sc.camera.evaluated_get(dg); cp=cam.matrix_world.translation; BX={}; vis=[]
    for o in MESH:
        if o.hide_render: continue
        b=boite(o,dg); c=Vector((b[0]+b[1])/2); r=float(np.linalg.norm(b[1]-b[0])/2); d=(c-cp).length
        if d-r>14: continue
        if OWN[o.name] is not None and d>r:
            w=wcv(sc,sc.camera,c); m_=.6
            if w.z<0 or not(-m_<w.x<1+m_ and -m_<w.y<1+m_): continue
        BX[o.name]=b; vis.append(o)
    G={}; A_={}
    def arbre(nm):
        if nm not in A_:
            if nm not in G: G[nm]=geo(bpy.data.objects[nm],dg)
            A_[nm]=BVHTree.FromPolygons(G[nm][0].tolist(),G[nm][1].tolist())
        return A_[nm]
    P1=[o.name for o in vis if OWN[o.name]]; R=[]
    for i,a in enumerate(P1):
        ca=OWN[a]; ta_=any(x in a[len(ca):].lower() for x in TETE)
        for b in P1[i+1:]:
            if OWN[b]!=ca and touche(BX[a],BX[b]): R.append((a,b))
        if ta_ or 'feather' in a:
            for o in vis:
                b=o.name
                if OWN[b] or any(b.lower().startswith(x) for x in SAUF) or len(o.data.polygons)>400000: continue
                if touche(BX[a],BX[b]): R.append((a,b))
    for a,b in R:
        A,B=arbre(a),arbre(b); ov=A.overlap(B)
        if not ov: continue
        cas=set()
        for i,j in ov:
            c=Vector(G[a][0][G[a][1][i]].mean(0)); w=wcv(sc,sc.camera,c)
            if not(0<w.x<1 and 0<w.y<1) or w.z<=0: continue
            key=(int(w.x*135),int((1-w.y)*240))
            if key in cas: continue
            d=c-cp; L=d.length; d.normalize(); cache=False
            for nm in {a,b}|{q for q in A_ if OWN[q] in (OWN[a],OWN[b])}|{q for q in P1 if OWN[q] in (OWN[a],OWN[b]) and any(x in q for x in ('head','tif','torso'))}:
                h=arbre(nm).ray_cast(cp,d,L-.015)
                if h[0] is not None: cache=True; break
            if not cache: cas.add(key)
        if len(cas)>=seuil:
            z=np.array(list(cas)); TOT.setdefault((a,b),[]).append((k,len(cas),'x %.2f-%.2f y %.2f-%.2f'%(z[:,0].min()/135,z[:,0].max()/135,z[:,1].min()/240,z[:,1].max()/240)))
print('== %s : %d images, une sur %d (%.0f s)'%(pl,n,pas,time.time()-t00))
for (a,b),l in sorted(TOT.items(),key=lambda q: -max(x[1] for x in q[1]))[:14]:
    m=max(l,key=lambda x: x[1]); print('  %s x %s : %d cases à l\'image %d (%s) ; images %s'%(a,b,m[1],m[0],m[2],' '.join('%d:%d'%(x[0],x[1]) for x in l)))

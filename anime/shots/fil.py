"""fil.py PLAN [pas] [largeur] : aperçu instantané (silhouettes à plat, sans rendu) pour régler poses, contacts et cadrage. Planche tests/w_PLAN.jpg"""
import sys,time,random; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']; t0=time.time()
import numpy as np,cv2
import combat,duel,bl,plan,fx
from plan import *
REC={}; _m=bl.A.mats
def mats_(o,Ms,*a,**k): REC[o.name]=(o,[np.asarray(m,float) for m in Ms]); return _m(o,Ms,*a,**k)
bl.A.mats=mats_
rien=lambda *a,**k: None
class P0:
    """faux décor : seule la caméra compte"""
def arene_(X,dur=None,**k):
    P=Plan.__new__(Plan); P.nom=X.nom; P.mp=k.get('mp',duel.MOON); P.mr=k.get('mr',27); P.n=max(2,int(round((dur or X.dur)*FPS))); P.dur=P.n/FPS; P.W,P.H,P.spp=720,1280,4; P.sc=bl.reset(); base_mats(); P.p={}; P.cam=bl.camera(); P.faces=[]; P.g={}; P.gf=lambda t: {}; P.t=[i/FPS for i in range(P.n)]; P.blur=True; combat.combat_mats(); P.D=type('D',(),dict(gf=bl.obj('gf'),bunting=None,fm=bl.mesh('flame',flame_mesh())))(); return P
duel.arene=arene_
PTS_=[]; _cr=duel.croise
def croise_(*a,**k):
    r=_cr(*a,**k); PTS_.extend(np.array(p,float) for p in r[1]); return r
duel.croise=croise_; EV=[]
for n in 'langues sillage etincelles eclat_etoile anneau pierres sillon fissures lum_arme bouffees contre feuilles_ vent_bleu eau_mat flaques'.split():
    for mo in (combat,duel):
        if hasattr(mo,n): setattr(mo,n,rien)
for n in 'par_image braises lumiere onde bande vortex mat_time flamme_heros'.split(): setattr(fx,n,rien)
import jeu; jeu.tissus=rien if hasattr(jeu,'tissus') else None
if hasattr(combat,'tissus'): combat.tissus=rien
def pts(o,k=260):
    me=o.data
    if me is None or not hasattr(me,'vertices') or not len(me.vertices): return None
    v=np.zeros(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); r=np.random.default_rng(0); return v if len(v)<=k else np.concatenate([v[r.choice(len(v),k,False)],v[v.argmin(0)],v[v.argmax(0)]])
def coul(n):
    base={'head':(150,190,235),'jaw':(150,190,235),'handR':(150,190,235),'handL':(150,190,235),'tif':(40,60,110),'hat':(70,50,40),'chap':(70,50,40),'feather':(255,255,255)}
    q=n.split('_')[-1]; b=np.array(base.get(q,(60,140,200) if n.startswith('plume') else (150,100,70)),float)
    if q.startswith(('arm','fore')): b=b*.85
    if q.startswith(('leg','shin','foot')): b=b*.65
    return tuple(int(x) for x in b)
def dessin(P,w=200,pas=2,cols=12):
    bpy.context.view_layer.update(); h=w*16//9; I=[]; V={}; W_={}
    for n,(o,Ms) in REC.items():
        if o is P.cam or o.hide_render: continue
        v=pts(o); 
        if v is None: continue
        V[n]=v
    par={n:REC[n][0].parent for n in V}
    def monde(o,i):
        M=np.eye(4) if o.name not in REC else REC[o.name][1][min(i,len(REC[o.name][1])-1)]
        if o.name not in REC: M=np.array(o.matrix_local)
        return (monde(o.parent,i)@M) if o.parent is not None else M
    fixes=[o for o in bpy.data.objects if o.name not in REC and o.parent is not None and o.type=='MESH' and not o.hide_render]
    for o in fixes: v=pts(o); V[o.name]=v if v is not None else np.zeros((1,3))
    ob={n:(REC[n][0] if n in REC else bpy.data.objects[n]) for n in V}
    for i in range(0,P.n,pas):
        im=np.full((h,w,3),(70,40,22),np.uint8); C=np.linalg.inv(P.camM[i]); f=1/(math.tan(math.radians(P.fov[i])/2)*2)
        def pr(q): q=np.asarray(q,float)@C[:3,:3].T+C[:3,3]; z=-q[:,2]; zz=np.maximum(z,.02); return np.stack([w/2+q[:,0]/zz*f*h,h/2-q[:,1]/zz*f*h],1),z
        for a in range(-8,10):
            for A_,B_ in (((a,-9,0),(a,11,0)),((-9,a,0),(10,a,0))):
                L=np.linspace(0,1,40)[:,None]; q,z=pr(np.array(A_)+(np.array(B_)-np.array(A_))*L)
                for u in range(39):
                    if z[u]>.05 and z[u+1]>.05 and np.abs(q[u]).max()<5000 and np.abs(q[u+1]).max()<5000: cv2.line(im,tuple(q[u].astype(int).tolist()),tuple(q[u+1].astype(int).tolist()),(110,72,46),1,cv2.LINE_AA)
        q,z=pr(np.array([P.mp],float));
        if z[0]>0: cv2.circle(im,tuple(np.clip(q[0],-9999,9999).astype(int).tolist()),int(P.mr/z[0]*f*h),(150,140,130),-1,cv2.LINE_AA)
        D=[]
        for n,v in V.items():
            M=monde(ob[n],i); 
            if abs(np.linalg.det(M[:3,:3]))<1e-7: continue
            q,z=pr(v@M[:3,:3].T+M[:3,3])
            if (z<.05).all(): continue
            k=z>.05; D.append((np.median(z[k]),n,q[k],M))
        for z,n,q,M in sorted(D,key=lambda d: -d[0]):
            q=np.clip(q,-4000,4000).astype(np.int32); c=coul(n)
            if n=='hampe' or n in ('lame','lameb'):
                z0,z1=(combat.HZ0,combat.HZ1+.4) if n.startswith('hampe') else (-.1,1.4); s,_=pr(np.array([M[:3,3]+M[:3,2]*a for a in np.linspace(z0,z1,24)])); s=np.clip(s,-4000,4000).astype(np.int32)
                if n.startswith('lame'): cv2.fillConvexPoly(im,cv2.convexHull(q),(40,150,255),cv2.LINE_AA)
                cv2.polylines(im,[s.reshape(-1,1,2)],False,(230,200,160) if n.startswith('hampe') else (200,240,255),2,cv2.LINE_AA)
                if n.startswith('hampe'): e,_=pr(np.array([M[:3,3]+M[:3,2]*(combat.HZ1-.2)+M[:3,0]*.255])); cv2.circle(im,tuple(np.clip(e[0],-4000,4000).astype(int).tolist()),max(2,int(.12/max(z,.1)*f*h)),(230,200,160),-1,cv2.LINE_AA)
                continue
            hu=cv2.convexHull(q); cv2.fillConvexPoly(im,hu,c,cv2.LINE_AA); cv2.polylines(im,[hu],True,tuple(int(x*.55) for x in c),1,cv2.LINE_AA)
            if n.endswith('_head'):
                fb=duel_faces.get(n.split('_')[0]); 
                if fb is not None:
                    e,ze=pr(np.array([M[:3,:3]@np.array(p_)+M[:3,3] for p_ in fb])); nrm=M[:3,:3]@np.array([0,-1,0]); d=P.camM[i][:3,3]-M[:3,3]
                    if nrm@d>0:
                        for k_,p_ in enumerate(e): cv2.circle(im,tuple(np.clip(p_,-4000,4000).astype(int).tolist()),max(1,int((.028 if k_<2 else .018)/max(ze[k_],.1)*f*h)),(30,20,20) if k_<2 else (40,40,160),-1,cv2.LINE_AA)
        for p_ in PTS_:
            e,z_=pr(p_[None]); cv2.drawMarker(im,tuple(np.clip(e[0],-4000,4000).astype(int).tolist()),(80,255,255),cv2.MARKER_STAR,13,1,cv2.LINE_AA)
        cv2.putText(im,'%d'%i,(4,15),0,.45,(255,255,255),1,cv2.LINE_AA); I.append(im)
    n=min(cols,len(I)); I+=[np.zeros_like(I[0])]*(-len(I)%n); return np.concatenate([np.concatenate(I[k:k+n],1) for k in range(0,len(I),n)])
duel_faces={}
if __name__=='__main__':
    nom=sys.argv[1]; pas=int(sys.argv[2]) if len(sys.argv)>2 else 2; w=int(sys.argv[3]) if len(sys.argv)>3 else 200
    _mk=duel.Char.make
    def mk(s):
        _mk(s)
        if s.facebox is not None: a,b,c,z=s.facebox; duel_faces[s.name]=[(-a*.22,-b*.52,z+c*.06),(a*.22,-b*.52,z+c*.06),(0,-b*.52,z-c*.20)]
    duel.Char.make=mk; import rig; rig.Char.make=mk
    P=getattr(duel,nom)(duel.XD(nom)); im=dessin(P,w,pas); cv2.imwrite('/home/user/anime/tests/w_%s.jpg'%nom,im,[1,88]); print('%s : %.1f s'%(nom,time.time()-t0))

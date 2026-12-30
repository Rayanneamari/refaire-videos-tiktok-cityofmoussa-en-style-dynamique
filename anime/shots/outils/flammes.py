"""flammes.py PLAN [pas] : construit la scène sans la calculer et cherche les FLAMMES coupées par un corps, un chapeau, une poutre, un linteau…
Pour chaque flamme visible, 9 points de son axe (du bas à la pointe) ; même test que dedans.py (qui, lui, regarde la cire et la coupelle)."""
import sys,os; nom=sys.argv[1]; pas=int(sys.argv[2]) if len(sys.argv)>2 else 6; sys.argv=['run.py',nom,'essai']; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import numpy as np, bl
from mathutils.bvhtree import BVHTree
from mathutils import Vector
REC,VIS,MOR={}, {}, {}
_m,_h,_mo=bl.Anim.mats,bl.Anim.hide,bl.morph
def mats_(s,o,Ms,f0=1,scale=True): REC[o.name]=np.asarray(Ms,float); return _m(s,o,Ms,f0,scale)
def hide_(s,o,vis,f0=1): VIS[o.name]=np.asarray(vis,float)>.5; return _h(s,o,vis,f0)
bl.Anim.mats=mats_; bl.Anim.hide=hide_
def morph_(o,Vs,f0=1): MOR[o.name]=Vs; return _mo(o,Vs,f0)
bl.morph=morph_
import run
X=run.contexte(nom); P=run.fn(X); n=P.n; bpy=bl.bpy; O=bpy.data.objects
def au(A,k): return A[min(k,len(A)-1)]
W={}
def monde(o):
    if o.name in W: return W[o.name]
    L=np.array(REC[o.name]) if o.name in REC else np.array(o.matrix_basis)[None]
    if o.parent is not None:
        A=monde(o.parent); I=np.array(o.matrix_parent_inverse); m=max(len(A),len(L)); L=np.array([au(A,k)@I@au(L,k) for k in range(m)])
    W[o.name]=L; return L
def vu(o,k):
    q=o
    while q is not None:
        v=VIS.get(q.name)
        if v is not None and not au(v,k): return False
        if v is None and q.hide_render: return False
        q=None                                      # masquer un parent ne masque pas l'enfant
    return True
def bougie(o):
    return o.data.name.split('.')[0]=='flame' or any(q.material and q.material.name.split('.')[0] in ('flame','flameH','flameB','flameL') for q in o.material_slots)
SAUF=('halo','flame','flamme','fum','brume','jet','et','ec','asp','bf','fb','glow','rad','trait','lune','ciel','sol','etoile','anneau','bille','vague','poussi','verre','vitre','haleine','gaine')
B,G=[],[]
for o in O:
    if o.type!='MESH' or o.data is None or len(o.data.vertices)<8: continue
    b=np.array([list(c) for c in o.bound_box]); r=float(np.linalg.norm(b.max(0)-b.min(0))/2); c=b.mean(0); o_=(o,c,r,b)
    if bougie(o): B.append(o_)
    elif 'flame' in o.data.name or r<.03 or 'boug' in o.name or 'hold' in o.name or o.data.name.startswith(('cbh','cbg','cbf','cbo')) or o.name.endswith('_cand') or o.name.startswith(('pilc','courb','dC')): continue
    else: G.append(o_)
MATS={}
def opaque(o):
    if o.data.name in MATS: return MATS[o.data.name]
    s=[q.material.name.lower() if q.material else '' for q in o.material_slots]; ok=not s or not all(any(x in q for x in ('halo','flame','fum','brume','eau','verre','glow','feu','lueur','souffle','vent')) for q in s); MATS[o.data.name]=ok; return ok
T_={}
def arbre(o,k):
    cle=(o.data.name,k if o.name in MOR else -1,o.name if o.name in MOR else '')
    if cle not in T_:
        V=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3)
        if o.name in MOR: V=np.asarray(au(MOR[o.name],k),float).reshape(-1,3)
        T_[cle]=BVHTree.FromPolygons([tuple(v) for v in V],[tuple(p.vertices) for p in o.data.polygons]) if len(o.data.polygons)<400000 else None
    return T_[cle]
def tours(tr,p,d):
    """enroulement le long d'un rayon : sorties moins entrées"""
    s=0; q=Vector(p); d=Vector(d).normalized(); e=1e-4
    for _ in range(64):
        h,nn,i,l=tr.ray_cast(q,d)
        if h is None: return s
        s+=1 if nn.dot(d)>0 else -1; q=h+d*e
    return s
DIR=((.13,.21,.97),(.83,-.37,.41),(-.52,.77,-.36)); out={}
for k in range(0,n,pas):
    Wg=[(o,au(monde(o),k),c,r) for o,c,r,b in G if vu(o,k) and opaque(o)]; Cg=np.array([(M@np.r_[c,1.])[:3] for o,M,c,r in Wg]); Rg=np.array([r*np.cbrt(abs(np.linalg.det(M[:3,:3])))*1.25 for o,M,c,r in Wg])
    for o,c,r,b in B:
        if not vu(o,k): continue
        M=au(monde(o),k)
        if o.name in MOR: V_=np.asarray(au(MOR[o.name],k),float).reshape(-1,3); b0,b1=V_.min(0),V_.max(0)
        else: b0,b1=b.min(0),b.max(0)
        if (b1[2]-b0[2])*np.linalg.norm(M[:3,2])<.03: continue
        ax=[((b0[0]+b1[0])/2,(b0[1]+b1[1])/2,b0[2]+(b1[2]-b0[2])*f) for f in (.10,.22,.34,.46,.58,.70,.82,.92,.99)]; pts=np.array([(M@np.array([*q,1.]))[:3] for q in ax]); cp=pts.mean(0); u,v,z=P.ecran(cp,k)
        if os.environ.get('POSF') and os.environ['POSF'] in o.name: print('POS',k,o.name,'bas',np.round(pts[0],2),'haut',np.round(pts[-1],2),'écran %.2f %.2f'%(u,v))
        if z<=.05 or not (-.15<u<1.15 and -.15<v<1.15): continue
        rb=np.linalg.norm(pts[0]-pts[-1])/2; J=np.where(np.linalg.norm(Cg-cp,axis=1)<Rg+rb)[0]
        for j in J:
            g,Mg,cg,rg=Wg[j]
            if g.parent is o or o.parent is g or (g.parent is not None and g.parent is o.parent and g.name.split('_')[0]==o.name.split('_')[0] and ('hold' in g.name or 'boug' in g.name)): continue
            tr=arbre(g,k)
            if tr is None: continue
            I=np.linalg.inv(Mg); L=[(I@np.r_[p,1.])[:3] for p in pts]; dedans=[i for i,p in enumerate(L) if all(tours(tr,p,d)>0 for d in DIR)]
            if len(dedans)>=1: out.setdefault((o.name,g.name),[]).append((k,len(dedans),u,v,rb*2/max(.05,2*z*np.tan(np.radians(P.fov[k])/2))))
print('VU',nom,n,'images',len(B),'flammes',len(G),'objets',len(out),'croisements')
for (a,g),L in sorted(out.items(),key=lambda q:-max(x[4] for x in q[1])): 
    m=max(L,key=lambda x:x[1]*x[4]); print('  ',nom,'%-20s dans %-18s images %d à %d (%d fois), %d points sur 9, écran %.2f %.2f, hauteur %.2f'%(a,g,L[0][0],L[-1][0],len(L),m[1],m[2],m[3],m[4]))

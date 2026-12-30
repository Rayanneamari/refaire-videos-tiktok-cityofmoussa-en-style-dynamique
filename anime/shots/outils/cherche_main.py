"""cherche_main.py PLAN indice images [dx] : pour une clé de la main droite (KH[indice]) d'un coup de poêle, essaie des positions voisines et compte les points de l'avant-bras et de la main enfoncés dans la tête ou le buste"""
import sys,itertools; nom,ix,im=sys.argv[1],int(sys.argv[2]),sys.argv[3]; IM=[int(a) for a in im.split(',')]; sys.argv=['run.py',nom,'essai']; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots','/home/user/anime/shots/outils']
import numpy as np, run, bl, combat2, combat3, combat4
from mathutils.bvhtree import BVHTree
from mathutils import Vector
class Fini(Exception): pass
G={}
def capt(c,Ps,KH,U,tk,but,r0,r1,gauche=None,coudes=None,rf=(0,1,.2)): G.update(c=c,Ps=Ps,KH=KH,U=U,tk=tk,gauche=gauche,coudes=coudes); raise Fini
combat3.frappe=capt; combat4.frappe=capt
try: run.fn(run.contexte(nom))
except Fini: pass
c,Ps,KH,U,tk=G['c'],G['Ps'],G['KH'],G['U'],G['tk']; print('tk',round(tk*30,1),'KH',KH,'coudes',G['coudes'])
def maille(j): me=c.ob[j].data; return np.array([v.co for v in me.vertices]),[tuple(p.vertices) for p in me.polygons]
T_={j:BVHTree.FromPolygons([tuple(v) for v in maille(j)[0]],maille(j)[1]) for j in ('torso','head')}
rg=np.random.default_rng(2); PT={j:maille(j)[0][rg.choice(len(maille(j)[0]),70)] for j in ('foreR','handR')}; DIR=((.13,.21,.97),(-.52,.77,-.36))
def tours(tr,p,d):
    s=0; q=Vector(p); d=Vector(d).normalized()
    for _ in range(48):
        h,nn,i,l=tr.ray_cast(q,d)
        if h is None: return s
        s+=1 if nn.dot(d)>0 else -1; q=h+d*1e-4
    return s
def essai(h0,ce=None):
    K=[tuple(k) for k in KH]; K[ix]=(K[ix][0],h0)+tuple(K[ix][2:]); Q=[dict(p) for p in Ps]; co=dict(G['coudes'] or {}); 
    if ce is not None: co['R']=ce
    combat2.arme_m(c,Q,K,U,G['gauche'],co or None); D=[]
    for i in IM:
        W=c.world(Q[i]); n=[]
        for j in ('foreR','handR'):
            P_=(W[j]@np.c_[PT[j],np.ones(70)].T).T[:,:3]
            for k in ('torso','head'): I=np.linalg.inv(W[k]); L=(I@np.c_[P_,np.ones(70)].T).T[:,:3]; n.append(sum(all(tours(T_[k],p,d)>0 for d in DIR) for p in L))
        D.append(n)
    return sum(map(sum,D)),D
print('actuel',*essai(KH[ix][1]),'(avant-bras/buste, avant-bras/tête, main/buste, main/tête)')
R=[]; x0,y0,z0=KH[ix][1]
for dx,dy,dz in itertools.product((-.12,0,.12),(-.24,-.12,0),(-.24,-.12,0,.12)): h=(round(x0+dx,2),round(y0+dy,2),round(z0+dz,2)); R.append((essai(h)[0],h))
R.sort(key=lambda q:(q[0],sum((a-b)**2 for a,b in zip(q[1],KH[ix][1])))); [print(*r) for r in R[:8]]; print(essai(R[0][1])[1])

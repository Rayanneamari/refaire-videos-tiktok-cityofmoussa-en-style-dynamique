"""teleport1.py PLAN : construit la scène sans la calculer et cherche ce qui saute d'une image à la suivante en restant visible
(le flou de mouvement en fait une traînée) : objets, maillages déformés, caméra ; et les gros objets qui apparaissent ou disparaissent à l'écran"""
import sys,os; nom=sys.argv[1]; sys.argv=['run.py',nom,'essai']; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import numpy as np, bl
REC,VIS,MOR={}, {}, {}
_m,_h,_mo=bl.Anim.mats,bl.Anim.hide,bl.morph
def mats_(s,o,Ms,f0=1,scale=True): REC[o.name]=np.asarray(Ms,float); return _m(s,o,Ms,f0,scale)
def hide_(s,o,vis,f0=1): VIS[o.name]=np.asarray(vis,float)>.5; return _h(s,o,vis,f0)
bl.Anim.mats=mats_; bl.Anim.hide=hide_
def morph_(o,Vs,f0=1): MOR[o.name]=Vs; return _mo(o,Vs,f0)
bl.morph=morph_
import run
X=run.contexte(nom); P=run.fn(X); n=P.n; bpy=bl.bpy; O=bpy.data.objects; I4=np.eye(4)
def au(A,k): return A[min(k,len(A)-1)]
W={}
def monde(o):
    """matrices du monde, une par image"""
    if o.name in W: return W[o.name]
    L=np.array(REC[o.name]) if o.name in REC else np.array(o.matrix_basis)[None]
    if o.parent is not None:
        A=monde(o.parent); I=np.array(o.matrix_parent_inverse); m=max(len(A),len(L)); L=np.array([au(A,k)@I@au(L,k) for k in range(m)])
    W[o.name]=L; return L
def vu(o,k):
    v=VIS.get(o.name)
    if v is not None: return bool(au(v,k))
    return not o.hide_render
def dans(p,k,r=0.):
    u,v,z=P.ecran(np.asarray(p,float),k); f=max(.02,2*z*np.tan(np.radians(P.fov[k])/2)) if z>0 else 1; m=r/f
    return z>.02 and -.05-m*1.8<u<1.05+m*1.8 and -.05-m<v<1.05+m,(u,v,z,m)
out=[]
def isole(d,k,mini):
    a=d[k-1] if k>0 else 0.; b=d[k+1] if k+1<len(d) else 0.; return d[k]>mini and d[k]>3.5*max(a,b)
for o in O:
    if o.type!='MESH' or o.data is None or len(o.data.vertices)==0: continue
    A=monde(o)
    bb=np.array([list(c) for c in o.bound_box]); c0=bb.mean(0); r0=float(np.linalg.norm(bb.max(0)-bb.min(0))/2)
    if len(A)>1:
        C=np.array([(M@np.r_[c0,1.])[:3] for M in A]); S_=np.array([np.abs(np.linalg.det(M[:3,:3]))**(1/3) for M in A]); d=np.linalg.norm(np.diff(C,axis=0),axis=1)
        for k in range(min(n,len(C))-1):
            if not isole(d,k,.35) or r0*max(S_[k],S_[k+1])<.004: continue
            for q,g in ((k,1),(k+1,-1)):
                if not vu(o,q): continue
                hit=None
                for f in np.linspace(0,.25,6):
                    p=C[q]+f*(C[q+g]-C[q]); ok,i_=dans(p,q,r0*S_[q])
                    if ok and i_[3]>.004: hit=i_
                if hit: out.append((q,'SAUT',o.name,'%.2f m (avant %.2f, après %.2f)'%(d[k],d[k-1] if k else 0,d[k+1] if k+1<len(d) else 0),'écran %.2f %.2f z %.1f taille %.2f'%hit))
    v=VIS.get(o.name)
    if v is not None and len(v)>1:                 # gros objet qui surgit ou s'efface à l'écran, alors qu'il est là au moins 5 images de suite
        for k in range(min(n,len(v))-1):
            if v[k]!=v[k+1]:
                q=k if v[k] else k+1; suite=v[max(0,k-4):k+1] if v[k] else v[k+1:k+6]
                if len(suite)<5 or not all(suite): continue
                M=au(A,q); ok,i_=dans((M@np.r_[c0,1.])[:3],q,r0*abs(np.linalg.det(M[:3,:3]))**(1/3))
                if ok and i_[3]>.07: out.append((q,'SURGIT' if v[k+1] else 'S EFFACE',o.name,'','écran %.2f %.2f z %.1f taille %.2f'%i_))
for nm,Vs in MOR.items():
    o=O.get(nm); m=min(n,len(Vs))
    if o is None or m<3: continue
    V=[np.asarray(q,np.float32) for q in Vs[:m]]; d=np.array([np.linalg.norm(V[k+1]-V[k],axis=1).max() for k in range(m-1)]); A=monde(o)
    for k in range(m-1):
        if not isole(d,k,.35): continue
        e=np.linalg.norm(V[k+1]-V[k],axis=1); j=int(e.argmax())
        for q,g in ((k,1),(k+1,-1)):
            if not vu(o,q): continue
            hit=None
            for f in np.linspace(0,.25,6):
                p=V[q][j]+f*(V[q+g][j]-V[q][j]); ok,i_=dans((au(A,q)@np.r_[p,1.])[:3],q,.05)
                if ok: hit=i_
            if hit: out.append((q,'MAILLAGE',nm,'%.2f m (avant %.2f, après %.2f), %d points sur %d'%(d[k],d[k-1] if k else 0,d[k+1] if k+1<len(d) else 0,(e>.5*d[k]).sum(),len(e)),'écran %.2f %.2f z %.1f taille %.2f'%hit))
C=np.array(P.camM); dt=np.linalg.norm(np.diff(C[:,:3,3],axis=0),axis=1); ar=np.degrees(np.arccos(np.clip([(np.trace(C[k][:3,:3].T@C[k+1][:3,:3])-1)/2 for k in range(len(C)-1)],-1,1)))
for k in range(len(C)-1):
    if isole(dt,k,.5): out.append((k,'CAMÉRA','avance','%.2f m (avant %.2f, après %.2f)'%(dt[k],dt[k-1] if k else 0,dt[k+1] if k+1<len(dt) else 0),''))
    if isole(ar,k,9.): out.append((k,'CAMÉRA','tourne','%.0f° (avant %.0f, après %.0f)'%(ar[k],ar[k-1] if k else 0,ar[k+1] if k+1<len(ar) else 0),''))
print('VU',nom,n,'images',len(REC),'objets animés',len(MOR),'maillages',len(out),'à regarder')
for q in sorted(out): print('  ',nom,*q)

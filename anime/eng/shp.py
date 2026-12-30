"""Formes de sculpture en plus de geo.py : blocs galbés, mèches, passepoils, rubans, cire, flammes."""
from geo import *
import random
def _cube(n):
    """surface d'un cube [-1,1]^3 en grilles n x n : (p, uv-face, triangles)"""
    P=[];Tt=[];o=0; g=np.linspace(-1,1,n+1)
    for a,u,v in ((0,1,2),(1,2,0),(2,0,1)):
        for s in (1,-1):
            A,B=np.meshgrid(g,g,indexing='ij'); p=np.zeros(A.shape+(3,)); p[...,u]=A; p[...,v]=B; p[...,a]=s; i=np.arange((n+1)**2).reshape(n+1,n+1); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); t=np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]); t=t if s>0 else t[:,::-1]; P.append(p.reshape(-1,3)); Tt.append(t+o); o+=(n+1)**2
    return np.concatenate(P),np.concatenate(Tt)
_cb={}
def soft(w,d,h,b=.05,mat='default',n=14,bul=0.,fn=None):
    """bloc arrondi et galbé ; bul = gonflement des faces (m, ou triplet) ; fn(p)->p déforme"""
    if n not in _cb: _cb[n]=_cube(n)
    q,t=_cb[n]; H=np.array([w,d,h])/2; b=min(b,H.min()*.98)
    # répartition : la moitié des divisions dans l'arrondi
    e=1-b/H; k=.62; s=np.sign(q); a=np.abs(q); p=np.where(a<k,a/k*e,e+(a-k)/(1-k)*(1-e))*s*H
    c=np.clip(p,-(H-b),H-b); dlt=p-c; m=np.linalg.norm(dlt,axis=1,keepdims=True); mx=np.abs(dlt).max(1,keepdims=True); face=(a>=1-1e-9)
    dlt=np.where(m>1e-9,dlt/np.maximum(m,1e-9)*b,0); r=c+dlt; r=np.where(m>1e-9,r,p)
    bu=np.broadcast_to(np.asarray(bul,float),(3,)); u=np.clip(r/H,-1,1); g=(1-u**2)
    r=r+np.stack([bu[0]*u[:,0]*g[:,1]*g[:,2],bu[1]*u[:,1]*g[:,0]*g[:,2],bu[2]*u[:,2]*g[:,0]*g[:,1]],1)
    ax=np.argmax(np.where(face,1,0),1); uv=np.where((ax==0)[:,None],r[:,[1,2]],np.where((ax==1)[:,None],r[:,[0,2]],r[:,[0,1]]))
    if fn is not None: r=fn(r)
    return Mesh(r,np.zeros_like(r),uv,t,mat).smooth()
def deform(m,fn): r=m.copy(); r.v=np.asarray(fn(m.v.astype(float)),F); return r.smooth()
def tint(m,fn): r=m.copy(); r.c=np.clip(np.asarray(fn(m.v),F),0,3)*r.c; return r
def bez3(a,b,c,n=10): t=np.linspace(0,1,n)[:,None]; a,b,c=(np.asarray(q,float) for q in (a,b,c)); return (1-t)**2*a+2*t*(1-t)*b+t*t*c
def smoothpts(P,n=40):
    """courbe lisse passant par les points (Catmull-Rom)"""
    P=np.asarray(P,float); Q=np.concatenate([[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]); o=[]; m=len(P)-1
    for i in range(m):
        p0,p1,p2,p3=Q[i:i+4]
        for t in np.linspace(0,1,max(2,n//m),endpoint=False): o.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    return np.array(o+[P[-1]])
def lock(a,b,c,r,mat='hair',n=9,seg=8,flat=.62,tip=.04,up=None,sw=.35):
    """mèche : de a vers c en passant par b, pleine au premier tiers, pointue au bout"""
    P=bez3(a,b,c,n); t=np.linspace(0,1,n); R=r*np.maximum(tip,np.where(t<sw,.72+.28*np.sin(t/sw*math.pi/2),np.cos((t-sw)/(1-sw)*math.pi/2)**.8)); return tube(P,R,seg,mat,flat=flat,up=up)
def piping(P,r=.006,mat='gold',closed=False,n=None): P=np.asarray(P,float); P=smoothpts(P,n) if n else P; return tube(P,r,8,mat,closed=closed)
def ribbon(P,W,mat,up=(0,0,1),th=.012,nw=5):
    """bande souple d'épaisseur th le long de P, largeur W (constante ou liste) ; W et th suivent la courbe"""
    P=np.asarray(P,float); n=len(P); W=np.broadcast_to(np.asarray(W,float),(n,)); tg=np.gradient(P,axis=0); tg/=np.maximum(1e-9,np.linalg.norm(tg,axis=1,keepdims=True)); up=np.broadcast_to(np.asarray(up,float),(n,3)); sd=np.cross(tg,up); sd/=np.maximum(1e-9,np.linalg.norm(sd,axis=1,keepdims=True)); no=np.cross(sd,tg); u=np.linspace(-1,1,nw)
    rows=[]; prof=[(x,1) for x in u]+[(x,-1) for x in u[::-1]]; ln=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))])
    V=np.stack([P+sd*(x*W/2)[:,None]+no*(s*th/2*(1-.6*x*x)) for x,s in prof],1); k=len(prof); UV=np.stack([np.stack([x*W/2*s,ln],1) for x,s in prof],1); i=np.arange(n*k).reshape(n,k); j=np.roll(i,-1,1); a0,a1,a2,a3=i[:-1].ravel(),j[:-1].ravel(),j[1:].ravel(),i[1:].ravel(); t=np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]); caps=[]
    for r in (0,n-1):
        for q in range(1,k-1): caps.append((i[r,0],i[r,q+1],i[r,q]) if r==0 else (i[r,0],i[r,q],i[r,q+1]))
    return Mesh(V.reshape(-1,3),np.zeros((n*k,3)),UV.reshape(-1,2),np.concatenate([t,np.array(caps)]),mat).smooth()
def wax_drips(r,h,seed=0,n=7,mat='wax',rr=.22,lo=.25,hi=.8):
    """coulures le long d'un cylindre de rayon r, à partir du haut h"""
    q=random.Random(seed); g=[]
    for i in range(n):
        a=2*math.pi*(i+q.uniform(-.25,.25))/n; L=h*q.uniform(lo,hi); k=r*q.uniform(.7,1.25)*rr; x,y=math.cos(a)*(r-.15*k),math.sin(a)*(r-.15*k); g.append(tube([(x*.93,y*.93,h+.10*k),(x,y,h-.3*k),(x,y,h-L*.5),(x,y,h-L)],[k*.8,k,k*.72,k*1.12],10,mat))
    return join(g)
def candle(h=.32,r=.055,seed=0,mat='wax',drips=7,wick=True):
    g=[lathe([(0,0),(r*1.02,0,.004),(r*.99,h*.5),(r,h-.012,.006),(r*.97,h+.006,.006),(r*.80,h+.004,.006),(r*.62,h-.012,.006),(0,h-.016)],28,mat)]
    if drips: g.append(wax_drips(r,h,seed,drips,mat))
    if wick: g.append(tube([(0,0,h-.02),(.002,0,h+.012),(.006,0,h+.030)],.0045,6,'wick'))
    return join(g)
def holder(r=.055,mat='brass'):
    """bougeoir : coupelle, bobèche, anneau"""
    return join([lathe([(0,-.030),(r*1.15,-.030,.006),(r*2.05,-.012,.012),(r*2.25,.010,.006),(r*2.12,.012,.004),(r*1.75,-.006,.01),(r*1.2,-.010),(r*1.16,.045,.006),(r*1.04,.050,.004),(r*1.02,-.008),(0,-.008)],36,mat),torus(r*.62,r*.13,22,8,mat).rx(90).at(r*2.55,0,.0),sphere(r*.22,10,mat).at(0,0,-.036)])
def flame_mesh(h=.17,r=.045,mat='flame'):
    """goutte de feu, base en z=0"""
    t=np.linspace(0,1,18); R=r*np.sin(np.pi*t**.62)**.85*(1-.30*t); R[0]=0; R[-1]=0; return lathe([(max(0,a),h*b) for a,b in zip(R,t)],18,mat)

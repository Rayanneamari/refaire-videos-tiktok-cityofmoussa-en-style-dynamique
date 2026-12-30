"""Numpy mesh kernel: rounded boxes, lathes, tubes, extrusions, text, SDF meshes. z is up, characters face -y."""
import numpy as np, math, os
HQ=os.environ.get('GEOHQ','1')!='0'          # finer round shapes + outlines without folded triangles (video 1 was made without)
import mapbox_earcut as earcut
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
F=np.float32
class Mesh:
    __slots__=('v','n','uv','c','t','s','mats')
    def __init__(s,v,n,uv,t,mat='default',c=None,sl=None,mats=None):
        s.v=np.asarray(v,F).reshape(-1,3); s.n=np.asarray(n,F).reshape(-1,3); s.uv=np.asarray(uv,F).reshape(-1,2); s.t=np.asarray(t,np.uint32).reshape(-1,3)
        s.c=np.ones((len(s.v),3),F) if c is None else np.asarray(c,F)
        s.mats=[mat] if mats is None else list(mats); s.s=np.zeros(len(s.t),np.int32) if sl is None else np.asarray(sl,np.int32)
    def copy(s): return Mesh(s.v.copy(),s.n.copy(),s.uv.copy(),s.t.copy(),c=s.c.copy(),sl=s.s.copy(),mats=s.mats)
    def xf(s,m):
        m=np.asarray(m,np.float64); r=s.copy(); r.v=(s.v@m[:3,:3].T+m[:3,3]).astype(F); it=np.linalg.inv(m[:3,:3]).T; q=s.n@it.T; r.n=(q/np.maximum(1e-12,np.linalg.norm(q,axis=1,keepdims=True))).astype(F)
        if np.linalg.det(m[:3,:3])<0: r.t=r.t[:,::-1].copy(); 
        return r
    def at(s,x=0,y=0,z=0): r=s.copy(); r.v=r.v+np.array([x,y,z],F); return r
    def rx(s,d): return s.xf(RX(d))
    def ry(s,d): return s.xf(RY(d))
    def rz(s,d): return s.xf(RZ(d))
    def sc(s,x,y=None,z=None):
        y=x if y is None else y; z=x if z is None else z; return s.xf(np.diag([x,y,z,1.]))
    def m(s,name): r=s.copy(); r.mats=[name]; r.s[:]=0; return r
    def col(s,rgb): r=s.copy(); r.c=np.tile(np.asarray(rgb,F),(len(r.v),1)); return r
    def uvs(s,k,l=None): r=s.copy(); r.uv=r.uv*np.array([k,k if l is None else l],F); return r
    def __add__(a,b): return join([a,b])
    def flat(s):
        v=s.v[s.t.reshape(-1)]; f=v.reshape(-1,3,3); g=np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0]); g/=np.maximum(1e-12,np.linalg.norm(g,axis=1,keepdims=True)); 
        return Mesh(v,np.repeat(g,3,0),s.uv[s.t.reshape(-1)],np.arange(len(v)).reshape(-1,3),c=s.c[s.t.reshape(-1)],sl=s.s,mats=s.mats)
    def smooth(s):
        g=np.cross(s.v[s.t[:,1]]-s.v[s.t[:,0]],s.v[s.t[:,2]]-s.v[s.t[:,0]]); k=np.round(s.v/1e-4).astype(np.int64); _,inv=np.unique(k,axis=0,return_inverse=True); inv=inv.reshape(-1); acc=np.zeros((inv.max()+1,3))
        for i in range(3): np.add.at(acc,inv[s.t[:,i]],g)
        n=acc[inv]; r=s.copy(); r.n=(n/np.maximum(1e-12,np.linalg.norm(n,axis=1,keepdims=True))).astype(F); return r
    def hull(s,w,mat='ink'):
        h=s.smooth(); t=h.t; g=lambda v: np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]); a=g(h.v); h.v=h.v+h.n*w
        if HQ: b=g(h.v); d=(a*b).sum(1)/np.maximum(1e-20,np.linalg.norm(a,axis=1)*np.linalg.norm(b,axis=1)); k=(d>.5)|(np.linalg.norm(a,axis=1)<1e-10); h.t=t[k]; h.s=h.s[k]   # triangles folded over by the offset would draw stray lines
        h.mats=[mat]; h.s[:]=0; h.c[:]=1; return h
    def bounds(s): return s.v.min(0),s.v.max(0)
def join(ms):
    ms=[m for m in ms if m is not None and len(m.v)]; 
    if not ms: return Mesh(np.zeros((0,3)),np.zeros((0,3)),np.zeros((0,2)),np.zeros((0,3)))
    names=[];idx={};ss=[];o=0;ts=[]
    for m in ms:
        mp=np.zeros(len(m.mats),np.int32)
        for i,k in enumerate(m.mats):
            if k not in idx: idx[k]=len(names); names.append(k)
            mp[i]=idx[k]
        ss.append(mp[m.s]); ts.append(m.t.astype(np.int64)+o); o+=len(m.v)
    return Mesh(np.concatenate([m.v for m in ms]),np.concatenate([m.n for m in ms]),np.concatenate([m.uv for m in ms]),np.concatenate(ts),c=np.concatenate([m.c for m in ms]),sl=np.concatenate(ss),mats=names)
def T(x=0,y=0,z=0): m=np.eye(4); m[:3,3]=[x,y,z]; return m
def S(x,y=None,z=None): y=x if y is None else y; z=x if z is None else z; return np.diag([x,y,z,1.])
def RX(d): a=math.radians(d);c,s=math.cos(a),math.sin(a); return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1.]])
def RY(d): a=math.radians(d);c,s=math.cos(a),math.sin(a); return np.array([[c,0,s,0],[0,1,0,0],[-s,0,c,0],[0,0,0,1.]])
def RZ(d): a=math.radians(d);c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0,0],[s,c,0,0],[0,0,1,0],[0,0,0,1.]])
def RA(ax,d):
    ax=np.asarray(ax,float); ax=ax/np.linalg.norm(ax); a=math.radians(d); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]); m=np.eye(4); m[:3,:3]=np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K; return m
def box(sx,sy,sz,b=0.02,seg=1,mat='default',faces=None):
    h=np.array([sx,sy,sz],float)/2; b=min(b,h.min()*0.98)
    V=[];N=[];UV=[];Tt=[];o=0
    ax=[(0,1,2),(1,2,0),(2,0,1)]
    for a,u,v in ax:
        for sgn in (1,-1):
            if faces is not None and (('+' if sgn>0 else '-')+'xyz'[a]) not in faces: continue
            if b<=1e-6: gu=np.array([-h[u],h[u]]); gv=np.array([-h[v],h[v]]); 
            else:
                th=np.tan(np.radians(np.linspace(0,45,seg+1)))*b
                gu=np.concatenate([-(h[u]-b)-th[::-1],(h[u]-b)+th]); gv=np.concatenate([-(h[v]-b)-th[::-1],(h[v]-b)+th])
            A,B=np.meshgrid(gu,gv,indexing='ij'); p=np.zeros(A.shape+(3,)); p[...,u]=A; p[...,v]=B; p[...,a]=sgn*h[a]
            if b>1e-6:
                q=np.clip(p,-(h-b),h-b); d=p-q; d/=np.linalg.norm(d,axis=-1,keepdims=True); P=q+b*d; nn=d
            else: P=p; nn=np.zeros_like(p); nn[...,a]=sgn
            nu,nv=len(gu),len(gv); i=np.arange(nu*nv).reshape(nu,nv); a0=i[:-1,:-1].ravel();a1=i[1:,:-1].ravel();a2=i[1:,1:].ravel();a3=i[:-1,1:].ravel()
            tr=np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]); 
            if sgn<0: tr=tr[:,::-1]
            if a==0: uv=np.stack([P[...,1]*sgn,P[...,2]],-1)
            elif a==1: uv=np.stack([-P[...,0]*sgn,P[...,2]],-1)
            else: uv=np.stack([P[...,0],P[...,1]*sgn],-1)
            V.append(P.reshape(-1,3));N.append(nn.reshape(-1,3));UV.append(uv.reshape(-1,2));Tt.append(tr+o);o+=nu*nv
    return Mesh(np.concatenate(V),np.concatenate(N),np.concatenate(UV),np.concatenate(Tt),mat)
def boxat(x0,x1,y0,y1,z0,z1,b=0.02,mat='default',seg=1): return box(x1-x0,y1-y0,z1-z0,b,seg,mat).at((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)
def lathe(prof,seg=32,mat='default',arc=360.,cap=False):
    """prof: list of (r,z) from bottom to top; a point given as (r,z,b) is rounded with radius b"""
    pts=[];n=len(prof)
    for i,p in enumerate(prof):
        if len(p)==3 and 0<i<n-1:
            a=np.array(prof[i-1][:2],float);q=np.array(p[:2],float);c=np.array(prof[i+1][:2],float); d1=a-q;d2=c-q;l1=np.linalg.norm(d1);l2=np.linalg.norm(d2); b=min(p[2],l1*.49,l2*.49)
            if l1<1e-9 or l2<1e-9: pts.append(q); continue
            s=q+d1/l1*b;e=q+d2/l2*b
            for k in range(5): t=k/4; pts.append((1-t)**2*s+2*t*(1-t)*q+t*t*e)
        else: pts.append(np.array(p[:2],float))
    P=np.array(pts); keep=np.concatenate([[True],np.linalg.norm(np.diff(P,axis=0),axis=1)>1e-7]); P=P[keep]; m=len(P)
    d=np.gradient(P,axis=0); segd=np.diff(P,axis=0); ln=np.concatenate([[0],np.cumsum(np.linalg.norm(segd,axis=1))])
    nr=np.zeros((m,2)); sn=np.stack([segd[:,1],-segd[:,0]],1); sn/=np.maximum(1e-12,np.linalg.norm(sn,axis=1,keepdims=True)); nr[:-1]+=sn; nr[1:]+=sn; nr/=np.maximum(1e-9,np.linalg.norm(nr,axis=1,keepdims=True))
    # hard corners: duplicate points where the angle is sharp
    out=[];no=[];l=[]
    for i in range(m):
        if 0<i<m-1 and np.dot(sn[i-1],sn[i])<0.75: out+= [P[i],P[i]]; no+=[sn[i-1],sn[i]]; l+=[ln[i],ln[i]]
        else: out.append(P[i]); no.append(nr[i] if 0<i<m-1 else (sn[0] if i==0 else sn[-1])); l.append(ln[i])
    P=np.array(out);nr=np.array(no);l=np.array(l);m=len(P)
    for i in (0,m-1):
        if P[i,0]<1e-6: nr[i]=[0,-1 if i==0 else 1]
    full=abs(arc-360)<1e-6; th=np.radians(np.linspace(0,arc,seg+1)); c,s=np.cos(th),np.sin(th)
    V=np.stack([P[:,0,None]*c,P[:,0,None]*s,np.repeat(P[:,1,None],seg+1,1)],-1); N=np.stack([nr[:,0,None]*c,nr[:,0,None]*s,np.repeat(nr[:,1,None],seg+1,1)],-1)
    rm=max(P[:,0].max(),1e-6); UV=np.stack([np.repeat((th*rm)[None],m,0),np.repeat(l[:,None],seg+1,1)],-1)
    i=np.arange(m*(seg+1)).reshape(m,seg+1); a0=i[:-1,:-1].ravel();a1=i[:-1,1:].ravel();a2=i[1:,1:].ravel();a3=i[1:,:-1].ravel()
    tr=np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]); vv=V.reshape(-1,3); ar=np.linalg.norm(np.cross(vv[tr[:,1]]-vv[tr[:,0]],vv[tr[:,2]]-vv[tr[:,0]]),axis=1); tr=tr[ar>1e-14]
    return Mesh(vv,N.reshape(-1,3),UV.reshape(-1,2),tr,mat)
def cyl(r,h,b=0.01,seg=24,mat='default',r2=None):
    r2=r if r2 is None else r2; return lathe([(0,0),(r,0,b),(r2,h,b),(0,h)],seg,mat)
def cone(r,h,b=0.01,seg=24,mat='default'): return lathe([(0,0),(r,0,b),(0.0005,h)],seg,mat)
def sphere(r=1,seg=24,mat='default',sx=1,sy=1,sz=1,rings=None,z0=-90,z1=90):
    if HQ and rings is None: seg=max(seg,26)
    k=rings or seg//2; a=np.radians(np.linspace(z0,z1,k+1)); m=lathe([(max(0,r*math.cos(t)),r*math.sin(t)) for t in a],seg,mat); m.n=(m.v/np.maximum(1e-9,np.linalg.norm(m.v,axis=1,keepdims=True))).astype(F)
    return m if sx==sy==sz==1 else m.sc(sx,sy,sz)
def capsule(r,h,seg=20,mat='default',r2=None):
    if HQ: seg=max(seg,16)
    r2=r if r2 is None else r2; a=np.radians(np.linspace(-90,0,7)); p=[(r*math.cos(t),r*math.sin(t)) for t in a]+[(r2*math.cos(t),h+r2*math.sin(t)) for t in np.radians(np.linspace(0,90,7))]; p[0]=(0,p[0][1]);p[-1]=(0,p[-1][1]); return lathe(p,seg,mat)
def torus(R,r,seg=36,ts=12,mat='default',arc=360):
    if HQ: seg=max(seg,int(56*arc/360)); ts=max(ts,12)
    a=np.linspace(0,math.radians(arc),seg+1); b=np.linspace(0,2*math.pi,ts+1); A,B=np.meshgrid(a,b,indexing='ij')
    V=np.stack([(R+r*np.cos(B))*np.cos(A),(R+r*np.cos(B))*np.sin(A),r*np.sin(B)],-1); N=np.stack([np.cos(B)*np.cos(A),np.cos(B)*np.sin(A),np.sin(B)],-1); UV=np.stack([A*R,B*r],-1)
    i=np.arange((seg+1)*(ts+1)).reshape(seg+1,ts+1); a0=i[:-1,:-1].ravel();a1=i[1:,:-1].ravel();a2=i[1:,1:].ravel();a3=i[:-1,1:].ravel(); m=Mesh(V.reshape(-1,3),N.reshape(-1,3),UV.reshape(-1,2),np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]),mat)
    if arc<360: 
        for e in (0,seg): c=np.array([R*math.cos(a[e]),R*math.sin(a[e]),0]); m=join([m,sphere(r,12,mat).at(*c)])
    return m
def tube(pts,r,seg=10,mat='default',closed=False,caps=True,flat=1.0,up=None):
    P=np.asarray(pts,float); n=len(P); R=np.broadcast_to(np.asarray(r,float),(n,)); tg=np.gradient(P,axis=0) if not closed else (np.roll(P,-1,0)-np.roll(P,1,0)); tg/=np.maximum(1e-9,np.linalg.norm(tg,axis=1,keepdims=True))
    u=np.array([0,0,1.]) if up is None else np.asarray(up,float); 
    if abs(np.dot(u,tg[0]))>.95: u=np.array([0,1.,0])
    X=[];Y=[]; x=np.cross(u,tg[0]); x/=np.linalg.norm(x)
    for i in range(n): x=x-tg[i]*np.dot(x,tg[i]); x/=max(1e-9,np.linalg.norm(x)); X.append(x); Y.append(np.cross(tg[i],x))
    X=np.array(X);Y=np.array(Y); b=np.linspace(0,2*math.pi,seg+1); cb,sb=np.cos(b),np.sin(b); ln=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))])
    V=P[:,None]+(X[:,None]*cb[None,:,None]+Y[:,None]*sb[None,:,None]*flat)*R[:,None,None]; N=X[:,None]*cb[None,:,None]*flat+Y[:,None]*sb[None,:,None]; N=N/np.linalg.norm(N,axis=-1,keepdims=True); UV=np.stack([np.repeat((b*R.mean())[None],n,0),np.repeat(ln[:,None],seg+1,1)],-1)
    i=np.arange(n*(seg+1)).reshape(n,seg+1); 
    if closed: i=np.concatenate([i,i[:1]])
    a0=i[:-1,:-1].ravel();a1=i[:-1,1:].ravel();a2=i[1:,1:].ravel();a3=i[1:,:-1].ravel(); m=Mesh(V.reshape(-1,3),N.reshape(-1,3),UV.reshape(-1,2),np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]),mat)
    if caps and not closed:
        ms=[m]
        for e in (0,-1):
            if R[e]>1e-4:
                M=np.eye(4); M[:3,0]=X[e]*R[e];M[:3,1]=Y[e]*R[e]*flat;M[:3,2]=tg[e]*R[e]*min(1,flat);M[:3,3]=P[e]; ms.append(sphere(1,seg,mat,rings=6).xf(M))
        m=join(ms)
    return m
def polys(p):
    if p.is_empty: return []
    return [p] if p.geom_type=='Polygon' else [q for q in p.geoms if q.geom_type=='Polygon']
def tri2d(p):
    """triangulate a shapely polygon -> (pts,tris,rings)"""
    p=p if p.exterior.is_ccw else Polygon(list(p.exterior.coords)[::-1],[list(r.coords) for r in p.interiors])
    rings=[np.array(p.exterior.coords)[:-1,:2]]+[np.array(r.coords)[:-1,:2] for r in p.interiors]; rings=[rings[0]]+[r if Polygon(r).exterior.is_ccw is False else r[::-1] for r in rings[1:]]
    pts=np.concatenate(rings); ends=np.cumsum([len(r) for r in rings]).astype(np.uint32); t=earcut.triangulate_float64(pts,ends).reshape(-1,3).astype(np.int64)
    a=pts[t]; cr=(a[:,1,0]-a[:,0,0])*(a[:,2,1]-a[:,0,1])-(a[:,1,1]-a[:,0,1])*(a[:,2,0]-a[:,0,0]); t[cr<0]=t[cr<0][:,::-1]; return pts,t[np.abs(cr)>1e-14],rings
def extrude(p,d,b=0.0,mat='default',side=None,back=False,seg=2):
    """polygon in x,z plane extruded toward -y (front face at y=-d)"""
    side=side or mat; ms=[]
    for q in polys(p):
        pts,t,rings=tri2d(q); 
        def inset(r,k):
            a=np.roll(r,1,0);c=np.roll(r,-1,0); e1=r-a;e2=c-r; e1/=np.maximum(1e-9,np.linalg.norm(e1,axis=1,keepdims=True)); e2/=np.maximum(1e-9,np.linalg.norm(e2,axis=1,keepdims=True)); n1=np.stack([-e1[:,1],e1[:,0]],1);n2=np.stack([-e2[:,1],e2[:,0]],1); m=n1+n2; m/=np.maximum(1e-9,np.linalg.norm(m,axis=1,keepdims=True)); return r+m*(k/np.maximum(0.5,(m*n1).sum(1)))[:,None], -m, n1, n2
        if b>0: lay=[(b*(1-math.cos(a)),b*(1-math.sin(a)),math.sin(a)) for a in np.linspace(math.pi/2,0,seg+1)][::-1]  # from outer edge to front
        fp=np.concatenate([inset(r,b)[0] for r in rings]) if b>0 else pts
        ms.append(Mesh(np.stack([fp[:,0],np.full(len(fp),-d),fp[:,1]],1),np.tile([0,-1.,0],(len(fp),1)),fp,t,mat))
        if back: ms.append(Mesh(np.stack([pts[:,0],np.zeros(len(pts)),pts[:,1]],1),np.tile([0,1.,0],(len(pts),1)),pts,t[:,::-1],side))
        for r in rings:
            n=len(r); _,on,n1,n2=inset(r,0); sharp=(n1*n2).sum(1)<0.8
            ln=np.concatenate([[0],np.cumsum(np.linalg.norm(np.roll(r,-1,0)-r,axis=1))])
            rows=[(0.0,0.0,0.0)]+([(0.0,d-b,0.0)] if b>0 else [(0.0,d,0.0)])
            if b>0:
                for a in np.linspace(0,math.pi/2,seg+1)[1:]: rows.append((b*(1-math.cos(a)),d-b+b*math.sin(a),math.sin(a)))
            V=[];N=[];UV=[]
            for ins,dy,ny in rows:
                rr=inset(r,ins)[0] if ins>0 else r
                for i in range(n):
                    j=(i+1)%n; na=-n2[i] if sharp[i] else on[i]; nb=-n2[i] if sharp[j] else on[j]; c=math.sqrt(max(0,1-ny*ny))
                    V+=[(rr[i,0],-dy,rr[i,1]),(rr[j,0],-dy,rr[j,1])]; N+=[(na[0]*c,-ny,na[1]*c),(nb[0]*c,-ny,nb[1]*c)]; UV+=[(ln[i],dy),(ln[i+1],dy)]
            k=len(rows); w=2*n; tr=[]
            for a in range(k-1):
                for i in range(n): p0=a*w+2*i; tr+=[(p0,p0+1,p0+w+1),(p0,p0+w+1,p0+w)]
            ms.append(Mesh(V,N,UV,tr,side))
    return join(ms)
def flatpoly(p,mat='default',y=0.0):
    ms=[]
    for q in polys(p): pts,t,_=tri2d(q); ms.append(Mesh(np.stack([pts[:,0],np.full(len(pts),y),pts[:,1]],1),np.tile([0,-1.,0],(len(pts),1)),pts,t,mat))
    return join(ms)
def ell(cx,cy,rx,ry=None,n=40): ry=rx if ry is None else ry; a=np.linspace(0,2*math.pi,n,endpoint=False); return Polygon(np.stack([cx+rx*np.cos(a),cy+ry*np.sin(a)],1))
def rrect(cx,cy,w,h,r=0.0,n=8):
    r=min(r,w/2*.999,h/2*.999)
    if r<=0: return Polygon([(cx-w/2,cy-h/2),(cx+w/2,cy-h/2),(cx+w/2,cy+h/2),(cx-w/2,cy+h/2)])
    p=[]
    for (sx,sy,a0) in ((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)):
        for k in range(n+1): a=math.radians(a0+90*k/n); p.append((cx+sx*(w/2-r)+r*math.cos(a),cy+sy*(h/2-r)+r*math.sin(a)))
    return Polygon(p)
def stroke(pts,w,n=8):
    from shapely.geometry import LineString; return LineString(pts).buffer(w/2,quad_segs=n)
def arcpts(cx,cy,rx,ry,a0,a1,n=16): a=np.radians(np.linspace(a0,a1,n)); return np.stack([cx+rx*np.cos(a),cy+ry*np.sin(a)],1)
def star(cx,cy,r1,r2,k=5,rot=90): a=np.radians(rot+np.arange(2*k)*180/k); r=np.where(np.arange(2*k)%2==0,r1,r2); return Polygon(np.stack([cx+r*np.cos(a),cy+r*np.sin(a)],1))
def heart(cx,cy,s): t=np.linspace(0,2*math.pi,48,endpoint=False); return Polygon(np.stack([cx+s*16*np.sin(t)**3/17,cy+s*(13*np.cos(t)-5*np.cos(2*t)-2*np.cos(3*t)-np.cos(4*t))/17],1))
_fonts={}
def textpoly(s,font,size=1.0,track=0.0,align='c',var=None):
    from fontTools.ttLib import TTFont; from fontTools.pens.recordingPen import DecomposingRecordingPen
    key=(font,str(var))
    if key not in _fonts:
        f=TTFont(font)
        if var and 'fvar' in f:
            from fontTools.varLib.instancer import instantiateVariableFont; f=instantiateVariableFont(f,var)
        _fonts[key]=(f,f.getGlyphSet(),f.getBestCmap(),f['head'].unitsPerEm)
    f,gs,cm,upm=_fonts[key]; k=size/upm; x=0; out=[]
    for ch in s:
        g=cm.get(ord(ch)); 
        if g is None: x+=0.3*upm; continue
        pen=DecomposingRecordingPen(gs); gs[g].draw(pen); cs=[];cur=[]
        for op,a in pen.value:
            if op=='moveTo': cur=[a[0]]
            elif op=='lineTo': cur.append(a[0])
            elif op=='qCurveTo':
                pts=list(a)
                if pts[-1] is None: pts=pts[:-1]; st=((pts[-1][0]+pts[0][0])/2,(pts[-1][1]+pts[0][1])/2); cur=[st]; pts=pts+[st]   # closed contour without any on-curve point
                p0=cur[-1]
                for i in range(len(pts)-1):
                    c=pts[i]; e=pts[i+1] if i==len(pts)-2 else ((pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2)
                    for t in np.linspace(0,1,7)[1:]: cur.append(((1-t)**2*p0[0]+2*t*(1-t)*c[0]+t*t*e[0],(1-t)**2*p0[1]+2*t*(1-t)*c[1]+t*t*e[1]))
                    p0=e
            elif op=='curveTo':
                p0=cur[-1];c1,c2,e=a
                for t in np.linspace(0,1,9)[1:]: cur.append(tuple((1-t)**3*p0[i]+3*t*(1-t)**2*c1[i]+3*t*t*(1-t)*c2[i]+t**3*e[i] for i in (0,1)))
            elif op in('closePath','endPath'):
                if len(cur)>2: cs.append(np.array(cur,float))
        if cs:
            ps=[Polygon(c).buffer(0) for c in cs]; ps=[p for p in ps if p.area>0]; ps.sort(key=lambda p:-p.area); acc=None
            for p in ps:
                if acc is None: acc=p
                elif acc.contains(p.representative_point()): acc=acc.difference(p)
                else: acc=acc.union(p)
            out.append(affinity.translate(acc,x,0))
        x+=gs[g].width+track*upm
    if not out: return Polygon()
    u=unary_union(out); ox={'c':-x/2,'l':0,'r':-x}[align]; return affinity.scale(affinity.translate(u,ox,0),k,k,origin=(0,0))
def sdfmesh(fn,lo,hi,res,mat='default',grad=True):
    from skimage.measure import marching_cubes
    lo=np.asarray(lo,float);hi=np.asarray(hi,float); n=np.maximum(4,np.ceil((hi-lo)/res).astype(int))+1; g=[np.linspace(lo[i],hi[i],n[i]) for i in range(3)]; X=np.stack(np.meshgrid(*g,indexing='ij'),-1).astype(F); d=fn(X)
    v,t,_,_=marching_cubes(d,0.0,spacing=[(hi[i]-lo[i])/(n[i]-1) for i in range(3)]); v=v+lo; e=res*0.5; N=np.stack([fn((v+np.eye(3)[i]*e).astype(F))-fn((v-np.eye(3)[i]*e).astype(F)) for i in range(3)],-1); N/=np.maximum(1e-9,np.linalg.norm(N,axis=1,keepdims=True))
    g=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]]); 
    if (g*N[t[:,0]]).sum()<0: t=t[:,::-1]
    return Mesh(v,N,v[:,[0,2]],t.copy(),mat)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def sd_ell(p,c,r): q=(p-np.asarray(c,F))/np.asarray(r,F); k0=np.linalg.norm(q,axis=-1); k1=np.linalg.norm(q/np.asarray(r,F),axis=-1); return k0*(k0-1)/np.maximum(k1,1e-6)
def sd_cap(p,a,b,r0,r1=None):
    a=np.asarray(a,F);b=np.asarray(b,F); r1=r0 if r1 is None else r1; ab=b-a; h=np.clip(((p-a)@ab)/max(1e-9,float(ab@ab)),0,1); return np.linalg.norm(p-a-h[...,None]*ab,axis=-1)-(r0+(r1-r0)*h)

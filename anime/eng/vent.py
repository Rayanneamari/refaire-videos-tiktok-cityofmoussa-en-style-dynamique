"""Le vent et les souffles, deuxième version : des rubans larges posés sur la surface du cône, et des rafales (plus de « fils »)"""
import math,numpy as np
import fx,mats
from geo import join
from shp import smoothpts
from plan import ease,eout,lerp,FPS
from fx import bande,repere,ruban_mat
ss=lambda a,b,x: (lambda q: q*q*(3-2*q))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def mats_vent():
    if 'ventR' in mats.DEF: return
    mats.M('ventR',ruban_mat,cols=('#2c52bd','#5d92ee','#a9ceff','#f1f8ff'),k=(.14,.46,1.05),scroll=6.5,thr=.42,soft=.20,scale=(1.5,.42),op=.78)
    mats.M('ventD',ruban_mat,cols=('#1d3889','#3f6fd4','#83adf4','#d6e7ff'),k=(.08,.24,.58),scroll=4.5,thr=.34,soft=.34,scale=(1.0,.26),op=.50)
    mats.M('ventJ',ruban_mat,cols=('#2c52bd','#6a9cf0','#b8d6ff','#f4faff'),k=(.12,.46,1.10),scroll=7.5,thr=.50,soft=.17,scale=(2.7,.34),op=.80)
    mats.M('ventF',ruban_mat,cols=('#5a0d03','#ea3705','#ff861a','#ffdc84'),k=(.26,1.0,2.15),scroll=6.5,thr=.42,soft=.22,scale=(1.5,.42),op=.95)
    mats.M('ventFD',ruban_mat,cols=('#470a03','#c62f05','#ff7012','#ffbe54'),k=(.17,.58,1.30),scroll=4.5,thr=.34,soft=.34,scale=(1.0,.26),op=.70)
def _n(v): return v/np.maximum(1e-9,np.linalg.norm(v,axis=-1,keepdims=True))
def vortex2(axis,R,turns=1.4,nr=6,W=.4,mat='ventR',n=70,ph=0.,al=None,heat=1.,jit=.16,seed=0,mask=None,fin=.30):
    """rubans enroulés sur un cône ; largeur dans la surface du cône, étroite à la bouche"""
    A=smoothpts(axis,n); m=len(A); u=np.linspace(0,1,m); _,e1,e2=repere(A); r=np.interp(u,np.linspace(0,1,len(R)),R); q=np.random.default_rng(seed); g=[]; rm=max(r.max(),1e-3)
    for k in range(nr):
        a0=2*math.pi*k/nr+ph+q.uniform(-.35,.35); rr=r*(1+q.uniform(-jit,jit)); th=a0+2*math.pi*turns*q.uniform(.8,1.2)*u; rad=e1*np.cos(th)[:,None]+e2*np.sin(th)[:,None]; P=A+rad*rr[:,None]; d=_n(np.gradient(P,axis=0)); sd=_n(np.cross(d,rad)); w=W*q.uniform(.65,1.35)*(fin+(1-fin)*r/rm)
        a=np.ones(m) if al is None else al(u); a=a*mask(P) if mask else a; g.append(bande(P,sd,w,mat,a,heat)); g[-1].uv[:,1]+=q.uniform(0,40)
    return join(g)
def souffle2(P,A,B,t0,t1,r0=.05,r1=.45,nr=5,W=.42,seed=0,tours=1.3,vit=2.2,mats_=('ventR','ventD'),mask=None,k=1.,mil=None,nom='s2',mont=.10,desc=.28,heat=1.,asp=False):
    """souffle d'une bouche A vers B (points ou fonctions du temps)"""
    mats_vent(); G=[]; ev=lambda q,t: np.asarray(q(t) if callable(q) else q,float)
    for i,t in enumerate(P.t):
        if not(t0<=t<=t1+desc): G.append(None); continue
        a=ease(t,t0,t0+mont)*(1-ease(t,t1,t1+desc))*k; g=eout(t,t0,t0+.24,2)*1.25; al=(lambda u,a=a: ss(0,.42,u)*(1-ss(.94,1,u))*a) if asp else (lambda u,g=g,a=a: ss(0,.05,u)*(1-ss(g-.25,g,u))*(1-ss(.60,1,u))*a); p,q=ev(A,t),ev(B,t); m=(p+q)/2 if mil is None else ev(mil,t); ax=[p,p*.55+m*.45,m,m*.45+q*.55,q]; w=2*math.pi*vit*(t-t0); mk=mask(i) if mask else None
        G.append(join([vortex2(ax,[r0,lerp(r0,r1,.30),lerp(r0,r1,.58),lerp(r0,r1,.82),r1],tours,nr,W,mats_[0],60,-w,al,heat,seed=seed,mask=mk),vortex2(ax,[r0*1.3,lerp(r0,r1,.40),lerp(r0,r1,.75),r1,r1*1.35],tours*.7,max(3,nr-2),W*1.9,mats_[1],50,-w*.75+1,al,heat,seed=seed+1,mask=mk)]))
    o=fx.par_image('%s%d'%(nom,seed),G); fx.mat_time(mats_,P.n); return o
def rafale(P,C,d,L=9.,R=(1.6,1.4),n=9,W=(.22,.55),v=11.,t0=-1.,t1=99.,seed=0,k=1.,mats_=('ventR','ventD'),lg=(2.2,4.2),mask=None,onde_=.16,nom='raf',heat=1.):
    """rafale : n traînées qui traversent la boîte centrée en C (point ou fonction), direction d ; R = demi-tailles en travers (côté, haut)"""
    mats_vent(); d=_n(np.asarray(d,float)); s=_n(np.cross(d,[0,0,1.])); h=np.cross(s,d); q=np.random.default_rng(seed); T_=[]; ev=lambda q_,t: np.asarray(q_(t) if callable(q_) else q_,float)
    for j in range(n): T_.append((q.uniform(-1,1)*R[0],q.uniform(-1,1)*R[1],q.uniform(0,1),q.uniform(.75,1.3),q.uniform(*lg),q.uniform(*W),q.uniform(0,6.28),q.uniform(-.9,.9),j%2))
    G=[]
    for i,t in enumerate(P.t):
        a=ease(t,t0,t0+.12)*(1-ease(t,t1,t1+.3))*k
        if a<=.02: G.append(None); continue
        c=ev(C,t); g=[]; mk=mask(i) if mask else None
        for (a_,b_,f0,kv,lo,w,ph,inc,m) in T_:
            x0=((f0+kv*v*t/(L+lo))%1.)*(L+lo)-L/2-lo; u=np.linspace(0,1,26); x=x0+lo*u; X=c+d*x[:,None]+s*(a_+onde_*np.sin(x*1.1+ph))[:,None]+h*(b_+onde_*.8*np.sin(x*.9+ph*1.7+t*2))[:,None]; sd=h*math.cos(inc)+s*math.sin(inc); al=np.sin(np.pi*u)**.8*a*np.clip((L/2-np.abs(x))/(L*.12),0,1); al=al*mk(X) if mk else al; b=bande(X,sd,w*(.45+.55*np.sin(np.pi*u)),mats_[m],al,heat); b.uv[:,1]+=ph*7-x0; g.append(b)
        G.append(join(g))
    o=fx.par_image('%s%d'%(nom,seed),G); fx.mat_time(mats_,P.n); return o
def lame_air(P,mo,but,tc,seed=0,av=.10,dv=.16,L=2.8,W=.17,R=.46,inc=.62,nom='lame'):
    """une lame de souffle qui file de la bouche vers « but » et y est à tc+.06 : croissant net en tête, traîne effilée derrière"""
    mats_vent(); from geo import Mesh
    if 'lameA' not in mats.DEF: mats.M('lameA','#dcebff',rough=1.,emi='#cfe3ff',emi_k=1.9,hz=False); mats.M('lameT',ruban_mat,cols=('#5d92ee','#a9ceff','#dcebff','#ffffff'),k=(.35,.8,1.5),scroll=9.,thr=.18,soft=.30,scale=(1.0,.22),op=.92)
    q=np.random.default_rng(seed); A=np.asarray(mo(tc-av),float); B=np.asarray(but(tc) if callable(but) else but,float); d=_n(B-A); s=_n(np.array([0,math.cos(inc),math.sin(inc)])*(1 if seed%2 else -1)+np.array([0,0,.55])); s=_n(s-d*(s@d)); D_=np.linalg.norm(B-A); G=[]
    th=np.linspace(-1.29,1.29,30)
    for t in P.t:
        u=(t-(tc-av))/dv; k=1-ease(t,tc+.06,tc+.17)
        if u<=.02 or k<=.02: G.append(None); continue
        x=min(u,1.35)*D_; a=max(0.,x-L); n=24; r=np.linspace(0,1,n); X=A+d*(a+(x-a)*r)[:,None]; g=[bande(X,s,W*np.maximum(.04,r**.8),'lameT',r**1.4*k,1.)]
        for m in (-1,1): Y=X+s*m*(.10+.10*q.uniform(0,1))*(r[:,None]**.6); g.append(bande(Y,s,.030*np.maximum(.2,r),'lameT',r**1.2*k*.9,1.))
        for b in g: b.uv[:,1]+=seed*5.
        e=.34*np.cos(th*1.2)**.9*R*np.clip(k*1.2,0,1); P0=A+d*x; o_=P0+d*(R*np.cos(th)-R)[:,None]+s*(R*np.sin(th))[:,None]; i_=o_-d*np.maximum(.004,e)[:,None]; V=np.concatenate([o_,i_]); m_=len(th); ix=np.arange(m_-1); T_=np.concatenate([np.stack([ix,ix+1,ix+1+m_],1),np.stack([ix,ix+1+m_,ix+m_],1)]); g.append(Mesh(V,np.tile([0,-1.,0],(2*m_,1)),np.zeros((2*m_,2)),T_,'lameA')); G.append(join(g))
    o=fx.par_image('%s%d'%(nom,seed),G); fx.mat_time(('lameT',),P.n); return o
def souffle_jet(P,A,B,t0,t1,r0=.03,r1=.35,nr=6,W=.22,seed=0,tours=1.6,vit=2.,mats_=None,mask=None,k=1.,mil=None,nom='sj'):
    """même appel que props.souffle_jet, avec les rubans larges et doux de souffle2 (plus de fils)"""
    return souffle2(P,A,B,t0,t1,r0,r1,max(3,int(math.ceil(nr*.55))),max(W*1.45,.72*min(r1,.55)),seed,min(.80,tours*.55),vit*.55,('ventJ','ventD'),mask,k*.92,mil,nom)
def aspire2(P,N,t0,t1,R=2.1,prof=1.3,nr=7,W=.36,seed=0,tours=.95,vit=1.5,k=1.,mask=None,axe=(0,-1.,-.12),pres=(.22,.62),nom='asp'):
    """aspiration : une spirale de vent ouverte vers « axe » qui se resserre sur le point N (nez, bouche) ; N point ou fonction du temps"""
    mats_vent(); z=_n(np.asarray(axe,float)); x=_n(np.cross([.02,.1,1.],z)); y=np.cross(z,x); q=np.random.default_rng(seed); J=[(2*math.pi*j/nr+q.uniform(-.3,.3),q.uniform(.75,1.15),q.uniform(.8,1.25),q.uniform(.7,1.35),j%3==2) for j in range(nr)]+[(q.uniform(0,6.28),q.uniform(.55,.95),q.uniform(.8,1.3),.32,False) for _ in range(nr)]; u=np.linspace(0,1,64); G=[]
    for i,t in enumerate(P.t):
        a=ease(t,t0,t0+.14)*(1-ease(t,t1,t1+.12))*k
        if a<.03: G.append(None); continue
        c=np.asarray(N(t) if callable(N) else N,float); mk=mask(i) if mask else None; g=[]
        for a0,kr,kt,kw,d in J:
            r=R*kr*(1-u)**1.25+.02; an=a0+2*math.pi*tours*kt*u**1.35-2*math.pi*vit*(t-t0); ra=x*np.cos(an)[:,None]+y*np.sin(an)[:,None]; X=c+ra*r[:,None]+z*(prof*(1-u)**1.4*(r/R*.4+.6))[:,None]; sd=_n(ra+z*.35); al=ss(0,.34,u)*(1-ss(.90,1,u))*ss(pres[0],pres[1],r)*a
            if mk: al=al*mk(X)
            b=bande(X,sd,W*kw*(.10+.90*(r/R)**.75),'ventD' if d else 'ventR',al,1.); b.uv[:,1]+=a0*9; g.append(b)
        G.append(join(g))
    o=fx.par_image('%s%d'%(nom,seed),G); fx.mat_time(('ventR','ventD'),P.n); return o
def brume_mat(name,cols=('#6f93d8','#a9c6f6','#dce9ff','#ffffff'),k=(.16,.50,1.05),scroll=3.4,sx=1.5,sy=.95,thr=.34,soft=.34,op=.62,bord=1.35):
    """jet de brume en volume : opaque face à nous, il s'efface sur ses bords ; uv = (cos angle, long.), Col = (opacité, chaleur, sin angle)"""
    import bpy
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); s=nt.n('SeparateXYZ'); nt.l(nt.n('UVMap',uv_map='UVMap').outputs[0],s.inputs[0]); tv=nt.N.new('ShaderNodeValue'); tv.name='t'; tv.outputs[0].default_value=0.; at=nt.n('Attribute',attribute_name='Col'); ac=nt.n('SeparateColor'); nt.l(at.outputs[0],ac.inputs[0])
    cb=nt.n('CombineXYZ'); nt.l(nt.math('MULTIPLY',s.outputs[0],sx),cb.inputs[0]); nt.l(nt.math('MULTIPLY',nt.math('SUBTRACT',s.outputs[1],nt.math('MULTIPLY',tv.outputs[0],scroll)),sy),cb.inputs[1]); nt.l(nt.math('MULTIPLY',nt.math('SUBTRACT',nt.math('MULTIPLY',ac.outputs[2],2.),1.),sx),cb.inputs[2])
    no=nt.n('TexNoise'); no.inputs['Scale'].default_value=1.; no.inputs['Detail'].default_value=2.5; no.inputs['Distortion'].default_value=.9; nt.l(cb.outputs[0],no.inputs['Vector']); lw=nt.n('LayerWeight'); lw.inputs['Blend'].default_value=.5; f=nt.math('POWER',nt.math('SUBTRACT',1.,lw.outputs['Facing'],cl=True),bord)
    q=nt.math('DIVIDE',nt.math('SUBTRACT',no.outputs[0],thr),soft,cl=True); a=nt.math('MULTIPLY',nt.math('MULTIPLY',nt.math('MULTIPLY',nt.math('ADD',.22,nt.math('MULTIPLY',q,.78)),f),ac.outputs[0],cl=True),op); a=nt.math('DIVIDE',nt.math('SUBTRACT',a,.03,cl=True),.97)
    h=nt.math('MULTIPLY',nt.math('MULTIPLY',q,nt.math('ADD',.45,nt.math('MULTIPLY',f,.55))),ac.outputs[1]); c=nt.ramp(h,[(0.,mats.hx(cols[0])),(.30,mats.hx(cols[1])),(.65,mats.hx(cols[2])),(1.,mats.hx(cols[3]))]); st=nt.ramp(h,[(0.,k[0]/20),(.45,k[1]/20),(1.,k[2]/20)]); em=nt.n('Emission'); nt.l(c,em.inputs[0]); nt.l(nt.math('MULTIPLY',st,20.),em.inputs[1]); tr=nt.n('BsdfTransparent'); mx=nt.n('MixShader'); nt.l(a,mx.inputs[0]); nt.l(tr.outputs[0],mx.inputs[1]); nt.l(em.outputs[0],mx.inputs[2]); mats.finish(nt,mx.outputs[0]); m.cycles.emission_sampling='NONE'; return m
def _brumes():
    if 'brumeJ' not in mats.DEF: mats.M('brumeJ',brume_mat); mats.M('brumeC',brume_mat,cols=('#a9bde6','#cddcf8','#eef4ff','#ffffff'),k=(.14,.40,.80),scroll=2.2,sx=1.2,sy=2.2,op=.70,bord=1.15); mats.M('brumeT',brume_mat,cols=('#5f83cc','#9dbbf0','#d6e4ff','#ffffff'),k=(.13,.46,1.05),scroll=1.6,sx=3.1,sy=.34,thr=.40,soft=.24,op=.86,bord=.62)
def gaine_brume(ax,R,ph,tours,al,mask=None,mat='brumeT',nu=64,nv=64,seed=0,ond=.07):
    """peau de brume enroulée autour d'un axe (le corps d'une tornade) : le motif tourne avec elle et monte en hélice"""
    from geo import Mesh
    _brumes(); A=smoothpts(ax,nu); nu=len(A); u=np.linspace(0,1,nu); _,e1,e2=repere(A); r=np.interp(u,np.linspace(0,1,len(R)),R); th=np.linspace(0,2*np.pi,nv); fi=(ph+2*np.pi*tours*u)[:,None]; tq=th[None]-fi; L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(A,axis=0),axis=1))]); rad=e1[:,None]*np.cos(th)[None,:,None]+e2[:,None]*np.sin(th)[None,:,None]
    V=A[:,None]+rad*(r[:,None]*(1+ond*np.sin(2*tq+seed)+.6*ond*np.sin(5*tq+seed*2.3)))[...,None]; aa=np.asarray(al(u))[:,None]*np.ones(nv); aa=aa*np.asarray(mask(V.reshape(-1,3))*np.ones(nu*nv)).reshape(nu,nv) if mask else aa
    UV=np.stack([np.cos(tq),np.tile(L[:,None]+seed*3.7,(1,nv))],-1); C=np.stack([aa,np.ones_like(aa),np.sin(tq)*.5+.5],-1); j=np.arange(nu*nv).reshape(nu,nv); a0,a1,a2,a3=j[:-1,:-1].ravel(),j[1:,:-1].ravel(),j[1:,1:].ravel(),j[:-1,1:].ravel()
    return Mesh(V.reshape(-1,3),rad.reshape(-1,3).copy(),UV.reshape(-1,2),np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]),mat,c=C.reshape(-1,3))
def jet_brume(P,A,B,t0,t1,r0=.03,r1=.30,mil=None,seed=0,k=1.,vit=2.2,nom='jb',mont=.06,desc=.22,mask=None,mat='brumeJ',nu=46,nv=26,av=.16,fuite=.55):
    """jet de brume en volume d'un point A vers B (points ou fonctions du temps) : trois cônes emboîtés, sans bord ; à la fin, il se détache de la bouche et se dissout"""
    from geo import Mesh
    _brumes(); G=[]; ev=lambda q,t: np.asarray(q(t) if callable(q) else q,float); th=np.linspace(0,2*np.pi,nv); rg=np.random.default_rng(seed); ph=rg.uniform(0,6.28,(3,4)); u=np.linspace(0,1,nu)[:,None]
    for i,t in enumerate(P.t):
        if not(t0<=t<=t1+desc): G.append(None); continue
        mk=mask(i) if mask else None; p,q=ev(A,t),ev(B,t); m=(p+q)/2 if mil is None else ev(mil,t); c_=2*m-(p+q)/2; X=(1-u)**2*p+2*u*(1-u)*c_+u**2*q; _,e1,e2=repere(X); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]); v=u[:,0]; fin=np.clip((t-t1)/desc,0,1)
        g=eout(t,t0,t0+av,2)*1.25; a=ease(t,t0,t0+mont)*(1-fin**1.5)*k; deb=fin*fuite; al=ss(deb,deb+.07+.25*fin,v)*(1-ss(g-.30,g,v))*(1-ss(.52,1,v))*a; r=(r0+(r1-r0)*v**.85)*(1+.35*fin); g_=[]
        for s_,(f_,w_) in enumerate(((1.,.75),(.64,.95),(.34,1.))):
            w=1+.13*np.sin(v*9-t*vit*9+ph[s_,0])+.07*np.sin(v*17-t*vit*13+ph[s_,1]); R=(r*f_*w)[:,None]*(1+.10*np.sin(2*th+ph[s_,2]+v[:,None]*4-t*5)+.05*np.sin(3*th+ph[s_,3]-v[:,None]*6)); rad=e1[:,None]*np.cos(th)[None,:,None]+e2[:,None]*np.sin(th)[None,:,None]; V=X[:,None]+rad*R[...,None]; aa=al[:,None]*w_*np.ones(nv); aa=aa*np.asarray(mk(V.reshape(-1,3))).reshape(nu,nv) if mk else aa
            UV=np.stack([np.tile(np.cos(th),(nu,1)),np.tile(L[:,None]+seed*3.7+s_*2.1,(1,nv))],-1); C=np.stack([aa,np.ones_like(aa),np.tile(np.sin(th)*.5+.5,(nu,1))],-1); j=np.arange(nu*nv).reshape(nu,nv); a0,a1,a2,a3=j[:-1,:-1].ravel(),j[1:,:-1].ravel(),j[1:,1:].ravel(),j[:-1,1:].ravel()
            g_.append(Mesh(V.reshape(-1,3),rad.reshape(-1,3).copy(),UV.reshape(-1,2),np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]),mat,c=C.reshape(-1,3)))
        G.append(join(g_))
    o=fx.par_image('%s%d'%(nom,seed),G); fx.mat_time((mat,),P.n); return o
def haleine(P,A,B,t0,t1,mil=None,seed=0,r=.13,W=.15,k=1.,nom='hal',loin=.45,mask=None):
    """haleine d'un bâillement : un jet de brume pâle qui sort de la bouche A et dépasse la flamme B"""
    return jet_brume(P,A,lambda t: B(t)+(B(t)-A(t))*loin,t0,t1,.035,r*1.35,mil,seed,k,nom=nom,mask=mask,mat='brumeC',av=.12)

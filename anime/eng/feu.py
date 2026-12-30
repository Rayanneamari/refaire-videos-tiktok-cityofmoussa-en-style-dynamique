"""Le grand feu : une nappe continue dessinée par couches (rouge sombre, orange, jaune), déchirée au bord ; des griffes au bout de la lèvre ; un fourreau pour les tornades"""
import math,random,numpy as np,bpy
import mats,bl,fx
from geo import Mesh,join,T,S,RX,RY,RZ
from shp import smoothpts
from plan import ease,lerp,FPS
from fx import repere
ss=lambda a,b,x: (lambda q: q*q*(3-2*q))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def nappe_mat(name,cols=('#240201','#8c0f02','#dd2e03','#ff600a','#ff9318','#ffbf3e'),k=(.10,.34,.80,1.25,1.85,2.9),e=(.16,.33,.51,.69,.86),d=.04,sa=.55,sb=.15,scroll=7.,bout=.7):
    """uv = coordonnées en travers (m) ; Col.r = matière (1 pleine, 0 déchirée), Col.g = chaleur, Col.b = longueur (m) le long du feu"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); s=nt.n('SeparateXYZ'); nt.l(nt.n('UVMap',uv_map='UVMap').outputs[0],s.inputs[0]); tv=nt.N.new('ShaderNodeValue'); tv.name='t'; tv.outputs[0].default_value=0.; t_=tv.outputs[0]; ac=nt.n('SeparateColor'); nt.l(nt.n('Attribute',attribute_name='Col').outputs[0],ac.inputs[0]); U,V=s.outputs[0],s.outputs[1]; ma,he,L0=ac.outputs[0],ac.outputs[1],ac.outputs[2]
    mul=lambda a,b: nt.math('MULTIPLY',a,b); add=lambda a,b: nt.math('ADD',a,b); sub=lambda a,b: nt.math('SUBTRACT',a,b)
    def bruit(a,b,c,det,dis):
        v=nt.n('CombineXYZ'); [nt.l(q,v.inputs[j]) for j,q in enumerate((a,b,c))]; no=nt.n('TexNoise'); no.inputs['Scale'].default_value=1.; no.inputs['Detail'].default_value=det; no.inputs['Distortion'].default_value=dis; nt.l(v.outputs[0],no.inputs['Vector']); return no.outputs[0]
    L=sub(L0,mul(t_,scroll)); w=mul(sub(bruit(mul(U,.30),add(mul(V,.30),mul(t_,.5)),mul(L,.09),1.,0.),.5),3.2); U2=add(U,w)
    h1=bruit(mul(U2,sa),add(mul(V,sa),mul(t_,bout)),mul(L,sb),2.,.35); h2=bruit(mul(U2,sa*2.9),add(mul(V,sa*2.9),mul(t_,bout*1.7)),mul(sub(L,mul(t_,scroll*.35)),sb*2.3),3.,.6)
    h=nt.math('DIVIDE',sub(add(mul(h1,.64),mul(h2,.36)),.37),.26,cl=True); x=sub(add(mul(h,.90),mul(ma,1.30)),.95); a=nt.math('DIVIDE',x,.09,cl=True); bord=nt.math('DIVIDE',x,.42,cl=True)
    q=mul(nt.math('ADD',mul(h,.70),sub(mul(he,.62),.20),cl=True),add(.42,mul(bord,.58)))
    P=[(0.,0)]+[p for i,c in enumerate(e) for p in ((c-d,i),(c+d,i+1))]+[(1.,len(e))]
    c=nt.ramp(q,[(p,mats.hx(cols[i])) for p,i in P]); st=nt.ramp(q,[(p,k[i]/4) for p,i in P]); em=nt.n('Emission'); nt.l(c,em.inputs[0]); nt.l(mul(st,4.),em.inputs[1]); tr=nt.n('BsdfTransparent'); mx=nt.n('MixShader'); nt.l(a,mx.inputs[0]); nt.l(tr.outputs[0],mx.inputs[1]); nt.l(em.outputs[0],mx.inputs[2]); mats.finish(nt,mx.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
mats.M('nappeF',nappe_mat); mats.M('nappeG',nappe_mat,sa=.80,sb=.20,scroll=10.,k=(.12,.40,.95,1.5,2.2,3.3)); mats.M('nappeT',nappe_mat,sa=1.25,sb=.34,scroll=5.,bout=1.)
def grille(nu,nv):
    i=np.arange(nu*nv).reshape(nu,nv); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); return np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)])
def nappe_geo(X,U,V,ma,he,L,mat):
    """X (nu,nv,3) ; le reste (nu,nv) ou diffusable"""
    nu,nv=X.shape[:2]; b=lambda q: np.broadcast_to(np.asarray(q,float),(nu,nv)).reshape(-1); return Mesh(X.reshape(-1,3),np.tile([0,-1.,0],(nu*nv,1)),np.stack([b(U),b(V)],1),grille(nu,nv),mat,c=np.stack([b(ma),b(he),b(L)],1))
def nappe(P,nom,forme,U,V,ma,he,L,mat='nappeF'):
    """nappe animée, même maillage à toutes les images (flou de mouvement compris) ; forme(t) -> (nu,nv,3)"""
    X=[forme(t) for t in P.t]; o=bl.obj(nom,bl.mesh(nom,nappe_geo(X[0],U,V,ma,he,L,mat))); bl.morph(o,[x.reshape(-1,3) for x in X]); return o
def corne(h=1.,r=.17,croc=.55,lat=0.,x0=0.,n=15,seg=10,mat='nappeT',seed=0.,ch=(1.08,.44)):
    """une griffe de feu : base large, pointe recourbée vers -y"""
    s=np.linspace(0,1,n); c=np.stack([x0+lat*s**1.5*h,-croc*s**2.1*h,h*(s-.20*croc*s**3)],1); tg=np.gradient(c,axis=0); tg/=np.linalg.norm(tg,axis=1,keepdims=True); e1=np.tile([1.,0,0],(n,1)); e1=e1-tg*(e1*tg).sum(1,keepdims=True); e1/=np.linalg.norm(e1,axis=1,keepdims=True); e2=np.cross(tg,e1); R=r*h*(1-s)**.80*(1+.35*np.sin(np.pi*s)); th=np.linspace(0,2*math.pi,seg+1); X=c[:,None]+R[:,None,None]*(1.25*np.cos(th)[None,:,None]*e1[:,None]+.75*np.sin(th)[None,:,None]*e2[:,None])
    return nappe_geo(X,seed+.55*np.cos(th)[None,:],.55*np.sin(th)[None,:],(1.25*ss(-.05,.20,s))[:,None],(ch[0]+(ch[1]-ch[0])*s)[:,None],(seed*3+s*h*1.7)[:,None],mat)
def griffe(k=0,mat='nappeT'):
    r=random.Random(k); u=r.uniform; return join([corne(1.,.17,u(.45,.75),u(-.10,.10),0.,seed=k*5.,mat=mat),corne(u(.55,.75),.16,u(.4,.8),-u(.25,.45),-.17,seed=k*5.+2,mat=mat),corne(u(.60,.82),.16,u(.4,.8),u(.25,.45),.17,seed=k*5.+4,mat=mat)])
PRF=np.array([[1.9,0.],[.62,.15],[-.10,.34],[-.34,.56],[.02,.78],[.86,.945],[2.10,1.0],[3.35,.93],[4.05,.76]])        # profil : du pied à la langue qui retombe
def profil(u,c):
    """point (avance, hauteur) du profil pour u de 0 à 1 ; c : enroulement (0 = un mur, 1 = déferle)"""
    k=np.linspace(0,1,len(PRF)); f=np.interp(u,k,PRF[:,0]); z=np.interp(u,k,PRF[:,1])
    for _ in range(4): f=np.concatenate([f[:1],(f[:-2]+2*f[1:-1]+f[2:])/4,f[-1:]]); z=np.concatenate([z[:1],(z[:-2]+2*z[1:-1]+z[2:])/4,z[-1:]])
    s=ss(.50,.95,u); f0=.10-.35*u; z0=.05+.95*u; return f*(1-s)+s*(f0*(1-c)+f*c),z*(1-s)+s*(z0*(1-c)+z*c)
def vague2(P,F,H,C,larg=16.,sens=1.,seed=0,x0=0.,griffes=56,ref=17.,nom='vg'):
    """la vague de feu : nappe pleine, nappe déchirée devant, flammes qui s'arrachent de la crête, griffes sur la lèvre ; F(t) = y du pied, H(t) = hauteur, C(t) = enroulement"""
    r=np.random.default_rng(seed); nx,nu=104,60; xs=np.linspace(-larg,larg,nx); u=np.linspace(0,1,nu)
    crete=lambda x,t: 1-.12*(x/larg)**2+.090*np.sin(x*.55+seed+t*1.1)+.060*np.sin(x*1.35+t*2.4)+.030*np.sin(x*3.1-t*4.)
    pied=lambda x,t: -1.9*(x/larg)**2+.45*np.sin(x*.55+1+t*1.1)
    def forme(t,x=xs,av=0.,fl=1.,sd=0.):
        x=np.asarray(x,float)[:,None]; h=H(t)*crete(x,t); c=np.clip(C(t)+.18*np.sin(x*.5+t*2.),0,1.15); f,z=profil(u,c); k=h/9.; A=.25+.75*np.sin(np.pi*u)**.6; o=fl*A*(.40*np.sin(x*1.7+1.3*np.sin(u*6-t*5)+sd)+.20*np.sin(x*3.9-u*9+t*7+sd*2)); X=x0+x+.35*np.sin(u*3+t*2+x*.8)*u; return np.stack([np.broadcast_to(X,z.shape if np.ndim(z)>1 else (len(x),nu)),np.broadcast_to(F(t)+sens*(pied(x,t)+f*k+o+av*(1-.3*u)),(len(x),nu)),np.broadcast_to(z*h,(len(x),nu))],-1)
    lg=u*1.45*ref; he=(.72*(1-ss(0,.17,u))+.33+.58*ss(.60,.94,u))[None]; nappe(P,nom+'A',lambda t: forme(t),xs[:,None],0.,(1.15-1.12*ss(.76,1.,u))[None],he,lg[None],'nappeF')
    nappe(P,nom+'B',lambda t: forme(t,av=.75,sd=2.),xs[:,None]+41.,7.,(.47-.46*ss(.72,1.,u)+.10*(1-ss(0,.2,u)))[None],(he+.22),lg[None]+13.,'nappeG')
    v=np.linspace(0,1,16)                                                      # flammes arrachées à la crête
    def embrun(t):
        X=forme(t,fl=1.)[:,int(.74*(nu-1))]; k=H(t)/ref; q=v[None,:]; x=xs[:,None]; ht=2.6+.9*np.sin(x*.9+t*5.)+.6*np.sin(x*2.3-t*8.); return np.stack([X[:,:1]+.55*np.sin(q*4-t*8+x*1.3)*q,X[:,1:2]-sens*(.4+.9*q)*k,X[:,2:3]+(-.5+ht*q)*k],-1)
    nappe(P,nom+'C',embrun,xs[:,None]+90.,3.,(1.05-.92*v)[None]*ss(0,1,(v[None]+.03)/(.20+.42*(.5+.5*np.sin(xs[:,None]*2.7+1.3*np.sin(xs[:,None]*1.1))))),(1.02-.62*v-.30*(1-ss(0,.30,v)))[None],(v*3.6)[None],'nappeT')
    for j in range(griffes):
        x=-larg+2*larg*(j+.5)/griffes+r.uniform(-.2,.2); q=r.uniform(.80,1.0) if j%4 else r.uniform(.64,.80); sz=r.uniform(1.5,3.3)*(1. if j%4 else .8); ph=r.uniform(0,6.28); o=bl.obj('%sg%d'%(nom,j),bl.mesh('griffe%d'%(j%5),lambda j=j: griffe(j%5))); Ms=[]
        for t in P.t:
            X=forme(t,[x])[0]; i=int(q*(nu-1)); p=X[i]; tg=X[min(nu-1,i+2)]-X[max(0,i-3)]; tg=tg/max(1e-6,np.linalg.norm(tg)); creux=X[int(.42*nu)]*.5+X[-1]*.5-p; inn=creux-tg*(creux@tg); inn[0]=0; inn=inn/max(1e-6,np.linalg.norm(inn)); a=math.radians(10*math.sin(t*13+ph)); z_=tg*math.cos(a)+inn*math.sin(a); y_=-(inn*math.cos(a)-tg*math.sin(a)); x_=np.cross(y_,z_); k=H(t)/ref*sz*(1+.18*math.sin(t*17+ph)); M=np.eye(4); M[:3,0]=x_*k; M[:3,1]=y_*k; M[:3,2]=z_*k; M[:3,3]=p-z_*.12*k; Ms.append(M@RZ(14*math.sin(ph*3)))
        bl.A.mats(o,Ms)
    fx.mat_time(('nappeF','nappeG','nappeT'),P.n); return lambda x,t,uu=1.: forme(t,[x])[0][int(uu*(nu-1))]
def fourreau(ax,R,ph,tours,ma,he,mat='nappeF',nt_=56,nv=46,seed=0,ond=.09):
    """colonne de feu pleine autour d'un axe ; ma(X (n,3), u) et he(u) ; ph = rotation (rad), les traînées montent en hélice"""
    A=smoothpts(ax,nv); m=len(A); u=np.linspace(0,1,m); _,e1,e2=repere(A); r=np.interp(u,np.linspace(0,1,len(R)),R); th=np.linspace(0,2*math.pi,nt_+1); d=1+ond*np.sin(2*th[None]+u[:,None]*5-ph*.6+seed)+ond*.65*np.sin(5*th[None]-u[:,None]*9+ph+seed*2); rr=r[:,None]*d; X=A[:,None]+rr[...,None]*(np.cos(th)[None,:,None]*e1[:,None]+np.sin(th)[None,:,None]*e2[:,None]); t2=th[None]+ph-2*math.pi*tours*u[:,None]; Rm=float(np.mean(r)); lg=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(A,axis=0),axis=1))]); M_=ma(X.reshape(-1,3),np.repeat(u,nt_+1)).reshape(m,nt_+1)
    return nappe_geo(X,seed*9+Rm*np.cos(t2),Rm*np.sin(t2),M_,np.broadcast_to(np.asarray(he(u),float)[:,None],(m,nt_+1)),lg[:,None],mat)

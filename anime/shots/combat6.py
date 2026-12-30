"""Partie 4, combat 4 : la vague. L'ouragan blanc, la ville comme un stade, le demi-tour, la vague plus haute que les maisons, les neuf quilles jusqu'à la lune."""
from acte8 import *
from vent import vortex2,mats_vent,souffle2,rafale
from feu import vague2,fourreau
from combat3 import degage
from decor import ville_autour
CRI9=dict(mouth='open',mo=1.,mw=.24,openL=1.35,openR=1.35,ba=-20,brow=.20)
COURT=[pose(tx=26,nx=-20,sR=-60,oR=30,eR=80,sL=76,oL=26,eL=90,gR=56,kR=50,gL=-40,kL=70),pose(tx=24,nx=-18,sR=70,oR=26,eR=90,sL=-56,oL=30,eL=80,gR=-40,kR=70,gL=56,kL=50),pose(tx=22,nx=-22,sR=160,oR=26,eR=20,sL=160,oL=26,eL=20,gR=50,kR=60,gL=-36,kL=60)]
COURT2=[COURT[1],COURT[0],pose(tx=22,nx=-22,sR=168,oR=18,eR=10,sL=168,oL=18,eL=10,gR=-36,kR=60,gL=50,kL=60)]
NEUF=(8,0,1,2,3,6,7,9,5)                                                          # l'indice 5 (le Bâilleur, parti pour de bon) laisse sa place au chef
def chef_fige(D,q,cle,**f):
    """le chef en maillage figé, pour les groupes"""
    if not hasattr(D,cle): c=Char(cle,lambda c_: neuf(c_,'chef',rustine=True),mk=False); c.rond=True; c.face(**{**dict(openL=1.,openR=1.),**f}); setattr(D,cle,bl.mesh(cle+'m',c.posed(q)))
    return getattr(D,cle)
def groupe9(D,poses,cle,**f):
    """neuf maillages : le chef d'abord, puis les huit"""
    G=neuf9(D,poses,cle,**f); return [chef_fige(D,poses[0],cle+'_c',**f)]+[G[m] for m,_ in ((0,0),(1,0),(2,0),(3,0),(6,0),(7,0),(8,0),(9,0))]
def tornade(P,C,H,R,t0,t1,front=None,seed=0,nr=9,W=.9,vit=1.5,k=1.,nom='tor',penche=None,tours=1.5,voir=None):
    """colonne de vent ; front(t) : hauteur jusqu'où elle a pris feu ; R(t) = rayons du pied au sommet"""
    mats_vent(); G=[]; ev=lambda q,t: np.asarray(q(t) if callable(q) else q,float)
    for i,t in enumerate(P.t):
        a=ease(t,t0,t0+.18)*(1-ease(t,t1,t1+.2))*k
        if a<.02: G.append(None); continue
        c=ev(C,t); h=float(ev(H,t)); r=ev(R,t); z=np.linspace(0,1,7); pn=ev(penche,t) if penche is not None else np.zeros(3); mk=voir(i) if voir else (lambda X: 1.); ax=np.stack([c[0]+(.05*h*np.sin(z*3.4+t*3.1+seed))*z+pn[0]*z**1.6,c[1]+(.05*h*np.cos(z*2.9+t*2.7+seed))*z+pn[1]*z**1.6,c[2]+z*h],1); f=(float(front(t)) if front else -9.)+0.; w=2*math.pi*vit*t
        fr=lambda X,s=1.,f=f,c=c: np.clip(.5+s*(X[:,2]-c[2]-f+.35*np.sin(np.arctan2(X[:,1]-c[1],X[:,0]-c[0])*3+t*9))/1.1,0,1); al=lambda u: ss_(0,.05,u)*(1-ss_(.82,1,u))*a; g=[]; fb=lambda X,fr=fr,mk=mk: fr(X,1.)*mk(X); ff=lambda X,fr=fr,mk=mk: fr(X,-1.)*mk(X)
        if f<h: gb=__import__('vent').gaine_brume; g+=[gb(ax,r*.98,-w,tours*.8,al,fb,seed=seed),gb(ax,r*.70,-w*1.35+2,tours,al,fb,seed=seed+3),vortex2(ax,r*1.04,tours*.8,max(4,nr-4),W*.62,'ventR',70,-w,lambda u,al=al: .62*al(u),1.,seed=seed,mask=fb),vortex2(ax,r*1.22,tours*.7,max(4,nr-4),W*1.9,'ventD',60,-w*.7+1,lambda u,al=al: .8*al(u),1.,seed=seed+1,mask=fb)]
        if f>0: g+=[fourreau(ax,r*.84,w,tours,lambda X,u: a*(1.12-.50*ss_(.72,1.,u))*np.clip(1.1*ff(X),0,1),lambda u: .50+.42*np.exp(-((u*h-f)/1.6)**2)+.30*(1-ss_(0,.14,u)),'nappeT' if h<14 else 'nappeF',seed=seed),vortex2(ax,r*1.02,tours,max(4,nr-3),W*.75,'ventF',70,-w,al,1.05,seed=seed,mask=ff),vortex2(ax,r*1.22,tours*.7,max(4,nr-4),W*1.5,'ventFD',60,-w*.7+1,al,1.,seed=seed+1,mask=ff)]
        G.append(join(g))
    o=fx.par_image(nom,G); fx.mat_time(('ventR','ventD','ventF','ventFD','nappeT','nappeF','brumeT'),P.n); return o
def geyser(P,A,B,R,t0,t1,seed=0,tours=.55,vit=1.1,mat='nappeF',nom='gey',langues=40,NT=56):
    """colonne de feu pleine qui monte de A vers B, finit en langues de flammes, puis se déchire"""
    from feu import griffe
    G=[]; A,B=np.asarray(A,float),np.asarray(B,float); mats.mat(mat); mats.mat('nappeT'); R=np.asarray(R,float); zr=np.linspace(0,1,len(R)); z=np.linspace(0,1,7); th=np.linspace(0,2*math.pi,NT+1); rg=np.random.default_rng(seed+50)
    def axe(t): ax=A[None]*(1-z)[:,None]+B[None]*z[:,None]; ax[:,0]+=1.1*np.sin(z*4-t*6+seed)*z; return ax
    def bord(q,t): return .90+.055*np.sin(3*q+t*6+seed)+.040*np.sin(7*q-t*9+seed*2)+.020*np.sin(13*q+t*14)           # le haut s'arrête à une hauteur différente tout autour
    for t in P.t:
        a=ease(t,t0,t0+.12)*(1-ease(t,t1,t1+.34))
        if a<.02: G.append(None); continue
        g=eout(t,t0,t0+.34,2)*1.2; w=2*math.pi*vit*t; G.append(fourreau(axe(t),np.interp(np.linspace(0,1,15),zr,R)*(1+.10*math.sin(t*17))*(1-.50*ss_(.74,1.04,np.linspace(0,1,15))),w,tours,lambda X,u: 1.18*(1-ss_(g-.22,g,u))*(1-ss_(-.20,.0,u-bord(np.tile(th,len(u)//(NT+1)),t)))*(.25+.75*a)*min(1.,a*1.6),lambda u: .46+.62*ss_(.42,.86,u)+.45*(1-ss_(0,.22,u)),mat,nt_=NT,seed=seed,ond=.12))
    o=fx.par_image(nom,G)
    for j in range(langues):                                                   # couronne de flammes qui tourne avec la colonne et s'ouvre vers le haut
        q0=2*math.pi*(j*.618%1.); uj=.42+.54*((j*.382+.05)%1.)**.75; hh=float(ss_(.70,.96,uj)); sz=rg.uniform(3.0,4.6)*(1+1.55*hh); ph=rg.uniform(0,6.28); inc=math.radians(rg.uniform(2,11)*(1-.7*hh)); cou=math.radians(rg.uniform(16,32)*(1-.35*hh)); sens=-1. if j%2==0 or hh>.30 else 1.; c=bl.obj('%sl%d'%(nom,j),bl.mesh('griffe%d'%(j%5),lambda j=j: griffe(j%5))); Ms=[]
        for t in P.t:
            ax=axe(t); g=eout(t,t0,t0+.34,2)*1.2; k=ease(t,t0+.10,t0+.34)*(1-ease(t,t1-.02,t1+.24)) if g>uj else 0.; f=uj*6; i=min(5,int(f)); C=ax[i]+(ax[i+1]-ax[i])*(f-i); tg=ax[i+1]-ax[i]; tg/=np.linalg.norm(tg); e1=np.array([1.,0,0])-tg*tg[0]; e1/=np.linalg.norm(e1); e2=np.cross(tg,e1); q=q0+2*math.pi*vit*.55*t; ra=math.cos(q)*e1+math.sin(q)*e2; ta=np.cross(tg,ra); r_=float(np.interp(uj,zr,R))*(1-.50*float(ss_(.74,1.04,uj)))*(.92-.50*hh)
            z_=tg*math.cos(inc)+ra*math.sin(inc+.09*math.sin(t*13+ph)); z_=z_*math.cos(cou)+ta*math.sin(cou); z_/=np.linalg.norm(z_); y_=-sens*(ra-z_*(ra@z_)); y_/=np.linalg.norm(y_); s_=max(1e-4,k*sz*(1+.24*math.sin(t*17+ph))); M_=np.eye(4); M_[:3,0]=np.cross(y_,z_)*s_; M_[:3,1]=y_*s_; M_[:3,2]=z_*s_; M_[:3,3]=C+ra*r_-z_*.10*s_; Ms.append(M_)
        bl.A.mats(c,Ms); bl.A.hide(c,[1. if np.linalg.norm(m[:3,2])>.05 else 0. for m in Ms])
    fx.mat_time((mat,'nappeT'),P.n); return o
def ss_(a,b,x): q=np.clip((np.asarray(x,float)-a)/(b-a),0,1); return q*q*(3-2*q)
def aspirations(P,src,C,t0,t1,r1=1.0,z1=(1.2,3.6),W=(.14,.42),seed=0,k=1.,sens=-1.,nom='asp'):
    """un filet de feu part de chaque bougie, tourne et entre dans la colonne"""
    mats_vent(); r=np.random.default_rng(seed); J=[(np.asarray(p,float),r.uniform(0,.22),r.uniform(*z1),r.uniform(.5,1.1),r.uniform(.8,1.2)) for p in src]; G=[]; ev=lambda q,t: np.asarray(q(t) if callable(q) else q,float); u=np.linspace(0,1,34)
    for t in P.t:
        g=[]; c=ev(C,t)
        for j,(p,d,z,tr,kv) in enumerate(J):
            a=ease(t,t0+d,t0+d+.12)*(1-ease(t,t1,t1+.2))*k
            if a<.03: continue
            q=p-c; r0=math.hypot(q[0],q[1]); a0=math.atan2(q[1],q[0]); e=np.clip((t-t0-d)/.32,0,1); rr=r0+(r1-r0)*u**1.25; an=a0+sens*2*math.pi*tr*.55*u**1.7+.05*np.sin(u*9-t*14+j); X=np.stack([c[0]+rr*np.cos(an),c[1]+rr*np.sin(an),p[2]+(z-p[2])*u**1.5+.16*np.sin(u*7+t*6+j)*u*(1-u)*4],1); tg=np.gradient(X,axis=0); sd=np.cross(tg,[0,0,1.]); sd/=np.maximum(1e-6,np.linalg.norm(sd,axis=1,keepdims=True)); sd=sd*.55+np.array([0,0,.83]); al=ss_(0,.06,u)*(1-ss_(e*1.2-.15,e*1.2,u))*(1-.5*u)*a; b=fx.bande(X,sd,(W[0]+(W[1]-W[0])*u)*kv,'ventF' if j%3 else 'ventFD',al,1.1); b.uv[:,1]+=j*7; g.append(b)
        G.append(join(g) if g else None)
    o=fx.par_image(nom,G); fx.mat_time(('ventF','ventFD'),P.n); return o
def eteint_rond(P,R,noms=('glassw','lamp'),doux=3.):
    """fenêtres et lampes : ne brillent qu'à moins de R(t) mètres du centre de la place"""
    for nm in noms:
        m=bpy.data.materials.get(nm)
        if m is None: continue
        N,L=m.node_tree.nodes,m.node_tree.links; b=N.get('Principled BSDF')
        if b is None: continue
        e0=b.inputs['Emission Strength'].default_value; g=N.new('ShaderNodeNewGeometry'); w=N.new('ShaderNodeVectorMath'); w.operation='MULTIPLY'; w.inputs[1].default_value=(1,1,0); L.new(g.outputs['Position'],w.inputs[0]); s=N.new('ShaderNodeVectorMath'); s.operation='LENGTH'; L.new(w.outputs[0],s.inputs[0]); v=N.new('ShaderNodeValue'); v.name='seuil'; a=N.new('ShaderNodeMath'); a.operation='SUBTRACT'; L.new(v.outputs[0],a.inputs[0]); L.new(s.outputs['Value'],a.inputs[1]); d=N.new('ShaderNodeMath'); d.operation='MULTIPLY_ADD'; d.use_clamp=True; d.inputs[1].default_value=1/doux; d.inputs[2].default_value=.5; L.new(a.outputs[0],d.inputs[0]); k=N.new('ShaderNodeMath'); k.operation='MULTIPLY'; k.inputs[1].default_value=e0; L.new(d.outputs[0],k.inputs[0]); L.new(k.outputs[0],b.inputs['Emission Strength'])
        bl.A.curve(m.node_tree,'nodes["seuil"].outputs[0].default_value',[R(t) for t in P.t],typ='NODETREE')
def cercle9(r=2.9,a0=0.): return [(r*math.sin(math.radians(a0+40*k)),r*math.cos(math.radians(a0+40*k))) for k in range(9)]
def feux_ville(P,t0=-9.,k=1.2,R=None):
    """toutes les flammes des maisons allumées, à l'instant où R(t) les atteint"""
    n=P.n
    for i,(o,p,q) in enumerate(P.D.ft):
        d=math.hypot(p[0],p[1]); ta=t0 if R is None else next((t for t in P.t if R(t)>=d),99.); fx.flicker(o,n,T(*p)@S(q*k),seed=i,size=[0. if t<ta else back(t,ta,ta+.14,3.2) if t<ta+.3 else 1. for t in P.t])
# ------------------------------------------------------------------ o29 : neuf souffles, un ouragan blanc autour de la petite flamme ; mille flammes s'y penchent
def o29(X):
    D_=X.dur; L=rond(5.3,4,seed=5,ouv=0.,pas=1.02,dr=1.0); P=nuit(X,'noir',0,seed=5,pl=dict(rings=2,stand=False,sign=False)); n=P.n; P.transp=56; D=P.D; foule(D,0,None); ville_eteinte(D,1.); H=foule_env(P,L,crieurs(D),env0=False,te=lambda i: 99.,seed=6,nom='al',vie=1.4); feux_ville(P); C9=cercle9(2.75,20.); G=groupe9(D,GONF,'gon',mouth='o',mo=.35,mw=.08,openL=.8,openR=.8,ba=20,brow=-.05)
    for k,(x,y) in enumerate(C9): poser(P,G,k,x,y,0,vers(x,y,0,0),k=k,nom='cn',fx_=lambda t,k=k: RX(9+1.6*math.sin(t*44+k)-5*ease(t,.9,D_)))
    for k,(x,y) in enumerate(C9): d=np.array([-x,-y,0])/math.hypot(x,y); s_=np.array([-d[1],d[0],0]); m0=np.array([x,y,1.86])+d*.52; __import__('vent').jet_brume(P,m0,np.array([x,y,1.55])+d*1.95+s_*.72,-.3,D_+.3,.06,.46,None,60+k,1.35,vit=2.2,nom='sn%d'%k,desc=.12)
    c=plume_un(P,taille=.40,e=26.); q=lambda **k: pose(**{**dict(x=0,y=0,yaw=0),**k}); Ps=suite(c,n,[(0,q(tx=8,nx=2,hz=-.10,sR=120,oR=40,eR=30,sL=120,oL=40,eL=30,gR=26,kR=40,gL=-14,kL=30)),(.55,q(tx=4,nx=-8,nz=8,hz=-.07,sR=150,oR=30,eR=20,sL=134,oL=40,eL=26,gR=26,kR=36,gL=-14,kL=26),.3,'ez'),(1.05,q(tx=-6,nx=-16,nz=-4,hz=-.03,sR=166,oR=24,eR=8,sL=166,oL=24,eL=8,gR=14,gL=-10),.25,'back')],seed=3,vie=1.2)
    for p,t in zip(Ps,P.t): p['yaw']=-40+80*t/D_; p['x']+=.012*math.sin(t*40)
    Ws=anime(c,au_sol(c,Ps),wind=lambda t,p: np.array([-7*(p[1]),7*(p[0]),5.])); main_cire(c,n); f=bpy.data.objects['plume_f0']; sz=lambda t: 1-.55*ease(t,.0,.35)+.10*math.sin(t*30)+.75*ease(t,1.0,1.3); bl.A.mats(f,[T(0,0,.415)@RX(16*math.sin(t*19))@RY(18*math.sin(t*23))@S(max(.1,sz(t))) for t in P.t]); P.face(c,visage(OE_(mouth='teeth',mo=.5,mw=.22,ba=16,brow=-.04,openL=.85,openR=.85),None,(),((.95,dict(mouth='smile',sm=1.,mw=.26,openL=1.05,openR=1.05)),)))
    tornade(P,(0,0,.05),lambda t: 6.+4.*ease(t,0,.7),lambda t: np.array([.70,.78,1.0,1.45,2.1])*(1+.06*math.sin(t*9)),-.3,99.,seed=2,nr=9,W=.62,vit=1.7,k=.92); src=[H[i][0]+[0,0,.40] for i in sorted(range(len(L)),key=lambda i: math.hypot(L[i][0],L[i][1]))[:46]]; aspirations(P,src,(0,0,0),.12,99.,1.05,(1.4,5.2),(.12,.40),seed=4)
    fx.braises(300,lambda r,t: (lambda a: (5.2*math.cos(a),5.2*math.sin(a),r.uniform(1.4,2.4)))(r.uniform(0,6.283)),lambda r,p,t: (-1.5*p[0]-2.4*p[1],-1.5*p[1]+2.4*p[0],r.uniform(.3,2.)),n,seed=6,size=(.012,.034),life=(.5,1.1),t0=-.2)
    A=lambda t: math.radians(-34+66*ease(t,-.1,D_)); rc=lambda t: 8.6-1.2*ease(t,0,D_); P.camk([(0,lambda t: (rc(t)*math.sin(A(t)),-rc(t)*math.cos(A(t)),2.95+.45*t),lambda t: (0,0,1.95),58,-9),(D_,lambda t: (rc(t)*math.sin(A(t)),-rc(t)*math.cos(A(t)),2.95+.45*t),lambda t: (0,0,2.75),60,8)],fs=9.,dof=False,hand=1.,secousses=((0.,.9,1.6),)); froid(P,((lambda t: 260+500*ease(t,.2,1.2),'#ffb050',(0,0,3.4),1.2),(220,'#a8c4ff',(0,0,6.5),1.4),(140,'#ff9a40',(-4,-6.5,3.2),1.),(120,'#7f9cf0',(5,-5.5,4.6),1.))); P._gf0=True; P.gf=lambda t: {}; finition(P,traits=((0,D_,.18,dict(c=(0,0,2.4))),)); return P
# ------------------------------------------------------------------ o30 : la ville s'allume comme un stade
def o30(X):
    D_=X.dur; K_=((0.,0.),(.06,9.),(.20,17.5),(.34,30.),(.48,46.),(.62,66.),(.76,92.),(.90,130.)); R=lambda t: float(np.interp(t,[a for q in K_ for a in (q[0],q[0]+.05)],[b for i,q in enumerate(K_) for b in (K_[max(0,i-1)][1],q[1])])); P=nuit(X,'noir',0,seed=5,pl=dict(rings=2)); n=P.n; P.transp=40; D=P.D; ville_autour(D,88,fk=2.0); foule(D,0,None); r=random.Random(4); L=[]
    for j in range(230):
        a=r.uniform(0,6.283); q=4.6+7.8*math.sqrt(r.random()); x,y=q*math.cos(a),q*math.sin(a)
        if j>170: x,y=r.uniform(-2.6,2.6),r.uniform(12,40)
        if (x+5.6)**2+(y-6.4)**2<3.2: continue
        L.append((x,y,vers(x,y,0,0),1.,j%10))
    foule_env(P,L,crieurs(D),env0=False,te=lambda i: 99.,seed=6,nom='al',vie=1.); [bl.obj('halp%d'%i,D.fm,M=T(l[0],l[1],2.05)@S(2.2)) for i,l in enumerate(L)]; feux_ville(P,k=1.7,R=R); eteint_rond(P,R)
    tb=.40; C=np.array([0,66,20.6]); u=lambda t: 180*(1-ease(t,tb,tb+.30))-6*math.exp(-max(0,t-tb-.30)*7)*math.sin(max(0,t-tb-.30)*26); R_=lambda t: T(*C)@RY(u(t))@T(*-C); bl.A.mats(D.gb,[R_(t)@T(0,66,-1) for t in P.t]); D.gf.hide_render=True; fx.flamme_heros('gf',n,19.,4.4,None,T(.3,66,44.4),seed=2,speed=.6,size=[1e-3 if t<tb+.275 else back(t,tb+.275,tb+.48,2.6) for t in P.t])
    tornade(P,(0,0,.1),lambda t: 15.+3*t,lambda t: np.array([1.2,1.5,2.2,3.4,5.0])*(1+.06*math.sin(t*9)),-.3,99.,front=lambda t: 5.*ein(t,.3,D_,1.5)-.8,seed=2,nr=10,W=1.4,vit=1.4,k=.95); fx.braises(700,lambda r,t: (lambda a,q: (q*math.cos(a),q*math.sin(a),r.uniform(3,10)))(r.uniform(0,6.283),r.uniform(4,min(60.,max(6.,R(t))))),lambda r,p,t: (-.5*p[0]-.3*p[1],-.5*p[1]+.3*p[0],r.uniform(2,7)),n,seed=6,size=(.05,.13),life=(.6,1.2),t0=.05)
    lt=lambda t: ease(t,.05,.9); froid(P,((lambda t: 9000*lt(t),'#ffb050',(0,0,16.),5.),(lambda t: 60000*ease(t,tb+.27,tb+.44),'#ffa440',(0,60,52),5.),(lambda t: 14000*ease(t,.3,.8),'#ff9a40',(-34,-6,20),6.),(lambda t: 14000*ease(t,.3,.8),'#ffac58',(34,-6,20),6.),(900,'#6f92ea',(0,-30,40),4.)))
    P.camk([(0,(2.,-31.,19.),(0,6.,4.5),58,-5),(.45,(.8,-38.,25.),(0,12.,8.),59,0,'lin'),(D_,(-1.,-46.,30.),(0,18.,13.),58,3,'out')],fs=11.,dof=False,hand=.6,secousses=tuple((a,.55,.14) for a,_ in K_[1:])+((tb+.30,2.4,.4),)); P.gf=lambda t: dict(flash=((1.,.86,.62),.40*max(0,1-abs(t-tb-.36)/.08)),bl=.09); P._gf0=True; finition(P); return P
# ------------------------------------------------------------------ o31 : l'ouragan prend feu et fait demi-tour ; les joues se dégonflent
def o31(X):
    D_=X.dur; tf=.10; tr=.72; L=rond(5.2,4,seed=5,pas=1.05,dr=1.0); P=nuit(X,'noir',0,seed=5,pl=dict(rings=2,stand=False,sign=False)); n=P.n; P.transp=56; D=P.D; foule(D,0,None); H=foule_env(P,[l for l in L if l[1]>-3.5],crieurs(D),env0=False,te=lambda i: 99.,seed=6,nom='al',vie=1.4); feux_ville(P); C=np.array([-1.05,1.7,.05]); P.camk([(0,(2.55,-5.0,1.05),(-.35,.9,2.00),55,-6),(tr-.08,(2.25,-5.5,.92),(-.20,.9,2.45),58,-1,'lin'),(tr+.16,(2.5,-7.2,.82),(.35,.4,2.75),62,5,'back'),(D_,(2.7,-7.9,.80),(.6,0,2.9),63,7)],foc=(.6,.4,1.8),fs=6.,hand=.9,secousses=((.1,.9,.7),(tr+.02,2.6,.6)));  LX=[(1.20,-.10,None),(1.95,1.35,3),(-.75,-2.35,1),(2.35,2.9,2),(1.5,3.6,7),(2.6,-.5,9),(-3.4,-.2,0),(-3.6,2.2,8)]; A=neuf9(D,GONF,'gon',mouth='o',mo=.35,mw=.08,openL=1.,openR=1.,ba=20,brow=-.05); B=neuf9(D,VOLE_9,'peur',**CRI9)
    for k,(x,y,m) in enumerate(LX):
        if m is None: continue
        cp=vers(x,y,C[0],C[1]); tk=.34+.05*k; rec=lambda t,tk=tk: ease(t,tr,D_+.1); M_=[T(x+(x-C[0])*.55*rec(t)**1.6,y+(y-C[1])*.55*rec(t)**1.6,.5*rec(t)**2)@RZ(cp)@RX(12-20*back(t,tk,tk+.2,1.8)-26*rec(t)+1.5*math.sin(t*40+k)) for t in P.t]; oa=bl.obj('jA%d'%k,A[m]); ob=bl.obj('jB%d'%k,B[m]); bl.A.mats(oa,M_); bl.A.mats(ob,M_); bl.A.hide(oa,[1. if t<tk else 0. for t in P.t]); bl.A.hide(ob,[0. if t<tk else 1. for t in P.t])
    x,y,_=LX[0]; cp=vers(x,y,C[0],C[1]); s=un_souffleur(P,'chef',niv=.9,e=10.,rustine=True); q=lambda **k: pose(**{**dict(x=x,y=y,yaw=cp+14),**k}); Qs=suite(s,n,[(0,q(tx=22,nx=0,sR=-24,oR=56,eR=30,sL=-24,oL=56,eL=30)),(.40,q(tx=6,nx=-12,sR=60,oR=50,eR=70,sL=60,oL=50,eL=70),.16,'back'),(tr,q(x=x+.35,tx=-12,nx=-20,sR=130,oR=40,eR=30,sL=130,oL=40,eL=30,gR=20,kR=20),.16,'back'),(tr+.22,q(x=x+1.1,y=y-.6,z=.35,tx=-26,nx=-10,sR=150,oR=50,eR=10,sL=150,oL=50,eL=10,gR=60,kR=30,gL=50,kL=40),.3,'in')],seed=7,vie=.6); joues(Qs,lambda t: 1.75-1.35*ease(t,.38,.62)+.10*math.sin(t*50)*(t<.4)); anime(s,Qs,etoffe=1.4,wind=lambda t,p: np.array([-3+14*ease(t,tr,tr+.2),0,1.])); P.face(s,visage(dict(mouth='o',mo=.35,mw=.08,openL=1.,openR=1.,ba=18,brow=-.05),None,(),((.36,dict(mouth='wavy',mw=.14,openL=1.45,openR=1.45,pupil=.32,ba=-18,brow=.18)),(tr,dict(mouth='open',mo=1.,mw=.24)))))
    c=plume_un(P,taille=.5,e=34.); q=lambda **k: pose(**{**dict(x=C[0],y=C[1],yaw=26),**k}); Ps=suite(c,n,[(0,q(tx=-6,nx=-16,sR=166,oR=24,eR=8,sL=166,oL=24,eL=8,gR=14,gL=-10)),(tr-.16,q(tx=-16,nx=-20,yaw=-20,tz=-34,hz=-.06,sR=150,oR=50,eR=20,sL=120,oL=50,eL=20),.14,'back'),(tr,q(tx=16,nx=-8,yaw=48,tz=30,sR=96,oR=6,eR=4,sL=-40,oL=30,eL=20,gR=40,kR=44,gL=-30),.12,'out')],seed=3,vie=1.); Ws=anime(c,au_sol(c,Ps),wind=lambda t,p: np.array([2.,3.,7.])); main_cire(c,n); P.face(c,visage(OE_(mouth='open',mo=.9,mw=.26,ba=14,brow=-.02),None,()))
    av=lambda t: ease(t,tr-.04,D_); tornade(P,tuple(C),lambda t: 9.5+2*t,lambda t: np.array([.74,.84,1.15,1.8,2.7])*(1+.05*math.sin(t*9)+.55*av(t)),-.3,99.,front=lambda t: -.8+11.5*ein(t,tf,tf+.52,1.7),seed=2,nr=9,W=.72,vit=1.8,voir=degage(P,[(c,Ws)],.34,.62),penche=lambda t: np.array([5.5,-4.6,0])*av(t)**1.5)
    aspirations(P,[H[i][0]+[0,0,.40] for i in range(0,len(H),2)][:34],tuple(C),-.3,99.,1.15,(1.4,5.2),(.12,.40),seed=4); [__import__('vent').jet_brume(P,np.array([x_,y_,1.80])+(C-[x_,y_,0])*[.22,.22,0],np.array([x_,y_,1.6])+(C-[x_,y_,0])*[.74,.74,0],-.3,.32,.06,.44,None,70+k,1.35,vit=2.2,nom='sm%d'%k) for k,(x_,y_,_) in enumerate(LX[:6])]
    fx.braises(520,lambda r,t: (C[0]+r.uniform(-1.2,1.2),C[1]+r.uniform(-1.2,1.2),r.uniform(.4,5.)),lambda r,p,t: (r.uniform(-1.5,1.5)+7*av(t),r.uniform(-1.5,1.5)-6*av(t),r.uniform(1.,6.)),n,seed=6,size=(.014,.045),life=(.4,1.),t0=tf)
    fe=lambda t: ease(t,tf,tf+.5); froid(P,((lambda t: 260+2600*fe(t),'#ff7a28',tuple(C+[0,0,2.6]),1.0),(lambda t: 1500*ease(t,tf+.3,tf+.6),'#ff8a34',tuple(C+[0,0,7.]),1.6),(lambda t: 220*(1-fe(t)),'#a8c4ff',tuple(C+[0,0,4.5]),1.4),(90,'#7f9cf0',(4.5,-5.,3.6),1.),(lambda t: 60*fe(t),'#ffb868',(2.4,-3.8,.8),.6))); P._gf0=True; P.gf=lambda t: dict(flash=((1.,.80,.50),.35*max(0,1-abs(t-tr-.05)/.10))); finition(P,traits=((tr,D_,.30,dict(c=tuple(C+[0,0,2.4]))),),rads=((tr,tr+.2,.10),)); return P
VOLE_9=[pose(tx=-6,nx=-10,sR=140,oR=40,eR=30,sL=140,oL=40,eL=30),pose(tx=-4,nx=-14,sR=100,oR=60,eR=50,sL=100,oL=60,eL=50),pose(tx=-8,nx=-8,sR=160,oR=30,eR=20,sL=70,oL=60,eL=50)]
# ------------------------------------------------------------------ o32 : la vague, plus haute que les maisons
PRF=np.array([[1.9,0.],[.62,.15],[-.10,.34],[-.34,.56],[.02,.78],[.86,.945],[2.10,1.0],[3.35,.93],[4.05,.76]])        # profil : du pied à la langue qui retombe
def profil(u,c):
    """point (avance, hauteur) du profil pour u de 0 à 1 ; c : enroulement (0 = un mur, 1 = déferle)"""
    k=np.linspace(0,1,len(PRF)); f=np.interp(u,k,PRF[:,0]); z=np.interp(u,k,PRF[:,1]); s=ss_(.50,.95,u); f0=.10-.35*u; z0=.05+.95*u; return f*(1-s)+s*(f0*(1-c)+f*c),z*(1-s)+s*(z0*(1-c)+z*c)
def lisse(X,k=3):
    for _ in range(k): X=np.concatenate([X[:1],(X[:-2]+2*X[1:-1]+X[2:])/4,X[-1:]])
    return X
def vague(P,F,H,C,larg=15.,sens=1.,seed=0,nb=30,x0=0.,griffes=54,t0=-9.,fm=None):
    """une vague de feu : F(t) = position de son pied sur y, H(t) = hauteur, C(t) = enroulement ; elle avance vers +y si sens=1"""
    from fx import ruban_mat; mats_vent(); M('vagueB',ruban_mat,cols=('#2c0401','#a31402','#f43c03','#ff8a1c'),k=(.16,.60,1.30),scroll=6.0,thr=.20,soft=.22,scale=(1.5,.34),op=1.); M('vagueC',ruban_mat,cols=('#7a1002','#e63404','#ff6e10','#ffd884'),k=(.30,1.0,2.4),scroll=8.,thr=.46,soft=.16,scale=(1.8,.50),op=1.); r=np.random.default_rng(seed); u=np.linspace(0,1,40)
    def crete(x,t): return 1-.15*(x/larg)**2+.055*math.sin(x*.62+seed+t*1.3)+.040*math.sin(x*1.7+t*3.1)
    def pied(x,t): return -1.9*(x/larg)**2+.45*math.sin(x*.55+1+t*1.1)
    def courbe(x,t,dx=0.,av=0.,ex=0.):
        h=H(t)*crete(x,t); c=min(1.15,max(0,C(t)+.16*math.sin(x*.5+t*2.))); f,z=profil(u,c); k=h/9.; return np.stack([x0+x+dx*np.sin(u*3+t*2+x),F(t)+sens*(pied(x,t)+f*k+av*(1-.3*u)),z*h+ex*np.sin(u*9-t*12+x)],1)
    J=[[(-larg+2*larg*(j+.5)/n_+r.uniform(-.3,.3),r.uniform(0,40),r.uniform(.8,1.25)) for j in range(n_)] for n_ in (nb,nb-4,nb+6)]; G=[]
    for t in P.t:
        if t<t0: G.append(None); continue
        g=[]
        for q,(mat,W,av,he) in enumerate((('vagueB',2.6,0.,1.),('vagueC',1.5,.24,.85),('vagueC',.55,.44,1.15))):
            for (x,ph,kw) in J[q]:
                X=courbe(x,t,.25,av,.05 if q else 0.); X[:,0]+=(.0,.75,1.15)[q]*np.sin(u*(2.6+1.8*kw)+ph-t*3.2)*(.25+.75*u)+(.0,.22,.40)[q]*np.sin(u*9+ph*2-t*9); X=lisse(X,2); al=np.ones(40)*(1. if q==0 else .92); al=al*(1-ss_(.93,1.,u)) if q!=1 else al*(1-ss_(.86,1.,u)); b=fx.bande(X,(1.,0.,0.),2*larg/nb*W*kw/1.,mat,al,he*(.70+.55*u)); b.uv[:,1]+=ph; g.append(b)
        G.append(join(g))
    o=fx.par_image('vague%d'%seed,G); fx.mat_time(('vagueB','vagueC'),P.n)
    if fm is not None:                                                         # les griffes : des langues de feu au bout de la lèvre
        for j in range(griffes):
            x=-larg+2*larg*(j+.5)/griffes+r.uniform(-.2,.2); q=r.uniform(.70,1.0); sz=r.uniform(4.5,12.); ph=r.uniform(0,6.28); o=bl.obj('gri%d_%d'%(seed,j),fm); Ms=[]
            for t in P.t:
                X=courbe(x,t); i=int(q*39); p=X[i]; tg=X[min(39,i+1)]-X[max(0,i-2)]; tg=tg/max(1e-6,np.linalg.norm(tg)); a=math.degrees(math.atan2(-tg[1],tg[2])); k=H(t)/11.*sz*(1+.22*math.sin(t*17+ph)); Ms.append(T(*(p-tg*.02*k))@RX(a+9*math.sin(t*13+ph))@RY(12*math.sin(t*9+ph*2))@S(k*1.35,k*1.35,k))
            bl.A.mats(o,Ms)
    return lambda x,t,uu=1.: courbe(x,t)[int(uu*39)]
def o32(X):
    D_=X.dur; P=nuit(X,'noir',0,seed=5,pl=dict(rings=2)); n=P.n; P.transp=64; D=P.D; foule(D,0,None); feux_ville(P,k=1.5); D.gf.hide_render=True; A=groupe9(D,COURT,'cou',**CRI9); B=groupe9(D,COURT2,'cou2',**CRI9); F=lambda t: 7.+15.5*min(1.,t/1.15)+5.5*max(0.,t-1.15)/.25; H=lambda t: 5.5+11.5*ease(t,.0,.62)+1.5*t; C_=lambda t: .10+1.0*ease(t,.40,1.18); lv=vague2(P,F,H,C_,16.,1.,seed=1)
    cy=lambda t: 28.6+7.6*t; r=random.Random(6); L=[(.15,0.,1.02),(-1.35,-1.2,1.),(1.55,-1.0,.98),(-.55,-2.5,1.),(.95,-2.9,1.),(-2.05,-3.4,1.),(2.25,-3.3,1.),(-.05,-4.6,1.),(1.6,-5.2,1.)]
    for k,(x,dy,sz) in enumerate(L):
        oa=bl.obj('ca%d'%k,A[k]); ob=bl.obj('cb%d'%k,B[k]); Ma=[]; va=[]; ph=r.uniform(0,1)
        for t in P.t:
            y=22.4+dy+7.7*t; ce=max(0.,F(t)+1.6-y)/3.2; w=min(1.,ce); q=(t*4.6+ph)%1; b=abs(math.sin(math.pi*2*(t*4.6+ph)/1.)); Ma.append(T(x+.12*math.sin(t*9+k),y+1.4*w,.17*b*(1-w)+5.6*w**1.4)@RZ(180+10*math.sin(t*10+k)+80*w*(-1)**k)@RX(12+150*w)@RY(7*math.sin(t*14+k*2))@S(sz)); va.append(1. if q<.5 else 0.)
        bl.A.mats(oa,Ma); bl.A.mats(ob,Ma); bl.A.hide(oa,va); bl.A.hide(ob,[1-v for v in va])
    fx.braises(760,lambda r_,t: tuple(lv(r_.uniform(-9,9),max(0,t),r_.uniform(.75,1.))),lambda r_,p,t: (r_.uniform(-2,2),r_.uniform(5,14),r_.uniform(-2.,5.)),n,seed=6,size=(.03,.10),life=(.4,1.),t0=0.,grav=-3.)
    P.camk([(0,lambda t: (.55,cy(t),.85),lambda t: (.10,20.,2.6),58,5),(.55,lambda t: (.35,cy(t),.80),lambda t: (.0,20.,5.6),62,-2,'ez'),(1.15,lambda t: (.15,cy(t),.78),lambda t: (.0,22.,9.6),72,-5,'lin'),(D_,lambda t: (.0,cy(t),.80),lambda t: (.0,24.,11.6),78,-8,'lin')],fs=10.,dof=False,hand=1.6,secousses=((.05,1.2,1.2),(.62,1.6,1.),(1.15,2.6,.5)))
    fe=lambda t: ease(t,0,.6); froid(P,tuple((lambda t: 1900*(.35+.65*fe(t)),'#ff5a18',(lambda x: lambda t: (x,F(t)+4.6,H(t)*.50))(x),2.2) for x in (-5.5,0.,5.5))+((lambda t: 760*fe(t),'#ff7a28',lambda t: (0,F(t)+5.5,1.2),1.4),(lambda t: 90.,'#9db8ff',lambda t: (2.2,cy(t)-1.2,3.6),.8),(lambda t: 34+14*fe(t),'#ffc890',lambda t: (-1.4,cy(t)-1.2,1.0),.6))); P._gf0=True; P.gf=lambda t: dict(exp=1.-.20*ease(t,.42,1.12),flash=((1.,.86,.60),.55*ease(t,1.26,D_)),bl=.09); finition(P,traits=((.05,D_,.30,dict(c=lambda t: (0,F(t),3.4))),)); return P
# ------------------------------------------------------------------ o33 : neuf quilles, jusqu'à la lune
def o33(X):
    from combat1 import poussiere
    if 'pLune' not in mats.DEF: M('pLune',__import__('props').fumee_mat,teinte='#ffeccc',a=.80,p=1.3,emi=1.15,hz=False)
    D_=X.dur; ts=.40; Lp=np.array([0.,160.,112.]); Rl=35.; P=nuit(X,'noir',0,seed=5,pl=dict(rings=2,stand=False,sign=False,bunt=False)); n=P.n; P.transp=48; D=P.D; foule(D,0,None); feux_ville(P,k=1.4); D.gf.hide_render=True; D.gb.hide_render=True; cam0=np.array([0.,-13.4,1.5]); lune_mat('#fbeedd',1.35); lune(tuple(Lp),Rl,tuple(cam0)); r=random.Random(5)
    G=groupe9(D,VOLE_9,'peur',**CRI9); G2=groupe9(D,COURT,'cou',**CRI9); PL=[(1,0,0),(0,-1.25,-2.3),(2,1.25,-2.3),(3,-2.5,-4.6),(5,0.,-4.6),(6,2.5,-4.6),(7,-1.25,-6.9),(8,1.25,-6.9)]; boule=4            # G[4] = le Ventru, qui sert de boule
    ch=lambda t: np.array([0.,9.+17.*t,2.+34.*t-6*t*t]); Hq=ch(ts)+np.array([0,0,-2.2]); dl=(Lp-cam0)/np.linalg.norm(Lp-cam0); traj={}
    for k,(g,dx,dz) in enumerate(PL):
        th=2*math.pi*(k+.3)/8; v=np.array([math.cos(th)*r.uniform(6,11),r.uniform(2,8),math.sin(th)*r.uniform(5,9)+6]); ta=.88+.026*k; dq=np.array([math.cos(th),0,math.sin(th)])*Rl*r.uniform(.25,.72); but=Lp+dq-dl*math.sqrt(max(1.,Rl**2-np.linalg.norm(dq)**2))
        def p_(t,dx=dx,dz=dz,v=v,ta=ta,but=but):
            a=ch(min(t,ts))+np.array([dx*(1+.25*t),0,dz])
            if t<=ts: return a
            u=min(1.,(t-ts)/(ta-ts)); w=ein(t,ts+.10,ta,2.2) if t>ts+.10 else 0.; return (a+v*min(t-ts,.5)*1.4)*(1-w)+but*w
        traj[k]=(p_,ta,but,G[g] if k%2 else G2[g],1.)
    tb=.99; bt=Lp+np.array([0,0,-.2])*Rl-dl*Rl*.97; pb=lambda t: (np.array([0.,8.6,-7.])+(Hq-np.array([0.,8.6,-7.]))*(t/ts)**.9 if t<=ts else (Hq+np.array([0,14,16])*min(t-ts,.5))*(1-ein(t,ts+.08,tb,2.2))+bt*ein(t,ts+.08,tb,2.2)); traj[8]=(pb,tb,bt,G[boule],1.15); Gt=[]
    for k,(p_,ta,but,me,sz) in traj.items():
        ax=np.array([r.gauss(0,1) for _ in range(3)]); ax/=np.linalg.norm(ax); om=(r.uniform(300,520) if k<8 else 900); o=bl.obj('q%d'%k,me); bl.A.mats(o,[T(*p_(t))@(RZ(10*math.sin(t*7+k))@RX(-8+6*math.sin(t*16+k)) if t<ts and k<8 else RA(ax,om*(t if k==8 else t-ts)))@T(0,0,-1.25)@S(sz) for t in P.t]); bl.A.hide(o,[1. if t<ta else 0. for t in P.t]); poussiere(P,7,(lambda b: lambda r_,t: b+np.array([r_.uniform(-1.5,1.5),-2.,r_.uniform(-1.5,1.5)]))(but),lambda r_,p,t: np.array([r_.uniform(-14,14),-6.,r_.uniform(-14,14)]),ta,ta+.04,size=(2.2,4.6),life=(.3,.6),op=.9,seed=20+k,mat='pLune')
    for t in P.t:                                                              # traînées de feu
        g=[]
        for k,(p_,ta,_,_,_) in traj.items():
            if t>ta+.10: continue
            s_=np.linspace(max(-.02,t-.15),min(t,ta),18); X_=np.array([p_(q) for q in s_]); d=np.linalg.norm(X_-cam0,axis=1); al=np.linspace(0,1,18)**1.2*(1-ease(t,ta,ta+.10)); vw=X_-cam0; tg=np.gradient(X_,axis=0)+1e-6; sd=np.cross(tg,vw); sd/=np.maximum(1e-6,np.linalg.norm(sd,axis=1,keepdims=True)); b=fx.bande(X_,sd,np.maximum(1.0,d*.018)*(1.5 if k==8 else 1.),'ventF',al,1.2); b.uv[:,1]+=k*5; g.append(b)
        Gt.append(join(g) if g else None)
    mats_vent(); fx.par_image('train',Gt); geyser(P,(0,10.,-.5),(0,22.,36.),(1.7,2.3,3.0,3.9,5.0),-.4,.50,seed=5); etincelles(P,ts,tuple(Hq+[0,-2,0]),130,(0,-.4,.6),1.,(8.,30.),(.3,.8),seed=5,r=.045)
    souffle2(P,(0,10.,0.),(0,22.,34.),-.4,.62,2.0,5.2,5,2.6,seed=80,tours=.9,vit=1.6,mats_=('ventF','ventFD'),k=.9,nom='geyser'); fx.braises(520,lambda r_,t: (r_.uniform(-5,5),r_.uniform(9,14),r_.uniform(2,20)),lambda r_,p,t: (r_.uniform(-3,3),r_.uniform(0,6),r_.uniform(8,22)),n,seed=6,size=(.05,.14),life=(.5,1.1),t0=-.3)
    L=[l for l in allee(11,nx=5,ny=4,dx=.96,dy=1.0,trou=.0,y0=-11.4)]; L=[(x,y,180+r.uniform(-20,20),s_,k) for x,y,_,s_,k in L]; foule_env(P,L,crieurs(D),env0=False,te=lambda i: 99.,seed=6,nom='al',vie=2.2)
    P.camk([(0,tuple(cam0),lambda t: (0,30.,21.),58,-5),(ts,tuple(cam0+[0,0,.20]),lambda t: (0,30.,24.),58,0,'lin'),(ts+.30,tuple(cam0),lambda t: (0,30.,22.8),52,4,'ez'),(D_,tuple(cam0),lambda t: (0,30.,22.6),46,1,'ez')],fs=10.,dof=False,hand=1.1,secousses=((0.,2.,.4),(ts,2.2,.45))); eclat_etoile(P,ts,tuple(Hq+[0,-3,0]),7.,seed=4); anneau(P,ts+.01,tuple(Hq+[0,-2,0]),10.,.36,mat='feuR2',ep=.10); froid(P,((lambda t: 5000*(1-.6*ease(t,.4,1.)),'#ff9a3c',(0,13,8),3.),(lambda t: 420.,'#ffb458',(0,-9.,4.2),1.5),(300,'#a8c0ff',(6,-18,9),2.))); P._gf0=True; P.gf=lambda t: dict(flash=((1.,.80,.50),.8*(1-ease(t,0.,.10))+.45*max(0,1-abs(t-ts-.02)/.06)),bl=.09); finition(P,traits=((0.,D_,.24,dict(c=tuple(Lp))),),rads=((ts,ts+.14,.07),)); return P

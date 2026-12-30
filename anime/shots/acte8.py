"""Partie 4, la ville se retourne : le mot chuchoté, les rues qui s'éteignent, la cire chaude, « Bonsoir. », « Maintenant ! »"""
from acte7 import *
from ruelle import *
from combat5 import suie_deux
from vent import souffle2,rafale
from creperie import table_c,chaise_c,assiette
import ruelle
from acte1 import SP,W_,H_
from acte5 import avec
def vide_(X,pre='nuit'):
    """un plan sans décor (la façade est posée ensuite)"""
    P=Plan(X.nom,X.dur,pre,W=W_,H=H_,spp=SP); P.D=Decor(); P.D.fm=bl.mesh('flame',flame_mesh()); P.D.pf=[]; P.D.toits=[]; P.D.ft=[]; P.blur=True; return P
def voisin(nom,graine,e=5.,n=1,seed=0,**over):
    """un habitant complet, avec sa bougie allumée et sa lumière"""
    c=Char(nom,lambda q: habitant(q,graine,**over)); head_candle(c,None,True,seed=seed); c.ex['lb']=lum_bougie(c,e,n=n,seed=seed); return c
def eteint_lb(P,c,t0,d=.12,e=5.,retour=None,k=3.): fx.lumiere(c.ex['lb'],[e*(1-ease(t,t0,t0+d))+(0. if retour is None else k*e*ease(t,retour,retour+.08)) for t in P.t])
# ------------------------------------------------------------------ o17 : « On s'est passé le mot. À l'envers, une bougie, ça s'éteint pas. »
RUE=((95,0),(80,1),(89,2),(69,3),(63,4),(97,5))
def buste(me,z=.50):
    """le même habitant, coupé juste sous l'appui de la fenêtre (sinon ses jambes dépassent de la façade)"""
    nm=me.name+'_b'
    if nm in bpy.data.meshes: return bpy.data.meshes[nm]
    import bmesh; m2=me.copy(); m2.name=nm; b=bmesh.new(); b.from_mesh(m2); bmesh.ops.delete(b,geom=[v for v in b.verts if v.co.z<z],context='VERTS'); b.to_mesh(m2); b.free(); return m2
def o17(X):
    t0=X.w('g05'); te=X.w('g05','envers'); tp=X.w('g05',end=True); D_=X.dur; P=vide_(X); n=P.n; P.transp=24; bas,haut=ruelle.ruelle(P,8,0.); lien=(te-.10-.06)/4.; tk=[.06+lien*k for k in range(5)]; V=[]
    # M : les bougies restent dehors, devant le linteau, même quand on se redresse dans la fenêtre
    tf=[max(tk[k]+.62,te+.10+.20*(4-k)) if k<5 else te+.02 for k in range(6)]                       # l'instant où chacun retourne sa bougie : la vague part du bout et revient
    for k,(g,s) in enumerate(RUE):
        c=voisin('v%d'%k,g,e=9.,n=n,seed=s); [c.ob[j].__setattr__('hide_render',True) for j in ('legR','legL','shinR','shinL','footR','footL') if j in c.ob]; x,z=bas[k]; q=lambda **a: pose(**{**dict(x=x,y=-.04,z=z-.50),**a}); K=[(0,q(yaw=4,tx=14,nx=4,nz=-6 if k else 0,sR=24,oR=14,eR=70,sL=24,oL=14,eL=70))]
        if k: a=tk[k-1]; K+=[(a-.10,q(x=x-.14,yaw=-14,tx=16,ty=-15,nx=0,nz=16,ny=-8,sR=26,oR=20,eR=80,sL=20,oL=14,eL=70),.18,'back')]          # tend l'oreille
        if k<5: a=tk[k]; K+=[(a-.05,q(x=x+.20,yaw=54,tx=20,ty=13,nx=-2,nz=14,sR=10,oR=16,eR=50,sL=96,oL=12,eL=98),.15,'back'),(a+lien*.9,q(yaw=6,tx=10,nx=0,nz=-4,sR=20,oR=14,eR=70,sL=20,oL=14,eL=70),.22,'back')]
        K+=[(tf[k]-.10,q(yaw=2,tx=4,nx=-16,nz=3,hz=-.03,sR=20,oR=14,eR=60,sL=20,oL=14,eL=60),.12,'back'),(tf[k]+.24,q(yaw=2,tx=12,nx=6,nz=-5,sR=40,oR=6,eR=116,sL=40,oL=6,eL=116),.2,'back')]; K=sorted(K,key=lambda e: e[0]); Ps=suite(c,n,K,seed=k+2,vie=.8); Ws=anime(c,Ps,M=lambda i,m: T(0,min(0.,-.30-m[1,3]),0)@m); flip_bougie(P,c,tf[k],.15,halo=15.); eteint_lb(P,c,tf[k],e=9.)
        chu=[(a_,dict(mouth='o' if j%2 else 'open',mo=.30 if j%2 else .45,mw=.07 if j%2 else .13)) for j,a_ in enumerate(np.arange(tk[k]+.02,tk[k]+lien*.86,.075))] if k<5 else []
        cl=([(tk[k-1]-.05,dict(gx=-.7,mouth='line',mw=.10,brow=.04)),(tk[k-1]+lien*.55,dict(openL=1.25,openR=1.25,brow=.16,ba=-12,mouth='o',mo=.25,mw=.08,gx=-.2))] if k else [])+([(tk[k]-.05,dict(gx=.55,openL=1.05,openR=1.05,brow=.05,ba=4))]+chu+[(tk[k]+lien*.9,dict(mouth='smile',sm=.7,mw=.18,gx=0.))] if k<5 else [])+[(tf[k]-.08,dict(gy=.6,gx=0.,openL=1.15,openR=1.15,mouth='line',mw=.10)),(tf[k]+.22,dict(gy=0.,openL=.9,openR=.9,mouth='smile',sm=.9,mw=.18,ba=8,brow=.02))]
        P.face(c,visage(dict(mouth='line',mw=.12,openL=1.,openR=1.),None,(),tuple(sorted(cl,key=lambda e: e[0])))); V.append(Ws)
    # les gens des fenêtres du haut suivent le mouvement
    G=avec([dict(sR=30,oR=14,eR=80,sL=30,oL=14,eL=80,tx=18,nx=8,nz=10*(-1)**k,ty=8*(-1)**k) for k in range(5)],lambda: creperie.gens(P.D,face=lambda k: dict(mouth='smile' if k%2 else 'o',sm=.7,mo=.2,mw=.12,openL=1.05,openR=1.05,gx=.4*(-1)**k,gy=-.3),cle='hautr')); L=[(x+.02*(-1)**k,-.02,6*(-1)**k,1.,k+1) for k,(x,z) in enumerate(haut)]; zs=[z-.50 for _,z in haut]
    for i,(x,y,cap,sz,m) in enumerate(L):
        a,tp_=G[m%len(G)]; b=bl.obj('hr%d'%i,buste(a,.52)); t1=te+.66+.16*abs(4-i); of=lambda t,t1=t1: T(0,-.05*math.sin(math.pi*np.clip((t-t1-.12)/.32,0,1)),.055*math.sin(math.pi*np.clip((t-t1-.12)/.32,0,1))); bl.A.mats(b,[of(t)@T(x,y,zs[i])@RZ(cap+3*fx.noise1(t*.9,i))@RX(-7*math.sin(math.pi*np.clip((t-t1-.12)/.32,0,1))) for t in P.t]); hd_=np.asarray(tp_)+[x,y,zs[i]+.11]; h=bl.obj('hrh%d'%i,bl.mesh('cbh',holder(.052))); bl.A.mats(h,[of(t)@T(*hd_) for t in P.t]); cd=bl.obj('hrc%d'%i,bl.mesh('cbo%d'%(i%4),candle(.30,.052,i%4))); Kk=T(0,0,.162); bl.A.mats(cd,[of(t)@T(*hd_)@T(0,0,.12*math.sin(math.pi*min(1,max(0,(t-t1)/.15))))@Kk@RY(180*ease(t,t1,t1+.15))@np.linalg.inv(Kk) for t in P.t]); fl=bl.obj('hrf%d'%i,P.D.fm); fx.flicker(fl,n,T(*(hd_+[0,0,.312]))@S(1.15),seed=i,size=[max(1e-3,1-ease(t,t1+.05,t1+.12)) for t in P.t]); lu=bl.obj('hrl%d'%i,bl.mesh('lueurE',lueur_m())); bl.A.mats(lu,[of(t)@T(*hd_)@S(max(1e-3,1.15*ease(t,t1+.08,t1+.16))) for t in P.t])
        if 1<=i<=6: ll=bl.light('POINT','llh%d'%i,1.,hx('#ff9a48'),M=T(*(hd_+[0,-.16,-.02])),shadow_soft_size=.05); fx.lumiere(ll,[13.*ease(t,t1+.08,t1+.18)*(1+.12*fx.noise1(t*9,i)) for t in P.t])
    pa=ruelle.PAS; xc=lambda t: pa*(.5+sum(1 for k in range(1,5) if t>tk[k]-.07)) if t<tk[4]+lien*.80 else pa*2.9; XC=fx.spring(np.array([[xc(t)] for t in P.t]),4.2,1.) if True else None ; xx=lambda t: float(np.interp(t,P.t,XC[:,0])); zc=lambda t: 3.72
    tr1=min(te+1.55,D_-.42)                                                                    # « à l'envers » : la caméra fait un demi-tour, toute la rue se retrouve tête en bas
    P.camk([(0,lambda t: (xx(t)-.30,-4.05,3.45),lambda t: (xx(t)+.02,0,zc(t)+.12),49,-4),(tk[4]+lien*.6,lambda t: (xx(t)-.10,-4.05,3.55),lambda t: (xx(t)+.02,0,zc(t)+.12),49,3,'lin'),(tr1,lambda t: (xx(t)+.25,-7.25,4.30),lambda t: (xx(t)+.10,0,zc(t)+1.22),53,184,'ez'),(D_,lambda t: (xx(t)+.10,-7.55,4.60),lambda t: (xx(t)+.10,0,zc(t)+1.30),53,177,'lin')],foc=lambda t: (xx(t),-.35,3.7),fs=5.,hand=.5)
    large=lambda t: ease(t,te+.05,te+.55); froid(P,((lambda t: 165.+330.*large(t),'#93aefc',lambda t: (xx(t)-2.6,-3.6-1.2*large(t),6.4+.8*large(t)),.7),(lambda t: 46.+150.*large(t),'#8fa8f4',lambda t: (xx(t)+2.6,-2.6-1.6*large(t),2.0+1.2*large(t)),.5),(lambda t: 46.+70.*large(t),'#ffd6b0',lambda t: (xx(t)-.5,-2.7-1.4*large(t),zc(t)+.55+.7*large(t)),.5))); finition(P); return P
# ------------------------------------------------------------------ o18 / o19 : le monsieur du bout de la rue a mal compris
MR=dict(fem=False,skirt=False,hair='court',hairc='noir',hat='melon',hatc='noir',top='creme',vest='gilet',vestc='rouge',glasses=True,moust=True,beard=False)
def terrasse(X,retourne_=None):
    P=nuit(X,'nuit',0,seed=4,pl=dict(rings=2,stand=False,sign=False)); n=P.n; mats_nec(P); D=P.D; foule(D,0,None); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(('caisse','tonneau'))]
    ch=bl.mesh('chaiseT',cache('cr_chaise',chaise_c)); return P,ch
def mats_nec(P): creperie.mats_creperie()
def o18(X):
    t0=X.w('y09'); te=X.w('y09',end=True); D_=X.dur; P,ch=terrasse(X); n=P.n; P.transp=24; x0,y0=.24,.10; bl.obj('chT',ch,M=T(x0,y0+.24,0)@RZ(180)); bl.obj('taT',bl.mesh('taT',cache('cr_table1',lambda: table_c(1))),M=T(.12,-.62,0)@RZ(40))
    m=voisin('mons',62,e=5.,n=n,seed=3,**MR); q=lambda **k: pose(**{**dict(x=x0,y=y0,z=-.06,yaw=-6,gR=84,kR=84,gL=84,kL=84),**k}); Pm=suite(m,n,[(0,q(tx=2,nx=2,nz=10,sR=56,oR=16,eR=60,sL=56,oL=16,eL=60)),(t0+.10,q(tx=-2,nx=-2,nz=16,ny=-6,sR=56,oR=16,eR=60,sL=56,oL=16,eL=60),.25,'back'),(te-.10,q(tx=8,nx=12,nz=0,sR=60,oR=20,eR=52,sL=60,oL=20,eL=52),.12,'back'),(te+.08,q(tx=-4,nx=-12,nz=0,hz=.02,sR=60,oR=20,eR=52,sL=60,oL=20,eL=52),.14,'back')],seed=4,vie=.6); Wm=anime(m,Pm)
    P.face(m,visage(dict(mouth='line',mw=.12,openL=1.,openR=1.,ba=0),None,(t0+.30,),((t0-.05,dict(gx=-.7,brow=.05)),(t0+.62,dict(gx=-.3,openL=1.2,openR=1.2,brow=.14,ba=-10)),(te-.05,dict(gx=0.,openL=1.,openR=1.,ba=16,brow=-.03,mouth='line',mw=.14)))))
    y_=Char('yvon',yvon); head_candle(y_,None,True,seed=5); lum_bougie(y_,5.,n=n,seed=5); Q=lambda **k: pose(**{**dict(x=-.62,y=.30,yaw=46),**k}); Py=suite(y_,n,[(0,Q(tx=14,nx=4,nz=0,sR=80,oR=20,eR=70,sL=14,oL=20,eL=40)),(t0-.06,Q(x=-.50,y=.60,yaw=60,tx=24,nx=0,nz=-14,ty=2,sR=10,oR=16,eR=40,sL=104,oL=2,eL=96),.22,'back'),(te+.05,Q(x=-.62,y=.44,tx=8,nx=2,nz=-26,sR=10,oR=16,eR=50,sL=30,oL=20,eL=60),.2,'back')],seed=8,vie=.7); Wy=anime(y_,au_sol(y_,Py),soft_=('mous','jaw'),souple=.5); P.face(y_,visage(dict(mouth='line',mw=.12,openL=.9,openR=.9,gx=.4,ba=6),Voix(X.mots('y09')),(),((te+.05,dict(gx=.0,openL=1.05,openR=1.05,mouth='smile',sm=.6)),)))
    hm=P.pts(Wm,'head',(0,0,.2),2.); P.camk([(0,(.52,-2.75,1.10),lambda t: hm(t)+[-.26,0,.12],47,5),(t0+.2,(.30,-2.45,1.18),lambda t: hm(t)+[-.25,0,.12],46,1,'ez'),(te,(.24,-2.25,1.16),lambda t: hm(t)+[-.17,0,.10],45,-2,'lin'),(D_,(.24,-1.95,1.12),lambda t: hm(t)+[-.08,0,.08],44,-3,'ez')],foc=lambda t: hm(t)+[0,-.22,0],fs=2.8,hand=.45); froid(P,((60,'#93aefc',(2.0,-1.6,3.2),.5),(24,'#ffb868',(-1.6,-1.8,1.5),.4),(80,'#7f9cf0',(-1.4,2.2,3.0),.5))); finition(P); return P
def o19(X):
    from combat1 import poussiere
    D_=X.dur; tj=.16; tv=tj+.40; P,ch=terrasse(X); n=P.n; P.transp=32; x0,y0=.10,.34; m=voisin('mons',62,e=5.,n=n,seed=3,**MR); q=lambda **k: pose(**{**dict(x=x0,y=y0,yaw=0),**k})
    Pm=suite(m,n,[(0,q(tx=30,nx=-14,hz=-.12,gR=30,kR=56,gL=26,kL=52,sR=52,oR=20,eR=30,sL=52,oL=20,eL=30)),(tj,q(tx=-10,nx=-14,hz=.05,sR=152,oR=18,eR=16,sL=152,oL=18,eL=16,gR=-10,gL=8),.13,'out'),(tv+.22,q(tx=-4,nx=-10,hz=.0,sR=-24,oR=44,eR=84,sL=-24,oL=44,eL=84),.2,'back')],seed=4,vie=.5); Wm=anime(m,au_sol(m,Pm)); P.face(m,visage(dict(mouth='teeth',mo=.5,mw=.2,ba=20,brow=-.05,openL=1.,openR=1.),None,(),((tj+.05,dict(mouth='open',mo=.9,mw=.24)),(tv+.18,dict(mouth='smile',sm=1.,mw=.24,ba=10,brow=.05,openL=.75,openR=.75)))))
    ta=bl.mesh('taT0',cache('cr_table1n',lambda: table_c(1,False))); o=bl.obj('taT',ta); u=lambda t: ease(t,tj-.02,tv)*.35+.65*np.clip((t-tj+.02)/(tv-tj+.02),0,1); Z=lambda t: .38+1.35*4*u(t)*(1-u(t))*.62; bl.A.mats(o,[T(x0,y0-.72-.62*u(t),Z(t)+(.05*abs(math.sin((t-tv)*18))*math.exp(-(t-tv)*9) if t>tv else 0))@RX(180*ease(t,tj-.02,tv)+ (5*math.sin((t-tv)*26)*math.exp(-(t-tv)*8) if t>tv else 0))@T(0,0,-.38) for t in P.t])
    objs=[assiette(1,.14).rx(-90),assiette(2,.11).rx(-90),lathe([(0,0),(.035,0,.005),(.062,.03,.02),(.076,.075,.003),(.070,.076,.003),(.055,.034,.02),(0,.014)],26,'faience'),crepe_geo(.13,7,28),crepe_geo(.12,7,28),lathe([(0,0),(.05,0,.01),(.055,.12,.02),(.03,.17,.01),(.034,.22,.005),(0,.22)],24,'bouteille'),box(.02,.17,.008,.003,1,'alu'),box(.02,.17,.008,.003,1,'alu')]; r=random.Random(4)
    for k,g in enumerate(objs):
        o=bl.obj('vol%d'%k,bl.mesh('volT%d'%k,g)); p0=np.array([x0+r.uniform(-.30,.30),y0-.72+r.uniform(-.25,.2),.80]); v=np.array([r.uniform(-1.6,1.6),r.uniform(-1.5,.4),r.uniform(3.2,4.9)]); v[0]={3:1.55,4:-1.75}.get(k,v[0]); ax=np.array([r.gauss(0,1) for _ in range(3)]); ax/=np.linalg.norm(ax); w=r.uniform(300,800); f=lambda t: max(0,t-tj); bl.A.mats(o,[T(*(p0+v*f(t)+[0,0,-4.6*f(t)**2]))@RA(ax,w*f(t)) if (p0+v*f(t))[2]-4.6*f(t)**2>.03 else T(0,0,-5) for t in P.t])
    poussiere(P,12,lambda r,t: np.array([x0+r.uniform(-.5,.5),y0-1.3+r.uniform(-.3,.3),.06]),lambda r,p,t: np.array([r.uniform(-1.8,1.8),r.uniform(-1.4,.4),r.uniform(.2,.9)]),tv,tv+.06,size=(.14,.30),life=(.4,.8),op=.5,seed=5,col='#c8b8a8')
    y_=Char('yvon',yvon); head_candle(y_,None,True,seed=5); lum_bougie(y_,5.,n=n,seed=5); Q=lambda **k: pose(**{**dict(x=-.98,y=.62,yaw=16),**k}); Py=suite(y_,n,[(0,Q(tx=4,nx=0,nz=-20,sR=14,oR=20,eR=50,sL=30,oL=20,eL=60)),(tj+.06,Q(tx=-10,nx=-8,nz=-10,hz=-.03,sR=110,oR=40,eR=60,sL=110,oL=40,eL=60),.12,'out'),(tv+.18,Q(tx=10,nx=22,nz=6,sR=10,oR=18,eR=30,sL=10,oL=18,eL=30),.25,'back')],seed=8,vie=.5); anime(y_,au_sol(y_,Py),soft_=('mous','jaw'),souple=.5); P.face(y_,visage(dict(openL=1.,openR=1.,gx=.5),None,(),((tj+.05,dict(openL=1.35,openR=1.35,brow=.16,ba=-14)),(tv+.18,dict(openL=0.,openR=0.,ba=-6,brow=.02)))))
    P.camk([(0,(.40,-3.7,.52),(-.12,.2,1.10),52,-6),(tj+.10,(.30,-4.3,.46),(-.16,.2,1.45),55,-2,'back'),(D_,(.16,-4.0,.50),(-.16,.2,1.28),53,3,'ez')],foc=lambda t: (x0,y0-.2,1.1),fs=4.5,hand=.5,secousses=((tv,1.6,.3),)); froid(P,((130,'#a4bafc',(2.2,-2.2,3.4),.5),(76,'#ffc080',(-1.9,-1.9,1.5),.4),(80,'#7f9cf0',(-1.4,2.6,3.0),.5))); finition(P); return P
# ------------------------------------------------------------------ o20 : la ville s'éteint, rue par rue. La grande bougie aussi se retourne
def o20(X):
    r0=random.Random(3); pts=[]
    def z(r):
        for _ in range(80):
            x,y=(r.uniform(-9,9),r.uniform(-9,10)) if r.random()<.62 else (r.uniform(-2.7,2.7),r.uniform(11,46))
            if all(math.hypot(x-a,y-b)>1.0 for a,b in pts): break
        pts.append((x,y)); return x,y,r.uniform(-60,60)+180*(r.random()<.5)
    D_=X.dur; P=nuit(X,'noir',0,seed=2,pl=dict(rings=2)); D=P.D; n=P.n; foule(D,0,None); t0,t1=.10,.86; Yb=[90,38,24,13,5.,-1.5,-14]; tt=[t1-.06]+[t1+.17*k for k in range(1,7)]; seuil=lambda t: Yb[0] if t<tt[0] else float(np.interp(t,[a+b for a in tt for b in (0,.045)],[v for a,b in zip(Yb,Yb[1:]+[-40]) for v in (a,b)])); tk=lambda y: next((a for a,b in zip(tt,Yb[1:]+[-40]) if y>b),tt[-1])
    # la grande bougie bascule d'un bloc : clonk
    C=np.array([0,66,-1.+21.6]); u=lambda t: 180*(ein(t,t0,t0+.40,2.2)*.62+.38*ease(t,t0+.36,t1-.12))+(3.5*math.exp(-(t-t1+.12)*6)*math.sin((t-t1+.12)*24) if t>t1-.12 else 0.); R_=lambda t: T(*C)@RY(u(t))@T(*-C); bl.A.mats(D.gb,[R_(t)@T(0,66,-1) for t in P.t]); D.gf.hide_render=True; g=fx.flamme_heros('gf',n,9.4,2.15,None,T(0,0,0),seed=2,speed=.55,size=[1.]*n)[0]; bl.A.mats(g,[T(*(R_(t)@np.array([.3,66,44.4,1.]))[:3])@RY(u(t)*.35)@S(max(1e-3,1-ease(t,t1-.22,t1-.10))) for t in P.t])
    for k,(o,p,q) in enumerate(D.ft): t_=tk(p[1]); fx.flicker(o,n,T(*p)@S(q),seed=k,size=[max(0.,1+.5*math.exp(-((t-t_+.03)/.035)**2)-ease(t,t_,t_+.09)) for t in P.t])
    G=muets(D); L=[]; [L.append((*z(r0),1.,k)) for k in range(84)]; foule_env(P,L,G,te=lambda i: tk(L[i][1])-.06+.05*r0.random(),seed=4,nom='vl'); eteint_monde(P,seuil,doux=2.5)
    pf=lambda t: (R_(t)@np.array([.3,64,44.4,1.]))[:3]; froid(P,((lambda t: 2600*(1-ease(t,t1-.24,t1-.08)),'#ffa24a',lambda t: tuple(pf(t)+[0,-6,-4]),3.),(lambda t: 240*(seuil(t)>4),'#ffac5a',(0,3,5.),1.),(120,'#6f92ea',(0,-6,7),1.5)))
    P.camk([(0,(.6,-10.6,10.2),(0,17,7.4),61,-3),(tt[-1],(-.2,-12.6,9.0),(0,12,4.6),62,2,'lin'),(D_,(-.1,-11.6,7.8),(0,11,3.9),61,1,'out')],fs=9.,hand=0.,secousses=((t1-.12,1.5,.35),*[(a,.34,.12) for a in tt[1:]]),dof=False); return P
def allee(seed=5,nx=5,ny=9,dx=.92,dy=1.02,trou=.62,y0=-1.6):
    """foule serrée en quinconce autour d'une allée où passe la caméra"""
    r=random.Random(seed); L=[]
    for j in range(ny):
        for i in range(-nx,nx+1):
            x=i*dx+(.46 if j%2 else 0)+r.uniform(-.09,.09); y=y0+j*dy+r.uniform(-.10,.10)
            if abs(x)<trou: continue
            L.append((x,y,r.uniform(-26,26)-14*np.sign(x)*-1,r.uniform(.94,1.05),r.randrange(10)))
    return L
# ------------------------------------------------------------------ o21 : « Mille personnes, de la cire chaude sur la tête. »  la caméra passe devant une rangée de visages ; à chacun sa goutte
RANG=(dict(graine=11,skin='skin1',fem=True,hair='nattes',hairc='blond',hat='foulard',hatc='rouille',top='creme',vest='chale',vestc='bleu',skirt=True,botc='prune',glasses=False,beard=False,h=1.0,w=1.0),
      dict(graine=12,skin='skin3',fem=False,hair='court',hairc='noir',hat='casquette',hatc='gris',top='blanc',vest='gilet',vestc='rouge',skirt=False,botc='noir',glasses=False,beard=False,moust=True,h=1.05,w=1.06),
      dict(graine=14,skin='skin2',fem=False,hair='boucles',hairc='roux',hat=None,top='sauge',vest='gilet',vestc='foret',skirt=False,botc='brun',glasses=False,beard=False,moust=False,h=.95,w=1.0),
      dict(mamie=True))
def o21(X):
    """« Mille personnes » : la foule aux bougies retournées ; puis quatre visages, un arrêt sur chacun : la goutte tombe, personne ne crie ; la mamie, elle, a mis une assiette"""
    t0=X.w('g06'); tc=X.w('g06','cire'); D_=X.dur; P=nuit(X,'noir',0,seed=5,pl=dict(rings=2,stand=False,sign=False)); n=P.n; P.transp=40; foule(P.D,0,None); ville_eteinte(P.D); A=muets(P.D); r=random.Random(2); import creperie as cr_; cr_.mats_creperie()
    L=[]
    for j in range(15):
        for i in range(-7,8): x=i*.76+(.38 if j%2 else 0)+r.uniform(-.06,.06); L.append((x,1.08+j*.92+r.uniform(-.06,.06),r.uniform(-16,16)-5*x,r.uniform(.94,1.04),r.randrange(10)))
    L=[l for l in L if not(l[1]>12.6 and abs(l[0])>4.2)]; pr=sorted(range(len(L)),key=lambda i: L[i][1]+abs(L[i][0])*.25)[:10]; foule_env(P,L,A,env0=True,seed=6,lum=pr,halo=2.6,nom='al')
    m=4; XK=(-1.26,-.42,.42,1.26); T0=tc-.42; der=min(.66,(D_-T0)*.36); pas_=(D_-T0-der)/(m-1); tr_=min(.14,pas_*.34); ar=[T0+k*pas_+(tr_ if k else 0.) for k in range(m)]                     # ar : la caméra se pose sur le visage k
    tk=[a-.02 for a in ar[:-1]]+[ar[-1]+.08]; bas=dict(sR=8,oR=12,eR=20,sL=8,oL=12,eL=20); H=[]
    for k,(xk,ov) in enumerate(zip(XK,RANG)):
        ov=dict(ov); t1=tk[k]; vieille=ov.pop('mamie',False); g=ov.pop('graine',0); ph=.05*(k%2)
        c=Char('rg%d'%k,mamie if vieille else (lambda q,g=g,ov=ov: habitant(q,g,**ov))); head_candle(c,None,True,seed=k+2,gap=.24 if vieille else .14); q=lambda xk=xk,k=k,ph=ph,**a: pose(**{**dict(x=xk,y=ph,yaw=-5*xk),**a})
        fin=[dict(tx=9,nx=8,hz=-.05,sR=40,oR=4,eR=112,sL=40,oL=4,eL=112),dict(tx=-5,nx=-6,hz=.03,sR=-8,oR=8,eR=8,sL=-8,oL=8,eL=8),dict(tx=9,nx=6,hz=-.04,ikR=(-.10,-.335,.58),elR=(-.95,.3,-.2),ikL=(.10,-.335,.58),elL=(.95,.3,-.2)),dict(tx=2,nx=-1,nz=12,ny=7,sR=16,oR=22,eR=62,sL=16,oL=22,eL=62)][k]
        Ps=suite(c,n,[(0,q(tx=2,nx=-6,nz=-10+6*(k%3),**bas)),(t1-.42,q(tx=0,nx=-14,nz=0,**bas),.16,'back'),(t1-.01,q(tx=-6,nx=-12,hz=.0 if vieille else .05,**(bas if k!=2 else dict(sR=20,oR=30,eR=60,sL=20,oL=30,eL=60))),.05,'out'),(t1+.09,q(**fin),.11,'back')],seed=k+4,vie=.7)
        for p,t in zip(Ps,P.t):
            s_=max(0,t-t1-.02)
            if t<=t1+.02 or vieille: continue
            if k==1: p['x']+=.006*math.sin(s_*62); p['nz']=p.get('nz',0)+1.8*math.sin(s_*58)
            else: p['nz']=p.get('nz',0)+5*math.sin(s_*44)*(1-math.exp(-s_*8)); p['x']+=.008*math.sin(s_*50)
        Ws=anime(c,au_sol(c,Ps)); H.append(Ws); flip_bougie(P,c,-1.,.1,halo=8.); c.ex['flam'].hide_render=True
        ap=[dict(mouth='wavy',mw=.22,openL=0.,openR=0.,ba=16,brow=.04,blush=1.8,tear=1.6),dict(mouth='teeth',mo=.42,mw=.27,openL=1.25,openR=.30,ba=-4,brow=.10,sweat=1.4),dict(mouth='line',mw=.1,openL=1.45,openR=1.45,pupil=.30,ba=-18,brow=.22,tear=1.5,sweat=1.),dict(mouth='smile',sm=1.2,mw=.22,happy=1.,blush=.9)][k]
        P.face(c,visage(dict(mouth='line',mw=.12,openL=1.,openR=1.,gx=.3*(-1)**k),None,(),((t1-.42,dict(gy=.75,gx=0.,brow=.10,ba=-10,openL=1.1,openR=1.1)),(t1-.01,dict(gy=.75,openL=1.1,openR=1.1) if vieille else dict(openL=1.45,openR=1.45,pupil=.30,mouth='o',mo=.12,mw=.05,brow=.22,ba=-16,gy=0.)),(t1+(.14 if vieille else .10),dict(gy=0.,**ap)))))
        hm=[w['head'] for w in Ws]; b0=lambda t,c=c: c.Mb[min(n-1,max(0,int(round(t*FPS))))][:3,3]
        if vieille:                                                                          # la mamie a tout prévu : une assiette sur le chignon
            ci=cime(c); top=ci[2]-.012; o=bl.obj('assM',bl.mesh('assM',assiette(1,.17).rx(-90))); bl.A.mats(o,[m_@T(ci[0],ci[1]*.75,top)@RX(-5+(7*math.sin((t-t1)*34)*math.exp(-(t-t1)*8) if t>t1 else 0)) for m_,t in zip(hm,P.t)]); cr=lambda t,hm=hm,top=top,ci=ci: (hm[min(n-1,max(0,int(round(t*FPS))))]@np.array([ci[0],ci[1]*.75,top+.028,1.]))[:3]
        else: top=sommet(c,0.,-.03); cr=lambda t,hm=hm,top=top: (hm[min(n-1,max(0,int(round(t*FPS))))]@np.array([.0,-.03,top-.004,1.]))[:3]
        o=bl.obj('gr%d'%k,bl.mesh('gouttE',goutte_m())); Ms=[]
        for t in P.t: gg=ease(t,t1-.62,t1-.20); f=ein(t,t1-.13,t1,2); a,b=np.asarray(b0(t))+[0,-.03,-.025],cr(t)+[0,-.005,.008]; e=ease(t,t1,t1+.06); w=1. if vieille else 1-ease(t,t1+.03,t1+.08); Ms.append(T(*(a+(b-a)*f))@S(max(1e-3,1.9*gg*(1+1.5*e)*w),max(1e-3,1.9*gg*(1+1.5*e)*w),max(1e-3,1.9*gg*(1-.78*e)*w)))
        bl.A.mats(o,Ms); flaque(P,c,Ws,t1+.015,C=(0.,-.03),R=.062,langues=4,seed=k,ep=.011) if not vieille else None; fumette(P,lambda t,cr=cr: cr(t)+[0,0,.03],t1+.12,seed=k+5,n=4) if not vieille else None; etincelles(P,t1,tuple(cr(t1)),12,(0,0,1.),1.,(.4,1.3),(.2,.4),seed=3+k,r=.004,nom='eg%d'%k)
    hc=lambda k,t: H[k][min(n-1,max(0,int(round(t*FPS))))]['head'][:3,3]; Z=[float(np.mean([hc(k,t)[2] for t in P.t]))+.25 for k in range(m)]; K=[(0,(-2.3,-3.3,3.05),(.35,3.2,1.25),52,-7),(T0-.30,(-1.9,-3.0,2.75),(-.10,2.2,1.30),51,-5,'lin')]
    for k in range(m):
        s_=(-1)**k; K+=[(ar[k],(XK[k]+.16*s_,-1.86,Z[k]+.02),(XK[k]+.01*s_,0,Z[k]+.045),43,2.5*s_,'ez' if k==0 else 'back'),((ar[k+1]-tr_) if k<m-1 else D_,(XK[k]+.09*s_,-1.74,Z[k]-.02),(XK[k]+.01*s_,0,Z[k]+.040),43,3.5*s_,'lin')]
    P.camk(K,foc=lambda t: (XK[0],-.15,1.35) if t>T0-.15 else (0,1.6,1.3),fs=3.4,hand=.5,secousses=tuple((t1,.40,.14) for t1 in tk)); xc=lambda t: float(np.interp(t,[T0-.3]+[z for k in range(m) for z in (ar[k],(ar[k+1]-tr_) if k<m-1 else D_)],[XK[0]]+[XK[k] for k in range(m) for _ in (0,1)]))
    froid(P,((lambda t: 46.,'#a9bcf8',lambda t: (xc(t)+.95,-1.8,2.30),.45),(110,'#6f92ea',(-3.4,1.6,4.2),.8),(110,'#6f92ea',(3.4,3.0,4.2),.8),(lambda t: 13.,'#ffb070',lambda t: (xc(t)-.55,-1.15,1.95),.30))); finition(P); return P
# ------------------------------------------------------------------ o22 : « Et interdit de crier. »  une goutte sur un crâne chauve
CHAUVE=dict(fem=False,skirt=False,hair='chauve',hairc='gris',hat=None,top='rouille',vest='gilet',vestc='foret',glasses=False,moust=True,beard=False)
def casquette():
    M('tweed','#6b5a44',rough=.92,sheen=.4,bump='weave',bump_k=.6,bump_d=.004,uvs=16,noise=(40,.3),wax=False); g=deform(sphere(1,30,'tweed',.165,.185,.070),lambda v: np.stack([v[:,0],v[:,1]-.02*(v[:,2]>0),v[:,2]*(1+.25*(v[:,1]<0))],1)); return join([g,torus(.128,.016,30,8,'tweed').sc(1.05,1.18,1).at(0,.0,-.045),deform(soft(.22,.10,.018,.008,'tweed',10),lambda v: np.stack([v[:,0]*(1-.25*(v[:,1]<0)*np.abs(v[:,1])/.05),v[:,1],v[:,2]-.020*(v[:,0]/.11)**2],1)).at(0,-.205,-.050),sphere(.014,10,'tweed').at(0,0,.072)])
def o22(X):
    ti=X.w('g06','interdit'); D_=X.dur; tk=.42; tb=tk+.38; P=nuit(X,'noir',0,seed=5,pl=dict(rings=2,stand=False,sign=False)); n=P.n; P.transp=32; foule(P.D,0,None); ville_eteinte(P.D); A=muets(P.D); L=[(-.95,1.0,14,1.,2),(.90,1.15,-16,1.,5),(-.52,2.0,4,1.,7),(1.6,2.1,-20,1.,1),(-1.65,2.0,18,1.,8),(.62,2.9,-6,1.,3),(-.85,3.1,8,1.,6),(-2.3,3.2,14,1.,4),(2.3,3.3,-18,1.,0)]; foule_env(P,L,A,env0=True,seed=6,lum=(0,1,2),halo=2.4,nom='al')
    c=Char('chau',lambda q: habitant(q,99,**CHAUVE)); head_candle(c,None,True,seed=2,gap=.20); q=lambda **k: pose(**{**dict(x=0,y=0,yaw=0),**k}); mor=dict(ikR=(-.115,-.335,.60),elR=(-.95,.3,-.2),ikL=(.115,-.335,.60),elL=(.95,.3,-.2)); bas=dict(ikR=(-.13,-.36,.22),elR=(-.95,.3,-.2),ikL=(.13,-.36,.22),elL=(.95,.3,-.2))
    Ps=suite(c,n,[(0,q(tx=2,nx=-4,**bas)),(tk+.02,q(tx=-6,nx=-14,hz=.05,**bas),.06,'out'),(tk+.16,q(tx=6,nx=4,hz=-.06,**bas),.14,'back'),(tb,q(tx=12,nx=10,hz=-.07,**mor),.13,'back')],seed=4,vie=.5)
    for p,t in zip(Ps,P.t): s_=max(0,t-tk); p['nz']=p.get('nz',0)+(5.5*math.sin(s_*46)*(1-math.exp(-s_*5)) if t>tk else 0); p['x']+=.010*math.sin(s_*52)*(t>tk+.12)
    Ws=anime(c,au_sol(c,Ps)); flip_bougie(P,c,-1.,.1,halo=7.); c.ex['flam'].hide_render=True; rg=lambda t: ease(t,tk+.02,tk+.30); P.face(c,visage(dict(mouth='line',mw=.12,openL=1.,openR=1.,gy=.2),None,(),((tk-.18,dict(gy=.7,brow=.10,ba=-10)),(tk,dict(openL=1.45,openR=1.45,pupil=.30,mouth='o',mo=.12,mw=.05,brow=.22,ba=-16,gy=0.)),(tk+.18,dict(mouth='teeth',mo=.6,mw=.24,openL=1.25,openR=1.25,blush=2.6,sweat=1.,tear=1.)),(tb-.02,dict(mouth='open',mo=.8,mw=.22,openL=1.1,openR=1.1)),(tb+.10,dict(mouth='teeth',mo=.45,mw=.24,openL=0.,openR=0.,ba=18,brow=.02,tear=1.6)))))
    hm=[w['head'] for w in Ws]; ca=bl.obj('casq',bl.mesh('casq',casquette())); hr_=np.array([(w['handR']@np.array([0,0,-.09,1]))[:3] for w in Ws]); hl_=np.array([(w['handL']@np.array([0,0,-.09,1]))[:3] for w in Ws]); bl.A.mats(ca,[T(*((hr_[i]+hl_[i])/2+[0,-.02,.0]))@RX(-18-30*ease(t,tb-.10,tb+.02)) for i,t in enumerate(P.t)])
    vt=np.concatenate([np.asarray(g.v) for g in c.geo['head']]); vt=vt[np.hypot(vt[:,0],vt[:,1])<.07]; zc_=float(vt[:,2].max()); print('sommet du crâne',zc_); cr=lambda t: (hm[min(n-1,max(0,int(round(t*FPS))))]@np.array([.0,.0,zc_,1.]))[:3]; b0=lambda t: c.Mb[min(n-1,max(0,int(round(t*FPS))))][:3,3]; o=bl.obj('gro',bl.mesh('gouttE',goutte_m())); Ms=[]
    for t in P.t: g=ease(t,-.20,tk-.20); f=ein(t,tk-.17,tk,2); a,b=np.asarray(b0(t))+[0,-.03,-.025],cr(t)+[0,-.02,.012]; e=ease(t,tk,tk+.06); Ms.append(T(*(a+(b-a)*f))@S(max(1e-3,1.9*g*(1+1.6*e)*(1-ease(t,tk+.03,tk+.08))),max(1e-3,1.9*g*(1+1.6*e)*(1-ease(t,tk+.03,tk+.08))),max(1e-3,1.9*g*(1-.80*e)*(1-ease(t,tk+.03,tk+.08)))))
    bl.A.mats(o,Ms); flaque(P,c,Ws,tk+.015,C=(0.,-.02),R=.072,langues=5,seed=2,ep=.011); fumette(P,lambda t: cr(t)+[0,0,.03],tk,seed=5,n=7,k=1.3); etincelles(P,tk,tuple(cr(tk)),16,(0,0,1.),1.,(.4,1.4),(.2,.4),seed=3,r=.004)
    hd=P.pts(Ws,'head',(0,0,.2),2.); P.camk([(0,(.16,-1.55,1.86),lambda t: hd(t)+[0,0,.36],42,-4),(tk-.02,(.12,-1.45,1.80),lambda t: hd(t)+[0,0,.33],42,-2,'lin'),(tk+.16,(.06,-1.95,1.36),lambda t: hd(t)+[0,0,.06],42,2,'back'),(D_,(.0,-1.50,1.28),lambda t: hd(t)+[0,0,.02],41,4,'ez')],foc=lambda t: hd(t)+[0,-.2,.1],fs=2.8,hand=.5,secousses=((tk,.8,.3),)); froid(P,((26,'#8fa9f4',(1.5,-1.3,2.4),.4),(90,'#6f92ea',(-2.4,2.0,3.4),.6),(lambda t: 9*rg(t),'#ff6a4a',(0,-1.0,1.0),.3))); finition(P); return P
# ------------------------------------------------------------------ o23 : ils glissent entre les gens, dans le noir
def o23(X):
    D_=X.dur; P=nuit(X,'noir',0,seed=5,pl=dict(rings=2,stand=False,sign=False)); n=P.n; P.transp=32; foule(P.D,0,None); ville_eteinte(P.D); A=muets(P.D); L=[(-1.05,-.2,22,1.,2),(1.02,-.45,-24,1.,5),(-.18,1.55,4,1.,7),(1.75,.9,-20,1.,1),(-1.95,.8,18,1.,8),(.95,2.5,-6,1.,3),(-1.15,2.7,8,1.,6),(-2.7,2.4,14,1.,4),(2.6,2.6,-18,1.,0),(.1,3.9,0,1.,9),(-2.0,4.1,8,1.,1),(1.9,4.2,-8,1.,2)]; foule_env(P,L,A,env0=True,seed=6,lum=(0,1,2),halo=2.6,nom='al',vie=.35)
    G=neuf9(P.D,CALME,'cal',mouth='smile',sm=.5,openL=1.,openR=1.,ba=10); M('flamS','#ffd9a0',emi='#ffb050',emi_k=5.,rough=1.,hz=False); T_=[(8,-1,2.7,-1.38,-2.7,'chef'),(1,1,-2.6,.55,2.6,None),(3,-1,3.4,1.95,-3.2,None),(0,1,-3.6,3.3,3.2,None)]
    for k,(m,s,xa,y,vx,_) in enumerate(T_):
        X_=lambda t,xa=xa,vx=vx: xa+vx*1.45*t/D_*1.0; o=bl.obj('gl%d'%k,G[m]); bl.A.mats(o,[T(X_(t),y+.05*math.sin(t*3+k),.03*math.sin(t*5+k))@RZ(90*s+4*fx.noise1(t,k))@RX(7+1.5*math.sin(t*4+k)) for t in P.t]); lum_de(P,lambda t: 13.,'#ffb05a',lambda t,X_=X_,y=y,s=s: (X_(t)+.45*s,y-.40,1.30),.07,'lg%d'%k)
        ln=bl.obj('lan%d'%k,bl.mesh('lanS',join([cyl(.085,.012,.004,20,'laiton_' if 'laiton_' in mats.DEF else 'brass').at(0,0,-.10),cyl(.085,.012,.004,20,'brass').at(0,0,.10),sphere(.045,14,'flamS',1,1,1.5)]+[tube([(.075*math.cos(a),.075*math.sin(a),-.10),(.075*math.cos(a),.075*math.sin(a),.10)],.005,6,'brass') for a in np.linspace(0,2*math.pi,7)[:-1]]+[torus(.03,.005,14,6,'brass').rx(90).at(0,0,.135)]))); bl.A.mats(ln,[T(X_(t)+.45*s,y-.40,1.30)@RY(10*math.sin(t*4+k)) for t in P.t])
    P.camk([(0,(-.30,-3.9,1.18),(.05,1.0,1.42),50,4),(D_,(.34,-3.4,1.10),(-.05,1.0,1.48),50,-4,'lin')],foc=(0,-.2,1.4),fs=3.6,hand=.6); froid(P,((210,'#7f9ef0',(3.2,3.0,4.2),.7),(170,'#8fa9f4',(-3.4,-2.6,4.0),.8),(46,'#a8bcff',(1.8,-4.2,2.8),.9))); finition(P); return P

# ------------------------------------------------------------------ o24 : « Ah… ah… »  huit mains sur un nez
def bras_nez(m='nuit',l=1.5):
    """une manche tendue vers -z et un gant qui pince, doigts à l'origine"""
    return join([soft(.17,.17,l,.06,m,14,fn=lambda p: np.stack([p[:,0]*(1+.28*np.clip((p[:,2]+l/2)/l,0,1)),p[:,1]*(1+.28*np.clip((p[:,2]+l/2)/l,0,1)),p[:,2]],1)).at(0,0,l/2+.24),torus(.082,.020,24,10,'ruff').at(0,0,.235),handm('gant',1,64,1.25,52).at(0,0,.205)])
def o24(X):
    from cast3 import mats_genre
    D_=X.dur; tk=.60; P=nuit(X,'noir',0,seed=5,pl=dict(rings=2,stand=False,sign=False)); n=P.n; P.transp=32; foule(P.D,0,None); ville_eteinte(P.D); A=muets(P.D); foule_env(P,[(-1.35,1.1,14,1.,2),(1.30,1.2,-16,1.,5),(-.62,2.2,4,1.,7),(.72,2.4,-10,1.,1),(-2.0,2.4,12,1.,8),(2.1,2.3,-14,1.,3)],A,env0=True,seed=6,lum=(0,1),halo=2.4,nom='al')
    c=un_souffleur(P,'eternueur',niv=.9,e=9.); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith('sf_eternueur_lant')]; q=lambda **k: pose(**{**dict(x=0,y=0,yaw=0,sR=20,oR=16,eR=30,sL=20,oL=16,eL=30),**k}); Ps=suite(c,n,[(0,q(tx=-4,nx=-8)),(.22,q(tx=-14,nx=-20,hz=.02),.14,'back'),(tk-.12,q(tx=-22,nx=-30,hz=.04,sR=60,oR=40,sL=60,oL=40),.16,'back'),(tk+.03,q(tx=0,nx=2,hz=-.08,sR=70,oR=50,sL=70,oL=50),.08,'out'),(tk+.14,q(tx=2,nx=0,hz=-.05,sR=60,oR=46,sL=60,oL=46),.2,'back')],seed=4,vie=.4); g=lambda t: 1+.25*ease(t,0,.2)+.35*ease(t,.22,tk-.05)+.05*math.sin(t*60)*(t<tk); joues(Ps,lambda t: .8*ease(t,.2,tk)+1.25*ease(t,tk+.02,tk+.12)+.10*math.sin(t*50)*(t>tk))
    for p,t in zip(Ps,P.t): p['j']={**(p.get('j') or {}),'nez':S(g(t)*(1.35 if t<tk else .95),g(t)*1.2,g(t)*1.3)}
    Ws=anime(c,Ps); P.face(c,visage(dict(mouth='open',mo=.5,mw=.14,openL=.4,openR=.4,ba=-14,brow=.14),None,(),((.20,dict(mo=.8,mw=.16,openL=.15,openR=.15)),(tk-.10,dict(mo=1.2,mw=.20,openL=0.,openR=0.,brow=.20)),(tk+.02,dict(mouth='wavy',mw=.16,openL=1.35,openR=1.35,gx=0.,gy=-.5,pupil=.34,brow=.18,ba=-16)))))
    nz=lambda t: (Ws[min(n-1,max(0,int(round(t*FPS))))]['nez']@np.array([0,-.02,.0,1.]))[:3]; GE=('jumeau','ventru','dandy','gris','prune','siffleur','chef','jumeau'); AN=((-78,18),(74,22),(-52,-26),(50,-30),(-58,46),(54,50),(-22,-52),(18,-56))
    for k,((az,el),ge) in enumerate(zip(AN,GE)):
        mats_genre(ge); m='nuit_'+ge if 'coat' in TYPES[ge] else 'nuit'; o=bl.obj('brn%d'%k,bl.mesh('brn%d'%k,bras_nez(m))); a,e=math.radians(az),math.radians(el); d=np.array([math.sin(a)*math.cos(e),-.62*math.cos(a)*math.cos(e)-.30,math.sin(e)]); d/=np.linalg.norm(d); t0=tk-.10+.018*k; z=d; x=np.cross([0,0,1.],z); x/=np.linalg.norm(x); R_=np.eye(4); R_[:3,0]=x; R_[:3,1]=np.cross(z,x); R_[:3,2]=z; tour=RZ(37*k); bl.A.mats(o,[T(*(nz(t)+d*(.050+2.4*(1-back(t,t0,t0+.13,1.2))+.008*math.sin(t*44+k))))@R_@tour for t in P.t]); bl.A.hide(o,[1. if t>t0-.02 else 0. for t in P.t])
    G=neuf9(P.D,CALME,'cal',mouth='o',mo=.3,mw=.09,openL=1.3,openR=1.3,ba=-14,brow=.12)
    for k,(x,y,m,sg) in enumerate(((-.98,.42,3,-1),(1.0,.50,2,1),(-.55,1.0,0,-1),(.62,1.05,7,1),(.05,1.35,9,1))): o=bl.obj('acc%d'%k,G[m]); t0=tk-.12+.02*k; bl.A.mats(o,[T(x+sg*1.7*(1-back(t,t0,t0+.18,1.4)),y,0)@RZ(vers(x,y,0,-.3))@RX(20*back(t,t0,t0+.2,1.6)) for t in P.t]); bl.A.hide(o,[1. if t>t0 else 0. for t in P.t])
    hd=P.pts(Ws,'head',(0,0,.2),2.4); P.camk([(0,(.34,-2.6,1.70),lambda t: hd(t)+[0,0,.10],44,-5),(tk-.10,(.16,-1.75,1.72),lambda t: hd(t)+[0,-.05,.10],42,-2,'ez'),(tk+.08,(.0,-2.35,1.74),lambda t: hd(t)+[0,-.05,.06],44,3,'back'),(D_,(-.04,-2.25,1.74),lambda t: hd(t)+[0,-.05,.06],44,4)],foc=lambda t: nz(t),fs=4.,hand=.5,secousses=((tk+.02,1.4,.3),)); etincelles(P,tk+.02,tuple(nz(tk+.02)),24,(0,-1,.3),1.2,(1.,3.),(.2,.45),seed=3,r=.005)
    froid(P,((62,'#ffc88a',(-1.2,-2.0,1.6),.35),(120,'#a4bafc',(1.8,-1.9,2.9),.5),(130,'#7f9ef0',(-2.4,2.0,3.4),.6))); finition(P); return P
# ------------------------------------------------------------------ o25 : « Bonsoir. »
def braise_plume(P,c,t0,d=.16,e=20.,nom='plume',taille=1.):
    """la bougie de Plume attend à l'envers, dans le noir ; elle se redresse et s'allume"""
    n=P.n; M_=[np.asarray(m).copy() for m in c.Mb]; K=T(0,0,.20)
    for i,t in enumerate(P.t): M_[i]=M_[i]@T(0,0,.16*math.sin(math.pi*min(1,max(0,(t-t0)/d))))@K@RY(180*(1-ease(t,t0,t0+d)))@np.linalg.inv(K)
    bl.A.mats(c.ex['boug'],M_); s=lambda t: taille*back(t,t0+d*.6,t0+d+.12,2.4) if t>t0+d*.6 else 0.; f=bpy.data.objects[nom+'_f0']; bl.A.mats(f,[T(0,0,.415)@S(max(1e-3,s(t))) for t in P.t]); bl.A.hide(f,[1. if s(t)>.01 else 0. for t in P.t]); fx.lumiere(bpy.data.objects[nom+'_l'],[max(0.,e*s(t)*(1+.13*fx.noise1(t*11,2))) for t in P.t])
def ville_eteinte(D,k=.30):
    """après le basculement : la grande bougie reste à l'envers, sans flamme, et les fenêtres ne font plus que rougeoyer"""
    C=np.array([0,66,20.6]); D.gb.matrix_world=bl.MX(T(*C)@RY(180)@T(*-C)@T(0,66,-1)); D.gf.hide_render=True
    for nm in ('glassw','lamp'):
        m=bpy.data.materials.get(nm)
        if m is None: continue
        N,L_=m.node_tree.nodes,m.node_tree.links
        for nd in list(N):
            s=nd.inputs.get('Emission Strength') if nd.bl_idname=='ShaderNodeBsdfPrincipled' else (nd.inputs.get('Strength') if nd.bl_idname=='ShaderNodeEmission' else None)
            if s is None: continue
            if s.is_linked: q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=k; L_.new(s.links[0].from_socket,q.inputs[0]); L_.new(q.outputs[0],s)
            else: s.default_value*=k
def place_noire(X,L,seed=6,lum=(),vie=.6,B=None,**k):
    P=nuit(X,'noir',0,seed=5,pl=dict(rings=2,stand=False,sign=False)); P.transp=36; foule(P.D,0,None); ville_eteinte(P.D); H=foule_env(P,L,muets(P.D),B,env0=True,seed=seed,lum=lum,halo=2.4,nom='al',vie=vie,**k); return P,H
def rond(r0=2.5,nr=5,seed=3,ouv=0.,rmax=99,sz=1.,pas=.98,dr=.92):
    """la foule en cercles autour de la petite flamme ; ouv : demi-angle laissé libre côté caméra (-y)"""
    r=random.Random(seed); L=[]
    for j in range(nr):
        q=r0+j*dr; n=int(2*math.pi*q/pas)
        for i in range(n):
            a=2*math.pi*(i+.5*(j%2))/n+r.uniform(-.05,.05); x,y=q*math.sin(a),q*math.cos(a); d=abs((math.degrees(a)-180+180)%360-180)
            if d<ouv*(r0/q)**.6: continue
            L.append((x+r.uniform(-.08,.08),y+r.uniform(-.08,.08),vers(x,y,0,0)+r.uniform(-14,14),sz*r.uniform(.94,1.05),r.randrange(10)))
    return L
def o25(X):
    t0=X.w('g07'); tf=t0-.26; te=X.w('g07',end=True); D_=X.dur; GU=((-2.0,3.1,8),(1.9,3.3,1),(.1,4.5,0),(-3.4,1.7,3),(3.5,1.6,7)); L=[l for l in rond(2.7,5,ouv=34.) if all(math.hypot(l[0]-g[0],l[1]-g[1])>.62 for g in GU)]; P,H=place_noire(X,L,lum=[i for i,l in enumerate(L) if math.hypot(l[0],l[1])<2.9 and l[1]>.6][:8]); n=P.n; c=plume_un(P,taille=.40,e=20.); q=lambda **k: pose(**{**dict(x=0,y=0,yaw=0),**k})
    Ps=suite(c,n,[(0,q(tx=8,nx=12,hz=-.03,sR=14,oR=14,eR=40,sL=14,oL=14,eL=40)),(tf-.04,q(tx=4,nx=-2,hz=-.05,sR=30,oR=20,eR=60,sL=30,oL=20,eL=60),.12,'back'),(t0-.05,q(tx=-2,nx=-6,nz=8,ny=5,sR=36,oR=46,eR=86,sL=-22,oL=42,eL=84),.2,'back')],seed=3,vie=.8); Ws=anime(c,au_sol(c,Ps)); main_cire(c,n); braise_plume(P,c,tf); P.face(c,dit(X,'g07',OE_(mouth='line',mw=.12,openL=0.,openR=0.),(),((tf+.10,dict(openL=1.,openR=1.,mouth='smile',sm=.7,mw=.2,ba=6)),(te+.02,dict(mouth='smile',sm=1.,mw=.25,openL=.9,openR=.9,ba=10)))))
    lum_de(P,lambda t: 120*ease(t,tf+.08,tf+.22)+150*max(0,1-abs(t-tf-.14)/.10),'#ffa648',(0,-.35,2.6),.3,'lcercle'); G=neuf9(P.D,CALME,'cal',mouth='line',mw=.12,openL=1.15,openR=1.15,ba=6); [poser(P,G,m,x,y,0,vers(x,y,0,0),k=k,nom='gu') for k,(x,y,m) in enumerate(GU)]
    hd=P.pts(Ws,'head',(0,0,.2),2.4); P.camk([(0,(.5,-7.6,3.5),(0,.4,.9),44,-5),(tf+.05,(.36,-6.2,2.7),(0,.2,1.05),43,-3,'lin'),(t0+.12,(.14,-2.75,1.34),lambda t: hd(t)+[0,0,.12],45,1,'ez'),(D_,(.04,-2.35,1.28),lambda t: hd(t)+[0,0,.12],44,2,'lin')],foc=lambda t: L3((0,0,1.),hd(t)+[0,-.24,0],ease(t,tf,t0)),fs=4.,hand=.5); froid(P,((110,'#6f92ea',(3.4,3.0,4.6),.7),(60,'#6f92ea',(-3.4,-2.4,4.0),.8))); finition(P); return P
# ------------------------------------------------------------------ o26 : neuf Souffleurs se penchent. Neuf paires de joues. « Bonne nuit, petit. »
GONF=[{**pose(tx=20,nx=4,sR=-24,oR=52,eR=30,sL=-24,oL=52,eL=30),'j':{'joueR':S(1.62),'joueL':S(1.62)}},{**pose(tx=16,nx=2,sR=-14,oR=70,eR=24,sL=-14,oL=70,eL=24),'j':{'joueR':S(1.66),'joueL':S(1.66)}},{**pose(tx=22,nx=6,nz=6,sR=40,oR=50,eR=70,sL=40,oL=50,eL=70),'j':{'joueR':S(1.58),'joueL':S(1.58)}}]
ARC=[(-1.02,.98,8),(1.02,1.0,2),(-1.72,.28,1),(1.74,.30,0),(-.55,1.75,7),(.60,1.80,9),(-2.0,-.62,3),(2.02,-.60,6)]
PENCHE=[pose(tx=30,nx=14,ny=12,sR=26,oR=30,eR=60,sL=26,oL=30,eL=60),pose(tx=34,nx=12,ny=14,sR=-16,oR=34,eR=24,sL=-14,oL=34,eL=24),pose(tx=8,nx=16,ny=6,sR=20,oR=34,eR=60,sL=20,oL=34,eL=60)]
IRIS=((0,46.,.80),(9,-46.,.80),(6,92.,.76),(3,-96.,.72),(7,138.,.86),(1,-146.,.82),(2,29.,1.06),(8,-29.,1.06))        # (qui, angle autour de Plume, distance de la tête)
def o26(X):
    """« Bonne nuit, petit. »  par les yeux de Plume : neuf têtes se penchent sur lui, les chapeaux se referment sur la lune comme un iris"""
    t0=X.w('v08'); te=X.w('v08',end=True); D_=X.dur; tg=te+.10; P=vide_(X,'noir'); n=P.n; P.transp=44; D=P.D; Cc=np.array([0.,.10,0.])
    gb=[{**p,'tx':p['tx']-5,'nx':p['nx']-5,'j':{'joueR':S(1.62),'joueL':S(1.62)}} for p in PENCHE]; A=neuf9(D,PENCHE,'pea',mouth='smile',sm=.8,mw=.17,openL=.8,openR=.8,ba=12,gy=-.15); A2=neuf9(D,PENCHE,'peb',mouth='smile',sm=1.,mw=.23,openL=1.05,openR=.50,ba=20,gy=-.15); B=neuf9(D,gb,'pec',mouth='o',mo=.35,mw=.08,openL=1.15,openR=1.15,ba=20,brow=-.05,gy=-.1)
    lune_mat('#fbeedd',1.35); lune((0.,30.,96.),15.,(0,-.4,.6))
    from cast3 import neuf,DIX
    def tete(m): c=Char('tm%d'%m,lambda q: neuf(q,DIX[m],seed=m,rustine=True),mk=False); return c.world(PENCHE[m%3])['head'][:3,3]
    for k,(m,ph,r) in enumerate(IRIS):
        h=tete(m); a=math.radians(ph); H_=Cc+[r*math.sin(a),r*math.cos(a),0]; cap=vers(H_[0],H_[1],Cc[0],Cc[1]); f=(RZ(cap)@np.array([h[0],h[1],0,1.]))[:3]; x,y=H_[0]-f[0],H_[1]-f[1]; pt=m in (2,8); ta=.02+.085*k+(.10 if pt else 0.); hop=lambda t,ta=ta,k=k,pt=pt: (-.95*(1-back(t,ta,ta+.22,1.6))+.24*abs(math.sin(math.pi*2.1*(t-ta)+1.57*(k%2))) if pt else 0.); tk=tg+.03*k; ts=t0+.15+.11*((k*3)%8)
        pn=lambda t: (0. if pt else -46*(1-back(t,ta,ta+.30,1.25)))+1.6*math.sin(t*2.1+k*1.3)-(4.*ease(t,tk,tk+.2)+.7*math.sin((t-tk)*46+k) if t>tk else 0.); M_=[T(x,y,hop(t)-(.10 if pt else 0.))@RZ(cap+2.*fx.noise1(t*1.1,k+3))@RX(pn(t))@RY(1.6*math.sin(t*1.7+k)) for t in P.t]
        for q,G,v in ((0,A,lambda t: t<ts),(1,A2,lambda t: ts<=t<tk),(2,B,lambda t: t>=tk)): o=bl.obj('ir%d_%d'%(k,q),G[m]); bl.A.mats(o,[w@S(1+(.035*back(t,tk,tk+.16,3.) if q==2 else 0.)) for w,t in zip(M_,P.t)]); bl.A.hide(o,[1. if v(t) else 0. for t in P.t])
    s=un_souffleur(P,'chef',niv=.9,e=14.,rustine=True); q=lambda **k: pose(**{**dict(x=.0,y=1.46,yaw=0),**k}); Qs=suite(s,n,[(0,q(tx=-6,nx=-10,ny=0,sR=10,oR=16,eR=20,sL=24,oL=26,eL=60)),(.03,q(tx=34,nx=12,ny=8,sR=20,oR=30,eR=50,sL=24,oL=28,eL=66),.34,'back'),(t0-.05,q(y=1.38,tx=43,nx=10,ny=-6,nz=-5,hz=-.03,sR=24,oR=32,eR=60,sL=24,oL=28,eL=70),.28,'back'),(t0+.55,q(y=1.36,tx=46,nx=9,ny=9,nz=5,hz=-.04,sR=24,oR=32,eR=60,sL=24,oL=28,eL=70),.38,'ez'),(tg,q(y=1.42,tx=36,nx=6,ny=0,nz=0,sR=-24,oR=56,eR=30,sL=-24,oL=56,eL=30),.25,'back')],seed=7,vie=.7); joues(Qs,lambda t: 1.0+.75*back(t,tg,tg+.22,2.)); Wq=anime(s,Qs,etoffe=1.2); P.face(s,dit(X,'v08',dict(mouth='smile',sm=.7,mw=.16,openL=.9,openR=.9,gy=-.15,ba=6),(),((tg,dict(mouth='o',mo=.35,mw=.08,ba=18,brow=-.05,openL=1.15,openR=1.15)),)))
    hc=P.pts(Wq,'head',(0,-.1,.2),2.0); P.camk([(0,(.0,-.20,1.02),(0,1.05,3.6),70,-16),(.42,(.0,-.46,.50),(0,.62,3.0),70,-7,'back'),(t0+.45,(.0,-.46,.52),(0,.60,3.0),67,4,'ez'),(tg,(.0,-.45,.53),(0,.60,3.0),65,9,'lin'),(D_,(.0,-.40,.60),(0,.62,3.0),60,13,'in')],foc=lambda t: hc(t),fs=8.,hand=.8,secousses=((tg+.02,.5,.6),))
    fl=lambda t: 1+.16*fx.noise1(t*8.,3)+.10*fx.noise1(t*19.,5); froid(P,((lambda t: 46.*fl(t)*(1-.35*ease(t,tg,D_)),'#ffa94e',lambda t: (.10*fx.noise1(t*3,1),-.12,.46),.12),(190,'#8fb0ff',(0,.6,6.5),1.2),(70,'#8fa9f4',(0,4.6,3.6),.8))); finition(P); return P
# ------------------------------------------------------------------ o27 : « Maintenant ! »
def o27(X):
    t0=X.w('g08'); D_=X.dur; L=[l for l in rond(2.9,3,ouv=40.) if l[1]>-1.]; P,H=place_noire(X,L,lum=()); n=P.n; P.transp=44; B=neuf9(P.D,GONF,'gon',mouth='o',mo=.35,mw=.08,openL=1.1,openR=1.1,ba=20,brow=-.05,gy=-.5)
    for k,(x,y,m) in enumerate(ARC): o=bl.obj('br%d'%k,B[m]); bl.A.mats(o,[T(x*1.12,y*1.12,0)@RZ(vers(x,y,0,-.15))@RX(16+1.2*math.sin(t*46+k))@S(1+.012*math.sin(t*52+k*2)) for t in P.t])
    c=plume_un(P,taille=.42,e=22.); q=lambda **k: pose(**{**dict(x=0,y=-.35,yaw=0),**k}); Ps=suite(c,n,[(0,q(tx=16,nx=4,hz=-.14,sR=40,oR=30,eR=110,sL=40,oL=30,eL=110,gR=26,kR=50,gL=22,kL=46)),(t0-.02,q(tx=-14,nx=-18,hz=.04,sR=164,oR=26,eR=8,sL=164,oL=26,eL=8,gR=-6,gL=8),.11,'out'),(t0+.22,q(tx=-10,nx=-14,hz=.02,sR=156,oR=30,eR=14,sL=156,oL=30,eL=14),.2,'back')],seed=3,vie=.6)
    for p,t in zip(Ps,P.t): u=(t-t0)/.42; p['z']=p.get('z',0)+(.26*4*u*(1-u) if 0<u<1 else 0.)
    Ws=anime(c,Ps); main_cire(c,n); P.face(c,dit(X,'g08',OE_(mouth='line',mw=.14,ba=16,brow=-.05),(),((t0-.03,dict(ba=16,brow=.02,openL=1.15,openR=1.15)),))); vf=P.pts(Ws,'head',(0,-.05,.2),3.); mk=degage(P,[(c,Ws)],.30,.62)
    P.camk([(0,(.10,-1.55,.82),lambda t: vf(t)+[0,0,.02],46,-5),(t0-.03,(.06,-1.30,.86),lambda t: vf(t)+[0,0,.02],44,-3,'lin'),(t0+.12,(.0,-2.9,.62),lambda t: vf(t)+[0,.1,.30],56,4,'back'),(D_,(-.05,-3.2,.60),lambda t: vf(t)+[0,.1,.36],57,5,'ez')],foc=lambda t: vf(t)+[0,-.22,0],fs=4.,hand=.7,secousses=((t0,1.2,.3),)); lum_de(P,lambda t: 120*max(0,1-abs(t-t0-.04)/.16)+30*ease(t,t0,t0+.1),'#ffb050',(0,-1.3,1.2),.3,'lcri'); froid(P,((60,'#8fa9f4',(0,-3.4,3.2),.7),(150,'#8fb0ff',(0,4.5,4.2),.8))); finition(P,traits=((t0-.02,t0+.40,.55,dict(c=vf)),),rads=((t0-.02,t0+.14,.10),)); return P
# ------------------------------------------------------------------ o28 : toute la ville : « Retour de flamme ! »
def o28(X):
    t0=X.w('g09'); D_=X.dur; tq=t0-.04; L=allee(9,nx=6,ny=15,dx=.98,dy=1.04,trou=.0,y0=.55); r=random.Random(3); L=[l for l in L if not(abs(l[0]-.30)<.62 and l[1]<1.4) and not(l[1]>13.4 and abs(l[0])>3.4)]; P=nuit(X,'noir',0,seed=5,pl=dict(rings=2,stand=False,sign=False)); n=P.n; P.transp=36; D=P.D; foule(D,0,None); ville_eteinte(D,1.); tr=lambda i: tq+.018*L[i][1]*1.6+.030*abs(L[i][0])+r.uniform(0,.03); TR=[tr(i) for i in range(len(L))]; foule_env(P,L,muets(D),crieurs(D),tb=lambda i: TR[i]-.03,env0=True,tr=lambda i: TR[i],seed=6,lum=[i for i,l in enumerate(L) if l[1]<2.0 and abs(l[0])<2.4][:7],halo=2.4,eclat=2.1,nom='al')
    y_=Char('yvon',yvon); head_candle(y_,None,True,seed=5); q=lambda **k: pose(**{**dict(x=.30,y=-.10,yaw=-6),**k}); Py=suite(y_,n,[(0,q(tx=14,nx=10,hz=-.08,sR=40,oR=30,eR=100,sL=40,oL=20,eL=100,gR=16,kR=30,gL=14,kL=28)),(tq,q(tx=-10,nx=-18,hz=.05,sR=168,oR=22,eR=6,sL=150,oL=34,eL=10),.12,'out'),(tq+.35,q(tx=-6,nx=-14,hz=.02,sR=160,oR=26,eR=12,sL=156,oL=30,eL=14),.2,'back')],seed=8,vie=.8); Wy=anime(y_,au_sol(y_,Py),soft_=('mous','jaw'),souple=.6); flip_bougie(P,y_,-1.,.1,retour=tq,eclat=2.3,halo=6.); P.face(y_,visage(dict(mouth='line',mw=.14,ba=14,brow=-.03,openL=1.,openR=1.),Voix(X.mots('g09')),(),((tq,dict(ba=10,brow=.06,openL=1.1,openR=1.1)),)))
    ch=lambda t: ease(t,tq,tq+.16); T_=[(o,p,q_) for o,p,q_ in D.ft]
    for k,(o,p,q_) in enumerate(T_): t_=tq+.20+.020*max(0,p[1]); fx.flicker(o,n,T(*p)@S(q_*1.3),seed=k,size=[0. if t<t_ else back(t,t_,t_+.14,3.) for t in P.t])
    eteint_monde(P,lambda t: lerp(-40,80,ein(t,tq+.12,tq+.75,1.2)),doux=4.);
    fx.braises(420,lambda r,t: (r.uniform(-6,6),r.uniform(-.5,14),r.uniform(1.6,2.6)),lambda r,q_,t: (r.uniform(-.8,.8),r.uniform(-.8,.8),r.uniform(1.5,5.)),n,seed=6,size=(.012,.036),life=(.7,1.5),t0=tq)
    froid(P,((lambda t: 700*ch(t)+1400*max(0,1-abs(t-tq-.08)/.14),'#ffb050',(0,2.4,4.2),1.2),(lambda t: 420*ch(t),'#ff9a40',(-3.0,7.,4.),1.5),(lambda t: 420*ch(t),'#ffb460',(3.2,8.,4.),1.5),(lambda t: 46*ch(t),'#ffb868',(-.5,-2.0,1.0),.4),(70,'#6f92ea',(2.6,-2.6,3.6),.7)))
    P.camk([(0,(-.10,-3.0,1.10),(.18,.6,1.50),50,-5),(tq,(-.04,-2.7,1.06),(.18,.6,1.52),50,-3,'lin'),(tq+.30,(.0,-3.6,1.70),(.12,2.0,1.85),56,1,'back'),(D_,(.15,-5.2,4.9),(.0,7.0,2.6),60,3,'ez')],foc=lambda t: (0,lerp(0.,4.,ease(t,tq+.2,D_)),1.5),fs=6.,hand=.6,secousses=((tq+.06,2.2,.5),)); P.gf=lambda t: dict(flash=((1.,.86,.62),.55*max(0,1-abs(t-tq-.08)/.09))); P._gf0=True; finition(P,traits=((tq,tq+.35,.5,dict(c=(.15,1.5,1.7))),),rads=((tq,tq+.16,.08),)); return P

"""Partie 4, première moitié : le cercle, « Cours. Je les occupe. », la cachette, la voix, la crêperie, le mot qui passe, la ville qui s'éteint."""
from combat4 import *
from combat3 import ardoises,degage
from cast3 import sbires,un_souffleur,neuf,TYPES
from props import souffle_jet,bouffees
import cast2
from grenier import grenier,mats_grenier,ZG
from ville import girouette
from vent import souffle2,rafale,vortex2,mats_vent
NEUF9=[('dandy',0),('siffleur',1),('jumeau',2),('ventru',3),('eternueur',6),('gris',7),('jumeau',8),('prune',9)]          # les huit autour du chef
CALME=[pose(sR=12,oR=20,eR=50,sL=10,oL=18,eL=30,tx=6,nx=8),pose(sR=46,oR=26,eR=80,sL=46,oL=26,eL=80,tx=10,nx=10),pose(sR=14,oR=34,eR=40,sL=60,oL=20,eL=100,nz=6,tx=6,nx=8)]
SOUFFLE=[pose(tx=24,nx=2,sR=-30,oR=60,eR=20,sL=-30,oL=60,eL=20),pose(tx=20,nx=0,sR=-20,oR=76,eR=24,sL=-20,oL=76,eL=24)]
def neuf9(D,poses,cle,**f): return sbires(D,poses,cle,face=f or None,rustine=True)
def plume_un(P,**k): return plume_feu(P,1,None,**{**dict(taille=.40,e=18.),**k})
def vers(x,y,cx,cy): return math.degrees(math.atan2(cx-x,-(cy-y)))                  # cap pour regarder (cx,cy) : à 0 on regarde -y
def poser(P,G,m,x,y,z,cap,sz=1.,k=0,vie=1.,fx_=None,nom='nf'):
    """un Souffleur figé mais vivant : il respire et penche"""
    o=bl.obj('%s%d'%(nom,k),G[m]); bl.A.mats(o,[T(x,y,z)@RZ(cap+1.6*vie*fx.noise1(t*1.3,k))@RX(1.3*vie*math.sin(t*2.3+k*1.7))@RY(1.1*vie*math.sin(t*1.7+k))@(fx_(t) if fx_ else np.eye(4))@S(sz) for t in P.t]); return o
def plein_ciel(X,lune_,rl,cam,vers,gir=True):
    """le grenier sans son toit, au milieu de la ville"""
    P=toits(X,W=W_,H=H_,lune_=lune_,rl=rl,cam=cam); lum_toits(P,vers=vers); villeF(P); P.transp=48; nu(P,'souche1','toitB','mat','coqp'); mats_grenier(); bl.obj('grenier',bl.mesh('grenier',cache('to_grenier',grenier)),M=T(0,0,ZG))
    if gir: mt,cq=girouette(); P.gir2=T(2.05,0,ZG+3.02); bl.obj('mat2',bl.mesh('mat2',mt.sc(.72)),M=P.gir2); P.coq2=bl.obj('coq2',bl.mesh('coq2',cq.sc(.72)),M=P.gir2)
    return P
# ------------------------------------------------------------------ o01 : « Vous avez un anneau. » neuf Souffleurs en cercle
def o01(X):
    D_=X.dur; tv=X.w('v07'); P=toits(X,W=W_,H=H_,lune_=(4,150,52),rl=40,cam=(0,-7.,ZF+1.6)); n=P.n; lum_toits(P,vers=(0,0,ZF+1.5)); villeF(P); P.transp=28; nu(P,'souche1','mat','coqp'); G=neuf9(P.D,CALME,'cal',mouth='smile',sm=.8,mw=.18,openL=0,openR=0,ba=8)
    # le chef, au milieu, sur le faîte
    s=un_souffleur(P,'chef',niv=.9,e=14.); q=lambda **k: pose(x=0,y=.02,z=SOL,yaw=0,**k); Qs=suite(s,n,[(0,q(tx=2,nx=4,sR=30,oR=20,eR=60,sL=30,oL=20,eL=60)),(tv-.05,q(tx=8,nx=12,nz=-6,sR=74,oR=10,eR=56,sL=20,oL=22,eL=50),.24,'back'),(tv+.9,q(tx=6,nx=10,nz=6,sR=20,oR=40,eR=40,sL=20,oL=40,eL=40),.3,'back')],seed=8,vie=.7); Wq=anime(s,Qs,etoffe=1.3,wind=lambda t,p: np.array([-1.4,.4,.4])); joues(Qs,lambda t: 1.08); P.face(s,visage(dict(mouth='smile',mw=.17,sm=.9,openL=0,openR=0,brow=.10,ba=-4),Voix(X.mots('v07')),()))
    PL=[(-.98,.05,SOL,1),(1.02,.05,SOL,7),(-1.95,-.25,SOL-.25,0),(1.98,-.25,SOL-.25,9),(-2.7,-1.35,pente(-1.35),3),(2.72,-1.35,pente(-1.35),6)]; [poser(P,G,m,x,y,z,vers(x,y,0,-1.6),k=k) for k,(x,y,z,m) in enumerate(PL)]
    [poser(P,G,m,x,y,ZF-2.55,vers(x,y,0,-1.6),1.,k=6+j) for j,(x,y,m) in enumerate(((-1.30,-4.15,2),(1.42,-4.2,8)))]; dx=le_dixieme(P); Qd=suite(dx,n,[(0,pose(x=.55,y=3.4,z=ZF+.62,yaw=0,nx=8))],seed=9,vie=.4); bras_croises(Qd); anime(dx,Qd,etoffe=1.4,wind=lambda t,p: np.array([-2.4,.4,.4])); P.face(dx,visage(dict(mouth='line',mw=.09),None,()))
    # eux deux, dos à dos, plus bas sur la pente
    yh=-1.62; zh=pente(yh); c=plume_un(P); Ps=suite(c,n,[(0,pose(x=-.27,y=yh,z=zh,yaw=196,tx=8,nz=-20,nx=-14,sR=40,oR=40,eR=60,sL=40,oL=40,eL=60,gR=20,kR=36,gL=-14,kL=30,hz=-.05)),(tv+.5,pose(x=-.27,y=yh,z=zh,yaw=186,tx=6,nz=16,nx=-18,sR=40,oR=40,eR=60,sL=40,oL=40,eL=60,gR=20,kR=36,gL=-14,kL=30,hz=-.05),.3,'back')],seed=3,vie=.8); anime(c,Ps,wind=lambda t,p: np.array([-1.4,.4,.4])); main_cire(c,n)
    u=suie_allumee(P,taille=.34,e=14.); Qu=suite(u,n,[(0,pose(x=.30,y=yh+.02,z=zh,yaw=164,tx=8,nz=20,nx=-12,sR=40,oR=40,eR=60,sL=40,oL=40,eL=60,gR=20,kR=36,gL=-14,kL=30,hz=-.05)),(tv+.8,pose(x=.45,y=yh+.02,z=zh,yaw=172,tx=6,nz=-16,nx=-14,sR=40,oR=40,eR=60,sL=40,oL=40,eL=60,gR=20,kR=36,gL=-14,kL=30,hz=-.05),.3,'back')],seed=6,vie=.8); anime_suie(P,u,Qu,lambda t: 60*t)
    P.camk([(0,(-1.5,-6.9,ZF+.10),(.0,-.4,ZF+1.05),58,-8),(D_*.6,(-.2,-6.3,ZF+.35),(.0,-.2,ZF+1.25),56,-1,'ez'),(D_,(.45,-5.4,ZF+.65),(.0,0,ZF+1.60),52,4,'ez')],foc=lambda t: L3((0,-1.6,ZF-.2),(0,0,ZF+1.8),ease(t,tv,D_)),fs=5.6,hand=.6)
    froid(P,((130,'#ffcf9c',(-1.0,-3.4,ZF+2.4),.5),(420,'#a8c0ff',(2.6,-3.2,ZF+4.2),.8),(260,'#a8c0ff',(-2.8,-4.6,ZF+2.2),.8))); finition(P); return P
# ------------------------------------------------------------------ o02 : « Nous avons toute la nuit. » les autres se penchent pour voir
def o02(X):
    D_=X.dur; tn=X.w('v07','Nous'); te=X.w('v07',end=True); P=toits(X,W=W_,H=H_,lune_=(2,150,58),rl=44,cam=(0,-3.6,ZF+1.4)); n=P.n; lum_toits(P,vers=(0,0,ZF+1.8)); villeF(P); nu(P,'souche1','mat','coqp'); G=neuf9(P.D,CALME,'cal',mouth='smile',sm=1.,mw=.19,openL=.85,openR=.85,ba=6)
    s=un_souffleur(P,'chef',niv=.9,e=14.); q=lambda **k: pose(x=0,y=0,z=SOL,yaw=2,**k); Qs=suite(s,n,[(0,q(tx=6,nx=8,nz=8,sR=30,oR=20,eR=60,sL=30,oL=20,eL=60)),(tn+.25,q(tx=12,nx=10,nz=-8,ny=-6,sR=86,oR=36,eR=70,sL=86,oL=36,eL=70),.22,'back'),(te-.1,q(tx=16,nx=8,nz=0,sR=60,oR=50,eR=60,sL=60,oL=50,eL=60),.2,'back')],seed=8,vie=.7); joues(Qs,lambda t: 1.08+.55*ease(t,te,D_)); Wq=anime(s,Qs,etoffe=1.3); P.face(s,visage(dict(mouth='smile',mw=.17,sm=1.,openL=0,openR=0,brow=.10,ba=-4),Voix(X.mots('v07')),(),((tn+.35,dict(openL=.9)),(te+.02,dict(mouth='o',mo=.3,mw=.08,openL=.9,openR=.9,ba=12,brow=0.)))))
    L=[(-.62,.55,2,.06),(.64,.58,8,.18),(-1.04,.95,3,.30),(1.06,.95,6,.42),(-.56,1.35,0,.54),(.60,1.35,7,.64),(-1.35,1.6,1,.74),(1.35,1.6,9,.82)]
    for k,(x,y,m,t0) in enumerate(L): sg=1 if x>0 else -1; h={2:.98,8:.98,3:.70,6:.66}.get(m,.42); o=bl.obj('pen%d'%k,G[m]); bl.A.mats(o,[T(x+sg*.85*(1-back(t,t0,t0+.22,1.8)),y,SOL+h-.9*(1-back(t,t0,t0+.22,1.8)))@RZ(-sg*10+2*math.sin(t*3+k))@RY(-sg*(4+7*back(t,t0+.04,t0+.26,2.2)))@RX(6+2*math.sin(t*4+k)) for t in P.t])
    hd=P.pts(Wq,'head',(0,0,.22),1.6); P.camk([(0,(.24,-3.7,ZF+1.35),lambda t: hd(t)+[0,0,-.04],50,3),(tn+.30,(.06,-3.0,ZF+1.50),lambda t: hd(t)+[0,0,.02],50,-2,'ez'),(D_,(.0,-2.35,ZF+1.62),lambda t: hd(t)+[0,0,.03],50,2,'ez')],foc=lambda t: hd(t)+[0,-.22,0],fs=4.,hand=.5); froid(P,((60,'#ffcf9c',(-.9,-2.6,ZF+1.6),.5),(260,'#a8c0ff',(1.8,-2.2,ZF+3.6),.7),(180,'#a8c0ff',(-2.2,-.6,ZF+3.8),.7))); finition(P); return P
# ------------------------------------------------------------------ o03 : ils soufflent, le toit s'envole, Suie rattrape Plume par l'écharpe
def vol_ardoises(P,n,t0,dur,seed=0,xr=(-2.6,3.2),v=(8.,2.6),sens=1.,nom='av'):
    """les ardoises du toit se soulèvent en vague et filent dans le vent (vers +x si sens=1)"""
    r=random.Random(seed); L=ardoises(n,seed,xr); me=[bl.mesh('ardv%d'%k,L[k][0]) for k in range(1)][0]
    for k,(e,p,R0) in enumerate(L):
        p=np.array(p,float); ti=t0+dur*((p[0]-xr[0])/(xr[1]-xr[0]) if sens>0 else (xr[1]-p[0])/(xr[1]-xr[0]))+r.uniform(0,.05); w=np.array([sens*v[0]*r.uniform(.7,1.2),r.uniform(-1.8,1.2),v[1]*r.uniform(.5,1.6)]); a,b,c=r.uniform(-900,900),r.uniform(-500,500),r.uniform(-600,600); o=bl.obj('%s%d'%(nom,k),me)
        bl.A.mats(o,[T(*(p+w*u+np.array([0,0,-1.6])*u*u))@RX(a*u)@RY(b*u)@RZ(c*u)@R0@S(1.25) for u in [max(0,t-ti) for t in P.t]])
def echarpe_tendue(P,A,B,nom='tendue',W=.17,mou=.05,mat='scarf'):
    """l'écharpe tirée comme une corde entre A(t) et B(t)"""
    G=[]
    for i,t in enumerate(P.t):
        a,b=np.asarray(A(t),float),np.asarray(B(t),float); s_=np.linspace(0,1,16); d=b-a; Q=np.array([a+d*u+np.array([0,0,-mou*math.sin(math.pi*u)])+np.array([0,0,.018*math.sin(u*14-t*40)]) for u in s_]); sd=np.cross(d/np.linalg.norm(d),[0,1.,.2]); G.append(fx.ribbon2(Q,np.tile(sd/np.linalg.norm(sd),(16,1)),W*(.55+.45*np.abs(2*s_-1)),mats_=(mat,)))
    return fx.par_image(nom,G)
def o03(X):
    D_=X.dur; tb=.14; tg=.56; P=toits(X,W=W_,H=H_,lune_=(16,150,60),rl=36,cam=(.6,-5.8,ZF+1.)); n=P.n; lum_toits(P,vers=(1.,0,ZF+1.5)); villeF(P); P.transp=52; nu(P,'souche1','mat','coqp'); G=neuf9(P.D,SOUFFLE,'sfl',mouth='o',mo=.5,mw=.10,openL=0,openR=0,ba=16)
    PL=[(-1.95,.0,SOL,1),(-2.25,-.75,pente(-.75),2),(-2.55,.5,SOL-.2,0),(-2.7,-1.3,pente(-1.3),8),(-3.0,.15,SOL-.1,7),(-3.3,-.7,pente(-.7),3),(-3.6,.6,SOL-.3,9)]; bo=[]
    for k,(x,y,z,m) in enumerate(PL): h={2:1.55,8:1.55,3:1.85}.get(m,2.15); poser(P,G,m,x,y,z,90+(4 if y>0 else -4),k=k,fx_=lambda t,k=k: RX(-16+24*back(t,tb-.06+.01*k,tb+.10+.01*k,2.))); bo.append(np.array([x+.34,y-.05,z+h]))
    vol_ardoises(P,70,tb+.10,.42,5); P.camk([(0,(-1.2,-5.6,ZF+.62),(-.75,0,ZF+1.15),60,-6),(tb+.10,(-.5,-5.5,ZF+.60),(-.2,0,ZF+1.25),61,-2,'ez'),(tg+.02,(1.55,-5.6,ZF+.62),(1.50,0,ZF+1.42),61,6,'ez'),(D_,(1.75,-5.3,ZF+.66),(1.62,0,ZF+1.48),60,4)],foc=lambda t: np.array([.8,-.3,ZF+1.4]),fs=5.6,hand=1.1,secousses=((tb,1.4,.5),(tg,1.8,.4)))
    # il est emporté et passe derrière elle ; elle s'accroche à la cheminée d'une main et à son écharpe de l'autre
    c=plume_un(P); vx=lambda t: lerp(-.55,2.0,ein(t,tb+.05,tg,1.6)) if t<tg else 2.0+.10*math.sin((t-tg)*30)*math.exp(-(t-tg)*4); vz=lambda t: SOL+1.35*ease(t,tb+.10,tg)-.05*math.sin(t*20)*(t>tg)
    Ps=suite(c,n,[(0,pose(yaw=-30,tx=10,nz=-20,sR=60,oR=40,eR=90,sL=60,oL=40,eL=90,gR=20,kR=30,gL=-20,kL=30)),(tb+.06,pose(yaw=-60,tx=-20,nx=-10,sR=150,oR=40,eR=20,sL=140,oL=60,eL=20,gR=40,kR=40,gL=10,kL=50),.10,'out'),(tg,pose(yaw=-84,tx=-10,nx=26,sR=150,oR=50,eR=20,sL=130,oL=60,eL=30,gR=10,kR=30,gL=-14,kL=40,fR=30,fL=30),.16,'back')],seed=3,vie=.4)
    for i,p in enumerate(Ps): t=i/FPS; p['x']=vx(t); p['y']=-.30+.75*math.sin(math.pi*ease(t,tb+.08,tg)); p['z']=vz(t); p['pitch']=-78*ease(t,tb+.12,tg)+6*math.sin(t*24)*(t>tg); pivot(p,.7)
    Ws=anime(c,Ps,wind=lambda t,p: np.array([9.*ease(t,tb,tb+.1),0,.6])); main_cire(c,n); P.face(c,visage(dict(mouth='open',mo=.9,mw=.24,openL=1.3,openR=1.3,ba=-18,brow=.16),None,()))
    xs=.72; u=suie_allumee(P,taille=.34,e=16.); Qu=suite(u,n,[(0,pose(x=xs,y=-.30,z=SOL-.1,yaw=-40,tx=8,sR=40,oR=40,eR=60,sL=40,oL=40,eL=60)),(tb+.12,pose(x=xs,y=-.30,z=SOL-.1,yaw=30,tx=16,nz=30,gR=36,kR=50,gL=-26,kL=40),.12,'back'),(tg,pose(x=xs,y=-.30,z=SOL-.1,yaw=46,tx=-12,nz=24,nx=-8,gR=30,kR=34,gL=-20,kL=30),.10,'back')],seed=6,vie=.6)
    for i,p in enumerate(Qu): t=i/FPS; a=ease(t,tb+.10,tg-.04); p['ikL']=L3((.36,-.20,.24),(.46,-.46,.44),a); p['elL']=(.8,.3,-.5); p['ikR']=L3((-.36,-.22,.20),(-.44,-.34,.30),a); p['elR']=(-.8,.3,-.5)
    Vs=anime_suie(P,u,Qu,lambda t: 200*t,wind=lambda t,p: np.array([8.*ease(t,tb,tb+.1),0,.5])); P.face(u,visage(dict(mouth='teeth',mo=.6,mw=.22,ba=18,brow=-.04),None,())); mL=P.pts(Vs,'handL',(0,-.02,-.08),0); nq=P.pts(Ws,'torso',(0,-.02,.62),0); ec=echarpe_tendue(P,mL,nq); bl.A.hide(ec,[1. if t>=tg-.10 else 0. for t in P.t]) if hasattr(ec,'name') else None
    mk=degage(P,[(c,Ws),(u,Vs)],.42,.80)
    for k,b in enumerate(bo[:5]): __import__('vent').jet_brume(P,tuple(b),(b[0]+5.2,b[1]*.4+.35,ZF+1.15+.45*(k%3)),tb+.015*k,D_+.3,.08,.80,None,30+k,1.7,vit=3.4,nom='gr%d'%k,mask=mk,av=.14)
    rafale(P,(1.4,.2,ZF+1.45),(1,0,.10),9.,(1.0,1.5),9,(.20,.50),15.,tb+.05,seed=3,k=.75,mask=mk)
    froid(P,((150,'#ffcf9c',(.6,-3.4,ZF+2.4),.5),(320,'#a8c0ff',(-1.4,-3.4,ZF+3.8),.8))); finition(P,traits=((tb,D_,.12,dict(c=(-6.,0.,ZF+1.6))),)); return P
# ------------------------------------------------------------------ o04 : « Cours. Je les occupe. »  derrière la cheminée
def abri(X,lune_,rl,cam,dos=True):
    """derrière la cheminée : le mur de briques à gauche, le vent qui passe des deux côtés"""
    P=plein_ciel(X,lune_,rl,cam,(0,0,ZG+1.4)); bl.obj('abri',bl.mesh('abri',cache('to_abri',lambda: souche(3.3,w=1.05,d=.62,seed=21,pots=0))),M=T(-1.22,.10,ZG-.02)); return P
def o04(X):
    tu=X.w('u08'); tj=X.w('u08','Je'); te=X.w('u08',end=True); D_=X.dur; P=abri(X,(14,150,52),32,(.2,-3.4,ZG+1.0)); n=P.n; c=plume_un(P); q=lambda **k: pose(x=.46,y=-.02,z=ZG,**k); Ps=suite(c,n,[(0,q(yaw=-76,tx=-26,nx=16,sR=120,oR=40,eR=30,sL=120,oL=40,eL=30,gR=40,kR=60)),(.12,q(yaw=-42,tx=6,nx=-6,nz=-6,sR=-6,oR=2,eR=34,sL=40,oL=26,eL=80,gR=26,kR=50,gL=-10,kL=40,hz=-.08),.14,'back'),(tj,q(yaw=-42,tx=2,nx=-8,nz=-10,sR=-10,oR=2,eR=30,sL=40,oL=26,eL=80,gR=26,kR=50,gL=-10,kL=40,hz=-.08),.2,'back')],seed=3,vie=.8); W=anime(c,Ps,wind=lambda t,p: np.array([3.2,.2,.3])); main_cire(c,n)
    P.face(c,visage(OE_(mouth='o',mo=.3,mw=.09,ba=-14,brow=.12,openL=1.2,openR=1.2,gx=-.3),None,(te-.05,)))
    s=suie_allumee(P,taille=.34,e=16.); q=lambda **k: pose(x=-.46,y=-.04,z=ZG,**k); Qs=suite(s,n,[(0,q(yaw=60,tx=-10,nz=10,sR=60,oR=10,eR=60,sL=70,oL=10,eL=60)),(.12,q(yaw=38,tx=11,nz=4,nx=-4,sR=64,oR=-4,eR=60,sL=48,oL=8,eL=58,gR=20,kR=36,gL=-14,kL=36,hz=-.06),.14,'back'),(tj-.05,q(yaw=34,tx=6,nz=-26,nx=2,ny=6,sR=30,oR=20,eR=70,sL=100,oL=50,eL=70,gR=20,kR=36,gL=-14,kL=36,hz=-.05),.2,'back'),(te,q(yaw=38,tx=6,nz=2,ny=-6,sR=30,oR=20,eR=70,sL=40,oL=40,eL=110,gR=20,kR=36,gL=-14,kL=36,hz=-.05),.2,'back')],seed=6,vie=.8); Vs=anime_suie(P,s,Qs,lambda t: 70*t,wind=lambda t,p: np.array([2.6,.2,.3])); P.face(s,visage(OE_(mouth='line',mw=.16,ba=14,brow=-.03),Voix(X.mots('u08')),(),((tj-.05,dict(gx=-.55,ba=16)),(te,dict(gx=.3,mouth='smile',sm=1.,mw=.24,ba=8)))))
    hp,hs=P.pts(W,'head',(0,0,.2),2.),P.pts(Vs,'head',(0,0,.2),2.); m=lambda t: (hp(t)+hs(t))/2
    P.camk([(0,(.55,-4.0,ZG+1.10),lambda t: m(t)+[0,0,-.06],52,5),(.30,(.30,-3.1,ZG+1.20),lambda t: m(t)+[0,0,.04],50,-2,'back'),(D_,(.02,-2.7,ZG+1.25),lambda t: m(t)*.7+hs(t)*.3+[0,0,.06],48,-4,'ez')],foc=lambda t: hs(t)+[0,-.24,0],fs=3.8,hand=1.)
    mk=degage(P,[(c,W),(s,Vs)],.50,.95); rafale(P,(.4,1.3,ZG+1.8),(1,0,.06),8.,(.7,1.5),11,(.22,.60),14.,seed=5,k=.9,mask=mk); rafale(P,(.4,-1.0,ZG+1.5),(1,0,.04),7.,(.25,1.4),4,(.10,.24),16.,seed=6,k=.55,mask=mk)
    vol_ardoises(P,26,-.6,1.4,9,(-3.,3.)); froid(P,((58,'#ffcf9c',(.2,-2.4,ZG+2.2),.45),(170,'#a8c0ff',(2.2,-1.8,ZG+3.4),.7))); finition(P); return P
# ------------------------------------------------------------------ o05 : « Tu vas t'éteindre ! »
def o05(X):
    tg=X.w('g01'); te=X.w('g01',end=True); D_=X.dur; P=abri(X,(-26,150,56),32,(-.5,-2.6,ZG+1.0)); n=P.n; c=plume_un(P); q=lambda **k: pose(x=.36,y=-.02,z=ZG,**k); Ps=suite(c,n,[(0,q(yaw=-46,tx=4,nx=-6,nz=-10,sR=40,oR=26,eR=80,sL=40,oL=26,eL=80,hz=-.08)),(tg-.04,q(yaw=-36,tx=16,nx=-8,nz=-14,sR=90,oR=20,eR=50,sL=80,oL=30,eL=60,hz=-.05),.16,'back'),(te-.12,q(yaw=-36,tx=10,nx=-6,nz=-6,ny=6,sR=90,oR=20,eR=50,sL=80,oL=30,eL=60,hz=-.05),.16,'back')],seed=3,vie=1.); W=anime(c,Ps,wind=lambda t,p: np.array([3.6,.2,.3])); main_cire(c,n); P.face(c,dit(X,'g01',OE_(mouth='open',mw=.2,ba=-18,brow=.10,openL=1.15,openR=1.15,gx=-.35),(),((te,dict(mouth='wavy',mw=.18)),)))
    s=suie_allumee(P,taille=.34,e=14.); Qs=suite(s,n,[(0,pose(x=-.66,y=-.70,z=ZG,yaw=128,tx=6,nz=6,sR=30,oR=20,eR=70,sL=40,oL=40,eL=110))],seed=6,vie=.8); anime_suie(P,s,Qs,lambda t: 70*t,wind=lambda t,p: np.array([2.6,.2,.3]))
    hp=P.pts(W,'head',(0,0,.2),2.); P.camk([(0,(-.30,-2.85,ZG+1.24),lambda t: hp(t)+[-.12,0,.0],48,-4),(D_,(-.12,-2.30,ZG+1.28),lambda t: hp(t)+[-.10,0,.03],46,3,'ez')],foc=lambda t: hp(t)+[0,-.24,0],fs=3.2,hand=1.)
    rafale(P,(.4,1.4,ZG+1.6),(1,0,.06),8.,(.6,1.3),9,(.22,.60),14.,seed=7,k=.9,mask=degage(P,[(c,W)],.50,.95))
    froid(P,((44,'#ffcf9c',(-.5,-2.0,ZG+2.0),.4),(130,'#a8c0ff',(1.8,-1.4,ZG+3.2),.6))); finition(P); return P
# ------------------------------------------------------------------ o09 : caché, la main en cire ; derrière lui, ils se regonflent
YC=-1.62                                                                          # la cheminée où il se cache, sur la pente
def cachette(X,lune_,rl,cam,vers_=(0,-1.,ZF+.6)):
    P=toits(X,W=W_,H=H_,lune_=lune_,rl=rl,cam=cam); lum_toits(P,vers=vers_); villeF(P); P.transp=36; nu(P,'souche1','mat','coqp'); bl.obj('cachette',bl.mesh('cachette',cache('to_cachette',lambda: souche(2.35,w=1.15,d=.62,seed=33,pots=2))),M=T(-.42,YC,pente(YC)-.85)); return P
def assis(x,y,**k): return pose(**{**dict(x=x,y=y,z=pente(y)+.10-.50,gR=52,kR=14,gL=40,kL=30,fR=-30,fL=-16,qR=8,qL=8),**k})
def o09(X):
    t0=X.w('g02'); t1=X.w('g02','regonflent'); t2=X.w('g02','Il',n=-1) if False else X.w('g02','me')-.12; t3=X.w('g02','tous'); te=X.w('g02',end=True); D_=X.dur; P=cachette(X,(1.5,150,50),42,(.6,-5.6,ZF+.2)); n=P.n; G=neuf9(P.D,CALME,'cal',mouth='smile',sm=.6,openL=1.,openR=1.,ba=10); yp=YC-.62; xp=-.10
    c=plume_un(P,taille=.34,e=11.); q=lambda **k: assis(xp,yp,**k); Ps=suite(c,n,[(0,q(yaw=14,tx=2,nz=46,nx=-14,sR=40,oR=20,eR=90,sL=30,oL=30,eL=60)),(t0-.10,q(yaw=6,tx=8,nz=30,nx=-4,sR=40,oR=20,eR=100,sL=30,oL=30,eL=60),.3,'ez'),(t1+.45,q(yaw=2,tx=12,nz=-8,nx=8,sR=62,oR=4,eR=104,sL=40,oL=20,eL=70),.35,'ez'),(t2+.05,q(yaw=2,tx=8,nz=8,nx=4,sR=74,oR=0,eR=96,sL=40,oL=20,eL=70),.25,'back'),(t3-.05,q(yaw=0,tx=2,nz=0,nx=-6,ny=6,sR=84,oR=-4,eR=92,sL=50,oL=14,eL=96),.22,'back')],seed=3,vie=.6); Ws=anime(c,Ps,wind=lambda t,p: np.array([1.2,.2,.2])); main_cire(c,n)
    P.face(c,dit(X,'g02',OE_(mouth='line',mw=.14,ba=-8,brow=.05,gx=.6),(.3,2.6),((t0+.5,dict(gx=.4)),(t1+.42,dict(gx=-.2,gy=-.35,ba=-14,brow=.08)),(t3-.08,dict(gx=0.,gy=0.,ba=14,brow=-.03,openL=1.05,openR=1.05)))))
    # sur le faîte, la relève : le chef passe, souffle dans les autres, tout le monde se regonfle
    s=un_souffleur(P,'chef',niv=.9,e=12.); tp=max(.42,t0-.12); qq=lambda **k: pose(x=.55,y=.0,z=SOL,yaw=64,**k); Qs=suite(s,n,[(0,qq(tx=0,nx=4,sR=60,oR=20,eR=60,sL=6,oL=18,eL=40)),(tp-.02,qq(tx=20,nx=10,sR=80,oR=14,eR=30,sL=-20,oL=24,eL=40),.18,'back'),(tp+.7,qq(tx=-4,nx=0,sR=30,oR=20,eR=60,sL=6,oL=18,eL=44),.3)],seed=8,vie=.7); joues(Qs,lambda t: 1.05+.7*ease(t,tp-.4,tp)-.6*ease(t,tp+.05,tp+.35)); Wq=anime(s,Qs,etoffe=1.2,wind=lambda t,p: np.array([1.4,.3,.3])); P.face(s,visage(dict(mouth='o',mo=.3,mw=.09,openL=0,openR=0,ba=6),None,()))
    v=un_souffleur(P,'ventru',niv=.6,e=6.); Qv=suite(v,n,[(0,pose(x=1.62,y=.0,z=SOL,yaw=-64,tx=30,nx=26,sR=10,oR=6,eR=10,sL=10,oL=6,eL=10)),(tp+.10,pose(x=1.62,y=.0,z=SOL,yaw=-50,tx=-8,nx=-12,sR=60,oR=90,eR=10,sL=60,oL=90,eL=10),.35,'elast'),(tp+.9,pose(x=1.62,y=.0,z=SOL,yaw=-20,tx=2,nx=6,sR=20,oR=30,eR=50,sL=20,oL=30,eL=50),.3)],seed=9,vie=.6)
    for i,p in enumerate(Qv): u=elast(i/FPS,tp+.08,tp+.75); p['j']={**(p.get('j') or {}),'robe':S(.45+.55*u,.45+.55*u,.86+.14*u),'joueR':S(.5+.6*u),'joueL':S(.5+.6*u)}; p['sz']=.80+.20*u
    anime(v,Qv,soft_=()); P.face(v,visage(dict(mouth='wavy',mw=.14,openL=.25,openR=.25),None,(),((tp+.10,dict(mouth='o',mo=.3,mw=.09,openL=1.3,openR=1.3,ba=-14)),)))
    for k,(m,x0,v_,z_) in enumerate(((0,-3.6,.62,0.),(7,-4.9,.62,0.),(1,-6.2,.62,0.),(9,-7.4,.62,0.),(6,3.1,-.12,-.1))): h=x0; poser(P,G,m,0,.02,SOL+z_,84 if v_>0 else -84,k=k,fx_=None); o=bpy.data.objects['nf%d'%k]; bl.A.mats(o,[T(x0+v_*t*1.35,.02,SOL+z_+.02*math.sin(t*5+k))@RZ((84 if v_>0 else -70)+3*fx.noise1(t*1.2,k))@RY(3*math.sin(t*2.6+k)) for t in P.t])
    mh=P.pts(Ws,'head',(0,-.05,.2),2.); ms=lambda t: np.array([1.0,0,ZF+1.75])
    rd=lambda t: np.array([1.12,0,ZF+1.42]); ta_=max(tp+.30,t1-.30)          # d'abord la relève, tout près ; puis la caméra descend et trouve Plume caché derrière sa cheminée
    P.camk([(0,(.70,-3.35,ZF+.62),rd,57,-9),(tp-.04,(1.02,-3.05,ZF+.80),rd,54,-4,'lin'),(tp+.12,(1.06,-3.40,ZF+.86),rd,59,3,'back'),(ta_,(1.02,-3.55,ZF+.80),rd,58,2,'lin'),(max(ta_+.42,t1+.35),(.46,-5.4,ZF-.20),lambda t: L3(mh(t),ms(t),.38)+np.array([-.08,0,0]),56,0,'ez'),(t2+.10,(.25,-4.25,ZF-.55),lambda t: mh(t)+[.06,0,.10],46,3,'ez'),(D_,(.02,-3.55,ZF-.68),lambda t: mh(t)+[.03,0,.08],44,-2,'ez')],foc=lambda t: L3(mh(t)+[0,-.2,0],np.array([1.1,-.1,ZF+1.5]),1.-.62*ease(t,ta_,ta_+.35)-.38*ease(t,t2-.25,t2+.05)),fs=7.,hand=.5)
    __import__('vent').jet_brume(P,P.pts(Wq,'head',(0,-.24,.13),0),(1.50,-.05,ZF+1.75),tp,tp+.38,.04,.20,None,41,1.15,nom='pq'); froid(P,((26,'#ffcf9c',(.5,yp-1.6,ZF-.4),.45),(90,'#a8c0ff',(1.9,yp-1.2,ZF+.9),.6))); finition(P); return P
# ------------------------------------------------------------------ o10 : « Retourne-les. Tous. » une voix ; personne ; un bout de cape noire
def pan_cape(P,A,t0,t1,nom='panC'):
    """le bas d'une grande cape noire qui glisse derrière la cheminée ; A(u) -> point du bord haut"""
    M('capeN2','#0d0f18',rough=.55,sheen=.9,sheenc='#6f86d8',wax=False,bump='weave',bump_k=.25,bump_d=.003,uvs=9); m,k=30,46; G=[]; dA=lambda u: (A(min(1,u+.05))-A(max(0,u-.05)))/(min(1,u+.05)-max(0,u-.05))
    for t in P.t:
        if not t0<=t<=t1: G.append(None); continue
        u=(t-t0)/(t1-t0); zz=np.linspace(0,1,m); s_=np.linspace(0,1,k); V=[]; c0=np.asarray(A(u),float); d_=np.asarray(dA(0.),float); d_=d_/max(1e-6,np.linalg.norm(d_)); lg=1.15*min(1,.35+u*2.2)       # la toile traîne loin derrière l'épaule, en plis, et finit en pointe
        for q in zz: V.append(c0-d_*(s_*lg)[:,None]+np.stack([.05*np.sin(s_*8+t*13+q*3)*q,(.11*np.sin(s_*13-t*17+q*1.6)+.05*np.sin(s_*23+t*11))*(.22+.78*q)*(.35+.65*s_),-1.30*q*(1-.72*s_**1.3)-.16*s_+.09*np.sin(s_*9+t*15+1.)*q*s_+.035*np.cos(s_*46)*q**6],1))
        V=np.array(V); i=np.arange(m*k).reshape(m,k); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); G.append(Mesh(V.reshape(-1,3),np.zeros((m*k,3)),np.stack([np.tile(s_,(m,1)),np.tile(zz[:,None],(1,k))],-1).reshape(-1,2),np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]),'capeN2').smooth())
    return fx.par_image(nom,G)
def o10(X):
    t0=X.w('z01'); t1=X.w('z01','Tous'); te=X.w('z01',end=True); D_=X.dur; P=cachette(X,(-9,150,44),36,(.2,-4.2,ZF-.6)); n=P.n; yp=YC-.62; xp=-.10
    c=plume_un(P,taille=.34,e=10.); q=lambda **k: assis(xp,yp,**k); tv=t1+.30; Ps=suite(c,n,[(0,q(yaw=0,tx=6,nz=0,nx=2,sR=70,oR=4,eR=96,sL=40,oL=20,eL=80)),(t0+.10,q(yaw=2,tx=0,nz=-6,nx=-4,ny=-8,sR=50,oR=14,eR=80,sL=40,oL=20,eL=80),.12,'out'),(t0+.45,q(yaw=2,tx=-2,nz=8,nx=1,ny=-9,sR=50,oR=14,eR=80,sL=40,oL=20,eL=80),.3,'ez'),(tv,q(yaw=34,tx=8,nz=62,nx=-14,ny=4,sR=30,oR=50,eR=40,sL=60,oL=60,eL=20),.16,'back'),(tv+.42,q(yaw=44,tx=10,nz=50,nx=-26,sR=30,oR=50,eR=40,sL=60,oL=60,eL=20),.25,'ez')],seed=3,vie=.6); Ws=anime(c,Ps,wind=lambda t,p: np.array([1.0,.2,.2])); main_cire(c,n)
    P.face(c,visage(OE_(mouth='line',mw=.12,ba=-4,brow=.03),None,(),((t0+.08,dict(openL=1.2,openR=1.2,gx=.0,mouth='o',mo=.12,mw=.06,brow=.12,ba=-12,pupil=.36)),(t0+.42,dict(gx=.75)),(tv+.05,dict(mouth='o',mo=.35,mw=.09,gx=.5,openL=1.25,openR=1.25))))) 
    # la silhouette : un bord de chapeau, un col noir, un souffle tiède à son oreille
    s=le_dixieme(P,niv=.0,e=.01); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith('sf_dix_lant')]; xs=lambda t: lerp(1.42,.62,ease(t,t0-.34,t0+.07))+1.3*ease(t,t1+.02,t1+.30); Qs=suite(s,n,[(0,pose(yaw=-66,tx=26,nx=14,nz=-10,sR=20,oR=10,eR=30,sL=20,oL=10,eL=30))],seed=9,vie=.4)
    for p,t in zip(Qs,P.t): p['x'],p['y'],p['z']=xs(t),YC-.03+.34*ease(t,t1+.02,t1+.30),ZF-2.62
    bras_croises(Qs); Wd=anime(s,Qs,etoffe=1.3,wind=lambda t,p: np.array([-1.,.3,.2])); P.face(s,visage(dict(mouth='line',mw=.09),None,())); [bl.A.hide(o,[1. if t<t1+.26 else 0. for t in P.t]) for o in s.ob.values() if o.data is not None]
    pan_cape(P,lambda u: np.array([.40-.62*u,YC-.36+.62*min(1,u*1.6),ZF+.18+.55*u]),tv-.06,tv+.62)
    mh=P.pts(Ws,'head',(0,-.05,.2),2.); P.camk([(0,(-.40,-4.10,ZF-.62),lambda t: mh(t)+[.10,0,.05],44,-3),(t1,(-.34,-3.85,ZF-.62),lambda t: mh(t)+[.12,0,.05],42,0,'ez'),(tv+.10,(-.75,-4.35,ZF-.50),lambda t: mh(t)*.6+np.array([.35,YC-.2,ZF-.25])*.4,50,5,'ez'),(D_,(-.80,-4.25,ZF-.46),lambda t: mh(t)*.5+np.array([.32,YC-.2,ZF-.10])*.5,50,3)],foc=lambda t: L3(mh(t)+[0,-.2,0],(.3,YC-.3,ZF-.2),ease(t,tv,tv+.2)),fs=2.4,hand=.5)
    froid(P,((22,'#ffcf9c',(-.6,yp-1.4,ZF-.4),.4),(70,'#a8c0ff',(1.6,yp-1.0,ZF+.9),.5),(60,'#a8c0ff',(1.2,YC+1.2,ZF+1.6),.4))); lum_de(P,lambda t: 9*ease(t,t0-.2,t0+.1)*(1-ease(t,t1+.05,t1+.25)),'#ffc27a',(.42,yp-.25,ZF-.55),.1,'lsouf'); finition(P); return P
# ------------------------------------------------------------------ o11 : il tombe dans la cheminée
def conduit(H=9.,w=1.25,seed=4):
    r=random.Random(seed); g=[]; bh=.15; nb=4
    for c_ in range(4):
        L=[box(w+.5,.10,H,0,1,'joint').at(0,w/2+.10,H/2)]
        for j in range(int(H/bh)):
            for i in range(nb+1): x=-w/2+(i+.5*(j%2))*w/nb; L.append(soft(w/nb-.014,.12,bh-.014,.016,'briqT',4).at(x,w/2+.045+r.uniform(-.012,.012),(j+.5)*bh))
        g.append(join(L).rz(90*c_))
    return join(g)
def o11(X):
    from combat1 import poussiere
    D_=X.dur; P=toits(X,W=W_,H=H_,lune_=None,rl=30,cam=(0,0,ZF),decor_=False); n=P.n; P.transp=36; nu(P,'souche0','souche1','souche2','mat','coqp','toitA','toitB','toitC'); zb=100.; bl.obj('conduit',bl.mesh('conduit',cache('to_conduit',conduit)),M=T(0,0,zb)); lune((3.,18.,zb+150),20.,(0,0,zb+.3))
    c=plume_un(P,taille=.36,e=26.); Ps=suite(c,n,[(0,pose(tx=10,nx=-30,sR=150,oR=30,eR=30,sL=120,oL=60,eL=20,gR=40,kR=50,gL=-10,kL=60)),(.35,pose(tx=4,nx=-40,nz=14,sR=110,oR=70,eR=20,sL=160,oL=30,eL=30,gR=-10,kR=50,gL=50,kL=40),.3,'ez'),(.70,pose(tx=10,nx=-44,nz=-10,sR=165,oR=24,eR=10,sL=165,oL=24,eL=10,gR=10,kR=30,gL=20,kL=60),.25,'ez')],seed=3,vie=.4)
    for p,t in zip(Ps,P.t): u=t/D_; p['x']=.06*math.sin(t*11); p['y']=.10; p['z']=zb+6.6-3.6*u-1.55*u*u; p['yaw']=24*math.sin(t*5)+8; p['pitch']=118+10*math.sin(t*7); pivot(p,.75)
    Ws=anime(c,Ps,wind=lambda t,p: np.array([0,0,9.])); main_cire(c,n); P.face(c,visage(OE_(mouth='open',mo=1.,mw=.26,openL=1.3,openR=1.3,ba=-20,brow=.18),None,()))
    poussiere(P,26,lambda r,t: np.array([r.uniform(-.5,.5),r.uniform(-.5,.5),zb+7.8-6.4*t/D_+r.uniform(-.2,1.4)]),lambda r,p,t: np.array([r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(-2.5,-.5)]),0.,D_,size=(.10,.30),life=(.4,.8),op=.45,seed=4,col='#3a2f33')
    mh=P.pts(Ws,'head',(0,-.05,.2),1.); P.camk([(0,(.10,-.32,zb+.25),(.0,.0,zb+6.),70,-20),(D_,(-.05,-.34,zb+.30),(.0,.06,zb+6.),74,34)],foc=lambda t: mh(t),fs=4.,hand=1.4); bl.light('AREA','lhaut',2600,hx('#9db8ff'),bl.look((0,.2,zb+10.),(0,0,zb)),size=1.2); lum_de(P,lambda t: 70.,'#ffb070',lambda t: mh(t)+[-.15,-.25,-.75],.25,'lb'); lum_de(P,lambda t: 60.+120.*ease(t,.2,D_),'#ff8a40',lambda t: (0.,0.,zb-.2),.6,'lbas')
    P.gf=lambda t: dict(fade=1-ease(t,D_-.12,D_-.02)); P._gf0=True; finition(P,traits=((0.,D_,.13,dict(c=(0,0,zb+5.))),)); return P
# ================================================================== dans la crêperie : les statues, Yvon, l'idée
from acte5 import statues_baille,deux_statues,lum_figes,FIGES,nuee
from acte4 import piece
from props import crepe_mats,crepe_geo
from combat2 import arme_m
import creperie,ville
def yvon_poele(P,x,y,cap,K,KH,U,sauts=(),visage_=None,seed=8,cote=-17):
    """Yvon, sa poêle, sa crêpe ; K = poses, KH/U = main et axe, sauts = [(instant, durée, hauteur, tours)]"""
    n=P.n; crepe_mats(); y_=Char('yvon',yvon); head_candle(y_,None,True,seed=5); Py=au_sol(y_,suite(y_,n,[(k[0],pose(x=x,y=y,yaw=cap+k[1].pop('dyaw',0.),**k[1]),*k[2:]) for k in K],seed=seed,vie=.8)); arme_m(y_,Py,KH,U,None,dict(R=(-.8,.35,-.6))); Wy=anime(y_,Py,soft_=('mous','jaw'),souple=.5); P.face(y_,visage_) if visage_ else None
    hd=np.array([(w['handR']@np.array([0,-.02,-.10,1]))[:3] for w in Wy]); tl=lambda t: sum(-10*ease(t,a-.2,a-.06)+28*ease(t,a-.06,a+.03)-18*ease(t,a+.05,a+.3) for a,*_ in sauts); Mp=[T(*hd[i])@RZ(cap-172+cote)@RX(tl(t))@T(0,.76,-.07) for i,t in enumerate(P.t)]; po=bl.obj('poele',bl.mesh('poele',ville.poele())); bl.A.mats(po,[m@RZ(180) for m in Mp]); cr=bl.obj('crepe',bl.mesh('crepe',crepe_geo(.27))); Mc=[]; tot=0.
    for i,t in enumerate(P.t):
        b=Mp[i]@np.array([0,0,.035,1.]); z=0.; r=0.; vol=False
        for a,d,h,to in sauts:
            u=min(1,max(0,(t-a)/d)); r+=360*to*u; z+=h*4*u*(1-u); vol|=0<u<1
        Mc.append(T(b[0],b[1],b[2]+z)@RZ(cap-172)@RX(r+(0 if vol else tl(t))))
    bl.A.mats(cr,Mc); return y_,Wy,Mc
YX,YY=-.30,.98; UY=lambda t: (.08,1.,.10+.10*math.sin(t*3))
def KHY(sauts): return sorted([(0,(-.12,-.52,.40))]+[q for a,d,*_ in sauts for q in ((a-.14,(-.12,-.50,.30),.12),(a,(-.12,-.52,.62),.09,'out'),(a+.20,(-.12,-.52,.44),.2),(a+d,(-.12,-.50,.36),.06),(a+d+.12,(-.12,-.52,.42),.2))],key=lambda q: q[0])
# ------------------------------------------------------------------ o12 : il atterrit dans la cheminée, au milieu des statues
def o12(X):
    from combat1 import poussiere
    D_=X.dur; tl=.12; P=piece(X,None,None,avant=True,tables=((2.75,.2,2),),lustre_=False,amb=.42); n=P.n; P.transp=40; yf=creperie.YF; deux_statues(P,(('costaud',costaud,'skin2',-1.38,1.25,168),('mamie',mamie,'skin1',1.67,1.10,196))); statues_baille(P,[(-2.5,.9,140,1.,2),(2.35,.75,220,1.,4),(-2.9,-.5,150,1.,7)],3)
    sauts=[(.62,.62,1.05,1.5)]; y_,Wy,Mc=yvon_poele(P,YX,YY,172,[(0,dict(tx=6,nx=6,nz=-6,sR=10,oR=16,eR=60,sL=10,oL=14,eL=90)),(.48,dict(tx=12,nx=8,hz=-.05,sR=10,oR=16,eR=60,sL=10,oL=14,eL=90),.12),(.66,dict(tx=-4,nx=-20,sR=20,oR=18,eR=70,sL=10,oL=14,eL=90),.14,'back')],KHY(sauts),UY,sauts,visage(dict(mouth='smile',sm=.8,openL=.95,openR=.95),None,()),cote=7)
    c=plume_un(P,taille=.36,e=22.); q=lambda **k: pose(x=.46,**k); Ps=suite(c,n,[(0,q(yaw=0,tx=-20,nx=-10,gR=70,kR=60,gL=60,kL=80,sR=140,oR=50,eR=20,sL=140,oL=50,eL=20)),(tl,q(yaw=6,tx=20,nx=20,gR=86,kR=30,gL=80,kL=50,qR=14,qL=14,sR=30,oR=70,eR=20,sL=30,oL=70,eL=20),.08,'out'),(tl+.22,q(yaw=8,tx=-6,nx=-14,nz=12,gR=84,kR=30,gL=78,kL=54,qR=14,qL=14,sR=-20,oR=40,eR=20,sL=-20,oL=40,eL=20),.2,'back'),(.72,q(yaw=6,tx=6,nx=-22,nz=-14,gR=80,kR=40,gL=74,kL=60,qR=14,qL=14,sR=-10,oR=36,eR=30,sL=20,oL=30,eL=60),.25,'ez')],seed=3,vie=.7)
    for p,t in zip(Ps,P.t): a=eout(t,tl,tl+.45); p['y']=yf-.62-.95*a; p['z']=(-.40 if t>=tl else lerp(1.6,-.40,ein(t,0,tl,2)))+.10*abs(math.sin((t-tl)*16))*math.exp(-(t-tl)*8)*(t>tl)
    Ws=anime(c,Ps); main_cire(c,n); P.face(c,visage(OE_(mouth='teeth',mo=.5,mw=.2,openL=.1,openR=.1,ba=-14,brow=.08),None,(),((tl+.30,dict(mouth='wavy',mw=.17,openL=.7,openR=1.1)),(.74,dict(mouth='o',mo=.2,mw=.08,gy=.5,openL=1.15,openR=1.15,ba=-10)))))
    nuee(P,26,lambda r,t: (r.uniform(-.6,.9),yf-.55+r.uniform(-.2,.1),r.uniform(.1,1.2)),lambda r,p,t: (r.uniform(-1.8,1.8),r.uniform(-4.2,-1.2),r.uniform(.1,1.4)),tl-.02,tl+.10,seed=11,size=(.16,.38),grow=2.4,life=(.6,1.2),mat='suieG',op=.75,drag=.90); etincelles(P,tl,(.46,yf-.7,.25),70,(0,-.8,.6),1.,(1.5,6.),(.3,.7),seed=3,r=.006)
    lum_figes(P,1.6); froid(P,((60,'#ffb060',(-1.1,1.9,1.9),.35),(46,'#8fb0ff',(-3.4,1.2,2.2),.5),(46,'#8fb0ff',(3.4,1.3,2.2),.5))); P.camk([(0,(.36,-1.90,1.62),(.26,2.6,.95),56,-7),(tl+.10,(.58,-1.22,1.51),(.33,2.6,1.0),54,3,'ez'),(D_,(.82,-.66,1.44),(.32,2.4,1.10),52,-1,'ez')],foc=lambda t: np.array([.4,2.4,1.1]),fs=3.6,hand=.5,secousses=((tl,2.4,.45),)); finition(P); return P
# ------------------------------------------------------------------ o13 : « Quand ça marche pas d'un côté, petit… »
def o13(X):
    t0=X.w('y06'); tm=X.w('y06','marche'); tc=X.w('y06','côté'); te=X.w('y06',end=True); D_=X.dur; P=piece(X,None,None,avant=True,tables=((2.75,.2,2),),lustre_=False,amb=.46); n=P.n; P.transp=36; statues_baille(P,FIGES,3); deux_statues(P,(('costaud',costaud,'skin2',-1.30,-.75,166),('mamie',mamie,'skin1',.95,-.95,194)))
    sauts=[(tm-.02,.86,1.15,2.5)]; ta=sauts[0][0]; V=Voix(X.mots('y06')); y_,Wy,Mc=yvon_poele(P,YX,YY,172,[(0,dict(tx=4,nx=4,nz=-10,sR=10,oR=16,eR=60,sL=10,oL=14,eL=90)),(ta-.14,dict(tx=12,nx=8,nz=-6,hz=-.05,sR=10,oR=16,eR=60,sL=10,oL=14,eL=90),.12),(ta+.04,dict(tx=-4,nx=-4,nz=6,sR=20,oR=18,eR=70,sL=40,oL=20,eL=110),.16,'back'),(tc-.05,dict(tx=8,nx=-4,nz=16,ny=6,sR=14,oR=18,eR=70,sL=70,oL=10,eL=60),.24,'back')],KHY(sauts),UY,sauts,visage(dict(mouth='smile',sm=.8,openL=.95,openR=.95,gx=.2,ba=2),V,(ta-.2,),((ta+.05,dict(gx=.3)),(tc-.05,dict(happy=1.)))))
    c=plume_un(P,taille=.36,e=9.); q=lambda **k: pose(x=.62,y=1.95,yaw=-30,**k); Ps=suite(c,n,[(0,q(tx=4,nx=-10,sR=20,oR=20,eR=50,sL=20,oL=20,eL=50)),(ta+.10,q(tx=-6,nx=-34,nz=6,sR=24,oR=24,eR=60,sL=24,oL=24,eL=60),.25,'back'),(ta+.80,q(tx=4,nx=4,nz=-4,sR=20,oR=20,eR=50,sL=20,oL=20,eL=50),.2,'back')],seed=3,vie=.7); Ws=anime(c,au_sol(c,Ps)); main_cire(c,n); P.face(c,visage(OE_(mouth='o',mo=.2,mw=.08),None,()))
    mc=lambda t: np.array(Mc[min(n-1,max(0,int(round(t*FPS))))])[:3,3]; hy=P.pts(Wy,'head',(0,0,.2),2.); lum_figes(P,-.2); froid(P,((15,'#ffb060',(.95,2.8,1.9),.35),(12,'#ffc080',(-1.9,1.5,2.4),.4))); P.camk([(0,(-.84,2.97,1.34),lambda t: hy(t)+[.30,.05,-.02],46,-5),(ta-.05,(-.84,2.90,1.26),lambda t: hy(t)+[.30,.05,.04],46,-2,'lin'),(ta+.34,(-.86,2.82,1.02),lambda t: hy(t)*.62+mc(t)*.38+[0,0,.05],52,4,'ez'),(ta+.86,(-.90,2.68,1.22),lambda t: hy(t)+[.18,0,.02],45,2,'ez'),(D_,(-1.02,2.38,1.32),lambda t: hy(t)+[.08,0,.04],42,-1,'ez')],foc=lambda t: L3(hy(t)+[-.08,.22,0],mc(t),.35*ease(t,ta,ta+.2)*(1-ease(t,ta+.6,ta+.85))),fs=4.5,hand=.45); finition(P); return P
# ------------------------------------------------------------------ o14 : « … on retourne toute la ville. »
def o14(X):
    t0=X.w('g03'); tt=X.w('g03','toute'); tv=X.w('g03','ville'); D_=X.dur; P=piece(X,None,None,avant=False,tables=(),lustre_=False,amb=.44); n=P.n; P.transp=36; crepe_mats(); X0,Y0=.42,2.0; c=plume_un(P,taille=.38,e=20.); q=lambda **k: pose(x=X0,y=Y0,yaw=-6,**k)
    Ps=suite(c,n,[(0,q(tx=0,nx=-26,nz=-6,sR=20,oR=20,eR=60,sL=20,oL=20,eL=60)),(t0-.02,q(tx=8,nx=2,nz=6,hz=-.03,sR=70,oR=12,eR=70,sL=20,oL=20,eL=60),.2,'back'),(tt-.05,q(tx=-2,nx=-8,nz=-6,sR=96,oR=26,eR=40,sL=30,oL=20,eL=70),.2,'back'),(tv-.04,q(tx=10,nx=-4,nz=4,ny=5,hz=-.03,sR=88,oR=14,eR=24,sL=40,oL=20,eL=90),.18,'back')],seed=3,vie=.8); tour=lambda t: 180*back(t,tt-.02,tv+.06,1.4)
    for p,t in zip(Ps,P.t): p['j']={**(p.get('j') or {}),'handR':RZ(tour(t))}
    Ws=anime(c,au_sol(c,Ps)); main_cire(c,n); P.face(c,dit(X,'g03',OE_(mouth='o',mo=.2,mw=.08,gy=.55,openL=1.15,openR=1.15,ba=-10,brow=.10),(),((t0-.04,dict(gy=.0,mouth='smile',sm=.6,mw=.2,ba=4,brow=.04)),(tt-.05,dict(ba=14,brow=-.02,openL=1.05,openR=1.05)),(tv+.2,dict(mouth='smile',sm=1.,mw=.28)))))
    cr=bl.obj('crepe',bl.mesh('crepe',crepe_geo(.27))); zc=lambda t: 2.06-.9*t-4.9*t*t; bl.A.mats(cr,[T(X0-.40+.10*t,Y0-.42,zc(min(t,.86)))@RZ(20)@RX(20+560*t) for t in P.t]); hd=P.pts(Ws,'head',(0,0,.2),2.2); fx.braises(60,lambda r,t: (X0+r.uniform(-.8,.8),Y0+r.uniform(-.6,.6),r.uniform(.6,2.)),lambda r,q_,t: (r.uniform(-.2,.2),r.uniform(-.2,.2),r.uniform(.2,.7)),n,seed=6,size=(.008,.020),life=(.8,1.6),t0=-.8)
    P.camk([(0,(.20,-.35,1.40),lambda t: hd(t)+[-.02,0,.10],48,-5),(t0,(.24,-.05,1.36),lambda t: hd(t)+[-.02,0,.08],46,-1,'ez'),(tt,(.28,.22,1.30),lambda t: hd(t)+[-.03,0,.06],44,3,'ez'),(D_,(.34,.62,1.30),lambda t: hd(t)+[-.02,0,.05],42,0,'ez')],foc=lambda t: L3((X0-.4,Y0-.42,1.8),hd(t)+[0,-.24,0],ease(t,.05,.30)),fs=2.6,hand=.5); froid(P,((44,'#ffc080',(-.5,.7,2.1),.4),(50,'#8fb0ff',(2.0,1.2,2.4),.5),(40,'#ff9a50',(-1.2,3.0,1.2),.4))); finition(P); return P
# ------------------------------------------------------------------ o15 : « Et toi ? Il te reste qu'un anneau. »
def o15(X):
    t0=X.w('y07'); ti=X.w('y07','Il'); ta=X.w('y07','anneau'); D_=X.dur; P=piece(X,None,None,avant=True,tables=((2.75,.2,2),),lustre_=False,amb=.46); n=P.n; P.transp=36; statues_baille(P,FIGES,3); deux_statues(P,(('costaud',costaud,'skin2',-1.35,-.60,166),('mamie',mamie,'skin1',.85,-.95,194)))
    y_,Wy,Mc=yvon_poele(P,YX,YY,172,[(0,dict(tx=4,nx=0,nz=10,sR=10,oR=16,eR=60,sL=40,oL=20,eL=100)),(t0-.04,dict(tx=14,nx=-6,nz=-10,ny=-6,hz=-.03,sR=10,oR=16,eR=60,sL=60,oL=10,eL=90),.2,'back'),(ti-.02,dict(tx=10,nx=-26,nz=8,ny=4,sR=10,oR=16,eR=60,sL=132,oL=2,eL=20),.22,'back')],[(0,(-.12,-.52,.40)),(t0,(-.20,-.46,.34),.3)],UY,(),visage(dict(mouth='line',mw=.14,openL=1.,openR=1.,ba=-6),Voix(X.mots('y07')),(t0+.5,),((ti-.02,dict(gy=.5,gx=.25,ba=-10,brow=.08)),(ta+.3,dict(gy=0.,gx=.1,ba=-14,brow=.06)))))
    c=plume_un(P,taille=.34,e=11.); x0,y0=.47,2.12; q=lambda **k: pose(x=x0,y=y0,yaw=-18,**k); Ps=suite(c,n,[(0,q(tx=0,nx=-10,sR=20,oR=20,eR=50,sL=20,oL=20,eL=50)),(ti+.10,q(tx=-2,nx=-13,nz=0,sR=24,oR=24,eR=60,sL=24,oL=24,eL=60),.25,'back')],seed=3,vie=.7); Ws=anime(c,au_sol(c,Ps)); main_cire(c,n); P.face(c,visage(OE_(mouth='line',mw=.10),None,()))
    zb=lambda t: c.Mb[min(n-1,max(0,int(round(t*FPS))))][:3,3]; hy=P.pts(Wy,'head',(0,0,.2),2.); an=lambda t: zb(t)+np.array([0,0,.06+ZA(0)]); lum_figes(P,-.2); froid(P,((15,'#ffb060',(-1.2,2.7,1.9),.35),(12,'#ffc080',(1.2,2.4,2.4),.4))); eclat=[ease(t,ta-.05,ta+.10)*(1-ease(t,ta+.15,ta+.5)) for t in P.t]
    P.camk([(0,(-.24,3.12,1.72),lambda t: hy(t)+[.10,0,-.02],47,4),(ti-.05,(-.16,3.08,1.78),lambda t: hy(t)+[.12,0,.04],46,0,'ez'),(ti+.28,(.20,3.05,1.94),lambda t: an(t)+[.0,0,.02],45,-4,'ez'),(D_,(.27,2.97,1.98),lambda t: an(t)+[.0,0,.03],37,-1,'ez')],foc=lambda t: L3(hy(t)+[0,.25,0],an(t),ease(t,ti-.02,ti+.24)),fs=2.0,hand=.4)
    et=bl.obj('scin',bl.mesh('scin',star(0,0,1.,.10) if False else sphere(.001,6,'blancC'))); et.hide_render=True; etincelles(P,ta+.02,tuple(an(ta)+[0,.06,0]),14,(0,.6,.4),1.,(.3,1.2),(.25,.5),seed=9,r=.0035); lum_de(P,lambda t: 5.*eclat[min(n-1,int(round(t*FPS)))],'#ffe0a0',lambda t: an(t)+[.12,.25,.08],.04,'lanneau'); finition(P); return P
# ------------------------------------------------------------------ o16 : « Une bougie, c'est pas fait pour durer. »  il part
def o16(X):
    t0=X.w('g04'); tp=X.w('g04','pas'); td=X.w('g04','durer'); te=X.w('g04',end=True); D_=X.dur; P=piece(X,None,None,avant=False,tables=(),lustre_=False,amb=.44); n=P.n; P.transp=36; deux_statues(P,(('costaud',costaud,'skin2',-1.05,.25,20),('mamie',mamie,'skin1',1.25,.55,-24))); statues_baille(P,[(-1.75,-.55,14,1.,2),(1.95,-.35,-20,1.,4),(-2.1,1.0,30,1.,7),(2.35,1.2,-34,1.,5)],3)
    y_=Char('yvon',yvon); head_candle(y_,None,True,seed=5); Py=au_sol(y_,suite(y_,n,[(0,pose(x=-.62,y=1.75,yaw=6,tx=4,nx=0,nz=-14,sR=30,oR=16,eR=70,sL=20,oL=14,eL=60)),(td,pose(x=-.62,y=1.75,yaw=-14,tx=-6,nx=-6,nz=-34,sR=40,oR=26,eR=80,sL=40,oL=26,eL=80),.25,'back')],seed=8,vie=.7)); anime(y_,Py,soft_=('mous','jaw'),souple=.5); P.face(y_,visage(dict(openL=1.,openR=1.,ba=-8,brow=.04),None,(.6,),((td+.02,dict(gx=-.6,openL=1.35,openR=1.35,ba=-20,brow=.16)),)))
    c=plume_un(P,taille=.38,e=20.); ya=lambda t: lerp(1.35,-1.35,ease(t,-.45,tp+.35)*.72+.28*ease(t,te-.10,D_+.5)); Ps=suite(c,n,[(0,pose(x=.22,yaw=2,tx=8,nz=0,nx=-6)),(tp+.05,pose(x=.22,yaw=2,tx=2,nx=2,nz=8,ny=5,sR=58,oR=16,eR=88,sL=14,oL=14,eL=40),.25,'back'),(td+.05,pose(x=.22,yaw=2,tx=0,nx=-8,nz=-4,ny=-4,sR=54,oR=18,eR=92,sL=14,oL=14,eL=40),.2,'back'),(te,pose(x=.22,yaw=2,tx=10,nx=-8),.2,'ez')],seed=3,vie=.6)
    for p,t in zip(Ps,P.t): p['y']=ya(t)
    course(Ps,-.3,tp+.10,.80,.62); course(Ps,te-.10,D_+.3,.80,.7); Ws=anime(c,Ps,wind=lambda t,p: np.array([0,1.2,.2])); main_cire(c,n); P.face(c,dit(X,'g04',OE_(mouth='line',mw=.15,ba=8,brow=.02),(t0+.35,),((tp+.05,dict(gy=-.45,openL=.75,openR=.75,ba=-8,brow=.05)),(td-.02,dict(gy=0.,openL=1.,openR=1.,ba=4)),(te+.02,dict(mouth='smile',sm=1.,mw=.24,ba=14,brow=-.03)))))
    hd=P.pts(Ws,'head',(0,0,.2),2.2); P.camk([(0,(.34,-2.0,1.05),lambda t: hd(t)+[.0,0,.12],50,-3),(tp+.05,(.16,-2.62,1.12),lambda t: hd(t)+[.0,0,.10],50,2,'ez'),(te-.05,(.10,-2.95,1.14),lambda t: hd(t)+[.0,0,.10],50,-1,'lin'),(D_,(.12,-3.45,1.16),lambda t: hd(t)+[.0,0,.08],50,-2)],foc=lambda t: hd(t)+[0,-.24,0],fs=2.8,hand=.6); fx.clair(P,c,Ws,lambda t: 5+15*ease(t,tp,te),nom='clP'); froid(P,((50,'#ffc080',(-.7,-1.2,2.2),.45),(60,'#8fb0ff',(1.9,-1.4,2.5),.5),(60,'#8fb0ff',(-2.4,2.4,2.6),.6),(50,'#ff9a50',(1.6,2.8,1.4),.4))); finition(P); return P

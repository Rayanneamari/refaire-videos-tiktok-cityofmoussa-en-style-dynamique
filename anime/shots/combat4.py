"""Partie 3, COMBAT 2 : le compte à rebours. Neuf ombres, neuf anneaux, huit coups dans huit endroits (n30 à n39)."""
from combat3 import *
from combat1 import poussiere
from acte6 import sbires,GUET,PENCH,FIGE,VOLE,SOUF,OE_,fumette,papier_feu
from cast3 import TYPES,cone_plie,un_souffleur
from acte2 import nuit,flamme_off,en_cire
from props import bouffees
from vent import souffle_jet,souffle2,rafale,lame_air,aspire2
import cast
# ------------------------------------------------------------------ la bougie de Plume, ses anneaux comptés
ZA=lambda j: .0615+.0285*j
def bougie_n(n):
    """la bougie dans le bon sens, avec n anneaux (comptés du bas)"""
    r=.060; return join([lathe([(0,0),(r,0,.014),(r,.396,.006),(0,.40)],36,'wax'),tube([(0,0,.39),(.003,0,.43),(.012,0,.462)],.0075,8,'wick')]+[torus(r+.0010,.0056,40,10,'gold').at(0,0,ZA(j)) for j in range(n)])
def plume_feu(P,rest,tk=None,taille=.46,r=.100,e=24.,nom='plume',fort=1.5,vel=None):
    """Plume, bougie allumée, `rest` anneaux ; à tk la flamme explose et l'anneau du haut saute"""
    combat_mats(); n=P.n; si=[1+(fort*math.exp(-max(0,t-tk)*5.5)*ease(t,tk-.10,tk) if tk is not None else 0.) for t in P.t]; c=Char(nom,plume); head_candle(c,bougie_n(rest-(1 if tk is not None else 0)),False,holderR=.058); c.ex['hold'].hide_render=True
    fx.flamme_heros(nom+'_f',n,taille,r,c.ex['cand'],T(0,0,.415),seed=4,size=si,vel=vel); l=bl.light('POINT',nom+'_l',e,hx('#ffa648'),shadow_soft_size=.10); l.parent=c.ex['cand']; l.matrix_local=bl.MX(T(0,-.10,.70)); fx.lumiere(l,[e*si[i]*(1+.13*fx.noise1(t*11,2)) for i,t in enumerate(P.t)])
    c.ex['z']=ZA(rest-1)
    if tk is not None: a=bl.obj(nom+'_an',bl.mesh('anneauOr',torus(.061,.0056,40,10,'gold')),c.ex['cand'],T(0,0,c.ex['z'])); bl.A.hide(a,[1. if t<tk else 0. for t in P.t])
    return c
def anneau_saute(P,c,tk,v=(.5,-2.2,2.6),gros=2.2,g=6.5,nom='saut'):
    """ding : l'anneau d'or saute de la bougie, tourne sur lui-même et grossit vers nous"""
    ik=min(P.n-1,int(round(tk*FPS))); m=np.asarray(c.Mb[ik]); p0=(m@np.array([0,0,c.ex['z'],1.]))[:3]; v=np.asarray(v,float); o=bl.obj(nom,bl.mesh('anneauOr2',torus(.061,.0095,44,12,'gold'))); M_=[]
    for t in P.t: u=max(0,t-tk); M_.append(T(*(p0+v*u+np.array([0,0,-g/2])*u*u))@RX(620*u)@RY(380*u)@S(1+(gros-1)*min(1,u/.16)))
    bl.A.mats(o,M_); bl.A.hide(o,[1. if t>=tk else 0. for t in P.t]); return o
def boum(P,tk,but,k=1.,axe=(0,-.6,.6),seed=0,lum=170.,mat='feuR2',ns=150):
    """l'impact d'un retour de flamme"""
    b=np.asarray(but,float); combat_mats(); eclat_etoile(P,tk,tuple(b+[0,-.22,0]),.95*k,seed=seed); anneau(P,tk+.01,tuple(b),2.0*k,.32,mat=mat,ep=.14); anneau(P,tk+.05,tuple(b),3.1*k,.42,mat=mat,ep=.07,nom='ann2',seed=seed+3); etincelles(P,tk,tuple(b),int(ns*k),axe,1.,(2.5,11.),(.2,.7),seed=seed+1,r=.0065)
    lum_de(P,lambda t: lum*math.exp(-max(0,t-tk)*13)*(t>=tk-.02),'#ffc070',tuple(b+[0,-1.0,.25]),.2,'lboum')
def chapeau_vole(P,Ws,tk,genre,v=(.3,-.6,3.6),sp=(540,220),nom='chv'):
    """le chapeau quitte la tête et retombe en tournant ; à appeler après avoir caché celui du personnage"""
    ik=min(P.n-1,int(round(tk*FPS))); m0=np.asarray(Ws[ik]['hat']); g=cone_plie(**TYPES[genre]['hat']) if 'hat' in TYPES[genre] else cone_plie(1.); o=bl.obj(nom,bl.mesh(nom,g)); v=np.asarray(v,float); M_=[]
    for t in P.t: u=max(0,t-tk); p=m0[:3,3]+v*u+np.array([0,0,-4.6])*u*u; m=m0.copy(); m[:3,3]=0; M_.append(T(*p)@RX(sp[0]*u)@RZ(sp[1]*u)@m)
    bl.A.mats(o,M_); bl.A.hide(o,[1. if t>=tk else 0. for t in P.t]); return o
def sans_chapeau(Qs,tk):
    for i,p in enumerate(Qs):
        if i/FPS>=tk-1e-6: p['j']={**(p.get('j') or {}),'hat':S(1e-3)}
def joues(Qs,f):
    for i,p in enumerate(Qs): g=f(i/FPS); p['j']={**(p.get('j') or {}),'joueR':S(g),'joueL':S(g)}
def coup(P,c,Ps,KH,U,tk,but,r0,r1,rf=(0,1,.2),wind=None,chaud=None,**k):
    Ap=frappe(c,Ps,KH,U,tk,but,r0,r1,rf=rf,**k); Ws=anime(c,Ps,wind=wind or (lambda t,p: np.array([-1.5,.6,.6]))); Mb,Mp=bat_poele(Ws,Ap,rf); poele_(P,Mp,Mb,chaud or (lambda t: .30+.70*ease(t,tk-.22,tk-.06)*(1-ease(t,tk+.25,tk+.7)))); return Ws,Mb,Mp
HARG=dict(mouth='teeth',mo=.6,mw=.25,ba=18,brow=-.05,openL=.95,openR=.95)
def dit(X,l,base,cl=(),K=()): return visage(base,Voix(X.mots(l)),cl,K)
def crie(X,k,base,K=()): return visage(base,Voix(X.mots('e13%d'%k)),(),K)
# ------------------------------------------------------------------ n30 : « Chaque retour de flamme me coûte un anneau. À zéro, la statue, c'est moi. »
def n30(X):
    ta=X.w('e11'); tr=X.w('e11','coûte'); tn=X.w('e11','anneau',end=True); tz=X.w('e11','zéro'); ts=X.w('e11','statue'); tm=X.w('e11','moi',end=True); D_=X.dur; P=toits(X,W=W_,H=H_,lune_=(12,150,60),rl=36,cam=(0,-5.,ZF+1.2)); n=P.n; lum_toits(P,vers=(0,0,ZF+1.5)); villeF(P); P.transp=28; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(('souche1','mat','coqp'))]
    # neuf ombres se posent, une par une
    G=sbires(P.D,GUET,'guet',face=dict(mouth='line',mw=.10,ba=14,brow=-.02)); PL=[(-2.55,.05,SOL,0),(2.62,.05,SOL,1),(-1.75,1.9,ZF-.55,3),(1.85,1.9,ZF-.55,6),(-3.4,1.6,ZF-.5,9),(3.45,1.6,ZF-.5,7),(-.85,2.9,ZF-.35,2),(.95,2.9,ZF-.35,8),(.05,4.4,ZF+.35,4)]; T0=[.10+.17*k for k in range(9)]
    for k,(x,y,z,m) in enumerate(PL):
        a=-math.degrees(math.atan2(x,y+.9)); o=bl.obj('omb%d'%k,G[m]); t0=T0[k]; Ms=[]
        for t in P.t: u=ease(t,t0-.22,t0); q=max(0,t-t0); sq=1-.26*math.exp(-q*12)*math.cos(q*26)*(t>=t0); Ms.append(T(x*(1+.5*(1-u)),y+1.2*(1-u),z+5.5*(1-u)**1.4)@RZ(a)@RX(-14*(1-u)+1.2*math.sin(t*2+k))@S(1/math.sqrt(sq),1/math.sqrt(sq),sq))
        bl.A.mats(o,Ms); bl.A.hide(o,[1. if t>t0-.24 else 0. for t in P.t]); poussiere(P,3,lambda r,t,x=x,y=y,z=z: np.array([x+r.uniform(-.3,.3),y-.1,z+.05]),lambda r,p,t: np.array([r.uniform(-1.2,1.2),r.uniform(-.8,.1),r.uniform(.1,.6)]),t0,t0+.05,size=(.12,.24),life=(.35,.6),op=.45,seed=k,col='#7d8fc0') if k<6 else None
    # dos à dos ; il remonte la crêpe, elle remonte ses lunettes
    c=plume_envers(); q=lambda **k: pose(x=-.30,y=-.02,z=SOL,yaw=-14,**k); fg=lambda t: ease(t,ts-.05,ts+.18)
    Ps=suite(c,n,[(0,q(tx=8,nz=28,sR=40,oR=30,eR=70,sL=30,oL=26,eL=80,gR=12,kR=24,gL=-10,kL=20,hz=-.03)),(.62,q(tx=8,nz=-30,ny=5,sR=40,oR=30,eR=70,sL=30,oL=26,eL=80,gR=12,kR=24,gL=-10,kL=20,hz=-.03),.2,'back'),(ta-.02,q(tx=2,nz=6,nx=-10,sR=24,oR=20,eR=60,sL=24,oL=20,eL=60),.24,'back'),(tr-.05,q(tx=-3,nx=-18,nz=8,sR=172,oR=12,eR=30,sL=24,oL=20,eL=60),.2,'back'),(tn+.06,q(tx=4,nx=6,nz=12,ny=6,sR=24,oR=20,eR=60,sL=60,oL=30,eL=110),.2,'back'),(tz,q(tx=2,nx=0,nz=-4,sR=30,oR=20,eR=70,sL=30,oL=20,eL=70),.2,'ez'),(ts-.02,q(tx=-8,nx=-8,ny=0,nz=4,sR=110,oR=40,eR=60,sL=22,oL=40,eL=84),.14,'back'),(D_+1,q(tx=-8,nx=-8,ny=0,nz=4,sR=110,oR=40,eR=60,sL=22,oL=40,eL=84),.05)],seed=3,vie=.7)
    Ws=anime(c,au_sol(c,Ps) if False else Ps,wind=lambda t,p: np.array([-1.6*(1-fg(t)),.5,.4*(1-fg(t))])); 
    for o in c.ob.values(): bl.A.prop(o,'wax',[1.12*fg(t) for t in P.t])
    P.face(c,dit(X,'e11',OE_(mouth='wavy',mw=.18,ba=10,brow=.0),(.4,ta+.5),((.1,dict(gx=.6)),(.6,dict(gx=-.6)),(ta-.03,dict(gx=.0,gy=.1)),(tr-.03,dict(gy=.65,gx=.2,brow=.06)),(tn+.10,dict(gy=-.05,gx=.1,ba=-6)),(ts-.02,dict(openL=1.2,openR=1.2,ba=-16,brow=.12,gx=0.)))))
    s=suie_allumee(P,taille=.34,e=16.); Qs=suite(s,n,[(0,pose(x=.36,y=.10,z=SOL,yaw=30,tx=8,nz=-24,sR=40,oR=30,eR=70,sL=40,oL=26,eL=80,gR=12,kR=24,gL=-10,kL=20)),(.72,pose(x=.36,y=.10,z=SOL,yaw=26,tx=8,nz=4,sR=40,oR=30,eR=70,sL=40,oL=26,eL=80,gR=12,kR=24,gL=-10,kL=20),.22,'back'),(tr,pose(x=.36,y=.10,z=SOL,yaw=16,tx=2,nz=-22,nx=-6,sR=20,oR=16,eR=50,sL=20,oL=16,eL=50),.3,'back'),(ts+.05,pose(x=.40,y=.10,z=SOL,yaw=10,tx=-6,nz=-30,nx=0,sR=60,oR=30,eR=90,sL=20,oL=16,eL=50),.2,'back')],seed=6,vie=.7); anime_suie(P,s,Qs,lambda t: 50*t); P.face(s,visage(OE_(mouth='line',mw=.14,ba=12,brow=-.01,gx=.5),None,(1.0,),((.70,dict(gx=-.5)),(tr,dict(gx=-.5,gy=.35,ba=0,brow=.05)),(ts+.05,dict(gx=-.6,gy=0.,mouth='o',mo=.3,mw=.09,openL=1.15,openR=1.15)),(D_+1,dict(mouth='o')))))
    # un anneau quitte la bougie, « ding » ; il le montre de sa main de cire, du côté où il n'y a personne (l'autre bras cachait Suie)
    bt=lambda t: np.asarray(c.Mb[min(n-1,max(0,int(round(t*FPS))))])[:3,3]; M('gold2','#ffc44a',rough=.18,metal=1.,emi='#ffb030',emi_k=.5); td=tr+.10; an=bl.obj('exemple',bl.mesh('exemple',torus(.064,.0085,44,12,'gold2'))); Mm=[]
    for t in P.t: u=max(0,t-td); p=bt(t)+np.array([0,0,.36+.30*eout(u,0,.25)]) if u<.55 else bt(td+.55)+np.array([-.05*(u-.55),-.5*(u-.55),.66+.9*(u-.55)-4.9*(u-.55)**2]); Mm.append(T(*p)@RX(200*eout(u,0,.5)+520*max(0,u-.55))@RY(300*u)@S(1+.5*ease(u,0,.2)))
    bl.A.mats(an,Mm); bl.A.hide(an,[1. if t>=td else 0. for t in P.t]); combat_mats(); etincelles(P,td,tuple(bt(td)+[0,0,.36]),24,(0,-.2,1.),.9,(.8,2.4),(.2,.5),seed=3,r=.0035)
    lum_de(P,lambda t: 62.,'#ffcf9c',(-.9,-2.6,ZF+2.2),.5,'lf'); lum_de(P,lambda t: 240.,'#a8c0ff',(.3,-2.4,ZF+4.2),.8,'lg'); hd=P.pts(Ws,'head',(0,0,.2),3.0); bb=lambda dz: (lambda t: bt(t)+np.array([0,0,dz]))
    P.camk([(0,(-1.5,-6.4,ZF+.70),(.0,.6,ZF+1.75),62,-8),(ta-.30,(1.3,-6.0,ZF+.62),(.0,.6,ZF+1.75),62,6,'ez'),(ta+.10,(.35,-3.3,ZF+1.45),lambda t: hd(t)+[.24,0,.10],50,2,'ez'),(tr+.02,(.02,-2.35,ZF+2.05),lambda t: bt(t)+[.06,0,.16],48,-4,'ez'),(tn+.05,(-.05,-2.45,ZF+2.02),lambda t: bt(t)+[.08,0,.10],48,-2,'lin'),(tz+.10,(-.20,-2.9,ZF+1.50),lambda t: hd(t)+[.14,0,.12],48,2,'ez'),(ts+.20,(-.12,-2.35,ZF+1.42),lambda t: hd(t)+[.02,0,.10],47,-4,'ez'),(D_,(-.05,-2.75,ZF+1.45),lambda t: hd(t)+[.16,0,.10],49,0,'ez')],foc=lambda t: hd(t)+[0,-.2,0] if not (tr-.1<t<tz) else bt(t)+[0,0,.2],fs=4.5,hand=.6,secousses=tuple((q,.5,.16) for q in T0[:9])+((ts,.5,.2),)); finition(P); return P

# ------------------------------------------------------------------ n31 : « Neuf anneaux. Neuf Souffleurs. Ça tombe juste. »
def retourne(P,c,t0,t1,axe=RY,z=.20):
    """la bougie d'un personnage fait un demi-tour dans l'air (à appeler après anime)"""
    M_=[np.asarray(m).copy() for m in c.Mb]; K=T(0,0,z)
    for i,t in enumerate(P.t): M_[i]=M_[i]@T(0,0,.16*math.sin(math.pi*min(1,max(0,(t-t0)/(t1-t0)))))@K@axe(180*ease(t,t0,t1))@np.linalg.inv(K)
    bl.A.mats(c.ex['boug'],M_)
def n31(X):
    ta=X.w('e12'); t2=X.w('e12','Neuf',n=1); t3=X.w('e12','Ça'); tj=X.w('e12','juste'); D_=X.dur; tf=max(.30,t3-.34); P=toits(X,W=W_,H=H_,lune_=(12,150,60),rl=36,cam=(0,-5.,ZF+1.2)); n=P.n; lum_toits(P,vers=(0,0,ZF+1.5)); villeF(P); P.transp=36; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(('souche1','mat','coqp'))]
    G=sbires(P.D,PENCH,'penche',face=dict(mouth='o',mo=.25,mw=.07,ba=16,brow=-.03)); PL=[(-2.35,.05,SOL,0),(2.42,.05,SOL,1),(-1.65,1.9,ZF-.55,3),(1.75,1.9,ZF-.55,6),(-3.2,1.6,ZF-.5,9),(3.25,1.6,ZF-.5,7),(-.85,2.9,ZF-.35,2),(.95,2.9,ZF-.35,8),(.05,4.4,ZF+.35,4)]
    for k,(x,y,z,m) in enumerate(PL): a=-math.degrees(math.atan2(x,y+.9)); o=bl.obj('omb%d'%k,G[m]); f=0. if m==4 else 1.; bl.A.mats(o,[T(x*(1-.10*f*ease(t,t2,D_)),y,z)@RZ(a)@RX(f*(-6+10*back(t,t2+.03*k,t2+.03*k+.2,2.)+1.2*math.sin(t*3+k)))@S(1.) for t in P.t])
    a_=plume_envers('plumeA'); q=lambda **k: pose(x=-.30,y=-.02,z=SOL,yaw=-10,**k); K=[(0,q(tx=6,nz=26,nx=-4,sR=30,oR=22,eR=60,sL=30,oL=22,eL=60,gR=10,kR=20,gL=-8,kL=18)),(t2-.03,q(tx=6,nz=-26,nx=-4,ny=6,sR=30,oR=22,eR=60,sL=30,oL=22,eL=60,gR=10,kR=20,gL=-8,kL=18),.2,'back'),(tf-.10,q(tx=8,nz=0,nx=8,hz=-.08,sR=20,oR=20,eR=100,sL=20,oL=20,eL=100,gR=16,kR=34,gL=-8,kL=28),.16,'back'),(tf+.06,q(tx=-10,nx=-20,nz=0,hz=.02,sR=170,oR=20,eR=20,sL=-24,oL=0,eL=16),.12,'back'),(t3+.12,q(tx=6,nx=2,nz=-10,ny=5,hz=-.02,sR=30,oR=40,eR=100,sL=40,oL=30,eL=90,gR=14,kR=24,gL=-12,kL=20),.22,'back'),(tj+.10,q(tx=12,nx=-6,nz=6,ny=-6,hz=-.05,sR=30,oR=40,eR=100,sL=40,oL=30,eL=90,gR=18,kR=34,gL=-16,kL=30),.2,'back')]
    vent=lambda t,p: np.array([-1.6,.5+6*ease(t,tf,tf+.1)*(1-ease(t,tf+.3,tf+.8)),.6+7*ease(t,tf,tf+.1)*(1-ease(t,tf+.3,tf+.8))]); Pa=suite(a_,n,K,seed=3,vie=.7); Wa=anime(a_,Pa,wind=vent); retourne(P,a_,tf-.02,tf+.14); b_=plume_feu(P,9,None,taille=.52,r=.115,e=30.,nom='plumeB'); Wb=anime(b_,Pa,wind=vent); tv=tf+.13
    fl=[o for o in cache_perso(b_)]; [bl.A.hide(o,[1. if t<tv else 0. for t in P.t]) for o in cache_perso(a_)]; [bl.A.hide(o,[1. if t>=tv else 0. for t in P.t]) for o in fl if o.type!='LIGHT']; [fx.lumiere(o.data if False else o,[(0. if t<tv else 30*(1+3*math.exp(-(t-tv)*7))) for t in P.t]) for o in fl if o.type=='LIGHT']
    BA=dict(ba=16,brow=-.03); [P.face(c,dit(X,'e12',OE_(mouth='line',mw=.14,**BA),(.35,),((.05,dict(gx=.55)),(t2-.04,dict(gx=-.55)),(tf-.02,dict(gx=0.,gy=.3,openL=1.1,openR=1.1)),(t3-.03,dict(mouth='smile',sm=.6,mw=.20,gy=0.,openL=.9,openR=.9)),(tj+.12,dict(mouth='smile',sm=1.,mw=.27,ba=20,feu=0.))))) for c in (a_,b_)]
    s=suie_allumee(P,taille=.34,e=16.); g=lambda **k: pose(x=.40,y=.10,z=SOL,yaw=20,**k); Qs=suite(s,n,[(0,g(tx=6,nz=-30,sR=30,oR=20,eR=60,sL=30,oL=20,eL=60)),(t2,g(tx=6,nz=24,sR=30,oR=20,eR=60,sL=30,oL=20,eL=60),.2,'back'),(tf+.04,g(tx=-4,nz=-40,nx=-10,sR=60,oR=40,eR=70,sL=40,oL=40,eL=80),.16,'back'),(tj,g(tx=8,nz=-12,ny=8,hz=-.04,sR=40,oR=60,eR=110,sL=40,oL=60,eL=110),.22,'back')],seed=6,vie=.7); Vs=anime_suie(P,s,Qs,lambda t: 50*t+700*max(0,t-tj)**1.5); P.face(s,visage(OE_(mouth='line',mw=.14,ba=14,brow=-.02,gx=.5),None,(1.0,),((t2,dict(gx=-.5)),(tf+.05,dict(gx=-.6,gy=.4,mouth='open',mo=.6,mw=.18,openL=1.2,openR=1.2,ba=-8,brow=.10)),(tj,dict(mouth='smile',sm=1.,mw=.25,gx=0.,gy=0.,ba=14,brow=0.,openL=1.,openR=1.)))))
    hd=P.pts(Wb,'head',(0,0,.2),3.0)
    P.camk([(0,(.35,-3.0,ZF+1.42),lambda t: hd(t)+[.12,0,.18],50,3),(t2,(-.30,-2.9,ZF+1.40),lambda t: hd(t)+[.14,0,.18],50,-3,'ez'),(tf-.04,(-.25,-3.3,ZF+1.25),lambda t: hd(t)+[.16,0,.30],52,-3,'ez'),(tf+.18,(-.05,-5.0,ZF+.55),lambda t: hd(t)+[.14,.3,.36],58,4,'out'),(tj+.05,(.10,-4.5,ZF+.50),lambda t: hd(t)+[.14,.3,.34],57,2),(D_,(.12,-3.7,ZF+.62),lambda t: hd(t)+[.14,.2,.24],55,-2,'ez')],foc=lambda t: hd(t)+[0,-.2,0],fs=5.5,hand=.6,secousses=((tv,1.,.35),(tj+.05,.4,.2)))
    hb=np.asarray(b_.Mb[min(n-1,int(tv*30)+1)]); cp=(hb@np.array([0,0,.55,1.]))[:3]; combat_mats(); etincelles(P,tv,tuple(cp),120,(0,-.2,1.),1.,(1.5,7.),(.3,.8),seed=3,r=.005); anneau(P,tv,tuple(cp),1.5,.32,ep=.12); lum_de(P,lambda t: 150*math.exp(-max(0,t-tv)*9)*(t>=tv-.02),'#ffb050',tuple(cp+[0,-.8,.1]),.2,'lflip'); fx.braises(60,lambda r,t: cp+np.array([r.gauss(0,.3),r.gauss(0,.3),r.uniform(-.2,.3)]) if t>tv else np.array([0,40.,-40.]),lambda r,p,t: (r.gauss(-.6,.6),r.gauss(0,.5),r.uniform(.6,2.4)),n,seed=6,size=(.006,.016),life=(.4,1.))
    lum_de(P,lambda t: 62.,'#ffcf9c',(-.9,-2.6,ZF+2.2),.5,'lf'); lum_de(P,lambda t: 300.,'#a8c0ff',(.3,-2.4,ZF+4.2),.8,'lg')
    fx.clair(P,s,Vs,13.,nom='clS'); finition(P,chocs=((tv,tuple(cp),.35,(1.,.75,.4)),)); return P
# ------------------------------------------------------------------ n32 : « Huit ! » le Siffleur coupe les cheminées en rondelles
def tranche(h=.36,seed=0):
    """une rondelle de cheminée"""
    return join([souche(h,seed=seed,pots=0,coiffe=False),box(.60,.42,.02,0,1,'suieT' if 'suieT' in mats.DEF else 'sousT').at(0,0,h+.002)])
def n32(X):
    D_=X.dur; tk=C_(X,0); P=toits(X,W=W_,H=H_,lune_=(20,150,74),rl=34,cam=(1.,-5.,ZF+1.)); n=P.n; lum_toits(P,vers=(1.5,0,ZF+1.5)); villeF(P); P.transp=36; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith('souche1')]
    # la cheminée en rondelles
    cx,cy,cz=.62,-.42,ZF-.72; TC=(.16,.32,.48,.60); r=random.Random(4)
    for k in range(5):
        o=bl.obj('rond%d'%k,bl.mesh('rond%d'%k,cache('to_rond%d'%k,lambda k=k: tranche(.36,k)))); z=cz+.36*k; j=5-1-k; tc=TC[j] if j<len(TC) else 99.; v=np.array([-2.4-.5*r.random(),-.5+r.uniform(-.5,.3),.9+.5*r.random()]); sp=(r.uniform(-90,90),r.uniform(-200,-90),r.uniform(-120,120))
        bl.A.mats(o,[T(*(np.array([cx,cy,z])+v*max(0,t-tc)+np.array([0,0,-4.6])*max(0,t-tc)**2))@RX(sp[0]*max(0,t-tc))@RY(sp[1]*max(0,t-tc))@RZ(sp[2]*max(0,t-tc)) for t in P.t]); 
        if tc<9: poussiere(P,3,lambda r,t,z=z: np.array([cx+r.uniform(-.3,.3),cy-.2,z]),lambda r,p,t: np.array([-r.uniform(1.,3.),r.uniform(-.6,.2),r.uniform(-.2,.5)]),tc,tc+.05,size=(.10,.20),life=(.3,.5),op=.5,seed=k,col='#a8867c')
    s=un_souffleur(P,'siffleur',niv=.8,e=14.,rustine=False); g=lambda **k: pose(x=2.62,y=.10,z=SOL,yaw=-84,**k); Qs=suite(s,n,[(0,g(tx=10,nx=-4,sR=70,oR=40,eR=90,sL=20,oL=30,eL=30)),(.40,g(tx=16,nx=4,nz=-4,sR=84,oR=40,eR=80,sL=-10,oL=40,eL=30),.2),(tk-.22,g(tx=-12,nx=-8,hz=0.,sR=-34,oR=66,eR=30,sL=-34,oL=66,eL=30),.16,'back'),(tk+.02,g(tx=-34,nx=-46,sR=120,oR=70,eR=20,sL=120,oL=70,eL=20,gR=20,gL=-10),.05,'out'),(tk+.2,g(tx=-30,nx=-40,sR=170,oR=60,eR=10,sL=160,oL=70,eL=10,gR=40,kR=40,gL=-10),.12)],seed=8,vie=.5)
    for i,p in enumerate(Qs): t=i/FPS; u=max(0,t-tk-.02); p['x']+=4.4*u; p['z']+=7.*u-5.*u*u; p['pitch']=-420*u; pivot(p,1.1)
    joues(Qs,lambda t: 1.35+.10*math.sin(t*50)*(t<.7)-.4*ease(t,tk,tk+.1)); sans_chapeau(Qs,tk+.02); Wq=anime(s,Qs,soft_=()); P.face(s,visage(dict(mouth='o',mo=.4,mw=.05,ba=16,brow=-.03),None,(),((tk-.05,dict(openL=1.3,openR=1.3,ba=-18,brow=.16)),(tk+.02,dict(mouth='teeth',mo=.6,mw=.16,openL=.2,openR=.2)))))
    Wq0=[s.world(p) for p in [{**q_,'j':{}} for q_ in Qs]]; chapeau_vole(P,[{'hat':w['hat']} for w in Wq0],tk+.02,'siffleur',(1.2,-.8,4.6),(420,260))
    mo=P.pts(Wq,'head',(0,-.22,.13),0)
    for j,tc in enumerate(TC): z=cz+.36*(4-j)+.02; lame_air(P,mo,np.array([-3.6,cy-.1,z+.05]),tc,seed=j,R=.62,W=.24,L=3.4)
    fx.mat_time(('soufR','soufD'),n)
    # Plume : court, glisse sur les genoux sous la lame, remonte en uppercut
    c=plume_feu(P,9,tk); tg=.34; te=tk-.30; XY=chemin([(0,(-2.5,-.02,SOL)),(tg,(-1.05,-.02,SOL)),(te,(1.10,-.02,SOL)),(tk,(1.86,.02,SOL+.42)),(tk+.30,(2.05,.02,SOL+1.05)),(9,(2.05,.02,SOL+1.0))])
    Ps=suite(c,n,[(0,pose(yaw=72,tx=22,nz=-20,nx=-10,sR=-40,oR=24,eR=60,sL=40,oL=24,eL=80)),(tg,pose(yaw=74,tx=-44,nz=-16,nx=26,hz=-.42,gR=-26,kR=118,gL=-14,kL=112,fR=30,fL=30,sL=-40,oL=60,eL=20),.10,'out'),(te-.03,pose(yaw=74,tx=-40,nz=-20,nx=24,hz=-.42,gR=-26,kR=118,gL=-14,kL=112,fR=30,fL=30,sL=-50,oL=60,eL=20),.2),(te+.10,pose(yaw=70,tx=30,tz=-30,nz=-20,nx=-10,hz=-.26,gR=60,kR=96,gL=-20,kL=60,sL=40,oL=40,eL=70),.12,'out'),(tk,pose(yaw=78,tx=-16,tz=26,nz=-28,nx=-24,gR=-20,kR=50,gL=24,kL=64,fR=30,fL=30,sL=-30,oL=60,eL=40),.10,'in'),(tk+.2,pose(yaw=84,tx=-24,tz=34,nz=-30,nx=-20,gR=-10,kR=70,gL=34,kL=88,fR=30,fL=30,sL=-20,oL=70,eL=40),.2,'out')],seed=3,vie=.3)
    for i,p in enumerate(Ps): t=i/FPS; p['x'],p['y'],p['z']=XY(t)
    course(Ps,-.2,tg-.02,1.); but=(Wq0[int(round(tk*FPS))-1]['head']@np.array([0,-.16,-.02,1.]))[:3]; KH=[(0,(-.50,.20,.50)),(tg,(-.62,.10,.30),.12),(te+.06,(-.40,.05,.05),.12),(tk+.02,(.06,-.60,.98),.16,'out')]; U=lambda t: dirs(t,[(0,(-.9,.0,.25)),(tg,(-.95,.05,.12),.12),(te+.02,(-.70,-.10,-.70),.12),(tk-.16,(.80,-.10,-.30),.09,'in'),(tk-.07,(.55,.0,.83),.07,'lin'),(tk,(-.15,.10,.98),.18,'out')]); Ws,Mb,Mp=coup(P,c,Ps,KH,U,tk,but,te,tk+.40,rf=(1,0,.3),wind=lambda t,p: np.array([-7.,.6,.6]))
    vt=P.pts(Ws,'torso',(0,0,.55),3.)
    P.camk([(0,(-1.9,-4.9,ZF+.55),(-1.05,.0,ZF+1.20),60,-5),(tg,(-.7,-4.6,ZF+.45),(-.05,0,ZF+1.12),60,-2,'lin'),(te,(1.0,-4.1,ZF+.45),(1.65,0,ZF+1.25),57,2,'lin'),(tk,(1.9,-3.7,ZF+.62),(2.25,0,ZF+1.75),56,-6,'in'),(D_,(2.2,-4.4,ZF+.75),(2.65,.2,ZF+2.35),60,3,'out')],foc=lambda t: vt(t),fs=5.,hand=.6,secousses=((tg,.5,.2),(tk,3.,.4)))
    P.face(c,crie(X,0,HARG,((tg,dict(openL=1.1,openR=1.1,ba=-4,mouth='teeth',mo=.4)),(te,dict(ba=20,openL=.9,openR=.9))))); anneau_saute(P,c,tk,(-.6,-2.6,2.4)); boum(P,tk,but,1.,(.5,-.4,.8),seed=2); etincelles(P,tg+.02,(-.9,-.1,SOL+.02),60,(-1,-.2,.4),.6,(2.,7.),(.2,.5),seed=9); etincelles(P,tg+.22,(.1,-.1,SOL+.02),50,(-1,-.2,.4),.6,(2.,7.),(.2,.5),seed=10,nom='et3')
    lum_de(P,lambda t: 60.,'#ffcf9c',lambda t: np.array([XY(t)[0]+.4,-2.0,ZF+2.0]),.5,'lf'); lum_de(P,lambda t: 90.,'#a8c0ff',(3.0,-2.2,ZF+3.2),.6,'ls')
    finition(P,chocs=((tk,tuple(but),1.),),traits=((tk,D_+.1,.18,dict(c=tuple(but))),)); return P
def C_(X,k):
    """instant du coup numéro k (0 à 7) dans le plan"""
    from montage import C2
    return X.w('e12',None,C2[k],end=True)
# ------------------------------------------------------------------ outils des coups
def nu(P,*noms):
    """cache des morceaux du décor des toits"""
    for o in bpy.data.objects:
        if o.name.split('.')[0] in noms: o.hide_render=True
def tete(Ws,tk,off=(0,-.20,.12)): return (np.asarray(Ws[int(round(tk*FPS))]['head'])@np.array([*off,1.]))[:3]
def vole(Qs,tk,v,tours=(-420.,0.),g=9.,h=.9):
    """après le coup, il s'envole en tournant sur lui-même"""
    for i,p in enumerate(Qs):
        u=max(0,i/FPS-tk)
        if u<=0: continue
        for k,q in zip('xyz',(v[0]*u,v[1]*u,v[2]*u-.5*g*u*u)): p[k]=p.get(k,0.)+q
        p['pitch']=p.get('pitch',0.)+tours[0]*u; p['roll']=p.get('roll',0.)+tours[1]*u; pivot(p,h)
def pris(p): return dict(p,j={k:v for k,v in (p.get('j') or {}).items() if k not in ('hat','hat2')})
AIE=dict(mouth='teeth',mo=.6,mw=.17,openL=.12,openR=.12,ba=-16,brow=.10)
# ------------------------------------------------------------------ n33 : « Sept ! » les Jumeaux se soufflent dessus
def n33(X):
    D_=X.dur; tk=C_(X,1); tb=.20; P=toits(X,W=W_,H=H_,lune_=(-14,150,60),rl=38,cam=(.2,-5.2,ZF+.6)); n=P.n; lum_toits(P,vers=(0,0,ZF+1.)); villeF(P); P.transp=40; nu(P,'souche1','mat','coqp'); J=[]; mo=[]
    for sg,nom in ((-1,'jumG'),(1,'jumD')):
        s=un_souffleur(P,'jumeau',nom=nom,niv=.8,e=9.); q=lambda **k: pose(x=sg*1.02,y=.06,z=SOL,yaw=-sg*60,**k); Qs=suite(s,n,[(0,q(tx=-16,nx=-22,sR=60,oR=50,eR=70,sL=60,oL=50,eL=70)),(tb-.03,q(tx=22,nx=6,sR=-30,oR=60,eR=20,sL=-30,oL=60,eL=20),.07,'back'),(tb+.17,q(tx=-26,nx=-24,hz=.03,sR=110,oR=80,eR=10,sL=110,oL=80,eL=10,gR=24,kR=10,gL=10),.12,'back'),(tk-.10,q(tx=-30,nx=-30,nz=20,sR=150,oR=60,eR=20,sL=130,oL=80,eL=10,gR=34,kR=20,gL=16,kL=30),.2)],seed=5+sg,vie=.6)
        for i,p in enumerate(Qs): t=i/FPS; u=ease(t,tb+.13,tb+.40); p['x']+=sg*.16*u; p['roll']=sg*0.; g=1.95-.75*ease(t,tb-.02,tb+.13)+1.5*ease(t,tb+.15,tb+.28); f=.30*ease(t,tb+.13,tb+.30); p['j']={**(p.get('j') or {}),'joueR':S(g),'joueL':S(g),'robe':S(1+f,1+f,1.),'hat':T(0,0,.26*math.sin(math.pi*min(1,max(0,(t-tb-.12)/.45))))}
        if sg<0:
            for i,p in enumerate(Qs):
                t=i/FPS
                if tk-1e-6<=t<tk+.08: p['sz']=.72; p['sx']=1.2
            vole(Qs,tk+.03,(-5.6,-.4,2.2),(-260.,-520.))
        else: vole(Qs,tk-.10,(3.2,.6,3.4),(-160.,200.),7.)
        W_s=anime(s,Qs,soft_=()); J.append((s,W_s)); mo.append(P.pts(W_s,'head',(0,-.24,.13),0)); P.face(s,visage(dict(mouth='o',mo=.3,mw=.09,ba=14,brow=-.03),None,(),((tb+.15,dict(openL=1.35,openR=1.35,ba=-18,brow=.16,mw=.10,mo=.4)),(tk,AIE if sg<0 else dict(mouth='o'))))) 
    for a,b,k in ((0,1,0),(1,0,1)): __import__('vent').jet_brume(P,mo[a],lambda t,b=b,k=k: mo[b](t)+[0,-.10+.2*k,.04],tb-.02,tb+.40,.05,.24,None,40+k,1.,nom='sjj%d'%k)
    fx.mat_time(('soufR','soufD'),n); but=tete(J[0][1],tk,(0,-.10,.42))
    c=plume_feu(P,8,tk); Ps=suite(c,n,[(0,pose(yaw=6,tx=16,nz=26,hz=-.24,gR=40,kR=84,gL=30,kL=84,sR=40,oR=40,eR=60,sL=40,oL=40,eL=60)),(tb-.06,pose(yaw=0,tx=-4,nx=-14,nz=0,gR=-10,kR=10,gL=-10,kL=10,fR=30,fL=30,sR=150,oR=20,eR=30,sL=160,oL=30,eL=20),.08,'out'),(tb+.14,pose(yaw=-10,tx=14,nx=16,nz=10,gR=70,kR=118,gL=60,kL=110,fR=30,fL=30,sR=150,oR=20,eR=40,sL=60,oL=70,eL=40),.16,'back'),(tk-.12,pose(yaw=-52,tx=34,nx=0,nz=-10,gR=-24,kR=60,gL=46,kL=84,fR=30,fL=30,sL=-30,oL=70,eL=30),.12,'in'),(tk+.10,pose(yaw=-64,tx=40,nx=-10,nz=-8,gR=-40,kR=80,gL=50,kL=100,fR=30,fL=30,sL=-50,oL=70,eL=30),.2,'out')],seed=3,vie=.2)
    for i,p in enumerate(Ps): t=i/FPS; u=max(0,t-tb+.04); v=min(1,u/(tk-tb+.04)); p['x']=lerp(0,-.55,ease(t,tb+.1,tk)); p['y']=-.05; p['z']=SOL+4.0*v*(1-v)*.95+(.62*v if u>0 else 0)
    KH=[(0,(-.40,-.30,.45)),(tb-.04,(-.30,.05,1.10),.12),(tk-.14,(-.14,-.26,1.10),.12),(tk,(-.16,-.62,.50),.13,'out')]; U=lambda t: dirs(t,[(0,(-.6,-.6,.3)),(tb-.04,(-.2,.2,.95),.12),(tk-.24,(.45,.35,.80),.14),(tk-.10,(-.75,-.40,.20),.10,'in'),(tk,(-.55,-.30,-.78),.16,'out')]); Ws,Mb,Mp=coup(P,c,Ps,KH,U,tk,but,tb+.10,tk+.30,rf=(0,1,.3),wind=lambda t,p: np.array([.6,.6,6. if t>tk-.3 else -2.]))
    P.camk([(0,(.30,-5.1,ZF+.52),(0,0,ZF+1.15),60,-3),(tb+.05,(.22,-5.3,ZF+.55),(0,0,ZF+1.45),61,2,'ez'),(tk-.12,(-.2,-5.2,ZF+.60),(-.42,0,ZF+1.60),61,5,'ez'),(tk+.03,(-.75,-4.7,ZF+.70),(-1.00,0,ZF+1.42),59,-8,'out'),(D_,(-.95,-5.1,ZF+.75),(-1.25,0,ZF+1.40),61,-5)],foc=lambda t: np.array([-.3,-.1,ZF+1.4]),fs=5.6,hand=.6,secousses=((tb+.13,1.2,.3),(tk,3.4,.4)))
    P.face(c,crie(X,1,HARG,((.0,dict(gx=.5,ba=6,mouth='o',mo=.2,mw=.08)),(tb+.05,dict(mouth='smile',sm=1.,mw=.26,gx=0.,gy=-.3)),(tk-.16,HARG)))); anneau_saute(P,c,tk,(1.0,-2.6,2.2)); boum(P,tk,but,1.,(-.2,-.5,.8),seed=5); lum_de(P,lambda t: 90.,'#ffcf9c',(.0,-3.0,ZF+2.6),.5,'lf')
    finition(P,chocs=((tk,tuple(but),1.),),traits=((tk,D_+.1,.18,dict(c=tuple(but))),)); return P
# ------------------------------------------------------------------ n34 : « Six ! » l'autre jumeau fait un tour de manège sur la girouette
def n34(X):
    D_=X.dur; tk=C_(X,2); P=toits(X,W=W_,H=H_,lune_=(10,150,76),rl=42,cam=(-1.9,-5.2,ZF+1.2)); n=P.n; lum_toits(P,vers=(-1.9,0,ZF+1.8)); villeF(P); P.transp=30; nu(P,'souche1'); ax=-1.9; zs=ZF+.02+.72*2.10; an=lambda t: -98+430*(1-ease(t,-.25,tk)) if t<tk else -98-900*(t-tk)*math.exp(-(t-tk)*1.2)
    bl.A.mats(P.coq,[P.gir@RZ(an(t)+(0 if t<tk else 0)) for t in P.t])
    s=un_souffleur(P,'jumeau',nom='jumD',niv=.8,e=10.); Qs=suite(s,n,[(0,pose(tx=-6,nx=-8,gR=84,kR=70,gL=84,kL=70,qR=20,qL=20,sR=150,oR=40,eR=20,sL=150,oL=40,eL=20)),(tk-.22,pose(tx=-16,nx=-4,gR=84,kR=50,gL=84,kL=50,qR=26,qL=26,sR=90,oR=60,eR=40,sL=90,oL=60,eL=40),.10,'back')],seed=6,vie=.6); hz_=.30
    for i,p in enumerate(Qs): t=i/FPS; a=an(min(t,tk)); ar=math.radians(a); p['x']=ax+.70*math.cos(ar); p['y']=.70*math.sin(ar); p['z']=zs-hz_; p['yaw']=a; p['roll']=14; g=1.5; p['j']={**(p.get('j') or {}),'joueR':S(g),'joueL':S(g)}
    vole(Qs,tk,(5.2,3.4,5.2),(-520.,180.),7.); sans_chapeau(Qs,tk); W0=[s.world(pris(p)) for p in Qs]; Wq=anime(s,Qs,wind=lambda t,p: np.array([0,0,.2]),soft_=()); chapeau_vole(P,W0,tk,'jumeau',(.6,-1.6,4.2),(500,300)); P.face(s,visage(dict(mouth='smile',sm=1.,mw=.20,mo=.5,openL=.5,openR=.5,ba=-10,brow=.12),None,(),((tk-.22,dict(mouth='o',mo=.5,mw=.10,openL=1.35,openR=1.35,ba=-20,brow=.18)),(tk,AIE)))); but=tete(Wq,tk,(0,-.24,.14))
    c=plume_feu(P,7,tk); x0=ax-1.28; Ps=suite(c,n,[(0,pose(yaw=62,tz=-36,tx=6,nz=-30,hz=-.10,gR=-26,kR=30,gL=30,kL=40,qR=8,qL=8,sL=62,oL=46,eL=34)),(tk-.26,pose(yaw=58,tz=-52,tx=8,nz=-36,hz=-.16,gR=-34,kR=44,gL=36,kL=60,qR=8,qL=8,sL=84,oL=40,eL=16),.24),(tk-.11,pose(yaw=74,tz=30,tx=12,nz=-30,hz=.0,gR=-30,kR=30,gL=26,kL=30,fR=20,fL=10,sL=10,oL=66,eL=40),.11,'in'),(tk+.14,pose(yaw=100,tz=52,tx=4,nz=-40,nx=-14,hz=.0,gR=-20,kR=30,gL=14,kL=20,fR=20,sL=-46,oL=58,eL=46),.26,'out')],seed=3,vie=.3)
    for i,p in enumerate(Ps): t=i/FPS; p['x']=x0+.20*ease(t,tk-.2,tk); p['y']=-.10; p['z']=SOL+.55*math.sin(math.pi*min(1,max(0,(t-tk+.24)/.62)))
    KH=[(0,(-.52,.02,.72)),(tk-.13,(-.10,-.58,.70),.12,'in'),(tk+.02,(.24,-.66,.72),.26,'out')]; U=lambda t: dirs(t,[(0,(-.55,.30,.78)),(tk-.26,(-.80,.45,.40),.14),(tk-.17,(-.30,-.94,.05),.09,'in'),(tk-.08,(.86,-.50,.10),.08,'lin'),(tk,(.30,.80,.52),.26,'out')]); Ws,Mb,Mp=coup(P,c,Ps,KH,U,tk,but,tk-.30,tk+.34,rf=(0,0,1.),gauche=None,coudes=dict(R=(-.6,.3,-.75)))
    P.camk([(0,(ax+.9,-4.6,ZF+.62),(ax-.25,0,ZF+1.50),60,-6),(tk-.16,(ax+.2,-4.7,ZF+.62),(ax-.32,0,ZF+1.55),60,3,'ez'),(tk+.03,(ax+.0,-4.7,ZF+.80),(ax-.10,0,ZF+1.95),60,8,'out'),(D_,(ax+.1,-5.0,ZF+.90),(ax+.30,.2,ZF+2.25),62,4)],foc=lambda t: np.array([ax-.2,-.4,ZF+1.6]),fs=5.6,hand=.5,secousses=((tk,3.4,.4),))
    P.face(c,crie(X,2,HARG,((0,dict(gx=.4,ba=16,mouth='line',mw=.14)),(tk-.2,HARG)))); anneau_saute(P,c,tk,(-.6,-2.6,2.4)); boum(P,tk,but,1.,(.5,.1,.8),seed=8); lum_de(P,lambda t: 80.,'#ffcf9c',(ax-1.4,-2.8,ZF+2.4),.5,'lf'); lum_de(P,lambda t: 90.,'#a8c0ff',(ax+1.4,-2.6,ZF+3.4),.6,'ls')
    finition(P,chocs=((tk,tuple(but),1.),),traits=((tk,D_+.1,.18,dict(c=tuple(but))),)); return P

# ------------------------------------------------------------------ n35 : « Cinq ! » glissade sur une corde à linge en feu, contre le Dandy
def n35(X):
    from cast3 import linge,mats_linge
    from acte6 import papier_feu
    from props import feu_bouffees
    D_=X.dur; tk=C_(X,3); P=toits(X,W=W_,H=H_,lune_=(10,150,62),rl=34,cam=(.6,-5.2,ZF+1.4)); n=P.n; lum_toits(P,vers=(1.,0,ZF+1.8)); villeF(P); P.transp=44; nu(P,'souche1','souche2','mat','coqp','toitB'); xa,xb=-3.7,4.7; xp=lambda t: lerp(-3.0,.86,min(1,t/tk)**1.05) if t<tk else .86+.75*(1-math.exp(-(t-tk)*4)); xd=1.95
    zc=lambda x,t: ZF+1.02+.10*(x-xa)/(xb-xa)-.42*math.sin(math.pi*min(1,max(0,(x-xa)/(xb-xa))))-.26*math.exp(-((x-xp(t))/.95)**2)-(.20*math.exp(-((x-xd)/.8)**2) if t<tk+.03 else .20*math.exp(-((x-xd)/.8)**2)*math.cos((t-tk)*34)*math.exp(-(t-tk)*5))+.02*math.sin(x*3-t*22)
    M('cordeL','#d8c39a',rough=.9,bump='weave',bump_k=.4,bump_d=.004,uvs=20); yc=-.10; G=[]
    for t in P.t: xs=np.linspace(xa,xb,60); G.append(tube([(x,yc,zc(x,t)) for x in xs],.020,8,'cordeL'))
    fx.par_image('corde',G)
    # le linge, qui prend feu sur son passage
    mats_linge(); L=[('drap','linB'),('chemise','linA'),('culotte','linD'),('chaussette','linB'),('chemise','linC'),('culotte','linA'),('drap','linD'),('chaussette','linC'),('chemise','linD'),('culotte','linA')]; T_=[('#d9453a'),('#f3ecdc'),('#e9b84a'),('#d9453a'),('#6fb7cf'),('#f3ecdc'),('#e9b84a'),('#6fb7cf'),('#e9b84a'),('#f3ecdc')]; xl=[-3.15+.62*k for k in range(10)]; td=[]
    for k,((g,m),x) in enumerate(zip(L,xl)):
        q=linge(g,m,k,1.25); mt=papier_feu('lf%d'%k,None,T_[k]); lo,hi=q.bounds(); q.uv=np.stack([(q.v[:,0]-lo[0])/max(.1,hi[0]-lo[0]),(q.v[:,2]-lo[2])/max(.1,hi[2]-lo[2])],1).astype(np.float32); me=bl.mesh('lng%d'%k,q); me.materials.clear(); me.materials.append(mt); o=bl.obj('lng%d'%k,me); h=hi[2]
        tb=next((t for t in P.t if xp(t)>x-.10),99.); td.append(tb); bl.A.mats(o,[T(x,yc-.02,zc(x,t)-h-.01)@RX(10*math.sin(t*9+k)-46*math.exp(-max(0,t-tb)*5)*(t>=tb))@RY(4*math.sin(t*7+k)) for t in P.t]); o['fx']=.5; o['fy']=0.; o['feu']=0.; v=[1.35*max(0,min(1,(t-tb-.02)/.75)) if t>tb else -.2 for t in P.t]; o['feu']=v[0]; bl.A.prop(o,'feu',v)
        for s_ in (-1,1): bl.obj('pince',bl.mesh('pince',join([box(.022,.05,.10,.006,1,'boisP' if 'boisP' in mats.DEF else 'cordeL')])),M=T(x+s_*.15,yc,ZF)).hide_render=True
    def po(r,t):
        B=[k for k in range(10) if td[k]<t<td[k]+.95]
        if not B: return np.array([0,60.,-60.])
        k=r.choice(B); return np.array([xl[k]+r.uniform(-.30,.30),yc+r.uniform(-.05,.05),zc(xl[k],t)-r.uniform(.05,.62)])
    feu_bouffees(150,po,lambda r,p,t: np.array([r.uniform(-1.0,.0),r.uniform(-.2,.2),r.uniform(.9,2.0)]),n,seed=5,size=(.09,.17),grow=2.2,life=(.22,.42),t1=D_); fx.braises(90,po,lambda r,p,t: (r.gauss(-1.0,.5),r.gauss(0,.3),r.uniform(.8,2.4)),n,seed=7,size=(.006,.015),life=(.4,1.))
    lum_de(P,lambda t: 120*min(1,t/.3)*(1+.15*fx.noise1(t*13,3)),'#ff8a34',lambda t: np.array([xp(t)-1.0,-.9,ZF+1.0]),.5,'lfeu')
    # le Dandy, en équilibre
    s=un_souffleur(P,'dandy',niv=.8,e=12.); g=lambda **k: pose(x=xd,y=yc,yaw=-66,**k); Qs=suite(s,n,[(0,g(tx=-6,tz=0,nz=-10,sR=70,oR=100,eR=10,sL=70,oL=100,eL=10,roll=-7)),(.24,g(tx=4,nz=6,sR=40,oR=104,eR=10,sL=100,oL=96,eL=10,roll=8),.2),(.40,g(tx=-18,nx=-26,sR=100,oR=86,eR=20,sL=60,oL=100,eL=10,roll=-3),.14),(.54,g(tx=22,nx=6,sR=-20,oR=76,eR=20,sL=-20,oL=76,eL=20),.07,'back'),(tk-.03,g(tx=18,nx=0,sR=-10,oR=90,eR=20,sL=-10,oL=90,eL=20),.1),(tk+.02,g(tx=-40,nx=-30,sR=140,oR=80,eR=20,sL=140,oL=80,eL=20,gR=40,kR=30),.05,'out')],seed=8,vie=.5)
    for i,p in enumerate(Qs): p['z']=zc(xd,min(i/FPS,tk))+.015
    joues(Qs,lambda t: 1.05+.85*ease(t,.30,.50)-.7*ease(t,.54,.80)); vole(Qs,tk+.02,(4.8,1.2,5.0),(-430.,120.),8.,1.1); sans_chapeau(Qs,tk+.02); W0=[s.world(pris(p)) for p in Qs]; Wq=anime(s,Qs,soft_=()); chapeau_vole(P,W0,tk+.02,'dandy',(1.6,-1.2,4.4),(460,280)); P.face(s,visage(dict(mouth='line',mw=.10,ba=10,brow=.02),None,(),((.24,dict(mouth='o',mo=.3,mw=.09,openL=1.2,openR=1.2)),(tk-.06,dict(openL=1.35,openR=1.35,ba=-20,brow=.18)),(tk+.02,AIE)))); but=tete(Wq,tk,(0,-.24,.10)); mo=P.pts(Wq,'head',(0,-.24,.13),0)
    __import__('vent').jet_brume(P,mo,lambda t: np.array([-4.6,yc-.1,ZF+3.1]),.52,.80,.06,.44,None,61,1.25); fx.mat_time(('soufR','soufD'),n)
    # Plume, en équilibre sur ses semelles, des étincelles sous les pieds
    c=plume_feu(P,6,tk); Ps=suite(c,n,[(0,pose(yaw=74,tx=16,nz=-26,hz=-.20,gR=46,kR=72,gL=-30,kL=44,fL=10,qR=6,sR=-50,oR=60,eR=30,sL=70,oL=60,eL=30)),(.46,pose(yaw=70,tx=52,nz=-20,nx=-40,hz=-.36,gR=62,kR=112,gL=-34,kL=88,fL=20,sR=-60,oR=50,eR=30,sL=20,oL=90,eL=20),.10,'out'),(tk-.12,pose(yaw=66,tz=-34,tx=14,nz=-20,nx=-8,hz=-.14,gR=36,kR=60,gL=-26,kL=40,fL=10,sL=70,oL=50,eL=60),.14),(tk+.10,pose(yaw=92,tz=44,tx=16,nz=-36,nx=-10,hz=-.08,gR=20,kR=40,gL=-30,kL=30,fL=14,sL=-20,oL=80,eL=30),.2,'out')],seed=3,vie=.3)
    for i,p in enumerate(Ps): t=i/FPS; p['x']=xp(t); p['y']=yc; p['z']=zc(xp(t),t)+.02
    KH=[(0,(-.60,.24,.62)),(.46,(-.62,.28,.70),.1),(tk-.12,(-.10,-.58,.66),.11,'in'),(tk+.02,(.22,-.68,.74),.24,'out')]; U=lambda t: dirs(t,[(0,(-.90,.10,.42)),(.46,(-.95,.0,.30),.1),(tk-.18,(-.40,-.90,.15),.10,'in'),(tk-.08,(.90,-.40,.16),.08,'lin'),(tk,(.35,.75,.55),.24,'out')]); Ws,Mb,Mp=coup(P,c,Ps,KH,U,tk,but,tk-.24,tk+.30,rf=(0,0,1.),wind=lambda t,p: np.array([-7.,.4,.8]))
    P.camk([(0,(-2.5,-4.7,ZF+.95),(-2.55,0,ZF+1.42),58,-6),(.46,(-1.0,-4.9,ZF+.85),(-.75,0,ZF+1.45),59,-2,'lin'),(tk-.05,(.4,-4.7,ZF+.95),(.90,0,ZF+1.75),58,3,'lin'),(tk+.04,(1.0,-4.1,ZF+1.05),(1.50,0,ZF+1.95),58,-7,'out'),(D_,(1.3,-4.8,ZF+1.1),(1.95,.2,ZF+2.35),61,-2)],foc=lambda t: np.array([xp(t)+.2,-.2,ZF+1.6]),fs=5.6,hand=.6,secousses=((tk,3.2,.4),))
    P.face(c,crie(X,3,HARG,((0,dict(mouth='smile',sm=1.,mw=.26)),(.44,dict(openL=1.2,openR=1.2,ba=-6,mouth='teeth',mo=.4)),(tk-.15,HARG)))); anneau_saute(P,c,tk,(-.4,-2.6,2.4)); boum(P,tk,but,1.,(.6,-.2,.7),seed=11)
    for j in range(7): te=.02+.11*j; etincelles(P,te,(xp(te)-.05,yc,zc(xp(te),te)+.02),16,(-1.,-.15,.5),.5,(1.6,5.),(.15,.40),seed=70+j,r=.0045,nom='eg%d'%j)
    lum_de(P,lambda t: 60.,'#ffcf9c',lambda t: np.array([xp(t)+.6,-2.6,ZF+2.6]),.5,'lf'); finition(P,chocs=((tk,tuple(but),1.),),traits=((tk,D_+.1,.18,dict(c=tuple(but))),)); return P

# ------------------------------------------------------------------ n36 : « Quatre ! » le plongeon du haut du clocher
def n36(X):
    D_=X.dur; tk=C_(X,4); P=nuit(X,'nuit'); n=P.n; P.transp=44; r=random.Random(6); H0,HK=15.5,1.55; bx,by=.0,-1.2
    zp=lambda t: H0+.55*math.sin(math.pi*min(1,t/.20))*(t<.20)-(H0-HK)*max(0,min(1,(t-.14)/(tk-.14)))**1.55 if t<tk else HK
    # l'angle du clocher, d'où il saute
    import clocher; mats_toits(); clocher.mats_clocher(); g=[]
    for k in range(40):
        z=H0-.55-.44*k
        for x in (-1.55,-.95,-.35,.25,.85,1.45): g.append(soft(.585,.5,.42,.045,'pierK' if (k*3+int(x*7))%4 else 'pierK2',5).at(x+(.29 if k%2 else 0),.30+r.uniform(-.015,.015),z))
    g+=[soft(4.0,.95,.22,.05,'pierK',12).at(0,.18,H0-.16),soft(3.8,.7,.16,.05,'pierK2',12).at(0,.24,H0-.40)]; bl.obj('tour',bl.mesh('tour36',cache('to_tour36b',lambda: join(g))),M=T(bx,by+.62,0))
    # le Gris, en bas, souffle vers le ciel
    s=un_souffleur(P,'gris',niv=.9,e=16.); q=lambda **k: pose(x=bx,y=by-1.15,z=0,yaw=4,**k); Qs=suite(s,n,[(0,q(tx=-20,nx=-38,sR=120,oR=70,eR=30,sL=120,oL=70,eL=30)),(.20,q(tx=-24,nx=-44,sR=60,oR=90,eR=10,sL=60,oL=90,eL=10),.14,'back'),(tk-.02,q(tx=-24,nx=-44,sR=60,oR=90,eR=10,sL=60,oL=90,eL=10),.3),(tk+.02,q(tx=14,nx=10,hz=-.12,gR=40,kR=80,gL=40,kL=80,sR=20,oR=100,eR=10,sL=20,oL=100,eL=10),.03)],seed=8,vie=.6)
    joues(Qs,lambda t: 1.7+.06*math.sin(t*60)-.8*ease(t,tk,tk+.05))
    for i,p in enumerate(Qs):
        t=i/FPS
        if t>=tk-1e-6: u=max(0,t-tk); f=1-.46*math.exp(-u*7)*math.cos(u*22); p['sz']=f; p['sx']=1/math.sqrt(max(.3,f)); p['j']['hat']=T(0,0,-.10)@S(1.18,1.18,.42)
    Wq=anime(s,Qs,soft_=()); P.face(s,visage(dict(mouth='o',mo=.45,mw=.09,ba=16,brow=-.03),None,(),((tk-.14,dict(openL=1.35,openR=1.35,ba=-20,brow=.18)),(tk,AIE)))); but=(np.asarray(Wq[int(round(tk*FPS))-1]['head'])@np.array([0,.02,.46,1.]))[:3]
    ax=[(bx+.10*math.sin(z*1.3),by-1.15+.10*math.cos(z*1.1),z) for z in np.linspace(1.9,17,60)]; M_=[]
    for k,(R0,mt) in enumerate(((1.10,'soufR'),(1.45,'soufD'))): fx.par_image('trombe%d'%k,[fx.vortex(ax,lambda u,R0=R0: R0*(.25+1.0*u**.55),turns=4.5,nr=7,W=.62,mat=mt,ph=-t*13+k,al=lambda u,t=t: np.clip((t*2.6+.05)-u,0,1)*np.minimum(1,6*u)*(1-.80*ease(t,tk-.36,tk-.14))*(1-ease(t,tk,tk+.12))*.9,seed=9+k) for t in P.t])
    fx.mat_time(('soufR','soufD'),n)
    c=plume_feu(P,5,tk); Ps=suite(c,n,[(0,pose(yaw=0,tx=20,hz=-.26,nx=-6,gR=46,kR=92,gL=40,kL=92,sR=-60,oR=40,eR=20,sL=-60,oL=40,eL=20)),(.10,pose(yaw=0,tx=-6,nx=6,gR=-10,kR=10,gL=-14,kL=20,fR=30,fL=30,sR=160,oR=30,eR=20,sL=140,oL=50,eL=20),.10,'out'),(.34,pose(yaw=-10,tx=20,nx=22,nz=6,gR=44,kR=90,gL=-24,kL=72,fR=30,fL=30,sR=160,oR=30,eR=20,sL=70,oL=80,eL=20),.2,'back'),(tk-.12,pose(yaw=-8,tx=-10,nx=22,gR=30,kR=84,gL=-30,kL=88,fR=30,fL=30,sL=130,oL=60,eL=30),.12),(tk+.02,pose(yaw=-4,tx=44,nx=-14,hz=-.10,gR=52,kR=104,gL=-20,kL=84,fR=20,fL=20,sL=-40,oL=80,eL=20),.12,'in')],seed=3,vie=.2)
    for i,p in enumerate(Ps): t=i/FPS; u=ease(t,.10,tk); p['x']=lerp(bx+.25,bx+.05,u); p['y']=lerp(by+.05,by-.75,u)
    for i,p in enumerate(Ps): p['z']=zp(i/FPS)+.16
    KH=[(0,(-.50,.10,.50)),(.12,(-.20,.16,1.16),.14),(tk-.12,(-.10,-.10,1.20),.12),(tk+.0,(.0,-.66,.52),.12,'in')]; U=lambda t: dirs(t,[(0,(-.8,.2,.5)),(.12,(-.2,.3,.93),.14),(tk-.14,(.0,.55,.84),.10),(tk-.02,(.0,-.90,-.10),.12,'in')]); KH[-1]=(tk-.12,(.0,-.66,.52),.12,'in'); KH[-2]=(tk-.30,(-.10,-.10,1.20),.14); Kd=[(0,(-.8,.2,.5)),(.12,(-.2,.3,.93),.14),(tk-.30,(.0,.55,.84),.14),(tk-.12,(.0,-.96,-.06),.12,'in')]; U=lambda t: dirs(t,Kd)
    Ws,Mb,Mp=coup(P,c,Ps,KH,U,tk,but,tk-.30,tk+9,rf=(0,1,.3),gauche=.17,coudes=dict(R=(-.7,.3,-.5),L=(.7,.3,-.5)),wind=lambda t,p: np.array([.3,.6,9.5]) if t<tk else np.array([0,0,-3.]))
    pc=P.pts(Ws,'torso',(0,0,.4),0); P.camk([(0,(bx+1.5,by-3.6,H0+3.2),(bx+.1,by-.2,H0+.35),58,-10),(.22,(bx+1.1,by-3.4,H0+2.6),lambda t: pc(t)+[0,-.1,-.4],60,-6,'ez'),(tk-.10,(bx+.3,by-4.0,5.6),lambda t: pc(t)+[0,-.1,-.7],62,8,'in'),(tk+.03,(bx+.1,by-4.6,2.7),lambda t: np.array([bx,by-.9,1.35]),60,10,'out'),(D_,(bx+.0,by-5.2,2.5),(bx,by-.9,1.45),60,6)],foc=lambda t: pc(t),fs=6.,hand=.4,secousses=((tk,4.6,.5),))
    P.face(c,crie(X,4,HARG,((0,dict(gy=-.6,openL=1.1,openR=1.1,mouth='line',mw=.14)),(.12,dict(mouth='open',mo=.8,mw=.25,gy=-.4))))); anneau_saute(P,c,tk,(.9,-2.4,2.6)); boum(P,tk,but,1.05,(0,-.3,.9),seed=14); [anneau(P,tk+.02+.05*k,(bx,by-1.1,.06),3.2+1.6*k,.45,mat='feuR2',axe=(0,0,1),ep=.20-.05*k,nom='sol%d'%k,seed=k) for k in range(2)]
    pierres(P,tk+.01,(bx,by-1.3,.1),26,(2.2,6.),.8,(.05,.13),seed=5,rayon=.7,axe=(0,-.4,.9),mat='pave1'); poussiere(P,14,lambda r,t: np.array([bx+r.uniform(-.7,.7),by-1.2+r.uniform(-.5,.3),.12]),lambda r,p,t: np.array([(p[0]-bx)*3.4,r.uniform(-1.6,-.2),r.uniform(.2,.9)]),tk,tk+.06,size=(.22,.46),life=(.4,.7),op=.5,seed=4,col='#8d86a8')
    lum_de(P,lambda t: 90.,'#ffcf9c',lambda t: pc(t)+[-1.2,-2.4,1.4],.5,'lf'); lum_de(P,lambda t: 110.,'#a8c0ff',lambda t: pc(t)+[1.8,-1.6,2.6],.6,'ls'); finition(P,chocs=((tk,tuple(but),1.),),traits=((.16,tk,.12,dict(c=lambda t: pc(t)+[0,0,-1.2])),(tk,D_+.1,.18,dict(c=tuple(but))))); return P
# ------------------------------------------------------------------ n37 : « Trois ! » le Ventru sous la cloche : dong
def n37(X):
    import clocher; from clocher import cloche,joug,beffroi
    D_=X.dur; tk=C_(X,5); P=toits(X,W=W_,H=H_,lune_=(3,150,46),rl=40,cam=(.3,-5.4,ZF+1.4)); n=P.n; lum_toits(P,vers=(0,0,ZF+1.4)); villeF(P); P.transp=36; nu(P,'souche1','mat','coqp','toitB'); clocher.mats_clocher(); z0=ZF+.30; HJ=2.62; bl.obj('beffroi',bl.mesh('beffroi',cache('to_beffroi',beffroi)),M=T(0,0,z0))
    ba=lambda t: 3*math.sin(t*9)*(t<tk)+(26*math.sin((t-tk)*8.2)*math.exp(-(t-tk)*.9)+2.2*math.sin((t-tk)*95)*math.exp(-(t-tk)*6) if t>=tk else 0); HC=1.02*1.38; Mj=[T(.10,0,z0+HJ)@RX(-ba(t)*.0)@RY(ba(t)) for t in P.t]; o=bl.obj('joug',bl.mesh('joug',cache('to_joug',joug))); bl.A.mats(o,[m@RX(0) for m in Mj]); o=bl.obj('cloche',bl.mesh('cloche',cache('to_cloche',lambda: cloche(.66,1.02)))); bl.A.mats(o,[m@T(0,0,-HC*1.13)@S(1.38) for m in Mj]); zb=z0+HJ-HC*1.13
    s=un_souffleur(P,'ventru',niv=.8,e=10.); q=lambda **k: pose(x=.10,y=0,z=z0,yaw=-24,**k); Qs=suite(s,n,[(0,q(tx=4,nx=0,sR=20,oR=50,eR=30,sL=20,oL=50,eL=30)),(tk+.02,q(tx=0,nx=-10,sR=80,oR=80,eR=10,sL=80,oL=80,eL=10),.05,'out')],seed=8,vie=1.4)
    for i,p in enumerate(Qs): t=i/FPS; u=max(0,t-tk); p['x']+=.05*math.sin(t*17)*(t<tk)+(.07*math.sin(u*120)*math.exp(-u*2.4) if u>0 else 0); p['yaw']+=9*math.sin(t*13)*(t<tk); p['z']+=.05*abs(math.sin(t*17))*(t<tk); p['sz']=.86
    vole(Qs,tk+.10,(2.2,-1.6,1.6),(-90.,260.),6.); joues(Qs,lambda t: 1.6-.5*ease(t,tk,tk+.1)); anime(s,Qs,soft_=()); P.face(s,visage(dict(mouth='o',mo=.3,mw=.09,ba=-10,brow=.10,openL=1.2,openR=1.2),None,(),((tk,AIE),)))
    but=np.array([.10-.66*1.38*.74,-.42,zb+.62]); c=plume_feu(P,4,tk); Ps=suite(c,n,[(0,pose(yaw=78,tx=20,nz=-20,sR=-40,oR=24,eR=60,sL=40,oL=24,eL=80)),(tk-.32,pose(yaw=70,tz=-54,tx=10,nz=-30,gR=-30,kR=70,gL=40,kL=70,fR=20,sL=70,oL=60,eL=40),.16),(tk-.11,pose(yaw=74,tz=36,tx=14,nz=-24,gR=-24,kR=50,gL=30,kL=50,fR=20,fL=10),.11,'in'),(tk+.12,pose(yaw=60,tz=14,tx=-18,nz=-30,nx=-16,gR=-10,kR=60,gL=20,kL=70,fR=20,fL=20,sR=70,oR=60,eR=40,sL=90,oL=70,eL=30),.16,'out')],seed=3,vie=.3); XY=chemin([(0,(-2.65,-.70,z0)),(tk-.30,(-1.70,-.66,z0)),(tk,(-1.30,-.60,z0+.42)),(tk+.34,(-1.75,-.62,z0+.02)),(9,(-1.75,-.62,z0))])
    for i,p in enumerate(Ps): t=i/FPS; p['x'],p['y'],p['z']=XY(t); p['x']+=.035*math.sin((t-tk)*150)*math.exp(-(t-tk)*4)*(t>tk); p['nz']+=9*math.sin((t-tk)*130)*math.exp(-(t-tk)*4)*(t>tk)
    course(Ps,-.2,tk-.30,1.); KH=[(0,(-.46,.20,.52)),(tk-.32,(-.56,.18,.70),.16),(tk-.13,(-.10,-.58,.60),.12,'in'),(tk+.02,(-.05,-.50,.80),.12,'out')]; Kd=[(0,(-.9,.0,.25)),(tk-.32,(-.80,.45,.40),.16),(tk-.17,(-.20,-.94,.20),.09,'in'),(tk-.08,(.92,-.30,.10),.08,'lin'),(tk+.02,(.60,-.60,.55),.14,'out')]; U=lambda t: dirs(t,Kd); Ws,Mb,Mp=coup(P,c,Ps,KH,U,tk,but,tk-.30,tk+.30,rf=(0,0,1.))
    P.camk([(0,(-1.3,-5.4,z0+1.05),(-1.15,0,z0+1.45),61,-5),(tk-.05,(-.2,-4.9,z0+1.05),(-.35,0,z0+1.50),59,2,'ez'),(tk+.04,(.0,-4.3,z0+1.15),(-.30,0,z0+1.50),58,-4,'out'),(D_,(.2,-4.9,z0+1.20),(-.10,0,z0+1.50),60,-2)],foc=lambda t: np.array([-.4,-.4,z0+1.5]),fs=6.,hand=.5,secousses=((tk,4.2,.6),))
    P.face(c,crie(X,5,HARG,((tk+.10,dict(mouth='wavy',mw=.2,openL=1.2,openR=.5,ba=-10)),))); anneau_saute(P,c,tk,(-.2,-2.4,2.6)); boum(P,tk,but,.9,(-.6,-.5,.6),seed=17); M('sonOr','#ffd36a',emi='#ffc24a',emi_k=2.2)
    for k in range(4): anneau(P,tk+.03+.075*k,(.10,-.2,zb+.55),2.6+.5*k,.42,mat='feuR2',ep=.10,nom='son%d'%k,seed=k,a=.9-.12*k)
    poussiere(P,8,lambda r,t: np.array([r.uniform(-1.6,1.6),r.uniform(-1.2,-.2),z0+2.4]),lambda r,p,t: np.array([r.uniform(-.2,.2),r.uniform(-.2,0),r.uniform(-1.6,-.5)]),tk,tk+.10,size=(.10,.22),life=(.5,.8),op=.4,seed=4,col='#b8b0cc')
    lum_de(P,lambda t: 90.,'#ffcf9c',(-1.2,-3.4,z0+2.4),.5,'lf'); lum_de(P,lambda t: 120.,'#a8c0ff',(1.6,-3.0,z0+3.0),.6,'ls'); lum_de(P,lambda t: 40.,'#ffb060',(.4,-1.0,z0+.4),.3,'lb'); finition(P,chocs=((tk,tuple(but),1.),),traits=((tk,D_+.1,.18,dict(c=tuple(but))),)); return P

# ------------------------------------------------------------------ n38 : « Deux ! » l'Éternueur, interrompu juste à temps
def n38(X):
    from acte6 import place_lune,facade
    from props import feuilles
    D_=X.dur; tk=C_(X,6); P=place_lune(X,(0,-9.,1.4),18.,50); n=P.n; nu(P,*{o.name.split('.')[0] for o in bpy.data.objects if o.name.startswith('mais')}); P.transp=40; en=facade(P,0.); fo=lambda t: ease(t,.0,tk-.05)*(t<tk)+math.exp(-(t-tk)*6)*math.cos((t-tk)*30)*(t>=tk); bl.A.mats(en,[T(1.10,0,3.30)@RX(-26*fo(t)+3*math.sin(t*40)*fo(t)) for t in P.t]); bl.A.mats(bpy.data.objects['guirF'],[T(0,-.46,4.44)@RX(-34*fo(t)+5*math.sin(t*38)*fo(t)+4*math.sin(t*3.6))@T(0,.46,0) for t in P.t]); st=bpy.data.objects['store']; bl.A.mats(st,[T(0,-.10,2.72)@RX((3.0*math.sin(t*46)-7)*fo(t))@T(0,.10,-2.72) for t in P.t])
    ex,ey=.62,-2.05; s=un_souffleur(P,'eternueur',niv=.9,e=10.); q=lambda **k: pose(x=ex,y=ey,z=0,yaw=-30,**k); Qs=suite(s,n,[(0,q(tx=-8,nx=-8,sR=70,oR=60,eR=80,sL=70,oL=60,eL=80)),(.16,q(tx=-14,nx=-16,sR=90,oR=80,eR=50,sL=90,oL=80,eL=50),.10,'back'),(.44,q(tx=-19,nx=-22,hz=.04,sR=110,oR=90,eR=30,sL=110,oL=90,eL=30),.12,'back'),(tk-.12,q(tx=-24,nx=-26,hz=.06,sR=120,oR=96,eR=20,sL=120,oL=96,eL=20),.12,'back'),(tk+.02,q(tx=-40,nx=-52,sR=150,oR=70,eR=10,sL=150,oL=70,eL=10,gR=40,kR=30),.05,'out')],seed=8,vie=.6)
    gn=lambda t: 1+.55*ease(t,.12,.22)+.55*ease(t,.40,.52)+.5*ease(t,tk-.16,tk-.04) if t<tk else .7
    for i,p in enumerate(Qs): t=i/FPS; k=.35+1.2*(t/tk)**2 if t<tk else 0; p['nz']+=k*3.*math.sin(t*88); p['nx']+=k*2.*math.sin(t*71); g=1.1+.75*ease(t,.1,tk-.05)-.6*ease(t,tk,tk+.08); p['j']={**(p.get('j') or {}),'joueR':S(g),'joueL':S(g),'nez':S(gn(t)+.10*math.sin(t*66)*(t<tk)),'robe':S(1+.26*ease(t,.1,tk-.05)-.2*ease(t,tk,tk+.1),1+.26*ease(t,.1,tk-.05)-.2*ease(t,tk,tk+.1),1.)}
    vole(Qs,tk+.02,(4.6,-.6,6.0),(-460.,90.),9.); sans_chapeau(Qs,tk+.02); W0=[s.world(pris(p)) for p in Qs]; Wq=anime(s,Qs,soft_=()); chapeau_vole(P,W0,tk+.02,'eternueur',(.2,-.8,6.2),(380,240)); ik=int(round(tk*FPS)); but=np.asarray(Wq[ik]['nez'])[:3,3]+np.array([-.02,-.05,-.03]); P.face(s,visage(dict(mouth='open',mo=.45,mw=.13,openL=.30,openR=.30,ba=-14,brow=.12),None,(),((.40,dict(mo=.75,mw=.16,openL=.12,openR=.12,ba=-20,brow=.18)),(tk-.10,dict(mo=1.,mw=.18,openL=1.2,openR=1.2)),(tk+.02,AIE))))
    # tout est aspiré vers son nez
    bn=lambda t: np.asarray(Wq[min(n-1,max(0,int(round(t*FPS))))]['head'])[:3,3]+np.array([-.12,-.30,.12])
    def pv(r,t): a=r.uniform(0,6.28); d=r.uniform(1.6,3.2); return bn(min(t,tk-.05))+np.array([d*math.cos(a),-.5+.7*d*math.sin(a)*.4,.75*d*math.sin(a)])
    feuilles(46,lambda r,t: pv(r,t) if t<tk-.2 else np.array([0,60.,-60.]),lambda r,p,t: (bn(t)-p)*2.6,n,seed=6,size=(.03,.06),life=(.3,.45),t1=D_)
    # Plume rebondit sur le store et remonte sous le nez
    c=plume_feu(P,3,tk); tr=.30; XY=chemin([(0,(-1.5,-.35,3.55)),(tr,(-.72,-.62,2.34)),(tr+.22,(-.55,-1.7,3.0)),(tk-.17,(-.42,-2.45,.05)),(tk,(-.16,-2.55,.30)),(tk+.34,(-.20,-2.65,.75)),(9,(-.2,-2.65,.7))]); Ps=suite(c,n,[(0,pose(yaw=30,tx=10,nx=10,gR=50,kR=80,gL=40,kL=90,fR=20,fL=20,sR=60,oR=60,eR=30,sL=100,oL=70,eL=20)),(tr,pose(yaw=30,tx=26,nx=0,hz=-.28,gR=60,kR=110,gL=50,kL=112,sR=-30,oR=60,eR=30,sL=-30,oL=60,eL=30),.08,'out'),(tr+.10,pose(yaw=40,tx=30,nx=20,gR=100,kR=125,gL=100,kL=125,fR=30,fL=30,sR=60,oR=30,eR=80,sL=70,oL=30,eL=80),.10,'out'),(tk-.19,pose(yaw=48,tz=-34,tx=34,nx=-24,hz=-.34,gR=70,kR=112,gL=-10,kL=84,sL=40,oL=50,eL=60),.12,'out'),(tk,pose(yaw=62,tz=24,tx=-14,nx=-26,nz=-14,hz=.0,gR=-16,kR=40,gL=30,kL=64,fR=30,fL=26,sL=-30,oL=70,eL=30),.13,'in')],seed=3,vie=.2)
    for i,p in enumerate(Ps): t=i/FPS; p['x'],p['y'],p['z']=XY(t); p['pitch']=360*ease(t,tr+.02,tk-.22)*(t<tk-.20); pivot(p,.8)
    KH=[(0,(-.50,.16,.60)),(tk-.19,(-.42,.06,.06),.14),(tk-.03,(.04,-.60,.92),.16,'out')]; Kd=[(0,(-.8,.3,.4)),(tk-.22,(-.60,.05,-.80),.14),(tk-.13,(.45,-.60,-.40),.07,'in'),(tk-.06,(.62,-.20,.72),.06,'lin'),(tk,(.0,.1,.99),.2,'out')]; U=lambda t: dirs(t,Kd); Ws,Mb,Mp=coup(P,c,Ps,KH,U,tk,but,tk-.20,tk+.36,rf=(0,1,.3),wind=lambda t,p: np.array([1.4,-.6,2.]))
    P.camk([(0,(-.4,-6.6,1.25),(-.15,-1.2,2.05),58,-5),(tr+.05,(-.3,-6.5,1.10),(.0,-1.4,1.95),58,-2,'ez'),(tk-.08,(-.1,-6.1,.85),(.18,-1.9,1.55),56,3,'ez'),(tk+.03,(.1,-5.4,.80),(.25,-1.9,1.80),57,-7,'out'),(D_,(.2,-6.2,.95),(.45,-1.7,2.55),62,-3)],foc=lambda t: np.array([.2,-2.2,1.6]),fs=6.,hand=.5,secousses=tuple((q,.35,.12) for q in (.14,.42))+((tk,3.6,.45),))
    aspire2(P,lambda t: bn(t)+[0,-.02,-.05],.0,tk-.16,R=2.1,prof=1.1,nr=7,W=.38,seed=80,mask=degage(P,[(c,Ws)],.30,.60)); P.face(c,crie(X,6,HARG,((0,dict(mouth='line',mw=.14)),(tk-.2,HARG)))); anneau_saute(P,c,tk,(-.9,-2.4,2.6)); boum(P,tk,but,1.,(.3,-.3,.9),seed=20); poussiere(P,10,lambda r,t: but+np.array([r.uniform(-.2,.2),-.1,r.uniform(-.1,.2)]),lambda r,p,t: np.array([r.uniform(-1.6,1.6),r.uniform(-1.4,-.2),r.uniform(.4,2.2)]),tk+.02,tk+.08,size=(.12,.28),life=(.35,.6),op=.45,seed=4,col='#e8e4f4')
    lum_de(P,lambda t: 110.,'#ffc890',(-1.4,-4.4,2.8),.5,'lf'); lum_de(P,lambda t: 110.,'#a8c0ff',(2.2,-4.0,3.2),.6,'ls'); finition(P,chocs=((tk,tuple(but),1.),),traits=((tk,D_+.1,.18,dict(c=tuple(but))),)); return P
# ------------------------------------------------------------------ n39 : « Un ! » ses doigts sont déjà en cire
def n39(X):
    D_=X.dur; tk=C_(X,7); tc=.46; tt=lambda t: tk+(t-tk)*(.30 if t<tk+.45 else 0)+(.135+(t-tk-.45)*.9 if t>=tk+.45 else 0) if t>tk else t; P=toits(X,W=W_,H=H_,lune_=(6,150,64),rl=58,cam=(.1,-6.4,ZF+1.4)); n=P.n; lum_toits(P,vers=(.3,0,ZF+1.6)); villeF(P); P.transp=44; nu(P,'souche1','mat','coqp')
    s=un_souffleur(P,'prune',niv=.9,e=12.); q=lambda **k: pose(x=1.75,y=.10,z=SOL,yaw=-76,**k); Qs=suite(s,n,[(0,q(tx=-10,nx=-14,sR=60,oR=70,eR=50,sL=60,oL=70,eL=50)),(.66,q(tx=-24,nx=-28,sR=100,oR=86,eR=20,sL=100,oL=86,eL=20),.14,'back'),(.80,q(tx=22,nx=-16,sR=-30,oR=70,eR=20,sL=-30,oL=70,eL=20),.07,'back'),(tk+.0,q(tx=16,nx=-22,sR=-20,oR=80,eR=20,sL=-20,oL=80,eL=20),.1),(tk+.08,q(tx=-44,nx=-40,sR=140,oR=80,eR=20,sL=140,oL=80,eL=20,gR=30,kR=30),.20,'out')],seed=8,vie=.5); joues(Qs,lambda t: 1.2+.75*ease(t,.50,.74)-.35*ease(t,.80,tk)-.4*ease(t,tk,tk+.2))
    for i,p in enumerate(Qs):
        u=max(0,tt(i/FPS)-tk)
        if u>0: p['x']+=5.6*u; p['y']+=2.6*u; p['z']+=6.4*u-3.6*u*u; p['pitch']=-520*u; pivot(p,.95)
    sans_chapeau(Qs,tk); W0=[s.world(pris(p)) for p in Qs]; Wq=anime(s,Qs,soft_=()); P.face(s,visage(dict(mouth='o',mo=.3,mw=.09,ba=16,brow=-.03),None,(),((tk-.10,dict(openL=1.35,openR=1.35,ba=-20,brow=.18)),(tk+.03,AIE)))); but=tete(Wq,tk,(0,-.24,.12)); mo=P.pts(Wq,'head',(0,-.24,.13),0)
    ch=bl.obj('chv',bl.mesh('chv',cone_plie(**TYPES['prune']['hat']))); m0=np.asarray(W0[int(round(tk*FPS))-1]['hat']); mr=m0.copy(); mr[:3,3]=0; bl.A.mats(ch,[T(*(m0[:3,3]+np.array([.7,-.5,4.6])*max(0,tt(t)-tk)-np.array([0,0,3.2])*max(0,tt(t)-tk)**2))@RX(420*max(0,tt(t)-tk))@RZ(200*max(0,tt(t)-tk))@mr for t in P.t]); bl.A.hide(ch,[1. if t>=tk else 0. for t in P.t])
    # la main devient cire, il serre les dents, il saute
    c=plume_feu(P,2,tk,fort=2.2); XY=chemin([(0,(-1.55,-.10,SOL)),(tc,(-1.55,-.10,SOL)),(tc+.16,(-1.05,-.10,SOL)),(tk-.18,(.10,-.16,SOL+1.05)),(tk,(.72,-.18,SOL+.92)),(tk+.45,(.80,-.18,SOL+.98)),(tk+.80,(.66,-.10,SOL)),(9,(.66,-.10,SOL))])
    Ps=suite(c,n,[(0,pose(yaw=22,tx=4,nz=-34,nx=16,ny=-6,gR=14,kR=24,gL=-10,kL=20)),(.24,pose(yaw=22,tx=-2,nz=-36,nx=14,ny=-8,gR=14,kR=24,gL=-10,kL=20),.1,'back'),(tc-.06,pose(yaw=54,tx=24,nz=-18,nx=-10,hz=-.22,gR=50,kR=92,gL=-20,kL=70,sL=-40,oL=40,eL=40),.12,'back'),(tc+.18,pose(yaw=70,tx=6,nx=-10,tz=-40,nz=-14,gR=-34,kR=60,gL=56,kL=92,fR=30,fL=30,sL=80,oL=60,eL=30),.14,'out'),(tk-.12,pose(yaw=74,tx=6,nx=-8,tz=36,nz=-30,gR=-20,kR=72,gL=36,kL=80,fR=30,fL=30,sL=-20,oL=70,eL=30),.12,'in'),(tk+.02,pose(yaw=86,tx=2,nx=-14,tz=50,nz=-40,gR=-16,kR=70,gL=30,kL=78,fR=30,fL=30,sL=-30,oL=80,eL=20),.5,'out'),(tk+.70,pose(yaw=58,tx=34,nx=-24,hz=-.30,nz=-20,gR=62,kR=106,gL=-6,kL=88,sL=-40,oL=60,eL=20),.14,'back')],seed=3,vie=.3)
    for i,p in enumerate(Ps): t=i/FPS; p['x'],p['y'],p['z']=XY(t); p['yaw']+=360*ease(t,tc+.12,tk-.06)
    KH=[(0,(-.60,-.34,.60)),(tc-.06,(-.56,.10,.60),.12),(tk-.13,(-.10,-.58,.64),.12,'in'),(tk+.01,(.24,-.66,.74),.5,'out'),(tk+.70,(-.40,-.40,.50),.16)]; Kd=[(0,(-.42,-.30,.86)),(tc-.08,(-.85,.35,.38),.12),(tk-.19,(-.30,-.94,.10),.10,'in'),(tk-.09,(.90,-.42,.12),.09,'lin'),(tk,(.35,.70,.62),.5,'out'),(tk+.70,(-.75,-.50,.40),.16)]; U=lambda t: dirs(t,Kd); Ws,Mb,Mp=coup(P,c,Ps,KH,U,tk,but,tk-.30,tk+.80,rf=(0,0,1.),chaud=lambda t: .12+.88*ease(t,tc,tk-.1)*(1-ease(t,tk+.4,tk+.9)),wind=lambda t,p: np.array([-3.*(t<tk),.6,1.]))
    for k,(j,a) in enumerate((('handR',.0),('foreR',.10),('armR',99.))):
        if j in c.ob: bl.A.prop(c.ob[j],'wax',[1.15*ease(t,a,a+.22) for t in P.t])
    hm=P.pts(Ws,'handR',(0,0,-.05),3.); pc=P.pts(Ws,'torso',(0,0,.5),2.)
    P.camk([(0,lambda t: hm(0)+[.10,-1.75,.16],lambda t: hm(0)+[.20,0,.20],46,-6),(.30,lambda t: hm(0)+[.12,-1.62,.14],lambda t: hm(0)+[.20,0,.20],45,-4,'ez'),(tc+.10,(-.5,-4.6,ZF+.62),(-.60,0,ZF+1.45),58,4,'ez'),(tk-.05,(.65,-5.2,ZF+.75),(.95,0,ZF+2.05),59,-3,'ez'),(tk+.04,(.9,-4.7,ZF+.95),(1.05,0,ZF+2.20),57,-9,'out'),(tk+.45,(1.2,-4.9,ZF+1.05),(1.15,0,ZF+2.25),57,-5,'lin'),(D_,(.7,-4.7,ZF+.85),(.72,0,ZF+1.55),56,0,'ez')],foc=lambda t: hm(t) if t<tc-.05 else pc(t),fs=5.,hand=.4,secousses=((tk,4.4,.55),(tk+.80,1.2,.25)))
    __import__('vent').jet_brume(P,mo,lambda t: np.array([-3.6,-.1,ZF+1.0]),.78,tk+.02,.06,.62,None,91,1.,mask=degage(P,[(c,Ws)],.34,.64))
    P.face(c,crie(X,7,HARG,((0,dict(mouth='o',mo=.3,mw=.09,gx=-.6,gy=-.45,ba=-10,brow=.12,openL=1.25,openR=1.25)),(tc-.10,HARG),(tk+.62,dict(mouth='teeth',mo=.35,mw=.2,ba=12))))); anneau_saute(P,c,tk,(.4,-1.5,1.5),2.4,2.2); boum(P,tk,but,1.35,(.6,.1,.7),seed=23,lum=240.,ns=220); etincelles(P,.10,tuple(hm(.10)),26,(0,-.3,.8),.9,(.4,1.4),(.2,.5),seed=5,r=.0028,nom='ec')
    poussiere(P,8,lambda r,t: np.array([.66+r.uniform(-.3,.3),-.2,SOL+.04]),lambda r,p,t: np.array([(p[0]-.66)*4,r.uniform(-.8,-.1),r.uniform(.2,.7)]),tk+.80,tk+.86,size=(.14,.28),life=(.35,.6),op=.5,seed=4,col='#7d8fc0')
    lum_de(P,lambda t: 60. if t>tc else 26.,'#ffcf9c',lambda t: pc(t)+[-1.0,-2.4,1.0],.5,'lf'); lum_de(P,lambda t: 120.,'#a8c0ff',(2.4,-2.2,ZF+3.4),.6,'ls'); finition(P,chocs=((tk,tuple(but),1.),),traits=((tk,tk+.55,.20,dict(c=tuple(but))),)); return P

def main_doigt(mat='gant',s=-1,l=1.):
    """un poing, l'index tendu"""
    g=[soft(.105*l,.045*l,.105*l,.020*l,mat,8).at(0,0,-.050*l)]
    for i in range(4):
        ix=i==(3 if s<0 else 0); x=(-.039+.026*i)*l; L=(.092 if ix else .066)*l; a=3 if ix else 78; Q=[np.array([x,0,-.095*l])]; an=math.radians(a*.6)
        for k in range(3): Q.append(Q[-1]+np.array([0,-math.sin(an),-math.cos(an)])*L*(.52,.42,.34)[k]); an+=math.radians(a)
        q=smoothpts(Q,9); g.append(tube(q,np.linspace(.0150 if ix else .0138,.0115,len(q))*l,10,mat))
    Q=[(-s*.045*l,-.005*l,-.030*l),(-s*.066*l,-.040*l,-.070*l),(-s*.030*l,-.062*l,-.098*l)]; q=smoothpts(Q,9); g.append(tube(q,np.linspace(.0165,.0125,len(q))*l,10,mat)); return join(g)
def le_dixieme(P,niv=.35,e=5.,nom='sf_dix'):
    """le dixième, en cape noire, la main droite prête à désigner"""
    from cast3 import neuf
    import acte2 as A2
    def b(q): neuf(q,'dixieme'); q.geo['handR']=[main_doigt('gant',-1)]
    c=Char(nom,b,mk=False); c.rond=True; c.make(); A2.lanterne(P,c,niv,e=e); return c
def bras_croises(Qs,f=lambda t: 1.,D=(-.30,-.30,.30),G=None):
    """les bras croisés sur la poitrine ; f(t) = 1 croisés, 0 : la main droite va en D (et la gauche en G si donné)"""
    for i,p in enumerate(Qs):
        u=f(i/FPS); A,B=np.array([.17,-.29,.44]),np.array([-.17,-.33,.36]); p['ikR']=L3(np.array(D,float),A,u)+np.array([0,-.10*math.sin(math.pi*u),0]); p['elR']=(-.7,-.1,-.7); p['ikL']=B if G is None else L3(np.array(G,float),B,u); p['elL']=(.7,-.1,-.7)
def main_cire(c,n,k=1.15):
    """depuis le dernier coup, sa main droite est en cire jusqu'au coude"""
    for j in ('handR','foreR'): bl.A.prop(c.ob[j],'wax',[k]*n)
# ------------------------------------------------------------------ n40 : « Un anneau. Un Souffleur. J'adore les maths. »
def n40(X):
    t0=X.w('e14'); t1=X.w('e14','Un',n=1); t2=X.w('e14',"J'adore"); tm=X.w('e14','maths'); D_=X.dur; P=toits(X,W=W_,H=H_,lune_=(16,150,58),rl=36,cam=(.0,-5.,ZF+1.2)); n=P.n; lum_toits(P,vers=(0,0,ZF+1.5)); villeF(P); P.transp=24; nu(P,'souche1','mat','coqp')
    c=plume_feu(P,1,None,taille=.42,e=20.); q=lambda **k: pose(x=0,y=0,z=SOL,**k); souf=lambda t: .5+.5*math.sin(t*10)
    Ps=suite(c,n,[(0,q(yaw=16,tx=22,nx=12,nz=-6,hz=-.10,gR=24,kR=40,gL=-6,kL=34,sR=30,oR=26,eR=60,sL=44,oL=20,eL=70)),(t0-.04,q(yaw=10,tx=2,nx=-6,nz=14,hz=-.02,gR=10,kR=14,gL=-6,kL=12,sR=30,oR=26,eR=60,sL=150,oL=24,eL=52)),(t1-.06,q(yaw=-6,tx=8,nx=-2,nz=-10,hz=-.03,gR=16,kR=22,gL=-8,kL=16,sR=84,oR=10,eR=14,sL=50,oL=24,eL=80),.18,'back'),(t2-.04,q(yaw=6,tx=-4,nx=-10,nz=10,ny=8,hz=0.,gR=6,kR=10,gL=-6,kL=8,sR=60,oR=44,eR=128,sL=30,oL=54,eL=88),.22,'back'),(tm+.02,q(yaw=6,tx=-6,nx=-14,nz=-4,ny=-6,hz=0.,gR=6,kR=10,gL=-6,kL=8,sR=60,oR=44,eR=128,sL=30,oL=54,eL=88),.2,'back')],seed=3,vie=.8)
    for i,p in enumerate(Ps): t=i/FPS; k=1-ease(t,.5,1.2); p['tx']+=3.5*k*math.sin(t*13); p['hz']=p.get('hz',0)+.012*k*math.sin(t*13+1)
    KH=[(0,(-.42,-.34,.44)),(t1-.06,(-.44,-.56,.60),.18,'back'),(t2-.04,(-.34,-.20,.72),.22,'back')]; Kd=[(0,(-.35,-.30,-.88)),(t0,(-.45,-.20,-.80),.2),(t1-.06,(-.52,-.82,.12),.18,'back'),(t2-.04,(-.66,.52,.54),.22,'back')]; U=lambda t: dirs(t,Kd); A_=arme_m(c,Ps,KH,U,None,None); Ws=anime(c,Ps,wind=lambda t,p: np.array([-1.7,.5,.5])); Mb,Mp=bat_poele(Ws,A_,(0,0,1.),auto=False); poele_(P,Mp,None,lambda t: .22)
    main_cire(c,n)
    P.face(c,dit(X,'e14',OE_(mouth='teeth',mo=.3,mw=.18,ba=6,openL=.95,openR=.95),(.10,t1-.10),((t0-.03,dict(ba=2,gy=.1)),(t1-.05,dict(ba=16,brow=-.02,gx=-.1)),(t2-.03,dict(ba=4,brow=.05,openL=.72,openR=.95,sm=.7,gx=.1)),(tm+.10,dict(openL=0.,openR=.95,mouth='smile',sm=1.,mw=.26)))))
    lum_de(P,lambda t: 60.,'#ffcf9c',(-1.0,-2.6,ZF+2.2),.5,'lf'); lum_de(P,lambda t: 110.,'#a8c0ff',(1.8,-2.0,ZF+3.),.6,'ls'); hd=P.pts(Ws,'head',(0,0,.2),2.4)
    P.camk([(0,(.40,-4.2,ZF+1.30),lambda t: hd(t)+[.04,0,-.06],52,4),(t1-.06,(.26,-3.1,ZF+1.50),lambda t: hd(t)+[.03,0,.06],50,2,'ez'),(t1+.14,(-.10,-3.4,ZF+1.40),lambda t: hd(t)+[-.06,0,.02],52,-5,'back'),(t2-.05,(-.14,-3.3,ZF+1.42),lambda t: hd(t)+[-.05,0,.03],52,-4,'lin'),(tm+.05,(.16,-2.5,ZF+1.62),lambda t: hd(t)+[.0,0,.10],48,3,'ez'),(D_,(.20,-2.35,ZF+1.64),lambda t: hd(t)+[.0,0,.10],47,3)],foc=lambda t: hd(t)+[0,-.24,0],fs=3.6,hand=.6); finition(P); return P
# ------------------------------------------------------------------ n41 : le dixième lève lentement un doigt
def n41(X):
    D_=X.dur; P=toits(X,W=W_,H=H_,lune_=(-75,140,60),rl=44,cam=(.2,-4.6,ZF+1.0)); n=P.n; lum_toits(P,vers=(0,0,ZF+1.5)); villeF(P); nu(P,'souche1','mat','coqp'); s=le_dixieme(P); q=lambda **k: pose(x=0,y=0,z=SOL,yaw=10,**k); Qs=suite(s,n,[(0,q(tx=0,nx=10)),(.16,q(tx=3,nx=4,nz=-6),.55,'ez')],seed=8,vie=.35); bras_croises(Qs,lambda t: 1-ease(t,.16,.66),(-.30,-.84,.66)); Wq=anime(s,Qs,etoffe=1.4,wind=lambda t,p: np.array([-2.6,.6,.5])); P.face(s,visage(dict(mouth='line',mw=.09),None,())); hm=P.pts(Wq,'handR',(0,0,-.10),2.); hd=P.pts(Wq,'head',(0,0,.2),2.)
    P.camk([(0,(1.5,-4.4,ZF+.75),(.0,0,ZF+1.75),50,-3),(.40,(1.75,-3.5,ZF+1.0),lambda t: hd(t)*.55+hm(t)*.45+[0,0,.10],50,-2,'ez'),(D_,(1.70,-2.9,ZF+1.25),lambda t: hd(t)*.55+hm(t)*.45+[0,0,.10],50,-1,'ez')],foc=lambda t: L3(hd(t)+[0,-.2,0],hm(t),ease(t,.45,.75)),fs=3.2,hand=.4); lum_de(P,lambda t: 70.,'#8fb0ff',(-1.6,-2.4,ZF+2.6),.6,'lf'); lum_de(P,lambda t: 24.,'#ffb070',(1.2,-1.6,ZF+1.2),.3,'lc'); finition(P); return P
# ------------------------------------------------------------------ n42 : « Re-bonsoir. »
def n42(X):
    tv=X.w('v06'); te=X.w('v06',end=True); D_=X.dur; P=toits(X,W=W_,H=H_,lune_=(12,150,62),rl=36,cam=(.4,-3.8,ZF+1.4)); n=P.n; lum_toits(P,vers=(0,0,ZF+1.5)); villeF(P); nu(P,'souche1','mat','coqp'); s=un_souffleur(P,'chef',niv=.9,e=14.); q=lambda **k: pose(x=.10,y=0,z=SOL,yaw=14,**k); Qs=suite(s,n,[(0,q(tx=26,nx=22,nz=-10,sR=36,oR=30,eR=80,sL=40,oL=30,eL=80)),(.06,q(tx=6,nx=2,nz=12,ny=6,sR=36,oR=36,eR=88,sL=40,oL=36,eL=88),.20,'back'),(tv+.12,q(tx=14,nx=10,nz=-6,ny=-8,sR=132,oR=32,eR=82,sL=50,oL=70,eL=40),.20,'back'),(tv+.36,q(tx=11,nx=7,nz=5,ny=7,sR=136,oR=24,eR=40,sL=52,oL=70,eL=36),.17,'ez'),(tv+.58,q(tx=14,nx=10,nz=-5,ny=-6,sR=132,oR=32,eR=82,sL=50,oL=70,eL=40),.17,'ez'),(tv+.80,q(tx=11,nx=7,nz=5,ny=7,sR=136,oR=24,eR=40,sL=52,oL=70,eL=36),.17,'ez'),(te-.02,q(tx=18,nx=16,nz=-10,ny=-11,hz=-.02,sR=128,oR=34,eR=88,sL=58,oL=60,eL=70),.20,'back')],seed=8,vie=.6); joues(Qs,lambda t: 1.10+.05*math.sin(t*7)); Wq=anime(s,Qs,etoffe=1.4,wind=lambda t,p: np.array([-1.6,.5,.5]))
    P.face(s,visage(dict(mouth='smile',mw=.17,sm=.9,openL=0,openR=0,brow=.12,ba=-6),Voix(X.mots('v06')),(),((te+.06,dict(mouth='smile',sm=1.,mw=.20,openL=.8,openR=.0)),))); c=plume_feu(P,1,None,taille=.40,e=14.); Ps=suite(c,n,[(0,pose(x=-.46,y=-.95,z=ZF-.40,yaw=150,tx=2,nz=10)),(.16,pose(x=-.50,y=-1.0,z=ZF-.42,yaw=168,tx=-14,nx=-16,nz=6,sR=50,oR=50,eR=50,sL=50,oL=50,eL=50),.14,'back')],seed=3,vie=.6); anime(c,Ps,wind=lambda t,p: np.array([-1.6,.5,.5])); main_cire(c,n)
    hd=P.pts(Wq,'head',(0,0,.2),2.); P.camk([(0,(-.10,-4.4,ZF+1.05),lambda t: hd(t)+[-.10,0,-.10],52,-4),(.22,(-.05,-3.7,ZF+1.15),lambda t: hd(t)+[-.06,0,-.02],50,3,'back'),(D_,(.10,-3.0,ZF+1.35),lambda t: hd(t)+[-.04,0,.04],46,2,'ez')],foc=lambda t: hd(t)+[0,-.24,0],fs=3.0,hand=.5); lum_de(P,lambda t: 80.,'#ffcf9c',(-1.0,-2.4,ZF+2.0),.5,'lf'); lum_de(P,lambda t: 110.,'#a8c0ff',(1.8,-2.0,ZF+3.),.6,'ls'); finition(P); return P
# ------------------------------------------------------------------ n43 : il souffle dans un chapeau vide : pop, pop, pop, pop
def pop(P,G,m,M0,t0,seed=0,hat=None):
    """un Souffleur se regonfle : du chapeau posé au personnage debout"""
    o=bl.obj('pop%d'%seed,G[m]); L=[]
    for t in P.t:
        u=t-t0
        if u<0: L.append(M0@S(.001)); continue
        k=back(t,t0,t0+.20,2.4); w=math.exp(-u*7)*math.sin(u*46); L.append(M0@T(0,0,.0)@RZ(30*(1-min(1,u/.2)))@RY(9*w)@S(k*(1-.16*w)*(.55+.45*min(1,u/.16)),k*(1-.16*w)*(.55+.45*min(1,u/.16)),max(.001,k*(1+.20*w))))
    bl.A.mats(o,L); bl.A.hide(o,[1. if t>=t0 else 0. for t in P.t]); return o
def n43(X):
    D_=X.dur; T0=(.52,.80,1.04,1.24,1.42,1.58,1.72); P=toits(X,W=W_,H=H_,lune_=(16,150,60),rl=36,cam=(.4,-4.8,ZF+1.2)); n=P.n; lum_toits(P,vers=(.6,0,ZF+1.4)); villeF(P); P.transp=36; nu(P,'souche1','mat','coqp'); s=un_souffleur(P,'chef',niv=.9,e=14.); xh=-1.25; q=lambda **k: pose(x=xh,y=.02,z=SOL,yaw=52,**k)
    Qs=suite(s,n,[(0,q(tx=-10,nx=-14,sR=70,oR=24,eR=96,sL=70,oL=24,eL=96)),(.30,q(tx=26,nx=26,sR=66,oR=10,eR=86,sL=66,oL=10,eL=86),.10,'back'),(.62,q(tx=10,nx=4,nz=16,sR=96,oR=70,eR=20,sL=96,oL=70,eL=20),.16,'back'),(1.0,q(tx=-6,nx=-8,nz=20,sR=130,oR=60,eR=20,sL=130,oL=60,eL=20),.3)],seed=8,vie=.6); joues(Qs,lambda t: 1.1+.85*ease(t,.0,.24)-.9*ease(t,.34,.60)); Wq=anime(s,Qs,etoffe=1.3); P.face(s,visage(dict(mouth='o',mo=.3,mw=.09,ba=12,brow=-.02),None,(),((.62,dict(mouth='smile',sm=1.,mw=.2,ba=-6,brow=.10)),)))
    G=sbires(P.D,GUET,'pop',face=dict(mouth='smile',sm=.9,mw=.18,ba=8,openL=0,openR=0)); PL=[(-.30,.0,SOL,1,'siffleur'),(.62,.0,SOL,2,'jumeau'),(1.45,.0,SOL,8,'jumeau'),(2.35,.0,SOL,3,'ventru'),(.15,1.8,ZF-.5,0,'dandy'),(1.10,1.8,ZF-.5,6,'eternueur'),(2.05,1.8,ZF-.5,7,'gris')]
    for k,((x,y,z,m,g),t0) in enumerate(zip(PL,T0)):
        pop(P,G,m,T(x,y,z)@RZ(14*math.sin(k*2.3)),t0,k); h=bl.obj('cha%d'%k,bl.mesh('cha%d'%k,cone_plie(**TYPES[g]['hat']))); bl.A.mats(h,[T(x,y,z+.02+(.0 if t<t0-.10 else -.03*math.sin((t-t0+.10)/.10*math.pi)))@RZ(k*50)@RX(6*math.sin(t*50)*(t0-.12<t<t0)) for t in P.t]) if y<1 else None; bl.A.hide(h,[1. if (t<t0 and y<1) else 0. for t in P.t])
        poussiere(P,4,lambda r,t,x=x,y=y,z=z: np.array([x+r.uniform(-.3,.3),y-.2,z+r.uniform(.1,1.2)]),lambda r,p,t: np.array([r.uniform(-1.5,1.5),r.uniform(-.9,-.1),r.uniform(.0,.8)]),t0,t0+.05,size=(.12,.26),life=(.3,.5),op=.5,seed=k,col='#c8d2f2'); 
    mo=P.pts(Wq,'head',(0,-.24,.13),0); [__import__('vent').jet_brume(P,mo,lambda t,x=PL[k][0],a=a: np.array([x,-.05,SOL+.16+a]),T0[k]-.22,T0[k]+.03,.04,.27,None,60+k,.95,nom='gon%d'%k,av=.12,mat='brumeC') for k,a in ((0,0),(1,0),(2,0),(3,0))]; fx.mat_time(('soufR','soufD'),n)
    P.camk([(0,(-.7,-4.0,ZF+.85),(-.90,0,ZF+1.35),56,-5),(T0[0]-.05,(-.60,-4.1,ZF+.75),(-.78,0,ZF+1.30),56,-3,'ez'),(T0[1],(-.10,-4.9,ZF+.70),(-.20,0,ZF+1.50),57,0,'back'),(T0[3],(.45,-5.9,ZF+.65),(.42,0,ZF+1.65),59,2,'ez'),(D_,(.60,-6.6,ZF+.65),(.52,0,ZF+1.70),60,3)],foc=lambda t: np.array([-.6,-.1,ZF+1.3]),fs=5.,hand=.5,secousses=tuple((q,.6,.14) for q in T0)); lum_de(P,lambda t: 90.,'#ffcf9c',(-.6,-3.0,ZF+2.4),.5,'lf'); lum_de(P,lambda t: 240.,'#a8c0ff',(2.0,-3.0,ZF+3.6),.7,'ls'); finition(P); return P
# ------------------------------------------------------------------ n44 : « Ils se regonflent. » Ils inspirent. Noir.
def n44(X):
    t0=X.w('e15'); te=X.w('e15',end=True); D_=X.dur; ti=te+.28; tn_=D_-.30; P=toits(X,W=W_,H=H_,lune_=(0,150,66),rl=48,cam=(0,-4.2,ZF+1.1)); n=P.n; lum_toits(P,vers=(0,0,ZF+1.5)); villeF(P); P.transp=80; nu(P,'souche1','mat','coqp'); GA=sbires(P.D,GUET,'gu',face=dict(mouth='smile',sm=.9,mw=.18,ba=12,openL=0,openR=0)); INS=[pose(tx=-9,nx=13,sR=96,oR=78,eR=26,sL=96,oL=78,eL=26)]; GB=sbires(P.D,INS,'ins2',face=dict(mouth='o',mo=1.15,mw=.18,ba=18,brow=.04,openL=0,openR=0))
    PL=[(-1.45,1.0,ZF-.10,1),(1.45,1.0,ZF-.10,7),(-.72,1.25,ZF-.05,2),(.72,1.25,ZF-.05,8),(-2.2,1.6,ZF-.3,3),(2.2,1.6,ZF-.3,6),(-1.15,2.4,ZF+.35,0),(1.15,2.4,ZF+.35,9),(0,2.1,ZF+.55,4),(-.1,3.1,ZF+1.0,5)]
    for k,(x,y,z,m) in enumerate(PL):
        if m==5: continue
        for nom,G_,vis in (('a',GA,lambda t: t<ti+.02*k),('b',GB,lambda t: t>=ti+.02*k)): o=bl.obj('dix%s%d'%(nom,k),G_[m]); bl.A.mats(o,[T(x,y,z+(1-back(t,-.3+.04*k,.0+.04*k,2.))*-.6)@RZ(-math.degrees(math.atan2(x,y+3)))@RX(1.4*math.sin(t*2.4+k)+(9*ease(t,ti+.1,tn_)))@S((1+.20*ease(t,ti+.02*k,tn_)) if nom=='b' else 1.,(1+.20*ease(t,ti+.02*k,tn_)) if nom=='b' else 1.,(1+.06*ease(t,ti+.02*k,tn_)) if nom=='b' else 1.) for t in P.t]); bl.A.hide(o,[1. if vis(t) else 0. for t in P.t])
    vi=lambda t: ease(t,ti,ti+.25); mkv=None; c=plume_feu(P,1,None,taille=.42,e=22.,nom='plume',vel=[np.array([5.*math.sin(t*33)*vi(t),4.*vi(t),0.]) for t in P.t]); q=lambda **k: pose(x=0,y=-.55,z=pente(-.55),yaw=0,**k); Ps=suite(c,n,[(0,q(tx=4,nz=34,nx=-4,yaw_=0) if False else q(tx=4,nz=36,nx=-4,sR=30,oR=30,eR=60,sL=30,oL=30,eL=60)),(t0-.02,q(tx=2,nz=-6,nx=2,sR=30,oR=30,eR=60,sL=30,oL=30,eL=60),.18,'back'),(te+.06,q(tx=2,nz=-30,nx=-4,sR=40,oR=40,eR=60,sL=40,oL=40,eL=60),.18,'back'),(ti+.10,q(tx=20,nz=0,nx=-8,hz=-.10,gR=30,kR=50,gL=-24,kL=44,sR=70,oR=50,eR=80,sL=70,oL=50,eL=80),.16,'back')],seed=3,vie=.7); Ws=anime(c,Ps,wind=lambda t,p: np.array([-1.4*(1-vi(t)),.4+9.5*vi(t),.4+1.2*vi(t)])); main_cire(c,n)
    P.face(c,dit(X,'e15',OE_(mouth='line',mw=.13,ba=-8,brow=.08,openL=1.12,openR=1.12),(.5,),((0,dict(gx=.55)),(t0-.03,dict(gx=0.,gy=0.)),(te+.05,dict(gx=-.55,mouth='wavy',mw=.18)),(ti+.10,dict(gx=0.,openL=1.3,openR=1.3,ba=-18,brow=.16,mouth='teeth',mo=.4,mw=.2)))))
    fx.mat_time(('soufR','soufD'),n); hd=P.pts(Ws,'head',(0,0,.2),2.4); lum_de(P,lambda t: 60.*(1-.9*ease(t,ti+.2,tn_)),'#ffcf9c',(-.9,-3.0,ZF+2.0),.5,'lf'); lum_de(P,lambda t: 300.,'#a8c0ff',(.4,-2.2,ZF+4.6),.8,'ls')
    P.camk([(0,(-.35,-3.7,ZF+1.02),lambda t: hd(t)+[0,0,.30],52,-4),(te,(.20,-3.4,ZF+1.02),lambda t: hd(t)+[0,0,.30],52,2,'lin'),(ti+.12,(.10,-4.3,ZF+.72),lambda t: hd(t)+[0,.2,.48],56,0,'back'),(tn_+.12,(.0,-6.9,ZF+.62),lambda t: hd(t)+[0,.2,.50],33.5,3,'in'),(D_,(.0,-7.1,ZF+.62),lambda t: hd(t)+[0,.2,.50],32.5,3)],foc=lambda t: hd(t)+[0,-.24,0],fs=4.6,hand=.6,secousses=((ti+.05,.6,.3),)); mkv=degage(P,[(c,Ws)],.36,.66); [souffle2(P,(sg*.5,-7.4,ZF+1.0),(sg*.55,1.3,ZF+2.25),ti-.02,D_+.3,2.0,.10,4,.24,seed=30+j,tours=.62*sg,vit=-.75*sg,k=.80,nom='ins%d'%j,asp=True,mats_=('ventJ','ventD'),mask=mkv) for j,sg in enumerate((-1,1))]; P.gf=lambda t: dict(fade=1-ease(t,tn_,D_-.06)); P._gf0=True; fx.clair(P,c,Ws,24.,nom='clP'); finition(P); return P

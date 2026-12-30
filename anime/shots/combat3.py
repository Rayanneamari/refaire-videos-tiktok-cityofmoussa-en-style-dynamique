"""Épisode 2 : les combats sur les toits."""
from toits import *
from acte1 import W_,H_
from acte2 import froid
from acte4 import cache_perso,lum_de,moyeu
from combat2 import souffleur_joues
from cast3 import *
from scipy.interpolate import PchipInterpolator as PI
def chemin(K):
    """chemin lissé sans dépassement : [(t,(x,y,z))] -> fonction"""
    a=np.array([k[0] for k in K],float); f=PI(a,np.array([k[1] for k in K],float)); return lambda t: f(min(max(t,a[0]),a[-1]))
# ------------------------------------------------------------------ n14 : la roue de feu coupe le souffle, le chapeau sur le nez
def n14(X):
    P=toits(X,W=W_,H=H_); n=P.n; lum_toits(P,vers=(3.6,0,ZF+2.)); tb=.62; tk=1.58; tl=2.08; zC=ZF+.55+.12; SB=np.array([5.75,.78,zC-.80])
    # le Souffleur, sur l'autre pente
    s=souffleur2(P,.8,joues=True,accordeon=True,e=14.); bz=lambda a,b: dict(sR=a,oR=b,sL=a,oL=b); q=dict(x=SB[0],y=SB[1],z=SB[2])
    A=pose(**q,yaw=-66,tx=-10,nx=-14,**bz(10,20),eR=30,eL=30); B=pose(**q,yaw=-72,tx=12,nx=-12,sR=66,oR=30,eR=84,sL=66,oL=30,eL=84); C_=pose(**q,yaw=-60,tx=18,nx=26,**bz(-30,62),eR=20,eL=20,hz=-.10); E1=pose(**q,yaw=-48,tx=-10,ty=10,nx=-6,nz=10,**bz(96,66),eR=36,eL=30); E2=pose(**q,yaw=-34,tx=6,ty=-12,nx=8,nz=-10,sR=140,oR=60,eR=20,sL=60,oL=80,eL=10)
    Pq=suite(s,n,[(0,A),(tb-.10,B,.12,'out'),(tk,C_,.05,'out'),(tk+.30,E1,.28),(tk+.62,E2,.26)],seed=8,vie=.5); hatb=lambda t: ease(t,tk-.01,tk+.045); reb=lambda t: .10*math.exp(-(t-tk-.05)*7)*math.cos((t-tk-.05)*34) if t>tk+.05 else 0.
    for i,p in enumerate(Pq):
        t=i/FPS; k=1. if t>=tk-.012 else 0.; f=ein(t,tk+.86,tk+1.42); g=1.+.30*ease(t,tb-.34,tb-.10)*(1-ease(t,tb+.02,tk-.1)); jj=S(1e-3) if k else np.eye(4); j2=T(0,0,.10*(1-ease(t,tk-.01,tk+.07)))@RY(7*math.sin((t-tk)*11)*math.exp(-(t-tk)*2.2))@S(1-.5*reb(t),1-.5*reb(t),1+1.6*reb(t)) if k else S(1e-3); p['j']={**(p.get('j') or {}),'hat':jj,'hat2':j2,'joueR':S(g),'joueL':S(g)}; p['sz']=1-.16*k*(1-ease(t,tk+.05,tk+.22)); p['roll']=p.get('roll',0)+34*f+5*math.sin((t-tk)*9)*(t>tk)*(1-f); p['pitch']=p.get('pitch',0)-62*f; p['x']+=1.1*f; p['y']+=1.5*f; p['z']-=3.2*f*f
    Wq=anime(s,Pq,soft_=()); P.face(s,visage(dict(mouth='o',mo=.34,mw=.10,ba=-4),None,(),((tb-.04,dict(mo=.62,mw=.12,ba=16,brow=-.04)),(tk+.02,dict(mouth='wavy',mo=.3,mw=.18)))))
    # Suie : le faîte, la souche, l'envol, le coup, le salto arrière
    KX=[(0,(-2.7,0,ZF+.13)),(.42,(1.2,0,ZF+.13)),(.56,(2.35,-.50,ZF-.95+1.55+.47)),(.64,(2.50,-.46,ZF+1.13)),(.92,(3.55,-.15,ZF+2.55)),(1.18,(4.05,.05,ZF+2.86)),(1.40,(4.40,.25,ZF+2.72)),(tk,(4.72,.52,ZF+2.12)),(tk+.09,(4.72,.50,ZF+2.20)),(tk+.26,(4.52,.16,ZF+2.36)),(tl,(4.42,-.02,zC+.0)),(9,(4.42,-.02,zC+.0))]; XY=chemin(KX)
    c=suie_allumee(P,taille=.40,r=.070,e=26.); R0=dict(yaw=78,nz=-38,ny=4); J0=pose(**R0,hz=-.14,tx=34,nx=-24,gR=58,kR=70,gL=-6,kL=50,sR=-40,oR=24,eR=50,sL=44,oL=22,eL=70); RU=pose(**R0,tx=30,nx=-20,sR=-50,oR=20,eR=40,sL=40,oL=20,eL=80); F1=pose(**R0,tx=26,nx=-28,gR=64,kR=96,gL=-34,kL=26,fL=40,fR=20,ikR=(-.44,.26,.26),ikL=(.40,-.36,.52)); F2=pose(yaw=76,nz=-34,ny=6,tx=-20,nx=-8,gR=-24,kR=84,gL=14,kL=98,fR=36,fL=36,ikR=(-.12,.02,.96),ikL=(.10,.06,.90),elR=(-.9,.2,.1),elL=(.9,.2,.1))
    F3=pose(yaw=78,nz=-18,tx=44,nx=-30,gR=-34,kR=40,gL=20,kL=60,fR=40,fL=36,ikR=(-.08,-.60,.34),ikL=(.08,-.56,.26),elR=(-.8,.2,-.4),elL=(.8,.2,-.4)); F4=pose(yaw=60,tx=26,nx=6,gR=82,kR=110,gL=78,kL=112,fR=20,fL=20,ikR=(-.40,-.30,.30),ikL=(.34,-.34,.16)); L1=pose(yaw=16,hz=-.24,tx=36,tz=-10,nx=-30,nz=4,gR=60,kR=84,qR=22,gL=22,kL=66,qL=24,ikR=(-.44,-.14,.34),ikL=(.44,-.36,.10)); L2=pose(yaw=6,tx=-4,ty=6,tz=-8,nx=-5,nz=2,ny=13,gR=5,gL=-6,qR=9,qL=10,ikR=(-.38,-.24,.44),elR=(-.9,.1,-.5),ikL=(.35,-.10,.10),elL=(.95,.35,0))
    Ps=suite(c,n,[(0,RU),(.42,J0,.12,'out'),(.62,F1,.14,'out'),(1.02,F2,.26,'ez'),(tk-.10,F3,.10,'in'),(tk+.09,F4,.12,'out'),(tl-.03,L1,.09,'out'),(tl+.16,L2,.30)],seed=2,vie=.6); flip=lambda t: -360*ease(t,tk+.08,tl-.02)
    for i,p in enumerate(Ps):
        t=i/FPS; p['x'],p['y'],p['z']=XY(t); p['pitch']=24*ease(t,.62,.80)*(1-ease(t,1.0,1.30))+16*ease(t,tk-.10,tk)*(1-ease(t,tk+.02,tk+.16))+flip(t); pivot(p,.80)
    course(Ps,-.25,.46,1.05); an=lambda t: 700*t+2100*max(0,min(t,1.45)-.30)+500*max(0,t-1.45); ab=lambda t: ease(t,.66,.84)*(1-ease(t,1.40,1.56)); axe=lambda t: RZ(-44*ab(t))@RY(-68*ab(t))
    he=bl.obj('heri',bl.mesh('heri',herisson())); KA=[(0,(-.25,.62,.55)),(.60,(-.25,.62,.55)),(.80,(-.30,.90,.20)),(1.02,(-.1,.80,.45)),(1.34,(0,.86,.50)),(tk-.07,(0,-.10,1.)),(tk,(0,-.90,-.02)),(tk+.10,(0,-.95,.25)),(tl-.05,(-.3,-.2,.9)),(tl+.24,(-.12,.74,.66)),(9,(-.12,.74,.66))]; ax=chemin(KA)
    # le coup tombe exactement sur la pointe du chapeau
    ik=int(round(tk*FPS)); W0=[c.world(p) for p in Ps]; hz_=(Wq[ik-1]['hat']@np.array([0,0,.93,1.]))[:3]; w=W0[ik]; R=w['torso'][:3,:3]/np.linalg.norm(w['torso'][:3,:3],axis=0); z=R@np.asarray(ax(tk)); z/=np.linalg.norm(z); bout=(w['handR']@np.array([0,-.01,-.085,1.]))[:3]+z*1.20; dv=hz_+[0,0,.10]-bout; print('correction du coup : %s'%np.round(dv,2))
    for i,p in enumerate(Ps):
        t=i/FPS; u=ease(t,1.10,tk)*(1-ease(t,tk+.10,tl-.06)); p['x']+=dv[0]*u; p['y']+=dv[1]*u; p['z']+=dv[2]*u
    Ws=anime_suie(P,c,Ps,an,axe=axe,souple=1.1); en_main(c,he,P,Ws,'R',ax,(1,.2,0)); spirale(P,c,-.2,.72,.30,.17); spirale(P,c,tk-.18,tk-.02,.15,.22,nom='sp2',a=1.2,cote=(1,.2,.25)); bouclier(P,c,.60,1.46,.78)
    P.face(c,visage(dict(mouth='teeth',mo=.6,mw=.24,ba=16,brow=-.03,gx=-.25,gy=.0),None,(tl+.62,),((1.02,dict(mouth='open',mo=.95,mw=.25,ba=18)),(tk+.10,dict(mouth='smile',sm=1.,mw=.24,happy=0.)),(tl+.10,dict(mouth='smile',sm=1.,mw=.27,ba=6,brow=.03,gx=.0,gy=.02)))))
    vt=P.pts(Ws,'torso',(0,0,.55),3.2); vh=P.pts(Ws,'head',(0,-.05,.25),2.2)
    ca=lambda dx,dy,dz: (lambda t: vt(t)+np.array([dx,dy,dz])); md=lambda k: (lambda t: vt(t)*(1-k)+np.array([5.55,.45,ZF+1.75])*k); P.camk([(0,ca(.55,-4.0,-.35),ca(.75,0,.30),50,-6),(.50,ca(-.10,-4.5,-1.00),ca(.75,0,.50),56,-3),(.90,(3.35,-6.0,ZF+1.05),md(.46),60,5,'lin'),(1.38,(3.75,-5.5,ZF+1.25),md(.46),57,8,'lin'),(tk+.02,(4.45,-4.1,ZF+2.05),(5.10,.3,ZF+2.55),54,-5,'in'),(tk+.26,(4.10,-4.5,ZF+1.75),(4.95,0,ZF+2.20),58,2,'out'),(tl+.05,(3.78,-4.1,zC+.72),(4.74,0,zC+1.30),54,3),(P.dur,(3.68,-3.30,zC+1.00),(4.66,0,zC+1.40),51,-2)],foc=lambda t: vt(t),fs=3.6,secousses=((.44,.35,.15),(tk,1.5,.45),(tl,.6,.25)),hand=.45)
    # le souffle, coupé net par la roue
    mo=P.pts(Wq,'head',(0,-.24,.13),0); whl=moyeu(c,(0,0,.0),9.); te=1.44; souffle_jet(P,mo,lambda t: whl(t)+[.45,0,0],tb,te,.03,.62,9,.22,seed=2,vit=3.2,k=1.1); G=[]
    for q_ in range(6):
        a=2*math.pi*q_/6+.4; e=np.array([0,math.cos(a),math.sin(a)]); souffle_jet(P,lambda t,e=e: whl(t)+[.20,0,0]+e*.42,lambda t,e=e: whl(t)+[-2.7,0,0]+e*1.75,tb+.12,te+.04,.05,.36,4,.17,seed=20+q_,vit=2.4,tours=1.1,k=.85,nom='sc%d'%q_)
    fx.mat_time(('soufR','soufD'),n); fx.braises(80,lambda r,t: whl(t)+np.array([r.uniform(-.2,.2),r.uniform(-.5,.5),r.uniform(-.6,.6)]) if tb+.08<t<te else np.array([0,40.,-40.]),lambda r,p,t: (-r.uniform(3,9),r.gauss(0,2.4),r.gauss(.4,2.4)),n,seed=6,size=(.008,.022),life=(.25,.7))
    combat_mats(); etincelles(P,.02,(-2.5,0,ZF+.14),50,(-1,0,.4),.5,(2.,7.),(.2,.5),seed=1); etincelles(P,.45,(1.3,0,ZF+.14),60,(-1,-.2,.5),.5,(2.,8.),(.2,.5),seed=2); etincelles(P,tk,tuple(hz_),190,(0,-.2,.5),1.,(3.,13.),(.3,.9),seed=3,r=.0065); eclat_etoile(P,tk,tuple(hz_-[0,0,.26]),1.35,seed=2); anneau(P,tk,tuple(hz_-[0,0,.26]),2.6,.34); pierres(P,tk+.02,(5.6,.2,zC-.1),12,(1.5,4.5),.8,(.05,.13),seed=4,mat='ardo'); etincelles(P,tl,(4.42,-.1,zC),46,(0,-.2,.5),.9,(1.5,5.),(.2,.5),seed=7)
    poudre=lambda t0,x,y,z,k,sd: bouffees(k,lambda r,t: (x+r.uniform(-.2,.2),y,z),lambda r,p,t: (r.uniform(-1.4,1.4),r.uniform(-.8,.2),r.uniform(.1,.6)),n,mat='poussiere',seed=sd,size=(.08,.18),grow=2.,life=(.4,.8),t0=t0,t1=t0+.04,op=.5); poudre(.44,1.25,-.05,ZF+.12,5,3); poudre(tl,4.42,-.1,zC+.05,7,4)
    if getattr(P.D,'ft',None): [fx.flicker(o,n,T(*p)@S(q_),1,i) for i,(o,p,q_) in enumerate(P.D.ft)]
    lum_de(P,lambda t: 90*ease(t,tb,tb+.08)*(1-ease(t,te,te+.12)),'#a9c8ff',lambda t: whl(t)*.45+mo(t)*.55+np.array([0,-.5,0]),.25,'lsou'); lum_de(P,lambda t: 700*math.exp(-max(0,t-tk)*20)*(t>=tk-.02),'#ffc070',tuple(hz_+[-.2,-1.1,.2]),.2,'lcoup')
    lum_de(P,lambda t: 62*ease(t,tl-.1,tl+.15),'#ffcf9c',(3.55,-2.1,zC+1.75),.45,'lface'); lum_de(P,lambda t: 30*(1-ease(t,tl-.1,tl+.1)),'#ffb878',lambda t: vt(t)+np.array([-.2,-1.5,.5]),.35,'lvol')
    finition(P,chocs=((tk,tuple(hz_),1.),),encres=((tk,2,0),),traits=((.66,1.36,.09,dict(c=lambda t: whl(t))),),rads=((tk,tk+.2,.05),)); return P

# ================================================================ COMBAT 1, LES YEUX FERMÉS
import cast2,ville
from combat2 import arme_m,bat_poele
from combat2 import poele as poele_
SOL=ZF+.13
def frappe(c,Ps,KH,U,tk,but,r0,r1,gauche=None,coudes=None,rf=(0,1,.2)):
    """bras et poêle : le centre du plat touche exactement `but` à tk (le corps se décale entre r0 et r1) ; renvoie les axes"""
    A=arme_m(c,Ps,KH,U,gauche,coudes); ik=int(round(tk*FPS)); _,Mp=bat_poele([c.world(p) for p in Ps],A,rf); dv=np.asarray(but,float)-Mp[ik][:3,3]; print('coup : décalage %s'%np.round(dv,2))
    for i,p in enumerate(Ps): t=i/FPS; u=ease(t,r0,tk)*(1-ease(t,tk+.10,r1)); p['x']+=dv[0]*u; p['y']+=dv[1]*u; p['z']+=dv[2]*u
    return A
def tremble(t,t0,a,f=19.,k=5.): return a*math.sin(2*math.pi*f*(t-t0))*math.exp(-(t-t0)*k) if t>=t0 else 0.
def suie_aveugle(P,**k):
    cast2.LUN['yeux']=True
    try: return suie_allumee(P,**k)
    finally: cast2.LUN['yeux']=False
def villeF(P): [fx.flicker(o,P.n,T(*p)@S(q_),1,i) for i,(o,p,q_) in enumerate(P.D.ft)] if getattr(P.D,'ft',None) else None
PB=(-.12,1.12,ZF+1.12)                                                          # le Bâilleur, perché
PIV=np.array([PB[0]+.33,PB[1],ZF+.12])                                              # la cheminée casse là et bascule vers la droite
def perchoir(P,chute=None):
    """la cheminée sur laquelle il s'est posé ; chute(t) : angle du morceau qui bascule (degrés)"""
    if chute:
        bl.obj('perb',bl.mesh('perb',cache('to_perb',lambda: souche(1.42,seed=7,pots=0,coiffe=False))),M=T(PB[0],PB[1],PB[2]-2.42)); o=bl.obj('perh',bl.mesh('perh',cache('to_perh',lambda: souche(1.0,seed=8,pots=0)))); bl.A.mats(o,[T(*PIV)@RY(chute(t))@T(PB[0]-PIV[0],0,0) for t in P.t]); return o
    o=bl.obj('perch',bl.mesh('perch',cache('to_perch',lambda: souche(2.42,seed=7,pots=0))),M=T(PB[0],PB[1],PB[2]-2.42)); return o
# ------------------------------------------------------------------ n23 : la girouette
def n23(X):
    P=toits(X,W=W_,H=H_,lune_=(10,150,76),rl=33,cam=(-1.0,-5.0,ZF+.7)); n=P.n; lum_toits(P,vers=(-1.0,0,ZF+1.7)); perchoir(P); combat_mats(); villeF(P); tk=.40; coq=np.array([-1.86,-.04,ZF+.02+.72*2.50])
    c=plume_aveugle(); A=pose(x=-.62,yaw=-46,tz=-34,tx=-8,nx=-8,nz=20,hz=-.06,gR=-18,kR=26,gL=26,kL=30,sL=40,oL=40,eL=60); B=pose(x=-.86,yaw=-58,tz=26,tx=14,nx=-20,nz=-6,hz=0.,gR=-34,kR=40,gL=30,kL=54,fR=30,sL=-20,oL=60,eL=40); C_=pose(x=-.84,yaw=-52,tz=22,tx=4,nx=-6,nz=0,hz=-.05,gR=-8,kR=18,gL=14,kL=24,sL=10,oL=46,eL=40)
    Ps=suite(c,n,[(0,A),(tk-.13,B,.12,'in'),(tk+.12,C_,.26)],seed=3,vie=.4)
    for i,p in enumerate(Ps): t=i/FPS; p['z']=SOL+.34*math.sin(math.pi*min(1,max(0,(t-.20)/.42)))
    KH=[(0,(-.60,.05,.98)),(tk-.14,(-.20,-.44,.78),.13,'in'),(tk+.03,(-.12,-.50,.70),.3,'out')]; U=lambda t: dirs(t,[(0,(.70,.10,.86)),(tk-.14,(-.86,-.02,.52),.13,'in'),(tk+.06,(-.70,-.10,.72),.30,'out')]); rf=(0,1,.2)
    Ap=frappe(c,Ps,KH,U,tk,coq,.10,.95,rf=rf)
    for i,p in enumerate(Ps): t=i/FPS; q=tremble(t,tk,1.,17.,3.6); p['x']+=.026*q; p['nz']+=13*q; p['ty']=p.get('ty',0)+7*q; p['sx']=1+.035*tremble(t,tk,1.,23.,4.); p['nx']+=5*tremble(t,tk,1.,21.,3.6)
    Ws=anime(c,Ps,wind=lambda t,p: np.array([-1.5,1.,.5])); Mb,Mp=bat_poele(Ws,Ap,rf); Mp=np.array([m@RA((1,0,0),12*tremble(i/FPS,tk,1.,20.,3.2)) for i,m in enumerate(Mp)])
    sp=lambda t: 0. if t<tk else -(2300*(1-math.exp(-(t-tk)*1.9))/1.9); bl.A.mats(P.coq,[P.gir@RZ(62+4*fx.noise1(t*3,1)*(t<tk)+sp(t))@RX(9*tremble(t,tk,1.,9.,2.6)) for t in P.t])
    b=bailleur(P); OU=lambda t: 1.18*ease(t,-.25,.30)+.10*math.sin(t*9)*(t>.2)
    Qb=suite(b,n,[(0,pose(x=PB[0],y=PB[1],z=PB[2],yaw=12,tx=-4,nx=-14,nz=-8,sR=70,oR=40,eR=100,sL=40,oL=30,eL=90)),(.02,pose(x=PB[0],y=PB[1],z=PB[2],yaw=8,tx=-12,nx=-18,nz=8,ty=4,sR=150,oR=46,eR=70,sL=138,oL=52,eL=84,hz=.02),.55,'ez')],seed=6,vie=.6); poses_baille(Qb,OU); anime(b,Qb,wind=lambda t,p: np.array([-.4,-.6,.1])); P.face(b,visage(BF,None,()))
    P.face(c,visage(dict(mouth='teeth',mo=.55,mw=.24,my=-.58),None,(),((tk,dict(mouth='wavy',mo=.4,mw=.26)),)))
    vh=P.pts(Ws,'head',(0,-.05,.2),3.); P.camk([(0,(-.42,-5.6,ZF+.62),(-.62,0,ZF+1.86),56,-6),(tk-.05,(-.80,-5.3,ZF+.64),(-.86,0,ZF+1.84),55,-3,'lin'),(tk+.06,(-.92,-4.9,ZF+.70),(-.98,0,ZF+1.80),54,5,'out'),(P.dur,(-.86,-5.2,ZF+.74),(-.84,0,ZF+1.86),55,2)],foc=lambda t: L3(vh(t),coq,.5*ease(t,.1,tk)),fs=5.6,secousses=((tk,2.0,.45),),hand=.45)
    poele_(P,Mp,Mb,lambda t: .12); etincelles(P,tk,tuple(coq+[.10,-.10,0]),130,(.4,-.6,.4),1.,(2.,9.),(.2,.7),seed=3,r=.006); eclat_etoile(P,tk,tuple(coq+[.12,-.12,0]),.72,seed=2)
    for k in range(4): anneau(P,tk+.02+.11*k,tuple(coq),1.5+.25*k,.42,mat='feuR2',ep=.10,seed=k,nom='son%d'%k,a=.8-.13*k)
    lum_de(P,lambda t: 110*math.exp(-max(0,t-tk)*16)*(t>=tk-.02),'#ffd48a',tuple(coq+[.4,-.9,.1]),.2,'lcoup'); lum_de(P,lambda t: 70.,'#ffc48a',(-1.2,-2.6,ZF+1.7),.6,'lface'); lum_de(P,lambda t: 60.,'#ffb9d0',(-.3,-1.6,ZF+3.0),.5,'lbail')
    finition(P,chocs=((tk,tuple(coq),.55),)); return P

# ------------------------------------------------------------------ n24 : la cheminée qui portait le Bâilleur
def n24(X):
    from combat1 import poussiere
    P=toits(X,W=W_,H=H_,lune_=(-14,150,82),rl=33,cam=(.6,-4.4,ZF+.5)); P.transp=48; n=P.n; lum_toits(P,vers=(-.6,.3,ZF+1.5)); villeF(P); tk=.27; ch=lambda t: 82*max(0,(t-tk-.03)/.55)**2; perchoir(P,ch); but=np.array([-.52,.86,ZF+.80])
    P.camk([(0,(.55,-4.9,ZF+.55),(-.86,.4,ZF+1.72),60,6),(tk-.04,(.30,-4.6,ZF+.55),(-.74,.5,ZF+1.70),59,3,'lin'),(tk+.05,(.22,-4.2,ZF+.60),(-.60,.6,ZF+1.58),58,-6,'out'),(P.dur,(.44,-4.8,ZF+.62),(-.36,.6,ZF+1.50),60,-3)],foc=lambda t: np.array([-.6,.4,ZF+1.2]),fs=5.6,secousses=((tk,3.2,.5),),hand=.5)
    c=plume_aveugle(); Ps=suite(c,n,[(0,pose(yaw=104,tz=-38,tx=8,nz=-22,nx=-10,hz=-.02,gR=-52,kR=74,gL=34,kL=58,fL=24,sL=52,oL=48,eL=60)),(tk-.11,pose(yaw=118,tz=34,tx=16,nz=-34,nx=-12,gR=-18,kR=40,gL=26,kL=66,fL=30,sL=-34,oL=62,eL=40),.11,'in'),(tk+.14,pose(yaw=126,tz=30,tx=6,nz=-30,nx=-4,hz=-.05,gR=-14,kR=26,gL=16,kL=36,sL=10,oL=52,eL=46),.26)],seed=3,vie=.3)
    for i,p in enumerate(Ps): t=i/FPS; u=min(1,t/tk); p['x']=lerp(-1.80,-1.05,u) if t<tk else lerp(-1.05,-1.16,eout(t,tk,tk+.4)); p['y']=lerp(0,.34,u); p['z']=SOL+.30*math.sin(math.pi*min(1,(t+.12)/.62))
    KH=[(0,(-.62,.16,.80)),(tk-.13,(-.10,-.58,.44),.12,'in'),(tk+.03,(.22,-.46,.60),.26,'out')]; U=lambda t: dirs(t,[(0,(-.42,-.86,.42)),(tk-.17,(.80,-.56,.10),.09,'in'),(tk-.08,(.60,.78,-.12),.08,'lin'),(tk+.04,(-.22,.92,.24),.26,'out')]); rf=(0,1,.2); Ap=frappe(c,Ps,KH,U,tk,but,.04,.95,rf=rf)
    for i,p in enumerate(Ps): t=i/FPS; q=tremble(t,tk,1.,18.,4.); p['nz']+=12*q; p['x']+=.02*q
    Ws=anime(c,Ps,wind=lambda t,p: np.array([-2.4,-.4,.4])); Mb,Mp=bat_poele(Ws,Ap,rf); poele_(P,Mp,Mb,lambda t: .12); P.face(c,visage(dict(mouth='teeth',mo=.55,mw=.24,my=-.58),None,(),((tk,dict(mouth='open',mo=.8,mw=.24,sm=.6)),)))
    b=bailleur(P); bb=lambda **k: pose(yaw=14,**k); Qb=suite(b,n,[(0,bb(tx=-14,nx=-20,nz=8,sR=150,oR=46,eR=70,sL=138,oL=52,eL=84)),(tk+.02,bb(tx=16,nx=22,nz=0,sR=60,oR=96,eR=20,sL=70,oL=104,eL=10),.10,'back'),(tk+.18,bb(tx=-10,nx=-24,nz=-10,sR=168,oR=70,eR=30,sL=20,oL=110,eL=30),.16),(tk+.36,bb(tx=8,nx=-12,nz=12,sR=30,oR=112,eR=20,sL=160,oL=74,eL=30),.18)],seed=6,vie=.4); poses_baille(Qb,lambda t: 1.18 if t<tk else 1.18-.5*ease(t,tk,tk+.06)+.55*ease(t,tk+.12,tk+.3))
    for i,p in enumerate(Qb): t=i/FPS; th=math.radians(ch(t)); r=np.array([PB[0]-PIV[0],PB[2]-PIV[2]+.10*math.sin(math.pi*min(1,max(0,(t-tk)/.22)))]); p['x']=PIV[0]+r[0]*math.cos(th)+r[1]*math.sin(th); p['z']=PIV[2]-r[0]*math.sin(th)+r[1]*math.cos(th); p['y']=PB[1]-.25*ease(t,tk,P.dur); p['roll']=.85*ch(t)
    anime(b,Qb,wind=lambda t,p: np.array([-.6,-.6,.3])); P.face(b,visage(BF,None,(),((tk+.01,dict(openL=1.1,openR=1.1,ba=-20,brow=.24)),)))
    combat_mats(); pierres(P,tk,tuple(but+[.12,.15,-.05]),30,(2.2,7.5),.85,(.07,.14),seed=5,rayon=.24,axe=(.25,-.85,.45),mat='briqT',nom='br'); pierres(P,tk+.02,tuple(but+[.25,.2,-.25]),16,(1.2,4.),.95,(.05,.10),seed=8,rayon=.30,axe=(.2,-.5,.8),mat='briqT',nom='bs')
    etincelles(P,tk,tuple(but),90,(-.3,-.8,.4),1.,(2.,8.),(.2,.6),seed=3,r=.006); eclat_etoile(P,tk,tuple(but+[-.05,-.20,0]),.85,seed=5); anneau(P,tk+.01,tuple(but),1.7,.34,mat='feuR2',ep=.12)
    poussiere(P,11,lambda r,t: but+np.array([r.uniform(-.1,.5),r.uniform(-.1,.4),r.uniform(-.35,.2)]),lambda r,p,t: np.array([r.uniform(-1.4,1.4),r.uniform(-1.6,-.2),r.uniform(.2,1.4)]),tk,tk+.06,size=(.22,.48),life=(.45,.8),op=.55,seed=4,col='#a8867c')
    lum_de(P,lambda t: 120*math.exp(-max(0,t-tk)*14)*(t>=tk-.02),'#ffd48a',tuple(but+[-.2,-.9,.2]),.2,'lcoup'); lum_de(P,lambda t: 60.,'#ffc48a',(-.2,-1.9,ZF+1.5),.6,'lface'); lum_de(P,lambda t: 60.,'#ffb9d0',(.2,-1.5,ZF+3.0),.5,'lbail')
    finition(P,chocs=((tk,tuple(but),.9),),traits=((tk,tk+.22,.20,dict(c=tuple(but))),)); return P
# ------------------------------------------------------------------ n25 : « Aïe ! » « Pardon ! »
def n25(X):
    P=toits(X,W=W_,H=H_,lune_=(6,150,50),rl=32,cam=(.1,-3.9,ZF+1.1)); n=P.n; lum_toits(P,vers=(0,0,ZF+1.4)); villeF(P); tk=max(.30,X.w('u07')-.06); ik=int(round(tk*FPS))
    s=suie_aveugle(P,taille=.32,e=16.); S0=pose(yaw=-46,tx=14,nz=6,nx=-6,sR=62,oR=20,eR=30,sL=70,oL=24,eL=24,gR=-24,kR=40,gL=20,kL=30); S1=pose(yaw=-40,tx=-4,ty=12,ny=26,nz=-8,nx=4,hz=-.05,sR=20,oR=64,eR=50,sL=40,oL=70,eL=60,gR=-6,kR=16,gL=8,kL=22); S2=pose(yaw=-26,tx=2,ty=-6,ny=-12,nz=10,nx=8,hz=-.03,sR=14,oR=36,eR=60,sL=18,oL=40,eL=70,gR=-4,kR=14,gL=6,kL=16)
    tour=lambda t: 360*(1-(1-min(1,max(0,(t-tk)/.62)))**2.4); Qs=suite(s,n,[(0,S0),(tk-.02,S1,.09,'out'),(tk+.24,S2,.36,'elast')],seed=6,vie=.6); pz=lambda t: SOL+.05*abs(math.sin(t*26))*(t<tk)+.12*math.sin(math.pi*min(1,max(0,(t-tk)/.26)))
    for i,p in enumerate(Qs): t=i/FPS; p['x']=lerp(1.75,.98,ease(t,0,tk)) if t<tk else .98+.10*eout(t,tk,tk+.3)-.16*ease(t,tk+.35,tk+.7); p['z']=pz(t); p['yaw']+=tour(t); p['j']={'hat':T(.05*ease(t,tk,tk+.05),0,-.045*ease(t,tk,tk+.05))@RY(17*ease(t,tk,tk+.05)-5*tremble(t,tk+.05,1.,7.,4.))@S(1.05,1.05,1-.34*ease(t,tk,tk+.04))}
    W0=s.world(Qs[max(0,ik-1)])['hat']; but=(W0@np.array([0,0,.13,1.]))[:3]+[-.24,-.06,.0]
    Vs=anime_suie(P,s,Qs,lambda t: 240*t+tour(t)*1.4,souple=1.)
    c=plume_aveugle(); Ps=suite(c,n,[(0,pose(yaw=70,tz=-36,tx=-4,nz=-16,nx=-4,hz=-.05,gR=-16,kR=30,gL=20,kL=34,sL=46,oL=44,eL=58)),(tk-.12,pose(yaw=62,tz=28,tx=12,nz=-24,nx=-2,hz=-.03,gR=-28,kR=36,gL=24,kL=36,fL=20,sL=-22,oL=58,eL=44),.12,'in'),(tk+.12,pose(yaw=52,tz=10,tx=-4,nz=-18,nx=4,hz=-.03,gR=-6,kR=14,gL=8,kL=14,sL=14,oL=40,eL=60),.20),(tk+.34,pose(yaw=40,tz=-6,tx=-10,nz=-22,nx=10,ny=-6,hz=-.05,gR=-4,kR=14,gL=6,kL=16,sL=52,oL=30,eL=112),.18,'back')],seed=3,vie=.5)
    for i,p in enumerate(Ps): t=i/FPS; p['x']=-.16-.06*eout(t,tk+.05,tk+.35); p['z']=SOL
    KH=[(0,(-.60,.14,.92)),(tk-.13,(-.06,-.60,.86),.12,'in'),(tk+.03,(-.16,-.48,.76),.24,'out'),(tk+.36,(-.34,-.30,.46),.24,'ez')]; U=lambda t: dirs(t,[(0,(-.80,-.30,.52)),(tk-.17,(.05,-.92,.40),.09,'in'),(tk-.08,(.90,.05,.42),.08,'lin'),(tk+.03,(.42,-.50,.76),.24,'out'),(tk+.36,(-.30,-.42,-.70),.26,'ez')]); rf=(0,1,.2); Ap=frappe(c,Ps,KH,U,tk,but,.02,.9,rf=rf)
    Ws=anime(c,Ps,wind=lambda t,p: np.array([-.5,-.5,.1])); Mb,Mp=bat_poele(Ws,Ap,rf); Mp=np.array([m@RA((1,0,0),9*tremble(i/FPS,tk,1.,20.,4.)) for i,m in enumerate(Mp)]); poele_(P,Mp,Mb,lambda t: .12)
    P.face(s,visage(dict(mouth='smile',sm=.9,mw=.20,my=-.56),Voix(X.mots('u07')),(),((tk+.02,dict(mouth='teeth',mo=.7,mw=.24,sm=-.4)),(tk+.60,dict(mouth='wavy',mw=.18))))); P.face(c,visage(dict(mouth='teeth',mo=.5,mw=.22,my=-.58),Voix(X.mots('e10')),(),((tk+.10,dict(mouth='o',mo=.35,mw=.10)),(tk+.62,dict(mouth='wavy',mw=.18,mo=.3)))))
    P.camk([(0,(.18,-4.7,ZF+1.02),(.20,0,ZF+1.22),50,4),(tk-.04,(.26,-4.4,ZF+1.06),(.26,0,ZF+1.24),49,2,'lin'),(tk+.05,(.30,-4.0,ZF+1.12),(.30,0,ZF+1.26),48,-5,'out'),(P.dur,(.24,-4.1,ZF+1.12),(.28,0,ZF+1.22),48,-1)],foc=lambda t: np.array([.1,-.15,ZF+1.3]),fs=5.,secousses=((tk,1.8,.4),),hand=.45)
    eclat_etoile(P,tk,tuple(but+[-.02,-.22,.02]),.44,seed=9); etincelles(P,tk,tuple(but),60,(-.5,-.7,.4),1.,(1.5,6.),(.2,.6),seed=4,r=.006); [anneau(P,tk+.02+.10*k,tuple(but+[0,-.05,0]),1.0+.2*k,.34,mat='feuR2',ep=.09,seed=k,nom='son%d'%k,a=.8-.18*k) for k in range(3)]
    lum_de(P,lambda t: 40*math.exp(-max(0,t-tk)*15)*(t>=tk-.02),'#ffd48a',tuple(but+[-.1,-.8,.1]),.2,'lcoup'); lum_de(P,lambda t: 52.,'#ffc48a',(-.1,-2.6,ZF+2.0),.6,'lface')
    fx.clair(P,s,Vs,13.,nom='clS'); fx.clair(P,c,Ws,9.,nom='clP'); finition(P,chocs=((tk,tuple(but),.45),)); return P

# ------------------------------------------------------------------ n26 : il aspire les tuiles et le linge
def degage(P,L,r0=.34,r1=.62,joint='head',h=.22):
    """masque des traînées : elles s'effacent devant les visages ; L=[(personnage, matrices)]"""
    Hs=[np.array([(w[joint]@np.array([0,0,h,1.]))[:3] for w in Ws]) for _,Ws in L]
    def pour(i):
        C=P.camM[i][:3,3]
        def f(X):
            a=np.ones(len(X))
            for H in Hs: d=H[i]-C; L_=np.linalg.norm(d); d=d/L_; q=X-C; z=q@d; e=np.linalg.norm(q-z[:,None]*d,axis=1)*np.where(z>.05,L_/np.maximum(z,.05),1.); a=a*np.where(z<L_,ss(r0,r1,e),1.)
            return a
        return f
    return pour
PN=(.06,1.45,ZF+.62); pente=lambda y: ZF+.14-.97*abs(y)                          # deuxième perchoir ; surface du toit
def ardoises(n,seed=0,xr=(-2.1,2.1),yr=(-2.3,-.15)):
    r=np.random.default_rng(seed); e=ecaille(.33,.50,'ardo'); L=[]
    for k in range(n): x,y=r.uniform(*xr),r.uniform(*yr); L.append((e,(x,y,pente(y)+.03),RX(-46)@RY(r.uniform(-8,8))))
    return L
def n26(X):
    P=toits(X,W=W_,H=H_,lune_=(2,150,96),rl=36,cam=(0,-4.4,ZF+.2)); P.transp=48; n=P.n; lum_toits(P,vers=(0,-.6,ZF+1.)); villeF(P); mats_linge(); to=P.dur-.42
    bl.obj('perN',bl.mesh('perN',cache('to_perN',lambda: souche(2.6,seed=11,pots=0))),M=T(PN[0],PN[1],PN[2]-2.6))
    b=bailleur(P,e=16.); bb=lambda **k: pose(x=PN[0],y=PN[1],z=PN[2],yaw=-4,**k); Qb=suite(b,n,[(0,bb(tx=-8,nx=-14,sR=60,oR=70,eR=60,sL=60,oL=70,eL=60)),(.02,bb(tx=16,nx=2,hz=-.04,sR=20,oR=92,eR=50,sL=20,oL=92,eL=50),.16,'back'),(to,bb(tx=22,nx=-4,hz=-.06,sR=8,oR=104,eR=40,sL=8,oL=104,eL=40),.3)],seed=6,vie=.5); OU=lambda t: 1.05+.34*ease(t,0,.18)+.05*math.sin(t*31); poses_baille(Qb,OU); Wb=anime(b,Qb,wind=lambda t,p: np.array([0,1.6,.4])); P.face(b,visage(BF,None,())); mw=np.array([w['gueule'][:3,3] for w in Wb]); BO=lambda t: mw[min(n-1,max(0,int(round(t*FPS))))]+[0,-.10,0]
    P.camk([(0,(-.30,-4.7,ZF-.55),(.0,0,ZF+1.02),62,-5),(P.dur*.6,(-.12,-4.3,ZF-.50),(.02,0,ZF+1.10),64,2),(P.dur,(.10,-3.9,ZF-.40),(.04,0,ZF+1.18),66,6)],foc=lambda t: np.array([0,-1.1,ZF+.5]),fs=5.6,secousses=((.12,.8,1.2),(.7,.8,.8)),hand=.9)
    # Plume court vers nous et recule quand même
    c=plume_aveugle(); a=pose(x=-.62,yaw=-12,tx=20,nz=4,nx=-14,sR=18,oR=26,eR=70,sL=18,oL=26,eL=70); Ps=suite(c,n,[(0,a),(.5,pose(x=-.62,yaw=-6,tx=26,nz=10,nx=-20,sR=18,oR=30,eR=80,sL=18,oL=30,eL=80),.5)],seed=3,vie=.6); fo=lambda t: 1.9*t
    for i,p in enumerate(Ps): t=i/FPS; p['y']=-1.62+.62*ease(t,.1,P.dur+.3); ph=t*25.; p['z']=pente(p['y'])+.02+.05*abs(math.cos(ph)); p['tz']+=10*math.sin(ph); [p.update({'g'+d:14+44*q*math.sin(ph),'k'+d:26+46*max(0,-q*math.cos(ph)),'f'+d:-14,'s'+d:26-44*q*math.sin(ph)}) for d,q in (('R',1),('L',-1))]
    Ws=anime(c,Ps,wind=lambda t,p: np.array([.8*math.sin(t*20),7.5,2.2+math.sin(t*27)])); P.face(c,visage(dict(mouth='teeth',mo=.8,mw=.27,my=-.58,sweat=1.),None,()))
    po=bl.obj('poeleN',bl.mesh('poeleN',ville.poele())); cast2.en_main(c,po,P,Ws,'R',(-.2,-.25,1.),(0,1,0),gl=.62) if False else setattr(po,'hide_render',True)
    # Suie : une idée ; elle se retourne et se laisse emporter, le hérisson devant
    s=suie_aveugle(P,taille=.36,e=20.); Qs=suite(s,n,[(0,pose(x=.66,yaw=10,tx=22,nz=-6,nx=-16,sL=20,oL=30,eL=70,sR=40,oR=40,eR=50)),(to-.12,pose(x=.62,yaw=6,tx=6,nz=-10,nx=-14,ny=8,sL=20,oL=40,eL=60,sR=120,oR=40,eR=40),.12,'back'),(to+.06,pose(x=.50,yaw=172,tx=24,nz=0,nx=-6,sL=30,oL=40,eL=50,sR=96,oR=10,eR=16),.16,'ez')],seed=6,vie=.5)
    for i,p in enumerate(Qs):
        t=i/FPS; g=ease(t,to+.04,P.dur+.10); p['y']=-1.30+.42*ease(t,.1,to)+1.55*g**1.6; p['z']=pente(min(-.0,p['y']))+.03+.62*g; ph=t*29.; w=1-ease(t,to-.10,to-.02)
        for d,q in (('R',1),('L',-1)): p['g'+d]=lerp(p['g'+d]+(-30 if d=='R' else 26)*g,14+44*q*math.sin(ph),w); p['k'+d]=lerp(p['k'+d]+40*g,26+46*max(0,-q*math.cos(ph)),w)
    Vs=anime_suie(P,s,Qs,lambda t: 300*t+900*max(0,t-to)**1.5,wind=lambda t,p: np.array([0,7.,2.])); he=bl.obj('heri',bl.mesh('heri',cast2.herisson())); cast2.en_main(s,he,P,Vs,'R',lambda t: (.0,lerp(.4,-1.,ease(t,to,to+.12)),lerp(1.,.22,ease(t,to,to+.12))),(1,.2,0),gl=.0)
    P.face(s,visage(dict(mouth='teeth',mo=.7,mw=.24,my=-.56),None,(),((to-.14,dict(mouth='big',mo=.5,mw=.26,sm=1.,my=-.52)),)))
    aspire(P,ardoises(46,3),BO,-.25,P.dur-.25,seed=1,dur=(.45,.80),r=.60,vis=False); L=[('chemise','linA'),('culotte','linC'),('chaussette','linB'),('chemise','linB'),('culotte','linD'),('chaussette','linC')]; r=np.random.default_rng(5)
    aspire(P,[(linge(g,m,k,1.25),(r.choice([-1,1])*r.uniform(.5,1.6),-4.3-r.uniform(0,.5),ZF-.9+r.uniform(-.5,1.1)),RY(r.uniform(-30,30))) for k,(g,m) in enumerate(L)],BO,.02,P.dur-.5,seed=2,dur=(.55,.85),r=.50,fin=.30)
    prop_=__import__('props'); __import__('vent').souffle_jet(P,(0,-4.2,ZF-.7),BO,-.2,P.dur+.3,2.1,.14,7,.17,seed=3,tours=1.3,vit=-1.1,k=.70,mask=degage(P,[(c,Ws),(s,Vs)]))
    fx.clair(P,s,Vs,16.,nom='clS'); fx.clair(P,c,Ws,11.,nom='clP'); lum_de(P,lambda t: 95.,'#ffc48a',(-.9,-3.6,ZF+1.1),.8,'lface'); lum_de(P,lambda t: 120.,'#ffb9d0',(.4,-.6,ZF+3.4),.6,'lbail')
    finition(P,traits=((.05,P.dur,.10,dict(c=lambda t: tuple(BO(t)))),)); return P
# ------------------------------------------------------------------ n27 : vu du fond de la gorge
def n27(X):
    P=toits(X,W=W_,H=H_,lune_=(3,150,20),rl=34,cam=(0,-3.7,ZF+1.55)); P.transp=48; n=P.n; lum_toits(P,vers=(0,0,ZF+1.)); villeF(P); mats_linge(); D=P.dur; th=D-.17; OE=np.array([0,-3.55,ZF+1.42]); inc=-13.
    B0=T(*OE)@RX(inc); g,lu=gueule_dedans(); m=bl.obj('dedans',bl.mesh('dedans',g)); u=bl.obj('luette',bl.mesh('luette',lu)); fe=lambda t: 1.-.60*ease(t,th-.02,th+.12)+.05*math.sin(t*34); bl.A.mats(m,[B0@S(lerp(1,fe(t),.35),1,fe(t)) for t in P.t]); bl.A.mats(u,[B0@T(0,.36,.50*fe(t))@RX(-24+16*math.sin(t*30)) for t in P.t])
    P.camk([(0,tuple(OE+[0,.02,0]),tuple(OE+(B0[:3,:3]@np.array([0,1.,0]))),78,-3),(D,tuple(OE+[0,.10,0]),tuple(OE+[0,.10,0]+(B0[:3,:3]@np.array([0,1.,0]))),74,4)],foc=lambda t: np.array([0,lerp(-.6,-2.6,ease(t,0,th)),ZF+1.2]),fs=5.,secousses=((.0,.9,1.2),(th,2.6,.4)),hand=1.)
    s=suie_aveugle(P,taille=.40,e=26.); Qs=suite(s,n,[(0,pose(yaw=4,tx=30,nx=-26,sR=66,oR=16,eR=20,sL=66,oL=16,eL=20)),(.30,pose(yaw=0,tx=44,nx=-38,sR=78,oR=8,eR=10,sL=78,oL=8,eL=10,gR=-50,kR=70,gL=30,kL=50),.18,'ez')],seed=6,vie=.4); XS=PI([0,.22,.42,th,D+.2],[[-.12,1.15,ZF+.0],[.02,.30,ZF+.22],[.03,-.55,ZF+.50],[.02,-1.42,ZF+.36],[.02,-1.55,ZF+.30]])
    for i,p in enumerate(Qs): t=i/FPS; q=XS(t); p['x'],p['y'],p['z']=q; ph=t*30; w=1-ease(t,.20,.30); [p.update({'g'+d:lerp(p['g'+d],14+50*k_*math.sin(ph),w),'k'+d:lerp(p['k'+d],26+50*max(0,-k_*math.cos(ph)),w)}) for d,k_ in (('R',1),('L',-1))]
    Vs=anime_suie(P,s,Qs,lambda t: 1300*t,roue=1.); cible=OE+B0[:3,:3]@np.array([0,.28,-.02]); he=bl.obj('heri',bl.mesh('heri',cast2.herisson())); Ms=[]
    for i,w in enumerate(Vs): h=(w['handR'][:3,3]+w['handL'][:3,3])/2; z=cible-h; z/=np.linalg.norm(z); x=np.cross([0,0,1.],z); x/=np.linalg.norm(x); k=np.eye(4); k[:3,0]=x; k[:3,1]=np.cross(z,x); k[:3,2]=z; k[:3,3]=h+z*(.02+.10*ease(P.t[i],th-.05,th+.05)); Ms.append(k@RZ(500*P.t[i]))
    bl.A.mats(he,Ms); P.face(s,visage(dict(mouth='big',mo=.75,mw=.28,sm=.9,my=-.52),None,()))
    BO=lambda t: OE+[0,-.1,-.10]; AR=[(e.copy().sc(.62),(x,y+2.4,pente(-.2-abs(y+1.2))+.05+r),R) for (e,(x,y,z),R),r in zip(ardoises(18,8,(-1.4,1.4),(-2.2,-1.0)),np.random.default_rng(2).uniform(0,.9,18))]; [aspire(P,[q for q in AR if q[1][0]*sg>0],(lambda t,sg=sg: OE+[sg*.42,-.35,-.22]),-.45,th-.36,seed=4+sg,dur=(.42,.66),r=.30,fin=.6,vis=False,nom='ar%d'%(sg+1)) for sg in (-1,1)]
    [aspire(P,[q],(lambda t,o=o: OE+o),-.10+.14*k,.02+.14*k,seed=6+k,dur=(.45,.60),r=.30,fin=.6,nom='li%d'%k) for k,(q,o) in enumerate([((linge('chaussette','linB',1,1.2),(-.9,.6,ZF+1.3),RY(20)),[-.45,-.35,.05]),((linge('culotte','linC',2,1.2),(1.0,.9,ZF+1.6),RY(-15)),[.46,-.35,.16]),((linge('chemise','linA',3,1.1),(-.7,1.8,ZF+2.2),RY(10)),[-.30,-.35,.45])])]
    fx.clair(P,s,Vs,24.,d=1.0,dz=.06,nom='clS'); lum_de(P,lambda t: 9.-6.5*ease(t,th-.30,th-.05),'#ff9a86',tuple(OE+[0,.30,.12]),.12,'lgorge'); lum_de(P,lambda t: 60.,'#ffc48a',(-.9,-2.0,ZF+2.2),.6,'lface')
    finition(P,traits=((.0,th,.12,dict(c=(0,.4,ZF+1.0))),),encres=()); g0=P.gf; P.gf=lambda t: {**g0(t),**(dict(fade=0.) if t>th+.02 else {})}; return P      # la gueule est bouchée : noir franc, sans lueur qui clignote

# ------------------------------------------------------------------ n28 : le grand coup sur le manche
def n28(X):
    P=toits(X,W=W_,H=H_,lune_=(16,150,66),rl=34,cam=(.35,-5.,ZF+1.)); n=P.n; cast2.mats_suie(); lum_toits(P,vers=(.5,0,ZF+1.6)); villeF(P); tk=.40; yb=-62.; f=np.array([math.sin(math.radians(yb)),-math.cos(math.radians(yb)),0.])
    b=bailleur(P,e=14.); gb=lambda **k: pose(x=1.06,y=.05,z=SOL,yaw=yb,**k); Qb=suite(b,n,[(0,gb(tx=-6,nx=-6,sR=30,oR=60,eR=70,sL=30,oL=60,eL=70)),(tk-.10,gb(tx=2,nx=0,sR=36,oR=66,eR=60,sL=36,oL=66,eL=60),.2),(tk+.01,gb(tx=-22,nx=-14,sR=70,oR=100,eR=16,sL=70,oL=100,eL=16),.05,'out'),(tk+.20,gb(tx=-6,nx=-2,nz=44,hz=.04,sR=30,oR=112,eR=10,sL=30,oL=112,eL=10),.26,'elast')],seed=6,vie=.5); gf=lambda t: ease(t,tk+.10,P.dur+.05)
    for p,t in zip(Qb,P.t): g=gf(t); jo=1.45+.75*ease(t,tk,tk+.05)-.15*tremble(t,tk,1.,9.,4.); sa=.34*math.sin(math.pi*min(1,max(0,(t-tk)/.30))); p['j']={**p.get('j',{}),**baille(.33),'gueule':S(.40,.55,.42),'joueR':S(jo),'joueL':S(jo),'hat':T(0,0,sa)@RX(-10*sa/.34),'robe':S(1+.42*g,1+.42*g,1.)}
    Wb=anime(b,Qb,wind=lambda t,p: np.array([-.4,-.5,.1])); P.face(b,visage(dict(mouth='none',openL=.75,openR=.75,ba=-10),None,(.20,),((tk+.005,dict(openL=1.28,openR=1.28,ba=-24,brow=.26,iris=.38,pupil=.5)),)))
    en=lambda t: .62*ease(t,tk,tk+.045); he=bl.obj('heri',bl.mesh('heri',cast2.herisson('canne',(-1.02,.30)))); Mh=[]
    for i,w in enumerate(Wb): g=w['gueule']; ax=-g[:3,1]/np.linalg.norm(g[:3,1]); ax=g[:3,:3]@np.array([0,1.,0]); ax/=np.linalg.norm(ax); x=np.cross([0,0,1.],ax); x/=np.linalg.norm(x); m=np.eye(4); m[:3,0]=x; m[:3,1]=np.cross(ax,x); m[:3,2]=ax; m[:3,3]=g[:3,3]+ax*(en(P.t[i])+.02*tremble(P.t[i],tk,1.,22.,5.)); Mh.append(m)
    bl.A.mats(he,Mh); ik=int(round(tk*FPS))-1; but=(Mh[ik]@np.array([0,0,-1.06,1.]))[:3]
    c=plume_aveugle(); Ps=suite(c,n,[(0,pose(yaw=6,tz=-44,tx=-4,nz=30,nx=0,hz=0.,gR=-30,kR=74,gL=16,kL=70)),(tk-.10,pose(yaw=34,tz=30,tx=12,nz=-10,nx=-4,gR=-10,kR=56,gL=26,kL=60,fR=24,fL=24),.12,'in'),(tk+.12,pose(yaw=48,tz=34,tx=4,nz=-26,nx=2,gR=-26,kR=60,gL=20,kL=66,fR=20,fL=20),.26,'out')],seed=3,vie=.2)
    for i,p in enumerate(Ps): t=i/FPS; p['x']=lerp(-.62,-.18,ease(t,0,tk)); p['y']=.30; p['z']=SOL+.10+.86*math.sin(math.pi*min(1,(t+.16)/1.12))
    KH=[(0,(-.12,-.54,.45)),(tk-.12,(-.02,-.64,.56),.11,'in'),(tk+.03,(.36,-.50,.62),.28,'out')]; U=lambda t: dirs(t,[(0,(-.72,.42,.56)),(tk-.17,(-.90,-.46,.10),.08,'in'),(tk-.09,(.02,-1.,.02),.09,'lin'),(tk+.02,(.86,-.42,.34),.30,'out')]); rf=(0,1,.2); Ap=frappe(c,Ps,KH,U,tk,but,.02,.95,gauche=-.13,coudes=dict(R=(-.6,.3,-.75),L=(.95,-.3,-.4)),rf=rf)
    Ws=anime(c,Ps,wind=lambda t,p: np.array([-1.6,.6,.5])); Mb,Mp=bat_poele(Ws,Ap,rf); poele_(P,Mp,Mb,lambda t: .14); P.face(c,visage(dict(mouth='open',mo=.85,mw=.26,my=-.58,sm=.5),None,(),((tk,dict(mouth='teeth',mo=.7,mw=.25)),)))
    s=suie_aveugle(P,taille=.30,e=14.); Qs=suite(s,n,[(0,pose(x=-.62,y=-.55,yaw=38,hz=-.26,tx=16,nz=-10,nx=8,gR=-66,kR=112,gL=-58,kL=108,fR=10,fL=10,sR=96,oR=64,eR=128,sL=96,oL=64,eL=128)),(tk,pose(x=-.62,y=-.55,yaw=38,hz=-.32,tx=24,nz=-16,nx=18,gR=-72,kR=122,gL=-64,kL=118,fR=10,fL=10,sR=100,oR=64,eR=130,sL=100,oL=64,eL=130),.08,'back')],seed=6,vie=.4)
    for p in Qs: p['z']=pente(-.55)+.03
    Vs=anime_suie(P,s,Qs,lambda t: 200*t,souple=1.); P.face(s,visage(dict(mouth='big',mo=.4,mw=.24,sm=1.,my=-.54),None,()))
    P.camk([(0,(-.16,-5.7,ZF+.75),(.0,0,ZF+1.52),53,-6),(tk-.04,(.10,-5.4,ZF+.80),(.16,0,ZF+1.60),52,-3,'lin'),(tk+.05,(.32,-4.6,ZF+.92),(.34,0,ZF+1.66),51,6,'out'),(P.dur,(.50,-5.0,ZF+.95),(.48,0,ZF+1.66),52,2)],foc=lambda t: np.array([.4,-.4,ZF+1.8]),fs=5.6,secousses=((tk,3.6,.5),),hand=.5)
    eclat_etoile(P,tk,tuple(but+[-.04,-.20,0]),.50,seed=4); etincelles(P,tk,tuple(but),110,(-.5,-.7,.5),1.,(2.,9.),(.2,.7),seed=4,r=.006); [anneau(P,tk+.01+.08*k,tuple(but),1.6+.4*k,.36,mat='feuR2',ep=.11,seed=k,nom='son%d'%k,a=.9-.2*k) for k in range(3)]
    fx.clair(P,s,Vs,30.,d=1.1,dz=-.16,nom='clS'); lum_de(P,lambda t: 40*math.exp(-max(0,t-tk)*15)*(t>=tk-.02),'#ffd48a',tuple(but+[-.2,-.9,.1]),.2,'lcoup'); lum_de(P,lambda t: 90.,'#ffc48a',(-.4,-3.0,ZF+2.2),.7,'lface')
    finition(P,chocs=((tk,tuple(but),1.),),traits=((tk,tk+.28,.22,dict(c=tuple(but))),),encres=((tk,1,'nb'),) if False else ()); return P
# ------------------------------------------------------------------ n29 : il s'envole comme un ballon
def n29(X):
    P=toits(X,W=W_,H=H_,lune_=(-3,142,ZF+116),rl=42,cam=(0,-4.4,ZF+.3)); n=P.n; cast2.mats_suie(); P.transp=40; lum_toits(P,vers=(0,0,ZF+1.4)); villeF(P); tp=.24; D=P.dur
    P.camk([(0,(.10,-4.6,ZF+.30),(.22,0,ZF+1.60),62,3),(tp,(.06,-4.5,ZF+.28),(.20,0,ZF+1.75),62,-4,'lin'),(tp+.20,(.0,-4.6,ZF+.24),(-.02,0,ZF+2.60),64,5,'out'),(D,(-.05,-4.6,ZF+.22),(-.06,0,ZF+2.78),60,-2)],foc=lambda t: np.array([0,lerp(-.4,4.,ease(t,tp,tp+.3)),ZF+1.4]),fs=5.,secousses=((tp,1.8,.4),),hand=.5)
    b=bailleur(P,e=12.); vu=lambda az,el,d: [d*math.cos(math.radians(el))*math.sin(math.radians(az)),-4.6+d*math.cos(math.radians(el))*math.cos(math.radians(az)),ZF+.22+d*math.sin(math.radians(el))]; XB=PI([-.1,tp,tp+.10,tp+.22,tp+.36,tp+.50,tp+.64,tp+.80,D+.2],[[1.22,.35,ZF-.05],[1.22,.35,ZF+.05],vu(9,30,6.2),vu(-11,45,8.5),vu(-3,55,12.),vu(12,44,18.),vu(3,31,30.),vu(-9,40,62.),vu(-1.5,40,170.)]); go=lambda t: (1.+.62*ease(t,-.05,tp))*(1-ease(t,tp+.02,tp+.55))+.90*ease(t,tp+.02,tp+.55)
    Qb=suite(b,n,[(0,pose(yaw=-30,tx=-6,nx=-10,sR=40,oR=112,eR=10,sL=40,oL=112,eL=10)),(tp+.05,pose(yaw=-30,tx=-14,nx=-20,sR=60,oR=124,eR=6,sL=60,oL=124,eL=6),.1)],seed=6,vie=.4)
    for p,t in zip(Qb,P.t):
        g=go(t); q=XB(t); p['x'],p['y'],p['z']=q; v=ease(t,tp,tp+.05); p['roll']=v*(-620*(t-tp)); p['pitch']=v*(-300*(t-tp)); p['yaw']=-30+v*500*(t-tp); tr=1+.03*math.sin(t*90)*(t<tp)
        p['j']={**p.get('j',{}),**baille(.42 if t<tp else .75),'joueR':S(1.9*tr if t<tp else 1.2),'joueL':S(1.9*tr if t<tp else 1.2),'robe':S(g*tr,g*tr,1.),'torso':S(1+.45*(g-1),1+.45*(g-1),1.),**({'gueule':S(.42,.55,.44)} if t<tp else {})}
    Wb=anime(b,Qb); P.face(b,visage(dict(mouth='none',openL=1.25,openR=1.25,ba=-24,brow=.26,iris=.38,pupil=.5),None,()))
    mw=np.array([w['gueule'] for w in Wb]); MO=lambda t: mw[min(n-1,max(0,int(round(t*FPS))))]; prop_=__import__('props'); __import__('vent').jet_brume(P,lambda t: MO(t)[:3,3],lambda t: MO(t)[:3,3]+(MO(t)[:3,:3]@np.array([0,-1.,0]))/max(1e-6,np.linalg.norm(MO(t)[:3,1]))*2.4,tp,D,.05,.46,seed=2)
    # le hérisson saute comme un bouchon ; Suie le rattrape
    s=suie_allumee(P,taille=.34,e=16.); tc=tp+.40; Qs=suite(s,n,[(0,pose(x=-.86,y=-.12,z=SOL-.02,yaw=196,nx=-14,sR=20,oR=30,eR=70,sL=20,oL=30,eL=60)),(tp+.06,pose(x=-.86,y=-.12,z=SOL-.02,yaw=188,tx=-8,nx=-34,sR=30,oR=34,eR=80,sL=20,oL=30,eL=60),.12,'back'),(tc-.12,pose(x=-.86,y=-.12,z=SOL-.02,yaw=182,tx=-6,nx=-40,sR=30,oR=30,eR=80,sL=164,oL=24,eL=16),.13,'back')],seed=6,vie=.6); Vs=anime_suie(P,s,Qs,lambda t: 90*t,souple=1.)
    he=bl.obj('heri',bl.mesh('heri',cast2.herisson())); Ms=[]
    for i,t in enumerate(P.t):
        if t<tp: g=MO(t); ax=g[:3,:3]@np.array([0,1.,0]); ax/=np.linalg.norm(ax); q=g[:3,3]-ax*.55; m=cadre(q,-ax*-1.)
        else: u=min(1,(t-tp)/(tc-tp)); A=MO(tp-.04)[:3,3]+np.array([-.4,-.5,0]); B=Vs[i]['handL'][:3,3]; q=A+(B-A)*u+np.array([0,0,1.5*math.sin(math.pi*u)]); m=cadre(q,(math.sin(u*13),.2,math.cos(u*13))) if u<1 else cadre(B,(.10,.25,1.))
        Ms.append(m)
    bl.A.mats(he,Ms); P.face(s,visage(dict(mouth='big',mo=.5,mw=.26,sm=1.),None,()))
    c=plume_envers(); Ps=suite(c,n,[(0,pose(x=.10,y=-.18,z=SOL-.03,yaw=158,nx=-10,sR=24,oR=30,eR=60,sL=24,oL=30,eL=60)),(tp+.06,pose(x=.10,y=-.18,z=SOL-.03,yaw=172,tx=-8,nx=-34,hz=-.02,sR=36,oR=40,eR=70,sL=30,oL=34,eL=70),.12,'back')],seed=3,vie=.6); anime(c,Ps,wind=lambda t,p: np.array([-.5,-.8,.2]))
    te=D-.14; pf=np.array(XB(te)); eclat_etoile(P,te,tuple(pf),9.,seed=3)
    lum_de(P,lambda t: 40.,'#ffc48a',(.2,-3.0,ZF+2.0),.7,'lface'); finition(P,chocs=((tp,tuple(XB(tp)+[0,0,1.6]),.4),)); return P
def cadre(q,z):
    """matrice : axe z donné, posée en q"""
    z=np.asarray(z,float); z=z/np.linalg.norm(z); x=np.cross([.13,.99,.05],z); x/=np.linalg.norm(x); m=np.eye(4); m[:3,0]=x; m[:3,1]=np.cross(z,x); m[:3,2]=z; m[:3,3]=q; return m
from acte4 import plume_envers

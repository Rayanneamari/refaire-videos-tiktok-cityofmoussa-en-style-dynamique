"""Partie 3 : la crêperie assiégée. L'arrivée de Suie (n10 à n13)."""
from creperie import *
from acte1 import W_,H_,SP
from acte2 import froid
def piece(X,feu=None,lust=None,nuit=1.,amb=.55,bord=1.,dur=None,spp=SP,flou=True,**k):
    """un plan dans la crêperie ; feu(t) et lust(t) règlent le foyer et le lustre"""
    P=Plan(X.nom,dur or X.dur,None,W=W_,H=H_,spp=spp); D=salle(P,feu=feu or True,**k); P.D=D; lum_salle(P,D,feu,lust,nuit,amb,bord); P.blur=flou; return P
def plume_envers(nom='plume',M0=None):
    """Plume, sa bougie remise à l'envers (neuf anneaux)"""
    c=Char(nom,plume); head_candle(c,candle_plume(9),False,holderR=.058); return c
def cache_perso(c):
    """tous les objets d'un personnage (corps, bougie, flammes)"""
    L=[]
    def f(o): L.append(o); [f(k) for k in o.children]
    [f(o) for o in list(c.ob.values()) if o.parent is None or o.parent not in c.ob.values()]; f(c.ex['boug']); return [o for o in dict.fromkeys(L) if o.type in('MESH','LIGHT')]
def moyeu(c,off=(0,0,0),f=3.2):
    """centre lissé de la bougie, pour la caméra"""
    X=np.array([m[:3,3] for m in c.Mb])+np.asarray(off,float); X=fx.spring(X,f,1.) if len(X)>1 else X; T_=np.arange(len(X))/FPS; return lambda t: np.array([np.interp(t,T_,X[:,k]) for k in range(3)])
TETE=lambda c: np.array([0,.03,c.top-c.off['torso'][2]-c.off['head'][2]])
def lum_de(P,vals,col,pos,r=.2,nom='lx'): l=bl.light('POINT',nom,1.,hx(col),shadow_soft_size=r); fx.lumiere(l,[vals(t) for t in P.t]); (bl.A.mats(l,[T(*pos(t)) for t in P.t]) if callable(pos) else setattr(l,'matrix_local',bl.MX(T(*pos)))); return l
# ------------------------------------------------------------------ n10 : la cheminée explose, deux yeux de feu, Suie
def n10(X):
    tB,t1,t2,tV=.62,1.40,1.68,2.28; noir=lambda t: 1-ease(t,tB+.02,tB+.30)*(1-ease(t,tV-.02,tV+.14)); feu=lambda t: (1+.35*ease(t,tB-.12,tB-.02))*(1-ease(t,tB,tB+.12))+.75*ease(t,tV+.10,tV+.60); lu=lambda t: max(.0,noir(t))*(1+.25*eout(t,tV,tV+.2)*(1-ease(t,tV+.2,tV+.8)))
    P=piece(X,feu,lu,nuit=1.,amb=.55,tables=((-1.75,-1.2,0),(1.95,-1.0,1))); n=P.n; P.brume(max=lambda t: .60*max(.04,noir(t))); w=P.sc.world.node_tree.nodes['Background']; bl.A.curve(P.sc.world.node_tree,'nodes["Background"].inputs[1].default_value',[.012+.538*max(0,noir(t)) for t in P.t],typ='NODETREE')
    S0=np.array([0,1.52,0]); A=pose(x=0,y=1.52,yaw=-14,hz=-.30,tx=44,tz=-10,nx=-30,nz=12,gR=66,kR=88,qR=24,gL=-10,kL=84,qL=20,fL=46,ikR=(-.40,-.10,.36),ikL=(.36,-.40,-.10)); B=pose(x=0,y=1.52,yaw=-14,hz=-.27,tx=34,tz=-14,nx=-32,nz=14,ny=-6,gR=64,kR=86,qR=24,gL=-10,kL=82,qL=20,fL=46,ikR=(-.42,-.08,.40),ikL=(.36,-.42,-.06))
    c=suie_allumee(P,taille=.40,r=.072,e=22.,size=([pf(t,t1) for t in P.t],[pf(t,t2) for t in P.t])); Ps=au_sol(c,suite(c,n,[(0,A),(tV-.02,B,.30)],seed=2,vie=.5)); an=lambda t: 6*math.sin(t*2.2)-34*ease(t,tV-.20,tV)+1500*max(0,t-tV)**1.25*(1-.30*ease(t,tV+.45,tV+1.)); Ws=anime_suie(P,c,Ps,an,k_vent=.42)
    fx.lumiere(c.ex['lum'],[(1.6*pf(t,t1)+1.6*pf(t,t2))*(1-ease(t,tV-.05,tV+.10))+26*ease(t,tV-.05,tV+.12)*(1+.12*fx.noise1(t*11,2)) for t in P.t]); P.face(c,visage(dict(mouth='smile',sm=1.,mw=.26,gx=.05,gy=.12,ba=16,brow=-.03,lid=.10,noir=.0),None,(),((tV+.42,dict(ba=4,brow=.05,openL=1.1,openR=1.1)),)))
    he=bl.obj('heri',bl.mesh('heri',herisson())); en_main(c,he,P,Ws,'R',(-.10,.72,.70),(1,.2,0),gl=-.05); vu=[1. if t>tB+.24 else 0. for t in P.t]; [bl.A.hide(o,vu) for o in cache_perso(c)+[he]]
    G=[(-1.22,-.55,172),(1.22,-.45,190),(-1.62,.55,160),(1.72,.62,205),(-.86,-1.75,176,1.,3),(1.02,-1.85,186,1.,8),(-2.55,1.25,140),(2.5,1.55,222),(-2.3,-.3,150),(2.35,-.35,205)]; public(P,G,boum=tB+.03,force=1.1,flammes=lambda t: 1-.55*ease(t,tB,tB+.1)*(1-ease(t,tV,tV+.3)))
    pl=plume_envers(); Pp=suite(pl,n,[(0,pose(x=-.60,y=.28,yaw=170,nx=-4,sR=10,oR=12,eR=30,sL=10,oL=12,eL=30)),(.22,pose(x=-.60,y=.28,yaw=176,nx=-10,tx=-4,sR=30,oR=16,eR=60,sL=26,oL=16,eL=60),.2),(tB+.04,pose(x=-1.28,y=.20,yaw=196,tx=-20,nx=-16,sR=110,oR=30,eR=80,sL=100,oL=34,eL=80,gR=20,kR=20,gL=-8,kL=24,hz=-.05),.16,'out')],seed=4); anime(pl,au_sol(pl,Pp),wind=lambda t,p: np.array([1.2*math.sin(t*3),-30*math.exp(-max(0,t-tB)*4)*(t>tB)+.6,2.*math.sin(t*2+1)])); P.face(pl,visage(dict(mouth='o',mo=.4)))
    yv=Char('yvon',yvon); head_candle(yv,None,True,seed=5); Py=suite(yv,n,[(0,pose(x=.72,y=.42,yaw=192,sR=40,oR=14,eR=70,sL=10,oL=12,eL=40)),(tB+.05,pose(x=1.32,y=.24,yaw=170,tx=-14,nx=-12,sR=80,oR=34,eR=80,sL=70,oL=30,eL=80,gR=10,kR=20,hz=-.04),.18,'out')],seed=6); anime(yv,au_sol(yv,Py),soft_=())
    # la suie : filets annonciateurs, explosion vers la caméra, puis balayée en spirale par l'hélice
    iv=int(tV*30)-2; hub=c.Mb[iv][:3,3].copy(); yx=hub+[0,0,.19]; jet=lambda t: ease(t,tV-.02,tV+.25)
    def vent(p,v,t):
        if t<tV-.05:                                                          # un tunnel s'ouvre dans l'axe : on voit les deux flammes
            e=np.array([(p[0]-yx[0])/1.05,0,(p[2]-yx[2])/.80]); r_=math.hypot(e[0],e[2])+.02; f=ease(t,tB+.16,tB+.45)*62*max(0,1.0-r_)*(1 if p[1]<1.9 else .45); w_=ease(t,tB+.2,tB+.6)*2.2; return e/r_*f+np.array([-e[2],0,e[0]])/r_*w_
        d=p-hub; r_=math.hypot(d[0],d[1])+.12; e=np.array([d[0]/r_,d[1]/r_,0]); g=np.array([-e[1],e[0],0]); k=62*math.exp(-r_/2.2)*jet(t); return e*k*.9+g*k*1.1+np.array([0,0,k*.25*np.sign(d[2]+.1)])
    of=lambda t: (1-.30*ease(t,1.02,1.36))*(1-.80*ease(t,tV-.03,tV+.10))*(1-.80*ease(t,tV+.10,tV+.50))
    nuee(P,9,lambda r,t: (r.uniform(-.55,.55),3.0,1.95),lambda r,p,t: (0,-.2,-2.6),.02,.50,seed=1,size=(.05,.12),grow=2.6,life=(.5,.8),mat='suieG',op=.8)
    P.transp=56; zc=lambda p,t: 1-ease(t,1.0,1.3)*max(0,min(1,(-.15-p[1])/.35))
    nuee(P,30,lambda r,t: (r.uniform(-.85,.85),2.85,r.uniform(.25,1.7)),lambda r,p,t: (r.uniform(-4.2,4.2),-r.uniform(7,17),r.uniform(-1.4,3.6)),tB-.02,tB+.26,seed=2,size=(.34,.62),grow=2.1,life=(1.9,2.7),drag=.86,force=vent,opf=of,zone=zc)
    nuee(P,8,lambda r,t: (r.uniform(-1.4,1.4),r.uniform(.3,1.4),r.uniform(.5,2.3)),lambda r,p,t: (r.uniform(-.5,.5),-.4,r.uniform(-.2,.3)),tB+.20,tB+.55,seed=3,size=(.32,.55),grow=1.6,life=(1.7,2.3),mat='suieG',op=.45,force=vent,opf=of,zone=zc)
    nuee(P,11,lambda r,t: (yx[0]+r.uniform(-.70,.70),r.uniform(.55,1.05),yx[2]-r.uniform(.66,1.05)),lambda r,p,t: (r.uniform(-.25,.25),0,r.uniform(-.05,.05)),tB+.16,tB+.40,seed=4,size=(.26,.36),grow=1.05,life=(2.2,2.6),up=0.,op=.95,force=lambda p,v,t: vent(p,v,t) if t>tV-.05 else np.zeros(3),opf=lambda t: 1-.95*ease(t,tV-.02,tV+.14))      # nappe basse : elle cache le chapeau jusqu'au bout
    combat_mats(); etincelles(P,tB+.01,(0,2.7,.6),130,(0,-1,.35),.75,(3.,12.),(.35,.9),seed=3); [etincelles(P,tt+.01,tuple(np.asarray(c.bouts[q][min(n-1,int(tt*30)+1)])),34,(0,0,1),.95,(1.2,4.2),(.18,.42),r=.0042,seed=5+q) for q,tt in ((0,t1),(1,t2))]; etincelles(P,tV+.10,tuple(hub),170,(0,0,1),1.,(3.,10.),(.3,.8),seed=9,r=.0050)
    fx.braises(70,lambda r,t: (r.uniform(-1.6,1.6),r.uniform(-.4,2.6),r.uniform(.2,2.4)),lambda r,p,t: (r.uniform(-.3,.3),r.uniform(-.6,.1),r.uniform(-.2,.4)),n,seed=6,size=(.004,.011),life=(.6,1.3))
    lum_de(P,lambda t: 900*math.exp(-max(0,t-tB)*26)*(t>=tB-.02),'#ffb060',(0,2.2,.9),.3,'boum'); froid(P,((lambda t: 3.2*(1-max(0,noir(t))),'#5f7fd8',(-1.5,.1,1.5),.4),(lambda t: 2.6*(1-max(0,noir(t))),'#5f7fd8',(1.5,.2,1.2),.4),(lambda t: 30*ease(t,tV,tV+.2),'#ffbe78',(-.9,-.4,2.0),.35),(lambda t: 58*ease(t,tV,tV+.2),'#86a8ff',(1.5,2.55,2.3),.35)))
    P.camk([(0,(.30,-3.35,1.60),(.02,2.4,1.22),54,-3),(tB-.02,(.12,-2.30,1.42),(0,2.4,1.18),54,1,'in'),(tB+.14,(.16,-2.62,1.46),(0,2.2,1.25),58,4,'out'),(t1-.05,(yx[0]*.7,-1.05,1.50),(yx[0],yx[1],yx[2]-.04),44,-2),(tV-.05,(yx[0],-.42,yx[2]-.02),(yx[0],yx[1],yx[2]-.02),40,0),(tV+.34,(-.34,-1.16,.74),(-.10,1.50,1.19),52,-6,'out'),(P.dur,(-.50,-1.04,.80),(-.10,1.50,1.23),49,-3,'lin')],foc=lambda t: L3(yx,(0,1.40,1.20),ease(t,tV,tV+.25)),fs=3.2,secousses=((tB,1.5,.5),(tV+.05,.7,.35)),hand=.35)
    finition(P,chocs=((tB+.02,(0,2.4,1.0),.8),(tV+.08,tuple(hub),.45,(1.,.80,.50))),rads=((tV,tV+.30,.05),)); return P
def pf(t,t0):
    """allumage d'une flamme : pouf, dépassement, puis elle cligne une fois comme un œil"""
    if t<t0: return .001
    u=t-t0; return max(.001,(1+.75*math.exp(-u*9)*math.cos(u*22))*min(1,u/.05+.25)*(1-.72*math.exp(-((t-2.06)/.045)**2)))
# ------------------------------------------------------------------ n11 : « Bravo pour la porte. Et la cheminée ? »
def n11(X):
    tb=X.w('u01'); tp=X.w('u01','porte'); te=X.w('u01','Et'); tc=X.w('u01','cheminée'); tf=X.w('u01',end=True); ti=tc+.22
    P=piece(X,None,None,tables=((-1.75,-1.2,0),(1.95,-1.0,1))); n=P.n; c=suie_allumee(P,taille=.37,r=.066,e=20.); q=dict(x=0,y=1.50); H_=dict(ikR=(-.43,-.20,.30),elR=(-.9,.3,-.4))
    K0=pose(**q,yaw=-12,hz=-.22,tx=34,tz=-14,nx=-24,nz=10,gR=54,kR=78,qR=20,gL=-6,kL=60,qL=16,fL=30,ikR=(-.42,-.10,.36),ikL=(.36,-.40,.0)); K1=pose(**q,yaw=2,tx=-5,ty=4,nx=-5,nz=6,ny=7,gR=6,gL=-5,qR=9,qL=9,ikL=(.35,-.10,.09),elL=(.95,.35,.0),**H_)
    K2=pose(**q,yaw=10,tx=2,tz=20,ty=-5,nx=-2,nz=16,ny=-9,gR=8,gL=-6,qR=10,qL=10,ikL=(.66,-.52,.50),elL=(.6,.2,-.8),**H_); K3=pose(**q,yaw=-5,tx=15,tz=-14,ty=6,nx=-16,nz=2,ny=9,hz=-.035,gR=16,kR=18,gL=-3,kL=10,qR=11,qL=11,ikL=(.42,-.13,.70),elL=(.9,.1,-.6),**H_); K4=pose(**q,yaw=-4,tx=9,tz=-12,ty=8,nx=-10,nz=-2,ny=15,hz=-.02,gR=12,kR=12,gL=-3,kL=8,qR=11,qL=11,ikL=(.37,-.12,.10),elL=(.95,.35,0),**H_)
    Ps=au_sol(c,suite(c,n,[(0,K0),(.03,K1,.26),(tp-.17,K2,.18),(te-.10,K3,.20),(tf+.10,K4,.26)],seed=3)); Ws=anime_suie(P,c,Ps,lambda t: 40*t+220*ease(t,0,.5)-20*ease(t,tf,tf+.10)+900*max(0,t-tf-.10)**1.6)
    vo=Voix(X.mots('u01')); P.face(c,visage(dict(sm=.75,mw=.21,ba=6,brow=.02,gx=-.08,gy=.02),vo,(),((tp-.12,dict(gx=.52,ba=13,brow=-.02,bl=dict(z=.05))),(te-.06,dict(gx=-.05,gy=.03,ba=2,brow=.05,bl=dict(z=.10),openL=1.07,openR=1.07)),(tf+.10,dict(mouth='smile',sm=1.,mw=.27,ba=10,brow=.0)),(tf+.22,dict(openR=.04)),(tf+.50,dict(openR=1.05)))))
    he=bl.obj('heri',bl.mesh('heri',herisson())); toc=lambda t: ease(t,ti-.16,ti)-1.25*(ease(t,ti,ti+.12)-.35*ease(t,ti+.10,ti+.3)); en_main(c,he,P,Ws,'R',lambda t: (-.10+.05*math.sin(t*2),.05+.36*max(0,toc(t)),1.),(1,.2,0),gl=-.30)
    public(P,[(-1.42,.05,160),(1.36,-.30,196),(-1.75,.75,150),(1.72,.62,212)],seed=2,vie=.7); vh=P.pts(Ws,'head',(0,-.05,.30),1.5)
    nuee(P,7,lambda r,t: (r.uniform(-.75,-.1),2.55,2.05),lambda r,p,t: (r.uniform(-.3,.3),-.5,-r.uniform(.2,1.1)),ti,ti+.08,seed=5,size=(.05,.13),grow=2.4,life=(.7,1.1),mat='suieG',op=.75); P.transp=32
    nuee(P,6,lambda r,t: (r.uniform(-1.3,1.3),r.uniform(1.9,2.4),r.uniform(.3,1.6)),lambda r,p,t: (r.uniform(-.2,.2),-.1,.1),-.6,.0,seed=6,size=(.30,.5),grow=1.4,life=(2.4,3.4),mat='suieG',op=.22)
    fx.braises(46,lambda r,t: (r.uniform(-1.5,1.5),r.uniform(.2,2.6),r.uniform(.2,2.2)),lambda r,p,t: (r.uniform(-.2,.2),r.uniform(-.2,.2),r.uniform(.0,.5)),n,seed=6,size=(.004,.010),life=(.7,1.5))
    froid(P,((30,'#ffbe78',(-1.0,-.5,2.0),.35),(62,'#86a8ff',(1.5,2.5,2.3),.35),(12,'#ffd9b0',(.7,-.4,1.1),.4)))
    P.camk([(0,(-.50,-.95,.92),lambda t: vh(t)+[0,0,-.10],46,-5),(tp-.05,(-.10,-.90,1.24),lambda t: vh(t)+[.06,0,.02],43,0),(te+.05,(.34,-.84,1.36),lambda t: vh(t)+[.0,0,.06],42,2),(tf+.15,(.26,-.64,1.42),lambda t: vh(t)+[.05,0,.11],43,3),(P.dur,(.26,-.54,1.42),lambda t: vh(t)+[.13,0,.125],46,3)],foc=P.pts(Ws,'head',(0,-.25,.22),1.6),fs=2.6,secousses=((ti,.35,.2),),hand=.45); finition(P); return P
# ------------------------------------------------------------------ n12 : « Elle, c'est Suie. Elle brûle sa bougie par les deux bouts. »
MOUS=dict(mous=1,tache=.7,mouth='line',mw=.11,my=-.60,openL=1.10,openR=1.10)
def n12(X):
    ts=X.w('e07','Suie')-.10; t2=X.w('e07','Elle',n=1); td=X.w('e07','par'); tb=X.w('e07','bouts'); P=piece(X,None,None,avant=True,tables=((2.6,.6,2),),lustre_=False); n=P.n; Y=-1.95
    pl=plume_envers(); Pp=suite(pl,n,[(0,pose(x=.06,y=Y,yaw=180,sR=26,oR=22,eR=50,sL=30,oL=22,eL=54,nx=4,tx=6)),(ts+.05,pose(x=.12,y=Y,yaw=176,sR=14,oR=12,eR=34,sL=-12,oL=3,eL=22,ty=-9,nz=-26,ny=-8,nx=2),.16,'elast')],seed=4,vie=.5); Wp=anime(pl,au_sol(pl,Pp),wind=lambda t,p: np.array([.4*math.sin(t*3),.5,-.5])); P.face(pl,visage({**MOUS,'gx':0.,'gy':-.55,'mw':.15},Voix(X.mots('e07')),(.30,),((ts-.05,dict(gx=.30,gy=-.05)),(ts+.08,dict(gx=.62,gy=0.,openL=1.2,openR=1.2)))))
    yv=Char('mamie',mamie); head_candle(yv,None,True,seed=6); anime(yv,au_sol(yv,suite(yv,n,[(0,pose(x=.84,y=Y-.52,yaw=188,sR=20,oR=16,eR=60,sL=22,oL=16,eL=60,nx=3)),(ts+.12,pose(x=.84,y=Y-.52,yaw=196,sR=20,oR=16,eR=60,sL=22,oL=16,eL=60,nz=-20),.25)],seed=7,vie=.5)),soft_=()); P.face(yv,visage({**MOUS,'mous':1,'my':-.62},None,(.30,),((ts+.16,dict(gx=.55)),)))
    public(P,[(-.64,Y-.74,172,1.,0),(-.55,Y-1.45,182,1.,2),(.42,Y-1.10,178,1.,5),(1.75,Y-1.35,190,1.,7),(-1.75,Y-.95,160,1.,4),(-1.05,Y-2.0,176,1.,9),(.1,Y-2.05,184,1.,1),(1.1,Y-2.1,180,1.,6),(2.3,Y-.2,205,1.,3)],seed=1,face=lambda k: {**MOUS,'mous':(3,1,2)[k%3],'my':(-.58,-.60,-.70)[k%3],'gx':.2*(k%3-1),'openL':1.05+.1*(k%2)},cle='noirs',vie=.6)
    c=suie_allumee(P,taille=.38,r=.066,e=17.); L0=np.array([-3.3,Y+.75]); L1=np.array([-.66,Y+.13]); xy=lambda t: L0+(L1-L0)*eout(t,ts-.02,ts+.20,3); A=pose(yaw=128,tx=34,nx=-24,sR=-50,oR=20,eR=50,sL=60,oL=20,eL=60); B=pose(yaw=206,tx=-12,tz=8,nx=4,nz=-14,ikR=(-.30,-.26,.14),ikL=(.44,-.20,.44),hz=-.06,gR=26,kR=24,gL=-20,kL=20); C=pose(yaw=186,tx=2,ty=9,tz=-6,nx=-6,nz=8,ny=10,gR=6,gL=-10,kL=12,qR=8,qL=10,ikL=(-.10+.0,-.30,.36),ikR=(-.36,-.08,.10),elR=(-.95,.3,0))
    C=pose(yaw=184,ty=-10,nx=-5,nz=-6,ny=-9,gR=-6,gL=10,kR=10,qR=9,qL=8,ikR=(-.46,-.10,.56),elR=(-.9,.1,-.4),ikL=(.35,-.10,.10),elL=(.95,.3,0)); Ps=suite(c,n,[(0,A),(ts+.10,B,.10,'out'),(ts+.34,C,.24)],seed=5,vie=.7)
    for i,p in enumerate(Ps): p['x'],p['y']=xy(i/30.)
    Ps=au_sol(c,Ps); an=lambda t: 1500*(t-ts)*(t<ts+.12)+(t>=ts+.12)*(180+260*(1-math.exp(-(t-ts-.12)*5)))+30*max(0,t-ts)+1250*max(0,t-td+.05)**1.5; Ws=anime_suie(P,c,Ps,an); spirale(P,c,ts-.04,ts+.16,.26,.17); vu=[1. if t>ts-.06 else 0. for t in P.t]; [bl.A.hide(o,vu) for o in cache_perso(c)]
    P.face(c,visage(dict(mouth='smile',sm=1.,mw=.27,ba=8,brow=.02,gx=.0,gy=.02),None,(ts+.9,),((ts+.45,dict(gx=-.35)),(t2+.1,dict(gx=.0,gy=.35)))))
    combat_mats(); etincelles(P,ts+.06,(L1[0]-.1,L1[1],.04),90,(1,-.1,.35),.6,(2.,8.),(.25,.6),seed=4); hub=moyeu(c)
    [nuee(P,4,lambda r,t,q=q: (.06+q*.27+r.uniform(-.02,.02),Y+.02,1.33+r.uniform(-.02,.02)),lambda r,p,t,q=q: (q*r.uniform(.7,1.2),r.uniform(-.1,.2),r.uniform(.05,.25)),.16,.24,seed=8+q,size=(.030,.055),grow=2.6,life=(.4,.6),mat='suieG',op=.85) for q in (-1,1)]
    froid(P,((44,'#ffc080',(.7,.1,2.1),.4),(26,'#8fb0ff',(-1.9,Y-.9,2.4),.4),(26,'#8fb0ff',(2.0,Y-1.0,2.4),.4)))
    cd=lambda dx,dy,dz: (lambda t: hub(t)+np.array([dx,dy,dz])); P.camk([(0,(.20,1.46,1.56),(.12,Y,1.36),57,4),(.26,(.19,1.20,1.50),(.12,Y,1.36),53,3,'lin'),(ts-.02,(.16,.44,1.40),(.10,Y,1.36),44,2),(ts+.26,(-.30,.70,1.46),(-.40,Y,1.46),50,-4,'back'),(t2-.05,(-.38,.52,1.52),(-.46,Y,1.52),48,-3),(t2+.62,cd(.30,1.26,.20),cd(0,0,.13),43,-6),(td-.05,cd(-.42,1.00,.62),cd(0,0,.09),46,4),(tb,cd(-.10,.34,1.16),cd(0,.02,.0),52,14),(P.dur,cd(.06,.22,1.30),cd(0,.02,.0),52,26)],foc=lambda t: hub(t) if t>t2+.2 else L3((.05,Y+.2,1.3),hub(t),ease(t,t2-.1,t2+.2)),fs=2.4,secousses=((ts+.05,.7,.25),),hand=.4); finition(P,rads=((ts-.06,ts+.16,.05),)); return P
# ------------------------------------------------------------------ n13 : « Je vais deux fois plus vite. Je dure deux fois moins. » le tour de la salle, puis tête en bas au lustre
def n13(X):
    ta=X.w('u02'); tv=X.w('u02','vite',end=True); tj=X.w('u02','Je',n=1); tf=X.w('u02',end=True); t0=ta+.30; tA=max(t0+1.0,tj-.16); tS=tA-.30
    P=piece(X,lambda t: 1.-.86*ease(t,tA-.35,tA+.05),None,avant=True,tables=((2.45,.10,2),)); n=P.n; D=P.D; c=suie_allumee(P,taille=.38,r=.066,e=22.); k=(tA-t0)
    R_=[(0,(-.30,-1.75,0)),(t0,(-.30,-1.75,0)),(t0+.14*k,(1.15,-1.9,.05)),(t0+.27*k,(2.35,-1.0,.55)),(t0+.38*k,(2.45,.15,.77)),(t0+.50*k,(1.7,1.55,.45)),(t0+.62*k,(-.1,1.75,.0)),(t0+.74*k,(-2.1,1.35,.55)),(t0+.86*k,(-3.05,-.2,1.06)),(t0+.96*k,(-1.9,-1.7,1.25)),(tA,(-.10,-.95,1.55))]
    from scipy.interpolate import PchipInterpolator as PI; q_=np.array([a for a,_ in R_]); xy=PI(q_,np.array([b for _,b in R_],float)); XY=lambda t: xy(min(max(t,0),tA))
    HA=pose(x=0,y=0,z=0,yaw=6,pitch=180); S_=pose(yaw=168,hz=-.13,tx=26,tz=-26,nx=-20,nz=22,gR=40,kR=60,qR=8,gL=-24,kL=44,qL=6,sR=-46,oR=22,eR=70,sL=58,oL=18,eL=84); S0=pose(yaw=174,tx=-2,nx=-3,nz=8,ny=7,qR=8,qL=8,sR=20,oR=14,eR=40,ikL=(.35,-.10,.10),elL=(.95,.35,0)); CO=pose(yaw=150,tx=32,tz=14,nx=-20,nz=58,ny=-6,sR=-62,oR=22,eR=22,sL=-58,oL=22,eL=24)
    V=dict(yaw=184,pitch=0,gR=96,kR=104,qR=10,gL=96,kL=104,qL=10,tx=6,nx=-18); H1=pose(**V,sR=8,oR=52,eR=20,sL=10,oL=56,eL=20,nz=-10); H2=pose(**{**V,'tx':10,'nx':-14},sR=30,oR=70,eR=70,sL=34,oL=74,eL=72,nz=10,ny=8); H3=pose(**{**V,'nx':-6},sR=6,oR=40,eR=30,sL=150,oL=30,eL=30,nz=-24,ny=-6)
    Ps=suite(c,n,[(0,S0),(t0-.20,S_,.16),(t0,CO,.05,'out'),(tS+.02,H1,.24,'ez'),(tj+.10,H2,.24),(tf+.05,H3,.22)],seed=4,vie=.7); bal=lambda t: (17*math.exp(-(t-tA)*1.1)+3.5)*math.cos((t-tA)*3.9) if t>tA else 0.
    top=np.array([.0,.35-.86,HP-.10-.86]); hc=.80; ang_=lambda d: math.degrees(math.atan2(d[0],-d[1])); y0=150.
    for i,p in enumerate(Ps):
        t=i/FPS; x,y,z=XY(t); d=(XY(t+.02)-XY(t-.02)); w=ease(t,t0-.02,t0+.05)
        if np.linalg.norm(d)>1e-4: y0+=((ang_(d)-y0+180)%360-180)                 # cap déroulé, sans saut
        if t<tS: p['x'],p['y'],p['z']=x,y,z; p['yaw']=lerp(p['yaw'],y0,w) if t>=t0-.02 else p['yaw']; p['roll']=-16*w; p['pitch']=0.; y1=y0
        else:                                                                  # salto arrière, jarrets sur la jante, puis le corps pend et se balance
            u=ease(t,tS,tA); a=bal(t); yh=184.+360*round((y1-184.)/360); Y=lerp(y1,yh,u); pc=-180*u+a; Rh=(RZ(yh)@RX(-180+a))[:3,:3]; Ch=top+np.array([0,-.03,.0])-Rh@np.array([0,0,c.leg-hc]); C0=XY(tS)+[0,0,hc]; C=L3(C0,Ch,u)+np.array([0,0,.22*math.sin(math.pi*u)]); Rt=(RZ(Y)@RX(pc))[:3,:3]; p['x'],p['y'],p['z']=C-Rt@np.array([0,0,hc]); p['yaw'],p['pitch'],p['roll']=Y,pc,-16*(1-u)
    course(Ps,t0-.02,tS+.04,1.35); sous=lambda t: ease(t,tA-.10,tA+.04); an=lambda t: 30*t+2300*max(0,min(t,tA+.3)-t0+.10)+380*max(0,t-tA-.3)
    sh_=lambda t: 1-.34*ease(t,tA-.05,tA+.10); sz=lambda t: sh_(t)*(1-.84*ease(t,tf-.02,tf+.10)*(1-ease(t,tf+.30,tf+.46))+.40*math.exp(-((t-tf-.50)/.08)**2)); c.ex['size']=([sh_(t) for t in P.t],[sz(t) for t in P.t]); Ws=anime_suie(P,c,Ps,an,sous=sous,souple=1.1); spirale(P,c,t0,tA-.02,.34,.17)
    vo=Voix(X.mots('u02')); P.face(c,visage(dict(sm=.8,mw=.23,ba=10,brow=.0,gx=.0,gy=.02),vo,(tj+.8,),((tj,dict(ba=-4,brow=.06,openL=1.08,openR=1.08)),(tf+.05,dict(mouth='o',mo=.30,mw=.11,gx=.45,gy=.55,brow=.14,ba=-12)),(tf+.42,dict(mouth='teeth',mo=.45,mw=.24,gx=.0,gy=.05,ba=-10)))))
    G=[(-1.15,-2.75,168),(.55,-2.95,184),(1.75,-2.95,200),(3.2,-3.0,220),(3.5,1.55,262),(3.3,2.6,300),(1.75,2.35,330),(-1.75,2.45,20),(-2.55,2.75,40),(-2.3,-3.0,150)]; public(P,[(x,y,math.degrees(math.atan2(-x,y+.2))) for x,y,_ in G],seed=3,vie=1.2)
    if getattr(D,'lus',None):                                                  # le lustre encaisse et balance
        Ml=[T(*LUS)@RX(-.0+(7*math.exp(-(t-tA)*1.3)*math.cos((t-tA)*4.2) if t>tA-.02 else 0.)) for t in P.t]; bl.A.mats(D.lus,Ml)
    combat_mats(); etincelles(P,t0+.01,(-.30,-1.75,.05),110,(-1,.1,.35),.6,(2.,9.),(.25,.7),seed=4); etincelles(P,tA,tuple(top),60,(0,0,-1),.9,(1.,4.),(.3,.7),seed=5); vh=P.pts(Ws,'head',(0,-.05,.20),2.6)
    froid(P,((lambda t: 34*ease(t,tA-.1,tA+.1),'#ffbe78',(-.75,-2.35,1.0),.35),(22,'#ffbe78',(.8,-.4,1.5),.4),(34,'#8fb0ff',(1.5,.6,1.7),.35)))
    # caméra au centre : elle tourne sur elle-même pour suivre la traînée, puis plonge sous le lustre
    vt=P.pts(Ws,'torso',(0,0,.42),5.5); cible=lambda t: vt(t+.03)
    cam0=np.array([.05,.25,1.38]); cam1=np.array([.10,-2.42,1.46]); mv=lambda t: L3(cam0,(.0,-.55,1.40),ease(t,t0,t0+.5*k)); P.camk([(0,(.35,.35,1.30),lambda t: vh(t)+[0,0,.12],44,2),(t0,(.20,.25,1.34),lambda t: vh(t)+[0,0,.10],46,-2),(t0+.10*k,(.15,.15,1.36),cible,58,-8,'lin'),(tS,(.05,-.75,1.42),cible,60,-10,'lin'),(tA+.04,(.02,-2.62,1.52),lambda t: vh(t)*[.6,1,1]+[0,0,.06],61,6,'lin'),(tj+.55,(.10,-2.55,1.44),lambda t: vh(t)*[.6,1,1]+[0,0,.00],55,-2),(P.dur,(-.06,-2.34,1.34),lambda t: vh(t)*[.6,1,1]+[0,0,-.10],50,2)],foc=lambda t: cible(t) if t<tS+.1 else vh(t)+[0,-.2,0],fs=2.8,secousses=((t0+.02,.6,.25),(tA,.8,.3)),hand=.4)
    finition(P,traits=((t0+.02,t0+.34,.42,dict(c=lambda t: cible(t))),),chocs=((tA,tuple(top),.35,(1.,.85,.6)),)); return P

"""Partie 3 : l'Éternueur sur le toit, la bouche à la fenêtre, les bâillements en dominos (n15 à n22)."""
from acte4 import *
import creperie,cast2,ville
from cast3 import *
from acte2 import en_cire,flamme_off
from props import crepe_mats,crepe_geo
from vent import souffle_jet,haleine
from scipy.interpolate import PchipInterpolator as PI
HAUT=[dict(sR=158,oR=16,eR=44,sL=158,oL=16,eL=44,nx=-40,tx=-10),dict(sR=164,oR=22,eR=40,sL=40,oL=14,eL=90,nx=-36,nz=10,tx=-8),dict(sR=40,oR=10,eR=100,sL=166,oL=20,eL=40,nx=-38,nz=-12,tx=-8),dict(sR=152,oR=24,eR=60,sL=152,oL=24,eL=60,nx=-34,tx=-6,hz=-.10,gR=18,kR=34,gL=18,kL=34)]
def avec(poses,fn):
    """public() avec une autre famille de poses"""
    a=creperie.PEUR; creperie.PEUR=poses
    try: return fn()
    finally: creperie.PEUR=a
def fumette(P,pos,t0,seed=0,n=4,k=1.):
    """la petite fumée d'une mèche qui s'éteint : un filet pâle qui ondule"""
    fx.filet(P,pos,t0,dur=.30+.06*n,vie=1.05,v=.60*(.7+.3*k),W=.034*k,seed=seed,ond=.10*k)
def bouche(c,Ws): return np.array([w['gueule'][:3,3] for w in Ws])
def meche(c,Ws,h=None): return np.array([(m@np.array([0,0,(c.ex.get('ch',.30) if h is None else h)+.03,1.]))[:3] for m in c.Mb]) if hasattr(c,'Mb') else None
OE_=lambda **k: {**dict(openL=1.,openR=1.),**k}
# ------------------------------------------------------------------ n15 : des pas sur le toit, « Ah… ah… ah… »
def n15(X):
    A=[X.w('x01','Ah',n=k) for k in range(3)]; pas=(.10,.62,1.14) if X.dur>2.2 else (.08,.45,.80); tr=lambda t: sum(.9*math.exp(-(t-q)*7)*math.sin((t-q)*30)*(t>=q) for q in pas)
    P=piece(X,lambda t: .8,lambda t: 1.,avant=True,plafond=False,tables=((2.7,.3,2),),lustre_=False,amb=.62); n=P.n; tire=lambda t: sum(ease(t,a-.05,a+.22)*(1-ease(t,a+.24,a+.34)) for a in A)
    r=np.random.default_rng(4); L=[]
    for j,(yy,nb) in enumerate(((-3.6,7),(-2.75,6),(-1.9,7),(-1.05,6),(-.2,7),(.65,6))):
        for i in range(nb): L.append((-3.0+i*1.0+(.5 if nb==6 else 0)+r.uniform(-.12,.12),yy+r.uniform(-.12,.12),180+r.uniform(-26,26),r.uniform(.94,1.05),(i*3+j*5)%8))
    def geste(i,t):                                                              # un pas : tout le monde sursaute ; un « Ah… » : tout le monde rentre la tête, un peu plus à chaque fois ; et on suit les pas des yeux
        d=dict(dz=0.,an=0.,sq=1.,cap=0.,ry=0.); s_=1 if i%2 else -1
        for a in pas:
            u=t-a
            if u>0: d['dz']+=max(0.,1.05*u-5.4*u*u)*(.8+.4*(i%3)/2); d['an']+=-7*math.exp(-u*6)*math.cos(u*12); d['sq']*=1-.07*math.exp(-max(0,u-.19)*13)*(u>.19)
        for k,a in enumerate(A): g=ease(t,a-.04,a+.16)*(1-ease(t,a+.26,a+.40) if k<2 else 1.); d['sq']*=1-(.045+.035*k)*g; d['an']+=(3.5+2.5*k)*g; d['ry']+=s_*(1.5+1.5*k)*g*math.sin(t*34+i)*.5
        d['cap']=s_*0.+16*(ease(t,pas[0],pas[0]+.2)-ease(t,pas[1],pas[1]+.25)*1.6+ease(t,pas[2],pas[2]+.25)*1.3); return d
    L=[q for q in L if math.hypot(q[0]-.02,q[1]+1.45)>.80 and math.hypot(q[0]-.86,q[1]+1.35)>.78]
    avec(HAUT,lambda: public(P,L,flammes=lambda t: 1.+.55*tire(t),seed=2,face=lambda k: dict(mouth=('o','wavy','open')[k%3],mo=.30,mw=.13,ba=-16,brow=.10,openL=1.16,openR=1.16,gy=.30),cle='haut',vie=.7,gestes=geste))
    c=plume_envers(); q=lambda **k: pose(x=.02,y=-1.45,yaw=178,**k); Ps=suite(c,n,[(0,q(tx=-6,nx=-26,sR=20,oR=16,eR=60,sL=20,oL=16,eL=60)),(pas[0]+.05,q(tx=-10,nx=-38,nz=10,sR=30,oR=20,eR=80,sL=24,oL=18,eL=70,hz=-.02),.14,'back'),(A[2]+.1,q(tx=-8,nx=-36,nz=-14,sR=150,oR=22,eR=52,sL=150,oL=22,eL=52,hz=-.05),.20,'back')],seed=3,vie=.7); anime(c,Ps,wind=lambda t,p: np.array([0,0,.9*tire(t)])); P.face(c,visage(OE_(mouth='wavy',mw=.17,gy=.42,brow=.10,ba=-12),None,(pas[1]+.1,),((A[0],dict(gx=.3)),(A[1],dict(gx=-.25)),(A[2]+.05,dict(gx=0.,mouth='o',mo=.3,mw=.10,openL=1.15,openR=1.15)))))
    s=suie_allumee(P,taille=.34,e=15.,size=([1+.5*tire(t) for t in P.t],)*2); q=lambda **k: pose(x=.88,y=-1.35,yaw=192,**k); Qs=suite(s,n,[(0,q(tx=-4,nx=-24,sR=20,oR=16,eR=50,sL=20,oL=16,eL=50)),(pas[0]+.10,q(tx=-8,nx=-36,nz=-10,sR=26,oR=16,eR=60,sL=30,oL=14,eL=100),.16,'back')],seed=6,vie=.7); anime_suie(P,s,Qs,lambda t: 60*t); P.face(s,visage(OE_(mouth='line',mw=.14,gy=.45,ba=8,brow=.02),None,(1.0,),((A[1],dict(gx=.3)),(A[2],dict(ba=14)))))
    # la poussière tombe des poutres à chaque pas
    for k,a in enumerate(pas): nuee(P,7,lambda r,t,k=k: ((-1.55,1.75,-1.35,1.55)[k%4]+r.uniform(-.35,.35),-1.2+r.uniform(-.7,.5),3.05+r.uniform(-.1,.1)),lambda r,p,t: (r.uniform(-.2,.2),r.uniform(-.2,.2),r.uniform(-1.6,-.6)),a,a+.10,seed=20+k,size=(.05,.12),grow=2.,life=(.6,1.1),mat='suieG',op=.42,drag=.95,up=-.6)
    P.transp=36; froid(P,((90,'#ffc98a',(.4,-1.0,3.0),.8),(60,'#ffbf7a',(-2.4,-2.4,2.7),.6),(50,'#8fb0ff',(2.8,-3.2,2.7),.6)))
    P.camk([(0,(.36,.72,5.15),(.38,-1.62,1.0),54,-9),(A[0],(.40,.46,4.85),(.42,-1.56,1.1),51,-4),(X.dur,(.46,-.02,4.20),(.44,-1.44,1.32),47,6)],foc=lambda t: np.array([.4,-1.4,1.55]),fs=4.,secousses=tuple((a,1.3,.35) for a in pas),hand=.4); finition(P); return P
# ------------------------------------------------------------------ n16 : « Lui, s'il éternue, y a plus de quartier. »
def n16(X):
    P=piece(X,None,None,avant=True,tables=((2.6,.6,2),),lustre_=False); n=P.n; ta=X.w('u03'); te=X.w('u03','éternue'); tq=X.w('u03','plus'); Y=-1.75
    s=suie_allumee(P,taille=.36,e=17.); q=lambda **k: pose(x=.26,y=Y,yaw=184,**k); Ps=suite(s,n,[(0,q(tx=4,nx=-20,nz=-14,ikR=(-.34,-.20,.12),ikL=(.36,-.10,.12))),(ta+.02,q(tx=14,nx=-6,nz=16,ny=6,hz=-.04,ikR=(-.44,-.24,.62),elR=(-.9,.2,-.5),ikL=(.36,-.10,.12)),.18,'back'),(te-.05,q(tx=6,nx=-18,nz=10,ny=-6,ikR=(-.46,-.16,.86),elR=(-.95,.2,-.3),ikL=(.40,-.12,.20)),.18,'back'),(tq,q(tx=16,nx=-2,nz=8,ny=4,hz=-.05,ikR=(-.48,-.30,.56),elR=(-.9,.2,-.5),ikL=(.48,-.30,.56),elL=(.9,.2,-.5)),.16,'back')],seed=5,vie=.8); Ws=anime_suie(P,s,au_sol(s,Ps),lambda t: 70*t+240*max(0,t-tq)); P.face(s,visage(OE_(ba=6,brow=.04,mw=.19,gx=-.1,gy=.05),Voix(X.mots('u03')),(ta+.34,),((te-.06,dict(gy=.55,gx=.15,ba=-6,brow=.10)),(tq-.04,dict(gy=.02,gx=-.12,ba=12,brow=-.02,openL=1.12,openR=1.12)))))
    c=plume_envers(); q=lambda **k: pose(x=-.52,y=Y-.34,yaw=172,**k); Pp=suite(c,n,[(0,q(tx=2,nx=-24,nz=-16,sR=-18,oR=2,eR=14,sL=22,oL=16,eL=60)),(ta+.10,q(tx=8,nx=-4,nz=-30,ny=-6,sR=-20,oR=2,eR=14,sL=22,oL=16,eL=60),.2),(te+.05,q(tx=0,nx=-28,nz=-12,sR=-14,oR=2,eR=20,sL=26,oL=18,eL=70),.2,'back'),(tq+.12,q(tx=-4,nx=2,nz=-24,hz=-.04,sR=-10,oR=3,eR=26,sL=40,oL=20,eL=100),.2,'back')],seed=3,vie=.7); anime(c,au_sol(c,Pp),wind=lambda t,p: np.array([.2,.3,-.4])); P.face(c,visage(OE_(mouth='wavy',mw=.16,ba=-8,brow=.07,gx=-.30),None,(1.4,),((te+.02,dict(gx=.0,gy=.5)),(tq+.12,dict(gx=-.35,gy=0.,mouth='o',mo=.3,mw=.10,openL=1.18,openR=1.18)))))
    y_=Char('yvon',yvon); head_candle(y_,None,True,seed=5); q=lambda **k: pose(x=1.10,y=Y-.62,yaw=196,**k); Py=suite(y_,n,[(0,q(tx=0,nx=-20,sR=20,oR=16,eR=40,sL=20,oL=16,eL=40)),(te,q(tx=0,nx=-26,nz=12,sR=24,oR=16,eR=50,sL=20,oL=16,eL=40),.2)],seed=8,vie=.6); anime(y_,au_sol(y_,Py),soft_=('mous','jaw'),souple=.5); P.face(y_,visage(dict(openL=1.05,openR=1.05,gy=.4,ba=-8),None,(.9,),((tq+.1,dict(gy=0.,gx=.3)),)))
    public(P,[(-1.45,Y-.9,165,1.,4),(-.62,Y-1.45,178,1.,2),(.30,Y-1.25,182,1.,5),(1.95,Y-1.2,196,1.,7),(-2.1,Y-1.8,166,1.,9),(1.2,Y-1.9,186,1.,6),(-.1,Y-2.2,180,1.,1)],seed=3,face=lambda k: dict(mouth=('wavy','o')[k%2],mo=.25,mw=.14,ba=-14,brow=.08,openL=1.12,openR=1.12,gy=.35),vie=.6)
    nuee(P,9,lambda r,t: (r.uniform(-.9,1.),Y+r.uniform(-.2,.5),2.6+r.uniform(-.1,.2)),lambda r,p,t: (r.uniform(-.1,.1),r.uniform(-.1,.1),r.uniform(-1.1,-.4)),.0,te+.2,seed=31,size=(.03,.08),grow=2.,life=(.7,1.2),mat='suieG',op=.35,drag=.96,up=-.4)
    froid(P,((40,'#ffc080',(.7,.1,2.1),.4),(26,'#8fb0ff',(-1.9,Y-.9,2.4),.4),(26,'#8fb0ff',(2.0,Y-1.0,2.4),.4))); P.transp=32
    P.camk([(0,(-.10,.80,1.40),(-.08,Y,1.44),48,4),(ta+.1,(-.02,.58,1.42),(.01,Y,1.42),47,2),(te+.1,(.0,.46,1.30),(.02,Y,1.54),48,-3,'ez'),(X.dur,(.03,.30,1.38),(.04,Y,1.46),47,-1)],foc=lambda t: np.array([.26,Y+.2,1.35]),fs=2.4,hand=.45); finition(P); return P
# ------------------------------------------------------------------ n17 : « Et l'autre… le regardez surtout pas. » la bouche à la fenêtre
FEN=dict(y=.60,z=1.02,w=1.30,h=1.46)
def mur_perce(P):
    """le mur de droite, percé d'une vraie fenêtre ; derrière, la nuit"""
    y,z,w,h=FEN['y'],FEN['z'],FEN['w'],FEN['h']; x=creperie.XD_; g=[box(.12,4.2,z,0,1,'chaux').at(x+.06,y,z/2),box(.12,4.2,3.6-z-h,0,1,'chaux').at(x+.06,y,z+h+(3.6-z-h)/2),box(.12,2.1-w/2,h,0,1,'chaux').at(x+.06,y-w/2-(2.1-w/2)/2,z+h/2),box(.12,2.1-w/2,h,0,1,'chaux').at(x+.06,y+w/2+(2.1-w/2)/2,z+h/2)]
    g+=[soft(.045,.26,.90,.012,'lambris',5).at(x-.022,y-2.0+.29*i,.49) for i in range(14)]+[soft(.10,4.2,.085,.022,'poutre',12).at(x-.045,y,.985)]+[soft(.18,.22,3.55,.035,'poutre',8).at(x-.03,y+s*1.55,1.78) for s in (-1,1)]
    bl.obj('murP',bl.mesh('murP',join(g))); f=creperie.fenetre(w,h,True); f=join([f]) if not isinstance(f,list) else f
    M('verreP','#8fb4ff',rough=.05,trans=.0); return x
def n17(X):
    tu=X.w('u04'); tr=X.w('u04','regardez'); tb=X.w('x02'); te=X.w('x02',end=True); P=piece(X,None,None,avant=False,tables=(),lustre_=False,amb=.45); n=P.n; D=P.D; [setattr(o,'hide_render',True) for o in [D.md]+D.fen+[D.porte]]; x=mur_perce(P); y,z,w,h=FEN['y'],FEN['z'],FEN['w'],FEN['h']
    fr=lambda: join([box(.05,.09,h+.05,.010,1,'bleuC').at(xx,0,h/2) for xx in (-w/2,w/2)]+[box(w+.05,.09,.06,.010,1,'bleuC').at(0,0,zz) for zz in (0,h)]+[soft(.20,.24,.33,.03,'granitC',5).at(s*(w/2+.13),-.02,.17+k*.34) for s in (-1,1) for k in range(int(h/.34)+1)]+[soft(w+.70,.26,.24,.04,'granitC',8).at(0,-.02,h+.15),soft(w+.62,.34,.09,.03,'granitC',6).at(0,-.05,-.07)])
    bl.obj('cadreP',bl.mesh('cadreP',fr()),M=T(x-.02,y,z)@RZ(-90)); rideau(P,x-.205,y,z,w,h,lambda t: .10*fx.noise1(t*1.4,3)+.35*ease(t,tb-.1,tb+.3))
    nuit_dehors(P,(x+150,y+36,50),25,(x-2.5,y,1.65))
    b=bailleur(P,e=10.); zb=lambda t: lerp(-2.05,-.42,ease(t,tr-.15,tb-.10))+.04*math.sin(t*3); OU=lambda t: .02+.30*ease(t,tb-.42,tb-.08)+1.10*ease(t,tb-.06,tb+.42)+.04*math.sin(t*23)*(t>tb); Qb=suite(b,n,[(0,pose(x=x+.86,y=y,yaw=-90,tx=0,nx=4,sR=10,oR=14,eR=30,sL=10,oL=14,eL=30)),(tb-.05,pose(x=x+.80,y=y,yaw=-90,tx=8,nx=-4,sR=120,oR=60,eR=70,sL=120,oL=60,eL=70),.35),(te-.1,pose(x=x+.72,y=y,yaw=-90,tx=14,nx=-2,sR=130,oR=64,eR=60,sL=130,oL=64,eL=60),.4)],seed=6,vie=.6)
    for p,t in zip(Qb,P.t): p['z']=zb(t)
    poses_baille(Qb,OU,1.12,1.15); Wb=anime(b,Qb); P.face(b,visage(dict(mouth='none',openL=.32,openR=.32,lid=.5,ba=-16,brow=.14),None,(tr+.9,),((tb-.05,dict(openL=0.,openR=0.,brow=.26)),)))
    # deux curieux, de dos, qui se retournent (évidemment)
    public(P,[(x-.62,y+.46,72,.60,4),(x-.66,y-.44,108,.64,1)],seed=5,vie=1.4,flammes=1.)
    mb=bouche(b,Wb); BO=lambda t: mb[min(n-1,max(0,int(round(t*30))))]
    froid(P,((60,'#ffc080',(x-1.3,y-.2,2.6),.5),(lambda t: 55*ease(t,tr,tb),'#b9c6ff',(x+.35,y-.75,2.45),.3),(120,'#8fa8ff',(x+1.6,y+1.4,3.2),.6)))
    P.camk([(0,(x-3.35,y-.35,1.62),(x,y,1.70),50,-4),(tr,(x-2.95,y-.20,1.62),(x,y,1.72),47,-2),(tb-.10,(x-2.45,y-.05,1.60),(x+.3,y,1.76),44,2),(te-.05,(x-.62,y,1.66),(x+.6,y,1.72),50,8,'in'),(X.dur,(x-.18,y,1.66),(x+.6,y,1.70),56,12)],foc=lambda t: BO(t)+[-.05,0,0] if t>tr else np.array([x,y,1.7]),fs=2.2,hand=.45,secousses=((tb+.2,.7,.8),)); finition(P,traits=((tb+.10,te,.10,dict(c=lambda t: tuple(BO(t)))),)); return P
def nuit_dehors(P,pos,R,cam):
    """ciel de nuit derrière une fenêtre : fond bleu, étoiles, la même lune que partout"""
    from monde import lune,lune_mat
    M('cielF','#0c1540',emi='#16245f',emi_k=.55,rough=1.,hz=False); u=np.asarray(pos,float)-np.asarray(cam,float); u/=np.linalg.norm(u); c=np.asarray(cam)+u*230; bl.obj('cielF',box(560,.1,420,0,1,'cielF'),M=bl.look(c,np.asarray(cam,float))@RX(90)); lune_mat('#fbeedd',1.15); lune(pos,R,cam)
    M('etoF','#ffffff',emi='#dfe8ff',emi_k=5.,rough=1.,hz=False); r=np.random.default_rng(3); L=[]
    for k in range(46): d=u+r.normal(0,.42,3); d/=np.linalg.norm(d); L.append(sphere(r.uniform(.18,.46),6,'etoF').at(*(np.asarray(cam)+d*200)))
    bl.obj('etoF',bl.mesh('etoF',join(L)))
def rideau(P,x,y,z,w,h,vent):
    """deux rideaux à carreaux de part et d'autre, qui frémissent"""
    for s in (-1,1):
        Ms=[]; u=np.linspace(0,1,30); v=np.linspace(0,1,16); U,V=np.meshgrid(u,v,indexing='ij'); k=1-.52*np.exp(-((V-.62)/.20)**2); P_=np.stack([s*(w/2+.16-(w*.30)*U*k),-.02+.030*np.sin(U*24)*(.6+.4*V),h*(1-V*1.03)+.06],2); N=np.cross(np.gradient(P_,axis=0),np.gradient(P_,axis=1)); N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-9); inv=N[...,1].mean()>0; N*=-1 if inv else 1; n,m=30,16; q=(np.arange(n-1)[:,None]*m+np.arange(m-1)[None]).ravel(); t=np.concatenate([np.stack([q,q+m,q+m+1],1),np.stack([q,q+m+1,q+1],1)]); t=t[:,::-1] if inv else t
        o=bl.obj('rid%d'%s,bl.mesh('rid%d'%s,Mesh(P_,N,np.stack([U*w*.9,V*h],2),t,'vichyR'))); bl.A.mats(o,[T(x,y,z+h)@RZ(-90)@RX(-22*vent(t_))@T(0,0,-h) for t_ in P.t])
    bl.obj('tringle',bl.mesh('tringle',join([tube([(-w/2-.26,0,0),(w/2+.26,0,0)],.017,12,'brass'),*[sphere(.036,16,'brass').at(s*(w/2+.27),0,0) for s in (-1,1)],*[torus(.030,.006,20,8,'brass').ry(90).at(s*(w/2+.15-.075*k),0,0) for s in (-1,1) for k in range(5)]])),M=T(x,y,z+h+.06)@RZ(-90))

# ------------------------------------------------------------------ n18 : « Un bâillement, ça s'attrape. Et bâiller… c'est souffler. »
SOMB=dict(mouth='wavy',mw=.17,mo=.3)
def n18(X):
    ta=X.w('e08'); t1=X.w('e08','attrape')-.06; t2=X.w('e08','bâiller'); t3=X.w('e08','souffler'); P=piece(X,None,None,avant=True,tables=((2.7,.4,2),),lustre_=False); n=P.n; P.transp=40; Y=-1.70
    c=baillant('costaud',costaud,'skin2'); head_candle(c,None,True,seed=3); ff=t3+.16; OU=lambda t: 1.16*ease(t,t1,t1+.42)+.16*ease(t,t1+.42,t3-.02)+(.045*math.sin(t*25)+.05*math.sin((t-t1)*8.5))*ease(t,t1+.34,t1+.55)*(t<t3)-.52*ease(t,t3-.04,t3+.14); q=lambda **k: pose(x=.0,y=Y,yaw=180,**k)
    Ps=suite(c,n,[(0,q(tx=2,nx=4,nz=16,sR=20,oR=20,eR=60,sL=20,oL=20,eL=60)),(ta+.30,q(tx=4,nx=2,nz=-8,ny=6,sR=34,oR=20,eR=100,sL=34,oL=20,eL=100,hz=-.02),.18,'back'),(t1-.02,q(tx=-14,nx=-8,sR=120,oR=70,eR=60,sL=120,oL=70,eL=60,hz=.02),.42,'ez'),(t1+.44,q(tx=-17,nx=-9,nz=-7,ty=5,sR=138,oR=66,eR=50,sL=118,oL=72,eL=66,hz=.05),.30,'ez'),(max(t2,t1+.78),q(tx=-22,nx=-12,nz=8,ty=-6,sR=126,oR=70,eR=62,sL=146,oL=66,eL=44,hz=.07),.36,'ez'),(t3-.05,q(tx=4,nx=-12,sR=96,oR=60,eR=80,sL=96,oL=60,eL=80,hz=-.03),.16,'back')],seed=5,vie=.8); poses_baille(Ps,OU,av=.0)
    for i,p in enumerate(Ps):                                                  # figé : plus aucun mouvement
        k=int(round((t3+.52)*30)); 
        if i>k: p.update({a:(b if not isinstance(b,dict) else dict(b)) for a,b in Ps[k].items()})
    Ws=anime(c,au_sol(c,Ps)); mb=bouche(c,Ws); BO=lambda t: mb[min(n-1,max(0,int(round(t*30))))]; ch=np.array([(np.array(m)@np.array([0,0,.36,1.]))[:3] for m in c.Mb]) if hasattr(c,'Mb') else np.array([[0,Y,2.05]]*n); FL=lambda t: ch[min(n-1,max(0,int(round(t*30))))]
    P.face(c,visage(OE_(mouth='wavy',mw=.18,ba=-10,brow=.06),None,(.5,),((ta+.30,dict(gx=.35,openL=.8,openR=.8,lid=.25)),(ta+.75,dict(gx=.1,openL=.55,openR=.55,lid=.45,mouth='o',mo=.4,mw=.10)),(t1+.03,dict(mouth='none',openL=0.,openR=0.,brow=.20,ba=-18)),(t3+.30,dict(openL=.0)))))
    flamme_off(P,c,ff,.10); en_cire(P,c,t3+.26,.55); fumette(P,FL,ff+.06,seed=3)
    haleine(P,lambda t: BO(t)+[0,.10,.03],lambda t: FL(t)+[0,.05,.10],t3,t3+.28,mil=lambda t: (BO(t)+FL(t))/2+[0,.34,.05],seed=2,r=.14,W=.16)
    # la voisine, juste après
    v=baillant('mamie',mamie,'skin1'); head_candle(v,None,True,seed=6); O2=lambda t: 1.05*ease(t,t3+.30,t3+.62); Q=lambda **k: pose(x=.88,y=Y-.30,yaw=192,**k); Pv=suite(v,n,[(0,Q(nz=-6,nx=4,sR=20,oR=16,eR=80,sL=-10,oL=1,eL=30)),(t1+.12,Q(nz=-34,nx=0,sR=30,oR=16,eR=100,sL=-10,oL=1,eL=36),.18,'back'),(t3+.24,Q(nz=-10,nx=-20,tx=-10,sR=100,oR=50,eR=70,sL=100,oL=50,eL=70),.3)],seed=9,vie=.7); poses_baille(Pv,O2,av=.0); anime(v,au_sol(v,Pv)); P.face(v,visage(OE_(ba=-10,brow=.06,mouth='wavy',mw=.14),None,(.9,),((t1+.14,dict(gx=-.45,openL=1.15,openR=1.15,mouth='o',mo=.3,mw=.1)),(t3+.02,dict(openL=.6,openR=.6,lid=.4)),(t3+.34,dict(mouth='none',openL=0.,openR=0.,brow=.2)))))
    public(P,[(-.82,Y-.55,168,1.,2),(-.40,Y-1.25,176,1.,5),(.42,Y-1.35,184,1.,7),(-1.5,Y-1.1,165,1.,4),(1.65,Y-1.0,196,1.,1),(-1.1,Y-2.0,174,1.,9),(.05,Y-2.1,180,1.,6),(1.1,Y-2.0,186,1.,3)],seed=4,face=lambda k: dict(mouth=('wavy','o')[k%2],mo=.25,mw=.14,ba=-14,brow=.08,openL=1.1,openR=1.1,gx=.2*(k%3-1)),vie=.7)
    froid(P,((46,'#ffc080',(.8,.2,2.2),.4),(26,'#8fb0ff',(-1.9,Y-.9,2.4),.4),(26,'#8fb0ff',(2.0,Y-1.0,2.4),.4)))
    P.camk([(0,(.62,1.05,1.40),(.24,Y,1.36),50,-4),(t1-.08,(.34,.55,1.40),(.10,Y,1.40),46,-1),(t1+.40,(.05,.02,1.44),(.0,Y,1.56),50,3,'ez'),(t3-.05,lambda t: BO(t)+[.03,.70,-.03],lambda t: BO(t)+[0,0,.0],55,11,'in'),(t3+.20,(-.05,.14,1.52),(.02,Y,1.80),50,-4,'out'),(X.dur,(-.20,.80,1.48),(.30,Y,1.52),50,-5,'ez')],foc=lambda t: BO(t)+[0,.05,0],fs=3.6,hand=.45,secousses=((t3,.5,.6),)); finition(P); return P

# ------------------------------------------------------------------ n19 : les dominos ; Yvon, au premier plan, retourne sa crêpe et n'a rien vu
def domino(P,L,seed=0,vie=.7):
    """L=[(x,y,cap,taille,modèle,instant)] : chacun s'inquiète, bâille, s'éteint, puis se fige en cire"""
    D=P.D; G=avec(creperie.PEUR,lambda: creperie.gens(D,face=lambda k: dict(mouth=('wavy','o')[k%2],mo=.25,mw=.14,ba=-14,brow=.08,openL=1.1,openR=1.1),cle='avantb')); B=avec([dict(sR=112+8*(k%3),oR=60,eR=70,sL=108,oL=60,eL=74,nx=-12,tx=-12,nz=6*(-1)**k) for k in range(5)],lambda: creperie.gens(D,face=lambda k: dict(mouth='o',mo=1.35,mw=.50,my=-.42,openL=0.,openR=0.,brow=.22,ba=-18),cle='enbaille')); r=random.Random(seed); n=P.n
    for i,(x,y,cap,sz,k,ty) in enumerate(L):
        a,tp=G[k%len(G)]; b,tq=B[k%len(B)]; ph=r.uniform(0,6); oa=bl.obj('dA%d'%i,a); ob=bl.obj('dB%d'%i,b); Ma=[]; Mb_=[]; C=[]
        for t in P.t:
            w=1-ease(t,ty+.42,ty+.60); sq=1+.10*back(t,ty,ty+.16)*(1-ease(t,ty+.16,ty+.40)) if t>=ty else 1-.05*ease(t,ty-.10,ty); m=T(x,y,0)@RZ(cap)@T(0,0,.006*math.sin(t*2.6+ph)*vie*w)@RX((-5*ease(t,ty,ty+.18)+7*ease(t,ty+.24,ty+.34))+.8*math.sin(t*2.1+ph)*w)@S(sz/math.sqrt(sq),sz/math.sqrt(sq),sz*sq); Ma.append(m); Mb_.append(m); q=tq if t>=ty else tp; C.append((m@np.array([*(q+[0,0,.11]),1.]))[:3])
        C=fx.spring(np.array(C),3.2,.42); cb=bl.obj('dC%d'%i,D.cbg[i%4]); a0=r.uniform(0,360); bl.A.mats(oa,Ma); bl.A.mats(ob,Mb_); bl.A.mats(cb,[T(*p)@RZ(a0)@S(sz) for p in C]); bl.A.hide(oa,[1. if t<ty else 0. for t in P.t]); bl.A.hide(ob,[0. if t<ty else 1. for t in P.t])
        H=max(v[2] for v in ob.data.vertices[0:1] and [q.co for q in ob.data.vertices]) if len(ob.data.vertices)<1 else 1.95; ob['waxz']=float(H); ob['waxh']=float(H); bl.A.prop(ob,'wax',[1.12*ease(t,ty+.30,ty+.66) for t in P.t])
        f=bl.obj('dF%d'%i,D.fm,cb); fx.flicker(f,n,T(0,0,.312)@S(1.15),1,i+seed,1.,None,[max(1e-3,1-ease(t,ty+.22,ty+.30)) for t in P.t]); bl.A.hide(f,[1. if t<ty+.30 else 0. for t in P.t]); D.pf.append(f)
        if -1.<ty<P.dur-.2: fumette(P,lambda t,C=C: C[min(n-1,max(0,int(round(t*30))))]+[0,0,.34],ty+.28,seed=50+i,n=2)
def n19(X):
    D_=X.dur; P=piece(X,lambda t: 1.,None,avant=True,tables=((2.75,.2,2),),lustre_=False,amb=.50); n=P.n; P.transp=48; crepe_mats()
    for nm,bu,pe,x_,y_,cap,ps in (('costaud',costaud,'skin2',0.,-1.70,180,dict(tx=4,nx=-12,sR=96,oR=60,eR=80,sL=96,oL=60,eL=80)),('mamie',mamie,'skin1',.88,-2.0,192,dict(nz=-10,nx=-20,tx=-10,sR=100,oR=50,eR=70,sL=100,oL=50,eL=70))):   # déjà figés au plan d'avant
        k=baillant(nm,bu,pe); head_candle(k,None,True,seed=3 if nm=='costaud' else 6); q0=pose(x=x_,y=y_,yaw=cap,**ps); q0['j']=baille(.85,av=0.); anime(k,au_sol(k,[{**q0} for _ in P.t])); k.waxed(1.12); k.ex['flam'].hide_render=True; P.face(k,visage(dict(mouth='none',openL=0.,openR=0.,brow=.2),None,()))
    L=[(-.95,-1.55,160,1.,2,-.02),(1.20,-1.15,206,1.,5,.10),(-.30,-2.55,176,1.,6,.06),(.62,-2.75,186,1.,1,.14),(-1.55,-2.4,168,1.,4,.16),(1.75,-2.2,200,1.,7,.20),(-1.45,-.62,146,1.,9,.26),(2.0,-.25,216,1.,2,.36),(-.98,-.42,156,.92,0,.40),(1.18,-.30,208,.90,4,.46),(-1.75,.62,136,1.,5,.56),(1.75,.72,222,1.,8,.66),(-2.3,-1.4,150,1.,3,.32),(2.3,-1.2,214,1.,6,.30),(-1.1,-3.3,174,1.,7,.24),(.1,-3.4,180,1.,9,.28),(1.3,-3.3,188,1.,0,.34)]
    domino(P,L,seed=2)
    y_=Char('yvon',yvon); head_candle(y_,None,True,seed=5); tr=.66; yx,yy=-.30,.98; q=lambda **k: pose(x=yx,y=yy,yaw=172,**k); Py=suite(y_,n,[(0,q(tx=6,nx=6,nz=-6,sR=10,oR=16,eR=60,sL=10,oL=14,eL=90)),(tr-.14,q(tx=12,nx=8,nz=-6,hz=-.05,sR=10,oR=16,eR=60,sL=10,oL=14,eL=90),.12),(tr+.04,q(tx=-4,nx=-26,nz=-4,hz=.02,sR=20,oR=18,eR=70,sL=10,oL=14,eL=90),.14,'back'),(tr+.62,q(tx=2,nx=-2,nz=-10,ny=-6,sR=14,oR=18,eR=70,sL=10,oL=14,eL=90),.22,'back')],seed=8,vie=.8)
    KH=[(0,(-.12,-.52,.40)),(tr-.14,(-.12,-.50,.30),.12),(tr,(-.12,-.52,.62),.09,'out'),(tr+.20,(-.12,-.52,.44),.2),(tr+.60,(-.12,-.50,.36),.06),(tr+.72,(-.12,-.52,.42),.2)]; from combat2 import arme_m,bat_poele; U=lambda t: (.08,1.,.10+.10*math.sin(t*3)); Py=au_sol(y_,Py); AP=arme_m(y_,Py,KH,U,None,dict(R=(-.8,.35,-.6))); Wy=anime(y_,Py,soft_=('mous','jaw'),souple=.5); P.face(y_,visage(dict(mouth='smile',sm=.8,openL=.95,openR=.95,gy=-.2,ba=2),None,(.25,),((tr,dict(gy=.5)),(tr+.62,dict(gy=-.1,happy=1.)))))
    hd=np.array([(w['handR']@np.array([0,-.02,-.10,1]))[:3] for w in Wy]); tl=lambda t: -10*ease(t,tr-.2,tr-.06)+28*ease(t,tr-.06,tr+.03)-18*ease(t,tr+.05,tr+.3); Mp=[T(*hd[i])@RZ(-17+0*180)@RX(tl(t))@T(0,.76,-.07) for i,t in enumerate(P.t)]; po=bl.obj('poele',bl.mesh('poele',ville.poele())); bl.A.mats(po,[m@RZ(180) for m in Mp])
    cr=bl.obj('crepe',bl.mesh('crepe',crepe_geo(.27))); Mc=[]
    for i,t in enumerate(P.t):
        u=min(1,max(0,(t-tr)/.60)); b=Mp[i]@np.array([0,0,.035,1.]); Mc.append(T(b[0],b[1],b[2]+1.05*4*u*(1-u))@RX(540*u+ (tl(t) if u in(0,1) else 0)))
    bl.A.mats(cr,Mc); lm=lambda t: 1-.75*ease(t,.1,1.1); froid(P,((lambda t: 44*lm(t),'#ffc080',(.8,.2,2.2),.4),(lambda t: 26+26*(1-lm(t)),'#8fb0ff',(-1.9,-2.6,2.4),.4),(lambda t: 26+26*(1-lm(t)),'#8fb0ff',(2.0,-2.7,2.4),.4),(40,'#ffb060',(1.0,2.5,2.1),.4)))
    P.camk([(0,(.34,-.30,1.52),(.18,-2.0,1.50),54,-7),(.40,(.62,.75,1.54),(.10,-1.9,1.45),56,-2,'ez'),(.95,(.44,2.90,1.50),(-.31,.0,1.46),53,3,'ez'),(D_,(.36,3.04,1.48),(-.29,.0,1.50),51,1)],foc=lambda t: L3((.1,-1.7,1.5),(yx,yy+.1,1.5),ease(t,.45,.95)),fs=3.4,hand=.35); finition(P); return P

# ------------------------------------------------------------------ n20 : « J'ai bâillé aussi. Mais une bougie à l'envers, ça s'éteint pas. »
def statues_baille(P,L,seed=0):
    """la foule figée, la bouche ouverte, bougies éteintes ; L=[(x,y,cap,taille,modèle)]"""
    D=P.D; B=avec([dict(sR=112+8*(k%3),oR=60,eR=70,sL=108,oL=60,eL=74,nx=-12,tx=-12,nz=6*(-1)**k) for k in range(5)],lambda: creperie.gens(D,face=lambda k: dict(mouth='o',mo=1.35,mw=.50,my=-.42,openL=0.,openR=0.,brow=.22,ba=-18),cle='enbaille')); r=random.Random(seed)
    for i,(x,y,cap,sz,k) in enumerate(L):
        b,tq=B[k%len(B)]; o=bl.obj('st%d'%i,b,M=T(x,y,0)@RZ(cap)@S(sz)); o['waxz']=1.95; o['waxh']=1.95; o['wax']=1.12; bl.obj('sc%d'%i,D.cbg[i%4],M=T(x,y,0)@RZ(cap)@S(sz)@T(*(np.asarray(tq)+[0,0,.11])))
def deux_statues(P,L=(('costaud',costaud,'skin2',0.,-1.70,180),('mamie',mamie,'skin1',.88,-2.0,192))):
    for nm,bu,pe,x_,y_,cap in L:
        k=baillant(nm,bu,pe); head_candle(k,None,True,seed=3 if nm=='costaud' else 6); ps=dict(tx=4,nx=-12,sR=96,oR=60,eR=80,sL=96,oL=60,eL=80) if nm=='costaud' else dict(nz=-10,nx=-20,tx=-10,sR=100,oR=50,eR=70,sL=100,oL=50,eL=70); q0=pose(x=x_,y=y_,yaw=cap,**ps); q0['j']=baille(.85,av=0.); anime(k,au_sol(k,[{**q0} for _ in P.t])); k.waxed(1.12); k.ex['flam'].hide_render=True; P.face(k,visage(dict(mouth='none',openL=0.,openR=0.,brow=.2),None,()))
FIGES=[(-1.15,-2.35,164,1.,2),(-.55,-3.05,174,1.,5),(.42,-2.95,184,1.,7),(-1.9,-2.0,158,1.,4),(1.75,-2.35,200,1.,1),(1.15,-3.2,190,1.,3),(-1.2,-3.6,172,1.,9),(.0,-3.8,180,1.,6),(2.3,-1.4,212,1.,8),(-2.4,-3.0,162,1.,0)]
def lum_figes(P,Y=-1.2): froid(P,((40,'#ffc080',(.7,Y+1.9,2.1),.4),(34,'#8fb0ff',(-1.9,Y-1.2,2.4),.4),(34,'#8fb0ff',(2.0,Y-1.3,2.4),.4)))
def n20(X):
    ta=X.w('e09'); tm=X.w('e09','Mais'); tv=X.w('e09','envers'); tp=X.w('e09','éteint'); te=X.dur-.42; tw=min(te-.30,X.w('e09',end=True)-.02); tb,ts=(max(.06,ta-.62),ta+.55) if ta>.5 else (ta+.10,ta+.90); P=piece(X,None,None,avant=True,tables=((2.75,.2,2),),lustre_=False,amb=.50); n=P.n; P.transp=36; Y=-1.05; statues_baille(P,FIGES,3); deux_statues(P,(('costaud',costaud,'skin2',-.78,-1.95,170),('mamie',mamie,'skin1',.92,-1.85,194)))
    c=plume_baille(); OU=lambda t: 1.12*ease(t,tb,tb+.38)+.05*math.sin(t*25)*(tb+.3<t<ts)-.40*ease(t,ts-.03,ts+.12)-.80*ease(t,ts+.24,ts+.40); q=lambda **k: pose(x=.04,y=Y,yaw=178,**k)
    Ps=suite(c,n,[(0,q(nz=34,nx=2,sR=20,oR=16,eR=60,sL=20,oL=16,eL=60)),(tb-.04,q(tx=-14,nx=-8,sR=118,oR=70,eR=60,sL=118,oL=70,eL=60,hz=.02),.36,'ez'),(ts-.06,q(tx=4,nx=-14,sR=90,oR=56,eR=80,sL=90,oL=56,eL=80,hz=-.03),.14,'back'),(ts+.34,q(tx=0,nx=-22,nz=8,sR=20,oR=18,eR=60,sL=20,oL=18,eL=60),.22,'back'),(tm+.02,q(tx=2,nx=2,nz=-8,ny=5,sR=20,oR=16,eR=50,sL=166,oL=26,eL=26),.20,'back'),(max(tm+.30,tv-.05),q(tx=1,nx=4,nz=9,ny=-7,sR=20,oR=16,eR=50,sL=166,oL=26,eL=26),.18,'back'),(tp-.05,q(tx=-2,nx=0,nz=6,ny=-9,hz=-.03,sR=42,oR=34,eR=104,sL=42,oL=34,eL=104),.18,'back'),(tw,q(tx=3,nx=5,nz=-5,ny=8,hz=.02,sR=46,oR=36,eR=104,sL=46,oL=36,eL=104),.15,'back'),(te,q(tx=-2,nx=1,nz=-27,ny=-4,hz=-.01,sR=38,oR=30,eR=100,sL=38,oL=30,eL=100),.20,'back')],seed=3,vie=.8); poses_baille(Ps,OU,av=0.); Ws=anime(c,au_sol(c,Ps)); mb=bouche(c,Ws); BO=lambda t: mb[min(n-1,max(0,int(round(t*30))))]; cm=np.array([(w['head']@np.array([0,0,1.02,1.]))[:3] for w in Ws]); FL=lambda t: cm[min(n-1,max(0,int(round(t*30))))]
    vo=Voix([m for m in X.mots('e09') if m[1]>=tm-.02]); P.face(c,visage(OE_(mouth='wavy',mw=.16,gx=.5,openL=1.15,openR=1.15,ba=-10,brow=.06),vo,(tm+.5,),((tb,dict(mouth='none',openL=.0,openR=.0,gx=0.,brow=.2,ba=-18)),(ts+.30,dict(mouth='o',mo=.25,mw=.09,openL=1.1,openR=1.1,gy=.6,ba=-6,brow=.10)),(tm-.02,dict(mouth='smile',sm=.7,mw=.20,gy=.0,ba=6,brow=.04,openL=1.,openR=1.)),(tp-.02,dict(mouth='smile',sm=.9,mw=.22,ba=8,openL=.55,openR=.55,lid=.25)),(tw,dict(openR=.02,sm=1.,mw=.26,ba=4,openL=.8,lid=.10)),(te-.06,dict(mouth='wavy',mw=.10,sm=0.,openL=1.15,openR=1.15,lid=0.,gx=-.85,ba=-8,brow=.10)))))
    haleine(P,lambda t: BO(t)+[0,.08,.03],lambda t: FL(t)+[0,.03,.12],ts,ts+.22,mil=lambda t: (BO(t)+FL(t))/2+[0,.32,.02],seed=2,r=.17,W=.15,k=.72); fumette(P,lambda t: FL(t)+[0,.05,.16],ts+.16,seed=5,n=3)
    # le secret : sous la bougie retournée, le feu est toujours là, caché dans le bougeoir
    ru=__import__('ruelle'); ru.lueur_m(); lu=bl.obj('lu_p',bl.mesh('lueurP',torus(.0665,.0085,30,8,'lueurE').at(0,0,.030)),c.ex['boug']); LV=lambda t: ease(t,tm-.05,tm+.12)*(1-ease(t,tp+.10,tp+.30)); bl.A.mats(lu,[S(max(1e-3,LV(t)*(1+.05*fx.noise1(t*9,2)))) for t in P.t]); bl.A.hide(lu,[1. if LV(t)>.01 else 0. for t in P.t])
    cb=lambda t,z=.0: (np.asarray(c.Mb[min(n-1,max(0,int(round(t*30))))])@np.array([0,0,z,1.]))[:3]; lum_de(P,lambda t: 7.*LV(t)*(1+.22*fx.noise1(t*11,4)),'#ff9a48',lambda t: cb(t,.06)+[.02,.12,.0],.04,'lcache')
    def et_(r,t): a=r.uniform(0,6.28); return cb(t,.045)+np.array([.075*math.cos(a),.075*math.sin(a),0.]) if tm+.05<t<tp-.05 else np.array([0,40.,-40.])
    fx.braises(26,et_,lambda r,p,t: (r.gauss(0,.22),r.gauss(0,.22),r.uniform(.35,.95)),n,seed=9,size=(.0016,.0040),life=(.25,.6))
    lum_figes(P,Y); P.camk([(0,(-.50,1.15,1.42),(-.10,Y,1.36),48,-4),(tb+.36,(.02,.30,1.38),(.02,Y,1.50),48,2,'ez'),(ts+.30,(.10,.82,1.44),(.03,Y,1.70),50,-3,'ez'),(tm+.04,(.12,.78,1.46),(.05,Y,1.66),50,2,'lin'),(tm+.38,(.36,-.32,2.27),lambda t: cb(t,.11),45,10,'back'),(max(tm+.50,tp-.18),(.12,-.24,2.33),lambda t: cb(t,.09),43,3,'lin'),(tp+.07,(.06,.66,1.42),(.03,Y,1.62),48,-5,'back'),(X.dur,(.02,.44,1.42),(.03,Y,1.62),46,0)],foc=lambda t: BO(t)+[0,.08,0] if (t<tm+.18 or t>tp-.06) else cb(t,.08),fs=3.4,hand=.45,secousses=((ts,.4,.5),)); finition(P); return P
# ------------------------------------------------------------------ n21 : Suie bâille aussi : une flamme s'éteint, l'autre tient
def n21(X):
    ta=X.w('u05'); ts=ta-.28; tj=X.w('u05',"J'en"); tr=max(tj+.20,X.w('u05','deux')-.14); P=piece(X,None,None,avant=True,tables=((2.75,.2,2),),lustre_=False,amb=.50); n=P.n; P.transp=36; Y=-1.05; statues_baille(P,FIGES,3); deux_statues(P,(('costaud',costaud,'skin2',-.95,-2.05,166),('mamie',mamie,'skin1',1.0,-1.95,196)))
    s1=[1.]*n; s2=[max(1e-3,1-ease(t,ts+.12,ts+.20)+1.5*back(t,tr+.20,tr+.32)*(1-.33*ease(t,tr+.32,tr+.5))) for t in P.t]; c=suie_baille(P,taille=.38,r=.066,e=20.,size=(s1,s2)); OU=lambda t: 1.10*ease(t,-.10,ts-.22)+.05*math.sin(t*25)*(t<ts)-.40*ease(t,ts-.03,ts+.08)-.80*ease(t,ts+.10,ts+.24); q=lambda **k: pose(x=.0,y=Y,yaw=182,**k)
    Ps=suite(c,n,[(0,q(tx=-14,nx=-10,sR=118,oR=70,eR=60,sL=118,oL=70,eL=60)),(ts-.05,q(tx=6,nx=-12,sR=80,oR=50,eR=90,sL=80,oL=50,eL=90,hz=-.04),.12,'back'),(ta-.06,q(tx=8,nx=2,nz=-10,ny=8,ikR=(-.40,-.10,.10),elR=(-.95,.3,0),sL=16,oL=20,eL=50),.16,'back'),(tj,q(tx=2,nx=-6,nz=8,ny=-8,hz=-.02,ikR=(-.40,-.10,.10),elR=(-.95,.3,0),sL=164,oL=26,eL=24),.18,'back'),(tr+.10,q(tx=10,nx=-14,nz=0,hz=-.05,ikR=(-.42,-.14,.14),elR=(-.95,.3,0),sL=40,oL=40,eL=70),.14,'back')],seed=5,vie=.8); poses_baille(Ps,OU,av=0.)
    an=lambda t: 12*math.sin(t*2)+360*ease(t,tr+.06,tr+.42)+30*tremble_(t,ts+.12); Ws=anime_suie(P,c,au_sol(c,Ps),an); mb=bouche(c,Ws); BO=lambda t: mb[min(n-1,max(0,int(round(t*30))))]; bt=np.array([(np.array(m)@np.array([cast2.BS['L']/2+.03,0,.03,1.]))[:3] for m in c.Mb]); FL=lambda t: bt[min(n-1,max(0,int(round(t*30))))]
    P.face(c,visage(OE_(mouth='none',openL=0.,openR=0.,brow=.2,ba=-18),Voix(X.mots('u05')),(),((ts+.12,dict(mouth='o',mo=.2,mw=.08,openL=1.15,openR=1.15,gy=.55,gx=.25,brow=.10,ba=-6)),(ta-.05,dict(mouth='smile',sm=.9,mw=.22,gy=0.,gx=0.,ba=12,brow=0.,openL=1.,openR=.85)),(tj+.05,dict(ba=4,brow=.06,openL=1.08,openR=1.08)),(tr+.04,dict(mouth='smile',sm=1.,mw=.27,openR=.04)))))
    haleine(P,lambda t: BO(t)+[0,.08,.02],lambda t: FL(t)+[0,.02,.10],ts,ts+.20,mil=lambda t: (BO(t)+FL(t))/2+[-.20,.24,-.03],seed=4,r=.12,W=.13); fumette(P,FL,ts+.18,seed=7,n=5); combat_mats(); etincelles(P,tr+.22,tuple(FL(tr+.22)),40,(0,.3,1.),1.,(.8,3.),(.25,.6),seed=6)
    lum_figes(P,Y); P.camk([(0,(-.10,.10,1.30),(.0,Y,1.40),50,3),(ts-.02,(-.05,.14,1.34),(.0,Y,1.52),52,5),(ts+.22,(.10,.78,1.50),(.04,Y,1.66),50,-3,'ez'),(ta+.25,(.06,.72,1.46),(.02,Y,1.62),49,-1,'ez'),(X.dur,(-.02,.50,1.44),(.0,Y,1.62),49,3)],foc=lambda t: BO(t)+[0,.08,0],fs=3.4,hand=.45,secousses=((ts,.4,.5),)); finition(P); return P
def tremble_(t,t0,f=9.,k=5.): return math.sin(2*math.pi*f*(t-t0))*math.exp(-(t-t0)*k) if t>=t0 else 0.
# ------------------------------------------------------------------ n22 : « Ferme les yeux. Et tape ! »
def n22(X):
    ta=X.w('u06'); tl=ta+.16; tc=X.w('u06','yeux',end=True)-.02; tt=X.w('u06','tape'); D_=X.dur; P=piece(X,None,None,avant=True,tables=((2.75,.2,2),),lustre_=False,amb=.52); n=P.n; P.transp=36; Y=-1.05; crepe_mats(); statues_baille(P,FIGES,3); deux_statues(P,(('costaud',costaud,'skin2',.06,-2.25,180),('mamie',mamie,'skin1',1.35,-2.0,200)))
    saut=lambda t: ease(t,tt+.16,D_+.22)
    def suie_poses(c):
        q=lambda **k: pose(x=.37,y=Y,yaw=190,**k); return au_sol(c,suite(c,n,[(0,q(tx=4,nx=0,nz=-14,sR=20,oR=14,eR=60,sL=-8,oL=1,eL=24)),(tl-.14,q(tx=2,nx=-6,nz=-6,sR=20,oR=14,eR=50,sL=118,oL=2,eL=92),.12,'back'),(tl+.02,q(tx=8,nx=8,nz=-4,sR=20,oR=14,eR=50,sL=88,oL=8,eL=118),.10,'out'),(tc-.20,q(tx=-4,tz=-26,nx=0,nz=14,sR=60,oR=70,eR=40,sL=22,oL=1,eL=70),.12,'back'),(tc-.03,q(tx=10,tz=24,nx=-2,nz=16,sR=88,oR=-6,eR=6,sL=-14,oL=1,eL=30),.08,'in'),(tt-.02,q(tx=2,tz=0,nx=-6,nz=6,hz=-.06,sR=130,oR=30,eR=60,sL=30,oL=3,eL=66,gR=18,kR=34,gL=18,kL=34),.16,'back'),(tt+.18,q(tx=24,nx=-24,hz=.0,sR=-40,oR=30,eR=40,sL=-40,oL=4,eL=30,gR=-20,kR=70,gL=30,kL=50),.14,'ez')],seed=5,vie=.8))
    def plume_poses(c):
        q=lambda **k: pose(x=-.36,y=Y+.04,yaw=172,**k); return au_sol(c,suite(c,n,[(0,q(tx=0,nx=0,nz=-24,sR=22,oR=2,eR=76,sL=20,oL=16,eL=70)),(tc-.02,q(tx=-14,nx=-14,nz=4,hz=-.03,sR=30,oR=1,eR=64,sL=60,oL=50,eL=50),.06,'out'),(tc+.14,q(tx=2,nx=2,nz=-4,hz=0.,sR=30,oR=3,eR=84,sL=30,oL=40,eL=60),.22,'elast'),(tt-.02,dict(q(tx=-4,nx=-6,nz=-10,hz=-.06,sR=158,oR=30,eR=24,sL=30,oL=30,eL=90,gR=18,kR=34,gL=18,kL=34),yaw=140),.16,'back'),(tt+.18,dict(q(tx=18,nx=-22,sR=164,oR=30,eR=20,sL=-40,oL=30,eL=40,gR=30,kR=50,gL=-20,kL=70),yaw=146),.14,'ez')],seed=3,vie=.8))
    def bond(Ps,dx): 
        for p,t in zip(Ps,P.t): u=saut(t); p['y']+=1.9*u**1.4; p['z']+=1.9*u**1.8; p['x']+=dx*u
        return Ps
    vs=lambda a,b: [1. if a<=t<b else 0. for t in P.t]
    s0=suie_allumee(P,taille=.36,e=18.,nom='suieA'); s0.ex['lum'].data.energy=0; anime_suie(P,s0,bond(suie_poses(s0),-.18),lambda t: 80*t+900*max(0,t-tt)**1.5); av=set(o.name for o in bpy.data.objects); cast2.LUN['yeux']=True; s1=suie_allumee(P,taille=.36,e=18.,nom='suieB'); cast2.LUN['yeux']=False; Ws=anime_suie(P,s1,bond(suie_poses(s1),-.18),lambda t: 80*t+900*max(0,t-tt)**1.5)
    [bl.A.hide(o,vs(-1,tl+.02)) for o in cache_perso(s0) if o.type!='LIGHT']; [bl.A.hide(o,vs(tl+.02,99)) for o in cache_perso(s1) if o.type!='LIGHT']
    vo=lambda: Voix(X.mots('u06')); fa=dict(mouth='smile',sm=.6,mw=.20,ba=10,brow=.02,gx=-.35); [P.face(s,visage(OE_(**fa),vo(),(),((tt-.03,dict(sm=1.,mw=.26,ba=14)),))) for s in (s0,s1)]
    c0=plume_envers('plumeA'); anime(c0,bond(plume_poses(c0),.10)); c1=plume_aveugle('plumeB'); W1=anime(c1,bond(plume_poses(c1),.10)); [bl.A.hide(o,vs(-1,tc)) for o in cache_perso(c0)]; [bl.A.hide(o,vs(tc,99)) for o in cache_perso(c1)]
    P.face(c0,visage(OE_(mouth='wavy',mw=.16,gx=.4,ba=-4,brow=.05),None,(tl+.1,),((tc-.16,dict(openL=1.2,openR=1.2,mouth='o',mo=.4,mw=.11,ba=-16,brow=.12)),))); P.face(c1,visage(dict(mouth='o',mo=.5,mw=.12,my=-.58),None,(),((tc+.20,dict(mouth='wavy',mw=.18)),(tt-.02,dict(mouth='teeth',mo=.55,mw=.24)))))
    cr=bl.obj('crepeS',bl.mesh('crepeS',crepe_geo(.24))); bl.A.mats(cr,[np.asarray(w['handR'])@T(0,-.05,-.20)@RX(90)@S(1/np.linalg.norm(w['handR'][:3,0])) for w in Ws]); bl.A.hide(cr,vs(-1,tc))
    po=bl.obj('poele',bl.mesh('poele',ville.poele())); Mp=[]
    for w in W1: h=(w['handR']@np.array([0,-.02,-.10,1.]))[:3]; f=w['foreR'][:3,:3]@np.array([0,0,-1.]); f/=np.linalg.norm(f); x=np.cross(f,[0,1.,.2]); x/=np.linalg.norm(x); m=np.eye(4); m[:3,1]=f; m[:3,0]=x; m[:3,2]=np.cross(x,f); m[:3,3]=h; Mp.append(m@T(0,.76,-.07)@RZ(180))
    bl.A.mats(po,Mp); bl.A.hide(po,vs(tt-.02,99)); hp=np.array([w['head'][:3,3] for w in W1]); fp=hp[min(n-1,int(tc*30))]+np.array([.03,.30,.26]); combat_mats(); etincelles(P,tc,tuple(fp),26,(0,1.,.2),1.,(.8,2.6),(.2,.4),seed=4,r=.005)
    lum_figes(P,Y); P.camk([(0,(.06,1.42,1.42),(.02,Y,1.50),52,3),(tl+.1,(.08,1.20,1.44),(.03,Y,1.52),51,1),(tc+.04,(-.05,.98,1.42),(-.03,Y,1.50),50,-4,'ez'),(tt+.10,(.0,1.20,1.36),(.0,Y,1.50),53,0,'ez'),(D_,(.0,1.60,1.06),(.0,Y+1.2,1.95),58,4)],foc=lambda t: L3((.0,Y+.2,1.35),(0,Y+1.2,1.9),saut(t)),fs=4.,hand=.5,secousses=((tc,1.4,.35),(tt+.05,.9,.4))); finition(P,traits=((tt+.18,D_+.1,.16,dict(c=lambda t: (0.,Y+.6,1.9))),)); return P

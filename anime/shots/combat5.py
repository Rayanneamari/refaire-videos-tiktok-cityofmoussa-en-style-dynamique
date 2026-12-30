"""Partie 4 : combat 3 (Suie contre neuf, un seul plan), puis combat 4 (la vague)."""
from acte7 import *
from combat4 import tete,joues
from combat3 import tremble
from acte5 import fumette
from acte2 import en_cire
from vent import souffle2,rafale,vortex2,mats_vent
import cast2
def piste(K):
    """trajet par étapes : [(t,x,y,z,arc,mode)] ; arc = hauteur du saut entre deux étapes"""
    def f(t):
        if t<=K[0][0]: return np.array(K[0][1:4],float)
        for a,b in zip(K,K[1:]):
            if t<=b[0]:
                u=(t-a[0])/(b[0]-a[0]); arc=b[4] if len(b)>4 else 0.; m=b[5] if len(b)>5 else 'lin'; e={'lin':u,'ez':u*u*(3-2*u),'out':1-(1-u)**2,'in':u*u}[m]; return L3(a[1:4],b[1:4],e)+np.array([0,0,4*arc*u*(1-u)])
        return np.array(K[-1][1:4],float)
    return f
def pas(K): return lambda t: float(np.interp(t,[k[0] for k in K],[k[1] for k in K]))
def cumul(K,n):
    """angle total à partir de vitesses clés [(t, degrés/s)]"""
    w=pas(K); A=np.cumsum([w(i/FPS)/FPS for i in range(n+2)]); return lambda t: float(np.interp(t*FPS,np.arange(n+2),A))
def cap(dx,dy): return math.degrees(math.atan2(dx,-dy))
def main_deux(mat='gantS',s=-1,l=1.):
    """deux doigts en V, les autres repliés"""
    g=[soft(.105*l,.045*l,.105*l,.020*l,mat,8).at(0,0,-.050*l)]
    for i in range(4):
        j=i if s>0 else 3-i; dr=j<2; x=(-.039+.026*i)*l; L=(.096 if dr else .066)*l; a=2 if dr else 78; sp=((.26 if j==0 else -.20)*(1 if s<0 else -1)) if dr else 0.; Q=[np.array([x,0,-.095*l])]; an=math.radians(a*.6)
        for k in range(3): Q.append(Q[-1]+np.array([sp,-math.sin(an),-math.cos(an)])*L*(.52,.42,.34)[k]); an+=math.radians(a)
        q=smoothpts(Q,9); g.append(tube(q,np.linspace(.0155 if dr else .0138,.0118,len(q))*l,10,mat))
    Q=[(-s*.045*l,-.005*l,-.030*l),(-s*.060*l,-.042*l,-.070*l),(-s*.010*l,-.060*l,-.100*l)]; q=smoothpts(Q,9); g.append(tube(q,np.linspace(.0165,.0125,len(q))*l,10,mat)); return join(g)
def noeud(mat='ruff'):
    """les deux collerettes nouées : un gros nœud de tissu plissé"""
    g=[sphere(.058,18,mat,1.,.85,1.)]
    for s in (-1,1):
        a=np.linspace(0,2*math.pi,34); L=np.stack([s*(.17-.17*np.cos(a)),.030*np.sin(a*2),.115*np.sin(a)],1); g.append(fx.ribbon2(L,np.tile([0,1.,.0],(34,1)),.135,.012,(mat,)))
        q=smoothpts([(s*.02,-.02,-.03),(s*.09,-.05,-.17),(s*.13,-.02,-.32),(s*.20,-.05,-.42)],16); g.append(fx.ribbon2(q,np.tile([1.,.2,.1],(16,1)),np.linspace(.07,.13,16),.012,(mat,)))
    return join(g)
def suie_deux(P,**k):
    """Suie, la main droite en V (« j'en ai deux »)"""
    from cast2 import suie
    def b(c): suie(c); c.geo['handR']=[g for g in c.geo['handR'] if not any(m.startswith('gant') for m in g.mats)]+[main_deux('gantS',-1,1.42),soft(.136,.092,.090,.030,'gantS',12,(.004,.004,0)).at(0,0,-.022)]
    return suie_allumee(P,char=Char(k.pop('nom','suie'),b),**k)
# ------------------------------------------------------------------ o06 : « C'est fait pour éclairer. »  elle sort de l'abri, la lumière monte
def o06(X):
    t0=X.w('u09'); t1=X.w('u09','durer'); t2=X.w('u09',"C'est",n=1); t3=X.w('u09','éclairer'); te=X.w('u09',end=True); D_=X.dur; P=abri(X,(1.5,150,58),34,(.05,-4.4,ZG+.7)); n=P.n; G=neuf9(P.D,CALME,'cal',mouth='line',openL=1.,openR=1.,ba=10)
    for k,(x,y,m) in enumerate(((-2.7,2.45,0),(-1.75,2.6,7),(-.75,2.55,1),(.35,2.6,6),(1.45,2.55,9),(2.55,2.3,2),(-3.3,1.0,8),(3.0,.9,3))): poser(P,G,m,x,y,ZG+(.0 if m not in (2,8) else .0),vers(x,y,.2,-1.),k=k)
    s=suie_allumee(P,taille=.36,e=1.,size=([lerp(1.,1.75,ease(t,t2+.25,t3+.3)) for t in P.t],[lerp(1.,1.75,ease(t,t2+.32,t3+.36)) for t in P.t])); xy=piste([(0,-.44,-.10,ZG),(t2-.10,-.44,-.10,ZG),(t2+.75,.18,-1.0,ZG,0.,'ez'),(D_,.20,-1.02,ZG)]); q=lambda **k: pose(**k)
    Qs=suite(s,n,[(0,q(yaw=52,tx=8,nz=16,nx=-6,sR=74,oR=2,eR=36,sL=30,oL=20,eL=70)),(t0+.35,q(yaw=44,tx=2,nz=-10,nx=8,sR=70,oR=6,eR=44,sL=30,oL=20,eL=70),.3,'ez'),(t1-.10,q(yaw=30,tx=0,nz=8,nx=-6,ny=6,sR=30,oR=16,eR=60,sL=20,oL=14,eL=40),.3,'ez'),(t2-.06,q(yaw=16,tx=-4,nz=10,nx=-4,sR=16,oR=22,eR=30,sL=16,oL=22,eL=30),.3,'ez'),(t2+.55,q(yaw=4,tx=-6,nz=-6,nx=-10,sR=10,oR=40,eR=24,sL=10,oL=40,eL=24,gR=8,gL=-8,qR=10,qL=10),.3,'ez'),(t3-.05,q(yaw=0,tx=-10,nz=4,nx=-14,sR=6,oR=74,eR=14,sL=6,oL=74,eL=14,gR=6,gL=-6,qR=13,qL=13,hz=.0),.26,'back')],seed=6,vie=.7)
    for i,p in enumerate(Qs): p['x'],p['y'],p['z']=xy(i/FPS)
    course(Qs,t2-.06,t2+.70,.62,.55); an=cumul([(0,50),(t2,60),(t2+.5,420),(t3+.1,1900),(D_+.1,2300)],n); Vs=anime_suie(P,s,Qs,an,wind=lambda t,p: np.array([2.4+2.2*ease(t,t2,t3),.5,.7]))
    P.face(s,visage(OE_(mouth='line',mw=.15,ba=4,brow=.02,gx=.35),Voix(X.mots('u09')),(t0+.9,),((t1-.06,dict(gx=.0,gy=-.1,openL=.8,openR=.8)),(t2-.04,dict(gx=0.,gy=0.,openL=1.05,openR=1.05,ba=8)),(te,dict(mouth='smile',sm=1.,mw=.27,ba=12,openL=.9,openR=.9)))))
    c=plume_un(P); Ps=suite(c,n,[(0,pose(x=.40,y=-.02,z=ZG,yaw=-60,tx=6,nz=-8,sR=40,oR=26,eR=80,sL=40,oL=26,eL=80,hz=-.06)),(t2,pose(x=.40,y=.02,z=ZG,yaw=-30,tx=2,nz=-6,sR=30,oR=20,eR=70,sL=30,oL=20,eL=70,hz=-.04),.4,'ez'),(t2+.55,pose(x=-.36,y=.02,z=ZG,yaw=16,tx=6,nz=-10,nx=-4,sR=30,oR=20,eR=70,sL=30,oL=20,eL=70,hz=-.08),.5,'ez')],seed=3,vie=.7); Wc=anime(c,Ps,wind=lambda t,p: np.array([2.4,.2,.3])); main_cire(c,n); P.face(c,visage(OE_(mouth='o',mo=.2,mw=.08,ba=-14,brow=.12,openL=1.2,openR=1.2,gx=-.2),None,(t2+.2,)))
    hs=P.pts(Vs,'head',(0,0,.2),2.); P.camk([(0,(.62,-2.35,ZG+1.36),lambda t: hs(t)+[.05,0,.05],44,5),(t2-.10,(.46,-2.15,ZG+1.40),lambda t: hs(t)+[.03,0,.06],42,2,'ez'),(t2+.75,(.24,-3.7,ZG+.62),lambda t: hs(t)+[-.02,0,.10],50,-3,'ez'),(t3+.10,(.12,-4.5,ZG+.42),lambda t: hs(t)+[.0,0,.22],54,-1,'ez'),(D_,(.10,-4.15,ZG+.40),lambda t: hs(t)+[.0,0,.26],54,2)],foc=lambda t: hs(t)+[0,-.24,0],fs=3.4,hand=.6)
    fx.lumiere(s.ex['lum'],[(14+95*ease(t,t2+.35,t3+.25))*(1+.10*fx.noise1(t*11,2)) for t in P.t]); rafale(P,(.4,1.5,ZG+1.8),(1,0,.06),8.,(.6,1.5),9,(.22,.60),13.,seed=5,k=.8,mask=degage(P,[(s,Vs)],.55,1.0))
    fx.braises(150,lambda r,t: np.array([r.uniform(-1.2,1.4),r.uniform(-1.8,-.2),ZG+r.uniform(1.2,2.4)]),lambda r,q_,t: (r.uniform(.8,3.4),r.uniform(-.6,.6),r.uniform(.4,1.8)),n,seed=6,size=(.010,.028),life=(.6,1.3),t0=t2+.5,grav=-.6,swirl=3.)
    froid(P,((lambda t: 34*(1-.6*ease(t,t2+.2,t3)),'#ffcf9c',(.5,-2.1,ZG+2.1),.45),(150,'#a8c0ff',(2.2,-1.8,ZG+3.4),.7),(lambda t: 260*ease(t,t2+.35,t3+.25),'#ffb050',(.2,.6,ZG+2.0),.5))); finition(P,rads=((t3+.02,D_,.10),)); return P
FIGE=dict(gR=74,kR=112,fR=30,gL=-4,kL=8,fL=10,qR=6,qL=4,sR=164,oR=30,eR=8,sL=30,oL=62,eL=96)     # la pose où elle se fige : un pied levé, deux doigts en l'air
# ------------------------------------------------------------------ o07 : COMBAT 3, Suie contre neuf : un seul plan, sans coupure
def o07(X):
    D_=X.dur; ha,hop,yah,ra=X.w('u140'),X.w('u141'),X.w('u142'),X.w('u10'); j2=X.w('u10',"J'en"); P=plein_ciel(X,(-2.,150,62),36,(.3,-5.4,ZG+1.2),(0,0,ZG+1.4)); n=P.n; P.transp=56; combat_mats(); mats_vent(); bl.obj('abri',bl.mesh('abri',cache('to_abri',lambda: souche(3.3,w=1.05,d=.62,seed=21,pots=0))),M=T(-1.22,.10,ZG-.02)); V3=lambda x,y,z=0.: np.array([x,y,ZG+z])
    # les instants
    tb=ha+.33; tv=hop+.05; th=hop+.70; ts=th+.26; tl=ts+.50; tw=yah-.02; tf=yah+.98; tj=ra-.05; tz=X.w('u10',end=True)+.02
    # ------------------------------ Suie
    rap=lambda t: {38:.55,39:.16,40:.45}.get(int(round(t*FPS)),1.); g0=lambda t: 1-ease(t,tz-.02,tz+.07); g1=lambda t: 1-ease(t,tf-.02,tf+.08); s=suie_deux(P,taille=.38,e=24.,size=([g0(t)*rap(t) for t in P.t],[g1(t)*rap(t) for t in P.t])); xy=piste([(0,-.45,-1.20,ZG),(ha-.42,.42,-1.40,ZG,0,'lin'),(ha-.10,1.58,-1.28,ZG,0,'out'),(ha+.10,1.66,-.86,ZG+.02,.0,'ez'),(tb-.05,1.66,-.80,ZG+.10,0,'in'),(tb+.40,.66,-.72,ZG,1.05),(tv-.17,.36,-.12,ZG,0,'lin'),(tv,.02,.24,ZG+.66,.05,'lin'),(tv+.05,-.02,.27,ZG+.62),(th,-2.02,-.78,ZG+2.02,.95,'lin'),(ts,-2.06,-.74,ZG+1.76,0,'out'),(tl,.20,-1.30,ZG,1.0,'lin'),(tl+.22,.58,-1.18,ZG,0,'out'),(tf-.02,.60,-1.14,ZG,0,'lin'),(tf+.36,.60,-1.86,ZG,0,'out'),(tj+.04,.58,-1.84,ZG,0,'lin'),(tj+.42,.52,-1.66,ZG+.74,.10,'out'),(D_,.52,-1.65,ZG+.76)])
    q=lambda **k: pose(**k); K=[(0,q(yaw=78,tx=26,nz=-10,nx=-10,sR=30,oR=20,eR=80,sL=30,oL=20,eL=80)),(ha-.44,q(yaw=60,tx=-58,nx=30,nz=-20,hz=-.25,gR=6,kR=104,gL=-6,kL=104,fR=40,fL=40,sR=-10,oR=86,eR=16,sL=-10,oL=86,eL=16),.12,'out'),
      (ha-.10,q(yaw=2,tx=4,nx=-6,hz=-.10,gR=16,kR=40,gL=16,kL=40,qR=14,qL=14,sR=14,oR=92,eR=14,sL=14,oL=92,eL=14),.16,'back'),(ha+.13,q(yaw=0,tx=16,nx=-4,hz=-.20,gR=44,kR=84,gL=44,kL=84,qR=16,qL=16,sR=92,oR=10,eR=30,sL=92,oL=10,eL=30),.13,'in'),
      (tb-.06,q(yaw=-20,tx=-6,nx=-10,gR=60,kR=110,gL=60,kL=110,fR=30,fL=30,sR=150,oR=40,eR=20,sL=150,oL=40,eL=20),.10,'out'),(tb+.30,q(yaw=-46,tx=20,nx=-6,gR=20,kR=50,gL=-10,kL=40,sR=20,oR=50,eR=40,sL=20,oL=50,eL=40),.14),
      (tv-.20,q(yaw=-146,tx=10,nx=-10,gR=10,kR=50,gL=-16,kL=60,sR=-40,oR=40,eR=30,sL=-40,oL=40,eL=30),.12),(tv-.04,q(yaw=-148,tx=-36,nx=20,gR=84,kR=26,gL=84,kL=26,fR=-10,fL=-10,sR=-30,oR=70,eR=20,sL=-30,oL=70,eL=20),.10,'out'),(tv+.07,q(yaw=-148,tx=-10,nx=0,gR=96,kR=110,gL=96,kL=110,sR=30,oR=80,eR=20,sL=30,oL=80,eL=20),.05,'in'),
      (tv+.14,q(yaw=-120,tx=-20,nx=-20,gR=-10,kR=30,gL=-20,kL=20,fR=40,fL=40,sR=150,oR=50,eR=16,sL=150,oL=50,eL=16),.16,'out'),(th-.24,q(yaw=-84,tx=40,nx=-10,gR=40,kR=90,gL=30,kL=90,fR=20,fL=20,sR=110,oR=14,eR=20,sL=110,oL=14,eL=20),.20),(th,q(yaw=-86,tx=46,nx=-24,hz=-.18,gR=84,kR=120,gL=84,kL=120,sR=78,oR=16,eR=24,sL=78,oL=16,eL=24),.06,'out'),(th+.12,q(yaw=-80,tx=34,nx=-6,nz=30,hz=-.24,gR=90,kR=128,gL=90,kL=128,sR=40,oR=22,eR=20,sL=40,oL=22,eL=20),.12,'back'),
      (ts-.02,q(yaw=-10,tx=-14,nx=-10,gR=-10,kR=16,gL=20,kL=50,fR=40,fL=30,sR=160,oR=40,eR=10,sL=160,oL=40,eL=10),.12,'out'),(ts+.14,q(yaw=30,tx=50,nx=20,gR=90,kR=120,gL=90,kL=120,sR=70,oR=30,eR=70,sL=70,oL=30,eL=70),.14),(tl-.06,q(yaw=24,tx=30,nx=-20,nz=-10,hz=-.24,gR=56,kR=96,gL=20,kL=80,qR=18,qL=18,sR=30,oR=60,eR=20,sL=-40,oL=60,eL=20),.12,'back'),
      (tw-.24,q(yaw=6,tx=14,nx=6,nz=0,hz=-.13,gR=34,kR=60,gL=6,kL=44,qR=20,qL=20,sR=60,oR=60,eR=90,sL=60,oL=60,eL=90),.18),(tw,q(yaw=2,tx=-14,nx=-20,hz=-.03,gR=16,kR=22,gL=-10,kL=22,qR=22,qL=22,sR=150,oR=54,eR=12,sL=150,oL=54,eL=12),.10,'back'),(tf-.03,q(yaw=8,tx=-30,nx=10,nz=16,hz=-.10,gR=40,kR=30,gL=26,kL=26,qR=16,qL=16,sR=110,oR=84,eR=10,sL=90,oL=90,eL=10),.10,'out'),
      (tf+.30,q(yaw=6,tx=14,nx=-26,nz=14,hz=-.06,gR=20,kR=34,gL=-8,kL=30,qR=12,qL=12,sR=30,oR=40,eR=50,sL=30,oL=40,eL=50),.16,'back'),(tf+.52,q(yaw=2,tx=2,nx=-2,nz=-10,ny=8,hz=-.02,gR=8,kR=12,gL=-8,kL=12,qR=10,qL=10,sR=10,oR=44,eR=100,sL=12,oL=30,eL=40),.18,'back'),(tj-.12,q(yaw=2,tx=22,nx=-18,hz=-.20,gR=50,kR=90,gL=50,kL=90,qR=12,qL=12,sR=-40,oR=40,eR=20,sL=-40,oL=40,eL=20),.10,'in'),
      (tj+.05,q(yaw=-4,tx=-8,nx=-4,nz=8,ny=-4,**FIGE),.18,'back')]
    s_=s; Qs=suite(s,n,K,seed=6,vie=.35)
    for i,p in enumerate(Qs):
        t=i/FPS; p['x'],p['y'],p['z']=xy(t); 
        if tb+.0<=t<=tb+.36: p['pitch']=-360*ease(t,tb,tb+.36); pivot(p,.62)
        if ts+.02<=t<=tl-.06: p['pitch']=360*ease(t,ts+.02,tl-.06); pivot(p,.62)
        if t>tz: k=int(tz*FPS); Qs[i]=dict(Qs[k],x=p['x'],y=p['y'],z=p['z'])
    course(Qs,-.3,ha-.44,.95,1.); course(Qs,tb+.38,tv-.20,.80,.9)
    an=cumul([(0,1500),(ha,1300),(tb+.4,1000),(tv,900),(th,1400),(tl,1500),(tw-.10,2500),(tf,2700),(tf+.10,900),(tf+.45,60),(tj,60),(tj+.2,220),(tz,60),(tz+.04,0),(9,0)],n)
    a0=lambda t: ease(t,tw-.30,tw+.02)*(1-ease(t,tf-.02,tf+.22)); axe=lambda t: RX(-66*a0(t)); Vs=anime_suie(P,s,Qs,an,axe=axe,souple=1.1,wind=lambda t,p: np.array([-1.2,-2.-6.5*(tw<t<tf+.1),.3])); fx.lumiere(s.ex['lum'],[24.*.5*(g0(t)+g1(t))*(1+.12*fx.noise1(t*11,2)) for t in P.t])
    en_cire(P,s,tz+.02,.14); spirale=cast2.spirale; [spirale(P,s,a,b,.28,W,nom='sp%d'%k,a=1.) for k,(a,b,W) in enumerate(((-.2,ha-.05,.16),(tb-.02,tb+.40,.17),(tv+.04,th,.19),(ts,tl,.19)))]; cast2.bouclier(P,s,tw-.10,tf-.02,1.42,nom='grand',bras=11)
    P.face(s,visage(dict(mouth='smile',sm=1.,mw=.26,ba=16,brow=-.03,openL=1.05,openR=1.05),Voix([*X.mots('u140'),*X.mots('u141'),*X.mots('u142'),*X.mots('u10')]),(tf+.62,),((ha-.02,dict(mouth='open',mo=.7,mw=.24)),(tb+.1,dict(mouth='smile')),(tw-.03,dict(mouth='open',mo=1.,mw=.30,ba=20,brow=-.06)),(tf,dict(mouth='teeth',mo=.6,mw=.24,openL=.5,openR=.5,ba=10)),(tf+.24,dict(mouth='o',mo=.25,mw=.08,gx=.5,gy=-.7,openL=1.2,openR=1.2,ba=-8,brow=.10)),(tf+.50,dict(mouth='smile',sm=1.,mw=.28,gx=0.,gy=0.,ba=12,brow=-.02,openL=1.,openR=1.)),(tz,dict(mouth='open',mo=.5,mw=.18)))))
    # ------------------------------ les Jumeaux, noués par la collerette
    Jw=[]
    for sg,nom in ((-1,'jumG'),(1,'jumD')):
        z=un_souffleur(P,'jumeau',nom=nom,niv=.8,e=6.); x0=1.66+sg*.80; qq=lambda **k: pose(yaw=-sg*14,**k); Q=suite(z,n,[(0,qq(tx=-10,nx=-14,sR=60,oR=50,eR=70,sL=60,oL=50,eL=70)),(ha-.30,qq(tx=20,nx=6,sR=-20,oR=60,eR=20,sL=-20,oL=60,eL=20),.10,'back'),(ha+.02,qq(tx=-4,nx=-10,nz=-sg*24,sR=60,oR=70,eR=20,sL=60,oL=70,eL=20),.12,'back'),(tb,qq(tx=0,nx=0,nz=-sg*8,sR=40,oR=80,eR=20,sL=40,oL=80,eL=20),.10,'in')],seed=5+sg,vie=.5)
        for i,p in enumerate(Q):
            t=i/FPS; u=ease(t,ha+.13,tb); k=max(0,t-tb-.04); p['x']=lerp(x0,1.66+sg*.255,u)+sg*.05*math.sin(k*30)*math.exp(-k*7)*(k>0); p['y']=lerp(-.60,-.42,u); p['z']=ZG; p['ny']=p.get('ny',0)+sg*lerp(0,16,u); p['roll']=-sg*0+(-11*math.sin(k*5.)*math.exp(-k*.5) if k>0 else 0.)*(t<tb+1.6); f=ease(t,tb+.45,tb+.85); p['pitch']=-74*f*f; p['y']+=.5*f; g=1.7-.7*ease(t,ha,ha+.12); p['j']={**(p.get('j') or {}),'joueR':S(g),'joueL':S(g)}
        W_=anime(z,Q,soft_=()); Jw.append(W_); P.face(z,visage(dict(mouth='o',mo=.3,mw=.09,ba=14,brow=-.03),None,(),((ha,dict(openL=1.3,openR=1.3,ba=-18,brow=.16)),(tb,AIE),(tb+.3,dict(mouth='wavy',mw=.14,openL=.5,openR=1.1)))))
    nA,nB=[P.pts(w,'head',(0,-.20,-.08),0) for w in Jw]; no=bl.obj('noeud',bl.mesh('noeud',noeud())); bl.A.mats(no,[T(*((nA(t)+nB(t))/2+[0,-.10,.0]))@RX(-74*ease(t,tb+.45,tb+.85)**2)@S(.2+1.05*back(t,tb-.04,tb+.12,2.6) if t>=tb-.04 else 1e-3) for t in P.t]); bT=(nA(tb)+nB(tb))/2+[0,-.12,.36]
    # ------------------------------ le Ventru : un trampoline
    z=un_souffleur(P,'ventru',niv=.8,e=8.); vx,vy=-.20,.78; qq=lambda **k: pose(yaw=cap(.55,-1.),**k); Q=suite(z,n,[(0,qq(tx=0,nx=0,sR=20,oR=50,eR=50,sL=20,oL=50,eL=50)),(tv-.55,qq(tx=-16,nx=-22,hz=.03,sR=60,oR=70,eR=40,sL=60,oL=70,eL=40),.34,'ez'),(tv+.01,qq(tx=34,nx=16,hz=-.08,sR=90,oR=60,eR=10,sL=90,oL=60,eL=10),.06,'out'),(tv+.16,qq(tx=-24,nx=-24,sR=70,oR=90,eR=10,sL=70,oL=90,eL=10),.18,'back')],seed=8,vie=.7)
    for i,p in enumerate(Q): t=i/FPS; k=max(0,t-tv); f=ease(t,tv+.22,tv+.62); p['x'],p['y'],p['z']=vx-.05*f,vy+1.1*f,ZG; p['pitch']=-84*f*f; g=1.+.9*ease(t,tv-.55,tv-.1)-.9*ease(t,tv,tv+.05); sq=1+.22*math.exp(-k*9)*math.cos(k*34)*(k>0)+.10*ease(t,tv-.55,tv-.1)*(k<=0); p['j']={**(p.get('j') or {}),'joueR':S(g),'joueL':S(g),'robe':S(sq,1/sq if k>0 else sq,1.)}; p['sz']=1-.10*math.exp(-k*10)*(k>0)
    W_=anime(z,Q,soft_=()); P.face(z,visage(dict(mouth='o',mo=.2,mw=.08,ba=10),None,(),((tv-.5,dict(mouth='none',openL=1.1,openR=1.1,ba=14)),(tv,dict(mouth='o',mo=.8,mw=.13,openL=1.4,openR=1.4,ba=-20,brow=.18))))); mv=P.pts(W_,'head',(0,-.22,.12),0); __import__('vent').jet_brume(P,mv,lambda t: mv(t)+[.3,-.2,2.6],tv+.02,tv+.34,.07,.46,None,71,1.25,vit=2.8,nom='tr')
    # ------------------------------ le Dandy : le chapeau sur le nez
    z=un_souffleur(P,'dandy',niv=.8,e=8.); dx,dy=-2.36,-.70; qq=lambda **k: pose(yaw=78,**k); Q=suite(z,n,[(0,qq(tx=0,nx=0,sR=20,oR=30,eR=60,sL=40,oL=30,eL=90)),(tv+.05,qq(tx=-6,nx=-20,sR=60,oR=50,eR=40,sL=60,oL=50,eL=40),.2,'back'),(th+.03,qq(tx=14,nx=10,hz=-.16,gR=26,kR=50,gL=10,kL=46,sR=70,oR=80,eR=30,sL=70,oL=80,eL=30),.08,'out'),(ts+.05,qq(tx=-8,nx=-6,nz=20,hz=.0,sR=100,oR=60,eR=90,sL=100,oL=60,eL=90),.2,'back'),(ts+.5,qq(tx=10,nx=0,nz=-20,sR=130,oR=40,eR=100,sL=130,oL=40,eL=100),.3)],seed=9,vie=.8)
    for i,p in enumerate(Q): t=i/FPS; u=eout(t,th,th+.16); k=max(0,t-ts); p['x'],p['y'],p['z']=dx-.35*ease(t,ts,ts+1.2),dy+.3*ease(t,ts+.2,ts+1.4),ZG; p['yaw']+=50*math.sin(k*4.)*(k>0); p['j']={**(p.get('j') or {}),'hat':T(0,-.02,-.30*u)@S(1+.10*u,1+.10*u,1-.12*u)}
    anime(z,Q,soft_=()); P.face(z,visage(dict(mouth='o',mo=.2,mw=.08,ba=-6,openL=1.,openR=1.),None,(),((th,dict(mouth='wavy',mw=.16)),)))
    # ------------------------------ le chef : il attend son moment, juste derrière elle
    z=un_souffleur(P,'chef',niv=.9,e=10.); cy=lambda t: lerp(1.95,-.78,ease(t,tf+.25,tz-.18)); cx=lambda t: lerp(.62,.98,ease(t,tf+.25,tz-.18)); qq=lambda **k: pose(yaw=0,**k); Q=suite(z,n,[(0,qq(tx=0,nx=6,sR=80,oR=30,eR=50,sL=20,oL=20,eL=60)),(tw-.45,qq(tx=-14,nx=-18,sR=130,oR=60,eR=30,sL=130,oL=60,eL=30),.35,'ez'),(tw-.04,qq(tx=24,nx=2,sR=-30,oR=60,eR=20,sL=-30,oL=60,eL=20),.09,'back'),(tf+.25,qq(tx=6,nx=8,sR=20,oR=30,eR=70,sL=20,oL=30,eL=70),.3,'ez'),(tz-.42,qq(tx=2,nx=-6,sR=40,oR=50,eR=80,sL=40,oL=50,eL=80),.2,'ez'),(tz-.10,qq(tx=22,nx=14,nz=10,sR=-20,oR=50,eR=30,sL=-20,oL=50,eL=30),.09,'back')],seed=7,vie=.6)
    for i,p in enumerate(Q): t=i/FPS; p['x'],p['y'],p['z']=cx(t),cy(t),ZG; g=1.05+.9*ease(t,tw-.45,tw-.10)-.5*ease(t,tw,tf)+.55*ease(t,tz-.42,tz-.14)-.6*ease(t,tz-.08,tz+.1); p['j']={**(p.get('j') or {}),'joueR':S(g),'joueL':S(g)}
    Wc=anime(z,Q,etoffe=1.3); P.face(z,visage(dict(mouth='smile',mw=.17,sm=.8,openL=0,openR=0,brow=.10),None,(),((tw-.42,dict(mouth='none',openL=1.,openR=1.,ba=14)),(tw-.04,dict(mouth='o',mo=.35,mw=.09)),(tf+.3,dict(mouth='smile',openL=.9,openR=.9)),(tz-.40,dict(mouth='none')),(tz-.10,dict(mouth='o',mo=.35,mw=.09))))); mc=P.pts(Wc,'head',(0,-.22,.12),0)
    # ------------------------------ les autres : ils glissent, ils soufflent
    G=neuf9(P.D,SOUFFLE,'sfl',mouth='o',mo=.5,mw=.10,openL=.9,openR=.9,ba=14); mo={}
    for k,(m,kx,h) in enumerate(((1,[(0,2.95,-1.55),(.9,2.95,-1.4),(2.6,2.75,1.0),(9,2.75,1.0)],2.16),(7,[(0,-2.7,1.5),(1.6,-2.6,1.6),(3.2,-.35,2.1),(9,-.35,2.1)],2.02),(6,[(0,2.05,1.95),(9,2.05,1.95)],1.62),(9,[(0,1.35,2.35),(9,1.35,2.35)],1.75))):
        xy_=piste([(a,b,c_,ZG) for a,b,c_ in kx]); at=lambda t,xy_=xy_: xy(t)-xy_(t); o=bl.obj('gl%d'%k,G[m]); bl.A.mats(o,[T(*xy_(t))@RZ(cap(*at(t)[:2])+3*fx.noise1(t*1.4,k))@RX(-18*ease(t,tw-.5,tw-.1)*(1-ease(t,tw-.06,tw+.04))-16*(k==0)*(1-ease(t,.02,.14))+2*math.sin(t*3+k)) for t in P.t]); mo[k]=lambda t,xy_=xy_,h=h,at=at: xy_(t)+np.array([0,0,h])+.42*np.array([*at(t)[:2],0])/max(1e-3,np.linalg.norm(at(t)[:2]))
    # ------------------------------ caméra : elle ne la lâche pas
    hs=P.pts(Vs,'head',(0,0,.2),4.6); P.camk([(0,(.10,-6.2,ZG+1.10),lambda t: L3(hs(t),(.6,0,ZG+1.3),.45),60,-6),(ha-.12,(1.35,-5.0,ZG+.70),lambda t: L3(hs(t),(1.66,-.5,ZG+1.2),.5),57,4,'ez'),(tb,(1.72,-4.3,ZG+.95),lambda t: L3(hs(t),(1.66,-.5,ZG+1.45),.6),55,-3,'ez'),(tv-.05,(.55,-4.7,ZG+.80),lambda t: L3(hs(t),(.0,.6,ZG+1.3),.45),57,-7,'ez'),(tv+.35,(-.9,-5.3,ZG+1.0),lambda t: hs(t)*.8+np.array([-1.2,-.4,ZG+1.6])*.2,59,8,'ez'),(th+.02,(-1.75,-4.9,ZG+1.55),lambda t: L3(hs(t),(-2.2,-.7,ZG+2.0),.45),57,-4,'ez'),(tl-.16,(-.6,-5.2,ZG+1.1),lambda t: hs(t)+[.0,0,-.1],59,7,'ez'),(tw-.12,(-.35,-4.7,ZG+.34),lambda t: hs(t)+[.0,0,.22],58,-8,'ez'),(tf-.05,(1.65,-4.75,ZG+.42),lambda t: hs(t)+[.0,0,.30],60,7,'lin'),(tf+.45,(.95,-4.25,ZG+1.05),lambda t: hs(t)+[.03,0,.06],46,2,'ez'),(tj,(.80,-4.05,ZG+1.15),lambda t: hs(t)+[.04,0,.10],46,-1,'lin'),(tz,(.52,-4.6,ZG+1.45),lambda t: hs(t)+[.10,0,.20],50,-3,'ez'),(D_,(.36,-4.75,ZG+1.50),lambda t: hs(t)+[.10,0,.20],50,-5)],foc=lambda t: hs(t)+[0,-.2,0],fs=5.0,hand=.8,secousses=((tb,1.8,.3),(tv,1.6,.3),(th,1.4,.3),(tl-.02,1.2,.3),(tw+.02,2.6,1.0),(tf,3.,.4)))
    mk=degage(P,[(s,Vs)],.36,.72); H=lambda k,r=1.: (lambda t: s_.Mb[min(n-1,max(0,int(round(t*FPS))))][:3,3]+r*np.array([.95*math.cos(k),.35,.95*math.sin(k)]))
    # les premiers souffles : elle passe dessous
    __import__('vent').jet_brume(P,mo[0],(-1.6,-1.35,ZG+1.36),.02,ha-.08,.07,.52,None,61,1.45,vit=3.2,nom='pj0',mask=mk); __import__('vent').jet_brume(P,mo[1],(1.9,-.6,ZG+1.5),-.2,.35,.07,.52,None,62,1.25,vit=2.8,nom='pj1',mask=mk)
    # la grande roue : cinq souffles s'écrasent dessus
    for k,(a,ang) in enumerate(((mc,1.45),(mo[2],.35),(mo[3],1.0),(mo[0],-.05),(mo[1],2.5))): __import__('vent').jet_brume(P,a,H(ang,.80),tw-.03,tf+.02,.07,.62,None,80+k,1.55,vit=3.4,nom='gj%d'%k,desc=.14); b=H(ang,1.45); __import__('vent').jet_brume(P,b,lambda t,b=b,ang=ang: b(t)+np.array([2.4*math.cos(ang),-.5,2.4*math.sin(ang)+.2]),tw+.05,tf+.02,.34,1.05,None,90+k,1.1,vit=2.4,nom='gd%d'%k,desc=.18,mask=mk)
    fl0=lambda t: s_.bouts[0][min(n-1,max(0,int(round(t*FPS))))]; fl1=lambda t: s_.bouts[1][min(n-1,max(0,int(round(t*FPS))))]; __import__('vent').jet_brume(P,mc,fl0,tz-.12,tz+.05,.04,.17,None,99,1.1,nom='fin'); fumette(P,lambda t: fl1(t)+[0,0,.05],tf+.10,seed=5,n=4); fumette(P,lambda t: fl0(t)+[0,0,.05],tz+.05,seed=6,n=4)
    # chocs
    eclat_etoile(P,tb,tuple(bT),.80,seed=4); etincelles(P,tb,tuple(bT),40,(0,-.5,.8),1.,(1.5,5.),(.2,.45),seed=9,r=.006); cv=np.array([.02,.10,ZG+1.0]); anneau(P,tv,tuple(cv),1.5,.32,mat='feuR2',axe=(.45,-.85,.2),ep=.12,nom='anv'); eclat_etoile(P,tv,tuple(cv+[.2,-.3,.0]),.6,seed=6,nom='etv'); cd=np.array([-2.2,-.95,ZG+2.55]); eclat_etoile(P,th+.02,tuple(cd),.6,seed=7,nom='etd'); etincelles(P,tl,(.20,-1.35,ZG+.05),60,(.7,-.3,.6),.9,(1.5,6.),(.2,.5),seed=12,r=.006)
    for k in range(7): a=.9*k+.3; etincelles(P,tw+.02+.13*k,tuple(H(a,1.25)(tw+.02+.13*k)),46,(math.cos(a),-.5,math.sin(a)+.3),.7,(2.,8.),(.25,.6),seed=20+k,r=.006)
    from combat1 import poussiere
    poussiere(P,10,lambda r,t: xy(t)+np.array([r.uniform(-.3,.3),r.uniform(-.2,.2),.05]),lambda r,p,t: np.array([r.uniform(-1.2,.4),r.uniform(-.8,.2),r.uniform(.1,.8)]),ha-.40,ha-.05,size=(.14,.30),life=(.4,.7),op=.5,seed=4,col='#b8a8b8'); poussiere(P,12,lambda r,t: xy(t)+np.array([r.uniform(-.4,.4),r.uniform(-.2,.2),.05]),lambda r,p,t: np.array([r.uniform(-1.6,1.6),r.uniform(-1.4,.2),r.uniform(.1,.8)]),tf,tf+.30,size=(.16,.36),life=(.4,.8),op=.5,seed=5,col='#b8a8b8')
    lum_de(P,lambda t: 85.,'#ffcf9c',lambda t: xy(t)*[1,1,0]+np.array([-.7,-2.2,ZG+2.6]),.5,'lf'); lum_de(P,lambda t: 130.,'#a8c0ff',(2.6,-2.6,ZG+3.6),.7,'ls'); lum_de(P,lambda t: 420*a0(t)*(1+.2*math.sin(t*60)),'#ffa040',lambda t: xy(t)+np.array([0,.55,2.1]),.5,'lroue'); lum_de(P,lambda t: 150*a0(t),'#ffb45c',lambda t: xy(t)+np.array([0,-1.3,2.5]),.4,'lroue2')
    finition(P,chocs=((tb,tuple(bT),.6),(tv,tuple(cv),.6),(th,tuple(cd),.5),(tw+.02,tuple(H(1.5,.2)(tw)),.7),(tf,tuple(H(1.5,.2)(tf)),.8)),traits=((tw,tf,.16,dict(c=lambda t: tuple(s_.Mb[min(n-1,int(round(t*FPS)))][:3,3]))),)); return P
# ------------------------------------------------------------------ o08 : toc. Une statue sur un pied ; neuf chapeaux qui cherchent l'autre
def o08(X):
    D_=X.dur; tl=.15; tq=.52; P=abri(X,(5.,150,60),36,(.4,-3.4,ZG+.6)); n=P.n; G=neuf9(P.D,CALME,'cal',mouth='smile',sm=.8,mw=.18,openL=1.,openR=1.,ba=10); x0,y0=.50,-1.60
    s=suie_deux(P,taille=.3,e=.01,size=([1e-3]*n,[1e-3]*n)); s.ex['lum'].hide_render=True; Qs=suite(s,n,[(0,pose(yaw=-4,tx=-8,nx=-4,nz=8,ny=-4,**FIGE))],seed=6,vie=0.); w=lambda t: 0. if t<tl else 13*math.exp(-(t-tl)*4.2)*math.sin((t-tl)*21)
    for p,t in zip(Qs,P.t): p['x'],p['y'],p['z']=x0,y0,ZG+max(0.,.74*(1-ein(t,0,tl,2))); p['roll']=w(t); p['pitch']=.4*w(t+.05)
    Vs=anime_suie(P,s,Qs,None,souple=0.,vent=False) if False else anime_suie(P,s,Qs,None); s.waxed(1.12); P.face(s,visage(dict(mouth='open',mo=.5,mw=.20,openL=1.,openR=1.,ba=12),None,())); [fumette(P,(lambda q: lambda t: s.bouts[q][min(n-1,max(0,int(round(t*FPS))))]+[0,0,.05])(q),-.12+.05*q,seed=5+q,n=5) for q in (0,1)]
    L=[(-.42,-.62,0,12),(1.34,-.55,7,-14),(-.05,.10,1,4),(1.02,.15,9,-6),(-.95,.75,2,14),(2.0,.2,3,-20),(.42,.62,6,0),(1.75,1.2,8,-16)]
    for k,(x,y,m,c_) in enumerate(L): t0=.02*k; o=bl.obj('au%d'%k,G[m]); bl.A.mats(o,[T(x,y,ZG)@RZ(lerp(vers(x,y,x0,y0),vers(x,y,.4,-6.),back(t,tq+t0,tq+t0+.16,1.6)))@RX(lerp(17*back(t,-.1+t0,.24+t0,1.8),3,ease(t,tq+t0,tq+t0+.14))) for t in P.t])
    z=un_souffleur(P,'chef',niv=.9,e=12.); q=lambda **k: pose(x=1.25,y=-1.15,z=ZG,**k); Q=suite(z,n,[(0,q(yaw=-60,tx=22,nx=14,sR=-20,oR=50,eR=30,sL=-20,oL=50,eL=30)),(.10,q(yaw=-56,tx=8,nx=6,nz=-12,sR=80,oR=10,eR=60,sL=10,oL=20,eL=40),.2,'back'),(tq,q(yaw=-14,tx=2,nx=8,nz=10,sR=60,oR=20,eR=100,sL=10,oL=20,eL=40),.18,'back')],seed=7,vie=.6); joues(Q,lambda t: 1.05); anime(z,Q,etoffe=1.3); P.face(z,visage(dict(mouth='smile',mw=.17,sm=1.,openL=1.,openR=1.,ba=4),None,(),((tq,dict(mouth='line',mw=.12,gx=-.3,ba=12)),)))
    from combat1 import poussiere
    poussiere(P,16,lambda r,t: np.array([x0+r.uniform(-.2,.2),y0+r.uniform(-.2,.2),ZG+.05]),lambda r,p,t: np.array([r.uniform(-1.2,1.2),r.uniform(-1.,.2),r.uniform(.1,.6)]),tl,tl+.06,size=(.05,.11),life=(.35,.6),op=.34,seed=4,col='#cfc4cc'); P.camk([(0,(.10,-4.7,ZG+.50),(x0+.06,y0,ZG+1.45),52,-5),(tl,(.12,-4.4,ZG+.46),(x0+.06,y0,ZG+1.10),52,-2,'in'),(D_,(.20,-3.9,ZG+.52),(x0+.08,y0,ZG+1.22),50,3,'ez')],foc=lambda t: np.array([x0,y0-.1,ZG+1.1]),fs=4.,hand=.5,secousses=((tl,1.6,.3),))
    froid(P,((34,'#ffcf9c',(-.5,-3.2,ZG+2.3),.45),(200,'#a8c0ff',(2.6,-2.8,ZG+3.4),.7),(120,'#a8c0ff',(-2.4,-1.6,ZG+3.0),.6))); finition(P); return P

"""Acte 3 : les flammes rentrent, Yvon se réveille, l'anneau tombe, le mot de Maman, les toits."""
from acte2 import *
def chemin(p0,p1,ctl,m=14):
    u=np.linspace(0,1,m)[:,None]; return (1-u)**2*np.asarray(p0,float)+2*u*(1-u)*np.asarray(ctl,float)+u*u*np.asarray(p1,float)
def fusees(P,src,dest,T0,vol,nom='fus',W=.16,taille=1.4,seed=0,haut=14.,larg=16.,mat='or1',flou=True):
    """gerbe de flammes : chacune part de src, s'ouvre en bouquet et retombe à sa place ; renvoie les instants d'arrivée"""
    r=random.Random(seed); J=[]
    for k,q in enumerate(dest): a=r.uniform(0,6.283); h=r.uniform(.2,1.); q=np.asarray(q,float); c=np.asarray(src,float)*.55+q*.45+np.array([math.cos(a)*larg*r.uniform(.4,1.),math.sin(a)*larg*.6*r.uniform(.4,1.),haut*h]); t0=T0+r.uniform(0,.10); J.append((np.asarray(src,float),q,c,t0,vol*r.uniform(.75,1.15)))
    X=lambda j,u: (1-u)**2*j[0]+2*u*(1-u)*j[2]+u*u*j[1]; E=lambda u: 1-(1-u)**1.7
    for k,j in enumerate(J):
        o=bl.obj('fu',P.D.fm); Ms=[]
        for t in P.t:
            u=E(min(1,max(0,(t-j[3])/j[4]))); q=X(j,u); v=X(j,min(1,u+.02))-X(j,max(0,u-.02)); v=v/max(1e-6,np.linalg.norm(v)); z=-v; x=np.cross([0,-1.,0],z); x/=np.linalg.norm(x)+1e-9; m=np.eye(4); m[:3,0]=x; m[:3,1]=np.cross(z,x); m[:3,2]=z; m[:3,3]=q; Ms.append(m@S(taille,taille,taille*1.9))
        bl.A.mats(o,Ms); bl.A.hide(o,[1. if j[3]<=t<j[3]+j[4] else 0. for t in P.t])
    G=[]
    for t in P.t:
        g=[]
        for j in J:
            u1=(t-j[3])/j[4]; 
            if u1<=0 or u1>1.35: continue
            a,b=E(min(1,max(0,u1-.30))),E(min(1,u1)); 
            if b-a<1e-3: continue
            U=np.linspace(a,b,12); Q=np.array([X(j,u) for u in U]); g.append(fx.bande(Q,(.6,.2,.75),W*np.linspace(.15,1,12),mat,np.linspace(0,1,12)**1.5*(1 if u1<1 else max(0,1-(u1-1)/.35)),nw=3))
        G.append(join(g) if g else None)
    fx.par_image(nom,G); fx.mat_time((mat,),P.n); return [j[3]+j[4] for j in J]
def decire(P,c,t0,d=.35):
    """la cire se retire (des pieds vers le haut)"""
    for o in c.ob.values(): o['waxz']=float(c.H+.35); bl.A.prop(o,'wax',[1.12*(1-ease(t,t0,t0+d)) for t in P.t])
def flamme_on(P,c,t0):
    f=c.ex['flam']; fx.flicker(f,P.n,T(0,0,c.ex['ch']+.012),seed=3,size=[0. if t<t0 else .3+.7*back(t,t0,t0+.18,3.) for t in P.t]); bl.A.hide(f,[1. if t>=t0 else 0. for t in P.t])
# ------------------------------------------------------------------ s45 : le feu d'artifice
def s45(X):
    P=nuit(X,'noir',60,zone_place(rmin=1.5,rmax=12),seed=2,pl=dict(rings=2)); n=P.n; D=P.D; or_mat(); src=np.array([0,30.,31.]); t0=.10; r=random.Random(3)
    T_=[(o,p,q) for o,p,q in D.ft]; F_=[(o,p,q) for o,p,q in D.pf]; A=T_+F_; r.shuffle(A); v=max(.55,P.dur*.62); ar=fusees(P,src,[p for _,p,_ in A[:92]],t0,v,W=.34,taille=2.0,seed=5,haut=16.,larg=17.); ar+= [t0+v*r.uniform(.8,1.15) for _ in A[92:]]
    for k,((o,p,q),ta) in enumerate(zip(A,ar)): fx.flicker(o,n,T(*p)@S(q*1.25),seed=k,size=[0. if t<ta else .2+.8*back(t,ta,ta+.12,3.) for t in P.t])
    D.gf.hide_render=True; fx.flamme_heros('gf',n,9.4,2.15,None,T(.3,66,44.4),seed=2,speed=.55,size=[1e-3 if t<t0+v*.72 else back(t,t0+v*.72,t0+v*.72+.2,2.) for t in P.t]); eteint_monde(P,lambda t: lerp(-40,95,ein(t,t0+v*.55,t0+v*1.05,1.3)),doux=4.)
    M('boule',feub_mat,k=6.); g=bouffee_m(2); g.mats=['boule']; o=bl.obj('boule2',bl.mesh('boule2',g)); bl.A.mats(o,[T(*src)@RZ(90*t)@S(max(1e-3,.6+11.*eout(t,.02,.45,3))) for t in P.t]); bl.A.prop(o,'op',[1-ease(t,.18,.60) for t in P.t]); bl.A.prop(o,'age',[min(1.,.1+1.3*max(0,t-.06)/.55) for t in P.t]); bl.A.hide(o,[1. if t<.62 else 0. for t in P.t])
    fx.braises(420,lambda r,t: src+np.array([r.gauss(0,2.),r.gauss(0,2.),r.gauss(0,2.)]),lambda r,q,t: tuple((q-src)*r.uniform(2.,6.)),n,seed=3,size=(.03,.10),life=(.6,1.6),t0=.04,grav=-2.,swirl=2.)
    froid(P,((lambda t: 60000*math.exp(-3.2*max(0,t-.05))*(t>=.05),'#ffb860',tuple(src),3.),(lambda t: 900*ease(t,t0+v*.6,t0+v),'#ffa24a',(0,4,8.),2.),(160,'#6f92ea',(0,-6,7),1.5)))
    P.camk([(0,(.4,-10.8,5.4),src*[1,1,1.]+[0,0,-3.],64,-6),(.32,(.25,-11.2,5.8),src*[1,1,.88],66,-2,'lin'),(P.dur,(-.2,-12.4,7.8),(0,16,9.),62,4,'ez')],fs=9.,dof=False,hand=.5,secousses=((.05,2.2,.6),)); P.gf=lambda t: dict(bl=.05,flash=((1.,.9,.7),.6*max(0,1-abs(t-.06)/.08))); return P
# ------------------------------------------------------------------ s46 : ils se réveillent
def s46(X):
    P=nuit(X,'nuit',16,zone_place(((0,0,3.6),(9.,0,3.)),rmin=3.8),seed=13); n=P.n; tm=P.dur*.52; ta=.10; or_mat()
    c=Char('cost',costaud); head_candle(c,None,True,seed=4); K1=pose(x=0,y=0,z=.0,yaw=-24,tx=30,tz=22,ikR=(-.17,-.78,.72),elR=(-.8,.2,-.5),sL=-34,oL=34,eL=70,nx=-24,nz=-6,gR=34,kR=40,gL=-28,kL=30,hz=-.10); K2=pose(x=.10,y=-.55,yaw=-40,tx=52,tz=50,ikR=(-.05,-.70,.30),elR=(-.8,.2,-.5),sL=-60,oL=44,eL=40,nx=-34,nz=16,gR=60,kR=60,gL=-46,kL=30,hz=-.16,z=.06); K3=pose(x=.05,y=-.50,yaw=-14,tx=4,sR=10,oR=22,eR=50,sL=20,oL=24,eL=60,nx=4,nz=24)
    Pc=suite(c,n,[(0,K1),(ta+.22,K2,.16,'out'),(ta+.46,K3,.28)],seed=2,vie=.4)
    for i in range(min(n,int((ta+.20)*FPS))): Pc[i]=dict(K1)
    Wc=anime(c,Pc,soft_=()); decire(P,c,ta+.04,.24); flamme_on(P,c,ta+.02); P.face(c,visage(dict(mouth='open',mo=1.,mw=.30,ba=18,brow=-.05,openL=1.1,openR=1.1,irisc='#2a1a10'),None,cles=((ta+.40,dict(mouth='o',mo=.4,mw=.14,ba=-6,brow=.16,shock=.3,gx=.6)),))); hc=(c.Mb[0]@np.array([0,0,.34,1]))[:3]; comete(P,hc+np.array([1.6,.8,3.4]),hc,-.35,ta+.03,1.5,.3,lum=26)
    m=Char('mamie',mamie); head_candle(m,None,True,seed=6); O=(9.,0,0); A=pose(x=9.,yaw=-4,sR=158,oR=20,eR=10,sL=32,oL=28,eL=50,nx=-8,tx=-6,tz=-6,gR=8,gL=-8); B=pose(x=9.,yaw=2,sR=104,oR=20,eR=104,sL=22,oL=26,eL=70,nx=8,tx=5,nz=-8,hz=-.03); Pm=suite(m,n,[(0,A),(tm+.36,B,.25)],seed=3,vie=.5)
    for i in range(min(n,int((tm+.26)*FPS))): Pm[i]=dict(A)
    Wm=anime(m,Pm,soft_=()); decire(P,m,tm+.12,.22); flamme_on(P,m,tm+.10); P.face(m,visage(dict(mouth='teeth',mo=.7,mw=.24,ba=14,brow=-.04),None,cles=((tm+.36,dict(mouth='o',mo=.35,mw=.12,ba=-8,brow=.10,happy=0.)),(tm+.62,dict(happy=1.,mouth='open',mo=.6,mw=.20)),))); hm=(m.Mb[0]@np.array([0,0,.34,1]))[:3]; comete(P,hm+np.array([-1.4,.6,3.0]),hm,tm-.22,tm+.11,1.5,.3,lum=26)
    hv=P.pts(Wm,'handR',(0,0,-.10),0); G=[]
    for i,t in enumerate(P.t):
        k=t-tm-.22
        if not 0<=k<.36: G.append(None); continue
        h=hv(t); q0=i//2; G.append(join([eclair(h,h+np.array([-.12-.55*abs(math.cos(q0*2.3+q*2.1)),-.15,.30+.75*abs(math.sin(q0+q*1.3))]),seed=q0*5+q,amp=.14,n=5,r=.010,br=2) for q in range(3)]))                                    # les arcs partent vers le ciel, jamais devant son visage
    fx.par_image('ecl',G); vis=lambda t: (0<=t-tm-.22<.36)*(.5+.5*((int(t*30)*7919)%5)/4)
    for x0,ch,tt in ((0,c,ta),(9.,m,tm+.08)): pass
    froid(P,((lambda t: 60*ease(t,ta-.05,ta+.1),'#ffb45c',(-1.2,-1.8,2.3),.3),(26,'#a9c2ff',(1.4,-1.9,2.6),.35),(60,'#7f9ef0',(-1.5,1.9,3.0),.4),(lambda t: 46*ease(t,tm,tm+.15),'#ffb45c',(8.,-1.8,2.2),.3),(24,'#a9c2ff',(10.2,-1.8,2.4),.35),(50,'#7f9ef0',(7.6,1.9,3.0),.4),(lambda t: 15*vis(t),'#b9d2ff',lambda t: hv(t)+[-.05,-.25,.1],.12))); lum_bougie(c,7.,vals=[7*ease(t,ta,ta+.1) for t in P.t]); lum_bougie(m,7.,vals=[7*ease(t,tm+.08,tm+.16) for t in P.t])
    vc=P.pts(Wc,'head',(0,-.2,.2),1.6); vm=P.pts(Wm,'head',(0,-.2,.2),1.6)
    P.camk([(0,(-.55,-3.1,1.15),(-.05,0,1.28),50,-5),(ta+.20,(-.45,-2.9,1.10),(0,-.1,1.25),50,-3,'lin'),(tm-.07,lambda t: vc(t)*[1,1,.75]+[-.30,-2.7,.25],lambda t: vc(t)*[1,1,.90],50,3),(tm+.07,(8.7,-2.8,1.2),(9.05,0,1.30),50,6,'ez'),(P.dur,lambda t: vm(t)+[-.10,-1.75,.05],lambda t: vm(t)+[.02,0,.05],46,-2)],foc=lambda t: vc(t) if t<tm else vm(t),fs=2.8,secousses=((ta+.04,.8,.3),(ta+.40,.5,.2),(tm+.12,.8,.3)),hand=.4); P.gf=lambda t: dict(flash=((.85,.92,1.),.10*vis(t))); return P
# ------------------------------------------------------------------ s47 : cuite des deux côtés
def s47(X):
    P=nuit(X,'nuit',14,zone_place(((0,0,3.8),),rmin=4.),seed=2); n=P.n; tv=X.w('y04'); tq=X.w('y04','Cuite'); ta=max(.06,tv-.62); tl=tv-.10; crepe_mats(); or_mat(); yv=Char('yvon',yvon); head_candle(yv,None,True,seed=5); vo=Voix(X.mots('y04')); H=(-.40,-.56,.48)
    A=pose(x=.34,yaw=-6,ikR=H,sL=18,oL=24,eL=30,nz=8,nx=-12,ny=5,tx=-5); B=pose(x=.34,yaw=-6,ikR=(-.40,-.56,.40),sL=18,oL=24,eL=30,nz=16,nx=8,ny=3,tx=2); C1=pose(x=.36,yaw=-8,ikR=(-.34,-.60,.44),sL=30,oL=30,eL=70,nz=24,nx=-4,ny=-6,tx=-4); Py=suite(yv,n,[(0,A),(tl-.03,B,.12),(tq-.08,C1,.28)],seed=3,vie=.7)
    for i in range(min(n,int((ta+.20)*FPS))): Py[i]=dict(A)
    barbe(P,Py,vo); Wy=anime(yv,Py,soft_=('mous','jaw'),souple=.3); decire(P,yv,ta+.04,.30); flamme_on(P,yv,ta+.02); h0=(yv.Mb[0]@np.array([0,0,.34,1]))[:3]; comete(P,h0+np.array([1.4,.9,3.2]),h0,-.30,ta+.03,1.5,.3,lum=26); P.face(yv,visage(dict(gx=.05,gy=.05,brow=.08),None,clig=(ta+.30,tq+.9),cles=((tl,dict(gy=-.5,gx=-.45,brow=.04)),(tq-.02,dict(gy=-.05,gx=-.75,brow=.05)),(X.w('y04','côtés'),dict(happy=1.)))))
    po=bl.obj('poele',bl.mesh('poele',ville.poele())); hd=[(w['handR']@np.array([0,-.02,-.10,1]))[:3] for w in Wy]; Mp=[T(*hd[i])@RZ(158)@RX(6+7*math.exp(-9*max(0,t-tl))*math.sin(32*(t-tl))*(t>tl))@RZ(180)@T(0,-.74,-.07) for i,t in enumerate(P.t)]; bl.A.mats(po,Mp); g=crepe_geo(.27); V=g.v.astype(float); o=bl.obj('crepev',bl.mesh('crepev',g)); Ms=[];Vs=[]
    for i,t in enumerate(P.t):
        m=Mp[i]@T(0,0,.035); k=tl-t
        if k>0: Ms.append(T(m[0,3],m[1,3],m[2,3]+2.2*k+4.2*k*k)@RX(-330*k)@RZ(158)); Vs.append(crepe_onde(V,(.3*math.sin(k*9),.2),.10,k*14,.27))
        else: Ms.append(m); Vs.append(crepe_onde(V,(0,0),.07*math.exp(7*k),t*22,.27))
    bl.A.mats(o,Ms); bl.morph(o,Vs); bouffees(10,lambda r,b: (Mp[min(n-1,int(tl*FPS))]@np.array([r.uniform(-.2,.2),r.uniform(-.2,.2),.05,1]))[:3],lambda r,q,t: (r.uniform(-.6,.6),r.uniform(-.6,.3),r.uniform(.2,.6)),n,mat='fumeeb',seed=4,size=(.04,.08),life=(.35,.7),t0=tl,t1=tl+.04,op=.6)
    c=plume_allume(P,.42,.095,16.); A2=pose(x=-.62,y=.10,yaw=22,sR=20,oR=12,eR=70,sL=20,oL=12,eL=70,nz=10,nx=-6,tx=2); B2=pose(x=-.60,y=.08,yaw=30,sR=30,oR=16,eR=92,sL=30,oL=16,eL=92,nz=12,nx=-10,tx=0); C2=pose(x=-.47,y=.02,yaw=26,sL=26,oL=10,eL=84,sR=30,oR=16,eR=80,nz=12,nx=0,ny=11,tx=5); Pc=suite(c,n,[(0,A2),(ta+.18,B2,.2),(tq+.42,C2,.26)],seed=6); anime(c,Pc); P.face(c,visage(dict(gx=.6,gy=.35,tear=.7,ba=-13,brow=.08,mouth='wavy',mw=.12),None,clig=(tl+.1,),cles=((ta+.20,dict(openL=1.14,openR=1.14,mouth='open',mo=.45,mw=.15,brow=.13)),(tq+.40,dict(happy=1.,mouth='open',mo=.75,mw=.24,sm=1.,tear=0.,ba=0,blush=.7)))))
    froid(P,((lambda t: 30+20*ease(t,ta,ta+.2),'#ffba68',(.9,-1.9,1.9),.3),(22,'#a9c2ff',(-1.7,-1.9,2.5),.35),(60,'#7f9ef0',(1.4,2.1,3.0),.4))); lum_bougie(yv,8.,vals=[8*ease(t,ta,ta+.1) for t in P.t])
    vy=P.pts(Wy,'head',(0,-.2,.2)); pc=P.pts(Mp,None,(0,0,.05)); P.camk([(0,(.22,-3.75,1.18),(-.05,0,1.56),50,5),(tl-.05,(.10,-3.35,1.28),(-.08,0,1.50),50,2,'lin'),(tl+.10,(.04,-2.95,1.42),(-.10,0,1.32),50,-3,'back'),(tq,(.0,-3.1,1.34),(-.10,0,1.38),50,-1),(P.dur,(-.05,-2.80,1.36),(-.08,0,1.38),49,1)],foc=vy,fs=2.8,secousses=((ta+.03,.7,.3),(tl,.8,.25)),hand=.35); return P
# ------------------------------------------------------------------ s48 : l'anneau tombe
def s48(X):
    P=nuit(X,'nuit',0,seed=2); n=P.n; td=X.w('d02','dix',-.04); ti=X.w('d02','Il',-.10); tr=max(ti-.02,td+.80); gold='gold'; C=np.array([0,0,1.02]); fx.flamme_heros('fl',n,.34,.072,None,T(*(C+[0,0,.415])),seed=4); L=[lathe([(0,0),(.060,0,.008),(.060,.40,.010),(.052,.405,.006),(.030,.398),(0,.396)],36,'wax'),tube([(0,0,.39),(.003,0,.43),(.012,0,.462)],.0075,8,'wick'),lathe([(.060,.40),(.066,.36,.01),(.063,.30,.01),(.060,.29)],36,'waxd')]; bl.obj('boug',bl.mesh('boug',join(L)),M=T(*C)); an=torus(.066,.0078,54,12,gold)
    zr=[.082+.0285*i for i in range(10)]; zr=[.40-z for z in zr][::-1]; pul=lambda t,i: math.exp(-((t-td-.062*i-.05)/.055)**2)                       # les dix anneaux brillent l'un après l'autre, comme on compte
    for i,z in enumerate(zr[:-1]): bl.A.mats(bl.obj('ann',bl.mesh('ann',an)),[T(*(C+[0,0,z]))@S(1+.20*pul(t,i)) for t in P.t])
    top=C+np.array([0,0,zr[-1]]); o=bl.obj('annT',bl.mesh('annT',an)); Ms=[]; z0=.012                                                      # le dixième tremble, se soulève, bascule, tombe, roule
    fall=math.sqrt(2*(top[2]+.10-z0)/9.0); t1=tr+.34; t2=t1+fall; vy=.78; vx=.22
    for t in P.t:
        if t<tr: Ms.append(T(*top)@RX(2.5*fx.noise1(t*30)*ease(t,td+.62,tr))@S(1+.20*pul(t,9))); continue
        if t<t1: u=ease(t,tr,t1); Ms.append(T(*(top+np.array([0,-.02*u,.115*u])))@RX(26*u*math.sin(u*9))@RY(12*u)); continue
        if t<t2: k=t-t1; Ms.append(T(top[0]+vx*k,-.02-vy*k,top[2]+.115-4.5*k*k)@RX(26*math.sin(9)+620*k)@RY(12)); continue
        k=t-t2; b=.15*abs(math.sin(k*15))*math.exp(-6.5*k); y=-.02-vy*fall-.45*(1-math.exp(-2.6*k)); x=vx*fall+.14*(1-math.exp(-2.*k)); r_=.0738; ro=(k*620)*math.exp(-1.1*k); ti_=ease(k,.45,1.2); Ms.append(T(x,y,z0*ti_+r_*(1-ti_)+b)@RZ(24+300*max(0,k-.4)*(1-ti_*.5))@RX(90*(1-ti_)+(12*math.sin(k*42)*math.exp(-2.2*max(0,k-.8))*ti_))@RZ(ro))
    bl.A.mats(o,Ms); pa=P.pts(Ms,None,(0,0,0),7.); c=Char('plume',plume); py=pose(x=.27,y=.40,yaw=-14,sR=10,oR=12,eR=30,sL=10,oL=12,eL=30,nx=2,nz=-14,ny=-5); Ws=anime(c,suite(c,n,[(0,py),(td,{**py,'nx':-3,'ny':-9},.25),(tr+.10,{**py,'nx':-8,'tx':-3},.2),(t2,{**py,'nx':30,'nz':-10,'tx':16},.25)],seed=2),cand=False)
    P.face(c,visage(dict(gx=-.55,gy=.05,sm=.7,mw=.16,brow=.06),None,clig=(td-.12,),cles=((td,dict(gy=.25,openL=1.08,openR=1.08)),(tr,dict(mouth='o',mo=.35,mw=.13,brow=.13,openL=1.15,openR=1.15,gy=.35)),(t1+.10,dict(gy=-.9,gx=-.2)))))
    l=bl.light('POINT','fl',6.5,hx('#ffa648'),T(*(C+[0,-.12,.66])),shadow_soft_size=.05); fx.lumiere(l,[6.5*(1+.13*fx.noise1(t*11,2)) for t in P.t]); froid(P,((13,'#ffd9a0',(.75,-1.3,1.9),.15),(6,'#a9c2ff',(-.9,-.8,1.6),.2),(lambda t: 9*ease(t,t1,t2),'#ffc27e',(.7,-1.6,.8),.12),(45,'#7f9ef0',(-1.0,1.9,2.4),.4),(lambda t: 6*ease(t,t1,t2),'#a9c2ff',(-.6,-1.6,.6),.2)))
    P.camk([(0,C+[.40,-1.55,.42],C+[.15,0,.33],42,6),(td,C+[.22,-1.30,.34],C+[.12,0,.31],40,2,'ez'),(tr-.05,C+[.06,-1.12,.26],C+[.09,0,.30],39,-1,'lin'),(t1,C+[.04,-1.30,.44],lambda t: pa(t)*.55+(C+[.10,0,.34])*.45,42,-3),(t2,(.50,-1.80,.34),lambda t: pa(t)*[1,1,.9],47,-7,'lin'),(t2+.45,(.52,-1.72,.17),lambda t: pa(t)+[0,0,.03],34,-4,'out'),(P.dur,(.50,-1.62,.14),lambda t: pa(t)+[0,0,.03],30,-3)],foc=lambda t: pa(t) if t>tr else C+[0,-.05,.28],fs=lambda t: 2.6 if t<t1 else 3.4,secousses=((t2,.4,.2),),hand=.3); return P
# ------------------------------------------------------------------ s49 : en dessous, y avait un mot
def s49(X):
    P=nuit(X,'nuit',0,seed=2); n=P.n; tm=X.w('d03','y',-.08); lettre2(); C=np.array([0,-.06,1.02]); ho=bl.obj('hold',bl.mesh('hold',holder(.058).sc(1.15))); tb=max(.42,min(tm-.12,.95)); a=lambda t: 180*back(t,.10,tb,1.1)
    Mh=[T(*(C+[0,0,.02*math.sin(t*3)+.10*math.sin(math.pi*min(1,max(0,(t-.10)/(tb-.10))))]))@RZ(-20+14*t)@RX(-a(t)) for t in P.t]; bl.A.mats(ho,Mh); pc=parchemin(); ro=bl.obj('roul',bl.mesh('roul',pc.rx(180).at(0,0,-.045))); th=tm+.06; Mr=[]
    for i,t in enumerate(P.t):
        m=Mh[i]; k=back(t,th,th+.34,1.2) if t>th else 0.; e=ease(t,th+.2,P.dur)
        if t<=th: Mr.append(m)
        else: p=m[:3,3]+np.array([0,-.25*k-.08*e,.085*k+.005*e]); Mr.append(T(*p)@RZ((1-min(1,k))*(-20+14*t))@RY(-9*min(1,k)+4*math.sin(t*5)*min(1,k))@RX(24*math.sin(min(1,k)*math.pi)+6*min(1,k))@T(0,0,.045*(1-min(1,k)))@S(1+.12*k)@RX(180))
    bl.A.mats(ro,Mr); c=Char('plume',plume); py=pose(y=.46,yaw=0,ikR=(-.27,-.40,.34),elR=(-.7,.2,-.6),ikL=(.27,-.40,.34),elL=(.7,.2,-.6),nx=12,tx=3,nz=5); Ws=anime(c,suite(c,n,[(0,py),(tb-.1,{**py,'nx':17,'tx':6,'nz':-4},.3),(tm,{**py,'nx':8,'tx':-2,'nz':0,'ikR':(-.31,-.40,.42),'ikL':(.31,-.40,.42)},.16,'out')],seed=2),cand=False)
    P.face(c,visage(dict(gy=-.55,mouth='line',mw=.12,sm=.15,brow=.03),None,clig=(tb-.08,),cles=((tb,dict(gy=-.60,mouth='o',mo=.22,mw=.11,brow=.08)),(tm,dict(gy=-.45,mouth='o',mo=.45,mw=.15,brow=.15,openL=1.18,openR=1.18)))))
    M('eclat','#fff6d8',rough=1.,emi='#fff2c0',emi_k=6.,hz=False); st=join([lock((0,0,0),(0,0,.10*q),(0,0,.24*q),.016*q,'eclat',6,4,.5).ry(b) for b,q in ((0,1),(90,1),(180,1),(270,1),(45,.45),(135,.45),(225,.45),(315,.45))]); o=bl.obj('eclat',bl.mesh('eclat',st)); pr=P.pts(Mr,None,(0,0,0),0); te=th+.26; bl.A.mats(o,[T(*(pr(t)+[.095,-.06,.045]))@RY(70*t)@S(max(1e-3,.24*math.sin(math.pi*min(1,max(0,(t-te)/.40))))) for t in P.t])
    froid(P,((15,'#ffc88a',(.75,-1.25,1.75),.14),(8,'#a9c2ff',(-.95,-1.0,1.7),.2),(lambda t: 3+5*ease(t,tm,tm+.12),'#ffb35e',(.0,-.55,.62),.1),(50,'#7f9ef0',(1.0,1.9,2.6),.4)))
    P.camk([(0,(.36,-1.62,1.62),(.02,.10,1.16),43,7),(tb-.08,(.16,-1.42,1.50),(.0,.08,1.17),41,2,'ez'),(tm-.04,(.14,-1.38,1.48),(.0,.08,1.17),41,2,'lin'),(tm+.14,(.03,-1.22,1.30),lambda t: pr(t)*.45+np.array([0,.0,1.26])*.55,42,-3,'back'),(P.dur,(.0,-1.10,1.24),lambda t: pr(t)*.55+np.array([0,.0,1.25])*.45,41,-2)],foc=lambda t: pr(t)+[0,-.03,0],fs=3.2,hand=.35,secousses=((tm+.06,.5,.22),)); return P
# ------------------------------------------------------------------ s50 : le mot de Maman
def s50(X):
    P=nuit(X,'nuit',0,seed=2); n=P.n; lettre2(); ts=X.w('d04','Signé',-.05); tj=X.w('d04','jamais',-.04); C=np.array([0,0,1.30]); ou=[.05+.95*back(t,.02,.44,1.1) for t in P.t]; W=.33; H=.436; g=[lettre2_geo(W,H,min(1.,q)) for q in ou]; o=bl.obj('lettre',bl.mesh('lettre',g[0]),M=T(*C)@RX(-6)); bl.morph(o,[deform(q,lambda v,i=i: v+np.stack([0*v[:,0],.005*np.sin(v[:,2]*20+v[:,0]*8+i*.22),0*v[:,0]],1)).v for i,q in enumerate(g)])
    mh=[cast.handm('mitt',s,46,1.15,30) for s in (-1,1)]
    for s,m in zip((-1,1),mh): h=bl.obj('main%d'%s,bl.mesh('main%d'%s,m)); bl.A.mats(h,[T(*(C+np.array([s*(W/2+.030),.026,-.060+.004*math.sin(t*3+s)])))@RZ(s*-62)@RX(-150)@RY(s*18)@S(.95) for i,t in enumerate(P.t)])
    froid(P,((13,'#ffcc92',(.55,-1.05,1.95),.12),(5,'#a9c2ff',(-.9,-.9,1.6),.2),(4.,'#ffb35e',(-.2,-.5,.85),.1),(45,'#7f9ef0',(1.0,1.9,2.4),.4)))
    y=lambda q: C+np.array([0,0,(.5-q)*H]); P.camk([(0,C+[.14,-1.46,.12],C,31,6),(tj-.05,C+[.03,-1.34,.05],y(.47),31,1,'ez'),(tj+.08,C+[.0,-1.17,.07],y(.36),31,-3,'back'),(ts-.06,C+[.0,-1.10,.05],y(.37),31,-3,'lin'),(ts+.18,C+[.012,-1.10,-.045],y(.665)+[.004,0,0],29.5,2),(P.dur,C+[.012,-1.07,-.05],y(.675)+[.004,0,0],29.5,1)],foc=lambda t: C,fs=4.5,secousses=((tj+.06,.5,.25),),hand=.3); return P
# ------------------------------------------------------------------ s51 : oups
def s51(X):
    P=nuit(X,'nuit',0,seed=2); n=P.n; lettre2(); to=X.w('d05'); tv=X.w('d05',None,.10,end=True); tr=max(.05,to-.30); c=plume_allume(P,.42,.095,16.,vel=[np.array([5.*ease(t,tv,tv+.2),0,0]) for t in P.t]); A=pose(yaw=-4,ikR=(-.17,-.42,.30),ikL=(.17,-.42,.30),nx=20,tx=6,nz=2); B=pose(yaw=-4,ikR=(-.17,-.42,.28),ikL=(.17,-.42,.28),nx=2,tx=2,nz=-2,ny=3); Ps=suite(c,n,[(0,A),(tr,B,.26,'ez')],seed=2,vie=.4); Ws=anime(c,Ps,wind=lambda t,q: np.array([-1-16*ease(t,tv-.05,tv+.2),2.,1+4*math.sin(t*9+q[2]*5)*ease(t,tv,tv+.2)])); P.face(c,visage(dict(gy=-.75,gx=0,mouth='line',mw=.10,sm=0.,brow=.05,ba=-4),Voix(X.mots('d05')),clig=(tr-.02,),cles=((tr+.06,dict(gy=.02,openL=1.1,openR=1.1)),(to,dict(brow=.10,ba=-10)),(tv,dict(gx=.55,gy=.25,mouth='wavy',mw=.11)))))
    le=bl.obj('lettre',bl.mesh('lettre',lettre2_geo(.29,.36,1.)),c.ob['torso'],T(0,-.49,.27)@RZ(180)@RX(16)); vf=P.pts(Ws,'head',(0,-.2,.24)); froid(P,((18,'#a9c2ff',(-1.1,-1.5,1.7),.3),(55,'#7f9ef0',(1.2,2.0,2.7),.4),(27,'#ffc27e',(.8,-1.6,1.5),.25))); feuilles(14,lambda r,t: (2.6,r.uniform(-1.,1.4),r.uniform(.6,2.2)),lambda r,q,t: (r.uniform(-7,-4.5),r.uniform(-.6,.4),r.uniform(-.3,.6)),n,seed=6,size=(.04,.08),t0=tv-.1,t1=P.dur,life=(.8,1.2))
    P.camk([(0,lambda t: vf(t)+[.16,-1.70,-.02],lambda t: vf(t)+[0,0,-.02],40,2),(to-.05,lambda t: vf(t)+[.06,-1.45,.0],lambda t: vf(t)+[0,0,.02],39,0,'lin'),(to+.08,lambda t: vf(t)+[.02,-1.12,.02],lambda t: vf(t)+[0,0,.06],38,-2,'back'),(P.dur,lambda t: vf(t)+[.02,-1.06,.02],lambda t: vf(t)+[0,0,.06],38,-2)],foc=vf,fs=1.7,hand=.35); return P
# ------------------------------------------------------------------ s52 : les toits
def s52(X):
    """les toits : trois girouettes se retournent, dix Souffleurs surgissent sur les faîtes, devant la lune"""
    P=nuit(X,'noir',0,seed=2,pl=dict(rings=1,bunt=False,flames=False,candle=False),az=0); n=P.n; D=P.D; lune_mat(); c0=np.array([.0,-11.4,2.2]); el=math.radians(25.); lune(c0+np.array([0,math.cos(el),math.sin(el)])*230,62,c0); tg=.55; ts=1.15; tn=P.dur-.42; tf=ts+1.02
    [setattr(h,'hide_render',True) for h,x,y in D.mai if y>2.5 and abs(x)<13.5]; Y0=10.; FA={0:10.6,3:10.9,6:10.3}; R_=[(3,-9.4,.78),(0,-3.5,.82),(6,2.35,.79),(3,8.2,.83)]
    for k,xc,sz in R_: bl.obj('mais',D.hm[k],M=T(xc+1.97,Y0,-.05)@RZ(90)@S(1,1,sz))
    bl.obj('fondm',bl.mesh('fondm',box(24,.4,7.2,.02,1,'boisf')),M=T(-.4,Y0+1.2,3.6))
    def faite(x): return next((FA[k]*sz-.05 for k,xc,sz in R_ if abs(x-xc)<=2.95),8.4)
    q=Char('souf',souffleur); q.face(openL=0.,openR=0.); F_=[pose(sR=10,oR=9,eR=66,sL=8,oL=9,eL=12),pose(sR=6,oR=14,eR=20,sL=6,oL=14,eL=20,nz=6),pose(sR=14,oR=20,eR=60,sL=14,oL=20,eL=60,nx=8)]; mp=[bl.mesh('silh0',join([q.posed(F_[0]),polem().at(-.30,-.42,1.02)])),bl.mesh('silh1',q.posed(F_[1])),bl.mesh('silh2',q.posed(F_[2]))]; [setattr(o,'hide_render',True) for o in q.ob.values()]
    c=plume_allume(P,.5,.11,26.,vel=[np.array([-6.*ease(t,.2,.6),0,0]) for t in P.t]); Pc=suite(c,n,[(0,pose(y=-6.6,yaw=176,nx=-4,sR=6,oR=12,eR=24,sL=6,oL=12,eL=24)),(ts+.20,pose(y=-6.6,yaw=182,nx=-20,tx=-5,sR=12,oR=17,eR=34,sL=12,oL=17,eL=34),.4,'ez')],seed=3); anime(c,Pc,wind=lambda t,p: np.array([-9.,3+3*math.sin(t*5),2.+3*math.sin(t*7)]))
    mt,cq=girouette(); mm,cm=bl.mesh('mat',mt.sc(.92)),bl.mesh('coqp',cq.sc(.92)); r=random.Random(5)
    for j,(x,y0,tour) in enumerate(((-4.48,150,1),(.02,-160,-1),(4.45,40,1))):
        M_=T(x,Y0+.12,faite(x)-.30); bl.obj('mat',mm,M=M_); y1=-90+360*tour; bl.A.mats(bl.obj('coqp',cm),[M_@RZ(y0+5*fx.noise1(t*7,j)*(t<tg)+(y1-y0)*back(t,tg+.05*j,tg+.05*j+.42,1.2)+2.5*math.sin(t*23+j)*math.exp(-4*max(0,t-tg-.45))*(t>tg+.45)) for t in P.t])
    XS=[-6.75,-5.45,-3.55,-2.35,-1.05,1.15,2.45,3.50,5.45,6.80]
    for k,j in enumerate((4,5,3,6,2,7,1,8,0,9)):                                 # du centre vers les bords
        x=XS[j]; z=faite(x)-.32; t0=ts+.085*k; a=r.uniform(-9,9)-x*1.2; h=r.uniform(.98,1.10); o=bl.obj('silh',mp[(0,1,2,1,0,1,0,2,1,0)[j]]); y=Y0+.05
        bl.A.mats(o,[T(x,y,z-3.9*(1-back(t,t0,t0+.15,1.5)))@RZ(a)@RX(9*back(t,tf,tf+.16,2.))@S(h) for t in P.t]); bl.A.hide(o,[1. if t>=t0 else 0. for t in P.t]); f=bl.obj('lf',D.fm); s_=1 if j%2 else -1; ta=tf+.02*k
        bl.A.mats(f,[T(x+s_*.40*h,y-.55,z+1.62*h)@S(max(1e-3,2.1*back(t,ta,ta+.14,3.)*(1+.12*fx.noise1(t*13,k)))) for t in P.t]); bl.A.hide(f,[1. if t>=ta else 0. for t in P.t])
    feuilles(60,lambda r,t: (9.,r.uniform(-7,6),r.uniform(.2,8.)),lambda r,q,t: (r.uniform(-14,-9),r.uniform(-1,1),r.uniform(-.6,1.2)),n,seed=6,size=(.08,.16),t0=-.4,t1=P.dur,life=(1.,1.8)); froid(P,((420,'#8fb0ff',(-6,3.5,11.),1.2),(420,'#8fb0ff',(6,3.5,11.),1.2),(16,'#a9c2ff',(-1.4,-8.6,2.4),.4)))
    P.camk([(0,(.05,-8.5,1.62),(0,-3.,1.95),46,-4),(tg+.32,(.0,-9.7,1.9),(0,3,5.2),54,2),(ts+.80,(.0,-11.2,2.2),(0,Y0,8.7),60,0),(tn-.44,(.0,-11.3,2.25),(0,Y0,8.9),59,0,'lin'),(tn-.02,(.0,-8.6,3.4),(0,Y0,10.35),29,-3,'in')],foc=(0,8,8),fs=8.,secousses=tuple((ts+.085*k+.12,.4,.15) for k in range(10))+((tf+.05,.9,.3),),hand=.5); P.gf=lambda t: dict(fade=1-ease(t,tn,tn+.034)); return P

"""Le duel : Plume et sa lame-plume contre le Souffleur. Scène courte, sans texte, tout en mouvement."""
import sys; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
from combat import *
import montage
DM=[('f1',1.40),('f2',1.70),('f3',1.30),('f4',1.10),('f5',1.20),('f6',1.10),('f7',1.00),('g1',1.60),('g2',1.30),('f8',1.55),('f9',1.20),('h1',1.05),('h2',1.55)]
class XD:
    """un plan de la scène : nom, durée, début"""
    def __init__(s,nom): s.nom=nom; s.a=sum(d for n,d in DM[:[n for n,_ in DM].index(nom)]); s.dur=dict(DM)[nom]; s.b=s.a+s.dur
    def mots(s,*L): return []
MOON=(-33,138,97)
def arene(X,dur=None,spp=4,rings=2,lune_=True,eau=True,pre='noir',W=720,H=1280,pl={},w={},seuil=.42,mr=27,etoiles_=False,mp=MOON,cam=(0,0,1),vive=False,Re=15.):
    """la place, la nuit, après la pluie ; toutes les flammes sont éteintes : une seule lumière chaude, celle de l'arme"""
    P=Plan(X.nom,dur or X.dur,pre,W=W,H=H,spp=spp,**{**dict(stars=0. if not etoiles_ else 1.,amb=.40,se=1.15,hz=dict(dens=.0105,start=7,top=26,max=.88,col='#101d47',sun='#5a7bc8')),**w}); combat_mats(); pave_mouille(); vive or tout_eteint(); lune_mat('#fbeedd',1.20); P.D=D=place(**{**dict(rings=rings,lit=.5 if vive else 0.,flames=vive,sign=False,stand=False,bunt=True),**pl}); D.gf.hide_render=not vive; soleil_passe(D,-28,64)
    if lune_: P.lune=lune(mp,mr,cam)
    if eau: flaques(P,Re,seuil=seuil)
    return P
def lune_en(p,t,fov,roll,u,v,d=170.):
    """position de la lune pour qu'elle soit au point (u,v) de l'image avec cette caméra"""
    m=bl.look(np.asarray(p,float),np.asarray(t,float),roll); k=2*math.tan(math.radians(fov)/2); q=m[:3,:3]@nv([(u-.5)*k*9/16,(.5-v)*k,-1.]); return tuple(np.asarray(p,float)+q*d)
def contre(P,L):
    """contre-jours et appoints : (énergie ou fonction, couleur, position ou fonction, taille)"""
    from acte2 import froid; froid(P,L)
def plume_duel(P,bougie=True,plume_tete=False,nom='plume'):
    c=Char(nom,plume); P.pl=c
    if bougie: head_candle(c,bougie_retournee(),True,holderR=.058,h=.40); c.ex['hold'].hide_render=True      # le bougeoir est tombé quand Plume a retourné sa bougie (s34) : il ne revient qu'en s49
    if not plume_tete: c.ob['feather'].hide_render=True
    return c
COL=dict(tilt=.05,ba=17,brow=-.05,mouth='teeth',mo=.35,mw=.22,openL=.92,openR=.92,lid=.22,iris2='#ffd24a',sm=.1,feu=.85)
def regard(base=None,cles=(),clig=(),voix=None):
    """visage de combat : la flamme danse dans l'iris"""
    f=visage({**COL,**(base or {})},voix,clig,cles)
    def g(t): k=f(t); k['feuw']=round(math.sin(t*19)*.6+.4*math.sin(t*31+1),1); return k
    return g
VENT=lambda k=1.,d=(1.,.5,.35): (lambda t,q: np.array([d[0]*k*(13+7*math.sin(t*6+q[2]*2)),d[1]*k*(9+6*math.sin(t*5.1+1)),d[2]*k*(16+8*math.sin(t*7.1+q[0]*3))]))
# ------------------------------------------------------------------ f2 : la plume devient une lame
def f2(X):
    P=arene(X); n=P.n; c=plume_duel(P); H=.47; y0=1.2
    A=pose(y=y0,yaw=6,tx=-4,tz=-10,nx=-10,nz=-12,ny=-6,hz=-.03); B=pose(y=y0,yaw=6,tx=-12,tz=-34,nx=-2,nz=20,ny=5,hz=-.05); C=pose(y=y0,yaw=6,tx=20,tz=30,nx=-10,nz=-20,ny=3,hz=-.17); D_=pose(y=y0,yaw=6,tx=15,tz=25,nx=-9,nz=-17,ny=2,hz=-.145)
    Ps=suite(c,n,[(0,A),(.20,B,.20,'ez'),(H-.08,C,.13,'out'),(H+.12,D_,.50,'ez')],seed=3,vie=1.3)
    K=[(0,(-.56,-.20,.90),(-.12,-.10,1.)),(.17,(-.44,.20,.92),(.22,.62,.80),.21,'ez'),(H-.10,(-.40,-.34,.66),(-.62,-.72,.40),.07,'in'),(H-.03,(-.06,-.45,.30),(.62,-.75,-.12),.05,'lin'),(H+.02,(.12,-.34,.20),(.95,-.16,-.10),.05,'lin'),(H+.07,(.06,-.38,.24),(.63,-.22,.74),.26,'back'),(H+.45,(.08,-.39,.24),(.60,-.24,.77),.55,'ez')]
    Ax=arme(c,Ps,K,coudes=dict(R=(-.7,.5,-.6)))
    for i,p in enumerate(Ps): t=i/FPS; u=ease(t,H-.12,H+.05); p['sL']=lerp(28,-42,u); p['oL']=lerp(26,44,u); p['eL']=lerp(58,48,u); p['wL']=0; v=ease(t,H,H+.2); p['tx']+=1.*v*fx.noise1(t*8,1); p['z']+=.10*math.sin(math.pi*min(1,max(0,(t-(H-.17))/.17)))
    pieds(c,Ps,dict(R=appuis([(0,-.17,y0+.02),(H-.02,-.40,y0+.20)],.16,.10),L=appuis([(0,.15,y0-.02),(H+.02,.30,y0-.24)],.17,.13)))
    Ws=anime(c,Ps,VENT(1.1)); P.face(c,regard(dict(mouth='line',mw=.14,sm=-.15,openL=1.02,openR=1.02,lid=.12),((.18,dict(mouth='teeth',mo=.4,mw=.22)),(H-.10,dict(mouth='open',mo=1.,mw=.29,openL=1.10,openR=1.10)),(H+.55,dict(mouth='teeth',mo=.35,mw=.23,openL=.90,openR=.90,lid=.25)))))
    tl=[lerp(.16,1.,elast(t,.13,.40)) if t>.13 else .16 for t in P.t]; Mb=matrices_arme(Ws,Ax,lambda t: np.array([1,0,0.])*(1-ease(t,H,H+.15))+np.array([-.8,-.1,.6])*ease(t,H,H+.15),taille=tl); S_=Suivi(Mb); o=bl.obj('lame',bl.mesh('lame',lame_plume())); bl.A.mats(o,Mb)
    # caméra : au ras des pavés, elle recule d'un coup avec la lame puis tourne lentement
    hd=P.pts(Ws,'head',(0,-.1,.15),3.)
    P.camk([(0,(-.75,-1.25,.62),lambda t: hd(t)+[-.12,0,.10],40,-7),(H-.10,(-.62,-1.05,.50),lambda t: hd(t)+[-.10,0,.12],38,-9,'ez'),(H+.18,(.62,-2.75,.30),lambda t: hd(t)*[.4,1,1]+[.20,0,.10],52,7,'out'),(P.dur,(1.25,-2.50,.36),lambda t: hd(t)*[.4,1,1]+[.20,0,.12],49,4,'ez')],foc=lambda t: hd(t)+[0,-.15,0],fs=2.0,secousses=[(H,2.6,.5)],hand=.45)
    pt,no=points_lame(); fk=lambda t: ease(t,.10,.22)*(1+.35*math.exp(-((t-H)/.12)**2)); langues(P,S_,pt,no,'lgA',fk,seed=1); langues(P,S_,pt[::2],no[::2],'lgB',fk,vie=.32,l=(.030,.070),up=1.8,turb=.8,seed=2,mat='feuL2'); sillage(P,S_,.10,1.36,'sil',.11,fin=lambda t: ease(t,.18,.24))
    onde_t=H+.0; G=[]
    for t in P.t:
        k=(t-onde_t)/.55; G.append(fx.onde(.25+6.5*eout(k,0,1,2),.0,.62*(1-k)+.02,'feuR2',(0,y0,0),a=(1-k)**.7) if 0<=k<1 else None)
    fx.par_image('onde',G); fx.mat_time(('feuR','feuR2','feuL','feuL2','barbeF'),n)
    etincelles(P,H,(.2,.15,.10),120,(.5,-.2,.6),.9,(3,9),seed=1); etincelles(P,H,(.1,.6,.03),70,(0,0,1),1.,(2,6),mat='goutte',r=.0045,seed=2,nom='go',long=.012)
    fx.braises(260,lambda r,t: (r.uniform(-2.6,2.6),r.uniform(-1.2,3.4),r.uniform(0,2.8)),lambda r,q,t: (r.uniform(-.5,1.2),r.uniform(-.4,.6),r.uniform(.6,2.6)),n,seed=3,size=(.004,.012),t0=H)
    lum_arme(P,S_,84,k=lambda t: ease(t,.08,.24)*(1+1.1*math.exp(-((t-H)/.09)**2)))
    contre(P,((150,'#6f95ff',(-2.6,4.2,2.8),.5),(110,'#7fa4ff',(2.7,3.8,2.2),.5),(9,'#5f7fe0',(.6,-2.2,1.6),.6)))
    finition(P,dict(),chocs=[(H,(0,y0,.05),.8)],rais=(lambda t: S_.pt(t,(0,0,.75)),lambda t: .13*ease(t,.12,.3)+.12*math.exp(-((t-H)/.12)**2),2.2))
    return P
# ------------------------------------------------------------------ pièces communes du duel
def lame_objet(P,Mb,fk=lambda t: 1.,e=84,k=None,sil=(.10,1.36),fin=None,dur=.11,z=(1.,1.),halo=True,seed=1):
    """la lame, ses flammes, sa traînée et sa lumière"""
    S_=Suivi(Mb); o=bl.obj('lame',bl.mesh('lame',lame_plume())); bl.A.mats(o,Mb); pt,no=points_lame(); langues(P,S_,pt,no,'lgA',fk,vie=.20*z[0],l=(.045*z[1],.105*z[1]),seed=seed); langues(P,S_,pt[::2],no[::2],'lgB',fk,vie=.32*z[0],l=(.030*z[1],.070*z[1]),up=1.8,turb=.8,seed=seed+1,mat='feuL2')
    if sil: sillage(P,S_,sil[0],sil[1],'sil',dur,fin=fin)
    fx.mat_time(('feuR','feuR2','feuL','feuL2','barbeF'),P.n); lum_arme(P,S_,e,k=k or fk); return S_
def coup(P,t0,pt,force=1.,axe=(0,0,1),seed=0,v=(3,12),star=True):
    """un choc d'armes : étincelles, étoile, anneau, éclair de lumière ; renvoie l'événement pour la finition"""
    pt=np.asarray(pt,float); etincelles(P,t0,pt,int(120*force),axe,.95,(v[0],v[1]*force),seed=seed); etincelles(P,t0,pt,int(40*force),axe,.9,(2,8*force),mat='etincB',seed=seed+50,nom='eb')
    if star: eclat_etoile(P,t0,pt,min(.80,.50*force),seed=seed)
    anneau(P,t0,pt,1.0*force,.20,'feuR2',seed=seed,a=.75); i=min(P.n-1,int(round(t0*FPS))); l=bl.light('POINT','fl%d'%seed,0,hx('#ffd9a0'),T(*(pt+nv(P.camM[i][:3,3]-pt)*.30)),shadow_soft_size=.15); fx.lumiere(l,[0. if t<t0-2e-3 else 170*min(1.4,force)*math.exp(-(t-t0)/.060) for t in P.t]); return (t0,pt,force)
YS=dict(openL=.60,openR=.60,lid=.42,irisc='#3f7ff0',iris2='#e6f6ff',white='#cfe4ff',ba=13,brow=-.05,mouth='line',mw=.10,my=-.52,blush=.7,lash=1.)
def souf_duel(P,niv=.5,part='tout',e=16.):
    """le Souffleur et son éteignoir de guerre"""
    from acte2 import le_souffleur
    s,_=le_souffleur(P,niv,perche=False,e=e); return s,bl.obj('hampe',bl.mesh('halle_'+part,hallebarde(part)))
def vs(base=None,cles=()): return visage({**YS,**(base or {})},None,(),cles)
def vent_bleu(P,axe,R,t0,t1,k=1.,tours=2.2,nr=6,W=.42,seed=0,vit=1.8,mask=None):
    """le souffle visible du Souffleur, en spirale"""
    G=[]
    for i,t in enumerate(P.t):
        if not(t0<=t<=t1): G.append(None); continue
        a=ease(t,t0,t0+.14)*(1-ease(t,t1-.18,t1))*k; w=2*math.pi*vit*(t-t0); A=axe(t) if callable(axe) else axe; al=lambda u,a=a: float(ss(0,.14,u)*(1-ss(.72,1,u))*a); mk=mask(i) if mask else None; G.append(join([fx.vortex(A,R,tours,nr,W,'soufR',90,w,al,seed=seed,mask=mk,jit=.35),fx.vortex(A,[r*1.35 for r in R],tours*.8,max(3,nr-2),W*1.5,'soufD',90,w*.8+1,al,seed=seed+1,mask=mk,jit=.35)]))
    fx.par_image('vb%d'%seed,G); fx.mat_time(('soufR','soufD'),P.n)
# ------------------------------------------------------------------ f1 : l'étincelle, les yeux s'ouvrent
def f1(X):
    P=arene(X,rings=1); n=P.n; c=plume_duel(P,plume_tete=True); y0=1.2; I,O,V=.44,.62,1.00
    A=pose(y=y0,yaw=8,tx=7,nx=17,nz=7,ny=3,hz=-.02); B=pose(y=y0,yaw=8,tx=-2,nx=-4,nz=-4,ny=-2); C=pose(y=y0,yaw=8,tx=-4,nx=-13,nz=-13,ny=-4,sR=150,oR=30,eR=20)
    Ps=suite(c,n,[(0,A),(.20,pose(y=y0,yaw=8,tx=9,nx=20,nz=8,ny=3,hz=-.03),.24,'ez'),(O-.08,B,.20,'back'),(V-.04,C,.34,'ez')],seed=2,vie=.7)
    Ws=anime(c,Ps,lambda t,q: np.array([3+9*ease(t,I,I+.2),4+3*math.sin(t*5),2+26*ease(t,I,I+.15)*(1-.5*ease(t,.9,1.3))+6*math.sin(t*9+q[0]*4)]),etoffe=1.8)
    P.face(c,regard(dict(openL=0,openR=0,feu=0,mouth='line',mw=.12,sm=-.12,ba=3,brow=0,lid=0),((O-.03,dict(openL=1.16,openR=1.16,feu=.95,ba=8,brow=.05)),(O+.15,dict(openL=.93,openR=.93,lid=.18,ba=16,brow=-.05,mouth='line',mw=.17,sm=.25)),(V+.02,dict(gx=-.35,gy=.55,openL=1.0,openR=1.0)))))
    c.lueur([.30*ease(t,O-.03,O+.06)+.5*math.exp(-((t-O-.04)/.07)**2) for t in P.t])
    # la plume blanche prend feu, puis s'envole
    F0=[w['feather']@RY(8)@RX(10)@S(.225) for w in Ws]; iv=int(V*FPS); Mb=[]
    for i,t in enumerate(P.t):
        m=F0[i].copy(); u=max(0,t-V)
        if u>0: m=F0[iv].copy(); q=m[:3,3]+np.array([-.75*u,-.45*u,.55*u+3.2*u*u]); m=T(*q)@RY(-140*u)@T(*-F0[iv][:3,3])@F0[iv]; m[:3,:3]*=1+1.2*u
        Mb.append(m)
    bl.A.hide(c.ob['feather'],[1. if t<I+.10 else 0. for t in P.t]); fk=lambda t: ease(t,I,I+.16)*(1+.8*math.exp(-((t-I-.12)/.08)**2))
    hd=P.pts(Ws,'head',(0,-.23,.24),4.); S0=Suivi(np.array(Mb)); pl=lambda t: S0.pt(t,(0,0,.7))
    P.camk([(0,(.56,-.72,1.00),lambda t: hd(t)+[.02,0,.03],31,-5),(O-.10,(.42,-.42,1.05),lambda t: hd(t)+[.02,0,.03],29,-4,'ez'),(O+.06,(.26,-.10,1.12),lambda t: hd(t)+[.01,0,.03],25,3,'out'),(V,(.24,-.14,1.10),lambda t: hd(t)+[0,0,.06],26,3,'ez'),(P.dur,(.30,-.52,.92),lambda t: hd(t)*.5+pl(t)*.5+[0,0,.05],36,6,'in')],foc=lambda t: hd(t),fs=2.6,secousses=[(O-.02,1.0,.35)],hand=.35)
    o=bl.obj('lame',bl.mesh('lame',lame_plume())); bl.A.mats(o,[m if t>=I else m@S(1e-3) for m,t in zip(Mb,P.t)]); pt,no=points_lame(); langues(P,S0,pt,no,'lgA',fk,vie=.17,l=(.040,.085),up=.9,out=.20,turb=.30,seed=1); langues(P,S0,pt[::2],no[::2],'lgB',fk,vie=.26,l=(.030,.060),up=1.4,out=.2,turb=.5,seed=2,mat='feuL2'); fx.mat_time(('feuL','feuL2','barbeF'),n); lum_arme(P,S0,13.,zs=(.6,),r=.05,k=lambda t: fk(t)*(1+.5*ease(t,V,V+.3)),vers=.10)
    etincelles(P,I+.02,hd(I)+[.04,.10,.40],46,(0,-.2,1),.95,(.8,3.2),(.3,.8),r=.0026,grav=3.,seed=1,etale=.05); fx.braises(150,lambda r,t: (r.uniform(-.7,.7),r.uniform(.2,1.8),r.uniform(1.0,2.1)),lambda r,q,t: (r.uniform(-.1,.5),r.uniform(-.2,.2),r.uniform(.3,1.1)),n,seed=3,size=(.0015,.0045),t0=-.4)
    contre(P,((lambda t: 150-90*ease(t,I,I+.12),'#6f95ff',(-1.3,2.9,2.3),.4),(lambda t: 130-80*ease(t,I,I+.12),'#7fa4ff',(1.5,2.7,1.9),.4),(lambda t: 11-7*ease(t,I,I+.12),'#7f9cf0',(.8,-1.0,1.6),.5),(lambda t: 1.5*(1-ease(t,I,I+.1))*(1+.25*fx.noise1(t*11,8)),'#ff8a3c',lambda t: hd(t)+[-.30,-.30,-.20],.08),(lambda t: 7.5*fk(t)*(1+.15*fx.noise1(t*14,3)),'#ff9a48',lambda t: hd(t)+[-.22,-.55,.42],.14),(lambda t: 1.4,'#ffb45e',lambda t: hd(t)+[0,.30,.62],.05)))
    finition(P,dict(exp=1.2,bl=.09),rais=(pl,lambda t: .10*fk(t),2.2)); return P
# ------------------------------------------------------------------ f3 : le Souffleur ouvre les yeux
def f3(X):
    P=arene(X); n=P.n; s,h=souf_duel(P,.6); y0=5.5; H=.50; Z=.86
    A=pose(y=y0,yaw=-6,tx=4,tz=16,nx=6,nz=-8); B=pose(y=y0,yaw=-6,tx=-3,tz=-12,nx=8,nz=6); C=pose(y=y0,yaw=-4,tx=2,tz=-4,nx=9,nz=2); Ps=suite(s,n,[(0,A),(.04,B,.40,'ez'),(H-.04,C,.20,'back')],seed=1,vie=.7)
    K=[(0,(-.08,-.60,.42),(.0,-.12,1.))]; m=7; tt=[.0+.42*(j/m)**.88 for j in range(m+1)]
    for j in range(m): a=math.radians(90*(j+1)); K.append((tt[j],(-.08+.05*math.sin(a),-.62,.42),(math.sin(a),-.12,math.cos(a)),tt[j+1]-tt[j],'lin'))
    K+=[(.42,(-.40,-.40,.42),(-.10,-.03,1.),.06,'out'),(.46,(-.44,-.42,.115),(-.04,-.02,1.),H-.46,'in')]
    Ax,Mb=tenue(s,Ps,K,None,dict(R=(-.6,.2,-.8)),(1,0,0),auto=False)
    for i,p in enumerate(Ps): u=ease(P.t[i],.05,.40); p['sL']=lerp(38,8,u); p['oL']=lerp(40,22,u); p['eL']=lerp(50,30,u)
    Ws=anime(s,Ps,etoffe=1.6); Mb=matrices_arme(Ws,Ax,(1,0,0),auto=False); bl.A.mats(h,Mb); S_=Suivi(Mb)
    P.face(s,vs(dict(openL=0.,openR=0.,mouth='line',mw=.08),((Z-.03,dict(openL=.84,openR=.84,lid=.10,ba=6)),(Z+.14,dict(openL=.58,openR=.58,lid=.42,ba=14,mouth='line',mw=.13,sm=.35))))); s.lueur([2.6*ease(t,Z-.02,Z+.05)+3.*math.exp(-((t-Z-.03)/.06)**2) for t in P.t])
    hd=P.pts(Ws,'head',(0,-.17,.24),4.); P.camk([(0,(-1.05,2.05,.30),(-.05,y0,1.75),50,-8),(H,(-.55,1.75,.26),(-.02,y0,1.82),50,-3,'ez'),(Z-.10,(-.40,2.00,.42),lambda t: hd(t)*.5+np.array([0,y0,1.9])*.5,42,-2,'ez'),(Z+.05,(.14,3.85,1.98),lambda t: hd(t)+[0,0,.05],27,4,'in'),(P.dur,(.10,3.98,2.00),lambda t: hd(t)+[0,0,.06],25,2,'ez')],foc=lambda t: hd(t),fs=2.4,secousses=[(H,2.2,.4),(Z+.04,1.,.3)],hand=.4)
    sillage(P,S_,.55,1.60,'silS',.07,'sillB',3.,8.,k=.62,fin=lambda t: 1-ease(t,.42,.48)); fx.mat_time(('sillB',),n); vent_bleu(P,[(0,y0,-.1),(.05,y0,1.0),(-.05,y0,2.2),(.1,y0+.1,3.9)],[1.75,1.55,1.65,2.3],0.,P.dur+.3,.52,tours=1.7,nr=4,W=.17,seed=4,mask=lambda i: fx.degage(P.camM[i][:3,3],(0,y0,1.9),.75,1.15))
    bt=np.array([Mb[int(H*FPS)][0,3],Mb[int(H*FPS)][1,3],.05]); etincelles(P,H,bt,60,(0,0,1),1.,(1.5,5),mat='goutte',r=.0045,seed=2,nom='go',long=.012); etincelles(P,H,bt,44,(0,-.4,1),.95,(2,7),mat='etincB',seed=3)
    G=[]
    for i,t in enumerate(P.t): k=(t-H)/.5; r_=.2+6*eout(k,0,1,2); G.append(fx.onde(r_,.0,.55*(1-k)+.02,'soufR',(bt[0],bt[1],0),a=(1-k)**.7) if 0<=k<1 and abs(r_-np.linalg.norm(P.camM[i][:2,3]-np.asarray(bt[:2],float)))>.32 else None)      # rien quand l'onde traverse la caméra (voile bleu d'une image)
    fx.par_image('ondeB',G); fx.mat_time(('soufR','soufD','eau'),n); feuilles_(P,n,y0)
    contre(P,((230,'#7fa4ff',(-2.4,8.2,4.2),.5),(200,'#8fb2ff',(2.6,7.8,3.6),.5),(lambda t: 34*(1+.22*fx.noise1(t*12,2)),'#ff9440',(-.9,2.9,.8),.25),(lambda t: 26*ease(t,Z-.05,Z+.05),'#bcd8ff',lambda t: hd(t)+[.35,-.9,-.35],.3)))
    finition(P,dict(exp=1.12),chocs=[(H,(bt[0],bt[1],.05),.7,(.72,.84,1.))]); return P
def feuilles_(P,n,y0):
    from props import feuilles
    feuilles(26,lambda r,t: (r.uniform(-2.2,2.2),y0+r.uniform(-1.8,1.6),r.uniform(.05,2.6)),lambda r,q,t: (-(q[1]-y0)*2.6,q[0]*2.6,r.uniform(.3,1.6)),n,seed=4,size=(.05,.10),t0=-.4,t1=P.dur,life=(.8,1.5))
BG=dict(f=15.,z=.65)                                                             # bougie flottante plus nerveuse pendant les coups
# ------------------------------------------------------------------ f4 : la charge, droit sur nous
def face_a(yaw,tz,cible): return cible-yaw-tz                                    # angle du cou pour que le visage reste tourné vers nous
def f4(X):
    P=arene(X); n=P.n; c=plume_duel(P); H=.30; A0=np.array([-.70,3.4]); B0=np.array([-.05,-3.05]); d=(B0-A0)/np.linalg.norm(B0-A0); L=np.linalg.norm(B0-A0); yw=math.degrees(math.atan2(d[0],-d[1])); sd=np.array([-d[1],d[0]]); run=lambda t: L*(max(0,t-H)/(P.dur-H))**1.18
    A=pose(tx=20,tz=-10,nx=-14,nz=2,hz=-.10,sL=20,oL=24,eL=60); B=pose(tx=42,tz=-34,nx=-34,nz=26,hz=-.21,sL=48,oL=26,eL=78); C=pose(tx=30,tz=-26,nx=-24,nz=20,hz=-.07,sL=-34,oL=30,eL=50); D_=pose(tx=18,tz=-44,nx=-14,nz=34,hz=-.08,sL=40,oL=34,eL=70)
    Ps=suite(c,n,[(0,A),(.02,B,.24,'ez'),(H-.02,C,.10,'out'),(P.dur-.24,D_,.20,'ez')],seed=5,vie=.8)
    for i,p in enumerate(Ps): t=P.t[i]; q=A0+d*(run(t)-.12*ease(t,.02,.2)); p['x'],p['y']=q; p['yaw']=yw
    K=[(0,(-.46,-.05,.16),(-.80,.42,-.40)),(.02,(-.50,.12,.12),(-.72,.56,-.44),.24,'ez'),(H,(-.52,.02,.12),(-.80,.42,-.52),.10,'out'),(P.dur-.24,(-.52,.16,.60),(-.86,.40,.30),.20,'in')]
    Ax,_=tenue(c,Ps,K,None,dict(R=(-.7,.5,-.5))); q0=A0-d*.12; pieds(c,Ps,dict(R=appuis([(0,*(q0-sd*.20-d*.22))]),L=appuis([(0,*(q0+sd*.19+d*.20))]))); course(Ps,H+.01,P.dur+.3,1.25); pointe_sol(c,Ps,Ax,lambda t: 1-ease(t,P.dur-.30,P.dur-.18))
    Ws=anime(c,Ps,**BG,wind=lambda t,q: np.array([*(-d*30*ease(t,H,H+.25)),6+9*math.sin(t*11+q[2]*3)])); Mb=matrices_arme(Ws,Ax,(0,.2,1)); P.face(c,regard(dict(mouth='teeth',mo=.35,mw=.22),((H-.04,dict(mouth='open',mo=.95,mw=.28,openL=1.02,openR=1.02)),)))
    hd=P.pts(Ws,'head',(0,-.1,.18),6.); ca=lambda t: np.array([lerp(.55,.42,ease(t,H,P.dur)),-4.3-.45*ease(t,H+.3,P.dur),lerp(.30,.52,ease(t,H,P.dur))])
    P.camera(lambda t: dict(p=ca(t),t=hd(t)+np.array([lerp(-.36,-.20,ease(t,H,P.dur)),0,lerp(-.46,-.16,ease(t,H,P.dur))]),fov=min(60,2*math.degrees(math.atan(1.9/(2*np.linalg.norm(hd(t)-ca(t))*(.60+.05*ease(t,H-.02,H+.12)+.85*max(0,(t-H-.12)/(P.dur-H-.12))**2.2))))),roll=lerp(-5,11,ease(t,H-.1,P.dur)),foc=np.linalg.norm(hd(t)-ca(t)),fs=2.2),shake=lambda t: sh(t,H,2.6,.4)+.4*ease(t,H,H+.1)*np.array([fx.noise1(t*24,1),fx.noise1(t*22,2),fx.noise1(t*20,3)]),hand=.35)
    S_=lame_objet(P,Mb,e=46,sil=(.2,1.36),dur=.10,z=(1.15,1.)); tt=np.linspace(0,P.dur-.02,90); tip=np.array([S_.pt(t,(0,0,1.36)) for t in tt]); k=(tip[:,2]<.30)&(tt>.10); print('   pointe au sol : %d instants sur 90, z de %.2f à %.2f'%(k.sum(),tip[:,2].min(),tip[:,2].max()),np.round(tip[::9,2],2).tolist())
    if k.sum()>6: sillon(P,tip[k][:,:2],tt[k],.17)
    fd=lambda t: np.array([*S_.pt(t,(0,0,1.28))[:2],.05])
    for j,t0 in enumerate(np.arange(.12,P.dur-.18,.085)): etincelles(P,t0,fd(t0),34,(*(-d*.8),.75),.55,(2.5,8),(.18,.5),seed=20+j,nom='tr')
    p0=np.array([*A0,.06]); pierres(P,H,p0,14,(2.,5.),.8,(.05,.13),seed=1,axe=(*(-d*.6),1.)); etincelles(P,H,p0,90,(*(-d*.5),1.),1.,(2,7),mat='goutte',r=.0045,seed=2,nom='go',long=.012); bouffees(9,lambda r,t: (A0[0]+r.uniform(-.3,.3),A0[1]+r.uniform(-.2,.4),.15),lambda r,q,t: (r.uniform(-1.5,1.5),r.uniform(.2,2.),r.uniform(.2,1.)),n,mat='brume',seed=5,size=(.25,.5),grow=1.8,life=(.5,.8),t0=H,t1=H+.05)
    G=[]
    for t in P.t: k_=(t-H)/.4; G.append(fx.onde(.2+4*eout(k_,0,1,2),.0,.5*(1-k_)+.02,'feuR2',(*A0,0),a=(1-k_)**.7) if 0<=k_<1 else None)
    fx.par_image('onde',G); contre(P,((260,'#6f95ff',(-3.2,8.8,3.8),.6),(200,'#7fa4ff',(3.6,6.6,3.2),.6),(lambda t: 34*(1+.14*fx.noise1(t*13,5)),'#ff9a48',lambda t: hd(t)+[-.55,-1.15,-.25],.25)))
    finition(P,dict(),chocs=[(H,p0,.75)],rais=(lambda t: S_.pt(t,(0,0,.8)),.10,2.2),traits=[(H+.04,P.dur+.1,.26,dict(c=lambda t: hd(t),r0=.46,n=72,col=(.74,.84,1.)))]); return P
# ------------------------------------------------------------------ f5 : premier échange
def f5(X):
    P=arene(X); n=P.n; c=plume_duel(P); s,h=souf_duel(P,.5); H1,H2=.30,.78; Y=62
    q=lambda tz,f=40,**k: pose(yaw=Y,tz=tz,nz=face_a(Y,tz,f),**k)
    Ps=suite(c,n,[(0,q(-38,tx=24,nx=-14,hz=-.09,sL=40,oL=20,eL=60)),(H1-.11,q(26,tx=17,nx=-16,hz=-.11,sL=-30,oL=40,eL=40),.11,'in'),(H1+.10,q(44,tx=20,nx=-16,hz=-.16,sL=-44,oL=44,eL=44),.18,'out'),(H2-.13,q(-18,tx=2,nx=-18,hz=-.05,sL=30,oL=34,eL=40),.13,'in'),(H2+.10,q(-34,tx=-9,nx=-18,hz=-.03,sL=44,oL=36,eL=44),.26,'out')],seed=3,vie=.8)
    XP=[(0,(-3.9,-.25,0)),(.0,(-.78,0,0),H1-.01,'lin'),(H1+.10,(-.62,0,0),.20,'out'),(H2-.18,(-.30,0,0),.17,'ez'),(H2+.10,(-.18,0,0),.3,'out')]
    for i,p in enumerate(Ps): p['x'],p['y'],p['z']=cles(P.t[i],XP)
    KP=[(0,(-.50,.20,.40),(-.50,.84,.14)),(H1-.13,(-.46,-.22,.42),(-.92,-.25,.10),.07,'in'),(H1-.06,(-.08,-.48,.44),(-.10,-.97,.22),.06,'lin'),(H1+.10,(.26,-.34,.34),(.88,-.45,.0),.12,'out'),(H1+.20,(-.20,-.42,.24),(-.42,-.62,-.66),.18,'ez'),(H2-.13,(-.16,-.44,.22),(-.22,-.80,-.56),.07,'in'),(H2-.06,(.0,-.48,.52),(.05,-.90,.42),.06,'lin'),(H2+.10,(-.44,-.20,.78),(-.50,-.05,.86),.17,'out')]
    AP,MP=tenue(c,Ps,KP,None,dict(R=(-.7,.5,-.5)),(0,0,1))
    pieds(c,Ps,dict(R=appuis([(0,-1.05,.20),(H2-.05,-.60,.22)]),L=appuis([(0,-.52,-.17),(H2+.02,-.05,-.20)]))); course(Ps,-.2,H1-.02,1.25)
    r=lambda tz,f=-38,**k: pose(yaw=-60,tz=tz,nz=face_a(-60,tz,f),**k)
    Qs=suite(s,n,[(0,r(12,tx=4,nx=20)),(H1-.16,r(-4,tx=12,nx=22,hz=-.08),.15,'out'),(H1+.10,r(6,tx=2,nx=22,hz=-.05),.25,'ez'),(H2-.15,r(-6,tx=14,nx=20,hz=-.10),.14,'ez'),(H2+.10,r(22,tx=-12,nx=26,hz=0.),.24,'out')],seed=7,vie=.6)
    XS=[(0,(1.02,.05)),(H1+.10,(1.18,.08),.30,'out'),(H2+.10,(1.38,.10),.32,'out')]
    for i,p in enumerate(Qs): p['x'],p['y']=cles(P.t[i],XS)
    KS=[(0,(-.12,-.50,.36),(-.55,-.30,.78)),(H1-.16,(-.14,-.60,.10),(.10,-.12,1.),.14,'out'),(H1+.10,(-.10,-.50,.20),(.22,-.02,1.),.25,'ez'),(H2-.15,(-.14,-.60,.10),(-.10,-.16,1.),.13,'ez'),(H2+.10,(-.02,-.44,.60),(.50,.34,.80),.22,'out')]
    mk=lambda Q,dec: tenue(s,Q,KS,.46,dict(R=(-.8,.3,-.6),L=(.8,.3,-.4)),(-1,0,0),dec,auto=False)[1]; MS,pt=croise(MP,Qs,mk,(H1,H2),dit='f5'); AS=np.array([nv(np.linalg.inv(s.world(q_)['torso'][:3,:3])@m[:3,2]) for q_,m in zip(Qs,MS)])
    Ws=anime(c,Ps,**BG,wind=VENT(1.3,(-1.6,.5,.3))); Wt=anime(s,Qs,etoffe=1.4); Mb=matrices_arme(Ws,AP,(0,0,1)); Mh=matrices_arme(Wt,AS,(-1,0,0),auto=False); bl.A.mats(h,Mh)
    P.face(c,regard(dict(mouth='open',mo=.95,mw=.28),((H1+.02,dict(mouth='teeth',mo=.4,mw=.24)),(H2-.12,dict(mouth='open',mo=1.,mw=.29)),(H2+.12,dict(mouth='teeth',mo=.35,mw=.23))))); P.face(s,vs(None,((H1-.02,dict(openL=.85,openR=.85,lid=.15,mouth='o',mo=.2)),(H1+.22,dict(openL=.55,openR=.55,lid=.42,mouth='line')),(H2,dict(openL=1.05,openR=1.05,lid=0.,ba=-6,mouth='o',mo=.5))))); s.lueur([1.6]*n)
    hd=P.pts(Ws,'head',(0,-.1,.18),5.)
    P.camk([(0,(-1.1,-5.0,.60),(-.55,0,1.55),49,-8),(H1-.03,(-.8,-5.2,.62),(.0,0,1.50),47,-3,'ez'),(H1+.05,(-.75,-4.6,.60),(-.02,0,1.45),47,5,'out'),(H2-.05,(.0,-5.0,.56),(.12,0,1.55),48,2,'ez'),(H2+.05,(.10,-4.4,.52),(.20,0,1.60),49,-7,'out'),(P.dur,(.45,-5.0,.52),(.52,0,1.65),51,-4,'ez')],foc=lambda t: np.array(pt[0])*(1-ease(t,.35,.6))+np.array(pt[1])*ease(t,.35,.6)+[0,-.2,0],fs=2.6,secousses=[(H1,3.0,.36),(H2,3.2,.36)],hand=.5)
    S_=lame_objet(P,Mb,e=86,sil=(.15,1.36)); Sh=Suivi(Mh); sillage(P,Sh,.4,1.6,'silS',.08,'sillB',4.,9.,k=.7); fx.mat_time(('sillB',),n)
    E=[coup(P,H1,pt[0],1.,(-.4,-.5,.6),1),coup(P,H2,pt[1],1.15,(.2,-.4,1),2)]
    contre(P,((240,'#6f95ff',(-2.8,4.4,3.4),.6),(230,'#7fa4ff',(3.4,4.2,3.6),.6),(30,'#7fa4ff',(3.0,-2.0,2.8),.5),(lambda t: 30*(1+.14*fx.noise1(t*13,5)),'#ff9a48',lambda t: hd(t)+[.55,-1.05,-.10],.22)))
    fx.braises(200,lambda r,t: (r.uniform(-2.8,2.8),r.uniform(-1.5,3),r.uniform(0,2.8)),lambda r,q_,t: (r.uniform(.2,2.2),r.uniform(-.4,.6),r.uniform(.4,2.2)),n,seed=3,size=(.003,.010))
    finition(P,dict(),chocs=E,rais=(lambda t: S_.pt(t,(0,0,.8)),.11,2.2),traits=[(0.,H1+.02,.30,dict(c=(.5,.5),r0=.30,n=70,mode='par',ang=3.,col=(.74,.84,1.)))]); return P
# ------------------------------------------------------------------ f6 : la hampe balaie le sol, il passe au-dessus en salto
def f6(X):
    P=arene(X); n=P.n; c=plume_duel(P); s,h=souf_duel(P,.5); T0,T1=.24,.86; Y=60
    A=pose(yaw=Y,tz=-16,nz=face_a(Y,-16,34),tx=10,nx=-14,hz=-.05,sL=-20,oL=40,eL=50); B=pose(yaw=Y,tz=-10,nz=face_a(Y,-10,34),tx=34,nx=-30,hz=-.24,sL=-50,oL=36,eL=30); C=pose(yaw=Y,tz=0,nz=-10,tx=34,nx=12,hz=0.,sL=70,oL=30,eL=95); D_=pose(yaw=Y,tz=-18,nz=face_a(Y,-18,34),tx=28,nx=-22,hz=-.25,sL=-40,oL=50,eL=40)
    Ps=suite(c,n,[(0,A),(.03,B,.17,'ez'),(T0-.01,C,.16,'out'),(T1-.14,D_,.17,'ez')],seed=3,vie=.6); u=lambda t: min(1,max(0,(t-T0)/(T1-T0)))
    K=[(0,(-.42,-.30,.74),(-.50,.10,.86)),(.04,(-.46,.0,.30),(-.70,.62,-.30),.16,'ez'),(T0-.03,(-.50,-.18,.40),(-.25,.62,.72),.14,'out'),(T1-.16,(-.46,-.22,.36),(-.86,-.30,.20),.18,'ez')]
    Ax,_=tenue(c,Ps,K,None,dict(R=(-.8,.4,-.4))); x=lambda t: -.95+.42*ease(t,T0,T1)
    for i,p in enumerate(Ps): t=P.t[i]; w=u(t); p['x']=x(t); p['y']=-.05; p['z']=4*1.12*w*(1-w); p['pitch']=360*(w*w*(3-2*w)*.75+w*.25) if 0<w<1 else 0.; pivot(p,.74)
    pieds(c,Ps,dict(R=appuis([(0,-1.18,.14),(T0+.02,-1.18,.14),(T1-.05,-.72,.17,.05)]),L=appuis([(0,-.70,-.20),(T1-.05,-.28,-.22,.05)])),air=lambda t: ease(t,T0,T0+.07)*(1-ease(t,T1-.09,T1)),repli=dict(R=(-.03,-.20,-.24),L=(.03,-.16,-.27)))
    G=lambda yaw,tx=14,nx=10,**k: pose(yaw=yaw,tx=tx,nx=nx,**k); Qs=suite(s,n,[(0,G(-60,4,22,tz=10,nz=6,hz=0.)),(.02,G(-60,18,20,tz=34,nz=-8,hz=-.12),.18,'ez'),(.24,G(-60,20,8,tz=0,nz=0,hz=-.16),.14,'in'),(.72,G(-60,6,24,tz=8,nz=8,hz=-.04),.24,'ez')],seed=7,vie=.5)
    for i,p in enumerate(Qs): t=P.t[i]; p['x'],p['y']=1.00+.12*ease(t,.2,.7),.12; p['yaw']=-60-344*mode(t,.21,.50,'ez')
    KS=[(0,(-.12,-.50,.40),(-.10,-.30,.95)),(.02,(.16,-.52,.34),(.62,-.52,.58),.10,'ez'),(.10,(.10,-.58,.14),(.60,-.62,-.50),.11,'ez'),(.21,(-.04,-.64,.10),(.05,-.68,-.73),.09,'in'),(.58,(-.12,-.52,.30),(.30,-.36,.88),.24,'ez')]
    AS,_=tenue(s,Qs,KS,-.42,dict(R=(-.8,.3,-.6),L=(.8,.3,-.4)),(-1,0,0),auto=False); gl=lambda t: .66*ease(t,.08,.20)*(1-ease(t,.56,.72)); pointe_sol(s,Qs,AS,lambda t: ease(t,.17,.25)*(1-ease(t,.52,.64)),lambda t: 1.72+gl(t),.16)
    Ws=anime(c,Ps,**BG,wind=VENT(1.2,(-1.,.5,.6)),etoffe=1.3); Wt=anime(s,Qs,etoffe=1.6); Mb=matrices_arme(Ws,Ax,(0,0,1)); Mh=coulisse(matrices_arme(Wt,AS,(-1,0,0),auto=False),gl); bl.A.mats(h,Mh)
    P.face(c,regard(dict(mouth='teeth',mo=.4,mw=.22),((T0,dict(mouth='open',mo=.9,mw=.27,openL=1.05,openR=1.05)),(T1,dict(mouth='teeth',mo=.35,mw=.23))))); P.face(s,vs(None,((.20,dict(openL=.7,openR=.7)),))); s.lueur([1.6]*n)
    P.camk([(0,(-.35,-5.2,.50),(.0,0,1.38),50,-5),(T0,(-.50,-5.1,.36),(-.03,0,1.42),52,-8,'ez'),(.62,(.0,-4.8,.34),(-.02,0,1.62),55,7,'ez'),(P.dur,(.35,-5.1,.44),(.05,0,1.45),51,3,'ez')],foc=lambda t: np.array([x(t),0,1.2]),fs=2.8,secousses=[(.36,.9,.3),(T1,2.2,.35)],hand=.5)
    S_=lame_objet(P,Mb,e=86,sil=(.15,1.36),dur=.20,z=(1.05,1.05)); Sh=Suivi(Mh); sillage(P,Sh,.7,1.75,'silS',.10,'sillB',4.,9.,k=.9); fx.mat_time(('sillB',),n); tip=lambda t: Sh.pt(t,(0,0,1.75))
    for j,t0 in enumerate(np.arange(.25,.55,.05)): q0=tip(t0); v=tip(t0+.02)-tip(t0-.02); etincelles(P,t0,(q0[0],q0[1],.05),26,(*nv(v*[1,1,0])[:2]*.8,.7),.6,(2,6.5),mat='goutte',r=.0045,seed=40+j,nom='go',long=.012); etincelles(P,t0,(q0[0],q0[1],.05),12,(*nv(v*[1,1,0])[:2]*.8,.6),.5,(2,7),mat='etincB',seed=60+j,nom='eb')
    G_=[]
    for t in P.t: k=(t-.34)/.5; q=(t-T1)/.35; G_.append(fx.onde(.5+3.4*eout(k,0,1,2),.0,.42*(1-k)+.02,'soufR',(1.3,.1,0),a=.8*(1-k)**.7) if 0<=k<1 else (fx.onde(.2+2.6*eout(q,0,1,2),.0,.30*(1-q)+.02,'feuR2',(-.55,0,0),a=(1-q)**.7) if 0<=q<1 else None))
    fx.par_image('ondeS',G_); fx.mat_time(('soufR',),n); pierres(P,T1,(-.5,-.05,.05),8,(1.2,3.2),.9,(.04,.09),seed=3)
    contre(P,((240,'#6f95ff',(-2.8,4.4,3.6),.6),(230,'#7fa4ff',(3.6,4.2,3.6),.6),(30,'#7fa4ff',(3.0,-2.0,2.8),.5),(lambda t: 26*(1+.14*fx.noise1(t*13,5)),'#ff9a48',lambda t: np.array([x(t)+.7,-1.2,1.1]),.22)))
    fx.braises(220,lambda r,t: (r.uniform(-2.4,1.6),r.uniform(-1.2,2.4),r.uniform(.3,3.0)),lambda r,q_,t: (-(q_[2]-1.3)*1.6,r.uniform(-.4,.6),(q_[0]+.7)*1.6+.5),n,seed=3,size=(.003,.010),t0=T0)
    finition(P,dict(),chocs=[(T1,(-.5,-.1,.05),.55)],rais=(lambda t: S_.pt(t,(0,0,.8)),.10,2.2)); return P
# ------------------------------------------------------------------ f7 : il tombe du ciel, la hampe bloque
def f7(X):
    P=arene(X,mp=lune_en((.95,-3.60,.48),(.12,0,2.50),55,-6,.34,.25),mr=30); n=P.n; c=plume_duel(P); s,h=souf_duel(P,.5); H=.38; Y=64
    q=lambda tz,f=50,**k: pose(yaw=Y,tz=tz,nz=face_a(Y,tz,f),**k)
    Ps=suite(c,n,[(0,q(-20,tx=-22,nx=8,sL=110,oL=40,eL=40)),(.05,q(-24,tx=-26,nx=14,sL=130,oL=44,eL=30),.18,'ez'),(H-.12,q(10,tx=20,nx=-8,sL=-20,oL=60,eL=40),.115,'in'),(H+.12,q(12,tx=24,nx=-12,sL=-40,oL=66,eL=50),.4,'ez')],seed=4,vie=.7)
    XP=[(0,(-2.35,0,2.55)),(0.,(-1.12,0,2.95),.16,'out'),(.14,(-.92,0,2.38),H-.145,'in'),(H+.12,(-.86,0,2.26),.7,'ez')]
    for i,p in enumerate(Ps): p['x'],p['y'],p['z']=cles(P.t[i],XP); t=P.t[i]; p['pitch']=lerp(-10,10,ease(t,.1,H)); pivot(p,.74)
    KP=[(0,(-.30,-.10,1.08),(-.22,.62,.75)),(H-.17,(-.22,.02,1.12),(-.10,.80,.59),.12,'ez'),(H-.09,(-.06,-.44,.86),(.02,-.84,.54),.045,'in'),(H-.055,(-.12,-.46,.38),(.04,-.99,-.05),.03,'lin'),(H+.12,(-.12,-.46,.40),(.04,-.99,.02),.4,'ez')]
    AP,_=tenue(c,Ps,KP,None,dict(R=(-.8,.4,-.4)),(0,0,1)); oriente(c,Ps,AP,lambda t: (dirs(t,[(0,(-.72,-.10,.68)),(H-.10,(.70,-.20,-.69),.095,'in'),(H+.12,(.72,-.18,-.67),.4,'ez')]),ease(t,H-.13,H-.10))); MP=matrices_arme([c.world(p) for p in Ps],AP,(0,0,1)); pieds(c,Ps,{},air=lambda t: 1.,repli=dict(R=(-.05,-.22,-.28),L=(.04,.16,-.32)))
    r=lambda tz,f=-62,**k: pose(yaw=-72,tz=tz,nz=face_a(-72,tz,f),**k)
    Qs=suite(s,n,[(0,r(16,tx=6,nx=-4)),(H-.24,r(6,tx=-6,nx=-16,hz=-.06),.20,'ez'),(H-.01,r(4,tx=-8,nx=-12,hz=-.40),.09,'out'),(H+.12,r(4,tx=-6,nx=-10,hz=-.44),.4,'ez')],seed=7,vie=.6)
    for i,p in enumerate(Qs): p['x'],p['y']=.78,.04
    KS=[(0,(-.14,-.52,.42),(-.20,-.30,.90)),(H-.27,(-.14,-.66,.98),(.40,.46,.79),.21,'ez'),(H,(-.14,-.62,.90),(.42,.52,.74),.06,'out')]
    mk=lambda Q,dec: tenue(s,Q,KS,lambda t: lerp(.46,.66,ease(t,H-.26,H-.06)),dict(R=(-.9,.3,-.4),L=(.9,.3,-.4)),(0,-1,0),dec,auto=False)[1]; T_=(H,H+.17,H+.36,P.dur-.02); MS,pt=croise(MP,Qs,mk,T_,za=(1.04,1.26),zb=(.12,.50),dit='f7'); AS=np.array([nv(np.linalg.inv(s.world(q_)['torso'][:3,:3])@m[:3,2]) for q_,m in zip(Qs,MS)])
    Ws=anime(c,Ps,**BG,wind=lambda t,q: np.array([-6,3,34-26*ease(t,H,H+.2)+8*math.sin(t*9+q[0]*3)]),etoffe=1.6); Wt=anime(s,Qs,etoffe=1.6); Mb=matrices_arme(Ws,AP,(0,0,1)); Mh=matrices_arme(Wt,AS,(0,-1,0),auto=False); bl.A.mats(h,Mh)
    P.face(c,regard(dict(mouth='open',mo=1.,mw=.29,openL=1.05,openR=1.05),((H+.02,dict(mouth='teeth',mo=.45,mw=.24,openL=.9,openR=.9)),))); P.face(s,vs(dict(openL=.9,openR=.9,lid=.1),((H,dict(openL=.4,openR=.4,lid=.5,mouth='teeth',mo=.3,mw=.16)),))); s.lueur([1.6]*n); ptv=np.array(pt[0]); ct=lambda t: np.array([np.interp(t,T_,[q_[k] for q_ in pt]) for k in range(3)])
    P.camk([(0,(1.45,-3.95,.55),(-.32,0,2.95),55,7),(H-.03,(1.25,-3.80,.50),(-.04,0,2.55),55,4,'in'),(H+.05,(.95,-3.60,.48),(.12,0,2.50),55,-6,'out'),(P.dur,(.70,-3.70,.55),(.14,0,2.46),53,-3,'ez')],foc=lambda t: ptv+[0,-.2,0],fs=2.6,secousses=[(H,4.0,.45)],hand=.5,trem=.25)
    S_=lame_objet(P,Mb,e=95,sil=(.15,1.36),dur=.13,z=(1.1,1.05)); sq=np.array([Qs[int(H*FPS)]['x'],Qs[int(H*FPS)]['y'],.05]); E=[coup(P,H,ptv,1.35,(-.3,-.4,-.4),1)]
    for j,t0 in enumerate(np.arange(H+.12,P.dur-.04,.07)): etincelles(P,t0,ct(t0),17,(.55,-.35,-.25),.75,(2,7),seed=30+j,nom='tr')
    fissures(P,H,sq,1.25,seed=2); pierres(P,H,sq,16,(1.8,4.6),.8,(.05,.13),seed=5); etincelles(P,H,sq,80,(0,0,1),1.,(2,6),mat='goutte',r=.0045,seed=2,nom='go',long=.012)
    G=[]
    for t in P.t: k=(t-H)/.45; G.append(fx.onde(.3+4.4*eout(k,0,1,2),.0,.60*(1-k)+.02,'feuR2',tuple(sq*[1,1,0]),a=(1-k)**.7) if 0<=k<1 else None)
    fx.par_image('onde',G); contre(P,((260,'#6f95ff',(-3.6,3.4,3.8),.6),(240,'#7fa4ff',(2.6,3.9,4.2),.6),(26,'#7fa4ff',(1.2,-3.0,3.4),.5),(lambda t: 22*ease(t,H-.1,H),'#ff9a48',(-.10,-1.7,3.0),.22)))
    fx.braises(200,lambda r,t: (r.uniform(-2.4,1.6),r.uniform(-1.6,2.4),r.uniform(.3,3.6)),lambda r,q_,t: (r.uniform(-1.,1.),r.uniform(-.4,.6),r.uniform(.2,1.8)),n,seed=3,size=(.003,.010))
    finition(P,dict(),chocs=[*E,(H,sq,.5)],rais=(lambda t: S_.pt(t,(0,0,.8)),.12,2.2),traits=[(0,H-.02,.34,dict(c=(.5,.5),r0=.32,n=80,mode='par',ang=62.,col=(1.,.86,.66)))]); return P
# ------------------------------------------------------------------ g1 : corps à corps, puis il souffle et la lame s'éteint
def g1(X):
    P=arene(X); n=P.n; c=plume_duel(P); from acte2 import le_souffleur; s,_=le_souffleur(P,.5,perche=False,joues=True,e=16.); h=bl.obj('hampe',bl.mesh('halle_tout',hallebarde())); B=.90; E_=1.06; Y=62
    q=lambda tz,f=26,**k: pose(yaw=Y,tz=tz,nz=face_a(Y,tz,f),**k)
    Ps=suite(c,n,[(0,q(6,tx=22,nx=-26,hz=-.16,sL=-20,oL=40,eL=50)),(.10,q(10,tx=27,nx=-30,hz=-.17,sL=-30,oL=44,eL=50),.5,'ez'),(B+.02,q(2,tx=8,nx=-22,hz=-.13,sL=60,oL=40,eL=60),.18,'out'),(E_+.02,q(-6,tx=-14,nx=-8,hz=-.22,sL=78,oL=52,eL=40),.30,'out')],seed=4,vie=.6)
    tr=lambda t: (1-ease(t,B-.05,B+.02))*(.5+.5*ease(t,0,.6))
    for i,p in enumerate(Ps): t=P.t[i]; p['x']=-.70-1.0*eout(t,B+.05,B+.62,2); p['y']=0; p['tx']+=1.2*tr(t)*math.sin(t*92); p['tz']+=1.*tr(t)*math.sin(t*71+1)
    KP=[(0,(-.10,-.46,.58),(.06,-.30,.95)),(.15,(-.08,-.48,.62),(.08,-.34,.93),.5,'ez'),(B+.04,(-.30,-.34,.62),(-.30,-.30,.90),.22,'out'),(E_+.05,(-.46,-.24,.42),(-.62,-.35,.70),.35,'out')]
    AP,_=tenue(c,Ps,KP,None,dict(R=(-.7,.5,-.6)),(0,0,1)); oriente(c,Ps,AP,lambda t: (dirs(t,[(0,(.42,-.14,.90)),(.10,(.36,-.14,.92),.6,'ez'),(B+.04,(-.25,-.20,.95),.22,'out'),(E_+.05,(-.62,-.35,.70),.35,'out')]),1.)); MP=matrices_arme([c.world(p) for p in Ps],AP,(0,0,1)); fx_=lambda t: np.array([-.70-1.0*eout(t,B+.05,B+.62,2),0,0]); pieds(c,Ps,dict(R=lambda t: fx_(t)+[-.34,.20,0],L=lambda t: fx_(t)+[.18,-.20,0]))
    r=lambda tz,f=-30,**k: pose(yaw=-64,tz=tz,nz=face_a(-64,tz,f),**k)
    Qs=suite(s,n,[(0,r(8,tx=13,nx=6,hz=-.10)),(.10,r(4,tx=17,nx=6,hz=-.12),.45,'ez'),(.50,r(6,tx=3,nx=-4,hz=-.05),.34,'ez'),(B-.02,r(2,tx=25,nx=4,hz=-.16),.11,'out'),(1.30,r(4,tx=16,nx=4,hz=-.12),.25,'ez')],seed=7,vie=.5)
    for i,p in enumerate(Qs): t=P.t[i]; p['x'],p['y']=.94,.04; k=ease(t,.42,B-.08)*(1-.72*ease(t,B,1.35)); p['tx']+=.8*tr(t)*math.sin(t*92+2); bz=(1 if B<t<1.35 else 0); p['j']={**{'joue'+d: S(max(.15,1.14*k+.03*math.sin(t*62)*bz)) for d in 'RL'},'hat':RX(-7*k+3*bz*math.sin(t*50))}
    KS=[(0,(-.16,-.62,.56),(.04,-.14,.99)),(.10,(-.16,-.60,.54),(.04,-.10,.99),.4,'ez'),(B,(-.22,-.48,.40),(.12,.16,.98),.3,'ez')]
    mk=lambda Q,dec: tenue(s,Q,KS,.52,dict(R=(-.9,.3,-.4),L=(.9,.3,-.4)),(0,-1,0),dec,auto=False)[1]; T_=(.02,.30,.60,B-.04); MS,pt=croise(MP,Qs,mk,T_,za=(.40,.80),zb=(.06,.45),dit='g1',mx=.25); AS=np.array([nv(np.linalg.inv(s.world(q_)['torso'][:3,:3])@m[:3,2]) for q_,m in zip(Qs,MS)])
    gust=lambda t: ease(t,B,B+.06)*(1-ease(t,1.30,1.5)); Ws=anime(c,Ps,**BG,wind=lambda t,q: np.array([-5-60*gust(t),4+4*math.sin(t*9),7+8*math.sin(t*13+q[0]*4)]),etoffe=1.4); Wt=anime(s,Qs,etoffe=1.2); Mb=matrices_arme(Ws,AP,(0,0,1)); Mh=matrices_arme(Wt,AS,(0,-1,0),auto=False); bl.A.mats(h,Mh)
    P.face(c,regard(dict(mouth='teeth',mo=.45,mw=.25,openL=.86,openR=.86,lid=.26),((B+.02,dict(openL=.28,openR=.28,mouth='teeth',mo=.35,feu=.3)),(E_+.10,dict(openL=1.1,openR=1.1,mouth='o',mo=.45,feu=0.,ba=-10,brow=.06,lid=0)))))
    P.face(s,vs(dict(openL=.62,openR=.62),((.44,dict(openL=.5,openR=.5,mouth='o',mo=.18,ba=8)),(B-.02,dict(openL=.34,openR=.34,lid=.5,mouth='o',mo=.62,ba=16)),(1.36,dict(openL=.6,openR=.6,lid=.4,mouth='line',mw=.13,sm=.4))))); s.lueur([1.6+1.2*ease(t,B,B+.3) for t in P.t])
    ct=lambda t: np.array([np.interp(t,T_,[q_[k] for q_ in pt]) for k in range(3)]); bs=P.pts(Wt,'head',(0,-.22,.10),0.); hv_=P.pts(Ws,'head',(0,-.2,.2),6.); th=P.pts(Ws,'torso',(0,-.2,.6),6.)
    P.camk([(0,(-.50,-3.55,.95),(.10,0,1.66),51,-9),(.62,(.02,-3.30,1.00),(.17,0,1.72),51,-4,'ez'),(B-.02,(.10,-3.25,1.02),(.17,0,1.74),51,-2,'ez'),(B+.30,(-.55,-5.45,.74),(-.60,0,1.36),58,7,'out'),(P.dur,(-.50,-5.25,.78),(-.58,0,1.38),57,4,'ez')],foc=lambda t: ct(min(t,B))+[0,-.15,0],fs=2.4,secousses=[(0.,1.2,.3),(B,2.6,.5)],hand=.5,trem=.22)
    fk=lambda t: 1-ease(t,B+.05,E_); S_=lame_objet(P,Mb,lambda t: .78*fk(t),e=30,k=lambda t: fk(t)*(1+.12*fx.noise1(t*26,3)),sil=None,z=(1.05,1.05)); la=bpy.data.objects['lame']; w=bl.obj('lameb',bl.mesh('lameb',lame_blanche())); bl.A.mats(w,Mb); bl.A.hide(la,[1. if t<E_-.02 else 0. for t in P.t]); bl.A.hide(w,[0. if t<E_-.02 else 1. for t in P.t])
    for j,t0 in enumerate(np.arange(0.,B-.05,.062)): etincelles(P,t0,ct(t0),30,(.1,-.5,.35),1.,(1.8,6.5),seed=30+j,nom='tr')
    from props import souffle_jet; souffle_jet(P,lambda t: bs(t),lambda t: bs(t)*.25+(th(t)+[-.5,0,.05])*.75,B-.01,1.30,.04,.52,nr=8,W=.13,seed=3,tours=1.7,vit=2.6,k=.55); fx.mat_time(('soufR','soufD'),n)
    fx.braises(260,lambda r,t: tuple(np.array(S_.pt(min(t,E_),(0,0,r.uniform(.15,1.3))))+[r.uniform(-.1,.1) for _ in range(3)]),lambda r,q_,t: (r.uniform(-7,-2.5),r.uniform(-.8,.8),r.uniform(-.4,1.6)),n,seed=3,size=(.003,.011),t0=B,life=(.4,1.0)); bouffees(12,lambda r,t: tuple(np.array(S_.pt(t,(0,0,r.uniform(.75,1.3))))+[-.10,.12,.05]),lambda r,q_,t: (r.uniform(-2.4,-1.2),r.uniform(.25,.8),r.uniform(.5,1.2)),n,mat='fumee',seed=5,size=(.10,.24),grow=1.6,life=(.45,.8),t0=E_-.04,t1=E_+.25)
    contre(P,((lambda t: 170*(1-.55*ease(t,E_,E_+.2)),'#6f95ff',(-2.8,3.4,3.4),.6),(lambda t: 190*(1-.5*ease(t,E_,E_+.2)),'#7fa4ff',(2.9,3.2,3.8),.6),(lambda t: 13*(1-ease(t,B+.05,E_)),'#ffb070',(.05,-1.7,2.1),.3),(lambda t: 15*ease(t,B,B+.1)*(1-.55*ease(t,1.3,1.5)),'#a9ccff',lambda t: bs(t)+[-.45,-.75,-.25],.25),(lambda t: 9*ease(t,B+.06,B+.22),'#b4c8ff',lambda t: hv_(t)+[.55,-1.25,.30],.30)))
    finition(P,dict(),chocs=[(B,lambda t: bs(t),.42,(.70,.84,1.))],rais=(lambda t: S_.pt(t,(0,0,.7)),lambda t: .10*fk(t),2.2),traits=[(B,1.28,.42,dict(c=(.5,.5),r0=.26,n=90,mode='par',ang=8.,col=(.72,.86,1.)))]); return P
# ------------------------------------------------------------------ g2 : le noir, une braise, et le retour de flamme
def g2(X):
    P=arene(X,rings=1); n=P.n; c=plume_duel(P); y0=.6; O,F=.40,.74
    A=pose(y=y0,yaw=8,tx=22,nx=24,nz=-6,hz=-.24,sL=-6,oL=30,eL=66); B=pose(y=y0,yaw=8,tx=16,nx=-10,nz=-10,hz=-.24,sL=-6,oL=30,eL=66); C=pose(y=y0,yaw=8,tx=-10,tz=-8,nx=-10,nz=14,hz=-.05,sL=-70,oL=52,eL=20)
    Ps=suite(c,n,[(0,A),(O-.12,B,.24,'back'),(F-.12,pose(y=y0,yaw=8,tx=20,nx=-8,nz=-10,hz=-.27,sL=10,oL=30,eL=70),.10,'ez'),(F-.01,C,.16,'back')],seed=2,vie=.7)
    K=[(0,(-.47,-.38,.36),(-.34,-.06,.94)),(F-.12,(-.45,-.38,.30),(-.30,-.10,.95),.10,'ez'),(F-.01,(-.46,-.34,.98),(-.22,-.10,.97),.13,'out')]
    Ax=arme(c,Ps,K,None,dict(R=(-.8,.4,-.5))); pieds(c,Ps,dict(R=appuis([(0,-.24,y0+.24)]),L=appuis([(0,.20,y0-.12)])))
    ex=lambda t: math.exp(-max(0,t-F)/.22) if t>=F else 0.; Ws=anime(c,Ps,**BG,wind=lambda t,q: np.array([2+50*ex(t)*(1 if q[0]>0 else -1),3+34*ex(t),2+70*ex(t)+6*math.sin(t*9+q[0]*4)]),etoffe=1.9); Mb=matrices_arme(Ws,Ax,(1,0,0),auto=False)
    P.face(c,regard(dict(openL=.22,openR=.22,feu=0.,mouth='line',mw=.12,sm=-.2,ba=6,brow=-.02,lid=.4),((O-.10,dict(openL=.80,openR=.80,feu=.35,lid=.25)),(O+.10,dict(openL=1.0,openR=1.0,feu=1.,ba=16,mouth='line',mw=.17,sm=.45)),(F-.01,dict(mouth='open',mo=1.,mw=.30,openL=1.08,openR=1.08,lid=.08,ba=18)))))
    c.lueur([.34*ease(t,O-.06,O+.12)*(1-.6*ease(t,F,F+.1))+.7*ex(t) for t in P.t])
    hd=P.pts(Ws,'head',(0,-.23,.22),6.); fk=lambda t: ease(t,F-.02,F+.03)*(1+1.9*ex(t)); S_=Suivi(Mb); mid=lambda t: S_.pt(t,(0,0,.55))
    P.camk([(0,(.62,-2.55,.66),lambda t: hd(t)+[-.12,0,.0],34,6),(F-.04,(.40,-2.05,.78),lambda t: hd(t)+[-.12,0,.04],33,3,'ez'),(F+.12,(.52,-3.05,.40),lambda t: hd(t)+[-.02,0,.16],58,-7,'out'),(P.dur,(.70,-3.30,.40),lambda t: hd(t)+[-.02,0,.18],56,-4,'ez')],foc=lambda t: hd(t),fs=2.2,secousses=[(F,4.2,.55)],hand=.4)
    lame_objet(P,Mb,fk,e=110,k=lambda t: ease(t,F-.02,F+.03)*(1+.9*ex(t)),sil=(.15,1.36),fin=lambda t: ease(t,F,F+.03),z=(1.15,1.25)); la=bpy.data.objects['lame']; w=bl.obj('lameb',bl.mesh('lameb',lame_blanche())); bl.A.mats(w,Mb); bl.A.hide(la,[0. if t<F-.01 else 1. for t in P.t]); bl.A.hide(w,[1. if t<F-.01 else 0. for t in P.t])
    # la braise qui se rallume le long de la tige
    b=bl.obj('brai',bl.mesh('brai',sphere(1,16,'etinc',.012,.012,.016))); zb=lambda t: lerp(.30,.62,ease(t,.10,F)); bl.A.mats(b,[T(*S_.pt(t,(.0,-.02,zb(t))))@S(max(1e-3,(ease(t,.06,.16)*(.7+.35*math.sin(t*38))+1.6*ease(t,F-.16,F-.02))*(1. if t<F else 0.))) for t in P.t]); l=bl.light('POINT','lb',0,hx('#ff8a30'),shadow_soft_size=.02); bl.A.mats(l,[T(*(S_.pt(t,(.02,-.10,zb(t))))) for t in P.t]); fx.lumiere(l,[(1.1*ease(t,.06,.2)*(.8+.3*math.sin(t*38))+7*ease(t,F-.22,F-.02))*(1. if t<F else 0.) for t in P.t])
    etincelles(P,F,mid(F),190,(.1,-.3,.7),1.,(3,12),seed=1); etincelles(P,F,mid(F),60,(0,-.5,.5),1.,(2,8),mat='etincB',seed=2); eclat_etoile(P,F,mid(F),1.0,seed=3); anneau(P,F,mid(F),1.9,.30,'feuR2',seed=2)
    G=[]
    for t in P.t: k=(t-F)/.5; G.append(join([fx.onde(.25+6*eout(k,0,1,2),.0,.7*(1-k)+.02,'feuR2',(0,y0,0),a=(1-k)**.7),fx.onde(.15+3.6*eout(k,0,1,2),.0,1.2*(1-k)+.02,'feuR',(0,y0,0),a=(1-k),seed=4)]) if 0<=k<1 else None)
    fx.par_image('onde',G); pierres(P,F,(0,y0,.05),12,(1.6,4.4),.9,(.04,.10),seed=6); etincelles(P,F,(0,y0,.04),90,(0,0,1),1.,(2,7),mat='goutte',r=.0045,seed=4,nom='go',long=.012)
    fx.braises(300,lambda r,t: (r.uniform(-1.6,1.6),y0+r.uniform(-1.4,1.8),r.uniform(0,2.4)),lambda r,q_,t: (r.uniform(-.8,.8)+q_[0]*1.2,r.uniform(-.5,.5),r.uniform(1.,3.4)),n,seed=3,size=(.004,.012),t0=F); bouffees(6,lambda r,t: tuple(S_.pt(t,(0,0,r.uniform(.3,1.1)))),lambda r,q_,t: (r.uniform(-.1,.1),0,r.uniform(.2,.5)),n,mat='fumee',seed=5,size=(.05,.12),grow=1.5,life=(.5,.9),t0=0.,t1=F-.4)
    contre(P,((60,'#6f95ff',(-1.6,3.4,2.4),.5),(56,'#7fa4ff',(1.9,3.2,2.2),.5),(4.2,'#6f8fe8',(.9,-1.2,1.6),.5)))
    finition(P,dict(),chocs=[(F,mid(F),1.2)],rais=(mid,lambda t: .10*ease(t,F-.02,F+.05)+.22*ex(t),2.2)); return P
# ------------------------------------------------------------------ f8 : ils s'élancent devant la lune, un seul coup
def f8(X):
    CA=np.array([0,-6.4,.5]); el,di=36.5,170.; mp=CA+di*np.array([0,math.cos(math.radians(el)),math.sin(math.radians(el))]); P=arene(X,mp=tuple(mp),mr=29); n=P.n; c=plume_duel(P); s,h=souf_duel(P,.35); H=.74; ZC=5.05
    # temps : vite, presque arrêté, coup, vite, ralenti
    q=lambda tz,f=42,**k: pose(yaw=70,tz=tz,nz=face_a(70,tz,f),**k)
    Ps=suite(c,n,[(0,q(-30,tx=4,nx=0,sL=70,oL=46,eL=40)),(.02,q(-44,tx=-8,nx=4,sL=90,oL=50,eL=40),.62,'ez'),(H-.11,q(30,tx=26,nx=-14,sL=-50,oL=60,eL=30),.11,'in'),(H+.09,q(52,tx=30,nx=-12,sL=-70,oL=62,eL=30),.30,'out')],seed=4,vie=.7)
    XP=[(0,(-2.45,0,ZC-2.6)),(0.,(-.78,0,ZC-1.20),.40,'out'),(.30,(-.68,0,ZC-1.12),.36,'ez'),(H-.10,(-.56,0,ZC-1.10),.10,'in'),(H+.09,(.50,0,ZC-1.18),.20,'out'),(H+.20,(.62,0,ZC-1.45),.95,'ez')]
    for i,p in enumerate(Ps): t=P.t[i]; p['x'],p['y'],p['z']=cles(t,XP); p['pitch']=cles(t,[(0,4.),(.05,-8.,.5,'ez'),(H-.10,16.,.12,'in'),(H+.10,34.,.8,'ez')]); pivot(p,.74)
    KP=[(0,(-.50,.0,.72),(-.55,.55,.62)),(.02,(-.30,-.02,1.05),(-.28,.80,.52),.42,'ez'),(H-.12,(-.10,-.38,.66),(.06,-.99,.12),.105,'in'),(H+.09,(.26,-.36,.26),(.80,-.42,-.42),.12,'out')]
    rf=lambda W,w: matrices_arme([W.world(p) for p in w[0]],w[1],w[2],auto=w[3]); AP,_=tenue(c,Ps,KP,None,dict(R=(-.8,.4,-.4)),(0,0,1)); DP=[(0,(-.72,-.05,.70)),(.02,(-.08,-.10,.99),.42,'ez'),(.46,(-.34,-.02,.94),.16,'ez'),(H-.12,(.58,-.16,.80),.105,'in'),(H+.09,(.62,-.30,-.72),.14,'out')]; DS=[(0,(.80,.05,.60)),(.02,(.34,.05,.94),.42,'ez'),(.46,(.52,.05,.85),.16,'ez'),(H-.12,(-.60,-.06,.80),.105,'in'),(H+.09,(-.70,-.20,-.68),.14,'out')]; oriente(c,Ps,AP,lambda t: (dirs(t,DP),1.)); MP=rf(c,(Ps,AP,(0,0,1),True)); pieds(c,Ps,{},air=lambda t: 1.,repli=dict(R=(-.05,-.24,-.22),L=(.04,.22,-.34)))
    r=lambda tz,f=-46,**k: pose(sL=30,oL=50,eL=40,yaw=-72,tz=tz,nz=face_a(-72,tz,f),**k)
    Qs=suite(s,n,[(0,r(20,tx=2,nx=0)),(.04,r(34,tx=-2,nx=0),.60,'ez'),(H-.11,r(-30,tx=24,nx=-6),.11,'in'),(H+.09,r(-52,tx=30,nx=-4),.30,'out')],seed=7,vie=.6)
    XS=[(0,(2.75,.10,ZC-4.4)),(0.,(.86,.10,ZC-2.05),.42,'out'),(.30,(.78,.10,ZC-1.98),.36,'ez'),(H-.10,(.70,.10,ZC-1.96),.10,'in'),(H+.09,(-.56,.10,ZC-2.05),.20,'out'),(H+.20,(-.74,.10,ZC-2.35),.95,'ez')]
    for i,p in enumerate(Qs): t=P.t[i]; p['x'],p['y'],p['z']=cles(t,XS); p['pitch']=cles(t,[(0,8.),(.05,-3.,.5,'ez'),(H-.10,14.,.12,'in'),(H+.10,22.,.8,'ez')]); pivot(p,1.5); p['gR'],p['kR'],p['gL'],p['kL']=26,40,-14,46
    KS=[(0,(-.60,-.24,.60),(-.55,.45,.70)),(.05,(-.60,-.12,.80),(-.42,.62,.66),.55,'ez'),(H-.12,(-.14,-.44,.44),(.10,-.72,.69),.105,'in'),(H+.09,(.20,-.52,.30),(.78,-.50,-.38),.12,'out')]
    mk=lambda Q,dec: rf(s,(Q,oriente(s,Q,tenue(s,Q,KS,None,dict(R=(-.9,.3,-.4)),(0,-1,0),dec,auto=False)[0],lambda t: (dirs(t,DS),1.)),(0,-1,0),False)); MS,pt=croise(MP,Qs,mk,(22/FPS,),za=(.24,.60),zb=(.10,.45),dit='f8',rampe=.30); AS=np.array([nv(np.linalg.inv(s.world(q_)['torso'][:3,:3])@m[:3,2]) for q_,m in zip(Qs,MS)]); ptv=np.array(pt[0])
    Ws=anime(c,Ps,**BG,wind=lambda t,q: np.array([-20*(1-ease(t,.2,.5))-34*math.exp(-((t-H-.06)/.16)**2)+4*math.sin(t*4),3,6+22*ease(t,H+.1,H+.5)+6*math.sin(t*5+q[0]*3)]),etoffe=1.7); Wt=anime(s,Qs,etoffe=1.8); Mb=matrices_arme(Ws,AP,(0,0,1)); Mh=coulisse(matrices_arme(Wt,AS,(0,-1,0),auto=False),lambda t: .50*(1-ease(t,H-.14,H-.03))+.84*ease(t,H+.01,H+.10)); bl.A.mats(h,Mh)
    P.face(c,regard(dict(mouth='teeth',mo=.4,mw=.23),((H-.12,dict(mouth='open',mo=1.,mw=.29,openL=1.08,openR=1.08)),(H+.12,dict(mouth='teeth',mo=.35,mw=.23)),))); P.face(s,vs(dict(openL=.7,openR=.7),())); s.lueur([2.2]*n)
    P.camera(lambda t: dict(p=CA+np.array([lerp(-.25,.12,t/P.dur),0,0]),t=np.array([lerp(-.10,.06,ease(t,0,P.dur)),0,ZC-.10+lerp(-.55,0,eout(t,0,.4))]),fov=lerp(lerp(41,37,ease(t,.05,H-.08)),38,eout(t,H-.01,H+.10))-2.5*ease(t,H+.2,P.dur),roll=lerp(-4,3,ease(t,0,P.dur)),foc=6.6,fs=5.6),shake=lambda t: sh(t,H,3.6,.5),hand=.4)
    S_=lame_objet(P,Mb,lambda t: 1.+.8*math.exp(-((t-H)/.14)**2),e=70,sil=(.15,1.36),dur=.15,z=(1.25,1.15)); Sh=Suivi(Mh); sillage(P,Sh,.4,1.65,'silS',.12,'sillB',4.,9.,k=.95); fx.mat_time(('sillB',),n)
    E=[coup(P,H,ptv,1.7,(0,-.2,.3),1,v=(3,11))]; anneau(P,H+.02,ptv,3.4,.55,'feuR2',seed=6,nom='an2'); anneau(P,H+.05,ptv,5.2,.75,'soufR',seed=8,nom='an3',a=.7); fx.mat_time(('soufR',),n)
    fx.braises(420,lambda r,t: (ptv[0]+r.uniform(-1.8,1.8),r.uniform(-1.8,1.4),ptv[2]+r.uniform(-1.4,1.8)),lambda r,q_,t: ((q_[0]-ptv[0])*2.2+r.uniform(-.3,.3),r.uniform(-.3,.3),(q_[2]-ptv[2])*1.4-r.uniform(.1,.7)),n,seed=3,size=(.004,.014),t0=H,life=(.7,1.5)); fx.braises(120,lambda r,t: (r.uniform(-1.6,1.6),r.uniform(-1.4,1.4),r.uniform(ZC-2.6,ZC+1.6)),lambda r,q_,t: (r.uniform(-.4,.4),0,r.uniform(.3,1.1)),n,seed=9,size=(.003,.009))
    contre(P,((330,'#8fb0ff',(-2.2,4.2,ZC+1.6),.5),(330,'#9dbcff',(2.4,4.2,ZC+1.2),.5),(36,'#6f8fe8',(.3,-4.4,ZC-1.6),.8),(lambda t: 30*(1+.14*fx.noise1(t*13,5)),'#ff9a48',(-.05,-1.7,ZC-.75),.3)))
    finition(P,dict(bl=.09),chocs=E,rais=(lambda t: S_.pt(t,(0,0,.8)),lambda t: .10+.16*math.exp(-((t-H-.03)/.10)**2),2.2),encres=[(H,3,0)],rads=[(H+.09,H+.30,.05)]); return P
# ------------------------------------------------------------------ f9 : retombés dos à dos, silence
ZC_=.92                                                                         # hauteur de la coupure sur la hampe
def dos_a_dos(P,niv=.35,e=14.):
    """les deux adversaires au même endroit dans les trois derniers plans : (Plume, Souffleur, position de Plume, du Souffleur)"""
    c=plume_duel(P); from acte2 import le_souffleur; s,_=le_souffleur(P,lambda t: niv,perche=False,e=e); return c,s,np.array([-.02,-.30]),np.array([1.06,2.05])
KSF=[(0,(-.29,-.42,.14),(-.10,-.10,.98)),(.2,(-.29,-.42,.10),(-.04,.03,1.),.5,'ez')]
def f9(X):
    P=arene(X); n=P.n; c,s,A0,B0=dos_a_dos(P)
    q=lambda **k: pose(x=A0[0],y=A0[1],yaw=4,**k)
    Ps=suite(c,n,[(0,q(tx=30,tz=-24,nx=2,nz=20,hz=-.24,sL=-30,oL=60,eL=20)),(.0,q(tx=36,tz=-28,nx=2,nz=22,hz=-.29,sL=-34,oL=66,eL=24),.16,'out'),(.20,q(tx=28,tz=-22,nx=-8,nz=20,hz=-.25,sL=-30,oL=60,eL=24),.5,'ez')],seed=4,vie=.8)
    for i,p in enumerate(Ps): t=P.t[i]; p['z']=.34*max(0,1-t/.07)**2 if t<.07 else 0.
    K=[(0,(-.50,-.22,.42),(-.9,-.36,.16)),(.0,(-.46,-.32,.30),(-.9,-.24,.0),.18,'out')]; Ax=arme(c,Ps,K,None,dict(R=(-.7,.5,-.4))); oriente(c,Ps,Ax,lambda t: (dirs(t,[(0,(.75,-.50,-.42)),(0.,(-.52,-.40,.62),.17,'out'),(.17,(-.30,-.26,.92),.5,'ez')]),1.)); pieds(c,Ps,dict(R=appuis([(0,A0[0]-.36,A0[1]+.18)]),L=appuis([(0,A0[0]+.40,A0[1]-.16)])))
    r=lambda **k: pose(x=B0[0],y=B0[1],yaw=166,**k); Qs=suite(s,n,[(0,r(tx=16,nx=14,hz=-.20,sL=10,oL=34,eL=30)),(.02,r(tx=22,nx=18,hz=-.26,sL=14,oL=40,eL=34),.14,'out'),(.20,r(tx=4,nx=4,hz=-.03,sL=6,oL=20,eL=26),.55,'ez')],seed=7,vie=.7)
    AS,_=tenue(s,Qs,KSF,None,dict(R=(-.9,.3,-.4)),(-1,0,0),auto=False)
    Ws=anime(c,Ps,**BG,wind=lambda t,q_: np.array([(20*math.exp(-t/.25)+3)*(1 if q_[0]>A0[0] else -1)*.6+4,6+14*math.exp(-t/.25),8+40*math.exp(-t/.2)+5*math.sin(t*5+q_[0]*4)]),etoffe=1.6); Wt=anime(s,Qs,etoffe=1.8); Mb=matrices_arme(Ws,Ax,(0,-.3,1),auto=False); Mh=matrices_arme(Wt,AS,(-1,0,0),auto=False); h=bl.obj('hampe',bl.mesh('halle_tout',hallebarde())); bl.A.mats(h,Mh)
    P.face(c,regard(dict(openL=0.,openR=0.,mouth='line',mw=.13,sm=-.1,feu=.8))); hd=P.pts(Ws,'head',(0,-.15,.2),3.)
    P.camk([(0,(.34,-4.80,.30),(.02,.4,1.52),49,7),(.16,(.28,-4.60,.32),(.00,.4,1.50),49,2,'out'),(P.dur,(.14,-4.25,.38),(.00,.4,1.48),48,0,'ez')],foc=lambda t: hd(t),fs=3.2,secousses=[(.03,2.6,.35)],hand=.4)
    S_=lame_objet(P,Mb,e=52,k=lambda t: 1.+.10*fx.noise1(t*20,3),sil=(.15,1.36),fin=lambda t: 1-ease(t,.10,.22),z=(1.05,1.0))
    for j,q_ in enumerate((A0,B0)): etincelles(P,.02,(*q_,.05),70,(0,0,1),1.,(1.5,5.),mat='goutte',r=.0045,seed=4+j,nom='go%d'%j,long=.012)
    G=[]
    for t in P.t: k=t/.42; G.append(join([fx.onde(.2+2.8*eout(k,0,1,2),.0,.35*(1-k)+.02,'feuR2',(*A0,0),a=(1-k)**.7),fx.onde(.3+3.*eout(k,0,1,2),.0,.35*(1-k)+.02,'soufR',(*B0,0),a=(1-k)**.7,seed=3)]) if .05<=k<1 else None)
    fx.par_image('onde',G); fx.mat_time(('soufR',),n); fx.braises(260,lambda r,t: (r.uniform(-1.8,2.0),r.uniform(-1.4,3.4),r.uniform(1.4,3.6)),lambda r,q_,t: (r.uniform(-.3,.3),r.uniform(-.2,.2),r.uniform(-1.0,-.25)),n,seed=3,size=(.003,.010),t0=-.8,life=(1.,2.2))
    contre(P,((230,'#6f95ff',(-2.6,4.6,3.2),.6),(270,'#7fa4ff',(3.2,4.8,3.8),.6),(40,'#7fa4ff',(2.4,-.6,2.8),.5),(16,'#ff9a48',(-.2,-1.9,1.3),.3)))
    finition(P,dict(),chocs=[(.02,(*A0,.05),.5)],rais=(lambda t: S_.pt(t,(0,0,.7)),.09,2.2)); return P
# ------------------------------------------------------------------ h1 : « ting », le cône glisse
def h1(X):
    P=arene(X,mp=lune_en((1.55,5.70,2.25),(1.12,2.0,2.55),41,-3,.80,.15),mr=22,cam=(0,0,1),w=dict(amb=.24,se=.55,hz=dict(dens=.03,start=4,top=26,max=.93,col='#0d1840',sun='#4a69b4'))); n=P.n; c,s,A0,B0=dos_a_dos(P); TI=.34
    q=lambda **k: pose(x=A0[0],y=A0[1],yaw=4,**k); Ps=suite(c,n,[(0,q(tx=26,tz=-22,nx=-6,nz=20,hz=-.25,sL=-30,oL=60,eL=24))],seed=4,vie=.8); Ax=arme(c,Ps,[(0,(-.46,-.32,.30),(-.9,-.24,.0))],None,dict(R=(-.7,.5,-.4))); oriente(c,Ps,Ax,lambda t: ((-.30,-.26,.92),1.)); pieds(c,Ps,dict(R=appuis([(0,A0[0]-.36,A0[1]+.18)]),L=appuis([(0,A0[0]+.40,A0[1]-.16)])))
    r=lambda **k: pose(x=B0[0],y=B0[1],yaw=166,**k); Qs=suite(s,n,[(0,r(tx=3,nx=6,nz=6,hz=-.03,sL=6,oL=20,eL=26)),(TI+.10,r(tx=5,nx=2,nz=-20,ny=-4,hz=-.03,sL=6,oL=20,eL=26),.20,'back'),(TI+.34,r(tx=9,nx=16,nz=-24,ny=-6,hz=-.05,sL=12,oL=26,eL=30),.35,'ez')],seed=7,vie=.7)
    AS,_=tenue(s,Qs,[(0,*KSF[-1][1:3])],None,dict(R=(-.9,.3,-.4)),(-1,0,0),auto=False); oriente(s,Qs,AS,lambda t: ((.02,-.02,1.),1.))
    Ws=anime(c,Ps,**BG); Wt=anime(s,Qs,etoffe=1.2); Mb=matrices_arme(Ws,Ax,(0,-.3,1),auto=False); Mh=matrices_arme(Wt,AS,(-1,0,0),auto=False); hb=P.pts(Wt,'head',(0,-.18,.24),4.)
    bas=bl.obj('hbas',bl.mesh('hbas',hallebarde('bas',ZC_))); bl.A.mats(bas,Mh); hau=bl.obj('hhaut',bl.mesh('hhaut',hallebarde('haut',ZC_))); M0=Mh[int(TI*FPS)]; Mt=[]; ax=M0[:3,2]; sd=nv(np.array([.72,.42,0.])*1.); gl=nv(sd*.62-ax*.78)
    for i,t in enumerate(P.t):
        w=t-TI
        if w<0: Mt.append(Mh[i]); continue
        g=.105*ein(w,0,.24,2.2); u=max(0,w-.22); p=gl*g+sd*.34*u+np.array([0,0,-.5*9.8*u*u*.9-.45*u]); a=1.8*g/.105+150*u**1.35; cc=ax*(ZC_+.35); Mt.append(T(*(M0[:3,3]+cc+p))@RA(np.cross(np.array([0,0,1.]),sd),a)@T(*(-(M0[:3,3]+cc)))@M0)
    bl.A.mats(hau,Mt); cut=lambda i: (Mh[i]@np.array([0,0,ZC_,1.]))[:3]
    ds=bl.obj('coupe',bl.mesh('coupe',cyl(.0225,.006,.001,20,'blancC'))); bl.A.mats(ds,[Mh[i]@T(0,0,ZC_)@RY(38)@S(max(1e-3,1.15*ease(t,TI-.02,TI+.02)*(1-.75*ease(t,TI+.30,TI+.7)))) for i,t in enumerate(P.t)]); d2=bl.obj('coupe2',ds.data); bl.A.mats(d2,[Mt[i]@T(0,0,ZC_+.004)@RY(38)@S(max(1e-3,1.15*ease(t,TI-.02,TI+.02)*(1-.75*ease(t,TI+.30,TI+.7)))) for i,t in enumerate(P.t)])
    # l'éclat blanc qui file le long de la coupure
    lg=bl.obj('trait',bl.mesh('trait',ell_lame(1.05,.010))); ci=cut(int(TI*FPS)); m=np.eye(4); vw=nv(np.array([1.30,5.35,1.75])-ci); x_=nv(np.cross(vw,[0,0,1.])); up=np.cross(x_,vw); dr=nv(x_*.78+up*.62); m[:3,0]=dr; m[:3,2]=vw; m[:3,1]=np.cross(vw,dr); m[:3,3]=ci+vw*.05; bl.A.mats(lg,[m@S(max(1e-3,1.7*math.exp(-((t-TI-.02)/.045)**2) if abs(t-TI-.02)<.14 else 1e-3)) for t in P.t])
    P.face(c,regard(dict(openL=0.,openR=0.))); P.face(s,vs(dict(openL=.46,openR=.46),((TI+.08,dict(openL=1.12,openR=1.12,lid=0.,ba=-12,mouth='o',mo=.35,gx=-.6)),(TI+.34,dict(gx=-.6,gy=-.6))))); s.lueur([1.7*(1-.7*ease(t,TI+.1,TI+.4)) for t in P.t])
    P.camk([(0,(1.62,5.95,2.22),(1.12,2.0,2.50),42,-5),(TI-.03,(1.56,5.80,2.25),(1.12,2.0,2.52),41,-4,'ez'),(TI+.10,(1.46,5.20,2.30),(1.13,2.1,2.62),40,2,'out'),(P.dur,(1.40,5.05,2.28),(1.10,2.1,2.50),40,3,'ez')],foc=lambda t: hb(t)*.72+cut(int(min(t,P.dur-.04)*FPS))*.28,fs=.95,secousses=[(TI,.8,.25)],hand=.35)
    S_=lame_objet(P,Mb,e=52,sil=None,z=(1.05,1.)); etincelles(P,TI,ci,44,(.7,.4,.35),.8,(1.,4.2),mat='etincB',seed=5,nom='ti'); etincelles(P,TI+.02,ci,20,(-.5,.3,.5),.8,(1.,3.),seed=6,nom='tj')
    fx.braises(200,lambda r,t: (r.uniform(-1.4,2.4),r.uniform(-1.4,4.2),r.uniform(1.,3.6)),lambda r,q_,t: (r.uniform(-.3,.3),r.uniform(-.2,.2),r.uniform(-.9,-.2)),n,seed=3,size=(.003,.009),t0=-.8,life=(1.,2.2))
    contre(P,((230,'#6f95ff',(-1.4,-2.6,3.6),.6),(210,'#7fa4ff',(3.6,-1.0,3.4),.6),(34,'#9dbaff',(2.6,4.6,3.1),.5),(9,'#ffb070',(-.2,3.9,1.6),.4),(lambda t: 15*math.exp(-((t-TI-.02)/.05)**2),'#eaf2ff',tuple(ci+[.25,.55,.25]),.10)))
    finition(P,dict(),chocs=[(TI,ci,.30,(.86,.92,1.))],rais=(lambda t: S_.pt(t,(0,0,.7)),.07,2.2)); return P
def ell_lame(L,W):
    """fuseau lumineux très fin (éclat)"""
    return extrude(Polygon([(-L/2,0),(-L*.1,W/2),(0,W*.9),(L*.1,W/2),(L/2,0),(L*.1,-W/2),(0,-W*.9),(-L*.1,-W/2)]),.002,.0005,'blancF',back=True)
# ------------------------------------------------------------------ h2 : la flamme redevient une plume blanche
def h2(X):
    P=arene(X); n=P.n; c,s,A0,B0=dos_a_dos(P); CL,ET,SO=.10,.30,.62
    q=lambda **k: pose(x=A0[0],y=A0[1],yaw=4,**k)
    Ps=suite(c,n,[(0,q(tx=26,tz=-22,nx=-10,nz=20,hz=-.25,sL=-30,oL=60,eL=24)),(CL,q(tx=24,tz=-20,nx=-14,nz=20,ny=4,hz=-.24,sL=-28,oL=56,eL=26),.14,'back'),(SO-.12,q(tx=0,tz=-4,nx=-8,nz=4,ny=-3,hz=-.02,sL=8,oL=16,eL=22),.44,'back'),(SO+.42,q(tx=-3,tz=-2,nx=-10,nz=2,ny=7,hz=.0,sL=10,oL=18,eL=24),.30,'back')],seed=4,vie=.8)
    Ax=arme(c,Ps,[(0,(-.46,-.32,.30),(-.9,-.24,.0)),(SO-.14,(-.30,-.44,.36),(-.42,-.52,.74),.40,'back')],None,dict(R=(-.7,.5,-.4))); oriente(c,Ps,Ax,lambda t: (dirs(t,[(0,(-.30,-.26,.92)),(SO-.14,(-.15,-.10,.98),.4,'back')]),1.)); pieds(c,Ps,dict(R=appuis([(0,A0[0]-.36,A0[1]+.18),(SO+.14,A0[0]-.18,A0[1]+.02)]),L=appuis([(0,A0[0]+.40,A0[1]-.16),(SO+.26,A0[0]+.20,A0[1]-.04)])))
    r=lambda **k: pose(x=B0[0],y=B0[1],yaw=166,**k); Qs=suite(s,n,[(0,r(tx=9,nx=16,nz=-24,hz=-.05,sL=12,oL=26,eL=30)),(.2,r(tx=16,nx=26,nz=-20,hz=-.12,sL=16,oL=30,eL=34),.6,'ez')],seed=7,vie=.7); AS,_=tenue(s,Qs,[(0,*KSF[-1][1:3])],None,dict(R=(-.9,.3,-.4)),(-1,0,0),auto=False)
    Ws=anime(c,Ps,**BG,wind=lambda t,q_: np.array([5+3*math.sin(t*3),5,7+7*math.sin(t*5+q_[0]*4)]),etoffe=1.3); Wt=anime(s,Qs,etoffe=1.); Mb=matrices_arme(Ws,Ax,(0,-.3,1),auto=False); Mh=matrices_arme(Wt,AS,(-1,0,0),auto=False); bl.A.mats(bl.obj('hbas',bl.mesh('hbas',hallebarde('bas',ZC_))),Mh)
    # le cône, tombé derrière, finit de rouler
    fin=np.array([B0[0]+.62,B0[1]-.75]); bl.A.mats(bl.obj('hhaut',bl.mesh('hhaut',hallebarde('haut',ZC_))),[T(fin[0],fin[1],.26+.10*abs(math.sin(min(1,max(0,t-CL)/.20)*math.pi))*(t>CL)*math.exp(-max(0,t-CL)*6))@RZ(28+16*(1-math.exp(-max(0,t-CL)*4)))@RY(94+7*math.sin(max(0,t-CL)*30)*math.exp(-max(0,t-CL)*7))@T(0,0,-(ZC_+.62)) for t in P.t])
    P.face(c,regard(dict(openL=.0,openR=.0,mouth='line',mw=.13,sm=-.1,feu=.8),((CL,dict(openL=.60,openR=.60,lid=.3,gx=.5)),(ET+.10,dict(gx=-.5,gy=.2,openL=.80,openR=.80)),(SO+.04,dict(gx=0,gy=0,openL=1.,openR=1.,feu=.30,ba=0,brow=.03,mouth='smile',mw=.25,mo=.6,sm=.7,blush=.5)),(SO+.46,dict(openR=0.,openL=1.,ba=4)),(SO+.66,dict(openR=1.))))); hd=P.pts(Ws,'head',(0,-.15,.2),3.)
    P.camk([(0,(.34,-3.75,.62),lambda t: hd(t)*.7+np.array([.20,.4,1.35])*.3+[-.06,0,0],46,-3),(SO-.10,(.26,-3.45,.74),lambda t: hd(t)*.8+np.array([.10,.4,1.40])*.2+[-.10,0,.02],44,0,'ez'),(P.dur,(.16,-2.95,.92),lambda t: hd(t)+[-.13,0,.06],41,3,'ez')],foc=lambda t: hd(t),fs=2.4,secousses=[(CL,1.1,.3)],hand=.4)
    fk=lambda t: 1-ease(t,ET,SO+.03); S_=lame_objet(P,Mb,fk,e=52,k=lambda t: max(.0,fk(t))*(1+.10*fx.noise1(t*20,3)),sil=None,z=(1.05,1.0)); la=bpy.data.objects['lame']; w=bl.obj('lameb',bl.mesh('lameb',lame_blanche(True))); bl.A.mats(w,Mb); bl.A.hide(la,[1. if t<SO-.08 else 0. for t in P.t]); bl.A.hide(w,[0. if t<SO-.08 else 1. for t in P.t])
    # le feu quitte la lame et rentre dans la bougie : sa flamme redevient grande (raccord avec s38)
    from props import comete; from mats import hx
    gf=SO-.04; [bl.A.hide(o,[1. if t>=gf else 0. for t in P.t]) for o in fx.flamme_heros('pfl',n,.75,.15,c.ex['cand'],T(0,0,.412),seed=4,size=[.22+.78*back(t,gf,gf+.36,2.6) for t in P.t])]; bl.A.hide(c.ex['flam'],[1. if t<gf else 0. for t in P.t])
    wk=P.pts(c.Mb,None,(0,0,.45),0); comete(P,lambda t: S_.pt(t,(0,0,.85)),wk,ET+.02,gf+.01,.9,.28,lum=22,ez=1.2,cote=(-.2,-.3,1.)); l=bl.light('POINT','pfl',34.,hx('#ffa648'),shadow_soft_size=.10); l.parent=c.ex['cand']; l.matrix_local=bl.MX(T(0,-.10,.70)); fx.lumiere(l,[34*ease(t,gf,gf+.20)*(1+.13*fx.noise1(t*11,2)) for t in P.t])
    etincelles(P,CL,(*fin,.05),46,(0,-.2,1),1.,(1.2,4.2),seed=6,nom='cl'); fx.braises(150,lambda r,t: tuple(np.array(S_.pt(min(t,SO),(0,0,r.uniform(.2,1.3))))+[r.uniform(-.08,.08) for _ in range(3)]),lambda r,q_,t: (r.uniform(-.2,.5),r.uniform(-.2,.2),r.uniform(.3,1.3)),n,seed=5,size=(.003,.010),t0=ET,life=(.6,1.4)); fx.braises(150,lambda r,t: (r.uniform(-1.8,2.0),r.uniform(-1.4,3.4),r.uniform(1.4,3.6)),lambda r,q_,t: (r.uniform(-.3,.3),r.uniform(-.2,.2),r.uniform(-1.0,-.25)),n,seed=3,size=(.003,.009),t0=-.8,life=(1.,2.2)); bouffees(9,lambda r,t: tuple(S_.pt(t,(0,0,r.uniform(.3,1.2)))),lambda r,q_,t: (r.uniform(-.1,.1),0,r.uniform(.2,.6)),n,mat='fumeeb',seed=5,size=(.05,.11),grow=1.6,life=(.4,.8),t0=SO-.14,t1=SO+.2,op=.35)
    contre(P,((230,'#6f95ff',(-2.6,4.6,3.2),.6),(250,'#7fa4ff',(3.0,5.0,3.6),.6),(lambda t: 10+42*ease(t,ET,SO+.1),'#ffc890',(.95,-2.3,2.0),.5),(lambda t: 26*ease(t,ET,SO+.1),'#a9c4ff',(-1.7,-1.7,2.0),.5)))
    finition(P,dict(),chocs=[(CL,(*fin,.05),.26)],rais=(lambda t: S_.pt(t,(0,0,.7)),lambda t: .09*max(0,fk(t)),2.2)); return P

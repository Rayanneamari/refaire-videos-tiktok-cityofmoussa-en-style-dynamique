"""La crêperie d'Yvon, de l'intérieur : grande cheminée de granit, comptoir, lustre-roue, fenêtres de nuit. Fond : +y (cheminée) ; la caméra est côté -y."""
from combat import *
from cast2 import *
import ville
XG,XD_,YF,YA,HP=-4.3,4.3,3.7,-4.6,3.55           # murs gauche/droite, fond, avant, hauteur du plafond
FO=dict(w=2.25,h=1.98,y=2.62)                     # ouverture du foyer : largeur, hauteur, plan de façade
def mats_creperie():
    ville.town_mats()
    M('tomette','#b77f55',rough=.36,coat=.34,noise=(16,.35),vary=.34,varys=.9); M('jointT','#5a4636',rough=.8,noise=(20,.5)); M('chaux','#e6cfa6',rough=.92,noise=(5,.22),vary=.04); M('granitC','#a8a092',rough=.78,noise=(11,.50),vary=.26,varys=.7); M('fumeC','#1b1416',rough=.96,noise=(8,.6)); M('brique','#82533c',rough=.88,noise=(12,.6),vary=.34,varys=.8)
    M('poutre','#6e4a2c',rough=.62,coat=.05,noise=(7,.45),vary=.18); M('lambris','#a3713f',rough=.46,coat=.22,noise=(9,.40),vary=.20,varys=.8); M('bleuC','#27507c',rough=.42,coat=.35,noise=(9,.20),vary=.08); M('cuivre','#e07b3c',rough=.20,metal=1.,noise=(14,.12)); M('ferC','#23222a',rough=.42,metal=.8,noise=(18,.4)); M('faience','#f3ead8',rough=.16,coat=.8); M('faienceb','#2c5aa0',rough=.16,coat=.8); M('faiencej','#e2a531',rough=.16,coat=.8)
    M('braiseC','#ff5a12',rough=.8,emi='#ff4a0a',emi_k=7.); M('cendre','#4a4346',rough=.98,noise=(20,.6)); M('buche','#2c1c17',rough=.95,noise=(14,.7)); M('verreN','#16264f',rough=.10,coat=1.,emi='#2a55c4',emi_k=.85); M('ardoise','#23292c',rough=.85,noise=(8,.3)); M('oignon','#c65a7c',rough=.30,coat=.45,vary=.2,varys=.4); M('paille','#d3a659',rough=.8,noise=(30,.4)); M('bouteille','#2f6b3c',rough=.08,coat=1.); M('confiC','#b3202a',rough=.12,coat=1.); M('miel','#d98a1c',rough=.12,coat=1.)
    if 'vichyR' not in mats.TXA:
        a=np.zeros((64,64,3),np.uint8); a[:]=(250,242,226); a[:32,:32]=(204,52,44); a[32:,:32]=(232,150,138); a[:32,32:]=(232,150,138); Tx('vichyR',a)
    M('vichyR','#ffffff',rough=.82,sheen=.25,tex='vichyR',uvs=6.); crepe_mats(); M('alu','#c9ced6',rough=.24,metal=1.); M('baki','#2a1d1b',rough=.35,coat=.4); menu_tex()
def poutre(L,w=.26,h=.28,seed=0,mat='poutre'):
    """vieille poutre le long de x, un peu tordue, arêtes usées"""
    r=random.Random(seed); a,b=r.uniform(-.02,.02),r.uniform(0,6); return soft(L,w,h,.045,mat,18,fn=lambda p: np.stack([p[:,0],p[:,1]+.018*np.sin(p[:,0]*1.7+b)+a*p[:,0]*.2,p[:,2]+.022*np.sin(p[:,0]*1.3+b*2)],1))
def tomettes(w,d,s=.40,seed=2):
    r=random.Random(seed); g=[box(w,d,.06,0,1,'jointT').at(0,0,-.045)]; tl=[soft(s-.022,s-.022,.05,.016,'tomette',4,(0,0,.003)) for _ in range(1)][0]; nx,ny=int(math.ceil(w/s)),int(math.ceil(d/s))
    for i in range(nx):
        for j in range(ny): g.append(tl.copy().rx(r.uniform(-.7,.7)).ry(r.uniform(-.7,.7)).at(-w/2+(i+.5)*w/nx,-d/2+(j+.5)*d/ny,-.024+r.uniform(-.004,.003)))
    return join(g)
def assiette(k=0,r=.15):
    """assiette de faïence, décor bleu et jaune, dans le plan xz face à -y"""
    g=[lathe([(0,.012),(r*.62,.010,.01),(r*.70,.022,.01),(r*1.0,.034,.006),(r*.99,.042,.004),(r*.68,.030,.01),(r*.60,.018,.01),(0,.020)],40,'faience'),torus(r*.955,.0042,44,6,'faienceb').at(0,0,.0385),torus(r*.70,.0030,40,6,'faiencej').at(0,0,.029)]
    for i in range(12): a=2*math.pi*i/12; g.append(sphere(.0085,8,'faienceb' if i%2 else 'faiencej',1,1,.35).at(r*.83*math.cos(a),r*.83*math.sin(a),.0352))
    if k%3==0: g+=[sphere(.020,10,'faiencej',1,1,.25).at(0,0,.021)]+[sphere(.017,10,'faienceb',1.4,.75,.22).rz(60*i).at(.036*math.cos(math.radians(60*i)),.036*math.sin(math.radians(60*i)),.021) for i in range(6)]
    elif k%3==1: g+=[torus(.034+.017*i,.0036,30,6,'faienceb').at(0,0,.0225) for i in range(3)]
    else: g+=[lock((0,-.055,.022),(.0,0,.024),(.0,.055,.022),.018,'faienceb',9,8,.3),*[lock((0,-.02+.03*i,.023),(s*.03,.0+.03*i,.024),(s*.055,.022+.03*i,.022),.010,'faienceb' if i else 'faiencej',7,6,.3) for i in range(2) for s in (-1,1)]]
    return join(g).rx(90)
def fenetre(w=1.05,h=1.25,rid=True,volet=0.):
    """fenêtre de nuit à petits carreaux, encadrement de pierre, rideaux à carreaux ; face vers -y, bas à z=0"""
    g=[box(w,.02,h,0,1,'verreN').at(0,-.022,h/2)]+[box(.035,.05,h,.008,1,'bleuC').at(x,-.045,h/2) for x in np.linspace(-w/2,w/2,4)]+[box(w+.04,.05,.035,.008,1,'bleuC').at(0,-.045,z) for z in np.linspace(0,h,4)]
    g+=[soft(.20,.24,.33,.03,'granitC',5).at(s*(w/2+.11),.02,.17+k*.34) for s in (-1,1) for k in range(int(h/.34)+1)]+[soft(w+.66,.26,.24,.04,'granitC',8,fn=lambda p: np.stack([p[:,0],p[:,1],p[:,2]+.05*(1-(p[:,0]/(w/2+.33))**2)],1)).at(0,.02,h+.13),soft(w+.62,.34,.09,.03,'granitC',6).at(0,-.02,-.05)]
    if rid:
        g+=[tube([(-w/2-.12,-.13,h+.02),(w/2+.12,-.13,h+.02)],.014,8,'brass'),sphere(.026,10,'brass').at(-w/2-.13,-.13,h+.02),sphere(.026,10,'brass').at(w/2+.13,-.13,h+.02)]
        for s in (-1,1):
            u=np.linspace(0,1,30); v=np.linspace(0,1,16); U,V=np.meshgrid(u,v,indexing='ij'); k=1-.52*np.exp(-((V-.62)/.20)**2); X=s*(w/2+.10-(w*.40)*U*k); Y=-.13+.030*np.sin(U*24)*(.6+.4*V); Z=h*(1-V*1.03)+.01; P_=np.stack([X,Y,Z],2); N=np.cross(np.gradient(P_,axis=0),np.gradient(P_,axis=1)); N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-9); inv=N[...,1].mean()>0; N*=-1 if inv else 1; n,m=30,16; q=(np.arange(n-1)[:,None]*m+np.arange(m-1)[None]).ravel(); t=np.concatenate([np.stack([q,q+m,q+m+1],1),np.stack([q,q+m+1,q+1],1)]); t=t[:,::-1] if inv else t; g+=[Mesh(P_,N,np.stack([U*w*.9,V*h],2),t,'vichyR'),torus(.075,.011,20,8,'brass').rx(18).at(s*(w/2+.02-(w*.12)),-.13,h*.36)]
    return join(g)
def porte_c(w=1.15,h=2.15):
    """porte bleue à pentures de fer, barre et deux gros verrous ; face vers -y"""
    g=[soft(w/5-.008,.09,h,.012,'bleuC',5).at(-w/2+(i+.5)*w/5,0,h/2) for i in range(5)]+[box(w*.92,.03,.085,.010,1,'ferC').at(0,-.055,z) for z in (.40,1.72)]+[sphere(.022,10,'ferC',1,.6,1).at(x,-.075,z) for z in (.40,1.72) for x in np.linspace(-w*.40,w*.40,6)]+[poutre(w+.42,.10,.15,5).at(0,-.13,1.10)]+[box(.07,.16,.22,.015,1,'ferC').at(s*(w/2+.10),-.09,1.10) for s in (-1,1)]
    g+=[join([box(.30,.03,.10,.01,1,'ferC'),tube([(-.16,-.035,0),(.20,-.035,0)],.022,10,'brass'),sphere(.034,12,'brass').at(-.02,-.075,0)]).at(w*.26,-.06,z) for z in (.78,1.46)]+[soft(.24,.26,.36,.035,'granitC',5).at(s*(w/2+.15),.0,.18+k*.37) for s in (-1,1) for k in range(6)]+[soft(w+.70,.28,.30,.05,'granitC',8,fn=lambda p: np.stack([p[:,0],p[:,1],p[:,2]+.07*(1-(p[:,0]/(w/2+.35))**2)],1)).at(0,0,h+.17)]; return join(g)
def chaise_c(seed=0):
    r=random.Random(seed); g=[lathe([(0,0),(.20,0,.02),(.215,.022,.012),(.20,.045,.012),(0,.036)],26,'paille').at(0,0,.44),torus(.205,.018,28,8,'lambris').at(0,0,.455)]
    for x,y in ((-.16,-.15),(.16,-.15),(-.155,.16),(.155,.16)): g.append(tube([(x*1.22,y*1.22,0),(x*1.08,y*1.08,.24),(x,y,.46)],[.018,.022,.020],9,'lambris'))
    g+=[tube([(x,.16,.44),(x*1.05,.20,.72),(x*1.02,.23,.98)],[.020,.021,.016],9,'lambris') for x in (-.155,.155)]+[tube([(-.16,.17+.05*i,.60+.165*i),(0,.20+.05*i,.625+.165*i),(.16,.17+.05*i,.60+.165*i)],.036,10,'lambris',flat=.34,up=(0,1,0)) for i in range(3)]+[tube([(-.18,y,.20),(.18,y,.20)],.012,7,'lambris') for y in (-.165,.175)]+[sphere(.024,10,'lambris').at(x*1.02,.232,.985) for x in (-.155,.155)]; return join(g)
def table_c(seed=0,crepe_=True,vide=False):
    """table ronde, nappe à carreaux, assiette, bol, bougeoir éteint"""
    from acte1 import nappe
    r=random.Random(seed); g=[lathe([(0,.70),(.46,.70,.01),(.47,.73,.01),(.46,.755,.008),(0,.755)],44,'lambris'),lathe([(0,0),(.26,0,.02),(.25,.05,.02),(.07,.10,.03),(.055,.40,.02),(.08,.66,.02),(0,.70)],26,'lambris'),nappe(.465,.60,71,'vichyR').at(0,0,.762)]
    if vide: return join(g)
    g+=[assiette(seed,.14).rx(-90).at(-.17,-.10,.77),lathe([(0,0),(.035,0,.005),(.062,.03,.02),(.076,.075,.003),(.070,.076,.003),(.055,.034,.02),(0,.014)],26,'faience').at(.17,-.16,.772),torus(.073,.0032,30,6,'faienceb').at(.17,-.16,.845)]
    if crepe_: crepe_mats(); g.append(crepe_geo(.115,7,28).at(-.17,-.10,.808))
    return join(g)
def cheminee():
    """grande cheminée bretonne : piédroits et arrière-voussure de granit, linteau de chêne, hotte à la chaux, contrecœur noirci"""
    w,h,yf=FO['w'],FO['h'],FO['y']; r=random.Random(5); g=[]
    for s in (-1,1):
        z=.10
        for k in range(6):
            hh=(h-.10)/6; q=.50+(.08 if k%2 else 0)+(.05 if k in(0,5) else 0); g.append(soft(q,.98,hh-.014,.045,'granitC',7).rz(r.uniform(-1,1)).at(s*(w/2+.25),yf+.50+r.uniform(-.015,.015),z+hh/2)); z+=hh
        g.append(soft(.66,1.10,.17,.05,'granitC',8,fn=lambda p,s=s: np.stack([p[:,0]*(1+.10*np.clip(p[:,2]/.08,-1,1)),p[:,1],p[:,2]],1)).at(s*(w/2+.23),yf+.50,h+.07))
        for k in range(5): g.append(soft(.16,1.0,(h-.1)/5-.01,.02,'brique',5).at(s*(w/2+.02),yf+.62,.10+(k+.5)*(h-.1)/5))
    for j in range(13):                                                       # contrecœur de briques, de plus en plus noir vers le haut
        for i in range(-1,8):
            x=-w/2-.05+(i+(.5 if j%2 else 0))*.33
            if abs(x)<w/2+.12: g.append(tint(soft(.312,.10,.150,.014,'brique',4).rz(r.uniform(-1,1)).at(x,YF-.10+r.uniform(-.01,.01),.10+(j+.5)*.165),lambda v: np.clip(1.05-.62*np.clip((v[:,2:3]-.15)/1.4,0,1)-.30*np.exp(-(v[:,0:1]/.65)**2),.10,1)*np.ones(3)))
    g+=[box(w+.6,.05,2.6,0,1,'fumeC').at(0,YF-.02,1.3),soft(w+1.35,1.75,.13,.045,'granitC',10,fn=lambda p: np.stack([p[:,0],p[:,1]-.10*(1-(p[:,0]/(w/2+.68))**2)*(p[:,1]<0),p[:,2]],1)).at(0,yf+.34,.045)]
    g.append(soft(w+1.30,.42,.40,.055,'poutre',22,(.0,.01,.01),lambda p: np.stack([p[:,0],p[:,1]+.012*np.sin(p[:,0]*3),p[:,2]+.055*(1-(p[:,0]/(w/2+.65))**2)+.01*np.sin(p[:,0]*5)],1)).at(0,yf+.12,h+.34))
    g+=[box(w+.7,.70,.05,0,1,'fumeC').at(0,YF-.35,h+.90)]+[box(.05,.95,1.0,0,1,'fumeC').at(s*(w/2+.30),yf+.60,h+.40) for s in (-1,1)]
    g+=[soft(w+1.62,.60,.075,.028,'poutre',18).at(0,yf-.02,h+.60),soft(w+1.44,.42,.05,.02,'lambris',12).at(0,yf+.02,h+.545)]
    H_=HP-h-.60; g.append(soft(w+1.10,.92,H_+.06,.05,'chaux',18,fn=lambda p: np.stack([p[:,0]*(1-.26*np.clip((p[:,2]+H_/2)/H_,0,1)**.8),(p[:,1]-.46)*(1-.30*np.clip((p[:,2]+H_/2)/H_,0,1))+.46,p[:,2]],1)).at(0,yf+.60,h+.62+H_/2))
    g.append(tint(soft(w+.55,.030,.50,.012,'chaux',10,fn=lambda p: np.stack([p[:,0]*(1-.18*np.clip((p[:,2]+.25)/.5,0,1)),p[:,1],p[:,2]],1)).at(0,yf+.128,h+.86),lambda v: np.array([.62,.55,.52])*np.ones((len(v),1))) if False else sphere(.001,4,'chaux').at(0,yf+.6,h+.8))
    return join(g)
def dessus_cheminee():
    """sur la tablette : assiettes, bougeoirs, moka, horloge, sel et beurre ; au-dessus, râteau et spatule croisés"""
    z=FO['h']+.64; y=FO['y']-.06; g=[]
    for k,x in enumerate((-1.62,-1.27,.62,1.00)): g.append(assiette(k,.165).rx(-11).at(x,y+.16,z+.165))
    for x in (-.98,1.42): g.append(join([lathe([(0,0),(.075,0,.01),(.080,.015,.006),(.022,.04,.01),(.017,.12,.01),(.030,.15,.01),(.030,.17),(0,.165)],24,'brass'),candle(.20,.024,3).at(0,0,.165)]).at(x,y,z))
    g+=[cafetiere().sc(.80).rz(30).at(.30,y-.02,z)]
    g+=[join([soft(.34,.15,.36,.05,'bleuC',10,fn=lambda p: np.stack([p[:,0],p[:,1],p[:,2]+.07*np.clip(1-(p[:,0]/.17)**2,0,1)*(p[:,2]>0)],1)).at(0,0,.19),lathe([(0,.0),(.118,.0,.004),(.122,.012,.004),(.112,.020,.003),(0,.016)],36,'brass').rx(90).at(0,-.072,.22),cyl(.108,.004,0,34,'faience').rx(90).at(0,-.087,.22),tube([(0,-.094,.22),(.045,-.094,.27)],.0055,6,'ferC'),tube([(0,-.096,.22),(-.02,-.096,.30)],.0045,6,'ferC'),sphere(.010,8,'brass').at(0,-.096,.22)]+[box(.005,.006,.016,0,1,'ferC').at(0,-.092,.092).ry(30*i).at(0,0,.22) for i in range(12)]+[box(.40,.20,.03,.01,1,'lambris').at(0,0,.012)]).at(-.50,y+.05,z)]
    g+=[join([lathe([(0,0),(.075,0,.01),(.088,.02,.02),(.088,.11,.02),(.070,.14,.01),(.074,.155,.004),(0,.155)],28,'faience'),torus(.0885,.0045,30,6,'faienceb').at(0,0,.045),torus(.0885,.0045,30,6,'faienceb').at(0,0,.105),lathe([(0,.0),(.068,.0,.006),(.055,.03,.01),(.012,.042,.004),(.016,.06,.006),(0,.066)],24,'lambris').at(0,0,.156)]).at(.06,y-.02,z)]
    zz=FO['h']+1.12; ax=lambda g_,a: g_.ry(a); yy=FO['y']+.075
    g+=[join([tube([(0,0,-.42),(0,0,.30)],.013,10,'lambris'),tube([(-.12,0,.31),(.12,0,.31)],.016,10,'lambris')]).ry(48).at(0,yy,zz),join([tube([(0,0,-.42),(0,0,.05)],.013,10,'lambris'),soft(.060,.010,.40,.005,'lambris',6).at(0,0,.22)]).ry(-48).at(0,yy-.03,zz)]; return join(g)
def buches():
    r=random.Random(3); g=[]
    for x,y,z,a,L,rr in ((-.10,0,.20,4,1.05,.080),(.06,.16,.205,-7,1.00,.085),(-.02,.08,.335,11,.92,.075),(.30,-.02,.30,38,.55,.050)):
        q=lathe([(0,-L/2),(rr*.94,-L/2,.012),(rr*1.04,-L/2+.10,.03),(rr*.96,0,.05),(rr*1.05,L/2-.12,.03),(rr*.92,L/2,.012),(0,L/2)],16,'buche').ry(90); q=deform(q,lambda v: v+np.stack([0*v[:,0],.010*np.sin(v[:,0]*17+v[:,2]*30),.010*np.sin(v[:,0]*13+v[:,1]*30)],1)); g.append(q.rz(a).at(x,y,z)); g+=[cyl(rr*.72,.004,0,16,'paille').ry(90*s).at(s*L/2,0,0).rz(a).at(x,y,z) for s in (-1,1)]
    for i in range(70): x=r.gauss(0,.30); y=r.gauss(.08,.13); g.append(sphere(r.uniform(.022,.050),7,'braiseC' if r.random()<.62 else 'cendre',1.2,1,.7).at(x,y,.035+r.uniform(0,.05)*max(0,1-abs(x))))
    g.append(lathe([(0,.045),(.35,.032,.05),(.66,0)],30,'cendre').at(0,.08,0).sc(1,.62,1))
    for s in (-1,1): g+=[tube([(s*.42,-.26,.0),(s*.42,-.26,.40)],.020,10,'ferC'),sphere(.042,14,'brass').at(s*.42,-.26,.43),tube([(s*.42,-.26,.14),(s*.42,.05,.12),(s*.42,.30,.12)],.018,8,'ferC'),tube([(s*.53,-.28,.0),(s*.42,-.26,.10),(s*.31,-.28,.0)],.018,8,'ferC')]
    return join(g)
def comptoir():
    """le long du mur gauche : façade de bois à panneaux, plaque de zinc, deux billigs, piles de crêpes"""
    crepe_mats(); r=random.Random(7); L=3.9; g=[soft(L,.78,.075,.025,'cuivre',16).at(0,0,1.02),box(L-.10,.62,.96,.01,1,'poutre').at(0,.04,.49)]
    for i in range(6): x=-L/2+.38+i*.63; g+=[soft(.52,.05,.66,.022,'lambris',8).at(x,-.30,.50),soft(.38,.045,.50,.030,'bleuC',8).at(x,-.325,.50)]
    g+=[box(L-.04,.72,.10,.02,1,'poutre').at(0,.0,.05),tube([(-L/2+.05,-.47,.17),(L/2-.05,-.47,.17)],.020,10,'brass')]+[tube([(x,-.34,.17),(x,-.47,.17)],.014,8,'brass') for x in (-1.7,-.6,.6,1.7)]
    for x in (-1.18,-.30): g+=[lathe([(0,0),(.30,0,.02),(.33,.05,.02),(.335,.09,.01),(.31,.105,.008),(0,.105)],44,'ferC').at(x,-.02,1.06),torus(.335,.010,44,8,'brass').at(x,-.02,1.12)]
    g+=[crepe_geo(.27).at(-1.18,-.02,1.172)]
    for i in range(22): g.append(crepe_geo(.25,6,26).rz(r.uniform(0,360)).at(.48+r.uniform(-.02,.02),.04+r.uniform(-.02,.02),1.07+i*.0175))
    for i in range(12): g.append(crepe_geo(.21,6,26).rz(r.uniform(0,360)).at(.98+r.uniform(-.015,.015),-.05+r.uniform(-.015,.015),1.085+i*.0175))
    g+=[assiette(1,.26).rx(-90).at(.48,.04,1.055),assiette(2,.23).rx(-90).at(.98,-.05,1.060)]
    for i,(x,m) in enumerate(((1.36,'confiC'),(1.52,'miel'),(1.68,'confiC'))): g.append(join([cyl(.060,.13,.014,20,m),cyl(.056,.032,.008,20,'vichyR').at(0,0,.128)]).at(x,.12,1.06))
    g+=[lathe([(0,0),(.09,0,.02),(.19,.11,.05),(.205,.19,.01),(.187,.19,.01),(.16,.11,.05),(0,.05)],32,'faience').at(-1.66,.02,1.06),torus(.2035,.005,40,6,'faienceb').at(-1.66,.02,1.235),tube([(-1.66,.02,1.16),(-1.56,-.12,1.44)],.012,8,'lambris')]; return join(g)
def etagere():
    """derrière le comptoir : trois planches, bouteilles, bols, casseroles de cuivre pendues"""
    r=random.Random(9); L=3.6; g=[]
    for k,z in enumerate((1.62,2.02,2.42)):
        g+=[soft(L,.30,.055,.018,'poutre',14).at(0,0,z)]+[tube([(x,-.10,z-.02),(x,.13,z-.20)],.016,8,'ferC') for x in (-1.5,0,1.5)]; x=-L/2+.16
        while x<L/2-.14:
            q=r.random()
            if k==0 and q<.55: g+=[join([lathe([(0,0),(.035,0,.005),(.060,.03,.02),(.072,.072,.003),(.066,.073,.003),(.052,.032,.02),(0,.014)],22,'faience'),torus(.070,.0032,26,6,'faienceb' if r.random()<.6 else 'faiencej').at(0,0,.070)]).at(x,-.02,z+.028+j*.030) for j in range(r.randint(2,4))]; x+=.19
            elif k==1 and q<.6: g.append(join([lathe([(0,0),(.045,0,.008),(.048,.02,.01),(.048,.18,.03),(.018,.25,.02),(.017,.31,.004),(0,.31)],20,r.choice(('bouteille','miel','confiC'))),cyl(.0195,.035,.004,12,'paille').at(0,0,.30),box(.058,.004,.075,.001,1,'faience').at(0,-.047,.10)]).at(x,r.uniform(-.03,.03),z+.028)); x+=.13
            elif k==2 and q<.6: g.append(assiette(r.randrange(3),.135).rx(-10).at(x+.05,.06,z+.165)); x+=.30
            else: g.append(join([lathe([(0,0),(.060,0,.01),(.066,.02,.015),(.066,.12,.02),(.050,.145,.006),(.052,.16,.004),(0,.16)],22,r.choice(('faience','cuivre','faience'))),lathe([(0,0),(.050,0,.005),(.012,.022,.004),(0,.034)],18,'lambris').at(0,0,.16)]).at(x,0,z+.028)); x+=.18
    g.append(tube([(-L/2,-.16,1.50),(L/2,-.16,1.50)],.013,8,'ferC'))
    for i,(x,s) in enumerate(((-1.55,1.),(-1.22,.82),(-.93,.68),(.55,.7),(.86,.85),(1.22,1.05))): g.append(join([lathe([(0,0),(.135,0,.02),(.150,.02,.01),(.152,.085,.006),(.144,.086,.004),(.140,.022,.01),(0,.012)],34,'cuivre').rx(90).at(0,0,-.40),tube([(0,-.045,-.26),(0,-.055,-.12),(0,-.03,.0)],.011,8,'ferC',flat=.6),torus(.017,.005,14,6,'ferC').rx(90).at(0,-.025,.010)]).sc(s).at(x,-.17,1.49))
    return join(g)
def tresse(L=.75,seed=0,mat='oignon'):
    r=random.Random(seed); g=[tube([(0,0,0),(0,0,-L)],.012,7,'paille')]
    for i in range(int(L/.05)): a=i*2.4; rr=r.uniform(.042,.056); g.append(join([sphere(rr,14,mat,1,1,.86),tube([(0,0,rr*.7),(0,0,rr*1.7)],[.008,.003],6,'paille')]).at(math.cos(a)*.055,math.sin(a)*.055,-.08-i*.05))
    return join(g)
def lustre():
    """roue de charrette suspendue ; origine au crochet du plafond, la roue pend à -.86"""
    z=-.86; R=.86; g=[tube([(0,0,0),(0,0,-.40)],.014,8,'ferC'),torus(R,.050,60,12,'poutre').at(0,0,z),torus(R,.056,60,8,'ferC').at(0,0,z).sc(1,1,1) if False else torus(R+.030,.026,60,8,'ferC').at(0,0,z),lathe([(0,z-.11),(.05,z-.10,.01),(.10,z-.05,.02),(.11,z+.05,.02),(.06,z+.09,.01),(0,z+.10)],24,'poutre'),torus(.108,.012,28,8,'ferC').at(0,0,z)]
    for i in range(8): a=2*math.pi*i/8; g+=[tube([(math.cos(a)*.09,math.sin(a)*.09,z),(math.cos(a)*(R-.03),math.sin(a)*(R-.03),z)],.030,9,'poutre'),lathe([(0,z+.045),(.060,z+.045,.006),(.066,z+.062,.006),(.034,z+.066),(.032,z+.10,.004),(0,z+.10)],20,'brass').at(math.cos(a)*R,math.sin(a)*R,0),candle(.17,.030,i).at(math.cos(a)*R,math.sin(a)*R,z+.075)]
    for i in range(4): a=2*math.pi*(i+.5)/4; P_=[(math.cos(a)*R*k,math.sin(a)*R*k,-.38+(z+.38+.04)*k) for k in (0,1)]; n=12; g+=[torus(.026,.007,12,6,'ferC').sc(1,.62,1).rx(90).rz(90*(j%2)).xf(bl.look(np.array(P_[0])+(np.array(P_[1])-np.array(P_[0]))*(j+.5)/n,np.array(P_[1])+.001)@RX(90)) for j in range(n)]
    return join(g)
LUS=np.array([0.,.35,HP-.10])
def bougies_lustre(): return [(.86*math.cos(2*math.pi*i/8),.86*math.sin(2*math.pi*i/8),-.86+.255) for i in range(8)]
def menu_tex():
    if 'menuC' not in mats.TXA:
        from PIL import Image,ImageDraw,ImageFont
        W,H=700,980; im=Image.new('RGB',(W,H),(34,41,44)); d=ImageDraw.Draw(im); r=random.Random(1)
        for _ in range(260): x,y=r.randrange(W),r.randrange(H); q=r.randrange(38,58); d.line([(x,y),(x+r.randrange(40,190),y+r.randrange(-14,14))],fill=(q,q+7,q+9),width=r.randrange(1,5))
        F_=lambda s: ImageFont.truetype('/home/user/anime/fonts/PatrickHand.ttf',s)
        for t,y,s,c in (('CHEZ YVON',40,118,(255,214,120)),('beurre sucre',235,92,(244,240,228)),('beurre salé',345,92,(244,240,228)),('caramel',455,92,(244,240,228)),('tout retourné',565,92,(255,150,110)),('soupe tiède',700,74,(150,170,176)),('(on souffle pas)',785,64,(150,170,176))): f=F_(s); d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=c)
        d.line([(110,205),(590,197)],fill=(255,214,120),width=6); d.line([(120,742),(580,738)],fill=(150,170,176),width=5); Tx('menuC',np.asarray(im))
    M('menuC','#ffffff',rough=.8,tex='menuC',uvs=(1/.62,1/.87))
def ardoise_menu():
    q=box(.62,.02,.87,0,1,'menuC',faces=['-y']); q.uv=np.stack([q.v[:,0]+.31,q.v[:,2]+.435],1).astype(F); return join([q,box(.70,.03,.95,.01,1,'lambris').at(0,.025,0)]+[box(.045,.05,.97,.012,1,'lambris').at(s*.335,0,0) for s in (-1,1)]+[box(.71,.05,.045,.012,1,'lambris').at(0,0,s*.465) for s in (-1,1)])
class Salle: pass
def salle(P,avant=False,feu=True,plafond=True,tables=((-1.55,-1.7,0),(1.75,-1.35,1),(2.55,1.15,2)),lustre_=True):
    """monte la salle ; renvoie un objet compatible avec foule() (hab, cb, pf, fm)"""
    mats_creperie(); combat_mats() if 'feuR' not in mats.DEF else None; D=Salle(); D.fm=bl.mesh('flame',flame_mesh()); D.pf=[]; D.toits=[]; mk=lambda n,f,m=None: bl.obj(n,bl.mesh(n,cache('cr_'+n,f)),M=np.eye(4) if m is None else m); W,Dp=XD_-XG,YF-YA
    D.sol=mk('solC',lambda: tomettes(W+.2,Dp+.2),T(0,(YF+YA)/2,0))
    def mur_nu(L,seed):
        r=random.Random(seed); g=[box(L,.10,HP,0,1,'chaux').at(0,.05,HP/2)]
        n=int(L/.30)
        for i in range(n): g.append(soft(L/n-.010,.045,.96,.012,'lambris',5).at(-L/2+(i+.5)*L/n,-.022,.52))
        g+=[soft(L,.10,.085,.022,'poutre',12).at(0,-.045,1.04),box(L,.07,.13,.02,1,'poutre').at(0,-.04,.065)]
        for i in range(5):                                                     # pierres qui percent sous l'enduit
            x,z=r.uniform(-L/2+.6,L/2-.6),r.uniform(1.6,HP-.5)
            pl=[]
            for k in range(40):                                                # jamais deux pierres l'une sur l'autre (faces confondues = noir)
                w,h=r.uniform(.24,.40),r.uniform(.14,.21); a,b=x+r.uniform(-.42,.42),z+r.uniform(-.26,.26)
                if len(pl)>=5 or any(abs(a-c)<(w+e)/2+.02 and abs(b-d)<(h+f_)/2+.02 for c,d,e,f_ in pl): continue
                pl.append((a,b,w,h)); g.append(soft(w,.075,h,.030,'granitC',5).ry(r.uniform(-2,2)).at(a,-.004-.003*len(pl),b))
        return join(g)
    D.mf=mk('murF',lambda: join([mur_nu(W,1),*[soft(.24,.16,HP,.035,'poutre',8).at(x,-.03,HP/2) for x in (XG+.12,-2.62,2.62,XD_-.12,)]]),T(0,YF,0)); D.mg=mk('murG',lambda: join([mur_nu(Dp,2),*[soft(.22,.16,HP,.035,'poutre',8).at(x,-.03,HP/2) for x in (-Dp/2+.12,0,Dp/2-.12)]]),T(XG,(YF+YA)/2,0)@RZ(90)); D.md=mk('murD',lambda: join([mur_nu(Dp,3),*[soft(.22,.16,HP,.035,'poutre',8).at(x,-.03,HP/2) for x in (-Dp/2+.12,-.95,Dp/2-.12)]]),T(XD_,(YF+YA)/2,0)@RZ(-90))
    if avant: D.ma=mk('murA',lambda: mur_nu(W,4),T(0,YA,0)@RZ(180))
    if plafond: D.pl=mk('plafond',lambda: join([box(W/14-.006,Dp,.06,.008,1,'lambris').at(-W/2+(i+.5)*W/14,0,HP+.10) for i in range(14)]+[poutre(W+.1,.24,.26,i).at(0,-Dp/2+.7+i*1.38,HP-.02) for i in range(6)]+[poutre(Dp,.30,.32,9).rz(90).at(0,0,HP-.20)]),T(0,(YF+YA)/2,0))
    D.ch=mk('cheminee',cheminee); mk('dessusC',dessus_cheminee); mk('buches',buches,T(0,YF-.55,.10)); mk('comptoir',comptoir,T(XG+1.02,-.55,0)@RZ(90)); mk('etagere',etagere,T(XG+.20,-.55,0)@RZ(90)); D.porte=mk('porteC',porte_c,T(XD_-.02,-1.95,0)@RZ(-90)); D.fen=[mk('fenetreC',fenetre,T(XD_-.02,1.35,1.18)@RZ(-90)),mk('fenetreC',fenetre,T(XG+.02,2.20,1.18)@RZ(90))]; mk('menu',ardoise_menu,T(-2.05,YF-.20,1.72)@RX(-3)); mk('tresse',lambda: tresse(.80,1),T(1.98,FO['y']+.02,HP-.62)); mk('tresse',lambda: tresse(.80,1),T(2.16,FO['y']+.10,HP-.70)@RZ(70)); mk('tresse2',lambda: tresse(.62,2,'paille'),T(-1.90,FO['y']+.05,HP-.66))
    D.tab=[]; ch=bl.mesh('chaiseC',cache('cr_chaise',chaise_c)); D.chaises=[]
    for i,(x,y,k) in enumerate(tables or ()):
        D.tab.append(mk('tableC%d'%k,lambda k=k: table_c(k),T(x,y,0)@RZ(k*40))); r=random.Random(k)
        for a in (20+k*50,150+k*35,265+k*20): q=math.radians(a); D.chaises.append(bl.obj('chaise',ch,M=T(x+.78*math.cos(q),y+.78*math.sin(q),0)@RZ(a-90+r.uniform(-14,14))))
    if lustre_:
        D.lus=mk('lustreC',lustre,T(*LUS)); D.lf=[bl.obj('lf',D.fm,D.lus,T(*p)@S(.75)) for p in bougies_lustre()]; [fx.flicker(f,P.n,T(*bougies_lustre()[i])@S(.75),i) for i,f in enumerate(D.lf)]
    if feu:
        D.feu=[]
        for i,(x,y,h,r_) in enumerate(((-.26,.02,.62,.17),(.02,.08,.88,.21),(.28,.05,.58,.16),(-.10,-.06,.42,.12),(.44,.10,.36,.10),(-.46,.10,.40,.11))): D.feu.append(fx.flamme_heros('feuC%d'%i,P.n,h,r_,None,T(x,YF-.52+y,.30),seed=i*5+1,speed=1.25,size=[max(1e-3,feu(t)) for t in P.t] if callable(feu) else None))
    return D
def lum_salle(P,D,feu=None,lust=None,nuit=1.,amb=.55,bord=1.):
    """lumière : foyer (fonction 0..1), lustre (fonction 0..1), lune bleue par les fenêtres, contre-jours"""
    n=P.n; feu=feu or (lambda t: 1.); lust=lust or (lambda t: 1.); w=bpy.data.worlds.new('int'); P.sc.world=w; b=w.node_tree.nodes.get('Background') if w.node_tree else None
    if b is None: w.use_nodes=True; b=w.node_tree.nodes['Background']
    b.inputs[0].default_value=(.105,.074,.070,1); b.inputs[1].default_value=amb; mats.haze(col=hx('#6b4028'),sun=hx('#ffc07a'),dens=.016,start=3.2,top=9.,max=.60,dir=(0,1,-.05)); L=[]
    def pt(nm,e,col,pos,r,f,s=0): l=bl.light('POINT',nm,e,hx(col),T(*pos),shadow_soft_size=r); fx.lumiere(l,[e*f(i/FPS)*(1+.16*fx.noise1(i/FPS*7.,s)+.07*fx.noise1(i/FPS*17,s+4)) for i in range(n)]); L.append(l); return l
    P.lfeu=pt('feuL',300,'#ff9348',(0,YF-1.10,.75),.26,feu,1); pt('feuL2',70,'#ffa75c',(0,FO['y']-.55,.55),.22,feu,2); P.llus=pt('lusL',150,'#ffc684',(LUS[0],LUS[1]-.1,LUS[2]-.62),.30,lust,3); pt('lusL2',46,'#ffc080',(-2.6,-1.0,2.25),.30,lust,5); pt('lusL3',46,'#ffc080',(2.6,-1.2,2.25),.30,lust,7)
    if nuit: bl.light('AREA','luneD',170*nuit,hx('#6f97ff'),bl.look(np.array([XD_-.25,1.35,1.95]),np.array([.2,.4,.6])),size=1.05); bl.light('AREA','luneG',110*nuit,hx('#6f97ff'),bl.look(np.array([XG+.25,2.20,1.95]),np.array([.4,-.6,.5])),size=1.05)
    if bord: bl.light('AREA','bordC',46*bord,hx('#86a8ff'),bl.look(np.array([2.5,2.2,2.55]),np.array([0,.4,1.1])),size=.7)
    return L
PEUR=[dict(sR=150,oR=22,eR=64,sL=150,oL=22,eL=64,nx=8,tx=6),dict(sR=36,oR=2,eR=112,sL=36,oL=2,eL=112,nx=6,tx=8,hz=-.03),dict(sR=146,oR=20,eR=66,sL=8,oL=16,eL=44,nz=14),dict(sR=20,oR=10,eR=96,sL=28,oL=8,eL=100,tx=16,nx=-8,hz=-.12,gR=20,kR=36,gL=18,kL=34),dict(sR=-8,oR=16,eR=28,sL=12,oL=14,eL=40,nx=-10,nz=-12),dict(sR=44,oR=4,eR=104,sL=150,oL=20,eL=60,nz=-14,ty=5)]
def gens(D,hb=10,face=None,cle='gens',seed0=60):
    """dix habitants inquiets, un maillage chacun"""
    if not hasattr(D,cle):
        L=[]
        for k in range(hb):
            c=Char('%s%d'%(cle,k),habitant,seed=k+seed0,mk=False); c.arrondit(); q=pose(**PEUR[k%len(PEUR)]); c.face(**(face(k) if face else dict(mouth='open' if k%2 else 'wavy',mo=.35,mw=.16,ba=-14,brow=.06,openL=1.08,openR=1.08,gx=.3*(k%3-1)))); h=c.world(q)['head']; L.append((bl.mesh('%sm%d'%(cle,k),c.posed(q)),(h@np.array([0,.01,c.top-c.off['torso'][2]-c.off['head'][2],1.]))[:3]))
        setattr(D,cle,L)
    if not hasattr(D,'cbg'): D.cbg=[bl.mesh('cbg%d'%k,join([holder(.052),candle(.30,.052,k)])) for k in range(4)]
    return getattr(D,cle)
def public(P,L,boum=None,force=1.,flammes=1.,seed=0,face=None,cle='gens',vie=1.,cache_=None,gestes=None):
    """L : [(x,y,cap[,taille[,modèle]])] ; chacun respire, tremble, et saute en arrière à l'instant « boum »"""
    D=P.D; G=gens(D,face=face,cle=cle); r=random.Random(seed+31); n=P.n; O=[]
    for i,q in enumerate(L):
        x,y,cap=q[:3]; sz=q[3] if len(q)>3 else 1.; m,tp=G[(q[4] if len(q)>4 else i*7+seed)%len(G)]; ph=r.uniform(0,6.28); dl=r.uniform(.0,.09); rec=r.uniform(.10,.24)*force; Ms=[]; C=[]; o=bl.obj('gens',m)
        for k in range(n):
            t=k/FPS; b=math.sin(t*2.6+ph); dz=.006*b*vie; an=.7*b*vie+1.6*vie*fx.noise1(t*5.5,i+seed); ry=1.2*vie*fx.noise1(t*4.7,i+seed+40); sq=1.; bk=0.; gc=0.
            if gestes is not None: g_=gestes(i,t-dl); dz+=g_.get('dz',0.); an+=g_.get('an',0.); ry+=g_.get('ry',0.); sq*=g_.get('sq',1.); gc=g_.get('cap',0.)
            if boum is not None and t>boum+dl:
                u=t-boum-dl; dz+=max(0,1.35*u-4.9*u*u)*force; an+=-15*force*math.exp(-u*4.5)*math.cos(u*9.); bk=rec*eout(u,0,.30,3); sq=1-.10*force*math.exp(-max(0,u-.27)*13)*(u>.27)
            M_=T(x,y,0)@RZ(cap+gc)@T(0,bk,dz)@RX(an)@RY(ry)@S(sz*(1+(1-sq)*.5),sz*(1+(1-sq)*.5),sz*sq); Ms.append(M_); C.append((M_@np.array([*(tp+[0,0,.11]),1.]))[:3])
        C=fx.spring(np.array(C),3.2,.42) if n>1 else np.array(C); cb=bl.obj('cbg',D.cbg[i%4]); a0=r.uniform(0,360); Mc=[T(*p)@RZ(a0)@S(sz) for p in C]
        if n>1: bl.A.mats(o,Ms); bl.A.mats(cb,Mc)
        else: o.matrix_local=bl.MX(Ms[0]); cb.matrix_local=bl.MX(Mc[0])
        if flammes: f=bl.obj('fg',D.fm,cb); fx.flicker(f,n,T(0,0,.312)@S(1.15),1,i+seed,1.,None,1. if not callable(flammes) else [max(1e-3,flammes(t)) for t in P.t]); D.pf.append(f)
        O.append(o)
    return O
def nuee(P,n,pos,vel,t0,t1,mat='suieF',seed=0,size=(.3,.7),grow=2.,life=(1.2,2.),drag=.90,up=.15,op=1.,force=None,opf=None,zone=None):
    """nuage de suie : bouffées poussées par un champ de forces (force(p,v,t) -> accélération) ; opf(t) règle l'opacité de l'ensemble"""
    if 'suieF' not in mats.DEF: M('suieF',fumee_mat,teinte='#1d181f',a=1.,p=.95); M('suieG',fumee_mat,teinte='#3a2f33',a=.8,p=1.2)
    r=random.Random(seed); D_=1/FPS; L=[]
    for k in range(n):
        b=r.uniform(t0,t1); l=r.uniform(*life); p=np.array(pos(r,b),float); v=np.array(vel(r,p,b),float); s0=r.uniform(*size); a0=r.uniform(0,360); Ms=[]; O=[]; q=p.copy(); w=v.copy()
        for i in range(P.n):
            t=i*D_; u=(t-b)/l
            if 0<=u<=1: w=w*drag+(np.array([0,0,up])+(force(q,w,t) if force else 0))*D_; q=q+w*D_; s=s0*(.35+grow*u**.5); O.append(op*min(1,u*10)*(1-u)**1.1*(opf(t) if opf else 1.)*(zone(q,t) if zone else 1.))
            else: s=1e-3; O.append(0.)
            Ms.append(T(*q)@RZ(a0+70*max(0,min(1,u)))@S(s,s,s*.92))
        g=bouffee_m(k%5); g.mats=[mat]; o=bl.obj('nu%s%d_%d'%(mat,seed,k),bl.mesh('bouf_%s_%d'%(mat,k%5),g)); o.visible_shadow=False; bl.A.mats(o,Ms); bl.A.prop(o,'op',O); bl.A.hide(o,[1. if x>.03 else 0. for x in O]); L.append(o)
    return L

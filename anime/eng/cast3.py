"""Les Souffleurs de l'épisode 2 (le corps de cast.souffleur, d'autres têtes, d'autres chapeaux)."""
from cast import *
from cast import souffleur
def chapeau_accordeon(seed=0):
    """l'éteignoir enfoncé jusqu'au nez : trois plis d'accordéon, la pointe de travers ; origine au bord du chapeau"""
    K=[(.306,-.026),(.322,-.020,.008),(.306,.014,.012),(.276,.034,.012),(.268,.100,.012),(.292,.130,.012),(.262,.172,.012),(.284,.206,.012),(.246,.250,.012),(.262,.282,.012),(.196,.322,.014),(.210,.350,.012),(.138,.392,.014),(.150,.418,.010),(.082,.462,.012),(.042,.580,.01),(.046,.594,.008),(0,.606)]
    g=[lathe(K,56,'dsteel'),torus(.314,.014,56,10,'silver').at(0,0,-.008)]+[torus(r,.007,48,8,'silver').at(0,0,z) for r,z in ((.290,.130),(.282,.206),(.260,.282),(.208,.350))]+[torus(.040,.010,26,8,'silver').rx(90).at(0,0,.640)]
    def f(v): z=np.clip((v[:,2]-.24)/.36,0,1); a=np.arctan2(v[:,1],v[:,0]); return np.stack([v[:,0]+.17*z*z,v[:,1]+.05*z*z,v[:,2]-.10*z*z+.012*np.sin(a*3+seed)*np.clip(v[:,2]/.1,0,1)],1)
    return deform(join(g),f)
def souffleur2(P,niv=.8,joues=True,accordeon=False,e=14.,nom='souf',seed=0):
    """un des neuf : joues gonflables, et au besoin le chapeau de rechange (joint hat2, caché tant qu'on ne met pas hat à 0)"""
    import acte2 as A2
    c=Char(nom,souffleur,mk=False); c.arrondit()
    if joues:
        M('rosej','#f0b9b0',rough=.30,coat=.5)
        for q,d in ((-1,'R'),(1,'L')): c.joint('joue'+d,'head',(q*.140,-.100,.138)); c.add('joue'+d,sphere(1,30,'porc',.084,.084,.079),sphere(1.012,30,'rosej',z0=61,z1=90).rx(90).rz(q*20).rx(-6).sc(.084,.084,.079))
    if accordeon: c.joint('hat2','head',(0,.0,.205)); c.add('hat2',chapeau_accordeon(seed).ry(4))
    c.make(); A2.lanterne(P,c,niv,e=e); return c

# ================================================================ les neuf : corps commun, silhouettes, couleurs et chapeaux différents
def repeint(c,D):
    """remplace des matières dans tout le personnage"""
    for n in c.geo:
        G=[]
        for g in c.geo[n]: g=g.copy(); g.mats=[D.get(m,m) for m in g.mats]; G.append(g)
        c.geo[n]=G
def carrure(c,haut=1.,larg=1.,tete=(1.,1.,1.),bras=1.):
    """haut : longueur des jambes (la robe suit) ; larg : épaules et robe ; tete : proportions de la tête"""
    L=c.leg*(1-haut); c.leg*=haut; c.knee*=haut
    for d in 'RL':
        for n in ('leg','shin','foot'): c.off[n+d][2]*=haut
        for n in ('leg','shin'): c.geo[n+d]=[g.sc(1,1,haut) for g in c.geo[n+d]]
        c.off['arm'+d][0]*=larg; c.off['leg'+d][0]*=larg
        for n in ('arm','fore'): c.geo[n+d]=[g.sc(bras,bras,1) for g in c.geo[n+d]]
    c.off['torso'][2]*=haut; c.geo['robe']=[g.sc(larg,larg,haut) for g in c.geo['robe']]
    for n in ('torso','pel'): c.geo[n]=[g.sc(larg,larg,1) for g in c.geo[n]]
    c.off['lant'][1]*=.55+.45*larg; kx,ky,kz=tete; c.geo['head']=[g.sc(kx,ky,kz) for g in c.geo['head']]; w,d,h,zc=c.facebox; c.facebox=(w*kx,d*ky,h*kz,zc*kz); c.off['hat'][2]*=kz; c.H-=L; c.top=getattr(c,'top',2.42)-L
def cone_plie(H=1.,r0=.300,coude=.45,angle=0.,mat='dsteel',anneaux=(.40,.77),pomme=True,ventre=0.,seed=0):
    """éteignoir de hauteur H, qui peut se plier à partir de coude*H d'un angle donné ; base au bord"""
    z=np.linspace(0,1,34); pr=r0*(1-z)**1.02*(1+ventre*np.sin(math.pi*z)); pts=[(r0,-.030),(r0+.014,-.024,.006),(r0,.012,.010)]+[(max(.030,float(q))*.90,float(a)*H*.93+.030) for a,q in zip(z,pr)]+[(.036,H*.955,.010),(0,H*.985)]
    g=[lathe(pts,46,mat),torus(r0+.005,.013,52,10,'silver').at(0,0,-.012)]+[torus(max(.036,float(np.interp(a,z,pr))*.90+.004),.009,40,8,'silver').at(0,0,a*H*.93+.03) for a in anneaux]
    if pomme: g.append(sphere(.040,18,'silver').at(0,0,H*.995))
    m=join(g)
    if angle:
        s=np.linspace(0,H*1.06,220); th=np.radians(angle)*np.clip((s-coude*H)/(H*(1-coude)),0,1.05)**1.15; ds=s[1]-s[0]; X=np.cumsum(np.sin(th))*ds; Z=np.cumsum(np.cos(th))*ds
        def f(v): zz=np.clip(v[:,2],0,H*1.05); t=np.interp(zz,s,th); return np.stack([np.interp(zz,s,X)+v[:,0]*np.cos(t),v[:,1],np.interp(zz,s,Z)-v[:,0]*np.sin(t)+np.minimum(v[:,2],0)],1)
        m=deform(m,f)
    return m
TYPES=dict(
    chef=dict(rustine=True),
    bailleur=dict(coat='#3f2b66',doubl='#1d1236',haut=.92,larg=1.20,tete=(1.10,1.04,1.02),hat=dict(H=1.30,r0=.318,coude=.26,angle=168,anneaux=(.22,.44,.66)),lune=True,face=dict(lid=.42,low=.15,brow=.16,ba=-14,blush=1.1,my=-.54)),
    eternueur=dict(coat='#6a2638',doubl='#340f1d',haut=.86,larg=1.14,tete=(1.04,1.06,.96),hat=dict(H=.80,r0=.312,coude=.35,angle=34,anneaux=(.35,.62)),nez=True,echarpe='#d9a441',face=dict(blush=1.9,ba=12,brow=.02,my=-.60)),
    siffleur=dict(coat='#1f5560',doubl='#0c2830',haut=1.16,larg=.80,bras=.84,tete=(.84,.92,1.12),hat=dict(H=1.36,r0=.262,anneaux=(.25,.5,.75)),face=dict(blush=.9,mw=.07,mo=.12,ba=-2,my=-.56)),
    jumeau=dict(coat='#34508f',doubl='#e0b13c',haut=.42,larg=1.24,tete=(1.10,1.04,.90),hat=dict(H=.62,r0=.318,ventre=.35,anneaux=(.40,.70)),face=dict(blush=1.6,my=-.50)),
    ventru=dict(coat='#2f5a3f',doubl='#12291b',haut=.78,larg=1.42,tete=(1.08,1.04,.94),hat=dict(H=.92,r0=.318,ventre=.22,anneaux=(.3,.6)),face=dict(blush=1.5)),
    dandy=dict(coat='#7a4a24',doubl='#3a1f10',haut=1.02,larg=.94,tete=(.96,1.,1.),hat=dict(H=1.02,r0=.290,coude=.55,angle=-46),monocle=True,moust=True,face=dict(blush=1.)),
    gris=dict(coat='#4b5263',doubl='#20242f',haut=1.08,larg=1.02,tete=(1.,.98,1.05),hat=dict(H=1.20,r0=.300,coude=.58,angle=96,anneaux=(.18,.36,.54)),face=dict(blush=.7,ba=10)),
    prune=dict(coat='#7b2f5d',doubl='#3a1230',haut=.92,larg=1.08,tete=(1.03,1.,.97),hat=dict(H=.72,r0=.330,ventre=.42,anneaux=(.35,.65)),face=dict(blush=1.4)),
    dixieme=dict(coat='#12131c',doubl='#05060b',haut=.88,larg=.90,bras=.88,tete=(.92,.96,.96),hat=dict(H=1.10,r0=.345,anneaux=(.42,)),cape=True,face=dict(openL=0,openR=0,blush=.4,mouth='line',mw=.10)))
DIX=('dandy','siffleur','jumeau','ventru','dixieme','bailleur','eternueur','gris','jumeau','prune')
def mats_genre(genre):
    t=TYPES[genre]
    if 'coat' in t: M('nuit_'+genre,t['coat'],rough=.72,wax=False,sheen=.5,sheenc='#9fb0ea',bump='weave',bump_k=.3,bump_d=.003,uvs=9,vary=.12); M('nuit2_'+genre,t['doubl'],rough=.7,wax=False,sheen=.4)
def sbires(D,poses,cle='sbi',genres=DIX,face=None,**k):
    """les Souffleurs en maillages figés (un par genre et par pose), pour les groupes et les silhouettes"""
    if not hasattr(D,cle):
        L=[]
        for i,g in enumerate(genres):
            c=Char('%s%d'%(cle,i),lambda q,g=g,i=i: neuf(q,g,seed=i,**k),mk=False); c.rond=True; c.face(**{**dict(openL=1.,openR=1.),**TYPES[g].get('face',{}),**((face(i) if callable(face) else face) or {})}); q=poses[i%len(poses)]; L.append(bl.mesh('%sm%d'%(cle,i),c.posed(q)))
        setattr(D,cle,L)
    return getattr(D,cle)
def neuf(c,genre='chef',accordeon=False,rustine=None,seed=0,joues=True):
    """construit un Souffleur du genre voulu ; joints joueR/joueL (joues), hat, hat2 (accordéon)"""
    t=TYPES[genre]; souffleur(c); rd={}
    if 'coat' in t:
        a,b='nuit_'+genre,'nuit2_'+genre; M(a,t['coat'],rough=.72,wax=False,sheen=.5,sheenc='#9fb0ea',bump='weave',bump_k=.3,bump_d=.003,uvs=9,vary=.12); M(b,t['doubl'],rough=.7,wax=False,sheen=.4); rd={'nuit':a,'nuit2':b}
    repeint(c,rd); c.kwface.update(t.get('face',{})); carrure(c,t.get('haut',1.),t.get('larg',1.),t.get('tete',(1.,1.,1.)),t.get('bras',1.)); w,d,h,zc=c.facebox
    if 'hat' in t: c.geo['hat']=[]; c.add('hat',cone_plie(**t['hat']),lathe([(.0,.02),(t['hat'].get('r0',.3)*.96,-.020)],40,rd.get('nuit2','nuit2')))
    c.arrondit()
    if joues:
        M('rosej','#f0b9b0',rough=.30,coat=.5); k=w/.37
        for q,D_ in ((-1,'R'),(1,'L')):
            c.joint('joue'+D_,'head',(q*.140*k,-.100,.138*h/.39)); c.add('joue'+D_,sphere(1,30,'porc',.084,.084,.079),sphere(1.012,30,'rosej',z0=61,z1=90).rx(90).rz(q*20).rx(-6).sc(.084,.084,.079))
        if rustine if rustine is not None else t.get('rustine'): c.add('joueL',piece_rustine(seed))
    if t.get('nez'): M('nezR','#e0262a',rough=.22,coat=.7,emi='#ff2a20',emi_k=.35,wax=False); c.joint('nez','head',(0,-d*.5-.030,zc-.012)); c.add('nez',sphere(.058,26,'nezR',1.,1.,.94),sphere(.012,12,'porc').at(-.018,-.050,.022))
    if t.get('monocle'): c.add('head',torus(.056,.0085,40,10,'brass').rx(90).at(.082,-d*.5-.012,zc+.035),tube(smoothpts([(.138,-d*.5-.010,zc+.030),(.175,-d*.44,zc-.10),(.17,-d*.40,zc-.24)],24),.0035,6,'brass'))
    if t.get('moust'):
        M('cireB','#efe6d2',rough=.35,coat=.4,wax=False)
        for q in (-1,1): pm=smoothpts([(q*.004,-d*.5-.030,zc-.050),(q*.060,-d*.5-.040,zc-.062),(q*.120,-d*.5-.022,zc-.045),(q*.150,-d*.5+.002,zc+.005),(q*.128,-d*.5-.006,zc+.030)],36); c.add('head',tube(pm,list(np.interp(np.linspace(0,1,len(pm)),[0,.3,.75,1],[.020,.024,.013,.004])),12,'cireB'))
    if t.get('echarpe'):
        M('ech_'+genre,t['echarpe'],rough=.85,wax=False,bump='knit',bump_k=.6,bump_d=.006,uvs=8,sheen=.5); e='ech_'+genre; lz=t.get('larg',1.)
        c.add('torso',torus(.205*lz,.060,48,14,e).sc(1,.86,1.05).at(0,-.005,.80),torus(.190*lz,.052,48,14,e).sc(1,.86,1.).ry(5).at(0,-.01,.735),ribbon(smoothpts([(.09,-.235*lz,.80),(.12,-.300*lz,.70),(.125,-.345*lz,.56),(.12,-.335*lz,.44),(.14,-.300*lz,.30),(.13,-.290*lz,.20)],26),.105,e,up=(0,-1,.2),th=.022))
    if t.get('lune'):                                                          # masque de sommeil remonté sur le chapeau, et bouche immense
        M('masq','#a98cf0',rough=.6,sheen=.6,wax=False); M('masqb','#f6dc7c',rough=.4,metal=.5,wax=False); hv=cone_plie(**t['hat']).v; ze=.185; q=hv[(np.abs(hv[:,0])<.04)&(np.abs(hv[:,2]-ze)<.05)]; yf=q[:,1].min(); rr=abs(yf)
        c.add('hat',torus(rr+.004,.013,60,8,'masq').at(0,0,ze),extrude(unary_union([ell(-.088,0,.088,.060,30),ell(.088,0,.088,.060,30),rrect(0,.014,.14,.07,.02)]),.030,.012,'masq').rx(-10).at(0,yf-.012,ze))
        for q in (-1,1): c.add('hat',tube([(q*.088+.048*math.cos(a),yf-.036,ze+.006-.028*math.sin(a)) for a in np.linspace(.15,math.pi-.15,16)],.0055,6,'masqb'))
        M('dent','#fbf6ea',rough=.25,coat=.6,wax=False); gueule(c)
        for g in c.geo['torso']:                                               # fraise aplatie devant : elle ne doit pas entrer dans la bouche
            if 'ruff' in g.mats: g.v[:,1]=np.where(g.v[:,1]<0,g.v[:,1]*.62,g.v[:,1])
    if t.get('cape'): cape_noire(c,t.get('larg',1.),t.get('haut',1.))
    if accordeon: c.joint('hat2','head',(0,.0,.205)); c.add('hat2',chapeau_accordeon(seed).ry(4))
def gueule(c,R=None,L=None,peau='porc',zo=-.045):
    """une bouche immense, en volume ; joint « gueule » : échelle 0 = fermée, 1 = grande ouverte (voir baille)"""
    w,d,h,zc=c.facebox; R=R or .42*w; L=L or .785*R; M('gorge','#4a0b17',rough=.55,wax=False); M('gorge2','#170307',rough=.8,wax=False); M('langue','#e2576c',rough=.28,coat=.6); M('levre','#e9b3ab',rough=.26,coat=.6)
    c.joint('gueule','head',(0,-d*.5-.040,zc+zo))
    c.add('gueule',join([lathe([(R*.40,-.20),(R*.58,-.075,.03),(R*.72,-.010,.03),(R*.84,L*.40,.03),(R*1.02,L*.92)],64,peau),torus(R,.030,72,18,'levre').at(0,0,L),lathe([(R*.97,L+.004),(R*.90,L*.70,.02),(R*.70,L*.30,.03),(R*.42,L*.10)],64,'gorge'),lathe([(R*.46,L*.115),(R*.20,L*.02,.02),(0,L*.0)],40,'gorge2'),
        sphere(1,30,'langue',R*.60,R*.42,.040).at(0,-R*.50,L*.52),sphere(1,18,'langue',.017,.032,.017).at(0,R*.48,L*.42),*[box(.040,.030,.016,.006,2,'dent').at(x,R*.84,L*.78) for x in (-.023,.023)]]).rx(90))
def baillant(nom,build,peau,**kw):
    """un personnage normal qui sait bâiller en volume"""
    M('dent','#fbf6ea',rough=.25,coat=.6,wax=False); c=Char(nom,build,mk=False,**kw); c.arrondit(); w=c.facebox[0]; gueule(c,R=.40*w,L=.24*w,peau=peau); c.rond=True; c.make(); return c
def baille(u,larg=1.,haut=1.,av=.115):
    """matrices de pose pour une bouche ouverte de u (0..1.4)"""
    u=max(.001,u); return dict(gueule=T(0,-av*min(1.2,u),-.01*u)@S(u*larg,min(1.15,.25+.8*u) if u>.02 else .001,u*1.12*haut))
def piece_rustine(seed=0,R=.084):
    """rustine de vélo collée sur la joue gauche : pastille de caoutchouc, liseré orange, quatre points"""
    M('gomme','#3a2622',rough=.7,wax=False); M('gommeO','#e2742a',rough=.55,wax=False); g=[sphere(1.030,30,'gommeO',z0=62,z1=90),sphere(1.055,30,'gomme',z0=68,z1=90)]
    for a in (0,90): 
        for q in (-1,1): u=np.radians(np.linspace(22,34,6)); g.append(tube([(q*math.sin(x)*math.cos(math.radians(a+20))*1.075,q*math.sin(x)*math.sin(math.radians(a+20))*1.075,math.cos(x)*1.075) for x in u],.030,6,'silver'))
    return join(g).rx(90).rz(17).rx(-10).sc(R,R,R*.94)
def cape_noire(c,larg=1.,haut=1.):
    """grande cape noire fermée au cou, col relevé"""
    M('capeN','#0b0c13',rough=.62,sheen=.7,sheenc='#4a5a9a',wax=False,bump='weave',bump_k=.25,bump_d=.003,uvs=9); m,k=44,120; H_=c.off['torso'][2]+.80; zz=np.linspace(0,1,m); an=np.linspace(math.radians(-62),math.radians(242),k); V=[]
    for q in zz: r=(.20+.30*q**.8)*larg*(1+.075*np.cos(an*17)*q); V.append(np.stack([r*np.cos(an)*1.10,r*np.sin(an)*.92+.03,np.full(k,H_-(H_-.06)*q)+.012*np.cos(an*17)*q],1))
    V=np.array(V); i=np.arange(m*k).reshape(m,k); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); t=np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]); uv=np.stack([np.tile(an*.3,(m,1)),np.tile(zz[:,None],(1,k))],-1).reshape(-1,2)
    c.joint('cape','root',(0,0,0)); g=Mesh(V.reshape(-1,3),np.zeros((m*k,3)),uv,t,'capeN').smooth(); c.add('cape',g,tube([tuple(p) for p in V[-1]],.010,6,'capeN')); c.add('torso',torus(.030,.010,26,8,'gold').rx(90).at(0,-.20*larg,.775))
    col=[(.175,.775),(.215,.86),(.262,.955)]; an2=np.linspace(math.radians(-40),math.radians(220),60); W=np.array([np.stack([r*np.cos(an2),r*np.sin(an2)*.92,np.full(60,z)],1) for r,z in col]); i=np.arange(180).reshape(3,60); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); c.add('torso',Mesh(W.reshape(-1,3),np.zeros((180,3)),np.zeros((180,2)),np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]),'capeN').smooth())
def bailleur(P,nom='bail',e=12.):
    return un_souffleur(P,'bailleur',nom,niv=.8,e=e)
def poses_baille(Ps,u,larg=1.,haut=1.,av=.115):
    """ajoute la bouche immense aux poses ; u(t) 0..1.4"""
    for i,p in enumerate(Ps): t=i/30.; q=u(t); p['j']={**p.get('j',{}),**baille(q,larg,haut,av),'head':S(1.,1.,1.+.12*min(1.,q))}
    return Ps
BF=dict(mouth='none',openL=0,openR=0,brow=.24,ba=-18)                             # visage du Bâilleur quand sa bouche est ouverte
def un_souffleur(P,genre,nom=None,niv=.8,e=14.,**k):
    """crée le personnage dans la scène, lanterne allumée à niv (P=None : pose fixe, sans lanterne)"""
    import acte2 as A2
    c=Char(nom or 'sf_'+genre,lambda q: neuf(q,genre,**k),mk=False); c.rond=True; c.make()
    if P is not None: A2.lanterne(P,c,niv,e=e)
    return c

# ================================================================ combat les yeux fermés
def bandeau_crepe(R=(.262,.176),zc=.322,box_=(.545,.505,.50,.12),zc_=.235):
    """une crêpe plaquée sur le haut du visage ; suit la forme de la tête (posée avant l'arrondi)"""
    w,d,h,b=box_; nr,na=14,72; V=[[0,0]]; U=[[.5,.5]]
    for i in range(1,nr+1):
        for k in range(na): a=2*math.pi*k/na; q=i/nr*(1+(.040*math.sin(5*a+1)+.022*math.sin(11*a))*(i/nr)**2); V.append([R[0]*q*math.cos(a),R[1]*q*math.sin(a)-.018*(i/nr)**3*max(0,-math.sin(a))]); U.append([.5+.5*i/nr*math.cos(a),.5+.5*i/nr*math.sin(a)])
    V=np.array(V); x,z=V[:,0],V[:,1]+zc; qx=np.maximum(np.abs(x)-(w/2-b),0); qz=np.maximum(np.abs(z-zc_)-(h/2-b),0); y=-(d/2-b)-np.sqrt(np.maximum(b*b-qx**2-qz**2,.0004)); X=np.stack([x,y,z],1); n=len(X); t=[(0,1+(k+1)%na,1+k) for k in range(na)]
    for i in range(nr-1):
        for k in range(na): a0=1+i*na+k; b0=1+i*na+(k+1)%na; t+=[(a0,b0,b0+na),(a0,b0+na,a0+na)]
    t=np.array(t); m=Mesh(X,np.zeros_like(X),np.array(U),t,'crepe').smooth(); I=m.copy(); I.v=I.v-m.n*.0; bord=[tuple(X[1+(nr-1)*na+k]) for k in range(na)]
    if (m.n[:,1]>0).mean()>.5: m.t=m.t[:,::-1].copy(); m=m.smooth()
    return join([m,tube(bord,.0085,8,'crepe',closed=True)])
def suie_baille(P,**k):
    return cast2.suie_allumee(P,char=baillant('suie',cast2.suie,'skinS'),**k)
def plume_baille():
    c=baillant('plume',plume,'skin1'); head_candle(c,candle_plume(),False,holderR=.058); return c
import cast2
def plume_aveugle(nom='plume'):
    """Plume, une crêpe sur les yeux, sa bougie à l'envers"""
    crepe_mats(); c=Char(nom,lambda q: (plume(q),q.add('head',bandeau_crepe()))[0]); head_candle(c,candle_plume(),False,holderR=.058); return c
from props import crepe_mats

def mats_linge():
    P=lambda n,c,**k: M(n,c,**{**dict(rough=.85,sheen=.4,wax=False,bump='weave',bump_k=.35,bump_d=.003,uvs=10),**k}); P('linA','#f3ecdc'); P('linB','#d9453a'); P('linC','#6fb7cf'); P('linD','#e9b84a'); P('coeur','#e2456a',bump=None)
LINGE=dict(chemise=[(-.17,-.24),(.17,-.24),(.17,.10),(.30,-.06),(.38,.02),(.20,.24),(.07,.24),(0,.19),(-.07,.24),(-.20,.24),(-.38,.02),(-.30,-.06),(-.17,.10)],culotte=[(-.20,.14),(.20,.14),(.23,-.15),(.04,-.15),(0,-.02),(-.04,-.15),(-.23,-.15)],chaussette=[(-.05,.22),(.05,.22),(.05,-.06),(.17,-.09),(.18,-.17),(-.01,-.18),(-.05,-.12)],drap=[(-.42,-.30),(.42,-.30),(.42,.30),(-.42,.30)])
def linge(genre='chemise',mat='linA',seed=0,k=1.):
    """un vêtement qui sèche : fin, un peu ondulé, dans le plan xz, centré"""
    from shapely.geometry import Polygon
    g=extrude(Polygon(LINGE[genre]).buffer(-.012).buffer(.018).segmentize(.05),.014,.005,mat,back=True)
    if genre=='culotte': g=join([g]+[extrude(heart(x,z,.030),.004,.001,'coeur').at(0,-.014,0) for x,z in ((-.12,.06),(.10,.02),(-.10,-.08),(.13,-.09),(0,.08))])
    if genre=='chemise': g=join([g]+[sphere(.012,8,'linB',1,.5,1).at(0,-.017,z) for z in (.12,.03,-.06,-.15)])
    return deform(g.sc(k),lambda v: np.stack([v[:,0],v[:,1]+.045*k*np.sin(v[:,0]*9/k+seed)+.035*k*np.sin(v[:,2]*8/k+seed*2),v[:,2]],1))
def aspire(P,objs,M,t0,t1,seed=0,dur=(.34,.62),r=.55,fin=.35,nom='asp',vis=True):
    """objs=[(maillage, départ, rotation 4x4)] : chaque objet se décroche entre t0 et t1 et file en spirale vers la bouche M(t)"""
    rg=np.random.default_rng(seed)
    for k,(me,A,R0) in enumerate(objs):
        s_=t0+(t1-t0)*(k+rg.uniform(0,1))/max(1,len(objs)); d=rg.uniform(*dur); ax=rg.normal(0,1,3); ax/=np.linalg.norm(ax); om=rg.uniform(500,1100); ph=rg.uniform(0,6.28); q=r*rg.uniform(.4,1.2); A=np.asarray(A,float); Ms=[]; vi=[]
        for t in P.t:
            u=(t-s_)/d; m=np.asarray(M(t),float); w=min(1,max(0,u)); a=ph+7*w; p=A+(m-A)*w**2.0+np.array([math.cos(a),.3*math.sin(a),math.sin(a)*.8+.7])*q*math.sin(math.pi*w)**1.2*(1-.4*w); Ms.append(T(*p)@RA(ax,om*max(0,t-s_)*min(1,.3+w))@R0@S(1-(1-fin)*w**3)); vi.append(1 if (vis or u>=0) and u<1 else 0)
        o=bl.obj('%s%d_%d'%(nom,seed,k),bl.mesh('%s%d_%d'%(nom,seed,k),me)); bl.A.mats(o,Ms); bl.A.hide(o,vi)
def gueule_dedans(rx=.36,rz=.52,L=.85):
    """la bouche immense vue de l'intérieur : lèvres au loin (y=+L), langue, dents, luette ; l'oeil est à l'origine et regarde vers +y"""
    M('gorgeI','#7a1226',rough=.38,coat=.5,wax=False,noise=(6,.35),vary=.25); M('langue','#e2576c',rough=.24,coat=.7,wax=False,noise=(40,.15)); M('levre','#e9b3ab',rough=.26,coat=.6,wax=False); M('dent','#fbf6ea',rough=.18,coat=.7,wax=False)
    a=np.linspace(0,2*math.pi,73); L_=np.linspace(-.25,L,26); V=[]
    for y in L_: f=1.10+.22*math.sin(math.pi*min(1,max(0,(y+.25)/(L+.25))))+.035*math.sin(y*34); V.append(np.stack([rx*f*np.cos(a)*(1+.02*np.sin(a*9+y*7)),np.full(73,y),rz*f*np.sin(a)*(1+.02*np.sin(a*7-y*9))],1))
    V=np.array(V); i=np.arange(26*73).reshape(26,73); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); t=np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]); w=Mesh(V.reshape(-1,3),np.zeros((26*73,3)),np.stack([(a*.4)[None].repeat(26,0),L_[:,None].repeat(73,1)],-1).reshape(-1,2),t,'gorgeI').smooth()
    c=V.reshape(-1,3)*np.array([1,0,1]); 
    if (w.n*c).sum()>0: w.t=w.t[:,::-1].copy(); w=w.smooth()
    lv=tube([(rx*1.04*math.cos(q),L+.02,rz*1.04*math.sin(q)) for q in np.linspace(0,2*math.pi,97)[:-1]],.072,18,'levre',closed=True)
    d=[soft(.105,.060,.120,.026,'dent',10).at(x,L-.075,rz*(1.0-.55*(x/rx)**2)-.075) for x in (-.165,-.055,.055,.165)]
    la=deform(sphere(1,48,'langue',rx*.80,.52,.105),lambda v: np.stack([v[:,0],v[:,1],v[:,2]-.055*np.exp(-(v[:,0]/.05)**2)*(v[:,2]>0)+.05*np.sin(v[:,1]*3)],1)).at(0,L-.40,-rz*.93)
    return join([w,lv,la]+d),join([tube([(0,0,.02),(0,0,-.09)],.017,10,'levre'),sphere(1,20,'levre',.034,.034,.046).at(0,0,-.115)])

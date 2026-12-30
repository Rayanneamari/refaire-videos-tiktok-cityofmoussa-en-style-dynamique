"""Épisode 2 : Suie la ramoneuse et sa bougie qui brûle par les deux bouts, son hérisson, les nouveaux Souffleurs, la dixième."""
from cast import *
import cast
def lock(a,b,c,r,mat='hair',n=9,seg=8,flat=.62,tip=.04,up=None,sw=.35):
    """mèche (comme dans shp, sans racine de nombre négatif au bout)"""
    P=bez3(a,b,c,n); t=np.linspace(0,1,n); R=r*np.maximum(tip,np.where(t<sw,.72+.28*np.sin(t/sw*math.pi/2),np.clip(np.cos((t-sw)/(1-sw)*math.pi/2),0,1)**.8)); return tube(P,R,seg,mat,flat=flat,up=up)
# ------------------------------------------------------------------ matières de Suie
def mats_suie():
    P=lambda n,c,**k: M(n,c,**{**dict(wax=True),**k})
    P('charb','#33303f',rough=.72,sheen=.60,sheenc='#a3a6dc',bump='weave',bump_k=.45,bump_d=.004,uvs=9,vary=.16); P('charb2','#1d1b26',rough=.76,sheen=.45,sheenc='#7d80b4',bump='weave',bump_k=.45,bump_d=.004,uvs=9)
    P('turq','#12a79c',rough=.80,sheen=.45,sheenc='#b6fff4',bump='weave',bump_k=.45,bump_d=.004,uvs=9,vary=.10); P('turqd','#0d6f6b',rough=.80,sheen=.35,bump='weave',bump_k=.4,bump_d=.004,uvs=9); P('bas1','#12958c',rough=.85,sheen=.3,bump='knit',bump_k=.7,bump_d=.006,uvs=9); P('bas2','#f2e6cb',rough=.85,sheen=.3,bump='knit',bump_k=.7,bump_d=.006,uvs=9)
    P('culot','#453f50',rough=.85,sheen=.3,bump='weave',bump_k=.5,bump_d=.005,uvs=7,vary=.18); P('feutre','#2b2833',rough=.88,sheen=.75,sheenc='#a9a7d4',noise=(34,.30)); P('hairS','#cf6a1c',rough=.46,sheen=.25,sheenc='#ffd9a0',noise=(26,.12)); P('gantS','#80502a',rough=.50,coat=.15,noise=(50,.28)); P('gantS2','#4c2d18',rough=.5,coat=.15,noise=(50,.25))
    P('bottS','#2c2329',rough=.36,coat=.35,noise=(30,.2)); P('cordeS','#cda56a',rough=.88,sheen=.3); P('verreS','#1cb7a8',rough=.06,coat=1.,emi='#0c8a80',emi_k=.10); P('poils','#262833',rough=.34,metal=.85); P('poilsb','#59606f',rough=.30,metal=1.); P('rotin','#b7813f',rough=.42,coat=.25,noise=(18,.2)); P('lacet','#e9dcbf',rough=.8); P('skinS','#f4bc93',rough=.52)
CUIVRE=lambda t: np.stack([np.interp(t,[0,.16,.42,.70,.80,.90],c_) for c_ in ([1.02,1.24,1.16,.96,.42,.10],[1.02,1.62,1.16,.66,.28,.09],[.92,1.55,1.00,.48,.30,.14])],1)
def corde_(P,r=.0085,tr=9.,mat='cordeS',closed=True,n=150):
    """corde à trois torons le long de P"""
    P=smoothpts(np.asarray(P,float),n); tg=np.gradient(P,axis=0); tg/=np.linalg.norm(tg,axis=1,keepdims=True); e=np.cross(tg,[.13,.2,.97]); e/=np.maximum(1e-6,np.linalg.norm(e,axis=1,keepdims=True)); f=np.cross(tg,e); u=np.linspace(0,1,len(P)); return join([tube(P+(e*np.cos(2*math.pi*(tr*u+k/3))[:,None]+f*np.sin(2*math.pi*(tr*u+k/3))[:,None])*r*.78,r*.86,6,mat) for k in range(3)])
def herisson(part='tout',L=(-.62,1.10)):
    """le hérisson de ramoneur : longue canne de rotin tenue à z=0, boule de lames d'acier au bout"""
    g=[]
    if part in('tout','canne'):
        g+=[tube([(0,0,L[0]),(0,0,(L[0]+L[1])/2),(0,0,L[1])],.0165,12,'rotin')]+[lathe([(.0165,-.022),(.024,-.018,.003),(.024,.018,.003),(.0165,.022)],16,'brass').at(0,0,z) for z in (L[0]+.03,-.30,.02,.36,.70,L[1]-.05)]+[torus(.030,.0075,20,8,'brass').rx(90).at(0,0,L[0]-.030),tube([(0,0,L[0]+.10),(0,0,L[0]+.22)],.0215,12,'gantS2')]
        for k in range(9): g.append(torus(.0225,.0045,14,6,'turq').at(0,0,-.135+k*.0105))
    if part in('tout','tete'): g.append(boule_lames().at(0,0,L[1]+.10))
    return join(g)
def boule_lames(R=.235,n=230,seed=3):
    """lames plates en étoile, comme un oursin d'acier ; bouts usés et clairs"""
    r=random.Random(seed); g=[sphere(.052,20,'brass'),sphere(.030,14,'brass').at(0,0,R*.80),torus(.020,.006,16,8,'brass').rx(90).at(0,0,R*.80+.045),lathe([(.0,-.10),(.030,-.10,.004),(.044,-.04,.01),(.044,.0)],18,'brass')]
    for i in range(n):
        z=1-2*(i+.5)/n; a=i*2.399963; k=math.sqrt(1-z*z); d=np.array([k*math.cos(a),k*math.sin(a),z*.74]); L=R*r.uniform(.84,1.06)*(1-.10*abs(z)); d=d/np.linalg.norm(d); d2=d+np.array([r.uniform(-.10,.10),r.uniform(-.10,.10),r.uniform(-.10,.10)-.05]); d2/=np.linalg.norm(d2); P=np.array([d*.040,d*L*.55,d*L*.55+d2*L*.45]); q=tube(P,[.0062,.0056,.0030],5,'poils',flat=.45); u=np.linalg.norm(q.v,axis=1)/R; q.c=(np.ones(3)[None]*(.75+2.1*np.clip((u-.72)/.25,0,1)[:,None]**1.5)).astype(F); g.append(q)
    return join(g)
# ------------------------------------------------------------------ sa bougie, couchée, une flamme à chaque bout
BS=dict(L=.44,r=.047)
def bougie_double(L=BS['L'],r=BS['r'],seed=4):
    """le long de x ; la cire goutte vers le bas des deux côtés ; monture de laiton au milieu (moyeu d'hélice)"""
    h=L/2; q=random.Random(seed); c=lathe([(0,-h+.018),(r*.60,-h+.014,.006),(r*.80,-h-.004,.006),(r*.97,-h-.007,.006),(r,-h+.014,.006),(r*.975,0),(r,h-.014,.006),(r*.97,h+.007,.006),(r*.80,h+.004,.006),(r*.60,h-.014,.006),(0,h-.018)],34,'wax').ry(90); g=[c]
    for s in (-1,1):
        for k in range(8):
            a0=math.radians(q.uniform(10,75))*(1 if k%2 else -1)+math.pi/2; x=s*(h-.006-.018*k*q.uniform(.7,1.1)); a1=-math.pi/2+(a0-math.pi/2)*.22; A=np.linspace(a0,a1 if a0<math.pi/2 else a1+2*math.pi*0,9) if a0<math.pi/2 else np.linspace(a0,1.5*math.pi+(a0-math.pi/2)*.22,9); w=.0105*q.uniform(.75,1.2); P=[(x-s*.004*j,r*1.00*math.cos(a),r*1.00*math.sin(a)) for j,a in enumerate(A)]; hg=q.uniform(.012,.060)*(1.2-.09*k); P+=[(P[-1][0],P[-1][1]*.9,P[-1][2]-hg*.55),(P[-1][0],P[-1][1]*.9,P[-1][2]-hg)]; g.append(tube(P,[w*.7]+[w]*7+[w*.95,w*.62,w*.98],9,'wax'))
        g.append(tube([(s*(h-.03),0,0),(s*(h+.012),0,.002),(s*(h+.026),0,.012),(s*(h+.030),0,.030)],.0052,7,'wick'))
    g+=[torus(r+.003,.0085,34,10,'brass').ry(90).at(x,0,0) for x in (-.040,.040)]+[lathe([(r+.0005,-.036),(r+.0055,-.034,.002),(r+.0055,.034,.002),(r+.0005,.036)],34,'brass').ry(90),lathe([(0,-.112),(.011,-.108,.004),(.008,-.085,.004),(.016,-.066,.006),(.012,-.045,.004)],16,'brass'),sphere(.016,14,'brass').at(0,0,-.112),torus(.030,.0055,24,8,'brass').rx(90).at(0,0,-.150)]
    for k in range(6): a=2*math.pi*k/6; g.append(sphere(.0066,8,'gold').at(0,(r+.007)*math.cos(a),(r+.007)*math.sin(a)))
    return join(g)
LUN=dict(yeux=False)                                                             # True : lunettes baissées sur les yeux
def lunettes_yeux(c):
    """les mêmes lunettes, baissées sur les yeux (verres opaques : elle ne voit rien)"""
    w,d,h,zc=c.facebox; y=-d*.5-.004; z=zc+.012; L=[]
    for s in (-1,1): L.append(join([lathe([(.060,-.030),(.083,-.030,.005),(.086,.016,.008),(.074,.034,.006),(.061,.030)],36,'brass'),lathe([(.066,.010),(.048,.026),(.024,.034),(0,.036)],30,'verreS'),*[sphere(.0066,8,'brass').at(.079*math.cos(a),.079*math.sin(a),.026) for a in np.linspace(0,2*math.pi,9)[:-1]]]).rx(90).rz(s*13).at(s*.099,y,z))
    an=np.linspace(math.radians(-58),math.radians(238),60); st=[((w*.5+.012)*np.sign(math.cos(a))*abs(math.cos(a))**.7,(d*.5+.010)*np.sign(math.sin(a))*abs(math.sin(a))**.7,z) for a in an]
    c.add('head',join(L+[tube([(-.030,y-.020,z),(0,y-.030,z+.004),(.030,y-.020,z)],.0105,8,'brass'),ribbon(st,.042,'gantS2',up=np.array([[math.cos(a),math.sin(a),0] for a in an]),th=.014)]))
def head_suie(c,gap=.150,flammes=True):
    """la bougie couchée flotte au-dessus du chapeau ; flammes simples pour les images fixes"""
    head_candle(c,bougie_double(),False,gap=gap,h=.0,r=BS['r']); c.ex['hold'].hide_render=True; c.ex['fl2']=[]
    if flammes:
        for s in (-1,1): f=bl.obj('suie_f%d'%s,bl.mesh('flame',flame_mesh()),c.ex['cand'],T(s*(BS['L']/2+.029),0,.020)@S(1.35,1.35,1.55)); c.ex['fl2'].append(f)
    return c
# ------------------------------------------------------------------ Suie
def bottes_suie(c,w=.222,d=.325,knee=.24,foot=.25):
    for D,s in (('R',-1),('L',1)):
        h=foot; ca=.40*h; c.off['foot'+D]=np.array([0,0,-h+ca]); c.chev=ca; bouf=lambda p: np.stack([p[:,0]*(1+.10*np.exp(-((p[:,2]+.10)/.07)**2)),p[:,1]*(1+.09*np.exp(-((p[:,2]+.10)/.07)**2)),p[:,2]],1)
        c.add('leg'+D,soft(w*1.00,d*.85,knee+.12,.068,'culot',14,(.006,.006,0),bouf).at(0,0,-knee/2+.01)); c.add('shin'+D,soft(w*1.04,d*.87,.100,.046,'culot',14,(.006,.006,0)).at(0,0,-.004),soft(w*.86,d*.70,.030,.013,'gantS2',10).at(0,0,-.056),cyl(.013,.012,.004,12,'brass').ry(90*s).at(s*w*.42,-.02,-.056))
        for k in range(7): c.add('shin'+D,soft(w*.76,d*.62,.027,.0125,'bas1' if k%2==0 else 'bas2',10).at(0,.004,-.078-k*.0205))
        z=-h; bm='bottS'; a=h-ca; G=[soft(w*.93,d*.80,h*.30,.036,bm,14).at(0,.010,z+h*.28),soft(w*1.03,d*1.02,h*.42,.060,bm,14,fn=lambda p: np.stack([p[:,0]*(1+.05*np.clip(-p[:,1]/.16,0,1)),p[:,1],np.where(p[:,2]>0,p[:,2]*(1-.30*np.clip((-p[:,1]-.02)/(d*.5),0,1)),p[:,2])],1)).at(0,-.045,z+h*.21),box(w*1.06,d*1.05,.036,.014,2,'sole').at(0,-.045,z+.018),soft(w*.99,d*.86,.036,.016,'turq',12).at(0,.010,z+h*.435),soft(w*.94,d*.31,h*.28,.045,'brass',12).at(0,-.045-d*.40,z+h*.175)]
        for k in range(3): y=-d*.365-.016*k; zz=z+h*(.425-.060*k); G+=[tube([(-w*.27,y+.012,zz),(0,y-.012,zz-.012),(w*.27,y+.012,zz)],.0070,7,'lacet'),tube([(-w*.27,y+.012,zz-.018),(0,y-.013,zz-.006),(w*.27,y+.012,zz-.018)],.0070,7,'lacet')]
        c.add('foot'+D,*[g.at(0,0,a) for g in G])
    c.add('legL',extrude(rrect(0,0,.105,.100,.012),.010,.004,'turq',back=True).at(.004,-d*.445,-.105),*[box(.006,.012,.020,.002,1,'lacet').at(x,-d*.445-.008,z) for x,z in [(-.050,-.075+.0),(-.050,-.105),(-.050,-.135),(.058,-.075),(.058,-.105),(.058,-.135)]],*[box(.020,.012,.006,.002,1,'lacet').at(x,-d*.445-.008,z) for x in (-.026,.004,.034) for z in (-.055,-.155)])
def suie(c,**k):
    mats_suie(); c.std(leg=.49,hipx=.122,tor=.525,shx=.305,shz=.448,arm=.50,elb=.24,knee=.24); c.H=1.50; rnd=random.Random(11)
    c.headskin('skinS',.485,.45,.46,face=dict(iris=.70,pupil=.50,irisc='#0b6660',iris2='#63f0d8',browc='#6f2a10',freck=1.,ex=.395,ew=.245,eh=.315,cils=1.,tache=1.,bw=.080,blen=.27,blush=.30,sm=.6,mw=.18)); c.add('head',cyl(.092,.11,.01,20,'skinS').at(0,.01,-.065)); c.add('head',*[soft(.050,.085,.105,.024,'skinS',8).at(s*.247,.012,.205) for s in (-1,1)])
    # cheveux : calotte, frange balayée, mèches du cou
    H=[soft(.505,.395,.22,.095,'hairS',14,(0,0,.02)).at(0,.045,.360),soft(.500,.19,.42,.085,'hairS',14).at(0,.150,.255)]; ce=np.array([0,.03,.27])
    for i,(x,dx,l,r) in enumerate(((-.232,-.030,.215,.046),(-.196,-.055,.150,.050),(-.145,-.085,.120,.054),(-.088,-.105,.108,.056),(-.028,-.120,.100,.056),(.034,-.115,.100,.054),(.085,.070,.092,.052),(.135,.080,.120,.052),(.185,.070,.155,.050),(.228,.030,.205,.046))): H.append(lock((x*.90,-.140,.480),(x+dx*.30,-.288,.478),(x+dx,-.262,.452-l),r,'hairS',12,8,.55))
    for s in (-1,1):
        for y,z,l,o in ((-.175,.43,.30,.010),(-.120,.45,.24,.018),(-.050,.46,.18,.020)): H.append(lock((s*.208,y,z),(s*(.300+o),y-.012,z-.06),(s*(.272+o),y-.045,z-l),.050,'hairS',11,8,.6))
    for q,(z0,y0,n_,l0,r_) in enumerate(((.445,.10,9,.20,.056),(.335,.185,11,.21,.054),(.215,.215,12,.20,.050))):
        for i in range(n_):
            u=(i+.5*(q%2)+.25)/n_*2-1; x=.225*u*(1.02 if q else .92); w_=rnd.uniform(-.030,.030)+.045*u; o_=.255-.030*abs(u)**2; H.append(lock((x,y0-.05*abs(u),z0),(x*1.10+w_*.3,o_+.045,z0-.075),(x*1.10+w_,o_+.020+rnd.uniform(-.01,.035),z0-l0-rnd.uniform(0,.07)),r_*rnd.uniform(.9,1.1),'hairS',11,8,.60))
    c.joint('tif','head',(0,0,0)); c.add('tif',tint(join(H),lambda v: (.66+.62*np.clip((np.linalg.norm((v-ce)/np.array([1,1,1.05]),axis=1)-.20)/.19,0,1))[:,None]*np.array([1,.96,.92])*np.where(v[:,2:3]<.035,np.array([.30,.28,.34])+(np.array([1.,1.,1.])-np.array([.30,.28,.34]))*np.clip((v[:,2:3]+.055)/.09,0,1),1.)))
    # deux couettes en forme de flamme, le bout noirci comme une allumette
    for D,s in (('R',-1),('L',1)):
        c.joint('cou'+D,'head',(s*.262,.060,.290)); B=np.array([s*.018,0,0]); G=[]; ax=np.array([s*math.cos(math.radians(30)),.06,math.sin(math.radians(30))]); ax/=np.linalg.norm(ax); bt=np.array([s*.30,.05,.95]); bt/=np.linalg.norm(bt); e1=np.cross(ax,[0,1.,0]); e1/=np.linalg.norm(e1); e2=np.cross(ax,e1)
        for i,(an_,ov,L,r) in enumerate(((0,.0,.43,.062),(35,.50,.33,.056),(100,.50,.32,.054),(160,.55,.30,.056),(220,.52,.32,.054),(290,.50,.34,.056),(65,1.0,.29,.046),(130,1.1,.25,.044),(185,1.15,.27,.045),(245,1.05,.26,.044),(312,1.0,.29,.046),(12,1.15,.28,.044),(178,.30,.37,.052),(345,.28,.40,.052))):   # une grande langue au centre, des petites autour
            q=math.radians(an_); d=ax+ov*(e1*math.cos(q)+e2*math.sin(q)); d/=np.linalg.norm(d); m_=B+d*L*.52; f_=B+ax*L*.55+bt*L*.62+(d-ax)*L*(.12+.52*(ov>.8)); G.append(lock(B+d*.012,m_+d*L*.10,f_,r,'hairS',15,9,.70,up=(0,1,0),sw=.40,tip=.02))
        g=join(G); c.add('cou'+D,tint(g,lambda v,B=B: CUIVRE(np.clip(np.linalg.norm(v-B,axis=1)/.42,0,1)))); c.add('cou'+D,torus(.040,.0145,24,10,'brass').ry(90).at(s*.020,0,.002),torus(.040,.010,24,8,'turq').ry(90).at(s*.002,0,.002))
    # haut-de-forme cabossé, lunettes de ramoneur
    c.joint('hat','head',(.014,.050,.500)); pli=lambda v: np.stack([v[:,0]*(1+.030*np.sin(v[:,2]*33+np.arctan2(v[:,1],v[:,0])*1.)*np.clip((v[:,2]-.10)/.05,0,1))+.20*np.clip(v[:,2],0,1)**1.7+.012*np.sin(v[:,2]*26)*np.clip(v[:,2]/.05,0,1),v[:,1]+.05*np.clip(v[:,2],0,1)**1.5,v[:,2]+.013*np.sin(np.arctan2(v[:,1],v[:,0])*2+.6)*np.clip(v[:,2]/.26,0,1)+.026*(np.hypot(v[:,0],v[:,1])/.30)**3*np.cos(2*np.arctan2(v[:,1],v[:,0]))*(v[:,2]<.06)],1); incl=lambda m: m.rx(-13).ry(-8)
    hp=lathe([(0,.015),(.20,.012),(.235,-.010,.01),(.318,-.004,.006),(.326,.010,.006),(.316,.022,.006),(.236,.018,.02),(.206,.045,.02),(.196,.150,.05),(.214,.272,.012),(.208,.284,.010),(.150,.280,.03),(0,.268)],56,'feutre'); c.add('hat',incl(deform(hp,pli)),incl(deform(tube(np.stack([.3225*np.cos(q:=np.linspace(0,2*math.pi,81)[:-1]),.3225*np.sin(q),np.full(80,.010)],1),.0088,8,'charb2',closed=True),pli)),incl(deform(lathe([(.2085,.030),(.2165,.034,.004),(.2075,.084,.004),(.200,.088)],56,'turq'),pli)))
    ln=[]
    for s in (-1,1): ln.append(join([lathe([(.048,-.018),(.064,-.018,.004),(.066,.012,.006),(.056,.026,.005),(.047,.022)],30,'brass'),lathe([(.050,.008),(.036,.018),(.018,.023),(0,.0245)],26,'verreS'),*[sphere(.0052,8,'brass').at(.060*math.cos(a),.060*math.sin(a),.020) for a in np.linspace(0,2*math.pi,7)[:-1]]]).rx(90).rz(s*21).at(s*.074,-.2155,.128))
    st=[(.2145*math.cos(a)*.98,.2145*math.sin(a),.128-.006*math.sin(a)) for a in np.linspace(math.radians(-46),math.radians(226),44)]
    if LUN['yeux']: lunettes_yeux(c)
    else: c.add('hat',incl(deform(join(ln+[tube([(-.020,-.232,.128),(0,-.238,.132),(.020,-.232,.128)],.0085,8,'brass'),ribbon(st,.032,'gantS2',up=np.array([[math.cos(a),math.sin(a),0] for a in np.linspace(math.radians(-46),math.radians(226),44)]),th=.012)]),pli)))
    c.add('hat',incl(deform(join([tube([(.150,-.170,.030),(.168,-.186,.150)],.0058,6,'rotin'),sphere(.0135,10,'seal',1,1,1.35).at(.1695,-.1875,.160),extrude(rrect(0,0,.072,.064,.008),.008,.003,'culot',back=True).rz(58).at(.176,-.112,.215)]),pli)))
    # buste : veste courte cintrée, double boutonnage, foulard
    tp=lambda p: np.stack([p[:,0]*(1-.115*np.exp(-((p[:,2]+.135)/.13)**2)+.02*np.clip(p[:,2]/.25,0,1)),p[:,1]*(1-.07*np.exp(-((p[:,2]+.135)/.13)**2)),p[:,2]],1); sf=soft(.468,.315,.54,.078,'charb',20,(.0,.014,0),tp).at(0,0,.262); c.add('torso',sf); fy=lambda z: -.1615-.006+.011*math.exp(-((z-.127)/.13)**2)
    c.add('torso',piping([(.012,fy(z)-.004,z) for z in np.linspace(.095,.44,14)],.0055,'charb2'))
    for i in range(5):
        z=.415-i*.066; x=.098-i*.0085
        for s in (-1,1): c.add('torso',lathe([(0,.012),(.010,.012,.002),(.0195,.006,.004),(.0205,0,.002),(0,0)],18,'brass').rx(90).at(s*x,fy(z)-.001,z))
    for s in (-1,1):                                                          # revers
        q=Polygon([(s*.040,.505),(s*.165,.520),(s*.205,.440),(s*.150,.405),(s*.168,.372),(s*.030,.300),(s*.018,.330)]).buffer(.006); c.add('torso',extrude(q,.014,.006,'charb2',back=True).at(0,-.158,0),piping([(x,-.176,z) for x,z in np.array(q.exterior.coords)[:-1]],.0048,'turq',closed=True))
        c.add('torso',box(.075,.012,.016,.004,1,'charb2').at(s*.135,fy(.20)-.003,.205),box(.075,.010,.040,.006,1,'charb').at(s*.135,fy(.18)-.001,.180))
    an=np.radians(np.linspace(-52,232,50)); rad=np.stack([np.cos(an),np.sin(an),np.zeros(50)],1); W_=.105+.040*np.clip(np.sin(an),0,1); hv=.050*np.clip(np.sin(an),0,1); col=lambda k: np.stack([(.186+k)*np.cos(an),(.160+k)*np.sin(an)+.006,.548+hv*.8],1); c.add('torso',ribbon(col(.030),W_,'charb',up=rad+np.array([0,0,-.42]),th=.016),ribbon(col(.018),W_*.96,'turqd',up=rad+np.array([0,0,-.42]),th=.010))
    a=np.linspace(0,2*math.pi,49)[:-1]; c.add('torso',tube(np.stack([.158*np.cos(a),.146*np.sin(a)-.012,.528+.012*np.sin(a*3)-.022*np.clip(-np.sin(a),0,1)],1),.045,14,'turq',closed=True,flat=.9)); c.add('torso',soft(.078,.060,.066,.026,'turq',10,.006).rz(8).at(.004,-.200,.478),lock((-.012,-.200,.470),(-.050,-.232,.425),(-.092,-.205,.352),.044,'turq',10,8,.38,tip=.30,up=(0,1,0),sw=.7),lock((.018,-.200,.470),(.040,-.236,.415),(.050,-.212,.330),.042,'turq',10,8,.38,tip=.30,up=(0,1,0),sw=.7))
    # queue-de-pie en deux segments par côté (doublure turquoise, bas roussi)
    for D,s in (('R',-1),('L',1)):
        c.joint('tail'+D,'torso',(s*.100,.140,.120)); c.joint('tail2'+D,'tail'+D,(s*.004,.022,-.215)); r1=Polygon([(-.112,.0),(.112,.0),(.104,-.235),(-.104,-.235)]).buffer(.008); r2=Polygon([(-.104,.02),(.104,.02),(.084,-.12),(.030+.0*s,-.235),(.006,-.205),(-.022,-.250),(-.070,-.130)]).buffer(.008); br=lambda v: (np.clip((v[:,2:3]+.225)/.10,.16,1.))*np.array([1.,1.,1.])
        c.add('tail'+D,join([extrude(r1,.018,.007,'charb',back=True),extrude(r1.buffer(-.006),.006,.002,'turqd',back=True).at(0,-.008,0)]).rz(180).rx(6)); c.add('tail2'+D,tint(join([extrude(r2,.018,.007,'charb',back=True),extrude(r2.buffer(-.006),.006,.002,'turqd',back=True).at(0,-.008,0)]),br).rz(180).rx(3))
    # ceinture, sacoche, petite brosse, clés, rouleau de corde en bandoulière
    c.add('torso',soft(.462,.325,.056,.022,'gantS2',14).at(0,0,.110),box(.088,.020,.074,.010,2,'brass').at(0,-.170,.110),box(.054,.024,.042,.006,2,'gantS2').at(0,-.170,.110),box(.008,.030,.050,.003,1,'brass').at(0,-.172,.110)); c.add('torso',join([soft(.112,.070,.118,.026,'gantS',12,(.004,.006,.004)).at(0,0,-.05),soft(.122,.080,.062,.022,'gantS2',12).at(0,-.004,-.012),cyl(.012,.010,.003,12,'brass').rx(90).at(0,-.040,-.030)]).rz(48).at(.182,-.108,.080))
    c.add('torso',join([tube([(0,0,.02),(0,0,-.10)],.0125,10,'rotin'),torus(.018,.005,14,6,'gantS2').rx(90).at(0,0,.034),lathe([(0,-.100),(.026,-.100,.004),(.026,-.120,.004),(0,-.122)],16,'brass')]+[tube([(.018*math.cos(b)*q,.018*math.sin(b)*q,-.116),(.034*math.cos(b)*q,.034*math.sin(b)*q,-.172)],.0040,5,'poils') for q in (.35,.7,1.) for b in np.linspace(0,2*math.pi,int(5+9*q))[:-1]]).ry(-6).at(-.236,-.075,.090))
    for j in range(3):
        b=np.linspace(0,2*math.pi,49)[:-1]; e_=lambda v,k: np.sign(v)*np.abs(v)**k; P=np.stack([(.262+.005*j)*e_(np.cos(b),.72)*.99+.004,(.207+.004*j)*e_(np.sin(b),.52)-.002,.308-.212*np.cos(b)+.021*j+.010*np.sin(b*2+j)],1); P=np.concatenate([P,P[:1]]); c.add('torso',corde_(P,.0090,15.+j))
    # bras : manche courte retroussée, avant-bras nus noircis, gants à manchette
    for D,s in (('R',-1),('L',1)):
        ep=lambda p: np.stack([p[:,0]*(1+.10*np.clip((p[:,2]-.05)/.11,0,1)),p[:,1]*(1+.08*np.clip((p[:,2]-.05)/.11,0,1)),p[:,2]],1); c.add('arm'+D,soft(.158,.182,.325,.066,'charb',16,(.006,.006,.004),ep).at(0,0,-.082),soft(.182,.206,.062,.026,'turq',12).at(0,0,-.222),soft(.176,.200,.030,.013,'charb2',10).at(0,0,-.188))
        suie_=lambda v: 1-np.array([.62,.58,.52])*np.clip((-.070-v[:,2:3]+.018*np.sin(v[:,0:1]*60)+.016*np.sin(v[:,1:2]*47))/.10,0,1); c.add('fore'+D,tint(soft(.122,.138,.265,.052,'skinS',14).at(0,0,-.100),suie_)); mc=lambda p: np.stack([p[:,0]*(1+.17*np.clip(p[:,2]/.05,-.6,1)),p[:,1]*(1+.20*np.clip(p[:,2]/.05,-1.,1)),p[:,2]],1); c.add('fore'+D,soft(.138,.146,.120,.034,'gantS',16,fn=mc).at(0,0,-.200),soft(.166,.180,.020,.0095,'gantS2',12).at(0,0,-.146),soft(.138,.126,.020,.0095,'gantS2',10).at(0,0,-.232)); c.add('hand'+D,handm('gantS',s,58,1.42,40),soft(.136,.092,.090,.030,'gantS',12,(.004,.004,0)).at(0,.0,-.022))
    c.add('torso',piping([(0,.166,z) for z in np.linspace(.16,.50,8)],.0050,'charb2'),*[lathe([(0,.012),(.010,.012,.002),(.0195,.006,.004),(.0205,0,.002),(0,0)],18,'brass').rx(-90).at(x,.172,.150) for x in (-.060,.060)]); bottes_suie(c); c.top=1.72; c.souples=('couR','couL','tailR','tailL','tail2R','tail2L')
# ------------------------------------------------------------------ Suie dans un plan : flammes vivantes, bougie qui tourne, roue de feu
import fx
def suie_allumee(P,taille=.36,r=.066,e=20.,size=(None,None),gap=.150,nom='suie',char=None):
    """Suie et sa bougie allumée aux deux bouts ; size : taille des flammes par image (bout -x, bout +x) ; à terminer par anime_suie"""
    c=char or Char(nom,suie); head_suie(c,gap,False); c.ex.update(taille=taille,rf=r,size=size,e=e); l=bl.light('POINT',nom+'_l',e,hx('#ffa648'),shadow_soft_size=.11); l.parent=c.ex['boug']; l.matrix_local=bl.MX(T(0,-.06,.30)); c.ex['lum']=l; return c
def anime_suie(P,c,Ps,angle=None,roue=1.,k_vent=.55,sous=None,axe=None,**k):
    """bouge Suie ; angle(t) en degrés : la bougie tourne comme une hélice, les flammes se couchent et dessinent une roue de feu"""
    from jeu import anime
    n=len(Ps); A=np.array([float(angle(i/30.)) if angle else 0. for i in range(n)]); om=np.radians(np.gradient(A))*30. if n>1 else A*0
    k.setdefault('souple',1.); Ws=anime(c,Ps,scarf=False,cand=False,soft_=('tailR','tailL','tail2R','tail2L'),**k); J=fx.springy(c,('couR','couL'),Ws,amp=.75,f=3.6,z=.18)
    for p,j in zip(Ps,J): p['j']={**(p.get('j') or {}),**{a:(p.get('j') or {}).get(a,np.eye(4))@b for a,b in j.items()}}
    Ws=c.bake(Ps,1,k.get('M0')); c.Mb=fx.follow_candle(c,Ws)
    if sous:                                                                  # tête en bas : la bougie flotte sous le chapeau, toujours droite
        for i,w in enumerate(Ws):
            u=sous(i/30.)
            if u>0: h=w['head']; tp=(h@np.array([0,.02,c.ex['top']-c.off['torso'][2]-c.off['head'][2],1.]))[:3]; m=c.Mb[i].copy(); m[:3,3]=m[:3,3]*(1-u)+(tp-[0,0,.33])*u; c.Mb[i]=m
        bl.A.mats(c.ex['boug'],c.Mb)
    if axe:                                                                   # l'hélice bascule : la roue de feu devient un bouclier
        for i in range(n): Q=np.eye(4); Q[:3,:3]=axe(i/30.)[:3,:3]; m=c.Mb[i]; p_=m[:3,3].copy(); m=Q@m; m[:3,3]=p_; c.Mb[i]=m
        bl.A.mats(c.ex['boug'],c.Mb)
    c.ang=A; bl.A.mats(c.ex['cand'],[RZ(a) for a in A]) if angle else None
    h=BS['L']/2+.028; V=np.gradient(np.array([m[:3,3] for m in c.Mb]),axis=0)*30. if n>1 else np.zeros((1,3)); V=fx.spring(np.clip(V,-7,7),4.,.6) if n>1 else V; c.bouts=[]
    for q,s in enumerate((-1,1)):
        vel=[]
        for i in range(n):
            a=math.radians(A[i]); R=c.Mb[i][:3,:3]; v=R.T@V[i]/max(1e-6,R[:,0]@R[:,0]); w=om[i]*h*s*k_vent; vel.append(np.clip(np.array([v[0]-math.sin(a)*w,v[1]+math.cos(a)*w,0]),-9,9))
        sz=c.ex['size'][q]; f=fx.flamme_heros('%s_f%d'%(c.name,q),n,c.ex['taille'],c.ex['rf'],c.ex['cand'],None,seed=4+q*3,size=sz,vel=vel)[0]; Mf=[T(s*h,0,.016)@RZ(-a) for a in A]; bl.A.mats(f,Mf) if n>1 else setattr(f,'matrix_local',bl.MX(Mf[0])); c.bouts.append(np.array([(c.Mb[i]@RZ(A[i])@np.array([s*h,0,.016,1.]))[:3] for i in range(n)]))
    sz=[np.ones(n) if z is None else np.asarray(z,float) for z in c.ex['size']]; fx.lumiere(c.ex['lum'],[c.ex['e']*(.5*(sz[0][i]+sz[1][i]))*(1+.12*fx.noise1(i/30.*11,2)) for i in range(n)])
    if angle and roue:
        M('roueS',fx.ruban_mat,cols=('#8a1804','#ff5c10','#ffb634','#fff1c4'),k=(.35,1.5,3.8),thr=.36,soft=.20,scale=(1.3,.9),scroll=2.6) if 'roueS' not in mats.DEF else None; G=[]
        for i in range(n):
            w=abs(om[i]); al=float(np.clip((w-7.)/16.,0,1))*roue; g=[]
            if al>.02:
                D=min(math.radians(172),w*.105); u=np.linspace(0,1,44); sg=np.sign(om[i])
                for q,s in enumerate((-1,1)):
                    a=math.radians(A[i])-sg*D*u+(math.pi if s<0 else 0)
                    for (dz,W_,rr,k_) in ((.085,.21,1.00,1.),(.14,.13,1.07,.7)): L=np.stack([h*rr*(1+.10*u)*np.cos(a),h*rr*(1+.10*u)*np.sin(a),dz+.05*u+.018*np.sin(a*3+i)],1); X=L@c.Mb[i][:3,:3].T+c.Mb[i][:3,3]; sd=np.stack([.55*np.cos(a),.55*np.sin(a),np.full(44,1.)],1)@c.Mb[i][:3,:3].T; g.append(fx.bande(X,sd,W_*(1-u)**.55+.012,'roueS',al*k_*(1-u)**.8*np.minimum(1,u*8+.45)*sz[q][i],1.-.5*u))
            G.append(join(g) if g else None)
        fx.par_image('roue_'+c.name,G); fx.mat_time(('roueS',),n)
    return Ws
def en_main(c,o,P,Ws,d='R',axe=(0,-.2,1.),cote=(1,0,0),off=(0,-.01,-.085),gl=0.):
    """un outil tenu : axe et côté dans le repère du torse (fonctions du temps ou vecteurs)"""
    Ms=[]
    for i,w in enumerate(Ws): t=i/30.; R=w['torso'][:3,:3]; R=R/np.linalg.norm(R,axis=0); z=R@np.asarray(axe(t) if callable(axe) else axe,float); z/=np.linalg.norm(z); x=R@np.asarray(cote(t) if callable(cote) else cote,float); x=x-z*(x@z); x/=np.linalg.norm(x); m=np.eye(4); m[:3,0]=x; m[:3,1]=np.cross(z,x); m[:3,2]=z; m[:3,3]=(w['hand'+d]@np.append(off,1.))[:3]+z*(gl(t) if callable(gl) else gl); Ms.append(m)
    bl.A.mats(o,Ms) if len(Ms)>1 else setattr(o,'matrix_local',bl.MX(Ms[0])); return Ms
def spirale(P,c,t0,t1,dur=.30,W=.15,mat='roueS',nom='spi',a=1.,h=None,cote=(0,0,1.)):
    """la traînée de sa course : les deux flammes dessinent une double hélice de feu derrière elle"""
    h=h or BS['L']/2+.03; X=np.array([m[:3,3] for m in c.Mb],float); T_=np.arange(P.n)/30.; G=[]
    N=len(X); k_=np.exp(-.5*(np.arange(-3,4)/1.05)**2); k_/=k_.sum(); XL=sum(w*X[np.clip(np.arange(N)+o,0,N-1)] for o,w in zip(range(-3,4),k_))      # trajet adouci : la traînée se courbe au lieu de se casser
    def courbe(tt):
        q=np.clip(tt*30.,0,N-1.001); j=q.astype(int); v=(q-j)[:,None]; A,B,C,D=(XL[np.clip(j+o,0,N-1)] for o in (-1,0,1,2)); return .5*(2*B+(C-A)*v+(2*A-5*B+4*C-D)*v*v+(3*B-A-3*C+D)*v**3)
    for i in range(P.n):
        t=i/30.; f=ease_(t,t0,t0+.06)*(1-ease_(t,t1,t1+dur))
        if f<=.01: G.append(None); continue
        u=np.linspace(0,1,90); tt=np.clip(np.minimum(t,t1+.05)-dur*u,max(0,t0-.02),None); Y=courbe(tt); Y=Y+(np.array([np.interp(tt[0],T_,X[:,k]) for k in range(3)])-Y[0])*((1-u)**2.2)[:,None]; an=np.radians(np.interp(tt,T_,c.ang)); g=[]
        L=np.linalg.norm(np.diff(Y,axis=0),axis=1).sum()
        if L<.10: G.append(None); continue
        for q,s in enumerate((-1,1)): Z=Y+np.stack([s*h*np.cos(an),s*h*np.sin(an),.10+.10*u],1); g.append(fx.bande(Z,np.tile(np.array(cote,float),(90,1)),W*(1-u)**.6+.01,mat,a*f*(1-u)**.75*np.minimum(1,u*14+.3),1.-.45*u))
        G.append(join(g))
    fx.par_image(nom+c.name,G)
def ease_(t,a,b): u=np.clip((t-a)/max(1e-6,b-a),0,1); return float(u*u*(3-2*u))
def bouclier(P,c,t0,t1,R=.70,mat='roueS',nom='bcl',a=1.,bras=7):
    """la roue de feu grandit en disque : bras spiralés dans le plan de l'hélice, bord vif qui crache"""
    G=[]; r_=np.linspace(0,1,40)
    for i in range(P.n):
        t=i/30.; f=ease_(t,t0,t0+.13)*(1-ease_(t,t1,t1+.14))
        if f<=.02: G.append(None); continue
        M_=c.Mb[i]; A0=math.radians(c.ang[i]); RR=R*(.55+.45*f)*(1+.05*fx.noise1(t*17,3)); g=[]; q=np.random.default_rng(5)
        for k in range(bras):                                                  # bras : du moyeu vers le bord, en spirale
            th=A0*1.0+2*math.pi*k/bras-(2.1+.5*q.uniform())*r_; rr=RR*(.16+.86*r_**.85); z=.10+.05*np.sin(th*2+k)+.04*r_; L=np.stack([rr*np.cos(th),rr*np.sin(th),z],1); sd=np.stack([np.cos(th+.5),np.sin(th+.5),np.zeros(40)],1); g.append(fx.bande(L@M_[:3,:3].T+M_[:3,3],sd@M_[:3,:3].T,.30*RR*(.35+.9*np.sin(math.pi*np.clip(r_*.9+.08,0,1))),mat,a*f*np.minimum(1,(1-r_)*5+.15)*np.minimum(1,r_*6+.2),1.05-.35*r_))
        for k,(kr,w,h_) in enumerate(((1.,.17,1.1),(.72,.13,.8))):              # couronnes
            th=np.linspace(0,2*math.pi,73)+A0*.6*(1 if k else -1); rr=RR*kr*(1+.045*np.sin(th*5+t*40+k)+.03*np.sin(th*11-t*57)); L=np.stack([rr*np.cos(th),rr*np.sin(th),np.full(73,.11+.03*k)],1); sd=np.stack([np.cos(th),np.sin(th),.35+0*th],1); g.append(fx.bande(L@M_[:3,:3].T+M_[:3,3],sd@M_[:3,:3].T,w*(1+.35*np.sin(th*7+t*50)),mat,a*f*(.75+.25*np.sin(th*3+t*31)),h_))
        G.append(join(g))
    fx.par_image(nom+c.name,G)

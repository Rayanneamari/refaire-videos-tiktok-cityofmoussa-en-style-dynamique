"""Combat 2 : Yvon et sa poêle contre le Souffleur, toujours les yeux fermés.
Axe : Yvon à gauche (x<0), le Souffleur à droite (x>0), comme au duel. La fonte rougit au fil des coups."""
from combat1 import *
from acte2 import poele_tenue
YY,YS_=62,-60                                                                     # cap de chacun
def fonte_mat(name):
    """fonte noire qui rougit : propriété d'objet « chaud » (0..1), plus vive au centre du fond"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); b=nt.N['Principled BSDF']; I=b.inputs; I['Base Color'].default_value=(*hx('#30313a'),1); I['Metallic'].default_value=.8; I['Roughness'].default_value=.42
    co=nt.n('TexCoord').outputs['Object']; s=nt.n('SeparateXYZ'); nt.l(co,s.inputs[0]); r=nt.math('SQRT',nt.math('ADD',nt.math('MULTIPLY',s.outputs[0],s.outputs[0]),nt.math('MULTIPLY',s.outputs[1],s.outputs[1])))
    no=nt.n('TexNoise'); no.inputs['Scale'].default_value=11.; no.inputs['Detail'].default_value=4.; nt.l(co,no.inputs['Vector']); bu=nt.n('Bump'); bu.inputs['Strength'].default_value=.25; bu.inputs['Distance'].default_value=.012; nt.l(no.outputs[0],bu.inputs['Height']); nt.l(bu.outputs[0],I['Normal'])
    at=nt.n('Attribute',attribute_type='OBJECT',attribute_name='chaud').outputs['Fac']; q=nt.math('MULTIPLY',at,nt.math('ADD',nt.math('SUBTRACT',1.20,nt.math('MULTIPLY',nt.math('DIVIDE',r,.345),.55)),nt.math('MULTIPLY',nt.math('SUBTRACT',no.outputs[0],.5),1.3)),cl=True)
    c=nt.ramp(q,[(0.,hx('#2a0200')),(.30,hx('#c41e02')),(.62,hx('#ff6410')),(1.,hx('#ffd98a'))]); st=nt.ramp(q,[(.10,0.),(.35,.10),(.65,.40),(1.,1.)]); nt.l(c,I['Emission Color']); nt.l(nt.math('MULTIPLY',st,6.),I['Emission Strength']); mats.finish(nt,b.outputs[0]); m.cycles.emission_sampling='NONE'; return m
def arme_m(c,Ps,KH,U,gauche=None,coudes=None,dec=None):
    """comme arme(), mais la direction de l'arme est donnée dans le monde : U(t) ; KH : clés de la main droite (repère du torse)"""
    A=[]
    for i,p in enumerate(Ps):
        t=i/FPS; h=cles(t,KH); q=dict(p); q.pop('ikR',None); q.pop('ikL',None); R=c.world(q)['torso'][:3,:3]; k=np.linalg.norm(R[:,0]); R=R/k; a=nv(R.T@nv(U(t)))
        if dec is not None: h=h+R.T@np.asarray(dec(t),float)/k
        p['ikR']=h; e=(coudes or {}).get('R',(-.75,.35,-.75)); p['elR']=nv(e(t) if callable(e) else e); g=gauche(t) if callable(gauche) else gauche
        if g is not None: p['ikL']=h+a*g; e=(coudes or {}).get('L',(.75,.35,-.75)); p['elL']=nv(e(t) if callable(e) else e)
        A.append(a)
    return np.array(A)
OFP=(0,-.02,-.10)                                                                 # creux de la main
def bat_poele(Ws,A,ref,sg=1.,auto=True):
    """(bâtons pour les contacts et la traînée, matrices de la poêle) : le plat mène le mouvement"""
    Mb=matrices_arme(Ws,A,ref,off=OFP,auto=auto); return Mb,np.array([poele_tenue(m[:3,3],m[:3,2],sg*m[:3,0]) for m in Mb])
def poele(P,Mp,Mb=None,chaud=None,nom='poele',tr=True,e=26.):
    """la poêle, sa lueur, sa traînée de braise"""
    M('fonteY',fonte_mat); o=bl.obj(nom,bl.mesh(nom,change(ville.poele(),{'fonte':'fonteY'}))); bl.A.mats(o,Mp); ch=chaud or (lambda t: .35); v=[float(min(1,max(0,ch(t)))) for t in P.t]; o['chaud']=v[0]; bl.A.prop(o,'chaud',v)
    ce=[(m@np.array([0,0,-.10,1]))[:3] for m in Mp]; l=bl.light('POINT','lpoele',0,hx('#ff6a24'),shadow_soft_size=.16); l.visible_glossy=False; bl.A.mats(l,[T(*q) for q in ce]); fx.lumiere(l,[e*x**1.8*(1+.10*fx.noise1(t*17,3)) for x,t in zip(v,P.t)])
    if Mb is not None and tr: S_=Suivi(Mb); sillage(P,S_,.40,1.07,'silP',.10,'sillF',3.5,9.,k=.95,fin=lambda t: .25+.75*min(1,ch(t)*1.4)); fx.mat_time(('sillF',),P.n); return o,S_
    return o,Suivi(Mb) if Mb is not None else None
def centre(Mp): return lambda t: (Mp[min(len(Mp)-1,max(0,int(round(t*FPS))))]@np.array([0,0,0,1.]))[:3]
def mk_souf(s,KH,U,g=.46,ref=(0,.4,1.),coudes=None):
    """fabrique la hampe du Souffleur : direction dans le monde ; à donner à croise()"""
    e=coudes or dict(R=(-.8,.3,-.6),L=(.8,.3,-.4)); return lambda Q,dec: matrices_arme([s.world(p) for p in Q],arme_m(s,Q,KH,U,g,e,dec),ref,auto=False)
def pose_hampe(s,Qs,MS,h,ref=(0,.4,1.),**k):
    """écrit le Souffleur et sa hampe dans la scène, après croise()"""
    AS=np.array([nv(np.linalg.inv(s.world(q)['torso'][:3,:3])@m[:3,2]) for q,m in zip(Qs,MS)]); Wt=anime(s,Qs,etoffe=1.5,**k); Mh=matrices_arme(Wt,AS,ref,auto=False); bl.A.mats(h,Mh); return Wt,Mh
YV=dict(ba=17,brow=-.05,gx=.25,gy=.12,happy=0,openL=.95,openR=.95)
def statues(P,seed=8,n=9,recul=.9):
    """quelques habitants de cire au fond, jamais entre la caméra et le combat"""
    z,m=allee((2.3,4.4),-6.,7.,1.5,seed); peuple(P,m,n,lambda r: (lambda q: (q[0],abs(q[1])+recul,q[2]))(z(r)))
def bas(H,k=1.): return lambda t: sum(k*math.exp(-9*(t-h))*(t>=h) for h in H)
def passe(X_,sig):
    """lissage sans retard d'une suite (n,k)"""
    X_=np.asarray(X_,float); m=max(1,int(sig*FPS*3)); g=np.exp(-.5*(np.arange(-m,m+1)/(sig*FPS))**2); g/=g.sum(); Y=np.concatenate([np.repeat(X_[:1],m,0),X_,np.repeat(X_[-1:],m,0)]); return np.stack([np.convolve(Y[:,q],g,'valid') for q in range(X_.shape[1])],1)
def cadrage(P,pos,pts,marge=(.13,.13,.10,.10),fov=(26,64),sig=.10,roulis=0.,foc=None,fs=2.8,secousses=(),hand=.5,trem=.1,zoom=None,ancre=0.):
    """caméra qui garde toujours les points voulus dans l'image : pos(t) = où elle est, pts(t) = ce qu'on doit voir ; marges gauche, droite, haut, bas ; ancre 0 = centré, 1 = pieds posés sur la marge du bas"""
    ev=lambda q,t: np.asarray(q(t) if callable(q) else q,float); L=[]; g_,d_,h_,b_=marge
    for t in P.t:
        p=ev(pos,t); Q=np.array([ev(q,t) for q in (pts(t) if callable(pts) else pts)]); c=Q.mean(0)
        for _ in range(12):
            R=bl.look(p,c)[:3,:3]; q=(Q-p)@R; z=np.maximum(.2,-q[:,2]); u,v=q[:,0]/z,q[:,1]/z; kx=(u.max()-u.min())/(1-g_-d_); ky=(v.max()-v.min())/(1-h_-b_); k=max(kx*16/9,ky,2*math.tan(math.radians(fov[0])/2)); cx=(u.max()+u.min())/2-(g_-d_)*k*9/16/2; cy=(v.max()+v.min())/2-(b_-h_)*k/2+ancre*max(0,k*(1-h_-b_)-(v.max()-v.min()))/2; D=np.linalg.norm(c-p); c=p+nv(R@np.array([cx,cy,-1.]))*D
        L.append([*c,min(fov[1],2*math.degrees(math.atan(k/2)))])
    L=passe(L,sig); f=lambda t: L[min(len(L)-1,max(0,int(round(t*FPS))))]
    P.camera(lambda t: dict(p=ev(pos,t),t=f(t)[:3],fov=f(t)[3]*(zoom(t) if zoom else 1.),roll=roulis(t) if callable(roulis) else roulis,fs=fs,foc=np.linalg.norm(ev(foc,t)-ev(pos,t)) if foc is not None else None),shake=lambda t: sum([sh(t,q[0],q[1],q[2] if len(q)>2 else .45) for q in secousses],np.zeros(3))+trem*np.array([fx.noise1(t*24,1),fx.noise1(t*22,2),fx.noise1(t*20,3)]),hand=hand)
    print('   champ de %.0f à %.0f degrés'%(L[:,3].min(),L[:,3].max()),flush=True)
def orbite(K,c=(0,0,0)):
    """clés [(t, angle en degrés, distance, hauteur, mode)] autour de c : 0 = face au combat, négatif = côté Yvon"""
    ev=lambda q,t: np.asarray(q(t) if callable(q) else q,float)
    def f(t):
        i=max([j for j in range(len(K)) if K[j][0]<=t] or [0]); a=K[i]; b=K[min(i+1,len(K)-1)]; h=b[0]-a[0]; u=0. if h<=1e-6 else mode(t,a[0],h,b[4] if len(b)>4 else 'ez'); an,d,z=[lerp(a[q],b[q],u) for q in (1,2,3)]; o=ev(c,t); return np.array([o[0]+d*math.sin(math.radians(an)),o[1]-d*math.cos(math.radians(an)),z])
    return f
def souffleur_joues(P,niv=.5,perche=True,joues=False,e=22.):
    """le Souffleur aux joues de hamster : elles gonflent de chaque côté de la bouche, avec un rond rose ; la bouche et les yeux restent visibles"""
    c=Char('souf',A2.souffleur,mk=False); c.arrondit()                            # la tête est arrondie d'abord : les joues gardent leur forme
    if joues:
        M('rosej','#f0b9b0',rough=.30,coat=.5)
        for q,d in ((-1,'R'),(1,'L')): c.joint('joue'+d,'head',(q*.140,-.100,.138)); c.add('joue'+d,sphere(1,30,'porc',.084,.084,.079),sphere(1.012,30,'rosej',z0=61,z1=90).rx(90).rz(q*20).rx(-6).sc(.084,.084,.079))
    c.make(); A2.lanterne(P,c,niv,e=e); return c,(bl.obj('perche',bl.mesh('perche',A2.polem())) if perche else None)
def souf_gonfle(P,niv=.8,e=20.):
    """le même, avec l'éteignoir de guerre"""
    c,_=souffleur_joues(P,niv,False,True,e); return c,bl.obj('hampe',bl.mesh('halle_tout',hallebarde()))
# ------------------------------------------------------------------ m1 : trois coups, un tour complet, et il recule
def m1(X):
    P=arene(X,pl=dict(rings=2)); n=P.n; statues(P); H1,H2,H3=.28,.76,1.26; yv=Char('yvon',yvon); head_candle(yv,None,True,seed=5); s,h=souf_calme(P,.8,20.)
    q=lambda tz,f=34,**k: pose(yaw=YY,tz=tz,nz=face_a(YY,tz,f),**k)
    f=lambda t: min(1,max(0,(t-(H3-.42))/.42))**1.7; tour=lambda t: 360*f(t)                                       # le tour complet
    Ps=suite(yv,n,[(0,q(-32,tx=12,nx=-12,hz=-.09,sL=34,oL=34,eL=64)),(H1-.11,q(30,tx=-8,nx=-20,hz=-.01,sL=-16,oL=48,eL=44),.11,'in'),(H1+.10,q(38,tx=-12,nx=-18,hz=0.,sL=-24,oL=50,eL=40),.20,'out'),(H2-.14,q(4,tx=24,nx=-26,hz=-.15,sL=36,oL=46,eL=50),.13,'in'),(H2+.05,q(-14,tx=18,nx=-20,hz=-.12,sL=20,oL=56,eL=40),.18,'out'),(H3-.12,q(20,tx=8,nx=-10,hz=-.10,sL=6,oL=70,eL=24),.12,'in'),(H3+.04,q(40,tx=12,nx=-14,hz=-.13,sL=-20,oL=58,eL=34),.22,'out')],seed=3,vie=.6)
    XP=[(0,(-1.00,.04,0)),(.02,(-.72,.06,0),.26,'ez'),(H2-.20,(-.52,.12,0),.20,'ez'),(H3-.40,(-.26,.30,0),.40,'ez'),(H3+.10,(-.06,.26,0),.35,'ez')]; ce=lambda t: cles(t,XP)
    def pied(dx,dy,ph):
        def g(t): a=math.radians(tour(t)); c_=ce(t); k=f(t); return np.array([c_[0]+dx*math.cos(a)-dy*math.sin(a),c_[1]+dx*math.sin(a)+dy*math.cos(a),.05*abs(math.sin(math.pi*(k*2+ph)))*(0<k<1)+.07*max(0,math.sin(math.pi*min(1,max(0,(t-(.02+.10*ph))/.17))))+.06*max(0,math.sin(math.pi*min(1,max(0,(t-(H2-.2+.10*ph))/.15))))])
        return g
    for i,p in enumerate(Ps): t=P.t[i]; p['x'],p['y'],p['z']=ce(t); p['yaw']=YY+tour(t); p['z']+=.10*math.sin(math.pi*f(t))
    KH=[(0,(-.64,.02,.30)),(H1-.12,(-.46,-.40,.62),.10,'in'),(H1-.02,(-.22,-.50,.96),.10,'out'),(H2-.16,(-.30,-.46,.86),.08,'in'),(H2-.08,(-.30,-.52,.48),.08,'lin'),(H2+.02,(-.44,-.44,.36),.12,'out'),(H3-.42,(-.56,-.30,.62),.14,'ez'),(H3-.24,(-.88,-.10,.56),.12,'ez'),(H3-.08,(-.52,-.46,.62),.08,'in'),(H3+.03,(-.06,-.58,.70),.18,'out')]
    KU=[(0,(-.60,-.62,-.50)),(H1-.15,(.05,-.95,-.32),.07,'in'),(H1-.08,(.60,-.16,.76),.08,'lin'),(H1+.01,(.16,.16,.98),.14,'out'),(H2-.17,(.50,-.20,.84),.07,'in'),(H2-.10,(.96,.12,-.16),.10,'lin'),(H2+.01,(.72,-.40,-.34),.09,'out')]; T3=H3-.42; u0=dirs(T3,KU); a0=math.degrees(math.atan2(u0[1],u0[0])); e0=u0[2]/math.hypot(u0[0],u0[1]); a1=350.
    def U(t):
        if t<T3: return dirs(t,KU)
        a=a0+(a1-a0)*f(t)+30*eout(t,H3,H3+.20); e=e0+(1.7-e0)*ease(t,T3-.02,T3+.13)-(1.7-.10)*ease(t,T3+.17,T3+.37)+.50*ease(t,H3+.16,P.dur-.05); a=math.radians(a+20*ease(t,H3+.2,P.dur)); return np.array([math.cos(a),math.sin(a),e])
    AP=arme_m(yv,Ps,KH,U,None,dict(R=(-.7,.55,-.45))); rf=(0,1,.2); MB,_=bat_poele([yv.world(p) for p in Ps],AP,rf); pieds(yv,Ps,dict(R=pied(-.20,.10,0.),L=pied(.21,-.10,.5)))
    # --- le Souffleur frappe, frappe, puis se protège et glisse
    r=lambda tz,g=-34,**k: pose(yaw=YS_,tz=tz,nz=face_a(YS_,tz,g),**k)
    Qs=suite(s,n,[(0,r(24,tx=-10,nx=16)),(.04,r(-18,tx=24,nx=14,hz=-.06),H1-.05,'in'),(H1+.02,r(14,tx=-12,nx=20),.22,'out'),(H2-.22,r(30,tx=6,nx=18,hz=-.06),.10,'ez'),(H2-.12,r(-6,tx=30,nx=10,hz=-.18),.12,'in'),(H2+.04,r(10,tx=4,nx=18,hz=-.06),.20,'out'),(H3-.18,r(4,tx=10,nx=18,hz=-.10),.14,'ez'),(H3+.01,r(2,tx=-20,nx=26,hz=-.04),.12,'out'),(H3+.28,r(4,tx=15,nx=12,hz=-.20),.26,'ez')],seed=7,vie=.5)
    XS=[(0,(1.10,.05)),(H1+.02,(1.24,.05),.22,'out'),(H2-.20,(1.12,.05),.18,'ez'),(H2+.04,(1.26,.05),.22,'out'),(H3+.0,(2.12,.10),.60,'out')]
    for i,p in enumerate(Qs): p['x'],p['y']=cles(P.t[i],XS)
    KS=[(0,(-.10,-.46,.86)),(.05,(-.14,-.60,.62),H1-.07,'in'),(H1+.01,(-.06,-.46,.82),.20,'out'),(H2-.14,(-.12,-.62,.34),.13,'in'),(H2+.03,(-.10,-.50,.50),.18,'out'),(H3-.20,(-.12,-.56,.62),.17,'ez'),(H3+.02,(-.08,-.46,.74),.16,'out'),(H3+.30,(-.14,-.50,.50),.24,'ez')]
    US=lambda t: dirs(t,[(0,(.10,.10,1.)),(.05,(-.93,-.06,.02),H1-.06,'in'),(H1+.01,(-.42,-.05,.90),.17,'out'),(H2-.22,(-.10,.10,1.),.09,'ez'),(H2-.13,(-.90,-.08,-.40),.12,'in'),(H2+.03,(-.62,-.10,.62),.18,'out'),(H3-.20,(-.10,-.10,1.),.17,'ez'),(H3+.02,(.26,.02,1.),.14,'out'),(H3+.30,(-.34,-.08,.94),.26,'ez')])
    MS,pt=croise(MB,Qs,mk_souf(s,KS,US),(H1,H2,H3),za=(.50,.98),zb=((.60,1.02),(.60,1.02),(-.78,-.44)),dit='m1')
    W=VENT(.9,(-1.,.4,.3)); Wy=anime(yv,Ps,**BG,soft_=('mous','jaw'),souple=.5); Wt,Mh=pose_hampe(s,Qs,MS,h); Mb,Mp=bat_poele(Wy,AP,rf)
    P.face(yv,visage({**YV,'openL':1.02,'openR':1.02},None,(),((H1-.05,dict(ba=22)),(H2-.10,dict(gy=-.2)),(H3-.30,dict(openL=.45,openR=.45,ba=24)),(H3+.03,dict(openL=1.12,openR=1.12,ba=20)),(H3+.30,dict(openL=.80,openR=.80,ba=14))))); P.face(s,vc(None,((H1,dict(mouth='o',mo=.15)),(H1+.2,dict(mouth='line')),(H3,dict(mouth='o',mo=.55,ba=-10,brow=.05)))))
    hd=P.pts(Wy,'head',(0,-.1,.18),5.); hs=P.pts(Wt,'head',(0,-.1,.10),5.)
    hy=P.pts(Wy,'root',(0,0,.35),0); hh=P.pts(Wt,'root',(0,0,1.15),0); hu=P.pts(Wt,'head',(0,0,.75),0); mil=lambda t: L3(hd(t),hs(t),.5)*[1,1,0]
    cadrage(P,orbite([(0,-40,4.7,.55),(H1,-34,4.6,.58,'lin'),(H1+.12,-28,4.3,.60,'out'),(H2-.04,-14,4.5,.62),(H2+.10,-8,4.4,.58,'out'),(H3-.03,2,4.6,.60),(H3+.14,6,4.7,.46,'out'),(P.dur,14,4.9,.42)],mil),lambda t: (hd(t)+[-.30,0,.42],hy(t)-[.42,0,.25],hh(t)+[.30,0,0],hu(t)),(.05,.05,.05,.10),(34,62),.10,lambda t: lerp(-7,4,ease(t,0,H2))+4*ease(t,H3,H3+.1),lambda t: L3(hd(t),hs(t),.35),2.8,[(H1,2.4,.32),(H2,2.2,.32),(H3,4.2,.45)],.5,.12,None,.55)
    ch=lambda t: .30+.22*ease(t,H1,H1+.05)+.20*ease(t,H2,H2+.05)+.26*ease(t,H3,H3+.05)-.18*ease(t,H3+.1,P.dur); poele(P,Mp,Mb,ch); Sh=Suivi(Mh); sillage(P,Sh,.45,1.55,'silS',.08,'sillB',4.,9.,k=.75); fx.mat_time(('sillB',),n)
    E=[coup(P,H1,pt[0],1.05,(.3,-.5,.8),1),coup(P,H2,pt[1],.72,(.2,-.6,.3),2),coup(P,H3,pt[2],1.2,(.8,-.4,.35),3)]
    fs_=lambda t: np.array([cles(t,XS)[0]-.05,.0,.05])
    for j,t0 in enumerate(np.arange(H3+.04,H3+.44,.066)): etincelles(P,t0,fs_(t0),46,(-.7,-.25,.7),.7,(1.5,5.5),mat='goutte',r=.0045,seed=60+j,nom='go',long=.014)
    poussiere(P,9,lambda r_,t: tuple(fs_(t)+[r_.uniform(-.2,.2),r_.uniform(-.2,.3),.08]),lambda r_,q_,t: (r_.uniform(-1.6,.2),r_.uniform(.1,.9),r_.uniform(.4,1.4)),H3+.03,H3+.36,(.16,.34),(.45,.8),mat='brume',seed=5,op=.8)
    fx.braises(150,lambda r_,t: (r_.uniform(-2.6,2.6),r_.uniform(-1.,3.),r_.uniform(0,2.6)),lambda r_,q_,t: (r_.uniform(-.2,1.2),r_.uniform(-.4,.5),r_.uniform(.4,1.8)),n,seed=3,size=(.003,.009))
    contre(P,((240,'#6f95ff',(-3.0,4.2,3.4),.6),(250,'#7fa4ff',(3.5,4.2,3.8),.6),(60,'#a9c2ff',(2.2,-3.2,3.0),.55),(40,'#ffb877',(-2.0,-2.7,1.9),.4))); lum_bougie(yv,7.,n=n)
    finition(P,dict(exp=1.10),chocs=E,traits=[(0.,H1,.20,dict(c=(.5,.5),r0=.32,n=64,mode='par',ang=4.,col=(1.,.90,.74))),(H3-.26,H3+.02,.26,dict(c=(.5,.5),r0=.30,n=70,mode='par',ang=0.,col=(1.,.88,.70)))]); return P

# ------------------------------------------------------------------ m2 : il souffle, la poêle coupe le vent en deux
M('soufV',fx.ruban_mat,cols=('#2f5ac4','#6fa4ff','#a9cdff','#eef6ff'),k=(.20,.58,1.15),scroll=6.,thr=.36,scale=(2.6,.45),op=.80); M('soufW',fx.ruban_mat,cols=('#2a4fb4','#5f92ee','#a9cbff','#eaf4ff'),k=(.14,.42,.95),scroll=5.,thr=.36,scale=(1.8,.40),op=.62)
def vent_fendu(P,bm,cp,nf,t0,t1,nr=110,seed=0,W=(.030,.115),vit=2.3,mask=None,k=1.,R1=1.,L=2.3,mats_=('soufV','soufW')):
    """le souffle : de longs traits effilés partent de la bouche, s'écrasent sur la poêle, s'ouvrent en ombrelle et filent derrière"""
    q=np.random.default_rng(seed); J=[(6.2832*((j*.381966)%1.)+q.uniform(-.2,.2),q.uniform(.80,1.25),(j*.618)%1.,q.uniform(.30,.52),q.uniform(*W),q.uniform(.45,1.),int(j%3==0)) for j in range(nr)]; G=[]
    for i,t in enumerate(P.t):
        if not(t0<=t<=t1+.24): G.append(None); continue
        M_,C,nn=np.asarray(bm(t),float),np.asarray(cp(t),float),nv(np.asarray(nf(t),float)); e1=nv(np.cross([0,0,1.],nn)); e2=np.cross(nn,e1); cam=P.camM[i][:3,3]; a=ease(t,t0,t0+.06)*(1-ease(t,t1,t1+.24))*k; mk=mask(i) if mask else None; g=[]
        for th,kr,ph,sp,w,op,mt in J:
            x=(t-t0)*vit-ph*.92
            if x<=0: continue
            s0=(x%1.)*(1+sp)-sp; ua,ub=max(0.,s0),min(1.,s0+sp)
            if ub-ua<.03: continue
            rd=lambda b: e1*math.cos(b)+e2*math.sin(b); c_=[M_+rd(th)*.018,M_*.55+C*.45+rd(th+.12)*.125*kr,C+nn*.17+rd(th+.28)*.255*kr,C+nn*.045+rd(th+.42)*.40*kr,C-nn*.32+rd(th+.62)*.68*kr,C-nn*1.05+rd(th+.90)*.96*kr*R1,C-nn*L+rd(th+1.15)*1.22*kr*R1]; Q=smoothpts(np.array(c_),90); u=np.linspace(ua,ub,30); I=u*(len(Q)-1); j0=np.minimum(len(Q)-2,I.astype(int)); f=(I-j0)[:,None]; q_=Q[j0]*(1-f)+Q[j0+1]*f
            tg=np.gradient(q_,axis=0); sd=np.cross(tg,cam-q_); sd/=np.maximum(1e-9,np.linalg.norm(sd,axis=1,keepdims=True)); z=np.sin(math.pi*np.clip((u-s0)/sp,0,1)); al=z**.7*op*a
            if mk: al=al*mk(q_)
            g.append(fx.bande(q_,sd,w*(1.7 if mt else 1.)*(.35+1.15*u)*z**.55,mats_[mt],al*(.62 if mt else 1.),1.,nw=4)); g[-1].uv[:,1]+=ph*31
        G.append(join(g) if g else None)
    fx.par_image('vf%d'%seed,G); fx.mat_time(mats_,P.n)
def m2(X):
    P=arene(X,pl=dict(rings=2)); n=P.n; statues(P,9); B,R_,E_=.34,.86,1.16; yv=Char('yvon',yvon); head_candle(yv,None,True,seed=5); s,h=souf_gonfle(P,.8,20.); crepe_mats()
    tr=lambda t: ease(t,B,B+.05)*(1-ease(t,E_-.10,E_+.05)); X_=lambda t: -.40-.40*eout(t,B,B+.40,2)+.34*ease(t,R_-.10,R_+.06)
    q=lambda tz,f=52,**k: pose(yaw=70,tz=tz,nz=face_a(70,tz,f),**k)
    Ps=suite(yv,n,[(0,q(26,tx=4,nx=-12,hz=-.06)),(.06,q(6,tx=16,nx=-20,hz=-.15),.22,'ez'),(B+.02,q(8,tx=10,nx=-16,hz=-.17),.12,'out'),(R_-.16,q(4,tx=30,nx=-34,hz=-.20),.22,'ez'),(R_+.10,q(2,tx=24,nx=-8,hz=-.17),.2,'ez')],seed=4,vie=.6)
    for i,p in enumerate(Ps): t=P.t[i]; p['x'],p['y']=X_(t),.05; p['tx']+=1.1*tr(t)*math.sin(t*96); p['tz']+=1.0*tr(t)*math.sin(t*75+1); p['ny']+=1.2*tr(t)*math.sin(t*83+2)
    KH=[(0,(-.10,-.58,.70)),(.05,(-.14,-.54,.40),.22,'ez'),(B+.02,(-.13,-.48,.38),.10,'out'),(R_-.12,(-.12,-.56,.42),.20,'ez')]; U=lambda t: nv(dirs(t,[(0,(.96,.10,.20)),(.05,(.16,-.05,1.),.22,'ez'),(B+.02,(-.06,-.05,1.),.12,'out'),(R_-.12,(.20,-.05,1.),.2,'ez')])+.012*tr(t)*np.array([math.sin(t*101),math.cos(t*87),0]))
    rf=(0,-1,0); AP=arme_m(yv,Ps,KH,U,.17,dict(R=(-.8,.4,-.5),L=(.8,.4,-.5))); pieds(yv,Ps,dict(R=lambda t: np.array([X_(t)-.34+.10*ease(t,B,B+.3),.20,.09*math.sin(math.pi*min(1,max(0,(t-R_+.10)/.16)))]),L=lambda t: np.array([X_(t)+.16,-.16,0.])))
    r=lambda tz,g=-36,**k: pose(yaw=-66,tz=tz,nz=face_a(-66,tz,g),**k); gf=lambda t: ease(t,.02,B-.06)*(1-.78*ease(t,B,E_))
    Qs=suite(s,n,[(0,r(4,tx=8,nx=8,hz=-.12)),(.02,r(8,tx=-12,nx=-8,hz=-.03),.26,'ez'),(B-.02,r(2,tx=28,nx=2,hz=-.17),.10,'out'),(E_,r(4,tx=16,nx=6,hz=-.10),.2,'ez')],seed=7,vie=.5)
    for i,p in enumerate(Qs): t=P.t[i]; bz=1. if B<t<E_+.1 else 0.; p['x'],p['y']=1.92,.10; p['j']={**{'joue'+d: S(max(.15,1.16*gf(t)+.03*math.sin(t*62)*bz)) for d in 'RL'},'hat':RX(-8*gf(t)+2.5*bz*math.sin(t*52))}
    KS=[(0,(-.16,-.54,.44)),(B,(-.18,-.52,.36),.2,'ez')]; US=lambda t: dirs(t,[(0,(.10,.16,1.)),(B,(.20,.20,1.),.2,'ez')]); Q0=[dict(q_) for q_ in Qs]; MS=mk_souf(s,KS,US)(Qs,None); Wt,Mh=pose_hampe(s,Qs,MS,h)
    gust=lambda t: ease(t,B,B+.06)*(1-ease(t,E_-.05,E_+.12)); Wy=anime(yv,Ps,**BG,soft_=('mous','jaw'),souple=.6); Mb,Mp=bat_poele(Wy,AP,rf,-1.,auto=False); cp=centre(Mp); fy=yv.ex.get('flam')
    P.face(yv,visage({**YV,'openL':.62,'openR':.62,'ba':22,'gx':.1},None,(),((B-.12,dict(openL=1.1,openR=1.1,ba=4,brow=.06)),(B+.02,dict(openL=.34,openR=.34,ba=24,brow=-.05)),(R_+.06,dict(openL=1.15,openR=1.15,gy=-.35,gx=.2,ba=-2,brow=.10)))))
    P.face(s,vc(dict(mouth='o',mo=.35),((.10,dict(mo=.75,mw=.14)),(B-.08,dict(mouth='o',mo=.14,mw=.09,ba=8)),(B,dict(mo=.60,mw=.13,ba=14)),(E_,dict(mouth='line',mw=.12)))))
    bs=P.pts(Wt,'head',(0,-.22,.10),0.); hd=P.pts(Wy,'head',(0,-.1,.18),4.); hs=P.pts(Wt,'head',(0,-.05,.25),4.); hy=P.pts(Wy,'root',(0,0,.35),0)
    ce=lambda t: np.array([lerp(.55,.15,ease(t,.2,1.)),0,0]); cadrage(P,orbite([(0,20,4.6,.62),(B-.02,8,4.5,.74),(B+.10,2,4.2,.80,'out'),(R_-.10,-22,3.8,1.05,'ez'),(P.dur,-40,3.2,1.42,'ez')],ce),lambda t: (hd(t)+[-.30,0,.30],hy(t)-[.30,0,.0],cp(t)+[.1,0,.3],hs(t)+[.34,0,.42],hs(t)+[.36,0,-1.1]),(.05,.05,.05,.08),(34,62),.09,lambda t: lerp(5,-5,ease(t,0,R_)),lambda t: cp(t) if t>B else hs(t),2.6,[(B,2.6,.4),(R_,1.4,.3)],.5,.12,None,.4);
    ch=lambda t: .62-.10*ease(t,0,B)+.30*tr(t)*(.8+.2*math.sin(t*31)); poele(P,Mp,Mb,ch,tr=False,e=30.)
    g=crepe_geo(.27); V=g.v.astype(float); o=bl.obj('crepev',bl.mesh('crepev',g)); bl.A.mats(o,[m@T(0,0,.035) for m in Mp]); bl.morph(o,[crepe_onde(V,(0,0),.03+.05*tr(t),t*26,.27) for t in P.t])
    vent_fendu(P,bs,lambda t: cp(t)+[.03,0,0],lambda t: bs(t)-cp(t),B-.02,E_,seed=3,mask=lambda i: fx.degage(P.camM[i][:3,3],hd(P.t[i])+[.04,0,-.04],.20,.40))
    feuilles(46,lambda r_,t: (r_.uniform(1.4,3.6),r_.uniform(-1.6,1.8),r_.uniform(.1,2.7)),lambda r_,q_,t: (r_.uniform(-11,-6),r_.uniform(-.8,.8),r_.uniform(-.5,1.4)),n,seed=4,size=(.03,.07),t0=B-.04,t1=E_-.1,life=(.5,.9))
    bouffees(14,lambda r_,t: tuple(cp(t)+[-.05,r_.uniform(-.34,.34),r_.uniform(-.34,.34)]),lambda r_,q_,t: (r_.uniform(-4.5,-2.),(q_[1])*2.4,(q_[2]-1.3)*1.6+r_.uniform(0,.8)),n,mat='brume',seed=6,size=(.10,.22),grow=1.8,life=(.35,.7),t0=B+.04,t1=E_-.05,op=.9)
    for j,t0 in enumerate(np.arange(B+.02,E_-.12,.09)): etincelles(P,t0,cp(t0)+[.03,0,0],24,(-.7,-.2,.4),1.,(2.,7.),seed=80+j,nom='tr')
    for j,t0 in enumerate(np.arange(B+.03,B+.36,.075)): etincelles(P,t0,(X_(t0)-.05,-.10,.03),30,(-.8,-.2,.6),.7,(1.5,5.),mat='goutte',r=.0045,seed=100+j,nom='go',long=.014)
    coup_=(B,lambda t: cp(t),.55,(.72,.86,1.)); contre(P,((240,'#6f95ff',(-3.0,4.0,3.4),.6),(250,'#7fa4ff',(3.6,3.8,3.8),.6),(lambda t: 34+30*tr(t),'#a9ccff',lambda t: cp(t)+[.75,-1.1,.5],.4),(34,'#ffb877',(-1.9,-2.5,1.9),.4),(lambda t: 16*ease(t,R_-.1,R_+.1),'#ffc890',lambda t: cp(t)+[-.55,-.30,.25],.15))); lum_bougie(yv,7.,n=n)
    for o in bpy.data.objects:                                                    # pas de tache blanche dans les flaques
        if o.type=='LIGHT' and o.name.startswith(('f0_','f1_')): o.visible_glossy=False
    finition(P,dict(exp=1.10),chocs=[coup_],traits=[(B,E_,.34,dict(c=(.5,.5),r0=.28,n=84,mode='par',ang=6.,col=(.72,.86,1.)))]); return P

# ------------------------------------------------------------------ m3 : la crêpe
def crepe_visage(V,a,t=0.,k=0.):
    """la crêpe plaquée sur le visage (repère de la tête du Souffleur) : a = 0 disque plat devant lui, 1 elle épouse la figure ; k = onde du choc"""
    x,y=V[:,0]/.27,V[:,1]/.27; q=np.hypot(x,y); th=np.arctan2(y,x); ep=V[:,2]; on=.020*k*np.sin(17*q-46*t)*q; bo=.010*np.sin(5*th+.7)*q**3+.006*np.sin(11*th)*q**4
    f=x*1.18; X=.206*np.sin(f)*(1+.02*q); Y=-(.196*np.cos(f))*np.where(np.abs(f)<1.5,1.,1.)-.012-ep-on-bo; z0=.190+y*.150; bas=np.clip(-y-.45,0,1); Y=Y-.05*bas**1.5; Z=np.clip(z0,.052,.338)-.03*bas*(np.abs(x)<.9)
    W=np.stack([X,Y,Z],1); D=np.stack([V[:,0],-.215-ep-.02*k,.19+V[:,1]],1); return D*(1-a)+W*a
def tete_de(Ws): return lambda i: Ws[min(len(Ws)-1,max(0,i))]['head']
def gouttes(P,t0,pos,n=60,axe=(-1,-.3,.4),seed=0,v=(1.2,4.6)):
    """éclaboussures de pâte dorée"""
    M('pate','#f0bd6a',rough=.35,coat=.5,emi='#d98a2a',emi_k=.35); etincelles(P,t0,pos,n,axe,.95,v,(.35,.8),r=.013,grav=9.8,mat='pate',seed=seed,nom='pt',long=.006,etale=.09)
def m3(X):
    P=arene(X,pl=dict(rings=2)); n=P.n; statues(P,10); F_,S0=.27,.70; yv=Char('yvon',yvon); head_candle(yv,None,True,seed=5); s,h=souf_gonfle(P,.8,20.); crepe_mats()
    q=lambda tz,f=44,**k: pose(yaw=68,tz=tz,nz=face_a(68,tz,f),**k)
    Ps=suite(yv,n,[(0,q(4,tx=20,nx=-16,hz=-.16)),(.02,q(-14,tx=26,nx=-22,hz=-.20),.17,'ez'),(F_-.10,q(24,tx=-6,nx=-14,hz=0.),.11,'in'),(F_+.06,q(30,tx=-10,nx=-12,hz=.0),.25,'out')],seed=4,vie=.6)
    for i,p in enumerate(Ps): t=P.t[i]; p['x'],p['y']=-.52+.16*ease(t,F_-.12,F_+.05),.06; p['z']=.10*math.sin(math.pi*min(1,max(0,(t-F_+.09)/.22)))
    KH=[(0,(-.12,-.56,.42)),(.02,(-.30,-.52,.26),.17,'ez'),(F_-.10,(-.16,-.60,.80),.10,'in'),(F_+.05,(-.12,-.54,.92),.2,'out')]; U=lambda t: dirs(t,[(0,(.20,-.05,1.)),(.01,(.88,-.22,-.22),.17,'ez'),(F_-.10,(.80,-.10,.60),.10,'in'),(F_+.04,(.42,.05,.90),.16,'out')])
    NN=lambda t: dirs(t,[(0,(-1.,0,.2)),(.01,(-.05,0,1.),.17,'ez'),(F_-.10,(-.40,0,.92),.10,'in'),(F_+.04,(-1.,0,.25),.16,'out')])
    AP=arme_m(yv,Ps,KH,U,.17,dict(R=(-.8,.4,-.5),L=(.8,.4,-.5))); air=lambda t: math.sin(math.pi*min(1,max(0,(t-F_+.09)/.22))); pieds(yv,Ps,dict(R=lambda t: np.array([Ps[min(n-1,int(t*FPS))]['x']-.30,.22,.10*air(t)]),L=lambda t: np.array([Ps[min(n-1,int(t*FPS))]['x']+.18,-.14,.12*air(t)])))
    r=lambda tz,g=-34,**k: pose(yaw=-64,tz=tz,nz=face_a(-64,tz,g),**k); XS=1.86
    Qs=suite(s,n,[(0,r(4,tx=18,nx=4,hz=-.12)),(F_,r(6,tx=6,nx=8,hz=-.06),.25,'ez'),(S0-.01,r(-8,tx=-16,nx=-24,hz=-.02),.09,'out'),(S0+.16,r(6,tx=2,nx=-6,hz=-.08),.30,'ez')],seed=7,vie=.5)
    for i,p in enumerate(Qs): t=P.t[i]; k=max(0,t-S0); j=.30*(1-ease(t,0,.35)); p['x'],p['y']=XS+.16*eout(t,S0,S0+.3,2),.10; p['nz']+=9*math.exp(-6*k)*math.sin(34*k)*(k>0); p['j']={**{'joue'+d: S(max(.15,j)) for d in 'RL'},'hat':RX(-10*math.exp(-5*k)*math.cos(26*k)*(k>0))@RY(5*math.exp(-5*k)*math.sin(30*k)*(k>0))}
    KS=[(0,(-.18,-.52,.36)),(S0,(-.30,-.40,.42),.12,'out')]; US=lambda t: dirs(t,[(0,(.20,.20,1.)),(S0,(.42,.30,1.),.14,'out'),(S0+.2,(.30,.24,1.),.3,'ez')])
    gL=lambda t: ease(t,S0+.0,S0+.12); MS=mk_souf(s,KS,US,g=lambda t: .52)(Qs,None)
    for i,p in enumerate(Qs): t=P.t[i]; p['ikL']=L3(p['ikL'],np.array([.46+.05*math.sin(t*40),-.42,.86+.06*math.sin(t*33)]),gL(t))
    Wt,Mh=pose_hampe(s,Qs,MS,h); Wy=anime(yv,Ps,**BG,soft_=('mous','jaw'),souple=.6); Mb=matrices_arme(Wy,AP,(0,-1,0),off=OFP,auto=False); Mp=np.array([poele_tenue(m[:3,3],m[:3,2],NN(t)) for m,t in zip(Mb,P.t)]); cp=centre(Mp)
    P.face(yv,visage({**YV,'openL':1.1,'openR':1.1,'ba':-2,'brow':.10,'gy':-.3},None,(),((.10,dict(openL=.9,openR=.9,ba=16,brow=-.02,gy=.15)),(F_-.02,dict(openL=1.08,openR=1.08,ba=20))))); P.face(s,vc(dict(mouth='o',mo=.3,mw=.11),((F_+.10,dict(mouth='line',mw=.11)),(S0-.16,dict(brow=.12,ba=-8,mouth='o',mo=.25)),)))
    # la crêpe : dans la poêle, puis en disque qui tourne, puis sur la figure
    g=crepe_geo(.27); V=g.v.astype(float); iF=int(math.ceil(F_*FPS)); iS=int(math.ceil(S0*FPS)); p0=(Mp[iF]@np.array([0,0,.05,1]))[:3]; Hd=tete_de(Wt); but=(Hd(iS)@np.array([0,-.24,.19,1]))[:3]; o=bl.obj('crepev',bl.mesh('crepev',g)); Ms=[];Vs=[]; vol=lambda t: min(1,max(0,(t-iF/FPS)/((iS-iF)/FPS)))
    def au_vol(t): u=vol(t); return p0+(but-p0)*u+np.array([0,-.16,.42])*4*u*(1-u)*.5
    dv=nv(but-au_vol(iS/FPS-.04)); nf=Hd(iS)[:3,:3]@np.array([0,-1.,0])
    for i,t in enumerate(P.t):
        if i<iF: Ms.append(Mp[i]@T(0,0,.035+.03*ease(t,F_-.05,F_))); Vs.append(crepe_onde(V,(0,0),.05,t*20,.27))
        elif i<iS:
            u=vol(t); k=ease(u,.62,1.); a=nv(np.array([.30*math.sin(u*9),-.42,.86])*(1-k)+(-nf*-1.)*k); x=nv(np.cross([0,1.,0.],a)) if abs(a[1])<.95 else np.array([1.,0,0]); y=np.cross(a,x); m=np.eye(4); m[:3,0],m[:3,1],m[:3,2]=x,y,a; m[:3,3]=au_vol(t); Ms.append(m@RZ(1500*(t-iF/FPS))); Vs.append(crepe_onde(V,(-.22*(1-k)-.1,-.22*(1-k)),.07+.05*math.sin(t*30),t*34,.27))
        else: k=t-iS/FPS; Ms.append(Hd(i)); Vs.append(crepe_visage(V,min(1.,.55+k/.05),k,math.exp(-9*k)))
    bl.A.mats(o,Ms); bl.morph(o,Vs); ct=lambda t: np.array([np.interp(t,P.t,[m[q_,3] for m in Ms[:iS]]+[but[q_]]*(n-iS)) for q_ in range(3)])
    # caméra : elle part de la poêle, file avec la crêpe et s'arrête nez à nez
    hd=P.pts(Wy,'head',(0,-.1,.18),4.); hs=P.pts(Wt,'head',(0,-.10,.22),0.); hf=P.pts(Wt,'head',(0,-.10,.22),3.)
    P.camk([(0,(-.95,-3.35,1.30),lambda t: hd(t)+[.36,0,-.12],46,-4),(F_-.05,(-.55,-3.05,.95),lambda t: hd(t)+[.42,0,.0],48,-8,'ez'),(F_+.13,lambda t: ct(t)+[-.80,-.98,.06],lambda t: ct(t)*.72+hs(t)*.28,54,4,'ez'),(S0-.06,lambda t: ct(t)+[-.62,-.98,.02],lambda t: ct(t)*.45+hs(t)*.55,52,9,'lin'),(S0+.02,lambda t: but+[-.66,-1.22,-.02],lambda t: hs(t)+[0,0,.08],50,6,'out'),(P.dur,lambda t: but+[-.50,-1.46,-.10],lambda t: hf(t)+[0,0,.12],46,2,'ez')],foc=lambda t: cp(t) if t<F_ else ct(t) if t<S0 else hs(t)+[0,-.05,0],fs=2.2,secousses=[(F_,1.1,.25),(S0,3.8,.42)],hand=.4)
    ch=lambda t: .82-.25*ease(t,F_,P.dur); poele(P,Mp,Mb,ch,e=26.)
    M('blancO','#ffe9c0',rough=.5,emi='#ffdc9a',emi_k=9.,hz=False); eclat_etoile(P,S0,but,.40,'blancO',seed=4,n=11); anneau(P,S0,but,.80,.24,'feuR2',seed=4,a=.5); gouttes(P,S0,but,70,tuple(nf*.9+[0,0,.25]),seed=4)
    bouffees(7,lambda r_,t: tuple(but+[r_.uniform(-.2,.2),r_.uniform(-.1,.05),r_.uniform(-.16,.16)]),lambda r_,q_,t: tuple(nf*r_.uniform(.4,1.6)+[(q_[0]-but[0])*5,0,r_.uniform(.3,1.4)]),n,mat='fumeeb',seed=6,size=(.04,.08),grow=1.8,life=(.30,.55),t0=S0,t1=S0+.10,op=.5)
    fx.par_image('vapv',[vapeur(ct(t)+[0,0,.03],.16,3,17,t,W=.16) if t<S0-.02 else vapeur(hs(t)+[-.03,-.16,.02],.26,4,18,t,W=.10) if t>S0+.10 else None for t in P.t])
    fx.braises(90,lambda r_,t: tuple(ct(t)+[r_.uniform(-.25,.25),r_.uniform(-.2,.2),r_.uniform(-.05,.05)]),lambda r_,q_,t: (r_.uniform(-2.2,.2),r_.uniform(-.6,.6),r_.uniform(-.4,1.)),n,seed=3,size=(.003,.008),t0=F_-.05,life=(.2,.5))
    contre(P,((240,'#6f95ff',(-3.0,4.0,3.4),.6),(260,'#7fa4ff',(3.6,3.6,3.8),.6),(30,'#ffb877',(-1.9,-2.5,1.9),.4),(lambda t: 9*ease(t,F_-.1,F_+.05)+6*ease(t,S0-.1,S0),'#ffcf96',lambda t: ct(t)+[-.45,-.75,.10],.18),(lambda t: 13*ease(t,S0-.2,S0),'#a9c2ff',lambda t: hs(t)+[.75,-.85,.35],.3))); lum_bougie(yv,7.,n=n)
    finition(P,dict(exp=1.10),chocs=[(S0,but,.62,(1.,.90,.70))],traits=[(F_-.04,S0,.46,dict(c=lambda t: hs(t),r0=.30,n=90,col=(1.,.90,.72)))]); return P

# ------------------------------------------------------------------ m4 : le grand coup sur le chapeau
def chapeau_accordeon(P,s,H,f):
    """l'éteignoir qui sert de chapeau se tasse en accordéon : f(t) = tassement 0..1 (négatif : il s'étire)"""
    o=s.ob['hat']; V0=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',V0); V0=V0.reshape(-1,3).astype(float); z=V0[:,2]; w=ss(.02,.12,z); Vs=[]
    for t in P.t:
        k=f(t); q=max(0,k); r_=np.hypot(V0[:,0],V0[:,1])+1e-6; zn=np.where(z>.03,.03+(z-.03)*(1-.72*k),z); pl=.055*q*np.sin(2*math.pi*z*5.2)*w+.07*q*w*np.clip(z,0,.5); e=(r_+pl)/r_; Vs.append(np.stack([V0[:,0]*e,V0[:,1]*e,zn],1))
    bl.morph(o,Vs)
def m4(X):
    H=X.w('k03','il',-.17); J=.06; K1=((-1.45,-5.0,.34),(.08,0,2.27),56,-6); P=arene(X,pl=dict(rings=2),mp=lune_en(*K1,.37,.29),cam=K1[0],mr=30); n=P.n; statues(P,11); yv=Char('yvon',yvon); head_candle(yv,None,True,seed=5); s,h=souf_calme(P,.8,20.); crepe_mats()
    # --- lui : aveugle, il tâte devant ; puis la cloche sonne
    XS=1.55; r=lambda tz,g=-34,**k: pose(yaw=-58,tz=tz,nz=face_a(-58,tz,g),**k); ap=lambda t: max(0,t-H-.02); vb=lambda t: math.exp(-3.2*ap(t))*(t>H+.02)
    Qs=suite(s,n,[(0,r(10,tx=8,nx=-4,hz=-.08)),(.10,r(-14,tx=12,nx=2,hz=-.10),.30,'ez'),(.42,r(12,tx=2,nx=-6,hz=-.05),.26,'ez'),(H,r(4,tx=2,nx=6,hz=-.42),.07,'in'),(H+.10,r(4,tx=4,nx=4,hz=-.30),.30,'elast')],seed=7,vie=.5)
    for i,p in enumerate(Qs): t=P.t[i]; p['x'],p['y']=XS+.05*math.sin(t*5)+.28*eout(t,H+.12,H+.8,2),.10; p['ty']+=11*vb(t)*math.sin(2*math.pi*9.5*ap(t)); p['nz']+=13*vb(t)*math.sin(2*math.pi*9.5*ap(t)+1.); p['ny']+=9*vb(t)*math.cos(2*math.pi*9.5*ap(t)); p['sz']=1-.10*math.exp(-9*ap(t))*(t>H); p['sx']=1+.08*math.exp(-9*ap(t))*(t>H)
    KS=[(0,(-.30,-.40,.50)),(H,(-.36,-.36,.52),.1,'ez')]; US=lambda t: dirs(t,[(0,(.32,.24,1.)),(.4,(.22,.20,1.),.3,'ez'),(H,(.40,.30,1.),.1,'out')]); MS=mk_souf(s,KS,US,g=lambda t: .52)(Qs,None)
    for i,p in enumerate(Qs): t=P.t[i]; a=np.array([.30+.16*math.sin(t*13),-.62,.74+.12*math.sin(t*17+1)]); p['ikL']=L3(a,np.array([.52,-.30,.98+.05*math.sin(t*60)]),ease(t,H,H+.08))
    Wt,Mh=pose_hampe(s,Qs,MS,h); tas=lambda t: ein(t,H-.005,H+.06,1.4)*(1+.10*math.exp(-6*ap(t))*math.cos(40*ap(t))) if t>H-.005 else 0.; chapeau_accordeon(P,s,H,tas); top=lambda i,k=0.: (Wt[min(n-1,max(0,i))]['hat']@np.array([0,0,.985*(1-.72*k)+.02*k,1]))[:3]
    P.face(s,vc(dict(mouth='line',mw=.1),((H,dict(mouth='wavy',mw=.17,brow=.12,ba=-14)),)))
    # --- Yvon : course, saut devant la lune, les deux mains au manche
    iH=int(math.ceil(H*FPS)); tp=top(iH,tas(P.t[iH])); q=lambda tz,f=52,**k: pose(yaw=70,tz=tz,nz=face_a(70,tz,f),**k); A_=H-.24                                                   # A_ : fin de la suspension
    Ps=suite(yv,n,[(0,q(-10,tx=26,nx=-20,hz=-.18)),(J,q(-18,tx=-16,nx=4,hz=0.),.20,'out'),(A_-.12,q(-12,tx=-24,nx=10,hz=.0),.24,'ez'),(H-.10,q(2,tx=34,nx=-26,hz=.0),.10,'in'),(H+.14,q(-4,tx=6,nx=-14,hz=0.),.16,'out'),(H+.46,q(6,tx=30,nx=-24,hz=-.23),.12,'ez'),(H+.68,q(14,tx=8,nx=-14,hz=-.08),.26,'ez')],seed=4,vie=.5)
    KH=[(0,(-.12,-.56,.30)),(J-.03,(-.66,-.24,.64),.09,'in'),(J+.06,(-.55,.30,.90),.17,'out'),(A_-.12,(-.50,.36,.86),.2,'ez'),(H-.13,(-.58,-.16,1.00),.06,'in'),(H-.07,(-.12,-.56,.72),.07,'lin'),(H+.14,(-.14,-.52,.92),.16,'out'),(H+.44,(-.12,-.58,.42),.14,'ez')]
    U=lambda t: dirs(t,[(0,(.60,-.40,-.35)),(J,(-.05,-.05,.99),.24,'out'),(A_-.12,(-.32,-.05,.94),.22,'ez'),(H-.13,(.05,-.02,1.),.07,'in'),(H-.06,(.97,.0,.02),.06,'lin'),(H+.13,(.52,-.30,.80),.17,'out'),(H+.44,(.92,-.30,-.10),.16,'ez')])
    NN=lambda t: dirs(t,[(0,(-.5,0,.8)),(J,(-.45,-.88,-.15),.2,'ez'),(H-.14,(-1.,0,.05),.08,'in'),(H-.06,(-.02,0,1.),.06,'lin')])
    AP=arme_m(yv,Ps,KH,U,.17,dict(R=(-.8,.4,-.5),L=(.8,.4,-.5)))
    for i,p in enumerate(Ps):                                                     # en l'air : la poêle armée d'une seule main, l'autre pointe l'ennemi ; il la rejoint pour frapper
        t=P.t[i]; w=ease(t,J-.02,J+.12)*(1-ease(t,H-.13,H-.03)); p['ikL']=lerp(np.asarray(p['ikL'],float),np.array([.44,-.42,.66]),w)
    # hauteur et place réglées pour que le fond de la poêle touche le bout du chapeau à l'instant H
    def plat(i,p): W=yv.world(p); m=matrices_arme([W,W],[AP[i],AP[i]],(0,-1,0),off=OFP,auto=False)[0]; return (poele_tenue(m[:3,3],m[:3,2],NN(P.t[i]))@np.array([.0,-.02,-.015,1]))[:3]
    def rel(i): p=dict(Ps[i]); p['x']=p['y']=p['z']=0.; return plat(i,p)
    iR=iH+4; tR=iR/FPS; O_=[top(i,tas(P.t[i]))-rel(i) for i in range(iH,iR+1)]; dx,dy,dz=O_[0]; TL=H+.55; v0=1.7; D_=TL-tR; g0=2*(O_[-1][2]+v0*D_)/D_**2                     # posé sur le chapeau de iH à iR, puis il rebondit en arrière
    def XY(t):
        if t<iH/FPS-1e-6: return cles(t,[(0,(-1.75,-.10)),(.0,(-1.15,-.06),J+.10,'lin'),(J+.02,(dx-.12,dy),A_-J,'out'),(A_,(dx,dy),iH/FPS-A_,'ez')])
        if t<=tR: return O_[min(len(O_)-1,int(round(t*FPS))-iH)][:2]
        return O_[-1][:2]+np.array([-.46,-.30])*eout(t,tR,TL+.05,1.6)
    def vol(t):
        if t<J: return 0.
        if t<A_: return (dz+.42)*(1-(1-min(1,(t-J)/(A_-.10-J)))**2.4)
        if t<iH/FPS-1e-6: return lerp(dz+.42,dz,ein(t,A_,iH/FPS,2.2))
        if t<=tR: return float(O_[min(len(O_)-1,int(round(t*FPS))-iH)][2])
        k=t-tR; return max(0.,float(O_[-1][2])+v0*k-.5*g0*k*k)
    for i,p in enumerate(Ps): t=P.t[i]; p['x'],p['y']=XY(t); p['z']=vol(t)
    air=lambda t: ease(t,J-.01,J+.08)*(1-ease(t,TL-.09,TL)); pieds(yv,Ps,dict(R=lambda t: np.array([XY(t)[0]-.28,XY(t)[1]+.18,0]),L=lambda t: np.array([XY(t)[0]+.24,XY(t)[1]-.16,0])),air=air,repli=dict(R=(-.05,-.16,-.20),L=(.06,.12,-.24))); course(Ps,-.3,J+.02,.9)
    Wy=anime(yv,Ps,**BG,soft_=('mous','jaw'),souple=.8); Mb=matrices_arme(Wy,AP,(0,-1,0),off=OFP,auto=False); vq=lambda t: math.exp(-5*ap(t))*(t>H+.13); Mp=np.array([poele_tenue(m[:3,3],nv(m[:3,2]+[0,0,.10*vq(t)*math.sin(ap(t)*95)]),NN(t)) for m,t in zip(Mb,P.t)]); cp=centre(Mp); print('   dessous de la poêle / bout du chapeau : %s'%', '.join('%.2f s %+.0f mm'%(P.t[i],1000*((Mp[i]@np.array([0,-.02,-.004,1]))[2]-top(i,tas(P.t[i]))[2])) for i in range(iH-2,min(n,iH+5))),flush=True)
    P.face(yv,visage({**YV,'openL':1.02,'openR':1.02,'gy':.35},None,(),((J+.10,dict(openL=1.12,openR=1.12,ba=20,gx=.55,gy=-.20)),(H-.08,dict(openL=.40,openR=.40,ba=26)),(H+.12,dict(openL=1.05,openR=1.05,ba=6,brow=.06,gy=.2)),(H+.5,dict(openL=1.0,openR=1.0,happy=0,ba=10)))))
    # --- la crêpe : sur la figure, puis elle saute au plafond
    g=crepe_geo(.27); V=g.v.astype(float); o=bl.obj('crepev',bl.mesh('crepev',g)); Ms=[];Vs=[]; p0=(Wt[iH]['head']@np.array([0,-.26,.22,1]))[:3]
    for i,t in enumerate(P.t):
        k=t-(iH+1)/FPS
        if k<0: Ms.append(Wt[i]['head']); Vs.append(crepe_visage(V,1.,t,.18*abs(math.sin(t*9))))
        else: Ms.append(T(*(p0+np.array([-1.5*k,-1.2*k,6.6*k-2.6*k*k])))@RZ(20)@RX(90-760*k)@RY(30*math.sin(k*9))); Vs.append(crepe_onde(V,(.35*math.sin(k*13),.28*math.cos(k*11)),.12,k*20,.27))
    bl.A.mats(o,Ms); bl.morph(o,Vs)
    hd=P.pts(Wy,'head',(0,-.1,.18),5.); hs=P.pts(Wt,'head',(0,-.05,.25),4.); ht=lambda t: hs(t)+[0,0,.45]
    P.camk([(0,(-1.95,-4.8,.40),lambda t: np.array([.10,0,1.60]),58,-9),(J+.10,(-1.75,-4.9,.36),lambda t: np.array([.02,0,2.0]),56,-8,'ez'),(A_,K1[0],K1[1],K1[2],K1[3],'ez'),(H-.02,(-1.30,-4.85,.36),(.62,0,2.22),59,-2,'ez'),(H+.05,(-.95,-4.05,.62),(.95,0,2.16),54,5,'out'),(H+.42,(-.85,-4.55,.60),(.56,0,1.78),58,3,'ez'),(P.dur,(-.65,-4.80,.62),(.56,0,1.50),57,1,'ez')],foc=lambda t: L3(hd(t),hs(t),.55),fs=2.8,secousses=[(J,1.2,.25),(H,5.2,.55),(TL,1.8,.3)],hand=.45,trem=.12)
    ch=lambda t: .55+.40*ease(t,J,A_)-.35*ease(t,H+.05,P.dur); poele(P,Mp,Mb,ch,e=30.)
    pt=tp; E=[coup(P,H,pt,1.25,(-.1,-.4,1.),1)]; anneau(P,H,pt+[0,0,-.05],2.3,.40,'feuR2',(.10,-.18,1.),seed=11,a=.9); anneau(P,H+.05,pt+[0,0,-.25],1.7,.34,'soufR',(.06,-.12,1.),seed=12,a=.8); fx.mat_time(('soufR','feuR2'),n)
    G=[]
    for t in P.t: k=(t-H-.05)/.45; G.append(fx.onde(.3+4.4*eout(k,0,1,2),.0,.42*(1-k)+.02,'soufR',(XS,.1,0),a=(1-k)**.8*.7) if 0<=k<1 else None)
    fx.par_image('ondeB',G); etincelles(P,H+.04,(XS,.1,.04),110,(0,0,1),1.,(2,7),mat='goutte',r=.005,seed=2,nom='go',long=.012); etincelles(P,TL,(XY(TL)[0],XY(TL)[1],.04),70,(0,0,1),1.,(1.5,5),mat='goutte',r=.0045,seed=5,nom='go',long=.012); etincelles(P,J,(-1.1,-.05,.03),60,(-.4,-.2,1),1.,(1.5,5),mat='goutte',r=.0045,seed=6,nom='go',long=.012)
    poussiere(P,8,lambda r_,t: (XS+r_.uniform(-.4,.4),r_.uniform(-.3,.4),.08),lambda r_,q_,t: ((q_[0]-XS)*6,r_.uniform(-.4,1.2),r_.uniform(.2,1.)),H+.04,H+.09,(.2,.4),(.5,.8),mat='brume',seed=5,op=.8)
    fx.braises(170,lambda r_,t: (r_.uniform(-2.2,2.6),r_.uniform(-1.,3.),r_.uniform(0,3.4)),lambda r_,q_,t: (r_.uniform(-.5,.9),r_.uniform(-.4,.5),r_.uniform(.4,2.)),n,seed=3,size=(.003,.010))
    contre(P,((230,'#6f95ff',(-3.0,4.2,3.8),.6),(270,'#7fa4ff',(3.6,3.8,4.2),.6),(62,'#a9c2ff',(2.4,-3.2,2.6),.55),(36,'#ffb877',(-2.2,-2.6,1.8),.4),(lambda t: 12*ease(t,J,J+.2)*(1-ease(t,H+.5,P.dur)),'#ffd2a0',lambda t: hd(t)+[-.25,-1.05,.05],.2))); lum_bougie(yv,7.,n=n)
    finition(P,dict(exp=1.10),chocs=E,encres=[(H,2,0)],traits=[(H-.17,H+.02,.36,dict(c=(.5,.5),r0=.30,n=80,mode='par',ang=80.,col=(1.,.88,.70)))]); return P

# ------------------------------------------------------------------ m5 : service !
def m5(X):
    P=arene(X,pl=dict(rings=2)); n=P.n; statues(P,12,9,1.6); PL,BO=.33,.54; yv=Char('yvon',yvon); head_candle(yv,None,True,seed=5); s,h=souf_calme(P,.8,20.); crepe_mats()
    q=lambda tz,f=4,**k: pose(x=.20,y=.10,yaw=14,tz=tz,nz=face_a(14,tz,f),**k); b=dict(gR=14,kR=20,qR=10,gL=6,kL=14,qL=10,sL=-24,oL=44,eL=70)
    Ps=suite(yv,n,[(0,q(6,tx=-4,nx=-26,ny=-6,hz=-.05,**b)),(.10,q(8,tx=-2,nx=-22,ny=-6,hz=-.07,**b),.22,'ez'),(PL-.02,q(10,tx=10,nx=10,ny=-4,hz=-.13,**b),.09,'out'),(PL+.10,q(4,tx=-3,nx=-6,ny=5,hz=-.04,**b),.26,'back')],seed=4,vie=.6); barbe(P,Ps,lambda t: None)
    KH=[(0,(-.46,-.50,.34)),(PL-.10,(-.46,-.51,.40),.10,'ez'),(PL-.01,(-.46,-.50,.22),.07,'out'),(PL+.08,(-.46,-.52,.36),.26,'back')]; U=lambda t: dirs(t,[(0,(.10,-.97,.10)),(PL-.01,(.10,-.98,-.03),.07,'out'),(PL+.08,(.12,-.97,.12),.24,'back')])
    AP=arme_m(yv,Ps,KH,U,None,dict(R=(-.7,.5,-.6))); Wy=anime(yv,Ps,soft_=('mous','jaw'),souple=.22); Mb=matrices_arme(Wy,AP,(0,-1,0),off=OFP,auto=False); Mp=np.array([poele_tenue(m[:3,3],m[:3,2],(0,0,1)) for m in Mb]); cp=centre(Mp)
    P.face(yv,visage({**YV,'openL':1.1,'openR':1.1,'ba':-4,'brow':.10,'gx':-.25,'gy':.75},None,(),((PL-.10,dict(gy=.2)),(PL,dict(gy=-.35,openL=.9,openR=.9)),(PL+.17,dict(happy=1,openL=0.,openR=0.,ba=-6,brow=.10)))))
    # la crêpe retombe du ciel
    g=crepe_geo(.27); V=g.v.astype(float); o=bl.obj('crepev',bl.mesh('crepev',g)); Ms=[];Vs=[]; iP=int(math.ceil(PL*FPS)); ar=(Mp[iP]@np.array([0,0,.035,1]))[:3]
    for i,t in enumerate(P.t):
        k=(iP-i)/FPS; hh_=2.2*k+13.*k*k; an=min(900*k,math.degrees(math.asin(min(1,.80*hh_/.27))) if hh_<.30 else 1e9)
        if i<iP: Ms.append(T(*(cp(t)+np.array([-.22*k,.30*k,.035+hh_])))@RZ(25)@RX(an)@RY(24*math.sin(k*14)*min(1,hh_/.35))); Vs.append(crepe_onde(V,(.30*math.sin(k*12),.24*math.cos(k*10)),.12,k*22,.27))
        else: k=t-iP/FPS; w=math.exp(-7*k); r_=np.hypot(V[:,0],V[:,1])/.27; v=crepe_onde(V,(0,0),.05+.10*w,k*22,.27); v[:,2]+=.045*w*np.sin(9*r_-38*k)*r_+.03*w*math.sin(k*44)*r_**2; Ms.append(Mp[i]@T(0,0,.035)@RZ(25)); Vs.append(v)
    bl.A.mats(o,Ms); bl.morph(o,Vs)
    # derrière : il sonne encore ; le chapeau se détend d'un coup
    r=lambda tz,g_=-20,**k: pose(yaw=-40,tz=tz,nz=face_a(-40,tz,g_),**k); vb=lambda t: .55*math.exp(-1.6*t); Qs=suite(s,n,[(0,r(4,tx=4,nx=4,hz=-.20))],seed=7,vie=.5)
    for i,p in enumerate(Qs): t=P.t[i]; k=max(0,t-BO); p['x'],p['y']=1.02+.06*math.sin(t*4),2.0; p['ty']+=9*vb(t)*math.sin(2*math.pi*8*t); p['nz']+=12*vb(t)*math.sin(2*math.pi*8*t+1); p['ny']+=8*vb(t)*math.cos(2*math.pi*8*t); p['hz']+=.10*math.exp(-7*k)*math.sin(30*k)*(k>0)
    KS=[(0,(-.36,-.36,.52))]; US=lambda t: nv((.30+.05*math.sin(t*50)*vb(t),.24,1.)); MS=mk_souf(s,KS,US,g=lambda t: .52)(Qs,None)
    for i,p in enumerate(Qs): p['ikL']=np.array([.50,-.34,.62+.03*math.sin(P.t[i]*45)])
    Wt,Mh=pose_hampe(s,Qs,MS,h); chapeau_accordeon(P,s,-1,lambda t: 1.-.04*math.sin(t*40)*math.exp(-3*t) if t<BO-.09 else lerp(1.,1.12,ease(t,BO-.09,BO)) if t<BO else 1.12-1.12*(1-math.exp(-13*(t-BO))*math.cos(34*(t-BO)))); P.face(s,vc(dict(mouth='wavy',mw=.17,brow=.12,ba=-14)))
    hd=P.pts(Wy,'head',(0,-.2,.18),3.); P.camk([(0,(-.55,-3.70,1.62),lambda t: hd(t)+[.10,0,.10],50,5),(PL-.02,(-.42,-3.50,1.66),lambda t: L3(hd(t),cp(t),.42)+[.10,0,.0],50,3,'ez'),(PL+.10,(-.34,-3.32,1.64),lambda t: L3(hd(t),cp(t),.40)+[.10,0,.0],50,-2,'back'),(P.dur,(-.16,-3.10,1.58),lambda t: L3(hd(t),cp(t),.34)+[.10,0,.02],49,-3,'ez')],foc=lambda t: L3(hd(t),cp(t),.4),fs=2.6,secousses=[(PL,1.3,.25)],hand=.45)
    poele(P,Mp,Mb,lambda t: .50-.18*ease(t,0,P.dur)+.14*math.exp(-((t-PL-.03)/.06)**2),tr=False,e=22.)
    fx.par_image('vapc',[join([vapeur(cp(t)+[dx_,dy_,.05],.10+hv*ease(t,PL,PL+.42),2,17+k_,t+k_*.7,W=.10) for k_,(dx_,dy_,hv) in enumerate(((-.12,.02,.52),(.10,-.04,.44),(.0,.10,.62)))]) if t>PL+.03 else None for t in P.t]); bouffees(7,lambda r_,t: tuple(ar+[r_.uniform(-.2,.2),r_.uniform(-.2,.2),.02]),lambda r_,q_,t: ((q_[0]-ar[0])*5,(q_[1]-ar[1])*5,r_.uniform(.3,1.)),n,mat='fumeeb',seed=6,size=(.03,.07),grow=1.7,life=(.3,.55),t0=PL,t1=PL+.05,op=.55); M('pate','#f0bd6a',rough=.35,coat=.5,emi='#d98a2a',emi_k=.35); etincelles(P,PL,ar,26,(0,-.1,1.),.9,(1.,3.4),(.3,.6),r=.009,mat='pate',seed=4,nom='pt',long=.006,etale=.12)
    fx.braises(70,lambda r_,t: (r_.uniform(-1.2,1.2),r_.uniform(-1.4,1.6),r_.uniform(.2,2.2)),lambda r_,q_,t: (r_.uniform(-.2,.2),r_.uniform(-.2,.2),r_.uniform(.1,.7)),n,seed=3,size=(.002,.006))
    contre(P,((150,'#6f95ff',(-2.2,2.6,3.0),.5),(170,'#7fa4ff',(2.4,2.4,3.2),.5),(24,'#ffc48a',(1.3,-2.2,1.9),.35),(14,'#a9c2ff',(-1.9,-1.7,2.1),.35))); lum_bougie(yv,7.,n=n)
    [setattr(o_,'visible_glossy',False) for o_ in bpy.data.objects if o_.type=='LIGHT' and o_.name.startswith('f1_')]; finition(P,dict(exp=1.10)); return P

# ------------------------------------------------------------------ s30 : touche pas à mon apprenti !
def s30(X):
    """l'éteignoir tombe sur Plume ; Yvon arrive en glissade, sa poêle encaisse, puis il renvoie le tout"""
    H=.20; TO=X.w('y02','Touche'); AP_=X.w('y02','apprenti'); R_=AP_+.10; C0=np.array([.10,-.02,1.14]); K1=((-.55,-4.20,.36),(.12,0,1.26),60,-8); P=arene(X,pl=dict(rings=2),mp=lune_en(*K1,.66,.24),cam=K1[0],mr=30); n=P.n; statues(P,7); vo=Voix(X.mots('y02')); iH=int(math.ceil(H*FPS)); E=1.55
    yv=Char('yvon',yvon); head_candle(yv,None,True,seed=5); s,_=A2.le_souffleur(P,.8,perche=False,e=20.); h=bl.obj('hampe',bl.mesh('halle_nue',hallebarde(cone=False))); co=bl.obj('cone',bl.mesh('cone_g',cone_guerre())); c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058)
    # --- Yvon : glissade, bras tendu ; il tient ; il renvoie
    q=lambda tz,f=52,**k: pose(yaw=62,tz=tz,nz=face_a(62,tz,f),**k); # C0 : centre de la poêle au choc
    Ps=suite(yv,n,[(0,q(-6,tx=-12,nx=2,hz=-.16)),(H,q(16,tx=10,nx=2,hz=-.13),.16,'ez'),(H+.07,q(14,tx=16,nx=-2,hz=-.24),.08,'out'),(TO-.08,q(12,tx=6,nx=4,hz=-.12),.40,'ez'),(TO+.06,q(20,tx=12,nx=-4,hz=-.12),.12,'back'),(R_-.12,q(6,tx=22,nx=-12,hz=-.24),.20,'ez'),(R_+.04,q(30,tx=-8,nx=8,hz=.0),.14,'out'),(P.dur,q(26,tx=0,nx=0,hz=-.07),.35,'ez')],seed=4,vie=.7); barbe(P,Ps,vo)
    KH=[(0,(-.30,-.38,.46)),(H,(-.24,-.50,.58),.16,'ez'),(H+.07,(-.24,-.46,.54),.07,'out'),(TO,(-.26,-.50,.56),.3,'ez'),(R_-.12,(-.26,-.42,.50),.2,'ez'),(R_+.04,(-.14,-.52,1.00),.13,'out')]
    hw=lambda i: (yv.world(Ps[i])['torso']@np.append(cles(P.t[i],KH),1.))[:3]; h0=hw(iH); sb=min(.8,max(-.2,(C0[2]-h0[2])/.74)); ub=np.array([*(nv((.93,-.36,0))[:2]*math.sqrt(1-sb*sb)),sb]); base=C0-.74*ub-h0
    U=lambda t: dirs(t,[(0,(.10,-.55,-.10)),(H,ub,.17,'ez'),(H+.07,ub+[0,0,-.10],.06,'out'),(TO,ub,.3,'ez'),(R_-.12,ub+[0,0,-.08],.2,'ez'),(R_+.04,(.55,-.18,.95),.12,'out')])
    NN=lambda t: dirs(t,[(0,(-.75,-.30,.55)),(H,(-.20,-.26,.94),.16,'ez'),(R_-.12,(-.16,-.24,.95),.2,'ez'),(R_+.04,(.45,-.20,.86),.12,'out')])
    gl=lambda t: -1.75*(1-ein(t,-.22,H,1.15))+.0*t
    for i,p in enumerate(Ps): t=P.t[i]; k=max(0,t-H); p['x'],p['y']=base[0]+gl(t),base[1]+.10*(1-ease(t,0,H)); p['hz']+=.035*math.exp(-8*k)*math.sin(44*k)*(k>0); p['tz']+=1.2*math.exp(-3*k)*math.sin(70*k)*(k>0)
    AP=arme_m(yv,Ps,KH,U,None,dict(R=(-.8,.4,-.5))); sx=lambda t: base[0]+gl(t)
    for i,p in enumerate(Ps): t=P.t[i]; p['ikL']=L3(np.array([.62,.16,.46]),np.array([.44,-.34,.40]),ease(t,TO-.1,TO+.1)*(1-ease(t,R_-.02,R_+.08)))
    pieds(yv,Ps,dict(R=lambda t: np.array([sx(t)-.42-.05*ease(t,H,H+.2),base[1]+.24,0]),L=lambda t: np.array([sx(t)+.34+.10*ease(t,R_-.1,R_+.05),base[1]-.20,.0])))
    Wy=anime(yv,Ps,**BG,soft_=('mous','jaw'),souple=.35); Mb=matrices_arme(Wy,AP,(0,-1,0),off=OFP,auto=False); vq=lambda t: math.exp(-7*max(0,t-H))*(t>H)+.8*math.exp(-8*max(0,t-R_))*(t>R_)
    Mp=np.array([poele_tenue(m[:3,3],nv(m[:3,2]+[0,0,.05*vq(t)*math.sin(t*150)]),NN(t)) for m,t in zip(Mb,P.t)]); cp=centre(Mp); nn=lambda t: Mp[min(n-1,max(0,int(round(t*FPS))))][:3,2]
    # --- le cône : il tombe, il pèse sur la poêle, il est renvoyé en l'air
    def cone(t):
        if t<iH/FPS-1e-6: return cp(iH/FPS)+nn(iH/FPS)*.035+np.array([.12,.10,1.30])*(1-ein(t,-.10,iH/FPS,1.7)),-10*(1-ease(t,0,H))
        b=cp(t)+nn(t)*.035
        k=t-H; r=max(0.,t-R_)
        return b+nn(t)*(.07*abs(math.sin(19*k))*math.exp(-9*k))+np.array([.75,.30,1.35])*(1-math.exp(-7*r))*(r>0),5*math.sin(30*k)*math.exp(-7*k)+46*(1-math.exp(-8*r))
    Mc=[]; hk=[]
    for t in P.t: b,a=cone(t); m=T(*b)@RY(a)@T(0,0,.335*E)@S(E); Mc.append(m); hk.append(m[:3,3].copy())
    bl.A.mats(co,Mc); hk=np.array(hk); ac=np.array([.255,0,HZ1+.085])
    # --- le Souffleur : la hampe suit le cône (le corps glisse, les mains montent ou descendent)
    r=lambda tz,g=-20,**k: pose(yaw=-34,tz=tz,nz=face_a(-34,tz,g),**k)
    Qs=suite(s,n,[(0,r(8,tx=-14,nx=8,hz=.0)),(H,r(-2,tx=20,nx=12,hz=-.10),.18,'in'),(H+.08,r(0,tx=13,nx=6,hz=-.06),.10,'out'),(TO,r(-4,tx=22,nx=6,hz=-.10),.4,'ez'),(R_-.03,r(-4,tx=24,nx=6,hz=-.11),.2,'ez'),(R_+.10,r(16,tx=-16,nx=-8,hz=-.03),.14,'out'),(P.dur,r(10,tx=-6,nx=2,hz=-.08),.3,'ez')],seed=7,vie=.5)
    KS=[(0,(-.14,-.42,1.04)),(H,(-.14,-.56,.80),.16,'in'),(R_-.03,(-.14,-.54,.78),.2,'ez'),(R_+.10,(-.16,-.40,1.05),.14,'out')]; US=lambda t: dirs(t,[(0,(-.45,-.89,0.)),(H,(-.52,-.85,0),.18,'ez'),(R_-.03,(-.50,-.87,0),.2,'ez'),(R_+.10,(-.62,-.78,0),.16,'out')])
    ref=(0,.0,-1.); e_=dict(R=(-.8,.3,-.6),L=(.8,.3,-.4)); La=math.hypot(ac[0],ac[2]); fi=math.atan2(ac[0],ac[2]); az=passe([nv(US(t)[:2]) for t in P.t],.02); Us=[]
    for k_,t in enumerate(P.t): ph=(s.world(Qs[k_])['torso']@np.append(cles(t,KS),1.))[:3]; be=math.asin(min(.97,max(-.97,(hk[k_][2]-ph[2])/La)))+fi; Us.append([*(nv(az[k_])*math.cos(be)),math.sin(be)])
    Us=np.array(Us); fab=lambda: (lambda A_: matrices_arme([s.world(p) for p in Qs],A_,ref,auto=False))(arme_m(s,Qs,KS,lambda t: Us[min(n-1,int(round(t*FPS)))],-.44,e_)); MS=fab(); D=hk-np.array([(m@np.append(ac,1.))[:3] for m in MS])
    for p,d in zip(Qs,D): p['x']+=d[0]; p['y']+=d[1]
    MS=fab(); D=hk-np.array([(m@np.append(ac,1.))[:3] for m in MS]); print('   écarts par image :',' '.join('%d:%.0f'%(i_,1000*np.linalg.norm(d_)) for i_,d_ in enumerate(D) if np.linalg.norm(d_)>.02),flush=True); print('   hampe : pente %.0f à %.0f degrés, écart au cône %.0f mm, corps x %.2f à %.2f, y %.2f à %.2f'%(np.degrees(np.arcsin(Us[:,2])).min(),np.degrees(np.arcsin(Us[:,2])).max(),1000*np.abs(D).max(),min(p['x'] for p in Qs),max(p['x'] for p in Qs),min(p['y'] for p in Qs),max(p['y'] for p in Qs)),flush=True)
    AS=np.array([nv(np.linalg.inv(s.world(p)['torso'][:3,:3])@m[:3,2]) for p,m in zip(Qs,MS)]); Wt=anime(s,Qs,etoffe=1.5); bl.A.mats(h,matrices_arme(Wt,AS,ref,auto=False))
    # --- Plume, accroupi dessous
    fx_=np.array([.93,-.37]); O=np.array([.14,.42])+.98*fx_; qp=lambda pi,tx,nx,nz=0.,**k: pose(x=O[0],y=O[1],yaw=68,pitch=pi,tx=tx,nx=nx,nz=nz,**{**dict(sR=-46,oR=26,eR=12,sL=-46,oL=26,eL=12),**k})
    Pc=suite(c,n,[(0,qp(-74,12,18,-10,sR=96,oR=10,eR=96,sL=92,oL=12,eL=92)),(H,qp(-78,12,24,-14,sR=100,oR=8,eR=112,sL=96,oL=10,eL=110),.06,'out'),(H+.40,qp(-80,8,-2,-26),.30,'ez')],seed=3); hp=O-.36*fx_; pieds(c,Pc,dict(R=lambda t: (*(hp+.40*fx_+np.array([-.10,-.12])),0),L=lambda t: (*(hp+.30*fx_+np.array([.10,.13])),0))); anime(c,Pc); P.face(c,visage(dict(openL=0.,openR=0.,mouth='wavy',mw=.15,brow=.1,ba=-12),None,(),((H+.36,dict(openL=0.,openR=1.12,gy=.7,gx=-.4)),(H+.52,dict(openL=1.15,openR=1.15,gx=-.6,gy=.5,mouth='o',mo=.35)))))
    P.face(yv,visage({**YV,'openL':1.0,'openR':1.0,'ba':20,'brow':-.06,'gx':.2,'gy':.15},vo,(),((H-.02,dict(openL=.35,openR=.35)),(H+.16,dict(openL=1.0,openR=1.0)),(TO,dict(openL=1.12,openR=1.12,ba=24)),(R_-.05,dict(openL=.6,openR=.6)),(R_+.06,dict(openL=1.12,openR=1.12))))); P.face(s,vc(dict(),((H+.10,dict(brow=.10,ba=-6)),(R_+.02,dict(mouth='o',mo=.35,mw=.11,brow=.14,ba=-12)))))
    vy=P.pts(Wy,'head',(0,-.12,.20),2.); hs=P.pts(Wt,'head',(0,-.05,.3),4.); m_=lambda t: L3(vy(t),hs(t),.44)
    P.camk([(0,*K1),(H-.02,(-.50,-3.85,.38),(.10,0,1.14),59,-7,'in'),(H+.07,(-.62,-4.15,.42),(.12,0,1.20),60,-1,'out'),(TO-.09,(-.25,-3.75,.60),(-.02,0,1.16),57,2,'ez'),(TO+.07,lambda t: vy(t)+[.80,-1.80,.02],lambda t: vy(t)+[.22,0,-.05],52,6,'back'),(R_-.05,lambda t: vy(t)+[.70,-1.60,.0],lambda t: vy(t)+[.21,0,-.04],50,7,'lin'),(R_+.08,(-.62,-4.15,.40),(.16,0,1.42),61,-7,'out'),(P.dur,(-.72,-4.35,.38),(.18,0,1.44),61,-9,'ez')],foc=lambda t: L3(cp(t),vy(t),.75*ease(t,H+.1,TO)*(1-ease(t,R_-.02,R_+.06))),fs=2.8,secousses=[(H,5.,.55),(TO,.8,.3),(R_,3.4,.45)],hand=.45,trem=.12)
    ch=lambda t: .34+.45*math.exp(-3.2*max(0,t-H))*(t>H-.01)+.40*math.exp(-3.*max(0,t-R_))*(t>R_-.01); poele(P,Mp,Mb,ch,e=26.)
    pt=cp(H)+nn(H)*.05; p2=cp(R_)+nn(R_)*.05; E_=[coup(P,H,pt,1.40,(-.05,-.35,.35),3),coup(P,R_,p2,1.05,(.4,-.2,.8),4)]; anneau(P,H,pt,2.2,.40,'feuR2',(-.15,-.35,.95),seed=11,a=.9)
    etincelles(P,H+.03,tuple(pt),170,(0,-.1,-.25),1.35,(1.,4.6),(.55,1.15),r=.0062,seed=9,grav=8.,nom='e3',etale=.24); G=[]
    for t in P.t: k=(t-H-.04)/.45; G.append(fx.onde(.3+3.6*eout(k,0,1,2),.0,.36*(1-k)+.02,'soufR',(C0[0],C0[1],0),a=(1-k)**.8*.55) if 0<=k<1 else None)
    fx.par_image('ondeB',G); fx.mat_time(('soufR','feuR2'),n)
    for j,t0 in enumerate(np.arange(.0,H+.16,.05)): etincelles(P,t0,(sx(t0)+.30,base[1]-.22,.03),34,(.5,-.25,.7),.7,(1.5,5.),mat='goutte',r=.0045,seed=100+j,nom='go',long=.014)
    etincelles(P,H+.03,(C0[0],C0[1],.04),70,(0,0,1),1.2,(1.5,4.5),mat='goutte',r=.0045,seed=120,nom='go',long=.012); fx.braises(120,lambda r_,t: (r_.uniform(-2.2,2.6),r_.uniform(-1.,3.),r_.uniform(0,3.4)),lambda r_,q_,t: (r_.uniform(-.5,.9),r_.uniform(-.4,.5),r_.uniform(.3,1.6)),n,seed=3,size=(.003,.009))
    contre(P,((230,'#6f95ff',(-3.0,4.2,3.8),.6),(270,'#7fa4ff',(3.6,3.8,4.2),.6),(52,'#a9c2ff',(2.4,-3.2,2.6),.55),(34,'#ffb877',(-2.2,-2.6,1.8),.4),(lambda t: 11*ease(t,H,TO),'#ffcf96',lambda t: vy(t)+[.55,-.95,.05],.22),(lambda t: 9*ease(t,H,H+.2),'#a9c2ff',lambda t: C0+[-.35,-1.1,-.55],.25))); lum_bougie(yv,7.,n=n)
    finition(P,dict(exp=1.10),chocs=E_,encres=[(H,2,0)],traits=[(0,H+.02,.44,dict(c=lambda t: C0,r0=.26,n=90,col=(.85,.90,1.))),(R_-.04,R_+.14,.30,dict(c=lambda t: cp(t),r0=.30,n=70,col=(1.,.88,.70)))]); return P

"""Acte 2 : la nuit, le Souffleur, la chute d'Yvon, la bougie retournée, le retour de flamme."""
from acte1 import *
LUNE_AZ=-28
def nuit(X,pre='noir',foule_=0,zone=None,seed=3,pl={},w={},dur=None,az=LUNE_AZ,spp=SP):
    P=scene(X,pre,foule_,zone,seed,spp=spp,dur=dur,pl={**dict(sign=False,stand=False),**pl},w=w); soleil_passe(P.D,az,64); return P
def le_souffleur(P,niv=.5,perche=True,joues=False,e=22.):
    def b(c):
        souffleur(c)
        if joues:
            for s,d in ((-1,'R'),(1,'L')): c.joint('joue'+d,'head',(s*.115,-.085,.150)); c.add('joue'+d,sphere(1,28,'porc',.125,.120,.115))
    c=Char('souf',b); lanterne(P,c,niv,e=e); return c,(bl.obj('perche',bl.mesh('perche',polem())) if perche else None)
def vitres(P,rug=.80,spec=.05):
    """façades mates : volets peints, poutres et vitres renvoyaient la lune en tache blanche derrière les visages"""
    vus=set()
    for o in murs(P):
        for m in o.data.materials:
            if m is None or m.name in vus or not m.node_tree or not m.node_tree.nodes.get('Principled BSDF'): continue
            vus.add(m.name); b=m.node_tree.nodes['Principled BSDF'].inputs
            if b['Metallic'].default_value>.3: continue                          # le cuivre des lanternes sert aussi aux bougeoirs : il reste brillant
            for nom,v in (('Roughness',rug),('Specular IOR Level',spec),('Coat Weight',0.)):
                q=b[nom]
                for l in list(q.links): m.node_tree.links.remove(l)
                q.default_value=max(v,q.default_value) if nom=='Roughness' else min(v,q.default_value)
def murs(P): return [a[0] for a in getattr(P.D,'mai',[])]
def froid(P,L,seul=None,sauf=None):
    """petites lampes froides ou chaudes : (énergie ou fonction, couleur, position ou fonction, taille)"""
    rc=None
    if sauf is not None:
        rc=bpy.data.collections.new('rc%d'%len(bpy.data.collections)); [rc.objects.link(w) for w in {o.name:o for o in sauf}.values()]
        for co in rc.collection_objects: co.light_linking.link_state='EXCLUDE'
    if seul is not None:
        rc=bpy.data.collections.new('rc%d'%len(bpy.data.collections)); vus=set()
        for o in seul:
            for w in [o]+list(getattr(o,'children_recursive',[])):
                if w.name not in vus: vus.add(w.name); rc.objects.link(w)
    for k,(e,h,q,s) in enumerate(L):
        l=bl.light('POINT','f%d_%d'%(k,len(bpy.data.lights)),0 if callable(e) else e,hx(h),T(*(q(0) if callable(q) else q)),shadow_soft_size=s)
        if rc is not None: l.light_linking.receiver_collection=rc
        if callable(e): fx.lumiere(l,[max(0.,e(t)) for t in P.t])
        if callable(q): bl.A.mats(l,[T(*q(t)) for t in P.t])
def poele_tenue(h,u,n):
    """poêle tenue par le manche : h = main, u = direction main -> centre, n = dessus de la poêle"""
    u=np.asarray(u,float); u=u/np.linalg.norm(u); n=np.asarray(n,float); n=n-u*(n@u); n/=np.linalg.norm(n); y=-u; x=np.cross(y,n); m=np.eye(4); m[:3,0]=x; m[:3,1]=y; m[:3,2]=n; m[:3,3]=np.asarray(h,float)-m[:3,:3]@np.array([0,.74,.07]); return m
def en_cire(P,c,t0,d=.5):
    for o in c.ob.values(): bl.A.prop(o,'wax',[1.12*ease(t,t0,t0+d) for t in P.t])
def fige(P,Ps,t0):
    k=min(len(Ps)-1,int(t0*FPS))
    for i in range(k,len(Ps)): Ps[i]=dict(Ps[k])
def flamme_off(P,c,t0,d=.12):
    f=c.ex['flam']; fx.flicker(f,P.n,T(0,0,c.ex['ch']+.012),seed=3,size=[max(0.,1-ease(t,t0,t0+d)) for t in P.t]); bl.A.hide(f,[1. if t<t0+d else 0. for t in P.t])
def vsouf(base,*a,**k): return visage({**dict(openL=0.,openR=0.),**base},*a,**k)
HABN=dict(sR=10,oR=9,eR=66,sL=8,oL=9,eL=12)                                       # port habituel : la perche à la main
# ------------------------------------------------------------------ s22 : la silhouette au bout de la rue
def s22(X):
    P=nuit(X,'noir',w=dict(hz=dict(dens=.010,start=6,top=16,max=.55,col='#22367c',sun='#7f9fe6'))); n=P.n; tb=X.w('v01'); s,pe=le_souffleur(P,.35); y=lambda t: 27.6-1.5*eout(t,0,.8,2)
    A=pose(**HABN); B=pose(**{**HABN,'sL':42,'oL':-4,'eL':96},tx=22,nx=16,tz=4); Ps=suite(s,n,[(0,A),(tb-.10,B,.38,'ez')],seed=1)
    for i,p in enumerate(Ps): p['y']=y(P.t[i])
    Ws=anime(s,Ps); tient(P,Ws,pe,'R',(0,0,1),(-1,-.3,0)); P.face(s,vsouf({},Voix(X.mots('v01'))))
    lune_mat(); [setattr(o,'hide_render',True) for o in (P.D.gb,P.D.gf)]; cm=np.array([.30,16.6,.42]); d=np.array([-.012,1.,.190]); d/=np.linalg.norm(d); lune(cm+d*170,20.5,cm)
    froid(P,((520,'#a9c4ff',(-1.6,30.5,4.2),.5),(520,'#a9c4ff',(1.8,30.5,3.8),.5),(18,'#7f9ef0',(1.6,23.2,2.6),.4)))
    feuilles(54,lambda r,t: (r.uniform(-2.6,2.6),r.uniform(19,27),r.uniform(.05,1.3)),lambda r,q,t: (r.uniform(-.6,.6),r.uniform(-11,-6.5),r.uniform(-.1,.35)),n,seed=4,size=(.05,.10),t0=-.6,t1=P.dur,life=(1.,1.7))
    P.camk([(0,(.75,12.6,.34),(0,27,2.55),31,-6),(tb-.05,(.40,15.6,.40),(0,26.6,2.40),27,-2,'out'),(P.dur,(.30,16.6,.42),(0,26.4,2.25),25,0)],foc=lambda t: (0,y(t),2.2),fs=2.4,hand=.6); return P
# ------------------------------------------------------------------ s23 : la ville s'éteint, rangée par rangée
def s23(X):
    r0=random.Random(3); pts=[]
    def z(r):
        for _ in range(80):
            x,y=(r.uniform(-9,9),r.uniform(-9,10)) if r.random()<.62 else (r.uniform(-2.7,2.7),r.uniform(11,46))
            if all(math.hypot(x-a,y-b)>1.0 for a,b in pts): break
        pts.append((x,y)); return x,y,r.uniform(-60,60)+180*(r.random()<.5)
    P=nuit(X,'noir',84,z,seed=2,pl=dict(rings=2)); D=P.D; n=P.n; Yb=[90,50,38,28,19,11.5,5.,-.5,-5.5,-14]; dt=[.13,.12,.11,.10,.09,.08,.075,.07,.065]; k0=(P.dur-.24)/sum([.20]+dt); tt=[.14*k0]
    for d in [.20]+dt[1:]: tt.append(tt[-1]+d*k0)
    seuil=lambda t: Yb[0] if t<tt[0] else float(np.interp(t,[a+b for a in tt for b in (0,.045)],[v for a,b in zip(Yb,Yb[1:]+[-40]) for v in (a,b)]))
    tk=lambda y: next((a for a,b in zip(tt,Yb[1:]+[-40]) if y>b),99.)
    for k,(o,p,q) in enumerate(D.ft): t0=tk(p[1]); fx.flicker(o,n,T(*p)@S(q),seed=k,size=[max(0.,1+.7*math.exp(-((t-t0+.03)/.035)**2)-ease(t,t0,t0+.09)) for t in P.t])
    for k,(o,p,q) in enumerate(D.pf): t0=tk(p[1]); fx.flicker(o,n,T(*p)@S(q*1.35),seed=k,size=[max(0.,1-ease(t,t0,t0+.09)) for t in P.t])
    D.gf.hide_render=True; fx.flamme_heros('gf',n,9.4,2.15,None,T(.3,66,44.4),seed=2,speed=.55,size=[max(1e-3,1-ein(t,tt[0]-.05,tt[0]+.12,2)) for t in P.t]); eteint_monde(P,seuil,doux=2.5)
    G=[]
    for t in P.t:
        y=seuil(t)
        if t<tt[0] or y<-12: G.append(None); continue
        a=np.linspace(-1,1,60); w=17 if y<13 else 6.; G.append(join([fx.bande(np.stack([a*w,y+1.5*a*a+.6*np.sin(a*9+t*20+k),np.full(60,1.6+2.6*k)+.5*np.sin(a*7+k*2)],1),(0,.25,1.),2.6,'soufD',np.cos(a*1.5)**.8*(.85-.2*k),nw=5) for k in range(3)]))
    fx.par_image('front',G); fx.mat_time(('soufD','soufR'),n)
    froid(P,((lambda t: 2600*(seuil(t)>40),'#ffa24a',(0,60,40),3.),(lambda t: 240*(seuil(t)>4),'#ffac5a',(0,3,5.),1.),(160,'#6f92ea',(0,-6,7),1.5)))
    P.camk([(0,(.6,-10.6,10.2),(0,17,6.0),60,-3),(P.dur-.12,(-.2,-12.6,9.0),(0,12,4.4),62,3,'lin'),(P.dur,(-.2,-12.7,9.0),(0,12,4.4),62,3)],fs=9.,hand=.5,secousses=tuple((a,.35+.07*k,.12) for k,a in enumerate(tt)),dof=False); return P
# ------------------------------------------------------------------ s24 : un Souffleur
def s24(X):
    P=nuit(X,'noir',10,zone_place(((0,0,3.6),),rmin=3.8),seed=11); [setattr(f[0],'hide_render',True) for f in P.D.pf]; n=P.n; ts=X.w('c01'); s,pe=le_souffleur(P,.7,e=34.)
    A=pose(yaw=22,**HABN,nx=22,nz=-14,tx=8); B=pose(yaw=10,sR=14,oR=12,eR=70,ikL=(.14,-.30,.52),nx=-3,nz=-4,ny=5,tx=-1); Ps=suite(s,n,[(0,A),(ts-.06,B,.45,'ez')],seed=2); Ws=anime(s,Ps); tient(P,Ws,pe,'R',(-.10,0,1),(1,-.2,0)); P.face(s,vsouf(dict(mouth='line',sm=.55,mw=.12),None))
    vf=P.pts(Ws,'head',(0,-.2,.24)); froid(P,((30,'#9db8ff',(-1.5,-1.5,3.0),.35),(13,'#ff9f55',(1.2,-1.1,1.35),.25),(60,'#7f9ef0',(1.6,1.8,3.2),.4)))
    feuilles(16,lambda r,t: (-2.6,r.uniform(-1.6,1.6),r.uniform(1.2,3.2)),lambda r,q,t: (r.uniform(3,5),r.uniform(-.8,.4),r.uniform(-.5,.4)),n,seed=6,size=(.04,.08),t0=-.4,t1=P.dur,life=(.9,1.5))
    P.camk([(0,(1.5,-5.2,.75),(0,0,1.95),46,-9),(ts-.10,(1.25,-4.6,.85),(0,0,2.0),45,-7),(ts+.14,lambda t: vf(t)+[.42,-1.75,-.62],lambda t: vf(t)+[0,0,.20],42,-6,'back'),(P.dur,lambda t: vf(t)+[.30,-1.55,-.55],lambda t: vf(t)+[0,0,.18],41,-4)],foc=vf,fs=1.6,secousses=((ts+.12,.8,.3),),hand=.4); return P
# ------------------------------------------------------------------ s25 : comme on éteint un couloir
def s25(X):
    P=nuit(X,'noir',0,seed=4); D=P.D; foule(D,0,None); n=P.n; r=random.Random(7); s,pe=le_souffleur(P,lambda t: .25+.75*t/X.dur,e=40.); y0,v=7.2,8.6/P.dur; ys=lambda t: y0-v*t; W=[]
    for k in range(17):
        for c_ in (-1,1):
            y=8.6-.92*k+r.uniform(-.10,.10); x=c_*(1.18+r.uniform(-.06,.10)); m,top=D.hab[(k*5+(c_>0)*7)%len(D.hab)]; o=bl.obj('rang',m,M=T(x,y,0)@RZ(-c_*(90-r.uniform(12,34)))); q=(x,y,top+.12); bl.obj('cbr',D.cb[k%4],M=T(*q)); t0=(y0-y)/v+.10+(c_>0)*.07; cire_fixe(P,o,t0+.10,.35); f=bl.obj('fr',D.fm); p=(x,y,top+.432); fx.flicker(f,n,T(*p)@S(1.3),seed=k*2+(c_>0),size=[max(0.,1-ease(t,t0,t0+.06)) for t in P.t]); W.append((p,t0))
    A=pose(**HABN,tx=4); B=pose(sR=12,oR=9,eR=66,sL=-6,oL=12,eL=20,tx=7,nx=-4); Ps=suite(s,n,[(0,A),(.5,B,1.2,'ez')],seed=3)
    for i,p in enumerate(Ps): t=P.t[i]; p['y']=ys(t); p['z']=.02*abs(math.sin(t*7.5)); p['nz']+=15*math.sin(2*math.pi*t*v/1.84+1.2); p['ty']+=1.6*math.sin(t*7.5)
    Ws=anime(s,Ps); tient(P,Ws,pe,'R',lambda t: (-.10,-.10+.06*math.sin(t*7.5),1),(1,-.2,0)); P.face(s,vsouf(dict(mouth='o',mo=.45,mw=.12),None))
    lt=P.pts(Ws,'lant',(0,0,.45),0)
    for k,(p,t0) in enumerate(W):
        if t0<P.dur and t0>-.3: comete(P,np.array(p),lt,max(0,t0),max(0,t0)+.42,1.15,.55,cote=(0,.4,1.))
    G=[]
    for i,t in enumerate(P.t):                                                    # deux petits souffles, un de chaque côté
        h=(Ws[i]['head']@np.array([0,-.22,.14,1]))[:3]; g=[]
        for k,(p,t0) in enumerate(W):
            u=(t-t0+.14)/.34
            if 0<u<1: a=np.linspace(0,1,24); q=np.asarray(p); P_=h+(q-h)*a[:,None]+np.stack([0*a,0*a,.12*np.sin(a*3.1)],1); w=np.exp(-((a-u*1.25)/.28)**2); g+=[fx.bande(P_,(0,.25,1.),.10+.22*a,'soufR',w*np.minimum(1,(1-a)*6),nw=5),fx.bande(P_+[0,.03,-.05],(0,1.,.3),.08+.18*a,'soufD',w*np.minimum(1,(1-a)*6),nw=5)]
        G.append(join(g) if g else None)
    fx.par_image('pf',G); fx.mat_time(('soufR','soufD'),n)
    froid(P,((lambda t: 34+3*fx.noise1(t*9),'#ffb05a',lambda t: (0,ys(t)-3.0,2.6),.5),(lambda t: 46,'#7f9ff5',lambda t: (.3,ys(t)+2.2,3.6),.6),(lambda t: 16,'#c9d8ff',lambda t: (-.7,ys(t)-1.7,2.9),.3)))
    P.camk([(0,lambda t: (.35,ys(t)-4.0,.80),lambda t: (0,ys(t),1.92),54,-5),(P.dur*.62,lambda t: (-.25,ys(t)-3.7,.85),lambda t: (0,ys(t),1.96),54,3,'lin'),(P.dur,lambda t: (-.10,ys(t)-2.5,1.35),lambda t: (0,ys(t),2.16),50,0,'ez')],foc=lambda t: (0,ys(t)-.2,2.1),fs=2.2,hand=.5); return P
# ------------------------------------------------------------------ s26 : bonne nuit (le costaud)
def s26(X):
    P=nuit(X,'noir',8,zone_place(((0,0,3.6),),rmin=3.8),seed=13); [setattr(f[0],'hide_render',True) for f in P.D.pf]; n=P.n; tb=X.w('v02')-.02; te=min(tb+.04,.34); s,pe=le_souffleur(P,.8,e=30.)
    A=pose(x=-.60,yaw=36,**HABN,tx=2); B=pose(x=-.70,yaw=34,sR=10,oR=9,eR=66,ikL=(.13,-.30,.50),tx=-7,nx=10,ny=-10,nz=6); Ps=suite(s,n,[(0,A),(te-.10,B,.20)],seed=1); Ws=anime(s,Ps); tient(P,Ws,pe,'R',(-.16,.10,1),(-1,-.2,0)); P.face(s,vsouf(dict(mouth='line',sm=.5,mw=.11),Voix(X.mots('v02')[:2])))
    c=Char('cost',costaud); head_candle(c,None,True,seed=4); K0=pose(x=1.75,y=.55,z=.05,yaw=-50,tx=26,sR=-40,oR=30,eR=80,sL=60,oL=20,eL=60,nx=-16,gR=40,kR=60,gL=-30,kL=40,ty=6); K1=pose(x=.44,y=.10,z=.70,yaw=-52,tx=30,tz=22,ikR=(-.17,-.78,.72),elR=(-.8,.2,-.5),sL=-34,oL=34,eL=70,nx=-24,nz=-12,gR=54,kR=80,gL=-38,kL=46)
    Pc=suite(c,n,[(0,K0),(.02,K1,te-.02,'out')],seed=2,vie=.4)
    for i,p in enumerate(Pc): p['z']+=.32*math.sin(math.pi*min(1,P.t[i]/max(.05,te)))*.5
    fige(P,Pc,te+.03); Wc=anime(c,Pc,soft_=()); P.face(c,visage(dict(mouth='open',mo=1.,mw=.30,ba=18,brow=-.05,openL=1.1,openR=1.1,sm=0,irisc='#2a1a10'),None)); flamme_off(P,c,te-.03,.07); en_cire(P,c,te,.38); hd=(c.Mb[int(te*FPS)]@np.array([0,0,.32,1]))[:3]
    mo=P.pts(Ws,'head',(0,-.22,.13),0); souffle_jet(P,mo,lambda t: hd+np.array([.5,.2,.15]),te-.14,te+.10,.02,.24,5,.14,seed=3); lt=P.pts(Ws,'lant',(0,0,.45),0); comete(P,hd,lt,te,te+.36,1.2,.5,lum=16)
    froid(P,((44,'#a9c2ff',(-.2,-2.2,3.1),.35),(70,'#7f9ef0',(1.8,1.9,3.3),.4),(lambda t: 26*(1-ease(t,te,te+.12)),'#ffae5c',(.7,-.9,2.9),.2)))
    P.camk([(0,(.55,-3.9,1.05),(.25,0,1.62),54,6),(te-.02,(.10,-3.45,1.25),(-.06,0,1.80),52,-3,'lin'),(te+.14,(-.05,-2.75,1.60),(-.12,0,1.98),48,-5,'back'),(P.dur,(-.14,-2.6,1.66),(-.14,0,2.0),47,-4)],foc=lambda t: (-.2,-.1,2.),fs=2.4,secousses=((te,1.2,.3),),hand=.4); return P
# ------------------------------------------------------------------ s27 : bonne nuit, madame
def s27(X):
    P=nuit(X,'noir',8,zone_place(((0,0,3.6),),rmin=3.8),seed=17); [setattr(f[0],'hide_render',True) for f in P.D.pf]; n=P.n; tb=X.w('v02','Bonne',0.,1); tm=X.w('v02','madame'); te=tb+.10; s,pe=le_souffleur(P,.9,e=30.)
    m=Char('mamie',mamie); head_candle(m,None,True,seed=6); A=pose(yaw=-4,sR=150,oR=24,eR=16,sL=28,oL=26,eL=46,nx=-6,tx=-4,tz=-6,gR=8,gL=-8); A2=pose(yaw=-4,sR=158,oR=20,eR=10,sL=32,oL=28,eL=50,nx=-8,tx=-6,tz=-6,gR=8,gL=-8); Pm=suite(m,n,[(0,A),(.10,A2,.2)],seed=3); fige(P,Pm,te+.05); Wm=anime(m,Pm,soft_=()); P.face(m,visage(dict(mouth='teeth',mo=.7,mw=.24,ba=14,brow=-.04,sm=.3),None)); flamme_off(P,m,te,.08); en_cire(P,m,te+.04,.42)
    Q0=pose(x=.50,y=1.15,yaw=10,**HABN,hz=-.30,tx=20,nx=4); Q1=pose(x=.47,y=.80,yaw=12,sR=8,oR=10,eR=60,sL=-14,oL=10,eL=40,hz=-.62,tx=44,nx=-22,nz=18,ny=-8); Ps=suite(s,n,[(0,Q0),(max(.02,tb-.30),Q1,.34,'ez')],seed=2); Ws=anime(s,Ps); tient(P,Ws,pe,'R',(-.2,.35,1),(1,-.2,0)); P.face(s,vsouf(dict(mouth='line',sm=.55,mw=.12),Voix(X.mots('v02')[2:])))
    hv=P.pts(Wm,'handR',(0,0,-.10),0); G=[]
    for i,t in enumerate(P.t):
        if t>te+.12: G.append(None); continue
        h=hv(t); f=1-ease(t,te,te+.12); k=i//2; G.append(join([eclair(h,h+np.array([(-1)**q*(.5+.4*((k*7+q*3)%5)/5),-.1+.2*q,1.7*f+.1]),seed=k*5+q,amp=.15,n=5,r=.012*f+.002,br=3) for q in range(3)]+[eclair(h+np.array([0,0,-.02]),h+np.array([.30*math.cos(k*2.1+q*2),-.15,.28*math.sin(k*1.7+q*2)])*f,seed=k*9+q+50,amp=.05,n=4,r=.007*f+.001,br=1) for q in range(4)]))
    fx.par_image('ecl',G); vis=lambda t: (1-ease(t,te,te+.10))*(.55+.45*((int(t*30)*7919)%5)/4)
    hd=(m.Mb[int(te*FPS)]@np.array([0,0,.32,1]))[:3]; mo=P.pts(Ws,'head',(0,-.22,.13),0); souffle_jet(P,mo,lambda t: hd+np.array([-.3,-.2,.1]),te-.12,te+.08,.02,.18,5,.10,seed=3); lt=P.pts(Ws,'lant',(0,0,.45),0); comete(P,hd,lt,te+.02,te+.36,1.1,.45,lum=14)
    froid(P,((lambda t: 120*vis(t),'#b9d2ff',lambda t: hv(t)+[0,-.25,.1],.08),(26,'#a9c2ff',(-.9,-2.0,2.5),.35),(50,'#7f9ef0',(-1.6,1.9,3.0),.4),(9,'#ffb98a',(.9,-1.5,1.2),.3)))
    P.camk([(0,(-.40,-3.5,1.15),(.10,0,1.45),50,5),(te,(.0,-2.95,1.25),(.14,0,1.45),48,0,'lin'),(tm-.05,(.12,-2.7,1.30),(.16,0,1.46),47,-1,'lin'),(tm+.12,(.34,-2.05,1.42),(.34,0,1.47),44,-4,'back'),(P.dur,(.36,-1.90,1.42),(.36,0,1.47),43,-4)],foc=lambda t: (.1,-.05,1.3),fs=2.6,secousses=((te,.6,.25),),hand=.4); P.gf=lambda t: dict(flash=((.85,.92,1.),.10*vis(t)*(t<te))); return P
# ------------------------------------------------------------------ s28 : elle est déjà éteinte, monsieur
def s28(X):
    P=nuit(X,'noir',12,zone_place(((0,0,3.8),),rmin=4.),seed=19); [setattr(f[0],'hide_render',True) for f in P.D.pf]; n=P.n; tl=X.w('c02'); ts=.42; tf=ts+.42; s,pe=le_souffleur(P,1.,joues=True,e=34.)
    c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058); A=pose(x=-.40,yaw=26,sR=4,oR=10,eR=18,sL=4,oL=10,eL=18,nz=8,nx=-14,tx=-2); B=pose(x=-.40,yaw=26,sR=4,oR=11,eR=20,sL=4,oL=11,eL=20,nz=-4,nx=-6,tx=-4,ty=-4); C1=pose(x=-.40,yaw=18,sR=4,oR=10,eR=18,sL=4,oL=10,eL=18,nz=16,nx=-13,ny=3,tx=0)
    Pc=suite(c,n,[(0,A),(ts,B,.14),(tf+.02,A,.4,'ez'),(tl-.12,C1,.25,'ez')],seed=3,vie=.35); W_=lambda t: ease(t,ts,ts+.08)*(1-ease(t,tf-.05,tf+.12))
    Wc=anime(c,Pc,wind=lambda t,q: np.array([-26*W_(t)+1.2,6*W_(t)+1.,8*W_(t)*math.sin(t*22+q[2]*9)+.5])); Mb=[]
    for i,t in enumerate(P.t): a=-44*W_(t)*(1+.12*math.sin(t*50))+13*math.exp(-5*max(0,t-tf-.05))*math.sin(19*(t-tf-.05))*(t>tf+.05); Mb.append(c.Mb[i]@RY(a))
    bl.A.mats(c.ex['boug'],Mb)
    P.face(c,visage(dict(gx=.5,gy=.5,mouth='line',mw=.11,sm=0,brow=.03),Voix(X.mots('c02')),clig=(tf+.24,tf+.50,tl+.9),cles=((ts,dict(openL=.0,openR=.0,mouth='wavy')),(tf+.02,dict(openL=1.,openR=1.,mouth='line',gx=.35,gy=.55)),(tl-.12,dict(gx=.42,gy=.62,lid=.42,openL=.86,openR=.86,ba=3)))))
    D0=pose(x=.62,y=.10,yaw=-34,**HABN,tx=10,nx=0); D1=pose(x=.60,y=.10,yaw=-34,sR=10,oR=9,eR=66,sL=-10,oL=10,eL=40,tx=2,nx=-10); D2=pose(x=.56,y=.08,yaw=-36,sR=10,oR=9,eR=66,sL=-6,oL=10,eL=36,tx=20,nx=6,hz=-.10); D3=pose(x=.60,y=.10,yaw=-34,**HABN,tx=9,nx=4,nz=5,ny=9)
    Ps=suite(s,n,[(0,D0),(.10,D1,.22,'ez'),(ts-.05,D2,.14),(tf+.18,D3,.5,'ez')],seed=5,vie=.6)
    for i,p in enumerate(Ps): t=P.t[i]; k=ease(t,.08,ts-.06)*(1-.75*ease(t,ts,tf))*(1-ease(t,tf+.05,tf+.3)); p['j']={'joue'+d: S(max(.2,1.12*k+.02*math.sin(t*60)*W_(t))) for d in 'RL'}
    Ws=anime(s,Ps); tient(P,Ws,pe,'R',(.12,.16,1),(1,-.3,0)); P.face(s,vsouf(dict(mouth='o',mo=.35,mw=.12),None,cles=((ts-.05,dict(mo=.6,mw=.10)),(tf+.10,dict(mouth='line',mw=.10,sm=-.1,brow=.12)),(tf+.55,dict(brow=.16,bl=dict(z=.22,a=-6))))))
    mo=P.pts(Ws,'head',(0,-.23,.13),0); cb=P.pts(c.Mb,None,(0,0,.22),0); souffle_jet(P,mo,lambda t: cb(t)+(cb(t)-mo(t))*1.5,ts,tf-.12,.02,.42,7,.17,seed=2,vit=3.)
    vc=P.pts(Wc,'head',(0,-.2,.26)); froid(P,((26,'#a9c2ff',(-1.6,-2.0,2.7),.35),(70,'#7f9ef0',(-1.2,2.,3.2),.4),(13,'#ffb070',(.5,-1.5,1.35),.3),(9,'#cfe0ff',(-.5,-1.3,1.4),.25)))
    P.camk([(0,(.10,-4.0,1.55),(.10,0,1.80),46,3),(ts,(.06,-3.55,1.60),(.08,0,1.82),45,1,'lin'),(tl-.14,(.04,-3.40,1.60),(.07,0,1.80),45,0,'lin'),(tl+.02,lambda t: vc(t)+[.30,-1.70,.10],lambda t: vc(t)+[.05,0,.14],41,-2,'back'),(P.dur,lambda t: vc(t)+[.26,-1.45,.08],lambda t: vc(t)+[.03,0,.12],39,-1)],foc=lambda t: vc(t),fs=2.4,secousses=((ts,.9,.4),),hand=.35); return P
# ------------------------------------------------------------------ s29 : une bougie sans mèche… (il lève l'éteignoir jusque devant la lune)
CR_=np.array([.17,0,1.60,1.])                                                    # l'accroche du cône, dans le repère de la perche
def s29(X):
    P=nuit(X,'noir',0); n=P.n; lune_mat(); s,pe=le_souffleur(P,1.,e=34.); tl=min(X.w('v03','mèche',-.12),P.dur-.80); th=tl+.36
    A=pose(y=.9,**HABN,tx=14,nx=12,yaw=6); A2=pose(y=.86,**HABN,tx=19,nx=10,nz=-9,yaw=8); B=pose(y=.9,yaw=4,sR=156,oR=10,eR=12,sL=-10,oL=12,eL=26,tx=2,nx=8,nz=4,ty=3)
    Ps=suite(s,n,[(0,A),(.25,A2,.8,'ez'),(tl,B,.42,'back')],seed=2); Ws=anime(s,Ps); Mp=tient(P,Ws,pe,'R',lambda t: L3((-.05,.0,1.),(-.02,-.10,1.),ease(t,tl,th)),lambda t: (.9,-.7,0)); P.face(s,vsouf(dict(mouth='line',sm=.1,mw=.12,brow=.10,ba=-14),Voix(X.mots('v03'))))
    vf=P.pts(Ws,'head',(0,-.2,.24)); kf=lambda t: (Mp[int(min(n-1,max(0,round(t*FPS))))]@CR_)[:3]-np.array([0,0,.10]); C2=np.array([-.10,-1.30,1.02]); d=kf(P.dur)-C2; d/=np.linalg.norm(d); lune(C2+d*170+np.array([5.,0,-6.]),37,C2)
    froid(P,((22,'#a9c2ff',(-1.4,-1.0,3.0),.35),(11,'#ff9f55',(.9,-.5,1.3),.25),(90,'#8fb0ff',(.8,2.6,4.4),.4),(7,'#9db8ff',(1.0,-1.8,1.6),.3)))
    P.camk([(0,(-.52,-1.75,1.42),lambda t: vf(t)+[.04,0,.20],47,-6),(tl+.05,(-.30,-1.45,1.30),lambda t: vf(t)+[.02,0,.20],44,-3,'lin'),(th+.05,C2,lambda t: kf(t)+[.02,0,-.02],41,5,'back'),(P.dur,C2+[.03,.18,.03],lambda t: kf(t)+[.02,0,-.02],25,8,'in')],foc=lambda t: L3(vf(t),kf(t),ease(t,tl+.02,th)),fs=2.8,secousses=((th+.02,.8,.3),),hand=.45); return P
# ------------------------------------------------------------------ s29b : … ça ne sert à rien (vu par la bougie)
def perche_nue(L=2.55):
    z0=-.95; z1=L+z0; return join([tube([(0,0,z0),(0,0,z1)],.0155,12,'staff'),sphere(.026,14,'silver').at(0,0,z0),*[torus(.018,.006,20,8,'silver').at(0,0,z) for z in (z0+.10,z1-.30,z1-.12,.35,-.35)],tube(smoothpts([(0,0,z1-.02),(.02,0,z1+.08),(.10,0,z1+.13),(.17,0,z1+.08)],14),.012,10,'silver')])
def cone_pendu(): return join([lathe([(.075,-.194),(.079,-.190,.003),(.070,-.164,.01),(.016,-.024,.01),(.010,-.004,.004),(0,.0)],40,'silver'),lathe([(0,-.040),(.012,-.046,.004),(.069,-.188)],40,'nuit2'),torus(.075,.0045,40,8,'silver').at(0,0,-.191)])
def s29b(X):
    P=nuit(X,'noir',0); n=P.n; lune_mat(); s,_=le_souffleur(P,1.,perche=False,e=30.); pe=bl.obj('perche',bl.mesh('perche',perche_nue())); co=bl.obj('cone',bl.mesh('cone',cone_pendu())); tf=P.dur-.21; C=np.array([.10,-1.62,1.60])
    A=pose(x=-.06,y=.42,yaw=5,sR=100,oR=6,eR=18,sL=-10,oL=14,eL=30,tx=20,nx=6,nz=-8); B=pose(x=-.04,y=.32,yaw=5,sR=104,oR=4,eR=14,sL=-14,oL=16,eL=34,tx=27,nx=0,nz=-14); D_=pose(x=-.02,y=.20,yaw=5,sR=78,oR=2,eR=8,sL=-24,oL=20,eL=44,tx=36,nx=-10,nz=-8)
    Ps=suite(s,n,[(0,A),(.02,B,max(.3,tf-.1),'ez'),(tf,D_,.16,'in')],seed=2,vie=.7); Ws=anime(s,Ps); P.face(s,vsouf(dict(mouth='line',sm=.35,mw=.14,brow=.16,ba=-16),Voix(X.mots('v03')))); vf=P.pts(Ws,'head',(0,-.2,.24))
    H=[]; e=1.75
    for i,t in enumerate(P.t):
        h=L3(np.array([.24,-.82,2.66]),np.array([.12,-1.16,2.52]),ease(t,.0,tf-.12))+np.array([.012*math.sin(t*5),.0,.010*math.sin(t*7+1)]); k=ein(t,tf,P.dur-.02,2); H.append(L3(h+[0,0,.07*ease(t,tf-.16,tf)],C+[.0,.05,.36],k))
    H=np.array(H); acc=np.gradient(np.gradient(H,1/FPS,axis=0),1/FPS,axis=0); sw=[(11*math.exp(-1.1*t)*math.sin(2*math.pi*1.15*t+.6)+1.5*math.sin(t*3.1),8*math.exp(-.9*t)*math.cos(2*math.pi*1.05*t)) for t in P.t]
    bl.A.mats(co,[T(*h)@RX(a*(1-ease(t,tf,tf+.1)))@RY(b*(1-ease(t,tf,tf+.1)))@S(e) for h,(a,b),t in zip(H,sw,P.t)]); Mp=[]
    for i,w in enumerate(Ws):                                                    # la perche va de la main au cône, crosse vers le bas
        q=(w['handR']@np.array([0,-.03,-.10,1.]))[:3]; h=H[i]; u=h-q; u/=np.linalg.norm(u)
        for _ in range(4): x=np.array([0,0,-1.])-u*(-u[2]); x/=np.linalg.norm(x); u=h-x*.17-q; u/=np.linalg.norm(u)
        m=np.eye(4); m[:3,0]=x; m[:3,1]=np.cross(u,x); m[:3,2]=u; m[:3,3]=h-x*.17-u*1.68; Mp.append(m)
    bl.A.mats(pe,Mp); hf=lambda t: H[int(min(n-1,max(0,round(t*FPS))))]; d=np.array([.10,.86,.50]); lune(C+d/np.linalg.norm(d)*170,40,C)
    froid(P,((13,'#bcd0ff',(.62,-1.10,2.10),.22),(9,'#ffb27a',(-.55,-1.25,1.55),.25),(90,'#8fb0ff',(-.9,2.4,4.2),.4),(7,'#9db8ff',(.9,-1.7,2.7),.2)))
    P.camk([(0,C+[-.05,-.16,-.05],lambda t: L3(vf(t),hf(t)-[0,0,.20],.44),64,-7),(tf,C,lambda t: L3(vf(t),hf(t)-[0,0,.20],.56),60,-2,'lin'),(P.dur,C+[0,.05,.03],lambda t: hf(t)-[0,0,.12],66,3,'in')],foc=lambda t: L3(vf(t),hf(t),ease(t,.10,.55)),fs=4.5,secousses=((tf+.03,1.2,.25),),hand=.5); return P
# ------------------------------------------------------------------ s30 : touche pas à mon apprenti !
def s30(X):
    P=nuit(X,'noir',0,seed=2); n=P.n; tc=max(.24,X.w('y02')-.10); s,_=le_souffleur(P,1.,perche=False,e=30.); pe=bl.obj('perche',bl.mesh('perche',polem()))
    c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058); yv=Char('yvon',yvon); head_candle(yv,None,True,seed=5); vo=Voix(X.mots('y02'))
    A=pose(x=-.40,y=.42,yaw=14,sR=26,oR=26,eR=60,sL=26,oL=26,eL=60,nx=-14,tx=-6,hz=-.02); B=pose(x=-.42,y=.46,yaw=16,sR=64,oR=16,eR=104,sL=60,oL=18,eL=108,nx=14,nz=-12,tx=12,hz=-.24,gR=38,kR=66,gL=34,kL=64); C1=pose(x=-.42,y=.46,yaw=26,sR=40,oR=14,eR=90,sL=36,oL=16,eL=90,nx=-6,nz=14,tx=6,hz=-.08,gR=16,kR=28,gL=14,kL=26); Pc=suite(c,n,[(0,A),(.03,B,.18),(tc+.40,C1,.4,'ez')],seed=3); anime(c,Pc); P.face(c,visage(dict(shock=.3,openL=1.15,openR=1.15,mouth='wavy',mw=.14,brow=.1,ba=-12),None,cles=((.05,dict(openL=0.,openR=0.)),(tc+.45,dict(openL=1.12,openR=1.12,gx=.6,gy=.4,shock=.1)))))
    J0=pose(x=2.3,y=-.35,z=.55,yaw=-24,sR=120,oR=30,eR=30,sL=30,oL=30,eL=60,tx=14,gR=40,kR=50,gL=-24,kL=40); J1=pose(x=.52,y=-.10,yaw=8,sR=140,oR=16,eR=8,sL=-18,oL=30,eL=40,tx=-3,nx=-6,nz=10,gR=16,kR=14,qR=10,gL=-18,kL=12,qL=12,hz=-.06); J2=pose(x=.52,y=-.10,yaw=12,sR=146,oR=14,eR=12,sL=30,oL=34,eL=100,tx=8,nx=2,nz=-4,gR=16,kR=14,qR=10,gL=-18,kL=12,qL=12,hz=-.06)
    ap=X.w('y02','apprenti'); J3=pose(x=.52,y=-.10,yaw=8,sR=146,oR=14,eR=12,sL=44,oL=30,eL=112,tx=17,nx=-8,nz=7,gR=16,kR=14,qR=10,gL=-18,kL=12,qL=12,hz=-.09)
    Py=suite(yv,n,[(0,J0),(.0,J1,tc),(tc+.18,J2,.25),(ap-.08,J3,.16,'back')],seed=5); barbe(P,Py,vo); 
    for i,p in enumerate(Py): t=P.t[i]; k=max(0,t-tc); p['hz']-=.10*math.exp(-9*k)*(t>=tc)*math.cos(26*k); p['tx']+=1.6*fx.noise1(t*22,1)*(t>tc)*math.exp(-1.5*k)
    Wy=anime(yv,Py,soft_=('mous','jaw'),souple=.3); P.face(yv,visage(dict(ba=20,brow=-.05,openL=1.08,openR=1.08,gx=.0,gy=.1),None,clig=(tc+.02,)))
    po=bl.obj('poele',bl.mesh('poele',ville.poele())); hR=np.array([(w['handR']@np.array([0,-.02,-.10,1]))[:3] for w in Wy]); cen=[]; Mp=[]
    for i,t in enumerate(P.t): k=max(0,t-tc); w=9*math.exp(-6*k)*math.sin(42*k)*(t>tc); m=poele_tenue(hR[i],(-.86,-.30,.10+.012*w),(.05+.01*w,.50,.86)); Mp.append(m); cen.append((m@np.array([0,0,.03,1]))[:3])
    bl.A.mats(po,Mp); ic=min(n-1,int(round(tc*FPS))); hit=cen[ic]+np.array([0,.08,.13]); h0=np.array([1.55,2.3,3.0]); Mq=[]
    for i,t in enumerate(P.t):                                                    # la perche s'abat, rebondit sur la poêle
        k=t-tc; tip=hit+np.array([.25,.35,1.7])*(1-ein(t,-.12,tc,2)) if k<0 else hit+np.array([.10,.22,.62])*(1-math.exp(-5*k))+np.array([.0,.0,.05])*math.sin(30*k)*math.exp(-6*k); u=tip-(h0+np.array([0,.3,.2])*ease(t,tc,tc+.4)+np.array([.55,.2,0])*ease(t,tc+.1,tc+.55)); u/=np.linalg.norm(u); x=np.array([0,0,-1.]); x=x-u*(x@u); x/=np.linalg.norm(x); m=np.eye(4); m[:3,0]=-x if False else x; m[:3,1]=np.cross(u,x); m[:3,2]=u; m[:3,3]=tip; Mq.append(m@T(-.05,0,-1.55))
    bl.A.mats(pe,Mq); Qs=suite(s,n,[(0,pose(x=1.25,y=2.6,yaw=-16,sR=80,oR=10,eR=30,sL=60,oL=10,eL=40,tx=16)),(tc,pose(x=1.35,y=2.75,yaw=-16,sR=96,oR=10,eR=40,sL=70,oL=10,eL=50,tx=-4,nx=-8),.25),(tc+.42,pose(x=1.95,y=3.1,yaw=-22,sR=86,oR=12,eR=50,sL=64,oL=12,eL=56,tx=-8,nx=-6),.4)],seed=1); anime(s,Qs); P.face(s,vsouf(dict(mouth='o',mo=.3,brow=.15),None))
    fx.braises(190,lambda r,t: hit+np.array([r.uniform(-.06,.06),r.uniform(-.06,.06),-.12]),lambda r,q,t: (r.gauss(0,3.2),r.gauss(-1.2,2.4),r.gauss(.6,2.)),n,seed=3,size=(.005,.014),life=(.15,.55),t0=tc,grav=-5.,swirl=1.) ; 
    et=bl.obj('choc',bl.mesh('choc',join([lock((0,0,0),(0,0,.16*q),(0,0,.46*q),.030*q,'eclat',6,4,.5).ry(a) for a,q in ((0,1),(52,.7),(98,1.1),(150,.6),(190,1),(235,.75),(280,1.1),(325,.6))]))); M('eclat','#fff6d8',rough=1.,emi='#fff2c0',emi_k=9.,hz=False); bl.A.mats(et,[T(*(hit+[0,-.25,-.1]))@RY(40*t)@S(max(1e-3,1.5*math.exp(-9*max(0,t-tc))*(t>=tc))) for t in P.t]); bl.A.hide(et,[1. if tc<=t<tc+.22 else 0. for t in P.t])
    froid(P,((lambda t: 150*math.exp(-10*max(0,t-tc))*(t>=tc),'#ffe2a8',hit+[0,-.4,0],.08),(26,'#ffb56a',(.9,-1.7,1.9),.3),(30,'#a9c2ff',(-1.7,-1.9,2.6),.35),(80,'#7f9ef0',(-.6,2.2,3.4),.4))); lum_bougie(yv,7.,n=n)
    pa=X.w('y02','pas'); vy=P.pts(Wy,'head',(0,-.2,.22)); P.camk([(0,(-.30,-3.7,.80),(-.02,0,1.35),54,5),(tc,(-.12,-3.3,.84),(.02,0,1.40),53,-2,'lin'),(tc+.46,(-.05,-3.2,.86),(.04,0,1.38),52,-3),(tc+.64,lambda t: vy(t)+[.40,-2.05,-.22],lambda t: vy(t)+[-.12,0,-.02],46,-4,'back'),(pa-.03,lambda t: vy(t)+[.38,-1.98,-.21],lambda t: vy(t)+[-.11,0,-.02],45,-4,'lin'),(pa+.07,lambda t: vy(t)+[.34,-1.72,-.18],lambda t: vy(t)+[-.09,0,.0],44,-1,'back'),(ap-.03,lambda t: vy(t)+[.33,-1.66,-.17],lambda t: vy(t)+[-.08,0,.0],43,-1,'lin'),(ap+.08,lambda t: vy(t)+[.24,-1.30,-.13],lambda t: vy(t)+[-.04,0,.02],43,-6,'back'),(P.dur,lambda t: vy(t)+[.21,-1.18,-.11],lambda t: vy(t)+[-.03,0,.03],42,-7)],foc=lambda t: vy(t) if t>tc+.50 else np.array([-.1,-.2,1.4]),fs=2.4,secousses=((tc,3.2,.5),(X.w('y02','Touche'),.8,.3),(pa+.05,.9,.25),(ap+.06,1.4,.35)),hand=.4)
    P.gf=lambda t: dict(flash=((1.,.95,.8),.55*max(0,1-abs(t-tc-.01)/.045))); return P
# ------------------------------------------------------------------ s31 : petit… tu retournes
def s31(X):
    P=nuit(X,'noir',0,seed=2); n=P.n; tp=X.w('y03'); tr=X.w('y03','retournes',.02); crepe_mats(); yv=Char('yvon',yvon); head_candle(yv,None,True,seed=5); vo=Voix(X.mots('y03'))
    b=dict(gR=12,kR=8,qR=9,gL=-12,kL=8,qL=10); A=pose(yaw=168,ikR=(-.44,-.52,.42),sL=30,oL=30,eL=50,nz=4,**b); B=pose(yaw=150,tz=-16,ikR=(-.46,-.50,.38),sL=24,oL=26,eL=40,nz=-74,nx=2,ny=4,**b); C0=pose(yaw=150,tz=-16,ikR=(-.46,-.46,.22),sL=24,oL=26,eL=40,nz=-72,nx=6,tx=5,hz=-.03,**b); C1=pose(yaw=150,tz=-18,ikR=(-.46,-.50,.60),sL=24,oL=26,eL=40,nz=-74,nx=-7,tx=-5,**b)
    Py=suite(yv,n,[(0,A),(tp-.32,B,.30),(tr-.20,C0,.14,'ez'),(tr-.05,C1,.12)],seed=3); barbe(P,Py,vo,12.); Wy=anime(yv,Py,soft_=('mous','jaw'),souple=.3); P.face(yv,visage(dict(gx=.10,gy=.0,brow=.03,happy=0),None,clig=(tp+.5,),cles=((tr+.02,dict(openL=.0,brow=.06)),(tr+.42,dict(openL=1.)))))
    po=bl.obj('poele',bl.mesh('poele',ville.poele())); hd=np.array([(w['handR']@np.array([0,-.02,-.10,1]))[:3] for w in Wy]); az=14.; tl=[-16*ease(t,tr-.20,tr-.06)+44*ease(t,tr-.06,tr+.05)-24*ease(t,tr+.08,tr+.5) for t in P.t]; Mp=[T(*hd[i])@RZ(az)@RX(tl[i])@RZ(180)@T(0,-.74,-.07) for i in range(n)]; bl.A.mats(po,Mp)
    g=crepe_geo(.27); V=g.v.astype(float); o=bl.obj('crepev',bl.mesh('crepev',g)); Ms=[];Vs=[]; z0=None
    for i,t in enumerate(P.t):
        m=Mp[i]@T(0,0,.035); k=t-tr
        if k<0: Ms.append(m); Vs.append(crepe_onde(V,(0,0),.02,t*5,.27)); continue
        if z0 is None: z0=m[:3,3].copy()
        Ms.append(T(*(z0+np.array([.10*k,-.05*k,3.7*k-1.7*k*k])))@RZ(az)@RX(430*k)); Vs.append(crepe_onde(V,(.35*math.sin(k*11),.25*math.cos(k*9)),.12,k*18,.27))
    bl.A.mats(o,Ms); bl.morph(o,Vs); fx.braises(40,lambda r,t: hd[min(n-1,int(tr*FPS))]+np.array([r.uniform(-.7,-.1),r.uniform(-.2,.2),.1]),lambda r,q,t: (r.uniform(-.8,.8),r.uniform(-.6,.4),r.uniform(1.,3.)),n,seed=4,size=(.004,.009),life=(.3,.7),t0=tr-.02)
    s,pe=le_souffleur(P,1.,e=26.); Qs=suite(s,n,[(0,pose(x=-2.75,y=4.9,yaw=22,**HABN,tx=4)),(.2,pose(x=-2.55,y=4.2,yaw=24,**HABN,tx=9,nx=8),1.8,'ez')],seed=1); Wq=anime(s,Qs); tient(P,Wq,pe,'R',(-.05,0,1),(1,-.3,0)); P.face(s,vsouf(dict(mouth='line',sm=.4),None))
    froid(P,((24,'#ffc27e',(1.5,-1.7,1.9),.3),(70,'#7f9ef0',(-.7,2.2,3.0),.4),(20,'#a9c2ff',(-1.6,-1.6,2.3),.35))); lum_bougie(yv,7.,n=n); vy=P.pts(Wy,'head',(0,-.2,.22))
    P.camk([(0,(.75,-2.75,1.45),(-.05,0,1.42),46,4),(tp-.30,(.66,-2.55,1.44),(-.05,0,1.42),45,3,'lin'),(tp-.05,lambda t: vy(t)+[.52,-1.62,.0],lambda t: vy(t)+[-.02,.05,.03],43,-3,'back'),(tr-.06,lambda t: vy(t)+[.46,-1.48,.0],lambda t: vy(t)+[-.02,.05,.03],42,-3,'lin'),(tr+.16,lambda t: vy(t)+[.62,-2.05,-.35],lambda t: vy(t)+[.10,.05,.20],52,4,'back'),(P.dur,lambda t: vy(t)+[.60,-1.95,-.38],lambda t: vy(t)+[.12,.05,.42],52,5)],foc=vy,fs=1.8,secousses=((tr,.8,.3),),hand=.4); return P
# ------------------------------------------------------------------ s32 : Yvon devient de cire
def s32(X):
    P=nuit(X,'noir',0,seed=2); n=P.n; tb=X.w('v04'); te=tb+.42; yv=Char('yvon',yvon); head_candle(yv,None,True,seed=5); H=(-.40,-.56,.48); A=pose(yaw=-6,ikR=H,sL=18,oL=24,eL=30,nz=12,nx=-5,ny=4,tx=-3); A2=pose(yaw=-6,ikR=H,sL=16,oL=22,eL=28,nz=8,nx=-12,ny=5,tx=-5); Py=suite(yv,n,[(0,A),(te-.06,A2,.3,'ez')],seed=3,vie=.6); fige(P,Py,te+.20); Wy=anime(yv,Py,soft_=('mous',),souple=.2)
    P.face(yv,visage(dict(gx=.15,gy=.35,brow=.05,happy=0.),None,clig=(.25,),cles=((tb,dict(gx=.05,gy=.05,brow=.08)),(te,dict(openL=.9,openR=.9))))); flamme_off(P,yv,te,.08); en_cire(P,yv,te+.10,.95)
    po=bl.obj('poele',bl.mesh('poele',ville.poele())); hd=(Wy[min(n-1,int(te*FPS))]['handR']@np.array([0,-.02,-.10,1]))[:3]; bl.A.mats(po,[T(*(w['handR']@np.array([0,-.02,-.10,1]))[:3])@RZ(158)@RX(6)@RZ(180)@T(0,-.74,-.07) for w in Wy])
    s,pe=le_souffleur(P,1.,e=30.); Q0=pose(x=1.35,y=.95,yaw=-34,**HABN,hz=-.25,tx=18,nx=4); Q1=pose(x=1.02,y=.62,yaw=-40,sR=10,oR=10,eR=60,sL=-12,oL=10,eL=40,hz=-.42,tx=36,nx=-10,nz=-12); Q2=pose(x=1.10,y=.70,yaw=-38,**HABN,hz=-.30,tx=20,nx=6); Ps=suite(s,n,[(0,Q0),(.04,Q1,max(.2,tb-.05),'ez'),(te+.45,Q2,.7,'ez')],seed=2); Ws=anime(s,Ps); tient(P,Ws,pe,'R',(.18,.30,1),(1,-.2,0)); P.face(s,vsouf(dict(mouth='o',mo=.3,mw=.12),Voix(X.mots('v04'))))
    h0=(yv.Mb[min(n-1,int(te*FPS))]@np.array([0,0,.32,1]))[:3]; mo=P.pts(Ws,'head',(0,-.22,.13),0); souffle_jet(P,mo,lambda t: h0+np.array([-.6,-.2,.25]),te-.10,te+.12,.02,.22,5,.13,seed=3); comete(P,h0,h0+np.array([-1.5,-.4,1.9]),te+.02,te+.50,1.25,.25,lum=24,tour=.6)
    lum_bougie(yv,8.,vals=[8*(1-ease(t,te,te+.08)) for t in P.t]); froid(P,((26,'#a9c2ff',(-1.5,-1.9,2.5),.35),(80,'#7f9ef0',(-1.3,2.2,3.3),.4),(lambda t: 14*(1-.7*ease(t,te,te+.5)),'#ffb56a',(.6,-1.8,1.5),.3)))
    vy=P.pts(Wy,'head',(0,-.2,.22)); P.camk([(0,(-.10,-3.0,1.35),(.16,0,1.60),46,-2),(te,(-.02,-2.75,1.35),(.14,0,1.60),45,0,'lin'),(te+.75,(.0,-2.05,1.42),lambda t: vy(t)*[1,.6,1]+[.03,0,-.06],42,1),(P.dur,(.0,-1.70,1.46),lambda t: vy(t)*[1,.6,1]+[.02,0,-.02],40,1)],foc=vy,fs=2.2,secousses=((te,.5,.25),),hand=.35); P.gf=lambda t: dict(sat=1.12-.18*ease(t,te,te+.9)); return P
# ------------------------------------------------------------------ s33 : le silence
def s33(X):
    P=nuit(X,'noir',0,seed=2); n=P.n; c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058); A=pose(yaw=-8,sR=4,oR=9,eR=14,sL=4,oL=9,eL=14,nx=-2,nz=5); B=pose(yaw=-8,sR=2,oR=8,eR=10,sL=2,oL=8,eL=10,nx=6,nz=2,ny=3,tx=5,hz=-.02); Ps=suite(c,n,[(0,A),(.35,B,.9,'ez')],seed=3,vie=.4); Ws=anime(c,Ps,wind=lambda t,q: np.array([2.2+math.sin(t*2),1.5,.5])); P.face(c,visage(dict(gx=.12,gy=.15,shock=.25,openL=1.1,openR=1.1,mouth='open',mo=.18,mw=.10,ba=-15,brow=.08),None,clig=(.62,),cles=((.35,dict(tear=.5,mouth='wavy',mw=.11)),(.7,dict(tear=1.,shock=.1,gy=.0)))))
    vf=P.pts(Ws,'head',(0,-.2,.25)); froid(P,((31,'#9fbcff',(-.8,-1.7,1.9),.3),(110,'#7f9ef0',(1.2,1.9,2.7),.4),(lambda t: 15*(1-ease(t,.0,.55)),'#ffa552',(.9,-1.4,1.6),.2))); M('larme','#cfe6ff',rough=.05,coat=1.,emi='#9cc4ff',emi_k=.35); o=bl.obj('larme',bl.mesh('larme',lathe([(0,-1.),(.55,-.75,.2),(.62,-.35,.3),(.25,.45,.3),(0,1.)],16,'larme')),c.ob['head']); tl=.72; bl.A.mats(o,[T(.105+.006*math.sin(t*9),-.222,.20-.16*ein(t,tl,tl+.55,1.6))@S(.016*min(1,max(1e-3,ease(t,tl-.10,tl+.05)))) for t in P.t]); bl.A.hide(o,[1. if t>tl-.10 else 0. for t in P.t])
    P.camk([(0,lambda t: vf(t)+[.22,-1.75,.05],lambda t: vf(t)+[0,0,.03],36,2),(P.dur,lambda t: vf(t)+[.10,-1.15,.03],lambda t: vf(t)+[0,0,.02],33,0)],foc=vf,fs=1.3,hand=.35); P.gf=lambda t: dict(sat=.98); return P
# ================================================================== la bougie retournée
def or_mat(): mats.M('or1',fx.ruban_mat,cols=('#a0480a','#ffb02c','#ffe08a','#fffbe0'),k=(.3,1.1,2.6),scroll=2.2,thr=.50,scale=(1.4,3.))
def plume_allume(P,taille=.55,r=.115,e=26.,vel=None,size=None,gap=None,an=10):
    """Plume avec sa bougie dans le bon sens, grande flamme vivante"""
    c=Char('plume',plume); head_candle(c,bougie_retournee(n=an),False,holderR=.058); c.ex['hold'].hide_render=True; fx.flamme_heros('pfl',P.n,taille,r,c.ex['cand'],T(0,0,.415),seed=4,size=size,vel=vel); l=bl.light('POINT','pfl',e,hx('#ffa648'),shadow_soft_size=.10); l.parent=c.ex['cand']; l.matrix_local=bl.MX(T(0,-.10,.70)); fx.lumiere(l,[e*(1. if size is None else size[i])*(1+.13*fx.noise1(t*11,2)) for i,t in enumerate(P.t)]); return c
# ------------------------------------------------------------------ s34 : à l'envers
def s34(X):
    P=nuit(X,'noir',0,seed=2); n=P.n; te=X.w('c03',"l'envers"); tq=X.w('c03','que'); crepe_mats(); c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058)
    A=pose(yaw=-6,sR=4,oR=9,eR=14,sL=4,oL=9,eL=14,nx=2,nz=3); B=pose(yaw=-6,sR=10,oR=13,eR=30,sL=10,oL=13,eL=30,nx=-19,nz=-3,tx=-5); Ps=suite(c,n,[(0,A),(.45,B,.9,'ez')],seed=2,vie=.5); Ws=anime(c,Ps,wind=lambda t,q: np.array([3.*math.sin(t*1.3),2.,2.2])); P.face(c,visage(dict(gx=0,gy=.2,mouth='open',mo=.15,mw=.10,ba=-9,brow=.06,tear=.35),None,clig=(.30,),cles=((.5,dict(gy=.95,brow=.13,openL=1.14,openR=1.14)),(te-.1,dict(mo=.45,mw=.13,iris2='#ffd98a')))))
    an=lambda t: 180*(.10*ease(t,.12,.55)+.90*ease(t,.45,te+.30)); up=lambda t: .13*ease(t,.25,1.3); cd=c.ex['cand']; bl.A.mats(cd,[T(0,0,.20+up(t))@RX(an(t))@RY(4*math.sin(t*2.1))@RZ(30*t)@T(0,0,-.20) for t in P.t])
    bl.obj('meche',bl.mesh('meche',join([tube([(0,0,.02),(.003,0,-.025),(.012,0,-.066)],.0075,8,'wick')])),cd); ho=c.ex['hold']; k=lambda t: max(0,t-.42)*.42; bl.A.mats(ho,[T(.55*k(t),-.42*k(t),.10*k(t)-4.6*k(t)**2)@RX(-150*k(t))@RY(260*k(t)) for t in P.t])
    M('eclat','#fff6d8',rough=1.,emi='#fff2c0',emi_k=9.,hz=False); st=join([lock((0,0,0),(0,0,.10*q),(0,0,.24*q),.020*q,'eclat',6,4,.5).ry(a) for a,q in ((0,1),(90,1),(180,1),(270,1),(45,.5),(135,.5),(225,.5),(315,.5))]); o=bl.obj('eclat',bl.mesh('eclat',st)); tw=te+.30; wk=P.pts([c.Mb[i]@T(0,0,.20+up(t))@RX(an(t))@T(0,0,-.20) for i,t in enumerate(P.t)],None,(.012,0,-.066),0); bl.A.mats(o,[T(*(wk(t)+[0,-.06,.02]))@RY(50*t)@S(max(1e-3,.8*math.sin(math.pi*min(1,max(0,(t-tw+.12)/.40))))) for t in P.t])
    g=crepe_geo(.27); V=g.v.astype(float); cr=bl.obj('crepev',bl.mesh('crepev',g)); bl.A.mats(cr,[T(.62-.10*t,1.1,2.55+.12*t-.035*t*t)@RZ(20)@RX(38*t+20) for t in P.t]); bl.morph(cr,[crepe_onde(V,(.30*math.sin(t*1.6),.2*math.cos(t*1.4)),.12,t*3.,.27) for t in P.t])
    fx.braises(90,lambda r,t: (r.uniform(-1.,1.),r.uniform(-.7,1.),r.uniform(1.,2.9)),lambda r,q,t: (r.uniform(-.1,.1),r.uniform(-.1,.1),r.uniform(.0,.16)),n,seed=4,size=(.0015,.004),life=(1.2,2.6),grav=-.02,swirl=.2)
    cb=lambda t: P.pts(c.Mb,None,(0,0,.20),2.)(t)+np.array([0,0,up(t)]); cbs=np.array([cb(t) for t in P.t]); cb=lambda t: np.array([np.interp(t,P.t,cbs[:,q]) for q in range(3)])
    froid(P,((15,'#c4d8ff',(-.75,-1.35,2.45),.25),(70,'#7f9ef0',(1.1,2.0,3.0),.4),(9,'#a9c2ff',(.2,-1.8,1.1),.3),(lambda t: 22*ease(t,te-.2,te+.5),'#ffb75e',(.35,-.25,2.75),.10),(10,'#ffca80',(.55,-.5,2.0),.12)))
    P.camk([(0,lambda t: cb(t)+[.42,-1.42,.42],lambda t: cb(t)+[0,0,-.02],36,8),(tq,lambda t: cb(t)+[-.05,-1.55,.12],lambda t: cb(t)+[0,0,-.03],36,2),(te+.35,lambda t: cb(t)+[-.34,-1.95,-.48],lambda t: cb(t)+[0,0,-.24],38,-4),(P.dur,lambda t: cb(t)+[-.34,-1.90,-.50],lambda t: cb(t)+[0,0,-.24],38,-4)],foc=cb,fs=1.6,hand=.45); return P
# ------------------------------------------------------------------ s35 : la flamme se pose
def s35(X):
    P=nuit(X,'noir',0,seed=2); n=P.n; tc=min(.72,P.dur*.45); or_mat(); sz=[1e-3 if t<tc else .25+1.35*back(t,tc,tc+.14,1.8)-.55*ease(t,tc+.2,tc+.8) for t in P.t]; c=plume_allume(P,.80,.16,46.,size=sz)
    A=pose(yaw=-6,sR=10,oR=13,eR=30,sL=10,oL=13,eL=30,nx=-19,tx=-5); B=pose(yaw=-6,sR=-16,oR=34,eR=26,sL=-16,oL=34,eL=26,nx=-10,tx=-9,hz=.02,gR=12,qR=8,kR=8,gL=-10,qL=8,kL=8); Ps=suite(c,n,[(0,A),(tc-.02,B,.22)],seed=2)
    for i,p in enumerate(Ps): t=P.t[i]; p['z']+=.10*math.sin(math.pi*min(1,max(0,(t-tc)/.45))); 
    Ws=anime(c,Ps,wind=lambda t,q: np.array([3+5*math.sin(t*6+q[2]*3),3,2+16*ease(t,tc,tc+.15)*(1-.6*ease(t,tc+.4,tc+1.))]))
    P.face(c,visage(dict(gx=.1,gy=.95,brow=.13,openL=1.14,openR=1.14,mouth='open',mo=.4,mw=.13),None,cles=((tc-.02,dict(openL=0.,openR=0.,mouth='teeth',mo=.4,mw=.18)),(tc+.42,dict(openL=1.1,openR=1.1,gy=.55,mouth='open',mo=.75,mw=.22,sm=.8,ba=6,iris2='#ffd24a')))))
    wk=P.pts(c.Mb,None,(0,0,.45),0); comete(P,np.array([-2.9,1.6,5.4]),wk,0,tc,1.5,1.0,tour=1.25,lum=52,ez=1.25,ph=1.)
    vf=P.pts(Ws,'head',(0,-.1,.2)); P.camk([(0,lambda t: wk(t)+[-.30,-1.30,-.55],lambda t: wk(t)+[0,0,.06],42,-6),(tc-.02,lambda t: wk(t)+[-.12,-1.05,-.35],lambda t: wk(t)+[0,0,.05],38,-3,'lin'),(tc+.26,(-.55,-3.7,.55),(0,0,1.72),54,5,'out'),(P.dur,(-.35,-4.3,.50),(0,0,1.78),55,2,'lin')],foc=lambda t: wk(t) if t<tc else vf(t),fs=2.,secousses=((tc,2.2,.5),),hand=.4)
    G=[]
    for i,t in enumerate(P.t):
        k=t-tc
        if k<0: G.append(None); continue
        g=eout(k,0,.55,2)*1.2; cp=(0,-4,1); al=lambda u,g=g,k=k: float(ss(0,.08,u)*(1-ss(g-.2,g,u))*(1-ss(.7,1,u))*(1-ss(.55,1.0,k))); w=2*math.pi*1.7*k; L=[fx.vortex([(0,0,.0),(0,.05,1.2),(0,.1,2.4),(.1,.2,4.2)],[.75,.85,.7,.5],2.2,6,.10,'or1',110,-w,al,seed=4,jit=.3,mask=fx.degage(P.camM[i][:3,3],(0,-.1,1.12),.17,.34,.2))]
        if k<.75: L+=[fx.onde(.2+11*eout(k,0,.75,2),.02,.55*(1-k/.75),'or1',(0,0,0),a=(1-k/.75)**.7),fx.onde(.1+8*eout(k,.05,.75,2),.02,.35*(1-k/.75),'feuR2',(0,0,0),a=(1-k/.75)**.7)]
        G.append(join(L))
    fx.par_image('orv',G); fx.mat_time(('or1','feuR2'),n); fx.braises(260,lambda r,t: wk(min(P.dur,max(0,t)))+np.array([r.uniform(-.1,.1),r.uniform(-.1,.1),r.uniform(0,.3)]),lambda r,q,t: (r.gauss(0,2.2),r.gauss(0,2.),r.uniform(.2,3.2)),n,seed=3,size=(.004,.012),life=(.4,1.2),t0=tc)
    q=lambda t: ease(t,tc,tc+.14); froid(P,((lambda t: 15*(1-q(t)),'#c4d8ff',(-.75,-1.35,2.45),.25),(lambda t: 70*(1-.6*q(t)),'#7f9ef0',(1.1,2.0,3.0),.4),(lambda t: 420*q(t),'#ffa544',(-3.2,4.6,3.0),.7),(lambda t: 420*q(t),'#ffb055',(3.6,4.2,3.4),.7),(lambda t: 26*q(t),'#ffd08a',(.9,-1.9,1.1),.3)))
    P.gf=lambda t: dict(bl=.05,th=1.5,sat=1.16,flash=((1.,.88,.62),.6*max(0,1-abs(t-tc-.02)/.07))); return P
# ------------------------------------------------------------------ s36 : qui l'a allumée ?
def s36(X):
    P=nuit(X,'noir',0,seed=11); n=P.n; ts=X.w('v05'); to=max(.16,ts-.12); s,pe=le_souffleur(P,1.,e=26.); A=pose(yaw=6,**HABN,tx=10,nx=12); B=pose(yaw=8,sR=22,oR=16,eR=70,sL=40,oL=26,eL=70,tx=-11,nx=-7,nz=-4,ty=3); C1=pose(yaw=8,sR=20,oR=14,eR=70,sL=66,oL=22,eL=44,tx=-5,nx=-1,nz=6,ny=5); Ps=suite(s,n,[(0,A),(to-.03,B,.16),(X.w('v05',"l'a",-.1),C1,.3)],seed=2)
    for i,p in enumerate(Ps): t=P.t[i]; k=max(0,t-to); p['nz']+=1.6*fx.noise1(t*28,1)*(t>to); p['j']={'hat':T(0,.0,0)@RX(-13*back(t,to,to+.16,2.)+5*math.exp(-5*k)*math.sin(24*k)*(t>to))@RY(7*ease(t,to,to+.2))}
    Ws=anime(s,Ps); tient(P,Ws,pe,'R',lambda t: (-.06+.03*fx.noise1(t*25)*(t>to),.1,1),(1,-.2,0)); P.face(s,vsouf(dict(mouth='line',sm=.4,mw=.11),Voix(X.mots('v05')),cles=((to,dict(openL=1.18,openR=1.18,brow=.22,ba=-4,shock=.72,mouth='o',mo=.3,mw=.12,sm=-.35,irisc='#8fb6e6',iris2='#eaf6ff',blush=.4,gx=0,gy=.02)),(to+.5,dict(shock=.55)))))
    vf=P.pts(Ws,'head',(0,-.2,.22)); q=lambda t: .35+.65*ease(t,0,to+.1); froid(P,((lambda t: 46*q(t)*(1+.08*fx.noise1(t*10)),'#ffb055',(-.9,-2.4,1.7),.25),(16,'#9db8ff',(1.9,-1.0,3.0),.35),(70,'#7f9ef0',(-1.4,1.9,3.3),.4)))
    P.camk([(0,lambda t: vf(t)+[.42,-2.5,-.35],lambda t: vf(t)+[0,0,.12],44,-4),(to-.03,lambda t: vf(t)+[.34,-2.25,-.32],lambda t: vf(t)+[0,0,.12],43,-3,'lin'),(to+.09,lambda t: vf(t)+[.06,-.92,-.02],lambda t: vf(t)+[0,0,.05],38,2,'back'),(X.w('v05',"l'a",-.12),lambda t: vf(t)+[.05,-.86,-.02],lambda t: vf(t)+[0,0,.05],37,2,'lin'),(X.w('v05',"l'a",.10),lambda t: vf(t)+[-.24,-1.75,-.16],lambda t: vf(t)+[0,0,.10],42,-3,'back'),(P.dur,lambda t: vf(t)+[-.22,-1.62,-.16],lambda t: vf(t)+[0,0,.10],41,-3)],foc=vf,fs=1.6,secousses=((to+.08,1.3,.35),),hand=.35); return P
# ------------------------------------------------------------------ s37 : ben… vous
def s37(X):
    P=nuit(X,'noir',0,seed=2); n=P.n; tv=X.w('c04','vous',-.05); c=plume_allume(P,.62,.13,30.); A=pose(yaw=8,sR=2,oR=8,eR=12,sL=2,oL=8,eL=12,nx=2,nz=-8,ny=7); B=pose(yaw=8,sR=2,oR=8,eR=12,ikL=(.13,-.55,.30),elL=(.8,.2,-.4),nx=5,nz=-2,ny=-3,tx=6); Ps=suite(c,n,[(0,A),(tv,B,.15)],seed=5); Ws=anime(c,Ps); P.face(c,visage(dict(gx=.12,gy=.10,lid=.35,openL=.92,openR=.92,sm=.1,mw=.13,ba=-2,bl=dict(z=.02,a=2),br=dict(z=.13,a=-8)),Voix(X.mots('c04')),clig=(max(.05,tv-.30),)))
    vf=P.pts(Ws,'head',(0,-.2,.25)); froid(P,((11,'#a9c2ff',(-1.2,-1.6,1.7),.3),(60,'#7f9ef0',(1.4,2.0,2.8),.4),(13,'#ffc27e',(.8,-1.6,1.2),.3)))
    P.camk([(0,lambda t: vf(t)+[-.20,-2.05,-.02],lambda t: vf(t)+[0,0,.20],44,2),(tv-.02,lambda t: vf(t)+[-.16,-1.90,-.02],lambda t: vf(t)+[0,0,.20],43,2,'lin'),(tv+.10,lambda t: vf(t)+[-.06,-1.38,.0],lambda t: vf(t)+[.02,0,.08],42,-2,'back'),(P.dur,lambda t: vf(t)+[-.05,-1.30,.0],lambda t: vf(t)+[.02,0,.08],42,-2)],foc=vf,fs=1.9,secousses=((tv+.08,.5,.25),),hand=.3); return P
# ------------------------------------------------------------------ s38 : allez-y, soufflez
def s38(X):
    P=nuit(X,'noir',0,seed=2); n=P.n; ts=X.w('c05','Soufflez',-.05); c=plume_allume(P,.75,.15,34.,vel=[np.array([-1.5*ease(t,X.dur-.5,X.dur),0,0]) for t in P.t]); A=pose(yaw=-8,sR=12,oR=16,eR=34,sL=12,oL=16,eL=34,nx=-7,nz=4,ny=-4,tx=-4); B=pose(yaw=-8,sR=16,oR=22,eR=52,sL=16,oL=22,eL=52,nx=10,nz=2,ny=3,tx=8,hz=-.03,gR=10,qR=8,kR=14,gL=-8,qL=8,kL=12); Ps=suite(c,n,[(0,A),(ts,B,.18)],seed=5); Ws=anime(c,Ps,wind=lambda t,q: np.array([6+3*math.sin(t*4+q[2]*3),3,2.5+2*math.sin(t*5)]))
    P.face(c,visage(dict(gx=.05,gy=.05,ba=9,brow=.0,sm=1.,mw=.16,lid=.18,iris2='#ffd24a'),Voix(X.mots('c05')),clig=(.10,),cles=((ts,dict(ba=16,brow=-.05,lid=.32,gy=.18,openL=.95,openR=.95)),(X.w('c05',None,.0,end=True),dict(mouth='line',sm=1.3,mw=.19)))))
    vf=P.pts(Ws,'head',(0,-.2,.25)); froid(P,((9,'#a9c2ff',(-1.2,-1.4,1.7),.3),(80,'#7f9ef0',(1.4,2.0,2.8),.4),(15,'#ffb35e',(.5,-1.2,.95),.2))); fx.braises(50,lambda r,t: (r.uniform(-.8,.8),r.uniform(-.6,.6),r.uniform(.7,1.6)),lambda r,q,t: (r.uniform(-.2,.6),r.uniform(-.2,.2),r.uniform(.4,1.4)),n,seed=6,size=(.003,.007))
    P.camk([(0,lambda t: vf(t)+[.50,-1.95,-.42],lambda t: vf(t)+[0,0,.16],43,-5),(ts-.03,lambda t: vf(t)+[.42,-1.75,-.38],lambda t: vf(t)+[0,0,.14],42,-4,'lin'),(ts+.09,lambda t: vf(t)+[.10,-.78,-.05],lambda t: vf(t)+[0,0,.03],38,5,'back'),(P.dur,lambda t: vf(t)+[.06,-.64,-.03],lambda t: vf(t)+[0,0,.03],36,5)],foc=vf,fs=1.6,secousses=((ts+.08,1.1,.3),),hand=.3); P.gf=lambda t: dict(sat=1.16); return P
# ------------------------------------------------------------------ s39 : il aspire tout
def s39(X):
    P=nuit(X,'noir',0,seed=11); n=P.n; D=P.D; s,_=le_souffleur(P,1.,perche=False,joues=True,e=34.); g=lambda t: ease(t,.10,P.dur-.12); A=pose(yaw=4,sR=20,oR=20,eR=50,sL=20,oL=20,eL=50,tx=6,nx=8); B=pose(yaw=4,sR=-30,oR=46,eR=40,sL=-30,oL=46,eL=40,tx=-17,nx=-8,hz=.03); Ps=suite(s,n,[(0,A),(.08,B,P.dur-.2,'ez')],seed=2)
    for i,p in enumerate(Ps): t=P.t[i]; k=g(t); p['j']={**{'joue'+d: S(1.10*k*(1+.03*math.sin(t*50))+.10) for d in 'RL'},'hat':T(0,0,.03*k)@RX(-6*k+2*math.sin(t*46)*k)}; p['x']+=.012*k*fx.noise1(t*30,1); p['nz']+=2*k*fx.noise1(t*26,2)
    Ws=anime(s,Ps); P.face(s,vsouf(dict(mouth='o',mo=.55,mw=.16,openL=0.,openR=0.,brow=.10,ba=10,blush=1.35),None,cles=((P.dur-.14,dict(mouth='line',mw=.05,sm=-.5,ba=18)),)))
    vf=P.pts(Ws,'head',(0,-.2,.22)); froid(P,((30,'#a9c2ff',(-1.6,-2.2,3.1),.35),(lambda t: 34+3*fx.noise1(t*9),'#ffb055',(1.1,-2.3,1.5),.3),(80,'#7f9ef0',(1.5,2.0,3.5),.4)))
    P.camk([(0,(.45,-4.4,.95),(0,0,1.95),52,6),(P.dur-.30,(.15,-3.4,1.15),lambda t: vf(t)+[0,0,-.02],50,0,'lin'),(P.dur-.14,lambda t: vf(t)+[.04,-1.35,-.10],lambda t: vf(t)+[0,0,.02],40,-4,'back'),(P.dur,lambda t: vf(t)+[.02,-1.25,-.10],lambda t: vf(t)+[0,0,.02],39,-4)],foc=vf,fs=2.6,secousses=((P.dur-.13,1.,.3),),hand=.4,trem=.35)
    mo=P.pts(Ws,'head',(0,-.26,.135),0); G=[]
    for i,t in enumerate(P.t):
        k=ease(t,.02,.25)*(1-ease(t,P.dur-.16,P.dur-.05)); m=mo(t); w=2*math.pi*1.9*t
        if k<=0: G.append(None); continue
        ax=[m,m+[0,-.35,.0],m+[.1,-1.2,.1],m+[.2,-2.6,.5],m+[.3,-4.4,1.2]]; al=lambda u,k=k: float(ss(0,.04,u)*(1-ss(.55,1,u))*k); mk=fx.degage(P.camM[i][:3,3],vf(t)+np.array([0,0,.05]),.34,.80,1.1,.6)
        G.append(join([fx.vortex(ax,[.03,.18,.75,1.55,2.6],2.2,6,.17,'soufR',110,w,al,seed=2,jit=.4,mask=mk),fx.vortex(ax,[.05,.30,1.1,2.2,3.6],1.8,5,.26,'soufD',110,w*.8+1,al,seed=3,jit=.4,mask=mk)]))
    fx.par_image('asp',G); fx.mat_time(('soufR','soufD'),n); vols(P,54,lambda r,b: (r.choice((-1,1))*r.uniform(1.4,3.4),r.uniform(-3.2,1.6),r.uniform(.4,4.6)),mo,-.15,P.dur-.36,vie=(.40,.75),seed=4,ez=2.4,tour=.7,rt=.45,ech=(1.55,.10)); return P
# ------------------------------------------------------------------ s40 : la tornade
def s40(X):
    P=nuit(X,'noir',0,seed=11); n=P.n; s,_=le_souffleur(P,1.,perche=False,joues=True,e=34.); t0=.16; A=pose(y=1.2,yaw=2,sR=-30,oR=46,eR=40,sL=-30,oL=46,eL=40,tx=-19,nx=-10); B=pose(y=1.0,yaw=2,sR=-58,oR=40,eR=20,sL=-58,oL=40,eL=20,tx=30,nx=-22,hz=-.12); Ps=suite(s,n,[(0,A),(t0-.04,B,.16)],seed=2)
    for i,p in enumerate(Ps): t=P.t[i]; k=1-.55*ease(t,t0,P.dur); p['j']={**{'joue'+d: S(1.10*k*(1+.05*math.sin(t*70))+.1) for d in 'RL'},'hat':RX(5*math.sin(t*50))}; p['x']+=.02*fx.noise1(t*32,1)*(t>t0); p['nz']+=2.5*fx.noise1(t*28,2)*(t>t0)
    Ws=anime(s,Ps); P.face(s,vsouf(dict(mouth='line',mw=.05,sm=-.5,ba=18,openL=0.,openR=0.),None,cles=((t0-.03,dict(mouth='o',mo=.9,mw=.18,ba=22,brow=-.04)),)));
    mo=P.pts(Ws,'head',(0,-.26,.13),0)
    vf=P.pts(Ws,'head',(0,-.2,.22)); froid(P,((34,'#a9c2ff',(-1.6,-1.6,3.1),.35),(lambda t: 38*ease(t,t0,t0+.1),'#6f9cff',lambda t: mo(t)+[0,-.9,-.3],.3),(90,'#7f9ef0',(1.5,3.0,3.5),.4),(16,'#ffb055',(1.1,-2.3,1.5),.3)))
    P.camk([(0,(.25,-1.35,1.55),lambda t: vf(t)+[0,0,-.02],44,-4),(t0,(.22,-1.45,1.50),lambda t: vf(t)+[0,0,-.04],46,-3,'lin'),(t0+.22,(.10,-2.9,1.20),lambda t: vf(t)*[1,1,.93],58,6,'out'),(P.dur,(-.10,-3.3,1.10),lambda t: vf(t)*[1,1,.92],60,10,'lin')],foc=vf,fs=3.,secousses=((t0,2.6,.6),),hand=.4,trem=.9); P.gf=lambda t: dict(flash=((.7,.84,1.),.35*max(0,1-abs(t-t0-.02)/.05)))
    G=[]
    for i,t in enumerate(P.t):
        k=t-t0
        if k<0: G.append(None); continue
        mk=fx.degage(P.camM[i][:3,3],vf(t)+np.array([0,0,.02]),.17,.44,.6,.5); m=mo(t); g=eout(k,0,.24,2)*1.25; w=2*math.pi*2.3*k; sw=.35*math.sin(t*9); ax=[m,m+[.0,-.5,-.12],m+[.1+sw*.2,-1.4,-.35],m+[-.1+sw,-2.8,-.60],m+[.1+sw*1.4,-5.2,-.6]]; al=lambda u,g=g: float(ss(0,.03,u)*(1-ss(g-.25,g,u)))
        G.append(join([fx.vortex(ax,[.04,.26,.80,1.35,2.3],2.6,7,.27,'soufR',130,-w,al,seed=2,jit=.35,mask=mk),fx.vortex(ax,[.07,.40,1.10,1.9,3.2],2.1,6,.42,'soufD',130,-w*.8+1,al,seed=3,jit=.35,mask=mk),fx.onde(.4+7*eout(k,0,.5,2),.02,.7*max(0,1-k/.6),'soufD',(0,1.,0),a=max(0,1-k/.6)**.7)]))
    fx.par_image('tor',G); fx.mat_time(('soufR','soufD'),n); vols(P,46,lambda r,b: mo(min(P.dur,max(0,b)))+np.array([0,-.2,0]),lambda r,b,of: (of[0]*1.5,-4.2+of[1]*.4,1.2+of[2]*1.1),t0+.02,P.dur-.05,vie=(.26,.50),seed=4,ez=1.5,tour=.9,rt=.5,ech=(.35,1.35)); return P
# ------------------------------------------------------------------ s41 : retour…
def s41(X):
    P=nuit(X,'noir',0,seed=2); n=P.n; lune_mat(); c=plume_allume(P,.34,.09,9.,vel=[np.array([1.,-5.,0]) for t in P.t]); A=pose(y=1.2,yaw=8,tx=13,nx=9,nz=4,sR=70,oR=20,eR=70,sL=66,oL=20,eL=80,hz=-.06,gR=-16,qR=10,kR=22,gL=26,qL=10,kL=30); B=pose(y=1.2,yaw=8,tx=16,tz=14,nx=3,nz=-8,sR=-20,oR=24,eR=40,sL=50,oL=22,eL=70,hz=-.09,gR=-18,qR=10,kR=24,gL=28,qL=10,kL=32); Ps=suite(c,n,[(0,A),(X.dur*.45,B,.4,'ez')],seed=3,vie=1.5)
    for i,p in enumerate(Ps): t=P.t[i]; p['nz']+=1.6*fx.noise1(t*24,1); p['nx']+=1.2*fx.noise1(t*21,2); p['ty']+=1.*fx.noise1(t*18,3)
    Ws=anime(c,Ps,wind=lambda t,q: np.array([4*math.sin(t*9+q[2]*4),24+6*math.sin(t*7),4+6*math.sin(t*11+q[0]*5)])); P.face(c,visage(dict(tilt=.05,ba=17,brow=-.05,lid=.22,openL=.92,openR=.92,gx=0,gy=.05,iris2='#ffd24a',mouth='teeth',mo=.35,mw=.2),Voix(X.mots('c06')[:1])))
    vf=P.pts(Ws,'head',(0,-.2,.25)); P.camk([(0,lambda t: vf(t)+[-.34,-1.12,-.16],lambda t: vf(t)+[0,0,.06],42,7),(P.dur,lambda t: vf(t)+[-.12,-.72,-.08],lambda t: vf(t)+[0,0,.03],38,1)],foc=vf,fs=1.8,hand=.4,trem=.55); G=[]
    for i,t in enumerate(P.t):
        cp=P.camM[i][:3,3]; mk=fx.degage(cp,vf(t),.42,.95,.5); w=2*math.pi*2.1*t; ax=[(0,-2.5,1.3),(0,-.6,1.3),(.05,1.2,1.35),(.1,3.5,1.6),(.3,8,2.4)]; al=lambda u: float(ss(0,.08,u)*(1-ss(.8,1,u))); G.append(join([fx.vortex(ax,[.9,.85,.95,1.4,2.4],2.8,8,.30,'soufR',130,w,al,seed=5,mask=mk),fx.vortex(ax,[1.3,1.25,1.4,2.,3.3],2.2,7,.5,'soufD',130,w*.8+1,al,seed=6,mask=mk)]))
    fx.par_image('souf',G); fx.mat_time(('soufR','soufD'),n); froid(P,((24,'#7fa8ff',(-1.0,-.5,1.9),.3),(120,'#7fa8ff',(1.9,2.9,2.0),.5),(9,'#ffb35e',(.5,.1,.9),.2))); P.gf=lambda t: dict(sat=1.14); return P
def s42(X):
    import c06
    P=c06.build(X.dur,[(w,a,b) for w,a,b in X.mots('c06')[1:]]); P.nom='s42'; return P
# ------------------------------------------------------------------ s43 : le Souffleur se dégonfle
def vol_ballon(t,th):
    """trajectoire folle : il part en vrille autour de la place"""
    k=max(0,t-th); a=2*math.pi*1.25*k; r=1.15*min(1,k*2.2); return np.array([r*math.sin(a)+.2*math.sin(k*17),1.6-r*.9*(1-math.cos(a))*.6+.0,3.1*k**1.25+.35*math.sin(a*1.7)*min(1,k*3)])
def s43(X):
    P=nuit(X,'noir',0,seed=11); n=P.n; th=.46; s,_=le_souffleur(P,1.,perche=False,joues=True,e=60.); A=pose(yaw=2,sR=-58,oR=40,eR=20,sL=-58,oL=40,eL=20,tx=20,nx=-14); B=pose(yaw=2,sR=60,oR=40,eR=70,sL=60,oL=40,eL=70,tx=-16,nx=-10); C1=pose(sR=150,oR=30,eR=20,sL=150,oL=30,eL=20,tx=-10,nx=-20); Ps=suite(s,n,[(0,A),(.20,B,.14),(th+.04,C1,.2)],seed=2)
    for i,p in enumerate(Ps): 
        t=P.t[i]; k=max(0,t-th); q=vol_ballon(t,th); p['x']+=q[0]; p['y']+=q[1]; p['z']+=q[2]; p['yaw']+=820*k; p['roll']=60*math.sin(k*9)*min(1,k*4); p['pitch']=-50*math.sin(k*7+.5)*min(1,k*4); m=(1.-.9*ease(t,.0,.25))+1.6*ease(t,.22,th)*(1-ease(t,th+.05,P.dur)); p['j']={**{'joue'+d: S(max(.1,.72*m)) for d in 'RL'},'hat':T(0,0,2.6*max(0,t-th+.08)-1.2*max(0,t-th+.08)**2)@RX(-300*max(0,t-th+.08)) if t>th-.08 else np.eye(4)}
    Ws=anime(s,Ps); P.face(s,vsouf(dict(mouth='o',mo=.9,mw=.18,ba=20,openL=0.,openR=0.),None,cles=((.10,dict(openL=1.2,openR=1.2,shock=.8,ba=-16,brow=.2,irisc='#8fb6e6',iris2='#eaf6ff',mouth='wavy',mw=.18)),(th,dict(mouth='o',mo=1.,mw=.22)))))
    cen=P.pts(Ws,'torso',(0,0,.5),0); cs=P.pts(Ws,'torso',(0,0,.5),4.); G=[]
    P.camk([(0,(.30,-3.1,1.05),lambda t: cs(t)+[0,0,.25],50,-5),(th-.04,(.16,-3.0,1.0),lambda t: cs(t)+[0,0,.15],50,2,'lin'),(th+.30,(.0,-4.6,.65),lambda t: cs(t)*[.80,.80,.90]+np.array([0,.2,.25]),60,8,'out'),(P.dur,(-.2,-5.0,.60),lambda t: cs(t)*[.80,.80,.90]+np.array([0,.2,.25]),62,-5,'lin')],foc=lambda t: cen(t),fs=3.2,secousses=((.30,1.2,.3),(th,2.6,.6)),hand=.4,trem=.35)
    for i,t in enumerate(P.t):                                                    # la spirale de feu passe la caméra et le frappe
        if t>th+.30: G.append(None); continue
        g=eout(t,.02,.36,2)*1.2; a=1-ease(t,th+.05,th+.30); w=2*math.pi*2.*t; cp=P.camM[i][:3,3]; mk=fx.degage(cp,(0,1.6,2.0),.40,.9,1.1); ax=[(-1.2,-5.5,1.2),(-.7,-2.8,1.5),(-.2,-.6,1.8),(0,1.5,1.9),(0,3.4,2.2)]; al=lambda u,g=g,a=a: float(ss(0,.06,u)*(1-ss(g-.2,g,u))*(1-ss(.85,1,u))*a); G.append(join([fx.vortex(ax,[1.5,1.25,1.1,1.05,1.7],2.4,7,.42,'feuR',120,-w,al,seed=1,mask=mk),fx.vortex(ax,[2.1,1.8,1.6,1.5,2.4],1.9,6,.6,'feuR2',120,-w*.8+.5,al,seed=2,mask=mk)]))
    fx.par_image('vort',G); fx.mat_time(('feuR','feuR2'),n); bouffees(46,lambda r,b: cen(min(P.dur,max(0,b)))+np.array([r.uniform(-.1,.1),r.uniform(-.1,.1),-.2]),lambda r,q,t: (r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(-.4,.2)),n,mat='fumeeb',seed=6,size=(.12,.20),grow=1.9,life=(.5,.9),t0=th,t1=P.dur,op=.85,up=.2,drag=.95)
    fx.braises(240,lambda r,t: (r.uniform(-1.4,1.4),r.uniform(0,2.6),r.uniform(.3,3.)),lambda r,q,t: (r.gauss(0,2.2),r.gauss(1.,2.),r.uniform(0,3.2)),n,seed=3,size=(.004,.013),t0=.16); q=lambda t: ease(t,.02,.30)*(1-.65*ease(t,th+.1,P.dur)); froid(P,((lambda t: 190*q(t),'#ff9238',(-1.4,-.8,2.4),.5),(lambda t: 160*q(t),'#ff8a2a',(1.8,.2,1.6),.5),(30,'#a9c2ff',(-1.6,-2.2,3.1),.35),(80,'#7f9ef0',(1.5,3.6,4.0),.4)))
    P.gf=lambda t: dict(bl=.05,th=1.5,flash=((1.,.80,.5),.6*max(0,1-abs(t-th)/.06))); return P
# ------------------------------------------------------------------ s44 : vers la lune
def s44(X):
    P=nuit(X,'noir',0,seed=2,pl=dict(flames=False,lit=.0,candle=False)); n=P.n; lune_mat(); c0=np.array([.25,-3.6,.95]); d=np.array([.04,1.,.60]); d/=np.linalg.norm(d); Lm=c0+d*170; lune(Lm,25,c0); s=Char('souf',souffleur); lanterne(P,s,1.,e=60.); T_=P.dur-.22; ex=np.cross(d,[0,0,1.]); ex/=np.linalg.norm(ex); ey=np.cross(ex,d)
    def X_(t): u=min(1,max(0,t/T_)); D_=lerp(9.,165,u**2.2); a=2*math.pi*2.1*u**.8; R=.26*(1-u)**1.1; return c0+(d+ex*(R*math.sin(a)*1.0-.10*(1-u))+ey*(R*.9*math.sin(2*a+.6)*.8-.16*(1-u)))*D_
    Ps=[]; 
    for i,t in enumerate(P.t): q=X_(t); f=1+.0*t; Ps.append(pose(x=q[0],y=q[1],z=q[2]-1.4,yaw=900*t,pitch=70*math.sin(t*9),roll=80*math.cos(t*7),sR=140+30*math.sin(t*20),oR=40,sL=140-30*math.sin(t*20),oL=40,eR=30,eL=30))
    s.bake(Ps); s.face(mouth='o',mo=1.,openL=1.2,openR=1.2,shock=.8); [bl.A.hide(o,[1. if t<=T_ else 0. for t in P.t]) for o in s.ob.values() if o.type=='MESH']
    r=random.Random(4)
    for k in range(64):                                                           # traînée : bouffées posées sur sa route, grossies avec la distance
        b=T_*(k/64)**.85; q=X_(b); D_=np.linalg.norm(q-c0); s0=.0125*D_**.86*r.uniform(.8,1.2); g=bouffee_m(k%5); g.mats=['fumeeb']; o=bl.obj('tr%d'%k,bl.mesh('tr_%d'%(k%5),g)); o.visible_shadow=False; dq=np.array([r.uniform(-1,1),0,r.uniform(-1,1)])*.004*D_
        bl.A.mats(o,[T(*(q+dq*max(0,t-b)*3))@S(max(1e-3,s0*(.5+1.5*min(1,max(0,t-b)*2.2)))) for t in P.t]); bl.A.prop(o,'op',[(.95*min(1,(t-b)*14)*max(0,1-(t-b)/1.5)) if t>=b else 0. for t in P.t]); bl.A.hide(o,[1. if t>=b else 0. for t in P.t])
    M('eclat','#fff6d8',rough=1.,emi='#fff2c0',emi_k=9.,hz=False); st=bl.obj('ting',bl.mesh('ting',join([lock((0,0,0),(0,0,.10*q),(0,0,.24*q),.020*q,'eclat',6,4,.5).ry(a) for a,q in ((0,1),(90,1),(180,1),(270,1),(45,.5),(135,.5),(225,.5),(315,.5))]))); bl.A.mats(st,[T(*(c0+d*140+ex*2-ey*3))@RY(90*t)@S(max(1e-3,46*math.sin(math.pi*min(1,max(0,(t-T_)/.22))))) for t in P.t])
    c=plume_allume(P,.55,.115,24.); Pc=suite(c,n,[(0,pose(x=-.62,y=-.4,yaw=176,nx=-10,sR=6,oR=12,eR=24,sL=6,oL=12,eL=24)),(.2,pose(x=-.62,y=-.4,yaw=180,nx=-26,tx=-5,sR=10,oR=16,eR=34,sL=10,oL=16,eL=34),.5,'ez')],seed=3); anime(c,Pc); yv=Char('yvon',yvon); head_candle(yv,None,False,seed=5); yv.waxed(1.15); H=(-.40,-.56,.48); py=pose(x=.78,y=.25,yaw=174,ikR=H,sL=16,oL=22,eL=28,nz=8,nx=-12); yv.bake([py]*n); fx.follow_candle(yv,[yv.world(py)]*n)
    po=bl.obj('poele',bl.mesh('poele',ville.poele())); w=yv.world(py); po.matrix_local=bl.MX(T(*(w['handR']@np.array([0,-.02,-.10,1]))[:3])@RZ(158+180)@RX(6)@RZ(180)@T(0,-.74,-.07)); froid(P,((60,'#8fb0ff',(1.6,2.4,3.4),.5),(12,'#a9c2ff',(-1.4,-2.6,2.0),.4)))
    P.camk([(0,c0,c0+d*10+[-.2,0,-1.7],58,-6),(P.dur-.30,c0+[.05,.25,.05],c0+d*10+[0,0,-.9],54,3),(P.dur,c0+[.05,.35,.05],c0+d*10+[0,0,-.6],50,2)],foc=(0,30,10),fs=6.,secousses=((.0,.8,.4),),hand=.6); return P

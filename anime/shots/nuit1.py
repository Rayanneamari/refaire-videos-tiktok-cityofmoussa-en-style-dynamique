"""Fin de la partie 1, reprise au niveau du duel : l'arrivée du Souffleur, la ville qui s'éteint, le couloir, les deux « bonne nuit », la bougie sans mèche, le choc dans le noir."""
from combat1 import *
from acte2 import nuit,le_souffleur,en_cire,fige,flamme_off,HABN
vs=lambda base=None,voix=None,cles=(): visage({**dict(openL=0.,openR=0.,mouth='line',sm=.35,mw=.11),**(base or {})},voix,(),cles)
def pavillon(P,Ws,h,ax=(.06,-.10,1),co=(.2,1,0),off=(0,-.03,-.10)): return tient(P,Ws,h,'R',ax,co,off)
def rafale(P,n,x=(-3,3),y=(18,27),z=(.05,1.5),v=(0,-9,0),seed=4,size=(.05,.10),life=(1.,1.7),dv=(.8,2.2,.35)):
    feuilles(n,lambda r,t: (r.uniform(*x),r.uniform(*y),r.uniform(*z)),lambda r,q,t: tuple(v[k]+r.uniform(-dv[k],dv[k]) for k in range(3)),P.n,seed=seed,size=size,t0=-.6,t1=P.dur,life=life)
def fumerolle(P,pos,t0,seed=0,n=9,size=(.03,.06)):
    """la mèche fume quand la flamme vient de partir"""
    M('fumeeb',_pr.fumee_mat,teinte='#cfd6ea',a=.45) if 'fumeeb' not in mats.DEF else None; bouffees(n,lambda r,t: tuple(np.asarray(pos,float)+[r.uniform(-.01,.01),r.uniform(-.01,.01),.02]),lambda r,q,t: (r.uniform(-.10,.16),r.uniform(-.06,.06),r.uniform(.25,.55)),P.n,mat='fumeeb',seed=seed,size=size,grow=2.6,life=(.5,1.),t0=t0,t1=t0+.45,op=.8,drag=.97)
def heros_cire(P,qui=('costaud','mamie'),pc=(2.0,2.7,-150),pm=(-2.0,2.9,150),f=1):
    """les deux perdants, changés en statues dans leur dernier geste"""
    L=[]
    for nm in qui:
        c=Char('st_'+nm,costaud if nm=='costaud' else mamie); head_candle(c,None,False,seed=4); q=dict(pose(sR=112,oR=4,eR=4,sL=-34,oL=34,eL=70,tx=20,nx=-8,gR=34,kR=30,gL=-26,kL=20) if nm=='costaud' else pose(sR=150,oR=24,eR=16,sL=28,oL=26,eL=46,nx=-6,tx=-4,gR=8,gL=-8)); a=pc if nm=='costaud' else pm; q['x'],q['y'],q['yaw']=a; c.bake([q]*P.n); fx.follow_candle(c,[c.world(q)]); c.face(mouth='open',mo=.9,mw=.28,ba=14,openL=1.05,openR=1.05); en_cire(P,c,-2.,.5); L.append(c)
    return L
# ------------------------------------------------------------------ s22 : au bout de la rue, devant la lune
def s22(X):
    cm=np.array([.30,16.4,.36]); d=nv([-.012,1.,.192]); P=arene(X,vive=True,Re=52.,pl=dict(rings=2),mp=tuple(cm+d*170),mr=20.5,cam=tuple(cm),w=dict(hz=dict(dens=.011,start=6,top=17,max=.60,col='#1c2f70',sun='#7f9fe6'))); n=P.n; [setattr(o,'hide_render',True) for o in (P.D.gb,P.D.gf)]; tb=X.w('v01'); s,h=souf_calme(P,.35,26.)
    y=lambda t: 29.4-3.4*ease(t,0,tb+.05); A=pose(sR=12,oR=10,eR=64,sL=8,oL=10,eL=14,tx=4); B=pose(sR=12,oR=10,eR=64,sL=128,oL=26,eL=96,tx=5,nx=6); C=pose(sR=12,oR=10,eR=64,sL=70,oL=34,eL=60,tx=26,nx=14,tz=4)
    Ps=suite(s,n,[(0,A),(tb-.22,B,.24,'ez'),(tb+.06,C,.34,'ez')],seed=1,vie=.8); lev=lambda t: ease(t,tb-.02,tb+.18)
    for i,p in enumerate(Ps): t=P.t[i]; u=1-ease(t,tb-.12,tb+.06); p['y']=y(t); p['z']=.035*abs(math.sin(t*6.6))*u; g=22*math.sin(t*6.6)*u; p['gL']=g; p['gR']=-g; p['kL']=max(0,-g)*1.2; p['kR']=max(0,g)*1.2; p['ty']=p.get('ty',0)+2.*math.sin(t*6.6)*u; l=lev(t); p['j']={'hat':T(.10*l,-.10*l,.20*l)@RX(26*l)}
    Ws=anime(s,Ps,lambda t,q: np.array([9*math.sin(t*5+q[2]),-15-5*math.sin(t*7),6.]),etoffe=2.2); pavillon(P,Ws,h,(0,0,1),(-1,-.3,0)); P.face(s,vs({},Voix(X.mots('v01'))))
    contre(P,((620,'#a9c4ff',(-1.7,31.5,4.4),.5),(620,'#a9c4ff',(1.9,31.5,4.0),.5),(22,'#9db8ff',(1.6,22.6,2.4),.4),*[(46,'#ffb060',(sx*3.2,yy,2.3),.5) for yy in (20.5,25.) for sx in (-1,1)]))
    rafale(P,80,(-2.8,2.8),(19,28),(.05,1.6),(0,-11,.1),4,(.05,.11)); vols(P,9,lambda r,t: (r.uniform(-1.6,1.6),29,r.uniform(1,3)),lambda r,t,of: (r.uniform(-1.4,1.4),15.5,r.uniform(.6,2.)),-.2,P.dur-.4,(.7,1.2),seed=6,ez=.9,tour=.5,rt=.8,ech=(.8,1.),noms=('papier','linge','chapeau','feuille'))
    P.camk([(0,(1.1,9.2,.22),(.1,27,1.9),40,-9),(tb-.08,(.42,15.2,.32),(0,26.6,2.35),28,-2,'out'),(tb+.55,(.32,16.2,.36),(0,26.2,2.35),24,1,'ez'),(P.dur,(.30,16.6,.36),(0,26.1,2.30),22.5,1.5,'lin')],foc=lambda t: (0,y(t),2.2),fs=2.6,secousses=[(tb-.10,.7,.3)],hand=.6)
    finition(P,dict(exp=1.10,anamo=.05),rais=(lambda t: cm+d*170,.10,2.6,(.60,.74,1.)),traits=[(0.,tb-.10,.20,dict(c=(0,26.6,2.3),r0=.40,n=60,col=(.80,.88,1.)))]); return P
# ------------------------------------------------------------------ s23 : la ville s'éteint, rangée par rangée
def s23(X):
    r0=random.Random(3); pts=[]
    def z(r):
        for _ in range(80):
            x,y=(r.uniform(-9,9),r.uniform(-9,10)) if r.random()<.62 else (r.uniform(-2.7,2.7),r.uniform(11,46))
            if all(math.hypot(x-a,y-b)>1.0 for a,b in pts): break
        pts.append((x,y)); return x,y,r.uniform(-60,60)+180*(r.random()<.5)
    C0,Q0=(.6,-10.6,8.6),(0,17,5.2); P=arene(X,vive=True,Re=52.,mp=lune_en(C0,Q0,60,0,.80,.15,170),mr=17,cam=C0); D=P.D; foule(D,84,z,2); n=P.n; Yb=[90,50,38,28,19,11.5,5.,-.5,-5.5,-14]; dt=[.13,.12,.11,.10,.09,.08,.075,.07,.065]; k0=(P.dur-.24)/sum([.20]+dt); tt=[.14*k0]
    for d in [.20]+dt[1:]: tt.append(tt[-1]+d*k0)
    seuil=lambda t: Yb[0] if t<tt[0] else float(np.interp(t,[a+b for a in tt for b in (0,.045)],[v for a,b in zip(Yb,Yb[1:]+[-40]) for v in (a,b)]))
    tk=lambda y: next((a for a,b in zip(tt,Yb[1:]+[-40]) if y>b),99.)
    for k,(o,p,q) in enumerate(D.ft): t0=tk(p[1]); fx.flicker(o,n,T(*p)@S(q),seed=k,size=[max(0.,1+.7*math.exp(-((t-t0+.03)/.035)**2)-ease(t,t0,t0+.09)) for t in P.t])
    for k,(o,p,q) in enumerate(D.pf): t0=tk(p[1]); fx.flicker(o,n,T(*p)@S(q*1.5),seed=k,size=[max(0.,1-ease(t,t0,t0+.09)) for t in P.t])
    D.gf.hide_render=True; fx.flamme_heros('gf',n,9.4,2.15,None,T(.3,66,44.4),seed=2,speed=.55,size=[max(1e-3,1-ein(t,tt[0]-.05,tt[0]+.12,2)) for t in P.t]); eteint_monde(P,seuil,doux=2.5)
    G=[]
    for t in P.t:
        y=seuil(t)
        if t<tt[0] or y<-12: G.append(None); continue
        a=np.linspace(-1,1,60); w=17 if y<13 else 6.; G.append(join([fx.bande(np.stack([a*w,y+1.5*a*a+.6*np.sin(a*9+t*20+k),np.full(60,1.6+2.6*k)+.5*np.sin(a*7+k*2)],1),(0,.25,1.),2.6,'soufD',np.cos(a*1.5)**.8*(.85-.2*k),nw=5) for k in range(3)]))
    fx.par_image('front',G); fx.mat_time(('soufD','soufR'),n); ch=lambda yy: (lambda t: (1-ease(t,tk(yy),tk(yy)+.07)))
    contre(P,((lambda t: 3200*(seuil(t)>40),'#ffa24a',(0,60,40),3.),*[((lambda f,e: lambda t: e*f(t))(ch(yy),e),'#ffa552',(xx,yy,hz_),.8) for xx,yy,hz_,e in ((0,40,3.4,420),(0,30,3.4,420),(0,21,3.2,380),(-6,8.5,3.2,330),(6,8.5,3.2,330),(0,4,3.4,330),(-6,0,3.2,280),(6,0,3.2,280),(0,-4.6,3.2,240))],(420,'#6f92ea',(-9,2,13),2.),(150,'#86a6ff',(7,-8,8),1.5)))
    for o in bl.bpy.data.objects:                                                  # les grosses lumières d'ambiance ne se voient pas dans les flaques (seules les flammes s'y reflètent)
        if o.type=='LIGHT' and o.data.type!='SUN': o.visible_glossy=False
    fx.braises(150,lambda r,t: (r.uniform(-8,8),max(-9,min(45,seuil(max(0,t))))+r.uniform(-1,1),r.uniform(1.6,3.)),lambda r,q,t: (r.uniform(-1,1),r.uniform(-9,-4),r.uniform(.2,1.6)),n,seed=3,size=(.012,.035),life=(.2,.5))
    P.camk([(0,C0,Q0,60,-3),(P.dur-.12,(-.2,-12.6,7.8),(0,12,4.0),62,3,'lin'),(P.dur,(-.2,-12.7,7.8),(0,12,4.0),62,3)],fs=9.,hand=.5,secousses=tuple((a,.45+.09*k,.12) for k,a in enumerate(tt)),dof=False); finition(P,dict(exp=1.10)); return P
# ------------------------------------------------------------------ s24 : un Souffleur (du pied dans la flaque jusqu'au visage)
def s24(X):
    ts=X.w('c01'); P=arene(X,pl=dict(rings=2),mp=lune_en((.62,-2.15,.62),(.02,0,2.02),46,-7,.24,.24,170),mr=19); n=P.n; z=A2.zone_place(((0,0,4.2),),rmin=4.6); peuple(P,14,11,z); s,h=souf_calme(P,.75,34.); tp=.13
    A=pose(y=.30,yaw=12,sR=12,oR=10,eR=64,sL=-14,oL=12,eL=20,tx=4,gL=30,kL=26,nx=4); B=pose(y=.05,yaw=12,sR=12,oR=10,eR=64,sL=4,oL=12,eL=20,tx=9,nx=10,hz=-.05); C=pose(y=.0,yaw=10,sR=12,oR=10,eR=64,sL=18,oL=14,eL=40,tx=20,nx=16,nz=-8,ny=6,hz=-.05)
    Ps=suite(s,n,[(0,A),(tp-.10,B,.12,'in'),(tp+.12,C,.42,'ez')],seed=2,vie=.7); Ws=anime(s,Ps,lambda t,q: np.array([10+4*math.sin(t*6),-9.,8.]),etoffe=2.4); pavillon(P,Ws,h,(-.16,-.02,1),(1,-.2,0)); P.face(s,vs(dict(sm=.55,mw=.12),None,((ts+.30,dict(sm=.95,mw=.15)),)))
    vf=P.pts(Ws,'head',(0,-.2,.22)); pf=np.array([.12,-.18,.02]); etincelles(P,tp,tuple(pf),150,(0,-.1,1),1.15,(1.2,4.2),mat='goutte',r=.0055,seed=2,nom='go',long=.014,etale=.14); G=[]
    for t in P.t: k=(t-tp)/.55; G.append(join([fx.onde(.12+1.9*eout(k,0,1,2),.0,.12*(1-k)+.01,'soufR',(pf[0],pf[1],0),a=.8*(1-k)**.7),fx.onde(.05+1.2*eout(k,0,1,2),.0,.08*(1-k)+.01,'soufR',(pf[0],pf[1],0),a=.7*(1-k)**.7,seed=3)]) if 0<=k<1 else None)
    fx.par_image('ondeP',G); fx.mat_time(('soufR',),n); rafale(P,30,(-3.4,-1.6),(-1.8,1.6),(.4,3.4),(5,-1.2,0),6,(.04,.09),(.9,1.5),(1.2,.6,.5))
    contre(P,((210,'#6f95ff',(-2.4,2.6,3.6),.5),(170,'#7fa4ff',(2.2,2.2,3.0),.5),(34,'#a9c0ff',(-1.5,-2.0,2.9),.4),(15,'#ffae66',(1.3,-1.4,1.0),.3)))
    P.camk([(0,(.95,-1.75,.20),(.05,-.10,.36),50,-10),(tp+.02,(.92,-1.80,.20),(.05,-.10,.40),50,-9,'lin'),(tp+.34,(.66,-2.30,.62),lambda t: vf(t)+[.0,.04,.02],48,-8,'back'),(P.dur,(.56,-1.98,.78),lambda t: vf(t)+[.0,.04,.05],44,-5,'ez')],foc=lambda t: L3(pf,vf(t),ease(t,tp+.02,tp+.26)),fs=2.8,secousses=[(tp,1.4,.3),(ts+.02,.8,.3)],hand=.45)
    finition(P,dict(exp=1.12),chocs=[(tp,tuple(pf),.35,(.82,.90,1.))]); return P
# ------------------------------------------------------------------ s25 : comme on éteint un couloir
def s25(X):
    tc=X.w('c01','comme')-.05; tB=tc+.26; P=arene(X,pl=dict(rings=2),Re=24.,mp=lune_en((0,.2,1.),(0,6,2.0),56,0,.74,.13,170),mr=17); D=P.D; foule(D,0,None); n=P.n; r=random.Random(7); s,h=souf_calme(P,lambda t: .25+.75*ease(t,0,P.dur-.2),40.)
    y0,y1=7.3,4.2; ys=lambda t: lerp(y0,y1,min(1,t/tc)); front=lambda t: ys(t)-.1 if t<tB else y1-.1-ein(t,tB,P.dur-.12,1.35)*16.2; W=[]
    def quand(y): return next((t for t in np.arange(-.3,P.dur+.3,.004) if front(max(t,-.3) if t>0 else t)<=y),99.) if y<y0 else -.2
    for k in range(23):
        for c_ in (-1,1):
            y=8.8-.90*k+r.uniform(-.10,.10); x=c_*(1.22+r.uniform(-.06,.10)); m,top=D.hab[(k*5+(c_>0)*7)%len(D.hab)]; o=bl.obj('rang',m,M=T(x,y,0)@RZ(-c_*(90-r.uniform(12,34)))); q=(x,y,top+.12); bl.obj('cbr',D.cb[k%4],M=T(*q)); t0=quand(y)+(c_>0)*(.06 if y>y1 else .012); cire_fixe(P,o,t0+.05,.28); f=bl.obj('fr',D.fm); p=(x,y,top+.432); fx.flicker(f,n,T(*p)@S(1.5),seed=k*2+(c_>0),size=[max(0.,1+.5*math.exp(-((t-t0+.03)/.03)**2)-ease(t,t0,t0+.05)) for t in P.t]); W.append((p,t0))
    A=pose(sR=12,oR=10,eR=64,sL=8,oL=12,eL=18,tx=4); B=pose(sR=12,oR=10,eR=64,sL=-14,oL=24,eL=40,tx=-9,nx=-8,hz=.02); C=pose(sR=12,oR=10,eR=64,sL=-30,oL=34,eL=50,tx=22,nx=6,hz=-.04); Ps=suite(s,n,[(0,A),(tc-.02,B,.24,'ez'),(tB-.05,C,.10,'in')],seed=3)
    for i,p in enumerate(Ps): t=P.t[i]; u=1-ease(t,tc-.12,tc+.05); p['y']=ys(t); p['z']=.02*abs(math.sin(t*7.5))*u; p['nz']+=20*math.sin(t*6.2+1.)*u; p['ty']+=1.6*math.sin(t*7.5)*u; g=20*math.sin(t*7.5)*u; p['gL'],p['gR']=g,-g; p['kL'],p['kR']=max(0,-g)*1.2,max(0,g)*1.2
    Ws=anime(s,Ps,lambda t,q: np.array([3*math.sin(t*5+q[2]),6-26*ease(t,tB,tB+.1),4.]),etoffe=2.); pavillon(P,Ws,h,(-.12,.0,1),(1,-.2,0)); P.face(s,vs(dict(mouth='o',mo=.40,mw=.12),None,((tc,dict(mouth='o',mo=.75,mw=.15)),(tB-.02,dict(mouth='o',mo=.45,mw=.10)))))
    lt=P.pts(Ws,'lant',(0,0,.45),0); fin=0
    for k,(p,t0) in enumerate(W):
        if -.2<t0<P.dur: comete(P,np.array(p),lt,max(0,t0),max(0,t0)+(.40 if t0<tB else .34+.030*max(0,y1-p[1])),1.15,.55 if t0<tB else .9,cote=(0,.2,1.),ph=k)
    G=[]
    for i,t in enumerate(P.t):
        h_=(Ws[i]['head']@np.array([0,-.22,.14,1]))[:3]; g=[]
        for k,(p,t0) in enumerate(W):
            u=(t-t0+.14)/.34
            if 0<u<1 and t0<tB: a=np.linspace(0,1,24); q=np.asarray(p); P_=h_+(q-h_)*a[:,None]+np.stack([0*a,0*a,.12*np.sin(a*3.1)],1); w=np.exp(-((a-u*1.25)/.28)**2); g+=[fx.bande(P_,(0,.25,1.),.10+.22*a,'soufR',w*np.minimum(1,(1-a)*6),nw=5),fx.bande(P_+[0,.03,-.05],(0,1.,.3),.08+.18*a,'soufD',w*np.minimum(1,(1-a)*6),nw=5)]
        if t>=tB-.02:                                                            # le souffle dévale le couloir : grands anneaux et rubans
            yf=front(t); al=1-ease(t,P.dur-.25,P.dur)
            for j in range(4):
                th=np.linspace(0,2*math.pi,60); R_=.75+.16*j; yy=yf+.9*j+.10*np.sin(th*3+t*25+j); g.append(fx.bande(np.stack([R_*np.cos(th),yy,1.55+R_*np.sin(th)*.95],1),(0,1,0),.42-.05*j,'soufR' if j%2==0 else 'soufD',np.full(60,(.95-.2*j)*al),nw=5))
            for j in range(6):
                a=np.linspace(0,1,40); ph=j*1.05+t*9; L_=h_[1]-yf; w=np.sin(math.pi*a)**.5; g.append(fx.bande(np.stack([(.12+.62*a)*np.cos(ph+a*5),h_[1]-L_*a,h_[2]-(h_[2]-1.55)*a+(.10+.55*a)*np.sin(ph+a*5)],1),(0,.2,1.),.10+.16*a,'soufR',w*.8*al,nw=5))
        G.append(join(g) if g else None)
    fx.par_image('pf',G); fx.mat_time(('soufR','soufD'),n); vis=lambda yy: (lambda t: 1-ease(t,quand(yy),quand(yy)+.07)); LY=[(yy,vis(yy)) for yy in (3.4,1.,-1.4,-3.8,-6.2,-8.6)]
    contre(P,(*[((lambda f: lambda t: 46*f(t))(f),'#ffa552',(0,yy,2.9),.7) for yy,f in LY],(lambda t: 60,'#7f9ff5',lambda t: (.3,ys(t)+2.4,3.6),.6),(lambda t: 24*(1-.6*ease(t,tB,tB+.3)),'#c9d8ff',lambda t: (-.7,ys(t)-1.8,2.9),.3),(120,'#6f92ea',(0,-6,7.),1.2)))
    poussiere(P,16,lambda r,t: (r.uniform(-.8,.8),front(t),r.uniform(.1,.4)),lambda r,q,t: (r.uniform(-.6,.6),r.uniform(-7,-3),r.uniform(.2,.8)),tB,P.dur-.2,(.2,.4),(.4,.8),seed=4,op=.5); etincelles(P,tB+.02,(0,y1-.6,1.6),60,(0,-1,.1),.5,(4,14),mat='goutte',r=.004,seed=2,nom='go',long=.012)
    vf=P.pts(Ws,'head',(0,-.2,.2)); P.camk([(0,(.45,3.2,.55),lambda t: (0,ys(t),1.80),56,-6),(tc*.55,lambda t: (-.32,ys(t)-3.7,.70),lambda t: (0,ys(t),1.90),55,3,'lin'),(tB-.04,(-.10,1.15,1.05),lambda t: vf(t)+[0,0,-.02],50,0,'ez'),(tB+.22,(0,-1.4,1.05),(0,4,1.75),58,-2,'in'),(P.dur-.14,(0,-10.6,1.30),(0,3,1.72),62,2,'lin'),(P.dur,(0,-10.9,1.30),(0,3,1.72),62,2,'lin')],foc=lambda t: vf(t) if t<tB+.1 else np.array([0,front(t),1.6]),fs=3.4,secousses=[(tB,1.6,.4),(P.dur-.14,1.4,.3)],hand=.45)
    finition(P,dict(exp=1.10),rads=[(tB,P.dur-.10,.03)]); return P
# ------------------------------------------------------------------ s26 : bonne nuit (il durcit en plein coup de poing)
def s26(X):
    tb=X.w('v02'); te=tb+.16; tz=te+.34; P=arene(X,pl=dict(rings=2),mp=lune_en((.40,-2.7,1.18),(.05,0,1.53),46,3,.62,.13,170),mr=17); n=P.n; peuple(P,16,13,A2.zone_place(((0,0,4.0),),rmin=4.2)); s,h=souf_calme(P,lambda t: .80+.10*ease(t,te+.34,te+.44),28.)
    A=pose(x=-.80,y=.10,yaw=60,sR=12,oR=10,eR=64,sL=2,oL=12,eL=20,tx=4,nx=6,nz=-6); B=pose(x=-.78,y=.10,yaw=58,sR=14,oR=12,eR=58,sL=-26,oL=16,eL=34,tx=33,nx=-6,nz=-8,hz=-.36); C=pose(x=-.80,y=.10,yaw=54,sR=14,oR=12,eR=58,sL=-22,oL=16,eL=30,tx=30,nx=0,nz=-8,ny=6,hz=-.33)
    Ps=suite(s,n,[(0,A),(tb-.18,B,.24,'ez'),(tz+.10,C,.35,'ez')],seed=1,vie=.5); Ws=anime(s,Ps,lambda t,q: np.array([-9*math.exp(-((t-te)/.12)**2)-2,1,3.]),etoffe=1.6); pavillon(P,Ws,h,(-.18,.12,1),(-1,-.2,0)); P.face(s,vs(dict(mouth='line',sm=.45,mw=.11),Voix(X.mots('v02')[:2]),((tz+.08,dict(sm=.85,mw=.14)),)))
    nez=(Ws[int(min(n-1,round((tz)*FPS)))]['head']@np.array([.02,-.245,.13,1.]))[:3]; c=Char('cost',costaud); head_candle(c,None,True,seed=4); yw=-74
    K0=pose(x=1.28,y=.04,yaw=yw,tx=40,tz=-30,sR=-40,oR=34,eR=112,sL=50,oL=20,eL=70,nx=-30,nz=44,hz=-.26,gR=-20,kR=50,gL=44,kL=60); K1=pose(x=.86,y=.02,yaw=yw,tx=18,tz=6,sR=30,oR=16,eR=104,sL=0,oL=30,eL=90,nx=-16,nz=30,hz=-.10,gR=20,kR=40,gL=-10,kL=40); K2=pose(x=.62,y=.0,yaw=yw,z=.02,tx=8,tz=24,sR=104,oR=4,eR=4,sL=-40,oL=34,eL=80,nx=-12,nz=18,gR=26,kR=18,gL=-28,kL=10,fL=26)
    cap=nv([math.sin(math.radians(yw)),-math.cos(math.radians(yw)),0]); cible=nez-cap*.185+np.array([0,-.06,-.01]); W2=c.world(K2); K2['ikR']=(np.linalg.inv(W2['torso'])@np.append(cible,1))[:3]; K2['elR']=(-.5,.2,-.8); iz=int(min(n-1,round(tz*FPS)))
    Pc=suite(c,n,[(0,K0),(.0,K1,te,'in'),(te,K2,tz-te,'out')],seed=2,vie=.0); au_sol(c,Pc); fige(P,Pc,tz); Wc=anime(c,Pc,soft_=()); po=(Wc[iz]['handR']@np.array([0,0,-.10,1.]))[:3]; print('   poing-nez : écart %s'%np.round(po-nez,3),flush=True)
    P.face(c,visage(dict(mouth='open',mo=1.,mw=.30,ba=20,brow=-.05,openL=1.05,openR=1.05,sm=0,irisc='#2a1a10',gx=-.55),None,(),((te+.08,dict(ba=-10,brow=.05,openL=1.2,openR=1.2,gx=-.7)),))); flamme_off(P,c,te,.08); en_cire(P,c,te+.02,tz-te+.06); hd=(c.Mb[int(te*FPS)]@np.array([0,0,.32,1]))[:3]
    mo=P.pts(Ws,'head',(0,-.22,.13),0); souffle_jet(P,mo,lambda t: hd+(hd-mo(t))*.35,te-.13,te+.14,.02,.30,7,.15,seed=3); lt=P.pts(Ws,'lant',(0,0,.45),0); comete(P,hd,lt,te+.02,te+.42,1.3,.55,lum=22); fumerolle(P,(c.Mb[iz]@np.array([0,0,.31,1]))[:3],te+.20,3)
    etincelles(P,tz,tuple(nez-cap*.10),36,tuple(cap*-1.),1.1,(.6,2.4),mat='goutte',r=.0035,seed=5,nom='cr',long=.004); fx.mat_time(('soufR','soufD'),n)
    contre(P,((200,'#6f95ff',(-2.8,2.6,3.6),.5),(190,'#7fa4ff',(2.6,2.4,3.4),.5),(52,'#a9c2ff',(-.2,-2.5,2.9),.4),(26,'#ffcf9c',(1.7,-1.9,1.5),.35),(lambda t: 34*(1-ease(t,te,te+.10)),'#ffae5c',(.95,-.9,2.3),.2)))
    P.camk([(0,(1.30,-4.3,.55),(.18,0,1.42),55,8),(te-.02,(.75,-3.7,.80),(.08,0,1.46),52,-4,'ez'),(tz,(.42,-3.35,1.08),(.05,0,1.49),50,4,'out'),(P.dur,(.32,-3.02,1.18),(.03,0,1.52),49,1,'lin')],foc=lambda t: L3((.2,-.1,1.7),nez,ease(t,te,tz)),fs=3.,secousses=[(tz,2.2,.4)],hand=.4,trem=.15)
    finition(P,dict(exp=1.10),chocs=[(tz,tuple(nez-cap*.08),.22,(.85,.92,1.))],traits=[(0.,te,.22,dict(c=(.5,.5),r0=.34,n=60,mode='par',ang=8.,col=(1.,.90,.74)))]); return P
# ------------------------------------------------------------------ s27 : bonne nuit, madame
def s27(X):
    tb=X.w('v02','Bonne',0.,1); tm=X.w('v02','madame'); te=tb+.36; P=arene(X,pl=dict(rings=2),mp=lune_en((.0,-2.9,1.2),(.12,0,1.5),48,0,.78,.16,170),mr=16); n=P.n; peuple(P,16,17,A2.zone_place(((0,0,3.8),),rmin=4.0)); s,h=souf_calme(P,lambda t: .90+.08*ease(t,te+.34,te+.44),28.)
    m=Char('mamie',mamie); head_candle(m,None,True,seed=6); A=pose(x=.40,yaw=4,sL=30,oL=20,eL=110,sR=-14,oR=18,eR=50,nx=16,nz=-8,tx=8); B=pose(x=.40,yaw=4,sL=154,oL=18,eL=14,sR=-10,oR=20,eR=44,nx=-8,nz=-10,tx=-5,tz=6); B2=pose(x=.40,yaw=4,sL=150,oL=16,eL=22,sR=-8,oR=18,eR=48,nx=-12,nz=-14,ny=-8,tx=-3,tz=5)
    Pm=suite(m,n,[(0,A),(.02,B,.16,'back'),(tb+.10,B2,.22,'ez')],seed=3); fige(P,Pm,te+.16); Wm=anime(m,Pm,soft_=()); P.face(m,visage(dict(mouth='teeth',mo=.7,mw=.24,ba=16,brow=-.04,sm=.2,gx=.4,gy=.5),None,(),((tb+.08,dict(mouth='wavy',mw=.16,ba=-12,brow=.06,openL=1.15,openR=1.15,gx=.5,gy=.6)),(te-.06,dict(gx=-.75,gy=.30,mouth='o',mo=.5,mw=.12))))); flamme_off(P,m,te,.08); en_cire(P,m,te+.04,.36)
    Q0=pose(x=-1.10,y=.62,yaw=58,sR=12,oR=10,eR=62,sL=10,oL=12,eL=20,tx=6,nx=4); Q1=pose(x=-.70,y=.30,yaw=50,sR=14,oR=12,eR=58,sL=126,oL=24,eL=100,tx=30,nx=2,nz=-4,hz=-.34); Q2=pose(x=-.70,y=.30,yaw=50,sR=14,oR=12,eR=58,sL=-20,oL=30,eL=70,tx=36,nx=-4,nz=-4,hz=-.44); Q3=pose(x=-.74,y=.32,yaw=46,sR=14,oR=12,eR=60,sL=-20,oL=28,eL=80,tx=32,nx=8,nz=-8,ny=5,hz=-.40)
    Ps=suite(s,n,[(0,Q0),(.02,Q1,tb+.02,'ez'),(tb+.08,Q2,.22,'ez'),(tm-.02,Q3,.3,'ez')],seed=2,vie=.6); lev=lambda t: ease(t,tb-.02,tb+.18)
    for i,p in enumerate(Ps): l=lev(P.t[i]); p['j']={'hat':T(-.10*l,.06*l,.15*l)@RX(-12*l)@RY(-26*l)}
    Ws=anime(s,Ps,etoffe=1.4); pavillon(P,Ws,h,(-.30,.45,1),(1,-.2,0)); P.face(s,vs(dict(sm=.45,mw=.12),Voix(X.mots('v02')[2:]),((tm+.35,dict(sm=.95,mw=.15)),)))
    hv=P.pts(Wm,'handL',(0,0,-.12),0); G=[]; vis=[]
    for i,t in enumerate(P.t):                                                    # il ne reste qu'une étincelle : pzzt
        k=i//2; on=(t<tb+.12 and (k*5)%4!=1) or (tb+.12<=t<te and k%4==0); f=(1. if t<tb-.02 else .45)
        G.append(join([eclair(hv(t),hv(t)+np.array([.22*math.cos(k*2.1+q*2.2),-.10,.20*math.sin(k*1.7+q*2)+.10])*f,seed=k*9+q,amp=.22,n=4,r=.0065*f+.001,br=1) for q in range(3)]) if on else None); vis.append(f if on else 0.)
    fx.par_image('ecl',G); lum_foudre(P,[hv(t)+[0,-.2,.05] for t in P.t],vis,'lf_p',26.,r=.05); etincelles(P,te-.02,tuple(hv(te)),14,(0,0,-1),.7,(.2,1.),mat='etincB',seed=4,nom='pz')
    hd=(m.Mb[int(te*FPS)]@np.array([0,0,.32,1]))[:3]; mo=P.pts(Ws,'head',(0,-.22,.13),0); souffle_jet(P,mo,lambda t: hd+(hd-mo(t))*.4,te-.12,te+.10,.02,.20,6,.12,seed=3); lt=P.pts(Ws,'lant',(0,0,.45),0); comete(P,hd,lt,te+.02,te+.40,1.2,.45,lum=16); fumerolle(P,(m.Mb[min(n-1,int((te+.2)*FPS))]@np.array([0,0,.31,1]))[:3],te+.18,5); fx.mat_time(('soufR','soufD'),n)
    contre(P,((190,'#6f95ff',(-2.6,2.6,3.4),.5),(170,'#7fa4ff',(2.4,2.2,3.0),.5),(38,'#a9c2ff',(-.9,-2.3,2.7),.4),(13,'#ffb98a',(1.2,-1.7,1.2),.3)))
    P.camk([(0,(.95,-3.9,.80),(.30,0,1.30),50,6),(tb,(.45,-3.2,1.05),(.10,0,1.44),48,1,'out'),(te,(.30,-2.85,1.18),(.06,0,1.48),46,-1,'lin'),(tm-.02,(.24,-2.75,1.20),(.06,0,1.50),46,-1,'lin'),(tm+.14,(.16,-2.45,1.28),(.11,0,1.55),45,-4,'back'),(P.dur,(.14,-2.32,1.30),(.11,0,1.55),44,-4,'lin')],foc=lambda t: (.1,-.1,1.4),fs=3.,secousses=[(te,.6,.25)],hand=.4); finition(P,dict(exp=1.10)); return P
# ------------------------------------------------------------------ s28 : elle est déjà éteinte, monsieur
def s28(X):
    tl=X.w('c02'); ts=.46; tf=ts+.46; P=arene(X,pl=dict(rings=2),mp=lune_en((.06,-3.5,1.35),(.06,0,1.72),47,1,.27,.14,170),mr=16); n=P.n; peuple(P,16,19,A2.zone_place(((0,0,4.2),(2.,2.7,1.2),(-2.,2.9,1.2)),rmin=4.4)); heros_cire(P,pc=(1.55,3.0,-60),pm=(-1.65,3.1,30)); s,h=le_souffleur(P,1.,perche=False,joues=True,e=30.)[0],bl.obj('hampe',bl.mesh('halle_tout',hallebarde()))
    c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058); W_=lambda t: ease(t,ts,ts+.06)*(1-ease(t,tf-.05,tf+.10))
    A=pose(x=-.46,yaw=30,sR=4,oR=10,eR=18,sL=4,oL=10,eL=18,nz=8,nx=-14,tx=-2); B=pose(x=-.46,yaw=30,sR=-30,oR=22,eR=30,sL=-34,oL=22,eL=30,nz=-4,nx=2,tx=22,ty=-3,gR=-22,kR=10,gL=20,kL=26,hz=-.07); B2=pose(x=-.46,yaw=30,sR=4,oR=10,eR=18,sL=4,oL=10,eL=18,nz=4,nx=-10,tx=-1); C1=pose(x=-.46,yaw=22,sR=4,oR=10,eR=18,sL=4,oL=10,eL=18,nz=16,nx=-13,ny=3,tx=0)
    Pc=suite(c,n,[(0,A),(ts-.02,B,.12,'out'),(tf+.02,B2,.30,'back'),(tl-.12,C1,.25,'ez')],seed=3,vie=.35)
    for i,p in enumerate(Pc): t=P.t[i]; w=W_(t); p['x']-=.16*ease(t,ts,tf)*(1-0*t); p['nz']+=1.4*w*math.sin(t*70); p['tx']+=1.2*w*math.sin(t*55)
    au_sol(c,Pc); Wc=anime(c,Pc,wind=lambda t,q: np.array([-34*W_(t)+1.2*(t<ts),7*W_(t)+1.,10*W_(t)*math.sin(t*22+q[2]*9)+.5-46*ease(t,tf-.04,tf+.06)])); Mb=[]
    for i,t in enumerate(P.t): a=-58*W_(t)*(1+.12*math.sin(t*50))+17*math.exp(-4.2*max(0,t-tf-.05))*math.sin(19*(t-tf-.05))*(t>tf+.05); Mb.append(c.Mb[i]@RY(a))
    bl.A.mats(c.ex['boug'],Mb)
    P.face(c,visage(dict(gx=.5,gy=.5,mouth='line',mw=.11,sm=0,brow=.03),Voix(X.mots('c02')),clig=(tf+.24,tf+.50,tl+.9),cles=((ts-.02,dict(openL=.0,openR=.0,mouth='wavy',mw=.18)),(tf+.02,dict(openL=1.,openR=1.,mouth='line',mw=.11,gx=.35,gy=.55)),(tl-.12,dict(gx=.42,gy=.62,lid=.42,openL=.86,openR=.86,ba=3)))))
    H0=dict(sR=12,oR=10,eR=62); D0=pose(x=.66,y=.12,yaw=-36,**H0,sL=8,oL=9,eL=12,tx=10,nx=0); D1=pose(x=.70,y=.12,yaw=-36,**H0,sL=-14,oL=16,eL=44,tx=-8,nx=-12); D2=pose(x=.56,y=.08,yaw=-40,sR=-36,oR=12,eR=44,sL=-30,oL=26,eL=44,tx=27,nx=8,hz=-.16); D3=pose(x=.64,y=.12,yaw=-36,**H0,sL=8,oL=9,eL=12,tx=9,nx=4,nz=5,ny=9)
    Ps=suite(s,n,[(0,D0),(.08,D1,.26,'ez'),(ts-.05,D2,.10,'in'),(tf+.18,D3,.45,'ez')],seed=5,vie=.6)
    for i,p in enumerate(Ps): t=P.t[i]; k=ease(t,.06,ts-.06)*(1-.75*ease(t,ts,tf))*(1-ease(t,tf+.05,tf+.3)); p['j']={'joue'+d: S(max(.2,1.18*k+.02*math.sin(t*60)*W_(t))) for d in 'RL'}
    Ws=anime(s,Ps); pavillon(P,Ws,h,lambda t: L3((.14,.16,1),(.06,.24,1),ease(t,ts-.12,ts+.02)*(1-ease(t,tf+.12,tf+.45))),(1,-.3,0)); P.face(s,vs(dict(mouth='o',mo=.35,mw=.12),None,((ts-.05,dict(mo=.6,mw=.10)),(tf+.10,dict(mouth='line',mw=.10,sm=-.1,brow=.12)),(tf+.55,dict(brow=.16)))))
    mo=P.pts(Ws,'head',(0,-.23,.13),0); cb=P.pts(c.Mb,None,(0,0,.22),0); souffle_jet(P,mo,lambda t: cb(t)+(cb(t)-mo(t))*2.6,ts,tf-.10,.02,.62,10,.20,seed=2,vit=3.4); souffle_jet(P,mo,lambda t: cb(t)+(cb(t)-mo(t))*2.2+[0,.1,-.5],ts+.02,tf-.12,.02,.50,6,.26,seed=8,vit=2.6,nom='sk'); fx.mat_time(('soufR','soufD'),n)
    rafale(P,46,(-.9,.6),(-.8,1.6),(.1,2.0),(-9.,.6,.4),6,(.04,.09),(.5,.8),(2.5,1.2,1.2)) if False else feuilles(60,lambda r,t: (r.uniform(-.6,.9),r.uniform(-.9,1.8),r.uniform(.05,2.1)),lambda r,q,t: (r.uniform(-11,-6),r.uniform(-1.4,1.4),r.uniform(-.4,2.)),n,seed=6,size=(.04,.10),t0=ts,t1=tf-.10,life=(.5,.9))
    etincelles(P,ts+.03,(-.2,-.15,.05),90,(-1,0,.35),.7,(3,9),mat='goutte',r=.005,seed=2,nom='g1',long=.014,etale=.5); etincelles(P,ts+.18,(-.5,-.1,.05),70,(-1,0,.4),.7,(3,8),mat='goutte',r=.005,seed=5,nom='g2',long=.014,etale=.5); vols(P,7,lambda r,t: (r.uniform(.6,1.4),r.uniform(.4,1.8),r.uniform(.6,2.4)),lambda r,t,of: (-5.5,r.uniform(0,2.4),r.uniform(1.,3.2)),ts,tf-.15,(.45,.7),seed=6,ez=.8,tour=.6,rt=.8,ech=(.9,1.1),noms=('papier','chapeau','linge'))
    vc_=P.pts(Wc,'head',(0,-.2,.26)); contre(P,((200,'#6f95ff',(-2.4,2.4,3.4),.5),(190,'#7fa4ff',(2.4,2.4,3.4),.5),(42,'#a9c2ff',(-1.5,-2.2,2.7),.4),(17,'#ffb070',(.7,-1.6,1.35),.3)))
    P.camk([(0,(.16,-4.1,1.20),(.08,0,1.72),47,4),(ts,(.10,-3.55,1.30),(.05,0,1.76),46,2,'lin'),(ts+.10,(.16,-3.95,1.24),(-.02,0,1.74),50,-4,'out'),(tf,(.12,-3.75,1.28),(-.02,0,1.74),50,-3,'lin'),(tf+.22,(.05,-3.45,1.38),(.04,0,1.76),46,0,'ez'),(tl-.14,(.04,-3.35,1.40),(.04,0,1.76),45,0,'lin'),(tl+.02,lambda t: vc_(t)+[.32,-1.75,.06],lambda t: vc_(t)+[.06,0,.14],42,-3,'back'),(P.dur,lambda t: vc_(t)+[.26,-1.45,.05],lambda t: vc_(t)+[.03,0,.12],39,-1.5,'lin')],foc=lambda t: vc_(t),fs=2.8,secousses=[(ts,2.6,.5),(ts+.22,1.4,.3)],hand=.35)
    finition(P,dict(exp=1.10),traits=[(ts,tf-.04,.26,dict(c=lambda t: mo(t),r0=.22,n=64,col=(.80,.88,1.)))],rads=[(ts,tf-.05,.03)]); return P
# ------------------------------------------------------------------ s29 : une bougie sans mèche… (il lève l'éteignoir devant la lune)
def s29(X):
    tl=min(X.w('v03','mèche',-.12),X.dur-.80); th=tl+.34; C2=np.array([-.16,-1.42,.86]); P=arene(X,pl=dict(rings=2),lune_=False); n=P.n; s,h=le_souffleur(P,1.,perche=False,e=34.)[0],bl.obj('hampe',bl.mesh('halle_tout',hallebarde())); peuple(P,14,23,A2.zone_place(((0,0,4.4),),rmin=4.6))
    A=pose(y=.9,yaw=6,sR=12,oR=10,eR=62,sL=8,oL=10,eL=14,tx=14,nx=12); A2_=pose(y=.84,yaw=8,sR=12,oR=10,eR=62,sL=20,oL=16,eL=50,tx=19,nx=10,nz=-9); B0=pose(y=.9,yaw=8,sR=-14,oR=16,eR=70,sL=10,oL=14,eL=30,tx=10,nx=12,hz=-.05); B=pose(y=.9,yaw=4,sR=158,oR=12,eR=8,sL=-22,oL=24,eL=30,tx=-3,nx=10,nz=4,ty=3)
    Ps=suite(s,n,[(0,A),(.25,A2_,.8,'ez'),(tl-.14,B0,.15,'ez'),(tl+.02,B,.30,'back')],seed=2); Ws=anime(s,Ps,lambda t,q: np.array([5+3*math.sin(t*5),-4.,4+18*math.exp(-((t-tl-.15)/.12)**2)]),etoffe=1.8); Mp=pavillon(P,Ws,h,lambda t: L3((-.05,.0,1.),(-.04,-.16,1.),ease(t,tl,th)),lambda t: (1.,-.25,0)); P.face(s,vs(dict(mouth='line',sm=.1,mw=.12,brow=.10,ba=-14),Voix(X.mots('v03'))))
    vf=P.pts(Ws,'head',(0,-.2,.24)); kf=lambda t: (Mp[int(min(n-1,max(0,round(t*FPS))))]@np.array([.16,0,HZ1-.02,1.]))[:3]; d=nv(kf(P.dur)-C2); P.lune=lune(C2+d*170+np.array([3.,0,-3.]),34,C2); lp=lambda t: (Mp[int(min(n-1,max(0,round(t*FPS))))]@np.array([-.12,0,HZ1-.07,1.]))[:3]
    contre(P,((72,'#a9c2ff',(-1.5,-1.5,2.9),.45),(20,'#ff9f55',(1.7,.1,1.5),.6),(200,'#8fb0ff',(1.2,3.2,4.6),.4),(170,'#6f95ff',(-2.2,2.9,3.6),.5),(lambda t: 60*ease(t,tl+.05,th),'#cfe0ff',(.9,-1.2,4.6),.3)))
    eclat_etoile_t=th+.10; fx.braises(70,lambda r,t: (r.uniform(-1.2,1.2),r.uniform(-.4,1.6),r.uniform(.6,3.4)),lambda r,q,t: (r.uniform(-.2,.4),r.uniform(-.2,.2),r.uniform(.1,.7)),n,seed=3,size=(.003,.008))
    P.camk([(0,(-.60,-1.95,1.20),lambda t: vf(t)+[.04,0,.18],48,-7),(tl-.02,(-.36,-1.62,1.12),lambda t: vf(t)+[.02,0,.16],45,-3,'lin'),(th+.04,C2,lambda t: kf(t)+[.0,0,-.10],44,6,'back'),(P.dur,C2+[.03,.20,.05],lambda t: kf(t)+[.0,0,-.06],27,10,'in')],foc=lambda t: L3(vf(t),kf(t),ease(t,tl+.02,th)),fs=3.2,secousses=[(th+.02,1.2,.35)],hand=.45)
    eclat_etoile(P,eclat_etoile_t,lp(eclat_etoile_t),.16,seed=4,n=6,nom='reflet'); finition(P,dict(exp=1.12,anamo=.05),rads=[(tl,th,.05)]); return P
# ------------------------------------------------------------------ s29b : … ça ne sert à rien (vu par la bougie : le cône tombe sur nous)
def s29b(X):
    P=arene(X,pl=dict(rings=2),lune_=False); n=P.n; s=le_souffleur(P,1.,perche=False,e=30.)[0]; pe=bl.obj('hampe',bl.mesh('halle_nue',hallebarde(cone=False))); co=bl.obj('cone',bl.mesh('cone_g',cone_guerre())); fin_v=X.w('v03',None,.0,end=True); tf=min(P.dur-.30,fin_v+.08); tn=tf+.17; C=np.array([.10,-1.62,1.60])
    A=pose(x=-.06,y=.42,yaw=5,sR=100,oR=6,eR=18,sL=-10,oL=14,eL=30,tx=20,nx=6,nz=-8); B=pose(x=-.04,y=.30,yaw=5,sR=104,oR=4,eR=14,sL=-14,oL=16,eL=34,tx=28,nx=0,nz=-14); B2=pose(x=-.06,y=.36,yaw=5,sR=122,oR=6,eR=30,sL=-20,oL=18,eL=40,tx=18,nx=2,nz=-10); D_=pose(x=-.02,y=.20,yaw=5,sR=78,oR=2,eR=8,sL=-24,oL=20,eL=44,tx=38,nx=-10,nz=-8)
    Ps=suite(s,n,[(0,A),(.02,B,max(.3,fin_v-.1),'ez'),(tf-.16,B2,.15,'ez'),(tf,D_,.15,'in')],seed=2,vie=.7); Ws=anime(s,Ps); P.face(s,vs(dict(mouth='line',sm=.35,mw=.14,brow=.16,ba=-16),Voix(X.mots('v03')),((fin_v+.02,dict(sm=.9,mw=.16)),))); vf=P.pts(Ws,'head',(0,-.2,.24)); e=1.35; H=[]
    for i,t in enumerate(P.t):
        h=L3(np.array([.26,-.86,2.62]),np.array([.13,-1.18,2.46]),ease(t,.0,fin_v))+np.array([.012*math.sin(t*5),.0,.010*math.sin(t*7+1)]); k=ein(t,tf,tn+.03,2.2); H.append(L3(h+[0,.05*ease(t,tf-.16,tf),.16*ease(t,tf-.16,tf)],C+[.0,.02,.30],k))
    H=np.array(H); sw=[(11*math.exp(-1.1*t)*math.sin(2*math.pi*1.15*t+.6)+1.5*math.sin(t*3.1),8*math.exp(-.9*t)*math.cos(2*math.pi*1.05*t)) for t in P.t]
    bl.A.mats(co,[T(*h)@RX(a*(1-ease(t,tf,tf+.1)))@RY(b*(1-ease(t,tf,tf+.1)))@S(e) for h,(a,b),t in zip(H,sw,P.t)]); Mp=[]; ac=np.array([.255,0,HZ1+.085])
    for i,w in enumerate(Ws):                                                    # la hampe va de la main au crochet, crosse vers le bas
        q=(w['handR']@np.array([0,-.03,-.10,1.]))[:3]; hh=H[i]; u=nv(hh-q)
        for _ in range(4): x=np.array([0,0,-1.])-u*(-u[2]); x/=np.linalg.norm(x); u=nv(hh-x*ac[0]-q)
        m=np.eye(4); m[:3,0]=x; m[:3,1]=np.cross(u,x); m[:3,2]=u; m[:3,3]=hh-x*ac[0]-u*ac[2]; Mp.append(m)
    bl.A.mats(pe,Mp); hf=lambda t: H[int(min(n-1,max(0,round(t*FPS))))]; d=nv([.16,.86,.56]); P.lune=lune(C+d*170,38,C); noir=lambda t: 1-ease(t,tn-.05,tn+.01)
    contre(P,((lambda t: 24*noir(t),'#bcd0ff',(.62,-1.10,2.20),.22),(lambda t: 13*noir(t),'#ffb27a',(-.55,-1.25,1.55),.25),(lambda t: 170*noir(t),'#8fb0ff',(-1.2,2.4,4.2),.4),(lambda t: 160*noir(t),'#7fa4ff',(1.8,2.4,3.6),.4),(lambda t: 9*noir(t),'#9db8ff',(.9,-1.7,2.7),.2)))
    P.camk([(0,C+[-.05,-.16,-.05],lambda t: L3(vf(t),hf(t)-[0,0,.20],.44),64,-7),(tf,C,lambda t: L3(vf(t),hf(t)-[0,0,.20],.56),60,-2,'lin'),(tn,C+[0,.03,.02],lambda t: hf(t)-[0,0,.05],66,3,'in'),(P.dur,C+[0,.03,.02],lambda t: hf(t)-[0,0,.05],66,3,'lin')],foc=lambda t: L3(vf(t),hf(t),ease(t,.10,.55)),fs=5.,secousses=[(tn-.02,1.6,.2)],hand=.5)
    finition(P,dict(exp=1.12)); g0=P.gf; P.gf=lambda t: {**g0(t),**(dict(fade=0.) if t>=tn else {})}; return P
# ------------------------------------------------------------------ s29c : CLANG (une poêle, dans le noir)
def s29c(X):
    tc=.20; P=arene(X,pl=dict(rings=1),lune_=False,w=dict(amb=.0,stars=0.)); n=P.n; P.sc.world.use_nodes=True
    if 'staff' not in mats.DEF: M('staff','#231a22',rough=.35,coat=.5,wax=False)                                     # la hampe sans le Souffleur : sa matière n'est définie qu'avec lui
    for nd in P.sc.world.node_tree.nodes:
        if nd.type=='BACKGROUND': nd.inputs['Strength'].default_value=0.
    c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058); yv=Char('yvon',yvon); head_candle(yv,None,False,seed=5)
    B=pose(x=-.30,y=.30,yaw=10,sR=64,oR=16,eR=104,sL=60,oL=18,eL=108,nx=14,nz=-10,tx=12,hz=-.24,gR=38,kR=66,gL=34,kL=64); B2=pose(x=-.30,y=.30,yaw=10,sR=70,oR=14,eR=110,sL=66,oL=16,eL=112,nx=20,nz=-12,tx=16,hz=-.30,gR=44,kR=76,gL=40,kL=74); C1=pose(x=-.30,y=.30,yaw=16,sR=50,oR=14,eR=96,sL=46,oL=16,eL=96,nx=-4,nz=8,tx=8,hz=-.18,gR=26,kR=46,gL=24,kL=44)
    Pc=suite(c,n,[(0,B),(tc,B2,.07,'out'),(tc+.42,C1,.35,'ez')],seed=3); pieds(c,Pc,dict(R=lambda t: (-.47,.27,0),L=lambda t: (-.13,.36,0))); anime(c,Pc); P.face(c,visage(dict(openL=0.,openR=0.,mouth='wavy',mw=.15,brow=.1,ba=-12),None,(),((tc+.42,dict(openL=1.15,openR=0.,gy=.7,gx=.2)),(tc+.62,dict(openR=1.15)))))
    J=pose(x=.72,y=-.02,yaw=14,sR=140,oR=16,eR=8,sL=-18,oL=30,eL=40,tx=-3,nx=-6,nz=10,gR=16,kR=14,gL=-18,kL=12,hz=-.06); Py=suite(yv,n,[(0,J)],seed=5,vie=.3)
    for i,p in enumerate(Py): k=max(0,P.t[i]-tc); p['hz']-=.10*math.exp(-9*k)*(P.t[i]>=tc)*math.cos(26*k)
    Wy=anime(yv,Py,soft_=('mous','jaw'),souple=.3); yv.face(openL=0.,openR=0.); M('fonte','#34363f',rough=.34,metal=.65,noise=(22,.10)); po=bl.obj('poele',bl.mesh('poele',ville.poele())); hR=np.array([(w['handR']@np.array([0,-.02,-.10,1]))[:3] for w in Wy]); cen=[]; Mp=[]
    for i,t in enumerate(P.t): k=max(0,t-tc); w=9*math.exp(-6*k)*math.sin(42*k)*(t>tc); m=A2.poele_tenue(hR[i],(-.90,-.22,.10+.012*w),(.05+.01*w,.42,.90)); Mp.append(m); cen.append((m@np.array([0,0,.03,1]))[:3])
    bl.A.mats(po,Mp); hit=cen[min(n-1,int(round(tc*FPS)))]+np.array([0,.02,.05]); co=bl.obj('cone',bl.mesh('cone_g',cone_guerre())); pe=bl.obj('hampe',bl.mesh('halle_nue',hallebarde(cone=False))); Mc=[]; Mq=[]; ac=np.array([.255,0,HZ1+.085])
    for i,t in enumerate(P.t):                                                    # le cône tape le fond de la poêle et rebondit
        k=t-tc; hc=hit+np.array([.0,.06,.44]); dz=np.array([.10,.30,1.5])*(1-ein(t,tc-.12,tc,2)) if k<0 else np.array([.10,.10,.34])*(1-math.exp(-4.5*k))+np.array([0,0,.05])*math.sin(30*k)*math.exp(-6*k); q=hc+dz; Mc.append(T(*q)@RX(-14*(k>0)*(1-math.exp(-6*k))+0)@RY(10*math.sin(24*max(0,k))*math.exp(-4*max(0,k)))@S(1.30)); u=nv(np.array([-.55,-1.45,-.62])); x=nv(np.array([0,0,-1.])-u*(-u[2])); m=np.eye(4); m[:3,0]=x; m[:3,1]=np.cross(u,x); m[:3,2]=u; m[:3,3]=q-x*ac[0]-u*ac[2]; Mq.append(m)
    bl.A.mats(co,Mc); bl.A.mats(pe,Mq); C=np.array([-.52,-2.05,.98]); tg=lambda dz,x=-.22: (x,.1,float(hit[2])+dz); P.camk([(0,C,tg(-.22),46,-8),(tc,C,tg(-.22),46,-8,'lin'),(tc+.10,C+[-.05,-.35,-.06],tg(-.20,-.26),53,5,'out'),(P.dur,C+[.02,.02,.0],tg(-.21,-.27),47,2,'ez')],foc=lambda t: hit+[0,-.2,-.1],fs=4.,secousses=[(tc,5.2,.6)],hand=.4,trem=.2)
    coup(P,tc,hit+np.array([0,-.16,.03]),1.5,(0,-.25,1),3,v=(3,13)); etincelles(P,tc,tuple(hit+[0,-.1,.02]),200,(0,-.1,.4),1.3,(2.,9.),(.4,1.05),r=.0065,seed=7,grav=8.,nom='e2',etale=.12); etincelles(P,tc+.05,tuple(hit+[0,-.1,.0]),90,(0,-.2,-.4),1.2,(1.,4.5),(.5,1.1),r=.006,seed=9,grav=8.,nom='e3',etale=.16)
    f=lambda t: 0. if t<tc-2e-3 else 1.5*math.exp(-(t-tc)/.05)+(.44*math.exp(-(t-tc)/.62)*(1+.30*fx.noise1(t*31,2)))
    contre(P,((lambda t: 46*f(t),'#ffb060',tuple(hit+[-.12,-.62,.10]),.10),(lambda t: 52*f(t),'#ff8a3a',(.10,-1.25,.95),.12),(lambda t: 90*f(t),'#ffc27a',tuple(hit+[-.2,.75,.35]),.15),(lambda t: 34*ease(t,tc+.06,tc+.30),'#86a6ff',tuple(hit+[-.95,-.80,-.30]),.20),(lambda t: 26*ease(t,tc+.06,tc+.30),'#ffb35c',tuple(hit+[.55,-1.05,-.62]),.18)))      # le dessous de la poêle se lit : bleu à gauche, chaud à droite
    finition(P,dict(exp=1.10,anamo=.07),chocs=[(tc,tuple(hit+[0,-.12,.02]),.55)],rais=(lambda t: hit,lambda t: .16*min(1.,f(t)),2.0)); g0=P.gf; P.gf=lambda t: {**g0(t),**dict(fade=0. if t<tc-.004 else 1-ease(t,P.dur-.34,P.dur-.08))}; return P

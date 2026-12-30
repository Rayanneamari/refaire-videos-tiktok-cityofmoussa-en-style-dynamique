"""Acte 1 : le monde, les pouvoirs, Plume et Yvon ; puis la règle (jour)."""
from jeu import *
from cast import *
from combat import pieds
W_,H_,SP=720,1280,5
GARDE=((-52,9),(-14,8),(24,7))
def vichy_(nom='vichy',uvs=5.):
    """matière à carreaux rouges et blancs"""
    a=np.zeros((64,64,3),np.uint8); a[:]=(250,242,226); a[:32,:32]=(204,52,44); a[32:,32:]=(204,52,44); a[:32,32:]=(232,150,138); a[32:,:32]=(232,150,138); a[32:,32:]=(250,242,226); Tx(nom,a); M(nom,'#ffffff',rough=.8,sheen=.2,tex=nom,uvs=uvs)
def nappe(R,h,n=81,mat='vichy2',r0=.014):
    """nappe carrée posée sur une table ronde (rayon R) : à plat dessus, elle retombe en plis autour ; h = demi-côté"""
    u=np.linspace(-h,h,n); U,V=np.meshgrid(u,u,indexing='ij'); q=np.maximum(np.hypot(U,V),1e-9); th=np.arctan2(V,U); L=np.clip(q-R,0,None); l0=r0*math.pi/2; a=np.minimum(L/r0,math.pi/2); d=np.clip(L-l0,0,None)
    rr=np.minimum(q,R)+r0*np.sin(a)+d*(.14+.16*np.sin(11*th+.6)); z=-(r0*(1-np.cos(a))+d*.98); P_=np.stack([U*rr/q,V*rr/q,z],2); N=np.cross(np.gradient(P_,axis=0),np.gradient(P_,axis=1)); N/=np.maximum(np.linalg.norm(N,axis=2,keepdims=True),1e-9)
    k=np.arange(n-1)[:,None]*n+np.arange(n-1)[None]; k=k.ravel(); return Mesh(P_,N,np.stack([U,V],2),np.concatenate([np.stack([k,k+n,k+n+1],1),np.stack([k,k+n+1,k+1],1)]),mat)
def lisere(E,k=1.3,col='#7ea2ff'):
    """deux contre-jours bleus derrière les personnages : cheveux, chapeaux et épaules se détachent du fond chaud"""
    for i,(x,y,z,e) in enumerate(((-1.55,1.15,2.05,64),(1.65,1.05,2.10,72))): bl.light('POINT','lis%d'%i,e*k,hx(col),E@T(x,y,z),shadow_soft_size=.16)
def scene(X,pre='soir',foule_=0,zone=None,seed=3,az=-74,garde=GARDE,spp=SP,dur=None,pl={},w={},flou=True):
    P=Plan(X.nom,dur or X.dur,pre,W=W_,H=H_,spp=spp,**w); P.D=D=place(**{**dict(rings=2),**pl})
    if pre in('soir','jour'): soleil_passe(D,az,80,garde=garde)
    if foule_: P.D=foule(D,foule_,zone or zone_place(),seed)
    P.blur=flou; return P
def zone_place(vide=(),rmin=2.4,rmax=11.5,dmin=1.15,cap=None):
    """placement au hasard sur la place, en évitant des cercles (x,y,r)"""
    pts=[]
    def z(r):
        for _ in range(200):
            a=r.uniform(0,6.283); q=r.uniform(rmin,rmax); x,y=q*math.cos(a),q*math.sin(a)
            if r.random()<.25: x,y=r.uniform(-2.6,2.6),r.uniform(11,40)
            if (x+5.6)**2+(y-6.4)**2<3.2 or (x-4.4)**2+(y-5.4)**2<.8 or any((x-u)**2+(y-v)**2<w*w for u,v,w in vide): continue
            if all(math.hypot(x-u,y-v)>dmin for u,v in pts): break
        pts.append((x,y)); return x,y,(r.uniform(0,360) if cap is None else cap(x,y,r))
    return z
def flamme_jet(P,axe,R,t0,t1,nr=7,W=.4,cote='feuR2',seed=0,mask=None,tours=1.2,vit=2.2,mat2='feuR'):
    """jet de feu le long d'un axe, entre t0 et t1"""
    G=[]
    for t in P.t:
        if not(t0<=t<=t1+.25): G.append(None); continue
        a=ease(t,t0,t0+.16)*(1-ease(t,t1,t1+.25)); g=eout(t,t0,t0+.20,2)*1.15; al=lambda u,g=g,a=a: float(ss(0,.05,u)*(1-ss(g-.2,g,u))*(1-ss(.86,1,u))*a); w=2*math.pi*vit*(t-t0); G.append(join([fx.vortex(axe,R,tours,nr,W,cote,70,-w,al,seed=seed,mask=mask,jit=.5),fx.vortex(axe,[r*.55 for r in R],tours*1.3,nr,W*.8,mat2,70,-w*1.3,al,seed=seed+1,mask=mask,jit=.5)]))
    fx.par_image('jet%d'%seed,G); fx.mat_time(('feuR','feuR2'),P.n)
# ------------------------------------------------------------------ s01 : la plongée
def s01(X):
    P=Plan('s01',X.dur,'soir',W=W_,H=H_,spp=SP); nuage_mat(); D=place(bunt=True); ville_autour(D); soleil_passe(D,-74,78,garde=GARDE); mer_nuages(); r=random.Random(3); pts=[]
    def z(r):
        for _ in range(60):
            a=r.uniform(0,6.283); q=r.uniform(2.6,11.5); x,y=q*math.cos(a),q*math.sin(a)
            if r.random()<.35: x,y=r.uniform(-2.6,2.6),r.uniform(12,44)
            if abs(x)<.9 or (x<-3.4 and 3<y<9): continue
            if all(math.hypot(x-u,y-v)>1.2 for u,v in pts): break
        pts.append((x,y)); return x,y,r.uniform(0,360)
    foule(D,56,z,3)
    for k,(x,y,zz,s,sd) in enumerate(((30,-116,74,15,1),(78,-126,70,13,2),(47,-128,97,12,3),(84,-84,45,9,1),(38,-74,46,8,2),(-140,330,90,66,1),(110,340,120,74,2),(-20,460,70,90,3),(210,300,60,60,0))): bl.obj('nuage',bl.mesh('nu%d'%sd,nuage(sd,1.)),M=T(x,y,zz)@RZ(k*47)@S(s,s*.8,s*.62))
    d=P.dur; KP=[(0,(52,-150,92)),(.16*d,(66,-104,62)),(.36*d,(56,-40,19)),(.52*d,(30,-17.6,4.6)),(.66*d,(5.5,-1.5,2.5)),(.78*d,(0,16,3.4)),(.90*d,(0,38,17)),(d,(0,51,40))]; KT=[(0,(6,-30,14)),(.16*d,(6,0,14)),(.36*d,(6,-3,8)),(.52*d,(2,1,4.6)),(.66*d,(-1.5,22,7)),(.78*d,(0,50,20)),(.90*d,(0,65,42)),(d,(.2,66.2,47.6))]; KF=[(0,56),(.36*d,66),(.78*d,72),(d,44)]; KR=[(0,-14),(.20*d,-9),(.40*d,12),(.60*d,-13),(.78*d,3),(d,0)]
    P.brume(dens=lambda t: lerp(.0030,.0085,ease(t,.25*d,.55*d)),start=lambda t: lerp(30,9,ease(t,.25*d,.55*d)))
    P.camera(lambda t: dict(p=keys(t,KP),t=keys(t,KT),fov=keys(t,KF),roll=keys(t,KR),fs=16),hand=.2,dof=False); D.gf.hide_render=True; fx.flamme_heros('gf',P.n,9.4,2.15,None,T(.3,66,44.4),seed=2,speed=.55); return P
# ------------------------------------------------------------------ s02 : à hauteur de flammes
def s02(X):
    tp=X.w('a02','pouvoir'); rg=[]
    def z(r):
        k=len(rg); s=1 if k%2 else -1; y=-6.6+.92*(k//2)+r.uniform(-.15,.15); x=s*(r.uniform(.62,.86) if k<9 else r.uniform(1.25,1.6)) if k<20 else r.uniform(-7,7); y=y if k<20 else r.uniform(3.4,11); rg.append((x,y)); return x,y,(90 if s<0 else -90)+r.uniform(-55,55) if k<20 else r.uniform(0,360)
    P=scene(X,'soir',44,z,seed=5); n=P.n
    c=Char('fille',habitant,seed=41,skin='skin2',fem=True,hair='nattes',hairc='roux',hat=None,top='ciel',vest='gilet',vestc='foret',skirt=True,botc='rouille',beard=False,glasses=False,w=.92,h=.90,face=dict(irisc='#2f6a4a',iris2='#8fe0a0',lash=1.2,blush=.5,freck=1.)); head_candle(c,None,True,seed=3)
    A=pose(y=1.0,yaw=4,sR=10,oR=8,eR=30,sL=4,oL=8,eL=20,nx=6,tx=3); B=pose(y=1.0,yaw=4,sR=128,oR=20,eR=52,sL=-14,oL=24,eL=30,nx=-6,nz=-6,ny=5,tx=-5,hz=.0,wR=10)
    Ps=suite(c,n,[(0,A),(tp-.22,B,.26)],seed=2); Ws=anime(c,Ps,soft_=()); P.face(c,visage(dict(gy=-.2,sm=.6,mw=.15,ba=-3),None,clig=(.5,),cles=((tp-.18,dict(gy=.25,gx=-.25,brow=.10,sm=1.,mouth='open',mo=.8,mw=.22)),)))
    # son pouvoir : une carpe de lumière jaillit de sa main, passe derrière sa bougie et vient vers nous
    import carpe as KA; from duel import lune_en; KA.matieres(); hv=P.pts(Ws,'handR',(0,0,-.12),0); vf=P.pts(Ws,'head',(0,-.2,.25)); t0=tp-.20; CF,QF=(-.30,-1.22,1.40),vf(P.dur)+[-.13,0,.20]; ec=lambda u,v,d: np.array(lune_en(CF,QF,47,-2,u,v,d))
    q0=hv(tp+.12); pt,LT=KA.trajet([q0+[.0,.03,-.75],q0+[0,.01,-.30],q0+[0,0,.02],ec(.15,.30,1.12),ec(.24,.115,1.20),ec(.50,.075,1.42),ec(.78,.16,1.30),ec(.885,.31,1.02),ec(.80,.47,.80),ec(.62,.62,.66)]); s0_=.74; s1_=LT-.16; sv=lambda t: s0_+(s1_-s0_)*float(np.clip((t-t0)/(P.dur-t0),0,1))**.86; G=[]
    for t in P.t: G.append(KA.carpe(lambda d,t=t: pt(np.clip(sv(t)-d,0,LT)),t,L=.36,phase=t*19.,k=eout(t,t0,t0+.16,2)) if t>=t0+.01 else None)
    fx.par_image('orv',G); fx.mat_time(('carpeV',),n); nez=lambda t: pt(np.array([min(LT,sv(max(t,t0)))]))[0]; print('   carpe : trajet %.2f m, %.1f m/s'%(s1_-s0_,(s1_-s0_)/(P.dur-t0)))
    fx.braises(200,lambda r,t: nez(max(t0,min(P.dur,t)))+np.array([r.uniform(-.05,.05),r.uniform(-.05,.05),r.uniform(-.05,.05)]),lambda r,q,t: (r.uniform(-.30,.30),r.uniform(-.30,.2),r.uniform(-.25,.45)),n,seed=6,size=(.002,.007),life=(.4,.9),t0=t0)
    fx.braises(60,lambda r,t: hv(max(0,min(P.dur,t)))+np.array([r.uniform(-.06,.06),r.uniform(-.06,.06),0]),lambda r,q,t: (r.uniform(-.9,.9),r.uniform(-.9,.4),r.uniform(.6,2.2)),n,seed=8,size=(.003,.008),life=(.3,.6),t0=t0)
    l=bl.light('POINT','main',0,hx('#ffb04a'),shadow_soft_size=.12); bl.A.mats(l,[T(*(nez(t)+[0,-.10,.0])) for t in P.t]); fx.lumiere(l,[8*ease(t,t0,t0+.12)*(1+.12*fx.noise1(t*12)) for t in P.t])
    P.camk([(0,(-.10,-7.4,2.02),(.05,0,1.86),62,-6),(tp-.26,(.02,-2.5,1.80),lambda t: vf(t)+[-.04,0,.24],56,4,'lin'),(tp+.06,(-.26,-1.32,1.40),lambda t: vf(t)+[-.13,0,.20],49,-3,'back'),(P.dur,CF,lambda t: vf(t)+[-.13,0,.20],47,-2)],foc=lambda t: vf(t)*ease(t,.2,tp-.26)+np.array([0,-4.5+3.4*t,1.8])*(1-ease(t,.2,tp-.26)),fs=1.9,secousses=((tp+.04,1.),)); return P
# ------------------------------------------------------------------ s04 : il soulève des maisons
def s04(X):
    P=scene(X,'soir',26,zone_place(((0,0,4.2),),rmin=4.6),seed=4,pl=dict(stand=False,sign=False)); n=P.n; D=P.D; tm=X.w('a03','maisons')
    c=Char('costaud',costaud); head_candle(c,None,True,seed=1); k=0; hm=D.hm[k]; inf=D.hs[k][1]; W=inf['w']; dd=inf['d']
    A=pose(sR=163,oR=20,eR=26,sL=163,oL=20,eL=26,hz=-.20,gR=34,kR=58,gL=30,kL=50,qR=14,qL=14,tx=4,nx=-4); B=pose(sR=172,oR=15,eR=4,sL=172,oL=15,eL=4,hz=-.01,gR=8,kR=6,gL=-6,kL=4,qR=13,qL=13,tx=-3,nx=-8,nz=-8); C1=pose(sR=170,oR=15,eR=8,sL=170,oL=15,eL=8,hz=-.03,gR=10,kR=12,gL=-4,kL=8,qR=13,qL=13,tx=-2,nx=-7,nz=6)
    Ps=suite(c,n,[(0,A),(.22,B,.34,'elast'),(.95,C1,.35)],seed=2,vie=1.3); au_sol(c,Ps); Ws=anime(c,Ps,cand=False); c.ex['boug'].hide_render=True; [o.__setattr__('hide_render',True) for o in (c.ex['hold'],c.ex['cand'],c.ex['flam'])]
    P.face(c,visage(dict(ba=14,mouth='teeth',mo=.8,mw=.22,sweat=.2,openL=.8,openR=.8,brow=-.03),None,cles=((.55,dict(ba=2,brow=.05,openL=1.,openR=1.)),(.62,dict(mouth='open',mo=.55,mw=.24,sm=1.,sweat=.5)))))
    zh=np.array([(w['handR'][2,3]+w['handL'][2,3])/2+.10 for w in Ws]); zs=fx.spring(zh,2.6,.35); tl=[2.6*math.exp(-1.2*t)*math.sin(t*9)+.8*fx.noise1(t*2,3) for t in P.t]; Mh=[T(0,.25,zs[i]+1.02)@RY(tl[i])@RX(.7*tl[i])@T(0,-dd/2,0) for i in range(n)]
    h=bl.obj('mport',hm); bl.A.mats(h,Mh); mt=deform(soft(W+.5,dd+.5,.72,.22,'terre0',22),lambda v: v+np.stack([.10*np.sin(v[:,1]*3+v[:,2]*5),.10*np.sin(v[:,0]*3.3+1),(-.30*(1-(v[:,0]/(W/2+.3))**2).clip(0,1)*(1-(v[:,1]/(dd/2+.3))**2).clip(0,1)-.08*np.sin(v[:,0]*5)*np.cos(v[:,1]*4.4))*(v[:,2]<0)],1)); ra=random.Random(4); rac=[lock((x,y,-.35),(x+ra.uniform(-.1,.1),y+ra.uniform(-.1,.1),-.6),(x+ra.uniform(-.2,.2),y+ra.uniform(-.2,.2),-.62-ra.uniform(.1,.3)),.045,'boisf',8,6) for x,y in [(ra.uniform(-W/2,W/2),ra.uniform(-dd/2,dd/2)) for _ in range(22)]]; M('herbev','#7d9a3e',rough=.95,noise=(6,.7)); her=soft(W+.56,dd+.56,.16,.07,'herbev',14).at(0,0,.33)
    mo=bl.obj('motte',bl.mesh('motte',join([mt,her]+rac)),h,T(0,dd/2-.16,-.30))
    for (x,y,z,q) in D.hs[k][2]: bl.obj('fch',D.fm,h,T(x,y,z)@S(q*.95))
    # le locataire à sa fenêtre, tasse à la main
    t_=Char('loc',habitant,seed=27,skin='skin1',fem=False,hair='court',hairc='gris',hat=None,top='creme',vest='gilet',vestc='prune',skirt=False,beard=False,moust=True,glasses=True,w=.95,h=.95,face=dict(blush=.2,sm=.3,openL=.62,openR=.62,lid=.4)); Pt=[pose(sR=60,oR=-6,eR=92,sL=30,oL=6,eL=60,tx=10,nx=2-8*ease(t,.75,1.1)*(1-ease(t,1.35,1.6)),nz=4*math.sin(t*3)) for t in P.t]; Wt=t_.bake(Pt); t_.ob['root'].parent=h; wx=-W/4; t_.ob['root'].matrix_local=bl.MX(T(wx,-.02,3.85-1.02)@S(.86)); t_.face(); ta=bl.obj('tasse',bl.mesh('tasse',tasse()),t_.ob['handR'],T(-.02,-.05,-.13)@RX(80)@S(1.5))
    # mottes qui tombent
    rr=random.Random(2); cl=bl.mesh('clod',ville.KT.clod(.20,.18,1))
    for i in range(26):
        x,y=rr.uniform(-W/2,W/2),rr.uniform(-dd*.4,dd*.5); t0=rr.uniform(.22,.9); z0=1.9; s=rr.uniform(.18,.5); sp=rr.uniform(-300,300); Ms=[T(x,y,max(.03,z0-4.9*max(0,t-t0)**2))@RX(sp*max(0,min(t-t0,.6)))@S(s if t>t0 else 1e-3) for t in P.t]; o=bl.obj('mott',cl); bl.A.mats(o,Ms)
    bouffees(12,lambda r,t: (r.uniform(-1.6,1.6),r.uniform(-1.4,1.2),.12),lambda r,q,t: (q[0]*1.1,q[1]*1.1-.5,.35),n,mat='poussiere',seed=3,size=(.25,.45),life=(.7,1.2),t0=.2,t1=.45,op=.9)
    bl.light('POINT','cle',34,hx('#ffc88a'),T(-.9,-2.0,1.0),shadow_soft_size=.35); bl.light('POINT','cle2',20,hx('#ff9a5a'),T(1.3,-1.3,.7),shadow_soft_size=.3)
    vf=P.pts(Ws,'head',(0,-.2,.24)); P.camk([(0,(.42,-1.75,1.02),lambda t: vf(t)+[0,0,.02],40,5),(.30,(.42,-1.70,1.0),lambda t: vf(t)+[0,0,.04],38,4),(.72,(1.9,-8.6,.40),(.10,.4,4.65),67,-5,'back'),(P.dur,(1.5,-9.0,.42),(.05,.4,4.85),67,-3)],foc=vf,fs=2.6,secousses=((.26,1.4),(.72,.8)),hand=.5); return P
# ------------------------------------------------------------------ s05 : la foudre
def s05(X):
    P=scene(X,'orage',0,pl=dict(stand=False,sign=False,bunt=False)); n=P.n; tf=X.w('a04','foudre')
    c=Char('mamie',mamie); head_candle(c,None,True,seed=2); A=pose(sR=20,oR=8,eR=70,sL=24,oL=10,eL=80,nx=6,tx=7,gR=4); B=pose(sR=158,oR=16,eR=8,sL=20,oL=16,eL=70,nx=-10,nz=-8,ny=6,tx=-6,hz=.0,aR=-10); B2=pose(sR=152,oR=18,eR=16,sL=12,oL=20,eL=60,nx=-6,nz=-10,ny=5,tx=-3)
    Ps=suite(c,n,[(0,A),(tf-.30,B,.22),(tf+.12,B2,.3)],seed=4); 
    for i,p in enumerate(Ps): t=P.t[i]; k=math.exp(-max(0,t-tf)*5)*(t>=tf); p['x']+=.012*k*math.sin(t*190); p['nz']+=5*k*math.sin(t*150)
    Ws=anime(c,Ps); P.face(c,visage(dict(gy=.1,sm=.4,mw=.13),None,clig=(.28,),cles=((tf-.25,dict(gy=.6,gx=-.35,brow=.06)),(tf+.02,dict(gy=.1,gx=0,mouth='open',mo=.75,mw=.22,sm=1.,ba=10,openL=1.15,openR=1.15)))))
    hd=P.pts(Ws,'handR',(0,0,-.16),0); E=[]; vis=[]; ie=int(tf*FPS)
    for i in range(n):
        k=i-ie
        if k in(0,1,2,4,5,8): h=hd(P.t[i]); E.append(join([eclair((1.6,4.5,13),h,seed=20+k,r=.045,amp=.13),eclair(h,h+[-.35,-.25,-.55],seed=40+k,r=.012,amp=.2,br=2),eclair(h,h+[.40,-.2,-.35],seed=50+k,r=.012,amp=.2,br=2)])); vis.append(1. if k<3 else .6)
        elif 9<=k<=16: h=hd(P.t[i]); w=Ws[i]['handR']; E.append(join([eclair(h,h+np.array([.25*math.sin(k*2.),-.12,-.30-.08*k]),seed=70+k,r=.008,amp=.22,br=1)])); vis.append(.12)
        else: E.append(None); vis.append(0.)
    fx.par_image('ecl',E); l=bl.light('POINT','fl1',0,hx('#bcd2ff'),shadow_soft_size=.15); bl.A.mats(l,[T(*(hd(t)+[0,-.25,.35])) for t in P.t]); fx.lumiere(l,[130*v for v in vis]); s_=bl.light('SUN','fl2',0,hx('#a9c2ff'),bl.look((0,0,0),(-.5,.35,-.8))); fx.lumiere(s_,[2.6*v for v in vis]); cs=bl.light('POINT','cl',66,hx('#ffe6cc'),T(-1.35,-1.9,1.9),shadow_soft_size=.4); bl.light('POINT','cl2',60,hx('#8fb0ff'),T(1.9,1.4,2.4),shadow_soft_size=.4)
    vf=P.pts(Ws,'head',(0,-.2,.22)); P.camk([(0,(.55,-1.55,.98),lambda t: vf(t)+[0,0,.05],40,-4),(tf-.12,(.50,-1.60,.92),lambda t: vf(t)+[0,0,.10],42,-5),(tf+.10,(.62,-2.35,.42),lambda t: vf(t)+[-.05,0,.62],60,6,'back'),(P.dur,(.55,-2.45,.42),lambda t: vf(t)+[-.05,0,.66],60,5)],foc=vf,fs=2.,secousses=((tf,3.4,.5),),hand=.5)
    P.gf=lambda t: dict(flash=((.86,.92,1.),.34*max(0,1-abs(t-tf-.03)/.06)),bl=.09); return P
# ------------------------------------------------------------------ s06 : pour le café
def s06(X):
    P=scene(X,'soir',14,zone_place(((0,0,3.2),),rmin=3.6),seed=8,pl=dict(sign=False)); n=P.n; tc=X.w('a04','café')
    c=Char('mamie',mamie); head_candle(c,None,True,seed=2); bl.obj('table',bl.mesh('table',ville.KT.cafe_table()),M=T(0,-.62,0)@S(1.05,1.05,.90)); vichy_('vichy2',12.); bl.obj('nappe',bl.mesh('nappe',nappe(.484,.56)),M=T(0,-.62,.713)); zt=.716; px=np.array([.33,-.58,zt]); cf=bl.obj('moka',bl.mesh('moka',cafetiere())); bl.obj('tasse',bl.mesh('tasse',tasse()),M=T(-.24,-.80,zt)@RZ(200)@S(1.25)); bl.obj('souc',bl.mesh('souc',cyl(.085,.010,.004,24,'shirt')),M=T(-.24,-.80,zt-.006)@S(1.2))
    A=pose(ikR=(-.10,-.36,.42),elR=(-1.,.15,.06),ikL=(.25,-.31,.42),elL=(1.,.15,.06),nx=8,nz=-6,ny=-3,tx=5); B=pose(ikR=(.02,-.40,.435),elR=(-1.,.15,.06),ikL=(.25,-.31,.43),elL=(1.,.15,.06),nx=6,nz=-10,ny=4,tx=6)
    Ps=suite(c,n,[(0,A),(.18,B,.22),(tc+.12,A,.3)],seed=6,vie=.8); Ws=anime(c,Ps); P.face(c,visage(dict(gy=-.35,gx=.35,sm=.7,mw=.14,happy=0,openL=.8,openR=.8),None,clig=(.9,),cles=((tc+.10,dict(happy=1.,sm=1.,mw=.18,gx=0)),)))
    hd=P.pts(Ws,'handR',(0,-.02,-.17),0); E=[]; on=[]
    for i,t in enumerate(P.t):
        z=.20<t<tc+.10 and i%3!=2; on.append(1. if z else 0.); E.append(join([eclair(hd(t),px+[-.02,-.02,.30],seed=i,r=.0075,amp=.22,br=2),eclair(hd(t),px+[-.05,-.03,.12],seed=i+99,r=.005,amp=.25,br=1)]) if z else None)
    fx.par_image('arc',E); l=bl.light('POINT','arcl',0,hx('#b9d0ff'),T(*(px+[-.16,-.16,.35])),shadow_soft_size=.05); fx.lumiere(l,[11*v for v in on]); bl.A.mats(cf,[T(*px)@T(.006*v*math.sin(i*2.4),.005*v*math.cos(i*3.1),.010*v*abs(math.sin(i*1.9)))@RZ(-62)@RY(3.5*v*math.sin(i*2.7))@S(1.25) for i,v in enumerate([1. if .20<t<tc+.10 else 0. for t in P.t])])
    fx.par_image('vap',[vapeur(px+[-.16,-.05,.36],.55*ease(t,.5,1.)+.05,4,3,t) if t>.45 else None for t in P.t]); vf=P.pts(Ws,'head',(0,-.2,.22))
    P.camk([(0,(.36,-2.30,1.28),(.13,-.45,.97),38,-4),(tc-.25,(.31,-2.18,1.24),(.13,-.45,.97),37,-3),(tc+.05,(-.18,-2.35,1.18),lambda t: vf(t)+[.06,0,-.02],36,3,'back'),(P.dur,(-.16,-2.22,1.18),lambda t: vf(t)+[.06,0,-.02],35,3)],foc=lambda t: L3(px+[0,0,.2],vf(t),ease(t,tc-.2,tc+.05)),fs=1.6,secousses=((.20,.4),)); return P
# ------------------------------------------------------------------ Yvon et ses crêpes
def poele_main(c,D='R',roul=0.):
    """la poêle tenue par le manche"""
    if 'crepe' not in mats.DEF: crepe_mats()
    o=bl.obj('poele',bl.mesh('poele',ville.poele()),c.ob['hand'+D],T(.0,-.03,-.08)@RX(-90+0)@RZ(180)@T(0,-.76,-.07)); return o
def s07(X):
    P=scene(X,'soir',16,zone_place(((-5.6,6.4,3.6),(-3.4,2.6,2.6)),rmin=3.),seed=7,pl=dict(sign=False)); n=P.n; tr=X.w('a05','retourne'); ty=X.w('a05','Yvon'); E=P.D.et; crepe_mats()
    c=Char('yvon',yvon); head_candle(c,None,True,seed=5); O=E@T(-.17,.86,.35)
    pc=np.array([-.62,-.05,1.12]); I=np.linalg.inv(O)                                       # poêle au-dessus de la plaque gauche
    base=dict(yaw=0,sL=-6,oL=26,eL=70,nz=-6,tx=6); H0=(-.34,-.52,.26)
    A=pose(ikR=H0,**base); B1=pose(ikR=(-.33,-.50,.12),**{**base,'tx':12,'nx':8}); B2=pose(ikR=(-.33,-.50,.44),**{**base,'tx':-3,'nx':-16,'nz':2}); C1=pose(ikR=(-.34,-.50,.28),**{**base,'nx':-15,'nz':4,'tx':-2})
    Ps=suite(c,n,[(0,A),(ty-.05,pose(ikR=H0,**{**base,'nz':14,'ny':5,'nx':-4}),.25),(tr-.20,B1,.16,'ez'),(tr-.03,B2,.13),(tr+.18,C1,.3)],seed=3); Ws=anime(c,Ps,M0=O,soft_=('mous','jaw'),souple=.22); 
    P.face(c,visage(dict(gy=-.5,gx=-.3),None,clig=(.25,1.9),cles=((ty-.05,dict(gy=.05,gx=.1,brow=.08)),(ty+.20,dict(happy=1.)),(tr-.22,dict(happy=0.,gy=-.4,gx=-.2,brow=0.)),(tr,dict(gy=.9,gx=-.1,brow=.12)))))
    # poêle et crêpe : repère de la main, tenue horizontale
    po=bl.obj('poele',bl.mesh('poele',ville.poele())); hd=np.array([(w['handR']@np.array([0,-.02,-.10,1]))[:3] for w in Ws]); fw=(O[:3,:3]@np.array([0,-1.,0])); tl=[lerp(0,-16,ease(t,tr-.2,tr-.08))+lerp(0,26,ease(t,tr-.08,tr+.02))-10*ease(t,tr+.05,tr+.3) for t in P.t]; az=math.degrees(math.atan2(-fw[0],fw[1])); Mp=[T(*hd[i])@RZ(az)@RX(tl[i])@T(0,0,0)@RZ(180)@T(0,-.74,-.07) for i in range(n)]; bl.A.mats(po,Mp)
    g=crepe_geo(.27); o=bl.obj('crepev',bl.mesh('crepev',g)); V=g.v.astype(float); Ms=[]; Vs=[]; z0=None
    for i,t in enumerate(P.t):
        m=Mp[i]@T(0,0,.035); k=t-tr+.02
        if k<0: Ms.append(m); Vs.append(crepe_onde(V,(0,0),.02,t*6,.27))
        else:
            if z0 is None: z0=m[:3,3].copy()
            q=z0+np.array([0,0,3.1*k-2.75*k*k])
            if k>.15 and q[2]<=m[2,3]: Ms.append(m); Vs.append(crepe_onde(V,(0,0),.05*math.exp(-6*(k-1.1)),t*9,.27)); continue
            Ms.append(T(*q)@RZ(az)@RX(540*min(1,k/1.1))@RZ(0)); Vs.append(crepe_onde(V,(.35*math.sin(k*9),.25*math.cos(k*8)),.10,k*16,.27))
    bl.A.mats(o,Ms); bl.morph(o,Vs); cz=lambda t: np.array([np.interp(t,P.t,[m[q,3] for m in Ms]) for q in range(3)])
    lisere(E); l=bl.light('POINT','auv',22,hx('#ffd9a8'),E@T(0,-.35,2.35),shadow_soft_size=.3); bl.light('POINT','auv2',26,hx('#fff0dc'),E@T(-1.0,-1.6,1.9),shadow_soft_size=.4); w_=lambda x,y,z: (E@np.array([x,y,z,1]))[:3]; vf=P.pts(Ws,'head',(0,-.2,.22))
    P.camk([(0,w_(2.3,-5.2,1.35),w_(-.05,0,2.15),50,6),(ty-.12,w_(2.0,-4.8,1.35),w_(-.05,0,2.1),48,5),(ty+.10,w_(.35,-1.50,1.78),lambda t: vf(t)+[0,0,.04],42,-3,'back'),(tr-.22,w_(.22,-1.55,1.76),lambda t: vf(t)+[0,0,-.05],43,-2),(tr+.30,w_(.10,-2.05,1.60),lambda t: vf(t)*.6+cz(t)*.4,50,5),(P.dur,w_(.02,-1.85,1.62),lambda t: vf(t)*.7+cz(t)*.3,46,2)],foc=vf,fs=1.8,secousses=((ty+.06,.8),(tr,.8)),hand=.5); return P
def s08(X):
    P=scene(X,'soir',52,zone_place(rmin=1.0,rmax=11),seed=9); n=P.n; crepe_mats(); g=crepe_geo(.34); V=g.v.astype(float); r=random.Random(5); ms=[]
    for q in range(4): o=None; ms.append([crepe_onde(V,(.35*math.sin(t*8+q),.28*math.cos(t*7+q*2)),.10,t*14+q,.34) for t in P.t])
    pts=[]
    for i in range(76):
        for _ in range(60):
            x,y=r.uniform(-8,8),r.uniform(-7.5,13)
            if all(math.hypot(x-a,y-b)>1.05 for a,b in pts): break
        pts.append((x,y)); h=r.uniform(-.5,.9); q=i%4; o=bl.obj('cv%d'%i,bl.mesh('cv%d'%i,g)); bl.morph(o,ms[q]); a0=r.uniform(-12,12); bl.A.mats(o,[T(x,y,1.2+h+8.4*u-4.0*u*u)@RZ(a0*3)@RX(a0+lerp(20,380,ease(u,.05,1.0)))@S(1.+.2*(i%3)) for u in [t+.12 for t in P.t]])
    P.camk([(0,(1.2,-8.2,2.2),(0,1.5,3.6),66,10),(P.dur,(-.6,-7.2,6.4),(0,2.6,4.2),70,-6,'out')],foc=(0,-2.5,4.6),fs=4.,hand=.4); return P
# ------------------------------------------------------------------ s09 : Plume et sa bougie
def s09(X):
    P=scene(X,'soir',20,None or (lambda z=zone_place(((0,0,3.3),),rmin=3.6,rmax=9): z)(),seed=3,garde=((-52,9),)); n=P.n; mots=X.mots('a06'); t2=X.w('a06','Et'); t3=X.w('a06','elle')
    c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058)
    A=pose(yaw=-14,sR=4,oR=10,eR=20,sL=2,oL=10,eL=16,nz=8,nx=2,tx=0); B=pose(yaw=-14,ikR=(-.05,-.31,.30),elR=(-1.,-.1,-.35),aR=30,cR=20,sL=2,oL=11,eL=16,nz=10,nx=-3,ny=-4,tx=-4,tz=5)
    C1=pose(yaw=-14,sR=6,oR=13,eR=30,sL=8,oL=13,eL=30,nz=12,nx=-24,ny=5,tx=-6,hz=-.01); Dn=pose(yaw=-14,sR=2,oR=7,eR=10,sL=0,oL=7,eL=10,nz=4,nx=9,ny=-3,tx=8,hz=-.03)
    tr=min(t3+.55,P.dur-.55); Ps=suite(c,n,[(0,A),(.20,B,.30),(t2-.05,C1,.30),(tr,Dn,.45,'ez')],seed=1); Ws=anime(c,Ps,gap=.075)
    P.face(c,visage(dict(gx=0,gy=.05,ba=4,brow=.02,sm=.7,mw=.16),Voix(mots),clig=(.12,1.15,tr-.12,tr+.42),cles=((t2-.05,dict(gy=.85,gx=.05,ba=-7,brow=.10,sm=.1)),(tr,dict(gy=-.10,gx=-.45,ba=-10,brow=.0,sm=-.45,lid=.35)))))
    import allumoir as al; al.allumoir(P,c.Mb,al.temps(t2,t3))                          # quelqu'un essaie de l'allumer : deux petits coups, puis la flamme abandonne
    vf=P.pts(Ws,'head',(0,-.20,.27)); vb=P.pts(c.Mb,None,(0,0,.18))
    P.camk([(0,lambda t: vf(t)+[-.88,-4.3,.03],lambda t: vf(t)+[0,0,-.10],44,-6),(.40,lambda t: vf(t)+[-.50,-2.45,.02],lambda t: vf(t)+[0,0,-.10],43,0,'out'),(t2-.02,lambda t: vf(t)+[-.46,-2.35,.02],lambda t: vf(t)+[0,0,-.10],42,1),(t2+.22,lambda t: vb(t)+[-.62,-1.55,-.34],lambda t: vb(t)+[-.015,0,.045],31,4,'back'),(tr-.06,lambda t: vb(t)+[-.58,-1.45,-.34],lambda t: vb(t)+[-.015,0,.045],30,4),(tr+.20,lambda t: vf(t)+[-.16,-1.50,.10],lambda t: vf(t)+[.02,0,.10],42,-2,'back'),(P.dur,lambda t: vf(t)+[-.14,-1.42,.10],lambda t: vf(t)+[.02,0,.08],41,-2)],foc=lambda t: vb(t) if t2+.05<t<tr+.05 else vf(t),fs=1.4,secousses=((.36,.4),(t2+.20,.7)),hand=.6); return P
# ------------------------------------------------------------------ s10 : le lance-flammes
def s10(X):
    P=scene(X,'soir',12,zone_place(((0,0,4.4),),rmin=4.6),seed=6); n=P.n; t0=.42
    c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058)
    A=pose(yaw=6,sR=4,oR=12,eR=30,sL=4,oL=12,eL=30,nx=-3,tx=-3); B=pose(yaw=6,sR=14,oR=20,eR=74,sL=14,oL=20,eL=74,nx=10,tx=8,hz=-.10,gR=16,kR=24,gL=12,kL=22,qR=8,qL=8)
    Ps=suite(c,n,[(0,A),(t0-.12,B,.18)],seed=2)
    for i,p in enumerate(Ps): t=P.t[i]; k=ease(t,t0,t0+.15); p['x']+=.020*k*fx.noise1(t*26,1); p['nz']+=5*k*fx.noise1(t*21,2); p['ty']+=3*k*fx.noise1(t*17,3)+4*k
    pieds(c,Ps,dict(R=lambda t: (-.15,-.03,0),L=lambda t: (.16,.05,0)))
    Ws=anime(c,Ps,wind=lambda t,q: np.array([4+22*ease(t,t0,t0+.2),3+4*math.sin(t*7+q[2]),2+8*ease(t,t0,t0+.2)*math.sin(t*9)]))
    P.face(c,visage(dict(gx=0,gy=.05,ba=8,sm=.6,mw=.15),None,clig=(),cles=((t0-.14,dict(openL=.0,openR=.0,mouth='teeth',mo=.7,mw=.24,ba=14,brow=-.06)),)))
    M('laiton9','#c98a34',rough=.25,metal=1.); bu=join([tube([(-2.6,0,0),(-.30,0,0)],.055,16,'laiton9'),lathe([(.055,0),(.075,.02,.01),(.060,.10,.01),(.115,.30,.02),(.100,.30),(.05,.10)],24,'laiton9').ry(90).at(-.32,0,0),torus(.062,.014,20,8,'fonte').ry(90).at(-.9,0,0),torus(.062,.014,20,8,'fonte').ry(90).at(-.5,0,0),tube(smoothpts([(-.7,0,-.05),(-.8,.02,-.30),(-1.3,.05,-.45),(-2.6,.1,-.6)],24),.030,10,'fonte')]); o=bl.obj('buse',bl.mesh('buse',bu)); bl.A.mats(o,[T(-.58-.9*(1-back(t,.02,.30))+.02*fx.noise1(t*30,5)*(t>t0),-.10,1.98)@RY(2+1.2*fx.noise1(t*25,6)*(t>t0)) for t in P.t])
    F0=lambda t: np.array([0,-.1,1.32]); P.camk([(0,(.70,-3.05,1.30),(-.28,0,1.52),50,4),(t0-.02,(.62,-2.9,1.30),(-.24,0,1.54),49,3),(t0+.20,(.50,-2.45,1.22),(-.10,0,1.60),55,-6,'back'),(P.dur,(.30,-2.0,1.20),(-.04,0,1.60),58,-8)],foc=F0,fs=2.6,secousses=((t0,1.6,.6),),trem=.0,hand=.6)
    tip=np.array([-.55,-.10,1.985]); fc=np.array([0,-.25,1.27])
    def cache(i,q): cp=P.camM[i][:3,3]; d=fc-cp; L=np.linalg.norm(d); d=d/L; w=(q-cp)@d; o=np.linalg.norm(q-cp-w*d); return 1. if w>L+.45 else float(ss(.30,.62,o/max(w/L,.3)))
    feu_bouffees(110,lambda r,t: tip+np.array([0,r.uniform(-.03,.03),r.uniform(-.03,.03)]),lambda r,q,t: (r.uniform(7.5,10.5),r.uniform(-1.1,1.1),r.uniform(-.5,1.5)),n,seed=2,size=(.10,.16),grow=4.2,life=(.30,.52),t0=t0-.02,t1=P.dur+.05,drag=.88,up=2.2,cache=cache)
    feu_bouffees(46,lambda r,t: np.array([r.uniform(-.35,.45),r.uniform(-.05,.35),r.uniform(1.72,2.0)]),lambda r,q,t: (r.uniform(.8,2.6),r.uniform(-.7,.7),r.uniform(1.2,3.4)),n,seed=3,size=(.14,.24),grow=2.4,life=(.32,.6),t0=t0+.08,t1=P.dur+.05,drag=.93,up=2.5,cache=cache)
    fx.braises(200,lambda r,t: (r.uniform(-1.,.6),r.uniform(-.4,.4),r.uniform(1.8,2.3)),lambda r,q,t: (r.uniform(1.5,5.),r.uniform(-1,.8),r.uniform(-.4,1.6)),n,seed=3,size=(.004,.012),t0=t0+.05,life=(.3,.9))
    for k,(e,q) in enumerate(((60,(-.55,-.55,2.05)),(75,(.7,-.45,2.2)),(40,(0,.7,2.1)))): l=bl.light('POINT','fj%d'%k,0,hx('#ff9a3c'),T(*q),shadow_soft_size=.25); fx.lumiere(l,[e*ease(t,t0,t0+.08)*(1+.25*fx.noise1(t*15,k)) for t in P.t])
    P.gf=lambda t: dict(flash=((1.,.62,.22),.75*ein(t,P.dur-.30,P.dur-.03,2)),bl=.06,th=1.5); return P
# ------------------------------------------------------------------ s11 : les sourcils
def s11(X):
    P=scene(X,'soir',12,zone_place(((0,0,4.4),),rmin=4.6),seed=6); n=P.n; ts=X.w('a07','Mes'); tsi=X.w('a07','si')
    c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058)
    A=pose(yaw=-4,sR=2,oR=10,eR=14,sL=2,oL=10,eL=14,nx=2,tx=2,hz=-.02); B=pose(yaw=-4,sR=2,oR=10,eR=14,sL=2,oL=10,eL=14,nx=-10,nz=-5,tx=0)
    Ps=suite(c,n,[(0,A),(ts-.10,B,.22),(tsi-.05,A,.25)],seed=5,vie=.6); Ws=anime(c,Ps,wind=lambda t,q: np.array([1.5+math.sin(t*3),1.5,.8]))
    P.face(c,visage(dict(soot=1.,bl=dict(l=0),br=dict(l=0),mouth='line',mw=.13,sm=-.1,gy=.05,openL=1.06,openR=1.06,shock=.15,freck=0),None,clig=(ts-.28,tsi+.18,tsi+.42),cles=((ts-.05,dict(gy=.95)),(tsi-.02,dict(gy=.0,sm=-.35,openL=.80,openR=.80,lid=.45)))))
    hf=[]; 
    for k,(x,y,z) in enumerate(((-.16,-.02,.60),(.15,.06,.60),(.02,.12,.66))): f=bl.obj('hfl%d'%k,P.D.fm,c.ob['head'],T(x,y,z)); hf.append(f); fx.flicker(f,n,T(x,y,z)@S(.55),seed=k,size=[max(0,1-t/(ts+.25*k)) for t in P.t])
    bouffees(26,lambda r,t: (r.uniform(-.6,.6),r.uniform(-.38,.55),r.uniform(.8,2.2)),lambda r,q,t: (q[0]*1.2+r.uniform(-.2,.6),q[1]*.6-.1,r.uniform(.3,.9)),n,mat='fumeeg',seed=5,size=(.26,.46),life=(.40,.95),t0=-.22,t1=.02,op=.92,up=.9,drag=.95)
    bouffees(9,lambda r,t: (r.uniform(-.15,.15),r.uniform(-.1,.1),1.80),lambda r,q,t: (r.uniform(-.05,.12),0,.55),n,mat='fumeeb',seed=9,size=(.07,.12),life=(.7,1.1),t0=.3,t1=P.dur,op=.8,up=.3)
    import sourcils as so; so.sourcils(P,c,Ws,so.temps(ts,X.w('a07','sourcils'),tsi))              # ses sourcils tombent en poussière : un sur « sourcils », l'autre sur « si »
    st=join([lock((0,0,0),(0,0,.10*q),(0,0,.24*q),.020*q,'eclat',6,4,.5).ry(a) for a,q in ((0,1),(90,1),(180,1),(270,1),(45,.5),(135,.5),(225,.5),(315,.5))]); M('eclat','#fff6d8',rough=1.,emi='#fff2c0',emi_k=9.,hz=False); o=bl.obj('eclat',bl.mesh('eclat',st),c.ex['boug']); bl.A.mats(o,[T(.05,-.075,.33)@RY(60*t)@S(max(1e-3,.62*math.sin(math.pi*min(1,max(0,(t-.52)/.38))))) for t in P.t])
    vf=P.pts(Ws,'head',(0,-.20,.24)); vb=P.pts(c.Mb,None,(0,0,.22)); P.camk([(0,lambda t: vb(t)+[.55,-1.45,-.10],lambda t: vb(t)+[0,0,0],36,6),(ts-.44,lambda t: vb(t)+[.42,-1.20,-.10],lambda t: vb(t)+[0,0,.0],34,3),(ts-.14,lambda t: vf(t)+[.06,-1.48,.06],lambda t: vf(t)+[0,0,.08],39,0,'back'),(P.dur,lambda t: vf(t)+[.02,-1.25,.05],lambda t: vf(t)+[0,0,.05],38,0)],foc=lambda t: vb(t) if t<ts-.33 else vf(t),fs=1.8,hand=.5); return P
# ------------------------------------------------------------------ s12 : personne... sauf Yvon
def s12(X):
    P=scene(X,'soir',0,seed=6,garde=((-52,9),)); n=P.n; ty=X.w('a08','Sauf',-.02); D=P.D; foule(D,14,zone_place(((0,0,4.0),),rmin=4.2),12)
    c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058); yv=Char('yvon',yvon); head_candle(yv,None,True,seed=5)
    A=pose(sR=128,oR=26,eR=36,sL=4,oL=9,eL=16,nz=-5,ny=6,nx=-2); A2=pose(sR=122,oR=34,eR=30,sL=4,oL=9,eL=16,nz=6,ny=4,nx=-2); B=pose(sR=0,oR=6,eR=8,sL=0,oL=6,eL=8,nx=16,tx=9,hz=-.03,nz=-6); C1=pose(sR=6,oR=14,eR=30,sL=0,oL=4,eL=10,nx=-12,nz=22,ny=-3,tx=-3,ty=-5)
    Ps=suite(c,n,[(0,A),(.18,A2,.18,'ez'),(.55,B,.40,'ez'),(ty+.10,C1,.24)],seed=3); 
    for i,p in enumerate(Ps): t=P.t[i]; k=math.exp(-max(0,t-ty-.16)*7)*(t>ty+.16); p['x']-=.05*k; p['hz']-=.05*k; p['ty']-=6*k
    Ws=anime(c,Ps); P.face(c,visage(dict(sm=1.,mw=.18,ba=-2,brow=.04,mouth='open',mo=.4),None,clig=(1.05,),cles=((.42,dict(mouth='line',mo=0,sm=.1,mw=.13)),(.62,dict(gy=-.6,sm=-.5,ba=-13,brow=.03,lid=.3)),(ty+.16,dict(gy=.15,gx=.75,ba=-3,brow=.12,sm=.4,lid=0,mouth='o',mo=.4,mw=.14,openL=1.12,openR=1.12)))))
    # trois habitants lui tournent le dos, l'un après l'autre
    for k,(x,y,tt,q) in enumerate(((-.98,1.05,.30,1),(1.06,1.25,.52,7),(-.36,1.95,.70,8),(.55,2.1,.84,10))):
        m,top=D.hab[q]; r=bl.obj('dos%d'%k,m); a0=0 if k%2 else 8; sg=1 if x>0 else -1; bl.A.mats(r,[T(x,y,.05*math.sin(math.pi*min(1,max(0,(t-tt)/.20))))@RZ(a0+sg*172*back(t,tt,tt+.24,1.4)) for t in P.t]); cb=bl.obj('cbd%d'%k,D.cb[k],r,T(0,0,top+.12)); f=bl.obj('fpd%d'%k,D.fm,r,T(0,0,top+.432)@S(1.15)); fx.flicker(f,n,T(0,0,top+.432)@S(1.15),seed=k)
    # Yvon surgit de la droite, la main sur l'épaule
    I=pose(x=3.2,y=.10,yaw=-12,sR=40,oR=60,eR=20,sL=20,oL=20,eL=60,ty=8); Jy=pose(x=.80,y=.10,yaw=-12,ikR=(-.62,-.16,.60),elR=(-.5,.6,-.2),sL=20,oL=22,eL=86,nz=-14,ny=-7,nx=3,ty=-4); Py=suite(yv,n,[(0,I),(ty-.10,Jy,.34)],seed=8); Wy=anime(yv,Py,soft_=('mous','jaw'),souple=.25); yv.face(happy=1.); P.face(yv,visage(dict(happy=1.),None))
    vf=P.pts(Ws,'head',(0,-.2,.20)); bl.light('POINT','cle',16,hx('#ffe2bf'),T(-1.3,-2.0,1.9),shadow_soft_size=.4)
    P.camk([(0,(.10,-3.3,1.22),(0,0,1.30),46,-3),(ty-.12,(.02,-2.75,1.25),(0,0,1.28),44,0),(ty+.16,(.34,-3.05,1.28),(.40,0,1.34),53,4,'back'),(P.dur,(.36,-2.92,1.28),(.41,0,1.35),52,3)],foc=vf,fs=2.2,secousses=((ty+.16,1.2),(.42,.25,.2),(.62,.25,.2),(.80,.25,.2)),hand=.5); return P
# ------------------------------------------------------------------ s14 : tu retournes
def deux_au_stand(X,P,E,crepe=True,plx=.46,plz=.36,yvx=-.40):
    """Yvon et Plume derrière le comptoir"""
    c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058); yv=Char('yvon',yvon); head_candle(yv,None,True,seed=5); return c,yv,E@T(plx,.88,plz),E@T(yvx,.92,.35)
def s14(X):
    P=scene(X,'soir',12,zone_place(((-5.6,6.4,3.6),(-3.4,2.6,2.6)),rmin=3.),seed=7,pl=dict(sign=False)); n=P.n; E=P.D.et; crepe_mats(); tr=X.w('y01','tu',-.10); c,yv,Oc,Oy=deux_au_stand(X,P,E); w_=lambda x,y,z: (E@np.array([x,y,z,1]))[:3]
    H0=(.36,-.56,.36); by=dict(sR=4,oR=20,eR=60,tx=5); A=pose(ikL=H0,nz=24,nx=2,ny=-3,**by); A2=pose(ikL=H0,nz=14,nx=-3,ny=4,**by); B1=pose(ikL=(.36,-.54,.24),nz=16,nx=8,**{**by,'tx':9}); B2=pose(ikL=(.36,-.54,.52),nz=20,nx=-12,**{**by,'tx':-2}); C1=pose(ikL=(.36,-.54,.40),nz=24,nx=-14,**{**by,'tx':-1})
    Py=suite(yv,n,[(0,A),(X.w('y01','petit',-.10),A2,.3),(tr-.22,B1,.18,'ez'),(tr-.03,B2,.13),(tr+.25,C1,.4)],seed=3); barbe(P,Py,Voix(X.mots('y01')),13.); tp_=X.w('y01','petit',-.10); hu=lambda t: ease(t,.10,.35)*(1-ease(t,tp_-.10,tp_+.12)); sec=lambda t,d=0.: hu(t)*math.sin(2*math.pi*2.3*t-d)      # il secoue la poêle en parlant, s'arrête sur « petit… », puis retourne
    for p_,t in zip(Py,P.t): p_['ikL']=np.asarray(p_['ikL'],float)+np.array([.012*sec(t,1.2),.058*sec(t),.016*abs(sec(t))])
    Wy=anime(yv,Py,M0=Oy,soft_=('mous','jaw'),souple=.35)
    P.face(yv,visage(dict(gx=.55,gy=.05,brow=.0),None,clig=(.7,2.1),cles=((X.w('y01','petit',-.05),dict(happy=0,gx=.6,brow=.06)),(tr-.05,dict(gy=.8,gx=.35,brow=.10)))))
    Ac=pose(sR=30,oR=10,eR=70,sL=30,oL=10,eL=70,nz=-22,nx=3,tx=6); Bc=pose(sR=34,oR=12,eR=76,sL=34,oL=12,eL=76,nz=-14,nx=-20,tx=-1); Pc=suite(c,n,[(0,Ac),(tr-.02,Bc,.35)],seed=6); Wc=anime(c,Pc,M0=Oc); P.face(c,visage(dict(gx=-.6,gy=-.05,sm=.1,mw=.12,ba=-4),None,clig=(1.2,),cles=((tr,dict(gy=.9,gx=-.35,brow=.12,mouth='o',mo=.35,mw=.15,openL=1.12,openR=1.12,shock=.2)),)))
    po=bl.obj('poele',bl.mesh('poele',ville.poele())); hd=np.array([(w['handL']@np.array([0,-.02,-.10,1]))[:3] for w in Wy]); fw=Oy[:3,:3]@np.array([0,-1.,0]); az=math.degrees(math.atan2(-fw[0],fw[1])); tl=[lerp(0,-14,ease(t,tr-.22,tr-.08))+lerp(0,24,ease(t,tr-.08,tr+.02))-10*ease(t,tr+.1,tr+.5) for t in P.t]; Mp=[T(*hd[i])@RZ(az)@RX(tl[i])@RZ(180)@T(0,-.74,-.07) for i in range(n)]; bl.A.mats(po,Mp)
    g=crepe_geo(.27); V=g.v.astype(float); o=bl.obj('crepev',bl.mesh('crepev',g)); Ms=[];Vs=[]; z0=None; ce=w_(-.02,-1.02,1.86)-w_(0,0,0)+w_(0,0,0)
    for i,t in enumerate(P.t):                                                 # vraie vitesse, puis ralenti à l'apogée
        m=Mp[i]@T(.018*sec(t,2.1),.050*sec(t,.9),.035)@RZ(14*sec(t,1.5)); k=t-tr+.02
        if k<0: Ms.append(m); Vs.append(crepe_onde(V,(0,0),.02+.03*abs(math.sin(t*3))+.05*abs(sec(t,.9)),t*5,.27)); continue
        if z0 is None: z0=m[:3,3].copy()
        s=.22*eout(k,0,.22,2)/.22 if k<.22 else 1+.09*(k-.22); s=min(s,1.16); q=z0+(ce-z0)*np.array([s,s,1.])*min(1.,s) if s<1 else ce+np.array([0,0,.03*(s-1)]); a=200*min(1,k/.22)*.9+58*max(0,k-.22); Ms.append(T(*q)@RZ(az+14)@RX(a)); Vs.append(crepe_onde(V,(.30*math.sin(k*2.6+.6),.22*math.cos(k*2.2)),.13,k*4.5,.27))
    bl.A.mats(o,Ms); bl.morph(o,Vs); cz=lambda t: np.array([np.interp(t,P.t,[m[q,3] for m in Ms]) for q in range(3)])
    fx.par_image('vapc',[vapeur(Ms[i][:3,3]+[0,0,.05],.10+.20*ease(t,0,.3),4,17,t,W=.26) if t<tr-.04 else None for i,t in enumerate(P.t)])                          # la crêpe fume
    lisere(E); bl.light('POINT','auv',22,hx('#ffd9a8'),E@T(0,-.35,2.35),shadow_soft_size=.3); bl.light('POINT','auv2',24,hx('#fff0dc'),E@T(.8,-1.9,1.9),shadow_soft_size=.4); bk=bl.light('POINT','contre',0,hx('#ffb14a'),E@T(-.1,-.35,2.15),shadow_soft_size=.15); fx.lumiere(bk,[55*ease(t,tr,tr+.25) for t in P.t])
    fx.braises(120,lambda r,t: ce+np.array([r.uniform(-.7,.7),r.uniform(-.3,.5),r.uniform(-.6,.4)]),lambda r,q,t: (r.uniform(-.1,.1),r.uniform(-.1,.1),r.uniform(-.02,.14)),n,seed=4,size=(.002,.005),life=(1.,2.),grav=-.02,swirl=.25)
    vy=P.pts(Wy,'head',(0,-.2,.22)); vc=P.pts(Wc,'head',(0,-.2,.24)); md=lambda t: (vy(t)*.55+vc(t)*.45)
    P.camk([(0,w_(.62,-2.55,1.72),lambda t: md(t)+[0,0,-.02],44,-3),(tr-.24,w_(.30,-2.25,1.70),lambda t: md(t)+[0,0,-.03],42,0),(tr+.22,w_(.05,-2.10,1.62),lambda t: cz(t)*.6+md(t)*.4,42,5,'back'),(P.dur,w_(-.16,-1.98,1.60),lambda t: cz(t)*.7+md(t)*.3,38,9)],foc=lambda t: L3(vy(t),cz(t),ease(t,tr,tr+.2)) if t<tr+.75 else L3(cz(t),vc(t),ease(t,tr+.75,tr+1.05)),fs=1.5,secousses=((tr,.7),),hand=.4); return P
# ------------------------------------------------------------------ s15 : il parlait des crêpes
def crepe_drape(V,a,r=.27,rc=.058,h=.36):
    """crêpe posée sur la bougie : a = 0 plate, 1 retombée"""
    x,y=V[:,0],V[:,1]; q=np.hypot(x,y); th=np.arctan2(y,x); o=V.copy(); u=np.clip((q-rc)/(r-rc),0,1); fo=1+.22*np.sin(4*th+.6)*u; ang=a*1.32*ss(0,.35,u); L=(q-rc).clip(0); rr=np.minimum(q,rc)+L*np.cos(ang)*fo; z=-L*np.sin(ang)*(1+.10*np.sin(4*th+.6)); k=np.where(q>1e-6,rr/np.maximum(q,1e-6),1.); o[:,0]=x*k; o[:,1]=y*k; o[:,2]+=z; return o
def s15(X):
    P=scene(X,'soir',12,zone_place(((-5.6,6.4,3.6),(-3.4,2.6,2.6)),rmin=3.),seed=7,pl=dict(sign=False)); n=P.n; E=P.D.et; crepe_mats(); c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058); O=E@T(.10,.88,.36); w_=lambda x,y,z: (E@np.array([x,y,z,1]))[:3]; te=X.w('a09','Enfin'); tj=X.w('a09','je'); tc=.30
    A=pose(sR=30,oR=10,eR=70,sL=30,oL=10,eL=70,nz=-4,nx=-14,tx=0); B=pose(sR=28,oR=10,eR=66,sL=28,oL=10,eL=66,nz=0,nx=6,tx=5,hz=-.05); C1=pose(sR=20,oR=9,eR=56,sL=20,oL=9,eL=56,nz=9,nx=1,ny=-5,tx=4); Ps=suite(c,n,[(0,A),(tc,B,.14),(tc+.22,pose(sR=28,oR=10,eR=66,sL=28,oL=10,eL=66,nz=0,nx=-12,tx=0),.3),(te-.10,C1,.35)],seed=2); Ws=anime(c,Ps,M0=O)
    P.face(c,visage(dict(gy=.9,mouth='o',mo=.4,mw=.15,openL=1.1,openR=1.1,brow=.1),Voix(X.mots('a09'),.8) if False else None,clig=(tc+.03,te-.12,tj+.55),cles=((tc,dict(mouth='wavy',mw=.14,gy=.2,brow=.0)),(tc+.25,dict(gy=1.,gx=0,mouth='line',sm=-.1,mw=.12,openL=1.,openR=1.)),(te-.06,dict(gy=.02,gx=-.02,ba=-4,sm=.5,mw=.14)),(tj+.05,dict(sm=.1,ba=2,bl=dict(z=.10,a=-10),br=dict(z=.0,a=4),lid=.25)))))
    g=crepe_geo(.27); V=g.v.astype(float); o=bl.obj('crepev',bl.mesh('crepev',g)); Ms=[];Vs=[]
    for i,t in enumerate(P.t):
        m=c.Mb[i]@T(0,0,.405); a=0 if t<tc else elast(t,tc,tc+.30); k=max(0,tc-t); Ms.append(m@T(0,0,4.6*k+3*k*k)@RX(-260*k)@RZ(12)); Vs.append(crepe_drape(crepe_onde(V,(.12*math.sin(t*9),0),.06*(1-min(1,a)),t*16,.27),max(0,min(1.12,a))))
    bl.A.mats(o,Ms); bl.morph(o,Vs)
    lisere(E); l=bl.light('POINT','auv',22,hx('#ffd9a8'),E@T(0,-.35,2.35),shadow_soft_size=.3); l2=bl.light('POINT','auv2',24,hx('#fff0dc'),E@T(-.9,-1.6,1.9),shadow_soft_size=.4); l3=bl.light('POINT','froid',0,hx('#7f9dff'),E@T(1.1,-1.0,1.9),shadow_soft_size=.3); q=lambda t: ease(t,te,tj+.5); fx.lumiere(l,[22*(1-.75*q(t)) for t in P.t]); fx.lumiere(l2,[24*(1-.55*q(t)) for t in P.t]); fx.lumiere(l3,[16*q(t) for t in P.t])
    vf=P.pts(Ws,'head',(0,-.2,.24)); P.camk([(0,w_(.35,-1.75,1.95),lambda t: vf(t)+[0,0,.22],46,-4),(te-.10,w_(.28,-1.60,1.86),lambda t: vf(t)+[0,0,.20],44,-2),(tj+.15,w_(.10,-1.02,1.72),lambda t: vf(t)+[0,0,.05],40,2,'ez'),(P.dur,w_(.08,-.92,1.72),lambda t: vf(t)+[0,0,.04],38,2)],foc=vf,fs=1.8,secousses=((tc,.9),),hand=.45); P.gf=lambda t: dict(exp=P.p['exp']*(1-.22*q(t))); return P
# ================================================================== la règle (jour)
JOUR=dict(w=dict(lamp=(-138,42),se=4.4),az=-138,garde=())
# ------------------------------------------------------------------ s16 : une seule règle
def s16(X):
    P=scene(X,'jour',16,zone_place(((4.0,4.6,2.6),),rmin=3.),seed=9,**JOUR); n=P.n; S_=T(4.4,5.4,0)@RZ(-16); w_=lambda x,y,z: (S_@np.array([x,y,z,1]))[:3]; tr=X.w('b01','une',-.06); to=X.w('b01','On',-.06); tj=X.w('b01','Jamais',-.05)
    c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058); O=S_@T(-.90,-.22,0)
    A=pose(yaw=10,sL=62,oL=58,eL=14,sR=4,oR=12,eR=24,nz=14,nx=-4,ny=-4,tx=-2,tz=8); B=pose(yaw=10,sL=70,oL=62,eL=8,sR=4,oR=12,eR=24,nz=26,nx=-16,ny=-5,tx=-4,tz=12); C1=pose(yaw=4,sL=4,oL=10,eL=18,sR=54,oR=34,eR=112,nz=2,nx=7,ny=3,tx=6,hz=-.03)
    Ps=suite(c,n,[(0,A),(tr,B,.2),(tj-.05,C1,.16)],seed=4); Ws=anime(c,Ps,M0=O); P.face(c,visage(dict(gx=0,gy=.0,ba=3,sm=.4,mw=.16),Voix(X.mots('b01')),clig=(.5,to-.1),cles=((tr,dict(gx=.6,gy=.5)),(to,dict(gx=.2,gy=.1,ba=9)),(tj-.05,dict(gx=0,gy=.0,ba=15,brow=-.05,lid=.35,openL=.86,openR=.86,sm=-.4)))))
    from panneau_vif import panneau_vif; panneau_vif(P,S_,tr+.12,to+.045,bl.bpy.data.objects.get('panneau'))
    vf=P.pts(Ws,'head',(0,-.2,.24)); q=lambda t: ease(t,tj-.05,tj+.06); l=bl.light('POINT','dessous',0,hx('#ffcf9a'),shadow_soft_size=.12); bl.A.mats(l,[T(*(vf(t)+[-.10,-.42,-.55])) for t in P.t]); fx.lumiere(l,[9*q(t) for t in P.t])
    P.camk([(0,w_(-.75,-4.5,1.25),w_(-4.6,0,2.4),46,10),(.24,w_(-.58,-4.2,1.25),w_(-.44,0,1.64),44,-3,'out'),(tr-.05,w_(-.46,-3.9,1.25),w_(-.42,0,1.66),43,-3,'lin'),(tr+.06,w_(-.10,-2.55,1.62),w_(-.02,0,2.20),41,3,'back'),(to-.05,w_(-.08,-2.42,1.64),w_(-.02,0,2.22),41,3,'lin'),(to+.06,w_(.14,-1.22,2.22),w_(.0,0,2.43),40,-8,'back'),(tj-.05,w_(.12,-1.14,2.24),w_(.0,0,2.44),40,-8,'lin'),(tj+.06,lambda t: vf(t)+[-.05,-1.10,-.20],lambda t: vf(t)+[0,0,.05],38,5,'back'),(P.dur,lambda t: vf(t)+[-.04,-.98,-.20],lambda t: vf(t)+[0,0,.05],37,5)],fs=2.6,secousses=((tr+.06,.7,.3),(to+.06,1.,.3),(tj+.06,1.5,.4)),hand=.3)
    P.gf=lambda t: dict(exp=P.p['exp']*(1-.42*q(t)),sat=1.12+.10*q(t)); return P
# ------------------------------------------------------------------ s17 : même sur sa soupe
def s17(X):
    P=scene(X,'jour',14,zone_place(((0,0,3.4),),rmin=3.6),seed=4,**JOUR); n=P.n; ts=X.w('b02','soupe',-.06); a=np.zeros((64,64,3),np.uint8); a[:]=(250,242,226); a[:32,:32]=(204,52,44); a[32:,32:]=(204,52,44); a[:32,32:]=(232,150,138); a[32:,:32]=(232,150,138); Tx('vichy',a)
    M('vichy','#ffffff',rough=.8,sheen=.2,tex='vichy',uvs=5.); M('soupe','#d9792a',rough=.2,coat=.6); [M(k,h,rough=.45,coat=.12,wax=True) for k,h in (('skinR1','#ee8f6c'),('skinR2','#e8694a'),('skinR3','#d93a26'))]
    tb=bl.obj('table',bl.mesh('table',join([box(4.2,.80,.05,.02,2,'bois').at(0,0,.78),box(3.9,.84,.012,.004,1,'vichy').at(0,-.01,.812),box(3.9,.012,.24,.004,1,'vichy').at(0,-.43,.69)]+[box(.09,.09,.76,.02,1,'boisf').at(x,y,.38) for x in (-1.95,1.95) for y in (-.3,.3)]))); 
    bo=bl.mesh('bol',join([lathe([(0,0),(.075,0,.01),(.150,.090,.04),(.156,.094,.004),(.146,.090,.004),(.10,.05,.03),(0,.045)],30,'shirt'),cyl(.142,.004,.0,30,'soupe').at(0,0,.078),*[sphere(.016,8,h).at(x,y,.084) for x,y,h in ((.05,.03,'fl_org'),(-.06,.02,'leaf2'),(.0,-.07,'fl_org'),(-.02,.08,'leaf2'))],tube([(.10,-.05,.10),(.26,-.12,.19)],.010,8,'silver')])); X3=(-1.02,0,1.02); [bl.obj('bol',bo,M=T(x,-.13,.818)@RZ(20*x)) for x in X3]
    Q=(dict(seed=44,skin='skinR1',fem=True,hair='carre',hairc='chatain',hat='foulard',hatc='ciel',top='moutarde' if 'moutarde' in PAL else 'creme',vest='gilet',vestc='foret',skirt=True,botc='rouille',beard=False,glasses=False),dict(seed=51,skin='skinR2',fem=False,hair='court',hairc='roux',hat='casquette',hatc='foret',top='ciel',vest='gilet',vestc='rouille',skirt=False,botc='brun',beard=True,glasses=False),dict(seed=63,skin='skinR3',fem=False,hair='court',hairc='noir',hat='melon',hatc='rouge',top='creme',vest='gilet',vestc='prune',skirt=False,botc='noir',beard=False,moust=False,glasses=False)); r=random.Random(2)
    for k,(x,q) in enumerate(zip(X3,Q)):
        c=Char('mang%d'%k,habitant,**{**q,'w':1.,'h':1.,'face':dict(irisc='#4a2f1a',iris2='#b9843a',lash=1. if q['fem'] else 0.)}); head_candle(c,None,True,seed=k); f=(.35,.6,1.)[k]; Ps=suite(c,n,[(0,pose(x=x,y=.62,z=-.10,sR=24,oR=6,eR=62,sL=24,oL=6,eL=62,nx=12,tx=8,nz=(8,-4,-6)[k])),(ts-.05,pose(x=x,y=.62,z=-.10,sR=30,oR=12,eR=70,sL=30,oL=12,eL=70,nx=4,tx=10,nz=(8,-4,-6)[k]),.2)],seed=k)
        for i,p in enumerate(Ps): t=P.t[i]; p['nz']+=3.4*f*fx.noise1(t*31,k); p['nx']+=2.*f*fx.noise1(t*27,k+4); p['x']+=.006*f*fx.noise1(t*33,k+8)
        anime(c,Ps,soft_=()); P.face(c,visage(dict(gx=(.3,0,-.1)[k],gy=-.35,ba=(-13,-15,-20)[k],brow=.05,blush=1.2,sweat=.35+.2*k,tear=(0,.3,.9)[k],mouth='wavy',mw=(.12,.15,.17)[k],openL=(1.,.8,1.15)[k],openR=(1.,.55,1.15)[k],lid=(.2,.4,0)[k],shock=(0,0,.35)[k]),None))
    bouffees(66,lambda r,t: (X3[r.randrange(3)]+r.uniform(-.09,.09),-.13+r.uniform(-.06,.06),.93),lambda r,q,t: (r.uniform(-.06,.06),r.uniform(-.04,.04),r.uniform(.35,.6)),n,mat='fumeeb',seed=3,size=(.035,.06),grow=2.0,life=(.5,.9),t0=-.7,t1=P.dur,op=.20,up=.35,drag=.98)
    for s in (-1,1): bouffees(16,lambda r,t: (1.02+s*.27,.60,1.36),lambda r,q,t: (s*r.uniform(1.8,2.6),r.uniform(-.2,.2),r.uniform(.3,.8)),n,mat='fumeeb',seed=20+s,size=(.030,.050),grow=3.2,life=(.28,.45),t0=ts,t1=P.dur,op=.9,up=1.2,drag=.88)
    P.camk([(0,(-1.95,-2.0,1.34),(-1.15,.5,1.18),40,-7),(ts-.08,(.45,-1.95,1.28),(.62,.5,1.16),40,3,'lin'),(ts+.09,(.94,-1.30,1.16),(1.02,.5,1.22),37,7,'back'),(P.dur,(.96,-1.18,1.16),(1.02,.5,1.23),36,7)],foc=lambda t: np.array([min(1.02,-1.0+2.1*t/max(.1,ts)),.42,1.2]),fs=2.,secousses=((ts+.09,.9,.3),),hand=.5); return P
# ------------------------------------------------------------------ s18 : le prof de flûte est en prison
def temps_piece(tp):
    """(coup de tampon, flûte qui se décroche), partagé avec le son"""
    return tp+.25,tp+.50
def s18(X):
    P=Plan('s18',X.dur,'noir',W=W_,H=H_,spp=SP); n=P.n; tp=X.w('b03','prison',-.08); tb=.17
    for g,m in ((mur(3.6,3.4,seed=2),T(0,1.75,0)),(mur(2.0,3.4,seed=3),T(-1.35,1.02,0)@RZ(90)),(mur(2.0,3.4,seed=4),T(1.35,1.02,0)@RZ(-90)),(mur(2.2,3.4,seed=5),T(2.03,-.02,0)),(mur(1.6,3.4,seed=6),T(-1.73,-.02,0)),(mur(7,6,.12,7,.9,.62).rx(-90),T(0,-3.4,0))): bl.obj('mur',bl.mesh('mur%d'%len(g.v),g),M=m)
    M('fenj','#dfe9ff',rough=1.,emi='#cfe0ff',emi_k=5.,hz=False); bl.obj('fen',bl.mesh('fen',join([box(.62,.05,.50,.02,1,'fenj')]+[cyl(.018,.56,.004,10,'fonte').at(x,-.05,-.28) for x in (-.2,-.07,.07,.2)]+[box(.78,.12,.08,.02,1,'pierre9').at(0,-.03,z) for z in (-.29,.29)])),M=T(-.45,1.66,2.35))
    ba=bl.obj('barreaux',bl.mesh('barreaux',join([cyl(.030,2.7,.004,14,'fonte').at(-.79+.316*i,0,.02) for i in range(6)]+[box(1.86,.075,.055,.008,1,'fonte').at(0,0,z) for z in (.22,1.02,2.45)]+[soft(.20,.12,.28,.03,'dsteel',6).at(.62,-.02,1.02),cyl(.028,.02,.002,16,'brass').rx(90).at(.62,-.085,1.05)]))); bl.A.mats(ba,[T(-1.95*(1-ein(t,-.05,tb,2))+.03*math.exp(-9*max(0,t-tb))*math.sin(60*(t-tb))*(t>=tb),0,0) for t in P.t])
    c=Char('flutiste',flutiste,moust=False); head_candle(c,None,True,seed=2); H=lambda s,z=.60: (s*.474,-.44,z)
    A=pose(y=.50,sR=20,oR=8,eR=30,sL=20,oL=8,eL=30,nx=6,tx=4); B=pose(y=.49,ikR=H(-1),ikL=H(1),nx=-3,ny=5,tx=7); B2=pose(y=.49,ikR=H(-1),ikL=H(1),nx=4,ny=-6,nz=26,tx=8)
    Ps=suite(c,n,[(0,A),(.34,B,.22),(tp-.14,B2,.25)],seed=3); Ws=anime(c,Ps,soft_=()); P.face(c,visage(dict(ba=-12,brow=.06,openL=1.12,openR=1.12,mouth='o',mo=.3,mw=.13,shock=.3),None,clig=(tb+.02,.95),cles=((.42,dict(mouth='wavy',mw=.15,tear=.55,shock=0.,ba=-17,gy=.0,gx=0)),(tp-.16,dict(gx=.95,tear=.9)))))
    M('ficelle','#c9a56a',rough=.9); et=fig_txt('piece',['PIÈCE À','CONVICTION','N° 1'],.50,.33,'#f4ead2','#7a1f1a')
    pl=join([box(.78,.05,1.02,.02,2,'bois').at(0,.03,0),box(.86,.03,1.10,.02,2,'boisf').at(0,.05,0),torus(.030,.008,18,8,'leather').ry(58).at(-.17,-.05,.094),et.at(0,-.006,-.25).ry(-2)]+[sphere(.014,10,'brass').at(x,-.015,z) for x in (-.34,.34) for z in (-.46,.46)]); o=bl.obj('piece',bl.mesh('piece',pl)); S3=T(1.50,-.17,1.40); tc,tf=temps_piece(tp); cog=lambda t: (t>=tc)*math.exp(-9*max(0,t-tc))
    MB=lambda t: S3@T(0,0,.51)@RY(9*math.exp(-3.2*max(0,t-tb))*math.sin(11*(t-tb))*(t>tb)+2.6*cog(t)*math.sin(34*(t-tc)))@RX(-3.*cog(t)*math.cos(30*(t-tc)))@T(0,0,-.51); bl.A.mats(o,[MB(t) for t in P.t])
    # ---- le tampon (cachet de cire), puis la flûte qui se décroche d'un côté
    ci=bl.obj('cire',bl.mesh('cire',join([lathe([(0,0),(.056,0,.012),(.050,.016,.010),(.034,.018,.004),(.030,.012,.004),(0,.012)],32,'seal')]+[sphere(.016,12,'seal').sc(1.3,1,.5).at(.052*math.cos(q),.052*math.sin(q),.004) for q in (.4,1.9,3.1,4.6)]).rx(90))); bl.A.mats(ci,[MB(t)@T(.20,-.012,-.40) for t in P.t]); bl.A.hide(ci,[1. if t>=tc else 0. for t in P.t])
    M('garde','#27406f',rough=.7,sheen=.4); M('gantg','#efe4cf',rough=.6,sheen=.3)
    tam=join([lathe([(0,0),(.062,0,.006),(.062,.030,.010),(.030,.046,.01),(0,.046)],32,'brass'),lathe([(0,.040),(.020,.040,.004),(.026,.10,.02),(.022,.17,.02),(.040,.215,.02),(.030,.250,.012),(0,.256)],26,'bois'),soft(.125,.105,.120,.045,'gantg',10).at(0,0,.150),*[soft(.030,.050,.105,.014,'gantg',8).at(-.045+.030*k,.062,.150) for k in range(4)],cyl(.066,.05,.012,26,'gantg').rx(-62).at(.012,-.085,.185),tube([(.015,-.105,.195),(.06,-.40,.36),(.16,-1.10,.80)],.074,24,'garde'),*[sphere(.011,12,'brass').at(.07,-.17-.055*k,.300+.03*k) for k in range(2)]]).rx(90); ot=bl.obj('tampon',bl.mesh('tampon',tam))
    ut=lambda t: ein(t,tc-.12,tc,2.2) if t<tc+.08 else 1-ease(t,tc+.08,tc+.30); bl.A.mats(ot,[MB(t)@T(.20+.34*(1-ut(t)),-.030-.95*(1-ut(t)),-.40-.50*(1-ut(t)))@RZ(-16*(1-ut(t))) for t in P.t]); bl.A.hide(ot,[1. if tc-.14<t<tc+.32 else 0. for t in P.t])
    th=58.; om=0.; TH=[]                                                        # pendule amorti : 58° au clou, puis elle bascule et se balance sous la bride de gauche
    for t in P.t:
        for _ in range(8):
            if t>=tf: om+=(2350*math.sin(math.radians(th))-3.2*om)/(8*FPS); th+=om/(8*FPS)
        TH.append(th)
    of=bl.obj('flute',bl.mesh('flutep',flute())); bl.A.mats(of,[MB(t)@T(-.17,-.052,.094)@RY(TH[i])@T(0,0,.20) for i,t in enumerate(P.t)])
    br=bl.obj('bride',bl.mesh('bride',torus(.030,.008,18,8,'leather').ry(58))); bl.A.mats(br,[MB(t)@T(.17,-.05,.306) if t<tf else MB(tf)@T(.17+.9*(t-tf),-.05-1.6*(t-tf),.306+1.5*(t-tf)-4.9*(t-tf)**2)@RX(900*(t-tf))@RY(600*(t-tf)) for t in P.t])
    for k,(e,h,q,s,fk) in enumerate(((52,'#ff9d4a',(-1.15,-.95,2.15),.12,1),(34,'#ffb168',(1.05,-1.25,2.25),.15,1),(46,'#9fc0ff',(-.30,1.25,2.35),.25,0),(12,'#ffd9b0',(.1,-1.7,1.0),.4,0),(26,'#ffe6c4',(1.15,-1.7,1.75),.2,0))): l=bl.light('POINT','l%d'%k,e,hx(h),T(*q),shadow_soft_size=s); fx.lumiere(l,[e*(1+.16*fk*fx.noise1(t*10,k)) for t in P.t])
    bouffees(18,lambda r,t: (r.uniform(-.9,.9),r.uniform(-.2,.2),r.uniform(.0,.15)),lambda r,q,t: (r.uniform(-.8,.8),r.uniform(-1.2,.2),r.uniform(.1,.5)),n,mat='poussiere',seed=6,size=(.08,.16),life=(.5,.9),t0=tb,t1=tb+.05,op=.5)
    vf=P.pts(Ws,'head',(0,-.2,.22)); P.camk([(0,(-.55,-2.55,1.30),(0,.4,1.36),46,-7),(tb+.02,(-.42,-2.35,1.28),(0,.4,1.36),46,-5,'lin'),(tp-.10,(-.12,-1.95,1.30),lambda t: vf(t)+[.02,0,.04],43,-2),(tp+.12,(1.36,-2.35,1.36),(1.50,-.15,1.40),41,4,'back'),(P.dur,(1.40,-2.12,1.36),(1.50,-.15,1.39),40,3)],foc=lambda t: vf(t) if t<tp else np.array([1.5,-.18,1.4]),fs=2.2,secousses=((tb,2.,.4),(tp+.1,.5,.25),(tc,1.3,.22),(tf+.30,.4,.2)),hand=.4); return P
# ------------------------------------------------------------------ s19 : statue de cire
def s19(X):
    P=scene(X,'jour',18,zone_place(((0,0,3.),),rmin=3.2),seed=8,**JOUR); n=P.n; te=X.w('b04',"s'éteint",.05); td=X.w('b04','tu',-.05); tc=X.w('b04','cire',-.05)
    c=Char('boulanger',habitant,seed=30,skin='skin1',fem=False,hair='court',hairc='chatain',hat='toque',hatc='creme',top='ciel',vest='tablier',vestc='rouge',skirt=False,botc='brun',beard=False,moust=True,glasses=False,w=1.12,h=1.0,face=dict(irisc='#3a5f8a',iris2='#8fc7f0',lash=0.,blush=.7)); head_candle(c,None,True,seed=3)
    A=pose(yaw=8,sR=138,oR=26,eR=30,sL=20,oL=16,eL=70,nz=-6,ny=6,nx=-3,tx=-3); A2=pose(yaw=8,sR=128,oR=38,eR=22,sL=24,oL=18,eL=76,nz=6,ny=-4,nx=-4,tx=-3); B=pose(yaw=8,sR=112,oR=34,eR=60,sL=66,oL=26,eL=84,nz=3,nx=-17,ny=4,tx=-7,hz=-.02)
    Ps=suite(c,n,[(0,A),(.45,A2,.3,'ez'),(.90,A,.3,'ez'),(te+.06,B,.18)],seed=2)
    k0=int(td*FPS)+3; 
    for i in range(k0,n): Ps[i]=dict(Ps[k0])
    Ws=anime(c,Ps,soft_=()); fl=c.ex['flam']; fx.flicker(fl,n,T(0,0,c.ex['ch']+.012),seed=3,size=[1-ease(t,te-.02,te+.10)+0. for t in P.t],vel=[np.array([4.*ease(t,te-.16,te-.02),0,0]) for t in P.t]); bl.A.hide(fl,[1. if t<te+.10 else 0. for t in P.t])
    Mb=[]; tf=te+.16
    for i,t in enumerate(P.t):
        m=c.Mb[min(i,int(tf*FPS))].copy(); k=t-tf
        if k>0: m[2,3]-=min(.105,3.6*k*k) if k<.17 else .105-.022*abs(math.sin((k-.17)*20))*math.exp(-9*(k-.17)); 
        Mb.append(m)
    bl.A.mats(c.ex['boug'],Mb); W0=[1.12*ease(t,td,td+.62) for t in P.t]
    for o in c.ob.values(): bl.A.prop(o,'wax',W0)
    top=(c.Mb[int(te*FPS)]@np.array([0,0,c.ex['ch']+.02,1]))[:3]; bouffees(12,lambda r,t: top+np.array([r.uniform(-.01,.01),0,0]),lambda r,q,t: (r.uniform(.05,.25),0,r.uniform(.4,.7)),n,mat='fumeeb',seed=4,size=(.022,.036),grow=2.6,life=(.6,1.),t0=te+.05,t1=te+.55,op=.75,up=.25)
    # gouttes de cire au bout des doigts et du menton
    M('goutte','#f3e2b8',rough=.3,coat=.4); hd=Ws[k0]
    for j,(jn,of,l) in enumerate((('handR',(-.03,-.03,-.13),.13),('handR',(.04,-.02,-.13),.09),('handL',(0,-.05,-.13),.12),('head',(-.10,-.205,.02),.10),('head',(.07,-.205,.02),.07),('foreR',(0,-.09,-.12),.08))): q=(hd[jn]@np.array([*of,1]))[:3]; o=bl.obj('goutte',bl.mesh('gte',lathe([(0,-1),(.12,-.96,.05),(.20,-.80,.10),(.10,-.40,.1),(.16,0,.05),(0,.05)],14,'goutte'))); tg=td+.30+.06*j; bl.A.mats(o,[T(*q)@S(.11*min(1,3*ease(t,tg,tg+.15)),.11*min(1,3*ease(t,tg,tg+.15)),max(1e-3,l*back(t,tg,tg+.45,1.5))) for t in P.t]); bl.A.hide(o,[1. if t>tg else 0. for t in P.t])
    # le pigeon
    pg=bl.obj('pigeon',bl.mesh('pigeon',pigeon())); hz=(hd['head']@np.array([.20,.02,.435+.31,1]))[:3]; hb=(hd['handR']@np.array([0,0,-.02,1]))[:3]+np.array([0,0,.075]); z1=hb; bl.A.mats(pg,[T(*(z1+np.array([1.9,.5,1.5])*(1-eout(t,tc-.22,tc+.02,2))))@RZ(28-70*(1-ease(t,tc-.22,tc)))@RX(-26*(1-ease(t,tc-.1,tc+.06)))@S(1.,1.,1-.22*math.exp(-9*max(0,t-tc))*math.cos(28*(t-tc))*(t>tc)) for t in P.t]); bl.A.hide(pg,[1. if t>tc-.24 else 0. for t in P.t])
    vf=P.pts([Ws[min(i,k0)] for i in range(n)],'head',(0,-.2,.25)); a=lambda t: math.radians(lerp(-24,38,ease(t,td-.1,tc+.1))); rr_=lambda t: keys(t,[(0,(3.1,)),(te-.05,(2.75,)),(te+.10,(2.05,)),(td,(2.1,)),(td+.5,(2.7,)),(tc,(2.4,)),(P.dur,(2.15,))])[0] if False else np.interp(t,[0,te-.05,te+.10,td,td+.5,tc-.05,tc+.10,P.dur],[3.1,2.75,1.95,1.95,2.75,2.7,2.45,2.25])
    P.camera(lambda t: dict(p=np.array([math.sin(a(t))*rr_(t),-math.cos(a(t))*rr_(t),1.0+.25*ease(t,tc-.05,tc+.1)]),t=vf(t)*[1,.6,1]+np.array([0,0,lerp(.16,-.18,ease(t,td-.05,td+.4))+.34*ease(t,tc-.08,tc+.08)])+(hb-vf(t))*[.55,.55,0]*ease(t,tc-.08,tc+.08),fov=44,roll=lerp(-4,5,ease(t,te-.05,tc)),fs=2.2,foc=np.linalg.norm(vf(t)-np.array([math.sin(a(t))*rr_(t),-math.cos(a(t))*rr_(t),1.0]))),shake=lambda t: sh(t,te+.10,.8)+sh(t,tf+.17,.5,.25)+sh(t,tc,.4,.25),hand=.4)
    q=lambda t: ease(t,te,te+.25); P.gf=lambda t: dict(sat=1.12-.26*q(t),exp=P.p['exp']*(1-.12*q(t))); return P
# ------------------------------------------------------------------ s20 : tout interdit, même le vent
def coq_enchaine(M0,chaine=True):
    """tourelle, mât, coq (et sa chaîne, attachée au coq) ; renvoie (coq, matrice du coq)"""
    bl.obj('tour',bl.mesh('tour',tourelle()),M=M0); mt,cq=girouette(); Mm=M0@T(0,0,5.35); bl.obj('mat',bl.mesh('mat',mt),M=Mm); return bl.obj('coq',bl.mesh('coq',cq)),Mm
CH1=lambda: helice((-.05,0,2.44),.10,.27,-.30,.24,3.4)
CH2=lambda: smoothpts([(-.28,-.10,2.44),(-.20,-.15,2.2),(-.05,-.14,1.95),(.07,-.13,1.75),(.06,.12,1.5),(-.08,.02,1.35),(-.02,-.13,1.15),(.10,-.05,.95)],90)
def s20(X):
    P=scene(X,'jour',10,zone_place(((0,0,8.),),rmin=8.),seed=6,pl=dict(sign=False,stand=False),**JOUR); n=P.n; tm=X.w('b05','Même',-.12); L=[('gateau','GÂTEAUX'),('ballon','BALLONS'),('bulles','BULLES'),('trompette','TROMPETTES'),('ventilo','VENTILOS'),('pissenlit','PISSENLITS'),('moulin','MOULINS'),('sifflet','SIFFLETS')]; r=random.Random(4); g={k:bl.mesh('pan_'+k,panneau_ic(k,x)) for k,x in L}; m=9; dt=(tm-.10)/m; B=[]
    for k in range(m):
        t0=.02+k*dt; y=2.2-.66*k; x=(-1 if k%2 else 1)*(.66+.10*r.random()-.025*k); az=-x*14+r.uniform(-4,4); o=bl.obj('pan',g[L[k%8][0]]); bl.A.mats(o,[T(x,y,-3.2*(1-back(t,t0,t0+.15,2.0)))@RZ(az)@RY(9*math.exp(-8*max(0,t-t0-.1))*math.sin(30*(t-t0-.1))*(t>t0+.1))@S(1,1,1+.10*math.exp(-10*max(0,t-t0-.12))*math.cos(34*(t-t0-.12))*(t>t0+.12)) for t in P.t]); bl.A.hide(o,[1. if t>=t0 else 0. for t in P.t]); B.append((x,y,t0))
    for k,(x,y,t0) in enumerate(B): bouffees(5,lambda r,t: (x+r.uniform(-.1,.1),y+r.uniform(-.1,.1),.05),lambda r,q,t: (r.uniform(-1.4,1.4),r.uniform(-1.2,.6),r.uniform(.3,1.)),n,mat='poussiere',seed=60+k,size=(.06,.12),life=(.3,.55),t0=t0+.05,t1=t0+.08,op=.6,drag=.88)
    M0=T(-3.7,3.2,0); cq,Mm=coq_enchaine(M0); bl.A.mats(cq,[Mm@RZ(10+3.*fx.noise1(t*21,2)*(t>tm)+2*math.sin(t*3)) for t in P.t]); bl.obj('ch1',bl.mesh('ch1',join([maillons(CH1()),cadenas().sc(1.25).at(-.04,-.20,2.36)])),cq); bl.obj('ch2',bl.mesh('ch2',maillons(CH2())),M=Mm@RZ(10)); cz=(Mm@np.array([-.02,0,2.55,1]))[:3]
    yc=lambda t: lerp(-1.3,-6.7,ease(t,-.25,tm+.35)); cp=np.array([0,-5.0,1.75])
    P.camk([(0,lambda t: np.array([.05,yc(t),1.62]),(0,3.,2.15),60,-5),(tm-.06,lambda t: np.array([-.05,yc(t),1.72]),(0,3.,2.10),60,4,'lin'),(tm+.14,lambda t: np.array([-.1,yc(t),1.75]),cz,17,-6,'back'),(P.dur,lambda t: np.array([-.1,yc(t),1.75]),cz,14.5,-4)],foc=lambda t: np.array([0,yc(t)+3.4,2.]) if t<tm else cz,fs=5.,secousses=tuple((t0+.10,.35,.12) for _,_,t0 in B)+((tm+.14,.8,.3),),hand=.3); return P
# ------------------------------------------------------------------ s21 : la girouette a tourné
def cadenas_pieces():
    """(corps, anse, fêlures) du cadenas, séparés pour pouvoir le faire céder"""
    cadenas(); q=1.25
    corps=join([soft(.24,.11,.20,.03,'brass',10).at(0,0,0),cyl(.022,.01,.002,18,'baki' if 'baki' in mats.DEF else 'fonte').rx(90).at(0,-.056,.01),box(.012,.01,.05,.002,1,'fonte').at(0,-.058,-.02)]+[torus(.024,.006,24,8,'brass').at(x,0,.099) for x in (-.07,.07)]).sc(q)
    anse=tube(smoothpts([(-.07,0,.015),(-.07,0,.09),(-.07,0,.19),(0,0,.25),(.07,0,.19),(.07,0,.09),(.07,0,.015)],44),.017,16,'steel').sc(q)
    F=[[(-.078,.074),(-.066,.052),(-.079,.034),(-.052,.010),(-.062,-.018),(-.045,-.050)],[(.072,.076),(.060,.050),(.082,.030),(.060,.006),(.072,-.030)],[(-.052,.010),(-.030,.022),(-.012,.034)]]
    F[0]+=[]; B=[[[(-.052,.010),(-.040,-.004),(-.043,-.020)],[(-.066,.052),(-.090,.044)],[(-.079,.034),(-.098,.026)]],[[(.082,.030),(.098,.022)],[(.060,.050),(.046,.044)]],[[(-.030,.022),(-.026,.036)]]]
    def brise(f,seed,r0,r1):                                                   # ligne brisée irrégulière, qui s'amincit, avec un liseré clair (épaisseur du métal)
        r=random.Random(seed); L=[]
        for (x0,z0),(x1,z1) in zip(f,f[1:]):
            for k in range(4): u=k/4.; d=(0 if k==0 else r.uniform(-.0022,.0022)); n_=math.hypot(x1-x0,z1-z0)+1e-9; L.append((x0+(x1-x0)*u-(z1-z0)/n_*d,z0+(z1-z0)*u+(x1-x0)/n_*d))
        L.append(f[-1]); m=len(L); R=np.linspace(r0,r1,m)*np.array([r.uniform(.7,1.25) for _ in L]); return [tube([(x,-.0553,z) for x,z in L],R,7,'fonte'),tube([(x+.0012,-.0550,z-.0009) for x,z in L],R*.75,7,'laitclair')]
    M('laitclair','#ffe2a0',rough=.18,metal=1.)
    fel=[join([g for h,w in [(f,1.)]+[(b,.55) for b in B[j]] for g in brise(h,j*7+len(h),.0021*w,.0005*w)]).sc(q) for j,f in enumerate(F)]
    return corps,anse,fel
def temps_girouette(ts,tb):
    """(première secousse, deuxième secousse, les trois fêlures) : partagé avec le son"""
    t1=ts; t2=t1+(tb-t1)*.48; return t1,t2,[t2+(tb-t2)*k for k in (.0,.38,.70)]
def s21(X):
    P=Plan('s21',X.dur,'nuit',W=W_,H=H_,spp=SP); lune_mat(); D=place(sign=False,stand=False,rings=1,bunt=False); n=P.n; tb=X.w('b06','girouette',.02); tf=X.w('b06','tourné',.05); t1,t2,tk=temps_girouette(X.w('b06','soir'),tb); M0=T(-3.7,3.2,0); cq,Mm=coq_enchaine(M0); cz=(Mm@np.array([-.02,0,2.55,1]))[:3]
    y0,y1=10.,10+360+162.                                                       # même cap que de jour ; à la fin il pointe vers la gauche, d'où vient le vent
    cho=lambda t,tq,k=9.: (t>=tq)*math.exp(-k*max(0,t-tq)); ch=lambda t: sum(a*cho(t,q,6.)*math.sin(38*(t-q)) for q,a in ((t1,8.),(t2,-9.),(tk[1],3.),(tk[2],4.)))
    ang=lambda t: y0+2.2*fx.noise1(t*23,2)*ease(t,.05,tb-.1)+ch(t) if t<tb else y0+(y1-y0)*(ein(t,tb,tb+.16,2)*.16+.84*back(t,tb+.10,tf+.34,.9)); bl.A.mats(cq,[Mm@RZ(ang(t)) for t in P.t])
    o1=bl.obj('ch1',bl.mesh('ch1',maillons(CH1())),cq); o2=bl.obj('ch2',bl.mesh('ch2',maillons(CH2())),M=Mm@RZ(y0)); [bl.A.hide(o,[1. if t<tb else 0. for t in P.t]) for o in (o1,o2)]; chaine_casse(np.concatenate([CH1()[::4],CH2()[::4]]),Mm@RZ(y0),n,tb,seed=2,force=1.1)
    # ---- le cadenas : il ballotte, l'anse remonte par à-coups, le laiton se fend, puis tout saute
    gc,ga,gf=cadenas_pieces(); H=.25*1.25; bal=lambda t: 5*fx.noise1(t*17,5)*ease(t,.1,tb)+sum(a*cho(t,q,5.)*math.sin(31*(t-q)) for q,a in ((t1,15.),(t2,-13.),(tk[1],6.),(tk[2],8.))); tan_=lambda t: 3*fx.noise1(t*19,8)*ease(t,.1,tb)+sum(a*cho(t,q,6.)*math.sin(27*(t-q)) for q,a in ((t1,-10.),(t2,9.)))
    Mc=lambda t: Mm@RZ(ang(min(t,tb-1e-3)))@T(-.04,-.20,2.36)@T(0,0,H)@RY(bal(min(t,tb-1e-3)))@RX(tan_(min(t,tb-1e-3)))@T(0,0,-H); lev=lambda t: sum(a*back(t,q,q+.07,2.4) for q,a in ((tk[0],.016),(tk[1],.018),(tk[2],.022)))
    Mb=Mc(tb); R0=Mb.copy(); R0[:3,3]=0; pb=Mb[:3,3].copy()
    def vol(t,v,w): d=t-tb; return T(*(pb+np.array(v)*d+np.array([0,0,-4.6])*d*d))@RX(w[0]*d)@RY(w[1]*d)@R0
    cd=bl.obj('cad',bl.mesh('cad',gc)); an_=bl.obj('anse',bl.mesh('anse',ga)); fl=[bl.obj('fel',bl.mesh('fel%d'%k,g)) for k,g in enumerate(gf)]
    bl.A.mats(cd,[Mc(t) if t<tb else vol(t,(.55,-2.7,1.5),(420,260)) for t in P.t]); bl.A.mats(an_,[Mc(t)@T(0,0,lev(t)) if t<tb else vol(t,(-1.3,-2.0,3.4),(-760,900))@T(0,0,.056) for t in P.t])
    for o,q in zip(fl,tk): bl.A.mats(o,[Mc(t) if t<tb else vol(t,(.55,-2.7,1.5),(420,260)) for t in P.t]); bl.A.hide(o,[1. if t>=q-1e-3 else 0. for t in P.t])
    pc=(Mm@RZ(y0)@np.array([-.04,-.20,2.36,1]))[:3]; A0=np.array([-.1,-6.7,1.75]); u0=A0-pc; u0/=np.linalg.norm(u0); K1=A0+np.array([.15,.9,.06])
    from duel import lune_en
    lune(lune_en(K1,cz+np.array([0,0,.06]),17.5,2,.56,.37),14.5,K1)
    l=bl.light('POINT','clair',60,hx('#bcd0ff'),T(*(cz+np.array([-1.6,2.2,1.2]))),shadow_soft_size=.3); l2=bl.light('POINT','face',26,hx('#8fb0ff'),T(*(cz+np.array([1.6,-2.4,.5]))),shadow_soft_size=.4); l3=bl.light('POINT','chaud',9,hx('#ffb765'),T(*(cz+np.array([-1.5,-1.7,-.9]))),shadow_soft_size=.25)
    bm=bl.light('POINT','ecl',0,hx('#ffe9c0'),T(*(pc+np.array([0,-.35,.15]))),shadow_soft_size=.1); fx.lumiere(bm,[40*cho(t,tb,22.)+sum(a*cho(t,q,30.) for q,a in ((t1,2.),(tk[0],2.6),(tk[1],2.6),(tk[2],3.2))) for t in P.t])
    for j,(q,m,f) in enumerate(((t1,10,1.2),(tk[0],14,1.1),(tk[1],10,1.),(tk[2],14,1.2))): fx.braises(m,lambda r,t: pc+np.array([r.choice((-.0875,.0875))+r.uniform(-.01,.01),-.03,.13]),lambda r,qq,t,f=f: (r.uniform(-1.6,1.6)*f,r.uniform(-1.3,.1)*f,r.uniform(.3,1.9)*f),n,seed=30+j,size=(.0016,.0040),life=(.14,.34),t0=q)
    fx.braises(60,lambda r,t: cz+np.array([r.uniform(-.2,.2),-.1,r.uniform(-.3,.1)]),lambda r,q,t: (r.uniform(-3,3),r.uniform(-3,.5),r.uniform(-1,3)),n,seed=3,size=(.004,.010),life=(.2,.5),t0=tb) if tb<P.dur else None
    zf=lambda r,t: cz+np.array([-4.2,r.uniform(-3.5,3.),r.uniform(-2.4,2.6)]); vf=lambda r,q,t: (r.uniform(5.5,8.5),r.uniform(-.8,.8),r.uniform(-.4,1.4))
    feuilles(46,zf,vf,n,seed=5,size=(.07,.13),t0=tb+.12,t1=P.dur,life=(1.2,2.))
    P.camk([(0,A0,cz,14.5,-4),(t1-.03,A0+[0,.35,.05],cz,13.4,-3,'lin'),(t1+.10,pc+u0*2.1,pc+[0,0,.05],22,5,'back'),(t2-.03,pc+u0*1.85,pc+[0,0,.06],21,6.5,'lin'),(t2+.09,pc+[-.02,-1.34,.25],pc+[-.050,0,.125],20,-6,'back'),(tb-.02,pc+[-.05,-1.20,.24],pc+[-.058,0,.135],19,-8,'lin'),(tb+.12,A0+[.1,.5,.03],cz+[0,0,.02],20,4,'back'),(P.dur,K1,cz+[0,0,.06],17.5,2)],
        foc=lambda t: L3(cz,pc+np.array([0,-.06,.08]),ease(t,t1-.02,t1+.08)) if t<tb else L3(pc,cz,ease(t,tb,tb+.10)),fs=lambda t: 9. if t2<t<tb else 4.5,secousses=((t1,1.0,.22),(tk[0],.9,.20),(tk[1],.6,.14),(tk[2],.8,.16),(tb,1.5,.4),(tf+.30,.6,.3)),hand=.4); return P

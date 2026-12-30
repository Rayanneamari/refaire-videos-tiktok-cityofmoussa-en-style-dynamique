"""Combat 1 : le costaud lance une maison, puis trois coups dans le vide ; la mamie lance la foudre du quartier. Le Souffleur garde les yeux fermés.
Axe du combat : le Souffleur à gauche (x<0), ses adversaires à droite (x>0)."""
from duel import *
import acte2 as A2
from jeu import au_sol
XS=np.array([-3.4,0.]); XC=np.array([4.3,0.])                                     # places du Souffleur et du costaud
# ------------------------------------------------------------------ la maison volante
def sans(g,noms):
    """retire les faces de certaines matières"""
    k=np.array([m in noms for m in g.mats]); q=~k[g.s]; r=g.copy(); r.t=r.t[q]; r.s=r.s[q]; return r
def change(g,d): r=g.copy(); r.mats=[d.get(m,m) for m in r.mats]; return r
def motte(W,dd,seed=4):
    """la terre et les racines arrachées avec la maison"""
    M('herbev','#7d9a3e',rough=.95,noise=(6,.7)); ra=random.Random(seed)
    mt=deform(soft(W+.5,dd+.5,.72,.22,'terre0',22),lambda v: v+np.stack([.10*np.sin(v[:,1]*3+v[:,2]*5),.10*np.sin(v[:,0]*3.3+1),(-.55*(1-(v[:,0]/(W/2+.3))**2).clip(0,1)*(1-(v[:,1]/(dd/2+.3))**2).clip(0,1)-.08*np.sin(v[:,0]*5)*np.cos(v[:,1]*4.4))*(v[:,2]<0)],1))
    rac=[lock((x,y,-.35),(x+ra.uniform(-.1,.1),y+ra.uniform(-.1,.1),-.6),(x+ra.uniform(-.3,.3),y+ra.uniform(-.3,.3),-.62-ra.uniform(.2,.6)),.05,'boisf',8,6) for x,y in [(ra.uniform(-W/2,W/2),ra.uniform(-dd/2,dd/2)) for _ in range(30)]]
    her=soft(W+.56,dd+.56,.12,.05,'herbev',14).at(0,0,.33); return join([mt,her]+rac).at(0,dd/2-.16,-.30)
def mats_maison():
    M('herbev','#7d9a3e',rough=.95,noise=(6,.7)); M('glassL2','#ffd58a',rough=.3,emi='#ff9d3c',emi_k=3.4); M('lampL2','#ffd58a',rough=.3,emi='#ffb04a',emi_k=7.)
def geo_maison(P,k=0,auvent=False,terre=True):
    """la maison du costaud, fenêtres allumées ; renvoie (forme, infos)"""
    mats_maison(); g,inf,fl=P.D.hs[k]; g=change(g if auvent else sans(g,('aw_r','aw_g','aw_b')),{'glassw':'glassL2','lamp':'lampL2'}); return (join([g,motte(inf['w'],inf['d'])]) if terre else g),inf
def maison(P,Mh,k=0,lum=1.,nom='mport',feux=True,loc=False):
    """objet maison animé + lumière chaude de ses fenêtres ; Mh = une matrice par image"""
    g,inf=geo_maison(P,k); h=bl.obj(nom,bl.mesh(nom,g)); bl.A.mats(h,Mh); W=inf['w']
    if lum:
        if loc: l=bl.light('POINT','fenL',15*lum,hx('#ffcf9c'),shadow_soft_size=.2); l.parent=h; l.matrix_local=bl.MX(T(-W/4+.55,-1.5,4.75))
        for j,(x,z,e) in enumerate(((-W*.17,1.4,90),(-W/4,3.9,0 if loc else 60),(W/4,3.9,60),(0,6.2,60))): l=bl.light('AREA','fen%d'%j,e*lum,hx('#ffab55'),shape='RECTANGLE',size=1.3,size_y=1.1); l.parent=h; l.matrix_local=bl.MX(T(x,-.62,z)@RX(90)); l.data.use_shadow=True
    if feux:
        for j,(x,y,z,q) in enumerate(P.D.hs[k][2]): o=bl.obj('fch',P.D.fm,h,T(x,y,z)@S(q*.95))
    return h,inf
def locataire(P,h,inf,poses=None,vis=None,regard_=None):
    """il boit son thé à la fenêtre du premier, quoi qu'il arrive"""
    c=Char('loc',habitant,seed=27,skin='skin1',fem=False,hair='court',hairc='gris',hat=None,top='creme',vest='gilet',vestc='prune',skirt=False,beard=False,moust=True,glasses=True,w=.95,h=.95,face=dict(blush=.2,sm=.3,openL=.62,openR=.62,lid=.4))
    Pt=poses or [pose(sR=60,oR=-6,eR=92,sL=30,oL=6,eL=60,tx=10,nx=2+2*math.sin(t*4),nz=4*math.sin(t*3)) for t in P.t]; [q_.update(gR=78+6*math.sin(i*.35),kR=70+16*math.sin(i*.35),gL=80-6*math.sin(i*.35+1),kL=72-16*math.sin(i*.35+1),qR=5,qL=5) for i,q_ in enumerate(Pt)]; W_=c.bake(Pt); r=c.ob['root']; r.parent=h; r.matrix_local=bl.MX(T(-inf['w']/4,-.46,3.85-.86)@S(.86)); c.face(**(vis or {})) if not callable(vis) else P.face(c,vis)
    ta=bl.obj('tasse',bl.mesh('tasse',tasse()),c.ob['handR'],T(-.02,-.05,-.13)@RX(80)@S(1.5)); c.Wt=W_
    head_candle(c,None,True,seed=8); fx.follow_candle(c,W_); c.ex['boug'].parent=c.ob['root']; return c,ta       # sa bougie, calme dans la maison qui vole
def peuple(P,n=26,seed=5,zone=None,vide=(),rmin=4.,rmax=12.):
    """les habitants déjà changés en statues de cire"""
    foule(P.D,n,zone or A2.zone_place(vide,rmin=rmin,rmax=rmax),seed,flames=False)
    for o in list(bpy.data.objects):
        if o.name.startswith('hab') and o.type=='MESH' and 'waxz' not in o: o['waxz']=1.95; o['waxh']=1.95; o['wax']=1.12
def allee(cote=(1.9,3.2),x0=-8.,x1=9.,pas=1.25,seed=3):
    """deux haies de statues le long de l'axe du combat"""
    r0=random.Random(seed); L=[]; x=x0
    while x<x1:
        for s in (-1,1): L.append((x+r0.uniform(-.25,.25),s*r0.uniform(*cote)))
        x+=pas
    it=iter(L)
    def z(r): x,y=next(it); return x,y,(0 if y>0 else 180)+r.uniform(-30,30)
    return z,len(L)
def poussiere(P,n,pos,vel,t0,t1,size=(.5,1.1),life=(.8,1.4),mat='poudre',seed=0,op=.9,col='#8d86a0',grow=1.9):
    if mat not in mats.DEF: M(mat,_pr.fumee_mat,teinte=col,a=.75,p=1.4)
    bouffees(n,pos,vel,P.n,mat=mat,seed=seed,size=size,grow=grow,life=life,t0=t0,t1=t1,op=op)
import props as _pr
COST=dict(ba=14,mouth='teeth',mo=.8,mw=.26,brow=-.05,sm=.2)
def sans_reflet(): [setattr(o,'visible_glossy',False) for o in bpy.data.objects if o.type=='LIGHT' and o.name[0]=='f' and '_' in o.name]
def souf_calme(P,niv=.8,e=20.,joues=False):
    """le Souffleur du premier combat : éteignoir de guerre, yeux fermés"""
    s,_=A2.le_souffleur(P,niv,perche=False,joues=joues,e=e); return s,bl.obj('hampe',bl.mesh('halle_tout',hallebarde()))
def vc(base=None,cles=(),voix=None): return visage({**dict(openL=0.,openR=0.,mouth='line',sm=.35,mw=.11),**(base or {})},voix,(),cles)
# ------------------------------------------------------------------ k1 : il lui lance une maison
def k1(X):
    P=arene(X,pl=dict(rings=2)); n=P.n; z,m=allee((2.6,4.0),.6,11.,1.35); peuple(P,m,5,z); H=.50; R_=H+.10
    s,h=souf_calme(P,.55,12.); Ps=suite(s,n,[(0,pose(x=XS[0],y=XS[1],yaw=84,sR=10,oR=9,eR=66,sL=6,oL=12,eL=16,tx=3)),(R_,pose(x=XS[0],y=XS[1],yaw=84,sR=10,oR=9,eR=66,sL=4,oL=16,eL=14,tx=-1,nx=-3),.3,'ez')],seed=2,vie=.6); Ws=anime(s,Ps,etoffe=1.5); tient(P,Ws,h,'R',(.05,.0,1),(0,1,0)); P.face(s,vc())
    c=Char('costaud',costaud); q=dict(x=XC[0],y=XC[1],yaw=-90); A=pose(**q,sR=164,oR=20,eR=24,sL=164,oL=20,eL=24,hz=-.16,gR=30,kR=52,gL=26,kL=46,qR=14,qL=14,tx=2,nx=-6); B=pose(**q,sR=196,oR=18,eR=26,sL=196,oL=18,eL=26,hz=-.22,gR=6,kR=60,gL=46,kL=60,qR=15,qL=15,tx=-24,nx=8); C=pose(**q,sR=58,oR=12,eR=4,sL=58,oL=12,eL=4,hz=-.20,gR=52,kR=58,gL=-24,kL=26,qR=12,qL=12,tx=40,nx=-30); C2=pose(**q,sR=36,oR=16,eR=14,sL=36,oL=16,eL=14,hz=-.24,gR=54,kR=62,gL=-26,kL=30,qR=12,qL=12,tx=48,nx=-34)
    Pc=suite(c,n,[(0,A),(.06,B,H-.12,'ez'),(H-.03,C,.12,'in'),(R_,C2,.28,'out')],seed=3,vie=.8); head_candle(c,None,True,seed=4); pieds(c,Pc,dict(R=lambda t: (XC[0]+.20,XC[1]+.27,0.),L=lambda t: (XC[0]-.06-.52*ease(t,H-.12,H+.02),XC[1]-.27,.10*math.sin(math.pi*ease(t,H-.12,H+.02))))); Wc=anime(c,Pc); P.face(c,visage(dict(COST),None,(),((H-.08,dict(mouth='open',mo=1.,mw=.32,ba=20)),)))
    # la maison : debout au-dessus de lui, façade vers nous ; elle bascule en arrière puis part, le toit devant
    inf=P.D.hs[0][1]; dd,Hh=inf['d'],inf['h']; ce=np.array([0,dd/2,Hh*.45]); Mh=[]; z0=2.02; bas=np.array([XC[0],0,z0]); Rf=RZ(-90)
    def pos(t):
        a=16*ease(t,.06,H-.05); a=lerp(a,-92,ease(t,H-.05,H+.30)); u=max(0,t-R_); p=bas+(Rf@np.append(ce,1))[:3]*0
        piv=T(*bas)@RY(a)@Rf@T(0,-dd/2,.45)
        if t<=R_: return piv
        a0=16; m0=T(*bas)@RY(lerp(16,-92,ease(R_,H-.05,H+.30)))@Rf@T(0,-dd/2,.45); c0=(m0@np.append(ce,1))[:3]; ct=c0+np.array([-19.5*u-6*u*u,-.55*u,-3.6*u-2.2*u*u]); m=RY(a)@RX(0)@Rf; m=RA((1,0,0),26*u)@m; m[:3,3]=ct-m[:3,:3]@ce; return m
    Mh=[pos(t) for t in P.t]; H_,_=maison(P,Mh,0,.72)
    bh=P.pts(Wc,'head',(0,-.2,.24)); hh=P.pts(Ws,'head',(0,0,.2),3.)
    P.camk([(0,(-6.9,-1.02,.62),(4.2,-.35,3.7),60,-5),(H,(-6.75,-1.0,.48),(4.2,-.35,4.0),62,-3,'ez'),(H+.22,(-6.5,-.98,.40),(2.6,-.30,3.7),66,5,'out'),(P.dur,(-6.3,-.95,.40),(-.8,-.25,3.1),70,8,'ez')],foc=lambda t: L3((XC[0],0,2.),(XS[0],0,1.8),ease(t,H+.12,P.dur)),fs=5.,secousses=[(H,3.4,.5),(H+.32,2.2,.4)],hand=.5,trem=.35)
    ps=(XC[0]-.35,0,.05); fissures_froides(P,H-.02,ps,1.6,3); pierres(P,H-.02,ps,22,(2.,6.),.8,(.06,.17),seed=2,rayon=.7); poussiere(P,12,lambda r,t: (XC[0]+r.uniform(-1.2,1.2),r.uniform(-1.2,1.2),.15),lambda r,q_,t: (r.uniform(-3,3),r.uniform(-2,2),r.uniform(.4,1.6)),H-.03,H+.06,(.35,.7),(.6,1.1),seed=3)
    rr=random.Random(2); cl=bl.mesh('clod',ville.KT.clod(.20,.18,1))                # mottes qui pleuvent de la maison
    for i in range(34):
        t0=rr.uniform(-.2,P.dur*.8); m0=pos(max(0,t0)); q0=(m0@np.array([rr.uniform(-2,2),rr.uniform(.2,dd),-.7,1]))[:3]; v0=((pos(max(0,t0)+.03)[:3,3]-pos(max(0,t0))[:3,3])/.03)*.8; s_=rr.uniform(.25,.7); sp=rr.uniform(-400,400); Ms=[]
        for t in P.t: u=max(0,t-t0); p=q0+v0*u-np.array([0,0,4.9*u*u]); p[2]=max(.04,p[2]); Ms.append(T(*p)@RX(sp*min(u,.7))@S(s_ if t>=t0 else 1e-3))
        o=bl.obj('mott',cl); bl.A.mats(o,Ms)
    feuilles(20,lambda r,t: (r.uniform(-6,4),r.uniform(-2,2),r.uniform(.2,3)),lambda r,q_,t: (r.uniform(-9,-4),r.uniform(-1,1),r.uniform(-.3,1.2)),n,seed=6,size=(.05,.10),t0=H-.1,t1=P.dur,life=(.5,1.))
    contre(P,((300,'#6f95ff',(11.5,4.2,6.5),.8),(240,'#7fa4ff',(9.5,-5.,5.),.8),(70,'#8fb0ff',(-5.0,2.2,3.6),.5),(60,'#ffae66',(XC[0]-1.5,-.8,.6),.3),(14,'#ffb070',(-5.2,-1.6,1.5),.3))); sans_reflet(); [bl.A.hide(o,[t>=R_+.08 for t in P.t]) for o in (c.ex['hold'],c.ex['cand'],c.ex['flam'])]   # sa bougie : dans la maison tant qu'il la porte, visible dès qu'elle est partie
    finition(P,dict(exp=1.12),chocs=[(H,ps,.8,(.8,.88,1.))],rais=(lambda t: (pos(t)@np.array([-.75,-.6,1.4,1]))[:3],lambda t: .05,1.6),traits=[(R_,P.dur+.1,.22,dict(c=(.5,.42),r0=.40,n=84,col=(1.,.88,.70)))]); return P
def fissures_froides(P,t0,pos,R,seed): return fissures(P,t0,pos,R,seed=seed)
# ------------------------------------------------------------------ k2 : le locataire boit son thé, la ville tourne autour de lui
def k2(X):
    P=arene(X,pl=dict(rings=2),w=dict(amb=.85)); n=P.n; inf=P.D.hs[0][1]; dd,Hh=inf['d'],inf['h']; ce=np.array([0,dd/2,Hh*.45]); fe=np.array([-inf['w']/4,-.45,3.95])
    def pos(t): m=RA(nv((.25,1,.15)),-40-330*(t+.05))@RZ(-20); m[:3,3]=np.array([4.5-13.*t,1.,6.3+2.2*t-4.*t*t])-m[:3,:3]@ce; return m
    Mh=[pos(t) for t in P.t]; h,_=maison(P,Mh,0,.12,loc=True)
    tb=.18; Pt=[pose(sR=lerp(52,74,ease(t,tb,tb+.25)),oR=-6,eR=lerp(84,108,ease(t,tb,tb+.25)),sL=30+20*math.sin(t*9),oL=30,eL=50,tx=8,nx=lerp(4,-8,ease(t,tb+.05,tb+.3)),tz=16,nz=40+5*math.sin(t*6),ny=5*math.sin(t*4.)) for t in P.t]
    c,ta=locataire(P,h,inf,Pt,visage(dict(blush=.3,mouth='line',mw=.12,openL=1.,openR=1.,lid=.1,brow=.05),None,(),((tb,dict(openL=.0,openR=.0,mouth='o',mo=.2,mw=.08)),(tb+.40,dict(openL=1.,openR=1.,mouth='line',sm=.5)))))
    M('cafeg','#5a2a10',rough=.08,coat=1.); r=random.Random(3)                     # le thé flotte
    for k in range(13):
        a=[r.uniform(-1,1) for _ in range(3)]; g=bl.obj('gthe%d'%k,bl.mesh('gthe%d'%k,sphere(r.uniform(.012,.034),14,'cafeg')),h); p0=np.array([-inf['w']/4-.16+a[0]*.09,-.80+a[1]*.07,4.16+a[2]*.05]); v0=np.array([r.uniform(-.7,.5),r.uniform(-.8,-.1),r.uniform(.3,1.3)]); bl.A.mats(g,[T(*(p0+v0*max(0,t-.04)))@S(1+.18*math.sin(t*22+k),1,1-.18*math.sin(t*22+k)) for t in P.t])
    loc=lambda t,p: (pos(t)@np.append(np.asarray(p,float),1))[:3]
    cp=lambda t: (np.array([1.00-.45*ease(t,0,P.dur),-2.45+.25*ease(t,0,P.dur),4.05]),np.array([-1.12,-.84,4.04]))
    P.camera(lambda t: dict(p=loc(t,cp(t)[0]),t=loc(t,cp(t)[1]),fov=46,roll=0,foc=np.linalg.norm(cp(t)[0]-np.array([-1.1,-.75,4.1])),fs=3.),hand=.3)
    Ms=[pos(t)@bl.look(*cp(t),5*math.sin(t*5)) for t in P.t]                       # la caméra est accrochée à la maison
    P.camM=Ms; bl.A.mats(P.cam,Ms)
    l=bl.light('POINT','cle',80,hx('#ffcf9c'),shadow_soft_size=.25); l.parent=h; l.matrix_local=bl.MX(T(.35,-2.4,4.9)); l2=bl.light('POINT','cle2',16,hx('#8fb0ff'),shadow_soft_size=.3); l2.parent=h; l2.matrix_local=bl.MX(T(-inf['w']/4-1.3,-1.1,4.0))
    contre(P,((1500,'#6f95ff',(4,9,10),1.),(900,'#7fa4ff',(-6,-7,8),1.))); sans_reflet()
    finition(P,dict(exp=1.12),rads=[(-.3,P.dur+.3,.045)],traits=[(0.,P.dur+.1,.14,dict(c=(.5,.5),r0=.46,n=60,col=(.80,.88,1.)))]); return P
# ------------------------------------------------------------------ k3 : il a fait... un pas
def k3(X):
    P=arene(X,pl=dict(rings=2),mp=lune_en((-.55,-4.7,.95),(.05,0,1.75),47,-4,.70,.20,170),mr=21); n=P.n; tp=X.w('k01','un')-.10; T1=tp+.34
    s,h=souf_calme(P,.8,24.); y0,y1=.62,-.22
    A=pose(x=0,y=y0,yaw=26,sR=10,oR=9,eR=66,sL=6,oL=12,eL=16,tx=3,nz=22); B=pose(x=0,y=lerp(y0,y1,.5),yaw=22,sR=10,oR=10,eR=64,sL=22,oL=16,eL=30,tx=5,nz=24,hz=-.02); C=pose(x=0,y=y1,yaw=18,sR=10,oR=9,eR=66,sL=138,oL=30,eL=92,tx=2,nz=34,nx=7,ny=-6); D_=pose(x=0,y=y1,yaw=14,sR=10,oR=9,eR=66,sL=20,oL=14,eL=30,tx=1,nz=20,nx=2)
    Ps=suite(s,n,[(0,A),(tp-.16,B,.26,'ez'),(tp+.12,C,.40,'ez'),(P.dur-.24,D_,.3,'ez')],seed=2,vie=.5)
    for i,p in enumerate(Ps): t=P.t[i]; p['y']=lerp(y0,y1,ease(t,tp-.14,tp+.28)); u=ease(t,tp-.14,tp+.28); p['z']+=.035*math.sin(math.pi*u); g=34*math.sin(math.pi*u); p['gL']=g; p['kL']=g*.7
    vh=ralenti(P,tp)                                                              # position de la maison : vite, au ralenti, puis vite
    gust=lambda t: ease(t,.10,.4)*(1-.3*ease(t,P.dur-.2,P.dur)); Ws=anime(s,Ps,etoffe=2.2); tient(P,Ws,h,'R',lambda t: (-.10,-.05,1),(-1,-.35,0)); P.face(s,vc(dict(sm=.3),((tp+.30,dict(sm=.8,mw=.13)),)))
    inf=P.D.hs[0][1]; dd,Hh=inf['d'],inf['h']; zc=2.02+inf['w']/4; Mh=[]
    def pos(t): m=RY(-90+5*math.sin(t*1.7+.4))@np.eye(4); m[:3,3]=[vh(t),y1+.98,zc+.05*math.sin(t*3)]; return m
    Mh=[pos(t) for t in P.t]; H_,_=maison(P,Mh,0,1.,loc=True)
    tk=tp+.40; Pt=[pose(sR=lerp(56,40,ease(t,tk-.2,tk)),oR=-6,eR=lerp(92,70,ease(t,tk-.2,tk)),sL=lerp(30,120,ease(t,tk-.25,tk+.05)),oL=20,eL=60,tx=10,nx=2,nz=-26*ease(t,tk-.3,tk),ny=6) for t in P.t]; loc,ta=locataire(P,H_,inf,Pt,visage(dict(blush=.3,mouth='line',mw=.14,sm=.4,openL=1.05,openR=1.05,lid=.05,gx=.5),None,(),((tk,dict(sm=1.)),)))
    hd=P.pts(Ws,'head',(0,-.1,.18),5.)
    P.camk([(0,(-1.7,-5.6,.55),(.6,.3,2.05),54,-7),(tp-.18,(-1.15,-5.0,.75),(.25,0,1.95),50,-5,'ez'),(tp+.55,(-.50,-3.55,1.50),(.04,0,1.98),46,-2,'ez'),(P.dur-.16,(-.30,-3.25,1.62),(.02,0,1.98),45,2,'lin'),(P.dur,(-.35,-3.5,1.45),(-.35,0,1.98),47,6,'in')],foc=lambda t: hd(t),fs=3.2,secousses=[(P.dur-.16,2.2,.4)],hand=.4,trem=.22)
    etincelles(P,tp+.26,(.05,y1-.12,.05),46,(0,-.2,1),1.,(1.2,3.4),mat='goutte',r=.0045,seed=2,nom='go',long=.012); G=[]
    for t in P.t: k=(t-tp-.26)/.6; G.append(fx.onde(.2+2.2*eout(k,0,1,2),.0,.10*(1-k)+.01,'soufR',(.05,y1-.1,0),a=.55*(1-k)**.7) if 0<=k<1 else None)
    fx.par_image('ondeP',G); fx.mat_time(('soufR',),n)
    # poussière, feuilles et mottes emportées par le passage
    feuilles(46,lambda r,t: (r.uniform(-1,6),r.uniform(-1.6,1.),r.uniform(.1,3.4)),lambda r,q_,t: (r.uniform(-5.,-1.6),r.uniform(-.7,.4),r.uniform(-.3,.6)),n,seed=6,size=(.04,.09),t0=-.3,t1=P.dur,life=(.8,1.5))
    cl=bl.mesh('clod',ville.KT.clod(.20,.18,1)); rr=random.Random(5)
    for i in range(26): p0=np.array([rr.uniform(-1.5,5.5),rr.uniform(-1.3,.5),rr.uniform(.4,3.6)]); s_=rr.uniform(.12,.42); w=rr.uniform(-200,200); e=rr.uniform(.35,.8); o=bl.obj('mott',cl); bl.A.mats(o,[T(p0[0]+(vh(t)-vh(tp))*e*.45,p0[1],p0[2]-.35*max(0,t))@RX(w*t)@RZ(w*.7*t)@S(s_) for t in P.t])
    poussiere(P,14,lambda r,t: (r.uniform(0,5),r.uniform(.2,1.4),.2),lambda r,q_,t: (r.uniform(-3.5,-1.5),r.uniform(-.6,0),r.uniform(.2,.7)),-.2,P.dur-.2,(.3,.6),(.7,1.2),seed=4,op=.6)
    contre(P,((230,'#7fa4ff',(-3.4,3.2,4.6),.6),(190,'#8fb2ff',(3.2,-1.2,4.4),.6),(16,'#ffb070',(1.5,-2.6,1.2),.35),(58,'#c6d6ff',(-1.0,-3.2,2.6),.4)))
    finition(P,dict(exp=1.12),chocs=[(P.dur-.15,(-2.2,.9,2.),.55,(1.,.9,.75))],traits=[(0.,tp-.12,.26,dict(c=(.5,.5),r0=.36,n=70,mode='par',ang=2.,col=(1.,.90,.74)))]); return P
def ralenti(P,tp):
    """course de la maison sur l'axe x (z de la maison = -x) : base en x ; le toit passe devant"""
    Hh=P.D.hs[0][1]['h']; vit=lambda t: lerp(lerp(24.,4.6,ease(t,tp-.34,tp-.04)),26.,ease(t,P.dur-.26,P.dur-.10)); n=400; T_=np.linspace(0,P.dur+.1,n); v=np.array([vit(t) for t in T_]); X_=np.r_[0,np.cumsum(v[:-1])*(T_[1]-T_[0])]; k=np.interp(tp+.42,T_,X_); X0=3.95+.12                       # à tp+.42 le locataire (à 3,95 m de la base) passe derrière lui
    return lambda t: X0-(np.interp(t,T_,X_)-k)
# ------------------------------------------------------------------ casser une maison
def ilots(g):
    """numéro de pièce (poutre, volet, tuile...) de chaque triangle"""
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    _,inv=np.unique(np.round(g.v/2e-4).astype(np.int64),axis=0,return_inverse=True); inv=inv.reshape(-1); t=inv[g.t.astype(np.int64)]; n=inv.max()+1; A=coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),shape=(n,n)); return connected_components(A,directed=False)[1][t[:,0]]
def polyedre(H,pt,mat,col):
    """solide convexe (demi-espaces) -> forme à facettes"""
    from scipy.spatial import HalfspaceIntersection,ConvexHull
    try: v=HalfspaceIntersection(H,pt).intersections; v=v[np.isfinite(v).all(1)]; c=ConvexHull(v)
    except Exception: return None
    V=[];N=[];U=[];Tt=[]
    for tr,eq in zip(c.simplices,c.equations):
        a,b,d=v[tr]; n=eq[:3]
        if np.cross(b-a,d-a)@n<0: b,d=d,b
        u=np.cross([0,0,1.],n); u=nv(u) if np.linalg.norm(u)>.1 else np.array([1.,0,0]); w=np.cross(n,u); k=len(V); V+=[a,b,d]; N+=[n]*3; U+=[(q@u,q@w) for q in (a,b,d)]; Tt.append((k,k+1,k+2))
    return Mesh(np.array(V),np.array(N),np.array(U),np.array(Tt),mat,c=np.tile(np.asarray(col,float),(len(V),1)))
def morceaux(P,k=0,n=46,seed=2):
    """la maison en morceaux : gros murs et toits fendus, poutres et volets entiers ; renvoie [(centre, forme centrée, taille)]"""
    from scipy.spatial import ConvexHull
    f='/home/user/anime/cache/casse3_%d_%d_%d.pkl'%(k,n,seed); mats_maison()
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    g,inf=geo_maison(P,k,terre=False); r=np.random.default_rng(seed); L=ilots(g); B=[]
    for q in np.unique(L):
        i=np.where(L==q)[0]; u,j=np.unique(g.t[i].reshape(-1),return_inverse=True); m=Mesh(g.v[u],g.n[u],g.uv[u],j.reshape(-1,3),c=g.c[u],sl=g.s[i],mats=g.mats); a,b=m.v.min(0),m.v.max(0); d=np.sort(b-a)[::-1]; mt=g.mats[g.s[i][0]]
        if d[0]>2.3 and d[1]>1.0 and mt not in ('terre0','herbev'):
            h=ConvexHull(m.v.astype(float)); ns=int(np.clip(round(d[0]*d[1]*max(.5,d[2])/2.2),5,18)); S_=[]
            while len(S_)<ns:
                p=r.uniform(a,b)
                if (h.equations[:,:3]@p+h.equations[:,3]<-.02).all(): S_.append(p)
            for e in range(ns):
                H=[h.equations]
                for o in range(ns):
                    if o!=e: w=S_[o]-S_[e]; H.append([[*w,-(w@(S_[o]+S_[e])/2)]])
                p_=polyedre(np.concatenate(H),S_[e],mt,m.c.mean(0)*r.uniform(.9,1.08))
                if p_ is not None: B.append(p_)
        else: B.append(m)
    ce=np.array([(m.v.min(0)+m.v.max(0))/2 for m in B]); lo,hi=ce.min(0),ce.max(0); G=r.uniform(lo,hi,(n,3)); 
    for _ in range(4): l=np.argmin(((ce[:,None]-G[None])**2).sum(2),1); G=np.array([ce[l==e].mean(0) if (l==e).any() else G[e] for e in range(n)])
    l=np.argmin(((ce[:,None]-G[None])**2).sum(2),1); out=[]
    for e in range(n):
        q=[B[i] for i in np.where(l==e)[0]]
        if q: m=join(q); c=(m.v.min(0)+m.v.max(0))/2; out.append((c,m.at(*(-c)),float(np.sort(m.v.max(0)-m.v.min(0))[1])))
    W,dd=inf['w'],inf['d']
    for q in range(26):
        z=r.uniform(-.75,.0); e=1-abs(z)/1.4; c=np.array([r.uniform(-W/2-.2,W/2+.2)*e,dd/2-.16+r.uniform(-dd/2-.2,dd/2+.2)*e,z]); s_=r.uniform(1.,2.8); m=join([ville.KT.clod(.20,.18,q%5).m('terre0' if q%4 else 'herbev').sc(s_)]+[lock((0,0,0),(r.uniform(-.2,.2),r.uniform(-.2,.2),-.3),(r.uniform(-.3,.3),r.uniform(-.3,.3),-.7),.04,'boisf',7,6) for _ in range(2)]); out.append((c,m,.22*s_))
    pickle.dump(out,open(f+'.t','wb'),4); os.replace(f+'.t',f); return out
def cam_de(K):
    """position de la caméra décrite par des clés camk"""
    def f(t):
        i=max([j for j in range(len(K)) if K[j][0]<=t] or [0]); a=K[i]; b=K[min(i+1,len(K)-1)]; u=mode(t,a[0],max(1e-6,b[0]-a[0]),b[5] if len(b)>5 else 'ez'); return L3(a[1],b[1],u)
    return f
def eclate(P,pos,I,c0,vf=22.,k=0,n=48,seed=3,v=(8.,22.),haut=(-1.,7.),vers=(5.,0,0),evite=(),grav=9.8):
    """la maison suit pos(t) ; à l'instant I le choc part de c0 et libère les morceaux de proche en proche"""
    M_=morceaux(P,k,n); r=np.random.default_rng(seed); c0=np.asarray(c0,float); vers=np.asarray(vers,float); PI=pos(I); dm=min(np.linalg.norm((PI@np.append(c,1))[:3]-c0) for c,_,_ in M_); tt_=[t+(sub-3)/(4*FPS) for t in P.t for sub in range(4)]; A_=[pos(t) for t in tt_]
    def vol(c,s_,plus):
        X=(PI@np.append(c,1))[:3]; t0=I+(np.linalg.norm(X-c0)-dm)/vf; V=None; Ms=[]; ax=nv(r.normal(0,1,3)); om=r.uniform(160,620); an=0.; R0=None; b=max(.12,s_*.32)
        for i,(tt,A) in enumerate(zip(tt_,A_)):
            if tt<t0: X=(A@np.append(c,1))[:3]; R0=A[:3,:3]
            else:
                if V is None: V=nv(X-c0+r.normal(0,.35,3))*r.uniform(*v)*(1. if s_<.8 else .62)+vers*r.uniform(.4,1.2)+[0,r.uniform(-1,1)*3*(1+3*plus),r.uniform(*haut)+4*plus]
                V[2]-=grav/(4*FPS); V*=.9965; X=X+V/(4*FPS); an+=om/(4*FPS)
                if X[2]<b and V[2]<0: V=V*np.array([.6,.6,-.30]); om*=.5; X[2]=b
            if i%4==3: q=np.eye(4); q[:3,:3]=(RA(ax,an)[:3,:3])@R0; q[:3,3]=X; Ms.append(q)
        return Ms,t0
    def gene(Ms,s_,t0):
        for t,q in zip(P.t,Ms):
            if t<t0: continue
            for a_,b_,m_ in evite:
                a,b=np.asarray(a_(t),float),np.asarray(b_(t),float); d=b-a; w=q[:3,3]-a; u=float(np.clip(w@d/(d@d),0,1))
                if np.linalg.norm(a+d*u-q[:3,3])<m_*max(.25,u)+s_*.55 or np.linalg.norm(w)<.5+s_*.7: return True
        return False
    T0=[]; bad=0
    for j,(c,m,s_) in enumerate(M_):
        for e in range(16):
            Ms,t0=vol(c,s_,e*.10)
            if not gene(Ms,s_,t0): break
        else: bad+=1; Ms=[q if t<t0+.05 else q@S(1e-3) for t,q in zip(P.t,Ms)]
        o=bl.obj('mor%d'%j,bl.mesh('mor%d'%j,m)); bl.A.mats(o,Ms); T0.append(t0)
    print('   morceaux : %d, libérés de %.2f à %.2f s, %d effacés'%(len(M_),min(T0),max(T0),bad),flush=True); return T0
# ------------------------------------------------------------------ k4 : elle arrive à l'envers et explose derrière lui
def k4(X):
    P=arene(X,pl=dict(rings=2)); n=P.n; s,h=souf_calme(P,.8,24.); xs=-1.; I=.19
    A=pose(x=xs,yaw=80,sR=12,oR=10,eR=64,sL=10,oL=14,eL=24,tx=1,nx=4,nz=4); B=pose(x=xs,yaw=80,sR=16,oR=12,eR=62,sL=34,oL=20,eL=40,tx=11,nx=13,nz=2,hz=-.05); C=pose(x=xs+.05,yaw=78,sR=10,oR=9,eR=66,sL=148,oL=34,eL=96,tx=0,nx=9,nz=-4,ny=5); D_=pose(x=xs+.05,yaw=78,sR=10,oR=9,eR=66,sL=142,oL=34,eL=104,tx=0,nx=5,nz=-4,ny=2)
    Ps=suite(s,n,[(0,A),(I+.05,B,.10,'out'),(I+.30,C,.28,'ez'),(I+.60,D_,.2,'ez')],seed=2,vie=.5); Ws=anime(s,Ps,lambda t,q: np.array([26.*ease(t,I+.02,I+.12)*(1-.6*ease(t,I+.4,I+.8)),0,6.]),etoffe=2.4); tient(P,Ws,h,'R',(.06,-.10,1),(.2,1,0)); P.face(s,vc(dict(sm=.4),((I+.40,dict(sm=.8,mw=.13)),)))
    inf=P.D.hs[0][1]; dd,Hh=inf['d'],inf['h']; Wc=np.array([0,dd/2,Hh/2]); c0=np.array([-14.2,.9,1.9]); Ca,Cb=np.array([-3.6,2.9,4.2]),np.array([-11.2,1.1,3.2]); vC=(Cb-Ca)/I
    def pos(t): d=t-I; c=Cb+vC*(d if d<0 else .06*(1-math.exp(-d/.06))); return T(*c)@RZ(90+30*d)@RX(-10)@RY(163+230*(d if d<0 else .05*(1-math.exp(-d/.05))))@T(*(-Wc))
    K=[(0,(3.55,-1.45,.62),(-2.6,.42,2.35),50,-5),(I,(3.45,-1.42,.60),(-2.6,.40,2.35),49,-4,'lin'),(I+.13,(4.0,-1.62,.52),(-2.6,.36,2.42),53,5,'out'),(P.dur-.34,(3.35,-1.35,.70),(-2.1,.22,2.25),48,2,'ez'),(P.dur,(1.75,-.78,1.30),(-1.3,-.10,2.08),40,0,'ez')]; ca=cam_de(K)
    T0=eclate(P,pos,I,c0,24.,0,48,3,v=(7.,20.),haut=(0.,7.),vers=(5.,0,0),evite=((ca,lambda t: np.array([xs,0,2.15]),.80),(ca,lambda t: np.array([xs,0,1.25]),.60)))
    lm=bl.light('POINT','mais',0,hx('#ffab55'),shadow_soft_size=.6); bl.A.mats(lm,[T(*((pos(t)@np.append([0,-1.6,3.],1))[:3])) for t in P.t]); fx.lumiere(lm,[420. if t<I+.03 else 0. for t in P.t])
    o_=np.array([-12.6,.8,2.4]); M('fumeeE',_pr.fumee_mat,teinte='#7a6a66',a=.95,p=1.4,emi=.05); M('poudre',_pr.fumee_mat,teinte='#9a90a6',a=.8,p=1.4)
    feu_bouffees(40,lambda r,t: tuple(o_+[r.uniform(-.8,1.4),r.uniform(-2.8,2.8),r.uniform(-1.8,2.4)]),lambda r,q,t: (r.uniform(1,9.),(q[1]-o_[1])*3.0+r.uniform(-1,1),(q[2]-1.2)*2.6+r.uniform(0,3)),n,seed=2,size=(.70,1.30),grow=2.8,life=(.38,.74),t0=I,t1=I+.26,drag=.90,up=2.2)
    bouffees(44,lambda r,t: tuple(o_+[r.uniform(-.8,1.),r.uniform(-4.,4.),r.uniform(-1.8,4.2)]),lambda r,q,t: (r.uniform(1.,8.),(q[1]-o_[1])*2.0+r.uniform(-1,1),(q[2]-1.4)*1.4+r.uniform(.2,2.)),n,mat='fumeeE',seed=5,size=(.9,1.9),grow=2.2,life=(.8,1.3),t0=I+.10,t1=I+.50,op=.9,drag=.90)
    bouffees(26,lambda r,t: (r.uniform(-11,-8),r.uniform(-6,6),.3),lambda r,q,t: (r.uniform(8,15),r.uniform(-1.5,1.5),r.uniform(.2,.9)),n,mat='poudre',seed=7,size=(.4,.8),grow=2.2,life=(.6,1.),t0=I+.06,t1=I+.30,op=.7,drag=.95)
    etincelles(P,I+.01,o_,190,(1,0,.35),.95,(8,32),(.4,1.),r=.017,seed=1,grav=6.,etale=1.4); etincelles(P,I+.15,o_,120,(1,0,.4),.95,(6,26),(.4,.8),r=.014,seed=4,grav=6.,etale=1.8); pierres(P,I+.02,tuple(o_+[.8,0,-.6]),34,(8.,20.),.55,(.12,.36),seed=8,rayon=1.4,axe=(1,0,.32),mat='timber'); pierres(P,I+.08,tuple(o_+[.8,0,.4]),30,(8.,20.),.6,(.10,.28),seed=9,rayon=1.6,axe=(1,0,.36),mat='roof_b')
    vols(P,16,lambda r,t: (o_[0]+2+r.uniform(-1,1),r.uniform(-2.5,3.5),r.uniform(1,5)),lambda r,t,of: (r.uniform(3,6),r.uniform(-2.8,2.6),r.uniform(.6,3.6)),I+.06,I+.40,(.42,.75),seed=4,ez=.8,tour=.4,rt=.8,ech=(1.2,1.),noms=('papier','linge','linge2','tuile','chapeau'))
    G=[]
    for t in P.t: k=(t-I)/.60; G.append(join([fx.onde(.5+17*eout(k,0,1,2),.0,1.5*(1-k)+.03,'feuR2',(o_[0],o_[1],0),a=(1-k)**.7),fx.onde(.3+13*eout(k,0,1,2),.0,.9*(1-k)+.03,'feuR',(o_[0],o_[1],0),a=(1-k)**.7,seed=3)]) if 0<=k<1 else None)
    fx.par_image('ondeE',G); fx.mat_time(('feuR','feuR2'),n)
    fe=lambda t: math.exp(-max(0,t-I)/.20)*(t>=I-.01)+.45*math.exp(-max(0,t-I-.20)/.22)*(t>=I+.18)
    contre(P,((lambda t: 15000*fe(t),'#ff8a35',(-10.4,-.2,3.6),1.4),(lambda t: 1700*fe(t),'#ffb866',(-4.8,-2.2,2.8),.6),(260,'#6f95ff',(-3.2,2.8,4.0),.6),(75,'#a9c0ff',(1.9,-2.8,2.7),.5),(18,'#ffb070',(1.6,1.4,1.4),.3)))
    hd=P.pts(Ws,'head',(0,-.1,.2),4.); P.camk(K,foc=lambda t: hd(t),fs=4.6,secousses=[(I,4.6,.55),(I+.20,2.6,.5)],hand=.5,trem=.3)
    finition(P,dict(exp=1.10),chocs=[(I,tuple(o_),1.3),(I+.20,tuple(o_+[1.5,2.4,1.2]),.7)],rais=(lambda t: o_,lambda t: .30*fe(t)+.03,2.4)); return P
# ------------------------------------------------------------------ k5 : trois coups dans le vide (l'un passe entre la tête et le chapeau)
def k5(X):
    P=arene(X,pl=dict(rings=2)); n=P.n; z,m=allee((2.3,4.4),-6.,7.,1.5,8); z2=lambda r: (lambda q: (q[0],abs(q[1])+.5,q[2]))(z(r)); peuple(P,m,9,z2)
    H1,H2,H3=.26,.66,1.12; s,h=souf_calme(P,.8,22.); c=Char('costaud',costaud); head_candle(c,None,True,seed=4)
    # --- lui : pivote, soulève son chapeau, glisse en arrière
    S0=pose(x=-.62,y=0,yaw=58,sR=-20,oR=15,eR=36,sL=4,oL=12,eL=20,tx=2,nx=4,nz=-16); S1=pose(x=-.80,y=.06,yaw=96,sR=-20,oR=15,eR=36,sL=-30,oL=20,eL=50,tx=-13,nx=8,nz=-46,ny=-4); S2=pose(x=-.74,y=.02,yaw=60,sR=-20,oR=15,eR=36,ikL=(.30,-.12,1.42),tx=8,nx=16,nz=-20,hz=-.20); S3=pose(x=-1.62,y=.06,yaw=56,sR=-20,oR=15,eR=36,ikL=(.32,-.10,1.38),tx=-4,nx=2,nz=-16); S4=pose(x=-1.66,y=.06,yaw=54,sR=-20,oR=15,eR=36,ikL=(.32,-.12,1.18),tx=1,nx=7,nz=-14,ny=4)
    Ps=suite(s,n,[(0,S0),(H1-.13,S1,.14,'ez'),(H2-.20,S2,.17,'ez'),(H3-.24,S3,.22,'ez'),(H3+.16,S4,.18,'back')],seed=2,vie=.4); lev=lambda t: ease(t,H2-.17,H2-.03)*(1-ease(t,H3+.14,H3+.30))
    for i,p in enumerate(Ps): t=P.t[i]; l=lev(t); p['j']={'hat':T(.02*l,.10*l,.46*l)@RX(-14*l+3*math.sin(t*30)*math.exp(-abs(t-H2)/.1))@RY(6*l)}
    Ws=anime(s,Ps,etoffe=1.8); tient(P,Ws,h,'R',lambda t: (-.34,.05,1),(-1,-.2,0)); P.face(s,vc(dict(sm=.3),((H2+.05,dict(sm=.7,mw=.13)),(H3-.1,dict(sm=.35,mw=.11)))))
    # --- l'autre : crochet en fente, saut et crochet haut, puis il s'abat des deux poings
    yw=-66; q=lambda tz,f=-40,**k: pose(yaw=yw,tz=tz,nz=face_a(yw,tz,f),**k)
    C0=q(-34,tx=20,nx=-10,hz=-.10,sR=30,oR=20,eR=100,sL=30,oL=20,eL=90); C1=q(38,tx=22,nx=-14,hz=-.16,sR=96,oR=6,eR=4,sL=10,oL=30,eL=96); C1b=q(30,tx=26,nx=-10,hz=-.24,sR=70,oR=10,eR=30,sL=-20,oL=34,eL=80); C2a=q(28,tx=-4,nx=-14,sR=20,oR=30,eR=80,sL=26,oL=74,eL=70); C2=q(-44,tx=8,nx=-10,sR=10,oR=36,eR=80,sL=104,oL=16,eL=6); C3a=q(0,tx=-26,nx=-4,sR=176,oR=12,eR=40,sL=176,oL=12,eL=40); C3=q(0,tx=64,nx=-40,hz=-.30,sR=62,oR=4,eR=8,sL=62,oL=4,eL=8); C4=q(0,tx=58,nx=-20,hz=-.30,sR=58,oR=6,eR=14,sL=58,oL=6,eL=14)
    Pc=suite(c,n,[(0,C0),(H1-.10,C1,.10,'in'),(H1+.03,C1b,.10,'ez'),(H2-.22,C2a,.13,'ez'),(H2-.07,C2,.08,'in'),(H2+.10,C3a,.20,'ez'),(H3-.09,C3,.085,'in'),(H3+.02,C4,.25,'ez')],seed=3,vie=.7)
    XP=[(0,(2.7,-.05,0)),(0.,(.42,-.05,0),H1-.02,'lin'),(H1+.02,(.30,-.05,0),.14,'out'),(H2+.05,(.10,-.05,0),.3,'ez'),(H3-.26,(-.48,-.05,0),.25,'ez')]
    zj=lambda t: 0. if t<H2-.20 or t>H3 else (1.05*math.sin(math.pi*.5*min(1,(t-H2+.20)/.24)) if t<H2+.12 else 1.05*max(0.,1-((t-H2-.12)/(H3-H2-.12))**2.1))
    for i,p in enumerate(Pc): t=P.t[i]; x_=cles(t,XP); p['x'],p['y'],p['z']=x_[0],x_[1],zj(t)
    air=lambda t: ease(t,H2-.20,H2-.10)*(1-ease(t,H3-.08,H3)); fp=lambda d: (lambda t: np.array([cles(t,XP)[0]+(.36 if d=='R' else -.26)+(0 if t<H3-.1 else (.05 if d=='R' else .10)),(.20 if d=='R' else -.24),0.])); pieds(c,Pc,dict(R=fp('R'),L=fp('L')),air=air,repli=dict(R=(-.03,-.12,-.22),L=(.03,.10,-.24))); course(Pc,-.2,H1-.04,1.1)
    Wc=anime(c,Pc,f=15.,z=.65); P.face(c,visage({**COST,'mouth':'open','mo':.9,'mw':.30},None,(),((H1+.05,dict(mouth='teeth',mo=.6,mw=.24)),(H2-.08,dict(mouth='open',mo=1.,mw=.32)),(H2+.08,dict(mouth='teeth',mo=.7,mw=.26,openL=1.2,openR=1.2)),(H3-.12,dict(mouth='open',mo=1.,mw=.32,openL=.9,openR=.9)),(H3+.12,dict(mouth='wavy',mw=.2,sweat=.8,ba=-10,openL=1.1,openR=1.1)))))
    fR,fL=P.pts(Wc,'handR',(0,0,-.10),0),P.pts(Wc,'handL',(0,0,-.10),0); hd=P.pts(Ws,'head',(0,-.1,.18),0); mesures_k5(P,c,s,Wc,Ws,H1,H2,H3)
    # souffle d'air de chaque coup
    G=[None]*n
    for t0,f_,k_ in ((H1,fR,1.),(H2,fL,1.2)):
        for i,t in enumerate(P.t):
            u=(t-t0)/.34
            if 0<=u<1:
                a=f_(t0); th=np.linspace(0,2*math.pi,70); r_=.10+.95*eout(u,0,1,2)*k_; x=a[0]-.30-3.2*u*k_; ra=np.stack([0*th,np.cos(th),np.sin(th)],1); g=[fx.bande(np.array([x+.35*j,a[1],a[2]])+ra*r_*(1-.22*j),ra,.16*(1-.5*u),'soufR',np.full(70,(1-u)**.8*(1-.3*j)*.9),1.,5) for j in range(3)]; G[i]=join(([G[i]] if G[i] is not None else [])+g)
    fx.par_image('air',G); fx.mat_time(('soufR',),n)
    pi=np.array([fR(H3+.02)[0]*.5+fL(H3+.02)[0]*.5,-.05,.05]); fissures(P,H3,pi,1.7,11,seed=2); pierres(P,H3,pi,30,(2.4,7.),.85,(.06,.19),seed=5,rayon=.5); etincelles(P,H3,pi,90,(0,0,1),1.,(2,7),mat='goutte',r=.005,seed=2,nom='go',long=.012); etincelles(P,H3,pi,60,(0,0,1),.95,(3,9),seed=3)
    poussiere(P,16,lambda r,t: (pi[0]+r.uniform(-.5,.5),pi[1]+r.uniform(-.4,.5),.15),lambda r,q_,t: ((q_[0]-pi[0])*6+r.uniform(-1,1),r.uniform(.2,2.4),r.uniform(.4,2.)),H3,H3+.05,(.3,.6),(.5,.9),seed=4,op=.7)
    G=[]
    for t in P.t: k=(t-H3)/.45; G.append(fx.onde(.3+5.2*eout(k,0,1,2),.0,.55*(1-k)+.02,'feuR2',(pi[0],pi[1],0),a=(1-k)**.7) if 0<=k<1 else None)
    fx.par_image('ondeK',G); fx.mat_time(('feuR2',),n)
    # le locataire, tasse en main, suit le match
    lo=Char('loc2',habitant,seed=27,skin='skin1',fem=False,hair='court',hairc='gris',hat=None,top='creme',vest='gilet',vestc='prune',skirt=False,beard=False,moust=True,glasses=True,w=.95,h=.95,face=dict(blush=.2,sm=.3,openL=.9,openR=.9,lid=.2)); head_candle(lo,None,True,seed=8)
    ga=lambda t: 26*math.cos(math.pi*(ease(t,H1-.12,H1+.02)+ease(t,H2-.12,H2+.02)+ease(t,H3-.1,H3+.05))); Pl=[pose(x=.35,y=3.1,yaw=4,sR=58,oR=-6,eR=92,sL=8,oL=8,eL=20,tx=3,nx=2,nz=ga(t),z=.05*math.exp(-max(0,t-H3)/.1)*abs(math.sin((t-H3)*20))*(t>H3)) for t in P.t]; Wl=lo.bake(Pl); lo.Mb=fx.follow_candle(lo,Wl); lo.face(blush=.2,sm=.4,openL=.95,openR=.95,lid=.15,brow=.05); bl.obj('tasse2',bl.mesh('tasse2',tasse()),lo.ob['handR'],T(-.02,-.05,-.13)@RX(80)@S(1.5))
    cc=P.pts(Wc,'torso',(0,0,.4),4.)
    P.camk([(0,(.75,-4.9,.75),(.02,0,1.62),50,5),(H1-.03,(.20,-4.75,.78),(-.34,0,1.64),51,2,'lin'),(H1+.06,(-.05,-4.2,.92),(-.42,0,1.62),50,-5,'out'),(H2-.05,(-.05,-4.1,.95),(-.36,0,2.02),49,-2,'ez'),(H2+.06,(-.18,-3.65,1.25),(-.42,0,2.12),48,5,'out'),(H3-.08,(-.25,-4.3,.85),(-.72,0,1.78),52,3,'ez'),(H3+.05,(-.40,-4.6,.50),(-.92,0,1.54),53,-6,'out'),(P.dur,(-.60,-4.1,.72),(-1.02,0,1.62),49,-3,'ez')],foc=lambda t: L3(hd(t),cc(t),.4),fs=3.,secousses=[(H1,1.6,.3),(H2,2.0,.3),(H3,4.4,.5)],hand=.5,trem=.2)
    contre(P,((230,'#6f95ff',(-3.4,3.8,3.9),.6),(230,'#7fa4ff',(3.4,3.6,3.7),.6),(92,'#b4c6ff',(-2.0,-3.4,3.0),.55),(46,'#ffb877',(1.9,-2.7,1.9),.4),(lambda t: 420*math.exp(-max(0,t-H3)/.09)*(t>=H3-.01),'#ffb060',tuple(pi+[0,-.5,.5]),.3)))
    finition(P,dict(exp=1.12),chocs=[(H1,lambda t: fR(H1)+[-.2,0,0],.35,(.85,.92,1.)),(H2,lambda t: fL(H2)+[-.2,0,0],.45,(.85,.92,1.)),(H3,pi,1.15)],traits=[(0.,H1,.24,dict(c=(.5,.5),r0=.32,n=70,mode='par',ang=2.,col=(1.,.90,.74))),(H2+.16,H3,.24,dict(c=(.5,.5),r0=.34,n=70,mode='par',ang=88.,col=(1.,.90,.74)))]); return P
def mesures_k5(P,c,s,Wc,Ws,H1,H2,H3):
    """marge entre les poings et lui (tête, chapeau, buste)"""
    f=[]
    for nom,t0,D in (('direct',H1,'handR'),('crochet',H2,'handL')):
        b=(9,None)
        for i in range(max(0,int((t0-.12)*FPS)),min(P.n,int((t0+.14)*FPS)+1)):
            p=(Wc[i][D]@np.array([0,0,-.08,1]))[:3]
            for j,(x,y,z0,z1) in dict(head=(.20,.19,.02,.42),torso=(.24,.17,.05,.80),hat=(.30,.30,-.02,.40)).items():
                q=(np.linalg.inv(Ws[i][j])@np.append(p,1))[:3]; d=np.array([max(0,abs(q[0])-x),max(0,abs(q[1])-y),max(0,z0-q[2],q[2]-z1)]); d=np.linalg.norm(d)-.14
                if d<b[0]: b=(d,'%s image %d'%(j,i))
        f.append('%s : marge %.0f mm (%s)'%(nom,1000*b[0],b[1]))
    print('   '+' ; '.join(f),flush=True)
# ------------------------------------------------------------------ k6 : la mamie appelle toute la foudre du quartier
ARCS=[(-9.,8.5,10.),(8.5,6.5,11.),(3.0,9.,14.),(10.5,-1.5,9.),(-2.,11.,12.),(6.,12.,9.)]
def foudre(a,b,seed,r=.026,amp=.13,br=5,fil=2):
    """gros trait et filaments qui l'accompagnent"""
    a,b=np.asarray(a,float),np.asarray(b,float); return join([eclair(a,b,seed=seed,r=r,amp=amp,br=br)]+[eclair(a,b,seed=seed+100*(q+1),r=r*.34,amp=amp*1.5,br=2) for q in range(fil)])
def lum_foudre(P,pts,vals,nom='lf_',e=1.,col='#b9d0ff',r=.10): l=bl.light('POINT',nom,0,hx(col),shadow_soft_size=r); bl.A.mats(l,[T(*np.asarray(p,float)) for p in pts]); fx.lumiere(l,[e*v for v in vals]); return l
def ciel_foudre(P,vals,e=2.4,rot=(.35,.45,-.8)): s_=bl.light('SUN','cielf',0,hx('#a9c2ff'),bl.look((0,0,0),rot)); fx.lumiere(s_,[e*v for v in vals]); return s_
def mamie_volante(P,x,y,yaw,cl,haut,nom='mamie',seed=5):
    c=Char(nom,mamie); head_candle(c,None,True,seed=2); Ps=suite(c,P.n,cl,seed=seed)
    for i,p in enumerate(Ps): t=P.t[i]; z=haut(t); u=min(1,max(0,z)/.46); p['x'],p['y'],p['yaw']=x,y,p.get('yaw',yaw); p['z']=z+.035*u*math.sin(t*9); p['kR']=p.get('kR',0)+26*u+5*math.sin(t*8)*u; p['kL']=p.get('kL',0)+40*u-5*math.sin(t*8)*u; p['fR']=p.get('fR',0)+26*u; p['fL']=p.get('fL',0)+30*u
    return c,Ps
def k6(X):
    KC=[(0,(1.55,-1.55,.42),(3.35,-.05,1.05),44,-7),(.24,(1.45,-1.62,.34),(3.35,-.05,1.16),46,-6,'ez'),(.46,(1.00,-2.60,.22),(3.35,.05,1.95),57,6,'back'),(X.dur-.22,(1.05,-2.70,.34),(3.35,.05,2.95),55,2,'ez'),(X.dur,(1.15,-2.30,.90),(3.20,-.05,2.95),50,-4,'out')]
    P=arene(X,pl=dict(rings=2),mp=lune_en((1.05,-2.7,.34),(3.35,.05,2.95),55,2,.60,.30,170),mr=19); n=P.n; z,m=allee((2.6,4.6),-3.,11.,1.5,8); z2=lambda r: (lambda q: (q[0]+(1.6 if abs(q[0]-3.3)<1.2 else 0),abs(q[1])+.9,q[2]))(z(r)); peuple(P,m,9,z2); tH=.30; tL=X.dur-.17
    A=pose(yaw=-46,sR=34,oR=14,eR=104,sL=34,oL=14,eL=104,tx=24,nx=14,hz=-.12,gR=12,kR=20,gL=12,kL=20); B=pose(yaw=-46,sR=150,oR=46,eR=14,sL=150,oL=46,eL=14,tx=-10,nx=-6,nz=4); B2=pose(yaw=-46,sR=142,oR=52,eR=22,sL=142,oL=52,eL=22,tx=-6,nx=8,nz=6,ny=4); C=pose(yaw=-52,sR=160,oR=30,eR=70,sL=160,oL=30,eL=70,tx=-22,nx=12,nz=2); D_=pose(yaw=-58,sR=96,oR=2,eR=3,sL=96,oL=2,eL=3,tx=26,nx=-14)
    c,Ps=mamie_volante(P,3.35,0.,-46,[(0,A),(tH-.12,B,.13,'out'),(tH+.10,B2,.4,'ez'),(tL-.20,C,.14,'ez'),(tL-.03,D_,.07,'in')],lambda t: .46*ease(t,tH-.06,tH+.22)+1.35*ease(t,tH+.08,tL)); el=lambda t: ease(t,tH,tH+.05)
    for i,p in enumerate(Ps): t=P.t[i]; k=el(t)*(t<tL); p['nz']+=1.6*k*math.sin(t*150); p['x']+=.006*k*math.sin(t*190)
    Ws=anime(c,Ps,lambda t,q: np.array([6*math.sin(t*9+q[2]*3),4*math.sin(t*7),30.*el(t)]),etoffe=1.8); P.face(c,visage(dict(gx=.2,gy=.1,sm=.2,mw=.13,ba=8),None,(),((tH-.02,dict(mouth='open',mo=.9,mw=.24,ba=16,openL=1.12,openR=1.12,gy=.35)),(tH+.35,dict(mouth='teeth',mo=.7,mw=.26,sm=.6,ba=18,openL=.9,openR=.9,gx=.55,gy=.05)),(tL-.05,dict(mouth='open',mo=1.,mw=.30)))))
    hR,hL=P.pts(Ws,'handR',(0,0,-.16),0),P.pts(Ws,'handL',(0,0,-.16),0); E=[]; vis=[]; mid=[]; q=np.random.default_rng(4)
    for i,t in enumerate(P.t):
        a,b=hR(t),hL(t); m_=(a+b)/2; mid.append(m_+[-.25,-.75,.30]); k=i//2; g=[]
        if tH<=t<tL-.02:
            nb=2+min(4,int((t-tH)/.13)); on=(k*7+3)%5!=0
            if on: g+=[foudre(((-9.,8.5,10.),(-3.,11.,13.),(-7.,3.,12.),(9.5,6.5,10.),(6.,11.,13.),(11.,1.5,10.))[(k+j)%3+3*(j%2)],(a,b)[j%2],k*11+j,r=.012+.010*((k+j)%3==0),amp=.12,br=4,fil=1) for j in range(nb)]
            up=(a+b)/2+[0,.05,.62+.12*math.sin(k*2.)]; g+=[join([eclair(a,up,seed=k*5+e,r=.008,amp=.20,br=2),eclair(up,b,seed=k*5+e+50,r=.008,amp=.20,br=2)]) for e in range(1+k%2)]+[eclair(h_,h_+q.normal(0,.20,3)+[.10*g_,0,.06],seed=i*3+e+9*g_,r=.005,amp=.25,br=1) for h_,g_ in ((a,-1),(b,1)) for e in range(2)]; vis.append((.55+.45*((k*5)%3)/2)*(1. if on else .35)*ease(t,tH-.03,tH+.3))
        elif t>=tL-.02: u=t-tL; g+=[foudre(m_,m_+np.array([-5.2,-1.9,-.35])+q.normal(0,.12,3),i*7+e,r=.050-.012*e,amp=.09,br=6,fil=2) for e in range(2)]+[eclair(m_,m_+q.normal(0,.5,3),seed=i*3+e,r=.010,amp=.25,br=1) for e in range(5)]; vis.append(1.6)
        else: vis.append(0.)
        E.append(join(g) if g else None)
    fx.par_image('arcM',E); lum_foudre(P,mid,vis,'lf_m',125.); ciel_foudre(P,vis,1.7,(.35,.55,-.75)); G=[]
    for t in P.t: k=(t-tH)/.5; G.append(fx.onde(.2+4.4*eout(k,0,1,2),.0,.5*(1-k)+.02,'soufR',(3.35,0,0),a=(1-k)**.7) if 0<=k<1 else None)
    fx.par_image('ondeM',G); fx.mat_time(('soufR',),n); etincelles(P,tH+.01,tuple((hR(tH)+hL(tH))/2),90,(0,0,1),1.,(2,8),mat='etincB',seed=1); etincelles(P,tH+.02,(3.35,0,.05),70,(0,0,1),1.,(1.5,5),mat='goutte',r=.0045,seed=2,nom='go',long=.012)
    fx.braises(150,lambda r,t: (3.35+r.uniform(-1.5,1.5),r.uniform(-1.3,1.6),r.uniform(0,.4)),lambda r,q_,t: (r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(1.2,3.6)),n,seed=3,size=(.004,.011),t0=tH,mat='etincB'); pierres(P,tH+.03,(3.35,0,.05),16,(.8,2.2),.5,(.04,.10),seed=5,rayon=.8,grav=1.2)
    hd=P.pts(Ws,'head',(0,-.1,.2),4.); P.camk(KC,foc=lambda t: hd(t),fs=3.4,secousses=[(tH,2.4,.4),(tL,3.6,.4)],hand=.5,trem=.25)
    contre(P,((190,'#6f95ff',(5.6,2.8,3.4),.6),(150,'#7fa4ff',(1.2,3.2,3.0),.6),(30,'#ffcf9c',(1.7,-1.9,1.4),.35),(lambda t: 14*(1-.5*el(t)),'#ffb070',(4.4,-1.6,1.3),.3)))
    finition(P,dict(exp=1.08),chocs=[(tH,lambda t: (hR(t)+hL(t))/2,.7,(.82,.90,1.)),(tL,lambda t: (hR(tL)+hL(tL))/2,1.5,(.86,.93,1.))],rais=(lambda t: (hR(t)+hL(t))/2,lambda t: .22*el(t),2.2,(.62,.76,1.))); return P
# ------------------------------------------------------------------ k7 : paratonnerre
def autour(S_,t,z0,z1,seed,r=.006,ec=.06,m=9):
    """décharge qui rampe le long de la hampe"""
    q=np.random.default_rng(seed); zz=np.linspace(z0,z1,m); th=q.uniform(0,6.28)+np.cumsum(q.uniform(.6,1.8,m)); P_=S_.pt(t,np.stack([ec*np.cos(th),ec*np.sin(th),zz],1)[0]) if False else np.array([S_.pt(t,(ec*math.cos(a),ec*math.sin(a),z)) for a,z in zip(th,zz)]); return join([eclair(P_[j],P_[j+1],seed=seed+j,r=r,amp=.16,n=3,br=0 if j%3 else 1) for j in range(m-1)])
def k7(X):
    T1,T2,T3,T4=.22,.58,.96,1.27; xs=-.72; MX_=np.array([1.75,3.4]); HM=4.35
    K=[(0,(-.95,-5.0,.50),(.12,.7,2.30),57,4),(T1+.08,(-.85,-4.7,.50),(.04,.7,2.50),57,-4,'ez'),(T2-.10,(-.80,-4.65,.50),(.06,.7,2.30),57,-2,'ez'),(T2+.08,(-.55,-4.9,.58),(.14,.5,1.95),59,5,'out'),(T3+.10,(-.75,-4.35,.62),(.02,.7,2.35),57,-3,'ez'),(T4-.04,(-.78,-4.15,.68),(-.02,.7,2.30),56,0,'lin'),(T4+.12,(-.95,-5.7,.95),(.12,.5,1.85),59,4,'out'),(X.dur,(-1.05,-5.5,.90),(.10,.5,1.85),58,2,'ez')]
    P=arene(X,pl=dict(rings=2),mp=lune_en((-.80,-4.6,.55),(.04,.7,2.35),57,0,.69,.235,170),mr=23); n=P.n; z,m=allee((3.4,5.6),-7.,9.,1.5,8); z2=lambda r: (lambda q: (q[0],abs(q[1])+1.2,q[2]))(z(r)); peuple(P,m,9,z2); s,h=souf_calme(P,.8,20.)
    # --- lui : une main, trois petits gestes
    S0=pose(x=xs,yaw=70,sR=24,oR=10,eR=58,sL=4,oL=12,eL=18,tx=1,nx=4,nz=-14); S1=pose(x=xs,yaw=74,sR=62,oR=8,eR=40,sL=-6,oL=14,eL=24,tx=-3,nx=0,nz=-14,ny=-4); S2=pose(x=xs,yaw=66,sR=74,oR=16,eR=20,sL=-12,oL=18,eL=30,tx=5,nx=10,nz=-16,ny=5); S3=pose(x=xs,yaw=78,sR=84,oR=6,eR=8,sL=-20,oL=16,eL=40,tx=3,nx=3,nz=-10); S3b=pose(x=xs,yaw=78,sR=80,oR=6,eR=16,sL=-20,oL=16,eL=40,tx=-3,nx=1,nz=-10); S4=pose(x=xs,yaw=66,sR=26,oR=12,eR=52,sL=4,oL=12,eL=18,tx=3,nx=9,nz=-14,hz=-.03)
    Ps=suite(s,n,[(0,S0),(T1-.10,S1,.09,'ez'),(T2-.12,S2,.11,'ez'),(T3-.14,S3,.13,'ez'),(T3+.02,S3b,.2,'out'),(T4-.12,S4,.11,'in')],seed=2,vie=.4); Ws=anime(s,Ps,lambda t,q: np.array([-14.*sum(math.exp(-max(0,t-q_)/.12)*(t>=q_) for q_ in (T1,T2,T3,T3+.12))+ -10.*math.exp(-max(0,t-T4)/.15)*(t>=T4),0,8.*math.exp(-max(0,t-T4)/.15)*(t>=T4)]),etoffe=2.)
    AX=[(0,(.04,-.08,1.)),(T1-.11,(.50,.05,.86),.10,'ez'),(T1+.02,(.18,-.02,.98),.16,'out'),(T2-.13,(.82,.12,-.42),.12,'ez'),(T2+.02,(.74,.12,-.62),.12,'out'),(T3-.15,(.40,.55,.74),.14,'ez'),(T4-.13,(.03,-.05,1.),.11,'in')]
    ax=lambda t: nv(cles(t,AX)); Mb=tient(P,Ws,h,'R',ax,lambda t: np.array([1.,-.1,0]) if ax(t)[2]>.5 else np.array([0,0,1.]),(0,-.03,-.10)); S_=Suivi(Mb); P.face(s,vc(dict(sm=.3),((T2+.05,dict(sm=.6,mw=.12)),(T4+.05,dict(sm=.9,mw=.14)))))
    tip=lambda t: S_.pt(t,(0,0,HZ1+.30)); pied=lambda t: S_.pt(t,(0,0,HZ0-.15)); zmin=min(float(pied(t)[2]) for t in P.t); 
    hr=np.array([[ (np.linalg.inv(Ws[i]['head'])@np.append(S_.pt(t,(0,0,z)),1))[:3] for z in np.linspace(HZ0,HZ1,40)] for i,t in enumerate(P.t)]); dq=np.sqrt(np.maximum(0,np.abs(hr[...,0])-.21)**2+np.maximum(0,np.abs(hr[...,1])-.20)**2+np.maximum(0,np.maximum(.0-hr[...,2],hr[...,2]-1.15))**2); i_=np.unravel_index(np.argmin(dq),dq.shape); print('   hampe : %.0f mm de la tête (image %d) ; pied au plus bas %.2f m'%(1000*dq[i_],i_[0],zmin),flush=True)
    hd=P.pts(Ws,'head',(0,-.1,.2),4.); P.camk(K,foc=lambda t: hd(t),fs=4.2,secousses=[(T1,2.6,.35),(T2,3.4,.4),(T3,2.4,.4),(T4,4.0,.5)],hand=.45,trem=.22)
    # --- elle : trois lancers
    q_=lambda **k: pose(yaw=-34,**{**k,'tx':k.get('tx',0)+22,'nx':k.get('nx',0)+4}); G0=q_(sR=150,oR=16,eR=50,sL=120,oL=20,eL=70,tx=-14,nx=0); G1=q_(sR=98,oR=0,eR=2,sL=60,oL=30,eL=80,tx=14,tz=12,nx=-6); G2=q_(sR=40,oR=30,eR=80,sL=98,oL=0,eL=2,tx=14,tz=-12,nx=-6); G2a=q_(sR=170,oR=14,eR=50,sL=170,oL=14,eL=50,tx=-20,nx=2); G3=q_(sR=96,oR=0,eR=2,sL=96,oL=0,eL=2,tx=22,nx=-12); G4=q_(sR=70,oR=20,eR=40,sL=70,oL=20,eL=40,tx=4,nx=0)
    c,Pm=mamie_volante(P,MX_[0],MX_[1],-34,[(0,G0),(T1-.08,G1,.07,'in'),(T2-.09,G2,.07,'in'),(T2+.10,G2a,.18,'ez'),(T3-.09,G3,.07,'in'),(T4+.05,G4,.2,'ez')],lambda t: HM-(4.9*max(0,t-T4-.10)**2+.6*max(0,t-T4-.10))*1.6); Wm=anime(c,Pm,lambda t,q: np.array([6*math.sin(t*9+q[2]*3),4*math.sin(t*7),26.]),etoffe=1.6); P.face(c,visage(dict(gx=0,gy=0,mouth='open',mo=1.,mw=.28,ba=18),None,(),((T4+.02,dict(mouth='wavy',mw=.2,openL=1.2,openR=1.2,ba=-10)),)))
    hR,hL=P.pts(Wm,'handR',(0,0,-.16),0),P.pts(Wm,'handL',(0,0,-.16),0); sol2=np.array([.92,-.80,.0]); hau=np.array([-4.6,4.,13.]); E=[]; vt=[]; q=np.random.default_rng(6); pc=pied(T4)*np.array([1,1,0]); F=[nv([math.cos(a),math.sin(a),0]) for a in np.linspace(.3,6.3,9)[:-1]]
    for i,t in enumerate(P.t):
        g=[]; v=0.; j1,j2=int(round((t-T1)*FPS)),int(round((t-T2)*FPS))
        if 0<=j1<=4 and j1!=3: g+=[foudre(hR(t),tip(t),i*7,r=.036-.005*j1,amp=.10),foudre(tip(t),hau+[q.uniform(-1,1),0,0],i*7+3,r=.034-.005*j1,amp=.12)]; v=1.-.16*j1
        if 0<=j2<=4 and j2!=3: g+=[foudre(hL(t),tip(t),i*7,r=.040-.005*j2,amp=.10),foudre(tip(t),sol2+[q.uniform(-.1,.1),q.uniform(-.1,.1),0],i*7+3,r=.036-.005*j2,amp=.14)]; v=1.1-.16*j2
        if T3-1e-3<=t<T4-.05: g+=[foudre((hR(t)+hL(t))/2,tip(t),i*7,r=.050+.010*math.sin(i*2.1),amp=.085,br=6,fil=3)]; v=1.25+.25*math.sin(i*2.3)
        if T3+.02<=t<T4+.05: g+=[autour(S_,t,HZ1,lerp(HZ1,HZ0,ease(t,T3,T3+.18)),i*5+e,r=.007,ec=.05+.03*e) for e in range(3)]; v=max(v,.35)
        if T4<=t<T4+.24: u=(t-T4)/.24; r1=.4+5.6*eout(u,0,1,2); r0=max(0.,r1-2.4); g+=[eclair(pc+f*r0+[0,0,.05],pc+f*r1+[0,0,.05]+q.normal(0,.12,3)*[1,1,0],seed=i*9+e,r=.016*(1-.6*u),amp=.15,br=3) for e,f in enumerate(F)]; v=max(v,1.1*(1-u))
        E.append(join(g) if g else None); vt.append(v)
    fx.par_image('arcS',E); lum_foudre(P,[tip(t)+nv(P.t[0]*0+np.array([-.9,-4.4,.9])-tip(t))*.28 if t<T4-.03 else pc+[0,-.3,.5] for t in P.t],vt,'lf_s',300.); lum_foudre(P,[(hR(t)+hL(t))/2+[-.2,-.3,0] for t in P.t],[v*(t<T4-.05) for v,t in zip(vt,P.t)],'lf_g',160.); ciel_foudre(P,vt,1.5,(-.2,.6,-.7))
    for t0,p_,f_ in ((T1,tip(T1),1.),(T2,tip(T2),1.),(T3,tip(T3),1.3)): etincelles(P,t0,tuple(p_),int(110*f_),(-.3,-.2,.6),.95,(3,12),mat='etincB',seed=int(t0*100)); etincelles(P,t0,tuple(p_),40,(-.2,0,.6),.9,(2,8),seed=int(t0*100)+3,nom='eo'); eclat_etoile(P,t0,p_,.55*f_,seed=int(t0*100))
    pierres(P,T2+.01,tuple(sol2),30,(2.4,7.5),.85,(.06,.20),seed=5,rayon=.4); fissures(P,T2,sol2,1.3,9,seed=2); etincelles(P,T2+.01,tuple(sol2),80,(0,0,1),.9,(2,8),seed=77,nom='es'); etincelles(P,T2+.01,tuple(sol2),80,(0,0,1),1.,(2,6),mat='goutte',r=.005,seed=2,nom='go',long=.012); etincelles(P,T4,tuple(pc+[0,0,.04]),130,(0,0,1),1.2,(2,7),mat='goutte',r=.0055,seed=3,nom='gp',long=.014,etale=.5); etincelles(P,T4,tuple(pc+[0,0,.05]),110,(0,0,1),1.2,(3,11),mat='etincB',seed=9,nom='ep')
    poussiere(P,9,lambda r,t: (sol2[0]+r.uniform(-.4,.4),sol2[1]+r.uniform(-.3,.4),.15),lambda r,qq,t: ((qq[0]-sol2[0])*5,r.uniform(.1,1.6),r.uniform(.5,2.)),T2+.01,T2+.05,(.25,.5),(.4,.8),seed=4,op=.6)
    G=[]
    for t in P.t: k=(t-T4)/.42; G.append(join([fx.onde(.2+7.5*eout(k,0,1,2),.0,.75*(1-k)+.02,'soufR',tuple(pc),a=(1-k)**.6),fx.onde(.1+5.6*eout(k,0,1,2),.0,.5*(1-k)+.02,'soufR',tuple(pc),a=(1-k)**.6,seed=4)]) if 0<=k<1 else None)
    fx.par_image('ondeT',G); fx.mat_time(('soufR',),n)
    contre(P,((300,'#6f95ff',(-3.4,2.6,3.8),.6),(170,'#7fa4ff',(1.4,2.2,3.2),.6),(60,'#b9ccff',(.9,1.6,6.6),.5),(95,'#a9c0ff',(-2.4,-3.0,2.9),.5),(16,'#ffae66',(.6,-2.6,1.4),.35)))
    finition(P,dict(exp=1.06),chocs=[(T1,tuple(tip(T1)),.8,(.82,.90,1.)),(T2,tuple(tip(T2)),.9,(.82,.90,1.)),(T3,tuple(tip(T3)),.7,(.82,.90,1.)),(T4,tuple(pc),1.1,(.82,.90,1.))],rais=(lambda t: tip(t),lambda t: .16*min(1.,vt[min(n-1,int(round(t*FPS)))]),2.2,(.62,.76,1.))); return P
# ------------------------------------------------------------------ k8 : il n'a même pas ouvert les yeux
def k8(X):
    P=arene(X,W=1080,H=1920,spp=3,pl=dict(rings=2),mp=lune_en((.55,-1.75,1.86),(0,0,2.03),34,-3,.86,.16,170),mr=13); n=P.n; s,h=souf_calme(P,.6,20.); te=X.w('k02','yeux')
    A=pose(yaw=10,sR=14,oR=10,eR=62,sL=4,oL=10,eL=14,tx=2,nx=3,nz=6,ny=0); B=pose(yaw=10,sR=14,oR=10,eR=62,sL=4,oL=10,eL=14,tx=1,nx=-2,nz=4,ny=5); C=pose(yaw=10,sR=14,oR=10,eR=62,sL=4,oL=10,eL=14,tx=2,nx=5,nz=5,ny=3)
    Ps=suite(s,n,[(0,A),(te-.40,B,.4,'ez'),(te+.10,C,.35,'ez')],seed=2,vie=.7); Ws=anime(s,Ps,lambda t,q: np.array([-3+2*math.sin(t*4),1.,2.]),etoffe=1.2); tient(P,Ws,h,'R',(-.10,-.05,1),(-1,-.35,0)); P.face(s,vc(dict(sm=.10,mw=.10,brow=0.),((te-.38,dict(brow=.10,sm=.12)),(te+.06,dict(brow=0.,sm=.95,mw=.15)))))
    q=np.random.default_rng(3); E=[]; vv=[]; cen=[]
    for i,t in enumerate(P.t):
        f=1-.72*ease(t,.25,1.25); k=i//2; g=[]; w=Ws[i]['hat'] if 'hat' in Ws[i] else Ws[i]['head']; hz_=0.
        for e in range(4):
            if (k*7+e*5)%6>4*f+.8: continue
            a=k*.9+e*1.7+q.uniform(-.2,.2); b=a+q.uniform(.35,.8); p1=(w@np.array([.335*math.cos(a),.335*math.sin(a),.02,1]))[:3]; p2=(w@np.array([.335*math.cos(b),.335*math.sin(b),.02,1]))[:3]; g.append(eclair(p1,p2,seed=k*13+e,r=.0042*f+.0012,amp=.26,n=4,br=2))
        if (k*3)%4<3*f: a=k*1.3; g.append(eclair((w@np.array([.26*math.cos(a),.26*math.sin(a),.05,1]))[:3],(w@np.array([.06*math.cos(a+1),.06*math.sin(a+1),.60,1]))[:3],seed=k*17,r=.0040*f+.001,amp=.2,n=4,br=2))
        E.append(join(g) if g else None); vv.append(f*(.35+.65*((k*5)%7)/6)*(1. if g else 0.)); a=k*.9; cen.append((w@np.array([.45*math.cos(a),-.42,.10,1]))[:3])
    fx.par_image('arcB',E); lum_foudre(P,cen,vv,'lf_b',15.,r=.05)
    fx.braises(60,lambda r,t: (r.uniform(-.9,.9),r.uniform(-.6,.8),r.uniform(1.2,2.6)),lambda r,q_,t: (r.uniform(-.2,.2),r.uniform(-.2,.1),r.uniform(.1,.6)),n,seed=3,size=(.0025,.006),mat='etincB')
    hd=P.pts(Ws,'head',(0,-.1,.18),3.); P.camk([(0,(.62,-1.95,1.80),lambda t: hd(t)+[.02,0,.10],36,-5),(te-.10,(.42,-1.62,1.92),lambda t: hd(t)+[.01,0,.05],32,-2,'ez'),(te+.10,(.36,-1.34,1.98),lambda t: hd(t)+[0,0,.02],29,2,'back'),(P.dur,(.33,-1.26,1.99),lambda t: hd(t)+[0,0,.02],28,2.5,'lin')],foc=lambda t: hd(t)+[0,-.12,0],fs=2.2,hand=.4)
    contre(P,((70,'#6f95ff',(-1.7,1.5,2.7),.4),(70,'#7fa4ff',(1.8,1.3,2.5),.4),(9.5,'#bcd0ff',(-.9,-1.9,2.5),.45),(4.,'#ffae66',(1.0,-1.3,1.5),.3)))
    finition(P,dict(exp=1.08)); return P

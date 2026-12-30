"""La ruelle la nuit : façade à colombages, une fenêtre ouverte par travée ; et la foule aux bougies retournées."""
from ville import *
from monde import *
from cast import *
import ville,creperie,fx,bl
from plan import ease,back,eout,ein
from creperie import cache
PAS=1.86; HF=(2.90,3.12,2.84,3.08,2.92,3.16,2.86,3.04); WF,HO=1.18,1.34
MUR=('w_ocre','w_rose','w_creme','w_menthe','w_corail','w_bleu','w_lila','w_jaune')
def travee(k,haut=False,pas=PAS,w=WF,h=HO):
    """une travée de maison : mur percé d'une fenêtre ouverte, rideaux, jardinière, colombages ; x centré, face vers -y"""
    r=random.Random(k*7+haut+5); z=HF[k%len(HF)]+(2.95 if haut else 0.); H=9.6; L=pas; m=MUR[k%len(MUR)]
    if haut: g=[]
    else:
        zz=[HF[k%len(HF)],HF[k%len(HF)]+2.95]; g=[box(L,.24,zz[0],0,1,m).at(0,.12,zz[0]/2),box(L,.24,zz[1]-zz[0]-h,0,1,m).at(0,.12,(zz[1]+zz[0]+h)/2),box(L,.24,H-zz[1]-h,0,1,m).at(0,.12,(H+zz[1]+h)/2)]
        for q in zz: g+=[box((L-w)/2,.24,h,0,1,m).at(s*(L+w)/4,.12,q+h/2) for s in (-1,1)]
        g+=[soft(.19,.15,H,.035,'poutre',10).at(-L/2,-.035,H/2)]+[soft(L-.19,.14,.19,.035,'poutre',8).at(0,-.03,q) for q in (2.18,5.10,8.05)]
        g+=[soft(.12,.10,.92,.03,'poutre',6).ry(s*34).at(s*(L/2-.34),-.012,1.62) for s in (-1,1)]+[soft(L,.16,.62,.05,'granitC',8).at(0,-.02,.31)]
    g+=[soft(.15,.30,.30,.03,'granitC',5).at(s*(w/2+.055),.03,z+.15+i*.31) for s in (-1,1) for i in range(int(h/.31)+1)]+[soft(w+.44,.34,.21,.035,'poutre',8).at(0,.02,z+h+.10),soft(w+.36,.44,.10,.03,'granitC',8).at(0,-.05,z-.05)]
    fl=[('fl_red','fl_pink','fl_wht'),('fl_yel','fl_org','fl_wht'),('fl_vio','fl_pink','fl_wht')][r.randrange(3)]; g+=[soft(w+.06,.24,.19,.04,'terra',8).at(0,-.38,z-.20),ville.KT.flowers(r,w-.02,9,fl).at(0,-.38,z-.10)]
    for s in (-1,1): g.append(soft(.20,.07,h*.98,.03,'vichyR' if (k+haut)%2 else 'linR',8,fn=lambda p,s=s: np.stack([p[:,0]*(1-.35*np.exp(-((p[:,2]+.10)/.22)**2))+s*.02,p[:,1]+.022*np.sin(p[:,0]*60),p[:,2]],1)).at(s*(w/2-.07),.27,z+h/2))
    g+=[box(L-.06,.06,h+.9,0,1,'murI').at(0,1.55,z+h/2),box(L-.06,1.3,.06,0,1,'murI').at(0,.90,z+h+.25),box(L-.06,1.3,.06,0,1,'murI').at(0,.90,z-.32)]+[box(.05,1.3,h+.6,0,1,'murI').at(s*(L/2-.03),.90,z+h/2) for s in (-1,1)]
    return join(g)
def ruelle(P,n=7,x0=0.):
    """monte la façade ; renvoie [(x, appui)] pour la rangée du bas puis celle du haut"""
    creperie.mats_creperie(); M('murI','#4a2f3a',rough=.95,emi='#5a2c1c',emi_k=.05); M('linR','#d8c8b0',rough=.85,sheen=.3); A=[]
    for k in range(n):
        for hb in (0,1): bl.obj('trav%d_%d'%(k,hb),bl.mesh('trav%d_%d'%(k,hb),cache('ru_trav%d_%d'%(k,hb),lambda k=k,hb=hb: travee(k,bool(hb)))),M=T(x0+k*PAS,0,0))
    return [(x0+k*PAS,HF[k%len(HF)]) for k in range(n)],[(x0+k*PAS,HF[k%len(HF)]+2.95) for k in range(n)]
# ================================================================ bougies à l'envers
def lueur_m():
    M('lueurE','#ff9a3c',emi='#ff8a2a',emi_k=9.,rough=1.,wax=False,hz=False); return torus(.047,.011,20,8,'lueurE').at(0,0,.034)
def goutte_m(): M('cireC','#fff0d2',rough=.12,coat=1.,emi='#ffb45a',emi_k=.38,wax=False); return lathe([(0,-.018),(.011,-.012,.006),(.0125,-.002,.006),(.006,.014,.004),(0,.030)],14,'cireC')
def flip_bougie(P,c,t0,d=.16,sens=1,retour=None,eclat=1.8,halo=6.,z=None):
    """la bougie d'un personnage fait un demi-tour dans son bougeoir : la flamme s'y cache, seule une couronne de feu dépasse ; retour : elle se redresse et s'embrase"""
    n=P.n; h=c.ex['ch']; K=T(0,0,h/2+.012); u=lambda t: ease(t,t0,t0+d)-(ease(t,retour,retour+d) if retour is not None else 0.); saut=lambda t: .13*math.sin(math.pi*min(1,max(0,(t-t0)/d)))+(.20*math.sin(math.pi*min(1,max(0,(t-retour)/d))) if retour is not None else 0.)
    bl.A.mats(c.ex['cand'],[T(0,0,saut(t))@K@RY(sens*180*u(t))@np.linalg.inv(K) for t in P.t])
    if 'flam' in c.ex: fx.flicker(c.ex['flam'],n,T(0,0,h+.012),seed=len(c.name),size=[max(1e-3,(1-ease(t,t0+d*.45,t0+d*.95)) if retour is None or t<retour else eclat*back(t,retour+d*.5,retour+d+.10,2.)) for t in P.t]); bl.A.hide(c.ex['flam'],[1. if (t<t0+d*.95 or (retour is not None and t>retour+d*.5)) else 0. for t in P.t])
    o=bl.obj('lu_'+c.name,bl.mesh('lueurE',lueur_m()),c.ex['boug']); v=lambda t: ease(t,t0+d*.6,t0+d*1.1)*(1. if retour is None else 1-ease(t,retour,retour+.05)); fx.par_taille(o,[max(1e-3,v(t)) for t in P.t]) if hasattr(fx,'par_taille') else bl.A.mats(o,[S(max(1e-3,v(t)*(1+.10*fx.noise1(t*8,len(c.name))))) for t in P.t])
    l=bl.light('POINT','ll_'+c.name,1.,hx('#ff9a48'),shadow_soft_size=.035); l.parent=c.ex['boug']; l.matrix_local=bl.MX(T(0,-.10,.0)); fx.lumiere(l,[max(0.,halo*v(t)*(1+.12*fx.noise1(t*9,3)))+(0. if retour is None else 26*max(0,1-abs(t-retour-d)/.25)) for t in P.t]); return o
MUET=[dict(sR=52,oR=6,eR=122,sL=52,oL=6,eL=122,nx=6,tx=5,hz=-.03),dict(sR=6,oR=13,eR=16,sL=6,oL=13,eL=16,nx=-6,hz=.02),dict(sR=60,oR=0,eR=122,sL=10,oL=14,eL=24,nz=9,tx=3),dict(sR=30,oR=2,eR=124,sL=30,oL=2,eL=124,tx=9,nx=8,hz=-.07,gR=14,kR=26,gL=12,kL=24),dict(sR=10,oR=16,eR=40,sL=58,oL=0,eL=122,nz=-11,tx=2)]
def muets(D,cle='muet',mal=False):
    """ceux qui ont de la cire chaude sur la tête et l'interdiction de crier"""
    F=[dict(mouth='teeth',mo=.35,mw=.20,openL=0.,openR=0.,brow=.10,ba=16,blush=1.4,tear=1.),dict(mouth='wavy',mw=.18,openL=1.15,openR=1.15,brow=.16,ba=-18,sweat=1.,tear=1.),dict(mouth='wavy',mw=.14,openL=0.,openR=1.1,brow=.08,ba=8,blush=1.),dict(mouth='teeth',mo=.25,mw=.16,openL=1.2,openR=1.2,gy=.6,brow=.18,ba=-14,sweat=1.)] if mal else [dict(mouth='line',mw=.14,openL=1.05,openR=1.05,brow=.06,ba=-8),dict(mouth='wavy',mw=.16,openL=1.1,openR=1.1,gx=.4,brow=.10,ba=-12,sweat=1.),dict(mouth='line',mw=.10,openL=.9,openR=.9,gx=-.4,brow=.03),dict(mouth='smile',sm=.5,mw=.16,openL=1.,openR=1.,ba=2)]
    a=creperie.PEUR; creperie.PEUR=MUET
    try: return creperie.gens(D,face=lambda k: dict(F[k%4]),cle=cle)
    finally: creperie.PEUR=a
CRI=[dict(sR=168,oR=14,eR=10,sL=168,oL=14,eL=10,nx=-16,tx=-5,hz=.03),dict(sR=160,oR=20,eR=24,sL=20,oL=30,eL=60,nx=-12,nz=6),dict(sR=30,oR=30,eR=70,sL=164,oL=16,eL=14,nx=-14,nz=-8,hz=.02),dict(sR=150,oR=40,eR=6,sL=150,oL=40,eL=6,nx=-18,tx=-8,hz=.04)]
def crieurs(D,cle='crie'):
    a=creperie.PEUR; creperie.PEUR=CRI
    try: return creperie.gens(D,face=lambda k: dict(mouth='open',mo=1.,mw=.30,ba=(14,-6)[k%2],brow=.06,openL=1.08,openR=1.08,gy=.3),cle=cle)
    finally: creperie.PEUR=a
def foule_env(P,L,A,B=None,tb=None,te=None,tr=None,seed=0,lum=(),halo=2.2,eclat=1.7,sursaut=(),env0=None,nom='fe',vie=1.):
    """L=[(x,y,cap,taille,modèle)] ; A : groupe de maillages, B : groupe à partir de tb(i) ; te(i) : la bougie se retourne et se cache ; tr(i) : elle se redresse et s'embrase ; env0 : déjà à l'envers ; lum : indices avec une vraie lumière ; sursaut=[(i,t)] : la goutte brûle"""
    D=P.D; n=P.n; f=lambda q,i,d: d if q is None else (q(i) if callable(q) else q); fm=getattr(D,'fm',None) or bl.mesh('flame',flame_mesh()); hm=bl.mesh('cbh',holder(.052)); cm=[bl.mesh('cbo%d'%k,candle(.30,.052,k)) for k in range(4)]; lm=bl.mesh('lueurE',lueur_m()); r=random.Random(seed); ss=dict(sursaut); R=[]; K=T(0,0,.162)
    for i,(x,y,cap,sz,k) in enumerate(L):
        a,tp=A[k%len(A)]; b,tq=(B or A)[k%len(B or A)]; T0=f(te,i,99.); T1=f(tr,i,99.); tB=f(tb,i,99.) if B else 99.; e0=env0 if env0 is not None else te is None; ph=r.uniform(0,6.28); d=.15; oa=bl.obj('%sA%d'%(nom,i),a); ob=bl.obj('%sB%d'%(nom,i),b) if B else None; Ma=[]; Mh=[]; Mc=[]; Mf=[]; Ml=[]; sf=[]; sl=[]; ha=[]
        for t in P.t:
            z=.010*math.sin(t*2.4+ph)*vie; q=1.
            if i in ss and t>=ss[i]: s_=t-ss[i]; z+=.11*max(0.,math.sin(min(math.pi,s_*13)))*(s_<.26); q=1+.10*math.sin(s_*30)*math.exp(-s_*7)
            if B and t>=tB: s_=t-tB; z+=.16*abs(math.sin(s_*7+ph))*math.exp(-s_*.6); q=1+.08*math.sin(s_*26)*math.exp(-s_*7)
            Ma.append(T(x,y,z)@RZ(cap+2.*vie*fx.noise1(t*.8+ph,i))@RY(1.2*vie*math.sin(t*1.9+ph))@S(sz/q**.5,sz/q**.5,sz*q)); top=np.asarray(tq if B and t>=tB else tp); h=Ma[-1]@np.array([*(top+[0,0,.105+.012*math.sin(t*2.1+ph)]),1.]); m=T(*h[:3])@RZ(cap)@S(sz); Mh.append(m); u=(1. if e0 else ease(t,T0,T0+d))-ease(t,T1,T1+d); j=.13*(math.sin(math.pi*min(1,max(0,(t-T0)/d))) if t<T1 else 1.6*math.sin(math.pi*min(1,max(0,(t-T1)/d)))); mc=m@T(0,0,j)@K@RY((1 if i%2 else -1)*180*u)@np.linalg.inv(K); Mc.append(mc); w=(mc@np.array([0,0,.312,1.]))[:3]
            fl=(0. if e0 else 1-ease(t,T0+d*.45,T0+d*.95)) if t<T1 else eclat*back(t,T1+d*.5,T1+d+.12,2.); sf.append(max(1e-3,fl)); Mf.append(T(*w)@S(1.15*sz*max(1e-3,fl)*(1+.07*fx.noise1(t*7,i)),1.15*sz*max(1e-3,fl),1.15*sz*max(1e-3,fl)*(1+.14*fx.noise1(t*9,i+3)))); lv=(1. if e0 else ease(t,T0+d*.6,T0+d*1.1))*(1-ease(t,T1,T1+.05)); sl.append(lv); Ml.append(m@S(max(1e-3,lv*(1+.10*fx.noise1(t*6,i))))); ha.append(0. if B and t>=tB else 1.)
        bl.A.mats(oa,Ma)
        if B: bl.A.mats(ob,Ma); bl.A.hide(oa,ha); bl.A.hide(ob,[1-q for q in ha])
        o=bl.obj('%sH%d'%(nom,i),hm); bl.A.mats(o,Mh); o=bl.obj('%sC%d'%(nom,i),cm[i%4]); bl.A.mats(o,Mc)
        if max(sf)>.01: o=bl.obj('%sF%d'%(nom,i),fm); bl.A.mats(o,Mf); bl.A.hide(o,[1. if q>.01 else 0. for q in sf])
        if max(sl)>.01: o=bl.obj('%sL%d'%(nom,i),lm); bl.A.mats(o,Ml); bl.A.hide(o,[1. if q>.01 else 0. for q in sl])
        if i in lum: l=bl.light('POINT','%sP%d'%(nom,i),1.,hx('#ff9a48'),shadow_soft_size=.04); bl.A.mats(l,[m@T(0,-.13,.01) for m in Mh]); fx.lumiere(l,[max(0.,halo*sl[a_]*(1+.12*fx.noise1(t*9,i)))+8.*min(1.2,sf[a_])*(sf[a_]>.01) for a_,t in enumerate(P.t)])
        R.append(np.array([m[:3,3] for m in Mh]))
    return R
def gouttes(P,H,L,seed=0,chute=.13,dz=.02,nom='gt'):
    """gouttes de cire chaude : L=[(indice dans H, instant d'arrivée)] ; elles gonflent sous le bougeoir, tombent, éclatent"""
    gm=bl.mesh('gouttE',goutte_m()); r=random.Random(seed)
    for k,(i,tk) in enumerate(L):
        p0=H[i]; o=bl.obj('%s%d'%(nom,k),gm); Ms=[]; dx,dy=r.uniform(-.03,.03),-.045
        for a,t in enumerate(P.t): b=p0[a]; g=ease(t,tk-.45,tk-.10); f=min(1,max(0,(t-tk+.09)/.09)); e=ease(t,tk,tk+.05); Ms.append(T(b[0]+dx,b[1]+dy,b[2]-dz-(chute-.03)*f*f)@S(max(1e-3,1.25*g*(1+1.3*e)),max(1e-3,1.25*g*(1+1.3*e)),max(1e-3,1.25*g*(1-.72*e))))
        bl.A.mats(o,Ms)
def surface(c):
    """tout ce que porte la tête (crâne, cheveux, chapeau) en un arbre de triangles, dans le repère de la tête"""
    from mathutils.bvhtree import BVHTree
    O={'head':np.zeros(3)}
    for q in c.J:
        if q not in O and c.J[q] in O: O[q]=O[c.J[q]]+c.off[q]
    V=[]; Fc=[]; k0=0
    for q,o in O.items():
        for g in c.geo.get(q,[]):
            if len(g.t): V.append(np.asarray(g.v,float)+o); Fc.append(np.asarray(g.t)+k0); k0+=len(g.v)
    V=np.concatenate(V); return BVHTree.FromPolygons([tuple(v) for v in V],[tuple(int(a) for a in f) for f in np.concatenate(Fc)]),float(V[:,2].max())
def sommet(c,x=0.,y=0.):
    """hauteur de la tête (ou du chapeau) au point (x,y), dans le repère de la tête"""
    B,zt=surface(c); h=B.ray_cast((x,y,zt+.3),(0,0,-1)); return zt if h[0] is None else float(h[0][2])
def cime(c):
    """le point le plus haut de la tête coiffée (moyenne du dernier centimètre), dans le repère de la tête"""
    O={'head':np.zeros(3)}
    for q in c.J:
        if q not in O and c.J[q] in O: O[q]=O[c.J[q]]+c.off[q]
    V=np.concatenate([np.asarray(g.v,float)+o for q,o in O.items() for g in c.geo.get(q,[]) if len(g.t)]); z=V[:,2].max(); return np.append(V[V[:,2]>z-.01].mean(0)[:2],z)
def flaque(P,c,Ws,t0,C=(0.,-.02),R=.06,langues=4,seed=0,nom='fq',ep=.009,lent=.9,nr=16,na=168):
    """flaque de cire chaude qui épouse le crâne, les cheveux ou le chapeau, puis coule en quelques langues ; dans le repère de la tête"""
    goutte_m(); B,zt=surface(c); zt+=.3; r=random.Random(seed+5)
    def haut(x,y,z):
        h=B.ray_cast((float(x),float(y),zt),(0,0,-1)); return z if h[0] is None or h[0][2]<z-.10 else float(h[0][2])
    f1,f2=r.uniform(0,6.28),r.uniform(0,6.28); L=[(2*math.pi*(j+r.uniform(-.25,.25))/langues-math.pi/2,r.uniform(.45,1.)*R*1.25,r.uniform(.05,.35)) for j in range(langues)]; A=[2*math.pi*i/na for i in range(na)]
    dist=lambda a,b: abs((a-b+math.pi)%(2*math.pi)-math.pi); z0=haut(C[0],C[1],zt-.3); ref=[]
    # hauteurs du support, une fois pour toutes, sur une grille polaire fine
    ng=26; rm=R*2.6; H=np.zeros((ng+1,na)); H[0,:]=z0
    for i,a in enumerate(A):
        z=z0
        for k in range(1,ng+1): q=rm*k/ng; z=haut(C[0]+q*math.cos(a),C[1]+q*math.sin(a),z); H[k,i]=z
    H=np.stack([H[:, i] for i in range(na)],1); hz=lambda q,i: float(np.interp(q,np.linspace(0,rm,ng+1),H[:,i])); Vs=[]
    for t in P.t:
        s=max(0.,t-t0); g=min(1.,s/.09)**.6 if s>0 else 0.; v=[]; pc=z0+ep*g*.8; v.append((C[0],C[1],pc))
        for k in range(1,nr+1):
            u=k/nr
            for i,a in enumerate(A):
                rb=R*(.15+.85*g)*(1+.13*math.sin(2*a+f1)+.08*math.sin(5*a+f2)); lg=0.; w=0.
                for (b,l,d) in L: e=math.exp(-(dist(a,b)/.24)**2); lg+=l*e*(1-math.exp(-max(0,s-d)/lent)); w=max(w,e)
                q=min(rm*.99,(rb+lg)*u); bord=1-u**6; th=ep*g*(.75+.70*w*u**3+.35*u**3)*max(0.,bord)**.5-(.0025 if k==nr else 0.); v.append((C[0]+q*math.cos(a),C[1]+q*math.sin(a),hz(q,i)+th))
        Vs.append(np.array(v,np.float32))
    T_=[(0,1+i,1+(i+1)%na) for i in range(na)]
    for k in range(nr-1):
        for i in range(na): a0=1+k*na+i; a1=1+k*na+(i+1)%na; b0=a0+na; b1=a1+na; T_+=[(a0,b0,b1),(a0,b1,a1)]
    g_=Mesh(Vs[-1],np.tile([0,0,1.],(len(Vs[-1]),1)),np.zeros((len(Vs[-1]),2)),np.array(T_),'cireC').smooth()
    o=bl.obj(nom+c.name,bl.mesh(nom+c.name,g_)); bl.morph(o,Vs); bl.A.mats(o,[w['head'] for w in Ws]); bl.A.hide(o,[1. if t>=t0 else 0. for t in P.t]); return o

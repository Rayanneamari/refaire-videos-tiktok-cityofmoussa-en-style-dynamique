"""Partie 3, ouverture : la lettre brûle, dix chapeaux devant la lune, tout le monde dedans (n01 à n09)."""
from acte5 import *
from acte2 import nuit,le_souffleur,plume_allume
from monde import lune,lune_mat
from props import lettre2,lettre2_geo
from decor import *
import cast,mats
# ------------------------------------------------------------------ le papier qui brûle : trou, braise, charbon, roussi
def papier_feu(name,img=None,teinte=None):
    m=bpy.data.materials.new(name); nt=mats.NT(m); b=nt.N['Principled BSDF']; X=nt.math; uv=nt.n('UVMap',uv_map='UVMap').outputs[0]; s=nt.n('SeparateXYZ'); nt.l(uv,s.inputs[0]); A=lambda n: nt.n('Attribute',attribute_type='OBJECT',attribute_name=n).outputs['Fac']
    if img: t=nt.n('TexImage',image=mats.image(img)); nt.l(uv,t.inputs[0]); c=t.outputs[0]
    else: c=tuple(hx(teinte))
    dx=X('MULTIPLY',X('SUBTRACT',s.outputs[0],A('fx')),.757); dy=X('SUBTRACT',s.outputs[1],A('fy')); d=X('SQRT',X('ADD',X('MULTIPLY',dx,dx),X('MULTIPLY',dy,dy)))
    for sc,k in ((3.2,.42),(13.,.13),(46.,.035)): no=nt.n('TexNoise'); no.inputs['Scale'].default_value=sc; no.inputs['Detail'].default_value=2; nt.l(uv,no.inputs['Vector']); d=X('ADD',d,X('MULTIPLY',X('SUBTRACT',no.outputs[0],.5),k))
    e=X('SUBTRACT',d,A('feu')); c=nt.mix(1.,c,nt.ramp(e,[(0.,(.015,.010,.008)),(.030,(.03,.018,.012)),(.062,(.26,.12,.05)),(.13,(.80,.60,.38)),(.22,(1.,1.,1.))]),'MULTIPLY'); nt.l(c,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.8
    nt.l(nt.ramp(e,[(0.,(1.,.62,.16)),(.012,(1.,.34,.05)),(.026,(.55,.06,.01)),(.042,(0.,0.,0.))]),b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=9.
    nt.l(X('GREATER_THAN',e,0.),b.inputs['Alpha']); mats.finish(nt,b.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
def lettre_feu(P,feu,coin=(1.,0.),W=.33,H=.436,M_=None,onde=None,nom='lettre',flammes=11,ouv=1.,fin=False):
    """la lettre de Maman qui se consume depuis un coin ; feu(t) : rayon brûlé (fraction de la hauteur) ; M_(t) : place ; renvoie l'objet"""
    lettre2(); M('lettreF',papier_feu,img='lettre2'); M('lettreFd',papier_feu,teinte='#d9c296'); g=lettre2_geo(W,H,ouv,nx=18,ny=56); g.mats=[{'lettre2':'lettreF','lettred':'lettreFd'}.get(q,q) for q in g.mats]; o=bl.obj(nom,bl.mesh(nom,g)); fe=lambda t: feu(t) if callable(feu) else feu
    if M_ is not None: bl.A.mats(o,[M_(t) for t in P.t])
    on=onde or (lambda v,t: v+np.stack([0*v[:,0],.005*np.sin(v[:,2]*20+v[:,0]*8+t*6.6),0*v[:,0]],1)); bl.morph(o,[on(g.v,t) for t in P.t]); o['fx'],o['fy']=float(coin[0]),float(coin[1]); bl.A.prop(o,'feu',[fe(t)-.14 for t in P.t])
    fm=bl.mesh('flame',cast.flame_mesh()); sx=-1 if coin[0]>.5 else 1; sz=1 if coin[1]<.5 else -1; r=random.Random(4); xc,zc=(coin[0]-.5)*W,(coin[1]-.5)*H
    for k in range(flammes):
        a=math.radians(4+86*(k+.5)/flammes); q=r.uniform(-.05,.05); ph=r.uniform(0,6); e=bl.obj('anc%d'%k,None,o); Ma=[]; Sz=[]
        for t in P.t:
            rr=max(0.,fe(t)-.138+q*.45+.008*math.sin(t*5+ph)) if fin else max(0.,fe(t)-.10+q+.02*math.sin(t*5+ph)); x=xc+sx*math.cos(a)*rr*H; z=zc+sz*math.sin(a)*rr*H; ok=abs(x)<W/2-.004 and abs(z)<H/2-.004 and rr>.02; Ma.append(T(x,-.010,z)); Sz.append((.20+.10*math.sin(t*9+ph)+.06*math.sin(t*23+2*ph))*min(1,rr/.12)*(1. if ok else 0.) if ok else 1e-3)
        bl.A.mats(e,Ma)
        if fin: M('flameL',__import__('rig').flameH_mat,k=2.1); fx.flamme_heros('flf%d_'%k,P.n,.052+.020*((k*7)%5)/4,.0078+.0030*((k*3)%4)/3,e,T(0,0,-.007),seed=k+31,size=[max(1e-3,4.3*x) for x in Sz],nz=20,nt=18,speed=1.25,mat='flameL')          # vu de tout près : de vraies langues, comme les bougies des héros
        else: f=bl.obj('fle%d'%k,fm,e); fx.flicker(f,P.n,T(0,0,-.006),1,k+7,1.1,None,Sz)
    return o
# ------------------------------------------------------------------ n01 : « Maman m'avait écrit : ne retourne jamais cette bougie. »
def n01(X):
    tn=X.w('e01','ne')-.08; tj=X.w('e01','jamais')-.05; tc=X.w('e01','cette')-.04; tb=X.w('e01','bougie'); D_=X.dur; P=nuit(X,'nuit',0,seed=2); n=P.n; P.transp=24; C=np.array([0,0,1.30]); W,H=.33,.436; fe=lambda t: .20+.16*t/tc*(t<tc)+.16*(t>=tc)+.62*ein(t,tc,D_+.35)
    lettre_feu(P,fe,(1.,0.),W,H,lambda t: T(*C)@RX(-6)@RZ(1.2*math.sin(t*2)),flammes=17,fin=True); mh=[cast.handm('mitt',s,46,1.15,30) for s in (-1,1)]
    for s,m in zip((-1,1),mh): h=bl.obj('main%d'%s,bl.mesh('main%d'%s,m)); bl.A.mats(h,[T(*(C+np.array([s*(W/2+.050),.026,.115+.004*math.sin(t*3+s)])))@RZ(s*-62)@RX(-150)@RY(s*18)@S(.95) for i,t in enumerate(P.t)])
    co=lambda t: C+np.array([W/2-.05-.30*fe(t)*H,-.10,-H/2+.05+.28*fe(t)*H]); froid(P,((19,'#ffd6a6',(.45,-1.15,2.0),.14),(9,'#a9c2ff',(-.9,-.9,1.6),.2),(4.,'#ffb35e',(-.2,-.5,.85),.1),(45,'#7f9ef0',(1.0,1.9,2.4),.4))); lum_de(P,lambda t: (2.6+3.*ease(t,tc-.25,tc+.3))*(1+.22*fx.noise1(t*12,3)),'#ff9a3c',lambda t: co(t)+[.02,-.10,.02],.05,'lfeu')
    fx.braises(46,lambda r,t: co(t)+np.array([r.uniform(-.09,.05),r.uniform(-.02,.02),r.uniform(-.04,.10)]) if t>-9 else np.array([0,40.,-40.]),lambda r,p,t: (r.gauss(-.05,.10),r.gauss(-.10,.08),r.uniform(.25,.75)),n,seed=6,size=(.0010,.0030),life=(.4,.9))
    V=lambda u,q,d,dx=0.,dz=0.: (C+np.array([(u-.5)*W+dx,-d,(.5-q)*H+dz]),C+np.array([(u-.5)*W,0,(.5-q)*H])); k=lambda t,v,fov,ro,m=None: (t,v[0],v[1],fov,ro,*((m,) if m else ()))
    bas=C+np.array([.045,0,-.098]); g_=lambda d,a,x: bas+np.array([x,-d*math.cos(math.radians(a)),-d*math.sin(math.radians(a))])                    # au ras de la lettre, vue d'en bas : « Maman » et le feu nets, le reste monte dans le flou
    P.camk([(0,g_(.70,47,.15),bas+[.0,0,.055],33,-12),(tn-.17,g_(.58,41,.05),bas+[.005,0,.045],33,-6,'lin'),k(tn+.09,V(.515,.24,1.14,-.05,.03),30,3,'back'),k(tj-.05,V(.515,.24,1.12,.0,.02),30,2,'lin'),k(tj+.08,V(.515,.31,1.08,.0,.0),30,-4,'back'),k(tc-.04,V(.515,.315,1.05,.0,.0),30,-3,'lin'),k(tc+.18,V(.505,.47,1.08,.02,.0),31,1,'ez'),k(D_,V(.5,.50,1.38,.05,.05),32,5,'ez')],foc=lambda t: bas+(C-bas)*ease(t,tn-.17,tn+.05),fs=lambda t: 3.2+2.8*ease(t,tn-.17,tn+.05),secousses=((tj+.06,.55,.25),),hand=.22,trem=.4); finition(P); return P
# ------------------------------------------------------------------ la place, la lune et les dix sur les toits
Y0=10.; XS=(-6.75,-5.45,-3.55,-2.35,-1.05,1.15,2.45,3.50,5.45,6.80); RT=[(3,-9.4,.78),(0,-3.5,.82),(6,2.35,.79),(3,8.2,.83)]; FA={0:10.6,3:10.9,6:10.3}
def faite(x): return next((FA[k]*sz-.05 for k,xc,sz in RT if abs(x-xc)<=2.95),8.4)
def place_lune(X,c0=(0.,-11.4,2.2),el=25.,rl=62,pre='noir'):
    """la dernière image de l'épisode 1 : quatre maisons, la lune énorme juste derrière"""
    P=nuit(X,pre,0,seed=2,pl=dict(rings=1,bunt=False,flames=False,candle=False),az=0); D=P.D; lune_mat(); c0=np.array(c0); el=math.radians(el); lune(c0+np.array([0,math.cos(el),math.sin(el)])*230,rl,c0); [setattr(h,'hide_render',True) for h,x,y in D.mai if y>2.5 and abs(x)<13.5]
    for k,xc,sz in RT: bl.obj('mais',D.hm[k],M=T(xc+1.97,Y0,-.05)@RZ(90)@S(1,1,sz))
    bl.obj('fondm',bl.mesh('fondm',box(24,.4,7.2,.02,1,'boisf')),M=T(-.4,Y0+1.2,3.6)); return P
GUET=[pose(sR=10,oR=16,eR=66,sL=8,oL=14,eL=12),pose(sR=70,oR=30,eR=90,sL=70,oL=30,eL=90,tx=14,nx=-8),pose(sR=14,oR=40,eR=40,sL=14,oL=40,eL=40,nz=8),pose(sR=110,oR=30,eR=80,sL=20,oL=30,eL=60,nz=-8,tx=8)]
PENCH=[pose(tx=22,nx=-10,sR=70,oR=40,eR=80,sL=70,oL=40,eL=80,j={'joueR':S(1.45),'joueL':S(1.45)}),pose(tx=16,nx=-6,nz=8,sR=-20,oR=50,eR=30,sL=-20,oL=50,eL=30,j={'joueR':S(1.5),'joueL':S(1.5)}),pose(tx=26,nx=-14,nz=-8,sR=40,oR=60,eR=60,sL=40,oL=60,eL=60,j={'joueR':S(1.4),'joueL':S(1.4)})]
SOUF=dict(mouth='o',mo=.35,mw=.08,ba=16,brow=-.03)
# ------------------------------------------------------------------ n02 : « Je l'ai retournée. »
def n02(X):
    D_=X.dur; P=place_lune(X); n=P.n; P.transp=72; cam0=np.array([.0,-11.2,2.2]); L=sbires(P.D,PENCH,'penche',face=SOUF); r=random.Random(3); B=[]
    for k,x in enumerate(XS):
        z=faite(x)-.30; h=(1.18,1.16,1.12,1.16,1.10)[k%5]; a=r.uniform(-6,6)-x*1.6; o=bl.obj('sbi',L[k]); bl.A.mats(o,[T(x,Y0+.05,z)@RZ(a)@RX(-10+16*back(t,.16+.012*k,.34+.012*k,2.)+1.2*math.sin(t*9+k))@S(h) for t in P.t]); B.append(np.array([x,Y0-.55,z+1.42*h]))
        f=bl.obj('lf',P.D.fm); s_=1 if k%2 else -1; bl.A.mats(f,[T(x+s_*.46*h,Y0-.55,z+.95*h)@S(2.0*(1+.12*fx.noise1(t*13,k))) for t in P.t])
    [__import__('vent').jet_brume(P,tuple(b),(b[0]*1.05,-9.2,-.9+.5*(k%2)),.23+.02*((k*3)%5),D_+.3,.16,1.55,(b[0]*1.02,(b[1]-9.2)/2,b[2]*.5+.7),k,2.1,nom='gel%d'%k,av=.24,vit=1.4) for k,b in enumerate(B)]
    fx.mat_time(('soufR','soufD'),n); fe=lambda t: .80+.5*ease(t,0,.5); Lm=lambda t: T(*(cam0+np.array([.06+1.5*ein(t,.02,.42),1.05-.25*ease(t,0,.4),.0+.95*ein(t,.0,.42)])))@RZ(-6-80*ein(t,.02,.5))@RX(-10-150*ein(t,.0,.45))@RY(8+70*ein(t,0,.5)); o=lettre_feu(P,fe,(1.,0.),M_=Lm); bl.A.hide(o,[1. if t<.46 else 0. for t in P.t])
    c=plume_allume(P,.5,.11,26.,an=9,vel=[np.array([0,-7.*ease(t,.45,.7),0]) for t in P.t]); Pc=suite(c,n,[(0,pose(y=-6.9,yaw=182,nx=-20,tx=-5,sR=30,oR=20,eR=60,sL=30,oL=20,eL=60)),(.50,pose(y=-6.9,yaw=182,nx=-14,tx=-16,sR=60,oR=30,eR=70,sL=60,oL=30,eL=70,gR=-10,kR=14),.2,'back')],seed=3); anime(c,au_sol(c,Pc),wind=lambda t,p: np.array([2*math.sin(t*9),-16.*ease(t,.4,.6)-1,4.+3*math.sin(t*7)]))
    froid(P,((460,'#8fb0ff',(-6,3.5,11.),1.2),(460,'#8fb0ff',(6,3.5,11.),1.2),(18,'#a9c2ff',(-1.4,-8.6,2.4),.4),(5,'#ffb35e',(.2,-10.6,2.2),.1))); feuilles(40,lambda r,t: (r.uniform(-6,6),4.,r.uniform(1.,8.)),lambda r,q,t: (r.uniform(-2,2),r.uniform(-14,-8),r.uniform(-1.,1.)),n,seed=6,size=(.08,.16),t0=.2,t1=D_,life=(1.,1.8))
    P.camk([(0,tuple(cam0),(0,Y0,8.0),58,2),(.30,tuple(cam0+[0,-.05,.02]),(0,Y0,8.7),56,0,'ez'),(.62,(.0,-10.6,2.5),(0,Y0,9.7),40,-3,'back'),(D_,(.0,-9.9,2.8),(0,Y0,9.8),37,-5,'lin')],foc=lambda t: L3(cam0+[0,1.05,0],(0,8,8),ease(t,.02,.22)),fs=5.5,secousses=((.30,.8,.35),),hand=.5); finition(P,traits=((.36,D_+.1,.10,dict(c=(0,Y0,9.0))),)); return P

# ------------------------------------------------------------------ n03 : « Je l'ai vite remise à l'envers. » un, deux, trois, soleil
def candide(P,c,Ws,t0,t1):
    """la bougie allumée pivote d'un demi-tour (elle se remet à l'envers) : à appliquer sur le Plume allumé, avant l'échange"""
    M_=[np.asarray(m).copy() for m in c.Mb]; K=T(0,0,.20)
    for i,t in enumerate(P.t): M_[i]=M_[i]@K@RY(180*ease(t,t0,t1))@np.linalg.inv(K)
    bl.A.mats(c.ex['boug'],M_)
def soleil(P,L,plan,cle='sol',seed=0,yeux=(0,-8.6)):
    """1, 2, 3, soleil : chaque Souffleur saute d'une place à l'autre aux instants donnés et se fige dans une autre pose ; plan=[(t,[(x,y,z,taille)…],[mailles])]"""
    for k in range(len(plan[0][1])):
        for j,(t0,pl,ma) in enumerate(plan):
            t1=plan[j+1][0] if j+1<len(plan) else 99.; x,y,z,h=pl[k]; dl=.018*((k*7+seed)%5); o=bl.obj('%s%d_%d'%(cle,j,k),ma[k]); a=math.degrees(math.atan2(x-yeux[0],-(y-yeux[1])*-1)) if False else -math.degrees(math.atan2(x-yeux[0],y-yeux[1])); X0=np.array(plan[j-1][1][k][:3]) if j else np.array([x,y,z]); X1=np.array([x,y,z]); Ms=[]
            for t in P.t:
                u=ease(t,t0+dl,t0+dl+.17) if j else 1.; p=X0+(X1-X0)*u; p[2]+=(.10*np.linalg.norm(X1-X0)+.25)*4*u*(1-u); q=t-(t0+dl+.17); sq=1-.16*math.exp(-max(0,q)*14)*math.cos(max(0,q)*30)*(q>0 and j>0); Ms.append(T(*p)@RZ(a)@RX(18*math.sin(math.pi*u) if j else 0)@S(h/math.sqrt(sq),h/math.sqrt(sq),h*sq))
            bl.A.mats(o,Ms); bl.A.hide(o,[1. if t0+dl<=t+1e-6 and t<t1+.018*((k*7+seed)%5) or (j==0 and t<t1+.018*((k*7+seed)%5)) else 0. for t in P.t])
FIGE=[pose(sR=160,oR=20,eR=30,sL=10,oL=14,eL=20,nz=10,gR=46,kR=80),pose(sR=20,oR=60,eR=110,sL=20,oL=60,eL=110,nx=-26),pose(sR=90,oR=10,eR=10,sL=-40,oL=20,eL=20,tx=30,nx=-24,gL=-50,kL=20),pose(sR=6,oR=8,eR=10,sL=6,oL=8,eL=10,nx=-24,nz=-14),pose(sR=120,oR=60,eR=80,sL=120,oL=60,eL=80,tx=6)]
def n03(X):
    tv=X.w('e03','vite'); tr=X.w('e03','remise'); te=X.w('e03','envers'); D_=X.dur; f0=max(.10,tr-.10); f1=f0+.17; P=place_lune(X,(0,-10.2,1.7),21.,54); n=P.n; P.transp=28
    A=sbires(P.D,GUET,'guet',face=dict(mouth='line',mw=.10,ba=10)); B=sbires(P.D,FIGE,'figes',face=lambda k: dict(mouth='o',mo=.2,mw=.07,ba=-6,brow=.06,gy=.6,gx=.5*(-1)**k)); C_=sbires(P.D,PENCH,'penche',face=SOUF)
    p0=[(x,Y0+.05,faite(x)-.30,1.15) for x in XS]; p1=[(x*.62,.6+.5*(k%3),0.,1.) for k,x in enumerate(XS)]; p2=[(x*.34,-5.0+.42*((k*2)%3)-.05*abs(x),0.,1.) for k,x in enumerate(XS)]; p1[4]=p2[4]=p0[4]; t1=max(f1+.22,te-.05); t2=min(D_-.42,t1+.56); soleil(P,None,[(0,p0,A),(t1,p1,B),(t2,p2,C_)])
    x0,y0=0.,-6.75; q=lambda **k: pose(x=x0,y=y0,yaw=2,**k); ta=max(.24,min(tv-.10,f0-.34)); K=[(0,q(sR=26,oR=30,eR=88,sL=26,oL=30,eL=88,nx=-16,nz=0,hz=-.03)),(.04,q(sR=46,oR=40,eR=66,sL=46,oL=40,eL=66,nx=-26,nz=0,hz=.035),.13,'back'),(ta,q(sR=150,oR=16,eR=40,sL=150,oL=16,eL=40,nx=-20,nz=0,hz=.0),.17,'back'),(f0-.02,q(sR=160,oR=14,eR=34,sL=160,oL=14,eL=34,nx=-24,hz=-.05,ty=8),.10,'back'),(f1,q(sR=160,oR=14,eR=34,sL=160,oL=14,eL=34,nx=-18,ty=-10,hz=.01),.12,'out'),(f1+.18,q(tx=-6,nx=4,sR=-36,oR=26,eR=60,sL=-36,oL=26,eL=60,nz=0),.16,'back'),(t1+.02,q(tx=-6,nx=-10,nz=16,ny=8,sR=-36,oR=26,eR=60,sL=-36,oL=26,eL=60),.18,'back'),(t2-.02,q(tx=-5,nx=-6,nz=-14,ny=-7,sR=-36,oR=26,eR=60,sL=-36,oL=26,eL=60),.18,'back'),(D_,q(tx=-7,nx=2,nz=-4,ny=0,hz=-.03,sR=-30,oR=26,eR=60,sL=-30,oL=26,eL=60),.16,'back')]
    a=plume_allume(P,.42,.095,20.,an=9,size=[1-ease(t,f0+.01,f0+.10)+1e-3 for t in P.t]); a.kw=None; Pa=au_sol(a,suite(a,n,K,seed=3)); Wa=anime(a,Pa,wind=lambda t,p: np.array([1.5*math.sin(t*3),3.,-.5])); candide(P,a,Wa,f0,f1); b=plume_envers('plumeB'); Wb=anime(b,Pa,wind=lambda t,p: np.array([1.5*math.sin(t*3),3.,-.5]))
    [bl.A.hide(o,[1. if t<f1 else 0. for t in P.t]) for o in cache_perso(a) if o.type!='LIGHT']; [bl.A.hide(o,[1. if t>=f1 else 0. for t in P.t]) for o in cache_perso(b)]
    for c in (a,b): P.face(c,visage(OE_(mouth='wavy',mw=.18,gy=.55,openL=1.15,openR=1.15,ba=-14,brow=.10),None,(),((.0,dict(mouth='o',mo=.35,mw=.09,openL=1.35,openR=1.35,gy=.75)),(ta-.05,dict(mouth='teeth',mo=.3,mw=.20,gy=-.02,gx=.0,openL=1.05,openR=1.05,ba=-10)),(f0,dict(mouth='teeth',mo=.4,mw=.22,openL=.6,openR=.6,ba=14)),(f1+.16,dict(mouth='o',mo=.22,mw=.07,gy=-.05,gx=.0,openL=.9,openR=.9,ba=-8,brow=.12)),(t1-.02,dict(gx=.62,gy=.25)),(t2-.06,dict(gx=-.62,gy=.20)),(t2+.20,dict(gx=-.15,gy=.1,openL=1.25,openR=1.25,mouth='wavy',mw=.14,sweat=1.)))))
    hc=np.array([(np.asarray(m)@np.array([0,0,.36,1.]))[:3] for m in a.Mb]); fumette(P,lambda t: hc[min(n-1,max(0,int(round(t*30))))]+[0,-.03,0],f1+.30,seed=3,n=3)
    froid(P,((420,'#8fb0ff',(-6,3.5,11.),1.2),(420,'#8fb0ff',(6,3.5,11.),1.2),(30,'#a9c2ff',(-1.4,-8.8,2.6),.4),(26,'#ffcf9c',(1.3,-8.7,2.2),.4),(90,'#8fb0ff',(2.4,-4.4,3.2),.6),(90,'#8fb0ff',(-2.4,-4.4,3.2),.6),(110,'#b4c6ff',(.2,-9.0,4.2),.5)))
    P.camk([(0,(.10,-9.05,1.55),(.0,y0,1.62),50,3),(f1,(.04,-8.85,1.50),(.0,y0,1.66),50,-2,'ez'),(t1-.02,(.0,-9.15,1.46),(.0,y0+1,1.68),53,0,'ez'),(D_,(.0,-8.95,1.40),(.0,y0+1,1.66),54,2,'ez')],foc=lambda t: (x0,y0-.25,1.4),fs=7.,secousses=((t1+.2,.35,.2),(t2+.2,.6,.25)),hand=.4); finition(P); return P
# ------------------------------------------------------------------ n04 : « Trop tard. »
def n04(X):
    ta=X.w('e04'); D_=X.dur; P=place_lune(X,(0,-10.2,1.7),21.,54); n=P.n; P.transp=28; x0,y0=0.,-6.75
    A=sbires(P.D,PENCH,'penche',face=dict(mouth='o',mo=.25,mw=.07,ba=14,brow=-.02)); L=[(-1.02,-5.75,0,0,1.02),(1.0,-5.72,0,1,.92),(-.56,-5.45,0,3,1.06),(.56,-5.45,0,6,1.10),(-1.06,-6.30,0,2,1.0),(1.10,-6.28,0,8,1.0),(-.86,-5.0,.88,9,1.06),(.0,-4.9,1.02,5,1.08),(.88,-5.0,.84,7,1.0)]
    for k,(x,y,z,m,h) in enumerate(L):
        a=-math.degrees(math.atan2(x-x0,y-(y0-1.6))); o=bl.obj('trop%d'%k,A[m]); t0=.03+.022*((k*4)%9); bl.A.mats(o,[T(x,y,z-1.1*(1-back(t,t0,t0+.16,1.6)))@RZ(a)@RX(-10+12*back(t,t0+.05,t0+.24,2.)+6*ease(t,ta,D_))@RY((-1)**k*4)@S(h*(1+.012*math.sin(t*20+k))) for t in P.t])
    xd=XS[4]; bl.obj('sbi',A[4],M=T(xd+1.0,Y0+.05,faite(xd)-.30)@S(1.2))
    b=plume_envers(); q=lambda **k: pose(x=x0,y=y0,yaw=2,**k); Pa=au_sol(b,suite(b,n,[(0,q(tx=-6,nx=2,nz=-6,hz=-.03,sR=-30,oR=26,eR=60,sL=-30,oL=26,eL=60)),(ta-.02,q(tx=-2,nx=0,nz=4,hz=-.07,sR=10,oR=20,eR=100,sL=10,oL=20,eL=100),.12,'back'),(D_,q(tx=4,nx=6,nz=0,hz=-.12,sR=16,oR=18,eR=110,sL=16,oL=18,eL=110,gR=20,kR=38,gL=20,kL=38),.4)],seed=3)); anime(b,Pa,wind=lambda t,p: np.array([1.5*math.sin(t*9),-9.*ease(t,.1,.3),2.+3*math.sin(t*11)]))
    P.face(b,visage(OE_(mouth='wavy',mw=.14,gx=-.1,openL=1.25,openR=1.25,ba=-14,brow=.10,sweat=1.),None,(),((.12,dict(gx=-.65)),(.34,dict(gx=.65)),(ta+.12,dict(gx=0.,gy=.45,pupil=.6,mouth='teeth',mo=.45,mw=.22)))))
    froid(P,((420,'#8fb0ff',(-6,3.5,11.),1.2),(30,'#a9c2ff',(-1.4,-8.8,2.6),.4),(28,'#ffcf9c',(1.3,-8.7,2.2),.4),(130,'#8fb0ff',(2.6,-4.0,4.2),.6),(130,'#8fb0ff',(-2.6,-4.0,4.2),.6),(150,'#b9c9ff',(.3,-9.0,3.6),.5)))
    P.camk([(0,(.0,-10.0,1.50),(.0,y0+.6,1.80),52,-3),(ta,(.0,-9.55,1.36),(.0,y0+.6,1.86),52,2,'back'),(D_,(.0,-9.15,1.28),(.0,y0+.6,1.86),53,4,'lin')],foc=lambda t: (x0,y0+.4,1.6),fs=9.,secousses=((.12,.9,.3),),hand=.5,trem=.6); finition(P,rads=((.02,.16,.05),)); return P

# ------------------------------------------------------------------ n05 : « Dix Souffleurs. S'ils éteignent… » de toit en toit
VOLE=[pose(tx=30,nx=-26,sR=150,oR=40,eR=20,sL=150,oL=40,eL=20,gR=30,gL=30),pose(tx=16,nx=-14,sR=60,oR=80,eR=20,sL=60,oL=80,eL=20),pose(tx=40,nx=-34,sR=-50,oR=40,eR=20,sL=-50,oL=40,eL=20)]
def bonds(P,o,ob,K,t0,cap,pas=.42,h=1.2,H_=1.,roul=0.):
    """o : maillage accroupi, ob : maillage en vol ; il saute de point en point K (toits), un bond toutes les `pas` secondes"""
    Ma,Mv,Va,Vv=[],[],[],[]
    for t in P.t:
        u=(t-t0)/pas; k=int(np.clip(math.floor(u),0,len(K)-2)); f=np.clip(u-k,0,1); fly=np.clip((f-.24)/.76,0,1); a,b=np.array(K[k],float),np.array(K[k+1],float); p=a+(b-a)*fly; p[2]+=h*4*fly*(1-fly); en=f>.24 and u<len(K)-1 and u>0; sq=1-.22*math.sin(math.pi*min(1,f/.24)) if not en else 1+.10*math.sin(math.pi*fly); d=b-a; c=cap if cap is not None else -math.degrees(math.atan2(d[0],-d[1]))
        m=T(*p)@RZ(c)@RX((14-40*fly) if en else 8)@RY(roul*fly if en else 0)@S(H_/math.sqrt(sq),H_/math.sqrt(sq),H_*sq); Ma.append(m); Mv.append(m); Va.append(0. if en else 1.); Vv.append(1. if en else 0.)
    bl.A.mats(o,Ma); bl.A.mats(ob,Mv); bl.A.hide(o,Va); bl.A.hide(ob,Vv)
def n05(X):
    from toits import toits,lum_toits,ZF
    D_=X.dur; P=toits(X,W=W_,H=H_,lune_=(-118,72,66),rl=33,cam=(3,-3,11.),vide=((0,0,8.5),(8,0,7.),(-8,0,7.),(-7,8,3.))); n=P.n; lum_toits(P,vers=(-2,0,ZF+1.4)); P.transp=24; G=sbires(P.D,GUET,'guet',face=SOUF); V=sbires(P.D,VOLE,'vole',face=SOUF); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith('souche1')]
    # Plume détale sur le faîte, droit vers nous
    c=plume_envers(); q=lambda **k: pose(yaw=78,tx=24,nx=-18,nz=-18,sR=50,oR=26,eR=90,sL=-40,oL=26,eL=90,**k); Ps=suite(c,n,[(0,q())],seed=2,vie=.3); X0,X1=-3.4,3.0
    for i,p in enumerate(Ps): t=i/FPS; p['x']=X0+(X1-X0)*t/D_; p['y']=-.02; p['z']=ZF+.13+(.42*max(0,min(1,(p['x']-3.3)/1.2)))
    course(Ps,-.2,D_+.2,1.0); Ws=anime(c,Ps,wind=lambda t,p: np.array([-10.,1.5*math.sin(t*9),2.+2*math.sin(t*7)])); P.face(c,visage(OE_(mouth='open',mo=.75,mw=.22,gx=.1,openL=1.25,openR=1.25,ba=-14,brow=.12,sweat=1.),None,(),((.55,dict(gx=-.75,gy=.1)),(1.05,dict(gx=.05,mouth='teeth',mo=.6,mw=.26,openL=1.1,openR=1.1)))))
    r=random.Random(5); vt=P.pts(Ws,'torso',(0,0,.55),3.0); cp=lambda t: vt(t)+np.array([3.3-.5*t/D_,-2.0,-.62+.20*t/D_]); hy=lambda y: ZF+.10 if y<.8 else ZF-.75-.09*y
    D=[(-6.2,.0,.10,0),(-7.4,2.6,.0,1),(-9.4,.0,.32,3),(-8.6,4.6,.18,5),(-10.8,2.2,.24,6),(-12.4,.0,.06,7),(-11.6,5.6,.36,9),(-13.6,3.4,.14,8),(-6.9,5.4,.28,2)]
    for k,(x,y,t0,m) in enumerate(D):
        pas=.46+.03*(k%3); K=[(x+2.25*j+r.uniform(-.2,.2),y+(r.uniform(-.35,.35) if y>.5 else 0),hy(y)+(r.uniform(-.1,.5) if y>.5 else 0)) for j in range(8)]
        if k==0: K=[(-6.2,0,ZF+.1),(-3.9,0,ZF+.1),(-1.7,0,ZF+.1),(.55,0,ZF+.1),(6.4,-2.1,ZF+1.4)]; pas=(D_+.04)/4.; t0=.0+t0*0
        bonds(P,bl.obj('ga%d'%k,G[m]),bl.obj('gv%d'%k,V[m]),K,t0-.3*(k>0),78,pas,1.05+.35*(k%3),1.,9*(-1)**k)
        f=bl.obj('lanF%d'%k,P.D.fm if hasattr(P.D,'fm') else None) if False else None
    lum_de(P,lambda t: 40.,'#ffd0a0',lambda t: vt(t)+np.array([1.3,-1.3,.35]),.35,'lvol'); lum_de(P,lambda t: 260.,'#a8c0ff',lambda t: vt(t)+np.array([-1.6,-2.6,2.4]),.6,'lmeute')
    villes=[fx.flicker(o,n,T(*q_)@S(z_),1,i) for i,(o,q_,z_) in enumerate(P.D.ft)] if getattr(P.D,'ft',None) else None
    P.camk([(0,lambda t: cp(t),lambda t: vt(t)+[-1.6,.55,.95],56,-5),(D_*.5,lambda t: cp(t)+[0,.15,0],lambda t: vt(t)+[-1.6,.55,1.0],58,3),(D_,lambda t: cp(t)+[0,.25,-.05],lambda t: vt(t)+[-1.4,.5,1.1],62,7)],foc=lambda t: vt(t),fs=6.5,hand=.9,secousses=((.42,.4,.2),(1.0,.4,.2),(D_-.10,1.2,.3))); finition(P); return P
# ------------------------------------------------------------------ n06 : « … ta bougie, t'es une statue. » le passant et sa baguette
def n06(X):
    tt=X.w('e05','ta'); ts=X.w('e05','statue',end=True); D_=X.dur; P=nuit(X,'nuit',0,seed=2); n=P.n; P.transp=32; x0,y0=0.,-1.2; ta=.34; tg=ta+.34; tb=tg+.10
    c=Char('passant',cast.flutiste); head_candle(c,None,True,seed=4); q=lambda **k: pose(x=x0,y=y0,yaw=-24,**k); XX=lambda t: x0+(-.75)*(1-ease(t,0,ta+.12))
    Ps=suite(c,n,[(0,q(tx=2,nx=0,nz=10,sR=30,oR=20,eR=100,sL=-20,oL=16,eL=30)),(ta-.04,q(tx=4,nx=0,nz=-10,sR=40,oR=24,eR=110,sL=20,oL=16,eL=40)),(ta+.14,q(tx=-14,nx=-20,nz=-26,sR=70,oR=46,eR=80,sL=70,oL=50,eL=60,gR=44,kR=60,hz=.03),.14,'back'),(tg,q(tx=-18,nx=-26,nz=-22,sR=96,oR=56,eR=70,sL=96,oL=60,eL=50,gR=58,kR=70,hz=.03),.2)],seed=5,vie=.6)
    for i,p in enumerate(Ps): p['x']=XX(i/FPS)
    course(Ps,-.3,ta-.02,.75); kf=int(round((tb+.10)*30)); [Ps[i].update({a:(dict(b) if isinstance(b,dict) else b) for a,b in Ps[kf].items()}) for i in range(kf+1,n)]
    Ws=anime(c,Ps); P.face(c,visage(OE_(mouth='o',mo=.25,mw=.08,ba=-4,happy=0.),None,(),((ta+.05,dict(mouth='open',mo=1.,mw=.22,openL=1.3,openR=1.3,ba=-18,brow=.14,gx=-.45,gy=.35)),))); flamme_off(P,c,tg,.10); en_cire(P,c,tb,.42)
    ch=np.array([(np.array(m)@np.array([0,0,.34,1.]))[:3] for m in c.Mb]); FL=lambda t: ch[min(n-1,max(0,int(round(t*30))))]; fumette(P,FL,tg+.06,seed=3)
    # il tombe du toit, plié en deux, juste au-dessus de lui
    s=un_souffleur(P,'siffleur',niv=.7,e=16.,rustine=False); u=lambda t: ease(t,ta-.12,ta+.10); qs=lambda **k: pose(x=.98,y=y0+.42,yaw=-62,**k); G_=lambda t: 1+.5*ease(t,ta+.08,tg-.03)*(1-.8*ease(t,tg,tb+.2)); Pq=suite(s,n,[(0,qs(tx=30,nx=-20,sR=150,oR=40,eR=20,sL=150,oL=40,eL=20)),(ta+.10,qs(tx=34,nx=4,hz=-.16,sR=60,oR=50,eR=90,sL=60,oL=50,eL=90),.10,'out'),(tg-.04,qs(tx=4,nx=-14,sR=50,oR=40,eR=100,sL=50,oL=40,eL=100),.16,'back'),(tg+.05,qs(tx=36,nx=14,sR=-30,oR=60,eR=30,sL=-30,oL=60,eL=30),.08,'out'),(tb+.45,qs(tx=4,nx=2,nz=14,sR=116,oR=34,eR=104,sL=14,oL=30,eL=46),.22,'back')],seed=8,vie=.5)
    for i,p in enumerate(Pq): t=i/FPS; p['z']=p.get('z',0)+4.2*(1-u(t))**1.5; p['j']={**(p.get('j') or {}),'joueR':S(G_(t)),'joueL':S(G_(t))}
    Wq=anime(s,Pq,soft_=()); P.face(s,visage(dict(mouth='o',mo=.3,mw=.08,ba=14,brow=-.03),None,(),((tb+.40,dict(mouth='smile',sm=.7,mw=.14,ba=6,gx=.0,gy=0.)),))); mo=P.pts(Wq,'head',(0,-.30,.12),0); __import__('vent').haleine(P,mo,lambda t: FL(t)+[0,0,.04],tg-.04,tb+.12,seed=2,r=.14,loin=1.3); fx.mat_time(('soufR','soufD'),n)
    froid(P,((60,'#ffd2a0',(-1.5,-3.2,2.4),.4),(120,'#8fb0ff',(2.2,1.2,3.0),.5),(70,'#8fb0ff',(-2.4,1.0,2.6),.5),(lambda t: 60*ease(t,tg-.05,tg)*(1-ease(t,tb+.1,tb+.4)),'#a9c8ff',(.5,y0-.9,2.0),.3)))
    P.camk([(0,(-.9,-4.3,1.15),(x0-.35,y0,1.15),50,-6),(ta+.04,(-.45,-4.0,.95),(x0+.12,y0,1.45),54,3,'ez'),(tg+.02,(-.25,-3.7,.98),(x0+.20,y0,1.55),52,5),(tb+.25,(-.45,-3.9,1.22),(x0+.34,y0,1.50),49,-3,'ez'),(D_,(-.40,-3.55,1.28),(x0+.36,y0,1.55),48,-5)],foc=lambda t: (x0,y0-.2,1.5),fs=4.5,secousses=((ta+.10,1.,.3),(tg,.6,.25)),hand=.5); finition(P,chocs=()); return P
# ------------------------------------------------------------------ n07 : « Tout le monde dedans ! »
def facade(P,y=0.):
    """la crêperie vue de la rue : porte grande ouverte sur la lumière, store rayé, deux fenêtres, enseigne peinte, lanternes, guirlande d'ampoules (objet guirF), enseigne en forme de crêpe"""
    import ville,tex
    creperie.mats_creperie(); M('chaudI','#ffb765',emi='#ffa24a',emi_k=2.4,rough=1.,hz=False); M('storeR','#c8372e',rough=.7,bump='weave',bump_k=.3,bump_d=.003,uvs=6); M('storeB','#f3e6cc',rough=.7,bump='weave',bump_k=.3,bump_d=.003,uvs=6); M('enseB','#5a3524',rough=.7,noise=(9,.4)); M('orE','#e2a640',rough=.35,metal=.8)
    dw,dh=1.30,2.18; g=[box(2.4,.30,4.8,0,1,'chaux').at(s*(dw/2+1.2),.15,2.4) for s in (-1,1)]+[box(dw,.30,4.8-dh,0,1,'chaux').at(0,.15,dh+(4.8-dh)/2)]; r=random.Random(2)
    g+=[soft(.20,.16,4.8,.035,'poutre',8).at(x,-.046,2.4) for x in (-2.55,-1.05,1.05,2.55)]+[soft(5.4,.16,.20,.035,'poutre',10).at(0,-.024,z) for z in (2.52,3.9)]+[soft(1.62,.15,.17,.03,'poutre',8).ry(s*52).at(s*1.8,-.02,3.2) for s in (-1,1)]
    for s in (-1,1):
        for k in range(9): w=r.uniform(.30,.46); g.append(soft(w,.10,.20,.035,'granitC',5).at(s*(dw/2+.20+(k%4)*.44),-.02,.12+.22*(k//4)))
        g+=[soft(.22,.20,.34,.035,'granitC',5).at(s*(dw/2+.10),-.03,.18+k*.36) for k in range(6)]
    bl.obj('facade',bl.mesh('facade',join(g)),M=T(0,y,0)); bl.obj('dedans',bl.mesh('dedans',join([box(3.4,.05,3.0,0,1,'chaudI').at(0,2.4,1.5),box(3.4,2.4,.05,0,1,'tomette' if 'tomette' in mats.DEF else 'poutre').at(0,1.2,.0)])),M=T(0,y,0))
    for s in (-1,1): bl.obj('fenF',bl.mesh('fenF',cache('cr_fenF',lambda: creperie.fenetre(.92,1.10,True))),M=T(s*1.80,y-.02,1.12)); bl.obj('fenG',box(.9,.02,1.08,0,1,'chaudI').at(s*1.80,y+.02,1.12+.55))
    st=[]
    for k in range(9): q=deform(box(.30,1.05,.022,0,1,'storeR' if k%2==0 else 'storeB').copy(),lambda v: v); q=q.rx(24).at(-1.2+.30*k,-.52,2.58); st+=[q,extrude(ell(0,0,.15,.13,18),.02,.004,'storeR' if k%2==0 else 'storeB',back=True).at(-1.2+.30*k,-1.0,2.34)]
    bl.obj('store',bl.mesh('store',join(st)),M=T(0,y,0)); pan=[soft(.12,1.15,2.14,.03,'bleuC',8).at(0,-.58,1.08)]+[box(.135,1.02,.07,.01,1,'ferC').at(0,-.58,z) for z in (.42,1.72)]; bl.obj('battant',bl.mesh('battant',join(pan)),M=T(-dw/2,y-.02,0)@RZ(-14))
    if 'yv' not in mats.TXA: Tx('yv',tex.label(['CHEZ YVON'],1024,230,'#2a4a78','#fff1cf',font='LilitaOne-Regular.ttf' if os.path.exists(tex.FONT+'LilitaOne-Regular.ttf') else 'Montserrat.ttf',border='#f0b13c',bw=16))
    M('yv','#ffffff',rough=.45,coat=.2,tex='yv',uvs=(1/2.1,1/.47)); q=box(2.1,.02,.47,0,1,'yv',faces=['-y']); q.uv=np.stack([q.v[:,0]+1.05,q.v[:,2]+.235],1).astype(F); bl.obj('panF',bl.mesh('panF',join([soft(2.24,.08,.60,.03,'poutre',10),q.at(0,-.050,0)]+[tube([(x,.02,.24),(x,.02,.60),(x,.14,.62)],.018,8,'ferC') for x in (-.7,.7)]).sc(.83)),M=T(0,y-.20,3.24))
    lm=join([tube([(0,.20,.20),(0,-.02,.21),(0,-.05,.12)],.014,8,'ferC'),lathe([(0,.145),(.030,.135,.01),(.100,.060,.01),(.104,.045,.006),(0,.045)],24,'ferC'),lathe([(0,-.13),(.056,-.13,.01),(.080,.05,.01),(0,.05)],24,'lamp'),lathe([(0,-.165),(.066,-.160,.01),(.064,-.125,.01),(0,-.125)],24,'ferC')])
    for s in (-1,1): bl.obj('lanF%d'%s,bl.mesh('lanF',lm),M=T(s*1.06,y-.30,3.42))
    M('ampF','#ffc46a',rough=.3,emi='#ffa03c',emi_k=3.6); u_=np.linspace(-1,1,41); gu=[tube(np.stack([2.75*u_,0*u_-.46,-.30*(1-u_**2)],1),.011,6,'corde')]
    for k in range(17): u=-.94+1.88*k/16; gu+=[lathe([(0,-.285),(.034,-.283,.012),(.066,-.205,.03),(.036,-.115,.012),(0,-.11)],18,'ampF').at(2.75*u,-.46,-.30*(1-u*u)),lathe([(0,-.075),(.034,-.075,.008),(.038,-.122,.006),(0,-.122)],14,'fonte').at(2.75*u,-.46,-.30*(1-u*u)),tube([(2.75*u,-.46,-.30*(1-u*u)),(2.75*u,-.46,-.30*(1-u*u)-.08)],.006,5,'corde')]
    bl.obj('guirF',bl.mesh('guirF',join(gu)),M=T(0,y,4.44))
    import toits as TO; TO.mats_toits(); L_=5.9; S_=3.5; to=[TO.pan(L_,S_,'ardo2',4).rx(-50).at(0,-.40,4.66),tube([(-L_/2-.05,-.46,4.64),(L_/2+.05,-.46,4.64)],.065,12,'zinc'),box(L_,.42,.10,.01,1,'boisT').at(0,-.18,4.74)]+[box(.10,S_+.10,.17,.02,1,'boisT').rx(40).at(s_*(L_/2-.03),-.40+S_/2*math.sin(math.radians(50)),4.66+S_/2*math.cos(math.radians(50))-.07) for s_ in (-1,1)]
    bl.obj('toitF',bl.mesh('toitF',cache('to_facadeF',lambda: join(to))),M=T(0,y,0)); bl.obj('soucheF',bl.mesh('soucheF',cache('to_soucheF',lambda: TO.souche(1.5,seed=3))),M=T(-1.45,y+1.75,6.1))
    crepe_mats(); e=[tube([(0,-.02,0),(0,-.95,0)],.024,10,'ferC'),tube([(0,-.05,-.42),(0,-.55,0)],.016,8,'ferC')]+[tube([(0,-.70+q*.16,0),(0,-.70+q*.16,-.16)],.010,8,'ferC') for q in (-1,1)]+[lathe([(0,-.03),(.33,-.03,.02),(.34,.03,.02),(0,.03)],40,'enseB').ry(90).at(0,-.70,-.48),torus(.335,.020,48,10,'orE').ry(90).at(0,-.70,-.48)]+[extrude(star(0,0,.17,.075),.085,.008,'orE',back=True).rz(90).at(.0,-.70,-.48)]
    return bl.obj('enseigne',bl.mesh('enseigne',join(e)),M=T(1.10,y,3.30))
def n07(X):
    ty=X.w('y05'); D_=X.dur; P=place_lune(X,(0,-9.,1.4),18.,50); n=P.n; [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith('mais')]; P.transp=32; Y=0.; en=facade(P,Y); bl.A.mats(en,[T(-1.45,Y,3.30)@RX(9*math.sin(t*4.2)) for t in P.t]); bl.A.mats(bpy.data.objects['guirF'],[T(0,Y-.46,4.44)@RX(7*math.sin(t*3.6+.6))@T(0,.46,0) for t in P.t])
    c=Char('yvon',yvon); head_candle(c,None,True,seed=5); x0,y0=1.08,Y-1.44; ZT=.82; ton=join([lathe([(0,0),(.29,0,.02),(.36,ZT*.5,.10),(.29,ZT,.02),(0,ZT)],30,'lambris')]+[torus(.292+.058*math.sin(math.pi*a),.016,40,8,'ferC').at(0,0,a*ZT) for a in (.06,.30,.70,.94)]); bl.obj('tonneau',bl.mesh('tonneau',ton),M=T(x0,y0,0)); q=lambda **k: pose(x=x0,y=y0,yaw=-12,**k); w=lambda k: q(tx=8 if k%2 else -4,tz=(-12 if k%2 else 10),nx=-6,nz=8,ny=(-6 if k%2 else 6),hz=-.03*(k%2),sR=(150 if k%2 else 70),oR=30,eR=(30 if k%2 else 80),sL=60,oL=26,eL=112); Ps=suite(c,n,[(0,w(0))]+[(.20*(k+1),w(k+1),.12,'back') for k in range(int(D_/.20)+1)],seed=4,vie=.8); Ps=au_sol(c,Ps); [p.update(z=p.get('z',0)+ZT) for p in Ps]; Ws=anime(c,Ps,soft_=('mous','jaw')); P.face(c,visage(OE_(mouth='open',mo=.5,mw=.24,ba=14,brow=-.02,gx=-.1),Voix(X.mots('y05')),(.9,)))
    G=creperie.gens(P.D,face=lambda k: dict(mouth='open' if k%2 else 'teeth',mo=.8,mw=.22,ba=-16,brow=.12,openL=1.25,openR=1.25)); r=random.Random(4); L=[]
    # deux files qui se resserrent avant le tonneau, à la même allure : personne ne traverse personne, ni Yvon, ni la porte (1,30 m sur 2,18 m)
    for k in range(17): sg=1 if k%2 else -1; L.append((sg*r.uniform(.45,1.5),(.10 if k%2 else -.25)+r.uniform(-.02,.02),-9.8+.62*k,k%10,4.5,r.uniform(0,6.)))
    for i,(x,xe,y1,m,v,ph) in enumerate(L):
        me,tp=G[m]; o=bl.obj('cour%d'%i,me); cb=bl.obj('courb%d'%i,P.D.cbg[i%4]); Ms,C,V_,Wd=[],[],[],[]      # Wd : la bougie se couche pour passer sous le store et sous la porte
        for t in P.t:
            y=y1+v*(t+.35)+.09*math.sin(t*5+ph); u=ease(y,Y-7.4,Y-2.2); xx=x*(1-u)+xe*u+.03*math.sin(t*7+ph); wd=ease(y,Y-2.0,Y-1.25)*(1-ease(y,Y+.7,Y+1.2)); b=abs(math.sin(t*13+ph)); Ms.append(T(xx,y,.10*b)@RZ(180+10*math.sin(t*13+ph))@RX(14)@RY((7-3*wd)*math.sin(t*13+ph))@S(.96,.96,.96*(1-.05*(1-b)))); Wd.append(wd); C.append((Ms[-1]@np.array([*(tp+[0,0,.19]),1.]))[:3]+[0,.03,-.01*wd]); V_.append(1. if y<Y+1.7 else 0.)
        bl.A.mats(o,Ms); C=fx.spring(np.array(C),3.6,.40); bl.A.mats(cb,[T(*p)@RX(-16-58*wd) for p,wd in zip(C,Wd)]); bl.A.hide(o,V_); bl.A.hide(cb,V_); f=bl.obj('courf%d'%i,P.D.fm,cb); fx.flicker(f,n,T(0,0,.312)@RX(-30)@S(1.1),1,i,1.,None,1.); bl.A.hide(f,V_)
    froid(P,((190,'#ffab58',(0,Y+1.3,1.7),.5),(46,'#ffc890',(x0-.7,y0-1.5,2.7),.35),(150,'#8fb0ff',(-3.2,Y-3.2,4.2),.7),(150,'#8fb0ff',(3.4,Y-3.6,4.2),.7),(26,'#ffb868',(1.8,Y-.7,1.7),.3),(26,'#ffb868',(-1.8,Y-.7,1.7),.3),(13,'#ffb45a',(1.06,Y-.52,3.36),.10),(13,'#ffb45a',(-1.06,Y-.52,3.36),.10),(16,'#ffc070',(0,Y-1.0,3.95),.5)))
    feuilles(40,lambda r,t: (r.uniform(-3,3),-6.,r.uniform(.2,3.)),lambda r,q,t: (r.uniform(-2,2),r.uniform(5,10),r.uniform(-.6,1.2)),n,seed=6,size=(.05,.10),t0=-.3,t1=D_,life=(.8,1.6))
    P.camk([(0,(-1.25,-6.7,2.35),(.38,Y,1.72),54,-7),(ty+.15,(-.75,-5.9,2.42),(.78,Y,1.82),51,-2,'ez'),(D_,(.10,-4.75,2.40),(1.00,Y,1.86),48,4)],foc=lambda t: (x0,y0,2.2),fs=6.5,hand=.9,secousses=((ty+.05,.4,.4),)); finition(P); return P

# ------------------------------------------------------------------ n08 : verrous, volets, tables
def n08(X):
    D_=X.dur; P=piece(X,None,None,avant=False,tables=(),lustre_=False,amb=.6); n=P.n; P.transp=32; x=creperie.XD_; y=-1.95; T1,T2,T3=.06,.26,.50
    # trois grosses barres de fer qui claquent, puis une table entière
    br=join([box(.13,.10,1.62,.02,1,'ferC').rx(90),sphere(.055,14,'cuivre').at(0,-.86,0)]); gu=join([box(.09,.07,.17,.012,1,'ferC').at(.02,s*.52,0) for s in (-1,1)])
    for k,(z,t0) in enumerate(((1.86,T1),(.62,T2))):
        bl.obj('guide%d'%k,bl.mesh('guide',gu),M=T(x-.13,y,z)); b=bl.obj('barre%d'%k,bl.mesh('barreF',br)); s_=-1 if k else 1; bl.A.mats(b,[T(x-.17,y+s_*(1.55*(1-back(t,t0-.05,t0+.03,1.2))+.02*math.sin((t-t0)*90)*math.exp(-max(0,t-t0)*16)*(t>t0)),z)@RZ(0 if s_>0 else 180) for t in P.t]); combat_mats(); etincelles(P,t0+.03,(x-.22,y+s_*.5,z),26,(-1,s_*.6,.3),.8,(1.5,5.),(.15,.35),seed=k+1,r=.004)
    ta=creperie.table_c(1,vide=True); th=ta.bounds()[1][2]; to=bl.obj('tableB',bl.mesh('tableB',ta)); Mt=[]
    for t in P.t: u=ease(t,T3-.20,T3); v=max(0,t-T3); Mt.append(T(x-.55-1.9*(1-u)-.05*math.sin(v*60)*math.exp(-v*14),y+.05,.05+.55*math.sin(math.pi*u)*(1-u))@RY(-74*u+3*math.sin(v*50)*math.exp(-v*12))@RZ(20))
    bl.A.mats(to,Mt)
    # l'assiette, le bol et la crêpe restent en l'air quand la table part, puis tombent
    creperie.crepe_mats(); bol=join([lathe([(0,0),(.035,0,.005),(.062,.03,.02),(.076,.075,.003),(.070,.076,.003),(.055,.034,.02),(0,.014)],26,'faience'),torus(.073,.0032,30,6,'faienceb').at(0,0,.073)]); T0=T3-.17; k0=min(n-1,int(round(T0*FPS)))
    for nm,g_,p0,v0,w0 in (('assV',creperie.assiette(1,.14).rx(-90),(-.17,-.10,.775),(.55,-.55,2.5),(420,70)),('bolV',bol,(.17,-.16,.775),(1.0,-.10,2.9),(-380,160)),('creV',creperie.crepe_geo(.115,7,28),(-.17,-.10,.812),(.25,-.95,3.3),(560,-90))):
        A0=Mt[k0]@T(*p0); Q=[]
        for t,Mk in zip(P.t,Mt):
            d=t-T0; Q.append(Mk@T(*p0) if d<0 else T(A0[0,3]+v0[0]*d,A0[1,3]+v0[1]*d,max(.05,A0[2,3]+v0[2]*d-4.9*d*d))@RX(w0[0]*d)@RY(w0[1]*d)@RZ(20))
        bl.A.mats(bl.obj(nm,bl.mesh(nm,g_)),Q)
    c=Char('costaud',cast.costaud); head_candle(c,None,True,seed=3); q=lambda **k: pose(y=y+.72,yaw=66,**k); Ps=suite(c,n,[(0,q(tx=10,nx=-4,ikR=(.10,-.62,.50),ikL=(.42,-.55,.50))),(T3-.02,q(tx=34,nx=-24,ikR=(.05,-.66,.40),ikL=(.42,-.60,.40),gR=30,kR=30,gL=-34,kL=10),.2,'in'),(T3+.10,q(tx=26,nx=-20,ikR=(.05,-.60,.40),ikL=(.42,-.55,.40),gR=30,kR=40,gL=-30,kL=14),.10)],seed=2,vie=.6)
    for i,p in enumerate(Ps): t=i/FPS; p['x']=x-1.12-2.0*(1-ease(t,T3-.22,T3+.01))
    anime(c,au_sol(c,Ps)); P.face(c,visage(OE_(mouth='teeth',mo=.6,mw=.26,ba=18,brow=-.04,openL=.5,openR=.5),None,()))
    y2=Char('yvon',yvon); head_candle(y2,None,True,seed=5); q=lambda **k: pose(x=x-.82,y=y-.86,yaw=112,**k); Py=suite(y2,n,[(0,q(tx=6,sR=40,oR=20,eR=60,ikL=(.35,-.62,.62))),(T1+.02,q(tx=16,nx=-6,sR=40,oR=20,eR=60,ikL=(.20,-.70,.74)),.08,'back'),(T2+.02,q(tx=26,nx=6,hz=-.08,sR=40,oR=20,eR=60,ikL=(.20,-.72,.14)),.10,'back'),(T3+.04,q(tx=-10,nx=-6,hz=-.02,sR=70,oR=40,eR=80,sL=70,oL=40,eL=80),.12,'back')],seed=6); anime(y2,au_sol(y2,Py),soft_=()); P.face(y2,visage(OE_(mouth='teeth',mo=.5,mw=.22,ba=12)))
    bouffees(12,lambda r,t: (x-.3+r.uniform(-.2,.1),y+r.uniform(-.7,.7),r.uniform(.0,.3)),lambda r,p,t: (-r.uniform(.4,2.2),r.uniform(-1.4,1.4),r.uniform(.1,.9)),n,mat='poussiere',seed=3,size=(.10,.22),grow=2.2,life=(.4,.8),t0=T3,t1=T3+.05,op=.5) if 'bouffees' in globals() else None
    lum_de(P,lambda t: 34.,'#ffc890',(x-1.9,y-.6,2.2),.4,'lp'); froid(P,((22,'#8fb0ff',(x-.9,y+1.6,2.6),.4),))
    P.camk([(0,(x-3.3,y-.55,1.66),(x,y-.22,1.56),50,-5),(T1+.06,(x-3.1,y-.45,1.70),(x,y-.22,1.62),48,-3),(T2+.02,(x-3.2,y-.40,1.24),(x,y-.24,1.06),50,4,'back'),(T3-.06,(x-3.7,y-.30,1.50),(x-.3,y-.02,1.18),56,0,'ez'),(D_,(x-3.8,y-.25,1.46),(x-.3,y,1.16),56,2)],foc=lambda t: (x-.3,y,1.3),fs=5.,secousses=((T1+.03,.7,.18),(T2+.03,.8,.18),(T3,2.,.4)),hand=.5); finition(P); return P

# ------------------------------------------------------------------ n09 : « Deux cents personnes. Douze chaises. »
ASSIS=[dict(gR=88,kR=88,gL=88,kL=88,sR=30,oR=20,eR=80,sL=30,oL=20,eL=80),dict(gR=70,kR=78,qR=36,gL=70,kL=78,qL=36,sR=100,oR=30,eR=90,sL=100,oL=30,eL=90,nx=-6)]
PEND=[dict(sR=176,oR=8,eR=8,sL=176,oL=8,eL=8,nx=-14,gR=16,kR=36,gL=-10,kL=24),dict(sR=174,oR=10,eR=10,sL=60,oL=40,eL=70,nx=-8,nz=10,gR=-10,kR=40,gL=24,kL=20)]
SERRE=[dict(sR=20,oR=4,eR=120,sL=20,oL=4,eL=120,nx=-20),dict(sR=30,oR=2,eR=130,sL=10,oL=2,eL=100,nz=12,nx=-10),dict(sR=164,oR=4,eR=20,sL=20,oL=2,eL=120,nx=-16),dict(sR=16,oR=2,eR=110,sL=16,oL=2,eL=110,nz=-14)]
def pile(P,G,L,seed=0,vie=1.,bal=None):
    """des gens posés n'importe où : L=[(x,y,z,cap,taille,modèle[,roulis[,(j,dx,dy,dz)]])] ; bougies comprises ; (j,dx,dy,dz) : quelqu'un est assis sur lui, sa bougie flotte au-dessus de la tête de j, décalée ; bal(t) : matrice qui les entraîne tous (lustre)"""
    D=P.D; r=random.Random(seed+5); n=P.n; TM,TC={},{}
    for i,q in enumerate(L):
        x,y,z,cap,sz,m=q[:6]; ro=q[6] if len(q)>6 else 0.; me,tp=G[m%len(G)]; ph=r.uniform(0,6.28); o=bl.obj('pile%d_%d'%(seed,i),me); Ms,C=[],[]
        for t in P.t: B=bal(t) if bal else np.eye(4); M_=B@T(x,y,z)@RZ(cap+2*vie*fx.noise1(t*3+ph,i))@RX(1.6*vie*fx.noise1(t*5,i+seed))@RY(ro+1.8*vie*math.sin(t*3.4+ph))@S(sz); Ms.append(M_); C.append((M_@np.array([*(tp+[0,0,.11]),1.]))[:3])
        TM[i]=Ms; TC[i]=(o,Ms,C,sz,tp)
    for i,q in enumerate(L):
        o,Ms,C,sz,tp=TC[i]; st=q[7] if len(q)>7 else None
        if st: C=[(M_@np.array([*(TC[st[0]][4]+[st[1],st[2],.11+st[3]]),1.]))[:3] for M_ in TM[st[0]]]
        bl.A.mats(o,Ms); C=fx.spring(np.array(C),3.4,.42) if n>1 else np.array(C); cb=bl.obj('pilc%d_%d'%(seed,i),D.cbg[i%4]); bl.A.mats(cb,[T(*p)@S(sz) for p in C]); f=bl.obj('pilf%d_%d'%(seed,i),D.fm,cb); fx.flicker(f,n,T(0,0,.312)@S(1.12),1,i+seed,1.,None,1.); D.pf.append(f)
def n09(X):
    t2=X.w('e06','Douze'); tp=X.w('e06','personnes',end=True); D_=X.dur; P=piece(X,None,None,avant=False,tables=((1.75,.35,1),),amb=.60); n=P.n; P.transp=36
    fa=lambda k: dict(mouth=('wavy','o','teeth')[k%3],mo=.3,mw=.15,ba=-12,brow=.08,openL=1.1,openR=1.1,gx=.35*(k%3-1)); GS=avec(SERRE,lambda: creperie.gens(P.D,face=fa,cle='serre')); GA=avec(ASSIS,lambda: creperie.gens(P.D,5,face=fa,cle='assis',seed0=63)); GP=avec(PEND,lambda: creperie.gens(P.D,4,seed0=66,face=lambda k: dict(mouth='teeth',mo=.4,mw=.18,ba=-10,brow=.08),cle='pend'))
    r=random.Random(12); L=[]                                                # la marée : tout le sol est plein
    HG=[(1.10*math.cos(a),.35+1.10*math.sin(a)) for a in (-2.55,-1.30,-.35,1.9)]      # sous les gens pendus au lustre, personne : leurs jambes passeraient dans les têtes
    for i in range(900):
        x,y=r.uniform(-2.9,3.6),r.uniform(-1.9,2.35)
        if len(L)>=46: break
        if math.hypot(x-1.75,y-.35)<.75 or (x<-2.7 and y<1.2) or any(math.hypot(x-a[0],y-a[1])<.56 for a in L) or any(math.hypot(x-a[0],y-a[1])<.50 for a in HG): continue
        L.append((x,y,0.,r.uniform(-24,24),r.uniform(.86,1.04),r.randrange(10),r.uniform(-4,4)))
    pile(P,GS,L,1); zc=1.02; pile(P,GS,[(creperie.XG+.95,-1.55+.62*k,zc,62+r.uniform(-20,20),.92,k*3+1) for k in range(4)],2); pile(P,GA,[(1.75,.55,.72,8,.9,2),(1.42,.22,.74,-40,.86,5),(2.10,.18,.74,40,.86,7)],3)
    # quatre personnes pendues au lustre, qui se balance
    bl.A.mats(P.D.lus,[T(*creperie.LUS)@RX(5*math.sin(t*3.1))@RY(6*math.sin(t*2.5+1)) for t in P.t]); ba=lambda t: T(*creperie.LUS)@RX(5*math.sin(t*3.1))@RY(6*math.sin(t*2.5+1)); zl=-.86-1.86
    pile(P,GP,[(1.10*math.cos(a),1.10*math.sin(a),zl+.10+.02*k,math.degrees(a)+90,.88,k*2+1) for k,a in enumerate((-2.55,-1.30,-.35,1.9))],4,1.6,bal=ba)
    # au premier plan : UNE chaise, quatre personnes dessus ; leurs quatre bougies en bouquet au-dessus du plus petit
    cx,cy=.10,-2.35; bl.obj('chaise',bl.mesh('chaiseC',cache('cr_chaise',creperie.chaise_c)),M=T(cx,cy,0)@RZ(180)); pile(P,GA,[(cx,cy+.04,-.08,5,.95,2,0.,(3,.98,.20,-.16)),(cx+.03,cy-.24,.16,-7,.88,4,0.,(3,.55,.16,-.08)),(cx-.02,cy-.12,1.06,8,.80,1,0.,(3,-.62,.04,-.03)),(cx+.02,cy-.06,1.86,-10,.66,3,0.,(3,.18,.06,0.))],5); pile(P,GS,[(cx-.72,cy+.10,.0,-18,.95,1),(cx+.76,cy+.06,.0,20,.95,4)],6)
    froid(P,((150,'#ffc080',(0,-1.0,3.2),.5),(90,'#ffb868',(-2.4,.6,2.9),.4),(90,'#ffb868',(2.6,1.0,2.9),.4),(60,'#8fb0ff',(2.9,-3.4,2.8),.5),(120,'#ffd2a0',(-1.5,-5.2,2.7),.5),(30,'#ffc890',(.9,-4.6,.5),.4)))
    P.camk([(0,(1.0,-3.7,3.12),(-.1,.5,2.20),62,-8),(tp,(-.35,-4.9,2.30),(.0,.3,1.95),58,2,'ez'),(t2-.02,(-.35,-5.0,2.24),(.0,.2,1.90),58,3,'lin'),(t2+.24,(cx-.10,-7.0,1.52),(cx+.02,cy,1.60),46,-3,'back'),(D_,(cx+.0,-6.7,1.46),(cx+.02,cy,1.60),45,0)],foc=lambda t: L3((.0,.0,2.0),(cx,cy-.3,1.3),ease(t,t2-.05,t2+.25)),fs=6.,hand=.5,secousses=((t2+.10,.4,.2),)); finition(P); return P

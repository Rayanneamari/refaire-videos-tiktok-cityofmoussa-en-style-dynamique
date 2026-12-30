"""Partie 2, la nuit d'après : les plans d'acte2, joués dans la ville éteinte et mouillée du combat (plus une fenêtre allumée, la lune derrière)."""
import acte2 as A2
import combat2 as C2
from combat1 import *
def _nuit(X,pre='noir',foule_=0,zone=None,seed=3,pl={},w={},dur=None,az=None,spp=None):
    k=dict(rings=2); k.update({a:b for a,b in pl.items() if a in ('rings','bunt','candle')}); return arene(X,dur=dur,pl=k,w=w)
def _yeux(base,voix=None,clig=(),cles=()):
    """le Souffleur a ouvert les yeux : ils le restent, et ils sont mauvais"""
    ote=lambda d: {a:b for a,b in d.items() if a not in ('openL','openR')}; return visage({**YS,**ote(base)},voix,clig,tuple((t,ote(d)) for t,d in cles))
def _durs(base,voix=None,clig=(),cles=()):
    """idem, sourcils froncés d'un bout à l'autre : il aspire et il souffle avec colère"""
    ote=lambda d: {a:b for a,b in d.items() if a not in ('openL','openR','ba','brow')}; return visage({**YS,**ote(base)},voix,clig,tuple((t,ote(d)) for t,d in cles))
def _plan(nom,base=None,apres=None,cam=None,yeux=False):
    """le plan d'origine dans le nouveau décor, avec la finition du combat ; apres(P,X) : retouches propres au plan ; cam(clés) : caméra retouchée"""
    def f(X):
        v=(A2.nuit,A2.vsouf,Plan.camk,A2.le_souffleur); A2.nuit=_nuit; A2.le_souffleur=C2.souffleur_joues
        if yeux: A2.vsouf=_durs if nom in ('s39','s40') else _yeux
        if cam: Plan.camk=lambda self,K,_o=v[2],**k: _o(self,cam(list(K)),**k)
        try: P=getattr(A2,nom)(X)
        finally: A2.nuit,A2.vsouf,Plan.camk,A2.le_souffleur=v
        if 'gf' in P.__dict__: P._gf0=True
        finition(P,{**dict(exp=1.10),**(base or {})})
        if apres: apres(P,X)
        return P
    return f
def sans_eclat(*noms):
    """ces lampes éclairent mais ne se reflètent plus (taches blanches sur la porcelaine)"""
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.name.startswith(noms): o.visible_glossy=False
def poele_chaude(P,ch,nom='poele'):
    """la poêle sort du combat : elle rougeoie encore"""
    M('fonteY',C2.fonte_mat); o=bpy.data.objects[nom]; me=o.data
    for k,m in enumerate(me.materials):
        if m and m.name.startswith('fonte'): me.materials[k]=mats.mat('fonteY')
    v=[float(ch(t)) for t in P.t]; o['chaud']=v[0]; bl.A.prop(o,'chaud',v)
def _s31(P,X): poele_chaude(P,lambda t: .36-.16*ease(t,0,P.dur))
def _s33(P,X):
    froid(P,((lambda t: 13+15*ease(t,.2,P.dur),'#a9c2ff',(.75,-1.75,1.45),.30),(95,'#b9ccff',(-1.4,1.5,2.5),.30))); g=P.gf; P.gf=lambda t: {**g(t),'sat':1.08}
def _s36(P,X):
    """la flamme de Plume, hors champ, monte sur le visage du Souffleur"""
    to=max(.16,X.w('v05')-.12); froid(P,((lambda t: (10+34*ease(t,0,to+.12))*(1+.10*fx.noise1(t*13,5)),'#ffb868',(-.75,-2.1,1.25),.40),(26,'#b9ccff',(1.5,-1.5,2.2),.40))); sans_eclat('f1_','f0_.0')
def _s37(P,X):
    """la flamme au-dessus de la tête éclaire enfin le visage"""
    froid(P,((lambda t: 15*(1+.08*fx.noise1(t*12,2)),'#ffca8a',(.50,-1.95,1.75),.45),(60,'#ffb45c',(-.9,1.3,2.5),.30)))
froid=A2.froid; HABN=A2.HABN; tient=A2.tient; OFP=C2.OFP; arme_m=C2.arme_m
def plus(q,d): return (lambda t: np.asarray(q(t),float)+d) if callable(q) else np.asarray(q,float)+d
def _c38(K):
    for j in (2,3): K[j]=(K[j][0],plus(K[j][1],[-.07,-.24,.0]),plus(K[j][2],[-.012,0,.02]),*K[j][3:])
    return K
EXPO={32:1.26,33:1.20,34:1.26,36:1.24,37:1.22,38:1.20}                                                # plans calmes : un peu plus clairs, pour le téléphone
for _k in range(31,44): globals()['s%d'%_k]=_plan('s%d'%_k,dict(exp=EXPO[_k]) if _k in EXPO else None,globals().get('_s%d'%_k),globals().get('_c%d'%_k),_k in (39,40,43))

# ------------------------------------------------------------------ s44 : il s'envole comme un ballon qu'on lâche
def fumee_lune(name,creux='#4a60b4',milieu='#8ea6ea',bord='#f4f7ff',k=1.):
    """fumée à contre-jour : sombre au creux, ourlée de lumière sur les bords et sur le dessus"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); lw=nt.n('LayerWeight'); lw.inputs[0].default_value=.5; no=nt.n('TexNoise'); no.inputs['Scale'].default_value=2.6; no.inputs['Detail'].default_value=3.; tc=nt.n('TexCoord'); nt.l(tc.outputs['Object'],no.inputs['Vector']); ge=nt.n('NewGeometry'); s=nt.n('SeparateXYZ'); nt.l(ge.outputs['Normal'],s.inputs[0])
    q=nt.math('ADD',nt.math('MULTIPLY',nt.math('POWER',lw.outputs['Facing'],1.25),.80),nt.math('MULTIPLY',s.outputs[2],.26)); q=nt.math('ADD',q,nt.math('MULTIPLY',nt.math('SUBTRACT',no.outputs[0],.5),.55),cl=True)
    c=nt.ramp(q,[(.05,mats.hx(creux)),(.45,mats.hx(milieu)),(.88,mats.hx(bord))]); e=nt.n('Emission'); nt.l(c,e.inputs[0]); nt.l(nt.math('MULTIPLY',nt.math('ADD',.55,nt.math('MULTIPLY',q,.75)),k),e.inputs[1]); mats.finish(nt,e.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
def s44(X):
    """il part en vrille devant la lune, sort par le haut du ciel… et ting ; la ville est encore éteinte"""
    P=A2.nuit(X,'noir',0,seed=2,pl=dict(flames=False,lit=.0,candle=False)); n=P.n; lune_mat()
    for m in bpy.data.materials:                                                  # plus une vitrine, plus une lampe
        if m.name.split('.')[0] in ('glassw','lamp') and m.node_tree and m.node_tree.nodes.get('Principled BSDF'): b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Strength'].default_value=0.; b.inputs['Base Color'].default_value=(*hx('#1a2340'),1.)
    c0=np.array([.25,-3.6,.95]); d=nv(np.array([.04,1.,.60])); ex=nv(np.cross(d,[0,0,1.])); ey=np.cross(ex,d); lune(c0+d*170,25,c0); s=Char('souf',souffleur); lanterne(P,s,1.,e=60.); T_=P.dur-.26
    prof=lambda u: lerp(5.6,150,u**2.3)
    def ecran(u): a=2*math.pi*2.75*u**.82-.9; A=.142*(1-u)**.95; return np.array([.012+.146*u**1.7+A*math.sin(a),-.232+.447*u**.95+A*.46*math.cos(a)])   # une vrille qui se resserre en montant
    def X_(u): x,y=ecran(u); return c0+(d+ex*x+ey*y)*prof(u)
    ut=lambda t: min(1.,max(0.,t/T_)); Ps=[]
    for t in P.t: q=X_(ut(t)); Ps.append(pose(x=q[0],y=q[1],z=q[2]-1.3,yaw=880*t,pitch=70*math.sin(t*9),roll=80*math.cos(t*7),sR=140+30*math.sin(t*20),oR=40,sL=140-30*math.sin(t*20),oL=40,eR=30,eL=30))
    s.bake(Ps); s.face(mouth='o',mo=1.,openL=1.2,openR=1.2,shock=.8); [bl.A.hide(o,[1. if t<=T_ else 0. for t in P.t]) for o in s.ob.values() if o.type=='MESH']
    # la traînée : bouffées serrées, posées à pas égal sur l'écran ; chaude près de nous (sa cape fume), bleutée ensuite
    M('fumC',fumee_lune,creux='#8f7488',milieu='#d9b3a6',bord='#fff0d8',k=.92); M('fumM',fumee_lune,creux='#7f83b0',milieu='#c0bcd8',bord='#fff6ee',k=.90); M('fumT',fumee_lune,creux='#7488bf',milieu='#aebbe0',bord='#ffffff',k=.88)
    U=np.linspace(0,1,1400); E=np.array([ecran(u) for u in U]); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(E,axis=0),axis=1))]); r=random.Random(4); N=210
    for k in range(N):
        u=float(np.interp(L[-1]*(k+.5)/N,L,U)); b=u*T_; D_=prof(u); q=X_(u); s0=lerp(.0170,.0056,u**.75)*D_*r.uniform(.60,1.30); q=q+(ex*r.uniform(-1,1)+ey*r.uniform(-1,1))*s0*.42; m='fumC' if k<N*.07 else 'fumM' if k<N*.15 else 'fumT'; g=bouffee_m(k%5); g.mats=[m]; o=bl.obj('tr%d'%k,bl.mesh('tr_%s%d'%(m,k%5),g)); o.visible_shadow=False
        dq=(ex*r.uniform(-1,1)+ey*r.uniform(-.4,1.3))*.010*D_; ro=RZ(r.uniform(0,360))@RX(r.uniform(0,360)); vi=r.uniform(1.0,1.5)
        bl.A.mats(o,[T(*(q+dq*max(0,t-b)))@ro@S(max(1e-3,s0*(.35+.65*ease(t,b,b+.10))*(1+.40*min(1,max(0,t-b)/.7))*(1-ease(t,b+vi,b+vi+.75)))) for t in P.t]); bl.A.hide(o,[1. if t>=b+.012 else 0. for t in P.t])
    fx.braises(150,lambda r_,t: X_(ut(t))+np.array([r_.uniform(-.3,.3) for _ in range(3)]),lambda r_,q,t: tuple(r_.uniform(-1.6,1.6) for _ in range(3)),n,seed=6,size=(.012,.034),life=(.35,.8),t0=0.)
    M('eclat','#fff6d8',rough=1.,emi='#fff2c0',emi_k=10.,hz=False); st=bl.obj('ting',bl.mesh('ting',join([lock((0,0,0),(0,0,.10*q),(0,0,.24*q),.017*q,'eclat',6,4,.5).ry(a) for a,q in ((0,1),(90,1),(180,1),(270,1),(45,.42),(135,.42),(225,.42),(315,.42))]))); bl.A.mats(st,[T(*(X_(1.)))@RY(70*(t-T_))@S(max(1e-3,58*math.sin(math.pi*min(1,max(0,(t-T_+.02)/.26))))) for t in P.t])
    c=A2.plume_allume(P,.55,.115,24.); Pc=suite(c,n,[(0,pose(x=-.62,y=-.4,yaw=176,nx=-10,sR=6,oR=12,eR=24,sL=6,oL=12,eL=24)),(.2,pose(x=-.62,y=-.4,yaw=180,nx=-26,tx=-5,sR=10,oR=16,eR=34,sL=10,oL=16,eL=34),.5,'ez')],seed=3); anime(c,Pc); yv=Char('yvon',yvon); head_candle(yv,None,False,seed=5); yv.waxed(1.15); H=(-.40,-.56,.48); py=pose(x=.78,y=.25,yaw=174,ikR=H,sL=16,oL=22,eL=28,nz=8,nx=-12); yv.bake([py]*n); fx.follow_candle(yv,[yv.world(py)]*n)
    po=bl.obj('poele',bl.mesh('poele',ville.poele())); w=yv.world(py); po.matrix_local=bl.MX(T(*(w['handR']@np.array([0,-.02,-.10,1]))[:3])@RZ(158+180)@RX(6)@RZ(180)@T(0,-.74,-.07)); froid(P,((60,'#8fb0ff',(1.6,2.4,3.4),.5),(12,'#a9c2ff',(-1.4,-2.6,2.0),.4),(lambda t: 420*(1-.7*ease(t,.1,.9)),'#ffb066',lambda t: X_(ut(t))-d*1.5+ey*.5-ex*.4,.30),(lambda t: 300*(1-.5*ease(t,.1,.9)),'#bcd0ff',lambda t: X_(ut(t))+d*1.6+ey*1.3,.30)))
    P.camk([(0,c0,c0+d*10+[-.05,0,-1.75],58,-6),(P.dur-.30,c0+[.05,.25,.05],c0+d*10+[.05,0,-.75],54,3),(P.dur,c0+[.05,.35,.05],c0+d*10+[.10,0,-.35],50,2)],foc=(0,30,10),fs=6.,secousses=((.0,.8,.4),),hand=.6); finition(P,dict(exp=1.10)); return P

# ------------------------------------------------------------------ s31 : « Petit… tu retournes. »
def s31(X):
    """la caméra tourne autour d'Yvon pendant qu'il parle, le Souffleur grandit derrière lui ; puis la crêpe part vers la lune"""
    P=_nuit(X,'noir',0,seed=2); n=P.n; tp=X.w('y03'); tr=X.w('y03','retournes',.02); crepe_mats(); yv=Char('yvon',yvon); head_candle(yv,None,True,seed=5); vo=Voix(X.mots('y03'))
    b=dict(gR=12,kR=8,qR=9,gL=-12,kL=8,qL=10); A=pose(yaw=168,ikR=(-.44,-.52,.42),sL=30,oL=30,eL=50,nz=4,**b); B=pose(yaw=150,tz=-16,ikR=(-.44,-.50,.24),sL=10,oL=16,eL=26,nz=-70,nx=3,ny=5,**b); B2=pose(yaw=150,tz=-20,ikR=(-.44,-.50,.26),sL=10,oL=16,eL=26,nz=-64,nx=-3,ny=-3,**b); C0=pose(yaw=150,tz=-16,ikR=(-.46,-.46,.12),sL=16,oL=20,eL=34,nz=-70,nx=8,tx=7,hz=-.05,**b); C1=pose(yaw=150,tz=-18,ikR=(-.46,-.50,.62),sL=24,oL=26,eL=40,nz=-74,nx=-8,tx=-6,**b)
    Py=suite(yv,n,[(0,A),(tp-.32,B,.28),(tp+.45,B2,.45,'ez'),(tr-.20,C0,.14,'ez'),(tr-.05,C1,.12)],seed=3); A2.barbe(P,Py,vo,12.); Wy=anime(yv,Py,soft_=('mous','jaw'),souple=.3); P.face(yv,visage(dict(gx=.10,gy=.0,brow=.03,happy=0),None,clig=(tp+.62,),cles=((tp+.30,dict(gx=.18,gy=.05,brow=.07)),(tr+.02,dict(openL=.0,brow=.06)),(tr+.42,dict(openL=1.)))))
    po=bl.obj('poele',bl.mesh('poele',ville.poele())); hd=np.array([(w['handR']@np.array([0,-.02,-.10,1]))[:3] for w in Wy]); az=14.; tl=[-16*ease(t,tr-.20,tr-.06)+44*ease(t,tr-.06,tr+.05)-24*ease(t,tr+.08,tr+.5) for t in P.t]; Mp=[T(*hd[i])@RZ(az)@RX(tl[i])@RZ(180)@T(0,-.74,-.07) for i in range(n)]; bl.A.mats(po,Mp); poele_chaude(P,lambda t: .52-.22*ease(t,0,P.dur))
    g=crepe_geo(.27); V=g.v.astype(float); o=bl.obj('crepev',bl.mesh('crepev',g)); Ms=[];Vs=[]; z0=None
    for i,t in enumerate(P.t):
        m=Mp[i]@T(0,0,.035); k=t-tr
        if k<0: Ms.append(m); Vs.append(crepe_onde(V,(0,0),.02,t*5,.27)); continue
        if z0 is None: z0=m[:3,3].copy()
        Ms.append(T(*(z0+np.array([.10*k,-.05*k,3.7*k-1.7*k*k])))@RZ(az)@RX(430*k)); Vs.append(crepe_onde(V,(.35*math.sin(k*11),.25*math.cos(k*9)),.12,k*18,.27))
    bl.A.mats(o,Ms); bl.morph(o,Vs); fx.braises(70,lambda r,t: hd[min(n-1,int(tr*FPS))]+np.array([r.uniform(-.7,-.1),r.uniform(-.2,.2),.1]),lambda r,q,t: (r.uniform(-.8,.8),r.uniform(-.6,.4),r.uniform(1.,3.)),n,seed=4,size=(.004,.009),life=(.3,.7),t0=tr-.02)
    # le Souffleur, derrière son épaule, qui s'approche pas à pas : sa place est calculée pour rester visible à gauche du chapeau
    vy=P.pts(Wy,'head',(0,-.2,.22)); v0=np.mean([vy(t) for t in np.linspace(tp,tr-.1,8)],0); KA=(np.array([.50,-1.85,.02]),np.array([-.16,.02,.05])); KB=(np.array([1.12,-1.50,.03]),np.array([-.23,-.05,.10]))
    def place(u,q,dist,lens):
        c=v0+lerp(KA[0],KB[0],u); a=v0+lerp(KA[1],KB[1],u); d=(a-c)[:2]; d=d/np.linalg.norm(d); return c[:2]+dist*(d+np.array([d[1],-d[0]])*q*9/16*18/lens)
    S=(place(0,-.66,7.,43),place(.5,-.72,5.3,42),place(1,-.76,4.1,41)); d_=lambda t: min(1.,max(0.,(t-tp+.20)/(tr-tp+.10))); ps=lambda t: (lambda u: S[0]*(1-u)*(1-2*u)+S[1]*4*u*(1-u)+S[2]*u*(2*u-1))(d_(t))
    s,pe=A2.le_souffleur(P,1.,e=26.); Q=[]
    for i,t in enumerate(P.t): u=d_(t); ph=u*3.*math.pi; q=ps(t); Q.append(pose(x=q[0],y=q[1],yaw=math.degrees(math.atan2(v0[0]-q[0],q[1]-v0[1])),**{**HABN,'sL':-14*math.sin(ph)},tx=5+3*u,nx=4+8*u,hz=-.05*abs(math.sin(ph)),ty=2.2*math.sin(ph)))
    Wq=anime(s,Q); tient(P,Wq,pe,'R',(-.05,0,1),(1,-.3,0)); P.face(s,_yeux0(dict(mouth='line',sm=.5)))
    froid(P,((26,'#ffc27e',(1.5,-1.7,1.9),.3),(70,'#7f9ef0',(-.7,2.2,3.0),.4),(22,'#a9c2ff',(-1.6,-1.6,2.3),.35),(lambda t: 15*(1-.4*ease(t,tr,P.dur)),'#ff7a34',lambda t: hd[min(n-1,int(t*FPS))]+np.array([.34,-.34,.30]),.18),(lambda t: 60+80*d_(t),'#9fb8ff',lambda t: np.array([ps(t)[0]-.5,ps(t)[1]+1.3,3.7]),.5),(lambda t: 26*d_(t),'#ffd9a0',lambda t: np.array([ps(t)[0]+.9,ps(t)[1]-1.0,1.5]),.25))); lum_bougie(yv,8.,n=n)
    P.camk([(0,(.75,-2.75,1.45),(-.05,0,1.42),46,4),(tp-.30,(.66,-2.55,1.44),(-.05,0,1.42),45,3,'lin'),(tp-.05,lambda t: vy(t)+KA[0],lambda t: vy(t)+KA[1],43,-3,'back'),(tr-.06,lambda t: vy(t)+KB[0],lambda t: vy(t)+KB[1],41,2,'lin'),(tr+.16,lambda t: vy(t)+[.62,-2.05,-.35],lambda t: vy(t)+[.10,.05,.20],52,4,'back'),(P.dur,lambda t: vy(t)+[.60,-1.95,-.38],lambda t: vy(t)+[.12,.05,.42],52,5)],foc=vy,fs=2.2,secousses=((tr,.8,.3),),hand=.4); finition(P,dict(exp=1.14)); return P
def _yeux0(b): return visage({**dict(openL=0.,openR=0.),**b})                                             # yeux fermés : il ne les ouvrira qu'en s36
# ------------------------------------------------------------------ s42 : « …de flamme ! »
def s42(X):
    """arc-bouté contre la tornade, Plume lève la bougie et le vent prend feu ; il fait tournoyer la flamme au-dessus de sa tête, puis la renvoie droit sur nous"""
    H,L0,L1,K=.44,.74,1.30,1.54; Y=8
    P=arene(X,pl=dict(rings=2),mp=lune_en((-.45,-3.55,.46),(0,0,1.70),61,-2,.76,.17),mr=24); n=P.n; bpy.context.scene.cycles.transparent_max_bounces=40
    c=Char('plume',plume); head_candle(c,bougie_retournee(),False,holderR=.058); c.ex['hold'].hide_render=True; P.pl=c; q=lambda tz,f=5,**k: pose(yaw=Y,tz=tz,nz=face_a(Y,tz,f),**k)
    Ps=suite(c,n,[(0,q(24,tx=16,nx=2,ny=-4,hz=-.10,sL=44,oL=22,eL=66)),(.02,q(32,tx=25,nx=4,ny=-6,hz=-.18,sL=56,oL=24,eL=74),.24,'ez'),(H-.12,q(-14,tx=-10,nx=-9,ny=5,hz=-.02,sL=-44,oL=40,eL=30),.16,'out'),
        (L0-.04,q(20,tx=-4,nx=-6,ny=-6,hz=-.08,sL=-20,oL=58,eL=30),.24,'ez'),(L0+.26,q(-22,tx=-6,nx=-6,ny=5,hz=-.06,sL=30,oL=50,eL=30),.24,'ez'),(L1-.06,q(-48,tx=-12,nx=-1,ny=3,hz=-.20,sL=62,oL=22,eL=8),.18,'ez'),
        (K-.08,q(34,tx=27,nx=-18,ny=-3,hz=-.22,sL=-66,oL=44,eL=26),.10,'in'),(K+.05,q(26,tx=17,nx=-10,ny=-2,hz=-.16,sL=-54,oL=46,eL=36),.32,'out')],seed=3,vie=1.1)
    rec=lambda t: eout(t,K+.02,K+1.2,2)
    for i,p in enumerate(Ps): t=P.t[i]; v=ease(t,H,H+.2); w=1-ease(t,H-.10,H); p['y']=.16*ease(t,0,H-.12)*w-.34*ein(t,K-.12,K,1.6)+.42*rec(t); p['x']=0; p['z']=.16*math.sin(math.pi*min(1,max(0,(t-(H-.10))/.26))); p['tx']+=1.3*w*math.sin(t*88)+.8*v*fx.noise1(t*21,1); p['tz']+=1.1*w*math.sin(t*71+1)+1.2*ease(t,K,K+.1)*math.sin(t*76)
    # la bougie dans la main droite : en bas derrière, d'un coup en l'air, un tour au-dessus de la tête, armée, lancée
    KH=[(0,(-.36,-.06,1.02)),(.03,(-.62,.16,.62),.10,'in'),(.12,(-.50,.24,.27),.14,'out'),(H-.11,(-.33,-.14,1.04),.12,'out'),(L0+.30,(-.40,-.12,1.06),.20,'ez'),(L1-.05,(-.58,.24,.70),.16,'ez'),(K-.09,(-.40,-.14,1.04),.05,'in'),(K-.04,(-.46,-.48,.60),.05,'lin'),(K+.04,(-.48,-.42,.62),.3,'out')]
    UK=[(0,(.05,.12,.99)),(.03,(-.40,.60,.66),.10,'in'),(.12,(-.48,.74,.40),.14,'out'),(H-.11,(-.10,-.10,1.),.12,'out'),(L1-.05,(-.45,.78,.44),.16,'ez'),(K-.09,(-.08,.05,1.),.05,'in'),(K-.04,(-.46,-.88,.10),.05,'lin'),(K+.04,(-.52,-.80,.30),.3,'out')]
    wl=lambda t: ease(t,L0-.12,L0+.06)*(1-ease(t,L1-.08,L1+.05)); th=lambda t: math.radians(lerp(84,480,min(1.,max(0.,(t-L0+.10)/(L1-L0+.10)))**1.15)); cone=lambda t: np.array([.80*math.cos(th(t)),.80*math.sin(th(t)),.62])
    U=lambda t: slerp(dirs(t,UK),nv(cone(t)),wl(t)); Ax=arme_m(c,Ps,KH,U,None,dict(R=(-.8,.4,-.5)),dec=lambda t: wl(t)*np.array([.11*math.cos(th(t)),.13*math.sin(th(t)),.03]))
    pieds(c,Ps,dict(R=appuis([(0,-.27,.24),(H-.06,-.26,.20)]),L=appuis([(0,.23,-.16),(K-.03,.22,-.66,.13)]),))
    vent=lambda t,q_: np.array([12*math.sin(t*9+q_[2]*3)*(1-ease(t,H,H+.1)),(34*(1-ease(t,H-.05,H+.1))+58*ease(t,K-.02,K+.06)+6*math.sin(t*7)),4+26*ease(t,H,H+.2)*(1-.5*ease(t,K,K+.1))+7*math.sin(t*8+q_[0]*4)]); Ws=anime(c,Ps,vent,cand=False,etoffe=1.5)
    P.face(c,regard(dict(mouth='teeth',mo=.45,mw=.24,openL=.86,openR=.86,lid=.28,feu=.5),((H-.10,dict(mouth='open',mo=.9,mw=.28,openL=1.08,openR=1.08,lid=.10,feu=1.)),(.98,dict(mouth='line',mw=.18,sm=.7,mo=.3,openL=.98,openR=.98,lid=.22)),(L1-.04,dict(mouth='teeth',mo=.5,mw=.24,openL=.80,openR=.80,lid=.36,ba=20)),(K-.07,dict(mouth='open',mo=1.,mw=.31,openL=1.10,openR=1.10,lid=.08,ba=19)))))
    Mb=np.array([m@T(0,0,-.07) for m in matrices_arme(Ws,Ax,(1,0,0),off=OFP,auto=False)]); bl.A.mats(c.ex['boug'],Mb); S_=Suivi(Mb); tip=np.array([(m@np.array([0,0,.42,1]))[:3] for m in Mb]); bout=lambda t: S_.pt(t,(0,0,.46)); vt=np.gradient(tip,axis=0)*FPS; vt=fx.spring(np.clip(vt,-9,9),4,.5)
    def taille(t): return (.34+.06*math.sin(t*27)) if t<H-.08 else lerp(.34,1.,elast(t,H-.08,H+.10))+.85*ease(t,L1-.10,K-.10)*(1-ease(t,K-.03,K+.05))+.35*math.exp(-max(0,t-K)/.12)*(t>=K)-.12*ease(t,K+.1,K+.4)
    fx.flamme_heros('gfl',n,1.02,.20,c.ex['boug'],T(0,0,.385),size=[taille(t) for t in P.t],vel=[np.linalg.inv(m)[:3,:3]@v for m,v in zip(Mb,vt)])
    # caméra : en bas ; elle recule quand ça s'enflamme, tourne avec la flamme, se rapproche… et encaisse
    hd=P.pts(Ws,'head',(0,-.1,.2),3.); h_=lambda dz,dy=0.: (lambda t: hd(t)+np.array([0,dy,dz]))
    P.camk([(0,(1.10,-2.45,.60),h_(-.12),45,-10),(H-.07,(.80,-2.15,.56),h_(-.08),43,-7,'lin'),(H+.20,(.62,-3.75,.42),(0,0,1.70),62,5,'out'),(L1-.03,(-.98,-3.40,.46),(0,0,1.62),61,-6,'ez'),(K-.08,(-.42,-2.55,.70),h_(.02),50,-9,'ez'),(K+.10,(.34,-3.25,1.02),h_(-.10),58,6,'out'),(P.dur,(.46,-3.95,1.10),h_(-.12),61,-3,'lin')],foc=lambda t: hd(t),fs=lambda t: lerp(2.8,8.,ease(t,K-.05,K+.05)),secousses=[(H,3.4,.5),(K,5.4,.75)],hand=.45,trem=.16)
    cams=[M_[:3,3] for M_ in P.camM]; face=[(fx.degage(cams[i],hd(P.t[i])+np.array([0,0,.06]),.42,.86,near=.45),fx.degage(cams[i],hd(P.t[i])-np.array([0,0,.42]),.38,.80,near=.45)) for i in range(n)]; libre=lambda i: (lambda p,f=face[min(n-1,i)]: f[0](p)*f[1](p)); cache=lambda i,q_: float(libre(i)(np.asarray(q_,float)[None])[0])
    # la tornade du Souffleur, avant
    G0=[]
    for i,t in enumerate(P.t):
        if t>H+.10: G0.append(None); continue
        mk=fx.degage(cams[i],hd(t)-[0,0,.15],.62,1.3); w=2*math.pi*1.9*t; k=1-ease(t,H-.03,H+.10); al=lambda u,k=k: float(ss(0,.12,u)*(1-ss(.8,1,u))*k); ax=[(0,-.2,-.2),(.1,.3,1.2),(.2,1.4,2.8),(1.2,3.8,5.5)]
        G0.append(join([fx.vortex(ax,[1.6,1.7,2.1,3.],2.2,7,.62,'soufR',120,w,al,seed=5,mask=mk),fx.vortex(ax,[2.5,2.5,2.9,4.],1.8,6,.85,'soufD',120,w*.8+1,al,seed=6,mask=mk)]))
    fx.par_image('souf',G0)
    # le vent a pris feu : larges coups de pinceau qui tournent avec la flamme, puis se font avaler par elle
    G1=[]; tour=lambda t: 2*math.pi*1.9*(t-H)
    for i,t in enumerate(P.t):
        if t<H-.03 or t>K: G1.append(None); continue
        k=t-H+.03; g=eout(k,0,.42,2)*1.2; ser=ease(t,L1-.06,K-.03); r=(.22+.78*back(k,0,.36,1.3))*(1-.84*ser); mk=libre(i); mk2=fx.degage(cams[i],tip[i],.22,.6); m_=lambda p,mk=mk,mk2=mk2: mk(p)*mk2(p); al=lambda u,g=g,s=ser: float(ss(0,.10,u)*(1-ss(g-.2,g,u))*(1-ss(.86,1,u))*(1-s**3)); c0=np.array([0,.1,1.25])*(1-ser)+tip[i]*ser; ax=[c0+[0,-.1,-1.35*(1-.7*ser)],c0+[0,.05,0],c0+[.1,.6,1.7*(1-.7*ser)],c0+[.4,2.4,4.6*(1-.7*ser)]]
        G1.append(join([fx.vortex(ax,[1.95*r,1.75*r,2.2*r,3.4*r],1.4,4,.85,'feuR',150,tour(t),al,.62,seed=1,mask=m_),fx.vortex(ax,[2.7*r,2.5*r,3.0*r,4.6*r],1.2,4,1.10,'feuR2',150,.6+.8*tour(t),al,.58,seed=2,mask=m_)]+([fx.onde(.3+7.5*eout(k,0,.5,2),.02,.85*(1-k/.55),'feuR2',(0,0,0),a=(1-k/.55)**.7)] if 0<k<.53 else [])))
    fx.par_image('vort',G1)
    def anneau_(r_,b): a=math.radians(r_.uniform(-12,192)); R=r_.uniform(1.4,2.3); return (R*math.cos(a),R*math.sin(a)+.25,r_.uniform(.05,2.3))
    feu_bouffees(40,anneau_,lambda r_,q_,b: (-q_[1]*2.6,abs(q_[0])*1.2,r_.uniform(.8,2.8)),n,seed=11,size=(.09,.18),grow=3.0,life=(.28,.50),t0=H,t1=L1,mat='feubn',cache=cache)
    sillage(P,S_,.55,1.26,'sil',.26,'sillF',2.8,8.5,k=.80)
    # le lancer : un tunnel de feu qui part de la mèche et nous passe autour
    KA=min(n-1,int(round(K*FPS))); vise=lambda i: np.asarray(cams[min(n-1,max(KA,i))],float)
    def jet(r_,q_,b):
        i=min(n-1,int(round(b*FPS))); d=nv(vise(i)-q_); x=nv(np.cross(d,[0,0,1.])); y=np.cross(x,d); a=r_.uniform(0,2*math.pi); o=math.tan(math.radians(r_.uniform(17,40))); return tuple((d+x*o*math.cos(a)+y*o*math.sin(a))*r_.uniform(6.,9.5))
    feu_bouffees(84,lambda r_,b: tuple(bout(min(b,P.dur-.02))+np.array([r_.uniform(-.07,.07) for _ in range(3)])),jet,n,seed=12,size=(.055,.11),grow=5.,life=(.30,.52),t0=K-.01,t1=P.dur+.02,drag=.985,up=.3,mat='feubn',cache=cache)
    G2=[]
    for i,t in enumerate(P.t):
        k=t-K+.02
        if k<0: G2.append(None); continue
        a=bout(t); b_=cams[i]; d=b_-a; g=eout(k,0,.20,2)*1.15; w=-2*math.pi*2.4*k; mk=libre(i); al=lambda u,g=g: float(ss(0,.03,u)*(1-ss(g-.2,g,u))); ax=[a,a+d*.25,a+d*.55,a+d*.90,a+d*1.35]; e=1+.10*math.sin(t*31)
        G2.append(join([fx.vortex(ax,[.05*e,.50*e,.98*e,1.40*e,1.9*e],1.4,7,.40,'feuR',130,w,al,.72,seed=21,mask=mk),fx.vortex(ax,[.10*e,.75*e,1.40*e,2.0*e,2.7*e],1.1,6,.62,'feuR2',130,w*.8+1,al,.66,seed=22,mask=mk)]+([fx.onde(.3+6.5*eout(k,0,.5,2),.02,.8*(1-k/.55),'feuR2',(0,-.4,0),a=(1-k/.55)**.7,seed=3)] if 0<k<.53 else [])))
    fx.par_image('tunl',G2); fx.mat_time(('feuR','feuR2','soufR','soufD'),n)
    E=[coup(P,H,bout(H),1.15,(0,-.2,1.),1),coup(P,K,bout(K),1.7,(0,-1.,.25),2)]
    for j,(t0,y_) in enumerate(((H,0.),(K,-.4))): etincelles(P,t0,(0,y_,.04),90,(0,0,1),1.,(2,7),mat='goutte',r=.0045,seed=40+j,nom='go',long=.012); pierres(P,t0,(0,y_,.05),9,(1.6,4.6),.9,(.04,.10),seed=6+j)
    for j,t0 in enumerate(np.arange(L0,L1,.05)): etincelles(P,t0,bout(t0),16,tuple(-nv(bout(t0+.02)-bout(t0-.02))),.6,(1.5,5.),seed=60+j,nom='tr')
    fx.braises(340,lambda r_,t: (r_.uniform(-2.4,2.4),r_.uniform(-1.,3.4),r_.uniform(0,3.2)),lambda r_,q_,t: (-q_[1]*1.8+r_.uniform(-.5,.5),q_[0]*1.8,r_.uniform(.8,4.)),n,seed=3,size=(.004,.012),t0=H+.02)
    # lumières : bleues, puis le feu
    av=lambda t: 1-ease(t,H-.02,H+.10); ap=lambda t: ease(t,H-.03,H+.12); fl=lambda t,s: 1+.13*fx.noise1(t*13,s); la=lambda t: bout(t)+np.array([0,-.25,.30])
    contre(P,((lambda t: 95*av(t),'#7fa8ff',(-1.9,-1.8,2.3),.5),(lambda t: 120*av(t)+70,'#7fa8ff',(2.2,2.6,2.6),.5),(lambda t: 26*av(t),'#7fa8ff',(.7,-2.8,.6),.5),(lambda t: (10+62*ap(t)+46*ease(t,L1-.1,K-.1)*(1-ease(t,K,K+.08)))*fl(t,1),'#ffa040',la,.25),
        (lambda t: 150*ap(t)*fl(t,5),'#ff7a22',(-2.4,2.4,2.2),.6),(lambda t: 150*ap(t)*fl(t,6),'#ff8a2a',(2.8,3.0,3.2),.6),(lambda t: 52*ap(t)*fl(t,7)*(1-.4*ease(t,K,K+.1)),'#ffb35a',(.9,-2.6,.5),.5),(lambda t: 46*ease(t,K-.02,K+.04)*fl(t,8),'#ffb766',lambda t: hd(t)+np.array([.45,-1.6,.45]),.45),(110,'#6f95ff',(-2.8,3.4,3.6),.6)))
    finition(P,dict(exp=1.0,sat=1.24,bl=.06),chocs=E,encres=[(K,2,0)],traits=[(K-.02,K+.55,.34,dict(c=(.5,.42),r0=.36,n=90,col=(1.,.80,.50)))],rads=[(K+.02,K+.40,.05)])
    g_=P.gf; P.gf=lambda t: {**g_(t),**({'flash':((1.,.46,.12),.62*ein(t,P.dur-.15,P.dur,1.6))} if t>P.dur-.15 else {})}; return P
# ------------------------------------------------------------------ s43 : il avale la flamme… et s'envole comme un ballon
def s43(X):
    """le feu nous dépasse et s'engouffre dans sa bouche ; il la ferme, gonfle, rougeoie, tremble… et part en ballon crevé"""
    G,R=.47,.86; P=arene(X,pl=dict(rings=2),mp=lune_en((.0,-4.6,.62),(0,.2,2.2),60,3,.66,.24),mr=25); n=P.n; bpy.context.scene.cycles.transparent_max_bounces=32
    s,_=C2.souffleur_joues(P,1.,perche=False,joues=True,e=20.); bz=lambda a,b: dict(sR=a,oR=b,sL=a,oL=b)
    Ps=suite(s,n,[(0,pose(yaw=2,**bz(-58,40),eR=20,eL=20,tx=18,nx=-14)),(.05,pose(yaw=2,**bz(56,44),eR=74,eL=74,tx=-13,nx=-8),.14,'back'),(.24,pose(yaw=2,**bz(20,62),eR=60,eL=60,tx=9,nx=-9),.18,'ez'),(G-.02,pose(yaw=2,**bz(4,64),eR=26,eL=26,tx=-7,nx=2),.12,'back'),(R-.12,pose(yaw=2,**bz(6,80),eR=8,eL=8,tx=-10,nx=5),.10,'ez'),(R,pose(yaw=0,**bz(150,34),eR=16,eL=16,tx=-8,nx=-16),.12,'out')],seed=2)
    # vol : la bouche crache vers l'arrière, il file à l'opposé en tournant sur lui-même
    TK=np.array([0,.14,.30,.45,.68]); CF=smoothpts(np.array([[0,0,1.45],[-.66,-.55,2.05],[.64,-.35,2.75],[-.50,.20,3.75],[2.5,-.45,4.65]],float),240); uf=np.linspace(0,1,len(CF)); ku=np.linspace(0,1,len(TK))
    def cen(t):
        k=min(TK[-1],max(0.,t-R)); q=min(len(TK)-2,int(np.searchsorted(TK,k,'right'))-1); a=(k-TK[q])/(TK[q+1]-TK[q]); a=lerp(a,a*a*(3-2*a),.9) if q<len(TK)-2 else a**1.35; u=ku[q]+a*(ku[q+1]-ku[q]); return np.array([np.interp(u,uf,CF[:,c]) for c in range(3)])
    gon=lambda t: ease(t,G-.02,G+.22)*(1-ease(t,R,R+.12)); trm=lambda t: gon(t)*(.35+.65*ease(t,G+.10,R))
    for i,p in enumerate(Ps):
        t=P.t[i]; k=max(0.,t-R); g=gon(t); p['x']=.016*trm(t)*math.sin(t*150); p['tz']+=3.*trm(t)*math.sin(t*131+1); p['sx']=1+.46*g*(1+.03*math.sin(t*75))-.16*math.exp(-((t-R-.05)/.05)**2); p['sz']=1-.07*g+.16*math.exp(-((t-R-.05)/.05)**2)
        if k>0:
            v=cen(t+.012)-cen(t-.004 if t-.004>R else R); v=v/max(1e-6,np.linalg.norm(v)); f=nv(np.array([0,-1.,0])*(1-ease(t,R,R+.07))+(np.array([0,-1.05,0])-v)*ease(t,R,R+.07)); p['yaw']=math.degrees(math.atan2(f[0],-f[1])); p['pitch']=-math.degrees(math.asin(max(-1,min(1,f[2])))); p['roll']=float(np.interp(k,(0,.09,.16,.25,.32,.66),(0,-30,-34,24,36,385))); q=cen(t); M_=RZ(p['yaw'])@RX(p['pitch'])@RY(p['roll']); o=q-M_[:3,:3]@np.array([0,0,1.45]); p['x'],p['y'],p['z']=o
        jo=(.62*(1-ease(t,.0,.10))+.55*ease(t,.26,G)*(1-ease(t,G-.02,G)))+1.34*g+(.42+.30*abs(math.sin(t*64)))*ease(t,R,R+.04)*(1-.6*ease(t,R+.2,P.dur)); hop=.10*math.sin(math.pi*min(1,max(0,(t-G)/.20)))+.035*trm(t)*abs(math.sin(t*60)); kh=max(0.,t-R+.02)
        p['j']={**{'joue'+d: S(max(.1,jo*(1+.035*math.sin(t*90)*g))) for d in 'RL'},'hat':T(0,0,hop+(1.4*kh if k>0 else 0.))@RX(-240*kh if k>0 else 4*trm(t)*math.sin(t*66))}
    Ws=anime(s,Ps); tete=P.pts(Ws,'head',(0,-.2,.20),5.); bou=lambda t: (Ws[min(n-1,int(round(t*FPS)))]['head']@np.array([0,-.22,.135,1]))[:3]
    P.face(s,visage(dict(YS,mouth='o',mo=.9,mw=.18,ba=13,brow=-.04,openL=.62,openR=.62,irisc='#3f7ff0',iris2='#e6f6ff'),None,(),((.05,dict(openL=1.22,openR=1.22,shock=.80,ba=-16,brow=.22,irisc='#8fb6e6',iris2='#eaf6ff',mouth='wavy',mw=.18)),(.25,dict(openL=1.10,openR=1.10,mouth='o',mo=1.25,mw=.27,shock=.6)),(G-.01,dict(openL=1.25,openR=1.25,shock=.86,mouth='line',mw=.07,sm=-.5,mo=.2)),(R-.14,dict(openL=.0,openR=.0,shock=.3,ba=-18,mouth='wavy',mw=.09)),(R-.01,dict(openL=1.25,openR=1.25,shock=.86,mouth='o',mo=1.1,mw=.22)))))
    # les joues rougeoient de l'intérieur
    m=mats._made.get('porc'); b_=m.node_tree.nodes.get('Principled BSDF') if m else None; br=lambda t: gon(t)*(.75+.25*math.sin(t*47)+.35*ease(t,R-.14,R))
    if b_: b_.inputs['Emission Color'].default_value=(*hx('#ff6a1c'),1.); bl.A.curve(m.node_tree,'nodes["Principled BSDF"].inputs["Emission Strength"].default_value',[1.15*br(t) for t in P.t],1,typ='NODETREE')
    suiv=lambda t: np.array([0,0,1.80])*(1-ease(t,R,R+.10))+(cen(t)*np.array([.62,.55,.80])+np.array([0,.1,.18]))*ease(t,R,R+.10)
    P.camk([(0,(.30,-3.50,.98),(0,0,1.72),52,-6),(G-.04,(.16,-2.95,1.02),(0,0,1.76),50,2,'lin'),(G+.08,(.05,-1.95,1.42),lambda t: tete(min(t,R))+[0,0,.06],45,-4,'out'),(R-.02,(-.02,-1.72,1.46),lambda t: tete(min(t,R))+[0,0,.07],43,3,'lin'),(R+.14,(-.10,-4.55,.62),suiv,60,8,'out'),(P.dur,(-.25,-4.95,.56),suiv,62,-6,'lin')],foc=lambda t: tete(t) if t<R else cen(t),fs=3.4,secousses=[(.30,1.3,.3),(G,1.6,.25),(R,3.4,.6)],hand=.4,trem=.10)
    # la spirale de feu passe la caméra et finit dans sa bouche
    V=[]
    for i,t in enumerate(P.t):
        if t>G+.03: V.append(None); continue
        g=eout(t,-.14,.16,2)*1.15; q=1.12*ein(t,.24,G+.01,1.5); w=2*math.pi*2.3*t; cp=P.camM[i][:3,3]; b=bou(t); mk=fx.degage(cp,tete(t)+np.array([0,0,.04]),.30,.72,1.0); al=lambda u,g=g,q=q: float(ss(q-.06,q+.10,u)*(1-ss(g-.16,g,u))); ax=[b+np.array([-.9,-6.2,-.5]),b+np.array([-.6,-3.6,-.35]),b+np.array([-.2,-1.9,-.12]),b+np.array([0,-.75,0]),b]
        V.append(join([fx.vortex(ax,[1.55,1.45,1.20,.62,.03],2.3,7,.50,'feuR',130,-w,al,.75,seed=1,mask=mk),fx.vortex(ax,[2.2,2.0,1.65,.85,.05],1.8,6,.72,'feuR2',130,-w*.8+.5,al,.70,seed=2,mask=mk)]))
    fx.par_image('vort',V); fx.mat_time(('feuR','feuR2'),n)
    def loin(r_,y0,y1): a=r_.uniform(0,2*math.pi); y=r_.uniform(y0,y1); R_=r_.uniform(.62,1.05)*(-y/2.6); return (.15+R_*math.cos(a),y,1.15+.95*R_*math.sin(a))
    vers=lambda l: (lambda r_,q_,b_: tuple((bou(min(G,b_+l))-q_)/l*1.02))
    feu_bouffees(13,lambda r_,b_: loin(r_,-2.8,-1.2),vers(.26),n,seed=31,size=(.16,.26),grow=.28,life=(.25,.27),t0=0,t1=.03,drag=1.,up=0.,mat='feubn'); feu_bouffees(15,lambda r_,b_: loin(r_,-3.3,-2.7),vers(.25),n,seed=32,size=(.14,.24),grow=.24,life=(.24,.26),t0=.03,t1=.17,drag=1.,up=0.,mat='feubn')
    fx.braises(170,lambda r_,t: (r_.uniform(-1.4,1.4),r_.uniform(-3.,.4),r_.uniform(.5,2.9)),lambda r_,q_,t: tuple((bou(min(G,max(0,t)))-q_)*r_.uniform(1.6,3.4)),n,seed=3,size=(.004,.012),life=(.2,.45),t0=-.1); etincelles(P,G,bou(G)+np.array([0,-.06,0]),16,(0,-.6,1.),1.,(1.5,4.5),seed=4)
    # petites fumées sous le chapeau, puis la traînée
    M('fumD',fumee_lune,creux='#8b7894',milieu='#d6b9b4',bord='#fff2de',k=.95); M('fumE',fumee_lune,creux='#7a86b8',milieu='#b8c0e0',bord='#ffffff',k=.92)
    for d in (-1,1): bouffees(6,lambda r_,b,d=d: (Ws[min(n-1,int(b*FPS))]['head']@np.array([d*.24,.02,.33,1]))[:3],lambda r_,q_,b,d=d: (d*r_.uniform(1.2,2.),r_.uniform(-.2,.2),r_.uniform(.5,1.1)),n,mat='fumE',seed=20+d,size=(.03,.055),grow=2.2,life=(.20,.32),t0=G+.10,t1=R-.02,op=1.,up=.5)
    r=random.Random(4); N=88; TT=np.linspace(R,P.dur-.01,400); W_=np.array([bou(t) if t<R+.01 else (Ws[min(n-1,int(round(t*FPS)))]['head']@np.array([0,-.30,.12,1]))[:3] for t in TT]); W_=np.stack([np.interp(TT,P.t,[(w['head']@np.array([0,-.30,.12,1]))[c] for w in Ws]) for c in range(3)],1); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(W_,axis=0),axis=1))])
    for k in range(N):
        b=float(np.interp(L[-1]*(k+r.random())/N,L,TT)); i=min(n-1,int(round(b*FPS))); fc=nv(cen(max(R,b-.02))-cen(b+.02)+np.array([0,.012,0]))+np.array([0,.55,0]); q=np.array([np.interp(b,TT,W_[:,j]) for j in range(3)])+np.array([r.uniform(-1,1) for _ in range(3)])*.05+np.array([0,.10,0]); s0=r.choice((.05,.07,.09,.12,.15)); m_='fumD' if k<N*.30 else 'fumE'; g=bouffee_m(k%5); g.mats=[m_]; o=bl.obj('tr%d'%k,bl.mesh('tr_%s%d'%(m_,k%5),g)); o.visible_shadow=False; dq=fc*r.uniform(1.6,3.4)+np.array([r.uniform(-1,1) for _ in range(3)])*.45; ro=RZ(r.uniform(0,360))@RX(r.uniform(0,360)); l=r.uniform(.30,.62)
        bl.A.mats(o,[T(*(q+dq*.16*(1-math.exp(-max(0,t-b)/.16))+np.array([0,0,.10])*max(0,t-b)))@ro@S(max(1e-3,s0*(.35+.65*ease(t,b,b+.07))*(1+.8*min(1,max(0,t-b)/.4))*(1-ease(t,b+l*.55,b+l)))) for t in P.t]); bl.A.hide(o,[1. if b+.01<=t<b+l else 0. for t in P.t])
    E=[(R,bou(R),.8)]; anneau(P,R,bou(R)+np.array([0,-.10,0]),1.5,.26,'feuR2',seed=9,a=.8); etincelles(P,R,bou(R)+np.array([0,-.10,0]),70,(0,-1,.1),.8,(2.,8.),seed=8); etincelles(P,R,(0,0,.04),60,(0,0,1),1.,(1.5,5),mat='goutte',r=.0045,seed=5,nom='go',long=.012)
    fe=lambda t: ease(t,.0,.20)*(1-ease(t,G-.10,G+.04)); contre(P,((lambda t: 250*fe(t),'#ff9a45',(-1.6,-2.0,2.2),.5),(lambda t: 190*fe(t),'#ff8a2a',(1.8,-1.4,1.6),.5),(lambda t: 58*fe(t),'#ffb25c',(.1,-2.3,1.35),.4),(lambda t: 48*(1-.4*fe(t)),'#b9ccff',(-1.5,-3.0,2.9),.35),(230,'#7f9ef0',(-2.4,3.0,3.8),.5),(230,'#8fb0ff',(2.6,2.8,3.6),.5),
        (lambda t: 26*br(t),'#ff8a3c',lambda t: bou(min(t,R))+np.array([0,-.75,-.25]),.25),(lambda t: 270*ease(t,R,R+.06),'#e6ecff',lambda t: cen(t)+np.array([-.9,-2.0,.5]),.4),(lambda t: 120*ease(t,R,R+.06)*(1-.5*ease(t,R+.2,P.dur)),'#ff9a4a',lambda t: cen(t)+np.array([1.3,-.6,-.7]),.4)))
    finition(P,dict(exp=1.10),chocs=E,traits=[(R,R+.13,.30,dict(c=(.5,.45),r0=.36,n=80))])
    g_=P.gf; P.gf=lambda t: {**g_(t),**({'flash':((1.,.46,.12),.30*(1-t/.10))} if t<.10 else {})}; return P

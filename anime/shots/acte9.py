"""Partie 4, la fin : « J'ai raté quoi ? », la lune soufflée, zéro anneau, le dixième."""
from combat6 import *
from combat5 import suie_deux,FIGE as FIGE_S,main_deux
from acte3 import decire
from acte2 import murs,froid,vitres
from vent import jet_brume
import maman as MA
from maman import creer_maman,masque
# ------------------------------------------------------------------ o34 : la cire tombe ; Suie finit son saut
def suie_seule(P,Ps,angle=None,**k): return anime_suie(P,k.pop('c'),Ps,angle,**k)
def o34(X):
    t0=X.w('u12'); tj=X.w('u12',"J'ai"); te=X.w('u12',end=True); D_=X.dur; tc=max(.02,t0-.44); tl=t0+.36; P=abri(X,(5.,150,60),36,(.4,-3.4,ZG+.6)); n=P.n; x0,y0=.50,-1.60; fl=[max(1e-3,1.05*back(t,t0-.20,t0+.02,2.6)+.8*max(0,1-abs(t-t0)/.14)) for t in P.t]; s=suie_deux(P,taille=.38,e=24.,size=(fl,fl)); fx.lumiere(s.ex['lum'],[24*min(1.5,f) for f in fl]); q=lambda **k: pose(**{**dict(x=x0,y=y0,yaw=-4),**k})
    Ps=suite(s,n,[(0,q(tx=-8,nx=-4,nz=8,ny=-4,**FIGE_S)),(t0-.10,q(tx=6,nx=2,hz=-.10,**{**FIGE_S,'gL':22,'kL':44}),.09,'in'),(t0-.01,q(tx=-8,nx=-12,nz=6,sR=168,oR=24,eR=6,sL=150,oL=40,eL=10,gR=62,kR=96,gL=-24,kL=70),.10,'out'),(tl,q(tx=16,nx=-8,hz=-.12,sR=150,oR=40,eR=20,sL=-20,oL=50,eL=40,gR=30,kR=56,gL=26,kL=52),.08,'in'),(tl+.20,q(tx=-2,nx=-4,nz=-6,sR=140,oR=26,eR=20,sL=-24,oL=44,eL=86),.2,'back'),(tj-.24,q(yaw=-14,tx=2,nz=38,nx=-6,sR=120,oR=26,eR=40,sL=14,oL=30,eL=50),.16,'ez'),(tj-.02,q(yaw=4,tx=2,nz=-30,nx=-8,ny=6,sR=40,oR=52,eR=96,sL=40,oL=52,eL=96),.18,'back'),(tj+.30,q(yaw=0,tx=0,nz=2,nx=-6,ny=-10,hz=.02,sR=34,oR=60,eR=104,sL=34,oL=60,eL=104),.2,'back')],seed=6,vie=.7)
    v0=min(1.,(tl-t0+.02)); 
    for i,(p,t) in enumerate(zip(Ps,P.t)):
        u=(t-t0+.02)/max(.1,tl-t0+.02); p['z']=ZG+(.50*4*u*(1-u) if 0<u<1 else 0.); k=ease(t,t0-.35,t0-.10)
        if t<t0-.12: p.update({a:b for a,b in {**q(tx=-8,nx=-4,nz=8,ny=-4,**FIGE_S)}.items() if a not in('z',)}); p['roll']=1.6*math.sin(t*60)*k
    Vs=anime_suie(P,s,Ps,lambda t: 900*max(0.,t-t0+.05)*(1-ease(t,tl+.1,tl+.5))+ (900*(tl+.3-t0) if t>tl+.5 else 0)*0,souple=1.); decire(P,s,tc,.34); [bl.A.prop(o,'wax',[1.12*(1-ease(t,tc,tc+.34)) for t in P.t]) for o in s.ob.values()]
    M('cireE','#f2e4c4',rough=.35,coat=.3,wax=False); [pierres(P,tc+.05+.10*k,(x0,y0,ZG+.45+.45*k),16,(1.,3.6),.95,(.025,.075),seed=5+k,rayon=.22,mat='cireE',nom='ec%d'%k) for k in range(3)]
    P.face(s,dit(X,'u12',dict(mouth='open',mo=.5,mw=.20,openL=1.,openR=1.,ba=12),(tj-.30,),((t0-.05,dict(ba=12,brow=.02)),(tl+.10,dict(mouth='smile',sm=1.,mw=.26,ba=10)),(tj-.30,dict(gx=-.7,mouth='smile',sm=.5,ba=0)),(tj-.10,dict(gx=.7,mouth='line',mw=.10,brow=.08)),(tj,dict(gx=0.,ba=-10,brow=.12,openL=1.15,openR=1.15)),(te+.05,dict(mouth='wavy',mw=.14))))) 
    hs=P.pts(Vs,'head',(0,0,.2),2.6); P.camk([(0,(.02,-3.9,ZG+.42),(x0+.02,y0,ZG+1.10),50,4),(t0-.06,(.10,-3.8,ZG+.44),(x0+.02,y0,ZG+1.12),50,1,'lin'),(t0+.16,(.24,-4.4,ZG+.36),lambda t: hs(t)+[0,0,.22],55,-4,'back'),(tl+.20,(.40,-3.75,ZG+.80),lambda t: hs(t)+[0,0,.16],48,1,'ez'),(D_,(.56,-3.35,ZG+1.10),lambda t: hs(t)+[0,0,.12],45,-2,'ez')],foc=lambda t: hs(t)+[0,-.24,0],fs=4.,hand=.5,secousses=((tl,.9,.3),))
    froid(P,((40,'#ffcf9c',(-.7,-3.4,ZG+2.2),.45),(200,'#a8c0ff',(2.6,-2.8,ZG+3.4),.7),(140,'#a8c0ff',(-2.4,-1.4,ZG+3.2),.6),(lambda t: 160*ease(t,.0,.5),'#ff9a48',(1.8,1.6,ZG+.6),1.2))); finition(P); return P
# ------------------------------------------------------------------ o35 : « Neuf Souffleurs sur la lune. »
def petite_lune(R=6.2,seed=3):
    """un petit astre tout rond, avec de vrais cratères"""
    n,m=300,420; th=np.linspace(0,math.pi,n); ph=np.linspace(0,2*math.pi,m+1); Th,Ph=np.meshgrid(th,ph,indexing='ij'); D=np.stack([np.sin(Th)*np.cos(Ph),np.sin(Th)*np.sin(Ph),np.cos(Th)],-1); r=np.random.default_rng(seed); h=np.zeros(Th.shape); C=np.ones(Th.shape)
    for k in range(64):
        c=r.normal(0,1,3); c/=np.linalg.norm(c); a=r.uniform(.05,.15) if k<44 else r.uniform(.17,.30); d=np.arccos(np.clip(D@c,-1,1))/a; h+=-.052*a/.15*np.clip(1-d**2,0,1)+.034*a/.15*np.exp(-((d-1.)/.16)**2); C*=1-.26*np.clip(1-d**3,0,1)
    for k in range(190):
        c=r.normal(0,1,3); c[2]=abs(c[2]); c/=np.linalg.norm(c); a=r.uniform(.016,.042); d=np.arccos(np.clip(D@c,-1,1))/a; h+=-.0062*a/.03*np.clip(1-d**2,0,1)+.0042*a/.03*np.exp(-((d-1.)/.25)**2); C*=1-.14*np.clip(1-d**3,0,1)
    for k in range(11):
        c=r.normal(0,1,3); c/=np.linalg.norm(c); a=r.uniform(.30,.62); w=np.arccos(np.clip(D@c,-1,1))/a+.13*np.sin(Ph*7+k)*np.sin(Th*9+k*2)+.07*np.sin(Ph*17+k*3)*np.sin(Th*21); C*=1-.24*np.clip((1.05-w)/.22,0,1)
    V=D*(R*(1+h))[...,None]; i=np.arange(n*(m+1)).reshape(n,m+1); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); C=np.repeat(C.reshape(-1,1),3,1)
    return Mesh(V.reshape(-1,3),np.zeros((n*(m+1),3)),np.zeros((n*(m+1),2)),np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]),'luneP',c=C).smooth()
def neuf_sur_lune(P,C0,R,D,sz=1.,poing=True):
    """les neuf, sur le petit astre : trois plantés la tête en bas, les autres furieux ; tout rebondit au ralenti"""
    A=groupe9(D,[pose(tx=6,nx=-4,sR=166,oR=14,eR=30,sL=20,oL=30,eL=80),pose(tx=4,nx=-6,sR=30,oR=40,eR=90,sL=160,oL=20,eL=30),pose(tx=10,nx=6,sR=60,oR=60,eR=110,sL=60,oL=60,eL=110)],'lunA',mouth='wavy',mw=.18,openL=1.1,openR=1.1,ba=18,brow=-.03); B=groupe9(D,[pose(sR=20,oR=60,eR=20,sL=20,oL=60,eL=20,gR=40,kR=60,gL=-20,kL=40),pose(sR=20,oR=70,eR=10,sL=20,oL=70,eL=10,gR=-30,kR=50,gL=50,kL=70),pose(sR=20,oR=60,eR=20,sL=20,oL=60,eL=20,gR=20,kR=20,gL=20,kL=80)],'lunB',mouth='o'); O=[]
    for k,(a,b,pl) in enumerate(((3,21,0),(-31,9,0),(19,5,1),(-22,27,1),(37,10,0),(-13,7,0),(30,24,1),(16,33,0),(-46,15,0))):
        th,ph=math.radians(a),math.radians(b); nrm=np.array([math.sin(th)*math.cos(ph),-math.sin(ph),math.cos(th)*math.cos(ph)]); x=np.cross([0,1.,0],nrm); x/=np.linalg.norm(x); y=np.cross(nrm,x); R0=np.eye(4); R0[:3,0],R0[:3,1],R0[:3,2]=x,y,nrm; o=bl.obj('lu9_%d'%k,(B if pl else A)[k]); Ms=[]
        for t in P.t: b_=.30*abs(math.sin(t*2.1+k*1.3))*(0 if pl else 1); Ms.append(T(*(np.asarray(C0,float)+nrm*(R*.995+b_*sz)))@R0@RZ(-a*.4+8*math.sin(t*3+k))@((T(0,0,{2:2.24,3:1.30,6:2.16}.get(k,2.05)*sz)@RX(180+7*math.sin(t*9+k))) if pl else RX(4*math.sin(t*6+k)))@S(sz))
        bl.A.mats(o,Ms); O.append(o)
    return O
def petite_ville(P,C,R=5.,tour=11.,incl=(10,-13),nm=64):
    """vue de la lune, la ville entière : une petite planète ronde hérissée de maisons, la grande bougie plantée au sommet"""
    from decor import maisons
    from monde import grande_bougie
    M('planeteV','#4f7a4e',rough=.95,wax=False,vary=.16); M('mousseV','#2f6b45',rough=1.,wax=False,vary=.14); M('paveV','#8a7f92',rough=.9,wax=False,vary=.10); D=P.D; maisons(D,1.); e=bl.obj('planete',None); bl.A.mats(e,[T(*C)@RX(incl[0])@RY(incl[1])@RZ(tour*t+20) for t in P.t]); r=random.Random(4)
    bl.obj('planS',bl.mesh('planS',sphere(R,96,'planeteV')),e); g=math.pi*(3-math.sqrt(5)); k=.158*R/5.*1.15; pl_=[]
    for i in range(nm):
        z=1-2*(i+.75)/(nm+.5); a=g*i; s=math.sqrt(max(0,1-z*z)); nrm=np.array([s*math.cos(a),s*math.sin(a),z])
        if z>.90: continue
        x=np.cross([.3,.2,1.],nrm); x/=np.linalg.norm(x); y=np.cross(nrm,x); R0=np.eye(4); R0[:3,0],R0[:3,1],R0[:3,2]=x,y,nrm; Mm=T(*(nrm*R*.975))@R0@RZ(90*r.randrange(4)+r.uniform(-14,14))@S(k*r.uniform(.88,1.18)); pl_.append(nrm); bl.obj('pmai%d'%i,D.hm[i%8],e,Mm); m,inf,fl=D.hs[i%8]
    M('lampeV','#ffcf86',emi='#ffb454',emi_k=9.,wax=False)
    for i in range(150):                                   # les réverbères : des points de lumière au ras du sol, le long des rues
        v=np.array([r.gauss(0,1) for _ in range(3)]); v/=np.linalg.norm(v)
        if min(np.linalg.norm(v-q) for q in pl_)<.20 or v[2]>.93: continue
        bl.obj('prv%d'%i,bl.mesh('lampeV',sphere(1.,12,'lampeV')),e,T(*(v*R*1.012))@S(.034*R/5*r.uniform(.8,1.4)))
    for i in range(130): z=r.uniform(-1,1); a=r.uniform(0,6.283); s=math.sqrt(1-z*z); bl.obj('pmo%d'%i,bl.mesh('mousseV',sphere(1.,14,'mousseV')),e,T(*(np.array([s*math.cos(a),s*math.sin(a),z])*R*.97))@S(.40*R/5*r.uniform(.55,1.35)))
    bl.obj('ppav',bl.mesh('ppav',cyl(R*.40,.10*R/5,.03,48,'paveV')),e,T(0,0,R*.945)); kb=.088*R/5; bl.obj('pgb',bl.mesh('gbougie',grande_bougie()),e,T(0,0,R*.97)@S(kb)); fx.flamme_heros('pgf',P.n,1.35*R/5,.31*R/5,e,T(0,0,R*.97+45.2*kb),seed=2,speed=.6,size=[1.]*P.n); l=bl.light('POINT','pgl',170.*(R/5)**2,hx('#ffb050'),T(0,-.4,R*.97+47.*kb),shadow_soft_size=.3); l.parent=e; return e
def o35(X):
    D_=X.dur; P=vide_(X,'noir'); n=P.n; P.transp=24; M('luneP','#efe6cf',rough=.95,emi='#cfc6ae',emi_k=.22,wax=False,vary=.05); C0=np.array([0,0,-6.2]); R=6.2; o=bl.obj('luneP',bl.mesh('luneP',petite_lune(R)),M=T(*C0)); neuf_sur_lune(P,C0,R,P.D); s=lambda t: -4+9*t/D_
    petite_ville(P,(4.0,29.,2.3),5.0)
    P.camk([(0,lambda t: (1.3+s(t)*.10,-11.5,2.7),lambda t: (.15,0,.50),46,-7),(D_,lambda t: (-.6+s(t)*.10,-15.0,2.3),lambda t: (.0,0,-.35),47,4,'ez')],foc=(0,-1.2,1.5),fs=9.,hand=.35); bl.light('SUN','soleil_l',3.6,hx('#fff0d6'),bl.look((-10,-5.5,5.6),(0,0,0)),angle=.03); froid(P,((900,'#7f9cf0',(7,3.,4.),2.),(140,'#ffb868',(-3.,-7.,2.),1.))); finition(P); return P
# ------------------------------------------------------------------ o36 : « Et plus personne pour les regonfler. »
DEUX=((-.43,12.0),(.53,12.05)); DEUX0=((-.36,12.0),(.46,12.05))
def fete(X,pre='nuit',fl=True,vie=1.6,nx=5,ny=8):
    """la ville en fête derrière eux (la caméra est au nord, elle regarde vers la place)"""
    P=nuit(X,pre,0,seed=5,pl=dict(rings=2,stand=False,sign=False)); P.transp=36; D=P.D; foule(D,0,None); feux_ville(P,k=1.4); r=random.Random(3); L=[]
    for x,y,_,s_,k in allee(12,nx=nx,ny=ny,dx=1.0,dy=1.04,trou=.0,y0=1.9): L.append((x,y,180+r.uniform(-24,24),s_,k))
    H=foule_env(P,L,crieurs(D) if vie>1 else muets(D),env0=False,te=lambda i: 99.,seed=6,nom='al',vie=vie); [bl.obj('halp%d'%i,D.fm,M=T(l[0],l[1],2.05)@S(1.6)) for i,l in enumerate(L)]; froid(P,((420 if vie>1 else 240,'#ffac5a',(0,6.5,4.6),1.6),(260 if vie>1 else 150,'#ff9a48',(-4.5,3.,4.),1.6),(260 if vie>1 else 150,'#ffb868',(4.5,3.,4.),1.6))); return P,H
def o36(X):
    te=X.w('g10','Et'); tr=X.w('g10','regonfler'); D_=X.dur; P,H=fete(X); n=P.n; c=plume_un(P,taille=.38,e=18.); (xp,yp),(xs,ys)=DEUX; q=lambda **k: pose(**{**dict(x=xp,y=yp,yaw=172),**k}); Ps=suite(c,n,[(0,q(tx=-6,nx=-20,sR=122,oR=20,eR=70,sL=20,oL=20,eL=50)),(te+.10,q(tx=0,nx=-6,nz=-14,ny=5,sR=-12,oR=2,eR=26,sL=20,oL=24,eL=60),.25,'back'),(tr,q(tx=4,nx=-4,nz=10,ny=-6,hz=-.02,sR=-14,oR=2,eR=26,sL=44,oL=44,eL=100),.22,'back')],seed=3,vie=1.); Ws=anime(c,au_sol(c,Ps)); main_cire(c,n); P.face(c,dit(X,'g10',OE_(mouth='smile',sm=.7,mw=.2,gy=.4),(.5,),((te,dict(gy=0.,ba=6,brow=.04)),(tr+.02,dict(ba=10,gx=.3)))))
    s=suie_allumee(P,taille=.36,e=18.); q=lambda **k: pose(**{**dict(x=xs,y=ys,yaw=188),**k}); Qs=suite(s,n,[(0,q(tx=-10,nx=-22,nz=6,sR=150,oR=30,eR=30,sL=40,oL=2,eL=96)),(te+.18,q(tx=8,nx=-6,nz=-12,hz=-.05,sR=20,oR=50,eR=110,sL=36,oL=2,eL=112),.2,'back'),(tr-.05,q(tx=-6,nx=-18,nz=10,hz=.0,sR=30,oR=56,eR=120,sL=44,oL=4,eL=118),.2,'back')],seed=5,vie=1.2); Vs=anime_suie(P,s,au_sol(s,Qs),lambda t: 70*t+30*math.sin(t*3)); P.face(s,visage(dict(mouth='smile',sm=1.,mw=.26,gy=.5,openL=1.,openR=1.),None,(.8,),((te+.15,dict(gy=0.,gx=-.5,mouth='open',mo=.5,mw=.24,happy=1.)),(tr,dict(happy=1.,mouth='open',mo=.8,mw=.26)))))
    hd=P.pts(Ws,'head',(0,0,.2),2.); hs=P.pts(Vs,'head',(0,0,.2),2.); m=lambda t: (hd(t)+hs(t))/2; P.camk([(0,(.68,15.95,.92),lambda t: m(t)+[0,0,.22],50,6),(te+.2,(.10,15.42,1.12),lambda t: m(t)+[-.04,0,.16],47,0,'ez'),(D_,(-.37,14.98,1.24),lambda t: m(t)+[-.05,0,.14],46,-4,'lin')],foc=lambda t: m(t)+[0,.26,0],fs=3.6,hand=.5); froid(P,((90,'#a8c0ff',(2.0,14.6,3.4),.6),(26,'#ffcf9c',(-1.4,14.4,1.5),.4))); fx.braises(200,lambda r,t: (r.uniform(-4,4),r.uniform(6,14),r.uniform(1,4)),lambda r,p,t: (r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(.5,1.8)),n,seed=6,size=(.012,.03),life=(.8,1.8),t0=-1.); finition(P); return P
# ------------------------------------------------------------------ o37 : tout là-haut, minuscule : « Ah… ah… ATCHOUM ! »  La lune s'éteint
def eteint_lune(P,f,noms=('lune','halo_l','nuee_l')):
    """multiplie la lumière de la lune, de son auréole et de ses nuages par f(t)"""
    for nm in noms:
        m=bpy.data.materials.get(nm)
        if m is None: continue
        N,L=m.node_tree.nodes,m.node_tree.links; v=N.new('ShaderNodeValue'); v.name='souffleL'
        for e in [q for q in N if q.bl_idname=='ShaderNodeEmission']:
            k=N.new('ShaderNodeMath'); k.operation='MULTIPLY'; s=e.inputs['Strength']
            if s.is_linked: L.new(s.links[0].from_socket,k.inputs[0])
            else: k.inputs[0].default_value=s.default_value
            L.new(v.outputs[0],k.inputs[1]); L.new(k.outputs[0],s)
        bl.A.curve(m.node_tree,'nodes["souffleL"].outputs[0].default_value',[max(f(t),.030) if nm=='lune' else f(t) for t in P.t],typ='NODETREE')
def o37(X):
    """« Ah… ah… ATCHOUM ! »  zoom éclair de la rue jusque sur la lune : l'Éternueur gonfle, les autres s'écartent ; l'éternuement souffle la lune et les renvoie dans le ciel ; retour éclair en bas, il fait noir"""
    ta=X.w('x04','Atchoum'); a2=X.w('x04','Ah',0.,1); D_=X.dur; tm=ta+.76; cam0=np.array([.0,8.3,1.35]); Lp=np.array([-12.,164.5,104.]); Rl=27.
    tz1=max(.62,min(a2-.04,ta-.72)); tz0=max(.16,tz1-.44); tr0=ta+.30; tr1=tr0+.26; ts0=tz0+.70*(tz1-tz0); ts1=tr0+.32*(tr1-tr0); pres=lambda t: ts0<=t<ts1; bosse=lambda t,c,w: max(0,1-abs(t-c)/w)
    f=lambda t: 1. if t<ta+.04 else max(0.,(1+.25*bosse(t,ta+.08,.05)-.55*bosse(t,ta+.19,.05)-.50*bosse(t,tr1+.03,.05)+.12*bosse(t,tr1+.11,.04)+.06*math.sin(t*70))*(1-ease(t,tm-.10,tm+.10)))
    P=nuit(X,'nuit',0,seed=5,pl=dict(rings=2,stand=False,sign=False,bunt=False,candle=False)); n=P.n; P.transp=60; D=P.D; foule(D,0,None); feux_ville(P,k=1.2); lune_mat('#fbeedd',1.35); disq=lune(tuple(Lp),Rl,tuple(cam0)); eteint_lune(P,f,('lune','nuee_l')); eteint_lune(P,lambda t: f(t)*(.34 if pres(t) else 1.),('halo_l',))
    d=(Lp-cam0)/np.linalg.norm(Lp-cam0); ex=np.cross(d,[0,0,1.]); ex/=np.linalg.norm(ex); ey=np.cross(ex,d); nv_=lambda v: v/np.linalg.norm(v)
    h_=bpy.data.objects['halo_l']; h_.matrix_basis=bl.MX(T(*(d*11.)))@h_.matrix_basis                      # l'auréole passe derrière la troupe
    # le vrai sol de la lune, visible seulement de près
    M('luneP','#efe6cf',rough=.95,emi='#ffe9c2',emi_k=.55,wax=False,vary=.05); ml=petite_lune(Rl,7); dv=ml.v/np.linalg.norm(ml.v,axis=1)[:,None]; ray=lambda q: float(np.percentile(np.linalg.norm(ml.v[(dv@q)>math.cos(.034)],axis=1),70)); sol=bl.obj('luneP',bl.mesh('luneP27',ml),M=T(*Lp)); vp=[1. if pres(t) else 0. for t in P.t]; bl.A.hide(sol,vp); bl.A.hide(disq,[1.-v for v in vp])
    def pied(al,ph):
        q=nv_((ex*math.sin(math.radians(al))+ey*math.cos(math.radians(al)))*math.cos(math.radians(ph))+d*math.sin(math.radians(ph))); y=nv_(d-q*(d@q)); R0=np.eye(4); R0[:3,0],R0[:3,1],R0[:3,2]=np.cross(y,q),y,q; return Lp+q*(ray(q)-.03),R0
    E=2.6; A0=-8.; p0,R0=pied(A0,-5.); u0=R0[:3,2]; x0=R0[:3,0]; f0=-R0[:3,1]
    # les huit autres : ils le regardent, se bouchent les oreilles, s'envolent
    PL=((1,-8.6,.5,.0),(0,8.2,1.0,.03),(6,-4.4,6.,.10),(8,4.6,6.5,.13),(3,-3.9,-6.4,.05),(7,4.3,-6.2,.07),(4,-16.5,2.,.10),(2,15.6,3.,.12)); q3=lambda k,**g: pose(**g)
    cote={0:1,1:-1,2:1,3:-1,4:-1,6:-1,7:1,8:1}; ordre={1:0,2:1,3:2,4:3,6:7,7:8,8:9}                                       # rang du groupe -> rang dans DIX
    def dix(fn):
        L=[fn(1)]*10
        for g,i in ordre.items(): L[i]=fn(cote[g])
        L[0]=fn(cote[1]); return L
    JA=dix(lambda s: pose(tx=2,ty=4*s,nx=-2,nz=-34*s,ny=5*s,sR=14,oR=18,eR=40,sL=14,oL=18,eL=40)); JB=dix(lambda s: pose(tx=4,ty=13*s,nx=10,nz=-16*s,ny=8*s,hz=-.05,sR=0,oR=103,wR=-80,eR=149,sL=0,oL=103,wL=-80,eL=149)); JC=dix(lambda s: pose(tx=-8,ty=10*s,nx=-14,nz=-10*s,sR=70,oR=96,eR=14,sL=40,oL=104,eL=10,gR=34,kR=46,qR=14,gL=-22,kL=60,qL=16))
    def huit(poses,cle,s0_,**g): G=neuf9(D,poses,cle,**g); return {0:chef_fige(D,s0_,cle+'_c',**g),**{k:G[i] for k,i in ordre.items()}}
    GA=huit(JA,'at1',JA[1],mouth='wavy',mw=.17,openL=1.12,openR=1.12,ba=18,brow=-.04); GB=huit(JB,'at2',JB[1],mouth='teeth',mo=.35,mw=.20,openL=.0,openR=.0,ba=-16,brow=.10); GC=huit(JC,'at3',JC[1],mouth='open',mo=1.,mw=.19,openL=1.25,openR=1.25,ba=24,brow=-.07)
    for k,(g,al,ph,rt) in enumerate(PL):
        b,Rk=pied(A0+al,ph); s_=cote[g]; tb=a2+.16+rt*1.6; tf=ta+.05+rt*.7; leg=1.35 if g in (3,7) else 1.; Ms=[]
        for t in P.t:
            v=max(0.,t-tf); pas=ease(t,tb+.02,ta-.16); dx=s_*(.95*pas*E*.34)+s_*leg*(4.5 if abs(al)<6 else 7.)*v; dz=.22*abs(math.sin(t*2.6+k))*(t<tb)+.34*abs(math.sin((t-tb)*15))*(tb<t<ta-.16)+leg*(17.+2.5*(k%3))*v-.5*13.*v*v*(v>0); dy=(3.+3.*(k%3))*v
            Ms.append(T(*(b+Rk[:3,0]*dx+Rk[:3,2]*dz+Rk[:3,1]*dy))@Rk@RY(s_*(5*pas+1.6*math.sin(t*3+k)*(t<tf))+s_*300*v*leg)@RX(-150*v if k%2 else 120*v)@S(E))
        for q,G,vis in ((0,GA,lambda t: t<tb),(1,GB,lambda t: tb<=t<tf),(2,GC,lambda t: t>=tf)): o=bl.obj('lz%d_%d'%(k,q),G[g]); bl.A.mats(o,Ms); bl.A.hide(o,[1. if vis(t) else 0. for t in P.t])
    # l'Éternueur
    M0=T(*p0)@R0@S(E); s=un_souffleur(P,'eternueur',niv=.9,e=30.); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith('sf_eternueur_lant')]; q=lambda **k: pose(**k); B0=dict(sR=70,oR=60,eR=80,sL=70,oL=60,eL=80); B1=dict(sR=96,oR=84,eR=46,sL=96,oL=84,eL=46); B2=dict(sR=122,oR=96,eR=20,sL=122,oL=96,eL=20)
    Qs=suite(s,n,[(0,q(tx=-2,nx=-6,sR=20,oR=30,eR=60,sL=20,oL=30,eL=60)),(X.w('x04','Ah',0.,0),q(tx=-10,nx=-14,**B0),.12,'back'),(X.w('x04','Ah',0.,0)+.30,q(tx=0,nx=-6,nz=5,**B0),.16,'ez'),(a2+.03,q(tx=-10,nx=5,hz=.03,**B1),.13,'back'),(a2+.34,q(tx=-15,nx=10,nz=-5,hz=.05,**B1),.13,'back'),(ta-.12,q(tx=-22,nx=15,nz=4,hz=.09,**B2),.13,'back'),(ta+.05,q(tx=52,nx=22,hz=-.13,sR=-34,oR=64,eR=16,sL=-34,oL=64,eL=16,gR=26,kR=40,gL=-20,kL=20),.08,'out'),(ta+.40,q(tx=34,nx=14,hz=-.06,sR=-14,oR=50,eR=30,sL=-14,oL=50,eL=30,gR=14,kR=24,gL=-10,kL=14),.24,'ez')],seed=8,vie=.5)
    gn=lambda t: 1+.16*ease(t,a2-.1,a2+.1)+.18*ease(t,a2+.3,a2+.42)+.22*ease(t,ta-.22,ta-.06) if t<ta else .75
    for i,p in enumerate(Qs):
        t=i/FPS; k=(.3+1.5*max(0,(t-a2)/max(.2,ta-a2))**2) if a2-.1<t<ta else 0.; p['nz']+=k*2.6*math.sin(t*88); p['nx']+=k*1.8*math.sin(t*71); gj=1.05+.42*ease(t,a2,ta-.08)-.35*ease(t,ta,ta+.08); vh=max(0.,t-ta-.03); hc_=T(0,.02*ease(t,a2,ta-.1),.035*ease(t,a2,ta-.1)*(t<ta)+max(0.,2.9*vh-8.5*vh*vh))@RX(-13*ease(t,a2,ta-.1)*(1-ease(t,ta,ta+.10))); r_=1+.12*ease(t,a2,ta-.06)-.08*ease(t,ta,ta+.10); p['j']={**(p.get('j') or {}),'hat':hc_,'joueR':S(gj),'joueL':S(gj),'nez':S(gn(t)+.09*math.sin(t*66)*(a2<t<ta)),'robe':S(r_,r_,1.)}
        v=max(0,t-ta-.06); p['z']+=max(0,5.*v-9*v*v)*(t>ta)
    Wq=anime(s,Qs,M0=M0,soft_=(),etoffe=0); P.face(s,dit(X,'x04',dict(openL=.34,openR=.34,ba=-12,brow=.10),(),((a2,dict(openL=.16,openR=.16,ba=-20,brow=.17)),(ta-.16,dict(openL=1.3,openR=1.3,ba=16,brow=-.03,gx=0,gy=-.3)),(ta-.01,dict(openL=0.,openR=0.,ba=-26,brow=.20)),(ta+.55,dict(openL=.8,openR=.8,ba=10)))))
    bou=lambda t: np.asarray(Wq[min(n-1,max(0,int(round(t*FPS))))]['head'])[:3,3]; sol0=p0+f0*5.2-u0*.5
    # en bas : Plume et Suie, de dos
    c=plume_un(P,taille=.36,e=13.); q=lambda **k: pose(**{**dict(x=-.40,y=11.2,yaw=188),**k}); Ps=suite(c,n,[(0,q(tx=-4,nx=-18,nz=6,sR=14,oR=20,eR=40,sL=14,oL=20,eL=40)),(tr1+.10,q(tx=-14,nx=-26,hz=.03,sR=40,oR=44,eR=60,sL=40,oL=44,eL=60),.12,'out'),(tm+.22,q(tx=-2,nx=-18,nz=5,sR=8,oR=14,eR=20,sL=8,oL=14,eL=20),.24,'ez')],seed=3,vie=.8); Ws=anime(c,au_sol(c,Ps),wind=lambda t,p: np.array([.6+6*bosse(t,tr1+.16,.30),-3-12*bosse(t,tr1+.16,.30),.3])); main_cire(c,n); P.face(c,visage(OE_(mouth='line',mw=.12),None,()))
    z=suie_allumee(P,taille=.34,e=13.); q=lambda **k: pose(**{**dict(x=.46,y=11.25,yaw=176),**k}); Zs=suite(z,n,[(0,q(tx=-6,nx=-20,nz=-6,sR=30,oR=56,eR=112,sL=30,oL=56,eL=112)),(tr1+.12,q(tx=-14,nx=-26,hz=.03,sR=60,oR=50,eR=60,sL=60,oL=50,eL=60),.12,'out'),(tm+.28,q(tx=-2,nx=-18,nz=-5,sR=8,oR=14,eR=20,sL=8,oL=14,eL=20),.24,'ez')],seed=5,vie=.8); Vs=anime_suie(P,z,au_sol(z,Zs),lambda t: 40*t); P.face(z,visage(dict(mouth='line',mw=.12),None,()))
    # caméra : la rue, le vol, la lune, le recul, la rue
    but=lambda t: cam0+d*190+ey*(-39.+17.*ease(t,tr0,tr1)); cp=lambda h,di,la: tuple(p0+u0*h+f0*di+x0*la); vi=lambda h,la=0.: tuple(p0+u0*h+x0*la)
    P.camk([(0,tuple(cam0+[.10,-.3,0]),but,50,-3),(tz0,tuple(cam0+[.0,.05,.05]),but,46,0,'lin'),(tz1,cp(4.7,7.4,.7),vi(4.5),52,9,'ez'),(tz1+.12,cp(4.6,8.4,.6),vi(4.3),52,6,'ez'),(ta-.06,cp(4.7,6.2,-.2),vi(4.7),47,-3,'ez'),(ta+.09,cp(4.6,12.0,-.4),vi(4.4),62,4,'out'),(tr0,cp(5.4,16.0,-.5),vi(5.0),64,5,'lin'),(tr1,tuple(cam0+[0,-.35,-.05]),but,57,2,'ez'),(D_,tuple(cam0+[-.05,-.2,-.05]),but,54,0,'lin')],foc=lambda t: (bou(t)+f0*.5 if pres(t) else cam0+d*3.4),fs=lambda t: 16. if pres(t) else 9.,hand=.4,secousses=((tz1,.5,.3),(ta+.02,2.6,.4),(tr1+.06,1.1,.4)))
    # le souffle, la poussière, l'onde
    jet_brume(P,lambda t: bou(t)+f0*.75-u0*.15,lambda t: sol0,ta-.01,ta+.34,.25,1.5,None,3,1.5,9.,'atj',.0,.1); [anneau(P,ta+.04+.05*k,tuple(p0+f0*(3.4-.6*k)+u0*.5),7.+7*k,.34,mat='soufR',axe=tuple(u0),ep=.16,nom='atch%d'%k,seed=k) for k in range(3)]
    def pp(r,t): a=r.uniform(0,6.283); return p0+f0*3.6+u0*.35+(x0*math.cos(a)+f0*math.sin(a))*r.uniform(.4,1.6)
    def pv(r,p,t): w=p-(p0+f0*3.6); w=w-u0*(w@u0); return nv_(w)*r.uniform(9,24)+u0*r.uniform(.3,2.6)
    poussiere(P,70,pp,pv,ta+.03,ta+.12,size=(.6,1.3),life=(.28,.55),op=.42,seed=4,col='#d8d0c4')
    fx.filet(P,tuple(Lp+ey*Rl*.90-d*Rl*.55),tm-.02,dur=1.8,vie=1.7,v=34.,W=2.5,seed=4,op=.95,nb=3,ond=5.,nom='fumL'); fx.mat_time(('soufD','soufR'),n)                  # la lune fume comme une bougie soufflée
    su=bl.light('SUN','soleil_l',1.,hx('#fff0d6'),bl.look(tuple(f0*4-x0*7+u0*5.5),(0,0,0)),angle=.03); fx.lumiere(su,[2.5*f(t) if pres(t) else 0. for t in P.t]); lp_=lambda a,b_,c_: tuple(p0+x0*a+f0*b_+u0*c_)
    froid(P,((lambda t: 200*f(t)+14,'#a8c0ff',(-3.5,12.5,6.),1.),(lambda t: 120.,'#ff9a48',(0,5.,3.6),1.4),(60,'#ffb868',(3.5,9.,2.4),.9),(lambda t: 5200.*pres(t),'#7f9cf0',lp_(8.,-5.,8.),2.),(lambda t: 900.*pres(t)*f(t),'#ffb060',lp_(-1.,9.,3.2),2.2)))
    P._gf0=True; P.gf=lambda t: dict(exp=P.g['exp']*(.62+.38*f(t))); finition(P,traits=((ta,ta+.24,.24,dict(c=tuple(p0+u0*3.)))
        ,)); return P
# ------------------------------------------------------------------ o38 / o39 : sans lune
def sans_lune(X,e=1.):
    P,H=fete(X,'noir',vie=.4,nx=4,ny=7); froid(P,((30,'#6f8fe8',(2.4,14.8,3.6),.7),(14*e,'#ffb868',(-1.2,14.0,1.2),.4))); return P,H
def o38(X):
    t0=X.w('g11'); tl=X.w('g11','lune'); te=X.w('g11',end=True); D_=X.dur; P,H=sans_lune(X); n=P.n; (xp,yp),(xs,ys)=DEUX; c=plume_un(P,taille=.38,e=22.); q=lambda **k: pose(**{**dict(x=xp,y=yp,yaw=174),**k}); Ps=suite(c,n,[(0,q(tx=-6,nx=-18,sR=-14,oR=2,eR=26,sL=8,oL=14,eL=20)),(tl-.05,q(tx=-3,nx=-14,nz=4,sR=-14,oR=2,eR=26,sL=8,oL=14,eL=20),.3,'ez'),(te+.10,q(tx=0,nx=-4,nz=-30,sR=-14,oR=2,eR=26,sL=8,oL=14,eL=20),.2,'back')],seed=3,vie=.5); Ws=anime(c,au_sol(c,Ps)); main_cire(c,n); P.face(c,dit(X,'g11',OE_(mouth='line',mw=.12,gy=.6,openL=1.12,openR=1.12,brow=.08),(.22,),((t0-.05,dict(gy=.5)),(te+.08,dict(gy=0.,gx=-.5,mouth='line',mw=.12)))))
    s=suie_allumee(P,taille=.36,e=22.); q=lambda **k: pose(**{**dict(x=xs,y=ys,yaw=186),**k}); Qs=suite(s,n,[(0,q(tx=-6,nx=-18,sR=8,oR=14,eR=20,sL=18,oL=2,eL=40)),(te+.05,q(tx=0,nx=-4,nz=30,sR=8,oR=14,eR=20,sL=18,oL=2,eL=40),.2,'back')],seed=5,vie=.5); Vs=anime_suie(P,s,au_sol(s,Qs),lambda t: 26*t); P.face(s,visage(dict(mouth='line',mw=.12,gy=.6,openL=1.12,openR=1.12,brow=.10),None,(.24,tl+.1),((te+.05,dict(gy=0.,gx=.5)),)))
    hd=P.pts(Ws,'head',(0,0,.2),2.); hs=P.pts(Vs,'head',(0,0,.2),2.); m=lambda t: (hd(t)+hs(t))/2; P.camk([(0,(.10,15.03,1.02),lambda t: m(t)+[-.02,0,.17],47,1),(D_,(.02,14.66,1.06),lambda t: m(t)+[-.02,0,.15],46,-1,'lin')],foc=lambda t: m(t)+[0,.26,0],fs=3.2,hand=.3); finition(P); return P
def o39(X):
    t0=X.w('u13'); ti=X.w('u13','ils'); td=X.w('u13','dix'); te=X.w('u13',end=True); D_=X.dur; P,H=sans_lune(X); n=P.n; (xp,yp),(xs,ys)=DEUX0; s=suie_allumee(P,taille=.38,e=24.); q=lambda **k: pose(**{**dict(x=xs-.10,y=ys+.25,yaw=184),**k}); Qs=[(0,q(tx=4,nx=-8,nz=6,sR=60,oR=10,eR=112,sL=66,oL=8,eL=116))]
    for k,a in enumerate(np.linspace(t0+.34,ti+.30,5)): Qs.append((float(a),q(tx=6,nx=10-3*(k%2),nz=(-9,7)[k%2],sR=64+4*(k%2),oR=10,eR=108+8*(k%2),sL=70-5*(k%2),oL=6,eL=118),.10,'back'))
    Qs+=[(td-.06,q(tx=2,nx=-6,nz=-4,ny=5,hz=.02,sR=50,oR=16,eR=96,sL=30,oL=14,eL=70),.18,'back'),(te+.06,q(tx=-4,nx=-4,nz=0,sR=20,oR=16,eR=50,sL=20,oL=16,eL=50),.25,'ez')]; Vs=anime_suie(P,s,au_sol(s,suite(s,n,Qs,seed=5,vie=.6)),lambda t: 26*t); P.face(s,dit(X,'u13',dict(mouth='line',mw=.12,brow=.02,gy=-.3,openL=1.,openR=1.),(t0+.62,),((t0-.05,dict(gy=0.,gx=.3,brow=.08,ba=-6)),(t0+.40,dict(gy=-.55,gx=0.)),(td-.08,dict(gy=0.,openL=1.18,openR=1.18,brow=.12,ba=-14)),(te+.06,dict(mouth='wavy',mw=.12,gx=.0,openL=1.25,openR=1.25,pupil=.36)))))
    c=plume_un(P,taille=.36,e=16.); q=lambda **k: pose(**{**dict(x=xp-.08,y=yp-.25,yaw=170),**k}); Ps=suite(c,n,[(0,q(tx=0,nx=-4,nz=-34,sR=8,oR=14,eR=20,sL=8,oL=14,eL=20)),(td+.10,q(tx=-4,nx=-6,nz=-8,sR=24,oR=20,eR=60,sL=24,oL=20,eL=60),.2,'back')],seed=3,vie=.5); Ws=anime(c,au_sol(c,Ps)); main_cire(c,n); P.face(c,visage(OE_(mouth='smile',sm=.5,mw=.16,gx=-.6),None,(.9,),((td+.05,dict(mouth='line',mw=.10,gx=0.,openL=1.22,openR=1.22,brow=.12,ba=-12)),)))
    hs=P.pts(Vs,'head',(0,0,.2),2.); P.camk([(0,(-.20,14.35,1.02),lambda t: hs(t)+[-.20,0,.10],46,3),(ti,(-.10,14.05,1.06),lambda t: hs(t)+[-.11,0,.10],45,0,'ez'),(D_,(.02,13.70,1.12),lambda t: hs(t)+[-.05,0,.10],43,-2,'lin')],foc=lambda t: hs(t)+[0,.26,0],fs=2.8,hand=.4); finition(P); return P
# ------------------------------------------------------------------ o40 : ding. L'anneau roule. Une chaussure noire l'arrête
YA_=15.2                                                                          # où l'anneau s'arrête, dans la rue du nord
def rue_nord(X,pre='noir',foule_=True,dixieme=True):
    """la rue sombre ; derrière Plume, très loin, la fête ; devant, le noir"""
    P=nuit(X,pre,0,seed=5,pl=dict(rings=2,stand=False,sign=False)); P.transp=36; vitres(P); D=P.D; foule(D,0,None); feux_ville(P,k=1.1); r=random.Random(3)
    if foule_:
        L=[(x,y,180+r.uniform(-40,40),s_,k) for x,y,_,s_,k in allee(12,nx=5,ny=6,dx=1.05,dy=1.1,trou=.0,y0=-3.6)]; foule_env(P,L,crieurs(D),env0=False,te=lambda i: 99.,seed=6,nom='al',vie=1.2); [bl.obj('halp%d'%i,D.fm,M=T(l[0],l[1],2.05)@S(1.6)) for i,l in enumerate(L)]; froid(P,((420,'#ffa850',(0,1.5,4.6),1.6),))
    return P
def dix_debout(P,x,y,cap,K,nom='sf_dix',seed=9,vie=.5,wind=None):
    """le dixième encore masqué ; K : poses"""
    s=le_dixieme(P,niv=.0,e=.01,nom=nom); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.name.startswith(nom+'_lant')]; Qs=suite(s,P.n,[(k[0],pose(x=x,y=y,yaw=cap+k[1].pop('dyaw',0.),**k[1]),*k[2:]) for k in K],seed=seed,vie=vie); Wd=anime(s,Qs,etoffe=1.1,wind=wind or (lambda t,p: np.array([.8,.4,.2]))); P.face(s,visage(dict(mouth='line',mw=.10),None,())); return s,Wd
def soulier():
    """une chaussure noire vernie, pointue, à boucle d'argent ; le bout à l'origine, vers -y"""
    M('cuirN','#14131c',rough=.16,coat=1.,wax=False); M('bouclA','#dfe6f4',rough=.18,metal=1.,wax=False)
    def f(p): v=np.clip((p[:,1]+.145)/.29,0,1); l=.34+.66*np.clip(v/.42,0,1)**.62; h=.50+.50*np.clip(v/.55,0,1)**.9; return np.stack([p[:,0]*l,p[:,1],(p[:,2]+.040)*h+.030*(1-np.clip(v/.34,0,1))**2-.040],1)
    a=soft(.118,.29,.080,.034,'cuirN',18,0.,f).at(0,.145,.058); se=soft(.122,.292,.014,.006,'cuirN',14,0.,lambda p: np.stack([p[:,0]*(.34+.66*np.clip((p[:,1]+.146)/.123,0,1)**.62),p[:,1],p[:,2]+.030*(1-np.clip((p[:,1]+.146)/.10,0,1))**2],1)).at(0,.146,.012)
    b=join([box(.062,.009,.010,.003,1,'bouclA').at(0,0,s*.020) for s in (-1,1)]+[box(.010,.009,.050,.003,1,'bouclA').at(s*.027,0,0) for s in (-1,1)]).rx(-62).at(0,.112,.098)
    return join([a,se,b,box(.090,.075,.030,.008,1,'cuirN').at(0,.245,.012)])
def o40(X):
    D_=X.dur; tb=.16; ts=D_-.52; P=rue_nord(X); n=P.n; R_=.0615; an=bl.obj('annR',bl.mesh('anneauR',torus(.053,.0085,56,14,'gold'))); y0,y1=11.6,YA_-.02; Ms=[]; zp=.0
    def pos(t):
        if t<tb: u=t/tb; return np.array([-.55+.06*u,y0-.10+.10*u,1.05*(1-u*u)+R_])
        u=min(1.,(t-tb)/(ts-tb)); w=u*(1.55-.55*u); b=.16*abs(math.sin((t-tb)*13))*math.exp(-(t-tb)*6.5); return np.array([-.49+.75*w+.20*math.sin(w*3.1),y0+(y1-y0)*w,R_+b])
    L_=np.array([pos(t) for t in P.t]); d=np.gradient(L_[:,:2],axis=0); s_=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(L_[:,:2],axis=0),axis=1))])
    for i,t in enumerate(P.t):
        a=math.degrees(math.atan2(-d[min(i,int(ts*30)-1)][0],d[min(i,int(ts*30)-1)][1])); inc=9*math.sin(t*7)*(t<ts)+ (12*math.exp(-(t-ts)*7)*math.sin((t-ts)*30) if t>ts else 0.); Ms.append(T(*L_[i])@RZ(a)@RY(inc)@RX(-math.degrees(s_[i]/R_))@RY(90)) if t>=tb else Ms.append(T(*L_[i])@RZ(30)@RX(720*t)@RY(90))
    bl.A.mats(an,Ms); etincelles(P,tb,tuple(pos(tb)),14,(0,0,1.),1.,(.5,1.8),(.2,.45),seed=3,r=.0025); so=bl.obj('soul',bl.mesh('soulier',soulier())); XF=float(pos(ts)[0]); bl.A.mats(so,[T(XF+.034,YA_+.040+.22*(1-ease(t,ts-.20,ts-.02))+.006*math.sin(max(0,t-ts)*40)*math.exp(-max(0,t-ts)*12),.0+.05*math.sin(math.pi*ease(t,ts-.20,ts-.02)))@RZ(-36)@RX(-10*math.sin(math.pi*ease(t,ts-.20,ts-.02)))@S(1.22) for t in P.t]); s,Wd=dix_debout(P,.20,YA_+.76,2,[(0,dict(tx=0,nx=10,sR=6,oR=8,eR=10,sL=6,oL=8,eL=10,gR=0,kR=0)),(ts-.26,dict(tx=2,nx=14,sR=6,oR=8,eR=10,sL=6,oL=8,eL=10,gR=24,kR=20,fR=-14),.14,'ez'),(ts-.05,dict(tx=4,nx=20,sR=6,oR=8,eR=10,sL=6,oL=8,eL=10,gR=14,kR=0,fR=-22),.10,'in'),(ts+.14,dict(tx=4,nx=22,sR=6,oR=8,eR=10,sL=6,oL=8,eL=10,gR=12,kR=0,fR=-6),.14,'back')],vie=.2)
    pr=lambda t: pos(t)*np.array([1,1,.35])+[0,0,.05]; PR=fx.spring(np.array([pr(t) for t in P.t]),5.2,1.); pp=lambda t: np.array([np.interp(t,P.t,PR[:,k]) for k in range(3)]); P.camk([(0,lambda t: tuple(pp(t)+[.62,-1.10,.10]),lambda t: pp(t)+[0,0,.16],40,5),(tb+.2,lambda t: tuple(pp(t)+[.50,-1.15,.07]),lambda t: pp(t)+[0,.05,.06],38,2,'ez'),(ts,lambda t: tuple(pp(t)+[.34,-1.05,.09]),lambda t: pp(t)+[.02,.10,.08],37,-2,'ez'),(D_,lambda t: tuple(pp(t)+[.22,-1.02,.12]),lambda t: pp(t)+[.02,.20,.20],38,-3,'lin')],foc=lambda t: pos(t),fs=2.0,hand=.25)
    froid(P,((lambda t: 9.,'#ffb868',lambda t: tuple(pp(t)+[-.7,-.8,.55]),.12),(26,'#8fb0ff',(1.6,YA_+.9,1.6),.35),(34,'#7f9cf0',(-1.8,YA_+1.4,2.2),.5),(30,'#a8bcff',(-1.3,YA_-.5,1.1),.45),(16,'#ffc890',(1.0,YA_-1.1,.55),.22),(5,'#dbe7ff',(XF+.42,YA_-.10,.52),.07))); finition(P); return P
# ------------------------------------------------------------------ o41 : « Zéro. »  la cire monte
PX,PY=0.,14.0                                                                     # Plume, tourné vers le noir (+y)
def cire_pans(P,c,f,arret=None):
    """les deux pans de l'écharpe suivent la cire : f(t) règle la cire ; à partir de arret, le tissu se fige"""
    for o in [o for o in bpy.data.objects if o.name.startswith(c.name+'_pan')]:
        for k in ('waxz','waxh','glow'): o[k]=float(c.ob['torso'].get(k,0.))
        bl.A.prop(o,'wax',[float(f(t)) for t in P.t]); sk=o.data.shape_keys
        if arret is None or sk is None: continue
        fr=[k.frame for k in sk.key_blocks][1:]; m=len(fr); u=0.; V=[]
        for i,t in enumerate(P.t): V.append(float(np.interp(min(u,m-1),range(m),fr))); u+=1. if t<arret else max(0.,1-(t-arret)/.22)
        bl.A.curve(sk,'eval_time',V,1,typ='KEY')
def cire_monte(P,c,t0,t1,visage_=.0):
    """la cire gagne la main, l'avant-bras, le bras, le torse, puis le cou"""
    O=('handR','foreR','armR','torso','legR','legL','shinR','shinL','footR','footL','armL','foreL','handL'); n=len(O); d=(t1-t0)
    for k,j in enumerate(O):
        if j in c.ob: a=t0+d*(0. if k<2 else (.05,.28,.36,.36,.46,.46,.52,.52,.55,.68,.80)[k-2]); bl.A.prop(c.ob[j],'wax',[1.15 if k<2 else 1.15*ease(t,a,a+.22*d+.06) for t in P.t])
    a=t0+d*.33; cire_pans(P,c,lambda t: 1.15*ease(t,a,a+.22*d+.06),arret=a+.10*d)
    if visage_: o=c.ob['head']; bl.A.prop(o,'wax',[visage_*ease(t,t1-.10,t1+.25) for t in P.t])
def plume_nu(P,e=8.,taille=.24,vals=None):
    """Plume, plus aucun anneau : sa flamme tremble"""
    c=plume_feu(P,0,None,taille=taille,e=e); f=bpy.data.objects['plume_f0']; v=vals or (lambda t: .75+.16*math.sin(t*23)+.12*math.sin(t*37)); bl.A.mats(f,[T(0,0,.415)@S(max(.02,v(t))) for t in P.t]); fx.lumiere(bpy.data.objects['plume_l'],[max(0.,e*v(t)) for t in P.t]); return c
def o41(X):
    t0=X.w('g12'); te=X.w('g12',end=True); D_=X.dur; P=rue_nord(X); n=P.n; c=plume_nu(P,e=11.,taille=.32); q=lambda **k: pose(**{**dict(x=PX,y=PY,yaw=180),**k}); Ps=suite(c,n,[(0,q(tx=8,nx=16,nz=-8,sR=62,oR=16,eR=92,sL=20,oL=16,eL=40)),(t0-.06,q(tx=2,nx=2,nz=0,sR=66,oR=16,eR=90,sL=40,oL=20,eL=70),.2,'back'),(te+.05,q(tx=-6,nx=-6,nz=4,hz=.02,sR=64,oR=18,eR=92,sL=52,oL=20,eL=86),.3,'back')],seed=3,vie=.9)
    k0=[ease(t,te,te+.35) for t in P.t]; Ws=anime(c,au_sol(c,Ps)); cire_monte(P,c,.02,D_+.15); P.face(c,dit(X,'g12',OE_(mouth='line',mw=.12,gy=-.6,brow=.08,ba=-12),(),((t0-.06,dict(gy=0.,openL=1.18,openR=1.18,brow=.12,ba=-18)),(te+.05,dict(mouth='wavy',mw=.14,openL=1.25,openR=1.25,pupil=.36,tear=.6)))))
    hd=P.pts(Ws,'head',(0,0,.2),2.); P.camk([(0,(.42,16.9,.98),lambda t: hd(t)+[.02,0,-.16],44,4),(D_,(.12,16.1,1.16),lambda t: hd(t)+[.0,0,-.04],42,-2,'lin')],foc=lambda t: hd(t)+[0,.25,0],fs=2.4,hand=.6); froid(P,((26,'#8fb0ff',(1.6,16.3,2.7),.4),(12,'#ffc890',(-1.3,15.9,1.1),.35))); finition(P); return P
# ------------------------------------------------------------------ o42 : le dixième soulève son chapeau, et le visage vient avec
MX,MY=.06,16.2                                                                    # Maman, face à lui
def cape_pose(**k): return pose(**{**dict(x=MX,y=MY,yaw=0.,sR=10,oR=10,eR=16,sL=10,oL=10,eL=16),**k})
def tient_masque(P,Wm,Mk,nom='masque'):
    o=bl.obj(nom,bl.mesh('masque',masque())); bl.A.mats(o,Mk); return o
def o42(X):
    D_=X.dur; tl=D_*.44; P=rue_nord(X,foule_=False); n=P.n; e=lambda t: 13*ease(t,tl+.18,tl+.42); c=creer_maman(P,taille=.21,e=11.,size=[max(1e-3,ease(t,tl+.10,tl+.25)) for t in P.t]); fx.lumiere(c.ex['lum'],[max(0.,e(t)*(1+.12*fx.noise1(t*10,3))) for t in P.t]); Hb=lambda s,z,y=-.16: dict(zip(('ikR','elR') if s<0 else ('ikL','elL'),((s*.30,y,z),(s*.9,.1,-.5)))); [bl.A.hide(c.ob[j],[1. if t>tl-.01 else 0. for t in P.t]) for j in ('head','tif','feather')]; bl.A.hide(c.ex['cand'],[1. if t>tl+.06 else 0. for t in P.t]); bl.A.hide(c.ex['hold'],[1. if t>tl+.06 else 0. for t in P.t])
    K=[(0,cape_pose(y=MY+1.25,tx=6,nx=8,hz=-.02,**Hb(-1,.40),**Hb(1,.40))),(tl-.30,cape_pose(tx=4,nx=10,**Hb(-1,1.02,-.12),**Hb(1,1.02,-.12)),.28,'ez'),(tl,cape_pose(tx=2,nx=6,**Hb(-1,1.02,-.12),**Hb(1,1.02,-.12)),.1,'ez'),(tl+.04,cape_pose(tx=-3,nx=-4,**Hb(-1,1.46,-.22),**Hb(1,1.46,-.22)),.34,'ez'),(tl+.50,cape_pose(tx=2,nx=8,nz=-5,ny=5,ikR=(-.40,-.30,.16),elR=(-.9,.2,-.4),ikL=(.34,-.36,.18),elL=(.9,.2,-.4)),.42,'ez')]; Ps=suite(c,n,K,seed=2,vie=.5)
    for p,t in zip(Ps,P.t): p['y']=MY+1.25*(1-ease(t,0,tl-.24)); p['hz']=p.get('hz',0)+.012*abs(math.sin(t*9))*(t<tl-.2)
    Wm=anime(c,Ps,wind=lambda t,p: np.array([.8,.4,.2])); u=lambda t: ease(t,tl,tl+.34); v=lambda t: ease(t,tl+.46,tl+.90); mr=[(w['handR'][:3,3]+w['handL'][:3,3])/2 for w in Wm]; Mk=[]
    for i,t in enumerate(P.t): h=Wm[i]['head']; b=h@T(0,-.045-.02*u(t),.02+.50*u(t))@RX(-10*u(t))@S(1.24); q=T(*(mr[i]+[-.02,-.10,.02]))@RZ(6)@RX(-58)@T(0,0,-.52*1.24)@S(1.24); Mk.append(b if v(t)<=0 else MA.bl.np.array(b)*(1-v(t))+q*v(t) if hasattr(MA.bl,'np') else b*(1-v(t))+q*v(t))
    tient_masque(P,Wm,Mk); P.face(c,visage(dict(mouth='line',mw=.12,openL=0.,openR=0.,sm=.3),None,(),((tl+.55,dict(openL=1.,openR=1.,mouth='smile',sm=.35,mw=.15,gy=-.35,ba=-10,brow=.07)),)))
    hd=P.pts(Wm,'head',(0,0,.2),2.); P.camk([(0,(.30,PY-.55,.72),lambda t: hd(t)+[0,0,-.25],52,-4),(tl,(-.12,PY-.12,1.00),lambda t: hd(t)+[0,0,.10],50,-1,'ez'),(tl+.40,(-.46,PY+.12,1.24),lambda t: hd(t)+[0,0,.18],48,1,'ez'),(D_,(-.60,PY+.56,1.62),lambda t: hd(t)+[0,0,.10],43,0,'ez')],foc=lambda t: hd(t)+[0,-.24,0],fs=2.6,hand=.45); froid(P,((44,'#8fb0ff',(-1.0,MY+1.4,3.2),.5),(50,'#8fb0ff',(1.1,MY+1.1,3.4),.5),(90,'#ffb060',(.5,MY+2.8,3.7),.7)),sauf=murs(P)); froid(P,((10,'#a8c0ff',(-.8,PY+.3,2.4),.5),(lambda t: 8+34*u(t),'#ffc890',(-1.1,PY+.5,1.5),.35))); finition(P); return P
# ------------------------------------------------------------------ o43 : « Je t'avais écrit… de ne jamais la retourner. »
def maman_nue(P,X,e=12.,taille=.21,size=None,**k): return creer_maman(P,taille=taille,e=e,size=size,**k)
def cire_plume(c,n,k=1.12):
    for j,o in c.ob.items():
        if j not in('head','hair','feather','jaw','tif'): bl.A.prop(o,'wax',[k]*n)
    class Q: t=[i/FPS for i in range(n)]
    cire_pans(Q,c,lambda t: k,arret=-1.)
def o43(X):
    t0=X.w('z02'); td=X.w('z02','de'); tj=X.w('z02','jamais'); te=X.w('z02',end=True); D_=X.dur; P=rue_nord(X,foule_=False); n=P.n; c=maman_nue(P,X); q=lambda **k: cape_pose(**{**dict(y=MY-.22,sR=14,oR=12,eR=30,sL=14,oL=12,eL=30),**k}); Ps=suite(c,n,[(0,q(tx=2,nx=8,nz=-5,ny=4)),(t0+.10,q(tx=6,nx=8,nz=5,ny=-4),.6,'ez'),(td-.40,q(tx=10,nx=4,nz=0,ny=0,hz=-.30,gR=46,kR=84,gL=40,kL=78,sL=30,oL=16,eL=60),.75,'ez'),(tj,q(tx=12,nx=6,nz=-6,ny=8,hz=-.32,gR=46,kR=84,gL=40,kL=78,sL=74,oL=8,eL=40),.45,'ez'),(te,q(tx=12,nx=4,nz=0,ny=4,hz=-.32,gR=46,kR=84,gL=40,kL=78,sL=76,oL=6,eL=36),.4,'ez')],seed=2,vie=.7); Wm=anime(c,Ps); P.face(c,dit(X,'z02',dict(mouth='smile',sm=.4,mw=.15,ba=-12,brow=.08,gy=-.35,openL=.95,openR=.95),(.55,td-.25,te+.25),((t0,dict(gy=-.3)),(td-.10,dict(gy=-.05,ba=-16,brow=.10,tear=.7)),(te+.05,dict(mouth='smile',sm=.55,mw=.17,tear=1.))))); fx.lumiere(c.ex['lum'],[12*(1+.14*fx.noise1(t*10,3)) for t in P.t])
    p_=plume_nu(P,e=5.,taille=.22); Pp=suite(p_,n,[(0,pose(x=PX-.02,y=PY+.10,yaw=180,tx=-6,nx=-12,sR=64,oR=18,eR=92,sL=52,oL=20,eL=86))],seed=3,vie=0.); Wp=anime(p_,au_sol(p_,Pp)); cire_plume(p_,n); P.face(p_,visage(OE_(mouth='line'),None,()))
    hd=P.pts(Wm,'head',(0,0,.2),1.6); P.camk([(0,(-.62,PY+.05,1.62),lambda t: hd(t)+[-.05,0,.06],42,3),(t0+.6,(-.58,PY+.12,1.58),lambda t: hd(t)+[-.05,0,.06],41,1,'lin'),(td+.10,(-.60,PY+.30,1.26),lambda t: hd(t)+[-.04,0,.06],41,-1,'ez'),(D_,(-.46,PY+.52,1.22),lambda t: hd(t)+[-.02,0,.05],38,-2,'lin')],foc=lambda t: hd(t)+[0,-.22,0],fs=2.4,hand=.35); froid(P,((44,'#8fb0ff',(-1.0,MY+1.2,2.9),.5),(50,'#8fb0ff',(1.1,MY+1.0,3.1),.5),(32,'#ffcf9c',(-1.15,PY+.55,1.55),.50)),sauf=murs(P)); finition(P); return P
# ------------------------------------------------------------------ o44 : « Maman ? »  la caméra ne bouge plus
def o44(X):
    t0=X.w('g13'); te=X.w('g13',end=True); D_=X.dur; P=rue_nord(X); n=P.n; c=plume_nu(P,e=9.,taille=.26); Ps=suite(c,n,[(0,pose(x=PX,y=PY,yaw=180,tx=-4,nx=-10,nz=2,sR=64,oR=18,eR=92,sL=52,oL=20,eL=86)),(t0-.05,pose(x=PX,y=PY,yaw=180,tx=-2,nx=-13,nz=-3,ny=3,sR=64,oR=18,eR=92,sL=52,oL=20,eL=86),.4,'ez')],seed=3,vie=.35); Ws=anime(c,au_sol(c,Ps)); cire_plume(c,n); c.ob['head']['waxz']=.12; P.face(c,dit(X,'g13',OE_(mouth='line',mw=.12,gy=.3,openL=1.12,openR=1.12,brow=.14,ba=-20,tear=.9),(),((te+.02,dict(mouth='wavy',mw=.12,tear=1.3)),)))
    h=np.mean([(w['head']@np.array([0,0,.2,1.]))[:3] for w in Ws],axis=0); P.camk([(0,(.05,15.62,1.24),tuple(h+[0,0,.03]),40,0),(D_,(.05,15.62,1.24),tuple(h+[0,0,.03]),40,0)],foc=tuple(h+[0,.25,0]),fs=2.0,hand=0.); froid(P,((9,'#ffc27a',(.5,15.7,1.75),.10),(20,'#8fb0ff',(1.7,15.6,2.5),.4),(16,'#8fb0ff',(-1.6,14.8,2.6),.4))); finition(P); return P
# ------------------------------------------------------------------ o45 : son anneau passe de sa bougie à celle de Plume ; la cire tombe
def eclats_cire(P,pts,t0,seed=5,n=10,k=1.):
    M('cireE','#f2e4c4',rough=.35,coat=.3,wax=False); [pierres(P,t0+.05*i,tuple(p),n,(.5,2.0),.95,(.020*k,.060*k),seed=seed+i,rayon=.12,mat='cireE',nom='ecl%d_%d'%(seed,i)) for i,p in enumerate(pts)]
def o45(X):
    D_=X.dur; tp=.55; tq=1.40; P=rue_nord(X); n=P.n; m=maman_nue(P,X,e=12.); KY=14.84; q=lambda **k: cape_pose(**{**dict(x=.0,y=KY,tx=14,nx=4,hz=-.32,gR=46,kR=84,gL=40,kL=78,sL=40,oL=10,eL=50,sR=20,oR=12,eR=40),**k}); tete_m=(-.06,-.06,1.42); Ps=suite(m,n,[(0,q(nz=0)),(.05,q(ikL=(.20,-.10,1.30),elL=(.9,.1,-.3)),.36,'ez'),(tp+.12,q(tx=18,ikL=(.24,-.58,.60),elL=(.9,.1,-.5)),.62,'ez'),(tq+.12,q(tx=16,ikL=(.26,-.52,.44),elL=(.9,.1,-.5),nz=-12,ny=5),.4,'ez')],seed=2,vie=.6); Wm=anime(m,Ps); P.face(m,visage(dict(mouth='smile',sm=.5,mw=.16,ba=-12,brow=.08,gy=-.2,tear=.8),None,(tp+.2,),((tq,dict(sm=.8,mw=.18,gy=-.3)),)))
    c=plume_nu(P,e=9.,taille=.30,vals=lambda t: .72+.10*math.sin(t*23)+.85*max(0,1-abs(t-tq-.10)/.18)+.45*ease(t,tq,tq+.2)); K=[(0,pose(x=PX,y=PY,yaw=180,tx=-4,nx=-10,sR=64,oR=18,eR=92,sL=52,oL=20,eL=86)),(tq+.24,pose(x=PX,y=PY-.06,yaw=180,tx=2,nx=-6,hz=-.07,sR=30,oR=20,eR=60,sL=30,oL=20,eL=60),.35,'back')]; Pp=suite(c,n,K,seed=3,vie=.3); Wp=anime(c,au_sol(c,Pp)); fin=lambda j: {'torso':.10,'armR':.14,'armL':.14,'foreR':.24,'foreL':.24,'handR':.32,'handL':.32}.get(j,.30)
    for j,o in c.ob.items():
        if j not in('head','hair','feather','jaw','tif'): bl.A.prop(o,'wax',[1.12*(1-ease(t,tq+fin(j),tq+fin(j)+.20)) for t in P.t])
    cire_pans(P,c,lambda t: 1.12*(1-ease(t,tq+fin('torso'),tq+fin('torso')+.20)))
    P.face(c,visage(OE_(mouth='line',mw=.12,gy=.5,openL=1.12,openR=1.12,brow=.12,ba=-18,tear=1.),None,(),((tq+.15,dict(mouth='o',mo=.3,mw=.10)),(tq+.60,dict(mouth='smile',sm=.6,mw=.18,ba=-10)))))
    a=bl.obj('annM',bl.mesh('anneauM',torus(.0575,.0085,44,12,'gold'))); B0=lambda i: np.asarray(m.Mb[i])@T(0,0,.062); B1=lambda i: np.asarray(c.Mb[i])@T(0,0,ZA(0)); Ms=[]
    for i,t in enumerate(P.t):
        u=ease(t,.36,tp); w=ease(t,tp+.12,tq-.20); z=ease(t,tq-.20,tq); A,Bb=B0(i)@T(0,0,.26*u),B1(i)@T(0,0,.56*(1-z)); q_=np.eye(4); q_[:3,3]=A[:3,3]*(1-w)+Bb[:3,3]*w+[0,0,.10*math.sin(math.pi*w)]; q_[:3,:3]=(A[:3,:3] if w<.5 else Bb[:3,:3]); Ms.append(q_@RX(16*math.sin(math.pi*w)))
    bl.A.mats(a,Ms); lum_de(P,lambda t: 1.5+22*max(0,1-abs(t-tq-.05)/.16),'#ffd27a',lambda t: Ms[min(n-1,int(round(t*30)))][:3,3]+np.array([-.15,0,.05]),.05,'lann'); fx.braises(90,lambda r,t: tuple(Ms[min(n-1,max(0,int(round(t*30))))][:3,3]+np.array([r.uniform(-.05,.05),r.uniform(-.05,.05),r.uniform(-.03,.03)])),lambda r,p,t: (r.uniform(-.15,.15),r.uniform(-.15,.15),r.uniform(-.25,.15)),n,seed=8,size=(.003,.010),life=(.25,.55),t0=.30); etincelles(P,tq,tuple(Ms[min(n-1,int(tq*30)+1)][:3,3]),40,(0,0,.6),1.2,(.4,2.),(.3,.7),seed=3,r=.003)
    pt=lambda j,o: (Wp[min(n-1,int((tq+.2)*30))][j]@np.array([*o,1.]))[:3]; eclats_cire(P,[pt('torso',(.0,-.18,.45)),pt('armR',(0,0,-.1)),pt('armL',(0,0,-.1)),pt('foreR',(0,0,-.1)),pt('handR',(0,0,-.05)),pt('torso',(0,-.18,.15))],tq+.10)
    hm=P.pts(Wm,'head',(0,0,.2),2.); hp=P.pts(Wp,'head',(0,0,.2),2.); mi=lambda t: (hm(t)+hp(t))/2; P.camk([(0,(-1.62,12.62,1.77),lambda t: mi(t)+[.02,0,.28],42,3),(tp+.2,(-1.76,12.68,1.82),lambda t: mi(t)+[.02,0,.33],42,0,'ez'),(tq,(-1.88,12.98,1.80),lambda t: mi(t)+[.02,0,.29],42,-1,'ez'),(D_,(-1.80,13.02,1.90),lambda t: mi(t)+[.02,.03,.28],41,-2,'ez')],foc=lambda t: mi(t)+[-.1,-.1*ease(t,tp,tq),.1],fs=3.2,hand=.4); froid(P,((54,'#8fb0ff',(1.5,14.0,3.2),.5),(46,'#8fb0ff',(-.9,16.2,3.0),.5),(30,'#ffc890',(-1.5,12.7,1.6),.4))); finition(P); return P
# ------------------------------------------------------------------ o46 : « C'est toi… qui m'as soufflé la réponse. »
def o46(X):
    t0=X.w('g14'); tq=X.w('g14','qui'); te=X.w('g14',end=True); D_=X.dur; P=rue_nord(X); n=P.n; c=plume_un(P,taille=.34,e=13.); q=lambda **k: pose(**{**dict(x=PX,y=PY,yaw=180),**k}); Ps=suite(c,n,[(0,q(tx=2,nx=-8,nz=4,sR=30,oR=20,eR=60,sL=30,oL=20,eL=60)),(t0+.05,q(tx=6,nx=-10,nz=-5,ny=4,sR=40,oR=16,eR=80,sL=30,oL=20,eL=60),.35,'ez'),(tq-.05,q(tx=10,nx=-10,nz=4,ny=-6,sR=74,oR=4,eR=104,sL=40,oL=20,eL=70),.35,'ez'),(te,q(tx=8,nx=-6,nz=-3,ny=5,sR=78,oR=2,eR=108,sL=40,oL=20,eL=70),.35,'ez')],seed=3,vie=.7); Ws=anime(c,au_sol(c,Ps)); P.face(c,dit(X,'g14',OE_(mouth='smile',sm=.4,mw=.15,gy=.35,openL=1.08,openR=1.08,brow=.12,ba=-18,tear=1.),(t0+.75,),((tq,dict(ba=-12,brow=.08)),(te+.04,dict(mouth='smile',sm=.9,mw=.2,happy=1.,tear=1.4)))))
    m=maman_nue(P,X,e=7.); Pm=suite(m,n,[(0,cape_pose(x=.10,y=MY-.36,tx=12,nx=4,hz=-.32,gR=46,kR=84,gL=40,kL=78,sL=50,oL=8,eL=50,sR=20,oR=12,eR=40))],seed=2,vie=.5); Wm=anime(m,Pm); P.face(m,visage(dict(mouth='smile',sm=.6,mw=.16),None,()))
    hd=P.pts(Ws,'head',(0,0,.2),1.8); P.camk([(0,(-.62,15.95,1.30),lambda t: hd(t)+[-.03,0,.06],41,-3),(tq,(-.56,15.75,1.28),lambda t: hd(t)+[.01,0,.06],40,0,'lin'),(D_,(-.50,15.50,1.26),lambda t: hd(t)+[.05,0,.05],38,2,'lin')],foc=lambda t: hd(t)+[0,.25,0],fs=2.2,hand=.35); froid(P,((14,'#ffc27a',(-.9,15.6,1.7),.14),(26,'#8fb0ff',(-2.0,14.6,2.6),.4))); finition(P); return P
# ------------------------------------------------------------------ o47 : « Bonne nuit, mon cœur. »
def o47(X):
    t0=X.w('z03'); tm=X.w('z03','mon'); te=X.w('z03',end=True); D_=X.dur; P=rue_nord(X,foule_=False); n=P.n; v=lambda t: 1-.42*ease(t,t0,te)+.10*math.sin(t*21)*(1+ease(t,tm,te)); m=creer_maman(P,taille=.21,e=11.,size=[max(.15,v(t)) for t in P.t]); fx.lumiere(m.ex['lum'],[11*max(.1,v(t)) for t in P.t]); q=lambda **k: cape_pose(**{**dict(y=MY-.36,tx=12,nx=4,hz=-.32,gR=46,kR=84,gL=40,kL=78,sL=70,oL=6,eL=44,sR=20,oR=12,eR=40),**k}); Pm=suite(m,n,[(0,q(nz=-4,ny=4)),(t0+.05,q(tx=14,nx=8,nz=5,ny=-6),.6,'ez'),(tm,q(tx=16,nx=10,nz=-3,ny=8),.5,'ez')],seed=2,vie=.7); Wm=anime(m,Pm); P.face(m,dit(X,'z03',dict(mouth='smile',sm=.7,mw=.17,ba=-10,brow=.07,gy=-.30,tear=1.),(t0-.12,),((t0,dict(tear=1.)),(tm,dict(openL=.80,openR=.80,ba=-14)),(te+.05,dict(mouth='smile',sm=.9,mw=.18,openL=.72,openR=.72,tear=1.4)))))
    c=plume_un(P,taille=.30,e=5.); Pp=suite(c,n,[(0,pose(x=PX+.06,y=PY-.12,yaw=180,tx=8,nx=-8,sR=78,oR=2,eR=108,sL=40,oL=20,eL=70))],seed=3,vie=.4); anime(c,au_sol(c,Pp)); P.face(c,visage(OE_(mouth='line'),None,()))
    hd=P.pts(Wm,'head',(0,0,.2),1.6); P.camk([(0,(-.86,PY-.12,1.38),lambda t: hd(t)+[-.03,0,.10],40,2),(D_,(-.64,PY+.05,1.36),lambda t: hd(t)+[-.01,0,.08],38,-1,'lin')],foc=lambda t: hd(t)+[0,-.22,0],fs=2.2,hand=.3); froid(P,((44,'#8fb0ff',(-1.0,MY+1.1,2.9),.5),(50,'#8fb0ff',(1.1,MY+.9,3.1),.5),(26,'#ffcf9c',(-1.15,PY+.45,1.50),.50)),sauf=murs(P)); finition(P); return P
# ------------------------------------------------------------------ o48 : sa flamme s'éteint ; elle devient de cire, en souriant ; noir
def o48(X):
    D_=X.dur; te=.62; tn=D_-.75; P=rue_nord(X,foule_=False); n=P.n; v=lambda t: (.58+.10*math.sin(t*21)+.35*max(0,1-abs(t-te+.10)/.10))*(1-ease(t,te-.03,te+.06)); m=creer_maman(P,taille=.21,e=11.,size=[max(1e-3,v(t)) for t in P.t]); fx.lumiere(m.ex['lum'],[max(0.,11*v(t)) for t in P.t]); bl.A.hide(bpy.data.objects['maman_f0'],[1. if v(t)>.01 else 0. for t in P.t]); q=lambda **k: cape_pose(**{**dict(y=MY-.36,tx=16,nx=10,nz=-3,ny=8,hz=-.32,gR=46,kR=84,gL=40,kL=78,sL=70,oL=6,eL=44,sR=20,oR=12,eR=40),**k}); Pm=suite(m,n,[(0,q()),(te-.30,q(tx=6,nx=0,nz=-20,ny=3,hz=-.24),.78,'ez')],seed=2,vie=0.,resp=0.); Wm=anime(m,Pm); P.face(m,visage(dict(mouth='smile',sm=.9,mw=.18,openL=.72,openR=.72,ba=-12,brow=.07,gy=-.3,tear=1.4),None,(),((te+.18,dict(openL=0.,openR=0.,sm=1.)),)))
    for o in m.ob.values(): o['waxz']=float(m.H+.35); o['waxh']=float(m.H+.35)
    or_={'footR':0,'footL':0,'shinR':.06,'shinL':.06,'legR':.12,'legL':.12,'root':.15,'torso':.20,'robe':.16,'handR':.18,'handL':.18,'foreR':.26,'foreL':.26,'armR':.32,'armL':.32}; [bl.A.prop(o,'wax',[1.14*ease(t,te+.10+1.5*or_.get(j,.44),te+.42+1.5*or_.get(j,.44)) for t in P.t]) for j,o in m.ob.items()]
    nuee(P,9,lambda r,t: (np.asarray(m.Mb[min(n-1,int(round(t*30)))])@np.array([r.uniform(-.008,.008),r.uniform(-.008,.008),.20+r.uniform(0,.03),1.]))[:3],lambda r,p,t: (r.uniform(-.05,.05),r.uniform(-.05,.05),r.uniform(.22,.40)),te,te+.42,seed=5,size=(.016,.030),grow=2.4,life=(.7,1.2),mat='fumeeb',op=.42,drag=.97); ta=te+.85; c=plume_un(P,taille=.34,e=13.); Pp=suite(c,n,[(0,pose(x=PX+.06,y=PY-.12,yaw=180,tx=8,nx=-10,sR=78,oR=2,eR=108,sL=40,oL=20,eL=70)),(te+.12,pose(x=PX+.06,y=PY-.12,yaw=180,tx=-2,nx=-14,sR=50,oR=20,eR=70,sL=50,oL=20,eL=70),.3,'ez'),(ta,pose(x=PX+.09,y=MY-1.17,yaw=192,tx=10,nx=2,nz=44,ny=-10,hz=-.40,gR=62,kR=112,gL=56,kL=106,sR=92,oR=26,eR=36,sL=80,oL=26,eL=44),.66,'ez')],seed=3,vie=.6); [p.__setitem__('j',{**(p.get('j') or {}),'feather':RX(-58*ease(t,te,ta))@RY(16*ease(t,te,ta))}) for t,p in zip(P.t,Pp)]; Wp=anime(c,au_sol(c,Pp)); bl.A.mats(c.ex['boug'],[T(-.04*ease(t,ta-.50,ta+.10),-.40*ease(t,ta-.50,ta+.10),.02*ease(t,ta-.50,ta+.10))@np.asarray(m_) for t,m_ in zip(P.t,c.Mb)]); P.face(c,visage(OE_(mouth='wavy',mw=.14,tear=1.4,brow=.14,ba=-20,gy=.3),None,(),((ta+.05,dict(openL=0.,openR=0.)),(ta+.5,dict(mouth='smile',sm=.7,mw=.16)))))
    hd=P.pts(Wm,'head',(0,0,.2),1.6); hq=P.pts(Wp,'head',(0,0,.2),1.6); fi_=hd(D_)*.55+hq(D_)*.45; mi=lambda t: hd(t)*(1-ease(t,ta-.30,ta+.50))+fi_*ease(t,ta-.30,ta+.50); P.camk([(0,(-.64,PY+.05,1.36),lambda t: hd(t)+[-.01,0,.08],38,-1),(te+.10,(-.80,PY+.0,1.38),lambda t: hd(t)+[-.02,0,.06],39,0,'ez'),(te+1.20,(-1.30,PY+.34,1.62),lambda t: mi(t)+[0,-.05,.10],46,1,'ez'),(D_,(-1.74,PY-.02,1.74),lambda t: mi(t)+[0,-.07,.09],47,0,'lin')],foc=lambda t: hd(t)+[0,-.22,0],fs=3.,hand=.3); froid(P,((lambda t: 40*(1-.35*ease(t,te,te+1.)),'#8fb0ff',(-1.0,MY+1.1,2.9),.5),(lambda t: 46*(1-.35*ease(t,te,te+1.)),'#8fb0ff',(1.1,MY+.9,3.1),.5)),sauf=murs(P)); P.gf=lambda t: dict(fade=1-ease(t,tn,D_-.08)); P._gf0=True; finition(P); return P

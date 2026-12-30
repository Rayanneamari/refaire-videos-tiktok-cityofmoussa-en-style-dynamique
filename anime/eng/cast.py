"""La distribution : Plume, Yvon, le Souffleur, et les habitants."""
from rig import *
def ring_rr(w,d,z,r=.05,n=6):
    """anneau rectangulaire arrondi (pour passepoils autour des blocs)"""
    P=np.array(rrect(0,0,w,d,r,n).exterior.coords)[:-1]; return np.stack([P[:,0],P[:,1],np.full(len(P),z)],1)
def pip(w,d,z,r=.05,t=.0075,mat='gold'): return tube(ring_rr(w,d,z,r),t,8,mat,closed=True)
def boots(c,x_,w=.265,d=.36,top='pants',bm='boot',knee=.24,foot=.26,cuff=True,toe=None):
    for D in 'RL':
        c.add('leg'+D,soft(w*.955,d*.80,knee+.10,.065,top,10,(.004,.004,0)).at(0,0,-knee/2+.01)); h=foot
        c.add('shin'+D,soft(w*.93,d*.77,h*.62+.06,.055,top,10).at(0,0,-h*.31+.03)); z=-h; ca=.42*h; c.off['foot'+D]=np.array([0,0,-h+ca]); c.chev=ca
        G=[soft(w,d*.84,h*.52,.055,bm,12).at(0,.005,z+h*.32),soft(w*1.02,d*1.02,h*.40,.06,bm,12,fn=lambda p: np.stack([p[:,0],p[:,1],np.where(p[:,2]>0,p[:,2]*(1-.35*np.clip((-p[:,1]-.02)/(d*.5),0,1)),p[:,2])],1)).at(0,-.045,z+h*.20),box(w*1.05,d*1.05,.035,.014,2,'sole').at(0,-.045,z+.018)]
        if cuff: G+=[soft(w*1.07,d*.90,.055,.024,bm,8).at(0,.005,z+h*.58),pip(w*1.09,d*.92,z+h*.58,.05,.006)]
        if toe: G.append(soft(w*.92,d*.30,h*.27,.045,toe,10).at(0,-.045-d*.40,z+h*.17))
        c.add('foot'+D,*[g.at(0,0,h-ca) for g in G])
def spikes(rnd,n,fn,mat='hair'):
    return [lock(*fn(i,rnd),mat=mat) for i in range(n)]
def featherm(L=.30,W=.095,mat='feather',nt=112,nu=9,seed=6):
    """plume : des barbes en relief qui montent de la tige vers les bords, trois fentes par côté, bord finement effrangé ; base en 0, monte en z, se courbe vers -x"""
    r=np.random.default_rng(seed); t=np.linspace(0,1,nt); u=np.linspace(0,1,nu); G=[]; f=lambda x: 1.12*x*(1-2.0*x)
    for s in (-1,1):
        w=W/2*np.sin(np.pi*np.clip(t*.93+.05,0,1))**.72*(1-.15*t)*(1+r.uniform(-.045,.045,nt)+.030*(np.arange(nt)%2))
        for k,q in ((.27,.46),(.49,.52),(.72,.44)): w*=1-q*np.exp(-((t-k-.035*s-r.uniform(-.02,.02))/.0105)**2)
        cr=(np.arange(nt)%2)*1.; ton=r.uniform(.94,1.,nt); X=np.abs(w)[:,None]*u[None]; Z=(t*L)[:,None]+f(X); ep=.0042*(1-u)**.8+.0007
        for face in (-1,1):
            Y=face*(ep[None]+.0011*(cr*2-1)[:,None]*u[None]**.5)+.013*u[None]**2; V=np.stack([s*X,Y,Z],-1).reshape(-1,3); i=np.arange(nt*nu).reshape(nt,nu); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,1:].ravel(),i[1:,:-1].ravel(); T_=np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]); T_=T_[:,::-1] if s*face>0 else T_
            g=ton[:,None]*(1-(1-cr)[:,None]*(.05+.20*u[None]))*(1-.10*(1-u[None])**3); C=np.stack([g,g*(1-.025*u[None]),g*(1-.060*u[None])],-1).reshape(-1,3); G.append(Mesh(V,np.zeros_like(V),np.stack([s*X,Z],-1).reshape(-1,2),T_,mat,c=C).smooth())
    z=np.linspace(-.05,L*.985,26); G.append(tube(np.stack([np.zeros(26),np.full(26,-.0030),z],1),np.interp(z,[-.05,0,L],[.0078,.0082,.0022]),10,'featherv')); m=join(G)
    def bend(p): k=p[:,2]/L; return np.stack([p[:,0]-.085*np.clip(k,0,2)**2,p[:,1]-.02*np.sin(k*3),p[:,2]-.02*k**2],1)
    q=Mesh(bend(m.v.astype(float)),m.n,m.uv,m.t,c=m.c,sl=m.s,mats=m.mats); return q
def matchbox(w=.17,d=.09,h=.13):
    return join([soft(w,d,h,.012,'boxr',6),box(w*.86,.004,h*.70,.002,1,'boxl').at(0,-d/2-.001,0),box(.004,d*.8,h*.86,.002,1,'striker').at(w/2+.001,0,0),box(.004,d*.8,h*.86,.002,1,'striker').at(-w/2-.001,0,0)])
def candle_plume(n=10):
    """la bougie de Plume retournée : lisse, sans mèche, n anneaux d'or (celui qui manque est du côté de la flamme, en bas)"""
    r=.060;h=.40; return join([lathe([(0,0),(r,0,.004),(r,h,.014),(0,h)],36,'wax')]+[torus(r+.0010,.0052,40,10,'gold').at(0,0,.082+i*.0285) for i in range(10-n,10)])
def plume(c,apron=False):
    M('boxr','#c8352c',rough=.55,wax=True); M('striker','#4a2b24',rough=.9,wax=True)
    if 'boxl' not in mats.TXA: Tx('boxl',tex.label(['ALLUMETTES','DE CIREBOURG'],256,160,'#f6e6bd','#b52a22',font='LilitaOne-Regular.ttf' if os.path.exists(tex.FONT+'LilitaOne-Regular.ttf') else 'Montserrat.ttf',border='#b52a22',bw=8))
    M('boxl','#ffffff',rough=.6,tex='boxl',uvs=(1/.146,1/.091),wax=True)
    c.std(leg=.50,hipx=.145,tor=.565,shx=.375,shz=.485,arm=.52,elb=.25,knee=.24); c.H=1.55; rnd=random.Random(5)
    # tête
    c.headskin('skin1',.50,.46,.47,face=dict(irisc='#8a4a14',iris2='#ffb63a',browc='#43261a',freck=.6)); c.add('head',cyl(.10,.10,.01,20,'skin1').at(0,.01,-.06))
    c.add('head',soft(.530,.385,.23,.10,'hair',14,(.0,.0,.03)).at(0,.055,.385),soft(.520,.20,.44,.09,'hair',14).at(0,.160,.27))
    H=[]
    for i,(x,l,dx,r) in enumerate(((-.235,.175,-.045,.050),(-.185,.120,-.05,.054),(-.120,.112,-.045,.056),(-.055,.135,-.03,.056),(.015,.095,.045,.056),(.080,.118,.05,.056),(.145,.108,.055,.056),(.200,.135,.05,.052),(.240,.175,.035,.050))):       # frange : laisse voir les sourcils
        H.append(lock((x*.92,-.150,.485),(x+dx*.35,-.283,.485),(x+dx,-.262,.465-l),r,'hair',11,8,.55))
    n=92; ce=np.array([0,.035,.30])
    for i in range(n):                                                        # masse en pics, balayée vers l'arrière
        zz=1-1.02*(i+.5)/n; a=i*2.39996+rnd.uniform(-.25,.25); k=math.sqrt(max(0,1-zz*zz)); d=np.array([k*math.cos(a),k*math.sin(a),zz])
        if d[1]<-.50 and d[2]<.66: continue
        ro=ce+d*np.array([.205,.185,.195]); rad=np.array([d[0],d[1],0]); rad=rad/max(.15,np.linalg.norm(rad)); up=max(0,d[2]); L=rnd.uniform(.16,.235)*(1.12 if up>.6 else 1.)
        fl=d*.50+rad*(.35+.35*(1-up))+np.array([.10,.42,.0])*up+np.array([0,.12,-1.0])*(1-up)**1.4*1.05+np.array([rnd.uniform(-.2,.2),rnd.uniform(-.12,.12),rnd.uniform(.05,.35)*up])+np.array([np.sign(d[0]+.03)*.55,.35,.45])*max(0,-d[1])*up; fl/=np.linalg.norm(fl)
        H.append(lock(ro,ro+d*.105+fl*L*.35,ro+d*.075+fl*L*1.25,rnd.uniform(.046,.060),'hair',11,10,.62,up=d))
    for x,y,dx,dy,l in ((-.08,-.06,-.13,.03,.22),(.10,-.04,.15,.05,.21),(.01,.05,.03,.13,.25),(-.13,.05,-.18,.09,.19),(.16,.07,.18,.12,.18)):   # cinq grands pics
        H.append(lock((x,y,.46),(x*1.1+dx*.25,y+dy*.2,.46+l*.75),(x+dx,y+dy,.47+l),.058,'hair',11,10,.62))
    for s in (-1,1):                                                          # pattes
        for i,(y,z,l) in enumerate(((-.185,.45,.235),(-.125,.47,.16))): H.append(lock((s*.215,y,z),(s*.312,y-.01,z-.03),(s*.296,y-.04,z-l),.052,'hair',10,8,.6))
    hh=join(H); c.joint('tif','head',(0,0,0)); c.add('tif',tint(hh,lambda v: (.60+.60*np.clip((np.linalg.norm((v-ce)/np.array([1,1,1.05]),axis=1)-.20)/.20,0,1))[:,None]*np.array([1,.96,.92])))
    c.joint('feather','head',(.035,-.085,.545)); c.add('feather',featherm(.33,.115).ry(8).rx(10))
    # cache-oreilles
    band=np.array([(.292*math.cos(a),.0,.235+.375*math.sin(a)) for a in np.linspace(0,math.pi,40)]); c.add('head',ribbon(band,.052,'scarfr',up=(0,1,0),th=.020).at(0,.005,0) if False else tube(band,.017,10,'dsteel',flat=1.).at(0,.005,0))
    for s in (-1,1): c.add('head',soft(.115,.215,.235,.057,'muff',14,(.012,.006,.006)).at(s*.292,.0,.215),lathe([(0,0),(.055,0,.006),(.050,.014,.004),(0,.016)],24,'gold').ry(90*s).at(s*.352,.0,.215),lathe([(0,0),(.034,0,.004),(.030,.012,.004),(0,.014)],20,'scarfr').ry(90*s).at(s*.366,.0,.215))
    # torse : manteau
    tp=lambda p: np.stack([p[:,0]*(1+.05*np.clip(-p[:,2]/.28,-.3,1)-.035*np.clip(p[:,2]/.28,0,1)),p[:,1]*(1+.06*np.clip(-p[:,2]/.28,0,1)),p[:,2]],1)
    c.add('torso',soft(.565,.35,.57,.078,'navy',18,(.0,.012,0),tp).at(0,0,.275)); yf=-.187
    pl=Polygon([(-.175,.47),(.175,.47),(.125,.165),(-.125,.165)]).buffer(.012); c.add('torso',extrude(pl,.012,.006,'navy2').at(0,yf+.004,0),piping([(x,yf-.010,z) for x,z in np.array(pl.exterior.coords)[:-1]],.0065,closed=True))
    for i in range(4):
        z=.425-i*.072; w=.132-i*.012
        for s in (-1,1): c.add('torso',cyl(.0215,.016,.007,18,'seal').rx(90).at(s*w,yf-.008,z),torus(.0135,.0035,16,6,'seal').rx(90).at(s*w,yf-.0245,z))
        c.add('torso',piping([(-w+.02,yf-.014,z),(-w*.5,yf-.017,z-.011),(0,yf-.016,z-.004),(w*.5,yf-.017,z-.011),(w-.02,yf-.014,z)],.0052,n=20),torus(.010,.0045,16,8,'gold').rx(90).at(0,yf-.018,z-.004))
    for s in (-1,1):                                                          # basques devant
        q=Polygon([(s*.035,.13),(s*.292,.13),(s*.318,-.135),(s*.225,-.155),(s*.075,-.105)]).buffer(.014).buffer(-.004); g=join([extrude(q,.030,.010,'navy',back=True),piping([(x,-.031,z) for x,z in np.array(q.exterior.coords)[:-1]],.0062,closed=True)]); c.add('torso',g.rx(-7).at(0,-.172,.005))
        sq=Polygon([(-.17,.13),(.17,.13),(.185,-.14),(-.185,-.14)]).buffer(.012); c.add('torso',join([extrude(sq,.028,.010,'navy',back=True),piping([(-.185,-.03,-.146),(.185,-.03,-.146)],.0062)]).rx(-7).rz(90*s).at(s*.285,0,.005))
        c.joint('tail'+'RL'[s>0],'torso',(s*.135,.165,.135)); q=Polygon([(-.13,.0),(.13,.0),(.150,-.34),(.0,-.40),(-.150,-.34)]).buffer(.012); c.add('tail'+'RL'[s>0],join([extrude(q,.026,.010,'navy',back=True),piping([(x,-.027,z) for x,z in np.array(q.exterior.coords)[:-1]],.0062,closed=True)]).rx(-7).rz(180))
    c.add('torso',soft(.615,.400,.058,.022,'leather',12).at(0,0,.140),box(.085,.022,.078,.010,2,'gold').at(.0,-.204,.140),box(.052,.026,.046,.006,2,'leatherd').at(.0,-.204,.140),box(.008,.030,.05,.003,1,'gold').at(.0,-.206,.140))
    st=smoothpts([(-.235,-.03,.575),(-.225,-.180,.50),(-.05,-.222,.34),(.17,-.220,.20),(.292,-.17,.125),(.325,.0,.085),(.292,.17,.13),(.10,.205,.28),(-.13,.205,.47),(-.235,.10,.56),(-.235,-.03,.575)],60); nrm=st-np.array([0,0,1.])*st[:,2:]; nrm[:,2]+=.12; c.add('torso',ribbon(st,.036,'leather',up=nrm,th=.012))
    c.add('torso',matchbox().rz(78).at(.352,-.01,.055))
    # bras
    for D,s in (('R',-1),('L',1)):
        c.add('arm'+D,soft(.205,.235,.345,.072,'navy',14,(.006,.006,0)).at(0,0,-.095),piping([(s*-.02+s*.108*math.cos(a)*1.02,.124*math.sin(a)*1.03,.018+.055*math.cos(a)) for a in np.linspace(0,2*math.pi,40)[:-1]],.0065,closed=True))
        for k in range(3): c.add('arm'+D,box(.045,.10,.010,.004,1,'gold').ry(s*52).at(s*(.066+k*.013),0,.052-k*.021))
        fl=lambda p: np.stack([p[:,0]*(1+.10*np.clip(-p[:,2]/.14,-.2,1)),p[:,1]*(1+.10*np.clip(-p[:,2]/.14,-.2,1)),p[:,2]],1)
        c.add('fore'+D,soft(.198,.228,.275,.060,'navy',14,fn=fl).at(0,0,-.095),soft(.240,.268,.088,.024,'navy2',12).at(0,0,-.195),pip(.244,.272,-.155,.045),pip(.244,.272,-.236,.045),soft(.190,.212,.045,.018,'shirt',10).at(0,0,-.250),*[cyl(.0115,.010,.004,12,'seal').ry(90*s).at(s*.120,-.04+.08*k,-.196) for k in (0,1)])
        c.add('hand'+D,soft(.172,.192,.165,.062,'mitt',14,(.006,.006,.004)).at(0,0,-.070),soft(.066,.078,.112,.032,'mitt',10).rx(-16).at(s*-.052,-.100,-.045))
    boots(c,None,w=.255,d=.33,top='pants',bm='boot',knee=.24,foot=.26,toe='brass')
    # écharpe : deux tours et le nœud
    a=np.linspace(0,2*math.pi,57)[:-1]; w1=np.stack([.262*np.cos(a),.222*np.sin(a)-.004,.500+.010*np.sin(a*3+.5)+.040*np.sin(a)],1); w2=np.stack([.240*np.cos(a),.205*np.sin(a)-.010,.574+.008*np.sin(a*2+2)+.030*np.sin(a)],1)
    nd=soft(.125,.105,.135,.048,'scarf',10,.008); nd.uv=np.stack([.066*np.arctan2(nd.v[:,0],-nd.v[:,1]),nd.v[:,2]],1).astype(nd.uv.dtype)   # la maille tourne autour du nœud, sans couture étirée
    c.add('torso',tube(w1,.072,16,'scarf',closed=True,flat=.95),tube(w2,.068,16,'scarf',closed=True,flat=.95),nd.rz(12).ry(14).at(.125,-.262,.478))
    c.top=1.76; c.ex['tails']=[(( .13,.205,.60),0),((.02,.215,.585),1)]
def head_candle(c,mesh_=None,flame=True,gap=.10,seed=0,h=.30,r=.052,holderR=None,top=None):
    """bougeoir + bougie qui flottent au-dessus de la tête (objets à part, suivis par ressort)"""
    n=c.name; o=bl.obj(n+'_boug',None); hd=bl.obj(n+'_hold',bl.mesh('holder%.3f'%(holderR or r),holder(holderR or r)),o); cd=bl.obj(n+'_cand',bl.mesh(n+'_candle',mesh_ if mesh_ is not None else candle(h,r,seed)),o); c.ex.update(boug=o,hold=hd,cand=cd,gap=gap,ch=h); top=top if top is not None else getattr(c,'top',c.H); c.ex['top']=top
    if flame: f=bl.obj(n+'_flam',bl.mesh('flame',flame_mesh()),cd,T(0,0,h+.012)); c.ex['flam']=f
    o.matrix_local=bl.MX(T(0,0,top+gap)); return o
# ------------------------------------------------------------------ mains à doigts
def handm(mat,s,curl=25,l=1.,thumb=35,spread=4,cuff=None):
    """main à quatre doigts, paume vers -y, doigts vers -z ; s=+1 main gauche (x>0). curl : flexion"""
    g=[soft(.105*l,.045*l,.105*l,.020*l,mat,8).at(0,0,-.050*l)]
    for i in range(4):
        x=(-.039+.026*i)*l; L=(.066,.074,.070,.056)[i if s<0 else 3-i]*l; a=curl*(1+.08*i); P=[np.array([x,0,-.095*l])]; an=math.radians(a*.6)
        for k in range(3): P.append(P[-1]+np.array([math.sin(math.radians((i-1.5)*spread))*L*.45,-math.sin(an),-math.cos(an)])*L*(.52,.42,.34)[k]); an+=math.radians(a)
        g.append(tube(smoothpts(P,9),[.0135*l]*3+[.0125*l]*3+[.0115*l]*4 if False else np.linspace(.0138,.0108,len(smoothpts(P,9)))*l,10,mat))
    P=[(-s*.045*l,-.005*l,-.030*l),(-s*.078*l,-.022*l*(1+thumb/60),-.062*l),(-s*.082*l,-.040*l*(1+thumb/60),-.100*l)]; g.append(tube(smoothpts(P,9),np.linspace(.0165,.0120,len(smoothpts(P,9)))*l,10,mat)); return join(g)
def drape(poly,surf,off=.012,mat='apron',h=.03,hem=.0065,hemm=None):
    """pièce de tissu posée sur l'avant d'un volume, bord ourlé"""
    from scipy.interpolate import LinearNDInterpolator
    k=surf.n[:,1]<-.05; f=LinearNDInterpolator(surf.v[k][:,[0,2]].astype(float),surf.v[k][:,1].astype(float)); g=_grid(flatpoly(poly,mat),h); y=f(g.v[:,0],g.v[:,2]); y=np.where(np.isnan(y),np.nanmax(y),y)-off; q=Mesh(np.stack([g.v[:,0],y,g.v[:,2]],1),g.n,g.uv,g.t,mat).smooth()
    e=poly.exterior; P=np.array([e.interpolate(d).coords[0] for d in np.linspace(0,e.length,90)[:-1]]); y=f(P[:,0],P[:,1]); y=np.where(np.isnan(y),np.nanmax(y),y)-off+.002; return [q,tube(np.stack([P[:,0],y,P[:,1]],1),hem,8,hemm or mat,closed=True)]
# ------------------------------------------------------------------ Yvon
def horiz(a,b,k=.5,n=64):
    im=np.zeros((n,n,3),np.uint8); im[:]=tex.hx(a); im[int(n*k):]=tex.hx(b); return im
def yvon(c):
    P=lambda n,co,**k: M(n,co,**{**dict(wax=True),**k})
    Tx('marin',horiz('#f6f1e4','#263a72',.60)); P('marin','#ffffff',rough=.85,sheen=.2,tex='marin',bump='weave',bump_k=.35,bump_d=.003,uvs=(1,1/.092)); P('beard','#cf6420',rough=.6,noise=(30,.12)); P('felt','#17161c',rough=.88,sheen=.35,noise=(70,.2)); P('velvet','#2c2836',rough=.6,sheen=.6); P('clog','#d9a052',rough=.45,coat=.25,noise=(9,.12)); P('pantsY','#2c3658',rough=.85,bump='weave',bump_k=.4,bump_d=.004,uvs=9); P('apron','#f2e8d2',rough=.85,sheen=.2,bump='weave',bump_k=.35,bump_d=.003,uvs=7,vary=.12,varys=9); P('nose','#ee8f6c',rough=.45,coat=.1)
    c.std(leg=.42,hipx=.175,tor=.66,shx=.505,shz=.535,arm=.54,elb=.27,knee=.20); c.H=1.60; rnd=random.Random(2)
    c.headskin('skin5',.48,.42,.42,b=.09,face=dict(ew=.185,eh=.215,ex=.36,ey=.10,irisc='#2f6fae',iris2='#9fd8f5',browc='#bf5a1e',bw=.12,blen=.27,brow=-.03,wrinkle=1.,blush=.8,mouth='none',lash=0.))
    c.add('head',cyl(.13,.12,.01,20,'skin5').at(0,.01,-.08),sphere(1,20,'nose',.058,.055,.050).at(0,-.232,.185)); 
    for s in (-1,1): c.add('head',soft(.06,.10,.12,.028,'skin5',8).at(s*.255,.02,.205))
    hb=[]                                                                     # cheveux dans la nuque, favoris
    for i in range(13): x=-.24+i*.04; hb.append(lock((x*.95,.17,.36),(x*1.08,.275,.26),(x*1.12,.25,.02+.04*rnd.random()),.055,'beard',9,8,.6))
    for s in (-1,1):
        for y,z,l in ((-.10,.32,.24),(-.02,.36,.22),(.09,.36,.28)): hb.append(lock((s*.225,y,z),(s*.300,y,z-.05),(s*.275,y-.02,z-l),.050,'beard',9,8,.6))
    c.add('head',soft(.50,.16,.32,.07,'beard',10).at(0,.150,.24),*hb)
    c.add('head',soft(.150,.02,.050,.02,'mouthin',6).at(0,-.205,.085)); P('mouthin','#3a0b10',rough=.5)
    mu=[]                                                                     # moustache
    for s in (-1,1): mu+=[lock((s*.005,-.245,.140),(s*.15,-.305,.150),(s*.300,-.235,.205),.052,'beard',14,10,.72,up=(0,0,1)),lock((s*.02,-.240,.125),(s*.14,-.285,.100),(s*.265,-.225,.130),.044,'beard',12,10,.72,up=(0,0,1))]
    c.joint('mous','head',(0,0,0)); c.add('mous',*mu)
    c.joint('jaw','head',(0,.05,.10)); B=[soft(.46,.24,.24,.085,'beard',14,(0,.015,0)).at(0,-.140,-.125)]
    for r,(z0,L,n,y) in enumerate(((-.145,.20,12,-.235),(-.075,.21,13,-.262),(.000,.20,13,-.262))):
        for i in range(n): x=(-.5+(i+.5)/n)*(.47-.03*r)+rnd.uniform(-.01,.01); k=1-abs(x)*1.5; l=L*rnd.uniform(.85,1.2)*(1+.25*k); w=rnd.uniform(-.035,.035); B.append(lock((x,y+.045,z0+.02),(x*1.06+w,y-.055*k-.01,z0-l*.45),(x*(.88-.10*r)-w*.6,y+.005,z0-l),rnd.uniform(.034,.043),'beard',12,8,.66,tip=.03))
    for s in (-1,1):
        z=-.24; x=s*.105
        for k in range(5): B.append(sphere(1,14,'beard',.036-.002*k,.034-.002*k,.034).uvs(.036).ry(s*(18 if k%2 else -18)).at(x+s*.006*(k%2),-.285+.004*k,z-.046*k))
        B+=[torus(.024,.010,18,8,'brass').at(x,-.268,z-.215),lock((x,-.268,z-.215),(x,-.275,z-.25),(x+s*.01,-.268,z-.29),.024,'beard',8,8,.8)]
    B=[join(B)]; v=B[0].v; u=np.clip((-.12-v[:,2])/.38,0,1); v[:,1]-=.050*np.clip((-.02-v[:,2])/.09,0,1)+.105*u*u*(3-2*u)      # la barbe se couche sur la bedaine au lieu d'y entrer
    k=np.round(v[:,0]/.035).astype(int)*1000+np.round(v[:,2]/.035).astype(int); o=np.lexsort((v[:,1],k)); c.barbe_pts=v[o][np.r_[True,np.diff(k[o])!=0]].astype(float)       # points de devant, pour la garder hors du torse (jeu.barbe_dehors)
    c.add('jaw',tint(join(B),lambda v: (.82+.30*np.clip((-v[:,1]-.12)/.15,0,1))[:,None]*np.array([1,1,1])))
    # chapeau rond à rubans
    c.joint('hat','head',(0,.015,.385)); c.add('hat',lathe([(0,.165),(.215,.165,.02),(.238,.150,.02),(.246,.02,.02),(.250,.0),(.330,-.012,.03),(.395,.020,.02),(.418,.062,.012),(.408,.066,.006),(.380,.034,.02),(.325,.006),(.26,.016)][::-1],44,'felt'),lathe([(.250,.012),(.2535,.014,.002),(.2475,.070,.002),(.242,.070)],44,'velvet'),box(.062,.012,.060,.008,2,'silver').at(.02,-.252,.041),box(.036,.016,.034,.004,1,'velvet').at(.02,-.252,.041))
    for s in (-1,1): c.add('hat',ribbon(smoothpts([(s*.03,.245,.05),(s*.045,.285,-.02),(s*.065,.300,-.16),(s*.095,.330,-.30),(s*.105,.355,-.42)],16),.058,'velvet',up=(0,1,.2),th=.006))
    # torse : bedaine
    def bel(p): z=p[:,2]; k=np.exp(-((z+.13)/.23)**2); fr=np.clip(-p[:,1]/.25,0,1); return np.stack([p[:,0]*(1+.05*k),p[:,1]*(1+.34*k*fr),z],1)
    c.add('torso',soft(.80,.50,.66,.15,'marin',26,(.02,.02,0),bel).at(0,0,.33))
    sh=soft(.80,.50,.66,.15,'apron',44,(.02,.02,0),bel).at(0,0,.33); bp=Polygon([(-.215,.545),(.215,.545),(.300,.255),(-.300,.255)]).buffer(.016); c.add('torso',*drape(bp,sh,.014,'apron'))
    for s in (-1,1): c.add('torso',ribbon(smoothpts([(s*.205,-.262,.545),(s*.215,-.225,.625),(s*.205,-.06,.672),(s*.16,.16,.655),(s*.02,.272,.44),(s*-.12,.268,.30)],30),.045,'apron',up=np.array([smoothpts([(0,-1,.1),(0,-.9,.6),(0,0,1),(0,.6,.8),(0,1,.1),(0,1,.0)],30)[i] for i in range(31)]) if False else (0,-.3,1),th=.010))
    c.add('torso',ribbon(ring_rr(.835,.545,.265,.17,8),.040,'apron',up=np.concatenate([ring_rr(1,1,0,.3,8)]),th=.010) if False else tube(ring_rr(.845,.555,.262,.18,8),.013,8,'apron',closed=True,flat=1.))
    # jupe du tablier : un tissu posé sur la bedaine, qui pend à la verticale sous son point le plus avancé
    from scipy.interpolate import LinearNDInterpolator,NearestNDInterpolator
    from scipy.ndimage import gaussian_filter
    k=sh.n[:,1]<-.05; A_,B_=sh.v[k][:,[0,2]].astype(float),sh.v[k][:,1].astype(float); f1,f2=LinearNDInterpolator(A_,B_),NearestNDInterpolator(A_,B_); nu,nv=73,45; s_=lambda a,b,x: (lambda q: q*q*(3-2*q))(np.clip((x-a)/(b-a),0,1))
    u=np.linspace(-1,1,nu)[:,None]; v=np.linspace(0,1,nv)[None,:]; x=u*(.352+.030*v)*(1-.05*s_(.86,1.,v)*np.abs(u)**8); z=.288+(-.222+.030*u**2+.055*np.abs(u)**16-.288)*v
    y=f1(x,z); y=np.where(np.isnan(y),f2(x,z),y)-.026; y=gaussian_filter(np.minimum.accumulate(y,axis=1),1.1,mode='nearest')-.009*np.sin(x*34+.6)*s_(.40,1.,v)-.034*s_(.42,1.,v)*(1+1.1*u*u)
    G_=np.stack([x,y,z],-1); V_=np.concatenate([G_.reshape(-1,3),G_.reshape(-1,3)+[0,.011,0]]); I_=np.arange(nu*nv).reshape(nu,nv); a_,b_,c_,d_=I_[:-1,:-1].ravel(),I_[1:,:-1].ravel(),I_[1:,1:].ravel(),I_[:-1,1:].ravel(); T_=np.concatenate([np.stack([a_,d_,b_],1),np.stack([b_,d_,c_],1)]); T_=np.concatenate([T_,T_[:,::-1]+nu*nv])
    bo=np.concatenate([G_[:,0],G_[-1,1:],G_[-2::-1,-1],G_[0,-2:0:-1]])+[0,.004,0]; c.add('torso',Mesh(V_,np.zeros_like(V_),np.concatenate([G_[...,[0,2]].reshape(-1,2)]*2),T_,'apron').smooth(),tube(bo,.0075,8,'apron',closed=True))
    yp=float(y[nu//2-14:nu//2+15,int(nv*.32):int(nv*.60)].min())-.003; c.add('torso',soft(.30,.018,.13,.008,'apron',8).rx(3).at(.0,yp,.055),piping([(-.15,yp-.012,.118),(.15,yp-.012,.118)],.005,'s_rouge2')); P('s_rouge2','#c93a30',rough=.6)
    # bras : manches retroussées, avant-bras nus
    for D,s in (('R',-1),('L',1)):
        c.add('arm'+D,soft(.255,.285,.36,.095,'marin',16,(.01,.01,0)).at(0,0,-.085),soft(.270,.300,.075,.034,'marin',12).at(0,0,-.235))
        c.add('fore'+D,soft(.195,.215,.31,.075,'skin5',14,(.010,.012,0)).at(0,0,-.115),soft(.170,.190,.10,.045,'skin5',10).at(0,0,-.245),torus(.095,.012,28,10,'brass').sc(1,1.12,1).at(0,0,-.225))
        c.add('hand'+D,soft(.185,.200,.165,.062,'skin5',14,(.008,.008,.004)).at(0,0,-.070),soft(.070,.082,.115,.034,'skin5',10).rx(-16).at(s*-.055,-.105,-.045))
    boots(c,None,w=.285,d=.37,top='pantsY',bm='clog',knee=.20,foot=.22,cuff=False)
    c.top=1.70
def _grid(m,h):
    """redécoupe les triangles plus longs que h (pour pouvoir les courber)"""
    V,N,U,C,t,s=[m.v.astype(float)],[m.n],[m.uv],[m.c],m.t.astype(np.int64),m.s; v=V[0]; n,u,c=m.n,m.uv,m.c
    for _ in range(9):
        e=np.stack([np.linalg.norm(v[t[:,(i+1)%3]]-v[t[:,i]],axis=1) for i in range(3)],1); k=e.max(1)>h
        if not k.any(): break
        i=e[k].argmax(1); T_=t[k]; a=T_[np.arange(len(T_)),i]; b=T_[np.arange(len(T_)),(i+1)%3]; d=T_[np.arange(len(T_)),(i+2)%3]; lo,hi=np.minimum(a,b),np.maximum(a,b); key,inv=np.unique(np.stack([lo,hi],1),axis=0,return_inverse=True); inv=inv.reshape(-1); base=len(v); f=lambda q: np.concatenate([q,(q[key[:,0]]+q[key[:,1]])/2]); v,n,u,c=f(v),f(n),f(u),f(c); mi=base+inv; t=np.concatenate([t[~k],np.stack([a,mi,d],1),np.stack([mi,b,d],1)]); s=np.concatenate([s[~k],s[k],s[k]])
    return Mesh(v,n,u,t,c=c,sl=s,mats=m.mats)
# ------------------------------------------------------------------ le Souffleur
def souffleur(c):
    P=lambda n,co,**k: M(n,co,**{**dict(wax=False),**k})
    P('nuit','#1b2147',rough=.72,sheen=.5,sheenc='#6f7fc4',bump='weave',bump_k=.3,bump_d=.003,uvs=9,vary=.12); P('nuit2','#11152f',rough=.7,sheen=.4); P('ruff','#f4f1ee',rough=.7,sheen=.4); P('gant','#f3f1f4',rough=.55,sheen=.3); P('staff','#231a22',rough=.35,coat=.5); P('lip','#c0392f',rough=.3); M('glassL','#ffe9c4',rough=.05,trans=.0,hz=False); M('laiton2','#b9843a',rough=.35,metal=1.,noise=(24,.12))
    c.std(leg=1.22,hipx=.10,tor=.78,shx=.275,shz=.700,arm=.98,elb=.48,knee=.6,wrist=.47); c.H=2.42
    c.headskin('porc',.37,.34,.39,b=.095,zc=.235,rough=.22,coat=.5,face=dict(openL=0,openR=0,lash=2,blush=1.35,mouth='o',mw=.13,mo=.30,my=-.52,browc='#2c2438',bw=.040,blen=.20,brow=.10,ba=-8,ew=.21,irisc='#9fb4d8',iris2='#e8f2ff',ink='#201a2c'))
    c.add('head',cyl(.060,.16,.01,18,'porc').at(0,.0,-.09))
    n=30*8; a=np.linspace(0,2*math.pi,n+1); R=np.linspace(.085,.325,7); V=np.stack([np.stack([r*np.cos(a),r*np.sin(a)*.94,.030*np.cos(a*30)*((r-.085)/.24)**.6-.055*((r-.085)/.24)**2],1) for r in R]); i=np.arange(7*(n+1)).reshape(7,n+1); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); t=np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]); top=Mesh(V.reshape(-1,3),np.zeros((7*(n+1),3)),np.zeros((7*(n+1),2)),t,'ruff'); bot=Mesh(V.reshape(-1,3)-[0,0,.007],np.zeros((7*(n+1),3)),np.zeros((7*(n+1),2)),t[:,::-1],'ruff'); rf=join([top,bot]).smooth()
    c.add('torso',rf.at(0,-.005,.800),rf.rz(6).sc(.86,.86,1.1).at(0,-.005,.840))
    # chapeau : un éteignoir
    c.joint('hat','head',(0,.0,.395)); c.add('hat',lathe([(.300,-.030),(.312,-.026,.006),(.300,.012,.010),(.262,.030,.02),(.150,.420,.05),(.052,.800,.03),(.030,.930,.015),(.036,.955,.012),(.0,.985)],44,'dsteel'),torus(.305,.013,48,10,'silver').at(0,0,-.012),torus(.158,.009,40,8,'silver').at(0,0,.400),torus(.062,.007,30,8,'silver').at(0,0,.770),torus(.070,.012,30,10,'silver').rx(90).at(.300,0,.140),sphere(.016,10,'silver').at(.243,0,.14)); c.add('hat',lathe([(.0,.02),(.288,-.020)],40,'nuit2'))
    # manteau
    c.add('torso',soft(.47,.30,.86,.10,'nuit',18,(.0,.012,0),lambda p: np.stack([p[:,0]*(1-.20*np.clip(-p[:,2]/.40,0,1)),p[:,1]*(1-.08*np.clip(-p[:,2]/.4,0,1)),p[:,2]],1)).at(0,0,.385))
    m,k=60,140; zz=np.linspace(0,1,m); an=np.linspace(0,2*math.pi,k+1); Z=1.36-1.345*zz; r=.165+.030*np.sin(zz*3)+.225*zz**1.5; V=[]
    for q in range(m): f=1+.075*np.cos(an*13+.8*zz[q])*zz[q]**.8+.03*np.cos(an*5+1)*zz[q]; V.append(np.stack([r[q]*f*np.cos(an)*1.06,r[q]*f*np.sin(an)*.86,np.full(k+1,Z[q])+.012*np.cos(an*13)*zz[q]],1))
    V=np.array(V); i=np.arange(m*(k+1)).reshape(m,k+1); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); t=np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]); uv=np.stack([(an*.3)[None].repeat(m,0),Z[:,None].repeat(k+1,1)],-1).reshape(-1,2); c.joint('robe','root',(0,0,0)); c.add('robe',Mesh(V.reshape(-1,3),np.zeros((m*(k+1),3)),uv,t,'nuit').smooth(),tube(V[-1][:-1],.010,8,'silver',closed=True))
    c.add('torso',tube(ring_rr(.420,.315,.115,.10,8),.019,10,'leatherd',closed=True),box(.075,.020,.062,.008,2,'silver').at(0,-.172,.115))
    pl=np.array([V[q][int(k*.75)]+[0,-.004,0] for q in range(m)])                    # ligne de boutons jusqu'en bas
    for q in range(3,m-2,4): c.add('robe',sphere(1,14,'silver',.017,.012,.017).at(*(pl[q]+[0,-.006,0])))
    for q in range(7): c.add('torso',sphere(1,14,'silver',.018,.012,.018).at(0,-.163+.012*(q/6),.700-q*.098))
    pe=[(.02,.800),(.12,.795,.03),(.265,.745,.05),(.345,.640,.05),(.385,.520,.01),(.372,.518,.004),(.330,.640,.05),(.24,.725)]; pq=lathe(pe,90,'nuit2'); pv=pq.v.astype(float); th=np.arctan2(pv[:,1],pv[:,0]); kz=np.clip((.75-pv[:,2])/.23,0,1); pv[:,1]*=.76; pv[:,2]-=.026*kz*np.abs(np.sin(th*9)); c.joint('pel','torso',(0,0,0)); c.add('pel',Mesh(pv,pq.n,pq.uv,pq.t,'nuit2').smooth()); c.add('pel',tube([(.388*math.cos(x),.388*.76*math.sin(x),.516-.026*abs(math.sin(x*9))) for x in np.linspace(0,2*math.pi,181)[:-1]],.006,8,'silver',closed=True))
    for D,s in (('R',-1),('L',1)):
        c.add('arm'+D,soft(.135,.150,.56,.062,'nuit',14).at(0,0,-.215)); fl=lambda p: np.stack([p[:,0]*(1+.42*np.clip(-p[:,2]/.2,0,1)**2),p[:,1]*(1+.55*np.clip(-p[:,2]/.2,0,1)**2),p[:,2]],1)
        c.add('fore'+D,soft(.118,.130,.46,.050,'nuit',16,fn=fl).at(0,0,-.180),pip(.178,.212,-.405,.075,.007,'silver'),soft(.085,.095,.14,.035,'ruff',10).at(0,0,-.420)); c.add('hand'+D,handm('gant',s,62 if D=='R' else 18,1.12,45 if D=='R' else 20))
    # lanterne sur le dos
    c.joint('lant','torso',(0,.420,.18)); L=[lathe([(0,-.05),(.15,-.05,.02),(.235,-.01,.02),(.245,.03,.01),(.215,.045,.01),(0,.045)],36,'laiton2'),lathe([(0,.60),(.215,.60,.01),(.245,.615,.01),(.235,.655,.02),(.13,.74,.05),(.05,.79,.02),(.045,.83,.01),(0,.835)],36,'laiton2'),torus(.055,.010,26,8,'laiton2').rx(90).at(0,0,.885)]
    for q in range(8): x=2*math.pi*q/8; L.append(tube([(.213*math.cos(x),.213*math.sin(x),.04),(.228*math.cos(x),.228*math.sin(x),.32),(.213*math.cos(x),.213*math.sin(x),.605)],.0095,8,'laiton2'))
    L+=[torus(.229,.0085,44,8,'laiton2').at(0,0,z) for z in (.20,.44)]; c.add('lant',join(L).sc(1.32))
    for s in (-1,1):                                       # bretelles de la lanterne : posées sur le manteau, passent sous les bras
        q=smoothpts([(s*.10,.174,.70),(s*.135,.06,.820),(s*.14,-.06,.824),(s*.135,-.160,.735),(s*.125,-.178,.62),(s*.122,-.180,.48),(s*.150,-.174,.37),(s*.224,-.122,.30),(s*.249,.0,.265),(s*.224,.122,.245),(s*.13,.174,.235)],64); nq=np.stack([q[:,0]/.235**2,q[:,1]/.15**2,np.zeros(len(q))],1); nq/=np.linalg.norm(nq,axis=1,keepdims=True); nq[:,2]=3.*np.clip((q[:,2]-.72)/.09,0,1); c.add('torso',ribbon(q,.034,'leatherd',up=nq,th=.012))
def polem(L=2.55):
    """perche à éteindre : cône d'argent au bout, le long de z, tenue à z=0"""
    z0=-.95; z1=L+z0; return join([tube([(0,0,z0),(0,0,z1)],.0155,12,'staff'),sphere(.026,14,'silver').at(0,0,z0),*[torus(.018,.006,20,8,'silver').at(0,0,z) for z in (z0+.10,z1-.30,z1-.12,.35,-.35)],tube(smoothpts([(0,0,z1-.02),(.02,0,z1+.08),(.10,0,z1+.13),(.17,0,z1+.08)],14),.012,10,'silver'),lathe([(.075,-.17),(.079,-.166,.003),(.070,-.14,.01),(.016,.0,.01),(.010,.02,.004),(0,.024)],30,'silver').at(.17,0,z1+.06),lathe([(0,-.155),(.070,-.168)],24,'nuit2').at(.17,0,z1+.06)])

# ------------------------------------------------------------------ les habitants
PAL=dict(terre='#b8573a',moutarde='#d9a03a',sauge='#7f9b72',bleu='#5b7ea6',prune='#7a4668',creme='#efe2c6',foret='#3f6b55',rouille='#a9482a',rose='#d98a8a',ciel='#9cc0d6',brun='#6e4a34',gris='#6d6a78',lilas='#a08ac0',noir='#2f2b38',blanc='#f6f0e4',rouge='#b8332e')
HAIR=dict(noir='#1f1a20',brun='#4a2d1e',chatain='#7a4c2a',blond='#d9a850',roux='#b4511f',gris='#b9b6b8',blanc='#eeeae4')
def _pm(n,c,**k):
    if n not in mats.DEF: M(n,c,**{**dict(wax=True),**k})
    return n
def cl(c): return _pm('cl_'+c,PAL[c],rough=.82,sheen=.25,bump='weave',bump_k=.4,bump_d=.004,uvs=9)
def hr(c): return _pm('hr_'+c,HAIR[c],rough=.6,noise=(26,.12))
def spec(seed):
    r=random.Random(seed*7+1); f=r.random()<.5; ks=list(PAL)
    return dict(skin=r.choice(('skin1','skin2','skin3','skin4','skin5','skin1','skin2')),fem=f,hair=r.choice(('boucles','carre','chignon','nattes','court') if f else ('boucles','court','chauve','court','boucles')),hairc=r.choice(list(HAIR)[:-1]),hat=r.choice((None,None,'foulard','paille','beret') if f else (None,'beret','casquette','paille',None,'melon')),hatc=r.choice(ks),top=r.choice(ks),vest=r.choice((None,'gilet','tablier','chale' if f else 'gilet')),vestc=r.choice(ks),skirt=f and r.random()<.75,botc=r.choice(('noir','brun','gris','foret','prune','bleu')),beard=(not f) and r.random()<.35,glasses=r.random()<.18,w=r.uniform(.9,1.12),h=r.uniform(.92,1.08),face=dict(irisc=r.choice(('#3a2415','#2f5a3a','#2a4f86','#5a3a1a')),iris2=r.choice(('#a8703a','#7fb37a','#8ec3ee','#c9964a')),lash=1. if f else .0,blush=.35 if f else 0,ew=r.uniform(.19,.23),eh=r.uniform(.23,.29)))
def chale_(tw,T0,v,d=.012):
    """châle : anneaux souples autour du buste, toujours d mètres hors du vêtement ; la broche est posée dessus"""
    from scipy.interpolate import PchipInterpolator as Pc
    n=96; m=17; an=np.linspace(0,2*math.pi,n+1); k=np.linspace(0,3,m); K=[0,1,2,3]; R=Pc(K,[.245,.315,.385,.400])(k); Rx=Pc(K,[.182,.300,.385,.400])(k); Z=Pc(K,[T0+.008,T0-.018,T0-.12,T0-.23])(k); w=np.clip(k-1,0,1); w=w*w*(3-2*w)
    V=np.stack([np.stack([Rx[a]*np.cos(an)*(tw/2+.06)/.33,R[a]*np.sin(an)*.62,Z[a]+.035*np.cos(an*2)*min(1,k[a])-.10*w[a]*np.clip(-np.sin(an),0,1)**3],1) for a in range(m)])
    h=np.array([tw/2,.177,(T0+.01)/2]); c0=np.array([0,0,T0/2]); D=V-c0; q=np.abs(D)-(h-.075); o=np.maximum(q,0); L=np.linalg.norm(o,axis=-1); sd=L+np.minimum(q.max(-1),0)-.075; e=d-sd; e=(e+np.sqrt(e*e+.007**2))/2; V=V+np.where(L[...,None]>1e-6,o/np.maximum(L,1e-6)[...,None]*np.sign(D),0)*e[...,None]
    i=np.arange(m*(n+1)).reshape(m,n+1); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); s_=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(V[:,0],axis=0),axis=1))]); uv=np.stack([(an*.33)[None].repeat(m,0),s_[:,None].repeat(n+1,1)],-1).reshape(-1,2)
    f=V[:,3*n//4]; zb=T0-.10; yb=np.interp(-zb,-f[:,2],f[:,1])
    return Mesh(V.reshape(-1,3),np.zeros((m*(n+1),3)),uv,np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]),v).smooth(),tube(V[-1][:-1],.016,8,v,closed=True),sphere(.026,14,'brass',1,.5,1).at(0,yb-.005,zb)
def habitant(c,seed=0,**over):
    q=spec(seed); q.update(over); r=random.Random(seed+99); w,h=q['w'],q['h']; sk=q['skin']; top=cl(q['top']); bot=cl(q['botc']); hc=hr(q['hairc']); P=lambda n,co,**k: _pm(n,co,**k)
    tw=.54*w; c.std(leg=.52*h,hipx=.135*w,tor=.56*h,shx=tw/2+.095,shz=.56*h-.085,arm=.52,elb=.25,knee=.25*h); c.H=1.55*h; T0=.56*h
    q['face'].setdefault('browc',HAIR[q['hairc']]); 
    if q['beard'] and q.get('moustache',True): q['face'].setdefault('mouth','none') if False else None
    c.headskin(sk,.46,.42,.44,b=.08,face=q['face'],px=512); c.add('head',cyl(.10,.12,.01,16,sk).at(0,.01,-.08)); c.add('head',*[soft(.05,.09,.11,.024,sk,6).at(s*.24,.01,.20) for s in (-1,1)])
    H=[]; hs=q['hair']; ce=np.array([0,.03,.27])
    if hs=='boucles':
        for i in range(150):
            zz=1-1.25*(i+.5)/150; a=i*2.39996; k=math.sqrt(max(0,1-zz*zz)); d=np.array([k*math.cos(a),k*math.sin(a),zz]); p=ce+np.clip(d*1.25,-1,1)*np.array([.235,.215,.205])
            if p[1]<-.12 and p[2]<.385: continue
            H.append(sphere(r.uniform(.045,.066),10,hc,rings=7).at(*p))
    elif hs!='chauve':
        H+=[soft(.49,.36,.20,.09,hc,10,(0,0,.03)).at(0,.045,.375),soft(.485,.18,.40 if q['fem'] else .32,.08,hc,10).at(0,.145,.26 if q['fem'] else .31)]
        for i in range(8): x=-.215+i*.0615; H.append(lock((x*.92,-.135,.45),(x*1.05+.02,-.255,.445),(x*1.05+r.uniform(-.05,.05),-.236,.345+r.uniform(-.02,.03)+(.0 if abs(x)<.18 else -.06)),.048,hc,8,8,.55))
        if hs=='court':
            for i in range(34):
                zz=1-1.0*(i+.5)/34; a=i*2.39996; k=math.sqrt(1-zz*zz); d=np.array([k*math.cos(a),k*math.sin(a),zz])
                if d[1]<-.45 and zz<.7: continue
                p=ce+d*np.array([.21,.19,.18]); f=d*.5+np.array([.1,.5,.2]); H.append(lock(p,p+d*.07+f*.04,p+d*.05+f*.13,.055,hc,8,8,.6,up=d))
        if hs=='carre':
            for s in (-1,1):
                for y in (-.14,-.05,.05): H.append(lock((s*.21,y,.42),(s*.275,y-.01,.28),(s*.245,y-.03,.04+r.uniform(0,.04)),.058,hc,9,8,.6))
            for i in range(9): x=-.22+i*.055; H.append(lock((x,.18,.40),(x*1.1,.27,.25),(x*1.05,.235,.01+r.uniform(0,.04)),.056,hc,9,8,.6))
        if hs=='chignon': H+=[sphere(.115,20,hc,1,1,.9).at(0,.10,.555)]+[torus(.075+.018*i,.022,20,8,hc).at(0,.10,.52+.030*i).sc(1) for i in range(3)]
        if hs=='nattes':
            for s in (-1,1): H+=[sphere(.042-.003*k,12,hc,1,1,.95).at(s*(.262+.012*(k%2)),-.03,.16-.062*k) for k in range(6)]+[lock((s*.265,-.03,-.20),(s*.27,-.03,-.24),(s*.268,-.03,-.29),.03,hc,7,8,.8),torus(.024,.010,14,6,'scarfr').at(s*.265,-.03,-.195)]
    else: H+=[lock((s*.22,y,.24),(s*.275,y+.02,.20),(s*.262,y+.06,.13),.045,hc,8,8,.6) for s in (-1,1) for y in (0,.06,.12)]
    if q['beard']:
        H+=[soft(.42,.10,.13,.045,hc,8).at(0,-.185,.035)]+[lock((x,-.215,.07),(x*1.05,-.265,.02),(x*.85,-.235,-.07-.05*(1-abs(x)*4)),.034,hc,8,8,.65) for x in np.linspace(-.18,.18,9)]
    if q.get('moust'):
        H+=[lock((s*.0,-.222,.130),(s*.09,-.265,.140),(s*.19,-.215,.165),.034,hc,10,8,.7) for s in (-1,1)]
    if H: c.add('head',*H)
    if q['glasses']: 
        for s in (-1,1): c.add('head',torus(.066,.0075,28,8,'gold').rx(90).at(s*.092,-.222,.232),tube([(s*.158,-.222,.235),(s*.24,-.15,.245),(s*.245,.0,.245)],.006,6,'gold'))
        c.add('head',tube([(-.026,-.224,.238),(0,-.232,.246),(.026,-.224,.238)],.006,6,'gold'))
    hat=q['hat']; hm=cl(q['hatc']) if hat else None; c.ex['chapeau']=hat
    c.joint('chap','head',(0,0,0))
    if hat=='beret': c.add('chap',soft(.56,.52,.12,.055,hm,12,(.0,.0,.03)).ry(6).at(.02,.02,.505),cyl(.012,.04,.004,8,hm).at(.03,.02,.575))
    if hat=='casquette': c.add('chap',soft(.53,.50,.15,.07,hm,12,(0,0,.035)).at(0,.03,.485),soft(.34,.20,.030,.014,hm,8).rx(10).at(0,-.29,.435))
    if hat=='paille': _pm('paille','#d9b260',rough=.8,noise=(60,.5)); c.add('chap',lathe([(.44,-.01),(.45,.0,.006),(.43,.012),(.26,.018,.02),(.245,.13,.05),(.0,.16)],36,'paille').at(0,.02,.435),lathe([(.262,.02),(.268,.03,.004),(.256,.075,.004),(.25,.075)],36,cl(q['vestc'])).at(0,.02,.435))
    if hat=='melon': c.add('chap',lathe([(.34,.02),(.335,.0,.01),(.25,-.005,.02),(.245,.10,.03),(.17,.22,.08),(0,.25)],36,'pants').at(0,.02,.425),lathe([(.252,.01),(.257,.015,.003),(.252,.055,.003),(.246,.055)],36,cl(q['hatc'])).at(0,.02,.425))
    if hat=='foulard': c.add('chap',soft(.52,.47,.26,.12,hm,12,(0,0,.03)).at(0,.035,.375),lock((0,.24,.33),(.03,.34,.30),(.06,.36,.12),.075,hm,9,8,.5),lock((0,.24,.33),(-.05,.34,.28),(-.05,.35,.10),.070,hm,9,8,.5),sphere(.045,12,hm).at(0,.265,.325))
    if hat=='toque': c.add('chap',lathe([(.235,.0),(.24,.0,.004),(.232,.12,.004),(.23,.12)],32,'shirt').at(0,.02,.43),soft(.60,.56,.22,.10,'shirt',12,(.0,.0,.04)).at(0,.02,.640))
    # corps
    c.add('torso',soft(tw,.33,T0+.01,.075,top,14,(0,.012,0)).at(0,0,T0/2)); yf=-.180
    c.add('torso',torus(.135,.030,28,10,q.get('col') and cl(q['col']) or 'shirt').sc(1,.92,1).at(0,-.005,T0+.005))
    if q['vest']=='gilet':
        v=cl(q['vestc'])
        for s in (-1,1): pg=Polygon([(s*.020,.03),(s*(tw/2-.03),.03),(s*(tw/2-.02),T0-.10),(s*(tw/2-.12),T0-.02),(s*.055,T0*.55)]).buffer(.010); c.add('torso',extrude(pg,.024,.009,v).at(0,yf+.012,0))
        c.add('torso',soft(tw+.026,.30,T0-.04,.07,v,12).at(0,.040,T0/2)); c.add('torso',*[cyl(.0125,.010,.004,12,'brass').rx(90).at(.030,yf-.012,.08+.075*i) for i in range(4)])
    if q['vest']=='tablier':
        sf=soft(tw,.33,T0+.01,.075,top,20,(0,.012,0)).at(0,0,T0/2); a=_pm('apron2','#efe6d0',rough=.85,bump='weave',bump_k=.35,bump_d=.003,uvs=7); c.add('torso',*drape(Polygon([(-.15,T0-.09),(.15,T0-.09),(.20,.03),(-.20,.03)]).buffer(.01),sf,.012,a)); c.add('torso',extrude(Polygon([(-.23,.05),(.23,.05),(.24,-.26),(-.24,-.26)]).buffer(.02),.012,.005,a,back=True).at(0,-.195,0),tube(ring_rr(tw+.02,.36,.05,.08,6),.014,8,a,closed=True))
    if q['vest']=='chale':
        c.add('torso',*chale_(tw,T0,cl(q['vestc'])))
    if q['vest'] in (None,'gilet','chale') : c.add('torso',tube(ring_rr(tw+.012,.345,.035,.08,6),.020,8,'leather',closed=True))
    if q['vest'] is None: c.add('torso',box(.060,.02,.055,.006,1,'brass').at(0,-.195,.035),*[cyl(.0125,.010,.004,12,'shirt').rx(90).at(0,yf-.004,.12+.085*i) for i in range(4)])
    for D,s in (('R',-1),('L',1)):
        aw=.19*q.get('aw',1.); c.add('arm'+D,soft(aw,aw*1.12,.34,.065,top,12,(.005,.005,0)).at(0,0,-.092)); c.add('fore'+D,soft(aw*.96,aw*1.08,.27,.055,top if not q.get('nus') else sk,12).at(0,0,-.095),soft(aw*(1.09 if not q.get('nus') else .99),aw*(1.20 if not q.get('nus') else 1.10),.055,.022,'shirt' if not q.get('nus') else 'leather',8).at(0,0,-.215)); c.add('hand'+D,soft(.158,.172,.150,.055,sk,12,(.005,.005,.004)).at(0,0,-.062),soft(.060,.070,.100,.028,sk,8).rx(-16).at(s*-.048,-.090,-.038))
    if q['skirt']:
        n=90; m=16; an=np.linspace(0,2*math.pi,n+1); L=.40*h; V=[]
        for k in range(m): t=k/(m-1); f=1+.045*np.cos(an*12)*t; V.append(np.stack([(tw/2*.98+.075*t**.8)*np.sign(np.cos(an))*np.abs(np.cos(an))**.75*f,(.175+.085*t**.8)*np.sign(np.sin(an))*np.abs(np.sin(an))**.75*f,np.full(n+1,.045-L*t)],1))
        V=np.array(V); i=np.arange(m*(n+1)).reshape(m,n+1); a0,a1,a2,a3=i[:-1,:-1].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel(),i[:-1,1:].ravel(); uv=np.stack([(an*.25)[None].repeat(m,0),V[...,2]],-1).reshape(-1,2); c.add('torso',Mesh(V.reshape(-1,3),np.zeros((m*(n+1),3)),uv,np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]),bot).smooth(),tube(V[-1][:-1],.012,8,cl(q['vestc']),closed=True))
    boots(c,None,w=.235*w,d=.30,top=bot if not q['skirt'] else 'shirt',bm=r.choice(('boot','leatherd')),knee=.25*h,foot=.27*h,cuff=False)
    c.top=c.H+{None:.13,'toque':.40,'melon':.19,'paille':.13,'beret':.10}.get(hat,.12)+(.13 if hs=='chignon' and not hat else 0)
def costaud(c,**k): habitant(c,seed=3,**{**dict(skin='skin2',fem=False,hair='chauve',hairc='noir',hat=None,top='rouge',vest=None,skirt=False,botc='noir',beard=False,moust=True,glasses=False,w=1.45,h=1.10,aw=1.50,nus=True,face=dict(irisc='#3a2415',iris2='#a8703a',lash=0.,ew=.17,eh=.19,bw=.11,blen=.24,mouth='line',sm=.6)),**k})
def mamie(c,**k): habitant(c,seed=8,**{**dict(skin='skin1',fem=True,hair='chignon',hairc='blanc',hat=None,top='prune',vest='chale',vestc='lilas',skirt=True,botc='foret',beard=False,glasses=True,w=.95,h=.84,face=dict(irisc='#5a4a86',iris2='#b9a6ee',lash=1.,blush=.7,ew=.19,eh=.22,wrinkle=1.,browc='#d9d4cc',bw=.05)),**k})
def flutiste(c,**k): habitant(c,seed=12,**{**dict(skin='skin2',fem=False,hair='boucles',hairc='chatain',hat='beret',hatc='foret',top='creme',vest='gilet',vestc='foret',skirt=False,botc='brun',beard=False,glasses=False,moust=True,w=.92,h=1.04),**k})

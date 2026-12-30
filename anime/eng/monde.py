"""Ciels, lumières, nuages, lune, et les décors assemblés."""
from ville import *
import cv2
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def fbm(n=1024,seed=0,oct=7,p=.55,ax=1.,ay=1.):
    """bruit fractal périodique 0..1"""
    r=np.random.default_rng(seed); a=np.zeros((n,n),np.float32); k=1.
    for o in range(oct):
        m=2**(o+2); g=r.normal(0,1,(max(2,int(m*ay)),max(2,int(m*ax)))).astype(np.float32); g=np.pad(g,2,mode='wrap'); h=cv2.resize(g,(int(n*g.shape[1]/(g.shape[1]-4)),int(n*g.shape[0]/(g.shape[0]-4))),interpolation=cv2.INTER_CUBIC); y=(h.shape[0]-n)//2; x=(h.shape[1]-n)//2; a+=h[y:y+n,x:x+n]*k; k*=p
    a-=a.min(); return a/a.max()
def dirv(az,el): a,e=math.radians(az),math.radians(el); return np.array([math.sin(a)*math.cos(e),math.cos(a)*math.cos(e),math.sin(e)])     # az : 0 = nord (+y), 90 = est (+x)
SKY=dict(
 soir=dict(zen='#4a78b8',mid='#dca4b0',hor='#ffbd92',low='#b592b8',glow='#ffd08a',gk=1.35,cl='#ffc79c',cs='#a5819f',cov=.33,sun=(-7,13),lamp=(-74,27),se=10.5,sc='#ffa95a',amb=.60,fill=('#9fa0e8',.30),hz=dict(col='#c793b8',sun='#ffbe78',dens=.0085,start=9,top=55,max=.93),exp=1.0),
 jour=dict(zen='#2f7fd6',mid='#7cbcf0',hor='#d5ecfa',low='#cfe0ea',glow='#fff6dc',gk=.6,cl='#ffffff',cs='#a9c3e4',cov=.42,sun=(-52,44),se=4.6,sc='#fff0d2',amb=1.1,fill=('#cfe2ff',.5),hz=dict(col='#bfd9f0',sun='#f3f1e2',dens=.0045,start=14,top=70,max=.9),exp=.95),
 nuit=dict(zen='#0c1740',mid='#1d2f6b',hor='#3e5797',low='#24386e',glow='#9db8f0',gk=.5,cl='#5f78b8',cs='#16234f',cov=.45,sun=(-28,33),se=1.5,sc='#a9c4ff',amb=.95,fill=('#5068b8',.35),hz=dict(col='#2f4585',sun='#7f9ad8',dens=.0085,start=9,top=50,max=.92),exp=1.15,stars=1.),
 noir=dict(zen='#070d26',mid='#101c47',hor='#243a70',low='#142349',glow='#8fa9e4',gk=.35,cl='#33498a',cs='#0b1430',cov=.5,sun=(-28,33),se=1.3,sc='#9dbaff',amb=.55,fill=('#3a55a8',.18),hz=dict(col='#1c2e62',sun='#6d8ad0',dens=.0075,start=8,top=50,max=.92),exp=1.15,stars=1.),
 orage=dict(zen='#1a1440',mid='#4a2a66',hor='#b8584a',low='#6a3050',glow='#ff9a4a',gk=.9,cl='#c86a58',cs='#2a1a48',cov=.62,sun=(-28,24),se=1.6,sc='#ffb27a',amb=.8,fill=('#6a4a98',.3),hz=dict(col='#5a3560',sun='#ff9a5a',dens=.009,start=9,top=50,max=.92),exp=1.05,stars=.4))
def sky_img(p,seed=1,W=4096,H=2048):
    u=(np.arange(W)+.5)/W; v=(np.arange(H)+.5)/H; ph=(u-.5)*2*math.pi; th=(v-.5)*math.pi; P,Tt=np.meshgrid(ph,th); X=-np.cos(P)*np.cos(Tt); Y=np.sin(P)*np.cos(Tt); Z=np.sin(Tt); D=np.stack([X,Y,Z],-1).astype(np.float32)
    C=lambda k: np.array(hx(p[k]),np.float32); z=np.clip(Z,-1,1)[...,None]; s=dirv(*p['sun']); d=np.clip(D@s.astype(np.float32),-1,1)[...,None]
    c=C('hor')+(C('mid')-C('hor'))*ss(.0,.22,z); c=c+(C('zen')-c)*ss(.12,.75,z); c=c+(C('low')-c)*ss(.0,-.18,z)
    g=np.exp(-(1-d)*9)*.55+np.exp(-(1-d)*70)*1.2; hw=np.exp(-np.abs(z-.03)*7)*ss(-.3,1,d); c=c+C('glow')*(g+hw*.35)*p['gk']
    n=1024; f=fbm(n,seed,8,.56); f2=fbm(n,seed+9,7,.60,.5,1.); q=1/(np.maximum(Z,.0)+.22); mx=((X*q*.115+.5+.13*seed)%1*n).astype(np.float32); my=((Y*q*.085+.5)%1*n).astype(np.float32); w=cv2.remap(f,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); w2=cv2.remap(f2,(mx*1.7)%n,(my*2.1)%n,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
    o=s*.02; mxs=((mx+s[0]*26)%n).astype(np.float32); mys=((my+s[1]*18)%n).astype(np.float32); ws=cv2.remap(f,mxs,mys,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); den=ss(p['cov'],p['cov']+.24,w*.72+w2*.28)*ss(-.01,.10,Z); lit=np.clip(.5+(w-ws)*5.5,0,1); cc=C('cs')+(C('cl')-C('cs'))*lit[...,None]; cc=cc+C('glow')*np.exp(-(1-d)*14)*.9*p['gk']; c=c+(cc-c)*(den*.80)[...,None]
    return np.clip(c,0,30).astype(np.float32)
def world(name,seed=1,rot=0.,**ov):
    """ciel + soleil/lune + remplissage + brume ; renvoie le réglage"""
    p=dict(SKY[name]); p.update({k:v for k,v in ov.items() if k!='hz'}); hz=dict(p['hz']); hz.update(ov.get('hz',{})); sc=bpy.context.scene; img=sky_img(p,seed); im=bpy.data.images.new('ciel',img.shape[1],img.shape[0],float_buffer=True); im.colorspace_settings.name='Non-Color'; im.pixels.foreach_set(np.concatenate([img,np.ones(img.shape[:2]+(1,),np.float32)],-1).ravel()); im.update()
    w=bpy.data.worlds.new('ciel'); sc.world=w; w.use_nodes=True; N,L=w.node_tree.nodes,w.node_tree.links; e=N.new('ShaderNodeTexEnvironment'); e.image=im; m=N.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value=(0,0,math.radians(rot)); t=N.new('ShaderNodeTexCoord'); L.new(t.outputs['Generated'],m.inputs[0]); L.new(m.outputs[0],e.inputs[0]); lp=N.new('ShaderNodeLightPath'); mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY_ADD'; mm.inputs[1].default_value=1-p['amb']; mm.inputs[2].default_value=p['amb']; L.new(lp.outputs['Is Camera Ray'],mm.inputs[0]); b=N['Background']; L.new(e.outputs[0],b.inputs[0]); L.new(mm.outputs[0],b.inputs[1]); w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=256
    s=dirv(p['sun'][0]-rot,p['sun'][1]); p['dir']=s; ls=dirv(*p['lamp']) if 'lamp' in p else s; p['ldir']=ls; bl.light('SUN','soleil',p['se'],hx(p['sc']),aim(-ls),angle=math.radians(p.get('soft',1.6)))
    if p['fill'][1]>0: f=bl.light('SUN','rempl',p['fill'][1],hx(p['fill'][0]),aim(p.get('filld',(.35,1.,-.55))),angle=math.radians(60)); f.data.use_shadow=False if hasattr(f.data,'use_shadow') else True; f.data.specular_factor=.2
    etoiles(p.get('stars',0)); mats.haze(col=hx(hz['col']),sun=hx(hz['sun']),dir=tuple(s*np.array([1,1,.6])/np.linalg.norm(s*np.array([1,1,.6]))),**{k:hz[k] for k in ('dens','start','top','max')}); return p
def etoiles(k=1.,n=1500,R=1500.,seed=5,zmin=.02):
    """étoiles : petits cristaux lumineux très loin"""
    if k<=0: return
    r=np.random.default_rng(seed); z=r.uniform(zmin,1,n); a=r.uniform(-math.pi,math.pi,n); q=np.sqrt(1-z*z); D=np.stack([q*np.cos(a),q*np.sin(a),z],1); s=R*(.00028+.00085*r.random(n)**5); O=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float); Tt=np.array([[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]]); V=(D[:,None]*R+O[None]*s[:,None,None]).reshape(-1,3); t=(Tt[None]+np.arange(n)[:,None,None]*6).reshape(-1,3); c=np.where(r.random(n)[:,None]<.25,[[1,.86,.66]],[[.82,.90,1.1]])*(.35+1.5*r.random(n)[:,None]**2); M('etoile',star_m,k=k*5); return bl.obj('etoiles',bl.mesh('etoiles',Mesh(V,np.tile(O,(n,1)),np.zeros((len(V),2)),t,'etoile',c=np.repeat(c,6,0))))
def star_m(name,k):
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); e=nt.n('Emission'); nt.l(nt.n('Attribute',attribute_name='Col').outputs[0],e.inputs[0]); e.inputs[1].default_value=k; mats.finish(nt,e.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
def aim(d):
    """matrice d'une lampe qui éclaire dans la direction d"""
    return bl.look((0,0,0),np.asarray(d,float))
def nuage(seed=0,sx=6.,res=.055,small=110):
    """gros nuage bourgeonnant (largeur ~ 2 sx)"""
    def f():
        r=random.Random(seed); B=[(r.uniform(-.75,.75),r.uniform(-.28,.28),r.uniform(-.04,.20),r.uniform(.22,.40)) for _ in range(9)]+[(0,0,.12,.46),(.3,.05,.30,.30),(-.25,.0,.26,.32)]; Sm=[]
        for i in range(small): x,y,z,q=r.choice(B); a=r.uniform(0,6.28); e=math.asin(r.uniform(-.25,1)); Sm.append((x+q*.92*math.cos(a)*math.cos(e),y+q*.92*math.sin(a)*math.cos(e),z+q*.92*math.sin(e),q*r.uniform(.20,.42)))
        def fn(p):
            d=None
            for x,y,z,q in B: k=np.sqrt((p[...,0]-x)**2+(p[...,1]-y)**2+(p[...,2]-z)**2)-q; d=k if d is None else smin(d,k,.06)
            for x,y,z,q in Sm: k=np.sqrt((p[...,0]-x)**2+(p[...,1]-y)**2+(p[...,2]-z)**2)-q; d=smin(d,k,.035)
            return np.maximum(d,-(p[...,2]+.16)*.9)
        return sdfmesh(fn,(-1.3,-.85,-.3),(1.3,.85,.95),res,'nuage')
    return cache('nuage%d_%.3f_%d'%(seed,res,small),f).sc(sx)
def nuage_mat(col='#ffeedd',amb='#c08fc0',k=.30): M('nuage',col,rough=1.,spec=0.,emi=amb,emi_k=k,hz=False)
def lune_tex(n=2048,seed=11):
    """disque de la pleine lune : les mers d'avant, et de vrais cratères en relief éclairés d'en haut à gauche"""
    F=np.float32; b=1024; up=lambda z: cv2.resize(z,(n,n),interpolation=cv2.INTER_CUBIC); f=up(fbm(b,3,7,.55)); g=up(fbm(b,8,8,.62)); mer=ss(.50,.66,f); a=.82+.22*g-.34*mer
    r=np.random.default_rng(seed); H=np.zeros((n,n),F); T=np.zeros((n,n),F); pris=[]
    tailles=[.050,.036,.044,.041,.036,.033,.030]+sorted(.0050+.024*r.random(230)**4.,reverse=True)            # rayon, en fraction du disque
    for i,q in enumerate(tailles):
        for _ in range(60):
            if i<2: u,v=((.645,.235),(.300,.300))[i]; ro=math.hypot(u-.5,v-.5); an=math.atan2(v-.5,u-.5); break
            an=r.uniform(0,2*math.pi); ro=.47*math.sqrt(r.uniform(.0,1.)); u,v=.5+ro*math.cos(an),.5+ro*math.sin(an)
            if all((u-x)**2+(v-y)**2>(1.05*(q+w))**2 for x,y,w in pris) and not (mer[int(v*(n-1)),int(u*(n-1))]>.5 and r.random()<.72): break
        else: continue
        pris.append((u,v,q)); e=2.3 if i>1 else 8.; x0,x1=int(max(0,(u-q*e)*n)),int(min(n,(u+q*e)*n)); y0,y1=int(max(0,(v-q*e)*n)),int(min(n,(v+q*e)*n)); Y,X=np.mgrid[y0:y1,x0:x1].astype(F); X=X/n-u; Y=Y/n-v
        k=max(.30,math.sqrt(max(0,1-(ro/.5)**2))); c,s=math.cos(an),math.sin(an); R_=(X*c+Y*s)/k; t_=-X*s+Y*c; d=np.hypot(R_,t_)/q                    # vu de biais près du bord
        w=1+.022*np.cos(np.arctan2(t_,R_)*2+i)+.016*np.cos(np.arctan2(t_,R_)*3+2*i); d=d/w; cr=-.55*(1-np.clip(d/.80,0,1)**4)+.62*np.exp(-((d-1.)/.17)**2)+.20*np.exp(-np.clip(d-1,0,9)/.42)*(d>1)
        if q>.03: cr+=.30*np.exp(-(d/.16)**2)                                       # piton central
        H[y0:y1,x0:x1]+=cr*q*n*.40
        T[y0:y1,x0:x1]+=-.060*ss(1.,.55,d)+.030*np.exp(-((d-1.02)/.20)**2)
        if i<2:                                                                     # deux jeunes cratères rayonnants
            th=np.arctan2(t_,R_); ra=np.zeros_like(d)
            for _ in range(13): ra=np.maximum(ra,np.exp(-(((th-r.uniform(-3.14,3.14)+math.pi)%(2*math.pi)-math.pi)*d/r.uniform(.16,.34))**2)*r.uniform(.45,1.))
            T[y0:y1,x0:x1]+=.15*ra*np.exp(-np.clip(d-1,0,99)/2.6)*ss(.9,1.4,d)*ss(8.,6.,d)
    H+=9.*up(fbm(b,21,8,.60)); H=cv2.GaussianBlur(H,(0,0),1.1); gy,gx=np.gradient(H); s=(gx*.72+gy*.70)/np.sqrt(1+gx*gx+gy*gy); a=a+T+np.clip(s*.29,-.24,.17)
    return np.repeat((np.clip(a,0,1.12)/1.12*255)[...,None],3,2).astype(np.uint8)
def lune_mat(col='#f6f0dc',k=1.7):
    if 'lune' not in mats.TXA: Tx('lune',lune_tex())
    M('lune',lune_m,teinte=col,k=k)
def lune_m(name,teinte,k):
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); t=nt.n('TexImage',image=mats.image('lune')); nt.l(nt.n('UVMap',uv_map='UVMap').outputs[0],t.inputs[0]); c=nt.mix(1.,t.outputs[0],hx(teinte),'MULTIPLY'); lw=nt.n('LayerWeight'); e=nt.n('Emission'); nt.l(c,e.inputs[0]); s=nt.ramp(lw.outputs['Facing'],[(0.,1.),(.55,.92),(1.,.62)]); nt.l(nt.math('MULTIPLY',s,k),e.inputs[1]); mats.finish(nt,e.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
HALO=3.6                                                                              # rayon du voile, en rayons de lune
def halo_m(name,chaud,froid,k):
    """auréole additive : chaude au bord de la lune, bleue plus loin, nulle au bord du panneau"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); u=nt.n('SeparateXYZ'); nt.l(nt.n('UVMap',uv_map='UVMap').outputs[0],u.inputs[0]); X=nt.math; dx=X('MULTIPLY',X('SUBTRACT',u.outputs[0],.5),2*HALO); dz=X('MULTIPLY',X('SUBTRACT',u.outputs[1],.5),2*HALO)
    r=X('SQRT',X('ADD',X('MULTIPLY',dx,dx),X('MULTIPLY',dz,dz))); q=X('MAXIMUM',X('SUBTRACT',r,1.),0.); bo=X('DIVIDE',X('SUBTRACT',HALO,r),HALO*.55,cl=True); bo=X('MULTIPLY',bo,bo); e1=nt.n('Emission'); e1.inputs[0].default_value=(*hx(chaud),1); nt.l(X('MULTIPLY',X('MULTIPLY',X('EXPONENT',X('MULTIPLY',q,-3.6)),bo),k[0]),e1.inputs[1])
    e2=nt.n('Emission'); e2.inputs[0].default_value=(*hx(froid),1); nt.l(X('MULTIPLY',X('MULTIPLY',X('EXPONENT',X('MULTIPLY',q,-.95)),bo),k[1]),e2.inputs[1]); ad=nt.n('AddShader'); nt.l(e1.outputs[0],ad.inputs[0]); nt.l(e2.outputs[0],ad.inputs[1]); ad2=nt.n('AddShader'); nt.l(ad.outputs[0],ad2.inputs[0]); nt.l(nt.n('BsdfTransparent').outputs[0],ad2.inputs[1]); mats.finish(nt,ad2.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
def nuee_m(name,k):
    """bancs de nuages devant la lune : bords d'argent, cœur sombre"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); uv=nt.n('UVMap',uv_map='UVMap').outputs[0]; c=nt.n('TexImage',image=mats.image('nuee_c')); a=nt.n('TexImage',image=mats.image('nuee_a')); nt.l(uv,c.inputs[0]); nt.l(uv,a.inputs[0]); e=nt.n('Emission'); e.inputs[1].default_value=k; nt.l(c.outputs[0],e.inputs[0]); mx=nt.n('MixShader'); nt.l(a.outputs[0],mx.inputs[0]); nt.l(nt.n('BsdfTransparent').outputs[0],mx.inputs[1]); nt.l(e.outputs[0],mx.inputs[2]); mats.finish(nt,mx.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
def nuee_tex(n=1024):
    y,x=np.mgrid[0:n,0:n].astype(np.float32); x=(x+.5)/n*2-1; y=1-(y+.5)/n*2; d0=np.hypot(x,y); r=d0*HALO; z=y*HALO; g=fbm(n,21,7,.56,.55,2.3); f=fbm(n,5,8,.60,.8,3.); h=.72*g+.28*f; h=(h-h.mean())/h.std()
    env=np.exp(-((z+.62)/.42)**2)+.62*np.exp(-((z-1.55)/.40)**2)+.55*np.exp(-((z+1.9)/.55)**2); d=ss(.10,1.75,h+1.15*env-.62)*np.clip(env*1.5,0,1)*(1-ss(.62,.98,d0))
    prox=np.exp(-np.abs(np.maximum(r-1,0))*1.05); fin=np.clip(1-d,0,1); L=np.array([1.,.93,.80],np.float32); B=np.array([.36,.47,.86],np.float32); N=np.array([.055,.085,.24],np.float32)
    dedans=(1-ss(.96,1.10,r))[...,None]; col=(N+(B*.75)*(prox*(.35+.65*fin))[...,None])*(1-dedans)+(N*2.6+L*(.62*fin**1.6)[...,None])*dedans; col=np.clip(col,0,1)**(1/2.2)
    Tx('nuee_c',(col*255).astype(np.uint8)); Tx('nuee_a',(np.clip(d*.86,0,1)*255).astype(np.uint8))
def lune(pos,R,cam=None,voile=True):
    """pleine lune : boule texturée tournée vers la caméra, son auréole derrière, des bancs de nuages devant"""
    m=sphere(R,64,'lune',rings=32); v=m.v/R; m.uv=np.stack([.5+v[:,0]*.5,.5+v[:,2]*.5],1).astype(F); M=T(*pos)
    if cam is not None: d=np.asarray(pos,float)-np.asarray(cam,float); M=M@RZ(-math.degrees(math.atan2(d[0],d[1])))@RX(math.degrees(math.atan2(d[2],math.hypot(d[0],d[1]))))
    if voile:
        if 'nuee_c' not in mats.TXA: nuee_tex()
        M_=mats.M; M_('halo_l',halo_m,chaud='#ffe2b4',froid='#7d9dff',k=(.23,.075)); M_('nuee_l',nuee_m,k=1.15); W=HALO*R
        for nm,y in (('halo_l',.05*R),('nuee_l',-1.12*R)): q=flatpoly(ell(0,0,W,W,40),nm,0.); q.uv=np.stack([.5+q.v[:,0]/(2*W),.5+q.v[:,2]/(2*W)],1).astype(F); o=bl.obj(nm,bl.mesh('%s%.1f'%(nm,R),q),M=M@T(0,y,0)); o.visible_shadow=False; o.visible_diffuse=False
    return bl.obj('lune',bl.mesh('lune%.1f'%R,m),M=M)
# ------------------------------------------------------------------ la grande bougie (phare de la ville)
def grande_bougie(H=44.,R=4.2):
    def f():
        g=[lathe([(0,0),(R*2.1,0,.3),(R*2.05,1.2,.2),(R*1.75,1.5,.2),(R*1.7,7.,.2),(R*1.95,7.6,.3),(R*1.95,8.4,.2),(R*1.45,8.8,.3),(R*1.38,11.,.2),(R*1.6,11.5,.2),(R*1.6,12.1,.2),(R,12.6)],40,'stoneP')]
        for i in range(12): a=360/12*i; g+=[join([extrude(unary_union([rrect(0,1.4,1.3,2.8),ell(0,2.8,.65,.65)]),.12,.03,'glassw'),extrude(unary_union([rrect(0,1.4,1.7,3.0),ell(0,2.8,.90,.95)]).difference(unary_union([rrect(0,1.4,1.3,2.9),ell(0,2.8,.65,.65)])),.35,.05,'stoneP')]).at(0,-R*1.72,2.6).rz(a)]
        h=H-12; prof=[(R,12.2)]+[(R*(.98+.02*math.sin(k*1.7)),12.2+h*k/14) for k in range(1,14)]+[(R*.99,H-.8,.3),(R*.93,H+.05,.3),(R*.72,H-.1,.3),(R*.55,H-1.0,.3),(0,H-1.3)]; g.append(lathe(prof,56,'cire')); r=random.Random(3)
        for i in range(34): a=2*math.pi*i/34+r.uniform(-.06,.06); L=h*r.uniform(.18,.92)**1.2; k=r.uniform(.34,.72); x,y=math.cos(a)*(R-.10),math.sin(a)*(R-.10); g.append(tube([(x*.96,y*.96,H+.05),(x,y,H-.9),(x,y,H-L*.35),(x*1.01,y*1.01,H-L*.7),(x*1.01,y*1.01,H-L)],[k*.75,k,k*.72,k*.66,k*1.15],10,'cire'))
        for i in range(16): a=2*math.pi*i/16; g.append(tube([(math.cos(a)*R*1.0,math.sin(a)*R*1.0,13.4),(math.cos(a)*R*1.45,math.sin(a)*R*1.45,12.3),(math.cos(a)*R*1.63,math.sin(a)*R*1.63,11.4-r.uniform(.2,2.2))],[.55,.42,.36],8,'cire'))
        g.append(tube([(0,0,H-1.4),(.05,0,H+1.3),(.3,0,H+2.2)],.26,10,'wick')); return join(g)
    return cache('gbougie',f)
def guirlande(a,b,sag=1.2,n=15,kind='fanions',seed=0):
    a,b=np.asarray(a,float),np.asarray(b,float); t=np.linspace(0,1,40); P=a+(b-a)*t[:,None]; P[:,2]-=sag*4*t*(1-t); g=[tube(P,.012,6,'corde')]; r=random.Random(seed); L=np.linalg.norm((b-a)[:2]); an=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])); cs=('cl_rouge','cl_moutarde','cl_ciel','cl_creme','cl_sauge')
    for c in ('rouge','moutarde','ciel','creme','sauge'): 
        import cast; cast.cl(c)
    for i in range(n):
        u=(i+.5)/n; p=a+(b-a)*u; p[2]-=sag*4*u*(1-u)
        if kind=='fanions': g.append(extrude(Polygon([(-.17,0),(.17,0),(0,-.42)]).buffer(.01),.012,.0,cs[(i+seed)%5],back=True).rx(r.uniform(-14,14)).rz(an).at(*p))
        else: g.append(join([tube([(0,0,0),(0,0,-.12)],.006,5,'corde'),lathe([(0,-.42),(.07,-.42,.02),(.115,-.28,.05),(.07,-.14,.02),(0,-.13)],16,'lamp'),lathe([(0,-.12),(.055,-.12,.01),(.05,-.155),(0,-.155)],12,'fonte')]).at(*p))
    return join(g)

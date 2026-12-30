"""Personnages en blocs : articulations rigides, visage dessiné, bougie qui suit. Face vers -y ; R = main droite du personnage (x<0), L = gauche (x>0). Unités : mètres."""
from shp import *
import bpy,faces,mats,bl
from mats import M,Tx,hx
import tex
def base_mats():
    Tx('weave',tex.weave(256,32)); Tx('knit',tex.knit(512,14)); Tx('stripe',tex.stripes('#f4efe2','#22325a',64))
    P=lambda n,c,**k: M(n,c,**{**dict(wax=True),**k})
    P('navy','#24386a',rough=.78,sheen=.35,sheenc='#8fa4d8',bump='weave',bump_k=.45,bump_d=.004,uvs=9,vary=.10); P('navy2','#1a2850',rough=.78,sheen=.3,bump='weave',bump_k=.45,bump_d=.004,uvs=9); P('gold','#f0b13c',rough=.28,metal=1.); P('brass','#d9983a',rough=.30,metal=1.,noise=(40,.08)); P('silver','#c9ced8',rough=.28,metal=1.); P('steel','#767d8c',rough=.38,metal=1.,noise=(24,.15)); P('dsteel','#3c4152',rough=.42,metal=.9,noise=(18,.2))
    P('scarf','#ffb61e',rough=.85,sheen=.35,sheenc='#ffe39a',bump='knit',bump_k=.9,bump_d=.012,uvs=5.5); P('scarfr','#d23b2a',rough=.85,sheen=.5,bump='knit',bump_k=.9,bump_d=.012,uvs=5.5); P('muff','#d5352b',rough=.9,sheen=.8,sheenc='#ff9a85',noise=(60,.9)); P('leather','#6b3d20',rough=.5,coat=.15,noise=(55,.25)); P('leatherd','#3f2414',rough=.5,coat=.15,noise=(55,.25)); P('boot','#5a3119',rough=.42,coat=.3,noise=(30,.2)); P('sole','#2a1a12',rough=.8); P('pants','#3b3346',rough=.85,sheen=.2,bump='weave',bump_k=.4,bump_d=.004,uvs=9); P('shirt','#f3ead8',rough=.8,bump='weave',bump_k=.3,bump_d=.003,uvs=9); P('mitt','#efe3cc',rough=.9,sheen=.4,bump='knit',bump_k=.8,bump_d=.008,uvs=9)
    P('hair','#4a2a1b',rough=.58,coat=.0,noise=(26,.12)); P('feather','#fbf6ea',rough=.7,sheen=.4); P('featherv','#d8c9a8',rough=.7); P('seal','#c4261f',rough=.26,coat=.6); P('wax','#f3e5c6',rough=.34,coat=.25,sss=0); P('waxd','#e6d2a6',rough=.4,coat=.2); P('wick','#2a201c',rough=.9)
    P('label','#ffffff',rough=.6)
    M('flame',flame_mat); M('flameH',flameH_mat); M('flameB',flame_mat,cols=('#2f7bff','#7fd0ff','#eafcff'),k=6.)
    for n,c in dict(skin1='#f3bd92',skin2='#d99a68',skin3='#a9683f',skin4='#7a4528',skin5='#f0a886',porc='#f3ece6').items(): P(n,c,rough=.52 if n!='porc' else .22,coat=.0 if n!='porc' else .5)
def flame_mat(name,cols=('#ff5a12','#ffb02a','#fff3c0'),k=9.):
    """feu : du bord orangé au cœur clair, plus vif en bas"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); lw=nt.n('LayerWeight'); lw.inputs[0].default_value=.38; c=nt.ramp(lw.outputs['Facing'],[(0.,hx(cols[2])),(.35,hx(cols[1])),(.85,hx(cols[0]))]); e=nt.n('Emission'); nt.l(c,e.inputs[0]); s=nt.ramp(lw.outputs['Facing'],[(0.,1.),(.9,.35)]); nt.l(nt.math('MULTIPLY',s,k),e.inputs[1]); mats.finish(nt,e.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
def flameH_mat(name,k=4.2):
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); lw=nt.n('LayerWeight'); lw.inputs[0].default_value=.30; g=nt.n('TexCoord'); z=nt.n('SeparateXYZ'); nt.l(g.outputs['Generated'],z.inputs[0]); q=nt.math('ADD',nt.math('MULTIPLY',lw.outputs['Facing'],.72),nt.math('MULTIPLY',z.outputs[2],.42),cl=True); c=nt.ramp(q,[(.0,hx('#fff6cf')),(.24,hx('#ffd766')),(.50,hx('#ff9a22')),(.80,hx('#ff4a0a')),(1.,hx('#c21c04'))]); e=nt.n('Emission'); nt.l(c,e.inputs[0]); nt.l(nt.math('MULTIPLY',nt.ramp(q,[(0.,1.),(.5,.62),(1.,.22)]),k),e.inputs[1]); mats.finish(nt,e.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
def face_mat(name,skin,box,img,rough=.52,coat=0.,wax=True):
    """peau + dessin du visage projeté à plat sur l'avant ; box = (largeur, hauteur, z du centre)"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); b=nt.N['Principled BSDF']; I=b.inputs; I['Roughness'].default_value=rough; I['Coat Weight'].default_value=coat
    t=nt.n('TexImage',image=img,extension='CLIP',interpolation='Linear'); nt.l(nt.n('UVMap',uv_map='UVMap').outputs[0],t.inputs[0]); f=t.outputs[1]; c=nt.mix(f,hx(skin),t.outputs[0])
    if wax:
        ge=nt.n('NewGeometry'); z=nt.n('SeparateXYZ'); nt.l(ge.outputs['Position'],z.inputs[0]); A=lambda n: nt.n('Attribute',attribute_type='OBJECT',attribute_name=n).outputs['Fac']
        q=nt.math('DIVIDE',nt.math('SUBTRACT',A('waxz'),z.outputs[2]),nt.math('MAXIMUM',A('waxh'),.01)); q=nt.math('MULTIPLY',nt.math('MULTIPLY',nt.math('SUBTRACT',nt.math('MULTIPLY',A('wax'),1.15),q),9.,cl=True),nt.math('GREATER_THAN',A('wax'),.0005))
        wc=nt.mix(nt.math('MULTIPLY',f,.55),mats.WAXC,hx('#8a6a48')); c=nt.mix(q,c,wc)
    # lueur : les yeux s'allument (attribut d'objet « glow »)
    u=nt.n('SeparateXYZ'); nt.l(nt.n('UVMap',uv_map='UVMap').outputs[0],u.inputs[0]); bw=nt.n('RGBToBW'); nt.l(t.outputs[0],bw.inputs[0]); es=nt.math('MULTIPLY',nt.math('MULTIPLY',nt.math('GREATER_THAN',u.outputs[1],.34),nt.math('LESS_THAN',u.outputs[1],.70)),nt.math('MULTIPLY',f,nt.math('DIVIDE',nt.math('SUBTRACT',bw.outputs[0],.22),.45,cl=True))); nt.l(t.outputs[0],I['Emission Color']); nt.l(nt.math('MULTIPLY',es,nt.n('Attribute',attribute_type='OBJECT',attribute_name='glow').outputs['Fac']),I['Emission Strength'])
    nt.l(c,I['Base Color']); mats.finish(nt,b.outputs[0]); m.cycles.emission_sampling='NONE'; mats._made[name]=m; return m
P0=dict(x=0,y=0,z=0,yaw=0,pitch=0,roll=0,sx=1,sz=1,hz=0,tx=0,ty=0,tz=0,nx=0,ny=0,nz=0,sR=0,oR=7,wR=0,eR=12,sL=0,oL=7,wL=0,eL=12,aR=0,bR=0,cR=0,aL=0,bL=0,cL=0,gR=0,qR=1,kR=0,fR=0,gL=0,qL=1,kL=0,fL=0)
def pose(**k): p=dict(P0); p.update(k); return p
def mixp(a,b,t):
    num=(int,float,np.ndarray,np.floating); o={}
    for k in set(a)|set(b):
        if k in a and k in b: o[k]=a[k]+(b[k]-a[k])*t if isinstance(a[k],num) and isinstance(b[k],num) else (b if t>.5 else a)[k]
        else: o[k]=(a if k in a else b)[k]
    return o
def rondeur(v,box,e=2.65,g=1.04,peau=False):
    """d'une boîte à une tête ronde : la norme « cube » devient une norme « presque sphère » ; joues pleines, menton plus fin"""
    w,d,h,zc=box; H=np.array([w,d,h])/2; v=np.asarray(v,float); u=(v-[0,0,zc])/H; bas=np.maximum(0,-1-u[:,2]); f=np.exp(-1.3*bas); a=np.abs(np.c_[u[:,:2],np.maximum(u[:,2],-1)])+1e-9; m=a.max(1,keepdims=True); q=a/m
    if peau: s=(1/((np.abs(u)+1e-9)**e).sum(1)**(1/e))[:,None]; p=u*s; f=1.; s=None
    else: s=(1+((q**9).sum(1)**(1/9)/(q**e).sum(1)**(1/e)-1)*f)[:,None]; p=u*np.where(np.arange(3)==2,1+(s-1)*(u[:,2:]>-1),s)
    t=np.clip(-p[:,2],0,1.); k=t*t*(3-2*t)*f; p[:,0]*=1+.055*np.exp(-((t-.34)/.27)**2)*(p[:,2]<.05)-.115*k; p[:,1]*=1-.05*k
    return p*H*g+[0,0,zc]
def devant_pts(v,pas=.035):
    """points de devant d'un volume (le plus petit y par case x,z)"""
    v=np.asarray(v,float); k=np.round(v[:,0]/pas).astype(int)*1000+np.round(v[:,2]/pas).astype(int); o=np.lexsort((v[:,1],k)); return v[o][np.r_[True,np.diff(k[o])!=0]]
RIGIDES=('hat','chap')                                                            # chapeaux : gardent leur forme, on les descend sur le crâne
class Char:
    def __init__(s,name,build,**kw):
        s.name=name; s.J={}; s.off={}; s.geo={}; s.H=1.5; s.facebox=None; s.ob={}; s.kw=kw; s.ex={}; mk=kw.pop('mk',True); build(s,**kw); s.make() if mk else None
    def joint(s,n,par,off): s.J[n]=par; s.off[n]=np.array(off,float); s.geo.setdefault(n,[])
    def add(s,j,*ms):
        for m in ms: s.geo[j]+= (m if isinstance(m,list) else [m])
    def std(s,leg,hipx,tor,shx,shz,arm,elb,knee,wrist=None):
        """squelette standard"""
        s.leg,s.tor,s.elb,s.knee=leg,tor,elb,knee; s.wr=wrist or (arm-elb); J=s.joint; J('root',None,(0,0,0)); J('torso','root',(0,0,leg)); J('head','torso',(0,0,tor))
        for d,x in (('R',-1),('L',1)): J('arm'+d,'torso',(x*shx,0,shz)); J('fore'+d,'arm'+d,(0,0,-elb)); J('hand'+d,'fore'+d,(0,0,-s.wr)); J('leg'+d,'root',(x*hipx,0,leg)); J('shin'+d,'leg'+d,(0,0,-knee)); J('foot'+d,'shin'+d,(0,0,-(leg-knee)))
    def arrondit(s):
        """applique rondeur() à la tête et à ses pièces, dans le repère de la tête"""
        w,d,h,zc=s.facebox; O={}
        for n in s.J:
            if n=='head': O[n]=np.zeros(3)
            elif s.J[n] in O: O[n]=O[s.J[n]]+s.off[n]
        for n,o in O.items():
            if n in RIGIDES and s.ex.get('chapeau')!='foulard': s.off[n]=s.off[n]-np.array([0,0,.105*h]); s.geo[n]=[g.sc(.965) for g in s.geo[n]]; continue
            G=[]
            for g in s.geo[n]: r=g.copy(); r.v=(rondeur(g.v+o,s.facebox,peau=any(str(q).startswith('skinF_') for q in g.mats))-o).astype(F); G.append(r.smooth() if len(r.t) else r)
            s.geo[n]=G
        if hasattr(s,'barbe_pts'): s.barbe_pts=devant_pts(np.concatenate([g.v for g in s.geo['jaw']]))
        if s.ex.get('chapeau'): s.rentre()
        s.rond=True
    def rentre(s):
        """les cheveux qui dépasseraient du dessus du chapeau rentrent dessous"""
        from mathutils.bvhtree import BVHTree
        G=[g for g in s.geo.get('chap',[]) if len(g.t)]
        if not G: return
        V=np.concatenate([np.asarray(g.v,float)+s.off['chap'] for g in G]); k=np.cumsum([0]+[len(g.v) for g in G]); B=BVHTree.FromPolygons([tuple(v) for v in V],[tuple(int(a) for a in f+k[i]) for i,g in enumerate(G) for f in g.t.astype(np.int64)]); zb=float(V[:,2].min()); L=[]
        for g in s.geo['head']:
            if any(str(q).startswith('hr_') for q in g.mats) and float(g.v[:,2].max())>zb:
                r=g.copy(); v=r.v.astype(float)
                for i in np.nonzero(v[:,2]>zb)[0]:
                    h=B.ray_cast((v[i,0],v[i,1],2.),(0,0,-1))
                    if h[0] is not None and v[i,2]>h[0][2]-.016: v[i,2]=h[0][2]-.022
                r.v=v.astype(F); g=r.smooth()
            L.append(g)
        s.geo['head']=L
    def make(s):
        if s.facebox is not None and not getattr(s,'rond',False) and s.kw.get('rond',True): s.arrondit()
        for n in s.J:
            g=join(s.geo[n]) if s.geo[n] else None; o=bl.obj('%s_%s'%(s.name,n),bl.mesh('%s_%s'%(s.name,n),g) if g is not None and len(g.v) else None); s.ob[n]=o
        for n,p in s.J.items():
            if p: s.ob[n].parent=s.ob[p]; s.ob[n].matrix_local=bl.MX(T(*s.off[n]))
        s.waxed(0.)
    def waxed(s,v,z=None):
        for o in list(s.ob.values()): o['wax']=float(v); o['glow']=float(o.get('glow',0.)); o['waxz']=float(z if z is not None else s.H+.35); o['waxh']=float(s.H+.35)
    def lueur(s,vals):
        "yeux lumineux : une valeur par image"
        o=s.ob['head']; o['glow']=float(vals[0]); bl.A.prop(o,'glow',[float(v) for v in vals])
    # ---- pose -> matrices locales
    def local(s,p):
        R={}; sg=dict(R=1,L=-1); off=s.off; k=lambda n: T(*off[n])
        R['root']=T(p['x'],p['y'],p['z'])@RZ(p['yaw'])@RX(p['pitch'])@RY(p['roll'])@S(p['sx'],p['sx'],p['sz']); R['torso']=T(0,0,p['hz'])@k('torso')@RZ(p['tz'])@RY(p['ty'])@RX(p['tx']); R['head']=k('head')@RZ(p['nz'])@RY(p['ny'])@RX(p['nx'])
        for d in 'RL':
            q=sg[d]; R['arm'+d]=k('arm'+d)@RX(-p['s'+d])@RY(q*p['o'+d])@RZ(q*p['w'+d]); R['fore'+d]=k('fore'+d)@RX(-p['e'+d]); R['hand'+d]=k('hand'+d)@RZ(q*p['c'+d])@RY(q*p['b'+d])@RX(-p['a'+d])
            R['leg'+d]=T(0,0,p['hz'])@k('leg'+d)@RX(-p['g'+d])@RY(q*p['q'+d]); R['shin'+d]=k('shin'+d)@RX(p['k'+d]); R['foot'+d]=k('foot'+d)@RX(p['f'+d])@RY(q*p.get('r'+d,0.))
        for n in s.J:
            if n not in R: R[n]=k(n)@(p['j'][n] if 'j' in p and p['j'] and n in p['j'] else np.eye(4))
        for d in 'RL':
            t=p.get('ik'+d)
            if t is not None: s.ik(R,d,t,p.get('el'+d))
        return R
    def ik(s,R,d,tgt,hint=None):
        """main d posée au point tgt (repère du torse) ; hint : direction du coude"""
        o=s.off['arm'+d]; a,b=s.elb,s.wr+.05; v=np.asarray(tgt,float)-o; L=min(np.linalg.norm(v),a+b-1e-3); L=max(L,abs(a-b)+.02); u=v/np.linalg.norm(v); h=np.asarray(hint if hint is not None else ((-1 if d=='R' else 1)*.6,.3,-1.),float); h=h-u*(h@u); h/=np.linalg.norm(h); ca=(a*a+L*L-b*b)/(2*a*L); sa=math.sqrt(max(0,1-ca*ca)); E=u*a*ca+h*a*sa; W=u*L
        def fr(z,x): z=z/np.linalg.norm(z); x=x-z*(x@z); x/=np.linalg.norm(x); y=np.cross(z,x); m=np.eye(4); m[:3,0]=x;m[:3,1]=y;m[:3,2]=z; return m
        nrm=np.cross(E,W-E); nrm=nrm/max(1e-9,np.linalg.norm(nrm)); X=nrm if nrm[0]>0 else -nrm
        A=fr(-E,X); B=fr(-(W-E),X); R['arm'+d]=T(*o)@A; R['fore'+d]=T(*s.off['fore'+d])@(np.linalg.inv(A)@B)
    def world(s,p,M0=None):
        R=s.local(p); W={}
        for n,pa in s.J.items(): W[n]=(W[pa] if pa else (np.eye(4) if M0 is None else M0))@R[n]
        return W
    def posed(s,p):
        """le personnage entier en un seul maillage, figé dans la pose p"""
        W=s.world(p); return join([join(g).xf(W[n]) for n,g in s.geo.items() if g])
    def set(s,p,M0=None):
        R=s.local(p)
        if M0 is not None: R['root']=M0@R['root']
        for n,m in R.items(): s.ob[n].matrix_local=bl.MX(m)
    def bake(s,Ps,f0=1,M0=None):
        L=[s.local(p) for p in Ps]
        for n in s.J:
            Ms=np.array([l[n] for l in L]); Ms=M0@Ms if (M0 is not None and n=='root') else Ms
            if np.ptp(Ms,axis=0).max()>1e-6: bl.A.mats(s.ob[n],Ms,f0)
            else: s.ob[n].matrix_local=bl.MX(Ms[0])
        return [s.world(p,M0) for p in Ps]
    # ---- visage
    def face(s,**k):
        k={**s.kwface,**k}; key=str(sorted(k.items(),key=lambda x:x[0]))
        if key==getattr(s,'_fk',None): return
        s._fk=key
        if getattr(s,'seq',False): return
        a=faces.face(s.img.size[0],**k); s.img.pixels.foreach_set(a[::-1].astype(np.float32).ravel()); s.img.update(); m=mats._made['skinF_'+s.name]; m.node_tree.update_tag(); m.update_tag()
    def headskin(s,skin,w,d,h,b=.085,zc=None,n=36,bul=(.010,.008,.006),fn=None,rough=.52,coat=0.,px=1024,face={}):
        zc=h/2 if zc is None else zc; s.img=bpy.data.images.new('face_'+s.name,px,px,alpha=True); s.kwface=dict(face); s._fk=None; nm='skinF_'+s.name; face_mat(nm,mats.DEF[skin][0],(w,h,zc),s.img,rough,coat); s.facebox=(w,d,h,zc); g=soft(w,d,h,b,nm,n,bul,fn).at(0,0,zc); g.uv=np.stack([np.where(g.v[:,1]<-.02,g.v[:,0]/w+.5,-3.),(g.v[:,2]-zc)/h+.5],1).astype(F); s.add('head',g); s.face()

    def face_seq(s,fn,frames,d,px=768,f0=1):
        """visage animé : une image par image du plan (suite PNG lue par Blender)"""
        import cv2,os,shutil
        dd='%s/vis_%s'%(d,s.name); shutil.rmtree(dd,ignore_errors=True); os.makedirs(dd); vu={}
        for i in frames:
            k={**s.kwface,**fn(i/30.)}; key=str(sorted(k.items(),key=lambda x:x[0])); f='%s/f_%04d.png'%(dd,i+f0)
            if key in vu: os.link(vu[key],f); continue
            a=faces.face(px,**k); cv2.imwrite(f,(np.clip(a[...,[2,1,0,3]],0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1]); vu[key]=f
        m=mats._made['skinF_'+s.name]; im=bpy.data.images.load('%s/f_%04d.png'%(dd,frames[0]+f0)); im.source='SEQUENCE'
        for n in m.node_tree.nodes:
            if n.bl_idname=='ShaderNodeTexImage': n.image=im; u=n.image_user; u.frame_duration=max(frames)+f0+2; u.frame_start=1; u.frame_offset=0; u.use_auto_refresh=True
        s.seq=True; return len(vu)

"""Un plan : durée, caméra image par image, visages, rendu et finition."""
import sys,os,time,math,json
from props import *
import post,fx
FPS=30
def ease(t,a=0.,b=1.): t=min(1,max(0,(t-a)/(b-a+1e-9))); return t*t*(3-2*t)
def eout(t,a=0.,b=1.,p=3): t=min(1,max(0,(t-a)/(b-a+1e-9))); return 1-(1-t)**p
def ein(t,a=0.,b=1.,p=3): t=min(1,max(0,(t-a)/(b-a+1e-9))); return t**p
def back(t,a=0.,b=1.,s=1.7): t=min(1,max(0,(t-a)/(b-a+1e-9))); u=t-1; return 1+u*u*((s+1)*u+s)
def elast(t,a=0.,b=1.): t=(t-a)/(b-a+1e-9); return 0. if t<=0 else (1. if t>=1 else 1-math.exp(-6*t)*math.cos(t*15))
def lerp(a,b,t): return a+(b-a)*t
def L3(a,b,t): return np.asarray(a,float)+(np.asarray(b,float)-np.asarray(a,float))*t
def keys(t,K,mode='cr'):
    """interpolation lisse entre clés [(t,valeur[,vitesse])] ; valeurs = nombres ou vecteurs"""
    if t<=K[0][0]: return np.asarray(K[0][1],float) if hasattr(K[0][1],'__len__') else K[0][1]
    if t>=K[-1][0]: return np.asarray(K[-1][1],float) if hasattr(K[-1][1],'__len__') else K[-1][1]
    V=[np.asarray(k[1],float) for k in K]; Tk=[k[0] for k in K]; i=max(j for j in range(len(K)) if Tk[j]<=t); h=Tk[i+1]-Tk[i]; u=(t-Tk[i])/h
    if mode=='lin': r=V[i]+(V[i+1]-V[i])*u
    elif mode=='ez': r=V[i]+(V[i+1]-V[i])*(u*u*(3-2*u))
    else:
        d=lambda j: (np.asarray(K[j][2],float) if len(K[j])>2 else (np.zeros_like(V[j]) if j in (0,len(K)-1) else (V[j+1]-V[j-1])/(Tk[j+1]-Tk[j-1]))); r=(2*u**3-3*u*u+1)*V[i]+(u**3-2*u*u+u)*h*d(i)+(-2*u**3+3*u*u)*V[i+1]+(u**3-u*u)*h*d(i+1)
    return r if r.ndim else float(r)
def sh(t,t0,amp=1.,dur=.45,f=17.): 
    """secousse d'impact : renvoie (dx,dy,droll)"""
    u=(t-t0)/dur; 
    if u<0 or u>1: return np.zeros(3)
    k=amp*(1-u)**2; return np.array([k*math.sin(f*6.28*(t-t0)*.9+.4),k*math.sin(f*6.28*(t-t0)*.73+1.9),k*math.sin(f*6.28*(t-t0)*.55+.7)])
class Plan:
    def __init__(s,nom,dur,pre='soir',W=864,H=1536,spp=5,**kw):
        s.nom=nom; s.n=max(2,int(round(dur*FPS))); s.dur=s.n/FPS; s.W,s.H,s.spp=W,H,spp; s.sc=bl.reset(); base_mats(); town_mats(); s.p=world(pre,**kw) if pre else {}; s.cam=bl.camera(); s.faces=[]; s.g=dict(exp=s.p.get('exp',1.),grain=.008); s.gf=lambda t: {}; s.t=[i/FPS for i in range(s.n)]; s.blur=True
    def camera(s,fn,shake=None,hand=.35,dof=True):
        """fn(t) -> dict(p,t,fov,roll,foc,fs) ; hand : léger flottement à la main"""
        Ms=[];Ln=[];Fo=[];Fs=[]
        for t in s.t:
            c=dict(fov=45,roll=0,foc=None,fs=2.8); c.update(fn(t)); p=np.asarray(c['p'],float); q=np.asarray(c['t'],float); d=np.linalg.norm(q-p); k=hand*math.tan(math.radians(c['fov'])/2)*.035*d; q=q+k*np.array([fx.noise1(t*1.1,1),fx.noise1(t*.9,2),fx.noise1(t*1.3,3)]); m=bl.look(p,q,c['roll']+hand*.8*fx.noise1(t*.8,4))
            if shake is not None: x=shake(t); m=m@T(x[0]*.02*d*math.tan(math.radians(c['fov'])/2),x[1]*.02*d*math.tan(math.radians(c['fov'])/2),0)@RZ(x[2]*1.2)@RX(x[1]*.5)@RY(x[0]*.5)
            Ms.append(m); Ln.append(bl.lens(c['fov'])); Fo.append(c['foc'] if c['foc'] else d); Fs.append(c['fs'])
        s.camM=Ms; s.fov=[2*math.degrees(math.atan(18/l)) for l in Ln]; o=s.cam; bl.A.mats(o,Ms); D=o.data; D.dof.use_dof=dof; bl.A.curve(D,'lens',Ln,typ='CAMERA'); D.lens=Ln[0]
        if dof: bl.A.curve(D,'dof.focus_distance',Fo,typ='CAMERA'); bl.A.curve(D,'dof.aperture_fstop',Fs,typ='CAMERA'); s.etoiles_floues(np.array([l*l/(max(.1,f)*1000*q*36) for l,f,q in zip(Ln,Fo,Fs)]))
    def etoiles_floues(s,b,a=.0025,z=.0065):
        """les étoiles s'effacent quand le fond devient flou (b = diamètre du flou en hauteurs d'image) : sinon quelques rayons isolés deviennent des éclats gris"""
        m=bl.bpy.data.materials.get('etoile'); o=bl.bpy.data.objects.get('etoiles')
        if m is None or o is None or b.max()<=a: return
        e=next((q for q in m.node_tree.nodes if q.type=='EMISSION'),None)
        if e is None: return
        s.k_et=s.__dict__.get('k_et',e.inputs[1].default_value); u=np.clip((b-a)/(z-a),0,1); k=1-u*u*(3-2*u)
        if k.max()<=.01: o.hide_render=True
        else: bl.A.curve(m.node_tree,'nodes["%s"].inputs[1].default_value'%e.name,list(s.k_et*k),typ='NODETREE')
    def brume(s,**k):
        """brume animée : dens=fn(t), max=fn(t)..."""
        g=mats.haze_group()
        for n,f in k.items(): bl.A.curve(g,'nodes["%s"].outputs[0].default_value'%n,[f(t) for t in s.t],typ='NODETREE')
    def face(s,c,fn): s.faces.append((c,fn))
    def camk(s,K,foc=None,fs=2.4,hand=.35,secousses=(),mode='ez',derive=(0,0,0),dof=True,trem=0.):
        """caméra par clés [(t, position, cible, champ, roulis)] ; position/cible = points ou fonctions du temps ; secousses [(t0, force)]"""
        ev=lambda q,t: np.asarray(q(t) if callable(q) else q,float)
        def f(t):
            i=max([j for j in range(len(K)) if K[j][0]<=t] or [0]); a=K[i]; b=K[min(i+1,len(K)-1)]; h=b[0]-a[0]; u=0. if h<=1e-6 else min(1,max(0,(t-a[0])/h)); m=b[5] if len(b)>5 else mode; u=u*u*(3-2*u) if m=='ez' else 1-(1-u)**3 if m=='out' else u**2.4 if m=='in' else back(u,0,1,1.3) if m=='back' else (0. if u<1 else 1.) if m=='cut' else u
            g=lambda k,d: lerp(a[k] if len(a)>k else d,b[k] if len(b)>k else d,u); p=L3(ev(a[1],t),ev(b[1],t),u)+np.asarray(derive,float)*(t/s.dur-.5); q=L3(ev(a[2],t),ev(b[2],t),u); return dict(p=p,t=q,fov=g(3,42),roll=g(4,0),fs=fs(t) if callable(fs) else fs,foc=(np.linalg.norm(ev(foc,t)-p) if foc is not None else None))
        s.camera(f,shake=lambda t: sum([sh(t,q[0],q[1],q[2] if len(q)>2 else .45) for q in secousses],np.zeros(3))+trem*np.array([fx.noise1(t*24,1),fx.noise1(t*22,2),fx.noise1(t*20,3)]),hand=hand,dof=dof)
    def pts(s,Ws,j,off=(0,0,0),f=2.2,z=1.):
        """trajectoire lissée d'un point attaché à une articulation (pour la caméra) -> fonction du temps"""
        A=np.array([(w[j]@np.array([*off,1.]))[:3] for w in Ws]) if isinstance(Ws[0],dict) else np.array([(w@np.array([*off,1.]))[:3] for w in Ws]); A=fx.spring(A,f,z) if f else A
        return lambda t: np.array([np.interp(t,s.t,A[:,q]) for q in range(3)])
    def ecran(s,pos,i):
        """point du monde -> position dans l'image (0..1, 0..1) et distance (négative si derrière)"""
        i=min(max(int(i),0),s.n-1); q=np.linalg.inv(s.camM[i])@np.append(np.asarray(pos,float),1.); z=-q[2]; k=math.tan(math.radians(s.fov[i])/2)*2*max(abs(z),1e-6); return .5+q[0]/(k*s.W/s.H),.5-q[1]/k,z
    def out(s,q=''): d='/home/user/anime/out/%s%s'%(s.nom,q); os.makedirs(d,exist_ok=True); return d
    def rendu(s,mode='final',frames=None,step=1):
        """mode : 'final' (EXR + JPEG 1080x1920) ou 'essai' (petit, rapide)"""
        ess=mode!='final'; W,H,spp=(s.W,s.H,s.spp) if not ess else (324,576,2); sc=bl.setup(W,H,spp,blur=s.blur); sc.cycles.transparent_max_bounces=getattr(s,'transp',16); d=s.out('_essai' if ess else ''); [os.remove(q) for q in __import__('glob').glob(d+'/*.jpg')] if ess else None; fr=[i for i in (frames if frames is not None else range(0,s.n,step)) if 0<=i<s.n]; T0=time.time(); k=0
        for c,fn in s.faces: c.face_seq(fn,fr,d,768 if not ess else 384)
        for i in fr:
            j='%s/%04d.jpg'%(d,i)
            if not ess and os.path.exists(j): continue
            t=i/FPS
            e='%s/%04d.exr'%(d,i); dt=bl.render(e,i+1); print('  %d %.1f s'%(i,dt),flush=True) if not ess and k<6 else None; g=dict(s.g); g.update(s.gf(t)); tr=time.time(); im=post.grade(post.read(e),seed=i,**{**g,**(dict(out=None,grain=0,sharp=0) if ess else {})}); post.save(j,im,95 if not ess else 85); os.remove(e) if ess else None; k+=1
        print('%s : %d images en %.0f s (%.1f s/image)'%(s.nom,k,time.time()-T0,(time.time()-T0)/max(1,k)),flush=True)
def planche(nom,cols=8,pas=2,w=170,essai=True,out=None):
    """planche-contact d'un plan rendu"""
    import glob; F=sorted(glob.glob('/home/user/anime/out/%s%s/*.jpg'%(nom,'_essai' if essai else '')))[::pas]; I=[cv2.imread(f) for f in F]; h=int(I[0].shape[0]*w/I[0].shape[1]); I=[cv2.putText(cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA),os.path.basename(f)[:4],(4,14),0,.42,(255,255,255),1,cv2.LINE_AA) for i,f in zip(I,F)]
    while len(I)%cols: I.append(np.zeros_like(I[0]))
    p=out or '/home/user/anime/tests/pl_%s.jpg'%nom; cv2.imwrite(p,np.concatenate([np.concatenate(I[i:i+cols],1) for i in range(0,len(I),cols)])); return p

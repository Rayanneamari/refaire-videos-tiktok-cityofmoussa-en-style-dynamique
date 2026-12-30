"""Combat : pieds posés, armes tenues, lame de feu, traînées, étincelles, chocs, pierres, sol mouillé, effets d'écran."""
from jeu import *
from cast import *
import cast
# ------------------------------------------------------------------ outils de temps et de trajectoires
def nv(v): v=np.asarray(v,float); return v/max(1e-9,np.linalg.norm(v))
def mode(t,ta,d,m='ez'):
    u=min(1,max(0,(t-ta)/max(1e-6,d)))
    return back(t,ta,ta+d,1.7) if m=='back' else elast(t,ta,ta+d*3) if m=='elast' else u**2.6 if m=='in' else 1-(1-u)**3 if m=='out' else u if m=='lin' else (1. if u>=1 else 0.) if m=='cut' else u*u*(3-2*u)
def slerp(a,b,u):
    a,b=nv(a),nv(b); d=min(1,max(-1,float(a@b))); w=math.acos(d)
    if w<1e-4: return b
    if w>math.pi-1e-3: b=nv(b+np.array([.02,.01,.03])); d=float(a@b); w=math.acos(max(-1,d))
    return nv(a*math.sin((1-u)*w)/math.sin(w)+b*math.sin(u*w)/math.sin(w))
def cles(t,K):
    """clés [(début, valeur, durée, mode)] enchaînées ; valeur = nombre ou vecteur"""
    v=np.asarray(K[0][1],float)
    for k in K[1:]:
        if t>=k[0]: u=mode(t,k[0],k[2] if len(k)>2 else .2,k[3] if len(k)>3 else 'ez'); v=v+(np.asarray(k[1],float)-v)*u
    return v
class Suivi:
    """suite de matrices interpolée finement (pour les traînées et les flammes)"""
    def __init__(s,Ms,sub=8):
        Ms=np.asarray(Ms,float); n=len(Ms); s.sub=sub; f=np.linspace(0,n-1,(n-1)*sub+1); i=np.minimum(f.astype(int),max(0,n-2)); u=(f-i)[:,None,None]
        if n==1: s.M=Ms.copy(); return
        P0,P1=Ms[np.maximum(i-1,0),:3,3],Ms[i,:3,3]; P2,P3=Ms[i+1,:3,3],Ms[np.minimum(i+2,n-1),:3,3]; q=u[:,:,0]; p=.5*(2*P1+(P2-P0)*q+(2*P0-5*P1+4*P2-P3)*q*q+(3*P1-P0-3*P2+P3)*q**3)
        R=Ms[i,:3,:3]*(1-u)+Ms[i+1,:3,:3]*u; sc=np.linalg.norm(Ms[i,:3,2],axis=1)*(1-u[:,0,0])+np.linalg.norm(Ms[i+1,:3,2],axis=1)*u[:,0,0]; z=R[:,:,2]; z/=np.maximum(1e-9,np.linalg.norm(z,axis=1,keepdims=True)); x=R[:,:,0]; x=x-z*(x*z).sum(1,keepdims=True); x/=np.maximum(1e-9,np.linalg.norm(x,axis=1,keepdims=True)); y=np.cross(z,x)
        s.M=np.zeros((len(f),4,4)); s.M[:,3,3]=1; s.M[:,:3,0]=x*sc[:,None]; s.M[:,:3,1]=y*sc[:,None]; s.M[:,:3,2]=z*sc[:,None]; s.M[:,:3,3]=p
    def at(s,t): return s.M[np.clip(np.round(np.asarray(t)*FPS*s.sub).astype(int),0,len(s.M)-1)]
    def pt(s,t,p): M=s.at(t); return M[...,:3,:3]@np.asarray(p,float)+M[...,:3,3]
# ------------------------------------------------------------------ jambes : pieds posés au sol
def appuis(K,d=.17,h=.13):
    """pas d'un pied : [(instant d'arrivée, x, y)] -> fonction (x,y,z)"""
    def f(t):
        a=K[0]
        for b in K[1:]:
            if t>=b[0]: a=b; continue
            t0=b[0]-(b[3] if len(b)>3 else d)
            if t>t0: u=(t-t0)/(b[0]-t0); e=u*u*(3-2*u); return np.array([a[1]+(b[1]-a[1])*e,a[2]+(b[2]-a[2])*e,h*math.sin(math.pi*u)])
            break
        return np.array([a[1],a[2],0.])
    return f
def pieds(c,Ps,F,air=None,repli=None,bout=None):
    """F=dict(R=fn,L=fn) : semelles dans le monde ; air(t) 0..1 : jambes repliées, repli=dict(R=(x,y,z)) depuis la hanche ; bout(t,d) : pointe vers le bas (degrés)"""
    b=(c.leg-c.knee)-c.chev; a=c.knee; Rp=repli or dict(R=(-.03,-.10,-.26),L=(.03,.12,-.30))
    for i,p in enumerate(Ps):
        t=i/FPS; I=np.linalg.inv(T(p['x'],p['y'],p['z'])@RZ(p['yaw'])@RX(p['pitch'])@RY(p['roll'])@S(p['sx'],p['sx'],p['sz'])); w=air(t) if air else 0.
        for d,sg in (('R',1),('L',-1)):
            hip=np.array([-sg*c.off['legL'][0],0,c.leg+p['hz']]); v=(I@np.append(np.asarray(F[d](t),float)+[0,0,c.chev],1.))[:3]-hip if d in F else np.array([0,0,-a-b]); v=v+(np.asarray(Rp[d],float)-v)*w; L=np.linalg.norm(v); mx=a+b-.003; mn=abs(a-b)+.02
            if L>mx or L<mn: v=v*(min(mx,max(mn,L))/max(L,1e-6)); L=min(mx,max(mn,L))
            k=math.pi-math.acos(max(-1,min(1,(a*a+b*b-L*L)/(2*a*b)))); y1=b*math.sin(k); z1=-(a+b*math.cos(k)); th=math.asin(max(-.9,min(.9,v[0]/z1))); z2=z1*math.cos(th); g=math.degrees(math.atan2(z2,y1)-math.atan2(v[2],v[1])); g=(g+180)%360-180
            p['g'+d]=g; p['k'+d]=math.degrees(k); p['q'+d]=math.degrees(th)*sg; p['r'+d]=-math.degrees(th)*sg*math.cos(math.radians(g))*(1-w); p['f'+d]=(g-math.degrees(k)-p['pitch'])*(1-.55*w)+(bout(t,d) if bout else 0)+26*w
    return Ps
def course(Ps,t0,t1,foul=1.15,amp=1.,v=None):
    """course : cycle de jambes calé sur la distance parcourue, buste penché, bras libres en balancier"""
    s=0.; X=np.array([[p['x'],p['y']] for p in Ps]); D=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]
    for i,p in enumerate(Ps):
        t=i/FPS; w=ease(t,t0,t0+.10)*(1-ease(t,t1-.08,t1))*amp
        if w<=0: continue
        ph=2*math.pi*D[i]/foul; sn,cs=math.sin(ph),math.cos(ph); 
        for d,q in (('R',1),('L',-1)): g=8+52*q*sn; k=18+58*max(0,-q*cs*.6+(.55 if q*sn<0 else .15)); p['g'+d]=lerp(p['g'+d],g,w); p['k'+d]=lerp(p['k'+d],k,w); p['q'+d]=lerp(p['q'+d],2,w); p['f'+d]=lerp(p['f'+d],g*.45-k*.55+8,w)
        p['hz']+=w*(-.05+.055*abs(cs)); p['tz']+=w*13*sn; p['ty']+=w*4*cs; p['z']+=w*.05*abs(cs)
    return Ps
def pivot(p,h=.76):
    """salto : pitch/roll tournent autour du bassin et non des pieds"""
    R=(RZ(p['yaw'])@RX(p['pitch'])@RY(p['roll']))[:3,:3]; o=np.array([0,0,h])-R@np.array([0,0,h]); p['x']+=o[0]; p['y']+=o[1]; p['z']+=o[2]; return p
def dirs(t,K):
    """directions clés [(début, vecteur, durée, mode)] enchaînées sur la sphère"""
    a=nv(K[0][1])
    for k in K[1:]:
        if t>=k[0]: a=slerp(a,k[1],mode(t,k[0],k[2] if len(k)>2 else .2,k[3] if len(k)>3 else 'ez'))
    return a
def oriente(c,Ps,A,f):
    """force la direction de l'arme dans le monde ; f(t) -> (direction, poids 0..1)"""
    for i,p in enumerate(Ps):
        d,k=f(i/FPS)
        if k<=0: continue
        R=c.world(p)['torso'][:3,:3]; R=R/np.linalg.norm(R[:,0]); A[i]=nv(R.T@slerp(R@A[i],np.asarray(d,float),k))
    return A
def pointe_sol(c,Ps,A,w,L=1.36,z=.05):
    """incline l'arme pour que sa pointe frotte le sol ; w(t) 0..1 ; A = axes dans le repère du torse"""
    for i,p in enumerate(Ps):
        k=w(i/FPS)
        if k<=0: continue
        W=c.world(p); R=W['torso'][:3,:3]; R=R/np.linalg.norm(R[:,0]); h=(W['handR']@np.array([0,0,-.075,1.]))[:3]; a=R@A[i]; s=max(-.95,min(.95,(z-h[2])/(L(i/FPS) if callable(L) else L))); q=a[:2]/max(1e-6,np.linalg.norm(a[:2])); A[i]=nv(R.T@slerp(a,np.array([*(q*math.sqrt(1-s*s)),s]),k))
    return A
# ------------------------------------------------------------------ armes
def coulisse(Ms,g):
    """fait glisser une arme d'hast dans les mains : g(t) mètres vers la pointe (prise près du talon pour les grands coups)"""
    M=np.array(Ms,float)
    for i in range(len(M)): M[i][:3,3]+=nv(M[i][:3,2])*g(i/FPS)
    return M
def arme(c,Ps,K,gauche=None,coudes=None,dec=None):
    """clés de l'arme dans le repère du torse : [(début, main droite, axe, durée, mode)] ; gauche : distance de la main gauche le long de l'axe (fonction du temps ou None).
    Place les mains par cinématique inverse ; renvoie les axes (repère du torse)"""
    h=np.asarray(K[0][1],float); a=nv(K[0][2]); A=[]
    for i,p in enumerate(Ps):
        t=i/FPS; h=np.asarray(K[0][1],float); a=nv(K[0][2])
        for k in K[1:]:
            if t>=k[0]: u=mode(t,k[0],k[3] if len(k)>3 else .2,k[4] if len(k)>4 else 'ez'); h=h+(np.asarray(k[1],float)-h)*u; a=slerp(a,k[2],u)
        if dec is not None:
            d=np.asarray(dec(t),float)
            if np.linalg.norm(d)>1e-5: q=dict(p); q.pop('ikR',None); q.pop('ikL',None); R=c.world(q)['torso'][:3,:3]; h=h+R.T@d/max(1e-6,np.linalg.norm(R[:,0])**2)
        p['ikR']=h; e=(coudes or {}).get('R',(-.75,.35,-.75)); p['elR']=nv(e(t) if callable(e) else e); g=gauche(t) if callable(gauche) else gauche
        if g is not None: p['ikL']=h+a*g; e=(coudes or {}).get('L',(.75,.35,-.75)); p['elL']=nv(e(t) if callable(e) else e)
        A.append(a)
    return np.array(A)
def matrices_arme(Ws,A,ref=(1,0,0),main='handR',off=(0,0,-.075),taille=None,auto=True):
    """matrices de l'arme dans le monde : elle est dans la main, son plat suit le mouvement (tranchant devant)"""
    n=len(Ws); O=np.array([(w[main]@np.append(off,1.))[:3] for w in Ws]); Z=np.array([nv(w['torso'][:3,:3]@a) for w,a in zip(Ws,A)]); R0=np.array([nv(w['torso'][:3,:3]@np.asarray(ref(i/FPS) if callable(ref) else ref,float)) for i,w in enumerate(Ws)]); tip=O+Z*1.1; V=np.gradient(tip,axis=0)*FPS; Ms=[]; xp=None
    for i in range(n):
        x=R0[i]-Z[i]*(R0[i]@Z[i]); x=nv(x) if np.linalg.norm(x)>.05 else nv(np.cross(Z[i],[.3,.9,.2]))
        if auto:
            v=V[i]-Z[i]*(V[i]@Z[i]); s=np.linalg.norm(v); k=float(ss(2.,6.,s))
            if s>1e-3: v=v/s; v=v if (xp is None or v@xp>=0) else -v; x=x if x@v>=0 else -x; x=nv(x*(1-k)+v*k)
        if xp is not None and auto: x=x if x@xp>=0 else -x; x=nv(x*.55+xp*.45); x=nv(x-Z[i]*(x@Z[i]))
        xp=x; m=np.eye(4); q=1. if taille is None else max(1e-3,float(taille[i])); m[:3,0]=x*q; m[:3,1]=np.cross(Z[i],x)*q; m[:3,2]=Z[i]*q; m[:3,3]=O[i]; Ms.append(m)
    return np.array(Ms)
def tenue(c,Ps,K,gauche=None,coudes=None,ref=(1,0,0),dec=None,taille=None,auto=True):
    """pose les mains sur l'arme et renvoie (axes, matrices) sans rien écrire dans la scène"""
    A=arme(c,Ps,K,gauche,coudes,dec); return A,matrices_arme([c.world(p) for p in Ps],A,ref,taille=taille,auto=auto)
def lisse(t,T_,G,av=None):
    """décalage qui vaut G[k] à l'instant T_[k], adouci entre les coups"""
    T_=list(T_); 
    if t<=T_[0]: return np.asarray(G[0],float)*(1. if av is None else ease(t,T_[0]-av,T_[0]-.02))
    for k in range(len(T_)-1):
        if t<T_[k+1]: u=ease(t,T_[k]+.10,max(T_[k]+.12,T_[k+1]-.02)); return np.asarray(G[k],float)*(1-u)+np.asarray(G[k+1],float)*u
    return np.asarray(G[-1],float)
def croise(MA,Qs,mkB,T_,za=(.30,1.25),zb=(-.9,1.35),dit='',mx=.45,rampe=None):
    """règle le porteur de l'arme B (Qs : position au sol, hauteur des mains) pour qu'elle rencontre l'arme A aux instants T_ ;
    mkB(Qs,dec) -> matrices. Renvoie (matrices B, points de contact)"""
    n=len(MA); ix=[min(n-1,int(math.ceil(h*FPS-1e-6))) for h in T_]; G=[np.zeros(3) for _ in T_]; Z=[0. for _ in T_]; X0=[(q['x'],q['y']) for q in Qs]
    dec=lambda t: np.array([0,0,float(sum(z*ease(t,h-.16,h-.015)*(1-ease(t,h+.12,h+.42)) for z,h in zip(Z,T_)))])
    for it in range(6):
        for i,q in enumerate(Qs): g=lisse(i/FPS,T_,G,rampe); q['x'],q['y']=X0[i][0]+g[0],X0[i][1]+g[1]
        MB=mkB(Qs,dec); r=[]
        for k,i in enumerate(ix):
            a,b=ecart(MA[i],za,MB[i],zb[k] if isinstance(zb[0],(tuple,list)) else zb); v=a-b; r.append((float(np.linalg.norm(v)),v,(a+b)/2))
            if it<5: G[k]=G[k]+np.array([v[0],v[1],0]); Z[k]=float(np.clip(Z[k]+v[2],-mx,mx))
    print('   contacts',dit,'; '.join('%.2f s : écart %.0f mm, corps déplacé de (%.2f, %.2f), mains %+.2f, point %s'%(h,1000*q[0],g[0],g[1],z,np.round(q[2],2).tolist()) for h,q,g,z in zip(T_,r,G,Z)),flush=True); return MB,[q[2] for q in r]
def ecart(Ma,za,Mb,zb):
    """plus court chemin entre deux armes : (point sur a, point sur b)"""
    p,u=Ma[:3,3]+Ma[:3,2]*za[0],Ma[:3,2]*(za[1]-za[0]); q,v=Mb[:3,3]+Mb[:3,2]*zb[0],Mb[:3,2]*(zb[1]-zb[0]); S_=np.linspace(0,1,120); A=p+u*S_[:,None]; B=q+v*S_[:,None]; d=np.linalg.norm(A[:,None]-B[None],axis=2); i,j=np.unravel_index(np.argmin(d),d.shape); return A[i],B[j]
# ------------------------------------------------------------------ l'éteignoir de guerre du Souffleur
HZ0,HZ1=-1.10,1.45
def cone_guerre():
    """le cône seul, accroche à l'origine"""
    for a,b in (('nuit2',dict(rough=.9)),): M(a,'#0b0d1a',**b) if a not in mats.DEF else None
    k=lathe([(.118,-.300),(.126,-.296,.004),(.112,-.255,.012),(.060,-.09,.03),(.024,.0,.012),(.016,.03,.004),(0,.038)],36,'dsteel').at(0,0,-.04); return join([k,torus(.121,.007,36,8,'silver').at(0,0,-.335),torus(.064,.005,28,8,'silver').at(0,0,-.13),lathe([(0,-.05),(.054,-.10),(.112,-.288)],30,'nuit2').at(0,0,-.04)])
def hallebarde(part='tout',zc=1.02,cone=True):
    """longue hampe, croissant de lune d'un côté, cône à éteindre de l'autre, pointe au bout ; tenue à z=0. part : tout, bas (coupée à zc), haut"""
    z1=HZ1; hm=lambda a,b: tube([(0,0,a),(0,0,(a+b)/2),(0,0,b)],.0195,14,'staff'); g=[]
    if part!='haut': g+=[hm(HZ0,z1 if part=='tout' else zc),lathe([(0,-.20),(.012,-.13,.004),(.030,-.05,.008),(.026,.0,.004),(0,.01)],16,'silver').at(0,0,HZ0)]+[torus(.024,.008,22,8,'silver').at(0,0,z) for z in (HZ0+.05,-.62,-.34,.34,.62)]
    if part!='bas':
        if part=='haut': g.append(hm(zc,z1))
        c=ell(0,0,.250,.250,60).difference(ell(.120,.035,.225,.225,60)).intersection(Polygon([(-.5,-.5),(.06,-.5),(.06,.5),(-.5,.5)])); g+=[extrude(c,.022,.010,'silver',back=True).at(-.012,.011,z1-.07),lathe([(0,-.05),(.036,-.045,.01),(.030,.03,.01),(.040,.06,.008),(.020,.10,.01),(.012,.30,.01),(0,.40)],18,'silver').at(0,0,z1-.02),tube(smoothpts([(0,0,z1-.02),(.06,0,z1+.12),(.17,0,z1+.17),(.255,0,z1+.11)],20),.013,10,'silver'),torus(.026,.008,20,8,'silver').rx(90).at(.255,0,z1+.085)]
        if cone: k=lathe([(.118,-.300),(.126,-.296,.004),(.112,-.255,.012),(.060,-.09,.03),(.024,.0,.012),(.016,.03,.004),(0,.038)],36,'dsteel'); g+=[k.at(.255,0,z1+.045),torus(.121,.007,36,8,'silver').at(.255,0,z1-.250),torus(.064,.005,28,8,'silver').at(.255,0,z1-.045),lathe([(0,-.275),(.112,-.288)],30,'nuit2').at(.255,0,z1+.045)]
    return join(g)
# ------------------------------------------------------------------ la lame-plume
def barbe_mat(name,cols=('#fff4cc','#ffc94e','#ff7c18','#d92c08'),k=(5.2,3.6,2.1,1.0)):
    """barbes incandescentes : claires près de la tige, rouges au bout ; le feu court le long"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); sp=nt.n('SeparateColor'); nt.l(nt.n('Attribute',attribute_name='Col').outputs[0],sp.inputs[0]); tv=nt.N.new('ShaderNodeValue'); tv.name='t'; co=nt.n('TexCoord'); mp=nt.n('Mapping'); nt.l(co.outputs['Object'],mp.inputs[0]); cb=nt.n('CombineXYZ'); nt.l(nt.math('MULTIPLY',tv.outputs[0],-1.9),cb.inputs[2]); nt.l(cb.outputs[0],mp.inputs['Location']); mp.inputs['Scale'].default_value=(5.,5.,3.2); no=nt.n('TexNoise'); no.inputs['Scale'].default_value=1.6; no.inputs['Detail'].default_value=3.; no.inputs['Distortion'].default_value=.8; nt.l(mp.outputs[0],no.inputs['Vector'])
    q=nt.math('ADD',sp.outputs[0],nt.math('MULTIPLY',nt.math('SUBTRACT',no.outputs[0],.5),.95),cl=True); c=nt.ramp(q,[(0.,hx(cols[0])),(.30,hx(cols[1])),(.66,hx(cols[2])),(1.,hx(cols[3]))]); s=nt.ramp(q,[(0.,k[0]/10),(.30,k[1]/10),(.66,k[2]/10),(1.,k[3]/10)]); e=nt.n('Emission'); nt.l(c,e.inputs[0]); nt.l(nt.math('MULTIPLY',s,10.),e.inputs[1]); mats.finish(nt,e.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
def combat_mats():
    M('tigeF','#fff6d8',rough=.5,emi='#fff0c0',emi_k=9.,hz=False); M('barbeF',barbe_mat); M('etinc','#ffd890',rough=.5,emi='#ffc060',emi_k=16.,hz=False); M('etincB','#d8ecff',rough=.5,emi='#a8d4ff',emi_k=12.,hz=False); M('blancC','#fff4dc',rough=.5,emi='#fff0d0',emi_k=26.,hz=False); M('blancF','#e6f2ff',rough=.5,emi='#d4e8ff',emi_k=20.,hz=False)
    M('plumeB','#f4f2ee',rough=.62,sheen=.3,emi='#dfe6ff',emi_k=.10,hz=False); M('tigeB','#e9dcc0',rough=.5,hz=False); M('plumeL','#fdfaf2',rough=.62,sheen=.3,emi='#f4f0ff',emi_k=.60,hz=False); M('tigeL','#fff3da',rough=.5,emi='#fff0d0',emi_k=1.3,hz=False)
    M('feuL',fx.ruban_mat,cols=('#7a1204','#ff5a10','#ffb330','#fff0bc'),k=(.35,1.5,4.2),thr=.375,soft=.20,scale=(1.25,.95),scroll=3.4); M('feuL2',fx.ruban_mat,cols=('#5a0a05','#ff4408','#ff9a22','#ffe49a'),k=(.25,1.1,2.8),thr=.43,soft=.18,scale=(1.5,1.2),scroll=4.4)
    M('sillF',sillage_mat); M('sillB',sillage_mat,cols=('#1d3c9c','#4f8cf0','#a8d2ff','#f2f9ff'),k=(.25,1.0,2.6)); M('goutte','#dfeaff',rough=.06,trans=.0,spec=1.,coat=1.,hz=False)
def sillage_mat(name,cols=('#7a1203','#ff5410','#ffb638','#fff6d6'),k=(.35,1.6,4.3)):
    """traînée d'arme : stries nettes le long du mouvement, bord de fuite déchiré, ligne claire à la pointe ; Col.r opacité, Col.g chaleur"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); s=nt.n('SeparateXYZ'); nt.l(nt.n('UVMap',uv_map='UVMap').outputs[0],s.inputs[0]); ac=nt.n('SeparateColor'); nt.l(nt.n('Attribute',attribute_name='Col').outputs[0],ac.inputs[0]); x,y=s.outputs[0],s.outputs[1]
    def bruit(sx,sy,det,dis,z):
        cb=nt.n('CombineXYZ'); nt.l(nt.math('MULTIPLY',x,sx),cb.inputs[0]); nt.l(nt.math('MULTIPLY',y,sy),cb.inputs[1]); cb.inputs[2].default_value=z; no=nt.n('TexNoise'); no.inputs['Scale'].default_value=1.; no.inputs['Detail'].default_value=det; no.inputs['Distortion'].default_value=dis; nt.l(cb.outputs[0],no.inputs['Vector']); return no.outputs[0]
    f1=bruit(9.,.55,2.,.25,1.3); f2=bruit(26.,1.1,1.,.1,7.7); f=nt.math('ADD',nt.math('MULTIPLY',f1,.72),nt.math('MULTIPLY',f2,.36)); pt=nt.math('EXPONENT',nt.math('MULTIPLY',nt.math('POWER',nt.math('DIVIDE',nt.math('SUBTRACT',x,.90),.075),2.),-1.)); base=nt.math('DIVIDE',nt.math('ADD',x,1.),.9,cl=True)
    h=nt.math('ADD',nt.math('MULTIPLY',nt.math('SUBTRACT',f,.34),2.1),nt.math('MULTIPLY',nt.math('SUBTRACT',ac.outputs[0],.62),1.25)); a=nt.math('ADD',nt.math('MULTIPLY',nt.math('MULTIPLY',nt.math('DIVIDE',h,.30,cl=True),base),nt.math('DIVIDE',ac.outputs[0],.28,cl=True)),nt.math('MULTIPLY',pt,ac.outputs[0]),cl=True)
    q=nt.math('ADD',nt.math('MULTIPLY',nt.math('MULTIPLY',ac.outputs[1],nt.math('ADD',.35,nt.math('MULTIPLY',f,.9))),nt.math('ADD',.45,nt.math('MULTIPLY',base,.55))),nt.math('MULTIPLY',nt.math('MULTIPLY',pt,.55),ac.outputs[1]),cl=True); c=nt.ramp(q,[(0.,hx(cols[0])),(.30,hx(cols[1])),(.62,hx(cols[2])),(1.,hx(cols[3]))]); st=nt.ramp(q,[(0.,k[0]/10),(.45,k[1]/10),(1.,k[2]/10)]); em=nt.n('Emission'); nt.l(c,em.inputs[0]); nt.l(nt.math('MULTIPLY',st,10.),em.inputs[1]); tr=nt.n('BsdfTransparent'); mx=nt.n('MixShader'); nt.l(a,mx.inputs[0]); nt.l(tr.outputs[0],mx.inputs[1]); nt.l(em.outputs[0],mx.inputs[2]); mats.finish(nt,mx.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
LP=dict(L=1.42,W=.205)
def prof_plume(u): return np.sin(np.pi*np.clip(.055+.90*np.asarray(u,float)**.88,0,1))**.72
def lame_plume(L=LP['L'],W=LP['W'],nb=40,seed=4):
    """la plume devenue lame : tige claire, barbes de feu, encoches ; poignée en z=0, pointe en z=L"""
    r=random.Random(seed); xq=lambda z: .055*math.sin(math.pi*max(0,z)/L)*(max(0,z)/L); g=[]; zz=np.linspace(-.17,L*.985,30); g.append(tube(np.stack([[xq(z) for z in zz],np.zeros(30),zz],1),np.interp(zz,[-.17,-.09,.1,L*.6,L],[.004,.015,.018,.011,.003]),10,'tigeF'))
    pl=[]; pr=[]
    for u in np.linspace(0,1,44): z=.14+u*(L-.16); w=float(prof_plume(u))*W*.80; pl.append((xq(z)-w,z+w*.9)); pr.append((xq(z)+w,z+w*.9))
    pg=Polygon([(xq(.10),.10)]+pr+[(xq(L),L)]+pl[::-1]).buffer(0); v=extrude(pg,.010,.003,'barbeF',back=True).at(0,.005,0); d=np.abs(v.v[:,0]-np.array([xq(z) for z in v.v[:,2]])); v.c=np.stack([np.clip(.30+d/W*.75,0,1),np.ones(len(d)),np.ones(len(d))],1).astype(F); g.append(v)
    for j in range(nb):
        u=j/(nb-1); z=.12+u*(L-.20); w=float(prof_plume(u))*W
        for s in (-1,1):
            k=(.62 if r.random()<.13 else 1.)*r.uniform(.94,1.12); dy=r.uniform(-.022,.022); a=(xq(z),0,z); c=(xq(z)+s*w*k,dy,z+w*k*1.30+.05); b=(xq(z)+s*w*k*.66,dy*.5,z+w*k*.42); q=lock(a,b,c,r.uniform(.019,.026),'barbeF',8,6,.42,tip=.05,up=(0,1,0)); t=np.clip(np.linalg.norm(q.v-np.array(a),axis=1)/max(.05,np.linalg.norm(np.array(c)-np.array(a))),0,1); q.c=np.stack([np.clip(.10+.82*t,0,1),np.ones(len(t)),np.ones(len(t))],1).astype(F); g.append(q)
    return join(g)
def lame_blanche(lum=False):
    """la même plume, éteinte : blanche, à peine roussie au bout"""
    k='L' if lum else 'B'; m=lame_plume(); m.mats=['tige'+k if str(q)=='tigeF' else 'plume'+k for q in m.mats]
    u=np.clip((m.v[:,2]/LP['L']-.80)/.24,0,1)[:,None]**1.6; m.c=(1-u)*np.ones((len(m.v),3))+u*np.array([[.42,.30,.22]]); return m      # la couleur des sommets servait au feu : blanc partout, bout roussi
def points_lame(L=LP['L'],W=LP['W'],n=34,seed=1):
    """points d'où partent les flammes : les deux bords, la tige, la pointe"""
    r=np.random.default_rng(seed); u=np.linspace(.03,1,n); z=.14+u*(L-.16); w=prof_plume(u)*W; x0=.055*np.sin(np.pi*z/L)*z/L; P=[];N=[]
    for s in (-1,1): P.append(np.stack([x0+s*w*r.uniform(.55,.95,n),r.uniform(-.02,.02,n),z+w*.8],1)); N.append(np.stack([np.full(n,s*.8),r.uniform(-.4,.4,n),np.full(n,.6)],1))
    P.append(np.stack([x0[::2],np.zeros(len(x0[::2])),z[::2]],1)); N.append(np.stack([r.uniform(-.3,.3,len(x0[::2])),r.uniform(-.5,.5,len(x0[::2])),np.full(len(x0[::2]),.6)],1)); k=7; P.append(np.stack([np.full(k,x0[-1])+r.uniform(-.02,.02,k),r.uniform(-.02,.02,k),np.full(k,L)+r.uniform(-.06,.02,k)],1)); N.append(np.stack([r.uniform(-.4,.4,k),r.uniform(-.4,.4,k),np.ones(k)],1)); return np.concatenate(P),np.concatenate(N)
def langues(P,S_,pts,nor,nom,force=None,vie=.20,m=10,l=(.045,.105),up=1.0,out=.55,turb=.50,seed=0,mat='feuL',nw=5):
    """langues de feu : chacune suit le chemin parcouru par son point d'attache, monte et se tord ; ruban tourné vers la caméra"""
    r=np.random.default_rng(seed); K=len(pts); V=vie*r.uniform(.5,1.4,K); ph=r.uniform(0,60,(K,3)); wd=r.uniform(*l,K); u=np.linspace(0,1,m); ag=u[None]*V[:,None]; pr=np.sin(np.pi*(u*.84+.13))**.85*(1-.25*u); n=P.n; Vs=[]
    for i in range(n):
        t=i/FPS; MM=S_.at(t-ag); p=np.einsum('kmij,kj->kmi',MM[...,:3,:3],pts)+MM[...,:3,3]; nn=np.einsum('kmij,kj->kmi',MM[...,:3,:3],nor); sc=np.linalg.norm(MM[...,:3,2],axis=-1); nn/=np.maximum(1e-6,np.linalg.norm(nn,axis=-1,keepdims=True)); f=1. if force is None else force(t)
        p=p+nn*(out*ag*np.exp(-3.*ag)*sc)[...,None]*1.6; p[...,2]+=(up*ag+2.4*ag*ag)*np.minimum(1,sc*1.4); w=2*math.pi
        for q in range(3): p[...,q]+=turb*ag*.42*(np.sin(w*(1.9+.4*q)*(t-ag*.6)+ph[:,q:q+1]+u*4.4)+.55*np.sin(w*(4.1+.7*q)*(t-ag*.4)+ph[:,q:q+1]*2.1+u*8.))
        tg=np.gradient(p,axis=1); vw=P.camM[i][:3,3]-p; sd=np.cross(tg,vw); sd/=np.maximum(1e-6,np.linalg.norm(sd,axis=-1,keepdims=True)); h=(wd[:,None]*pr*f*np.minimum(1.,sc*1.3))[...,None]; Vs.append(np.stack([p+sd*h*x for x in np.linspace(-1,1,nw)],2).reshape(-1,3))
    x=np.linspace(-1,1,nw); UV=np.zeros((K,m,nw,2)); UV[...,0]=x; UV[...,1]=(ag*7.)[:,:,None]+ph[:,:1,None]; al=(np.clip((1-u)*1.5,0,1)*np.clip(u*9+.35,0,1)); C=np.ones((K,m,nw,3)); C[...,0]=al[None,:,None]; C[...,1]=(1-.45*u)[None,:,None]; g=np.arange(K*m*nw).reshape(K,m,nw); a0,a1,a2,a3=g[:,:-1,:-1].ravel(),g[:,1:,:-1].ravel(),g[:,1:,1:].ravel(),g[:,:-1,1:].ravel()
    me=Mesh(Vs[0],np.tile([0,-1.,0],(K*m*nw,1)),UV.reshape(-1,2),np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]),mat,c=C.reshape(-1,3)); o=bl.obj(nom,bl.mesh(nom,me)); bl.morph(o,Vs); return o
def sillage(P,S_,z0,z1,nom,dur=.12,mat='sillF',v0=4.,v1=10.,k=1.,nz=9,m=22,fin=None,x0=0.):
    """traînée balayée par l'arme entre z0 et z1 : la surface parcourue pendant les dernières `dur` secondes"""
    z=np.linspace(z0,z1,nz); G=[]; loc=np.stack([np.full(nz,x0),np.zeros(nz),z],1)
    for i in range(P.n):
        t=i/FPS; ta=np.maximum(0,t-np.linspace(0,dur,m)); M_=S_.at(ta); Q=np.einsum('jab,kb->jka',M_[:,:3,:3],loc)+M_[:,None,:3,3]; tip=Q[:,-1]; e=1/(FPS*S_.sub); M2=S_.at(np.maximum(0,ta-e*2)); T2=np.einsum('jab,b->ja',M2[:,:3,:3],loc[-1])+M2[:,:3,3]; v=np.linalg.norm(tip-T2,axis=1)/(e*2); g=ss(v0,v1,v)*k*(fin(t) if fin else 1.)
        if g.max()<.03 or np.linalg.norm(np.diff(tip,axis=0),axis=1).sum()<.05: G.append(None); continue
        u=np.linspace(0,1,m); al=(1-u)**.85*np.minimum(1,u*14+.55)*g; L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(tip,axis=0),axis=1))]); UV=np.zeros((m,nz,2)); UV[...,0]=np.linspace(-1,1,nz); UV[...,1]=(L-t*3.)[:,None]; C=np.ones((m,nz,3)); C[...,0]=al[:,None]; C[...,1]=((1-u)**.6)[:,None]; q=np.arange(m*nz).reshape(m,nz); a0,a1,a2,a3=q[:-1,:-1].ravel(),q[1:,:-1].ravel(),q[1:,1:].ravel(),q[:-1,1:].ravel(); G.append(Mesh(Q.reshape(-1,3),np.tile([0,-1.,0],(m*nz,1)),UV.reshape(-1,2),np.concatenate([np.stack([a0,a1,a2],1),np.stack([a0,a2,a3],1)]),mat,c=C.reshape(-1,3)))
    return fx.par_image(nom,G)
# ------------------------------------------------------------------ étincelles, éclats, ondes, pierres
_O=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float); _T=np.array([[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]])
def etincelles(P,t0,pos,n=90,axe=(0,0,1),ouv=.8,v=(3.,11.),vie=(.22,.70),r=.0055,grav=9.8,mat='etinc',seed=0,nom='et',frein=2.2,long=.030,sol=.012,etale=.03):
    """gerbe d'étincelles étirées par la vitesse, qui rebondissent sur les pavés"""
    if mat not in mats.DEF: combat_mats()
    q=np.random.default_rng(seed); i0=int(math.ceil(t0*FPS-1e-6)); m=min(P.n-i0,int(max(vie)*FPS)+2)
    if m<2 or i0>=P.n: return None
    a=nv(axe); d=q.normal(0,1,(n,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); d=a*(1-ouv)+d*ouv*q.uniform(.4,1.,(n,1)); d/=np.linalg.norm(d,axis=1,keepdims=True); X=np.asarray(pos,float)+q.normal(0,etale,(n,3)); V=d*q.uniform(*v,(n,1))*q.uniform(.45,1,(n,1)); L=q.uniform(*vie,n); R=r*q.uniform(.5,1.5,n); Vs=[]; h=1/FPS/4; off=i0/FPS-t0
    for i in range(m):
        ag=i/FPS+off; e=np.linalg.norm(V,axis=1,keepdims=True); z=V/np.maximum(e,1e-6); x=np.cross(z,[.3,.5,.8]); x/=np.maximum(1e-6,np.linalg.norm(x,axis=1,keepdims=True)); y=np.cross(z,x); s=np.clip(1-ag/L,0,1)**.7*R; ln=np.minimum(.42,e[:,0]*long)*np.clip(1.2*(1-ag/L),0,1)*.5+s; Vs.append((X[:,None]+x[:,None]*(_O[None,:,0:1]*s[:,None,None])+y[:,None]*(_O[None,:,1:2]*s[:,None,None])+z[:,None]*(_O[None,:,2:3]*ln[:,None,None])).reshape(-1,3))
        for _ in range(4): V=V*(1-frein*h); V[:,2]-=grav*h; X=X+V*h; b=(X[:,2]<sol)&(V[:,2]<0); V[b]*=np.array([.6,.6,-.42]); X[:,2]=np.maximum(X[:,2],sol)
    me=Mesh(Vs[0],np.tile(_O,(n,1)),np.zeros((n*6,2)),(_T[None]+np.arange(n)[:,None,None]*6).reshape(-1,3),mat); o=bl.obj('%s%d_%d'%(nom,seed,i0),bl.mesh('%s%d_%d'%(nom,seed,i0),me)); bl.morph(o,Vs,i0+1); vz=np.zeros(P.n); vz[i0:i0+m]=1; bl.A.hide(o,vz); return o
def face_cam(P,i,pos):
    """axes droite / haut de la caméra à l'image i"""
    M_=P.camM[min(P.n-1,max(0,i))]; return M_[:3,0],M_[:3,1],nv(M_[:3,3]-np.asarray(pos,float))
def eclat_etoile(P,t0,pos,force=1.,mat='blancC',seed=0,n=9,nom='etoile'):
    """étoile d'impact : longues pointes tournées vers la caméra, quatre ou cinq images"""
    q=np.random.default_rng(seed); i0=int(math.ceil(t0*FPS-1e-6)); an=np.sort(q.uniform(0,2*math.pi,n)); an[:4]=np.array([0,.5,1,1.5])*math.pi+q.uniform(-.25,.25); ln=q.uniform(.25,.62,n); ln[:4]=q.uniform(.75,1.15,4); G=[None]*P.n
    for k,f in enumerate((.85,1.18,.92,.55,.24)):
        i=i0+k
        if i>=P.n: break
        x,y,z=face_cam(P,i,pos); C=np.asarray(pos,float)+z*.10; vs=[];ts=[]
        for a,l in zip(an+.05*k,ln):
            u=x*math.cos(a)+y*math.sin(a); w=-x*math.sin(a)+y*math.cos(a); L=force*l*f; e=force*.030*(1.2 if l>.7 else .7)*f; b=len(vs); vs+=[C+u*L,C+w*e+u*.02,C-u*.03*force,C-w*e+u*.02]; ts+=[(b,b+1,b+2),(b,b+2,b+3)]
        G[i]=Mesh(np.array(vs),np.tile(z,(len(vs),1)),np.zeros((len(vs),2)),np.array(ts),mat)
    fx.par_image(nom+str(seed)+'_%d'%i0,G)
def onde_mat(name,cols=('#ff2606','#ff6212','#ffb044','#fff0cc'),k=(.40,1.15,2.5),op=.82):
    """onde de choc : crête claire au bord extérieur, traîne douce et légèrement striée vers l'intérieur ; uv.x -1 dedans, +1 dehors ; Col.r opacité, Col.g chaleur"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); s=nt.n('SeparateXYZ'); nt.l(nt.n('UVMap',uv_map='UVMap').outputs[0],s.inputs[0]); ac=nt.n('SeparateColor'); nt.l(nt.n('Attribute',attribute_name='Col').outputs[0],ac.inputs[0]); x,y=s.outputs[0],s.outputs[1]
    u=nt.math('MULTIPLY',nt.math('ADD',x,1.),.5,cl=True); cb=nt.n('CombineXYZ'); nt.l(nt.math('MULTIPLY',x,.7),cb.inputs[0]); nt.l(y,cb.inputs[1]); no=nt.n('TexNoise'); no.inputs['Scale'].default_value=1.; no.inputs['Detail'].default_value=2.; nt.l(cb.outputs[0],no.inputs['Vector']); f=nt.math('MULTIPLY',nt.math('SUBTRACT',no.outputs[0],.26),2.3,cl=True)
    p=nt.math('MULTIPLY',nt.math('POWER',u,2.0),nt.math('MULTIPLY',nt.math('SUBTRACT',1.,u),6.5,cl=True)); pf=nt.math('MULTIPLY',p,nt.math('ADD',nt.math('MULTIPLY',f,.75),nt.math('MULTIPLY',u,.35)),cl=True); a=nt.math('MULTIPLY',nt.math('MULTIPLY',nt.math('MULTIPLY',pf,1.35,cl=True),ac.outputs[0],cl=True),op)
    q=nt.math('MULTIPLY',nt.math('POWER',pf,1.3),ac.outputs[1],cl=True); c=nt.ramp(q,[(0.,hx(cols[0])),(.28,hx(cols[1])),(.62,hx(cols[2])),(1.,hx(cols[3]))]); st=nt.ramp(q,[(0.,k[0]/10),(.45,k[1]/10),(1.,k[2]/10)]); em=nt.n('Emission'); nt.l(c,em.inputs[0]); nt.l(nt.math('MULTIPLY',st,10.),em.inputs[1]); tr=nt.n('BsdfTransparent')
    mx=nt.n('MixShader'); nt.l(a,mx.inputs[0]); nt.l(tr.outputs[0],mx.inputs[1]); nt.l(em.outputs[0],mx.inputs[2]); mats.finish(nt,mx.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
def anneau(P,t0,pos,R=1.5,dur=.30,mat='feuR2',axe=None,ep=.30,seed=0,nom='ann',a=1.):
    """onde de choc qui s'ouvre autour d'un coup ; axe : normale de l'anneau (sinon face à la caméra)"""
    if 'ondeF' not in mats.DEF: M('ondeF',onde_mat); M('ondeB',onde_mat,cols=('#2f5cc8','#5f9af0','#a9d0ff','#f0f8ff'),k=(.22,.65,1.5))
    mt={'feuR':'ondeF','feuR2':'ondeF','soufR':'ondeB','soufD':'ondeB'}.get(mat,mat)
    i0=int(math.ceil(t0*FPS-1e-6)); G=[None]*P.n; th=np.linspace(0,2*math.pi,97); q=np.random.default_rng(seed); wb=1+.016*np.sin(th*5+q.uniform(0,6))+.010*np.sin(th*9+q.uniform(0,6)); vy=np.repeat((11*np.abs(1-th/math.pi)+q.uniform(0,40))[:,None],5,1).ravel()
    for i in range(i0,min(P.n,i0+int(dur*FPS)+1)):
        k=(i/FPS-t0)/dur; r=R*eout(k,0,1,3)+.05; W=min(.92*r,R*(.17+1.15*ep)*(1-.40*k)); x,y,z=face_cam(P,i,pos)
        if axe is not None: z=nv(axe); x=nv(np.cross(z,[.31,.2,.93])); y=np.cross(z,x)
        ra=x*np.cos(th)[:,None]+y*np.sin(th)[:,None]; g=fx.bande(np.asarray(pos,float)+ra*(r*wb-W/2)[:,None],ra,W,mt,np.full(97,a*(1-k)**.9*(1-ss(.45,.85,k))),1.,5); g.uv[:,1]=vy; G[i]=g if k<.84 else None
    fx.par_image('%s%d_%d'%(nom,seed,i0),G)
def pierres(P,t0,pos,n=14,v=(2.,5.5),ouv=.75,taille=(.05,.15),seed=0,rayon=.35,axe=(0,0,1),mat='pave1',nom='pi',grav=9.8):
    """pavés arrachés qui sautent, tournent, retombent et rebondissent"""
    r=np.random.default_rng(seed); i0=int(math.ceil(t0*FPS-1e-6)); a=nv(axe)
    for j in range(n):
        d=r.normal(0,1,3); d[2]=abs(d[2])*.8+.2; d=nv(a*(1-ouv)+nv(d)*ouv); V=d*r.uniform(*v); X=np.asarray(pos,float)+np.append(r.normal(0,rayon,2),0); s=r.uniform(*taille); w=nv(r.normal(0,1,3)); om=r.uniform(200,900); an=r.uniform(0,360); X[2]=max(X[2],s*.3); Ms=[]; q=T(*X)@RA(w,an); vi=np.zeros(P.n); c=r.uniform(.6,1.1)
        for i in range(P.n):
            if i>=i0:
                vi[i]=1
                for _ in range(3): V=V*.997; V[2]-=grav/90; X=X+V/90; an+=om/90; 
                if X[2]<s*.35 and V[2]<0: V=V*np.array([.55,.55,-.32]); om*=.45; X[2]=s*.35
                q=T(*X)@RA(w,an)
            Ms.append(q)
        o=bl.obj('%s%d_%d_%d'%(nom,seed,i0,j),bl.mesh('%s%d_%d'%(nom,seed,j),soft(s*r.uniform(1.2,1.9),s*r.uniform(1.,1.5),s*r.uniform(.8,1.2),s*.24,mat,5).col((c,c,c)))); bl.A.mats(o,Ms); bl.A.hide(o,vi)
def lave_mat(name,k=9.):
    """pierre fondue : brille quand la lame passe (Col.r = instant du passage), puis refroidit"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); s=nt.n('SeparateXYZ'); nt.l(nt.n('UVMap',uv_map='UVMap').outputs[0],s.inputs[0]); ac=nt.n('SeparateColor'); nt.l(nt.n('Attribute',attribute_name='Col').outputs[0],ac.inputs[0]); tv=nt.N.new('ShaderNodeValue'); tv.name='t'; d=nt.math('SUBTRACT',tv.outputs[0],ac.outputs[0]); on=nt.math('DIVIDE',d,.02,cl=True); h=nt.math('EXPONENT',nt.math('MULTIPLY',nt.math('MAXIMUM',d,0.),-2.3)); no=nt.n('TexNoise'); no.inputs['Scale'].default_value=11.; nt.l(nt.n('NewGeometry').outputs['Position'],no.inputs['Vector']); e=nt.math('SUBTRACT',1.,nt.math('POWER',nt.math('ABSOLUTE',s.outputs[0]),1.6)); q=nt.math('MULTIPLY',nt.math('MULTIPLY',e,h),nt.math('ADD',.35,nt.math('MULTIPLY',no.outputs[0],1.25)),cl=True); a=nt.math('MULTIPLY',nt.math('DIVIDE',nt.math('SUBTRACT',nt.math('MULTIPLY',e,nt.math('ADD',.3,nt.math('MULTIPLY',no.outputs[0],1.4))),.42),.16,cl=True),on); c=nt.ramp(q,[(0.,hx('#120605')),(.18,hx('#8a1503')),(.45,hx('#ff5a10')),(.75,hx('#ffb63a')),(1.,hx('#fff2c0'))]); em=nt.n('Emission'); nt.l(c,em.inputs[0]); nt.l(nt.math('ADD',.05,nt.math('MULTIPLY',nt.math('POWER',q,1.4),k)),em.inputs[1]); tr=nt.n('BsdfTransparent'); mx=nt.n('MixShader'); nt.l(a,mx.inputs[0]); nt.l(tr.outputs[0],mx.inputs[1]); nt.l(em.outputs[0],mx.inputs[2]); mats.finish(nt,mx.outputs[0],False); m.cycles.emission_sampling='NONE'; return m
def sillon(P,pts,tp,W=.13,nom='sillon',z=.036):
    """rainure incandescente au sol : pts (n,2), tp (n,) instants de passage"""
    M('lave',lave_mat) if 'lave' not in mats.DEF else None; pts=np.asarray(pts,float); n=len(pts); p=np.c_[pts,np.full(n,z)]; tg=np.gradient(p,axis=0); tg/=np.maximum(1e-9,np.linalg.norm(tg,axis=1,keepdims=True)); sd=np.stack([-tg[:,1],tg[:,0],np.zeros(n)],1); g=fx.bande(p,sd,W*np.minimum(1,np.minimum(np.linspace(0,8,n),np.linspace(8,0,n))+.15),'lave',np.asarray(tp,float),1.,5); o=bl.obj(nom,bl.mesh(nom,g)); fx.mat_time(('lave',),P.n); return o
def fissures(P,t0,pos,R=1.1,n=9,seed=0,nom='fiss'):
    """étoile de fissures brûlantes sous un choc au sol"""
    q=np.random.default_rng(seed); M('lave',lave_mat) if 'lave' not in mats.DEF else None; g=[]
    for k in range(n):
        a=2*math.pi*(k+q.uniform(-.3,.3))/n; L=R*q.uniform(.55,1.15); m=9; u=np.linspace(0,1,m); aa=a+np.cumsum(q.normal(0,.13,m)); r_=u*L; x=np.asarray(pos,float)[0]+np.cumsum(np.r_[0,np.diff(r_)*np.cos(aa[1:])]); y=np.asarray(pos,float)[1]+np.cumsum(np.r_[0,np.diff(r_)*np.sin(aa[1:])]); p=np.stack([x,y,np.full(m,.034)],1); tg=np.gradient(p,axis=0); tg/=np.linalg.norm(tg,axis=1,keepdims=True); g.append(fx.bande(p,np.stack([-tg[:,1],tg[:,0],np.zeros(m)],1),.10*(1-u)**.8+.012,'lave',t0+u*.10,1.,5))
    o=bl.obj(nom+str(seed),bl.mesh(nom+str(seed),join(g))); fx.mat_time(('lave',),P.n); return o
# ------------------------------------------------------------------ le sol mouillé
def eau_mat(name,seuil=.50,doux=.10):
    """flaques : miroir sombre entre les pavés, là où le bruit le décide ; fines rides"""
    m=bpy.data.materials.new(name); nt=mats.NT(m); nt.N.remove(nt.N['Principled BSDF']); po=nt.n('NewGeometry').outputs['Position']; no=nt.n('TexNoise'); no.inputs['Scale'].default_value=.42; no.inputs['Detail'].default_value=3.; nt.l(po,no.inputs['Vector']); f=nt.math('DIVIDE',nt.math('SUBTRACT',no.outputs[0],seuil),doux,cl=True)
    tv=nt.N.new('ShaderNodeValue'); tv.name='t'; r=nt.n('TexNoise'); r.noise_dimensions='4D'; r.inputs['Scale'].default_value=7.; r.inputs['Detail'].default_value=2.; nt.l(po,r.inputs['Vector']); nt.l(nt.math('MULTIPLY',tv.outputs[0],1.4),r.inputs['W']); bu=nt.n('Bump'); bu.inputs['Strength'].default_value=.10; bu.inputs['Distance'].default_value=.02; nt.l(r.outputs[0],bu.inputs['Height'])
    gl=nt.n('BsdfAnisotropic') if hasattr(bpy.types,'ShaderNodeBsdfAnisotropic') and not hasattr(bpy.types,'ShaderNodeBsdfGlossy') else nt.n('BsdfGlossy'); gl.inputs['Roughness'].default_value=.035; gl.inputs['Color'].default_value=(.92,.95,1,1); nt.l(bu.outputs[0],gl.inputs['Normal']); tr=nt.n('BsdfTransparent'); tr.inputs[0].default_value=(.36,.42,.52,1); fr=nt.n('Fresnel'); fr.inputs[0].default_value=1.33; nt.l(bu.outputs[0],fr.inputs['Normal']); mx=nt.n('MixShader'); nt.l(nt.math('ADD',.06,nt.math('MULTIPLY',fr.outputs[0],1.5),cl=True),mx.inputs[0]); nt.l(tr.outputs[0],mx.inputs[1]); nt.l(gl.outputs[0],mx.inputs[2]); t2=nt.n('BsdfTransparent'); m2=nt.n('MixShader'); nt.l(f,m2.inputs[0]); nt.l(t2.outputs[0],m2.inputs[1]); nt.l(mx.outputs[0],m2.inputs[2]); mats.finish(nt,m2.outputs[0],False); return m
def tout_eteint():
    """plus une fenêtre, plus une lampe"""
    M('glassw','#1a2340',rough=.12,coat=.6); M('lamp','#28304a',rough=.2,coat=.4)
def pave_mouille():
    """à appeler avant place() : pavés sombres et luisants de pluie"""
    M('pave1','#7d7060',rough=.30,coat=.45,coatr=.10,noise=(14,.35),vary=.30,varys=.6); M('joint','#2c2520',rough=.5,noise=(20,.6))
def flaques(P,R=15.,z=.013,seuil=.42):
    M('eau',eau_mat,seuil=seuil); n=48; o=bl.obj('eau',bl.mesh('eau',lathe([(0,0),(R,0)],n,'eau')),M=T(0,0,z)); 
    if o.data.polygons[0].normal.z<0: o.data.flip_normals()
    fx.mat_time(('eau',),P.n); return o
# ------------------------------------------------------------------ effets d'écran calés sur les événements
def finition(P,base=None,chocs=(),rais=None,traits=(),encres=(),rads=()):
    """règle la finition : chocs [(t, point, force)], rais (fn(t)->point du monde, force fn ou nombre), traits [(t0,t1,force,dict)], encres [(t, images, mode)], rads [(t0,t1,force)] (centre = premier choc ou milieu)"""
    B=dict(bl=.075,th=1.35,sat=1.20,power=1.28,anamo=.035,shadow=(.004,.006,.020)); B.update(base or {})
    def g(t):
        i=int(round(t*FPS)); d=dict(B); on=[]; fl=0.; ch=B.get('chroma',.0012); col=(1.,.90,.72); rd=None
        for q in chocs:
            t0,pos,f=q[:3]; k=t-t0; u,v,z=P.ecran(pos(t) if callable(pos) else pos,i)
            if -1e-3<=k<.42 and z>0: on.append((u,v,.02+1.55*eout(k,0,.42,2)*(.5+.5*min(1,f)),.055+.05*k,.020*f*(1-k/.42)**1.5))
            if -1e-3<=k<.10: fl=max(fl,min(.24,.20*f)*(1-k/.10)); col=q[3] if len(q)>3 else col
            if -1e-3<=k<.26: ch=max(ch,.0085*f*(1-k/.26)**1.5); rd=(u,v,.075*f*(1-min(1,k/.16))**1.5) if k<.16 else rd
        for t0,t1,f in rads:
            if t0<=t<=t1: k=math.sin(math.pi*min(1,max(0,(t-t0)/(t1-t0)))); rd=(.5,.5,f*k)
        if rais is not None:
            p=rais[0](t); f=rais[1](t) if callable(rais[1]) else rais[1]; u,v,z=P.ecran(p,i); m=max(0,1-max(0,abs(u-.5)-.5)*2.2)*max(0,1-max(0,abs(v-.5)-.5)*2.2) if z>0 else 0; d['rais']=(u,v,f*m,*(rais[2:] if len(rais)>2 else ()))
        for t0,t1,f,k in traits:
            if t0<=t<=t1: k=dict(k); c=k.pop('c',(.5,.5)); c=P.ecran(c(t) if callable(c) else c,i)[:2] if (callable(c) or len(c)==3) else c; e=min(1,(t-t0)/.06+.35)*min(1,(t1-t)/.08+.2); d['trait']=(c[0],c[1],f*e,dict(seed=i//2+int(k.pop('seed',0)),**k))
        for t0,ni,md in encres:
            j=i-int(math.ceil(t0*FPS-1e-6))
            if 0<=j<ni: c=next((P.ecran(q[1](t) if callable(q[1]) else q[1],i)[:2] for q in chocs if abs(q[0]-t0)<.2),(.5,.5)); d['encr']=(c[0],c[1],1.,(md+j)%2 if md<2 else md,j)
        d['onde']=on; d['chroma']=ch; d['rad']=rd
        if fl>0: d['flash']=(col,fl)
        return d
    old=P.gf; P.gf=lambda t: {**g(t),**(old(t) if P.__dict__.get('_gf0') else {})}
def lum_arme(P,S_,e=60.,col='#ff9a3c',zs=(.45,1.05),r=.10,k=None,nom='la',vers=.22):
    """lumière portée par la lame"""
    for j,z in enumerate(zs):
        l=bl.light('POINT','%s%d'%(nom,j),e,hx(col),shadow_soft_size=r); bl.A.mats(l,[T(*(lambda q,i: q+nv(P.camM[min(P.n-1,int(round(t*FPS)))][:3,3]-q)*vers)(S_.pt(t,(0,0,z)),0)) for t in P.t]); fx.lumiere(l,[max(0.,e*(k(t) if k else 1.)*(1+.13*fx.noise1(t*13,j)+.07*fx.noise1(t*29,j+4))) for t in P.t])

"""Image linéaire (EXR) -> image finie : halo, AgX, contraste, étalonnage, vignette, grain, 1080x1920."""
import numpy as np,cv2,math
try: import OpenEXR
except ImportError: OpenEXR=None
F=np.float32
def read(p):
    c=OpenEXR.File(p).channels(); k='RGB' if 'RGB' in c else [x for x in c if x.endswith('RGB')][0]; a=c[k].pixels.astype(F); return np.nan_to_num(np.clip(a,0,2e3))
_I=np.array([[.842479062253094,.0784335999999992,.0792237451477643],[.0423282422610123,.878468636469772,.0791661274605434],[.0423756549057051,.0784336,.879142973793104]],F)
_O=np.linalg.inv(_I).astype(F)
def agx(x,sat=1.,slope=1.,power=1.,offset=0.):
    """AgX (courbe de base approchée par un polynôme), réglages « look » : saturation, pente, puissance"""
    x=x@_I.T; x=np.clip((np.log2(np.maximum(x,1e-10))+12.47393)/16.5,0,1); x2=x*x; x4=x2*x2
    y=15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232
    y=np.clip(y,0,1); y=np.clip(y*slope+offset,0,None)**power; l=(y@np.array([.2126,.7152,.0722],F))[...,None]; y=l+(y-l)*sat; return np.clip(y@_O.T,0,1)       # valeurs d'affichage
def bloom(x,k=.10,th=1.,r=1.):
    """halo doux à plusieurs échelles sur les hautes lumières"""
    h,w=x.shape[:2]; l=x.max(-1,keepdims=True); b=x*np.clip((l-th)/np.maximum(l,1e-4),0,1); b=np.minimum(b,40.); acc=np.zeros_like(x); s=b
    for i in range(6):
        s=cv2.resize(s,(max(2,s.shape[1]//2),max(2,s.shape[0]//2)),interpolation=cv2.INTER_AREA); s=cv2.GaussianBlur(s,(0,0),1.6*r); acc+=cv2.resize(s,(w,h),interpolation=cv2.INTER_LINEAR)*(.30,.26,.20,.13,.08,.05)[i]
    return x+acc*k*6
_v={}
def vig(h,w,k):
    if (h,w) not in _v: y,x=np.mgrid[0:h,0:w].astype(F); _v[(h,w)]=(((x/w-.5)/.62)**2+((y/h-.5)/.72)**2)[...,None]
    return 1-k*np.clip(_v[(h,w)],0,1.6)**1.3
def ca(x,k):
    """décalage rouge/bleu vers les bords (en fraction de largeur)"""
    if k<=0: return x
    h,w=x.shape[:2]; o=x.copy()
    for c,s in ((0,1+k),(2,1-k)): M=np.array([[s,0,w/2*(1-s)],[0,s,h/2*(1-s)]],F); o[...,c]=cv2.warpAffine(x[...,c],M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return o
def eclat(y,c,k):
    """flash d'impact : l'image brûle (exposition), sans voile gris"""
    c=np.asarray(c,F); y=np.clip(y,0,1); return 1-(1-np.clip(y*(1+(1.6*k+.5)*k*2.2*(.55+.45*c)),0,1))*(1-c*.62*k*k)
def zoome(x,cx,cy,k,n=4):
    """flou radial autour d'un point (fractions de l'image) ; k = étendue"""
    h,w=x.shape[:2]; o=x; s=k/2
    for _ in range(n): M=np.array([[1-s,0,cx*w*s],[0,1-s,cy*h*s]],F); o=.5*(o+cv2.warpAffine(o,M,(w,h),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)); s/=2
    return o
def rayons(x,cx,cy,k,th=2.,col=(1.,.72,.42),etend=.62):
    """rais de lumière qui partent du point le plus fort"""
    if k<=0: return x
    h,w=x.shape[:2]; q=cv2.resize(x,(w//2,h//2),interpolation=cv2.INTER_AREA); l=q.max(-1,keepdims=True); b=np.minimum(q*np.clip((l-th)/np.maximum(l,1e-4),0,1),9.); b=cv2.GaussianBlur(b,(0,0),w*.022); b=zoome(b,cx,cy,etend,6); b=cv2.GaussianBlur(b,(0,0),w*.006); return x+cv2.resize(b,(w,h),interpolation=cv2.INTER_LINEAR)*np.asarray(col,F)*k
def _polaire(h,w,cx,cy):
    y,x=np.mgrid[0:h,0:w].astype(F); x=x/w-cx; y=(y/h-cy)*h/w; return np.sqrt(x*x+y*y),np.arctan2(y,x)
def ondule(x,cx,cy,r,e,k):
    """anneau qui déforme l'image (onde de choc) ; r, e en largeurs d'image"""
    h,w=x.shape[:2]; R,A=_polaire(h,w,cx,cy); d=k*np.exp(-((R-r)/e)**2); X=np.arange(w,dtype=F)[None]-np.cos(A)*d*w; Y=np.arange(h,dtype=F)[:,None]-np.sin(A)*d*w; return cv2.remap(x,X.astype(F),Y.astype(F),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
def traits(y,cx,cy,k,seed=0,r0=.34,col=(1.,.96,.9),n=150,mode='rad',ang=0.):
    """traits de vitesse : rayonnants, ou parallèles (mode « par », angle en degrés)"""
    if k<=0: return y
    h,w=y.shape[:2]; r=np.random.default_rng(seed); m=np.zeros((h,w),F); D=math.hypot(w,h); C=np.array([cx*w,cy*h]); loin=mode=='rad' and (max(abs(cx-.5),abs(cy-.5))>.85)
    for _ in range(n):
        if loin:      # le centre est hors du cadre : des fuseaux qui filent depuis lui, sans bout carré
            if r.random()<.45: continue
            o=np.array([r.uniform(-.1,1.1)*w,r.uniform(-.05,1.05)*h]); u=o-C; u=u/max(1.,np.linalg.norm(u)); v=np.array([-u[1],u[0]]); L=D*r.uniform(.16,.50); e=w*r.uniform(.0008,.0032); P=np.array([o-u*L*.62,o+v*e,o+u*L*.38,o-v*e])
        elif mode=='rad':
            a=r.uniform(0,2*math.pi); u=np.array([math.cos(a),math.sin(a)]); q=w*(r0+r.random()**1.6*.55); L=D; e=w*r.uniform(.0012,.0065)*(1+r.random()); v=np.array([-u[1],u[0]]); P=np.array([C+u*q,C+u*(q+L)+v*e*L/w*2.2,C+u*(q+L)-v*e*L/w*2.2])
        else:
            a=math.radians(ang+r.uniform(-1.5,1.5)); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); o=v*r.uniform(-.75,.75)*D; 
            if abs(o@v)<r0*w and r.random()<.86: continue
            o=o+C+u*r.uniform(-.7,.5)*D; L=D*r.uniform(.15,.55); e=w*r.uniform(.0008,.0030); P=np.array([o-u*L*.5,o+v*e,o+u*L*.5,o-v*e])
        cv2.fillPoly(m,[np.round(P*16).astype(np.int32)],float(r.uniform(.35,1.)),cv2.LINE_AA,4)
    m=np.minimum(m,1)[...,None]*k; return y*(1-m)+np.asarray(col,F)*m
def encre(y,cx,cy,k,mode=0,seed=0):
    """image d'impact dessinée : deux teintes et une couleur chaude, contour franc"""
    l=(y@np.array([.2126,.7152,.0722],F)); g=cv2.GaussianBlur(l,(0,0),1.2); lo,hi=np.percentile(g,[46,86]); a=np.clip((g-lo)/max(1e-3,(hi-lo)*.35),0,1)[...,None]; b=np.clip((g-hi)/max(1e-3,(1-hi)*.30),0,1)[...,None]; N=np.array([.035,.022,.075],F); C=np.array([1.,.30,.06],F) if mode<2 else np.array([.16,.36,.95],F); B=np.array([1.,.965,.88],F); z=N+(C-N)*a; z=z+(B-z)*b
    if mode==1: z=B+(N-B)*a; z=z+(np.array([1.,.34,.08],F)-z)*b
    return y+(traits(z,cx,cy,.95,seed,.30,B if mode!=1 else N,190)-y)*k
def anam(x,k,th=3.,col=(1.,.55,.28)):
    """fine traînée horizontale sur les lumières les plus fortes"""
    if k<=0: return x
    h,w=x.shape[:2]; q=cv2.resize(x,(w//4,h//4),interpolation=cv2.INTER_AREA); l=q.max(-1,keepdims=True); b=np.minimum(q*np.clip((l-th)/np.maximum(l,1e-4),0,1),12.).max(-1); b=cv2.GaussianBlur(b,(0,0),sigmaX=w*.055,sigmaY=.7); return x+cv2.resize(b,(w,h),interpolation=cv2.INTER_LINEAR)[...,None]*np.asarray(col,F)*k
def grade(x,exp=1.,wb=(1,1,1),lift=(0,0,0),bl=.08,th=1.2,sat=1.18,slope=1.10,power=1.24,v=.24,shadow=None,high=None,grain=.012,seed=0,chroma=0.,out=(1080,1920),sharp=.35,fade=1.,flash=None,rais=None,rad=None,onde=(),trait=None,encr=None,anamo=0.):
    if rais is not None: x=rayons(x,*rais)
    x=anam(x,anamo)
    if rad is not None and rad[2]>.002: x=zoome(x,*rad)
    for q in onde: x=ondule(x,*q)
    x=x*exp*np.asarray(wb,F); x=ca(x,chroma); x=bloom(x,bl,th); x=x*vig(*x.shape[:2],v); y=agx(x,sat,slope,power)
    l=(y@np.array([.2126,.7152,.0722],F))[...,None]
    if shadow is not None: y=y+np.asarray(shadow,F)*(1-l)**3
    if high is not None: y=y+np.asarray(high,F)*l**2
    y=y+np.asarray(lift,F)
    if out and (out[0]!=y.shape[1]): y=cv2.resize(y,out,interpolation=cv2.INTER_CUBIC)
    if sharp: y=y+(y-cv2.GaussianBlur(y,(0,0),1.3))*sharp
    if grain: g=np.random.default_rng(seed).normal(0,1,(y.shape[0]//2,y.shape[1]//2,1)).astype(F); g=cv2.resize(g,(y.shape[1],y.shape[0]),interpolation=cv2.INTER_LINEAR)[...,None]; y=y+g*grain*(1-.5*np.clip(y,0,1))
    if trait is not None: y=traits(np.clip(y,0,1),*trait[:3],**trait[3])
    if encr is not None and encr[2]>0: y=encre(np.clip(y,0,1),*encr)
    if flash is not None: y=eclat(y,*flash)
    return (np.clip(y*fade,0,1)*255+.5).astype(np.uint8)
def save(p,im,q=93): cv2.imwrite(p,im[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,q]); return p

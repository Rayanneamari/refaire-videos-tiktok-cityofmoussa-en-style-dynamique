"""Jeu d'acteur : poses clés avec anticipation et rebond, regard, clignements, bouche calée sur les mots, respiration."""
from plan import *
VOY='aeiouyàâäéèêëîïôöùûüœæ'
def syllabes(m):
    """mot -> suite d'ouvertures de bouche (forme, ouverture, largeur)"""
    m=m.lower().strip(".,;:!?…'’\u00a0 «»\"-"); out=[]; i=0
    while i<len(m):
        c=m[i]; c2=m[i:i+2]; c3=m[i:i+3]
        if c in VOY:
            g=3 if c3 in('eau','oui','oin','ain','ein','ien') else 2 if c2 in('ou','oi','au','eu','ai','ei','on','an','en','in','un','œu','ui','om','am','em','im') else 1; s=m[i:i+g]
            if s in('ou','u','eu','œu','un','ui','o','ô','eau','au','on','om'): out.append(('o',.45 if s in('ou','u') else .75,.17))
            elif s in('i','y','é','è','ê','e','ai','ei','in','im','ein','ien','ain','en','em') : out.append(('open',.40 if s in('i','y','é','e') else .6,.24))
            else: out.append(('open',.95,.24))
            i+=g
        else:
            if c in 'mbp': out.append(('line',0,.17))
            i+=1
    return out or [('open',.4,.2)]
class Voix:
    """mots datés [(mot,a,b)] -> état de la bouche à l'instant t"""
    def __init__(s,mots,fort=1.):
        s.K=[]; s.fort=fort
        for m,a,b in mots:
            S=syllabes(m); d=(b-a)/len(S)
            for k,(f,o,w) in enumerate(S): s.K.append((a+k*d,a+(k+1)*d,f,o,w))
        s.a=s.K[0][0] if s.K else 0; s.b=s.K[-1][1] if s.K else 0
    def __call__(s,t):
        t=t+.035                                         # la bouche précède un peu le son
        for a,b,f,o,w in s.K:
            if a<=t<b:
                u=(t-a)/(b-a); e=math.sin(math.pi*min(1,max(0,.12+.80*u)))**.7
                if f=='line': return dict(mouth='line',mw=w)
                return dict(mouth=f,mo=round(o*e*s.fort,1),mw=w)
        return None
def mots_auto(txt,t0,cad=15.5):
    """durées provisoires (caractères par seconde) tant que la vraie voix n'est pas là"""
    out=[]; t=t0
    for w in txt.split():
        d=max(.10,len(w.strip('.,…!?'))/cad); out.append((w,t,t+d)); t+=d+.02+(.30 if w.endswith('…') else .22 if w[-1:] in '.!?' else .12 if w[-1:]==',' else 0)
    return out
def cligne(t,Ts,d=.17):
    """ouverture des yeux (1 = ouvert) pour des clignements aux instants Ts"""
    o=1.
    for a in Ts:
        u=(t-a)/d
        if 0<=u<=1: o=min(o,abs(2*u-1)**.8 if u<.5 else ((2*u-1))**.7)
    return o
def visage(base,voix=None,clig=(),cles=()):
    """fonction de visage : base + clés [(t,dict)] (fondu court) + voix + clignements"""
    def f(t):
        k=dict(base); 
        for q,(ta,d) in enumerate(cles):
            if t>=ta:
                u=ease(t,ta,ta+.10)
                for n,v in d.items():
                    a=k.get(n,faces.D.get(n)); k[n]=a+(v-a)*u if isinstance(v,(int,float)) and isinstance(a,(int,float)) and not isinstance(v,bool) else (v if u>.3 else a)
        if voix is not None:
            m=voix(t)
            if m is not None: k.update(m)
        o=cligne(t,clig); k['openL']=k.get('openL',1.)*o; k['openR']=k.get('openR',1.)*o
        for n in ('openL','openR','gx','gy','brow','ba','mo','sm','lid','tilt'): 
            if n in k: k[n]=round(float(k[n]),2)
        return k
    return f
import faces
import props as _pr
_pr.ease,_pr.eout,_pr.ein,_pr.lerp,_pr.back=ease,eout,ein,lerp,back
def ikify(c,K):
    """si une clé pose une main au point (ikR/ikL), les autres clés reçoivent la position réelle de leur main : tout s'enchaîne sans saut"""
    for d in 'RL':
        if not any(k[1].get('ik'+d) is not None for k in K): continue
        for k in K:
            p=k[1]
            if p.get('ik'+d) is None:
                q={a:b for a,b in p.items() if a not in('ikR','ikL')}; W=c.world(q); I=np.linalg.inv(W['torso']); h=(I@W['hand'+d]@np.array([0,0,-.05,1]))[:3]; e=(I@W['fore'+d]@np.array([0,0,0,1]))[:3]; p['ik'+d]=h; v=e-c.off['arm'+d]; p['el'+d]=v/max(1e-6,np.linalg.norm(v))
            p['ik'+d]=np.asarray(p['ik'+d],float); el=p.get('el'+d); p['el'+d]=np.asarray(el if el is not None else ((-1 if d=='R' else 1)*.6,.3,-1.),float); p['el'+d]=p['el'+d]/np.linalg.norm(p['el'+d])
    return K
def suite(c,n,K,resp=1.,vie=1.,seed=0,rebond=True):
    """poses clés [(t, pose, durée d'arrivée)] -> une pose par image, avec élan, dépassement, respiration et micro-gestes"""
    out=[]; K=ikify(c,K)
    for i in range(n):
        t=i/FPS; p=dict(K[0][1])
        for k in K[1:]:
            ta,q=k[0],k[1]; d=k[2] if len(k)>2 else .22; m=k[3] if len(k)>3 else 'back'
            if t>=ta: u=back(t,ta,ta+d,1.6) if m=='back' and rebond else elast(t,ta,ta+d*3) if m=='elast' else ein(t,ta,ta+d) if m=='in' else eout(t,ta,ta+d) if m=='out' else ease(t,ta,ta+d); p=mixp(p,q,u) if u!=1. else dict(q)
        b=math.sin(t*2.3+seed); p['tx']+=.8*b*resp; p['nx']+=-.6*b*resp+1.2*vie*fx.noise1(t*.9,seed+1); p['nz']+=1.6*vie*fx.noise1(t*.7,seed+2); p['ny']+=1.1*vie*fx.noise1(t*.8,seed+3); p['hz']+=.004*b*resp
        for d,q in (('R',5),('L',8)): p['s'+d]+=1.6*vie*fx.noise1(t*.8,seed+q); p['e'+d]+=1.8*vie*fx.noise1(t*.7,seed+q+1); p['o'+d]+=.8*resp*b
        out.append(p)
    return out
def devant_torse(x,z):
    """y du devant du torse d'Yvon, tablier compris (repère du torse)"""
    q=z-.33; e=np.clip(np.abs(q)-.18,0,.15); f=np.clip(np.abs(x)-.25,0,.15); y=-(.10+np.sqrt(np.maximum(0,.15**2-np.minimum(.15**2,e*e+f*f)))); return y*(1+.34*np.exp(-((q+.13)/.23)**2)*np.clip(-y/.25,0,1))-.032
def barbe_dehors(c,Ps,Ws,marge=.006):
    """avance la barbe juste ce qu'il faut pour qu'elle reste posée sur le tablier"""
    A=np.radians(np.arange(0,46,1.)); b=c.barbe_pts[c.barbe_pts[:,2]<-.17]; B=np.c_[b,np.ones(len(b))]; F_=np.stack([RX(-math.degrees(a)) for a in A]); th=[]
    for p,w in zip(Ps,Ws):
        R=np.linalg.inv(w['torso'])@w['head']@T(0,.05,.10)@((p.get('j') or {}).get('jaw',np.eye(4))); Q=np.einsum('ij,ajk,nk->ani',R,F_,B); x,y,z=Q[...,0],Q[...,1],Q[...,2]
        pen=np.where((z<.655)&(z>.02)&(np.abs(x)<.40),y-(devant_torse(x,z)-marge),-1.); pen=np.sort(pen,1)[:,-max(1,int(.14*pen.shape[1]))]; ok=np.nonzero(pen<=0)[0]; th.append(math.degrees(A[ok[0] if len(ok) else int(np.argmin(pen))]))
    th=np.array(th); n=len(th); m=np.array([th[max(0,i-3):i+4].max() for i in range(n)]); g=np.exp(-.5*(np.arange(-4,5)/1.6)**2); g/=g.sum(); m=np.convolve(np.pad(m,4,'edge'),g,'valid')
    for p,a in zip(Ps,m): p['j']={**(p.get('j') or {}),'jaw':(p.get('j') or {}).get('jaw',np.eye(4))@RX(-float(a))}
    c.barbe_angle=m
def _co(o): v=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',v); return v.reshape(-1,3).astype(float)
def _tourne(R,k,mx):
    """rotation R réduite au facteur k et bornée à mx degrés"""
    a=math.acos(min(1,max(-1,(np.trace(R)-1)/2))); 
    if a<1e-4: return np.eye(3)
    x=np.array([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]]); n=np.linalg.norm(x)
    if n<1e-6: return np.eye(3)
    return RA(x/n,min(math.degrees(a)*k,mx))[:3,:3]
def _retard(Ws,j,pt,f,z,mx):
    """de combien une étoffe arrive en retard sur la pièce j (repère local de j)"""
    P=np.array([(w[j]@np.append(pt,1.))[:3] for w in Ws]); D=fx.spring(P,f,z)-P; l=np.linalg.norm(D,axis=1,keepdims=True); D=D*np.minimum(1,mx/np.maximum(l,1e-6)); R=[w[j][:3,:3]/np.linalg.norm(w[j][:3,:3],axis=0) for w in Ws]; return np.array([r.T@d for r,d in zip(R,D)])
def tissus(c,Ps,Ws,vent=1.,seed=0):
    """étoffes et cheveux qui suivent : la pèlerine se soulève avec les bras, la robe et les mèches arrivent en retard puis se reposent"""
    n=len(Ps)
    if n<3: return
    if 'pel' in c.J:
        o=c.ob['pel']; V0=_co(o); x,y,z=V0.T; b=ss(.80,.50,z); W={d:.95*ss(.06,.27,q*x)*ss(.83,.63,z) for d,q in (('R',-1),('L',1))}; r0=c.local(pose()); D=_retard(Ws,'torso',(0,0,.62),2.6,.30,.12); Vs=[]
        for i,p in enumerate(Ps):
            L=c.local(p); V=V0.copy()
            for d in 'RL':
                pv=c.off['arm'+d]; R=_tourne(L['arm'+d][:3,:3]@r0['arm'+d][:3,:3].T,.86,112.); V+=W[d][:,None]*((V0-pv)@R.T+pv-V0)
            t=i/FPS; V+=D[i]*b[:,None]; V+=(.010*vent*b*np.sin(t*7.3+x*9+seed))[:,None]*np.array([.4,1.,.3]); Vs.append(V)
        bl.morph(o,Vs)
    if 'robe' in c.J:
        o=c.ob['robe']; V0=_co(o); x,y,z=V0.T; k=np.clip((1.36-z)/1.35,0,1); an=np.arctan2(y,x); D=_retard(Ws,'root',(0,0,.35),1.9,.34,.62); ya=np.unwrap(np.radians([w['root'] is not None and math.degrees(math.atan2(w['root'][1,0],w['root'][0,0])) for w in Ws])); om=np.gradient(ya)*FPS; la=fx.spring(ya,2.1,.38)-ya; fl=fx.spring(np.clip(np.abs(om)/13.,0,.55),3.,.6); v=np.linalg.norm(np.gradient(np.array([w['root'][:3,3] for w in Ws]),axis=0),axis=1)*FPS; Vs=[]
        for i in range(n):
            t=i/FPS; q=np.linalg.norm(D[i][:2]); f=1+fl[i]*k**1.6+k**1.5*(.05+.16*min(1,q/.3)+.05*min(1,v[i]/6))*np.sin(an*3+t*6.1*vent+seed)+.05*k*np.sin(an*5-t*8.3*vent); a=np.clip(la[i],-.9,.9)*k**1.3; ca,sa=np.cos(a),np.sin(a); X,Y=x*f,y*f; V=np.stack([X*ca-Y*sa+D[i][0]*k**1.45,X*sa+Y*ca+D[i][1]*k**1.45,z+(.30*q+.22*fl[i])*k**2.2+.02*k*np.sin(an*4+t*7)*min(1,q*4)],1); Vs.append(V)
        bl.morph(o,Vs)
    if 'tif' in c.J:
        o=c.ob['tif']; V0=_co(o); ce=np.array([0,.035,.30]); d=np.linalg.norm((V0-ce)/[1,1,1.05],axis=1); w=ss(.25,.50,d)*np.clip((V0[:,1]+.26)/.16,.25,1); D=_retard(Ws,'head',(0,0,.55),3.0,.20,.17); ph=V0@np.array([7.,5.,9.]); Vs=[]
        for i in range(n): t=i/FPS; Vs.append(V0+D[i]*w[:,None]+(w*.013*vent)[:,None]*np.stack([np.sin(t*11+ph),np.sin(t*9.3+ph*1.3+1),np.sin(t*12.7+ph*.8+2)],1))
        bl.morph(o,Vs)
def anime(c,Ps,wind=None,scarf=True,cand=True,soft_=('feather','tailR','tailL'),M0=None,souple=1.,etoffe=1.,**k):
    """pièces souples, écharpe et bougie : passe 1 pour les accélérations, passe 2 pour la vraie pose"""
    Ws=[c.world(p,M0) for p in Ps]; js=[j for j in soft_ if j in c.J]
    if js:
        J=fx.springy(c,js,Ws,amp=souple)
        for p,j in zip(Ps,J): p['j']={**(p.get('j') or {}),**{a:(p.get('j') or {}).get(a,np.eye(4))@b for a,b in j.items()}}
    if hasattr(c,'barbe_pts'): barbe_dehors(c,Ps,Ws)
    Ws=c.bake(Ps,1,M0)
    if etoffe: tissus(c,Ps,Ws,etoffe)
    if cand and 'boug' in c.ex: c.Mb=fx.follow_candle(c,Ws,**k)
    if scarf and 'tails' in c.ex:
        vb=lambda t,q: np.array([3+2*math.sin(t*3+q[2]*2),2.5+1.5*math.sin(t*2.3+1),1.0+math.sin(t*4+q[0]*3)]); ya=math.radians(sum(p['yaw'] for p in Ps)/len(Ps)); ca,sa=math.cos(ya),math.sin(ya)
        if ca<.3 and M0 is None: v0=vb; vb=lambda t,q: (lambda w: np.array([w[0]*ca-w[1]*sa,w[0]*sa+w[1]*ca,w[2]]))(v0(t,q))          # de dos : le vent tourne avec le personnage, l'écharpe reste derrière lui
        fx.scarf_tails(c,Ws,wind or vb)
    return Ws
def barbe(P,Ps,voix,k=15.):
    """la barbe d'Yvon parle : la mâchoire suit la voix"""
    f=fx.spring(np.array([[(voix(t) or {}).get('mo',0.) if (voix(t) or {}).get('mouth')!='line' else 0.] for t in P.t]),7.,.9)
    for p,(m,) in zip(Ps,f): p['j']={**(p.get('j') or {}),'jaw':T(0,-.004*m,-.030*m)@RX(k*m),'mous':T(0,0,.006*m)@RX(-3*m)}
def au_sol(c,Ps,marge=.0):
    """remonte le personnage quand une semelle passe sous le sol (appuis pliés, courses basses)"""
    V={}
    for d in 'RL':
        me=c.ob['foot'+d].data; v=np.zeros(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); V[d]=v.reshape(-1,3)
    Z=[]
    for p in Ps: W=c.world(p); Z.append(min(float((V[d]@W['foot'+d][2,:3]+W['foot'+d][2,3]).min()) for d in 'RL'))
    Z=np.minimum(0,np.array(Z)-marge); k=np.array([.25,.5,.25]); Zl=np.minimum(Z,np.convolve(np.pad(Z,1,mode='edge'),k,'valid'))
    for p,z in zip(Ps,Zl): p['z']=p.get('z',0.)-z
    return Ps

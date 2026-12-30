"""les sourcils brûlés de Plume : deux touffes de cendre encore rouges, qui tombent en poussière l'une après l'autre"""
import math,random,numpy as np
import bl,fx,mats
from mats import M
from geo import T,S,RX,RY,RZ,tube,sphere,join,ell
from jeu import ease
from shp import lock
from props import vapeur
def temps(ts,tw,tsi): return (max(ts+.26,tw+.16),tsi+.06)                        # le premier sur « sourcils », l'autre sur « si »
def _touffe(sx,seed):
    r=random.Random(seed); U=np.linspace(0,1,10); X=[(sx*(.100+(u-.5)*.142),-.250,.326+.013*4*u*(1-u)) for u in U]; g=[tube(X,[.008+.0085*math.sin(math.pi*min(1,.18+.9*u)) for u in U],10,'cendre_s')]
    for i,(x,y,z) in enumerate(X):
        a=r.uniform(.6,1.15); dx=sx*(.010+.022*U[i]); g.append(lock((x,y,z-.004),(x+dx*.5,y-.012*a,z+.014*a),(x+dx+r.uniform(-.006,.006),y-.016*a,z+.032*a),.0100*a,'cendre_s',6,4,.7))
        if i%2: g.append(sphere(.0032,6,'tison_s').at(x+dx*.8,y-.016*a,z+.026*a))
    return join(g)
def sourcils(P,c,Ws,q):
    n=P.n
    if 'cendre_s' not in mats.DEF: M('cendre_s','#1a1412',rough=1.,hz=False); M('tison_s','#ff5a14',rough=1.,emi='#ff6a1c',emi_k=5.,hz=False); M('cendre_v','#4a4340',rough=1.,hz=False)
    r=random.Random(12); fm=[bl.mesh('flocon_%s'%m,ell(1.,1.,.32,8,6,m) if False else sphere(1.,7,m).sc(1,1,.34)) for m in ('cendre_s','cendre_v','tison_s')]
    for k,sx in enumerate((-1,1)):
        tc=q[k]; o=bl.obj('sourcil%d'%k,bl.mesh('sourcil%d'%k,_touffe(sx,k+3)),c.ob['head']); ct=np.array([sx*.100,-.254,.330]); L=[]
        for t in P.t: u=ease(t,tc,tc+.17); w=.010*math.sin(t*46+k)*(tc-.22<t<tc); L.append(T(*(ct+[w,-.014*u,-.040*u]))@RY(sx*34*u)@S(max(1e-4,1-u**1.6))@T(*(-ct)))
        bl.A.mats(o,L); at=P.pts(Ws,'head',tuple(ct)); p0=at(tc)
        fx.par_image('sfum%d'%k,[vapeur(at(t)+[.012*sx,-.030,.016],.20,2,31+k,t,W=.035) if t<tc+.05 else None for t in P.t])
        for j in range(46):                                                       # la poussière
            a=np.array([r.uniform(-.07,.07),r.uniform(-.02,.0),r.uniform(-.012,.02)])+p0; v=np.array([r.uniform(-.32,.32),r.uniform(-.38,-.05),r.uniform(-.05,.55)]); b=tc+r.uniform(0,.11); l=r.uniform(.45,.85); s=r.uniform(.0045,.0105); f=fm[2 if j%7==0 else j%2]; e=bl.obj('flo%d_%d'%(k,j),f); Ms=[]; w0=np.array([r.uniform(-500,500) for _ in 'xyz'])
            for t in P.t:
                d=t-b; u=d/l
                if 0<=u<=1: p=a+v*(1-math.exp(-3.2*d))/3.2+np.array([.05*d,0,-.95*d*d]); Ms.append(T(*p)@RX(w0[0]*d)@RY(w0[1]*d)@RZ(w0[2]*d)@S(s*(1-u**3)+1e-5))
                else: Ms.append(T(*a)@S(1e-5))
            bl.A.mats(e,Ms); bl.A.hide(e,[1. if 0<=(t-b)/l<=1 else 0. for t in P.t])

"""Le clocher : la chambre de la cloche (piliers, arcs, charpente) et sa grosse cloche de bronze"""
from toits import *
from geo import *
import math,random,numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union
def mats_clocher():
    M('bronzeC','#b9823c',rough=.30,metal=1.,vary=.10,noise=(7,.25)); M('bronzeV','#7d6a3a',rough=.42,metal=.9,vary=.2,noise=(5,.4)); M('pierK','#8f8aa0',rough=.85,vary=.16,noise=(6,.35),bump='weave',bump_k=.25,bump_d=.004,uvs=5); M('pierK2','#6f6b86',rough=.88,vary=.16,noise=(6,.35)); M('boisK','#5a3624',rough=.72,vary=.18,noise=(5,.45)); M('ferK','#2a2c36',rough=.45,metal=.8); M('cordeK','#c9a878',rough=.9)
def cloche(R=.66,H=1.02):
    """la cloche seule, bord en bas à z=0, creuse"""
    p=[(R*.90,.0),(R*1.0,.0,.012),(R*1.0,.06,.02),(R*.90,.17,.05),(R*.72,.40,.10),(R*.62,.66,.10),(R*.58,.84,.06),(R*.46,.97,.06),(R*.20,1.03,.03),(0,1.04)]; p=[(q[0],q[1]*H,*q[2:]) for q in p]; q=[(0,.93*H),(R*.40,.90*H,.05),(R*.50,.78*H,.05),(R*.55,.60*H,.08),(R*.66,.36*H,.08),(R*.84,.12*H,.04),(R*.90,0)]
    g=[lathe(p,64,'bronzeC'),lathe(q,64,'bronzeV')]; f=lambda z: np.interp(z/H,[0,.06,.17,.40,.66,.84,.97],[R*1.0,R*1.0,R*.90,R*.72,R*.62,R*.58,R*.46])
    g+=[torus(f(z*H)+.004,.012,60,10,'bronzeC').at(0,0,z*H) for z in (.13,.17,.60,.64,.80)]
    for k in range(10): a=2*math.pi*k/10; z=.38*H; g.append(join([capsule(.018,.075,.018,10,'bronzeC') if False else box(.036,.022,.10,.008,1,'bronzeC'),sphere(.026,12,'bronzeC',.8,.5,1.5).at(0,0,.085)]).at(0,-f(z)-.006,0).rx(-14).at(0,0,z).rz(math.degrees(a)))
    g+=[torus(.085,.026,24,10,'bronzeC').rx(90).at(x,0,1.09*H) for x in (-.07,.07)]; return join(g)
def joug():
    """la poutre qui porte la cloche, ses ferrures et sa roue ; axe à z=0"""
    g=[soft(1.9,.24,.30,.05,'boisK',10).at(0,0,.08)]+[box(.07,.26,.36,.01,1,'ferK').at(x,0,.05) for x in (-.24,.24,-.72,.72)]+[cyl(.045,2.5,.01,14,'ferK').ry(90).at(-1.25,0,0)]
    w=[torus(.62,.030,56,10,'boisK').ry(90).at(1.10,0,0)]+[tube([(1.10,.60*math.cos(a),.60*math.sin(a)),(1.10,-.60*math.cos(a),-.60*math.sin(a))],.020,8,'boisK') for a in (0,math.pi/3,2*math.pi/3)]; return join(g+w)
def arc(w,h,ep=.42,b=.30,mat='pierK'):
    """un arc en plein cintre dans le plan xz, ouverture w, naissance à h"""
    n=11; r=w/2; g=[]
    for k in range(n): a0,a1=math.pi*k/n+.012,math.pi*(k+1)/n-.012; ro=r+b*(1.12 if k==n//2 else 1.); g.append(extrude(Polygon([(r*math.cos(a),r*math.sin(a)) for a in np.linspace(a0,a1,6)]+[(ro*math.cos(a),ro*math.sin(a)) for a in np.linspace(a1,a0,6)]),ep,.022,mat if k%2 else 'pierK2',back=True).at(0,ep/2,h))
    return join(g)
def beffroi(L=1.95,seed=3):
    """la chambre des cloches : quatre piliers, quatre arcs, sol de dalles, charpente ; sol à z=0"""
    r=random.Random(seed); g=[]; hp=2.35; ep=.50
    for sx in (-1,1):
        for sy in (-1,1):
            for k in range(6): q=soft(ep+r.uniform(-.03,.05),ep+r.uniform(-.03,.05),hp/6-.012,.045,'pierK' if (k+(sx>0))%2 else 'pierK2',7).rz(r.uniform(-2.5,2.5)); g.append(q.at(sx*L,sy*L*.86,hp/6*(k+.5)))
            g.append(soft(ep+.18,ep+.18,.15,.04,'pierK',7).at(sx*L,sy*L*.86,hp+.06)); g.append(soft(ep+.16,ep+.16,.20,.04,'pierK2',7).at(sx*L,sy*L*.86,.10))
    w=2*L-ep; wy=2*L*.86-ep; g+=[arc(w,hp+.12-.35,.40).sc(1,1,.55).at(0,s*L*.86,(hp+.12)*.45+.12) for s in (-1,1)]+[arc(wy,hp+.12-.35,.40).sc(1,1,.60).rz(90).at(s*L,0,(hp+.12)*.40+.12) for s in (-1,1)]
    N=7
    for i in range(N):
        for j in range(N): d=2*L+.9; q=d/N; g.append(soft(q-.025,q-.025,.12,.03,'pierK2' if (i*3+j*5)%4 else 'pierK',5).at(-d/2+q*(i+.5),-d/2*.92+q*(j+.5)*.92,-.06+r.uniform(-.012,.012)))
    zt=hp+1.35; g+=[soft(2*L+1.0,.20,.22,.04,'boisK',8).at(0,s*L*.86,zt) for s in (-1,1)]+[soft(.20,2*L*.86+1.0,.22,.04,'boisK',8).at(s*L,0,zt+.02) for s in (-1,1)]
    for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1)): a=np.array([sx*L*1.12,sy*L*.98,zt]); b_=np.array([0,0,zt+2.6]); g.append(tube([a,b_],.085,8,'boisK'))
    for x in (-1.32,1.32): g+=[soft(.20,.26,1.70,.04,'boisK',8).at(x,0,hp+.50),soft(.26,.60,.18,.04,'boisK',8).at(x,0,hp-.32)]
    return join(g)
def toit_beffroi(L=1.95,mat='ardo'):
    """la flèche d'ardoises, vue de dessous"""
    z0,z1=3.62,6.6; g=[]; k=L*1.42
    for a in range(4): V=np.array([[-k,-k*.92,z0],[k,-k*.92,z0],[0,0,z1]]); m=flatpoly(Polygon([(0,0),(1,0),(.5,1)]),'boisK') if False else None
    return None

"""Le grenier à ciel ouvert : le toit vient de s'envoler, il reste le plancher, des bouts de charpente, la cheminée et la girouette"""
from toits import *
from geo import *
import math,random,numpy as np
from shapely.geometry import Polygon
ZG=ZF-2.55                                                                        # le plancher dans le monde
def mats_grenier():
    M('planG','#8a5c3a',rough=.66,vary=.22,varys=.10,noise=(4,.45),bump='weave',bump_k=.18,bump_d=.003,uvs=4); M('planG2','#74492d',rough=.70,vary=.22,noise=(4,.45)); M('boisG','#5c3a28',rough=.72,vary=.18,noise=(5,.45)); M('ferG','#2a2c36',rough=.45,metal=.8); M('cuirG','#7b3b2a',rough=.5,vary=.15,noise=(8,.3)); M('laitG','#d19a3e',rough=.3,metal=1.); M('eclat','#c99a63',rough=.8)
def poutre(a,b,w=.17,h=None,mat='boisG',casse=False,seed=0):
    """une poutre équarrie de a à b ; casse : le bout b est arraché en échardes"""
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.linalg.norm(d); z=d/L; x=np.cross([0,1.,0] if abs(z[1])<.95 else [1.,0,0],z); x/=np.linalg.norm(x); m=np.eye(4); m[:3,0]=x; m[:3,1]=np.cross(z,x); m[:3,2]=z; m[:3,3]=(a+b)/2; g=[soft(w,h or w*1.15,L,.022,mat,7)]
    if casse:
        r=random.Random(seed)
        for k in range(7): l=r.uniform(.10,.34); g.append(cone(.035,l,.004,8,'eclat').sc(1,.7,1).at(r.uniform(-.4,.4)*w,r.uniform(-.4,.4)*w,L/2-.02).rx(0))
    return join(g).xf(m)
def grenier(seed=2):
    r=random.Random(seed); g=[]; W,L=2.95,3.95
    for j in range(14):
        x=-L; y=-W+.21+.425*j
        while x<L-.05: l=min(L-x,r.uniform(1.6,3.4)); g.append(soft(l-.012,.413,.07,.012,'planG' if r.random()<.6 else 'planG2',5).at(x+l/2,y,-.035+r.uniform(-.006,.006))); x+=l
    g+=[box(2*L+.2,.24,.46,.03,1,'enduiT').at(0,W+.10,.22),box(2*L+.2,.24,.10,.03,1,'enduiT').at(0,-W-.10,.03),box(2*L+.2,2*W+.2,9.,0,1,'enduiT').at(0,0,-4.6)]+[tube([(-L-.1,s*(W+.26),.02),(L+.1,s*(W+.26),.02)],.065,12,'zinc') for s in (-1,1)]
    for s in (-1,1): p=[(-W,0),(W,0),(W-.2,.55),(1.7,1.0),(1.2,1.35),(.8,1.15),(.3,1.9),(-.2,1.5),(-.7,1.75),(-1.3,1.0),(-1.9,.9),(-W+.2,.45)]; g.append(extrude(Polygon([(x*(1 if s>0 else -1),z*(1. if s<0 else 1.25)) for x,z in p]).buffer(0),.20,.02,'enduiT',back=True).rz(90).at(s*L+.10,0,0))
    H=2.95; pt=lambda x,k,s: (x,s*W*(1-k),H*k)
    # à droite, la charpente tient encore ; ailleurs, des chevrons cassés
    g+=[poutre((1.55,0,H+.02),(L+.15,0,H+.02),.20),poutre((L-.55,-W,1.05),(L-.55,W,1.05),.16),poutre((L-.55,0,1.05),(L-.55,0,H),.16),poutre(pt(L-.55,0,-1),pt(L-.55,1,-1),.18),poutre(pt(L-.55,0,1),pt(L-.55,1,1),.18)]
    g+=[poutre(pt(x,0,1),pt(x,1.,1),.11) for x in (1.75,2.35,2.95)]+[poutre(pt(x,0,s),pt(x,k,s),.12,casse=True,seed=int(x*10)) for x,k,s in ((-3.3,.62,1),(-2.4,.34,1),(-1.5,.50,1),(.9,.42,1),(-3.4,.20,-1),(2.4,.16,-1))]
    g+=[poutre((L-.5,s*W*.52,H*.48),(1.2,s*W*.52,H*.48),.13,casse=True,seed=9) for s in (1,)]
    g.append(pan(2.3,1.9,'ardo',3).rx(-45).at(2.85,W+.14,-.05)); g.append(pan(1.5,.9,'ardo',5).rx(-45).at(-2.9,W+.14,-.05))
    # malle, caisses, vieille chaise
    ma=[soft(.86,.50,.40,.04,'cuirG',9).at(0,0,.20),cyl(.25,.86,.03,22,'cuirG',).ry(90).at(-.43,0,.40).sc(1,1,1)]+[box(.05,.53,.42,.01,1,'laitG').at(x,0,.21) for x in (-.30,.30)]+[torus(.255,.018,30,8,'laitG').ry(90).at(x,0,.40) for x in (-.30,.30)]+[soft(.11,.04,.12,.02,'laitG',5).at(0,-.26,.36)]; g.append(join(ma).rz(14).at(-3.1,2.25,0))
    def caisse(a): q=[box(a,a,a*.9,.01,1,'planG2').at(0,0,a*.45)]+[box(a+.03,.03,.07,.008,1,'planG').at(0,s*a/2,z) for s in (-1,1) for z in (.05,a*.85)]+[box(.07,.03,a*.9,.008,1,'planG').at(x*a*.45,s*(a/2+.005),a*.45) for x in (-1,1) for s in (-1,1)]; return join(q)
    g+=[caisse(.52).rz(8).at(3.25,2.2,0),caisse(.40).rz(-14).at(3.20,2.2,.47),caisse(.46).rz(20).at(-3.35,1.55,0)]; return join(g)

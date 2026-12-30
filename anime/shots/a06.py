import sys; sys.path.insert(0,'/home/user/anime/eng')
from jeu import *
def build(dur=4.4,mots=None):
    """« Moi, c'est Plume. Et ma bougie… elle a pas de mèche. » : plan rapproché, coup de zoom sur la bougie, retour sur lui"""
    P=Plan('a06',dur,'soir',W=720,H=1280,spp=5); D=place(ground=14,rings=1); soleil_passe(D,-74,80,garde=((-52,9),)); pts=[]
    def z(r):
        for _ in range(60):
            x,y=r.uniform(-8,8),r.uniform(3.6,15)
            if y>10.5 and abs(x)>2.4: continue
            if all(math.hypot(x-a,y-b)>1.05 for a,b in pts): break
        pts.append((x,y)); return x,y,r.uniform(0,360)
    foule(D,20,z,3)
    c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058)
    mots=mots or mots_auto("Moi, c'est Plume. Et ma bougie… elle a pas de mèche.",.25); t2=[a for m,a,b in mots if m=='Et'][0]; t3=[a for m,a,b in mots if m=='elle'][0]
    A=pose(yaw=-14,sR=4,oR=10,eR=20,sL=2,oL=10,eL=16,nz=8,nx=2,tx=0); B=pose(yaw=-14,ikR=(-.05,-.31,.30),elR=(-1.,-.1,-.35),aR=30,cR=20,sL=2,oL=11,eL=16,nz=10,nx=-3,ny=-4,tx=-4,tz=5)          # pouce vers lui
    C1=pose(yaw=-14,sR=6,oR=13,eR=30,sL=8,oL=13,eL=30,nz=12,nx=-24,ny=5,tx=-6,hz=-.01); Dn=pose(yaw=-14,sR=2,oR=7,eR=10,sL=0,oL=7,eL=10,nz=4,nx=9,ny=-3,tx=8,hz=-.03)       # lève les yeux, puis soupir
    Ps=suite(c,P.n,[(0,A),(.18,B,.30),(t2-.05,C1,.30),(t3+.55,Dn,.45,'ez')],seed=1); Ws=anime(c,Ps,gap=.075)
    P.face(c,visage(dict(gx=0,gy=.05,ba=4,brow=.02,sm=.7,mw=.16),Voix(mots),clig=(.12,1.15,t3+.42,t3+1.15),cles=((t2-.05,dict(gy=.85,gx=.05,ba=-7,brow=.10,sm=.1)),(t3+.55,dict(gy=-.10,gx=-.45,ba=-10,brow=.0,sm=-.45,lid=.35)))))
    vf=P.pts(Ws,'head',(0,-.20,.27)); vb=P.pts(c.Mb,None,(0,0,.18))
    def cam(t):
        u=ease(t,t2-.02,t2+.24); v=ease(t,t3+.46,t3+.72); d=eout(t,0,.40); F=vf(t); B_=vb(t)
        p=F+np.array([-.50,-2.45,.02])*lerp(1.75,1.,d); q=F+np.array([0,0,-.10]); p1=B_+np.array([-.62,-1.55,-.34]); q1=B_+np.array([0,0,-.02]); p2=F+np.array([-.16,-1.50,.10]); q2=F+np.array([.02,0,.10])
        p=p+(p1-p)*u; q=q+(q1-q)*u; p=p+(p2-p)*v; q=q+(q2-q)*v; f=lerp(lerp(44,30,u),42,v); p=p+np.array([.05,.10,0])*(t/P.dur)
        return dict(p=p,t=q,fov=f,roll=lerp(lerp(-6*(1-d),4*u,d),-2,v),fs=1.4,foc=np.linalg.norm(q-p)-.10)
    P.camera(cam,shake=lambda t: sh(t,t2+.22,.7)+sh(t,.30,.4),hand=.6); return P
if __name__=='__main__':
    P=build(); m=sys.argv[1]
    if m=='essai': a,b=int(sys.argv[2]),int(sys.argv[3]); P.rendu('essai',range(a,min(b,P.n),int(sys.argv[4]) if len(sys.argv)>4 else 1))
    else: P.rendu('final',[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None)

import sys; sys.path.insert(0,'/home/user/anime/eng')
import time; t0=time.time()
from decor import *; import post
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); n=40
sc=bl.reset(); base_mats(); town_mats(); nuage_mat(); p=world('soir'); D=place(ground=16,rings=1); soleil_passe(D,-74,80,garde=((-52,9),))
pts=[]
def z(r):
    for _ in range(50):
        x,y=r.uniform(-8,8),r.uniform(3.5,16)
        if y>11 and abs(x)>2.6: continue
        if all(math.hypot(x-a,y-b)>1.05 for a,b in pts): break
    pts.append((x,y)); return x,y,r.uniform(0,360)
foule(D,22,z,3)
c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058)
P=[pose(x=0,y=0,yaw=-24,sR=4,oR=9,eR=18,sL=2,oL=9,eL=14,nz=16,nx=-9,ny=5,tx=-2,j={'feather':RX(10)}) for i in range(n)]; Ws=c.bake(P); c.face(gx=.10,gy=.62,ba=-9,brow=.03,bl=dict(z=.10,a=-6),mouth='line',mw=.13,sm=-.35,mx=.04)
fx.follow_candle(c,Ws,gap=.07); wind=lambda t,q: np.array([18+6*math.sin(t*3.1+q[2]*2),6+2.5*math.sin(t*2.3+1),4.5+2.5*math.sin(t*4.1+q[0]*3)]); fx.scarf_tails(c,Ws,wind)
print('scène',round(time.time()-t0,1))
cam=bl.camera(); cam.matrix_world=bl.MX(bl.look((-.95,-2.15,1.28),(.10,0,1.60),0)); cam.data.lens=bl.lens(40); cam.data.dof.use_dof=True; cam.data.dof.focus_distance=2.05; cam.data.dof.aperture_fstop=.9; sc=bl.setup(W,H,SPP,blur=False)
t=bl.render('/home/user/anime/tests/B.exr',n-3); print('rendu',round(t,1)); im=post.grade(post.read('/home/user/anime/tests/B.exr'),exp=p['exp'],out=None,grain=0); post.save('/home/user/anime/tests/B.jpg',im)

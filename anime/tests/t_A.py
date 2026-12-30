import sys; sys.path.insert(0,'/home/user/anime/eng')
import time; t0=time.time()
from decor import *; import post
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); n=45
sc=bl.reset(); base_mats(); town_mats(); nuage_mat(); p=world('soir'); D=place()
r0=random.Random(6); pts=[]
def z(r):
    for _ in range(50):
        x,y=r.uniform(-9,9),r.uniform(2.5,26); 
        if y>11 and abs(x)>2.6: continue
        if abs(x)<1.3 and y<7 or (x<-3.4 and y<9) : continue
        if all(math.hypot(x-a,y-b)>1.15 for a,b in pts): break
    pts.append((x,y)); return x,y,r.uniform(0,360)
foule(D,24,z,3)
c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058)
P=[pose(x=.1,y=0,yaw=164,sR=6,oR=12,eR=20,sL=4,oL=14,eL=16,nz=-22,nx=-10,gR=4,gL=-3,tx=-2,j={'feather':RX(16)}) for i in range(n)]; Ws=c.bake(P); c.face(gx=.2)
follow_=fx.follow_candle(c,Ws); D_=soleil_passe(D,-74,80,garde=((-52,9),(-14,8),(24,7))); wind=lambda t,q: np.array([15+6*math.sin(t*3.1+q[2]*2),2.5*math.sin(t*2.3+1),4.5+2.5*math.sin(t*4.1+q[0]*3)]); fx.scarf_tails(c,Ws,wind)
for k,(x,y,zz,s,sd) in enumerate(((-120,300,95,62,1),(95,320,120,70,2),(-20,420,70,90,3),(190,300,60,60,4))): bl.obj('nuage',bl.mesh('nu%d'%sd,nuage(sd,1.)),M=T(x,y,zz)@RZ(k*47)@S(s,s*.8,s*.62))
print('scène',round(time.time()-t0,1))
cam=bl.camera(); cam.matrix_world=bl.MX(bl.look((-.95,-3.35,.62),(.05,6,3.75),-2)); cam.data.lens=bl.lens(60); cam.data.dof.use_dof=True; cam.data.dof.focus_distance=3.1; cam.data.dof.aperture_fstop=2.8; sc=bl.setup(W,H,SPP,blur=False)
t=bl.render('/home/user/anime/tests/A.exr',n-3); print('rendu',round(t,1)); im=post.grade(post.read('/home/user/anime/tests/A.exr'),exp=p['exp'],out=None,grain=0); post.save('/home/user/anime/tests/A.jpg',im)

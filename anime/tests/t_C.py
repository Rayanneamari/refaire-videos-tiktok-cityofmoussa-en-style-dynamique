import sys; sys.path.insert(0,'/home/user/anime/eng')
import time; t0=time.time()
from decor import *; import post
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); n=36
sc=bl.reset(); base_mats(); town_mats(); lune_mat(); p=world('noir'); D=place(lit=0.,flames=False,sign=False,stand=False); D.gf.hide_render=True
lune((-50,150,82),27,(0,0,1))
c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058)
P=[pose(x=0,y=1.2,yaw=8,tx=-6,tz=-10,sR=150,oR=20,eR=14,wR=0,sL=-34,oL=34,eL=38,nx=-6,nz=6,ny=-4,gR=16,qR=9,kR=10,gL=-22,qL=12,kL=14,fL=8,hz=-.04) for i in range(n)]; Ws=c.bake(P); c.face(tilt=.05,ba=17,brow=-.05,mouth='open',mo=1.,mw=.30,sm=.15,openL=1.05,openR=1.05,lid=.12,iris2='#ffd24a')
wind=lambda t,q: np.array([26+7*math.sin(t*5+q[2]*2),6+5*math.sin(t*4.3+1),14+6*math.sin(t*6.1+q[0]*3)]); fx.scarf_tails(c,Ws,wind,grav=2.,wave=.17)
# bougie retournée : anneaux, mèche en feu, tenue haut comme une torche
b=c.ex['boug']; hw=(Ws[-1]['handR']@np.array([0,-.02,-.10,1]))[:3]; b.matrix_local=bl.MX(T(*(hw+[0,0,.02]))@RY(-10)); c.ex['hold'].hide_render=True; fx.flamme_heros('gfl',n,1.02,.20,b,T(0,0,.385))
L=bl.light('POINT','feu',70,hx('#ffa040'),T(*(hw+[0,-.25,.75])),shadow_soft_size=.25); bl.light('POINT','feu2',150,hx('#ff7a22'),T(-2.4,3.6,2.2),shadow_soft_size=.6); bl.light('POINT','feu3',150,hx('#ff8a2a'),T(2.8,4.2,3.2),shadow_soft_size=.6); bl.light('POINT','feu4',80,hx('#ffb35a'),T(.9,-1.4,.5),shadow_soft_size=.5)
cam_=np.array([.42,-2.35,.50]); tgt=np.array([0,1.2,1.25])
def mask(P):                       # dégage l'axe caméra -> personnage
    d=tgt-cam_; L_=np.linalg.norm(d); d=d/L_; q=(P-cam_)@d; o=np.linalg.norm(P-cam_-q[:,None]*d,axis=1); near=(q<L_+.35); return np.where(near,ss(.62,1.25,o/np.maximum(q/L_,.25)),1.)*ss(.9,2.,np.linalg.norm(P-cam_,axis=1))*ss(.10,.24,np.linalg.norm((P-cam_)/np.linalg.norm(P-cam_,axis=1,keepdims=True)-(np.array([-50,150,82])-cam_)/np.linalg.norm(np.array([-50,150,82])-cam_),axis=1))
ax=[(0,1.2,-.1),(.1,1.6,1.2),(-.1,2.4,3.0),(.5,4.5,5.8),(-2.5,10,9.5),(-12,30,20)]; g=join([fx.vortex(ax,[1.9,1.9,2.2,2.8,3.8,5.],4.2,6,.46,'feuR',200,0,seed=1,mask=mask),fx.vortex(ax,[2.5,2.4,2.8,3.5,4.6,6.5],3.2,6,.70,'feuR2',200,.4,seed=2,mask=mask)]); bl.obj('vort',bl.mesh('vort',g))
fx.braises(520,lambda r,t: (r.uniform(-2.6,2.6),r.uniform(-.6,4),r.uniform(0,3.6)),lambda r,q,t: (-q[1]*1.4+1.5,q[0]*1.4,r.uniform(.6,3.4)),4,seed=3,size=(.004,.013))
fx.mat_time(('feuR','feuR2'),n)
sf=Char('souffleur',souffleur); sf.waxed(0); sf.set(pose(sR=70,oR=60,eR=30,sL=100,oL=50,eL=20,nx=-15)); sf.ob['root'].matrix_local=bl.MX(T(-22.5,70,34.5)@RY(42)@RX(-30)@S(2.9)); sf.face(openL=1.1,openR=1.1,shock=1)
print('scène',round(time.time()-t0,1))
cam=bl.camera(); cam.matrix_world=bl.MX(bl.look((.42,-2.35,.50),(-.16,2.2,2.02),5)); cam.data.lens=bl.lens(58); cam.data.dof.use_dof=True; cam.data.dof.focus_distance=4.0; cam.data.dof.aperture_fstop=3.2; sc=bl.setup(W,H,SPP,blur=False)
t=bl.render('/home/user/anime/tests/C.exr',3); print('rendu',round(t,1)); im=post.grade(post.read('/home/user/anime/tests/C.exr'),exp=p['exp'],bl=.055,th=1.6,out=None,sat=1.22,grain=0); post.save('/home/user/anime/tests/C.jpg',im)

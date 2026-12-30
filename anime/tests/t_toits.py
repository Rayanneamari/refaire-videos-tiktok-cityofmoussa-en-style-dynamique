import sys,time; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']; t0=time.time()
from toits import *; import bl,post,cv2
S_='/home/user/anime/brouillon/'; W,H=int(sys.argv[2]),int(sys.argv[3]); I=[]
class X: nom='t_toits'; dur=.2
P=toits(X,W=W,H=H); lum_toits(P); c=Char('suie',suie); head_suie(c); q=pose(yaw=24,x=.6,y=0,z=ZF+.12,sR=14,oR=12,eR=34,sL=-10,oL=14,eL=24,nz=-16,ny=4,gR=24,kR=20,gL=-22,kL=24); c.set(q); c.face(gx=-.2,mouth='smile',sm=1.,mw=.26); c.ex['boug'].matrix_local=bl.MX((c.world(q)['head']@T(.0,.03,c.ex['top']-c.off['torso'][2]-c.off['head'][2]+c.ex['gap']))@RZ(-14)); bl.light('POINT','fl',22,hx('#ffa648'),T(.6,-.2,ZF+2.3),shadow_soft_size=.1)
print('scène %.1f s'%(time.time()-t0),flush=True); V=dict(face=((-.6,-5.4,ZF+.55),(.9,0,ZF+1.35),50),large=((-4.5,-8.5,ZF+2.6),(1.2,1.5,ZF+.6),56),haut=((2.5,-4.2,ZF+4.6),(.6,.4,ZF+.4),52))
for v in sys.argv[4:]:
    q=V[v]; cam=bl.camera() if 'cam' not in dir() else cam; cam.matrix_world=bl.MX(bl.look(q[0],q[1])); cam.data.lens=bl.lens(q[2]); cam.data.dof.use_dof=False; bl.setup(W,H,5,blur=False); t1=time.time(); bl.render(S_+'tt.exr',3); im=post.grade(post.read(S_+'tt.exr'),out=None,grain=0,bl=.075,th=1.35,sat=1.2,power=1.28,shadow=(.004,.006,.020)); I.append(im[...,::-1]); print(v,'%.1f s'%(time.time()-t1),flush=True)
cv2.imwrite(S_+sys.argv[1]+'.jpg',np.concatenate(I,1),[1,93])

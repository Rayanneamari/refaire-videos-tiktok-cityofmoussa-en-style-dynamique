"""t_salle.py SORTIE largeur hauteur vue...  : la crêperie vide (ou avec Suie)"""
import sys,time; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']; t0=time.time()
from creperie import *; import creperie,bl,post,cv2
S_='/home/user/anime/brouillon/'; W,H=int(sys.argv[2]),int(sys.argv[3]); I=[]
V=dict(foyer=((.5,-3.2,1.35),(0,2.4,1.55),58),coin=((2.6,-4.2,2.0),(-1.6,2.0,1.1),62),gauche=((1.6,-2.2,1.6),(-4.2,.2,1.3),62),droite=((-1.8,-3.0,1.6),(4.2,.2,1.35),62),haut=((.3,-3.6,.7),(0,1.4,2.2),66))
P=Plan('t_salle',.2,None); D=salle(P); lum_salle(P,D); print('scène %.1f s'%(time.time()-t0),flush=True)
if 'suie' in sys.argv[4:]:
    c=Char('suie',suie); head_suie(c); q=pose(yaw=14,y=1.55,z=.0,sR=14,oR=12,eR=34,sL=-10,oL=14,eL=24,nz=-6,ny=4); c.set(q); c.face(gx=-.2,mouth='line',sm=.9); c.ex['boug'].matrix_local=bl.MX((c.world(q)['head']@T(.0,.03,c.ex['top']-c.off['torso'][2]-c.off['head'][2]+c.ex['gap']))@RZ(-14))
for v in sys.argv[4:]:
    if v=='suie': continue
    q=V[v]; cam=bl.camera() if 'cam' not in dir() else cam; cam.matrix_world=bl.MX(bl.look(q[0],q[1])); cam.data.lens=bl.lens(q[2]); cam.data.dof.use_dof=False; bl.setup(W,H,6,blur=False); t1=time.time(); bl.render(S_+'tl.exr',3); im=post.grade(post.read(S_+'tl.exr'),out=None,grain=0,bl=.075,th=1.35,sat=1.2,power=1.28); I.append(im[...,::-1]); print(v,'%.1f s'%(time.time()-t1),flush=True)
cv2.imwrite(S_+sys.argv[1]+'.jpg',np.concatenate(I,1),[1,93])

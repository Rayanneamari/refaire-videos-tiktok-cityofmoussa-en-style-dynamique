import sys,time; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']; t0=time.time()
from toits import *; from cast3 import *; import bl,post,cv2
S_='/home/user/anime/brouillon/'; nom=sys.argv[1]; W,H=int(sys.argv[2]),int(sys.argv[3]); G=sys.argv[4].split(','); 
class X: nom='t_neuf'; dur=.1
P=Plan('t_neuf',.1,'noir',W=W,H=H,spp=5,stars=1.,amb=.5,se=1.2,hz=dict(dens=.0,start=11,top=34,max=0.,col='#13224f',sun='#5f82d0')); mats_toits(); combat_mats(); M('solT','#3a4668',rough=.5,coat=.2,noise=(3,.3),vary=.2); bl.obj('sol',box(60,60,.1,0,1,'solT').at(0,0,-.05)); n=len(G); dx=1.12
for i,g in enumerate(G):
    x=(i-(n-1)/2)*dx; c=un_souffleur(None,g.split(':')[0],nom='c%d'%i,accordeon=False,rustine=True if ':r' in g else None); q=pose(x=x,yaw=14-8*(i%3),sR=10,oR=16,eR=26,sL=12,oL=16,eL=22,nz=6*(-1)**i); 
    if ':g' in g: q['j']={'joueR':S(1.45),'joueL':S(1.45)}
    if ':b' in g: q['j']={**q.get('j',{}),**baille(float(g.split(':b')[1][:3] or 1)),'head':S(1.,1.,1.10)}; q['nx']=-14
    c.set(q); kw=dict(TYPES[g.split(':')[0]].get('face',{})); c.face(**{**dict(openL=.9,openR=.9),**kw,**(dict(mouth='none',openL=.0,openR=.0) if ':b' in g else {})})
bl.light('AREA','k',420,hx('#ffd9b0'),bl.look(np.array([-3.5,-5,4.5]),np.array([0,0,1.4])),size=2.5); bl.light('AREA','r',700,hx('#8fa8ff'),bl.look(np.array([4,4,4.5]),np.array([0,0,1.5])),size=2.); bl.light('AREA','f',160,hx('#a9b8ff'),bl.look(np.array([4,-5,2.5]),np.array([0,0,1.3])),size=3.)
cam=bl.camera(); z=float(sys.argv[5]) if len(sys.argv)>5 else 1.55; d=float(sys.argv[6]) if len(sys.argv)>6 else 7.4; f=float(sys.argv[7]) if len(sys.argv)>7 else 40; cam.matrix_world=bl.MX(bl.look(np.array([0,-d,z+.15]),np.array([0,0,z]))); cam.data.lens=bl.lens(f); cam.data.dof.use_dof=False; bl.setup(W,H,5,blur=False); print('scène %.1f s'%(time.time()-t0),flush=True); t1=time.time(); bl.render(S_+nom+'.exr',3); im=post.grade(post.read(S_+nom+'.exr'),out=None,grain=0,bl=.05,th=1.4,sat=1.15,power=1.25); cv2.imwrite(S_+nom+'.jpg',im[...,::-1],[1,93]); print('%.1f s'%(time.time()-t1))

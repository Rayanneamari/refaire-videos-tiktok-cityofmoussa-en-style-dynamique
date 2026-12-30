"""Suie en mouvement : la bougie-hélice et le hérisson, sur fond de nuit (images d'un petit plan)"""
import sys,time; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']; t0=time.time()
from cast2 import *; from combat import *; import cast2,bl,post,cv2
S_='/home/user/anime/brouillon/'; W,H=int(sys.argv[2]),int(sys.argv[3]); ks=[int(x) for x in sys.argv[4].split(',')]
P=Plan('t_suie2',1.2,None); mats.haze(col=hx('#223468'),sun=hx('#7f9fe6'),dens=.02,start=5,dir=(.3,.9,.2)); combat_mats(); n=P.n; c=suie_allumee(P)
A=pose(yaw=22,tx=6,sR=30,oR=16,eR=70,sL=10,oL=24,eL=70,gR=4,gL=-6,qR=6,qL=7,nz=-16); B=pose(yaw=10,x=.12,tx=14,tz=-26,ikR=(-.34,-.30,.34),ikL=(.10,-.42,.30),nx=-8,nz=20,gR=-26,kR=34,gL=36,kL=42,hz=-.08); C=pose(yaw=26,x=-.10,tx=10,tz=34,ikR=(-.05,-.46,.42),ikL=(.28,-.30,.52),nx=-8,nz=-22,gR=30,kR=30,gL=-28,kL=18,hz=-.07)
Ps=suite(c,n,[(0,A),(.20,B,.22),(.62,C,.16)],seed=1); Ws=anime_suie(P,c,Ps,lambda t: 260*t+2300*max(0,t-.30)**1.6)
he=bl.obj('heri',bl.mesh('heri',herisson())); en_main(c,he,P,Ws,'R',lambda t: L3((.15,-.35,1.),(.9,-.8,.35),ease(t,.60,.78)),(1,.2,0))
P.face(c,visage(dict(gx=-.2,mouth='open',mo=.6,sm=1.,mw=.24,ba=12,bl=dict(z=.05)))); M('sol','#40466a',rough=.45,noise=(6,.3)); bl.obj('sol',box(40,40,.1,0,1,'sol').at(0,0,-.05)); w=bpy.data.worlds.new('w'); P.sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.030,.050,.150,1)
for q in ((200,'#7f9ff5',(-2.2,2.4,3.2),.6),(180,'#8fb0ff',(2.4,2.0,2.6),.6),(26,'#a9c2ff',(-1.6,-2.2,2.4),.4),(26,'#ffb066',(.9,-1.7,2.3),.25)): bl.light('AREA','l%d'%q[0],q[0],hx(q[1]),bl.look(np.array(q[2],float),np.array([0,0,1.2])),size=q[3])
P.camk([(0,(.9,-3.4,1.25),(0,0,1.16),44,0),(P.dur,(.4,-3.3,1.2),(0,0,1.16),44,0)],fs=4.); bl.setup(W,H,5,blur=True); I=[]
for q,fn in P.faces: q.face_seq(fn,ks,P.out('_essai'),512)
for k in ks: bl.render(S_+'ts.exr',k+1); im=post.grade(post.read(S_+'ts.exr'),out=None,grain=0,bl=.075,th=1.35,sat=1.2,power=1.28); I.append(im[...,::-1])
cv2.imwrite(S_+sys.argv[1]+'.jpg',np.concatenate(I,1),[1,93]); print('%.1f s'%(time.time()-t0))

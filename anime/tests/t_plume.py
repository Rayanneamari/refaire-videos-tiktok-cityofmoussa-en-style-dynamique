import sys; sys.path.insert(0,'/home/user/anime/eng')
import time; t0=time.time()
from cast import *; import bl,post
sc=bl.reset(); base_mats(); W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); view=sys.argv[4]
mats.haze(col=hx('#c9b7d8'),sun=hx('#ffc37a'),dens=.012,start=5,dir=(.3,.9,.2))
c=Char('plume',plume); head_candle(c,candle_plume(),False,holderR=.058)
c.set(pose(sR=14,oR=10,eR=30,sL=-10,oL=12,eL=20,nz=-6,ny=3)); c.face(gx=-.3,mouth='line',sm=.5)
print('perso',round(time.time()-t0,1))
M('sol','#c9a27a',rough=.8,noise=(6,.3)); bl.obj('sol',box(40,40,.1,0,1,'sol').at(0,0,-.05))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.42,.45,.75,1); b.inputs[1].default_value=.75
bl.light('SUN','sun',4.2,hx('#ffcf94'),RZ(-50)@RX(58),angle=.03); bl.light('SUN','rim',2.2,hx('#ff9d5c'),RZ(150)@RX(62),angle=.05)
cam=bl.camera(); V=dict(face=((.35,-1.75,1.42),(0,0,1.34),34),full=((1.1,-3.3,1.25),(0,0,.95),40),back=((-1.4,2.6,1.6),(0,0,.95),42),side=((3.2,-.4,1.3),(0,0,1.0),40))[view]; cam.matrix_world=bl.MX(bl.look(V[0],V[1])); cam.data.lens=bl.lens(V[2]); cam.data.dof.use_dof=False
bl.setup(W,H,SPP,blur=False); t=bl.render('/home/user/anime/tests/p.exr',1); print('rendu',round(t,1)); im=post.grade(post.read('/home/user/anime/tests/p.exr'),out=None,grain=0); post.save('/home/user/anime/tests/plume_%s.jpg'%view,im)

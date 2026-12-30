import sys; sys.path.insert(0,'/home/user/anime/eng')
import time; t0=time.time()
from cast import *; import bl,post,ville; from ville import *
sc=bl.reset(); base_mats(); town_mats(); W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
mats.haze(col=hx('#c9b7d8'),sun=hx('#ffc37a'),dens=.012,start=5,dir=(.3,.9,.2)); t=time.time(); hs=houses(); print('maisons',round(time.time()-t,1),[len(h[0].v) for h in hs])
for i,(m,inf,fl) in enumerate(hs[:4]):
    bl.obj('h%d'%i,bl.mesh('h%d'%i,m),M=T(-8+i*5.4,4,0)); [bl.obj('f',bl.mesh('fl',flame_mesh()),M=T(-8+i*5.4+x,4+y,z)@S(q*.95)) for x,y,z,q in fl]
t=time.time(); p=bl.mesh('pav',paves()); print('pavés',round(time.time()-t,1),len(p.vertices))
for i in range(-3,3):
    for j in range(-3,2): bl.obj('p',p,M=T(i*4+2,j*4,0)@RZ(90*((i*7+j*3)%4)))
bl.obj('etal',bl.mesh('etal',etal()),M=T(2.2,1.2,0)@RZ(-14)); bl.obj('pann',bl.mesh('pann',panneau()),M=T(-2.0,.2,0)@RZ(8)); a,b=girouette(); bl.obj('gi',a,M=T(-4.1,1.,0)); bl.obj('coq',b,M=T(-4.1,1.,0)@RZ(-25))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.42,.45,.75,1); b.inputs[1].default_value=.75
bl.light('SUN','sun',4.2,hx('#ffcf94'),RZ(-50)@RX(58),angle=.03)
cam=bl.camera(); cam.matrix_world=bl.MX(bl.look((-.6,-9.5,1.7),(-.6,3,4.0))); cam.data.lens=bl.lens(52); print('scène',round(time.time()-t0,1))
bl.setup(W,H,SPP,blur=False); t=bl.render('/home/user/anime/tests/m.exr',1); print('rendu',round(t,1)); im=post.grade(post.read('/home/user/anime/tests/m.exr'),out=None,grain=0); post.save('/home/user/anime/tests/mais.jpg',im)

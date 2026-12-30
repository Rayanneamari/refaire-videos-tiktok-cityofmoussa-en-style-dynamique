import sys; sys.path.insert(0,'/home/user/anime/eng')
import time; t0=time.time()
from cast import *; import cast,bl,post
sc=bl.reset(); base_mats(); W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); who=sys.argv[4].split(','); view=sys.argv[5]
mats.haze(col=hx('#c9b7d8'),sun=hx('#ffc37a'),dens=.012,start=5,dir=(.3,.9,.2)); M('sol','#c9a27a',rough=.8,noise=(6,.3)); bl.obj('sol',box(60,60,.1,0,1,'sol').at(0,0,-.05)); n=len(who); C={}
for i,w in enumerate(who):
    fn=getattr(cast,w.split(':')[0]); kw={} if ':' not in w else dict(seed=int(w.split(':')[1])); nm=w.replace(':','_'); t=time.time(); c=Char(nm,fn,**kw); C[nm]=c
    if w=='plume': head_candle(c,candle_plume(),False,holderR=.058)
    elif w!='souffleur': head_candle(c,seed=i)
    c.set(pose(x=(i-(n-1)/2)*1.35,sR=16,oR=10,eR=35,sL=-6,oL=12,eL=22,nz=-5)); 
    if w!='plume' and w!='souffleur': c.ex['boug'].matrix_local=bl.MX(T((i-(n-1)/2)*1.35,0,c.ex['top']+.10))
    print(nm,round(time.time()-t,2))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.42,.45,.75,1); b.inputs[1].default_value=.75
bl.light('SUN','sun',4.2,hx('#ffcf94'),RZ(-50)@RX(58),angle=.03); bl.light('SUN','rim',2.2,hx('#ff9d5c'),RZ(150)@RX(62),angle=.05)
cam=bl.camera(); V=dict(line=((0,-6.2-n*.3,1.5),(0,0,1.2),30),tall=((1.2,-5.4,1.5),(0,0,1.7),42),faceY=((.45,-2.0,1.45),(0,0,1.32),36),faceS=((.35,-1.75,2.35),(0,0,2.35),40),back=((-1.8,4.4,1.8),(0,0,1.7),44),crowd=((0,-9,1.9),(0,0,1.05),36))[view]; cam.matrix_world=bl.MX(bl.look(V[0],V[1])); cam.data.lens=bl.lens(V[2])
bl.setup(W,H,SPP,blur=False); t=bl.render('/home/user/anime/tests/c_%s.exr'%view,1); print('rendu',round(t,1)); im=post.grade(post.read('/home/user/anime/tests/c_%s.exr'%view),out=None,grain=0); post.save('/home/user/anime/tests/cast_%s.jpg'%view,im)

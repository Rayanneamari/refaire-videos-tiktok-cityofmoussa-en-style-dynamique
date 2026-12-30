import sys; sys.path.insert(0,'/home/user/anime/eng')
import time; t0=time.time()
from decor import *; import post
W,H,SPP,pre,view=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
sc=bl.reset(); base_mats(); town_mats(); nuage_mat(); p=world(pre); D=place(); print('place',round(time.time()-t0,1))
def z(r): a=r.uniform(0,2*math.pi); q=r.uniform(5,12.5); return q*math.cos(a),q*math.sin(a)+1,r.uniform(0,360)
foule(D,26,z,1); print('foule',round(time.time()-t0,1))
cam=bl.camera(); V=dict(large=((1.6,-9.0,1.15),(.2,8,5.4),62),haut=((9,-15,13),(-1,6,1.5),50),rue=((0,2,2.0),(0,40,14),48))[view]; cam.matrix_world=bl.MX(bl.look(V[0],V[1])); cam.data.lens=bl.lens(V[2]); sc=bl.setup(W,H,SPP,blur=False); print('scène',round(time.time()-t0,1),len(bpy.data.objects))
t=bl.render('/home/user/anime/tests/pl.exr',1); print('rendu',round(t,1)); im=post.grade(post.read('/home/user/anime/tests/pl.exr'),exp=p['exp'],out=None,grain=0); post.save('/home/user/anime/tests/place_%s_%s.jpg'%(pre,view),im)

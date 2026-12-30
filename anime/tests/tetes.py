"""portraits des personnages (avant / après l'arrondi) : tetes.py SORTIE [carre]"""
import sys; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import rig
if len(sys.argv)>2 and sys.argv[2]=='carre': rig.Char.arrondit=lambda s: None
from acte2 import *
P=Plan('tetes',.1,'jour',W=1500,H=620,spp=10) if False else Plan('tetes',.1,'soir',W=1500,H=620,spp=10)
P.g.update(exp=P.g.get('exp',1.)*1.1); bl.obj('fond',bl.mesh('fond',box(40,.3,20,.02,1,'nuit2') if 'nuit2' in mats.DEF else box(40,.3,20,.02,1,'boisf')),M=T(0,4,0))
L=[(plume,-1.95,.0,28,'plume'),(yvon,-.72,.0,14,'yvon'),(souffleur,.42,-.78,-8,'souf'),(mamie,1.36,.10,-18,'mamie'),(costaud,2.35,.06,-30,'costaud')]
for f,x,z,ya,n in L:
    c=Char(n,f); Q=[pose(x=x,y=0,z=z,yaw=ya*.9,nx=4 if n=='yvon' else 0)]*3; anime(c,Q); c.face(**({} if n!='souf' else dict(openL=.0,openR=.0)))
for e,h,q,sz in ((140,'#ffd9a8',(-2.5,-3.2,3.2),.6),(60,'#9fb8ff',(3.4,-2.4,2.6),.6),(90,'#8fb0ff',(2.2,2.6,3.6),.4),(90,'#ffb070',(-2.6,2.4,3.4),.4)): bl.light('POINT','k%d'%len(bpy.data.lights),e,hx(h),T(*q),shadow_soft_size=sz)
P.camk([(0,(.15,-6.4,1.75),(.15,0,1.62),17,0),(.1,(.15,-6.4,1.75),(.15,0,1.62),17,0)],foc=(0,-.2,1.6),fs=9.)
sc=bl.setup(1500,620,10); bl.render('/home/user/anime/brouillon/tetes.exr',1); im=post.grade(post.read('/home/user/anime/brouillon/tetes.exr'),seed=1,**{**P.g,'out':None}); post.save(sys.argv[1],im,93); print('fini')

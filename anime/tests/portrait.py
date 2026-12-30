"""un personnage sous trois angles : portrait.py NOM SORTIE [nx] [largeur]"""
import sys; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
from acte2 import *
import cast
nom=sys.argv[1]; nx=float(sys.argv[3]) if len(sys.argv)>3 else 0
P=Plan('port_'+nom,.1,'soir',W=1500,H=700,spp=10); P.g.update(exp=P.g.get('exp',1.)*1.1); bl.obj('fond',bl.mesh('fond',box(40,.3,20,.02,1,'boisf')),M=T(0,4,0))
for k,(x,ya) in enumerate(((-1.25,0),(0,38),(1.25,72))):
    c=Char(nom+str(k),getattr(cast,nom)); Q=[pose(x=x,y=0,z=0,yaw=ya,nx=nx)]*3; anime(c,Q); c.face(); H=c.H
    if hasattr(c,'barbe_angle'): print('angle barbe',c.barbe_angle)
for e,h,q,sz in ((150,'#ffd9a8',(-2.5,-3.2,H+1.4),.6),(60,'#9fb8ff',(3.4,-2.4,H+1.),.6),(90,'#8fb0ff',(2.2,2.6,H+1.8),.4),(90,'#ffb070',(-2.6,2.4,H+1.6),.4)): bl.light('POINT','k%d'%len(bpy.data.lights),e,hx(h),T(*q),shadow_soft_size=sz)
P.camk([(0,(0,-6.4,H+.05),(0,0,H-.12),13.5,0),(.1,(0,-6.4,H+.05),(0,0,H-.12),13.5,0)],foc=(0,-.2,H),fs=9.)
sc=bl.setup(1500,700,10); e='/home/user/anime/brouillon/port_%s.exr'%nom; bl.render(e,1); im=post.grade(post.read(e),seed=1,**{**P.g,'out':None}); post.save(sys.argv[2],im,93); print('fini')

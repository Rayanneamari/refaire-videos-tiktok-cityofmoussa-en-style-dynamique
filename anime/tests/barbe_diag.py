import sys; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
from acte2 import *
P=Plan('d',.1,'soir',W=100,H=100,spp=1); c=Char('y',yvon)
b=c.barbe_pts; print('pts',b.shape,b.min(0),b.max(0)); v=np.concatenate([g.v for g in c.geo['jaw']]); print('jaw',v.min(0),v.max(0))
for nx in (0,4,10):
    w=c.world(pose(nx=nx)); R=np.linalg.inv(w['torso'])@w['head']@T(0,.05,.10)
    for a in (0,5,10,15,20,30,45):
        Q=(R@RX(-a)@np.c_[v,np.ones(len(v))].T).T; x,y,z=Q[:,0],Q[:,1],Q[:,2]; k=(z<.655)&(z>.02)&(np.abs(x)<.40); pen=y[k]-devant_torse(x[k],z[k]); q=np.linspace(.0,.65,14)
        print(nx,a,'front pen max par z',[ (round(float(zz),2), round(float((y-devant_torse(x,z))[k&(z>zz)&(z<=zz+.05)].min()) if (k&(z>zz)&(z<=zz+.05)).any() else 9,3)) for zz in q])

import sys,os,glob
sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']; os.chdir('/home/user/anime/shots'); os.environ['PARTIE']='p4'
import montage as m
from montage import Ctx
t=0
for n in m.DECOUPES['p4']:
    n=n if isinstance(n,str) else n[0]
    k=int(round(Ctx(n).dur*30)); f=len(glob.glob('/home/user/anime/out/%s/[0-9]*.jpg'%n))
    print('%s début %6.2f s  images %3d  faites %3d%s'%(n,t/30,k,f,'' if f>=k else '   <-- reste %d'%(k-f))); t+=k
print('total',t,t/30)

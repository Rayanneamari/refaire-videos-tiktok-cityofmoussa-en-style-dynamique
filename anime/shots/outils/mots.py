import sys; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
from montage import Ctx
for s in ('s41','s42','s43'):
    X=Ctx(s); print(s,'%.3f'%X.dur,[(w,round(a,2),round(b,2)) for w,a,b in X.mots('c06')])

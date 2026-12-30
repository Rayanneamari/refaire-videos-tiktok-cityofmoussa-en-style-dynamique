"""final1.py PLAN W H SPP image... : une image à la qualité finale, rangée dans le bloc-notes"""
import sys,os,time; nom=sys.argv[1]; W,H,SPP=[int(x) for x in sys.argv[2:5]]; ks=[int(x) for x in sys.argv[5:]]; sys.argv=['run.py',nom,'rien']; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import run
from montage import Ctx
import bl
if os.environ.get('DEN'):
    a,b=os.environ['DEN'].split(','); _s=bl.setup
    def setup(*x,**k): sc=_s(*x,**k); sc.cycles.denoising_prefilter=a; sc.cycles.denoising_quality=b; return sc
    bl.setup=setup
P=run.fn(Ctx(nom)); P.W,P.H,P.spp=W,H,SPP; D='/home/user/anime/brouillon/fin_%s_%d%s'%(nom,W,os.environ.get('DEN','').replace(',','_')+os.environ.get('SUF','')); os.makedirs(D,exist_ok=True); P.out=lambda x='',D=D: D; t=time.time(); P.rendu('final',ks); print('TEMPS %.1f s/image'%((time.time()-t)/len(ks)))

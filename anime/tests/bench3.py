"""mesure du calcul final : bench3.py PLAN THREADS CONFIG... ; CONFIG = LxH:spp:qualité"""
import sys,time,importlib; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import bpy,bl
from montage import Ctx
nom,th=sys.argv[1],int(sys.argv[2]); fn=next(getattr(m,nom) for m in map(importlib.import_module,('acte1','acte2','acte3')) if hasattr(m,nom)); P=fn(Ctx(nom)); 
for c,f in P.faces: c.face_seq(f,range(40,60),'/home/user/anime/brouillon',768)
f0=20
for cfg in sys.argv[3:]:
    r,s,q=cfg.split(':'); W,H=map(int,r.split('x')); sc=bl.setup(W,H,int(s),blur=True,threads=th); sc.cycles.denoising_quality=q; T=[]
    for k in range(4): T.append(bl.render('/home/user/anime/brouillon/b_%s_%d.exr'%(cfg.replace(':','_'),th),f0+k))
    f0+=0; print(nom,'fils',th,cfg,' '.join('%.1f'%t for t in T),flush=True)

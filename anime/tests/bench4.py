"""variantes de réglages sur la même image : bench4.py PLAN IMAGE"""
import sys,time,importlib; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import bpy,bl,cv2,numpy as np,post
from montage import Ctx
nom,fr=sys.argv[1],int(sys.argv[2]); fn=next(getattr(m,nom) for m in map(importlib.import_module,('acte1','acte2','acte3')) if hasattr(m,nom)); P=fn(Ctx(nom)); S='/home/user/anime/brouillon/v4_'
for c,f in P.faces: c.face_seq(f,range(fr,fr+2),'/home/user/anime/brouillon',768)
def base(W=720,H=1280,s=4): sc=bl.setup(W,H,s); c=sc.cycles; c.use_fast_gi=False; c.max_bounces=5; c.diffuse_bounces=2; c.glossy_bounces=2; c.transparent_max_bounces=16; c.use_light_tree=True; sc.render.use_motion_blur=True; return sc,c
def v0(): base()
def v1(): sc,c=base(); c.diffuse_bounces=1
def v2(): sc,c=base(); c.use_fast_gi=True; c.fast_gi_method='REPLACE'; c.ao_bounces=1; c.ao_bounces_render=1; sc.world.light_settings.distance=3.
def v3(): sc,c=base(); c.use_light_tree=False
def v4(): sc,c=base(); c.transparent_max_bounces=6
def v5(): sc,c=base(); sc.render.use_motion_blur=False
def v6(): sc,c=base(); c.debug_bvh_time_steps=2
def v7(): sc,c=base(); c.use_denoising=False
def v8(): sc,c=base(); c.glossy_bounces=1; c.diffuse_bounces=1; c.max_bounces=3
def v9(): sc,c=base(s=1)
def gi(c,sc,d=3.): c.use_fast_gi=True; c.fast_gi_method='REPLACE'; c.ao_bounces=1; c.ao_bounces_render=1; sc.world.light_settings.distance=d
def w1(): sc,c=base(); gi(c,sc); c.debug_bvh_time_steps=2
def w2(): sc,c=base(); gi(c,sc); c.use_light_tree=False
def w3(): sc,c=base(); gi(c,sc); c.use_light_tree=False; c.debug_bvh_time_steps=2; c.transparent_max_bounces=8
def w4(): sc,c=base(s=5); gi(c,sc); c.use_light_tree=False; c.debug_bvh_time_steps=2; c.glossy_bounces=1; c.max_bounces=3
def w5(): sc,c=base(810,1440,4); gi(c,sc); c.use_light_tree=False; c.debug_bvh_time_steps=2; c.glossy_bounces=1; c.max_bounces=3
def x1(): sc,c=base(); c.use_light_tree=False; c.debug_bvh_time_steps=2
def x2(): sc,c=base(s=3); c.use_light_tree=False; c.debug_bvh_time_steps=2
def x3(): sc,c=base(); c.use_light_tree=False; c.debug_bvh_time_steps=2; c.diffuse_bounces=1; c.max_bounces=4
def x4(): sc,c=base(810,1440,3); c.use_light_tree=False; c.debug_bvh_time_steps=2
def x5(): sc,c=base(); c.use_light_tree=False; c.debug_bvh_time_steps=3
def x6(): sc,c=base(s=16); c.use_light_tree=False; c.debug_bvh_time_steps=2
V=dict(x1=x1,x2=x2,x3=x3,x4=x4,x5=x5,x6=x6,w1=w1,w2=w2,w3=w3,w4=w4,w5=w5,v0=v0,v1=v1,v2=v2,v3=v3,v4=v4,v5=v5,v6=v6,v7=v7,v8=v8,v9=v9); L=sys.argv[3].split(',') if len(sys.argv)>3 else list(V); base(); bl.render(S+'w.exr',fr+1)
for k in L:
    V[k](); bl.render(S+'w.exr',fr+2) if k in ('v6','v5','w1','w3','w5','x1','x4','x5') else None; t=bl.render(S+k+'.exr',fr+1); g=dict(P.g); g.update(P.gf(fr/30)); im=post.grade(post.read(S+k+'.exr'),seed=1,**{**g,'out':None}); post.save(S+k+'.jpg',im,92); print('VAR',k,'%.1f s'%t,flush=True)

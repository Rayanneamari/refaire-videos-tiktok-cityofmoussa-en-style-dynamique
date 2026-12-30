"""mesure.py PLAN image : où passe le temps d'une image finale (échantillons, débruitage, flou de mouvement, étalonnage)"""
import sys,time,os; nom=sys.argv[1]; i=int(sys.argv[2]); sys.argv=['run.py',nom,'final','999999']; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import run,bl,post,bpy
t=time.time(); X=run.contexte(nom); P=run.fn(X); print('scène %.1f s, %d objets, %d lampes'%(time.time()-t,len(bpy.data.objects),sum(o.type=='LIGHT' for o in bpy.data.objects)),flush=True)
sc=bl.setup(P.W,P.H,P.spp,blur=P.blur); c=sc.cycles; c.transparent_max_bounces=getattr(P,'transp',16); fr=[i]
for ch,fn in P.faces: ch.face_seq(fn,[i,i+1,i+2],P.out('_mesure'),768)
def r(lab,k):
    t=time.time(); sc.frame_set(i+1+k); a=time.time()-t; e='/home/user/anime/brouillon/mes_%s.exr'%nom; dt=bl.render(e,i+1+k); print('%-34s %.1f s (changement d\'image %.1f s)'%(lab,dt,a),flush=True); return e
print('réglages : %d échantillons, débruitage %s %s, arbre de lumières %s'%(c.samples,c.denoising_quality,c.denoising_prefilter,c.use_light_tree),flush=True)
r('première image (tout charger)',0); e=r('image suivante, réglages finaux',1); t=time.time(); im=post.grade(post.read(e),seed=i,**{**P.g,**P.gf((i+1)/30)}); print('étalonnage %.1f s'%(time.time()-t),flush=True); t=time.time(); post.save('/home/user/anime/brouillon/mes_A_%s.jpg'%nom,im,95); print('jpg %.1f s'%(time.time()-t),flush=True)
c.use_denoising=False; r('sans débruitage',2); s0=c.samples; c.samples=1; r('sans débruitage, 1 échantillon',1); c.samples=s0; c.use_denoising=True; q=c.denoising_prefilter; c.denoising_prefilter='FAST'; r('préfiltre rapide',2); c.denoising_prefilter='NONE'; r('sans préfiltre',1); c.denoising_prefilter=q; sc.render.use_motion_blur=False; r('sans flou de mouvement',2); sc.render.use_motion_blur=True; c.use_light_tree=not c.use_light_tree; r('arbre de lumières %s'%c.use_light_tree,1)

"""mesure2.py PLAN image : compare des réglages de débruitage sur une même image (temps et rendu)"""
import sys,time; nom=sys.argv[1]; i=int(sys.argv[2]); sys.argv=['run.py',nom,'final','999999']; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import run,bl,post,bpy,cv2
P=run.fn(run.contexte(nom)); sc=bl.setup(P.W,P.H,P.spp,blur=P.blur); c=sc.cycles; c.transparent_max_bounces=getattr(P,'transp',16); S='/home/user/anime/brouillon/'
for ch,fn in P.faces: ch.face_seq(fn,[i-1,i,i+1],P.out('_mesure'),768)
bl.render(S+'m2.exr',i); 
for lab,spp,q,pre,seed in (('ref',64,'HIGH','ACCURATE',1),('A5_haut_precis',5,'HIGH','ACCURATE',0),('B5_haut_rapide',5,'HIGH','FAST',0),('C6_haut_rapide',6,'HIGH','FAST',0),('D5_equil_precis',5,'BALANCED','ACCURATE',0),('E6_equil_precis',6,'BALANCED','ACCURATE',0),('F7_haut_rapide',7,'HIGH','FAST',0)):
    c.samples=spp; c.denoising_quality=q; c.denoising_prefilter=pre; c.seed=seed; dt=bl.render(S+'m2.exr',i+1); im=post.grade(post.read(S+'m2.exr'),seed=i,**{**P.g,**P.gf(i/30)}); post.save(S+'m2_%s_%s.png'%(nom,lab),im,95); print('%-18s %.1f s'%(lab,dt),flush=True)

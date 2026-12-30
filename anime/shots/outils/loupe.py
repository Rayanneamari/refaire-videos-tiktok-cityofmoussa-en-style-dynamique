"""loupe.py PLAN image x0 y0 x1 y1 [sansflou] : calcule seulement un morceau de l'image, agrandi, sans profondeur de champ -> scratchpad/loupe.jpg ; et dit quel objet est touché au milieu"""
import sys,os; nom=sys.argv[1]; k=int(sys.argv[2]); x0,y0,x1,y1=[float(a) for a in sys.argv[3:7]]; net='net' in sys.argv; ARG=list(sys.argv); sys.argv=['run.py',nom,'rien']; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import run,bpy,numpy as np,cv2,bl
S='/home/user/anime/brouillon/'; P=run.fn(run.contexte(nom)); su=bl.setup
def setup(W,H,spp,**kw):
    sc=su(W,H,spp,**kw); r=sc.render; z=min(4.,.9/max(x1-x0,.05)); r.resolution_x=int(W*z*1.6); r.resolution_y=int(H*z*1.6); r.use_border=True; r.use_crop_to_border=True; r.border_min_x=x0; r.border_max_x=x1; r.border_min_y=1-y1; r.border_max_y=1-y0
    if net: sc.camera.data.dof.use_dof=False; r.use_motion_blur=False
    sc.cycles.samples=8; sc.cycles.denoising_quality='HIGH'; sc.cycles.denoising_prefilter='ACCURATE'
    if 'final' in ARG: r.resolution_x,r.resolution_y=720,1280; sc.cycles.samples=5
    return sc
bl.setup=setup; import plan; plan.bl.setup=setup; D=S+'loupe'; os.makedirs(D,exist_ok=True); [os.remove(D+'/'+f) for f in os.listdir(D) if f.endswith('.jpg')]; P.out=lambda x='': D; P.faces=P.faces; P.rendu('essai',[k]); i=cv2.imread(D+'/%04d.jpg'%k); print('taille',i.shape); h=900; cv2.imwrite(S+'loupe.jpg',cv2.resize(i,(int(i.shape[1]*h/i.shape[0]),h),interpolation=cv2.INTER_CUBIC),[1,92]); sys.stdout.flush(); os._exit(0)

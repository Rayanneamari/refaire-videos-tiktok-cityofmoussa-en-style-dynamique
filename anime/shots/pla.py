"""pla.py sortie.jpg largeur plan1 plan2 ... : planche des aperçus (dossier out/<plan>_essai), une ligne par plan"""
import sys,glob,cv2,os,numpy as np
o,w=sys.argv[1],int(sys.argv[2]); R=[]
for s in sys.argv[3:]:
    I=[]
    for f in sorted(glob.glob('/home/user/anime/out/%s_essai/*.jpg'%s)): i=cv2.imread(f); h=int(i.shape[0]*w/i.shape[1]); I.append(cv2.putText(cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA),'%s %s'%(s,os.path.basename(f)[1:4]),(4,15),0,.5,(255,255,255),1,cv2.LINE_AA))
    if I: R.append(I)
N=int(os.environ.get('N','0')); R=[r[k:k+N] for r in R for k in range(0,len(r),N)] if N else R; n=max(len(r) for r in R); O=[np.concatenate(r+[np.zeros_like(r[0])]*(n-len(r)),1) for r in R]; cv2.imwrite(o,np.concatenate(O),[1,88]); print(np.concatenate(O).shape)

"""pe.py SORTIE largeur colonnes plan[:pas] ... : planche des images d'essai d'un plan (lecture seule)"""
import sys,cv2,glob,os,numpy as np
S='/home/user/anime/brouillon/'; w=int(sys.argv[2]); c=int(sys.argv[3]); R=[]
for a in sys.argv[4:]:
    p,_,k=a.partition(':'); L=sorted(glob.glob('/home/user/anime/out/%s_essai/*.jpg'%p))[::int(k or 1)]; I=[]
    for f in L:
        im=cv2.imread(f); im=cv2.resize(im,(w,int(w*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA); cv2.putText(im,p+' '+os.path.basename(f)[:4],(3,12),0,.36,(255,255,255),1,cv2.LINE_AA); I.append(im)
    for i in range(0,len(I),c): J=I[i:i+c]; R.append(np.hstack(J+[np.zeros_like(I[0])]*(c-len(J))))
cv2.imwrite(S+sys.argv[1]+'.jpg',np.vstack(R),[1,90]); print(R[0].shape,len(R))

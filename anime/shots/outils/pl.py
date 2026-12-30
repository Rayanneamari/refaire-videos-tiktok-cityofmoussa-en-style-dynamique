"""pl.py PLAN largeur colonnes [a b] : planche des images d'essai rangées dans out/PLAN_essai"""
import sys,glob,cv2,numpy as np
n=sys.argv[1]; w=int(sys.argv[2]); co=int(sys.argv[3]); a,b=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (0,9999); I=[]
for f in sorted(glob.glob('/home/user/anime/out/%s_essai/*.jpg'%n)):
    k=int(f[-8:-4])
    if a<=k<=b: x=cv2.imread(f); x=cv2.resize(x,(w,int(w*x.shape[0]/x.shape[1])),interpolation=cv2.INTER_AREA); cv2.putText(x,str(k),(3,12),0,.40,(255,255,255),1,cv2.LINE_AA); I.append(x)
while len(I)%co: I.append(np.zeros_like(I[0]))
cv2.imwrite('/home/user/anime/brouillon/pl_%s.jpg'%n,np.concatenate([np.concatenate(I[k:k+co],1) for k in range(0,len(I),co)],0),[1,92]); print(n,len(I))

"""pfin.py PLAN pas largeur colonnes [a b] : planche des images FINALES d'un plan -> scratchpad/pfin_PLAN.jpg"""
import sys,glob,cv2,numpy as np
S='/home/user/anime/brouillon/'; p,st,l,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); f=sorted(glob.glob('/home/user/anime/out/%s/*.jpg'%p)); a=int(sys.argv[5]) if len(sys.argv)>5 else 0; b=int(sys.argv[6]) if len(sys.argv)>6 else len(f); f=f[a:b:st]
T=[]
for q in f: i=cv2.imread(q); i=cv2.resize(i,(l,int(i.shape[0]*l/i.shape[1])),interpolation=cv2.INTER_AREA); cv2.putText(i,q[-8:-4],(4,14),cv2.FONT_HERSHEY_SIMPLEX,.42,(255,255,255),1,cv2.LINE_AA); T.append(i)
while len(T)%c: T.append(np.zeros_like(T[0]))
cv2.imwrite(S+'pfin_%s.jpg'%p,np.vstack([np.hstack(T[k:k+c]) for k in range(0,len(T),c)]),[1,90]); print(p,len(f),'images')

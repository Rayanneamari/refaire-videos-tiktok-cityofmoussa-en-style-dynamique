"""isop.py PLAN [largeur] [colonnes] [images,...] : planche des images d'essai isolées"""
import sys,glob,cv2,numpy as np
n=sys.argv[1]; w=int(sys.argv[2]) if len(sys.argv)>2 else 220; co=int(sys.argv[3]) if len(sys.argv)>3 else 9; S='/home/user/anime/brouillon/'
F=sorted(glob.glob(S+'iso_%s/*.jpg'%n)); F=[f for f in F if len(sys.argv)<5 or int(f[-8:-4]) in [int(x) for x in sys.argv[4].split(',')]]; I=[]
for f in F: a=cv2.imread(f); a=cv2.resize(a,(w,int(w*a.shape[0]/a.shape[1])),interpolation=cv2.INTER_AREA); cv2.putText(a,f[-8:-4],(4,14),0,.42,(255,255,255),1,cv2.LINE_AA); I.append(a)
while len(I)%co: I.append(np.zeros_like(I[0]))
cv2.imwrite(S+'iso_%s.jpg'%n,np.concatenate([np.concatenate(I[k:k+co],1) for k in range(0,len(I),co)],0),[1,92])

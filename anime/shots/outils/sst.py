"""sst.py p3|p4 VIDEO SORTIE [a b] : une image au milieu de chaque sous-titre"""
import os,sys; os.environ['PARTIE']=sys.argv[1]; sys.path[:0]=['/home/user/anime/shots','/home/user/anime/eng']
import cv2,numpy as np; from assemble import blocs
B=blocs(); a=float(sys.argv[4]) if len(sys.argv)>4 else 0; b=float(sys.argv[5]) if len(sys.argv)>5 else 999; T=[((x[0]+x[1])/2,x[2]) for x in B if a<=x[0]<b]
v=cv2.VideoCapture(sys.argv[2]); I=[]
for t,g in T:
    v.set(1,int(t*30)); ok,f=v.read(); f=cv2.resize(f,(200,356),interpolation=cv2.INTER_AREA); cv2.putText(f,'%.1f'%t,(4,14),0,.45,(255,255,255),1); I.append(f)
while len(I)%10: I.append(np.zeros_like(I[0]))
cv2.imwrite('/home/user/anime/brouillon/%s.jpg'%sys.argv[3],np.concatenate([np.concatenate(I[k:k+10],1) for k in range(0,len(I),10)])); print(len(T),'sous-titres')

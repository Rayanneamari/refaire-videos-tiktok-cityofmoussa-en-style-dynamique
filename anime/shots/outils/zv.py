"""zv.py SORTIE VIDEO largeur colonnes t,t,t… : images d'une vidéo aux secondes données"""
import sys,cv2,numpy as np
S,V,W,C=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); T=[float(x) for x in sys.argv[5].split(',')]; v=cv2.VideoCapture(V); I=[]
for t in T:
    v.set(1,int(round(t*30))); ok,f=v.read(); f=cv2.resize(f,(W,int(W*f.shape[0]/f.shape[1])),interpolation=cv2.INTER_AREA); cv2.putText(f,'%.2f'%t,(6,20),0,.6,(255,255,255),2); I.append(f)
while len(I)%C: I.append(np.zeros_like(I[0]))
cv2.imwrite('/home/user/anime/brouillon/%s.jpg'%S,np.concatenate([np.concatenate(I[k:k+C],1) for k in range(0,len(I),C)]),[1,92])

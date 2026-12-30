"""vid.py SORTIE video largeur colonnes t1,t2,... | pas=X t0 t1 : planche d'images d'une vidéo finie"""
import sys,cv2,numpy as np
S='/home/user/anime/brouillon/'; v=cv2.VideoCapture(sys.argv[2]); w=int(sys.argv[3]); c=int(sys.argv[4]); T=[float(x) for x in sys.argv[5].split(',')]; I=[]
for t in T:
    v.set(1,int(round(t*30))); ok,im=v.read()
    if not ok: im=np.zeros((1920,1080,3),np.uint8)
    im=cv2.resize(im,(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(im,'%.2f'%t,(3,12),0,.38,(0,255,255),1,cv2.LINE_AA); I.append(im)
R=[np.hstack(I[i:i+c]+[np.zeros_like(I[0])]*(c-len(I[i:i+c]))) for i in range(0,len(I),c)]; cv2.imwrite(S+sys.argv[1]+'.jpg',np.vstack(R),[1,90]); print(len(I))

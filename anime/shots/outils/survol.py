"""survol.py p3|p4 SORTIE : deux images par plan (30 % et 75 % de sa durée), tout le film sur une planche"""
import sys,glob,os,cv2,numpy as np
sys.path[:0]=['/home/user/anime/shots','/home/user/anime/eng']; import montage as m
O='/home/user/anime/out/'; I=[]; W=144; H=256
for n,_ in m.DECOUPES[sys.argv[1]]:
    a=sorted(glob.glob(O+n+'_essai/*.jpg')); b=sorted(glob.glob(O+n+'/*.jpg')); L=b if len(b)>=len(a)*1.5 else a or b
    for u in (.30,.75):
        im=cv2.resize(cv2.imread(L[min(len(L)-1,int(u*len(L)))]),(W,H),interpolation=cv2.INTER_AREA)
        if u<.5: cv2.putText(im,n,(4,13),0,.42,(255,255,255),1,cv2.LINE_AA)
        I.append(im)
C=14; I+=[np.zeros((H,W,3),np.uint8)]*(-len(I)%C); cv2.imwrite('/home/user/anime/brouillon/%s.jpg'%sys.argv[2],np.concatenate([np.concatenate(I[k:k+C],1) for k in range(0,len(I),C)],0),[1,90]); print(len(I))

"""sst_final.py p3|p4 SORTIE [plans,…] : chaque sous-titre posé sur les images FINALES déjà calculées, sans monter la vidéo"""
import os,sys; os.environ['PARTIE']=sys.argv[1]; sys.path[:0]=['/home/user/anime/shots','/home/user/anime/eng']; os.chdir('/home/user/anime/shots')
A=sys.argv[:]; sys.argv=['x','rien']
import cv2,numpy as np
import assemble as a
from stt import lignes,pose_txt
B=a.blocs(); I=[]; PL=a.PL; FPS=30; veut=A[3].split(',') if len(A)>3 else None; n=0
for x,y,g,col in B:
    t=(x+y)/2; nom,s,e=[p for p in PL if p[1]-1e-6<=t+1e-4<p[2]][0]
    if veut and nom not in veut: continue
    k=round((t-s)*FPS); p='%s/%s/%04d.jpg'%(a.O,nom,k)
    fin=os.path.exists(p)
    im=a.image(nom,k,fin).copy(); h=a.hauteur(nom,round((max(x,s)-s)*FPS),round((min(y,e)-s)*FPS),(len(lignes(g))*90+14)/1920)
    im=pose_txt(im,g,h,1.,coul=col); im=cv2.resize(im,(216,384),interpolation=cv2.INTER_AREA); cv2.putText(im,'%s%s %d  %.1fs'%(nom,'' if fin else '*',k,t),(4,14),0,.42,(255,255,255),1,cv2.LINE_AA); I.append(im); n+=1
while len(I)%9: I.append(np.zeros_like(I[0]))
R=[np.concatenate(I[k:k+9],1) for k in range(0,len(I),9)]
for j in range(0,len(R),3): cv2.imwrite('%s/%s_%d.jpg'%('/home/user/anime/brouillon',A[2],j//3),np.concatenate(R[j:j+3],0),[1,88])
print(n,'sous-titres,',(len(R)+2)//3,'planches')

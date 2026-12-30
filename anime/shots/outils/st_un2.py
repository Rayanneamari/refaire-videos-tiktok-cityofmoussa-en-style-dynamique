"""st_un.py SORTIE PLAN img,img… [hauteur] : images finales avec leur sous-titre, à la hauteur prévue ou à une hauteur d'essai"""
import os,sys; os.environ['PARTIE']='p4' if sys.argv[2][0]=='o' else 'p3'; sys.path[:0]=['/home/user/anime/shots','/home/user/anime/eng']; os.chdir('/home/user/anime/shots')
A=sys.argv[:]; sys.argv=['x','rien']
import cv2,numpy as np
import assemble as a
from stt import lignes,pose_txt
B=a.blocs(); nom=A[2]; s,e=[(p[1],p[2]) for p in a.PL if p[0]==nom][0]; I=[]
for k in map(int,A[3].split(',')):
    t=s+k/30; im=a.image(nom,k,os.path.exists('%s/%s/%04d.jpg'%(a.O,nom,k))).copy(); q='-'
    for x,y,g,col in B:
        if x-1e-6<=t<y:
            h=float(A[4]) if len(A)>4 else a.hauteur(nom,round((max(x,s)-s)*30),round((min(y,e)-s)*30),(len(lignes(g))*90+14)/1920); im=pose_txt(im,g,h,1.,coul=col); q='%.3f'%h
    im=cv2.resize(im,(360,640),interpolation=cv2.INTER_AREA); cv2.putText(im,'%s %d  %s'%(nom,k,q),(4,16),0,.5,(255,255,255),1,cv2.LINE_AA); I.append(im)
cv2.imwrite('/home/user/anime/brouillon/%s.jpg'%A[1],np.concatenate(I,1),[1,90])

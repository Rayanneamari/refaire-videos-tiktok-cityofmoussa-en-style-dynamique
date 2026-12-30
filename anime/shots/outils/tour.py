"""tour.py SORTIE largeur colonnes part1,part2,.. plan... : pour chaque plan, une image d'essai à chaque fraction (lecture seule)"""
import sys,cv2,glob,os,numpy as np
S='/home/user/anime/brouillon/'; w=int(sys.argv[2]); c=int(sys.argv[3]); fr=[float(x) for x in sys.argv[4].split(',')]; I=[]
for p in sys.argv[5:]:
    L=sorted(glob.glob('/home/user/anime/out/%s_essai/*.jpg'%p))
    if not L: print('rien pour',p); continue
    for a in fr:
        f=L[min(len(L)-1,int(a*len(L)))]; im=cv2.imread(f); im=cv2.resize(im,(w,int(w*16/9)),interpolation=cv2.INTER_AREA); cv2.putText(im,p+' '+os.path.basename(f)[:4],(3,12),0,.38,(255,255,255),1,cv2.LINE_AA); I.append(im)
R=[np.hstack(I[i:i+c]+[np.zeros_like(I[0])]*(c-len(I[i:i+c]))) for i in range(0,len(I),c)]
cv2.imwrite(S+sys.argv[1]+'.jpg',np.vstack(R),[1,90]); print(np.vstack(R).shape)

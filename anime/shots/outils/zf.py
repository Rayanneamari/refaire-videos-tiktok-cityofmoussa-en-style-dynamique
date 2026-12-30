"""zf.py SORTIE largeur colonnes x0 y0 x1 y1 PLAN:img,img ... : zoom (fractions du cadre) d'images FINALES -> scratchpad/SORTIE.jpg"""
import sys,cv2,numpy as np
S='/home/user/anime/brouillon/'; out,l,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); x0,y0,x1,y1=map(float,sys.argv[4:8]); T=[]
for a in sys.argv[8:]:
    p,ii=a.split(':')
    for k in ii.split(','):
        i=cv2.imread('/home/user/anime/out/%s/%04d.jpg'%(p,int(k)))
        if i is None: print('manque',p,k); continue
        h,w=i.shape[:2]; i=i[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]; i=cv2.resize(i,(l,int(i.shape[0]*l/i.shape[1])),interpolation=cv2.INTER_AREA if i.shape[1]>l else cv2.INTER_CUBIC); cv2.putText(i,'%s %s'%(p,k),(6,18),cv2.FONT_HERSHEY_SIMPLEX,.5,(255,255,255),1,cv2.LINE_AA); T.append(i)
while len(T)%c: T.append(np.zeros_like(T[0]))
cv2.imwrite(S+out+'.jpg',np.vstack([np.hstack(T[k:k+c]) for k in range(0,len(T),c)]),[1,92])

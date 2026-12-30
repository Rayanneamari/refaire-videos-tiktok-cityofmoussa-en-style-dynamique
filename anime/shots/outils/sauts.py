"""sauts.py p1|p2 [plan…] : images FINALES suspectes (lecture seule) : illisibles, noires, ou très différentes de leurs deux voisines qui, elles, se ressemblent"""
import sys,os; os.environ['PARTIE']=sys.argv[1]; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import cv2,numpy as np
from montage import decoupage
cv2.setNumThreads(1); T,PL=decoupage(sys.argv[1]); O='/home/user/anime/out/'; n=0; S=[]
for p,a,b in PL:
    if sys.argv[2:] and p not in sys.argv[2:]: continue
    I=[]
    for k in range(round((b-a)*30)):
        f=O+'%s/%04d.jpg'%(p,k); im=cv2.imread(f,cv2.IMREAD_REDUCED_COLOR_8) if os.path.exists(f) else None
        if im is None:
            I.append(None)
            if os.path.exists(f): S.append((p,k,'illisible'))
            continue
        n+=1; I.append(cv2.GaussianBlur(im.astype(np.float32),(0,0),1.2))
        if im.mean()<4: S.append((p,k,'noire %.1f'%im.mean()))
    d=lambda x,y: float(np.abs(x-y).mean())
    for k in range(1,len(I)-1):
        x,y,z=I[k-1:k+2]
        if x is None or y is None or z is None: continue
        u,v,w=d(x,y),d(y,z),d(x,z); r=min(u,v)/(w+.6)
        if r>1.12 and min(u,v)>2.2: S.append((p,k,'saut x%.2f (%.1f %.1f / %.1f)'%(r,u,v,w)))
print(n,'images lues'); [print(*s) for s in S]

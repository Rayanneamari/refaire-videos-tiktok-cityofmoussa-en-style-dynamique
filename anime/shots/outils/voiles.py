"""voiles.py p1|p2 [plans] : cherche les images isolées voilées (une onde ou un ruban traverse la caméra le temps d'une image)"""
import cv2,numpy as np,sys,os
part=sys.argv[1]; seuls=sys.argv[2:]; os.environ['PARTIE']=part; sys.argv=['x']; sys.path[:0]=['/home/user/anime/shots','/home/user/anime/eng']
from montage import decoupage
T,PL=decoupage(part); O='/home/user/anime/out/'; tot=0; nb=0
for n,a,b in PL:
    if seuls and n not in seuls: continue
    F=sorted(f for f in os.listdir(O+n) if f.endswith('.jpg')) if os.path.isdir(O+n) else []; V=[]
    for f in F:
        im=cv2.imread(O+n+'/'+f,cv2.IMREAD_REDUCED_COLOR_8)
        if im is None: V.append((0,0,0)); continue
        g=im.astype(float); V.append((g.mean(),np.percentile(g.max(2),3),g.std()))
    V=np.array(V); tot+=len(V)
    for i in range(1,len(V)-1):
        lo=V[i,1]; v=max(V[i-1,1],V[i+1,1])
        if lo>v*1.9+12: nb+=1; print(n,F[i][:4],'noir %.0f contre %.0f'%(lo,v),'moyenne %.0f contre %.0f / %.0f'%(V[i,0],V[i-1,0],V[i+1,0]))
print(tot,'images lues,',nb,'suspectes')

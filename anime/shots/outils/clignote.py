"""clignote.py p3|p4 [plans] : images du BROUILLON (out/PLAN_essai) qui clignotent : une image isolée très différente de ses deux voisines qui, elles, se ressemblent ; ou un noir / un voile d'une seule image"""
import sys,os,glob; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import cv2,numpy as np
from montage import decoupage
cv2.setNumThreads(1); part=sys.argv[1]; seuls=sys.argv[2:]; T,PL=decoupage(part); O='/home/user/anime/out/'; tot=0; S=[]
for p,a,b in PL:
    if seuls and p not in seuls: continue
    F=sorted(glob.glob(O+p+'_essai/*.jpg')); K=[int(os.path.basename(f)[:4]) for f in F]; I=[]
    for f in F:
        im=cv2.imread(f); im=cv2.resize(im,(81,144),interpolation=cv2.INTER_AREA) if im is not None else np.zeros((144,81,3),np.uint8); I.append(cv2.GaussianBlur(im.astype(np.float32),(0,0),1.2))
    tot+=len(I); n=round((b-a)*30); pas=K[1]-K[0] if len(K)>1 else 0
    if pas!=1 or len(K)<n: print('   ',p,'%d images sur %d, pas %d'%(len(K),n,pas))
    d=lambda x,y: float(np.abs(x-y).mean())
    for i in range(1,len(I)-1):
        x,y,z=I[i-1:i+2]; u,v,w=d(x,y),d(y,z),d(x,z); r=min(u,v)/(w+.6); m=[float(q.mean()) for q in (x,y,z)]
        if r>1.25 and min(u,v)>4: S.append((r*min(u,v),p,K[i],'saut x%.2f (%.0f %.0f / %.0f)'%(r,u,v,w),'clarté %.0f %.0f %.0f'%tuple(m)))
        elif abs(m[1]-m[0])>14 and abs(m[1]-m[2])>14 and (m[1]-m[0])*(m[1]-m[2])>0 and abs(m[0]-m[2])<.5*min(abs(m[1]-m[0]),abs(m[1]-m[2])): S.append((min(abs(m[1]-m[0]),abs(m[1]-m[2])),p,K[i],'éclair','clarté %.0f %.0f %.0f'%tuple(m)))
print(tot,'images lues,',len(S),'à regarder'); [print(q[1],q[2],*q[3:]) for q in sorted(S,key=lambda q: (q[1],q[2]))]

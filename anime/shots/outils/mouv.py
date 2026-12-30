"""mouvement moyen de chaque plan du brouillon (flux optique, en % de la hauteur d'image par seconde) ; et la plus longue plage calme"""
import sys,os,glob,cv2,numpy as np
sys.path.insert(0,'/home/user/anime/shots'); sys.path.insert(0,'/home/user/anime/eng')
import montage as m
R='/home/user/anime/out/'
def ims(p):
    a=sorted(glob.glob(R+p+'_essai/*.jpg')); b=sorted(glob.glob(R+p+'/*.jpg')); return a if len(a)>=5 else b
def mesure(p):
    L=ims(p); K=[int(os.path.basename(f)[:4]) for f in L]; G=[cv2.resize(cv2.imread(f,0),(162,288)) for f in L]; F=[]
    for i in range(1,len(G)):
        d=(K[i]-K[i-1])/30.; f=cv2.calcOpticalFlowFarneback(G[i-1],G[i],None,.5,4,19,3,5,1.1,0); v=np.hypot(f[...,0],f[...,1]); F.append((K[i]/30.,float(np.percentile(v,75))/288*100/d))
    v=np.array([q[1] for q in F]); t=[q[0] for q in F]; cal=0.; mx=(0,0); deb=None
    for i,q in enumerate(v):
        if q<9.: deb=t[i-1] if (deb is None and i) else (0. if deb is None else deb); mx=max(mx,(t[i]-deb,deb))
        else: deb=None
    return float(np.median(v)),mx
if __name__=='__main__':
    X=[]
    for part in sys.argv[1:]:
        for n,_ in m.DECOUPES[part]:
            try: a,b=mesure(n); X.append((a,n,b))
            except Exception as e: print(n,repr(e)[:80])
    for a,n,b in sorted(X)[:40]: print('%s  médiane %5.1f %%/s   plage calme %.1f s à partir de %.1f'%(n,a,b[0],b[1]))

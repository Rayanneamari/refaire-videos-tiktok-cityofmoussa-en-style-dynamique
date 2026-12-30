"""eclairs.py PLAN… | VIDEO.mp4 : cherche les objets qui changent d'aspect pendant 1 à 4 images puis reviennent (jambes noires, visage qui saute…) ; image par image, par blocs, en tolérant le mouvement"""
import sys,glob,cv2,numpy as np
W,H,B=270,480,10; FORT=float(__import__('os').environ.get('FORT','140'))
def petit(i): return cv2.resize(i,(W,H),interpolation=cv2.INTER_AREA)
def lire(a):
    if a.endswith('.mp4'):
        c=cv2.VideoCapture(a); L=[]
        while True:
            ok,i=c.read()
            if not ok: break
            L.append(petit(i))
        return L
    return [petit(cv2.imread(f)) for f in sorted(glob.glob('/home/user/anime/out/%s/[0-9]*.jpg'%a))]
def blocs(i): return cv2.resize(cv2.cvtColor(i,cv2.COLOR_BGR2LAB).astype(np.float32),(W//B,H//B),interpolation=cv2.INTER_AREA)*np.array([1.,1.6,1.6],np.float32)
def dmin(a,b,r=2):
    """distance de chaque bloc de a au plus proche bloc voisin de b"""
    m=np.full(a.shape[:2],1e9,np.float32); p=np.pad(b,((r,r),(r,r),(0,0)),'edge')
    for y in range(-r,r+1):
        for x in range(-r,r+1): m=np.minimum(m,np.abs(a-p[r+y:r+y+a.shape[0],r+x:r+x+a.shape[1]]).max(2))
    return m
def analyse(nom,seuil=11.,mini=3):
    I=lire(nom); C=[blocs(i) for i in I]; n=len(C); R=[]
    for L in (1,2,3,4):
        for t in range(1,n-L):
            av,ap=C[t-1],C[t+L]
            if np.abs(av-ap).mean()>26: continue
            g=np.minimum(dmin(C[t],av),dmin(C[t+L-1],ap)); s=np.maximum(dmin(av,ap,1),dmin(ap,av,1)); k=(g>seuil)&(s<g*.45)&(np.maximum(av[:,:,0],ap[:,:,0])<205)
            for q in range(t,t+L): k&=np.minimum(dmin(C[q],av),dmin(C[q],ap))>seuil*.8
            if k.sum()>=mini:
                nb,lab,st,_=cv2.connectedComponentsWithStats(k.astype(np.uint8),connectivity=8); j=1+int(np.argmax(st[1:,4])); 
                if st[j,4]>=mini: x,y,w,h,a=st[j]; R.append((float((g*(lab==j)).sum()),t,L,int(a),tuple(float(round(z,2)) for z in (x*B/W,y*B/H,(x+w)*B/W,(y+h)*B/H)),float(g[lab==j].mean())))
    R.sort(reverse=True); vus=set(); out=[]
    for s,t,L,a,bb,m in R:
        if any(q in vus for q in range(t,t+L)): continue
        vus|=set(range(t-1,t+L+1)); out.append((t,L,a,bb,round(m,1)))
    return n,out
if __name__=='__main__':
    for a in sys.argv[1:]:
        n,o=analyse(a); print(a.split('/')[-1],n,'images :',' '.join('%d%s[%d blocs, force %.0f, zone %s]'%(t,'' if L==1 else '-%d'%(t+L-1),k,m,bb) for t,L,k,bb,m in o[:int(__import__("os").environ.get("NB","14"))] if k*m>=FORT) or 'rien',flush=True)

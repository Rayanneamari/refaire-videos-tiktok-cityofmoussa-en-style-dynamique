"""extrait_ep2.py [brouillon] : les plans déjà calculés de l'épisode 2 (ceux qui n'ont pas besoin des voix), montés avec le vrai son -> /home/user/retour_de_flamme/extrait_episode2.mp4
sans « brouillon », refuse de monter s'il manque une image finale"""
import sys,os,glob,subprocess; ESSAI='brouillon' in sys.argv; os.environ.setdefault('PARTIE','p4'); sys.argv=['x']; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import numpy as np,cv2
from montage import decoupage
from bande import maitre
O='/home/user/anime/out/'; A='/home/user/anime/audio/'; SR=48000; FPS=30; D={}
for p in ('p3','p4'): D.update({n:(p,a,b) for n,a,b in decoupage(p)[1]})
S={p:np.load(A+'pistes_%s.npy'%p) for p in ('p3','p4')}                       # musique, effets
# blocs : plans, musique (None = celle du plan ; sinon partie et instant de départ)
B=[(('n23','n24'),None),(('n26','n27','n28','n29'),None),(('o08','o11','o12','o19'),('p4','o07',.0)),(('o23','o24'),None),(('o29','o30','o31','o32','o33'),None),(('o40',),None)]
L=[]; N=0
for noms,_ in B: N+=sum(round((D[n][2]-D[n][1])*FPS) for n in noms)
y=np.zeros((int(N/FPS*SR)+SR,2)); f_=int(.03*SR); k=0
def bout(X,t,d,av=.03,ap=.05):
    """morceau de piste, un peu plus long de chaque côté, fondu aux deux bouts"""
    i=int(round((t-av)*SR)); m=int(round((d+av+ap)*SR)); x=np.zeros((m,2)); a=max(0,i); b=min(len(X),i+m); x[a-i:b-i]=X[a:b]; r=int(av*SR); q=int(ap*SR); x[:r]*=np.linspace(0,1,r)[:,None]; x[-q:]*=np.linspace(1,0,q)[:,None]; return x,r
for noms,mus in B:
    d0=sum(round((D[n][2]-D[n][1])*FPS) for n in noms)/FPS; t0=k/FPS
    if mus: x,r=bout(S[mus[0]][0],D[mus[1]][1]+mus[2],d0); i=int(t0*SR)-r; j=max(0,-i); y[i+j:i+len(x)]+=x[j:]
    # effets (et musique du plan) : un seul morceau tant que les plans se suivent dans l'épisode
    G=[[noms[0]]]
    for u,v in zip(noms,noms[1:]): G[-1].append(v) if D[u][0]==D[v][0] and abs(D[u][2]-D[v][1])<1e-3 else G.append([v])
    for g in G:
        p,a,b=D[g[0]][0],D[g[0]][1],D[g[-1]][2]; X=S[p][1]+(0 if mus else S[p][0]); x,r=bout(X,a,b-a,ap=.12); i=int(k/FPS*SR)-r; j=max(0,-i); y[i+j:i+len(x)]+=x[j:]
        for n in g: m=round((D[n][2]-D[n][1])*FPS); L+=[(n,q) for q in range(m)]; k+=m
T=N/FPS; y=y[:int(T*SR)]; q=int(.5*SR); y[-q:]*=np.linspace(1,0,q)[:,None]; tmp='/home/user/anime/brouillon/extrait.wav'; print('sonie %.1f LUFS, crête %.1f dBFS'%tuple(maitre(y,tmp,-14.,.70))[:2])
def im(n,q):
    p=O+'%s/%04d.jpg'%(n,q)
    if os.path.exists(p): return cv2.imread(p)
    if not ESSAI: raise SystemExit('image manquante : '+p)
    F=sorted(glob.glob(O+n+'_essai/*.jpg')); return cv2.imread(min(F,key=lambda f: abs(int(os.path.basename(f)[:4])-q)))
OUT='/home/user/anime/brouillon/extrait_essai.mp4' if ESSAI else '/home/user/retour_de_flamme/extrait_episode2.mp4'
if not ESSAI:
    M=[(n,q) for n,q in L if not os.path.exists(O+'%s/%04d.jpg'%(n,q))]
    if M: raise SystemExit('%d images manquantes, ex. %s'%(len(M),M[0]))
f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',tmp,'-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast' if ESSAI else 'slow','-crf','26' if ESSAI else '18','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','256k','-ar','48000','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
for j,(n,q) in enumerate(L):
    x=im(n,q); x=x if x.shape[1]==1080 else cv2.resize(x,(1080,1920),interpolation=cv2.INTER_CUBIC); e=max(0,(j-(N-9))/9.); x=x if e<=0 else np.clip(x*(1-e),0,255).astype(np.uint8); f.stdin.write(x.tobytes())
f.stdin.close(); print(f.wait(),OUT,N,'images %.1f s'%(N/FPS))

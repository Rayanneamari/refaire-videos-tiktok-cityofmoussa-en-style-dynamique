"""mouvement.py : mesure le mouvement (flot optique, % de la largeur par seconde) d'une vidéo de référence ou des aperçus d'un plan ; signale les passages immobiles
   mouvement.py ref FICHIER t0 t1   |   mouvement.py plans [PLAN...]"""
import sys,glob,os,cv2,numpy as np
W,H=144,256
def flot(a,b):
    f=cv2.calcOpticalFlowFarneback(a,b,None,.5,3,17,3,5,1.1,0); return np.hypot(f[...,0],f[...,1])/W
def serie(I,fps): return np.array([np.percentile(m,70)*fps*100 for m in (flot(x,y) for x,y in zip(I,I[1:]))])
if __name__=='__main__':
    if sys.argv[1]=='ref':
        c=cv2.VideoCapture(sys.argv[2]); fps=c.get(5); t0,t1=float(sys.argv[3]),float(sys.argv[4]); st=max(1,int(round(fps/15))); c.set(cv2.CAP_PROP_POS_MSEC,t0*1000); I=[]; k=0
        while c.get(cv2.CAP_PROP_POS_MSEC)<t1*1000:
            ok,f=c.read()
            if not ok: break
            if k%st==0: I.append(cv2.cvtColor(cv2.resize(f,(W,H),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY))
            k+=1
        v=serie(I,fps/st); print('réf %s : %d images, quantiles 10/25/50/75/90 :'%(os.path.basename(sys.argv[2])[:30],len(I)),np.round(np.percentile(v,[10,25,50,75,90]),1)); np.save('/home/user/anime/brouillon/mv_ref.npy',v)
        n=0; R=[]
        for x in v: n=n+1 if x<6 else 0; R.append(n)
        print('  part du temps sous 6 %%/s : %.0f %%, plus longue suite immobile : %.2f s'%(100*np.mean(v<6),max(R)/15))
    else:
        T=[]
        for p in (sys.argv[2:] or sorted(os.path.basename(d)[:-6] for d in glob.glob('/home/user/anime/out/s??_essai'))):
            F=sorted(glob.glob('/home/user/anime/out/%s_essai/*.jpg'%p)); N=[int(os.path.basename(f)[:4]) for f in F]
            if len(F)<4 or N[1]-N[0]>2: continue
            v=serie([cv2.cvtColor(cv2.resize(cv2.imread(f),(W,H),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for f in F],15); T.append(v); n=0; best=(0,0)
            for k,x in enumerate(v):
                n=n+1 if x<6 else 0; best=max(best,(n,k))
            print('%s  médiane %5.1f  sous 6 : %3.0f %%   plus long calme %.2f s%s'%(p,np.median(v),100*np.mean(v<6),best[0]/15,'  <<< images %d à %d'%(N[best[1]-best[0]+1],N[best[1]+1]) if best[0]>=8 else ''))
        v=np.concatenate(T); print('épisode : quantiles 10/25/50/75/90 :',np.round(np.percentile(v,[10,25,50,75,90]),1),' sous 6 : %.0f %%'%(100*np.mean(v<6)))

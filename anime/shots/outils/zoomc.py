"""zoomc.py SORTIE PLAN:k1,k2,…:u,v,r … : recadre les images d'un plan (calcul final s'il existe, sinon brouillon) autour d'un point de l'écran (u, v entre 0 et 1, r = demi-largeur) ; une ligne par plan"""
import sys,cv2,numpy as np,os,glob
S='/home/user/anime/brouillon/'; R=[]
for a in sys.argv[2:]:
    p,ks,c=a.split(':'); u,v,r=map(float,c.split(',')); I=[]
    D='/home/user/anime/out/%s/'%p if os.path.isdir('/home/user/anime/out/%s'%p) and glob.glob('/home/user/anime/out/%s/*.jpg'%p) else '/home/user/anime/out/%s_essai/'%p
    F={int(os.path.basename(f)[:4]):f for f in glob.glob(D+'[0-9]*.jpg')}
    for k in map(int,ks.split(',')):
        q=min(F,key=lambda b:abs(b-k)); im=cv2.imread(F[q]); h,w=im.shape[:2]; b=int(r*w); cx,cy=int(u*w),int(v*h); im=cv2.copyMakeBorder(im,b,b,b,b,cv2.BORDER_CONSTANT); z=im[cy:cy+2*b,cx:cx+2*b]; z=cv2.resize(z,(300,300),interpolation=cv2.INTER_CUBIC if 2*b<300 else cv2.INTER_AREA)
        cv2.putText(z,'%s %d'%(p,q),(4,16),0,.5,(255,255,255),1,cv2.LINE_AA); I.append(z)
    R.append(np.hstack(I))
W=max(r.shape[1] for r in R); cv2.imwrite(S+sys.argv[1]+'.jpg',np.vstack([cv2.copyMakeBorder(r,0,4,0,W-r.shape[1],cv2.BORDER_CONSTANT) for r in R]),[1,92])

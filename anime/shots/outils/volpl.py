"""volpl.py SORTIE largeur colonnes PLAN… : planche des images d'essai en qualité finale (voir avantvol.sh)"""
import sys,glob,os,cv2,numpy as np
S='/home/user/anime/brouillon/'; o,w,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); I=[]
for p in sys.argv[4:]:
    for f in sorted(glob.glob(S+'fin_%s_720%s/*.jpg'%(p,os.environ.get('SUF','')))):
        i=cv2.imread(f); i=cv2.resize(i,(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(i,'%s %d'%(p,int(os.path.basename(f)[:4])),(6,18),0,.55,(255,255,255),2,cv2.LINE_AA); I.append(i)
while len(I)%c: I.append(np.zeros_like(I[0]))
cv2.imwrite(S+o+'.jpg',np.concatenate([np.concatenate(I[k:k+c],1) for k in range(0,len(I),c)]),[1,90]); print(len(I))

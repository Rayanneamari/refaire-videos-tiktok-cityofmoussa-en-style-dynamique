"""pb.py SORTIE largeur colonnes PLAN[:pas] … : planche des images du brouillon (out/PLAN_essai), plusieurs plans à la suite -> scratchpad/SORTIE.jpg"""
import sys,os,glob,cv2,numpy as np
S='/home/user/anime/brouillon/'; O='/home/user/anime/out/'; w=int(sys.argv[2]); c=int(sys.argv[3]); I=[]
for a in sys.argv[4:]:
    p,s=(a.split(':')+['1'])[:2]; F=sorted(glob.glob(O+p+'_essai/*.jpg'))[::int(s)]
    for f in F:
        im=cv2.resize(cv2.imread(f),(w,w*16//9),interpolation=cv2.INTER_AREA); t='%s %d'%(p,int(os.path.basename(f)[:4]))
        cv2.putText(im,t,(4,13),0,.38,(0,0,0),3,cv2.LINE_AA); cv2.putText(im,t,(4,13),0,.38,(255,255,255),1,cv2.LINE_AA); I.append(im)
if not I: raise SystemExit('rien')
while len(I)%c: I.append(np.zeros_like(I[0]))
cv2.imwrite(S+sys.argv[1]+'.jpg',np.vstack([np.hstack(I[k:k+c]) for k in range(0,len(I),c)]),[1,89]); print(len(I),'images')

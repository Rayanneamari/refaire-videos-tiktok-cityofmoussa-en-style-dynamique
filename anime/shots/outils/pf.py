"""pf.py SORTIE largeur plan:k1,k2,... [plan:...] : planche d'images FINALES (lecture seule)"""
import sys,cv2,numpy as np
O='/home/user/anime/out/'; w=int(sys.argv[2]); R=[]
for a in sys.argv[3:]:
    p,ks=a.split(':'); I=[]
    for k in ks.split(','):
        im=cv2.imread(O+'%s/%04d.jpg'%(p,int(k)))
        if im is None: im=np.zeros((1920,1080,3),np.uint8)
        im=cv2.resize(im,(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(im,p+' '+k,(5,16),0,.45,(255,255,255),1,cv2.LINE_AA); I.append(im)
    R.append(np.concatenate(I,1))
W=max(r.shape[1] for r in R); cv2.imwrite('/home/user/anime/brouillon/%s.jpg'%sys.argv[1],np.concatenate([cv2.copyMakeBorder(r,0,6,0,W-r.shape[1],cv2.BORDER_CONSTANT) for r in R],0),[1,92])

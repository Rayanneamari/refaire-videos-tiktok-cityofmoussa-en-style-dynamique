"""essai_ici.py PLAN i,j,k [largeur] : quelques images d'essai dans un dossier à part (ne touche pas aux aperçus en cours)"""
import sys,importlib,cv2,numpy as np,os,glob; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
from montage import Ctx
nom=sys.argv[1]; fr=[int(x) for x in sys.argv[2].split(',')]; fn=next(getattr(m,nom) for m in map(importlib.import_module,('acte1','acte2','acte3')) if hasattr(m,nom)); P=fn(Ctx(nom)); P.nom=nom+'_ici'; P.rendu('essai',[i for i in fr if i<P.n])
F=sorted(glob.glob('/home/user/anime/out/%s_ici_essai/*.jpg'%nom)); w=int(sys.argv[3]) if len(sys.argv)>3 else 230; I=[]
for f in F: i=cv2.imread(f); i=cv2.resize(i,(w,int(i.shape[0]*w/i.shape[1])),interpolation=cv2.INTER_AREA); I.append(cv2.putText(i,os.path.basename(f)[1:4],(4,16),0,.5,(255,255,255),1,cv2.LINE_AA))
n=max(1,min(len(I),1900//w)); I+=[np.zeros_like(I[0])]*(-len(I)%n); cv2.imwrite('/home/user/anime/tests/i_%s.jpg'%nom,np.concatenate([np.concatenate(I[k:k+n],1) for k in range(0,len(I),n)]),[1,88])

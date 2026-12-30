"""drun.py PLAN essai [pas] [a] [b] | ici i,j,k [largeur] | haut i,j [spp] | final [images] : plans du duel"""
import sys,time,os,glob; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import cv2,numpy as np
from duel import *
import duel
def planche_(d,s,w=172,n=14):
    F=sorted(glob.glob(d+'/*.jpg')); I=[]
    for f in F: i=cv2.imread(f); I.append(cv2.putText(cv2.resize(i,(w,int(i.shape[0]*w/i.shape[1])),interpolation=cv2.INTER_AREA),os.path.basename(f)[1:4],(3,13),0,.42,(255,255,255),1,cv2.LINE_AA))
    if not I: return
    n=min(n,len(I)); I+=[np.zeros_like(I[0])]*(-len(I)%n); cv2.imwrite(s,np.concatenate([np.concatenate(I[k:k+n],1) for k in range(0,len(I),n)]),[1,88])
nom,m=sys.argv[1:3]; t0=time.time(); P=getattr(duel,nom)(XD(nom)); print('%s : scène %.1f s, %d images'%(nom,time.time()-t0,P.n),flush=True); A=sys.argv[3:]
if m=='essai': st=int(A[0]) if A else 2; a=int(A[1]) if len(A)>1 else 0; b=int(A[2]) if len(A)>2 else P.n; P.rendu('essai',range(a,min(b,P.n),st)); planche_(P.out('_essai'),'/home/user/anime/tests/m_%s.jpg'%nom)
elif m=='ici': P.nom=nom+'_ici'; P.rendu('essai',[int(x) for x in A[0].split(',') if int(x)<P.n]); planche_(P.out('_essai'),'/home/user/anime/tests/i_%s.jpg'%nom,int(A[1]) if len(A)>1 else 324)
elif m=='haut':
    P.nom=nom+'_haut'; P.spp=int(A[1]) if len(A)>1 else 6; [os.remove(q) for q in glob.glob(P.out()+'/*.jpg')]; P.rendu('final',[int(x) for x in A[0].split(',')])
else:
    HD=('f1','f3','g2','h1','h2')                                                     # gros plans : calcul en pleine définition
    if nom in HD: P.W,P.H,P.spp=1080,1920,3
    P.rendu('final',[int(x) for x in A[0].split(',')] if A else None)

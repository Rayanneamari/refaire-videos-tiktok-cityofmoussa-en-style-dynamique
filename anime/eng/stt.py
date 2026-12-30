"""Sous-titres : Poppins SemiBold blanc, ombre douce, 2 à 4 mots, jamais sur un visage."""
import re,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FT='/home/user/anime/fonts/Poppins-SemiBold.ttf'
PET={'le','la','les','un','une','de','des','du','et','à','a','que','qui','se','sa','son','ma','mon','pas','y','en','au','elle','il','on','ce','dans','pour','avec','est',"d'un","d'une",'cette','ces','ses','comme','si','je','tu',"t'as",'ta','ton','chez','même','par','sur','ai',"j'ai"}
def groupes(mots,mx=26):
    """coupe une phrase en petits blocs lisibles : ponctuation d'abord, puis le meilleur découpage ; [(texte, début, fin)]"""
    C=[]; cur=[]
    for m,a,b in mots:
        cur.append((m,a,b))
        if m[-1:] in '.!?…:,;' and not (m[-1:]==',' and len(cur)<2 and len(mots)>2 and False): C.append(cur); cur=[]
    if cur: C.append(cur)
    out=[]
    for c in C:
        n=len(c); best=[(0.,0)]+[(1e9,0)]*n
        for e in range(1,n+1):
            for d in range(e):
                t=' '.join(x for x,_,_ in c[d:e]); L=len(t); k=(L-15)**2/45.+(200 if L>mx else 0)+(7 if e<n and c[e-1][0].lower() in PET else 0)+(60 if e<n and c[e-1][0].lower()=='deux' and c[e][0].lower().startswith('fois') else 0)+(5 if e-d==1 and n>1 else 0)
                if best[d][0]+k<best[e][0]: best[e]=(best[d][0]+k,d)
        e=n; q=[]
        while e>0: d=best[e][1]; q.append((' '.join(x for x,_,_ in c[d:e]),c[d][1],c[e-1][2])); e=d
        out+=q[::-1]
    return out
def lignes(t,mx=17):
    w=t.split()
    if len(t)<=mx or len(w)<2: return [t]
    b=min(range(1,len(w)),key=lambda k: abs(len(' '.join(w[:k]))-len(' '.join(w[k:])))+(5 if w[k-1].lower() in PET else 0)); return [' '.join(w[:b]),' '.join(w[b:])]
_c={}
def image(t,W=1080,taille=74,coul=(255,255,255)):
    """bloc de texte (RGBA float prémultiplié) + hauteur"""
    k=(t,W,taille,coul)
    if k in _c: return _c[k]
    L=lignes(t.replace(' …','…').replace(' !',' !').replace(' ?',' ?')); f=ImageFont.truetype(FT,taille)
    while max(f.getlength(l) for l in L)>W*.80: taille-=3; f=ImageFont.truetype(FT,taille)
    h=int(taille*1.22); H=h*len(L)+90; a=Image.new('L',(W,H),0); s=Image.new('L',(W,H),0); da,ds=ImageDraw.Draw(a),ImageDraw.Draw(s)
    for i,l in enumerate(L): x=W/2-f.getlength(l)/2; y=36+i*h; da.text((x,y),l,font=f,fill=255); ds.text((x,y+3),l,font=f,fill=255,stroke_width=7,stroke_fill=255)
    A=np.asarray(a,np.float32)/255; S1=np.asarray(s.filter(ImageFilter.GaussianBlur(3)),np.float32)/255; S2=np.asarray(s.filter(ImageFilter.GaussianBlur(16)),np.float32)/255; sh=np.clip(.80*S1+.45*S2,0,.88); al=A+(1-A)*sh; rgb=A[...,None]*np.array(coul[::-1],np.float32); _c[k]=(rgb,al); return _c[k]
def pose_txt(im,t,y,p=1.,al=1.,**k):
    """colle le bloc centré à la hauteur y (0..1) ; p = petite arrivée (0..1)"""
    rgb,a=image(t,im.shape[1],**k); h,w=a.shape
    if p<1:
        s=.86+.14*p; M=np.float32([[s,0,w/2*(1-s)],[0,s,h/2*(1-s)]]); rgb=cv2.warpAffine(rgb,M,(w,h)); a=cv2.warpAffine(a,M,(w,h)); al=al*min(1,.35+p)
    y0=int(im.shape[0]*y-h/2); y0=max(0,min(im.shape[0]-h,y0)); q=im[y0:y0+h].astype(np.float32); im[y0:y0+h]=np.clip(q*(1-(a*al)[...,None])+rgb*al,0,255).astype(np.uint8); return im

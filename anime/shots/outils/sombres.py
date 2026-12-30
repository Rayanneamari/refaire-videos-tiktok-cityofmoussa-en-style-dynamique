"""sombres.py SORTIE [nb] : les visages les plus sombres dans les images d'essai à la qualité finale (repère les visages mal éclairés avant le long calcul)"""
import sys,glob,json,os,re,cv2,numpy as np
S='/home/user/anime/brouillon/'; V='/home/user/anime/out/visages/'; nb=int(sys.argv[2]) if len(sys.argv)>2 else 40; L=[]
for f in glob.glob(S+'fin_*_720*/*.jpg'):
    m=re.search(r'fin_([no]\d+)_720(_\w+)?/(\d+)\.jpg',f)
    if not m or not os.path.exists(V+m[1]+'.json'): continue
    if m[2] is None and glob.glob(S+'fin_%s_720_c1/%s.jpg'%(m[1],m[3])): continue
    d=json.load(open(V+m[1]+'.json')); k=int(m[3])
    if not d: continue
    q=min((int(a) for a in d),key=lambda a: abs(a-k))
    if abs(q-k)>2: continue
    im=cv2.imread(f); h,w=im.shape[:2]
    for x0,y0,x1,y1 in d[str(q)]:
        if x1-x0<.10 or x1<.05 or x0>.95 or y1<.05 or y0>.95: continue
        a,b,c,e=[int(v) for v in (max(0,x0)*w,max(0,y0)*h,min(1,x1)*w,min(1,y1)*h)]
        if c-a<40 or e-b<40: continue
        cr=im[b:e,a:c]; z=cr[int(.25*len(cr)):int(.8*len(cr)),int(.2*cr.shape[1]):int(.8*cr.shape[1])]; y=(z@np.array([.114,.587,.299])).ravel(); L.append((float(np.percentile(y,60)),m[1],k,cv2.resize(cr,(170,150),interpolation=cv2.INTER_AREA)))
L.sort(key=lambda q: q[0]); print(len(L),'visages'); T=[]
for v,p,k,c in L[:nb]: cv2.putText(c,'%s %d  %.0f'%(p,k,v),(4,14),cv2.FONT_HERSHEY_SIMPLEX,.45,(255,255,255),1,cv2.LINE_AA); T.append(c)
while len(T)%10: T.append(np.zeros((150,170,3),np.uint8))
cv2.imwrite(S+sys.argv[1]+'.jpg',np.vstack([np.hstack(T[i:i+10]) for i in range(0,len(T),10)]),[1,92])

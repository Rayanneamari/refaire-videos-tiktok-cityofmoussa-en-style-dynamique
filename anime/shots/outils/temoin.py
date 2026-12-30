"""temoin.py PLAN [a b] : contrôle des images FINALES (exr) contre un petit rendu repris de zéro à chaque image ; signale les objets abîmés (noirs, mal éclairés, manquants). Résultat ajouté à out/final/temoin.log ; cartes des écarts : scratchpad/tem_PLAN.npz"""
import sys,os; os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']; pl=sys.argv[1]; a=int(sys.argv[2]) if len(sys.argv)>2 else 0; b=int(sys.argv[3]) if len(sys.argv)>3 else 9999; sys.argv=['x',pl,'rien']
import numpy as np, bpy, run, bl, cv2, time, shutil
X=run.contexte(pl); P=run.fn(X); sc=bpy.context.scene; r=sc.render; W,H,B=216,384,8; D='/home/user/anime/out/%s_ctl'%pl; os.makedirs(D,exist_ok=True); F=[f for f in range(a,min(b,P.n)) if os.path.exists('/home/user/anime/out/%s/%04d.exr'%(pl,f))]
bl.setup(W,H,2,blur=P.blur,persist=False); sc.cycles.transparent_max_bounces=getattr(P,'transp',16)
for c,fn in P.faces: c.face_seq(fn,F,D,256)
import post
def lin(p,w=W,h=H): i=post.read(p); return cv2.resize(np.nan_to_num(i[:,:,:3].astype(np.float32),posinf=50),(w,h),interpolation=cv2.INTER_AREA)
def ton(i): i=np.clip(i,0,None); return np.sqrt(i/(1+i))*255
def bmoy(i): return cv2.resize(ton(cv2.resize(i,(W//2,H//2),interpolation=cv2.INTER_AREA)),(W//B,H//B),interpolation=cv2.INTER_AREA)
def dmin(x,y,q=1):
    m=np.full(x.shape[:2],1e9,np.float32); p=np.pad(y,((q,q),(q,q),(0,0)),'edge')
    for v in range(2*q+1):
        for u in range(2*q+1): m=np.minimum(m,np.abs(x-p[v:v+x.shape[0],u:u+x.shape[1]]).max(2))
    return m
t0=time.time(); G={}
for f in F:
    sc.frame_set(f+1); r.filepath=D+'/t.exr'; bpy.ops.render.render(write_still=True); A=bmoy(lin('/home/user/anime/out/%s/%04d.exr'%(pl,f))); T=bmoy(lin(D+'/t.exr')); G[f]=np.minimum(dmin(A,T),dmin(T,A))
np.savez_compressed('/home/user/anime/brouillon/tem_%s.npz'%pl,f=np.array(F),g=np.array([G[f] for f in F],np.float32)); shutil.rmtree(D); bad=[]
for f in F:
    k=(G[f]>14).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(k,connectivity=8)
    if n>1:
        j=1+int(np.argmax(s[1:,4])); x,y,w,h,m=s[j]
        if m>=4: bad.append('%d[%d blocs, écart %.0f, zone (%.2f, %.2f, %.2f, %.2f)]'%(f,m,G[f][l==j].mean(),x*B/W,y*B/H,(x+w)*B/W,(y+h)*B/H))
open('/home/user/anime/out/final/temoin.log','a').write('%s %d images, %.2f s/image : %s\n'%(pl,len(F),(time.time()-t0)/max(1,len(F)),' '.join(bad) or 'rien'))

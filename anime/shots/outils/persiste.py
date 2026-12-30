"""persiste.py PLAN a b [fix] : compare, en tout petit et à graine fixe, le calcul « données gardées » (celui du final) et un calcul repris de zéro à chaque image ; dit quelles images sont abîmées et où"""
import sys,os; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']; pl=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3]); fix='fix' in sys.argv; sys.argv=['x',pl,'rien']
import numpy as np, bpy, run, bl, cv2, time, tempfile
X=run.contexte(pl); P=run.fn(X); sc=bpy.context.scene; r=sc.render; b=min(b,P.n); W,H=int(os.environ.get('LW','180')),int(os.environ.get('LH','320'))
if fix: import eng_fix; eng_fix.fremit()
bl.setup(W,H,1,True,True); sc.cycles.use_denoising=bool(int(os.environ.get('DN','0'))); sc.cycles.seed=7; sc.cycles.use_animated_seed=False; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_depth='16'; D=tempfile.mkdtemp()
def rend(f):
    sc.frame_set(f+1); r.filepath=D+'/i.exr'; bpy.ops.render.render(write_still=True); os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
    q=bpy.data.images.load(D+'/i.exr',check_existing=False); v=np.empty(W*H*4,np.float32); q.pixels.foreach_get(v); bpy.data.images.remove(q); return v.reshape(H,W,4)[::-1,:,:3].copy()
t0=time.time(); r.use_persistent_data=True; A={f:rend(f) for f in range(a,b)}; t1=time.time(); r.use_persistent_data=False; B={f:rend(f) for f in range(a,b)}; t2=time.time(); bad=[]
for f in range(a,b):
    d=np.abs(A[f]/(1+A[f])-B[f]/(1+B[f])).max(2); m=(d>.02).mean(); 
    if m>.0004: ys,xs=np.nonzero(d>.02); bad.append((f,float(round(100*m,2)),tuple(float(round(z,2)) for z in (xs.min()/W,ys.min()/H,xs.max()/W,ys.max()/H))))
print('%s images %d-%d : gardé %.2f s/image, repris %.2f s/image ; abîmées :'%(pl,a,b-1,(t1-t0)/(b-a),(t2-t1)/(b-a)),bad or 'aucune',flush=True)

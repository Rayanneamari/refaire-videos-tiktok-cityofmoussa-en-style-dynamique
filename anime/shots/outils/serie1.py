"""serie1.py PLAN [nb d'images | images a,b,c] : construit la scène UNE fois, calcule des aperçus répartis sur tout le plan, écrit serie/PLAN.jpg (planche) et serie/PLAN.txt (durées, erreurs)"""
import sys,os,time,traceback; nom=sys.argv[1]; arg=sys.argv[2] if len(sys.argv)>2 else '10'; S='/home/user/anime/brouillon/serie/'; os.makedirs(S,exist_ok=True); sys.argv=['run.py',nom,'rien']; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
T=open(S+nom+'.txt','w'); t0=time.time()
try:
    import run,cv2,numpy as np
    P=run.fn(run.contexte(nom)); T.write('%s scène %.0f s, %d images\n'%(nom,time.time()-t0,P.n)); T.flush()
    ks=[int(x) for x in arg.split(',')] if ',' in arg else sorted({min(P.n-1,int(round((i+.35)*P.n/int(arg)))) for i in range(int(arg))}); D=S+nom; os.makedirs(D,exist_ok=True); [os.remove(D+'/'+f) for f in os.listdir(D) if os.path.isfile(D+'/'+f)]; P.out=lambda x='',D=D: D; P.rendu('essai',ks); I=[]
    for k in ks:
        a=cv2.imread('%s/%04d.jpg'%(D,k)); a=cv2.resize(a,(288,512),interpolation=cv2.INTER_AREA); cv2.putText(a,'%s %d'%(nom,k),(5,16),0,.45,(0,0,0),3,cv2.LINE_AA); cv2.putText(a,'%s %d'%(nom,k),(5,16),0,.45,(255,255,255),1,cv2.LINE_AA); I.append(a)
    c=7 if len(I)>5 else len(I)
    while len(I)%c: I.append(np.zeros_like(I[0]))
    cv2.imwrite(S+nom+'.jpg',np.concatenate([np.concatenate(I[k:k+c],1) for k in range(0,len(I),c)],0),[1,90]); T.write('fait %.0f s\n'%(time.time()-t0)); T.flush()
    if os.environ.get('CTL','1')=='1':
        import io,contextlib,controle as K; b=io.StringIO()
        with contextlib.redirect_stdout(b): K.controle(nom,2,P)
        T.write(b.getvalue()+'contrôle fait %.0f s\n'%(time.time()-t0))
except BaseException as e:
    T.write('ERREUR '+repr(e)[:400]+'\n'+'\n'.join('   '+l.strip()[:260] for l in traceback.format_exc().splitlines() if '/home/user/anime' in l)[-1200:]+'\n')
T.close(); os._exit(0)

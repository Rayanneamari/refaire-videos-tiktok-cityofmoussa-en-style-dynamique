"""run.py PLAN essai [pas] [a] [b]  |  run.py PLAN final [images]"""
import sys,importlib; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
from montage import Ctx
nom=sys.argv[1]; mode=sys.argv[2]; fn=None
def contexte(nom):
    from montage import DECOUPES
    from essai2 import XE,E2
    if nom=='n14' or (nom in dict(E2) and not __import__('os').path.exists('/home/user/anime/audio/timeline_p3.json') and not __import__('os').environ.get('BROUILLON')): return XE(nom)      # scène d'essai, tant que les voix de l'épisode 2 ne sont pas là
    if any(nom in dict(D) for D in DECOUPES.values()): return Ctx(nom)
    return XE(nom)
NOUV=nom[0] in 'no' and nom[1:3].isdigit()
for m in (('acte4','acte5','acte6','combat3','combat4','acte7','combat5','acte8','combat6','acte9') if NOUV else ('combat2',) if nom in ('s30','m1','m2','m3','m4','m5') else ('nuit2',) if nom in ['s%d'%k for k in range(31,45)] else ('combat1','nuit1','acte1','acte2','acte3')):
    try: mod=importlib.import_module(m)
    except ModuleNotFoundError as e:
        if e.name!=m: raise
        continue
    fn=getattr(mod,nom,None)
    if fn: break
if __name__=='__main__':
    import time; t0=time.time(); X=contexte(nom); P=fn(X); print('%s scène %.1f s, %d images'%(nom,time.time()-t0,P.n),flush=True)
    if mode=='essai': st=int(sys.argv[3]) if len(sys.argv)>3 else 6; a=int(sys.argv[4]) if len(sys.argv)>4 else 0; b=int(sys.argv[5]) if len(sys.argv)>5 else P.n; P.rendu('essai',range(a,min(b,P.n),st))
    if mode=='essai' and __import__('os').environ.get('BROUILLON'):                                    # place des visages (sous-titres) et contrôle des bras, sur la même scène
        try: from controle import controle; t1=time.time(); controle(nom,2,P); print('contrôle %.0f s'%(time.time()-t1),flush=True)
        except Exception as e: print('contrôle impossible :',repr(e),flush=True)
    if mode=='essai': pass
    elif mode=='vue': k=int(sys.argv[3]) if len(sys.argv)>3 else 7; P.rendu('essai',sorted({min(P.n-1,int(round((i+.5)*P.n/k))) for i in range(k)}) if ',' not in (sys.argv[3] if len(sys.argv)>3 else '') else None)
    else:
        import fcntl; V=open('/home/user/anime/out/final/verrou','a'); fcntl.flock(V,fcntl.LOCK_EX)          # un seul calcul à la fois (quatre cœurs pour lui : 15 à 35 % plus rapide), pendant que l'autre file construit le plan suivant
        P.rendu('final',[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None)

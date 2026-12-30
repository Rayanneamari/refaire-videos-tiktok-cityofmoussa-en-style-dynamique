"""sections.py 3|4 [noms] : lance chaque section de la bande son l'une après l'autre (un seul processus) et note erreurs et durées"""
import sys,traceback,time; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']; k_=sys.argv[1]; noms=set(sys.argv[2:])
import importlib; m=importlib.import_module('bande'+k_); import bande,numpy as np
for k,f in enumerate(bande.SECTIONS):
    if noms and f.__name__ not in noms: continue
    t=time.time()
    try: n,d,L=bande._un(k); print('BON %-12s %.0f s  début %.2f  durée %.2f  max musique %.2f  effets %.2f'%(n,d,L[0][0],len(L[0][1])/48000,max(np.abs(x[1]).max() for x in L),max(np.abs(x[2]).max() for x in L)),flush=True)
    except Exception as e: print('ERREUR',f.__name__,repr(e)[:300],flush=True); print('\n'.join(l.strip()[:240] for l in traceback.format_exc().splitlines() if 'bande' in l or 'son.py' in l or 'bruits' in l)[-700:],flush=True)

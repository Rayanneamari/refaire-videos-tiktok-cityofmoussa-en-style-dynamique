"""construit.py PLAN… : construit chaque scène sans calculer d'image (un processus par plan) et note les erreurs"""
import sys,subprocess,time
PY='/home/user/bvenv/bin/python'; COD="import sys; n=sys.argv[1]; sys.argv=['run.py',n,'essai']; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']; import run; X=run.contexte(n); P=run.fn(X); print('BON',n,P.n,'images',len(__import__('bpy').data.objects),'objets')"
for nom in sys.argv[1:]:
    t=time.time()
    try: r=subprocess.run([PY,'-c',COD,nom],capture_output=True,text=True,timeout=900,cwd='/home/user/anime/shots'); o=(r.stdout+r.stderr).strip().splitlines(); ok=[l for l in o if l.startswith('BON')]
    except subprocess.TimeoutExpired: o,ok=['trop long'],[]
    if ok: print('%s  %.0f s'%(ok[0],time.time()-t),flush=True)
    else: print('ERREUR',nom,'%.0f s'%(time.time()-t),flush=True); print('\n'.join('    '+l[:260] for l in o if 'CUEW' not in l and ('File "/home/user/anime' in l or 'Error' in l or 'INCONNU' in l) )[-1500:],flush=True)

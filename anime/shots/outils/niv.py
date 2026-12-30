"""niv.py 3|4 section… : niveau (dB) de la musique et des bruitages, plan par plan, pour chaque section demandée"""
import sys,math; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']; k_=sys.argv[1]; noms=sys.argv[2:]
import importlib; m=importlib.import_module('bande'+k_); import bande,numpy as np; SR=bande.SR; db=lambda x: 20*math.log10(np.sqrt((x**2).mean())+1e-6)
for k,f in enumerate(bande.SECTIONS):
    if noms and f.__name__ not in noms: continue
    n,d,L=bande._un(k); N=int(bande.TOT*SR)+SR; M=np.zeros((N,2)); E=np.zeros((N,2))
    for a,x,y in L: i=int(a*SR); q=min(len(x),N-i); M[i:i+q]+=x[:q]; E[i:i+q]+=y[:q]
    print(n,' '.join('%s m%.0f e%.0f |'%(p,db(M[int(a*SR):int(b*SR)]),db(E[int(a*SR):int(b*SR)])) for p,a,b in bande.PL if b>L[0][0] and a<L[0][0]+len(L[0][1])/SR-.8),flush=True)

"""teleport_tri.py [PLAN…] : résultats de teleport.sh sans les échanges de poses (un objet s'efface, un autre surgit au même endroit) ni les braises"""
import sys,re,glob,os
D='/home/user/anime/brouillon/teleport/'; F=[D+p+'.txt' for p in sys.argv[1:]] or sorted(glob.glob(D+'*.txt')); nb=0
for f in F:
    L=open(f,errors='replace').read().splitlines()
    if not L or not L[0].startswith('VU'): print('ÉCHEC',os.path.basename(f),L[:2]); continue
    nb+=1; Q=[]
    for l in L[1:]:
        m=re.match(r'\s+(\S+) (\d+) (SAUT|SURGIT|S EFFACE|MAILLAGE|CAMÉRA) (\S+) ?(.*)',l)
        if not m: continue
        p,k,t,o,r=m.groups(); e=re.search(r'écran (-?[\d.]+) (-?[\d.]+) z ([\d.]+) taille ([\d.]+)',r); Q.append(dict(k=int(k),t=t,o=o,r=r,e=tuple(map(float,e.groups())) if e else None,ok=True))
    P=[q for q in Q if q['t'] in ('SURGIT','S EFFACE')]
    for q in P:
        for s in P:
            if s['t']!=q['t'] and abs(s['k']-q['k'])<=1 and s['o']!=q['o'] and abs(s['e'][0]-q['e'][0])<.6*q['e'][3]+.16 and abs(s['e'][1]-q['e'][1])<.6*q['e'][3]+.16: q['ok']=False
    for q in Q:
        if q['t']=='MAILLAGE' and re.match(r'(brais|etinc|pous|pouss|bouff|feuil)',q['o']): q['ok']=False
    R=[q for q in Q if q['ok']]; G={}
    for q in R: G.setdefault((q['k'],q['t']),[]).append(q)
    if R: print(L[0][3:].split(' images')[0])
    for (k,t),g in sorted(G.items()): print('    %3d %-8s %s%s'%(k,t,' | '.join('%s %s'%(q['o'],q['r'].strip()) for q in g[:3]),'  … %d autres'%(len(g)-3) if len(g)>3 else ''))
print(nb,'plans lus')

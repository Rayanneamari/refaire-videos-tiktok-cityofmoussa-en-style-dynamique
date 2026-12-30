"""corps.py PLAN [pas] : construit la scène sans la calculer et cherche les corps qui s'enfoncent les uns dans les autres (main dans une tête, deux personnages mêlés, tête dans un mur).
Pour chaque morceau de personnage à l'écran, 24 points de sa surface ; part de ces points à l'intérieur d'un autre volume fermé."""
import sys,os; nom=sys.argv[1]; pas=int(sys.argv[2]) if len(sys.argv)>2 else 4; sys.argv=['run.py',nom,'essai']; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots','/home/user/anime/shots/outils']
src=open('/home/user/anime/shots/outils/dedans.py').read(); a=src.index('import numpy as np, bl'); b=src.index('def bougie(o)'); exec(src[a:b],globals())      # mêmes outils : scène, matrices, visibilité
c0=src.index('MATS={}'); c1=src.index("DIR=(("); exec(src[c0:c1],globals())
MORC=('head','torso','armL','armR','foreL','foreR','handL','handR','legL','legR','shinL','shinR','footL','footR'); DIR=((.13,.21,.97),(-.52,.77,-.36)); rg=np.random.default_rng(1)
Q,G=[],[]
for o in O:
    if o.type!='MESH' or o.data is None or len(o.data.vertices)<8: continue
    bb=np.array([list(c) for c in o.bound_box]); r=float(np.linalg.norm(bb.max(0)-bb.min(0))/2); c=bb.mean(0); p,_,j=o.name.rpartition('_'); per=p if j in MORC else None
    if per: V=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); Q.append((o,per,j,V[rg.choice(len(V),24)]*.94+V.mean(0)*.06,c,r))
    if r>.06 and 'flame' not in o.data.name and not any(x in o.name for x in ('fum','brume','halo','jet','glow','_cand','_hold','anneau','lueur','nusuie','lune')): G.append((o,per,j,c,r))
out={}
for k in range(0,n,pas):
    Wg=[(o,per,j,au(monde(o),k),c,r) for o,per,j,c,r in G if vu(o,k) and opaque(o)]; Cg=np.array([(q[3]@np.r_[q[4],1.])[:3] for q in Wg]); Rg=np.array([q[5]*np.cbrt(abs(np.linalg.det(q[3][:3,:3]))) for q in Wg])
    for o,per,j,V,c,r in Q:
        if not vu(o,k): continue
        M=au(monde(o),k); pts=np.c_[V,np.ones(len(V))]@M.T; pts=pts[:,:3]; cp=pts.mean(0); u,v,z=P.ecran(cp,k)
        if z<=.05 or not (-.05<u<1.05 and -.05<v<1.05): continue
        h=2*r*np.cbrt(abs(np.linalg.det(M[:3,:3])))/max(.05,2*z*np.tan(np.radians(P.fov[k])/2))
        if h<.035: continue
        rb=np.linalg.norm(pts-cp,axis=1).max(); J=np.where(np.linalg.norm(Cg-cp,axis=1)<Rg+rb)[0]
        for g in J:
            go,gp,gj,Mg,cg,rgd=Wg[g]
            if go is o: continue
            if gp==per or (gp is None and go.name.startswith(per+'_')):
                if not (j.startswith('hand') and gj in ('head','torso')): continue        # soi-même : seulement la main dans sa propre tête ou son buste
            elif gp is None and j[:3] in ('foo','shi','leg'): continue                    # pieds et jambes dans le décor : sans intérêt
            tr=arbre(go,k)
            if tr is None: continue
            I=np.linalg.inv(Mg); L=pts@I[:3,:3].T+I[:3,3]; b0=np.array([list(q) for q in go.bound_box]); 
            if go.name not in MOR: L=L[np.all((L>b0.min(0))&(L<b0.max(0)),axis=1)]
            f=sum(all(tours(tr,p,d)>0 for d in DIR) for p in L)/24.
            if f>=.30: out.setdefault((o.name,go.name),[]).append((k,f,u,v,h))
print('VU',nom,n,'images',len(Q),'morceaux',len(G),'volumes',len(out),'contacts')
for (a,g),L in sorted(out.items(),key=lambda q:-max(x[1]*x[4] for x in q[1])): 
    m=max(L,key=lambda x:x[1]*x[4]); print('  ',nom,'%-18s dans %-18s images %d à %d (%d fois), %d %%, écran %.2f %.2f, taille %.2f'%(a,g,L[0][0],L[-1][0],len(L),round(100*m[1]),m[2],m[3],m[4]))

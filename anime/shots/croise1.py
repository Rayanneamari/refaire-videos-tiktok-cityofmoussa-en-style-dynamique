"""croise1.py PLAN... : comme croisements.py, pour les plans de la partie 1 (vrai décor) : hampe à travers une tête ou un buste, pieds sous le sol, à-coups. Sans rendu."""
import sys; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
noms=sys.argv[1:]
import numpy as np,math,time,bl
class fil:
    REC={}
    @staticmethod
    def pts(o,k=260):
        me=o.data
        if me is None or not hasattr(me,'vertices') or not len(me.vertices): return None
        v=np.zeros(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); r=np.random.default_rng(0); return v if len(v)<=k else np.concatenate([v[r.choice(len(v),k,False)],v[v.argmin(0)],v[v.argmax(0)]])
_m=bl.A.mats
def mats_(o,Ms,*a,**k): fil.REC[o.name]=(o,[np.asarray(m,float) for m in Ms]); return _m(o,Ms,*a,**k)
bl.A.mats=mats_
import duel,combat; from controle import plan
def f(s): 
    s=sorted(s); L=[]; 
    for i in s:
        if L and i-L[-1][1]<=2: L[-1][1]=i
        else: L.append([i,i])
    return ', '.join('%d-%d'%tuple(q) if q[0]!=q[1] else '%d'%q[0] for q in L)
def controle(nom):
    import bpy; fil.REC.clear(); P=plan(nom); bpy.context.view_layer.update(); REC=fil.REC; C=[]
    for c,_ in P.faces:
        if c not in C: C.append(c)
    if getattr(P,'pl',None) is not None and P.pl not in C: C.append(P.pl)
    def monde(o,i):
        M=np.eye(4) if o.name not in REC else REC[o.name][1][min(i,len(REC[o.name][1])-1)]
        if o.name not in REC: M=np.array(o.matrix_local)
        return (monde(o.parent,i)@M) if o.parent is not None else M
    R={}; W=[(n,z) for n,z in (('hampe',np.linspace(combat.HZ0,combat.HZ1,60)),('hbas',np.linspace(combat.HZ0,.9,45)),('hhaut',np.linspace(.95,combat.HZ1,16)),('lame',np.linspace(.12,1.32,40)),('lameb',np.linspace(.12,1.32,40))) if n in REC]
    T={}
    for c in C:
        v=fil.pts(c.ob['torso'],900); a,b=np.percentile(v,4,0),np.percentile(v,96,0); T[c.name]=((a+b)/2,(b-a)/2)
    av={}
    for i in range(P.n):
        for c in C:
            H=monde(c.ob['head'],i); w,d,h,cz=c.facebox; Hi=np.linalg.inv(H); B=np.linalg.inv(monde(c.ob['torso'],i)); m,e=T[c.name]
            for n,z in W:
                M=REC[n][1][min(i,len(REC[n][1])-1)]
                if np.linalg.norm(M[:3,2])<.2: continue
                q=M[:3,3]+M[:3,2]*z[:,None]; k=q@Hi[:3,:3].T+Hi[:3,3]-[0,0,cz]; 
                if ((k/np.array([w/2,d/2,h/2]))**2).sum(1).min()<.88: R.setdefault('%s dans la tête de %s'%(n,c.name),set()).add(i)
                k=(q@B[:3,:3].T+B[:3,3]-m)/e
                if (np.abs(k).max(1)<.80).any(): R.setdefault('%s dans le buste de %s'%(n,c.name),set()).add(i)
            for s in 'RL':
                o=c.ob.get('foot'+s)
                if o is None: continue
                v=fil.pts(o)
                if v is None: continue
                M=monde(o,i); zz=(v@M[:3,:3].T+M[:3,3])[:,2].min()
                if zz<-.06: R.setdefault('pied %s de %s sous le sol (%.2f)'%(s,c.name,-.1*round(-zz*10)),set()).add(i)
            for n in ('head','torso','handR','handL'):
                p=monde(c.ob[n],i)[:3,3]; av.setdefault((c.name,n),[]).append(p)
    print('== %s (%d images)'%(nom,P.n)); [print('   %s : %d im. (%s)'%(k,len(v),f(v))) for k,v in sorted(R.items())]
    for (c,n),p in av.items():
        p=np.array(p); a=np.linalg.norm(np.diff(p,2,axis=0),axis=1) if len(p)>2 else np.zeros(1); j=int(a.argmax())
        if a.max()>.55: print('   à-coup %s %s : %.2f m vers l\'image %d'%(c,n,a.max(),j+1))
    if not R: print('   aucun croisement')
if __name__=='__main__':
    for n in noms: t=time.time(); controle(n); print('   %.0f s'%(time.time()-t),flush=True)

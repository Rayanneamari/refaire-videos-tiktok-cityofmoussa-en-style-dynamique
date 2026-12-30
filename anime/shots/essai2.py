"""Scène d'essai de l'épisode 2 : l'arrivée de Suie. Voix provisoires (cadence) tant que audio/timeline_e2.json n'existe pas."""
import json,os
from montage import _mots,N_
CAD=dict(plume=16.5,suie=17.,yvon=14.)
E2=[('n10',3.30),('n11',2.85),('n12',3.70),('n13',3.80),('n14',3.30)]
LE=dict(u01=('n11',.30,'suie',"Bravo pour la porte. Et la cheminée ?"),e07=('n12',.12,'plume',"Elle, c'est Suie. Elle brûle sa bougie par les deux bouts."),u02=('n13',.12,'suie',"Je vais deux fois plus vite. Je dure deux fois moins."))
TL2='/home/user/anime/audio/timeline_e2.json'
def lignes():
    """{id: mots avec leurs temps, relatifs au début du plan}"""
    if os.path.exists(TL2): d=json.load(open(TL2)); return {k:[tuple(w) for w in v] for k,v in d['mots'].items()},dict(d['plans'])
    return {k:_mots(tx,t0,CAD[q]) for k,(_,t0,q,tx) in LE.items()},dict(E2)
class XE:
    def __init__(s,nom): s.nom=nom; s.L,s.D=lignes(); s.dur=s.D[nom]; s.a=sum(s.D[n] for n,_ in E2[:[n for n,_ in E2].index(nom)]); s.b=s.a+s.dur
    def w(s,l,mot=None,off=0.,n=0,end=False):
        q=s.L[l]
        if mot is None: return (q[-1][2] if end else q[0][1])+off
        k=[a for a in q if N_(mot)==N_(a[0])] or [a for a in q if N_(mot) in N_(a[0])]; return k[min(n,len(k)-1)][2 if end else 1]+off
    def mots(s,*L): return [tuple(w) for l in L for w in s.L[l]]

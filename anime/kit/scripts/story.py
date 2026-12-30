"""Tous les épisodes : chaque fichier episodes/EP.py devient story.EP (les lignes) et story.MOD['EP'] (le module complet)."""
import os,sys,glob,importlib.util
RAC=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); MOD={}
for _f in sorted(glob.glob(RAC+'/episodes/*.py')):
    _n=os.path.basename(_f)[:-3]; _s=importlib.util.spec_from_file_location('episode_'+_n,_f); _m=importlib.util.module_from_spec(_s); _s.loader.exec_module(_m); MOD[_n]=_m; globals()[_n]=_m.TEXTE
if __name__=='__main__':
    for n,m in MOD.items(): c=sum(len(x[2]) for x in m.TEXTE); print('%-14s %3d lignes %5d caractères, environ %.0f s (viser 1 000 à 1 350 caractères)'%(n,len(m.TEXTE),c,c/18.))

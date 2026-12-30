"""essai1.py PLAN image [image...] : une image d'essai isolée, rangée dans le bloc-notes (ne touche pas aux dossiers du plan)"""
import sys,os; nom=sys.argv[1]; ks=[int(x) for x in sys.argv[2:]]; sys.argv=['run.py',nom,'rien']; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
import run
from montage import Ctx
P=run.fn(run.contexte(nom)); D='/home/user/anime/brouillon/iso_'+nom+os.environ.get('PART',''); os.makedirs(D,exist_ok=True); P.out=lambda x='',D=D: D; P.rendu('essai',ks)

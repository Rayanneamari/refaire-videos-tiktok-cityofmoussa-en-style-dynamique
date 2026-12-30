"""complet.py PLAN : sort avec 0 si toutes les images finales du plan existent déjà (sans ouvrir Blender)"""
import sys,os; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']
from montage import decoupage,partie
p=sys.argv[1]; a,b=[q[1:] for q in decoupage(partie(p))[1] if q[0]==p][0]
sys.exit(0 if all(os.path.exists('/home/user/anime/out/%s/%04d.jpg'%(p,k)) for k in range(round((b-a)*30))) else 1)

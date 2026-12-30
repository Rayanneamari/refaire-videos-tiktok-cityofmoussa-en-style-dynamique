"""refais.py PLAN img,img… : recalcule tout de suite quelques images finales (déjà déplacées ou effacées), sans attendre le verrou des files"""
import sys; sys.path[:0]=['/home/user/anime/eng','/home/user/anime/shots']; pl=sys.argv[1]; F=[int(x) for x in sys.argv[2].split(',')]; sys.argv=['x',pl,'rien']
import run
X=run.contexte(pl); P=run.fn(X); P.rendu('final',F)

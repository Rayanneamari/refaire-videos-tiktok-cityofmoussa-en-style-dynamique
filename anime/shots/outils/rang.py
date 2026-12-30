"""rang.py PLAN a b : lignes a..b (à partir de 0) de la planche serie/PLAN.jpg -> scratchpad/rang.jpg"""
import sys,cv2; S='/home/user/anime/brouillon/'; n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); i=cv2.imread(S+'serie/'+n+'.jpg'); cv2.imwrite(S+'rang.jpg',i[a*512:(b+1)*512],[1,90]); print(i.shape[0]//512,'lignes')

import sys; sys.path.insert(0,'/home/user/anime/eng')
from decor import *; import post
O=[]
for k in SKY:
    im=sky_img(SKY[k],1,1024,512); a=post.grade(im,exp=SKY[k]['exp'],out=None,grain=0,v=0,sharp=0); O.append(cv2.resize(a[::-1],(1024,512))[60:300])
cv2.imwrite('/home/user/anime/tests/ciels.jpg',np.concatenate(O)[...,::-1])

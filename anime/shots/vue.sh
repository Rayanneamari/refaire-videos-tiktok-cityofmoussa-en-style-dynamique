#!/bin/bash
# vue.sh N plan1 plan2 ... : N images par plan, l'un après l'autre ; planche /home/user/anime/tests/v_<plan>.jpg dès qu'un plan est prêt
cd /home/user/anime/shots; N=$1; shift
for s in "$@"; do
  timeout 200 /home/user/bvenv/bin/python run.py $s vue $N > ../out/${s}_e.log 2>&1; grep -E "Error|line [0-9]|images|scène" ../out/${s}_e.log | grep -v INCON | tail -5
  /home/user/bvenv/bin/python - $s <<'PY'
import sys,glob,cv2,os,numpy as np
s=sys.argv[1]; F=sorted(glob.glob('/home/user/anime/out/%s_essai/*.jpg'%s)); w=230; I=[]
for f in F: i=cv2.imread(f); h=int(i.shape[0]*w/i.shape[1]); I.append(cv2.putText(cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA),'%s %s'%(s,os.path.basename(f)[1:4]),(4,15),0,.5,(255,255,255),1,cv2.LINE_AA))
if I: cv2.imwrite('/home/user/anime/tests/v_%s.jpg'%s,np.concatenate(I,1))
PY
  echo "$s vu $(date +%H:%M:%S)" >> ../out/vue.log
done

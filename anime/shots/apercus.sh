#!/bin/bash
# apercus.sh NOM plan1 plan2 ... : une image sur deux en petit pour chaque plan, puis planche tests/m_<plan>.jpg
cd /home/user/anime/shots; Q=$1; shift
for s in "$@"; do
  nice -n 4 timeout 900 /home/user/bvenv/bin/python run.py $s essai 2 > ../out/${s}_e.log 2>&1; grep -E "Error|line [0-9]|images en|scène" ../out/${s}_e.log | tail -3 >> ../out/apercus_$Q.txt
  /home/user/bvenv/bin/python - $s <<'PY'
import sys,glob,cv2,os,numpy as np
s=sys.argv[1]; F=sorted(glob.glob('/home/user/anime/out/%s_essai/*.jpg'%s)); w=172; n=14; I=[]
for f in F: i=cv2.imread(f); h=int(i.shape[0]*w/i.shape[1]); I.append(cv2.putText(cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA),os.path.basename(f)[1:4],(3,13),0,.42,(255,255,255),1,cv2.LINE_AA))
if I:
    while len(I)%n: I.append(np.zeros_like(I[0]))
    cv2.imwrite('/home/user/anime/tests/m_%s.jpg'%s,np.concatenate([np.concatenate(I[k:k+n],1) for k in range(0,len(I),n)]),[1,86])
PY
done
echo "fini $(date +%H:%M:%S)" >> ../out/apercus_$Q.txt

#!/bin/bash
# essai.sh PAS plan1 plan2 ... : aperçus en parallèle (2 à la fois) + planche-contact commune
cd /home/user/anime/shots; pas=$1; shift; printf "%s\n" "$@" | xargs -P ${PAR:-2} -I{} sh -c "timeout ${TMAX:-100} /home/user/bvenv/bin/python run.py {} essai $pas > ../out/{}_e.log 2>&1 || true"
for s in "$@"; do grep -E "Error|line [0-9]|INCON|images|scène" ../out/${s}_e.log | tail -6; done
/home/user/bvenv/bin/python - "$@" <<'PY'
import sys,glob,cv2,os,numpy as np
R=[]; w=150
for s in sys.argv[1:]:
    F=sorted(glob.glob('/home/user/anime/out/%s_essai/*.jpg'%s)); I=[]
    for f in F: i=cv2.imread(f); h=int(i.shape[0]*w/i.shape[1]); I.append(cv2.putText(cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA),'%s %s'%(s if f==F[0] else '',os.path.basename(f)[1:4]),(3,13),0,.42,(255,255,255),1,cv2.LINE_AA))
    R.append(I)
n=max(len(r) for r in R) if R else 0; n=min(n,14); O=[]
for r in R:
    for k in range(0,len(r),n): q=r[k:k+n]; q+= [np.zeros_like(r[0])]*(n-len(q)); O.append(np.concatenate(q,1))
if O: cv2.imwrite('/home/user/anime/tests/pl.jpg',np.concatenate(O))
PY

#!/bin/bash
# lot.sh "PLAN largeur colonnes images..." ... : plusieurs aperçus à la suite (en arrière-plan, priorité basse), puis une seule planche lot.jpg
S=/home/user/anime/brouillon; cd /home/user/anime/shots/outils; L=()
for a in "$@"; do set -- $a; nice -n 4 ./ap.sh "$@"; L+=($1); grep -h "Error\|File \"/home/user/anime\|coup :" $S/ap_$1.x $S/ap_$1.y 2>/dev/null | grep -v CUEW | sort -u | tail -n 5; done
/home/user/bvenv/bin/python - "${L[@]}" <<'PY'
import sys,cv2,numpy as np
S='/home/user/anime/brouillon/'; L=[cv2.imread(S+'iso_%s.jpg'%k) for k in sys.argv[1:]]; L=[x for x in L if x is not None]
if L:
    h=min(x.shape[0] for x in L); I=[cv2.resize(x,(int(x.shape[1]*h/x.shape[0]),h)) for x in L]; R=[]; w=0; cur=[]
    for x in I:
        if cur and w+x.shape[1]>2100: R.append(np.hstack(cur)); cur=[]; w=0
        cur.append(x); w+=x.shape[1]
    R.append(np.hstack(cur)); W=max(r.shape[1] for r in R); cv2.imwrite(S+'lot.jpg',np.vstack([np.pad(r,((0,0),(0,W-r.shape[1]),(0,0))) for r in R]),[1,92])
PY

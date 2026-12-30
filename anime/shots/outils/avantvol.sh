#!/bin/bash
# avantvol.sh PLAN… : images en qualité finale (POS = pourcentages, 35 et 75 par défaut ; « bords » = début, milieu, fin ; SUF = suffixe du dossier), pour repérer avant le long calcul les défauts que les aperçus cachent
S=/home/user/anime/brouillon; cd /home/user/anime/shots/outils; mkdir -p $S/vol; POS=${POS:-35 75}; export SUF
for p in "$@"; do mkdir $S/vol/$p$SUF.pris 2>/dev/null || continue
  while [ "$(free -g | awk 'NR==2{print $7}')" -lt 4 ]; do sleep 10; done
  K=$(BROUILLON=1 /home/user/bvenv/bin/python -c "
import sys; sys.path[:0]=['/home/user/anime/shots','/home/user/anime/eng']
from montage import Ctx
n=int(round(Ctx('$p').dur*30)); q='$POS'
print(*([1,int(n*.55),n-2] if q=='bords' else [int(n*float(x)/100) for x in q.split()]))" 2>/dev/null)
  BROUILLON=1 timeout 900 nice -n 8 /home/user/bvenv/bin/python final1.py $p 720 1280 5 $K > $S/vol/$p$SUF.txt 2>&1; echo "$(date +%H:%M:%S) $p$SUF $K code $?" >> $S/vol/suivi.log
done
echo "terminé $(date +%H:%M:%S)" >> $S/vol/suivi.log

#!/bin/bash
# repasse.sh SUF PLAN:img,img … : images choisies en qualité finale (dossier scratchpad/fin_PLAN_720SUF), un plan à la fois, quand il reste assez de mémoire ; pour vérifier une correction
S=/home/user/anime/brouillon; export SUF=$1; shift; cd /home/user/anime/shots/outils; mkdir -p $S/vol
for x in "$@"; do p=${x%%:*}; k=${x#*:}; while [ "$(free -g | awk 'NR==2{print $7}')" -lt 5 ]; do sleep 8; done
  BROUILLON=1 timeout 1200 nice -n 9 /home/user/bvenv/bin/python final1.py $p 720 1280 5 ${k//,/ } > $S/vol/$p$SUF.txt 2>&1; echo "$(date +%H:%M:%S) $p$SUF $k code $?" >> $S/vol/repasse.log
done; echo "repasse terminée $(date +%H:%M:%S)" >> $S/vol/repasse.log

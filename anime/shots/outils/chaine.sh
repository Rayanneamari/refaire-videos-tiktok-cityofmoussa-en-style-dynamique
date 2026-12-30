#!/bin/bash
# chaine.sh LOT_A_ATTENDRE LOT PLAN… : attend la fin des trois files du premier lot, puis lance trois files sur le second
S=/home/user/anime/brouillon/serie; A=$1; B=$2; shift 2
while [ "$(cat $S/$A.log 2>/dev/null | grep -c "file terminée")" -lt 3 ]; do sleep 3; done
cd /home/user/anime/shots/outils
for l in 1 2 3; do (setsid nohup ./serie.sh $B "$@" > /dev/null 2>&1 < /dev/null &); sleep .5; done

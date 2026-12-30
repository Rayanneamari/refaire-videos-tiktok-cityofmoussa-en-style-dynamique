#!/bin/bash
# [PARTIE=p2] veille.sh MINUTES : attend, puis résume le calcul final (sort plus tôt si une file s'arrête ou si un plan doit être relancé)
cd /home/user/anime/out; F=$((SECONDS+$1*60)); r0=$(grep -c relance final/suivi.log 2>/dev/null); r0=${r0:-0}
while [ $SECONDS -lt $F ]; do
  sleep 20; r=$(grep -c relance final/suivi.log 2>/dev/null); [ "${r:-0}" -gt "$r0" ] && { echo "RELANCE détectée"; break; }
  [ "$(pgrep -fc 'fin.sh [AB]')" -lt 2 ] && { echo "une file est terminée"; break; }
done
cd ../shots; PARTIE=${PARTIE:-p1} /home/user/bvenv/bin/python assemble.py manque; tail -5 ../out/final/suivi.log 2>/dev/null; date +%H:%M:%S; df -h /home/user | tail -1

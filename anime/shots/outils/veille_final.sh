#!/bin/bash
# veille_final.sh NB [MIN] : rend la main quand NB plans de plus sont finis, quand un plan est relancé, quand les files s'arrêtent, quand plus rien n'avance (15 min) ou au bout de MIN minutes
J=/home/user/anime/out/final/suivi.log; n0=$(grep -c " fini file" $J); r0=$(grep -c "relance" $J); d=$(date +%s); M=${2:-110}
while true; do
  n=$(grep -c " fini file" $J); r=$(grep -c "relance" $J)
  [ $((n-n0)) -ge "$1" ] && { echo "plans finis : $((n-n0))"; break; }
  [ "$r" -gt "$r0" ] && { echo "UN PLAN A ÉTÉ RELANCÉ"; break; }
  [ "$(pgrep -fc 'fin.sh [ABC]')" -eq 0 ] && { echo "toutes les files sont terminées"; break; }
  [ $(( $(date +%s)-d )) -gt $((M*60)) ] && { echo "$M minutes passées"; break; }
  v=$(find /home/user/anime/out -maxdepth 2 -path '*/[no][0-9][0-9]/*.jpg' -mmin -15 | head -n 1); [ -z "$v" ] && [ $(( $(date +%s)-d )) -gt 900 ] && { echo "PLUS RIEN N'AVANCE DEPUIS 15 MINUTES"; break; }
  sleep 15
done
date -u +%H:%M:%S; tail -n 8 $J; free -g | sed -n 2p; df -h /home/user | tail -1

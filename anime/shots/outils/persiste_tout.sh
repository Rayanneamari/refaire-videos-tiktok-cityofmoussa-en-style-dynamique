#!/bin/bash
# persiste_tout.sh FILE PLAN… : comparaison « données gardées » / « repris de zéro » sur tous les plans donnés, chacun réservé une seule fois -> out/final/persiste.log
cd /home/user/anime/shots; J=../out/final/persiste.log; F=$1; shift; mkdir -p ../out/final/pers
for p in "$@"; do
  mkdir ../out/final/pers/$p 2>/dev/null || continue
  DN=1 /home/user/bvenv/bin/python outils/persiste.py $p 0 9999 2>&1 | grep "images 0-" >> $J || echo "$p : ÉCHEC" >> $J
done
echo "file $F terminée $(date +%H:%M:%S)" >> $J

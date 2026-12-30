#!/bin/bash
# temoin_tout.sh FILE PLAN… : temoin.py sur tous les plans donnés, chacun réservé une seule fois (out/final/tem/PLAN) -> out/final/temoin.log
cd /home/user/anime/shots; J=../out/final/temoin.log; F=$1; shift; mkdir -p ../out/final/tem
for p in "$@"; do mkdir ../out/final/tem/$p 2>/dev/null || continue; /home/user/bvenv/bin/python outils/temoin.py $p > ../out/final/tem/$p.txt 2>&1 || echo "$p : ÉCHEC" >> $J; done
echo "file $F terminée $(date +%H:%M:%S)" >> $J

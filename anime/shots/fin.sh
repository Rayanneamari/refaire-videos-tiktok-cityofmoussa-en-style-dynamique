#!/bin/bash
# fin.sh FILE plans... : calcul final ; chaque plan est réservé (un seul calcul à la fois), les images déjà faites sont gardées, reprise possible
cd /home/user/anime/shots; mkdir -p ../out/final; F=$1; shift
for s in "$@"; do
  /home/user/bvenv/bin/python complet.py $s 2>/dev/null && continue
  mkdir ../out/final/$s.pris 2>/dev/null || continue
  for e in 1 2 3; do /home/user/bvenv/bin/python run.py $s final >> ../out/final/$s.log 2>&1 && break; echo "$s : relance $e $(date +%H:%M:%S)" >> ../out/final/suivi.log; done
  echo "$s fini file $F $(date +%H:%M:%S) : $(ls ../out/$s/*.jpg 2>/dev/null | wc -l) images" >> ../out/final/suivi.log; rmdir ../out/final/$s.pris
done
echo "file $F terminée $(date +%H:%M:%S)" >> ../out/final/suivi.log

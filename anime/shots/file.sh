#!/bin/bash
# file.sh plan1 plan2 ... : calcule les plans l'un après l'autre en qualité finale ; ne refait pas une image déjà calculée
cd /home/user/anime/shots
for s in "$@"; do
  nice -n 12 /home/user/bvenv/bin/python run.py $s final > ../out/$s.log 2>&1; echo "$s fini $(date +%H:%M:%S)" >> ../out/file.log
done

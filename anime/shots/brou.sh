#!/bin/bash
# brou.sh FILE PLAN[:pas] … : images d'essai (324x576) des plans, pour le brouillon ; un plan à la fois par file ; passe ceux qui sont déjà faits
export BROUILLON=1; F=$1; shift; O=/home/user/anime/out; J=$O/final/brouillon.log; cd /home/user/anime/shots
for a in "$@"; do
  p=${a%%:*}; s=3; [[ $a == *:* ]] && s=${a##*:}
  mkdir "$O/final/$p.bpris" 2>/dev/null || continue
  t=$SECONDS; timeout 1800 nice -n 7 /home/user/bvenv/bin/python run.py $p essai $s > $O/final/$p.essai.log 2>&1; r=$?
  echo "$(date -u +%H:%M:%S) $F $p code $r : $(ls $O/${p}_essai/*.jpg 2>/dev/null | wc -l) images, $((SECONDS-t)) s" >> $J
done
echo "$(date -u +%H:%M:%S) $F file terminée" >> $J

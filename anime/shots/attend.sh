#!/bin/bash
# attend.sh GO FILE PLAN… : attend d'avoir GO Go de mémoire libre (deux mesures de suite), puis calcule ces plans du brouillon un par un
G=$1; F=$2; shift 2; cd /home/user/anime/shots
for p in "$@"; do
  n=0; while [ $n -lt 2 ]; do a=$(free -g | awk 'NR==2{print $7}'); if [ "$a" -ge "$G" ]; then n=$((n+1)); else n=0; fi; sleep 6; done
  ./brou.sh $F $p
done

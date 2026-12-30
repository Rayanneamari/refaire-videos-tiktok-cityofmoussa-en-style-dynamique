#!/bin/bash
# p2.sh A | p2.sh B : une file du calcul final de la partie 2 (lancer les deux en même temps, chacune avec setsid).
# D'abord tout sauf le duel, puis le duel entier refait : ses anciennes images sont mises de côté dans out/duel_ancien (jamais effacées).
cd /home/user/anime/shots; O=../out
P="s30 m1 m2 m3 m4 m5 s31 s32 s33 s34 s35 s36 s37 s38 s39 s40 s41 s42 s43 s44 s45 s46 s47 s48 s49 s50 s51 s52"; D="f1 f2 f3 f4 f5 f6 f7 g1 g2 f8 f9 h1 h2"
inv(){ echo "$@" | tr ' ' '\n' | tac | tr '\n' ' '; }
[ "$1" = B ] && { P=$(inv $P); D=$(inv $D); }
./fin.sh $1 $P
if mkdir $O/duel_ancien 2>/dev/null; then
  for p in $D; do mkdir -p $O/duel_ancien/$p; mv $O/$p/*.jpg $O/$p/*.exr $O/duel_ancien/$p/ 2>/dev/null; done; touch $O/duel_ancien/fait
else while [ ! -e $O/duel_ancien/fait ]; do sleep 1; done; fi
./fin.sh $1 $D

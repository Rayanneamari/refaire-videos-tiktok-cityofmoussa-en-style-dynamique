#!/bin/bash
# apercu.sh SORTIE "plan largeur colonnes images..." ... : calcule des images d'essai et les empile dans SORTIE.jpg
# (PART_CPU=0 à 19 : 0 = part normale, 10 = petite part ; le réglage doit être fait au départ, il ne se remonte pas ensuite)
if [ -z "$APERCU" ]; then export APERCU=1; exec setsid -w "$0" "$@"; fi
[ -n "$PART_CPU" ] && echo "$PART_CPU" > /proc/$$/autogroup
S=/home/user/anime/brouillon; PY=/home/user/bvenv/bin/python; cd /home/user/anime/shots; out=$1; shift; L=""
for a in "$@"; do set -- $a; p=$1; w=$2; c=$3; shift 3; nice -n 19 $PY outils/essai1.py $p "$@" 2>&1 | grep -v "^Fra\|WARN\|Saved" | tail -6; $PY outils/isop.py $p $w $c $(echo "$@" | tr ' ' ','); L="$L $p"; done
$PY - $out $L <<'PYEOF'
import cv2,sys,numpy as np
S='/home/user/anime/brouillon/'; I=[cv2.imread(S+'iso_%s.jpg'%n) for n in sys.argv[2:]]; w=max(i.shape[1] for i in I); cv2.imwrite(S+sys.argv[1]+'.jpg',np.concatenate([cv2.copyMakeBorder(i,0,6,0,w-i.shape[1],cv2.BORDER_CONSTANT) for i in I],0),[1,92])
PYEOF

#!/bin/bash
# ap.sh PLAN largeur colonnes images... : aperçu d'un plan en deux moitiés parallèles (dossiers séparés), puis une planche iso_PLAN.jpg
S=/home/user/anime/brouillon; cd /home/user/anime/shots/outils; p=$1; l=$2; c=$3; shift 3; a=(); b=(); i=0; for k in "$@"; do if [ $((i%2)) = 0 ]; then a+=($k); else b+=($k); fi; i=$((i+1)); done
rm -rf $S/iso_$p $S/iso_${p}_x $S/iso_${p}_y
PART=_x timeout ${LIMITE:-100} /home/user/bvenv/bin/python essai1.py $p "${a[@]}" > $S/ap_$p.x 2>&1 & pa=$!
if [ ${#b[@]} -gt 0 ]; then PART=_y timeout ${LIMITE:-100} /home/user/bvenv/bin/python essai1.py $p "${b[@]}" > $S/ap_$p.y 2>&1 & pb=$!; wait $pb; fi; wait $pa
mkdir -p $S/iso_$p; for d in x y; do [ -d $S/iso_${p}_$d ] && find $S/iso_${p}_$d -maxdepth 1 -type f -exec mv {} $S/iso_$p/ \; ; done
grep -h "images en\|Error\|correction\|INCONNUE\|File \"/home/user/anime" $S/ap_$p.x $S/ap_$p.y 2>/dev/null | grep -v CUEW | sort -u | tail -n 8
/home/user/bvenv/bin/python isop.py $p $l $c 2>&1 | tail -n 1

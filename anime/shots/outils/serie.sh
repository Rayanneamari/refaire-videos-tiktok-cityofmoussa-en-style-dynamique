#!/bin/bash
# serie.sh LOT PLAN[:images] … : aperçus de beaucoup de plans ; lancer deux ou trois files avec la MÊME liste, chaque plan n'est pris qu'une fois. Journal : serie/LOT.log
S=/home/user/anime/brouillon/serie; mkdir -p $S; cd /home/user/anime/shots/outils; L=$1; shift
for a in "$@"; do p=${a%%:*}; k=${a#*:}; [ "$k" = "$a" ] && k=10; mkdir $S/$L.$p.pris 2>/dev/null || continue
  timeout ${LIMITE:-900} nice -n ${DOUX:-5} /home/user/bvenv/bin/python serie1.py $p $k > $S/$p.sortie 2>&1; echo "$(date +%H:%M:%S) $(grep -h 'scène\|fait\|ERREUR' $S/$p.txt | tr '\n' ' ' | cut -c1-300)" >> $S/$L.log; done
echo "file terminée $(date +%H:%M:%S)" >> $S/$L.log

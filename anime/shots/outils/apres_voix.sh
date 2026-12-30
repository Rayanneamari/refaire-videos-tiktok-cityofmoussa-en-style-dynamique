#!/bin/bash
# apres_voix.sh DOSSIER : dès que les 11 prises sont là (NOM.mp3 + NOM.json) : import, pistes de voix, durées, puis construction de toutes les scènes sans rien calculer.
# Quand tout est BON : ./fin.sh A $(cat liste_p3.txt liste_p4.txt) et ./fin.sh B avec la même liste (chaque plan est réservé, les deux files se partagent le travail).
PY=/home/user/bvenv/bin/python; S=/home/user/anime/brouillon/voix; mkdir -p $S
cd /home/user/anime/audio && $PY voix_ep2.py verifie_textes && $PY voix_ep2.py importer "$1" && $PY voix_ep2.py construire || exit 1
cd /home/user/anime/shots && $PY montage.py | tee $S/montage.txt
$PY - <<'P'
from montage import decoupage
for p in ('p3','p4'): open('liste_%s.txt'%p,'w').write(' '.join(q[0] for q in decoupage(p)[1])+'\n')
P
L=($(cat liste_p3.txt liste_p4.txt)); rm -f $S/construit_*.txt
for k in 0 1 2; do P=(); for i in "${!L[@]}"; do [ $((i%3)) = $k ] && P+=(${L[$i]}); done; (setsid nohup nice -n 5 $PY outils/construit.py ${P[@]} > $S/construit_$k.txt 2>&1 < /dev/null &); done
echo "construction de ${#L[@]} plans en cours : grep -h 'BON\|ERREUR' $S/construit_*.txt"

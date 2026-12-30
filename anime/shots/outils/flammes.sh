#!/bin/bash
# flammes.sh PLAN… : passe flammes.py sur chaque plan (NB à la fois), résultat dans scratchpad/flammes/PLAN.txt ; un plan déjà fait est sauté (effacer son .txt pour le refaire)
D=/home/user/anime/brouillon/flammes; mkdir -p $D; cd /home/user/anime/shots
printf '%s\n' "$@" | xargs -P ${NB:-2} -I{} sh -c "[ -s $D/{}.txt ] && exit 0; while [ \$(free -g | awk 'NR==2{print \$7}') -lt 3 ]; do sleep 5; done; BROUILLON=1 timeout 900 nice -n 6 /home/user/bvenv/bin/python outils/flammes.py {} ${PAS:-6} > $D/{}.brut 2>&1; grep -a '^VU\|^   {}\|Error' $D/{}.brut > $D/{}.txt; rm -f $D/{}.brut"

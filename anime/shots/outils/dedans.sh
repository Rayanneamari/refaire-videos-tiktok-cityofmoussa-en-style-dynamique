#!/bin/bash
# dedans.sh PLAN… : passe dedans.py sur chaque plan (NB à la fois), résultat dans scratchpad/dedans/PLAN.txt
D=/home/user/anime/brouillon/dedans; mkdir -p $D; cd /home/user/anime/shots
printf '%s\n' "$@" | xargs -P ${NB:-2} -I{} sh -c "while [ \$(free -g | awk 'NR==2{print \$7}') -lt 3 ]; do sleep 5; done; BROUILLON=1 timeout 900 nice -n 6 /home/user/bvenv/bin/python outils/dedans.py {} ${PAS:-6} > $D/{}.brut 2>&1; grep -a '^VU\|^   {}\|Error' $D/{}.brut > $D/{}.txt; rm -f $D/{}.brut"

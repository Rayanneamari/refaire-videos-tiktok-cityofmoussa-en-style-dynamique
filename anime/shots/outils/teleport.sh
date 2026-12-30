#!/bin/bash
# teleport.sh PLAN… : passe teleport1.py sur chaque plan (trois à la fois), résultat dans scratchpad/teleport/PLAN.txt
D=/home/user/anime/brouillon/teleport; mkdir -p $D; cd /home/user/anime/shots
printf '%s\n' "$@" | xargs -P ${NB:-3} -I{} sh -c "BROUILLON=1 timeout 900 nice -n 5 /home/user/bvenv/bin/python outils/teleport1.py {} > $D/{}.brut 2>&1; grep -a '^VU\|^   {}\|Error' $D/{}.brut > $D/{}.txt; rm -f $D/{}.brut"

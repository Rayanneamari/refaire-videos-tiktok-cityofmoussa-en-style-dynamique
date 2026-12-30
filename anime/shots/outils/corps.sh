#!/bin/bash
# corps.sh PLAN… : passe corps.py sur chaque plan (NB à la fois), résultat dans scratchpad/corps/PLAN.txt
D=/home/user/anime/brouillon/corps; mkdir -p $D; cd /home/user/anime/shots
while pgrep -f "outils/dedans.sh\|dedans.py" > /dev/null; do sleep 5; done
printf '%s\n' "$@" | xargs -P ${NB:-2} -I{} sh -c "while [ \$(free -g | awk 'NR==2{print \$7}') -lt 3 ]; do sleep 5; done; BROUILLON=1 timeout 1200 nice -n 6 /home/user/bvenv/bin/python outils/corps.py {} ${PAS:-5} > $D/{}.brut 2>&1; grep -a '^VU\|^   {}\|Error' $D/{}.brut > $D/{}.txt; rm -f $D/{}.brut"

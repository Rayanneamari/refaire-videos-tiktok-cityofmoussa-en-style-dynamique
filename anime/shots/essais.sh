#!/bin/bash
# essais.sh PAS plans... : images d'essai d'une liste de plans, l'un après l'autre, en priorité basse (ne touche pas aux images finales)
cd /home/user/anime/shots; st=$1; shift; : > ../out/essais.log
for s in "$@"; do nice -n 19 /home/user/bvenv/bin/python run.py $s essai $st > ../out/essai_$s.log 2>&1 && echo "$s ok $(date +%H:%M:%S) : $(ls ../out/${s}_essai/*.jpg | wc -l) images" >> ../out/essais.log || echo "$s ERREUR $(date +%H:%M:%S)" >> ../out/essais.log; done
echo "fin des essais $(date +%H:%M:%S)" >> ../out/essais.log

#!/bin/bash
# br.sh pas plans... : essais une image sur « pas », l'un après l'autre (jamais deux calculs du même plan en même temps)
cd /home/user/anime/shots; p=$1; shift
for s in "$@"; do timeout 900 /home/user/bvenv/bin/python run.py $s essai $p > ../out/${s}_e.log 2>&1; grep -E "images en|Error" ../out/${s}_e.log | grep -v CUEW | tail -1 >> ../out/br.log; done; echo "file finie $(date +%H:%M:%S)" >> ../out/br.log

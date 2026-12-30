#!/bin/bash
# ctl.sh plans... : contrôle automatique, un journal par plan
cd /home/user/anime/shots; for s in "$@"; do timeout 280 /home/user/bvenv/bin/python controle.py $s > ../out/ctl/$s.txt 2>&1; echo "$s contrôlé $(date +%H:%M:%S)" >> ../out/ctl/fin.log; done

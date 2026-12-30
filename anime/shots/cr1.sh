#!/bin/bash
cd /home/user/anime/shots; for s in "$@"; do timeout 200 /home/user/bvenv/bin/python croise1.py $s > ../out/ctl/x_$s.txt 2>&1; echo "$s croisements $(date +%H:%M:%S)" >> ../out/ctl/fin.log; done

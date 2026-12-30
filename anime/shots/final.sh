#!/bin/bash
# final.sh plan1 plan2 ... : images finales, deux plans à la fois
cd /home/user/anime/shots
printf '%s\n' "$@" | xargs -P 2 -I{} sh -c "/home/user/bvenv/bin/python drun.py {} final > ../out/{}_f.log 2>&1"

#!/bin/bash
# attend la fin du premier lot puis calcule f7 et g1
while pgrep -f "final.sh f2 f1 f4" > /dev/null; do sleep 4; done
/home/user/anime/shots/final.sh f7 g1

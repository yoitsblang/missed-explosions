#!/bin/bash
# E1 from the light curves to the tables. bash go.sh >> go.log 2>&1   (1 thread, every step can be repeated; stops at the first error)
set -e; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; cd ../../edge; V=venv/Scripts/python.exe; P="py -3.12 -u -X utf8"
[ "$1" = quick ] || $P lcall.py >> lcall2.log 2>&1
date; $P step.py; $P ana.py pick_now.json; $P fin.py ana_now.json -f; date
$V -u combo.py > combo.log 2>&1; $V -u cuts.py; $V -u one.py 7200 > one.log 2>&1; $V -u onefa.py; $V -u tcen.py > tcen.log 2>&1; date
$V -u final.py > final.log 2>&1; $V -u pub.py "../../" 61406 62137; $V -u fig.py "../../"; date; echo GOEND

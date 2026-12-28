#!/bin/bash
# ./lb.sh "umur pose az [z]" ...
cd /home/user/animasi/hachiko; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; O=/tmp/claude-0/s/695883204799/scratchpad/dg; mkdir -p $O; rm -f "${O:?}"/*.png; i=0
for x in "$@"; do set -- $x; echo "$1 $2 $O/z$(printf %02d $i).png $3 ${4:+$4}"; i=$((i+1)); done | sed 's/ *$//' | xargs -P4 -L1 bash -c 'python3 lb.py $0 $@ 2>&1 | grep -E "Error|line [0-9]|model"'
ffmpeg -y -v error -i $O/z%02d.png -vf "tile=${T:-3x2}" -frames:v 1 $O/hasil.png

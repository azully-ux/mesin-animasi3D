#!/bin/bash
O=/tmp/claude-0/s/695883204799/scratchpad/lb; rm -f $O/*.png; export O; printf "%s\n" ${@:-riki tio dika ucup} | xargs -P4 -I{} sh -c 'python3 lembar.py {} > $O/{}.log 2>&1'; grep -hE "Error|line [0-9]+|buat|hilang" $O/*.log | grep -v CUEW; ffmpeg -y -v error -pattern_type glob -i "$O/*_?.png" -vf "tile=6x$(ls $O/*_a.png | wc -l)" -frames:v 1 $O/semua.png

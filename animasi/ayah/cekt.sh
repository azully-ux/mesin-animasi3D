#!/bin/bash
P=/home/user/animasi/alat; cd /home/user/animasi/ayah; rm -rf $P/ct; mkdir -p $P/ct; i=0; for a in "$@"; do echo "$P/ct/$(printf %02d $i).png $a"; i=$((i+1)); done | timeout 170 xargs -P3 -L1 python3 cekt.py 2>&1 | grep -E "Error|line [0-9]|hilang" | grep -v CUEW | sort | uniq -c; ffmpeg -y -loglevel error -i $P/ct/%02d.png -vf "tile=${T:-4x1}" -frames:v 1 $P/ct.png

#!/bin/bash
# cek.sh "tokoh sudut jarak" ... -> $P/ct.png
P=/home/user/animasi/alat; cd /home/user/animasi/tidur; rm -rf $P/ct; mkdir -p $P/ct; i=0; for a in "$@"; do echo "$(printf %02d $i) $a"; i=$((i+1)); done | timeout ${TO:-280} xargs -P4 -L1 bash -c 'python3 cek.py '$P'/ct/$0.png "$@" 2>&1 | grep -E "Error|line [0-9]" | grep -v CUEW | sed "s/^/$1 /"'; ffmpeg -y -loglevel error -pattern_type glob -i "$P/ct/*.png" -vf "tile=${T:-4x1}" -frames:v 1 $P/ct.png

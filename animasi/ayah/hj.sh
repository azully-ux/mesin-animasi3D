#!/bin/bash
# hj.sh : simulasi + lihat; tiap argumen "ENV|siapa ku sudut jarak"
P=/home/user/animasi/alat; cd /home/user/animasi/ayah; rm -rf $P/ct; mkdir -p $P/ct; i=0; for a in "$@"; do echo "$(printf %02d $i) ${a%%|*} ${a#*|}"; i=$((i+1)); done | timeout ${TO:-170} xargs -P${J:-4} -L1 bash -c 'env $1 python3 cekt.py '$P'/ct/$0.png "${@:2}" 2>&1 | grep -E "Error|line [0-9]|hilang" | grep -v CUEW'; ffmpeg -y -loglevel error -i $P/ct/%02d.png -vf "tile=${T:-4x1}" -frames:v 1 $P/ct.png

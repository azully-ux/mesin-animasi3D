#!/bin/bash
# ./uji.sh "A1 0,20" "B2 30" -> uji/ut.png  (N = jumlah kolom)
cd /home/user/animasi/anakkecil; export O=$(mktemp -d uji/r.XXXX); O=$PWD/$O; export PC=${PC:-30} SPP=${SPP:-5} TH=1 OMP_NUM_THREADS=1
printf "%s\n" "$@" | xargs -P4 -L1 bash -c 'FR=$1 python3 set.py $0 0 0 $O 2>&1 | grep -E "Error|line [0-9]" | grep -v CUEW | sed "s/^/$0 /"'
i=0; for x in "$@"; do set -- $x; for n in ${2//,/ }; do f=$O/$1_$(printf %04d $n).png; [ -f $f ] && { ln -s $f $O/z$(printf %02d $i).png; i=$((i+1)); } || echo hilang $1 $n; done; done
ffmpeg -y -loglevel error -i $O/z%02d.png -vf "scale=${W:-260}:-1,tile=${T:-8x2}" -frames:v 1 uji/${U:-ut}.png; echo $i gambar

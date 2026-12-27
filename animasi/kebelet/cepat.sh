#!/bin/bash
# cek gerak kecil: cepat.sh FOLDER LANGKAH SHOT...
O=$1; L=$2; shift 2; mkdir -p $O; cd /home/user/animasi/kebelet; export O FULL=1 PC=${PC:-16} SPP=2 TH=1
for s in $*; do python3 -c "
import json;n=json.load(open('jumlah.json'))['$s'];print('$s',','.join(map(str,range(0,n,$L))))"; done | xargs -P4 -L1 bash -c 'FR=$1 python3 set.py $0 0 0 $O 2>&1 | grep -E "Error|line [0-9]" | grep -v CUEW | sed "s/^/$0 /"'
for s in $*; do ffmpeg -y -v error -pattern_type glob -i "$O/${s}_0*.png" -vf "scale=130:-1,tile=${K:-15}x1" -frames:v 1 $O/r_$s.png; done

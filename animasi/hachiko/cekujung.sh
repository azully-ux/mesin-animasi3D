#!/bin/bash
# awal & akhir tiap shot
cd /home/user/animasi/hachiko; A=(); while read k n; do A+=("$k 0,$((n-3))"); done < <(python3 -c "
import json
for k,n in json.load(open('jumlah.json')).items():
    if '$1'=='' or k[0] in '$1':print(k,n)")
PC=20 SPP=3 T=${T:-10x4} W=195 ./uji.sh "${A[@]}"

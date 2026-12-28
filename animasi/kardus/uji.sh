#!/bin/bash
# ./uji.sh "A1 0,20" "B1 10"   (nomor gambar 12 per detik) -> $O/hasil.png
cd /home/user/animasi/kardus || exit 1
export O=${SC:-/tmp/kardus}/${UJ:-pt}; mkdir -p "$O"; rm -f "${O:?}"/*.png; export KASAR=1 PC=${PC:-26} SPP=${SPP:-4} TH=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
printf "%s\n" "$@" | xargs -P4 -L1 bash -c 'FR=$1 python3 set.py $0 0 0 $O 2>&1 | grep -E "Error|line [0-9]|LOG|target hilang" | grep -v CUEW | sed "s/^/$0 /"'
i=0; for x in "$@"; do set -- $x; for n in ${2//,/ }; do f=$O/$1_$(printf %04d $n).png; [ -f $f ] && { cp $f $O/z$(printf %02d $i).png; i=$((i+1)); }; done; done
ffmpeg -y -v error -i $O/z%02d.png -vf "scale=${W:-300}:-1,tile=${T:-6x2}" -frames:v 1 $O/hasil.png; echo $i gambar

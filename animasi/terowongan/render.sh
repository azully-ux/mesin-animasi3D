#!/bin/bash
# render semua shot ke folder $1, 4 proses paralel, bisa dilanjut kalau terputus
cd "$(dirname "$0")"; O=$1; mkdir -p $O; export PC=67 TH=1
{ for s in "A 0" "B 0" "C 0" "N 72" "D 0" "G 0" "E 0"; do echo "BG $s $((${s#* }+1))"; done
  for s in "A 0 48" "B 0 60" "C 0 44" "N 72 126" "D 0 42" "G 0 28" "E 0 62"; do set -- $s; for ((i=$2;i<$3;i+=16)); do e=$((i+16)); echo "FR $1 $i $((e<$3?e:$3))"; done; done; } |
xargs -P4 -L1 bash -c 'if [ $0 = BG ]; then [ -f '$O'/$1_bg.png ] || BG=1 SPP=48 python3 adegan.py $1 $2 $3 '$O'; else SPP=7 python3 adegan.py $1 $2 $3 '$O'; fi' 2>&1 | grep --line-buffered -E "dtk|Error|error"
echo SELESAI $(ls $O/*.png | wc -l)

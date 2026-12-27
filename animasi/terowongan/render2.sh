#!/bin/bash
# adegan 7-16; menunggu render.sh selesai dulu
cd "$(dirname "$0")"; export O=$1; mkdir -p $O/kiri; export PC=67 TH=1
while pgrep -f "bash ./render.sh" >/dev/null; do sleep 5; done
run_job(){ k=$1; s=$2; a=$3; b=$4; case $k in
 BG) [ -f $O/${s}_bg.png ] || BG=1 SPP=32 python3 adegan2.py $s $a $b $O;;
 BK) [ -f $O/kiri/${s}_bg.png ] || SISI=1 BG=1 SPP=32 python3 adegan2.py $s $a $b $O/kiri;;
 ST) FULL=1 SPP=32 python3 adegan2.py $s $a $b $O;;
 FK) SISI=1 SPP=7 python3 adegan2.py $s $a $b $O/kiri;;
 FR) SPP=7 python3 adegan2.py $s $a $b $O;; esac; }; export -f run_job
{ for i in 0 1 2; do echo "ST H $i $((i+1))"; done
  for s in "V 0 22" "T 0 24" "I 0 24" "N2 0 24" "L 0 48" "M 0 60" "O 0 20" "P 0 50" "Q 0 54" "R 0 20" "S 0 36"; do set -- $s; echo "BG $1 0 1"; done; echo "BK R 0 1"
  for s in "I 0 24" "V 0 22" "T 0 24" "N2 0 24" "K 0 24" "L 0 48" "M 0 60" "O 0 20" "U 0 20" "P 0 50" "Q 0 54" "R 0 20" "S 0 36"; do set -- $s; for ((i=$2;i<$3;i+=14)); do e=$((i+14)); echo "FR $1 $i $((e<$3?e:$3))"; done; done; echo "FK R 0 10"; echo "FK R 10 20"; } |
xargs -P4 -L1 bash -c 'k=$0; run_job "$k" "$@"' 2>&1 | grep --line-buffered -E "dtk|Error" | grep --line-buffered -v CUEW
echo SELESAI2

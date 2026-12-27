#!/bin/bash
# tambahan frame supaya gerak cukup panjang untuk narasi
cd "$(dirname "$0")"; export O=$1 PC=67 TH=1 SPP=7
while pgrep -f "bash ./render2.sh" >/dev/null; do sleep 5; done
BG=1 SPP=32 TH=4 python3 adegan2.py J 0 1 $O 2>&1 | grep dtk
printf "%s\n" "J 0 11" "J 11 22" "J 22 33" "J 33 44" "J 44 55" "T 24 32" "T 32 40" "J 55 64" "L 48 57" "L 57 66" "Q 54 65" "S 36 47" "S 47 58" | xargs -P4 -L1 bash -c 'python3 adegan2.py $0 $1 $2 $O' 2>&1 | grep --line-buffered -E "dtk|Error" | grep --line-buffered -v CUEW
echo SELESAI3

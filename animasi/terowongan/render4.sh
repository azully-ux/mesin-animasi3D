#!/bin/bash
# ulang adegan salaman: latar diambil saat membungkuk, area gerak lebih tinggi
cd "$(dirname "$0")"; export O=$1 PC=67 TH=1
while pgrep -f "bash ./render3.sh" >/dev/null; do sleep 3; done
(BG=1 SPP=32 TH=2 python3 adegan2.py R 7 8 $O & SISI=1 BG=1 SPP=32 TH=2 python3 adegan2.py R 7 8 $O/kiri & wait) 2>&1 | grep dtk
export SPP=7
printf "%s\n" "0 0 10" "0 10 20" "1 0 10" "1 10 20" | xargs -P4 -L1 bash -c 'if [ $0 = 1 ]; then SISI=1 python3 adegan2.py R $1 $2 $O/kiri; else python3 adegan2.py R $1 $2 $O; fi' 2>&1 | grep --line-buffered dtk
echo SELESAI4

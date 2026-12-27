#!/bin/bash
# bash render.sh FOLDER [SHOT...]
cd "$(dirname "$0")"; export O=$1; shift; mkdir -p $O; export PC=${PC:-60} TH=1
A="A1:44 W1:24 B1:56 B2:34 C1:44 W2:24 D1:48 P1:24 P2:90 W3:28 W4:48 H1:62 I1:48 J1:36 W5:22 L1:56 W6:28 W7:38 N1:114"; [ $# -gt 0 ] && { W=" $* "; N=; for x in $A; do [[ $W == *" ${x%:*} "* ]] && N="$N $x"; done; A=$N; }
for x in $A; do echo "BG ${x%:*} 0 1 ${x#*:}"; done | xargs -P4 -L1 bash -c '[ -f $O/$1_bg.png ] || BG=1 NF=$4 SPP=24 python3 set.py $1 $2 $3 $O' 2>&1 | grep --line-buffered -E "dtk|BD|Error" | grep --line-buffered -v CUEW
for x in $A; do n=${x#*:}; for ((i=0;i<n;i+=14)); do e=$((i+14)); echo "${x%:*} $i $((e<n?e:n))"; done; done | xargs -P4 -L1 bash -c 'SPP=6 python3 set.py $0 $1 $2 $O' 2>&1 | grep --line-buffered -E "dtk|Error" | grep --line-buffered -v CUEW
echo SELESAI

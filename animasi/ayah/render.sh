#!/bin/bash
# bash render.sh FOLDER [SHOT...]
cd "$(dirname "$0")"; export O=$1; shift; mkdir -p $O; export PC=${PC:-56} TH=1
A="A0b:104 A1:44 A1b:36 A2:40 A3:40 A4:40 A5:40 A5b:56 A6:52 A7:154 C0:53 C1:53 C2:53 C3:53 C4:53 B0:41 B1:36 B2:30 D0:53 D1:53 D2:64 D2b:53 D3:50"; [ $# -gt 0 ] && { W=" $* "; N=; for x in $A; do [[ $W == *" ${x%:*} "* ]] && N="$N $x"; done; A=$N; }
{ for x in $A; do echo "BG ${x%:*} 0 1 ${x#*:}"; done; echo WAIT; } | grep -v WAIT | xargs -P4 -L1 bash -c '[ -f $O/$1_bg.png ] || BG=1 NF=$4 SPP=24 python3 set.py $1 $2 $3 $O' 2>&1 | grep --line-buffered -E "dtk|BD|Error" | grep --line-buffered -v CUEW
for x in $A; do n=${x#*:}; for ((i=0;i<n;i+=12)); do e=$((i+12)); echo "${x%:*} $i $((e<n?e:n))"; done; done | xargs -P4 -L1 bash -c 'SPP=6 python3 set.py $0 $1 $2 $O' 2>&1 | grep --line-buffered -E "dtk|Error" | grep --line-buffered -v CUEW
echo SELESAI

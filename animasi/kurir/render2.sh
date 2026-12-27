#!/bin/bash
# bash render.sh FOLDER [SHOT...]
cd "$(dirname "$0")"; export O=$1; shift; mkdir -p $O; export PC=${PC:-56} TH=1
A="A0:20 A1:20 A2:24 A3:20 A4:16 A5:16 A6:24 A7:36 A8:30 A9:24 A10:24 B0:30 B2:20 B3:20 B4:36 B5:40 B6:16 B7:26 B8:20 B8b:20 B9:26 B10:44 B4a:24 B5a:24"; [ $# -gt 0 ] && { W=" $* "; N=; for x in $A; do [[ $W == *" ${x%:*} "* ]] && N="$N $x"; done; A=$N; }
{ for x in $A; do echo "BG ${x%:*} 0 1 ${x#*:}"; done; echo WAIT; } | grep -v WAIT | xargs -P4 -L1 bash -c '[ -f $O/$1_bg.png ] || BG=1 NF=$4 SPP=24 python3 set.py $1 $2 $3 $O' 2>&1 | grep --line-buffered -E "dtk|BD|Error" | grep --line-buffered -v CUEW
for x in $A; do n=${x#*:}; for ((i=0;i<n;i+=12)); do e=$((i+12)); echo "${x%:*} $i $((e<n?e:n))"; done; done | xargs -P4 -L1 bash -c 'SPP=6 python3 set.py $0 $1 $2 $O' 2>&1 | grep --line-buffered -E "dtk|Error" | grep --line-buffered -v CUEW
echo SELESAI

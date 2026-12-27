#!/bin/bash
# bash render.sh FOLDER [SHOT...]
cd "$(dirname "$0")"; export O=$1; shift; mkdir -p $O; export PC=${PC:-56} TH=1
A="A0:25 A1:20 B:25 C:20 D:20 E:20 F:20 G:60 H:36 I:20 J:8 Z:24 P1:1 P2:1 P3:1"; [ $# -gt 0 ] && { W=" $* "; N=; for x in $A; do [[ $W == *" ${x%:*} "* ]] && N="$N $x"; done; A=$N; }
{ for x in $A; do echo "BG ${x%:*} 0 1 ${x#*:}"; done; echo WAIT; } | grep -v WAIT | xargs -P4 -L1 bash -c '[ -f $O/$1_bg.png ] || BG=1 NF=$4 SPP=24 python3 set.py $1 $2 $3 $O' 2>&1 | grep --line-buffered -E "dtk|BD|Error" | grep --line-buffered -v CUEW
for x in $A; do n=${x#*:}; for ((i=0;i<n;i+=11)); do e=$((i+11)); echo "${x%:*} $i $((e<n?e:n))"; done; done | xargs -P4 -L1 bash -c 'SPP=6 python3 set.py $0 $1 $2 $O' 2>&1 | grep --line-buffered -E "dtk|Error" | grep --line-buffered -v CUEW
echo SELESAI

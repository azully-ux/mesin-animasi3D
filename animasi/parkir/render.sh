#!/bin/bash
# bash render.sh FOLDER [SHOT...]
cd "$(dirname "$0")"; export O=$1; shift; mkdir -p $O; export PC=${PC:-56} TH=1
A="A0:20 A1:34 A2:38 B:44 C:40 D:16 E:20 F:14 G:34 H:1 I:20 J1:16 J2:20 Z:20"; [ $# -gt 0 ] && { W=" $* "; N=; for x in $A; do [[ $W == *" ${x%:*} "* ]] && N="$N $x"; done; A=$N; }
{ for x in $A; do echo "BG ${x%:*} 0 1 ${x#*:}"; done; echo WAIT; } | grep -v WAIT | xargs -P4 -L1 bash -c '[ -f $O/$1_bg.png ] || BG=1 NF=$4 SPP=24 python3 set.py $1 $2 $3 $O' 2>&1 | grep --line-buffered -E "dtk|BD|Error" | grep --line-buffered -v CUEW
for x in $A; do n=${x#*:}; for ((i=0;i<n;i+=11)); do e=$((i+11)); echo "${x%:*} $i $((e<n?e:n))"; done; done | xargs -P4 -L1 bash -c 'SPP=6 python3 set.py $0 $1 $2 $O' 2>&1 | grep --line-buffered -E "dtk|Error" | grep --line-buffered -v CUEW
echo SELESAI

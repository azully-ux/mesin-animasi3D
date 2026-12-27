#!/bin/bash
# isi ulang semua cache hijab
cd /home/user/animasi/ayah; rm -f hijab/*; printf '%s\n' "putri 0" "putri 3" "putri 4" ${1:+"siswa 0" "siswa 2" "gr0 0" "gr2 0" "gr4 0"} | xargs -P3 -L1 bash -c 's=$(date +%s); python3 cekt.py /home/user/animasi/alat/ct_$0$1.png $0 $1 .3 dada 2>&1 | grep -E "Error|line [0-9]" | grep -v CUEW; echo $0 $1 $(( $(date +%s)-s )) dtk'

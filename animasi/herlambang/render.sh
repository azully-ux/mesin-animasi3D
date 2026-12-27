#!/bin/bash
# render.sh FOLDER "SHOT..." [potongan]
export O=$1; mkdir -p $O; cd /home/user/animasi/herlambang; export FULL=1 PC=60 SPP=3 TH=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 - "$2" "${3:-40}" > $O/tugas_$4.txt <<'P'
import json,sys
N=json.load(open('jumlah.json'));k=int(sys.argv[2])
for s in sys.argv[1].split():
    for a in range(0,N[s],k):print(s,a,min(N[s],a+k))
P
xargs -P4 -L1 bash -c 'python3 set.py $0 $1 $2 $O > $O/log_$0_$1.txt 2>&1' < $O/tugas_$4.txt
echo SELESAI $4 $(date +%T) >> $O/kemajuan.txt

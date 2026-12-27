#!/bin/bash
# render.sh FOLDER "SHOT ..."  : latar dulu, lalu potongan gambar dibagi ke 4 proses
O=$1; mkdir -p $O; cd /home/user/animasi/remote; export PC=60 SPP=3 TH=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 O
python3 - "$2" "${3:-34}" > $O/tugas.txt <<'P'
import json,sys
N=json.load(open('jumlah.json'));k=int(sys.argv[2])
for s in sys.argv[1].split():
    n=N[s];c=n if s in('B1','B2') else k
    for a in range(0,n,c):print(s,a,min(n,a+c))
P
for s in $2; do n=$(python3 -c "import json;print(json.load(open('jumlah.json'))['$s'])"); echo $s $n; done | xargs -P4 -L1 bash -c '[ -f $O/$0_bg.png ] || BG=1 SPP=14 NF=$1 python3 set.py $0 0 1 $O > $O/bg_$0.log 2>&1'
echo LATAR $(date +%T) >> $O/kemajuan.txt
xargs -P4 -L1 bash -c 'python3 set.py $0 $1 $2 $O > $O/log_$0_$1.txt 2>&1' < $O/tugas.txt
echo SELESAI $(date +%T) >> $O/kemajuan.txt

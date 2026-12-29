#!/bin/bash
cd /home/user/animasi/fotoultah; export BTS=0 PC=100 SPP=${SPP:-20} TH=1 OMP_NUM_THREADS=1 FR=0; mkdir -p fmentah/n
printf "%s\n" "F7 1" "F5 1" "F6 1" "F4 1" "F0 1" "F8 1" "FA 1" "FB 1" "F4 0" "F5 0" "F6 0" "F7 0" "F8 0" "FA 0" "FB 0" | xargs -P4 -L1 bash -c 'O=$PWD/fmentah; [ $1 = 0 ] && O=$PWD/fmentah/n; O=$O HANTU=$1 python3 set.py $0 0 0 $O 2>&1 | grep -E "dtk|Error"; [ $1 = 0 ] && mv fmentah/n/$0_0000.png fmentah/$0n_0000.png'
python3 foto.py

#!/bin/bash
cd /home/user/animasi/kebelet; D=$PWD/simpan
while ! grep -q "SELESAI satu" $D/kemajuan.txt 2>/dev/null; do sleep 3; done
bash render.sh $D "A3 D2 E2 G2 H1" 30 tiga
bash render.sh $D/c2baru C2 10 dua && cp $D/c2baru/C2_*.png $D/
S="A1 A2 A3 B0 B1 B2 B3 C1 C2 C3 D1 D2 E1 E2 F1 F2 G1 G2 H1 H2"
python3 tambal.py $D $S; CEK=-n python3 tambal.py $D $S
python3 ../tidur/isi.py $D; python3 /home/user/animasi/alat/robek.py $D

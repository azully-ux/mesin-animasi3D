cd /home/user/animasi/tetangga
# latar kosong buat shot draf (PC 45) yang dipakai ulang
printf "%s\n" A2 A4 A5 B1 B2 B3 D0 D1 D2 D6 E1 E3 E4 G1 | xargs -P${1:-2} -I{} bash -c '[ -f awal/{}_bh.png ] || PC=45 SPP=4 LB=6 PCB=62 TH=1 OMP_NUM_THREADS=1 python3 set.py {} 0 0 $PWD/awal > /dev/null 2>&1'
echo LATAR SELESAI

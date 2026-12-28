#!/bin/bash
# tunggu render -> susun 4 part -> gabung jadi video lengkap
cd /home/user/animasi/herlambang2; rm -f akhir.selesai; while pgrep -f '^python3 garap.py' >/dev/null; do sleep 5; done
K=$(python3 -c "
import json,os;N=json.load(open('jumlah.json'));print(*[k for k in N if k[0] in 'MSVT' and k[1:2].isdigit() and any(not os.path.exists(f'akhir/{k}_{f:04d}.png') for f in range(N[k]))])")
[ -n "$K" ] && { echo ULANG $K; python3 garap.py akhir $K > garapA.log 2>&1; }
(cd p1; for r in 1 2; do nice -n 5 python3 garap.py simpan A0 C1 C2 C3 E0 E1 F1 F2 F3 G3 G5 > garap.log 2>&1; done)
mkdir -p hasil; (cd p1 && python3 gabung.py simpan ../hasil/HERLAMBANG_P1.mp4)
python3 gabung.py akhir suara
for i in 2 3 4; do BAGIAN=$i python3 gabung.py akhir hasil/HERLAMBANG_P$i.mp4; done
cd hasil; printf "file 'HERLAMBANG_P%d.mp4'\n" 1 2 3 4 > d.txt; printf "file '%s'\n" ../p1/simpan/mix.wav ../akhir/mix2.wav ../akhir/mix3.wav ../akhir/mix4.wav > a.txt
ffmpeg -y -v error -f concat -safe 0 -i d.txt -f concat -safe 0 -i a.txt -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart HERLAMBANG_LENGKAP.mp4
for f in *.mp4; do echo $f $(ffprobe -v error -show_entries stream=width,height,r_frame_rate,duration -of csv=p=0 $f) $(stat -c %s $f); ffmpeg -hide_banner -nostats -i $f -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|Peak"; done; echo BERES

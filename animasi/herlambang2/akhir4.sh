#!/bin/bash
cd /home/user/animasi/herlambang2; for r in 1 2; do python3 garap.py akhir S6 S7 S9 S10 > garapR.log 2>&1; done
for i in 3 4; do BAGIAN=$i python3 gabung.py akhir hasil/HERLAMBANG_P$i.mp4 2>&1 | grep -i error; done
cd hasil; ffmpeg -y -v error -f concat -safe 0 -i d.txt -f concat -safe 0 -i a.txt -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart HERLAMBANG_LENGKAP.mp4
for f in *.mp4; do echo $f $(ffprobe -v error -show_entries stream=width,height,r_frame_rate,duration -of csv=p=0 $f) $(stat -c %s $f) $(ffmpeg -hide_banner -nostats -i $f -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|Peak"); done; echo BERES

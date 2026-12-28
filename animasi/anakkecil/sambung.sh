cd /home/user/animasi/anakkecil; rm -f daftar.txt
for s in $(python3 -c "import json;print(*json.load(open('jumlah.json')))"); do [ -f ruas/$s.mp4 ] && echo "file 'ruas/$s.mp4'" >> daftar.txt || echo HILANG $s; done
ffmpeg -y -loglevel error -f concat -safe 0 -i daftar.txt -i jadi/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart "NAMANYA JUGA ANAK KECIL.mp4"; rm daftar.txt
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,nb_frames,duration -of csv=p=0 "NAMANYA JUGA ANAK KECIL.mp4"; ls -la *.mp4

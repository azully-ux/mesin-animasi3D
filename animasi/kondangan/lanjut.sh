#!/bin/bash
# ./lanjut.sh FOLDER HASIL.mp4 : render semua gambar (1080x1920 asli, tanpa gambar campuran), ulang yang kurang, lalu gabung
A=$(python3 -c "import json;print(*json.load(open('jumlah.json')))")
python3 garap.py $1 $A; python3 garap.py $1 $A
python3 gabung.py $1 $2 && echo BERES

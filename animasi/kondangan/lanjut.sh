#!/bin/bash
# ./lanjut.sh PID : tunggu render utama, render adegan MC, isi gambar antara, benerin yang robek
[ -n "$1" ] && while kill -0 $1 2>/dev/null; do sleep 5; done
A=$(python3 -c "import json;print(*json.load(open('jumlah.json')))")
python3 garap.py simpan $A || exit 1
[ -z "$(CEK=-n python3 tambal.py simpan $A | grep 'kurang {}')" ] && python3 tambal.py simpan $A
printf "%s\n" $A | xargs -P4 -I{} python3 ../tidur/isi.py simpan {}
python3 tajam.py
echo BERES

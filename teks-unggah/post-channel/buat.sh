#!/bin/bash
# Render ulang 4 foto post: bash buat.sh FOLDER_HASIL   (tes cepat: PC=30 SPP=4)
D="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$1"; export D O="$(cd "$1" && pwd)" FULL=1 PC=${PC:-100} SPP=${SPP:-24} TH=1 OMP_NUM_THREADS=1 FR=0
sed "s#open(RD+'adegan.py')#open('$D/adegan_post.py')#" /home/user/animasi/remote2/set.py > "$O/set_post.py"
printf "%s\n" dadah malu bingung semangat | xargs -P4 -I{} bash -c 'mkdir -p $O/{}; GAYA={} python3 $O/set_post.py PB 0 0 $O/{} 2>&1 | grep -E "Error:|line [0-9]|dtk"'
python3 "$D/post_b.py"

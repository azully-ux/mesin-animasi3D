#!/bin/bash
# kisi.sh KELUAR KOLOMxBARIS LEBAR : susun gambar uji terakhir
P=/home/user/animasi/alat; O=$(ls -d --sort=time --time=birth $P/r2.* | head -1); q=$(mktemp -d $P/q.XXXX); i=0; for f in $O/[A-G]*.png; do cp $f $q/$(printf %02d $i).png; i=$((i+1)); echo -n "$(basename $f .png) "; done; ffmpeg -y -loglevel error -i $q/%02d.png -vf "scale=${3:-230}:-1,tile=$2" -frames:v 1 $P/$1.png; echo; echo $i

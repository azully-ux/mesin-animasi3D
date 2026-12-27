P=/home/user/animasi/alat; cd /home/user/animasi/tidur; export RX=300 RY=400 SP=16
printf "%s\n" tw0 tw1 tw2 tw3 tw4 tm0 tm1 tm2 tm3 bocah | xargs -P4 -I{} bash -c "python3 cek2.py $P/tm/{}.png {} .3 dada 2>&1 | grep -E 'Error|line [0-9]|hilang' | sed 's/^/{} /'"
cd $P/tm; ffmpeg -y -loglevel error -pattern_type glob -i '*.png' -vf tile=5x2 -frames:v 1 $P/tm.png; echo SELESAI

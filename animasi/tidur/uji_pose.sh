P=/home/user/animasi/alat;cd /home/user/animasi/tidur
POSE="dict(head=(.02,0,0),lid=1.,senyum=0)" python3 cek.py $P/p0.png kamu .3 muka 2>&1 | grep Error &
POSE="dict(head=(.02,0,0),naik=1.,cemas=.8,jaw=.12)" python3 cek.py $P/p1.png kamu .3 muka 2>&1 | grep Error &
POSE="dict(head=(.02,0,.05),naik=.2,cemas=-1,senyum=.5)" python3 cek.py $P/p2.png tante .3 muka 2>&1 | grep Error &
python3 cek.py $P/p3.png pakrt .4 badan 2>&1 | grep Error &
wait;ffmpeg -y -loglevel error -i $P/p%d.png -vf tile=4x1 -frames:v 1 $P/ct.png

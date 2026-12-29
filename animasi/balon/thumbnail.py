"""thumbnail: FR=20 PC=100 SPP=10 EV=-.25 python3 set.py TH 0 0 $PWD/uji ; python3 thumbnail.py"""
import sys;sys.path.insert(0,'/home/user/animasi/tidur')
import thumbteks
thumbteks.AKSEN=0xFFFF2A1F   # permintaan user: kata MERAH warnanya merah (khusus video ini)
thumbteks.buat('uji/TH_0020.png','thumbnail.png','BALON','MERAH',z=1.04,oy=-20)

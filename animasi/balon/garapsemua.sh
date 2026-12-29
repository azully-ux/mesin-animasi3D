#!/bin/bash
# adegan ramai (memori besar) 2 proses x 2 inti, sisanya 4 proses; diulang sekali kalau ada yang gagal
cd /home/user/animasi/balon; L=$(python3 -c "import json;print(*[k for k in json.load(open('jumlah.json')) if k[0]!='X' and k not in('A1','A2','A3')])")
for i in 1 2; do NP=2 TH=2 python3 garap.py akhir A1 A2 A3; python3 garap.py akhir $L; done

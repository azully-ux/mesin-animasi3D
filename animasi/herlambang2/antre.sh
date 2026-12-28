#!/bin/bash
cd /home/user/animasi/herlambang2; while pgrep -f "^python3 garap.py akhir M1" >/dev/null; do sleep 5; done
nice -n 10 python3 garap.py akhir $(python3 -c "
import json;print(*[k for k in json.load(open('jumlah.json')) if k[0] in 'MSV' and k[1:2].isdigit()])") > garapSV.log 2>&1

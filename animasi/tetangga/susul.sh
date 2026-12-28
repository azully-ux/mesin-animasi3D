cd /home/user/animasi/tetangga
while pgrep -f "garap.py akhir A1" >/dev/null; do sleep 2; done
tail -1 garap2.log; date
bash latar.sh; date
P=4 python3 satu.py jadi akhir:A1,A3,B1b,B2b,B3b,B4,C1,D3,D5,E2,E2b,F1,F2,F3,F4 awal:A2,A4,A5,B1,B2,B3,D0,D1,D2,D6,E1,E3,E4,G1 > satu.log 2>&1
grep -E "BOLONG|BELUM|Error" satu.log; ls jadi | wc -l; date

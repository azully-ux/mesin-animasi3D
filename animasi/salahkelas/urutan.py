# ---------- urutan adegan Salah Masuk Kelas ----------
RM={}
# A: salah masuk
s=mulai('N1a','dan');omong('N1a',t+.10);ev('lari',.0,.45);adegan('A1',s+.08,1.,1.05)
ev('kursi',.30,.45);ev('banting',.34,.30);adegan('A2',D('N1a')-s+.22,1.,1.04)
ev('pop',.14,.6);e=omong('N1c',t+.12)-t;adegan('A3',e+.38,1.,1.10)
# B C: biasanya / bukan gitu
e=omong('N2',t+.10)-t;adegan('B1',e+.18,1.,1.03)
MUN=t;ev('mundur',.12);e=omong('N3',t+.10)-t;adegan('C1',e+.12);MUN2=t
ev('banting',.16,.45);tj(.16,.06);e=omong('N3b',t+.12)-t;adegan('C2',e+.30,1.,1.06)
# D: buku, angguk-angguk
ev('buku',.62);e=omong('N4a',t+.10)-t;adegan('D1',e+.20,1.,1.06)
WK['D2']=mulai('N4b','angguk')+.08;e=omong('N4b',t+.10)-t;adegan('D2',e+.38,1.,1.05)
# E: absen
ev('buku',.25,.7);e=omong('N5a',t+.10)-t;adegan('E0',e+.25,1.,1.05)
for i in range(1,6):ev('ting%d'%(i-1),.05,.8);e=omong('M%d'%i,t+.06)-t;adegan('E%d'%i,e+.24,1.,1.05)
ev('jangkrik',.15,.7);e=omong('N5c',t+.14)-t;adegan('E6',e+.32,1.,1.08)
# F: kelewat, Bu
ev('naik',.10,.7);e=omong('N6a',t+.10)-t;adegan('F1',e+.22,1.,1.05)
BUB=t+.12;ev('pop',.12,1.);e=omong('N6b',t+1.42)-t;adegan('F2',e+.15,1.,1.07)
ev('garuk',.15,.9);e=omong('N6c',t+.10)-t;adegan('F3',e+.30,1.,1.05)
# G: uang kas
KAS=t+mulai('N7a','uang')+.02;ev('ting4',KAS-t,.8);ev('naik',.45,.6);e=omong('N7a',t+.10)-t;adegan('G1',e+.15,1.,1.06)
ev('struk',.22);e=omong('N7b',t+.10)-t;adegan('G2',e+.30,1.,1.06)
CAP=t+mulai('N7c','resmi')+.10;ev('cap',CAP-t);WK['G3']=CAP-t;tj(CAP-t,.05);e=omong('N7c',t+.10)-t;adegan('G3',e+.32,1.,1.05)
# H: besoknya
BSK=t;ev('ting0',.05,.7);ev('ting2',.2,.7);e=omong('N8a',t+.12)-t;adegan('H1',e+.15,1.,1.04)
ev('jangkrik',.10,.6);e=omong('N8b',t+.10)-t;adegan('H2',e+.28,1.,1.09)
# I: lulus
TGB=t;ev('jreng',mulai('N9a','lulus')+.05,.6);e=omong('N9a',t+.12)-t;adegan('I1',e+.12,1.,1.03)
ev('naik',.10,.7);JPR=t+D('N9b')+.12;ev('jepret',JPR-t);e=omong('N9b',t+.10)-t;adegan('I2',e+.38,1.03,1.06)
e=omong('N9c',t+.12)-t;adegan('I3',e+.45,1.,1.10)
# Z: penutup tanpa narasi
AKH=t;ev('langkah',.02,.8);adegan('Z1',1.05,1.,1.03)
ev('kursi',.22,.4);ev('banting',.30,.40);adegan('Z2',.95,1.,1.04)
ev('putar',.18,.35);adegan('Z3',1.35,1.,1.06)
ev('jangkrik',.10,.8);adegan('Z4',1.15,1.,1.05)
ev('buku',.42,.6);adegan('Z5',1.70,1.,1.07)
LN={s[0]:s[2] for s in SH};RM['C1']=[(0,LN['B1']-.05),(LN['C1']*.82,.05),(LN['C1'],.0)];TOT=t;S0={s[0]:s[1] for s in SH}
if FR=='waktu':
    N.pop('C1',0);json.dump(N,open(HERE+'jumlah.json','w'));json.dump({k:round(v,3) for k,v in WK.items()},open(HERE+'waktu.json','w'))
    print('TOTAL',round(TOT,2),'gambar',sum(N.values()));print([(s[0],round(s[1],2),round(s[2],2),N.get(s[0])) for s in SH]);sys.exit()

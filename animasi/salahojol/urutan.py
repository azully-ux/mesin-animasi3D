# ---------- urutan adegan Salah Naik Ojol ----------
RM={};PKL=2.0
# A: salah naik
ev('naik',1.12,.5);e=omong('N1a',t+.10)-t;ev('tok',1.45,.3);adegan('A1',e+.12,1.,1.04)
e=omong('N1b',t+.10)-t;adegan('A2',e+.15)
e=omong('N1c',t+.12)-t;tj(.12,.05);adegan('A3',e+.35,1.,1.08)
# B: biasanya / bukan gitu
e=omong('N2',t+.10)-t;adegan('B1',e+.15,1.,1.04)
MUN=t;ev('mundur',.12);e=omong('N3',t+.10)-t;adegan('C1',e+.12);MUN2=t
ev('tok',.95);ev('tok',1.25);e=omong('N3b',t+.10)-t;adegan('C2',e+.30,1.,1.06)
# D: tepuk pundak
WK['D1']=mulai('N4a','tepuk')+.10;[ev('tepuk',WK['D1']+.12+.30*i) for i in range(3)];e=omong('N4a',t+.10)-t;adegan('D1',e+.12,1.,1.05)
e=omong('N4b',t+.10)-t;adegan('D2',e+.25,1.,1.07)
BING=t;e=omong('N5a',t+.10)-t;ev('pop',.75,.7);adegan('D3',e+.30,1.,1.04)
# E: bukan ojol, kangkung
e=omong('N5b',t+.08)-t;adegan('E1',e+.20,1.,1.12)
ev('kresek',.1);tj(mulai('N5c','kangkung')+.08,.07);e=omong('N5c',t+.08)-t;adegan('E2',e+.30,1.,1.08)
# F: canggung
CG=t;e=omong('N6a',t+.10)-t;e=omong('N6b',t+e+.35)-t;adegan('F1',e+.75,1.,1.10);CG2=t
# G: lewat rumah
ev('sapu',0,.8);e=omong('N7a',t+.10)-t;adegan('G1',e+.08)
e=omong('N7b',t+.08)-t;WK['G2']=e+.20;e=omong('N7c',t+e+.25)-t;adegan('G2',e+.20)
MMH=t;adegan('G3',1.55,1.,1.06)
# H: rumah bapak
e=omong('N8a',t+.08)-t;adegan('H1',e+.18,1.,1.04)
ev('sendok',0);e=omong('N8b',t+.08)-t;adegan('H2',e+.62,1.,1.05)
ev('piring',.05);e=omong('N8c',t+.12)-t;tj(.12,.07);NBH=t;adegan('H3',e+1.05,1.,1.05)
# I: bintang lima
WK['I1']=mulai('N9a','bintang')+.05;[ev('tepuk',WK['I1']+.10+.30*i) for i in range(2)];e=omong('N9a',t+.08)-t;adegan('I1',e+.15,1.,1.04)
BTG=t;s=mulai('N9b','baru');BT=[t+s+.08+.22*i for i in range(5)];[ev('ting%d'%i,q-t) for i,q in enumerate(BT)];e=omong('N9b',t+.08)-t;adegan('I2',e+.60,1.,1.12)
# J: daftar ojol
JOL=t;ev('jreng',mulai('N10','ojol')+.05,.5);e=omong('N10',t+.10)-t;tj(.02,.05);adegan('J1',e+.30,1.,1.06)
# K: orderan pertama
e=omong('N11a',t+.10)-t;KRT=t+e+.12;ev('notif',e+.12);e=omong('N11b',t+e+.34)-t;adegan('K1',e+.35,1.,1.05)
# L: penutup 5 detik tanpa omongan
AKH=t;LWT=t+.95;ev('lewat',LWT-t-PKL);adegan('L1',2.05,1.,1.02);KGT=t
adegan('L2',.95,1.,1.05);adegan('L3',1.05,1.,1.04);JKR=t;ev('jangkrik',.12);adegan('L4',.95,1.,1.05)
LN={s[0]:s[2] for s in SH};RM['C1']=[(0,3.25),(LN['C1']*.82,.25),(LN['C1'],.0)];TOT=t;S0={s[0]:s[1] for s in SH};LWT-=AKH
if FR=='waktu':
    N.pop('C1',0);json.dump(N,open(HERE+'jumlah.json','w'));json.dump({k:round(v,3) for k,v in WK.items()},open(HERE+'waktu.json','w'))
    print('TOTAL',round(TOT,2),'gambar',sum(N.values()));print([(s[0],round(s[1],2),round(s[2],2),N.get(s[0])) for s in SH]);print(WK);sys.exit()

# ---------- urutan adegan Salaman ----------
RM={}
# A: tangan maju, ternyata gorengan
e=omong('N1a',t+.10)-t;adegan('A1',e+.14,1.,1.05)
e=omong('N1b',t+.10)-t;ev('naik',.15,.5);adegan('A2',e+.22,1.,1.06)
WK['A3']=mulai('N1c','ngambil')+.05;ev('ambil',WK['A3']+.05);ev('kriuk',WK['A3']+1.02);e=omong('N1c',t+.10)-t;adegan('A3',e+.20,1.,1.05)
e=omong('N1d',t+.12)-t;tj(.12,.05);adegan('A4',e+.55,1.,1.10)
# B: biasanya / bukan gitu
e=omong('N2',t+.10)-t;ev('garuk',mulai('N2','garuk')+.1);adegan('B1',e+.15,1.,1.04)
MUN=t;ev('mundur',.12);e=omong('N3',t+.10)-t;adegan('C1',e+.12);MUN2=t
tj(mulai('N3b','udah')+.08,.07);ev('naik',.12,.6);e=omong('N3b',t+.10)-t;adegan('C2',e+.25,1.,1.06)
# D: cari tangan lain
e=omong('N4a',t+.10)-t;WK['D1']=e+.20;ev('putar',WK['D1']+.05);e=omong('N4b',t+e+.32)-t;adegan('D1',e+.30)
# E: dia bingung, tapi nyalamin balik
ev('tepuk',.06);ev('pop',.45,.7);e=omong('N5a',t+.10)-t;adegan('E1',e+.35,1.,1.06)
e=omong('N5b',t+.10)-t;adegan('E2',e+.08,1.,1.05)
ev('tepuk',.10);e=omong('N5c',t+.10)-t;tj(.12,.05);adegan('E3',e+.30,1.,1.04)
# F: sebelahnya
WK['F1']=mulai('N6a','salamin');ev('tepuk',WK['F1']+.12);e=omong('N6a',t+.08)-t;adegan('F1',e+.10,1.,1.04)
ev('tepuk',.30);e=omong('N6b',t+.08)-t;adegan('F2',e+.32,1.,1.05)
# G: ngantri
e=omong('N7a',t+.10)-t;tj(mulai('N7a','ngantri')+.08,.05);adegan('G1',e+.35,1.,1.06)
WK['G2']=mulai('N7b','acara')+.05;[ev('pop',WK['G2']+.22*i,.6) for i in range(3)];e=omong('N7b',t+.10)-t;adegan('G2',e+.40,1.,1.05)
# H: tenda & amplop
WK['H1']=mulai('N8a','tenda')-.05;ev('jatuh',WK['H1']+.10);tj(WK['H1']+.10,.09);e=omong('N8a',t+.10)-t;adegan('H1',e+.45)
WK['H2']=mulai('N8b','amplop')-.10;ev('kertas',WK['H2']);e=omong('N8b',t+.10)-t;adegan('H2',e+.35,1.,1.05)
# I: nangis
e=omong('N9a',t+.12)-t;adegan('I1',e+.30,1.,1.07)
e=omong('N9b',t+.15)-t;[ev('tepuk',e+.02+.34*i,.8) for i in range(3)];WK['I2']=e+.02;adegan('I2',e+1.10,1.,1.05)
# J: bapak yang tadi
e=omong('N10a',t+.10)-t;adegan('J1',e+.18,1.,1.03)
WK['J2']=mulai('N10b','bapak');tj(WK['J2']+.10,.08);ev('jreng2',WK['J2']+.05);e=omong('N10b',t+.10)-t;adegan('J2',e+.30,1.,1.07)
# K: beneran salaman
e=omong('N11a',t+.10)-t;ev('naik',.35,.5);adegan('K1',e+.28,1.,1.05)
e=omong('N11b',t+.10)-t;adegan('K2',e+.25,1.,1.10)
# L: penutup 5 detik tanpa omongan
AKH=t;ev('ambil',1.05);adegan('L1',1.70,1.,1.05);ev('kriuk',.18);adegan('L2',1.10,1.,1.05);ev('jangkrik',.05);adegan('L3',.95,1.,1.08);ev('kriuk',.62,.6);ev('jangkrik',1.0,.9);adegan('L4',1.65,1.,1.05)
LN={s[0]:s[2] for s in SH};RM['C1']=[(0,LN['B1']),(LN['C1']*.82,.12),(LN['C1'],.0)];TOT=t;S0={s[0]:s[1] for s in SH}
if FR=='waktu':
    N.pop('C1',0);json.dump(N,open(HERE+'jumlah.json','w'));json.dump({k:round(v,3) for k,v in WK.items()},open(HERE+'waktu.json','w'))
    print('TOTAL',round(TOT,2),'gambar',sum(N.values()));print([(s[0],round(s[1],2),round(s[2],2),N.get(s[0])) for s in SH]);print(WK);sys.exit()

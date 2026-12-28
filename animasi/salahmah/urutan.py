# ---------- urutan adegan Salah Mah ----------
RM={}
# A: keceplosan
ev('bip',.12);ev('bip',.38,.7);ev('struk',.55);e=omong('N1a',t+.10)-t;adegan('A1',e+.10,1.,1.05)
tj(.06,.09);e=omong('N1b',t+.06)-t;adegan('A2',e+.22,1.,1.06)
e=omong('N1c',t+.22)-t;adegan('A3',e+.42,1.,1.09)
# B C: biasanya / bukan gitu
e=omong('N2',t+.10)-t;adegan('B1',e+.15,1.,1.03)
MUN=t;ev('mundur',.12);e=omong('N3',t+.10)-t;adegan('C1',e+.12);MUN2=t
ev('pop',.22,.6);e=omong('N3b',t+.10)-t;adegan('C2',e+.32,1.,1.07)
# D: salim
ev('naik',.12,.6);e=omong('N4a',t+.10)-t;adegan('D1',e+.15,1.,1.05)
ev('pop',.30,.7);e=omong('N4b',t+.10)-t;adegan('D2',e+.18,1.,1.07)
ev('naik',.08,.5);ev('tepuk',.98,.7);e=omong('N4c',t+.10)-t;adegan('D3',e+.35,1.,1.05)
# E: uang jajan
ev('naik',.15,.5);e=omong('N5a',t+.10)-t;adegan('E1',e+.12,1.,1.05)
ev('koin',.70);e=omong('N5b',t+.10)-t;adegan('E2',e+.12,1.,1.05)
ev('struk',.14);e=omong('N5c',t+.10)-t;adegan('E3',e+.30,1.,1.05)
# F: pamit main
ev('bel',.35);e=omong('N6a',t+.10)-t;adegan('F1',e+.10,1.,1.04)
ev('naik',.12,.6);e=omong('N6b',t+.10)-t;tj(.32,.05);adegan('F2',e+.15,1.,1.05)
ev('tepuk',.55,.5);e=omong('N6c',t+.10)-t;adegan('F3',e+.25,1.,1.07)
# G: bapak ikut
s=mulai('N7','emang');omong('N7',t+.10);adegan('G1',s+.04,1.,1.07)
ev('pop',.22,.6);adegan('G2',D('N7')-s+.06+.22,1.,1.05)
ev('tepuk',.42,.7);e=omong('N8',t+.10)-t;adegan('G3',e+.60,1.,1.06)
# H: sekolah
BSK=t;ev('ting0',.05,.8);ev('ting2',.20,.8);e=omong('N9a',t+.12)-t;adegan('H1',e+.15,1.,1.04)
ev('struk',.45,.7);e=omong('N9b',t+.10)-t;adegan('H2',e+.40,1.,1.06)
# Z: penutup tanpa narasi
AKH=t;ev('banting',.08);adegan('Z1',1.45,1.,1.10)
ev('putar',.04,.5);ev('kursi',1.02,.9);adegan('Z2',1.10,1.,1.06)
ev('lari',.0,1.8);ev('sandal',.0,1.7);ev('napas',.2,1.3);[ev('naik',.25+.48*i,.5) for i in range(5)];adegan('Z3',2.45,1.,1.03)
ev('lari',.0,1.);ev('sandal',.0,1.);adegan('Z4',2.05,1.,1.05)
ev('tepuk',.85,.5);ev('jangkrik',1.0);adegan('Z5',2.25,1.,1.09)
LN={s[0]:s[2] for s in SH};RM['C1']=[(0,2.75),(LN['C1']*.82,.25),(LN['C1'],.0)];TOT=t;S0={s[0]:s[1] for s in SH}
if FR=='waktu':
    N.pop('C1',0);json.dump(N,open(HERE+'jumlah.json','w'));json.dump({k:round(v,3) for k,v in WK.items()},open(HERE+'waktu.json','w'))
    print('TOTAL',round(TOT,2),'gambar',sum(N.values()));print([(s[0],round(s[1],2),round(s[2],2),N.get(s[0])) for s in SH]);sys.exit()

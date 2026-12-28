# ---------- urutan adegan Jalan Mundur ----------
RM={}
e=omong('N1a',t+.10)-t;adegan('A1',e+.20,1.,1.04)
e=omong('N1b',t+.10)-t;adegan('A2',e+.18,1.,1.05)
e=omong('N1c',t+.14)-t;tj(.02,.07);ev('pop',.03,.6);adegan('A3',e+.55,1.,1.10)
e=omong('N2a',t+.10)-t;WK['B1']=e+.12;ev('naik',e+.15,.8);e=omong('N2b',t+e+.20)-t;adegan('B1',e+.15,1.,1.03)
MUN=t;ev('mundur',.12);e=omong('N3',t+.10)-t;adegan('C1',e+.12);MUN2=t
tj(mulai('N3b','mundur')+.08,.07);e=omong('N3b',t+.12)-t;adegan('C2',e+.25,1.,1.05)
ev('mundur',1.0,.6);e=omong('N4',t+.10)-t;adegan('D1',e+.25,1.,1.04)
# E: masih ngeliatin
e=omong('N5a',t+.10)-t;adegan('E1',e+.20,1.,1.05)
e=omong('N5b',t+.10)-t;tj(.05,.05);adegan('E2',e+.45,1.,1.07)
# F: tukang sayur
WK['F1']=mulai('N6a','balikin')+.10;ev('kresek',WK['F1'],.8);e=omong('N6a',t+.10)-t;adegan('F1',e+.20,1.,1.04)
WK['F2']=mulai('N6b','ambil')+.10;ev('kertas',WK['F2']);e=omong('N6b',t+.10)-t;adegan('F2',e+.45,1.,1.06)
# G: Bu RT
WK['G1']=mulai('N7a','dadah')+.02;e=omong('N7a',t+.10)-t;adegan('G1',e+.15,1.,1.04)
e=omong('N7b',t+.10)-t;ev('pop',.38,.6);adegan('G2',e+.45,1.,1.06)
# H: ojol
e=omong('N8a',t+.10)-t;adegan('H1',e+.18,1.,1.04)
s=mulai('N8b','cabut')-.05;CBT=[t+s+.24*i for i in range(5)];[ev('ting%d'%(4-i),q-t) for i,q in enumerate(CBT)];WK['H2']=s;e=omong('N8b',t+.10)-t;adegan('H2',e+.65,1.,1.07)
# I: dikit lagi
e=omong('N9',t+.10)-t;adegan('I1',e+.18)
e=omong('N10a',t+.14)-t;adegan('I2',e+.40,1.,1.08)
e=omong('N10b',t+.10)-t;adegan('I3',e+.12);AKH=t
# L: penutup tanpa omongan
ev('bruk',0);tj(0,.07);adegan('L1',.90);adegan('L2',1.55,1.,1.05);ev('jangkrik',.05);adegan('L3',.80,1.05,1.07);ev('geser',.1);ev('geser',.65);adegan('L4',1.25);ev('jangkrik',.35,.9);adegan('L5',1.60,1.,1.02)
LN={s[0]:s[2] for s in SH};RM['C1']=[(0,LN['B1']),(LN['C1']*.82,.05),(LN['C1'],.0)];TOT=t;S0={s[0]:s[1] for s in SH}
if FR=='waktu':
    N.pop('C1',0);json.dump(N,open(HERE+'jumlah.json','w'));json.dump({k:round(v,3) for k,v in WK.items()},open(HERE+'waktu.json','w'))
    print('TOTAL',round(TOT,2),'gambar',sum(N.values()));print([(s[0],round(s[1],2),round(s[2],2),N.get(s[0])) for s in SH]);print(WK);sys.exit()

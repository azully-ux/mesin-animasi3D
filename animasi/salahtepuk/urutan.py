# ---------- urutan adegan Salah Nepuk Pundak ----------
RM={}
def tpk(s,n=2,j=.24,g=1.):[ev('tepuk',s+j*i,g) for i in range(n)]
# A: salah tepuk
WK['A1']=mulai('N1a','nepuk')+.05;tpk(WK['A1']+.12);e=omong('N1a',t+.10)-t;adegan('A1',e+.12,1.,1.05)
ev('naik',.10,.5);e=omong('N1b',t+.10)-t;tj(mulai('N1b','orang')+.08,.06);adegan('A2',e+.18,1.,1.06)
e=omong('N1c',t+.12)-t;tj(.05,.05);adegan('A3',e+.40,1.,1.10)
# B: biasanya / bukan gitu
WK['B1']=1.95;ev('naik',2.55,.6);e=omong('N2a',t+.10)-t;e=omong('N2b',t+e+.22)-t;adegan('B1',e+.15,1.,1.03)
MUN=t;ev('mundur',.12);e=omong('N3',t+.10)-t;adegan('C1',e+.12);MUN2=t
WK['C2']=mulai('N3b','pundaknya');tpk(WK['C2']+.12,1);e=omong('N3b',t+.10)-t;tj(WK['C2']+.10,.07);adegan('C2',e+.25,1.,1.07)
# D: ke mana aja lu
e=omong('N4a',t+.08)-t;adegan('D1',e+.14,1.,1.05)
ev('tepuk',.22,1.2);tpk(.62,2);e=omong('N4b',t+.10)-t;adegan('D2',e+.40,1.,1.05)
# E: mikir, nggak enak, meluk
ev('pop',.35,.7);ev('pop',.62,.5);e=omong('N5a',t+.10)-t;adegan('E1',e+.22,1.,1.07)
e=omong('N5b',t+.10)-t;adegan('E2',e+.20,1.,1.05)
ev('garuk',.45);e=omong('N5c',t+.10)-t;adegan('E3',e+.25,1.,1.08)
ev('tepuk',.42,1.);tpk(1.05,3,.28,.7);e=omong('N5d',t+.10)-t;adegan('E4',e+.35,1.,1.05)
# F: nama
e=omong('N6a',t+.10)-t;adegan('F1',e+.10,1.,1.05)
BRH=t;e=omong('N6b',t+.08)-t;WK['F2']=e+.18;ev('jreng2',WK['F2']);e=omong('N6c',t+e+.26)-t;tj(WK['F2']+.10,.10);adegan('F2',e+.28,1.,1.05);BRH2=t
[ev('tepuk',.35+.52*i,.45) for i in range(3)];e=omong('N6d',t+.10)-t;adegan('F3',e+.25,1.,1.04)
# G: temen asli
e=omong('N7a',t+.10)-t;adegan('G1',e+.12,1.,1.06)
WK['G2']=.30;ev('putar',.25);e=omong('N7b',t+.10)-t;adegan('G2',e+.28,1.,1.05)
# H: bakso
e=omong('N8a',t+.10)-t;e=omong('N8b',t+e+.20)-t;adegan('H1',e+.20,1.,1.05)
ev('sendok',.0,.7);e=omong('N8c',t+.08)-t;adegan('H2',e+.20,1.,1.10)
WK['H3']=mulai('N8d','nggak');ev('geser',WK['H3']-.10);e=omong('N8d',t+.10)-t;adegan('H3',e+.18,1.,1.04)
e=omong('N8e',t+.14)-t;adegan('H4',e+.55,1.,1.12)
# I: ibunya
e=omong('N9a',t+.10)-t;e=omong('N9b',t+e+.20)-t;adegan('I1',e+.18,1.,1.04)
ev('pop',.40,.6);e=omong('N9c',t+.10)-t;adegan('I2',e+.22,1.,1.09)
WK['I3']=mulai('N9d','ikut');ev('tepuk',WK['I3']+.02,.8);e=omong('N9d',t+.10)-t;adegan('I3',e+.35,1.,1.05)
WK['I4']=mulai('N10','dimarahin');tj(WK['I4']+.08,.06);[ev('tepuk',WK['I4']+.42*i,.5) for i in range(4)];e=omong('N10',t+.10)-t;adegan('I4',e+.25,1.,1.04)
# J: album
ev('kertas',.70);e=omong('N11a',t+.10)-t;adegan('J1',e+.18,1.,1.05)
WK['J2']=mulai('N11b','ini');ev('tepuk',WK['J2']+.05,.7);e=omong('N11b',t+.10)-t;adegan('J2',e+.15,1.,1.10)
WK['J3']=mulai('N11c','anak');tj(WK['J3']+.10,.06);e=omong('N11c',t+.10)-t;adegan('J3',e+.50,1.,1.07)
# K: tembok
WK['K1']=mulai('N12','garis');ev('garuk',WK['K1'],.8);e=omong('N12',t+.10)-t;adegan('K1',e+.25,1.,1.05)
# L: lebaran
JPR=t+mulai('N13a','foto')+.45;ev('jepret',JPR-t);e=omong('N13a',t+.10)-t;adegan('L1',e+.22,1.,1.04)
JPR2=t+.95;ev('jepret',.95);e=omong('N13b',t+.10)-t;adegan('L2',e+.45,1.,1.09)
# M: temen asli
MSH=t;ev('burung',.15,.8);e=omong('N14a',t+.12)-t;adegan('M1',e+.25,1.,1.04)
ev('burung',.55);e=omong('N14b',t+.10)-t;adegan('M2',e+.65,1.,1.08)
# Z: penutup 5 detik tanpa omongan
AKH=t;tpk(.78,2);adegan('Z1',1.25,1.,1.04);adegan('Z2',1.10,1.,1.05);ev('pop',.25,.5);ev('jangkrik',.10);adegan('Z3',1.25,1.,1.10);ev('tepuk',.50,1.);tpk(.95,2,.28,.7);ev('burung',1.15,.7);adegan('Z4',1.75,1.,1.05)
LN={s[0]:s[2] for s in SH};RM['C1']=[(0,LN['B1']),(LN['C1']*.82,.12),(LN['C1'],.0)];TOT=t;S0={s[0]:s[1] for s in SH}
if FR=='waktu':
    N.pop('C1',0);json.dump(N,open(HERE+'jumlah.json','w'));json.dump({k:round(v,3) for k,v in WK.items()},open(HERE+'waktu.json','w'))
    print('TOTAL',round(TOT,2),'gambar',sum(N.values()));print([(s[0],round(s[1],2),round(s[2],2),N.get(s[0])) for s in SH]);print(WK);sys.exit()

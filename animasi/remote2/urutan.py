# ---------- urutan adegan Part 2 ----------
RM={}
def tetap(k,n,L,*p):
    m=(n-1)/24;N[k]=n;p=[q for q in p if q[0]<L-.05];RM[k]=[(0,0)]+list(p)+[(L,min(m,(p[-1][1]+L-p[-1][0]) if p else (L if L<=m else m)))]
# A0: komentar "C" bermunculan
omong('N1',t+.30);KM=[.12,.50,.88,1.26,1.64,2.02,2.34,2.50,2.65,2.78,2.90,3.00,3.09]
[ev('pop',q,.8+.04*i) for i,q in enumerate(KM)];s=2.05;omong('N2',t+s);LARI=s+mulai('N2','kamu');ev('wus',LARI-.10);tj(LARI-.02,.12);adegan('A0',LARI+.28,1.,1.03)
# A1: lari keluar; A2: temen melongo
CB.append((t,1));ev('lari',0,1);adegan('A1',1.45);LRI=t-1.45
WK['A2']=.28;e=omong('T1',t+.28)-t;ev('lari',0,.45);adegan('A2',e+.30)
# A3: kenapa lari
CB.append((t,1));ev('lari',0,.8);e=omong('N3',t+.12)-t;adegan('A3',e+.12)
KN0=t;ev('jreng',0);tj(0,.08);e=omong('N4',t+.12)-t;adegan('A3b',e+.12,1.,1.10);ev('jreng',0,.8);tj(0,.06);e=omong('N5',t+.08)-t;adegan('A3c',e+.18,1.,1.10);KN1=t
ev('tik',0);e=omong('N6',t+.10)-t;e=omong('N7',t+e+.15)-t;adegan('A3d',e+.18,1.,1.12)
# A4: sendal copot
ev('lari',0,1);e=omong('N8',t+.10)-t;WK['A4']=mulai('N8','copot')+.02;ev('copot',WK['A4']);tj(WK['A4'],.06);adegan('A4',e+.35)
e=omong('N9',t+.10)-t;ev('sendal',.15,.8);ev('ambil',e-.05);adegan('A5',e+.25)
# A6: truk! lalu semua berhenti
ev('tin',.10);ev('rem',.55,.8);L=1.30;BEKU=t+L;adegan('A6',L,1.,1.);ev('beku',0);DIAM.append([t-1.4,0])
e=omong('N10',t+.45)-t;adegan('A7',e+.22,1.,1.05);e=omong('N11',t+.03)-t;tj(.03,.06);adegan('A7b',e+.95,1.,1.08)
DIAM[-1][1]=t;e=omong('N12',t+.12)-t;ev('mati',e-.35);e=omong('N13',t+e+.25)-t;adegan('A8',e+.40,1.,1.05)
# B: Mamah
MB=t;ev('sandal',0,.8);K1=1.55;e=omong('K1',t+K1)-t;adegan('B1',e+.35,1.,1.03)
WK['B2a']=.12;e=omong('M1',t+.12)-t;WK['B2b']=e+.30;e=omong('M2',t+e+.30)-t;WK['B2c']=e+.28;e=omong('M3',t+e+.28)-t;adegan('B2',e+.25,1.,1.05)
WK['B3']=.15;e=omong('M4',t+.15)-t;adegan('B3',e+.35,1.,1.05)
e=omong('N14',t+.12)-t;ev('ting',mulai('N14','juga')+.12);adegan('C1',e+.40,1.,1.05)
WK['C2']=0;e=omong('N15',t+.05)-t;e=omong('N16',t+e+.18)-t;adegan('C1b',e+.25,1.,1.08)
KIL=t;ev('mundur',0);WK['C2']=.30;e=omong('K2',t+.30)-t;adegan('C2',e+.40,1.,1.03)
WK['C3a']=.10;e=omong('M5',t+.10)-t;WK['C3b']=e+.22;e=omong('M6',t+e+.22)-t;ev('plak',e+.10);adegan('C3',e+.75,1.,1.05);KIL2=t
# D: selamat
ev('mundur',0,.7);WK['D1']=.45;ev('klik',.45);BEKU2=t+.50;ev('truklewat',.42);L=2.1;adegan('D1',L,1.,1.02);SLM=t
e=omong('N17',t+.05)-t;adegan('D1b',e+.35)
WK['D2']=.12;e=omong('M7',t+.12)-t;WK['D2e']=e+.05;ev('sandal',e+.35,.8);adegan('D2',e+1.5)
# E: tunggu...
e=omong('N18',t+.10)-t;WK['E1']=e+.28;DIAM.append([t+e+.2,0]);e=omong('N19',t+e+.30)-t;adegan('E1',e+.45,1.,1.05)
KN2=t;ev('jreng',mulai('N20','dapur')+.05);e=omong('N20',t+.08)-t;adegan('E1b',e+.30,1.,1.12);KN3=t
ev('wus',0);WK['E2']=.55;e=omong('K3',t+.62)-t;e=omong('K4',t+e+.35)-t;adegan('E2',e+.45,1.,1.05)
DIAM[-1][1]=t;TEG=t;CB.append((t,1));ev('lari',0,1);e=omong('N21',t+.08)-t;adegan('E3',e+.55)
ev('gas',0);WK['E4']=mulai('N22','nyalain')+.12;e=omong('N22',t+.12)-t;adegan('E4',e+.35,1.,1.06)
ev('tik',0);e=omong('N23',t+.10)-t;adegan('E5',e+.25,1.,1.10)
ev('gas',0);e=omong('N24',t+.12)-t;adegan('E6',e+.35,1.,1.06)
# F: pilihan
PIL=[];PL0=t;s=.15
for k in('N25','N26','N27'):PIL.append(t+s);ev('pop',s);s=omong(k,t+s)-t+.32
KOMEN=t+s;s=omong('N28',t+s)-t+.28;NM=t+s;s=omong('N29',t+s)-t+.25;SUB=t+s;ev('klik',s+D('N30')*.3);s=omong('N30',t+s)-t;adegan('F1',s+.85,1.04,1.10)
LN={s[0]:s[2] for s in SH};GAMBAR={'F1':'E6'}   # latar pilihan = gambar terakhir E6
TOT=t;S0={s[0]:s[1] for s in SH}
if FR=='waktu':
    N.pop('F1',0);[N.__setitem__(k,1) for k in('A3b','A3c','E1b')];json.dump(N,open(HERE+'jumlah.json','w'));json.dump({k:round(v,3) for k,v in {**WK,'LARI':LARI}.items()},open(HERE+'waktu.json','w'))
    print('TOTAL',round(TOT,2),'gambar',sum(N.values()));[print(s[0],round(s[1],2),round(s[2],2),N.get(s[0])) for s in SH];print(WK);sys.exit()

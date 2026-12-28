# ---------- urutan adegan Part 3 (tamat) ----------
RM={};X0={}
O_=lambda k,s:omong(k,t+s)-t
# A: panik
omong('N1',t+.22);GL0=2.6;KM=[.10,.80]+[1.35+.045*(i//2*2)+.02*(i%2) for i in range(63)];[ev('pop',q,.8 if i<2 else .40) for i,q in enumerate(KM) if i<2 or (i%4==0 and i<26)]
O_('N2',2.75);LARI=t+7.0;ev('wus',LARI-.08);tj(LARI-.02,.12);adegan('A0',LARI-t+.25,1.,1.06)
WK['A1']=.10;adegan('A1',O_('K1',.10)+.15,1.,1.06)
CB.append((t,1));ev('lari',.25,.7);adegan('A2',O_('N3',.08)+.22)
CB.append((t,1));ev('lari',0,1);WK['A3']=.12;adegan('A3',O_('M1',.12)+.15)
ev('gas',0);adegan('A4',O_('N4',.08)+.12,1.,1.08)
CB.append((t,1));ev('lari',0,1);adegan('A5',O_('N5',.06)+.30)
AMAN=t;adegan('A6',O_('N6',.25)+.30,1.,1.05)
e=O_('N7',.12);WK['B0']=e+.18;ev('jreng',e+.10,.7);adegan('B0',O_('K2',e+.18)+.18,1.,1.08)
# B: Oyen & temen
ev('gas',0,.8);adegan('B1',O_('N8',.12)+.18,1.,1.04);ev('tik',-.4);adegan('B2',O_('N9',.05)+.22,1.,1.08)
ev('motor',0);e=O_('N10',.15);WK['B3']=e+.12;ev('rem',.55,.5);adegan('B3',O_('T1',e+.12)+.12)
WK['B4']=.08;ev('lari',.3,.8);adegan('B4',O_('T2',.08)+.10)
CB.append((t,1));ev('lari',0,1);e=O_('N11',.05);WK['B5']=e+.05;adegan('B5',O_('K3',e+.05)+.15)
# C: ctek -> klik
DIAM.append([t-.05,0]);ev('gas',0);ev('detak',0);adegan('C1',O_('N12',.12)+.35,1.,1.10)
WK['C2']=mulai('N13','tombolnya')+.05;ev('ctek',WK['C2']);ev('api',WK['C2']+.10);e=O_('N13',.05);BLK=t+.4;adegan('C2',max(e,WK['C2']+.75)+.10,1.,1.03)
BEKU=t+.32;ev('klik',.28);ev('beku',.32);adegan('C3',.95,1.,1.04)
DIAM[-1][1]=t+.4;adegan('C4',O_('N14',.10)+.55)
e=O_('N15',.10);adegan('C5',O_('N16',e+.25)+.20,1.,1.12)
KIL=t;ev('mundur',0);e=O_('N17',.25);adegan('B6',e+.25,1.,1.10);KIL2=t
ev('mundur',0,.6);WK['D0']=.15;adegan('D0',O_('M2',.15)+.20,1.,1.04)
ev('mati',.9,.7);HIT=t+.9;adegan('D0b',O_('N18',.08)+.12,1.,1.08)
WK['D0c']=.05;adegan('D0c',O_('M3',.05)+.08,1.,1.05)
# D: sepuluh detik
CB.append((t,1));ev('cabut',.62);adegan('D1',O_('N19',.05)+.12)
CB.append((t,1));ev('tutup',1.05);adegan('D2',O_('N20',.05)+.10)
CB.append((t,1));ev('jendela',.35);adegan('D3',O_('N21',.05)+.10)
CB.append((t,1));ev('lari',0,.8);adegan('D4',O_('N22',.05)+.30)
CB.append((t,1));ev('geser',.2);adegan('D5',O_('N23',.05)+.15)
CD=[];CB.append((t,1));s=.10
for k in('N24','N25','N26'):CD.append(t+s);ev('tikk',s);WK['c'+k]=s;s=O_(k,s)+.22
WK['D6']=s+.02;ev('klik',s+.02);adegan('D6',s+.25,1.,1.10);BEKU2=t-.20
DIAM.append([t,0]);adegan('E0',O_('N27',.15)+.25,1.,1.10);adegan('E1',O_('N28',.10)+.95,1.,1.10)
GUB=t+.62;ev('gubrak',.62);adegan('E2a',1.25)
WK['E2']=.10;e=O_('T3',.10);adegan('E2b',O_('N29',e+.25)+.25,1.,1.04);DIAM[-1][1]=t-.1
# E: penutup besar
adegan('E3a',O_('N30',.15)+.22,1.,1.06);ev('meong',.75,.8);adegan('E3b',O_('N31',.08)+.45,1.,1.06);adegan('E3c',O_('N32',.08)+.40,1.,1.06)
ev('kilau',.55);adegan('E4',O_('N33',.10)+.75,1.,1.04)
e=O_('N34',.15);WK['E5']=e-.75;ev('kembang',WK['E5']);adegan('E5',O_('N35',e+.45)+1.5,1.,1.05)
# F: besok
PAGI=t;adegan('F1',O_('N36',.25)+.20,1.,1.05);adegan('F1b',O_('N37',.08)+.25,1.,1.06)
e=O_('N38',.10);WK['F2k']=e+.20;e=O_('K4',e+.20);WK['F2t']=e+.15;e=O_('T4',e+.15);WK['F2s']=e+.02;ev('tos',e+.04);adegan('F2',e+.65,1.,1.04)
WK['F3a']=.25;adegan('F3a',O_('M4',.25)+.30,1.,1.06);WK['F3b']=.20;adegan('F3b',O_('K5',.20)+.35,1.,1.08)
WK['F3c']=.10;e=O_('M5',.10);WK['F3d']=e+.35;ev('jreng',e+.30,.6);adegan('F3c',O_('M6',e+.35)+.20,1.,1.06)
CB.append((t,1));WK['F3k']=.05;ev('lari',.35,1);adegan('F3d',O_('K6',.05)+.20)
WK['F3e']=.35;adegan('F3e',O_('M7',.35)+.75,1.,1.08)
# G: tamat
TMT=t+.12;ev('jreng2',.10);s=O_('N39',.12)+.75;NM=t+s;s=O_('N40',s)+.35;TNY=t+s;s=O_('N41',s)+.25;KOMEN=t+s;s=O_('N42',s)+.25;SUB=t+s;ev('klik',s+D('N43')*.3);adegan('G1',O_('N43',s)+1.6,1.,1.06)
LN={s[0]:s[2] for s in SH};TOT=t;S0={s[0]:s[1] for s in SH}
if FR=='waktu':
    json.dump({k:float(D(k)) for k in TX},open(HERE+'durasi.json','w'));N.pop('B6');N['G1']=48;json.dump(N,open(HERE+'jumlah.json','w'));json.dump({k:round(v,3) for k,v in WK.items()},open(HERE+'waktu.json','w'))
    print('TOTAL',round(TOT,2),'gambar',sum(N.values()));print(' '.join(f'{s[0]}:{s[1]:.1f}/{s[2]:.2f}' for s in SH));sys.exit()

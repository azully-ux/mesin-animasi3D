# ---------- urutan adegan Anak Tetangga ----------
def O_(k,s):WK[k]=round(s,3);return omong(k,t+s)-t
def sela(k,kt,a,z=(1.,1.04),lagi=0.):   # suara k dipotong ke adegan berikut tepat di kata kt
    q=WK[k]+mulai(k,kt)-.04;WK[k+'_2']=round(WK[k]-q,3);adegan(a,q,*z);return WK[k+'_2']+D(k)
# A: pagi
ev('gorden',.02);ev('wus',.0);O_('M1',.20);e=sela('M1','jam','A1',(1.,1.07));CB.append((t,1));ev('surga',0);ev('sapu',.1);adegan('A2',e+.45,1.,1.08)
adegan('A3',O_('K1',.25)+.30,1.,1.06)
ev('surga',0,.7);adegan('A4',O_('N1',.10)+.12,1.,1.10);ev('ting',.35);NMR=t+.30;ev('jreng',.28,.5);adegan('A5',O_('N2',.20)+.40,1.,1.06)
# B: dibandingin
NL=t;O_('N3',.12);e=sela('N3','rio','B1');NL2=t;ev('jreng',0,.5);adegan('B1b',O_('M2',e+.08)+.15,1.,1.05)
ev('piring',.1,.8);O_('N4',.10);adegan('B2',O_('N4',.10)+.10) if 0 else adegan('B2',WK['N4']+D('N4')+.08,1.,1.05);CB.append((t,1));adegan('B2b',O_('M3',.12)+.15,1.,1.05)
ev('napas',.05);adegan('B3',O_('N5',.35)+.12,1.,1.08);ev('wus',0);adegan('B3b',O_('M4',.18)+.45,1.,1.03)
adegan('B4',O_('K2',.45)+.40,1.,1.10)
# C: disuruh
SORE=t;ev('jalan',.0,.7);e=O_('N6',.15);WK['C1']=round(e+.02,3);adegan('C1',O_('M5',e+.10)+.25,1.,1.04)
ev('jalan',0);adegan('D0',1.45,1.,1.05)
# D: di depan pintu
WK['D1']=.62;DIAM.append([t+.62,0]);ev('gebrak',.60,.8);adegan('D1',O_('L1',.62)+.35,1.,1.05)
WK['N7k']=round(.15+mulai('N7','anak'),3);WK['N7m']=round(.15+mulai('N7','kamu'),3);ev('jreng',WK['N7m'],.8);adegan('D2',O_('N7',.15)+.70,1.,1.10)
ev('pintu',.12);adegan('D3',O_('R1',.95)+.30,1.,1.04)
adegan('D5',O_('K3',.40)+.45,1.,1.06);DIAM[-1][1]=t+.75;WK['D6']=.75;ev('ketawa',.75);adegan('D6',2.3,1.,1.03)
# E: teras
ev('kriuk',.30);ev('kriuk',1.0,.8);adegan('E1',1.7,1.,1.04)
O_('M6',.15);e=sela('M6','saya','E2');adegan('E3',e+.35,1.,1.08);adegan('E2b',O_('L2',.10)+.20,1.,1.04)
O_('N8',.25);adegan('E4',O_('N9',WK['N8']+D('N8')+.25)+.75,1.,1.10)
# F: pulang
ev('pintu',.02);adegan('F1',O_('K4',.45)+.35,1.,1.04);DIAM.append([t,0]);ev('jreng',.0,.6);adegan('F2',O_('M7',.10)+.20,1.,1.06)
ev('kriuk',.35);WK['F3']=.55;adegan('F3',O_('R2',1.15)+.35,1.,1.03);ev('jangkrik',.05);adegan('F4',1.45,1.,1.16);DIAM[-1][1]=t
G0=t;KOMEN=t+.12;O_('N10',.12);SUB=t+WK['N10']+D('N10')-.2;ev('jreng2',.02);ev('klik',WK['N10']+D('N10')+.35);adegan('G1',WK['N10']+D('N10')+1.6,1.,1.04)
RM=dict(A2=[(0,0),(1.96,1.58)],A4=[(0,0),(1.2,1.2),(3.83,2.72)],A5=[(0,0),(1.3,1.3),(3.05,2.18)],B3=[(0,0),(2.77,2.18)],D1=[(0,0),(1.2,1.2),(4.18,3.25)],D2=[(0,0),(.72,.37),(1.3,.95),(2.10,1.65),(2.5,2.05),(3.42,2.68)],E3=[(0,0),(1.4,1.4),(3.69,2.46)],E4=[(0,0),(2.51,2.43),(5.3,4.90)])   # shot draf yang diregang ke suara asli
GUB=S0_D1=next(s[1] for s in SH if s[0]=='D1')+WK['D1'];PZ.append((GUB,.08));TOT=t;S0={s[0]:s[1] for s in SH};LN={s[0]:s[2] for s in SH}
if FR=='waktu':
    json.dump({k:float(D(k)) for k in TX},open(HERE+'durasi.json','w'));N['G1']=48;json.dump(N,open(HERE+'jumlah.json','w'));json.dump({**{k:round(v,3) for k,v in WK.items()},'_d':{s[0]:round(s[2],3) for s in SH}},open(HERE+'waktu.json','w'))
    print('TOTAL',round(TOT,2),'gambar',sum(N.values()));print(' '.join(f'{s[0]}:{s[1]:.1f}/{s[2]:.2f}' for s in SH));sys.exit()

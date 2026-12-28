# ---------- urutan adegan Namanya Juga Anak Kecil ----------
BB=('A1','A2','A4','B1','B2','B3','C1','C2','C3','D4','D5','E1','F1','F2','F4','G2','H1','H1b','H2','I2','I3')
def O_(k,s):WK[k]=round(s,3);return omong(k,t+s)-t
def sela(k,kt,a,z=(1.,1.04)):   # suara k dipotong ke adegan berikut tepat di kata kt
    q=WK[k]+mulai(k,kt)-.04;WK[k+'_2']=round(WK[k]-q,3);adegan(a,q,*z);return WK[k+'_2']+D(k)
# A: robot & tamu
ev('ting',.05);e=O_('K1',.12);O_('N1',e+.12);adegan('A1',WK['N1']+D('N1')+.12,1.,1.08)
BEL=t;ev('bel',.0);e=O_('N2',.35);WK['buka']=round(e+.02,3);ev('pintu',e);adegan('A2',O_('R1',e+.45)+.15,1.,1.05);CB.append((t,1))
NL=t;ev('jreng',.10,.6);adegan('A3',O_('N3',.15)+.35,1.,1.06);adegan('A4',O_('T1',.10)+.25,1.,1.05)
# B: robot copot
WK['krek']=.42;KREK=t+.42;ev('krek',.40);adegan('B1',O_('T2',.95)+.30,1.,1.06);ev('jreng',0,.8);adegan('B2',O_('K2',.08)+.25,1.,1.10)
CT=[];CT.append(t+.15);adegan('B3',O_('R2',.22)+.35,1.,1.04);CB.append((t,1));B_ak=t
# C: HP berenang
adegan('C1',O_('K3',.20)+.25,1.,1.05);WK['plung']=.30;ev('plung',.28);ev('blup',.75,.7);adegan('C2',O_('T3',.80)+.35,1.,1.06)
CT.append(t+.15);adegan('C3',O_('R3',.20)+.30,1.,1.04);CB.append((t,-1))
# D: mabar
ev('klik',.3,.5);ev('klik',.55,.5);ev('klik',.7,.5);ev('klik',.95,.5);O_('N4',.10);e=sela('N4','dikit','D1',(1.,1.05));WK['cabut']=round(e+.02,3);CABUT=t+e+.02;ev('ctek',e);adegan('D2',e+.45,1.,1.05)
ev('mati',.0);adegan('D3',.85,1.,1.03);ev('jreng',0,.9);adegan('D4',O_('K4',.05)+.15,1.,1.14)
CT.append(t+.12);adegan('D5',O_('R4',.18)+.35,1.,1.04)
# E: sabar
E0=t;adegan('E1',O_('M1',.25)+.45,1.,1.08);CB.append((t,1));E_ak=t
# F: spidol
adegan('F1',O_('T4',.10)+.12,1.,1.04);adegan('F2',O_('R5',.06)+.40,1.,1.05)
WK['tutup']=.75;ev('pintu',.72,.8);adegan('F3',O_('N5',.20)+.25,1.,1.06)
WK['K5']=.18;O_('K5',.18);e=sela('K5','permanen','F4');ev('jreng',0,.9);PERM=t;adegan('F5',e+.75,1.,1.12);CB.append((t,1))
# G: pagi
G0_=t;adegan('G1',O_('N6',.15)+.45,1.,1.05);ev('jreng',0,1.);TERIAK=t+.06;adegan('G2',O_('R6',.06)+1.0,1.,1.06)
ev('jreng',.05,.6);adegan('G3',1.7,1.,1.14)
# H: kena batunya
H0=t;adegan('H1',O_('R7',.10)+.10,1.,1.04);adegan('H1b',O_('R8',.05)+.25,1.,1.05)
ev('seruput',.10);WK['kompak']=.95;O_('M2',.95);adegan('H2',O_('K6',.95)+.55,1.,1.07);H_ak=t
# I: Dodo balik lagi
ev('ketawa',.05);adegan('I1',1.35,1.,1.05);I0=t;adegan('I2',O_('K7',.30)+.20,1.,1.05);adegan('I3',O_('T5',.20)+.40,1.,1.08);ev('jreng',.0,.9);adegan('I4',.80,1.,1.22)
J0=t;KOMEN=t+.12;O_('N7',.12);SUB=t+WK['N7']+D('N7')-.2;ev('jreng2',.02);ev('klik',WK['N7']+D('N7')+.35);adegan('J1',WK['N7']+D('N7')+1.6,1.,1.04)
LAGU=[('siang',.02,KREK,1.6),('heboh',B_ak,CABUT,.8),('siang',E_ak,PERM,1.5),('heboh',G0_+.0,H0,.8),('siang',H_ak,I0,1.6),('siang',J0,t-.05,1.6)]
DIAM=[[KREK,B_ak]];RM={}
GUB=TERIAK;PZ+=[(KREK,.07),(PERM,.06)];TOT=t;S0={s[0]:s[1] for s in SH};LN={s[0]:s[2] for s in SH}
if FR=='waktu':
    json.dump({k:float(D(k)) for k in TX},open(HERE+'durasi.json','w'));N['J1']=48;json.dump(N,open(HERE+'jumlah.json','w'));json.dump({**{k:round(v,3) for k,v in WK.items()},'_d':{s[0]:round(s[2],3) for s in SH}},open(HERE+'waktu.json','w'))
    print('TOTAL',round(TOT,2),'gambar',sum(N.values()));print(' '.join(f'{s[0]}:{s[1]:.1f}/{s[2]:.2f}' for s in SH));sys.exit()

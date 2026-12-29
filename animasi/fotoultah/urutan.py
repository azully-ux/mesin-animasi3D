# ---------- urutan adegan Foto Ulang Tahun (semua dari suara asli) ----------
def O_(k,s):WK[k]=round(s,3);return omong(k,t+s)-t
G_=lambda k,d,z0=1.,z1=1.05,py=.5:adegan(k,d,z0,z1,py)
FL=[];HT=[];KD=[]   # kilat kamera, layar gelap, kedipan mata
# teaser
FL.append(t+.05);ev('kamera',.0);G_('T0',O_('M1',.28)+.12,1.,1.05);T1_=t;ev('wus',.0,.7);e=O_('M2',.35);ev('dengung',.2);G_('T1',e+.30,1.05,1.);ev('jreng',.0,.8);ev('kamera',.0,.6);G_('X0',O_('N1',.35)+.55)
# santai
S0_=t;G_('A1',O_('N2',.35)+.20);e=O_('N3',.12);ev('lembar',.0);G_('A2',O_('K1',e+.18)+.10);G_('A4',O_('M3',.08)+.15);G_('A2b',O_('N4',O_('K2',.05)+.30)+.15)
WK['desis']=round(O_('K3',.15)+.10,3);ev('desis',WK['desis'],1.);e=O_('K4',WK['desis']+.75);G_('A3',e+.20);G_('A5',O_('M4',.10)+.15)
# mulai aneh
ev('lembar',.02);G_('B4',O_('M5',O_('K5',.30)+.15)+.20);ANEH=t;ev('lembar',.02);G_('B5',O_('K6',O_('N5',.25)+.20)+.20);ev('lembar',.02);G_('B6',O_('N7',O_('N6',O_('K7',.30)+.15)+.12)+.25);G_('A6',O_('M6',.15)+.25)
TEG=t;ev('lembar',.02);e=O_('K8',.35);WK['tengok']=e+.25;ev('tulang',e+.20,.35);G_('B7',O_('K9',e+.30)+.45);ev('lembar',.02);G_('B8',O_('KA',.45)+.75)
e=O_('M7',.20);WK['luntur']=round(e+.10,3);O_('KB',e+.45);O_('N8',e+1.75);G_('C1',e+1.75+mulai('N8','Terus'.lower())-.05)
WK['N8_2']=0;s_=t;MUN=t;sisa_=KL[-1][1]+D('N8')-t;e=O_('KC',sisa_+.20);e=O_('M8',e+.45);ev('detak',e);O_('KD',e+.55);TJB=t+e+.4;e=O_('N9',WK['KD']+D('KD')+.35);G_('C2',e+.40,1.,1.10);ev('desis',.05,1.3);G_('C3',.85,1.,1.10);ev('jreng',.0,1.1);G_('X1',1.1);P1=t
# ---------- part 2 ----------
ev('ketuk',.35);ev('ketuk',2.6,.8);e=O_('NA',.55);e=O_('KE',e+.10);ev('ketuk',e-.2,1.);e=O_('M9',e+.40);G_('D1',O_('MA',e+.30)+.35,1.,1.06)
G_('D2',O_('NB',.30)+.25,1.,1.);ev('lembar',.1);e=O_('KF',.55);O_('T1',1.6);G_('D3',max(e,WK['T1']+D('T1'))+.20,1.,1.10)
ev('lembar',.05);G_('D4',O_('KG',O_('NC',.25)+.25)+.20)
ev('lembar',.05);O_('KH',.25);q=.25+mulai('KH','umur') if 0 else .25+[w for g in KT['KH'] for w in g if w[0].lower().startswith('umur')][1][2]-.05;G_('D5',q);ev('lembar',.0);s_=.25+D('KH')-q;e=O_('ND',s_+.30);DEK=t+e;e=O_('KI',e+.65);G_('D6',e+.45)
e=O_('KJ',.35);G_('X2',O_('NE',e+.35)+.10);CRM=t;ev('jreng',.02,.55);G_('E1',O_('KK',.75)+.75,1.,1.10)
O_('KL',.30);WK['putar']=2.15;[ev('tulang',2.13+.62*i,.5+.12*i) for i in range(6)];PUNCAK=t+2.15+5*.62+.10;GUB=PUNCAK;G_('E2',2.15+5*.62+.10,1.,1.10);G_('E5',1.75,1.,1.10);G_('E4',O_('NF',.35)+.25,1.,1.06);e=O_('T2',1.75);G_('E3',e+.35,1.,1.05);FL.append(t);ev('kamera',-.05,1.3)
FOTO=t;e=O_('KM',.75);e=O_('MB',e+.20);e=O_('T3',e+.10);e=O_('MC',e+.20);G_('G1',O_('NG',e+.25)+.20,1.,1.03);e=O_('MD',.15);WK['tutup']=round(e+1.05,3);O_('KN',e+.05);ev('tutup',WK['tutup']+.80,1.2);TUT=t+WK['tutup']+.85;G_('G2',WK['tutup']+1.0,1.,1.);G_('X3',O_('NH',.75)+.45);KOMEN=t;G_('X4',3.4);TOT=t
P2=P1;BB=();WK['_d']={s[0]:round(s[2],3) for s in SH};DIAMK={'A2','B4','B5','B6','B7','B8','D2','D3','D4','D5','D6'};FT_={'T0':'F5','T1':'F5','A2':'F0','A2b':'F0','B4':'F4','B5':'F5','B6':'F6','B7':'F7','B8':'F8k','D4':'F8','D5':'FA','D6':'FB'}
SPK=dict(E1=1)
if FR=='waktu':
    M_={k:v for k,v in N.items() if k[0] not in 'XT' and k not in DIAMK and k!='A2b'};json.dump(M_,open(HERE+'jumlah.json','w'));json.dump(WK,open(HERE+'waktu.json','w'));print('TOTAL',round(TOT,2),'P1',round(P1,2),'P2',round(TOT-P1,2),'puncak',round(PUNCAK,2),'gambar gerak',sum(M_.values()));print(' '.join(f'{s[0]}:{s[1]:.1f}/{s[2]:.2f}' for s in SH));sys.exit()

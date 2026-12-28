# ---------- urutan adegan Salah Manggil Kak ----------
RM={};BL=[];GTR={}
def balon(s,teks,x,y,sz=120,arah=1,d=.95,kuat=0):BL.append((t+s,t+s+d,teks,x,y,sz,arah,kuat));ev('pop',s,.8)
def kibas(s,d=1.1,g=1.):ev('wus',s,.9*g);ev('angin%.2f'%d,s,g)
def om(k,s=.10):return omong(k,t+s)-t
# A: manggil, nengok, ternyata bapak-bapak
ev('kilau',.12);e=om('N1a',.12);adegan('A1',e+.26,1.,1.05)          # jeda sebelum "Kak"
balon(.12,'KAK!',640,400,170,-1,.80);e=om('N1b',.14);tj(.12,.06);adegan('A2',e+.52,1.,1.03)
ev('wus',.10,.6);ev('kilau',.45);e=om('N2');adegan('A3',e+.38,1.,1.05)
BPK=t+mulai('N3','bapak')+.08;WK['A4']=BPK-t;ev('jreng2',WK['A4']);tj(WK['A4'],.12);e=om('N3');WK['A4P']=e+.14;ev('prikitiw',e+.14);balon(e+.16,'FREEKITIW!',540,330,175,0,1.02,1);tj(e+.18,.05);adegan('A4',e+1.38,1.,1.03)   # prikitiw
e=om('N4');tj(.05,.05);adegan('A5',e+.50,1.,1.10)
# B C: biasanya / bukan gitu
e=om('N5');adegan('B1',e+.15,1.,1.03)
MUN=t;ev('mundur',.12);e=om('N6');adegan('C1',e+.10);MUN2=t
WK['C2']=mulai('N7','lagi')+.34;e=om('N7');balon(e+.02,'KAK!',690,430,170,-1,.52);adegan('C2',e+.52,1.,1.06)
WK['C3']=.86;e=om('N8',.06);WK['C3']=e+.02;balon(e+.02,'KAAAK!',540,330,215,0,.95,1);kibas(e+.02,1.0,.9);tj(e+.04,.08);adegan('C3',e+1.0,1.,1.04);GTR['C3']=0
# D: bingung, dipuji, kibas
e=om('N9');ev('pop',.40,.6);ev('pop',.66,.5);adegan('D1',e+.25,1.,1.07)
WK['D2']=mulai('N10','rambutnya')+.05;e=om('N10');adegan('D2',e+.22,1.,1.05)
ev('kilau',.18);WK['D3']=0;e=mulai('N11','dia');KL.append(('N11',t+.10));adegan('D3',e+.06,1.,1.08)
WK['D4']=mulai('N11','kibas')-e+.06;kibas(WK['D4']-.10,1.7,1.1);ev('kilau',WK['D4']+.2);adegan('D4',D('N11')-e+.85,1.,1.05)
kibas(.0,1.0,1.1);adegan('D5',1.10,1.,1.04)
# E: semua orang ikut manggil
e=om('N12a');e=omong('N12b',t+e+.18)-t
for q_,(x_,y_) in enumerate(((255,560),(800,430),(420,330),(815,650))):balon(1.05+.42*q_,'KAK!',x_,y_,105,(1,-1,1,-1)[q_],1.2)
adegan('E1',e+.35,1.,1.05)
def panggil(k,sh,g,x,y,lama=1.45,ar=1):
    e=om(k,.08);WK[sh]=e+.42;balon(e+.02,'KAK!',x,y,150,ar,.62);kibas(e+.36,1.25,g);adegan(sh,e+.42+lama,1.,1.04)
panggil('N13a','E2',.9,330,420,1.30)
ev('piring',D('N13b')+.95,.7);panggil('N13b','E3',1.0,330,430,1.40)
ev('kain',D('N13c')+.75,.9);panggil('N13c','E4',1.15,330,420,1.50)
# F: makin kenceng
WK['F1']=.30;e=om('N14')
for q_,(x_,y_) in enumerate(((235,420),(850,520),(270,700))):balon(.12+.70*q_,'KAK!',x_,y_,120,(1,-1,1)[q_],.62);kibas(.30+.70*q_,.75,.8)
adegan('F1',e+.22,1.,1.06)
kibas(.05,3.3,1.7);ev('gebrak',1.75,.5);ev('gebrak',2.35,.4);e=om('N15');GTR['F2']=1;adegan('F2',e+1.10,1.,1.03)
kibas(-.1,1.7,1.5);ev('jatuh',1.15,.8);GTR['F3']=.7;adegan('F3',1.45,1.,1.04)
# G: mati lampu
e=om('N16a');e=omong('N16b',t+e+.16)-t;MTL=t+D('N16a')+.26+mulai('N16b','mati')+.05;WK['G1']=MTL-t;ev('padam',WK['G1'],1.2);adegan('G1',e+.30,1.,1.04)
e=om('N17');adegan('G2',e+.35,1.,1.05)
e=om('N18a');adegan('G3',e+.18,1.,1.07)
e=om('N18b');WK['G4']=mulai('N18b','kak')+.12;balon(WK['G4'],'KAK!',650,380,170,-1,.80);adegan('G4',e+.55,1.,1.05)
WK['G5']=.10;kibas(.0,2.3,1.2);e=om('N19',.55);adegan('G5',e+.80,1.,1.05)
kibas(.0,2.2,.7);e=om('N20');adegan('G6',e+.45,1.,1.05)
# H: kamu nggak salah
e=om('N21');adegan('H1',e+.18,1.,1.05)
kibas(1.2,1.5,.7);e=om('N22');adegan('H2',e+.60,1.,1.06)
# Z: penutup tanpa omongan
AKH=t;ev('kilau',.30);adegan('Z1',1.35,1.,1.05)
balon(.10,'PAK!',640,400,185,-1,.85);tj(.10,.06);adegan('Z2',1.0,1.,1.03)
ev('wus',.08,.6);ev('kilau',.42);adegan('Z3',1.30,1.,1.06)
ev('jangkrik',.15);adegan('Z4',1.90,1.,1.10)
LN={s[0]:s[2] for s in SH};RM['C1']=[(0,LN['B1']),(LN['C1']*.82,.12),(LN['C1'],.0)];TOT=t;S0={s[0]:s[1] for s in SH}
if FR=='waktu':
    N.pop('C1',0);json.dump(N,open(HERE+'jumlah.json','w'));json.dump({k:round(v,3) for k,v in WK.items()},open(HERE+'waktu.json','w'))
    print('TOTAL',round(TOT,2),'gambar',sum(N.values()));print([(s[0],round(s[1],2),round(s[2],2),N.get(s[0])) for s in SH]);print(WK);sys.exit()

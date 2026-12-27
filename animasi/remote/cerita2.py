PZ=[];CB=[];DIAM=[];JAM=[];UANG=[];WK={'TK1':2.3724};FN={}
tinju=lambda dt,a=.10:PZ.append((t+dt,a))
cambuk=lambda s=1:CB.append((t,s))
def ad(k,d,z0,z1,px,py,f=None):adegan(k,d,f or (lambda u:0),z0,z1,px,py)
def pg(u,a,b,r=24):n=b-a;return a+n*(.5-.5*math.cos(math.pi*u*r/n))   # bolak-balik a..b
rata=lambda d,n,a=0:(lambda u:min(n-1,a+u/d*(n-a)))
b48=lambda n,a=0:(lambda u:min(n-1,a+int(u*48+1e-6)))
bts=lambda n,a=0:(lambda u:min(n-1,a+int(u*24)))
# --- pasar loak
x=omong('X1',.30,'Hari:2* ini,:2* / kamu:2 beli:2 / remote:2.4* bekas:2.6 / di:1 pasar:2 loak.:2.2 / Harganya:3 cuma:2 / lima:2* ribu.:2.4*');ev('ambil',.45);ev('klik',1.18);x=omong('X2',x+.45,'Kata:2 penjualnya,:4 / remote:2.4* ini:2 / bisa:2 ngatur:2* / waktu.:2.6* / Kamu:2 ketawa:3 aja.:2');d=x+.35;ad('A1',d,1.,1.07,.6,.40,bts(250))
# --- pulang, kucing
a_=D('X3');jx=JD.get('X3',(a_*.43,a_*.77));x=omong('X3',.25,'Pas:1 sampai:2 rumah,:2.6 / kamu:2 coba:2* / remotenya.:4.2* / Kebetulan,:4 / kucing:2* kamu:2 / lagi:2 lompat.:2.6* / Kamu:2 pencet:2 / pause.:2.4*');d1=.25+jx[0]-.10;ad('D1',d1,1.,1.,.5,.5,rata(d1,87))
kl=.25+a_-.12-d1;ev('meong',kl-.9);ad('E1',kl-1/24,1.,1.,.5,.45,rata(kl-1/24,97))
ev('klik',0.);ev('beku',.03);BEKU=t+.03;x=omong('K1',.75,'“Hah?”:2^');x=omong('K2',max(2.05,x+.7),'“Kok...:2.4^ / berhenti?”:3^');x=omong('X4',x+.50,'Kucingnya:3 berhenti:3* / di:1 udara.:3.2* / Remotenya:4* / beneran:3 bisa!:2.4*');ad('F2',x+.40,1.,1.03,.5,.45,b48(364));BEKU2=t
# --- Mamah
cambuk();omong('M1',.10,'“Kamu:2^ tuh:1^ ya,:1^ / main:2^ HP:2^ terus!:2.3^ / Dari:2^ pagi:2^ / belum:2^ mandi,:2.3^ / kamar:2^ berantakan,:4.2^ / disuruh:3^ malah:2^ / diem:2^ aja!”:2.4^')
q=min(2.6,D('M1')*.42);x=omong('N3',q,'Mamah:2 / ngomel:2 terus?:2.6 / Kamu:2 pencet:2 / tombol:2* volume.:3.4* / Suara:3 Mamah:2 / makin:2 kecil...:3.4* / terus:2 hilang.:2.6*');WK['TK3']=q+D('N3')*.47;KECIL=(t+q,t+WK['TK3'])
[ev('klik',WK['TK3']+i) for i in(0,.35,.75,1.2)];ad('A3',x+.80,1.,1.06,.42,.42,bts(246))
# --- gorengan
cambuk(-1);ev('jatuhbakwan',1.88);x=omong('X5',.45,'Terus,:2 gorengan:3* / kamu:2 jatuh.:2.6* / Tenang,:2.4 / tinggal:2 kamu:2 / mundurin.:3.4* / Nggak:2 jadi:2 / jatuh,:2* deh.:1.4');ev('klik',4.45);ev('mundur',4.50);ad('F4',x+.45,1.,1.03,.5,.5,b48(336))
# --- mulai janggal
x=omong('X6',.35,'Malamnya,:3.4 / Mamah:2* pergi:2 / ke:1 warung.:2.6* / Kamu:2 sendirian:4* / di:1 rumah.:2.4*');ad('D2',max(5.0,x+.55),1.,1.08,.42,.45,bts(120))
x=omong('N5',.35,'Terus:2 kamu:2 / penasaran.:4.4* / Besok:2* kayak:2 / gimana,:3 ya?:1.6');q=x+.45;x=omong('X7',q,'Kamu:2 percepat:3* / waktunya...:4 / ke:1 besok:2* pagi.:2.6*');kp5=q+D('X7')*JD.get('X7',.52);ev('klik',kp5);ev('cepat',x+.30-.78);TEKAN=t+kp5;ad('A5',x+.30,1.,1.12,.35,.62,lambda u:(int(u*24) if u<1.2 else pg(u-1.2,28,62,12) if u<kp5-.95 else min(108,max(28,int(89+(u-kp5)*24)))));BSK=t
# --- besok
x=omong('X8',.75,'Ada:2 bendera:3* / kuning:2.4* / di:1 depan:2 / rumah:2 kamu.:2.6');ad('D3',x+.55,1.,1.08,.6,.4,lambda u:pg(u,0,83))
x=omong('N6',.45,'Rumah:2 kamu:2 rame.:2.8 / Ada:2 yang:1 / meninggal.:4.4*');ad('B1',x+.65,1.,1.09,.45,.6,lambda u:pg(u,0,88))
x=omong('X9',.40,'Kamu:2 masuk:2 / pelan-pelan.:4.4 / Semua:3 orang:2 / lagi:2 berdoa.:3.4*');x=omong('N7',x+.55,'Kamu:2 lihat:2 / fotonya...:3.8');d=x+.40;ad('B2',d,1.,1.,.5,.5,rata(d,325))
x=omong('N8',.85,'Itu:2 / kamu.:2.6*');ad('B3',x+1.3,1.,1.14,.5,.45)
x=omong('B1',.35,'“Kasihan...:4^ / kejadiannya:5^ / semalam,:3.4^ / jam:1.4* tujuh.”:2.6*');ad('B4',x+.40,1.,1.05,.5,.36,bts(115))
x=omong('X10',.15,'Semalam?:3.4* / Jam:1.4* tujuh?:2.6* / Kamu:2 cari:2 tahu:2 / apa:2 yang:1 terjadi.:3.4*');ad('B8',x+.35,1.10,1.75,.24,.12,lambda u:pg(u,86,114,16))
x=omong('N9',.35,'Dapur:2 kamu:2 / gosong.:2.8*');ad('B5',x+.80,1.,1.09,.5,.5)
x=omong('N10',.30,'Tangan:2 temen:2 kamu:2 / diperban.:3.6*');d=x+.70;ad('B6',d,1.02,1.10,.6,.55,rata(d,63))
x=omong('N11',.30,'Sandal:2 kamu...:3 / di:1 pinggir:2 jalan.:2.6*');ad('B7',x+.75,1.,1.10,.45,.55);
# --- masih besok: pencet mundur di rumah duka -> tiba-tiba rumah kosong, hari ini
omong('N12a',.10,'Kamu:2 mundurin:3 lagi.:2.8');ev('klik',1.05);ev('mundur',1.08);ad('H3',1.92,1.,1.04,.5,.55,b48(92));BSK2=t
x=omong('X11',.75,'Kamu:2 balik:2 / ke:1 hari:2* ini.:2* / Kejadiannya:5 / belum:2.2* terjadi.:3.2*');ad('H4',x+.35,1.,1.,.5,.5,b48(222))
WK['TK1']=.70;x=omong('N12b',.12,'Remotenya:4* mati.:2.8*');ev('mati',.70);[ev('tepuk',.70+.95+.26*i) for i in range(3)];ad('C1',2.45,1.,1.05,.35,.62,lambda u:min(99,40+int(u*24)))
x=omong('N13',.75,'Lima:2* menit:2* lagi,:2.8 / jam:1.4* tujuh.:2.6*');ad('C2',x+.90,1.,1.10,.5,.5,bts(210))
ev('tintin',.0);x=omong('T1',.62,'“Woi!:2^ / Ayo:2^ jalan!”:2.4^');jt=D('X12')*JD.get('X12',.42);omong('X12',x+.45,'Temen:2 kamu:2 / ngajak:2 pergi.:2.4 / Padahal:3 besok,:2.4* / tangan:2 dia:2 / diperban.:3.6*');d=x+.45+jt-.05;ad('F3',d,1.,1.07,.5,.5,b48(232))
d=D('X12')-jt+.55;ad('B9',d,1.28,1.50,.60,.0,rata(d,63))
x=omong('N14',.45,'Ikut:2* dia?:2.8* / Diam:2* di:1 rumah?:2.8* / Atau:2 lari?:2.6*');PIL=[t+.45,t+.45+D('N14')*.36,t+.45+D('N14')*.76]
x=omong('N15',x+.40,'Cuma:2 satu:2* / yang:1 selamat.:3.8* / Kamu:2 pilih:2 mana?:2.6*');NYALA=t+7.05;ev('nyala',7.05)
x=omong('N16',7.55,'Komen:2* A,:1.6* B,:1.6* / atau:2 C.:2* / Yang:1 paling:2 banyak,:3 / jadi:2 Part:1.4* 2.:2* / Subscribe,:3* biar:2 / kamu:2 tahu:2 / siapa:3 yang:1 / selamat.:3.8*');KOMEN=t+x-D('N16');SUBS=KOMEN+D('N16')*.655;ev('klik',SUBS-t+.55);ad('C4',x+.9,1.,1.05,.5,.5,bts(393))

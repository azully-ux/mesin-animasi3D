PZ=[];CB=[];DIAM=[];JAM=[];UANG=[];WK={};FN={}
tinju=lambda dt,a=.10:PZ.append((t+dt,a))
cambuk=lambda s=1:CB.append((t,s))
def ad(k,d,z0,z1,px,py,n=None):   # n=1: gambar diam
    m=n or math.ceil(d*24)+1;FN[k]=m;adegan(k,d,lin(0,m),z0,z1,px,py)
x=omong('N1',.15,'Kamu:2 beli:2 / remote:2.4* bekas.:2.6 / Lima:2* ribu.:2.4*');ev('ambil',.45);ev('klik',1.18);ad('A1',max(3.1,x+.25),1.,1.05,.5,.45)
x=omong('N2',.05,'Kamu:2 pencet:2 / pause.:2.4*');ev('meong',.35);ev('klik',.98);ev('beku',1.02);tinju(1.02,.06);BEKU=t+1.02;x=omong('K1',max(1.65,x+.35),'“Hah?”:2^');x=omong('K2',max(3.05,x+.7),'“Kok...:2.4^ / berhenti?”:3^');ad('A2',max(4.6,x+.35),1.,1.,.5,.45);BEKU2=t
cambuk();omong('M1',.10,'“Kamu:2^ tuh:1^ ya,:1^ / main:2^ HP:2^ terus!:2.3^ / Dari:2^ pagi:2^ / belum:2^ mandi,:2.3^ / kamar:2^ berantakan,:4.2^ / disuruh:3^ malah:2^ / diem:2^ aja!”:2.4^')
q=min(2.6,D('M1')*.42);x=omong('N3',q,'Mamah:2 / ngomel:2 terus?:2.6 / Kamu:2 pencet:2 / tombol:2* volume.:3.4* / Suara:3 Mamah:2 / makin:2 kecil...:3.4* / terus:2 hilang.:2.6*');WK['TK3']=q+D('N3')*.47;KECIL=(t+q,t+WK['TK3'])
[ev('klik',WK['TK3']+i) for i in(0,.35,.75,1.2)];ad('A3',x+.75,1.,1.06,.42,.42)
cambuk(-1);ev('jatuhbakwan',1.02);x=omong('N4',.70,'Gorengan:3* jatuh?:2.8 / Kamu:2 / mundurin.:3.2*');WK['TK4']=max(1.75,x-D('N4')*.32);ev('klik',WK['TK4']);ev('mundur',WK['TK4']+.05);ad('A4',max(WK['TK4']+1.35,x+.3),1.,1.04,.5,.5)
x=omong('N5',.15,'Terus:2 kamu:2 / penasaran.:4.4* / Besok:2* kayak:2 / gimana,:3 ya?:1.6');WK['TK5']=x+.35;ev('klik',x+.35);ev('cepat',x+.38);TEKAN=t+x+.35;ad('A5',x+1.15,1.,1.10,.35,.62);BSK=t
x=omong('N6',.55,'Rumah:2 kamu:2 rame.:2.8 / Ada:2 yang:1 / meninggal.:4.4*');ad('B1',x+.45,1.,1.09,.45,.6)
x=omong('N7',.85,'Kamu:2 lihat:2 / fotonya...:3.8');ad('B2',max(2.9,x+.35),1.,1.,.5,.5)
x=omong('N8',.75,'Itu:2 / kamu.:2.6*');ad('B3',x+1.0,1.,1.12,.5,.45,1)
x=omong('B1',.25,'“Kasihan...:4^ / kejadiannya:5^ / semalam,:3.4^ / jam:1.4* tujuh.”:2.6*');ad('B4',x+.45,1.,1.05,.5,.36)
x=omong('N9',.25,'Dapur:2 kamu:2 / gosong.:2.8*');ad('B5',x+.55,1.,1.08,.5,.5,1)
x=omong('N10',.20,'Tangan:2 temen:2 kamu:2 / diperban.:3.6*');ad('B6',x+.45,1.02,1.09,.6,.55)
x=omong('N11',.25,'Sandal:2 kamu...:3 / di:1 pinggir:2 jalan.:2.6*');ad('B7',x+.65,1.,1.09,.45,.55,1);BSK2=t
ev('klik',.03);ev('mundur',.05);x=omong('N12',.30,'Kamu:2 mundurin:3 lagi.:2.8 / Remotenya:4* mati.:2.8*');WK['TK1']=.30+D('N12')*.66;ev('mati',WK['TK1']);[ev('tepuk',WK['TK1']+.95+.26*i) for i in range(3)];ad('C1',max(x+.35,WK['TK1']+1.75),1.,1.05,.35,.62)
x=omong('N13',.50,'Lima:2* menit:2* lagi,:2.8 / jam:1.4* tujuh.:2.6*');ad('C2',x+.75,1.,1.08,.5,.5)
ev('tintin',.0);x=omong('T1',.62,'“Woi!:2^ / Ayo:2^ jalan!”:2.4^');ad('C3',x+.55,1.,1.05,.5,.5)
x=omong('N14',.45,'Ikut:2* dia?:2.8* / Diam:2* di:1 rumah?:2.8* / Atau:2 lari?:2.6*');PIL=[t+.45,t+.45+D('N14')*.36,t+.45+D('N14')*.76]
x=omong('N15',x+.40,'Cuma:2 satu:2* / yang:1 selamat.:3.8* / Kamu:2 pilih:2 mana?:2.6*');WK['TK2']=x+.45;NYALA=t+x+.45;ev('nyala',x+.45)
x=omong('N16',x+.95,'Komen:2* A,:1.6* B,:1.6* / atau:2 C.:2* / Yang:1 paling:2 banyak,:3 / jadi:2 Part:1.4* 2.:2* / Subscribe,:3* biar:2 / kamu:2 tahu:2 / siapa:3 yang:1 / selamat.:3.8*');KOMEN=t+x-D('N16');SUBS=KOMEN+D('N16')*.655;ev('klik',SUBS-t+.55);ad('C4',x+.9,1.,1.05,.5,.5)

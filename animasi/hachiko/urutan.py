"""Urutan adegan & waktu Hachiko. python3 urutan.py -> waktu.json, jumlah.json"""
import json,os,re,math
HERE='/home/user/animasi/hachiko/'
TX=dict(N1='Ini *kisah *nyata. / Anjing ini nunggu / *satu *orang... / hampir *sepuluh *tahun.',N2a='Tahun *1924, / dia dikirim naik kereta / ke *Tokyo.',N2b='*Dua *puluh *jam... / di dalem *karung *beras.',N3a='Namanya *Hachi.',N3b='Dan sejak hari itu, / mereka *nggak *bisa / *dipisahin.',N4a='Tiap pagi, / Hachi nganter Profesor / ke *stasiun.',N4b='Tiap sore, / dia *balik *lagi. / Duduk di depan pintu, / nungguin *kereta *Profesor / dateng.',N5a='Sore itu, / keretanya dateng. / Tapi *Profesor... / *nggak.',N5b='Siangnya, / beliau *pergi. / Ke tempat yang nggak ada / *kereta *pulangnya.',N5c='Semua orang tau, / Profesor udah *meninggal.',N5d='Cuma *Hachi... / yang *nggak *tau.',N6a='Jadi besoknya, / dia *jemput *lagi.',N6b='*Besoknya *lagi.',N6c='Dan... / *besoknya *lagi.',N7='Maret *1935, / Hachiko udah *nggak *ada. / Penantiannya... / *selesai.',N8a='Karena *kesetiaannya, / sekarang ada / *patung *Hachiko / di Stasiun *Shibuya.',N8b='Tempat dia / *selalu *nunggu.',N9a='Dan tahun *2015, / dibikin / *satu *patung *lagi.',N9b='Kali ini... / Profesornya / *udah *pulang.',P1='Nah... / halo, *kecil.',P2='*Nanti *sore, ya.',P3='Maaf ya, *kecil. / Sorenya... / *kelamaan.')
VO=json.load(open(HERE+'suara_pakai.json')) if os.path.exists(HERE+'suara_pakai.json') else {}
suku=lambda s:len(re.findall('[aiueo]',re.sub(r'(.)\1+',r'\1',s.lower())))
def D(k):return VO[k][2]-VO[k][1]
SH=[];KL=[];EV=[];N={};WK={};t=0
def omong(k,s):WK[k]=round(s,3);KL.append((k,t+s));return s+D(k)
def adegan(k,d,z0=1.,z1=1.02):
    global t
    SH.append((k,t,d,z0,z1));N[k]=int(math.ceil(d*24))+1;WK['L_'+k]=round(d,3);WK['T_'+k]=round(t,3);t+=d
ev=lambda n,s,g=1.:EV.append((n,t+s,g))
e=omong('N1',.45);adegan('A1',e+.35)
ev('kereta1',0);ev('peluit',.25);e=omong('N2a',.35);adegan('B1',e+.15)
ev('keretadalam',0);ev('rintih',2.55,.7);e=omong('N2b',.18);adegan('B2',e+.55)
ev('kain',.2);adegan('B3',2.7)
ev('rintih2',.30,.6);ev('kain',.15,.8);e=omong('P1',1.35);WK['nongol']=.75;adegan('B4',e+.75)
ev('larian',0);e=omong('N3a',.30);ev('langkahkayu',.0,.7);ev('jepret',2.35);adegan('C1',2.35)
e=omong('N3b',.12);WK['N3b']=.12;ev('napas',.2,.5);ev('jepret',1.75);adegan('C2',1.75)
ev('payung',.0,.6);adegan('C3',max(2.3,e-1.75+.75))
ev('langkahorang',0);ev('burung',0);e=omong('N4a',.12);adegan('D1',e+.12)
ev('kereta2',.0);e=omong('N4b',.10);adegan('D2',2.75);adegan('D2b',e-2.75+.12)
ev('gonggong',.10);ev('kain',.95,.7);adegan('D3',2.35)
e=omong('P2',1.15);adegan('E1',e+.75)
ev('langkahorang',0,.8);adegan('E1b',2.1)
ev('jam',.0);adegan('E2',2.7)
ev('kereta2',0,.8);ev('langkahorang',.8);e=omong('N5a',.25);adegan('E3',e+.35)
ev('pintu',.15);ev('kereta3',1.0);e=omong('N5b',.35);adegan('E4',e+.35)
e=omong('N5c',.10);adegan('E5',e+.25)
WK['sunyi']=round(t,3);e=omong('N5d',.30);adegan('E6',e+1.05)
ev('langkahanjing',0,.8);e=omong('N6a',.20);adegan('E7a',e+.18)
ev('hujan',0);e=omong('N6b',.10);adegan('E7b',e+.22)
e=omong('N6c',.12);adegan('E7c',e+.62)
BT=[214.575+.8327*i for i in range(12)];TB=t
for i in range(11):adegan(f'F{i+1}',BT[i+1]-BT[i],1.+.008*i,1.008+.008*i)
ev('kereta4',.2);adegan('G1',3.35)
ev('pintu2',.1);ev('langkah1',.4);e=omong('P3',2.05);adegan('G2',e+.45)
ev('larian',0,.5);adegan('G3a',1.05);adegan('G3b',1.05);adegan('G3c',1.25)
ev('kain',.2,.8);ev('rintih3',.9,.5);adegan('G4',3.5)
ev('angin',0);e=omong('N7',.95);adegan('H1',e+.45)
ev('kota',0);e=omong('N8a',.45);e=omong('N8b',e+.28);adegan('I1',e+.35)
ev('daun',0);e=omong('N9a',.30);e=omong('N9b',e+.32);adegan('I2',e+3.0)
TOT=t;LAGU1=0.;LAGU2=214.575-TB
if __name__=='__main__':
    json.dump(N,open(HERE+'jumlah.json','w'));json.dump({**WK,**{'D_'+k:round(D(k),3) for k in TX}},open(HERE+'waktu.json','w'));print(' '.join(f'{s[0]}:{s[1]:.1f}+{s[2]:.2f}' for s in SH));print('TOTAL',round(TOT,2),'gambar',sum(N.values()),'beat di',round(TB,2),'akhir lagu',round(TOT+LAGU2,1))

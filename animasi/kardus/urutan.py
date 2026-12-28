"""Urutan adegan & waktu Anak di Dalam Kardus. python3 urutan.py -> waktu.json, jumlah.json. FPG = gambar 3D per detik"""
import json,os,re,math
HERE='/home/user/animasi/kardus/';FPG=12;BB=.75   # BB jarak ketukan musik puncak
TX=dict(N1='Umur *tujuh *tahun, / gua pernah tinggal / di *penjara.',N2='Diumpetin... / di dalem *kardus.',N3='Bapak gua / tukang *sapu kantor.',N4a='Suatu hari, / uang kantornya *hilang.',N4b='Dan semua orang, / nunjuk *Bapak.',N5a='Gua nggak punya / *siapa-siapa lagi.',N5b='Jadi tiap hari, / gua nunggu / di depan *gerbang.',
C1a='Bocah itu / *nangis lagi.',C1b='Udah, / masukin *kardus *roti aja!',N6a='Namanya *Bang *Codet.',N6b='Mukanya paling *serem / satu penjara.',C2='Diem dulu! / *Miring nih kepangannya!',N7='Tiap sipir lewat, / gua masuk *kardus.',A1='Ha... *hacim!',S1='*Siapa itu?',C3a='Ha... *hacim!',C3b='Saya, Pak. / *Pilek.',S2='Satu sel, / *pilek semua?',
N8a='Bapak gua / *nggak *bisa *baca.',N8b='Jadi tiap malem, / gua yang *ngajarin.',A2a='Be, a, *ba.',A2b='Pe, a, ka, *pak.',B1='Ba... *pak.',B2='*Bapak! / Wah, Bapak *bisa *baca!',A3='Pak, / ini *kertas apa?',A4='Sa-ya... / me-nga-ku... / *men-cu-ri.',A5='Pak... / kok Bapak *ngaku?',B3a='*Ngaku?',B3b='Kata mereka... / itu surat, / biar Bapak *cepet *pulang.',
N9a='Malam itu, / Bapak baru *tau.',N9b='Dia *dibohongin.',S3='Itu... / *anak siapa?',B4='Belajar yang *rajin, ya.',B5='Biar nggak ada / yang bisa *bohongin kamu.',A6='Nanti... / semua kertas Bapak, / *aku yang baca.',N10a='Habis itu, / gua *belajar tiap malem.',N10b='Di bawah *lampu *jalan.',N11a='Di dalem sana, / Bapak juga *belajar.',N11b='*Sendirian.',
N12='*Tujuh *belas *tahun kemudian, / sidangnya dibuka lagi.',N13='Dan pengacaranya... / *gua.',D1='Bapak saya / *nggak *bisa *baca, / Yang Mulia.',D2='Jadi gimana / dia bisa *ngerti, / apa yang dia / *tanda *tangani?',D3='Sekarang... / *Bapak yang baca.',B6a='Ti... *dak...',B6b='ber... *sa... *lah.',C4='Huaaa... / *akhirnya!',B7a='Nara...',B7b='Bapak *bisa *baca.',D4='Iya, Pak. / Ayo *pulang.',N14a='Kertas pertama / yang Bapak baca *sendirian...',N14b='isinya, / dia boleh *pulang.')
VO=json.load(open(HERE+'suara_pakai.json')) if os.path.exists(HERE+'suara_pakai.json') else {}
suku=lambda s:len(re.findall('[aiueo]',re.sub(r'(.)\1+',r'\1',s.lower())))
def D(k):return VO[k][2]-VO[k][1] if k in VO else suku(TX[k])/4.9+.38*TX[k].count('...')+.14*TX[k].count('/')
SH=[];KL=[];EV=[];N={};WK={};t=0
def omong(k,s):WK[k]=round(s,3);KL.append((k,t+s));return s+D(k)
def adegan(k,d,z=(1.,1.04),g=(0,0,0,0),pakai=None,mulai=0):
    global t
    SH.append((k,t,d,z,g,pakai or k,mulai));WK['L_'+k]=round(d,3);WK['T_'+k]=round(t,3)
    if not pakai:N[k]=int(math.ceil(d*FPG))+1
    t+=d
ev=lambda n,s,g=1.:EV.append((n,t+s,g))
# ---------- PART 1
ev('geser',.10);ev('geser',1.35,.8);e=omong('N1',.30);adegan('A1',e+.15,(1.,1.08));ev('kardus',.02);e=omong('N2',.20);adegan('A2',e+1.0,(1.,1.08))
ev('sapu',.1);e=omong('N3',.15);adegan('B1',e+.25,(1.,1.05));e=omong('N4a',.10);e=omong('N4b',e+.18);WK['tunjuk']=WK['N4b']+.35;ev('gumam',WK['N4b']);adegan('B2',e+.35,(1.,1.10));e=omong('N5a',.30);e=omong('N5b',e+.18);ev('isak',.6,.8);adegan('B3',e+.50,(1.,1.09))
e=omong('C1a',.30);e=omong('C1b',e+.20);adegan('C1',e+.25,(1.,1.06));e=omong('N6a',.10);e=omong('N6b',e+.12);adegan('C2',e+.25,(1.,1.12));e=omong('C2',.15);adegan('C3',e+.55,(1.04,1.))
ev('langkah',.05);e=omong('N7',.10);ev('kardus',1.25,.9);adegan('D1',e+.30,(1.,1.05));e=omong('A1',.35);ev('kardus',WK['A1']+D('A1')-.35,.6);adegan('D2',e+.45,(1.,1.08));e=omong('S1',.20);adegan('D3',e+.40,(1.,1.06));e=omong('C3a',.20);e=omong('C3b',e+.10);ev('bersin1',e+.05);ev('bersin2',e+.55);adegan('D4',e+1.15,(1.,1.04));e=omong('S2',.25);adegan('D5',e+.75,(1.,1.06))
e=omong('N8a',.35);e=omong('N8b',e+.15);adegan('E1',e+.35,(1.,1.07));ev('balik',.0);e=omong('A2a',.20);e=omong('A2b',e+.20);adegan('E2',e+.25,(1.,1.06));e=omong('B1',.25);e=omong('B2',e+.30);adegan('E3',e+.55,(1.,1.08))
ev('balik',.0);e=omong('A3',.30);adegan('F1',e+.30,(1.,1.05));e=omong('A4',.45);adegan('F2',e+.55,(1.,1.14));adegan('F3',1.6,(1.,1.05));e=omong('A5',.30);adegan('F4',e+.40,(1.,1.07));e=omong('B3a',.35);e=omong('B3b',e+.45);adegan('F5',e+.75,(1.,1.16));ev('dug',.0);adegan('X1',3.0,(1,1),pakai='-')
TP2=t
# ---------- PART 2
e=omong('N9a',.70);e=omong('N9b',e+.25);adegan('G1',e+.65,(1.,1.10));ev('kunci',.0);ev('pintubesi',.35);e=omong('S3',.95);adegan('G2',e+.55,(1.,1.06))
e=omong('B4',.60);adegan('H1',e+.40,(1.,1.06));e=omong('B5',.25);adegan('H2',e+.45,(1.,1.09));e=omong('A6',.35);ev('isak',.05,.5);adegan('H3',e+.55,(1.,1.09));ev('langkah',.2,.7);ev('pintubesi',2.5,.8);adegan('H4',3.8,(1.05,1.))
e=omong('N10a',.35);e=omong('N10b',e+.15);ev('balik',1.2,.5);adegan('I1',e+.55,(1.,1.07));e=omong('N11a',.25);e=omong('N11b',e+.35);adegan('I2',e+.70,(1.,1.08));[adegan(f'I{3+i}',1.5,(1.02+.02*i,1.04+.02*i)) or None for i in range(3)]
ev('pintu',.0,.8);e=omong('N12',.40);adegan('J1',e+.40,(1.,1.06));ev('sepatu',.0);e=omong('N13',.35);adegan('J2',e+.55,(1.,1.08));e=omong('D1',.30);adegan('J3',e+.30,(1.,1.06));e=omong('D2',.30);adegan('J4',e+.50,(1.,1.10));ev('palu',.35);ev('palu',.80);ev('palu',1.25);adegan('J5',2.6,(1.,1.06))
TC=t;ev('kertas',.25);e=omong('D3',.55);adegan('K1',e+.45,(1.,1.06));e=omong('B6a',.70);adegan('K2',e+.45,(1.,1.10));e=omong('B6b',.45);WK['puncak']=t+e;adegan('K3',e+.40,(1.,1.12))
TB=t
for i,(p,m) in enumerate((('A2',1.0),('C3',.5),('E3',2.0),('E2',.8),('H1',.6),('I1',1.4))):adegan(f'KF{i+1}',BB,(1.05,1.10),pakai=p,mulai=m)
e=omong('C4',.10);adegan('K4',math.ceil((e+.30)/BB)*BB,(1.,1.07));e=omong('B7a',.75);e=omong('B7b',e+.45);adegan('K5',math.ceil((e+.35)/BB)*BB,(1.,1.09));e=omong('D4',.40);adegan('K6',math.ceil((e+.45)/BB)*BB,(1.,1.07))
ev('gerbang',.0);e=omong('N14a',1.0);adegan('K7',e+.35,(1.,1.06));e=omong('N14b',.35);adegan('K8',e+2.6,(1.,1.10))
TOT=t
if __name__=='__main__':
    json.dump(N,open(HERE+'jumlah.json','w'));json.dump({**WK,**{'D_'+k:round(D(k),3) for k in TX}},open(HERE+'waktu.json','w'));print(' '.join(f'{s[0]}:{s[1]:.1f}+{s[2]:.2f}' for s in SH));print('P1',round(TP2,1),'P2',round(TOT-TP2,1),'puncak',round(TOT-TC,1),'gambar',sum(N.values()));print('belum dipakai',[k for k in TX if k not in WK])

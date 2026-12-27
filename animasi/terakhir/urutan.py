"""Urutan adegan & waktu. python3 urutan.py -> waktu.json, jumlah.json. Durasi dari suara asli kalau ada, kalau belum diperkirakan."""
import json,os,re,math
HERE='/home/user/animasi/terakhir/'
TX=dict(N1='Ada satu sore, / kita main bareng / buat *terakhir *kalinya.',N2='Dan nggak ada / yang *sadar.',N3='Dulu, tiap sore / gua nyamper mereka / *satu-satu.',N4='Gawangnya *sandal. / Wasitnya *nggak *ada. / Yang penting *rame.',N5='Sore itu / skornya *empat *sama. / Terus azan *magrib.',N6='Tapi besoknya, / *nggak *pernah *lanjut.',N7='Gua tetep *nunggu. / Sampai lampu jalan / *nyala.',N8='*Tujuh *belas *tahun / kemudian, / gua pulang kampung.',N9='Sandalnya... / *masih *di *situ.',N10='Kirim ini ke / *temen *main lu / dulu.',N11='Siapa tau, / skornya / *belum *selesai.',
 R1='!Tiooo! / Main yuk!',R2='Tendang, Dik! / *Tendang!',R3='!Besok!',R4='Dika, / main yuk!',R5='Tio... / main, yuk.',R6='Gol.',T1='!Bentaaar! / Gua *makan dulu!',T2='!Woi! / Itu *sandal *bapak *gua!',T3='!Besok!',T4='Bentar, / satu *match lagi.',T5='Balikin *sandal *bapak *gua.',D1='Awas, / gua *gocek nih!',D2='*Besok *lanjut, ya!',D3='Gua *les, Rik. / *Besok, ya.',D4='*Besok *lanjut?',U1='*Tungguin *gua!',U2='!Besok!',U3='Dadah, / *Riki...',U4='Gua *ikut!',E1='!Tio! *Pulang! / Udah *magrib!')
VO=json.load(open(HERE+'suara_pakai.json')) if os.path.exists(HERE+'suara_pakai.json') else {}
suku=lambda s:len(re.findall('[aiueo]',re.sub(r'(.)\1+',r'\1',s.lower())))
def D(k):
    if k in VO:return VO[k][2]-VO[k][1]
    s=TX[k];return max(.45,suku(s)/(5.0 if k[0]=='N' else 5.4)+.22*s.count('/')*(k[0]=='N')+.25*s.count('...'))
SH=[];KL=[];EV=[];N={};WK={};t=0
def omong(k,s):WK[k]=round(s,3);KL.append((k,t+s));return s+D(k)
def adegan(k,d,z0=1.,z1=1.03):
    global t
    SH.append((k,t,d,z0,z1));N[k]=int(math.ceil(d*24))+1;WK['L_'+k]=round(d,3);t+=d
ev=lambda n,s,g=1.:EV.append((n,t+s,g))
e=omong('N1',.55);e=omong('N2',e+.30);adegan('A1',e+.55)
e=omong('N3',.12);a=omong('R1',e+.12);ev('lompat',e+.1,.5);adegan('B1',a+.15)
ev('jendela',.0);e=omong('T1',.22);adegan('B2',e+.25)
ev('lari',0);e=omong('U1',.85);adegan('B3',max(2.3,e+.25))
ev('sandal1',.32);ev('sandal1',.72,.7);e=omong('N4',.10);L=e+.10;adegan('C1',L*.50);WK['N4']=.10;ev('sorak',0,.8);ev('lari',0,.6);adegan('C1b',L*.50+.1)
ev('lari',0,.8);ev('bola',.35,.5);ev('bola',.95,.5);ev('bola',1.45,.5);e=omong('D1',.35);adegan('C2',max(1.9,e+.3))
e=omong('R2',.08);adegan('C3',e+.10)
WK['tendang']=.42;ev('tendang',.42);ev('daun',1.05);adegan('C4',1.35)
WK['lempar']=1.15;ev('wus',1.18);adegan('C5',1.6)
WK['kena']=.34;ev('daun',.30,.8);ev('jatuh',.36);adegan('C6',1.55)
e=omong('T2',.10);adegan('C7',e+.20)
ev('ketawa',0);adegan('C8',2.3)
ev('jangkrik',0);ev('bedug',2.1);e=omong('N5',.45);adegan('D1',e+.55)
e=omong('E1',.18);adegan('D2',e+.30)
e=omong('D2',.15);WK['besok']=e+.10;omong('T3',e+.14);omong('U2',e+.19);e=omong('R3',e+.10);adegan('D3',e+.40)
ev('lari',.0,.8);adegan('D4',2.5)
ev('angin',0);e=omong('N6',.55);adegan('E0',e+.45)
e=omong('R4',.20);e=omong('D3',e+.30);adegan('E1',e+.85)
ev('mobil',0);e=omong('U3',.45);adegan('E2',max(2.8,e+.9))
e=omong('R5',.25);ev('gim',0,.5);e=omong('T4',e+.40);adegan('E3',e+1.05)
ev('jangkrik',0);e=omong('N7',.35);WK['lampu']=e-.62;ev('lampu',e-.62);adegan('F1',e+.75)
ev('tendang',.12,.45);ev('gulir',.2);adegan('F2',1.75);e=omong('R6',.55);adegan('F3',e+1.35)
ev('rumput',0);ev('burungsore',0);e=omong('N8',.55);adegan('G1',e+.50)
e=omong('N9',.70);WK['N9b']=.70;L=e+.35;adegan('G2',L*.52);adegan('G3',L*.48+.5)
ev('jepret',1.75);adegan('G4',2.5)
CHAT0=t;ev('ketik',.35);WK['kirim']=1.25;ev('kirim',1.25);WK['c1']=3.30;C1=t+3.30   # chat pertama jatuh tepat di 2:02,04 lagunya
WK['c2']=WK['c1']+2.30;WK['c3']=WK['c1']+3.70+.02;[ev('notif',WK[c]) for c in('c1','c2','c3')]
KL+=[('D4',t+WK['c1']+.12),('U4',t+WK['c2']+.10),('T5',t+WK['c3']+.12)];adegan('H1',WK['c3']+.12+D('T5')+.35)
ev('ketawag',.5);adegan('H2',3.1)
e=omong('N10',.45);e=omong('N11',e+.35);WK['bocil']=1.0;ev('bocilmain',.8);adegan('I1',e+2.3)
TOT=t;LAGU=122.04-C1   # detik lagu saat video mulai
if __name__=='__main__':
    json.dump(N,open(HERE+'jumlah.json','w'));json.dump({**WK,**{'D_'+k:round(D(k),3) for k in TX}},open(HERE+'waktu.json','w'));[print(s[0],round(s[1],2),round(s[2],2)) for s in SH];print('TOTAL',round(TOT,2),'gambar',sum(N.values()),'lagu mulai',round(LAGU,2),'chat',round(C1,2))

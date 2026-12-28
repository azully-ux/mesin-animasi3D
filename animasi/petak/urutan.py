"""Urutan adegan & waktu Petak Umpet. python3 urutan.py -> waktu.json, jumlah.json. FPG = gambar 3D per detik"""
import json,os,re,math
HERE='/home/user/animasi/petak/';FPG=12
TX=dict(N1='Kata Bapak, / ini cuma / main *petak *umpet.',B1='Kalau Arka *nggak *nangis / sampai *pagi, / Arka *menang.',
N2a='Gua sama Bapak / cuma tinggal *berdua.',N2b='Tiap sore, / kita main *petak *umpet.',N2c='Bapak jago banget. / Gua *selalu *kalah.',A1='Pak! / Aku *nyerah!',B2='Nah! / Bapak *menang *lagi!',N2d='Aturannya cuma *satu. / Kalau gua *nyerah, / Bapak harus *keluar.',
A2='Pak, / kok ada *air?',B3a='Ssst. / Itu airnya / yang *jaga.',B3b='Kita jangan sampai / *ketangkep.',B4='Naik meja, / *sepuluh *poin!',A3='Kalau naik / *lemari?',B5='*Dua *puluh!',A4='Kalau *genteng?',B6='Wah, / itu *lima *puluh!',
N3a='Gua *ketawa terus.',N3b='Gua nggak tau, / tiap gua nengok / ke arah lain,',N3c='*senyum Bapak *hilang.',
A5='Pak, / bannya cuma *satu?',B7='Iya. / Itu *hadiah, / buat yang poinnya / paling *banyak.',B8='Nanti kalau ada *senter, / tiup yang *kenceng. / *Seratus *poin.',B9='Sekarang, / giliran Bapak / yang *ngumpet.',B9b='Tutup mata. / Hitung sampai *seratus, ya.',A6='Jangan *jauh-jauh ya, Pak.',B10='Nggak. / Bapak *deket kok.',A7='Satu, / dua, / tiga, / empat...',
A8='Sembilan puluh delapan, / sembilan puluh sembilan, / *seratus!',N4='Pas gua buka mata, / Bapak udah *nggak *ada.',A9='Wah... / Bapak *jago *banget / ngumpetnya.',O1='Di sana! / Ada *anak *kecil!',O2='Dek, / kamu *sendirian?',A10a='Nggak, / sama *Bapak.',A10b='Tapi Om jangan kasih tau / Bapak ngumpet di mana, ya.',A10c='Nanti aku *curang.',O3='Iya... / Om *nggak *bilang.',
N5a='Semalaman, / gua *nggak *nangis / sama sekali.',A11='Pak, udah pagi. / Aku *menang!',N5b='Tapi Bapak... / nggak *keluar-keluar.',N6a='Besoknya, gua *cari. / Di kolong meja.',N6b='Di belakang tenda.',N6c='Di balik jemuran.',N6d='Lama-lama, / gua *berhenti nyari.',N6e='Bukan karena ketemu. / Tapi karena gua / udah *ngerti.',
N7a='*Dua *puluh *tahun kemudian, / gua balik / ke rumah itu.',N7b='Aturannya masih *sama. / Kalau gua *nyerah... / Bapak harus *keluar.',D1='Sembilan puluh sembilan. / *Seratus.',D2='Pak... / aku *nyerah.',D3='*Keluar dong, Pak.',
N8a='Ternyata malam itu, / Bapak *nggak *pernah *ngumpet.',N8b='*Semalaman... / dia yang *megangin / ban gua.',A12='*Ketemu!',B11='Iya... / Arka *menang.')
VO=json.load(open(HERE+'suara_pakai.json')) if os.path.exists(HERE+'suara_pakai.json') else {}
suku=lambda s:len(re.findall('[aiueo]',re.sub(r'(.)\1+',r'\1',s.lower())))
def D(k):return VO[k][2]-VO[k][1] if k in VO else suku(TX[k])/5.3+.35*TX[k].count('...')+.12*TX[k].count('/')
BT=json.load(open(HERE+'beat.json')) if os.path.exists(HERE+'beat.json') else dict(p2=60.,jeda=.75)   # beat: detik beat di lagu Part 2, jarak antar beat
SH=[];KL=[];EV=[];N={};WK={};t=0
def omong(k,s):WK[k]=round(s,3);KL.append((k,t+s));return s+D(k)
def adegan(k,d,z=(1.,1.04),g=(0,0,0,0),pakai=None,mulai=0):   # z zoom awal-akhir; g geser x0,y0,x1,y1 (pecahan layar); pakai = pinjam gambar shot lain
    global t
    SH.append((k,t,d,z,g,pakai or k,mulai));WK['L_'+k]=round(d,3);WK['T_'+k]=round(t,3)
    if not pakai:N[k]=int(math.ceil(d*FPG))+1
    t+=d
ev=lambda n,s,g=1.:EV.append((n,t+s,g))
# ---------- PART 1
e=omong('N1',.35);adegan('A1',e+.20,(1.,1.09));e=omong('B1',.25);adegan('A2',e+.35,(1.,1.06));adegan('A3',3.0,(1.12,1.))
e=omong('N2a',.55);adegan('B1',e+.25,(1.,1.05));e=omong('N2b',.05);adegan('B2',e+.25,(1.04,1.));e=omong('N2c',.05);adegan('B3',e+.45,(1.,1.07));e=omong('A1',.20);adegan('B4',e+.25,(1.,1.08));e=omong('B2',.25);adegan('B5',e+.55,(1.06,1.));e=omong('N2d',.15);adegan('B6',e+.75,(1.,1.08))
e=omong('A2',.9);adegan('C1',e+.30,(1.,1.05));e=omong('B3a',.20);e=omong('B3b',e+.15);adegan('C2',e+.25,(1.,1.06));e=omong('B4',.15);adegan('C3',e+.15,(1.05,1.));e=omong('A3',.05);adegan('C4',e+.08,(1.,1.05));e=omong('B5',.02);adegan('C5',e+.10,(1.,1.05));e=omong('A4',.05);adegan('C4b',e+.10,(1.05,1.09),pakai='C4',mulai=.3);e=omong('B6',.05);adegan('C5b',e+.40,(1.05,1.11))
e=omong('N3a',.30);adegan('D1',e+.45,(1.,1.06));e=omong('N3b',.05);e=omong('N3c',e+.10);adegan('D2',e+.85,(1.,1.12))
e=omong('A5',1.1);adegan('E1',e+.20,(1.,1.10));e=omong('B7',.15);adegan('E2',e+.25,(1.,1.06));e=omong('B8',.30);adegan('E3',e+.25,(1.,1.06));e=omong('B9',.15);e=omong('B9b',e+.25);adegan('E4',e+.30,(1.,1.09));e=omong('A6',.20);e=omong('B10',e+.30);adegan('E5',e+.55,(1.,1.08));e=omong('A7',.40);WK['krek']=e+.15;adegan('E6',e+.35,(1.,1.10));adegan('X1',3.2,(1,1),pakai='-')
TP2=t
# ---------- PART 2
e=omong('A8',.8);adegan('G1',e+.30,(1.,1.08));e=omong('N4',.35);adegan('G2',e+.70,(1.10,1.));e=omong('A9',.25);adegan('G3',e+.35,(1.,1.06));e=omong('O1',1.5);adegan('G4',e+.25,(1.,1.06));e=omong('O2',.25);adegan('G5',e+.20,(1.,1.03));e=omong('A10a',.15);e=omong('A10b',e+.30);e=omong('A10c',e+.12);adegan('G6',e+.20,(1.,1.08));e=omong('O3',1.1);adegan('G7',e+.75,(1.,1.08))
e=omong('N5a',.45);adegan('H1',e+.25,(1.,1.06));e=omong('A11',.25);adegan('H2',e+.30,(1.,1.04));e=omong('N5b',.15);adegan('H3',e+.65,(1.10,1.))
e=omong('N6a',.10);adegan('I1',e+.10,(1.,1.05));e=omong('N6b',.05);adegan('I2',e+.20,(1.,1.05));e=omong('N6c',.05);adegan('I3',e+.55,(1.,1.06));e=omong('N6d',.15);e=omong('N6e',e+.35);adegan('I4',e+.75,(1.12,1.))
e=omong('N7a',.55);adegan('J1',e+.30,(1.,1.07));e=omong('N7b',.15);adegan('J2',e+.45,(1.,1.07));e=omong('D1',.35);adegan('J3',e+.40,(1.,1.05));e=omong('D2',.35);e=omong('D3',e+.75);adegan('J4',e+.45,(1.,1.10));adegan('J5',1.9,(1.,1.05))
TB=t;j=BT['jeda'];kb=lambda d:max(1,round(d/j))*j   # semua potongan puncak jatuh tepat di beat
b_=lambda k,n,z,**q:adegan(k,n*j,z,**q)
nb=max(3,round(2.3/j));b_('K1',nb,(1.,1.06))
e=omong('N8a',.15);n8=max(2,math.ceil((e+.3)/j/2));b_('K2',n8,(1.05,1.));b_('K3',n8,(1.,1.08))
e=omong('N8b',.15);n8=max(2,math.ceil((e+.3)/j/2));b_('K4',n8,(1.,1.06));b_('K5',n8,(1.08,1.))
for i,(p,m) in enumerate((('B2',.6),('B5',.45),('C3',.3),('D1',.3),('B6',.8),('E5',.3))):b_(f'KF{i+1}',max(1,round(.8/j)),(1.04,1.08),pakai=p,mulai=m)
nb=max(3,round(2.6/j));b_('K6',nb,(1.,1.10))
WK['T_gold']=t;omong('A12',1.15);nb=max(4,round(3.2/j));b_('K7',nb,(1.,1.06))
e=omong('B11',1.2);nb=math.ceil((e+.8)/j);b_('K8',nb,(1.,1.10));adegan('K9',5.2,(1.10,1.))
TOT=t
if __name__=='__main__':
    json.dump(N,open(HERE+'jumlah.json','w'));json.dump({**WK,**{'D_'+k:round(D(k),3) for k in TX}},open(HERE+'waktu.json','w'));print(' '.join(f'{s[0]}:{s[1]:.1f}+{s[2]:.2f}' for s in SH));print('P1',round(TP2,1),'P2',round(TOT-TP2,1),'puncak',round(TOT-TB,1),'gambar',sum(N.values()))

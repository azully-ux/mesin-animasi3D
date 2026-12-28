# ---------- urutan adegan Numpang Makan ----------
RM={};GETAR=[];HENING=('F1','F2','J5');BIBIR=('P1','P2','P3','P4','D1','D2','D3','E1','E2','E3','F1','F2','G1','G3','G4','H2','H4','I1','J5')
def getar(s,d,a):GETAR.append((t+s,t+s+d,a*.6))
# --- 1. luar tenda ---
ev('perut',.12);getar(.12,.95,7);ev('ayamkaget',1.12);tj(1.12,.09);e=ucap('N1',1.35);adegan('A0',mulai('N1','duit')+1.35,1.,1.05)
WK['A1']=0;adegan('A1',e-SH[-1][2]+.45,1.,1.05)
WK['A2']=.55;ev('endus',.15);e=ucap('N2',.20);WK['A2l']=e+.05;ev('wus',e+.02);adegan('A2',e+.85)
# --- 2. masuk ---
MSK=t;adegan('B0',2.3,1.,1.04)
RAME=t;adegan('B1',1.9,1.,1.05)
sapu(1);e=ucap('P1',.12);adegan('P1',e+.22)
e=ucap('K1',.45);adegan('P2',e+.25,1.,1.05)
e=ucap('P2',.08);tj(.08,.05);adegan('P3',e+.25,1.,1.05)
tj(0,.04);e=ucap('K2',.55);adegan('P4',e+.65,1.,1.10)
# --- 3. makan ---
MKN=t;sapu(-1);[ev('kunyah',i*.62) for i in range(6)];WK['C1a']=1.15;WK['C1b']=2.25;[ev('piring',q,g) for q,g in((.05,.6),(1.15,.8),(2.25,1.2))];tj(1.15,.06);tj(2.25,.10);e=ucap('N3',.55);adegan('C1',max(3.5,e+.4),1.,1.04)
DIAM.append([t+.25,t+2.3]);WK['C2']=.85;ev('sendawa',.85);getar(.85,1.0,17);ev('wus',.95,.7);adegan('C2',2.45)
# --- 4. Ibu Heboh ---
e=ucap('I1',.10);adegan('D1',e+.22)
e=ucap('K3',.35);adegan('D2',e+.25)
e=ucap('I2',.12);tj(.12,.07);tj(mulai('I2','pak')+.12,.07);tj(mulai('I2','ini')+.12,.08);getar(.12,e,4);adegan('D3',e+.2,1.,1.04)
ev('jreng',.0,.9);ev('toleh',.05);tj(.35,.12);adegan('D4',1.15,1.,1.22)
# --- 5. sambutan ---
SMB=t;ev('dengung',.0,.7);e=ucap('M1',.40);WK['E1b']=e+.02;ev('wus',e,.6);adegan('E1',e+.45)
ev('dengung',.05);e=ucap('K4',.95);adegan('E2',e+.75,1.,1.10)
ev('nangis',.05);e=ucap('B1',.55);ev('ingus',e+.10);adegan('E3',e+1.05,1.,1.05)
# --- 6. ketahuan ---
ev('tepuk',.0);WK['F1k']=.75;KILAT.append(t+.75);ev('kamera',.75);WK['F1t']=1.35;s=2.05;MATI=t+1.45;ev('kaset',1.40);DIAM.append([MATI,0]);e=ucap('C1',s);adegan('F1',e+.35,1.,1.08)
e=ucap('K5',.55);adegan('F2',e+.55,1.,1.10)
tj(.05,.08);e=ucap('C2',.10);getar(.1,e,5);ev('gebrak',.05,.6);adegan('G1',e+.2,1.,1.05)
WK['G2a']=.55;WK['G2b']=1.25;ev('pop',.58);[ev('pop',1.28+.085*i,.55+.03*i) for i in range(12)];adegan('G2',2.65,1.,1.05)
e=ucap('M2',.15);adegan('G3',e+.40,1.,1.05)
WK['G4']=.15;KBR=t+.15;DIAM[-1][1]=KBR;ev('jreng',.10,.9);tj(.15,.14);getar(.15,1.2,10);e=ucap('I3',.15);ev('jerit',.45);adegan('G4',e+.55,1.,1.05)
# --- 7. lari massal ---
LARI=t;ev('gemuruh',0);sapu(1);getar(0,2.6,7);adegan('H1',2.6)
sapu(-1);ev('gemuruh',0,.8);ev('kelontang',.1,.8);e=ucap('O1',.12);adegan('H2',e+.35)
sapu(1);ev('gemuruh',0,.9);getar(0,2.7,5);adegan('H3',2.7)
sapu(-1);ev('gemuruh',0,.7);ev('kelontang',1.2,.7);e=ucap('M3',.10);adegan('H4',e+.40)
# --- 8. motor ---
ev('jreng',0,.6);WK['I1p']=.0;e=ucap('C3',.45);tj(.45,.08);getar(.45,1.,5);adegan('I1',e+.45,1.,1.06)
ev('klik',.30);ev('klik',.48);ev('mesin',.75);WK['J1']=1.55;getar(.8,1.2,6);adegan('J1',1.75)
NGG=t;ev('ngegas',0);getar(0,1.7,10);adegan('J2',1.7)
ev('ngegas2',0);WK['J3']=.42;ev('ayamjerit',.42);tj(.42,.16);adegan('J3',1.15)
ev('decit',0);WK['J4']=.85;ev('gubrak',.85);ev('gubrak2',1.02);getar(.85,.6,24);WK['J4p']=1.62;ev('plung',1.62);ev('plung2',1.74);adegan('J4',2.6)
WK['J5']=.55;ev('blup',.10);ev('pop',.55);ev('pop',.72,.8);e=ucap('S1',1.65);WK['J5a']=e+.12;ev('ayam',e+.18);adegan('J5',e+1.0,1.,1.07)
# --- 9. penutup ---
AKH=t;sapu(1);ev('sorak',.0);e=ucap('N4',.20);WK['K1']=.35;adegan('Z1',e+1.0,1.,1.06)
LN={s[0]:s[2] for s in SH};TOT=t;S0={s[0]:s[1] for s in SH}
if FR=='waktu':
    json.dump(N,open(HERE+'jumlah.json','w'));json.dump({k:round(v,3) for k,v in WK.items()},open(HERE+'waktu.json','w'));print('TOTAL',round(TOT,2),'gambar',sum(N.values()));[print(s[0],round(s[1],2),round(s[2],2),N[s[0]]) for s in SH];sys.exit()

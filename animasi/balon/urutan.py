# ---------- Balon Pulang: urutan adegan; J(w) = jeda hening yang melar supaya total pas 3 menit ----------
TARGET=180.
def O_(k,s):WK[k]=round(s,3);return omong(k,t+s)-t
def J(w=1.):
    global BB_
    BB_+=w;return w*PAD
def G_(k,d,z0=1.,z1=1.04,py=.5):WK.setdefault('_d',{})[k]=round(d,3);adegan(k,d,z0,z1,py)
B0_=0
# teaser
ev('dengung',.3);WK['T0_tarik']=2.2;ev('derit',2.2,.5);G_('T0',5.2+J(.4),1.,1.06);ev('kring5',.45);G_('X0',3.6)
# pasar malam (santai)
PSR=t;G_('A1',O_('N2',O_('N1',.5)+.35)+.45,1.,1.02);e=O_('N3',.35);G_('A2',e+.9+J(.3),1.,1.05);G_('A3',O_('N4',.35)+.55+J(.2),1.,1.);
BDT=t;G_('A4',O_('N5',.45)+.7+J(.3),1.,1.06)
G_('B1',O_('N6',.35)+.35,1.,1.03);e=O_('K1',.25);G_('B2',e+1.0+J(.7),1.,1.05);WK['geleng']=0;e=O_('B1',.7+J(.4));G_('B3',e+.8+J(.3),1.,1.07);e=O_('K2',.25);WK['sodor']=round(e+.7+J(.6),3);e=O_('B2',WK['sodor']+1.5);G_('B4',e+.8+J(.2),1.,1.03);G_('B5',O_('N8',O_('N7',.35)+.35)+.6+J(.3),1.,1.05)
# jalan pulang
JLN=t;ev('langkah',0,1.);G_('C1',3.6+J(.3),1.,1.);G_('C2',O_('N10',O_('N9',.45)+.65)+.8+J(.3),1.,1.10)
L1=t+.35+J(.3);WK['L1']=round(L1-t,3);ev('kring1',L1-t);e=O_('N11',L1-t+1.0);WK['nengok']=round(e+.35,3);G_('D1',O_('N12',e+1.25)+.7+J(.6),1.,1.05)
L2=t+.5;ev('kring2',.5);e=O_('N13',1.5);WK['lihat2']=round(e+.2,3);G_('D2',O_('N14',e+.8)+.7+J(.6),1.,1.55);G_('D3',O_('N15',.55)+.9+J(.4),1.,1.06)
L3=t+.4;ev('kring3',.4);e=O_('N16',1.4);G_('E1',O_('N17',e+.7)+.6+J(.5),1.,1.25);ev('balon',.05);WK['lepas']=.25;G_('E2',O_('K3',.35)+.65,1.,1.);G_('E3',O_('N18',.7)+.8+J(.4),1.15,1.35);WK['raih']=round(O_('N19',.2)+.05,3);ev('balon',WK['raih']+.1,.6);G_('E4',WK['raih']+.75,1.,1.);WK['tatap']=round(.35+J(.2),3);ev('duk',WK['tatap'],.9);G_('E5',O_('N20',WK['tatap']+.4)+.6+J(.3),1.35,1.6)
L4=t+.4;ev('kring4',.4,1.25);e=O_('N21',1.4);G_('F1',O_('N22',e+.7)+.8+J(.6),1.,1.35);LRI=t;ev('lari',0,1.);G_('F2',4.2+J(.3),1.,1.)
# rumah
RMH=t;ev('gedor',.33,1.1);WK['kunci']=1.1;ev('kunci',1.1);G_('G1',O_('N23',1.9)+.6,1.,1.04);KRN=t;e=O_('M1',.9+J(.3));e=O_('K5',e+.5);WK['berhenti']=round(e+.35,3);G_('G2',O_('M2',e+1.2+J(.4))+1.0+J(.4),1.,1.10)
KMR=t;G_('H1',O_('N24',.5)+.9,1.,1.04);HNG=t;G_('H2',O_('N26',O_('N25',1.0+J(.4))+.8+J(.3))+1.1+J(.7),1.,1.10)
WK['tarik']=.8;ev('derit',.7,.7);L5=t+2.1;ev('kring5',2.1,1.3);G_('H3',4.0+J(.5),1.,1.08);WK['geser']=.4;e=O_('N27',2.6+J(.5));G_('H4',O_('N28',e+.55)+1.0+J(.4),1.,1.12);WK['miring']=.7;e=O_('B3',2.4+J(.5));MATI=t+e+.75;ev('saklar',MATI-t,1.);G_('H5',MATI-t+.05,1.,1.12);G_('X1',2.6);TOT=t

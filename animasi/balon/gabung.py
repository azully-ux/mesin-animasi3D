"""python3 gabung.py FOLDER_FRAME keluaran.mp4  |  python3 gabung.py waktu   (tulis waktu.json & jumlah.json dari suara asli)
suara_pakai.json: kunci -> [berkas, awal, akhir]; yang belum ada diperkirakan dari jumlah suku kata (bisu)."""
import sys as _s;_s.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN
import glob,re,sys,os,math,json,subprocess,numpy as np,skia,soundfile as sf
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))+'/';FR=sys.argv[1];VO=json.load(open(HERE+'suara_pakai.json'));W,H,FPS,SR=1080,1920,60,48000
TX=dict(N1='Malam itu, / aku main / ke *pasar *malam.',N2='Lampunya / banyak banget! / Gulalinya juga / *gede *banget!',N3='Abang komidi putar / dadah ke aku. / Tapi... / *senyumnya *lama banget.',N4='Rumahku deket, / jadi aku / *pulang *sendiri.',N5='Di pintu keluar, / ada *badut. / Dia *sendirian.',N6='Di kerahnya / ada *lima *lonceng. / Yang satu *kebalik.',N7='Dia nggak senyum. / Nggak dadah.',N8='Tapi *balonnya bagus. / Jadi / *kubawa *pulang.',
 N9='Itu rumah Dinda. / Udah lama / *kosong.',N10='Eh... / di jendelanya / ada *balon *merah juga.',N11='Lonceng / *pertama.',N12='Aku nengok. / *Nggak ada / siapa-siapa.',N13='Lonceng / *kedua.',N14='Di kaca warung... / ada *badut tadi.',N15='Pas aku nengok... / *nggak *ada.',N16='Lonceng / *ketiga.',N17='Di kaca mobil... / dia *makin *deket.',N18='Pas balonnya lepas... / dia kayak / *nggak *bisa / *lihat aku.',N19='Tapi aku inget. / *Jangan *dilepas.',N20='Pas kupegang lagi... / dia langsung / *lihat ke aku.',N21='Lonceng / *keempat.',N22='Dia... / di *belakangku.',
 N23='Pintunya / udah dikunci. / Aku udah *aman.',N24='Balonnya kuiket / di samping kasur.',N25='Tapi... / loncengnya / kan *lima.',N26='Yang bunyi... / baru *empat.',N27='Aku *nggak *pernah / ngasih tahu / rumahku...',N28='tapi balonnya... / *kubawa *pulang.',
 K1='Om badut, / loncengnya / kok ada yang *kebalik?',K2='Kata Mamah, / nggak boleh / ngasih tahu / *orang *asing.',K3='Eh, / *balonku!',K5='*Sendiri, Mah.',B1='*Rumahmu... / di mana?',B2='*Jangan *dilepas.',B3='*Di *sini... / *rumahmu.',M1='Pulang / sama *siapa?',M2='Oh... / kirain *berdua.')
def suku(w):
    w=w.lower();return {'s.pd.':3,'spp-nya':4}.get(w.strip('*!'),max(1,len(re.findall('[aiueo]+' if 'ai' in w or 'au' in w else '[aiueo]',w))))
_au={}
def klip(k):
    f,a,b=VO[k]
    if f not in _au:_au[f]=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=_au[f];i=int((a-.05)*SR);x=np.concatenate([np.zeros(max(0,-i)),x[max(0,i):int((b+.12)*SR)]]).copy();n=int(.03*SR);x[:n]*=np.linspace(0,1,n);n=int(.09*SR);x[-n:]*=np.linspace(1,0,n);return x
BISU={k for k in TX if k not in VO};DK={k:(sum(suku(w) for w in TX[k].replace(' / ',' ').split())/5.4+.12+.28*TX[k].count('...')+.12*TX[k].count('. /')) for k in BISU}
D=lambda k:DK[k] if k in BISU else VO[k][2]-VO[k][1]
def kata(k):   # [(kata,gaya,awal)] per potong teks, awal dihitung dari energi suara asli
    cs=[[(w.lstrip('*!'),1 if w[0]=='*' else 2 if w[0]=='!' else 0,suku(w)) for w in q.split()] for q in TX[k].split(' / ')];ws=[w for q in cs for w in q];d=D(k)
    if k in BISU:on=np.ones(int((d+.2)*100))
    else:x=klip(k);n=SR//100;e=np.sqrt(np.convolve(x**2,np.ones(2*n)/(2*n),'same')[::n]);on=(e>max(.004,e.max()*.045)).astype(float)
    on[:5]=0;on[int((d+.06)*100):]=0;ck=np.cumsum(on);ck/=ck[-1];tot=sum(w[2] for w in ws);c=0;T=[]
    for w in ws:T.append(max(0,int(np.searchsorted(ck,c/tot+1e-6))/100-.05));c+=w[2]
    if k not in BISU:   # kunci kata sesudah tanda baca ke jeda asli
        v=[i for i in range(len(on)) if on[i]];J=[(i,j) for i,j in zip(v,v[1:]) if j-i>13];pt=[i for i in range(1,len(ws)) if ws[i-1][0][-1] in ',.?!']
        if len(J)>len(pt):J=sorted(sorted(J,key=lambda q:q[0]-q[1])[:len(pt)])
        if len(J)==len(pt) and pt:
            B=[(0,0.)]+[(p,j/100-.05) for p,(i,j) in zip(pt,J)]+[(len(ws),d)]
            for (k0,x0),(k1,x1) in zip(B,B[1:]):
                i0,i1=int((x0+.05)*100),int(min(d+.05,x1+.05)*100);s=np.cumsum(on[i0:i1]);s=s/max(1,s[-1]);wt=[w[2] for w in ws[k0:k1]];c=0
                for q in range(k0,k1):T[q]=x0 if q==k0 else (i0+int(np.searchsorted(s,c/sum(wt)+1e-6)))/100-.05;c+=ws[q][2]
        else:print('jeda beda',k,len(J),len(pt))
    if os.environ.get('SEL')!='1' and k in KJ and len(KJ[k])==len(ws):T=KJ[k]
    o=[];i=0
    for q in cs:o.append([(w[0],w[1],T[i+j]) for j,w in enumerate(q)]);i+=len(q)
    return o
KJ=json.load(open(HERE+'kata.json')) if os.path.exists(HERE+'kata.json') else {}   # waktu kata hasil penyelarasan (selaras.py)
KT={k:kata(k) for k in TX}
mulai=lambda k,p:next(w[2] for q in KT[k] for w in q if w[0].lower().startswith(p))
SH=[];KL=[];EV=[];PZ=[];CB=[];DIAM=[];t=0;N={};WK={}
def omong(k,s):KL.append((k,s));return s+D(k)
def adegan(k,d,z0=1.,z1=1.03,py=.5):
    global t
    SH.append((k,t,d,z0,z1,py));N[k]=int(math.ceil(d*24))+1;t+=d
ev=lambda n,s,g=1:EV.append((n,t+s,g))
sapu=lambda s=1:CB.append((t,s))
tj=lambda s,a=.06:PZ.append((t+s,a))
PAD=0;_ur=compile(open(HERE+'urutan.py').read(),'urutan','exec');BB_=0
for _ in range(2):   # putaran kedua: jeda hening diisi sampai pas 3 menit
    SH.clear();KL.clear();EV.clear();N.clear();WK.clear();t=0;BB_=0;exec(_ur);PAD=PAD or (TARGET-TOT)/BB_
if FR=='waktu':
    json.dump(N,open(HERE+'jumlah.json','w'));json.dump(WK,open(HERE+'waktu.json','w'));print('TOTAL',round(TOT,2),'PAD',round(PAD,2),'gambar',sum(v for k,v in N.items() if k[0]!='X'));print(' '.join(f'{s[0]}:{s[1]:.1f}/{s[2]:.2f}' for s in SH));sys.exit()
OUT=(sys.argv+['x'])[2];CUES=[];LT=.06;LB=.06   # subtitle muncul tepat saat katanya terdengar; gambar bibir digeser supaya tidak mendahului suara
for k,s in sorted([q for q in KL if 1],key=lambda q:q[1]):
    for q,r in zip(KT[k],KT[k][1:]+[None]):CUES.append([[(w[0],w[1]) for w in q],[s+w[2]+LT for w in q],s+r[0][2]+LT if r else s+D(k)+.28])
for q,r in zip(CUES,CUES[1:]):q[2]=min(q[2],r[1][0])
# ---------- suara ----------
exec(compile(open(HERE+'campur.py').read(),'campur','exec'))
exec(compile(open(HERE+'tampil.py').read(),'tampil','exec'))

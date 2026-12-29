"""python3 gabung.py FOLDER_FRAME keluaran.mp4  |  python3 gabung.py waktu   (tulis waktu.json & jumlah.json dari suara asli)
suara_pakai.json: kunci -> [berkas, awal, akhir]; yang belum ada diperkirakan dari jumlah suku kata (bisu)."""
import sys as _s;_s.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN
import glob,re,sys,os,math,json,subprocess,numpy as np,skia,soundfile as sf
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))+'/';FR=sys.argv[1];VO=json.load(open(HERE+'suara_pakai.json'));W,H,FPS,SR=1080,1920,60,48000
TX=dict(N1='Ada satu *foto / di rumahku, / yang harusnya / *nggak *pernah *dibuka.',N2='Hari ini / aku *ulang *tahun / yang keenam belas. / Kayak biasa, / Mamah ngeluarin / *album *lama.',N3='Isinya / *aib semua.',N4='Anehnya, / aku *nggak *ingat / satu pun foto ini. / Ya wajar, / namanya juga / masih kecil.',N5='Terus aku sadar. / Ada *satu *orang, / yang *selalu / ikut di foto.',N6='Tiap aku / tambah umur, / dia tambah *dekat.',N7='Dan *mukanya, / nggak pernah / *kelihatan.',N8='Mamah baca / tulisan itu. / Terus dia / ngelihat aku, / kayak ngelihat / *orang *asing.',N9='Pertanyaannya / gampang. / Tapi aku / *nggak *tahu / *jawabannya.',
 NA='Malam itu, / Mamah / *ngunci *pintu. / Bukan dari maling. / Tapi dari *aku.',NB='Fotonya jatuh / di lantai. / Akhirnya, / aku baca *sendiri.',NC='Aku buka / albumnya lagi. / Kali ini, / ada *anak *kecil / yang makin *dekat.',ND='Dia lagi / *jalan *pulang.',NE='Cuma ada / satu cara / buat mastiin. / *Cermin.',NF='Sekarang / aku *ingat. / Aku *nggak *pernah / punya masa kecil. / Aku cuma *ngambil / punya *dia.',NG='Sekarang / aku di sini. / Di *balik *kaca.',NH='Coba buka / *album *lama kamu. / Hitung *orangnya. / Ada yang / *ngadep *belakang, / nggak?',
 K1='Mah, / ini siapa? / *Botak banget!',K2='Pantes / nggak pernah dipajang / di ruang tamu.',K3='Oyen, / sini, sini...',K4='Lah, / kok *galak?',K5='Umur *empat... / Mah, / yang di *pagar / itu siapa?',K6='Umur *lima. / Kok dia / ada *lagi? / Di *teras.',K7='Umur *enam. / Dia udah / di *pintu. / Kok ngadep / *belakang terus, sih?',K8='Umur *tujuh... / Mah, / dia di *belakang *aku.',K9='Kepalanya... / mulai *nengok.',KA='Umur *delapan. / Lah, / dia *hilang.',KB='Tulisannya / apa, Mah?',KC='Mah? / Kok *mundur?',KD='Nama aku... / nama aku...',KE='Mah, / *buka pintunya. / Ini *aku, Mah.',KF='Mah... / yang di rumah itu... / *bukan *aku.',KG='Ini siapa, / yang *nangis / di pagar?',KH='Umur *sepuluh, / dia di *teras. / Umur *tiga *belas, / dia di *pintu.',KI='Itu... / *muka *aku.',KJ='Terus... / *aku *siapa?',KK='Kok... / yang kelihatan / *punggung?',KL='*Jangan *nengok... / *jangan *nengok...',KM='*Mah! / Aku di sini! / *Mah!',KN='*Jangan ditutup, / Mah... / *jangan *ditutup...',
 M1='Ayo, / *senyum semuanya!',M2='Eh... / *itu *siapa?',M3='Ya *kamu, lah! / Kepala kamu dulu / kayak *telur *asin.',M4='Dari dulu / *kucing nggak ada / yang mau sama kamu. / Padahal pas kecil / nempel terus.',M5='Mana? / Oh, / tetangga kali.',M6='Nak... / waktu itu / yang dateng / *cuma keluarga kita.',M7='Eh, / di baliknya / ada *tulisan. / Ini tulisan kamu / waktu kecil.',M8='Kamu... / *nama *panjang kamu / *siapa?',M9='*Jangan masuk! / Kamu *bukan / *anak *Mamah!',MA='Anak Mamah / *di *mana?',MB='Nak? / Ini... / *beneran kamu?',MC='*Maafin Mamah. / Mamah nggak tahu.',MD='Udah, ya. / Albumnya / kita *tutup.',
 T1='Mah... / yang di rumah itu / *bukan *aku.',T2='*Sekarang *gantian.',T3='Mah... / *aku *pulang.')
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
GUB=0;SH=[];KL=[];EV=[];PZ=[];CB=[];DIAM=[];t=0;N={};WK={}
def omong(k,s):KL.append((k,s));return s+D(k)
def adegan(k,d,z0=1.,z1=1.03,py=.5):
    global t
    SH.append((k,t,d,z0,z1,py));N[k]=int(math.ceil(d*24))+1;t+=d
ev=lambda n,s,g=1:EV.append((n,t+s,g))
sapu=lambda s=1:CB.append((t,s))
tj=lambda s,a=.06:PZ.append((t+s,a))
exec(compile(open(HERE+'urutan.py').read(),'urutan','exec'))
OUT=(sys.argv+['x'])[2];CUES=[];BIBIR=BB;LT=.06;LB=.06   # subtitle muncul tepat saat katanya terdengar; gambar bibir digeser supaya tidak mendahului suara
for k,s in sorted([q for q in KL if q[0]!='T1'],key=lambda q:q[1]):
    for q,r in zip(KT[k],KT[k][1:]+[None]):CUES.append([[(w[0],w[1]) for w in q],[s+w[2]+LT for w in q],s+r[0][2]+LT if r else s+D(k)+.28])
for q,r in zip(CUES,CUES[1:]):q[2]=min(q[2],r[1][0])
# ---------- suara ----------
exec(compile(open(HERE+'campur.py').read(),'campur','exec'))
exec(compile(open(HERE+'tampil.py').read(),'tampil','exec'))

"""python3 gabung.py FOLDER_FRAME keluaran.mp4  |  python3 gabung.py waktu   (tulis waktu.json & jumlah.json dari suara asli)
suara_pakai.json: kunci -> [berkas, awal, akhir]; yang belum ada diperkirakan dari jumlah suku kata (bisu)."""
import re,sys,os,math,json,subprocess,numpy as np,skia,soundfile as sf
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))+'/';FR=sys.argv[1];VO=json.load(open(HERE+'suara_pakai.json'));W,H,FPS,SR=1080,1920,60,48000
TX=dict(N1='Kamu *kebelet *berak. / Di rumah temen.',N2='Kalau ketahuan... / kamu *diledekin / sampai *lulus.',N3='Akhirnya, / kamu cari alasan.',K11='Tante... / numpang cuci tangan.',
 N4='Ternyata WC-nya / persis di sebelah / *meja *makan. / Suara sendok aja / kedengaran.',N5='Kamu nyalain keran, / biar nggak kedengaran. / Airnya *mati.',N6='Ya udah. / Kamu keluarin... / *pelan-pelan.',
 M13='Pah... / di luar ada yang / *balapan?',N7='Kamu siram. / Nggak turun. / Kamu siram lagi... / malah *naik.',K12='Eh... eh, eh! / Jangan *naik!',N8='Kamu panik. / Kamu kabur / lewat *jendela.',W14='!Gempa! / !Gempa!',
 N9='Di luar, / *satu *RT / udah ngumpul.',N10='Papa temen kamu, / jalan ke arah kamu.',P15='Om... / dulu juga *gitu.',P16='Itu... / *tragedi / tahun *2008.')
def suku(w):
    w=w.lower();return {'wc-nya':3,'rt':2,'2008.':7}.get(w.strip('*!'),max(1,len(re.findall('[aiueo]+' if 'ai' in w or 'au' in w else '[aiueo]',w))))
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
# ---------- urutan ----------
A1T=.75;WK['A1']=.75
ev('sendok',0,.8);ev('kruuk',A1T-.04);ev('henti',A1T+.30);tj(A1T,.05);e=omong('N1',t+A1T+.72)-t;adegan('A1',max(4.2,e+.12))
e=omong('N2',t+.08)-t;adegan('A2',e+.18);
a=omong('N3',t+.08)-t+.18;WK['A3k']=a;ev('kursi',a-.72);e=omong('K11',t+a)-t;adegan('A3',e+.38)
sapu(1);[ev('langkah',i/3.4+.02) for i in range(5)];ev('wus',-.06,.6);adegan('B0',1.65)
sapu(-1);ev('wus',-.08,.8);x=mulai('N4','suara');ev('sendok',.55,.35);ev('sendok1',.28+x-.05);e=omong('N4',t+.28)-t;ev('sendok1',e-.05);adegan('B1',e+.25)
ev('keran',.22);e=omong('N5',t+.06)-t;m=mulai('N5','airnya')+.06;WK['B2c']=max(2.0,m-.42);ev('tetes',WK['B2c']+.36);adegan('B2',max(e+.45,WK['B2c']+1.35))
DIAM.append([t-.1,0]);x=omong('N6',t+.25)-t;B3L=max(3.4,x+.75);WK['B3q']=B3L-1.5;adegan('B3',B3L,1.,1.05)
KN=t;ev('knalpot',0);adegan('C1',2.0);ev('piring',0);sapu(1);adegan('C2',1.5);sapu(1);ev('jatuhfoto',1.05);ev('pecah',.85,.8);adegan('C3',2.02);KN2=KN+5.17
ev('derit',.1);ev('kerupuk',.80);adegan('D1',1.5);WK['D1']=.25;e=omong('M13',t+.25)-t;adegan('D2',e+.85);DIAM[-1][1]=t
DIAM[-1][1]=t;ev('klik',.42);ev('siram',.5);s2=mulai('N7','malah')+.1;k2=mulai('N7','lagi')+.1;WK['E1b']=max(1.5,k2-.30);ev('klik',WK['E1b']);ev('siram',WK['E1b']+.08,.8);e7=omong('N7',t+.1)-t;L=s2-.05;adegan('E1',L)
sapu(1);ev('gluk',.35);WK['E2k']=e7-L+.18;e=omong('K12',t+WK['E2k'])-t;tj(WK['E2k'],.06);adegan('E2',e+.50,1.,1.06)
sapu(-1);ev('wus',-.08);WK['F1w']=max(1.3,D('N8')-.85);ev('gesek',.5);jt=WK['F1w']+.55;ev('gedebuk',jt+.52);tj(jt+.52,.09);omong('N8',t+.08);L=max(jt+1.05,D('N8')+.3);g=omong('W14',t+L-.48);ev('kaget',L-.55,.7);adegan('F1',L,1.,1.02)
DIAM.append([t-.75,t+1.2]);ev('ayam',.75,.8);ev('ramai',0);p=max(.95,g-t+.12);e=omong('N9',t+p)-t;ev('ayam2',e+.05,.8);adegan('F2',e+.55)
[ev('tapak',i/1.25+.05) for i in range(4)];e=omong('N10',t+.15)-t;adegan('G1',max(2.6,e+.35))
ev('tepuk',.26);WK['G2']=.62;e=omong('P15',t+.62)-t;adegan('G2',e+.95,1.,1.03)
sapu(1);WK['H1']=.62;e=omong('P16',t+.62)-t;adegan('H1',e+1.0)
DIAM.append([t-.35,t+2.95]);ev('kentut',.90);ev('kaget2',2.05,.40);ev('ayam',2.45,.6);adegan('H2',2.95,1.,1.04)
LN={s[0]:s[2] for s in SH};_b=WK['B2c'];_e=WK['E1b'];_f=jt   # (detik video, detik gambar) untuk adegan tanpa gerak mulut; gambarnya dirender sekali dengan jadwal tetap
RM=dict(B2=[(0,0),(_b,2.65),(_b+.45,3.1),(LN['B2'],min(4.6,2.65+LN['B2']-_b))],E1=[(0,0),(.6,.6),(_e-.1,1.65),(_e,1.75),(LN['E1'],min(2.56,1.75+LN['E1']-_e))],F1=[(0,0),(.45,.45),(_f-.05,1.80),(_f,1.85),(LN['F1'],min(3.06,1.85+LN['F1']-_f))])
TETAP={'A1':104,'A2':100,'B0':44,'B1':136,'B2':112,'B3':96,'C1':50,'C2':38,'C3':52,'D1':40,'E1':62,'F1':74,'F2':112,'G1':78,'H2':72}
for k,n in TETAP.items():
    N[k]=n
    if k not in RM:m=(n-1)/24;RM[k]=[(0,0),(LN[k],LN[k])] if LN[k]<=m else [(0,0),(m*.5,m*.5),(LN[k],m)]
TOT=t;S0={s[0]:s[1] for s in SH}
if FR=='waktu':
    j=json.load(open(HERE+'jumlah.json'));json.dump({**j,**N},open(HERE+'jumlah.json','w'));json.dump({**{k:round(v,3) for k,v in WK.items()},'F1w':1.3},open(HERE+'waktu.json','w'))
    print('TOTAL',round(TOT,2),'gambar',sum(N.values()));[print(s[0],round(s[1],2),round(s[2],2),N[s[0]],'(dulu',j.get(s[0]),')') for s in SH];print(WK);sys.exit()
OUT=sys.argv[2];CUES=[];LT=.06;LB=.06   # subtitle muncul tepat saat katanya terdengar; gambar bibir digeser supaya tidak mendahului suara
for k,s in sorted(KL,key=lambda q:q[1]):
    for q,r in zip(KT[k],KT[k][1:]+[None]):CUES.append([[(w[0],w[1]) for w in q],[s+w[2]+LT for w in q],s+r[0][2]+LT if r else s+D(k)+.28])
for q in CUES:
    if q[0][-1][0]=='2008.':q[0][-1]=('2008',1);q[0].append(('☠️',0));q[1].append(q[2]-.50);q[2]+=.55   # emote muncul di ujung kalimat
for q,r in zip(CUES,CUES[1:]):q[2]=min(q[2],r[1][0])
# ---------- suara ----------
def FC(a,w):n=2**math.ceil(math.log2(len(a)+len(w)));o=(len(w)-1)//2;return np.fft.irfft(np.fft.rfft(a,n)*np.fft.rfft(w,n),n)[o:o+len(a)]
def filt(w,lo,hi):F=np.fft.rfft(w);f=np.fft.rfftfreq(len(w),1/SR);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(w))
def ambil(f,a=0,d=None,lo=40,hi=15000):   # potong rekaman asli, rata-puncak 1
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',HERE+'sfx/'+f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=x[int(a*SR):int((a+d)*SR) if d else None];x=filt(x,lo,hi);n=int(.008*SR);x[:n]*=np.linspace(0,1,n);n=min(len(x)//3,int(.12*SR));x[-n:]*=np.linspace(1,0,n);return x/abs(x).max()
REK=dict(sendok=('cari/sendok_234470.mp3',0,2.6,.22),sendok1=('cari/sendok_847653.mp3',0,None,.30),kruuk=('cari/perut_618147.mp3',.0,1.25,.62),keran=('cari/keran_440761.mp3',.9,.95,.20),tetes=('cari/tetes_792932.mp3',0,None,.42),
 piring=('cari/piring_329557.mp3',2.2,4.2,.34),pecah=('cari/piring_27366.mp3',2.0,2.2,.40),jatuhfoto=('cari/piring_718308.mp3',0,None,.34),klik=('cari/sendok_847653.mp3',0,.12,.12),siram=('asli/1-51170-A-18.wav',0,4.,.26),gluk=('asli/3-112356-A-18.wav',0,4.,.30),
 wus=('cari/wus_169867.mp3',.55,.75,.20),gedebuk=('cari/jatuh_244259.mp3',0,None,.62),ayam=('cari/ayam_607245.mp3',.7,None,.26),ayam2=('cari/ayam_316920.mp3',0,None,.22),kaget=('cari/kaget_324898.mp3',.65,2.6,.24),kaget2=('cari/kaget_207779.mp3',0,None,.40),tepuk=('cari/kaki_702399.mp3',0,.35,.20),kentut=(('cari/kentutb_465486.mp3',0,1.3,.62) if os.environ.get('KB') else ('cari/kentutb_672206.mp3',.17,1.95,.62)))
def audio():
    n=int(TOT*SR);R=np.random.default_rng(1);V=np.zeros((n+SR*6,2));X=V.copy();Kn=V.copy();tt=lambda d:np.arange(int(d*SR))/SR;C={}
    def add(m,t,w,g=1,p=0):
        i=int(t*SR)
        if i<0:w=w[-i:];i=0
        w=w[:len(m)-i];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    def kayu(t,fs,g,p,dc=30):q=tt(.22);w=sum(a_*np.sin(6.283*f*q+i)*np.exp(-dc*(1+.5*i)*q) for i,(f,a_) in enumerate(zip(fs,(1,.6,.35,.2))));add(X,t,w*np.minimum(1,q*2500),g,p)
    ujung=lambda s0:next(s[1]+s[2] for s in SH if s[1]-1e-6<=s0<s[1]+s[2])
    kn,_=sf.read(HERE+'sfx/KNALPOT_FINAL.wav');kn=kn if kn.ndim==1 else kn.mean(1)
    if _!=SR:raise SystemExit('laju knalpot')
    for nm,s,g in EV:
        if nm in REK:
            f,a,d,v=REK[nm]
            if nm not in C:C[nm]=ambil(f,a,d)
            w=C[nm]
            if nm in('sendok','keran','piring','siram','gluk'):   # berhenti saat adegannya habis
                b=ujung(s+1e-3)+(3.45 if nm=='piring' else 0)-s;b=A1T+.32 if nm=='sendok' and s<.1 else b;w=w[:int(b*SR)].copy();q=min(len(w),int(.09*SR));w[-q:]*=np.linspace(1,0,q)
            add(X,s,w,v*g,{'sendok1':.35,'klik':-.2,'ayam':.3,'ayam2':-.3}.get(nm,0))
        if nm=='knalpot':add(Kn,s,kn/abs(kn).max(),.80)
        if nm=='brotkecil':   # sepotong pendek knalpot yang sama, diredam celana
            w=kn[:int(.24*SR)].copy();w=filt(w,60,1500);w*=np.minimum(1,tt(.24)[:len(w)]/.006)*np.minimum(1,(.24-tt(.24)[:len(w)])/.07);add(X,s,w/abs(w).max(),.50)
        if nm=='langkah':kayu(s,(95,170,290,430),.10,.1,45)
        if nm=='tapak':kayu(s,(70,130,210,330),.16,0,34)
        if nm=='kursi':kayu(s,(240,410,620,900),.10,.2,40)
        if nm=='kerupuk':kayu(s,(900,1700,2600,3900),.07,-.3,120);kayu(s+.09,(1100,1900,2800,4100),.04,-.3,140)
        if nm=='derit':   # foto miring goyang pelan
            for i in range(3):q=tt(.20);w=np.sign(np.sin(6.283*np.cumsum(46+10*np.sin(9*q))/SR));add(X,s+i*.45,filt(w,500,2600)*np.sin(np.pi*q/.2),.05/(1+i),-.2)
        if nm=='gesek':
            for i in range(6):q=tt(.13);w=filt(R.normal(size=len(q)),500,3200)*np.sin(np.pi*q/.13)**2;add(X,s+i*.19,w/abs(w).max(),.09,.1)
    suara_tamu=lambda k:75
    for k,s in KL:
        if k in BISU:continue
        x=filt(klip(k),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());y=np.tanh(x*(.16/r)**.92*1.3)/1.3;add(V,s-.05,y)
    sys.path.insert(0,'/home/user/animasi/tidur');import musik as M;LG=np.zeros((n+SR*6,2));P=os.path.join(HERE,'sfx/')
    def lagu(f,s,e,*a,g=1.):x=f(P+'_'+f.__name__+'.wav',e-s,*a);i=int(s*SR);LG[i:i+len(x)]+=x*g
    m0=S0['A1']+A1T+.62;lagu(M.siang,m0,S0['B3']-.05);lagu(M.heboh,S0['E1'],S0['F2']-.70,99);lagu(M.malam,S0['G1'],S0['H2']-.45,g=1.1);LG=LG[:n]
    tm=np.arange(n)/SR
    def rek(f,a,lo,hi):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i','/home/user/animasi/tidur/ambience/'+f+'.ogg','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);k=SR
        while len(x)<n+SR:y=x.copy();w=np.linspace(0,1,k)[:,None];x=np.concatenate([x[:-k],x[-k:]*np.sqrt(1-w)+y[:k]*np.sqrt(w),y[k:]])
        x=np.stack([filt(x[:n,c],lo,hi) for c in(0,1)],1);return x/np.sqrt((x**2).mean())
    def lajur(d):
        g=np.zeros(n)
        for s in SH:g[int(s[1]*SR):int((s[1]+s[2])*SR)]=d.get(s[0],0)
        w=np.hanning(int(.16*SR));w/=w.sum();return FC(np.pad(g,len(w)//2,'edge'),w)[len(w)//2:][:n][:,None]
    ot={k:.010 for k in('F1','F2','G1','G2','H1','H2')};A_=rek('birds',14,180,6500)*lajur({**{k:.004 for k in('A1','A2','A3','B0','B1','D1','D2')},**ot})+rek('coffee-shop',7,140,3200)*lajur({'F2':.020,'G1':.012,'G2':.005,'H1':.003})
    A_*=np.interp(tm,[0,.05,TOT-.12,TOT-.02],[0,1,1,0])[:,None]
    q=tt(.30);ir=R.normal(size=(len(q),2))*np.exp(-18*q)[:,None];ir/=np.sqrt((ir**2).sum(0));k_=len(q)-(len(q)-1)//2
    gema=lambda x:np.concatenate([np.stack([FC(np.concatenate([np.zeros(len(q)),x[:,c]]),ir[:,c]) for c in(0,1)],1)[k_:],np.zeros((k_,2))])[:len(x)]
    Z=X+.18*gema(X)+Kn+.12*gema(Kn)
    r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9);dk=np.full(len(X),.80);sx=np.ones(len(X))
    for k,s in KL:
        i,j=int((s-.1)*SR),int((s+D(k)+.1)*SR);i=max(0,i);sx[i:j]=.55
        if k in BISU:dk[i:j]=.45
        else:
            m_=r(LG,s,min(TOT,s+D(k)));dk[i:j]=np.minimum(dk[i:j],10**(min(0,r(V,s,s+D(k))-m_-13)/20) if m_>-70 else 1)
    w=np.hanning(int(.18*SR));w/=w.sum();sm=lambda q:FC(np.pad(q,len(w)//2,'edge'),w)[len(w)//2:][:len(X)]
    mix=V[:n]+(Z*sm(sx)[:,None])[:n]+LG*sm(dk)[:n,None]+A_;m=np.tanh(mix*1.1);m*=.80/abs(m).max();sf.write(FR+'/mix.wav',m,SR)
    print('per adegan dB',[(s[0],round(r(m,s[1],s[1]+s[2]))) for s in SH])
# ---------- gambar ----------
load=skia.Image.open;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
TE=skia.Typeface.MakeFromFile('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf')
def spring(u):return 0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u)
ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
import functools
@functools.lru_cache(4)
def gb(sh,f):
    while f>0 and not os.path.exists(f'{FR}/{sh}_{f:04d}.png'):f-=1
    p=f'{FR}/{sh}_{f:04d}.png';return load(p) if os.path.exists(p) else None
MM=[1.13,-.05,-.02,0,-.035,-.03,1.10,-.02,0,-.035,-.03,-.05,1.14,0,-.035,0,0,0,1,0]   # sedikit lebih hidup
def frame(n):
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t);sh,ts,du,z0,z1,py=SH[i];u=t-ts;im=gb(sh,int((float(np.interp(u,*zip(*RM[sh]))) if sh in RM else max(0,u-LB))*24+1e-4));s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF202020);z=(z0+(z1-z0)*ease(u/du))*1.025;sx=sy=0
    for q,a in PZ:
        if ts<=q+1e-6 and q<=t:v=t-q;z+=a*(1-math.exp(-16*v)*math.cos(15*v))
    rot=.35*math.sin(t*1.9)+.2*math.sin(t*3.1);sx+=5*math.sin(t*2.3);sy+=5*math.sin(t*2.9+1)
    if KN<=t<KN2-.25:q=(t-KN)/5;a=5+15*q;sx+=a*math.sin(t*97);sy+=a*math.cos(t*83);z+=.02+.03*q
    if sh in('D1','G2','H2'):rot*=.3   # hening: kamera diam
    wb=0
    for q,s_ in CB:
        if -.09<t-q<.17:v=(t-q)/.17 if t>=q else (q-t)/.09;m_=(1-v)**2;sx+=(s_ if t>=q else -s_)*150*m_;z+=.32*m_;wb=70*m_
    c.save();wb>1 and c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(wb,.1,skia.TileMode.kClamp)));c.translate(540+sx,960+sy);c.rotate(rot);c.scale(z,z);c.translate(-540,-960)
    if im:c.drawImageRect(im,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(MM)))
    c.restore();wb>1 and c.restore();c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1250,[0,0,0x3C000000],[0,.55,1])))
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        big=ws[0][1]==2;size=170 if big else 104 if any(q[1]==1 for q in ws) else 94;fn=skia.Font(TF,size);fe=skia.Font(TE,size*.95);wd=[(fe if '☠' in q[0] else fn).measureText(q[0][:1] if '☠' in q[0] else q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.10)/.10);c.save();c.translate(540,1390);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v);al=ease(v/.09)*(1-out);sc=.72+.28*sp-.08*out;jx=6*math.sin(t*88) if big and v<.5 else 0;c.save();c.translate(X+w_/2+jx,26*(1-min(1,sp))-14*out);c.scale(sc,sc);col=0xFFFFCE2E if q[1] else 0xFFFFFFFF;y=size*.35
                if '☠' in q[0]:c.scale(1+.25*math.exp(-5*max(0,v)),1+.25*math.exp(-5*max(0,v)));c.rotate(9*math.exp(-3*v)*math.sin(v*16));c.saveLayerAlpha(None,int(255*al));c.drawString(q[0][:1],-w_/2,y,fe,skia.Paint(AntiAlias=True));c.restore();c.restore();X+=w_+gp;continue
                c.saveLayerAlpha(None,int(255*al));c.drawString(q[0],-w_/2,y+5,fn,skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=9))
                c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=10,StrokeJoin=skia.Paint.kRound_Join));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=col));c.restore();c.restore()
            X+=w_+gp
        c.restore()
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
def raw(n):return frame(n).tobytes()
if __name__=='__main__':
    if len(sys.argv)>3:   # cuma cek: gabung.py FOLDER x.png t1,t2,...
        import PIL.Image as I;L=[I.fromarray(frame(int(float(q)*60))).convert('RGB').resize((270,480)) for q in sys.argv[3].split(',')];o=I.new('RGB',(270*len(L),480));[o.paste(m,(270*i,0)) for i,m in enumerate(L)];o.save(OUT);sys.exit()
    audio()
    if OUT=='suara':sys.exit()
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-i',FR+'/mix.wav','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(raw,range(round(TOT*FPS)),6):ff.stdin.write(b)
    ff.stdin.close();sys.exit(ff.wait())

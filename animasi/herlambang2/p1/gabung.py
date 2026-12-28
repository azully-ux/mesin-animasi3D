"""python3 gabung.py FOLDER_FRAME keluaran.mp4  |  python3 gabung.py waktu   (tulis waktu.json & jumlah.json dari suara asli)
suara_pakai.json: kunci -> [berkas, awal, akhir]; yang belum ada diperkirakan dari jumlah suku kata (bisu)."""
import re,sys,os,math,json,subprocess,numpy as np,skia,soundfile as sf
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__))+'/';FR=sys.argv[1];VO=json.load(open(HERE+'suara_pakai.json'));W,H,FPS,SR=1080,1920,60,48000
TX=dict(N1='Di sebuah kota... / ada guru namanya / *Herlambang.',N2='Umurnya / *empat *puluh *lima *tahun. / Gajinya / *tiga *ratus *ribu.',N3='Tiap hari *diinjek. / Dan dia... / selalu *diam.',
 N4='Malam itu, / dia nyoba bikin / *permen. / Buat nambah uang.',N5='Yang makan ini, / nggak bisa *bohong. / *Satu *jam.',N6='Seminggu kemudian, / satu kota *kacau.',N7='Di rumah, / ada adik iparnya. / *Polisi.',
 N8='Satu kota / takut sama / *Herlambang.',N9='Tapi malam itu... / Herlambang / yang *takut.',N10='*Bersambung. / Menurut kamu, / siapa yang *makan?',N11='*Subscribe, / biar nggak ketinggalan / cerita *Herlambang.',
 H1='Ada yang / mau ditanyakan?',H2='Saya... / nggak *ikhlas.',H3='!TIGA !TAHUN / !SAYA !DISURUH / !IKHLAS!',H4='Sebut / *nama *saya.',H5='Yang *lengkap.',H6='Ambil. / Yang *ikhlas.',H7='*Gerah.',
 R1='Pak, / *kapan *pulang?',R2='Ambil tuh, Pak. / *Ikhlas kan?',R3='Pah, / ini tukang / *cuci *mobil itu.',R4='*Pah...?',K1='Sabar. / Kan yang penting / *ikhlas.',
 C1='Mulai besok, / lu kerja / buat *gua.',C2='Gua... / kalau tidur / masih *dikelonin / *Mama.',C3='Herlambang...',C4='Herlambang... / *S.Pd.',B1='Mas, / kok *botak?',B2='Katanya / yang makan ini / nggak bisa *bohong. / *Cobain deh, Mas.',
 I1='Arisannya / udah saya pakai / *umroh.',T1='Ini / bakso *kemarin.',M1='Uang bukunya / aku pakai / *top *up.')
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
# ---------- urutan ----------
RM={}
def tetap(k,n,L,*p):   # gambar dirender sekali (n gambar); p = pasangan (detik video, detik gambar)
    m=(n-1)/24;N[k]=n;p=[q for q in p if q[0]<L-.05];RM[k]=[(0,0)]+list(p)+[(L,min(m,(p[-1][1]+L-p[-1][0]) if p else (L if L<=m else m)))]
# A: sekolah
e=omong('N1',t+.35)-t;L=e+.20;adegan('A0',L,1.,1.02);tetap('A0',76,L);sapu(1);ev('wus',-.08,.7)
e=omong('N2',t+.05)-t;p=max(3.0,e+.22);ev('kapur',.0);ev('kapur',1.5);ev('wusk',p-.36);ev('pluk',p-.02);tj(p,.10);DIAM.append([t+p-.02,0]);ev('tawa',p+.22);L=p+1.45;adegan('A1',L,1.,1.02);tetap('A1',132,L,(p-.45,2.95),(p,3.4))
e=omong('N3',t+.15)-t;WK['A2']=e+.30;e=omong('H1',t+e+.30)-t;adegan('A2',e+.35)
WK['A3']=.35;e=omong('R1',t+.35)-t;ev('tawa2',e+.02,.9);adegan('A3',e+.75)
# B: gaji
DIAM[-1][1]=t;WK['B1']=1.0;ev('buka',.28);e=omong('K1',t+1.0)-t;adegan('B1',e+.85,1.,1.05)
# C: uang diinjek
sapu(1);ev('wus',-.06,.7);ev('uang',.10);ev('injak',.92);tj(.93,.09);DIAM.append([t+.90,0]);L=1.72;adegan('C1',L);tetap('C1',42,L)
WK['C2']=.30;e=omong('R2',t+.30)-t;ev('gilas',.05);adegan('C2',e+.35)
adegan('C3',1.75,1.,1.07);DIAM[-1][1]=t+.4
# D: lab
e=omong('N4',t+.15)-t;p=max(2.4,e+.10);ev('didih',.0);ev('blup',p+.02);ev('nyala',p+.12);tj(p+.10,.05);L=p+1.75;adegan('D1',L,1.,1.02);tetap('D1',120,L,(p,2.62))
WK['D2']=1.65;ev('kriuk',.36);DIAM.append([t+.2,0]);e=omong('H2',t+1.65)-t;WK['D2e']=e+.10;ev('plak',e+.17);tj(e+.17,.07);adegan('D2',e+1.25)
e=omong('N5',t+.15)-t;L=e+.40;adegan('D3',L,1.,1.04);tetap('D3',84,L)
DG=t;DIAM[-1][1]=t;ev('cukur',.35);L=1.75;adegan('D4',L);tetap('D4',44,L);ev('topi',.86);tj(.88,.05);L=2.45;adegan('D5',L,1.,1.06);tetap('D5',60,L)
# E: kota kacau
sapu(-1);ev('wus',-.08,.7);e=omong('N6',t+.15)-t;L=e+.30;adegan('E0',L);tetap('E0',72,L);DG2=t
for k,q,d0,d1 in(('E1','T1',.40,.95),('E2','M1',.40,1.0),('E3','I1',.40,1.35)):
    sapu(1);ev('wus',-.08,.6);ev('piring' if k!='E2' else 'x',.02,.7);WK[k]=d0;e=omong(q,t+d0)-t;WK[k+'e']=e+.06;ev('plak',e+.13,.8);tj(e+.12,.06)
    if k=='E3':DIAM.append([t+e-.25,0]);ev('krik',e+.45)
    adegan(k,e+d1)
# F: bos
WK['F1']=.5;ev('tendang',.46);tj(.50,.12);L=2.05;adegan('F1',L,1.,1.02);tetap('F1',50,L)
WK['F2']=.35;e=omong('R3',t+.35)-t;WK['F2b']=e+.35;e=omong('C1',t+e+.35)-t;adegan('F2',e+.30)
WK['F3']=1.75;ev('kriuk',.72);e=omong('C2',t+1.75)-t;WK['F3e']=e+.15;ev('plak',e+.22);WK['F3b']=e+1.15;e=omong('R4',t+e+1.15)-t;adegan('F3',e+.75)
# G: kasih paham
WK['G1']=.42;WK['G1b']=.50;ev('gebrak',.40);ev('api',.42);tj(.42,.13);e=omong('H3',t+.50)-t;GA=t;adegan('G1',e+.40,1.,1.06);GB=t
WK['G2']=.75;e=omong('H4',t+.75)-t;adegan('G2',e+.45,1.,1.03)
WK['G3']=.40;e=omong('C3',t+.40)-t;adegan('G3',e+.45)
WK['G4']=.55;e=omong('H5',t+.55)-t;adegan('G4',e+.35,1.,1.03)
WK['G5']=.45;e=omong('C4',t+.45)-t;adegan('G5',e+.65)
DIAM[-1][1]=t;GG=t;ev('uang',.40);WK['G6']=1.15;e=omong('H6',t+1.15)-t;adegan('G6',e+1.0,1.,1.04)
# H: makan malam
HH=t;ev('sendok',0,.8);e=omong('N7',t+.15)-t;WK['H1']=e+.40;e=omong('B1',t+e+.40)-t;WK['H1b']=e+.70;e=omong('H7',t+e+.70)-t;adegan('H1',e+.75,1.,1.02)
DIAM.append([t,0]);WK['H2']=.75;e=omong('B2',t+.75)-t;adegan('H2',e+.45)
e=omong('N8',t+.30)-t;e=omong('N9',t+e+.35)-t;ev('detak',.0);HL=e+.55;adegan('H3',HL,1.,1.05);BLK=t
ev('kriukakhir',.38);adegan('HTM',1.45,1.,1.);DIAM[-1][1]=t;JJ=t
SUB=1e9
LN={s[0]:s[2] for s in SH}
TOT=t;S0={s[0]:s[1] for s in SH}
if FR=='waktu':
    j=json.load(open(HERE+'jumlah.json'));json.dump({**j,**N},open(HERE+'jumlah.json','w'));json.dump({**{k:round(v,3) for k,v in WK.items()},'A1':3.4,'D1':2.6},open(HERE+'waktu.json','w'))
    print('TOTAL',round(TOT,2),'gambar',sum(N.values()));[print(s[0],round(s[1],2),round(s[2],2),N[s[0]],'(dulu',j.get(s[0]),')') for s in SH];print(WK);sys.exit()
OUT=sys.argv[2];CUES=[];LT=.06;LB=.06   # subtitle muncul tepat saat katanya terdengar; gambar bibir digeser supaya tidak mendahului suara
for k,s in sorted(KL,key=lambda q:q[1]):
    for q,r in zip(KT[k],KT[k][1:]+[None]):CUES.append([[(w[0],w[1]) for w in q],[s+w[2]+LT for w in q],s+r[0][2]+LT if r else s+D(k)+.28])
for q,r in zip(CUES,CUES[1:]):q[2]=min(q[2],r[1][0])
# ---------- suara ----------
def FC(a,w):n=2**math.ceil(math.log2(len(a)+len(w)));o=(len(w)-1)//2;return np.fft.irfft(np.fft.rfft(a,n)*np.fft.rfft(w,n),n)[o:o+len(a)]
def filt(w,lo,hi):F=np.fft.rfft(w);f=np.fft.rfftfreq(len(w),1/SR);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(w))
def ambil(f,a=0,d=None,lo=40,hi=15000):   # potong rekaman asli, rata-puncak 1
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',HERE+'sfx/'+f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    x=x[int(a*SR):int((a+d)*SR) if d else None];x=filt(x,lo,hi);n=int(.008*SR);x[:n]*=np.linspace(0,1,n);n=min(len(x)//3,int(.12*SR));x[-n:]*=np.linspace(1,0,n);return x/abs(x).max()
REK=dict(sendok=('../../../kebelet/sfx/cari/sendok_234470.mp3',0,3.2,.16),piring=('../../../kebelet/sfx/cari/sendok_847653.mp3',0,None,.16),wus=('../../../kebelet/sfx/cari/wus_169867.mp3',.55,.75,.17),wusk=('../../../kebelet/sfx/cari/wus_169867.mp3',.55,.45,.22),
 pluk=('../../../kebelet/sfx/cari/jatuh_244259.mp3',0,.35,.50))
exec(open(HERE+'rek.py').read()) if os.path.exists(HERE+'rek.py') else None
def keras(x):   # samakan ke -14 LUFS seperti Part 2-4
    G=1.
    for _ in range(4):
        m=np.tanh(x*G/.80)*.80;sf.write(FR+'/_u.wav',m,SR);o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',FR+'/_u.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[1];I=float(re.search(r'I:\s+(-?[\d.]+)',o)[1]);G*=10**((-14-I)/20)
    print('LUFS',I);return m
def audio():
    n=int(TOT*SR);R=np.random.default_rng(1);V=np.zeros((n+SR*6,2));X=V.copy();Kn=V.copy();tt=lambda d:np.arange(int(d*SR))/SR;C={}
    def add(m,t,w,g=1,p=0):
        i=int(t*SR)
        if i<0:w=w[-i:];i=0
        w=w[:len(m)-i];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    def kayu(t,fs,g,p,dc=30):q=tt(.22);w=sum(a_*np.sin(6.283*f*q+i)*np.exp(-dc*(1+.5*i)*q) for i,(f,a_) in enumerate(zip(fs,(1,.6,.35,.2))));add(X,t,w*np.minimum(1,q*2500),g,p)
    ujung=lambda s0:next(s[1]+s[2] for s in SH if s[1]-1e-6<=s0<s[1]+s[2])
    for nm,s,g in EV:
        if nm in REK:
            f,a,d,v=REK[nm]
            if nm not in C:C[nm]=ambil(f,a,d)
            w=C[nm]
            if nm in('sendok','didih','kapur','tawa2','cukur','gilas'):
                w=w[:int((ujung(s+1e-3)-s)*SR)].copy();q=min(len(w),int(.12*SR));w[-q:]*=np.linspace(1,0,q)
            add(X,s,w,v*g,{'piring':.2}.get(nm,0))
        if nm=='plak':kayu(s,(300,520,900,1500),.10,0,70)
        if nm=='klik':kayu(s,(1400,2300,3100,4200),.12,0,160)
        if nm=='detak':   # detak jantung makin cepat
            q0=s
            while q0<BLK-.1:
                for o_,g_ in((0,.30),(.17,.20)):q=tt(.20);add(X,q0+o_,np.sin(6.283*(52*q-60*q*q))*np.exp(-20*q)*np.minimum(1,q*300),g_)
                q0+=.95-.40*(q0-s)/max(.1,BLK-s)
        if nm in('gebrak','tendang'):q=tt(.7);add(X,s,np.sin(6.283*(48*q-14*q*q))*np.exp(-6*q)*np.minimum(1,q*400),.42)
    suara_tamu=lambda k:75
    for k,s in KL:
        if k in BISU:continue
        x=filt(klip(k),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());y=np.tanh(x*(.16/r)**.92*1.3)/1.3;add(V,s-.05,y)
    sys.path.insert(0,'/home/user/animasi/tidur');import musik as M;LG=np.zeros((n+SR*6,2));P=os.path.join(HERE,'sfx/')
    def lagu(f,s,e,*a,g=1.):x=f(P+'_'+f.__name__+'.wav',e-s,*a);i=int(s*SR);LG[i:i+len(x)]+=x*g
    from dingin import dingin as _d
    def dingin(w,d,k):return _d(w,d,k)
    lagu(M.siang,.05,DIAM[0][0]);lagu(M.siang,S0['B1'],S0['C1']+.88);_n=dict(M.__dict__)
    def dg(f,a,b,k,g=1.):x=_d(P+f+'.wav',b-a,k);i=int(a*SR);LG[i:i+len(x)]+=x[:len(LG)-i]*g
    lagu(M.malam,S0['D1'],S0['D2']+.1,g=1.1);dg('_d1',DG,DIAM[3][0],1);dg('_d2',GG,HH-.1,1);lagu(M.malam,HH+.1,S0['H2']-.2,g=.9);LG=LG[:n]
    tm=np.arange(n)/SR
    def rek(f,a,lo,hi):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i','/home/user/animasi/tidur/ambience/'+f+'.ogg','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);k=SR
        while len(x)<n+SR:y=x.copy();w=np.linspace(0,1,k)[:,None];x=np.concatenate([x[:-k],x[-k:]*np.sqrt(1-w)+y[:k]*np.sqrt(w),y[k:]])
        x=np.stack([filt(x[:n,c],lo,hi) for c in(0,1)],1);return x/np.sqrt((x**2).mean())
    def lajur(d):
        g=np.zeros(n)
        for s in SH:g[int(s[1]*SR):int((s[1]+s[2])*SR)]=d.get(s[0],0)
        w=np.hanning(int(.16*SR));w/=w.sum();return FC(np.pad(g,len(w)//2,'edge'),w)[len(w)//2:][:n][:,None]
    A_=rek('birds',14,180,6500)*lajur({'A0':.012,'A1':.004,'A2':.004,'A3':.004,'B1':.003,'C1':.008,'C2':.008,'C3':.008})+rek('summer-night',5,180,7000)*lajur({'E0':.012,'E1':.006,'E3':.002,'H1':.004,'H2':.004,'H3':.004})+rek('wind',8,60,900)*lajur({k:.008 for k in('D1','D2','D3','F1','F2','F3','G2','G3','G4','G5','G6','J1')})
    A_=A_+rek('city',4,90,5200)*lajur({'A0':.012,'C1':.010,'C2':.010,'C3':.010,'E0':.014,'E1':.016,'F1':.005,'F2':.005,'F3':.005,'G3':.005,'G5':.005})
    A_*=np.interp(tm,[0,.05,TOT-.12,TOT-.02],[0,1,1,0])[:,None]
    q=tt(.30);ir=R.normal(size=(len(q),2))*np.exp(-18*q)[:,None];ir/=np.sqrt((ir**2).sum(0));k_=len(q)-(len(q)-1)//2
    gema=lambda x:np.concatenate([np.stack([FC(np.concatenate([np.zeros(len(q)),x[:,c]]),ir[:,c]) for c in(0,1)],1)[k_:],np.zeros((k_,2))])[:len(x)]
    Z=X+.18*gema(X)
    r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9);dk=np.full(len(X),.80);sx=np.ones(len(X))
    for k,s in KL:
        i,j=int((s-.1)*SR),int((s+D(k)+.1)*SR);i=max(0,i);sx[i:j]=.55
        if k in BISU:dk[i:j]=.45
        else:
            m_=r(LG,s,min(TOT,s+D(k)));dk[i:j]=np.minimum(dk[i:j],10**(min(0,r(V,s,s+D(k))-m_-13)/20) if m_>-70 else 1)
    w=np.hanning(int(.18*SR));w/=w.sum();sm=lambda q:FC(np.pad(q,len(w)//2,'edge'),w)[len(w)//2:][:len(X)]
    mix=V[:n]+(Z*sm(sx)[:,None])[:n]+LG*sm(dk)[:n,None]+A_;m=np.tanh(mix*1.1);m*=.80/abs(m).max();m=keras(m);sf.write(FR+'/mix.wav',m,SR)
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
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t);sh,ts,du,z0,z1,py=SH[i];u=t-ts;im=None if sh=='HTM' else gb(sh,int((float(np.interp(u,*zip(*RM[sh]))) if sh in RM else max(0,u-LB))*24+1e-4));s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000);z=(z0+(z1-z0)*ease(u/du))*1.025;sx=sy=0
    for q,a in PZ:
        if ts<=q+1e-6 and q<=t:v=t-q;z+=a*(1-math.exp(-16*v)*math.cos(15*v))
    rot=.35*math.sin(t*1.9)+.2*math.sin(t*3.1);sx+=5*math.sin(t*2.3);sy+=5*math.sin(t*2.9+1)
    if GA+.42<=t<GB:q=t-GA-.42;a=3+16*math.exp(-3*q);sx+=a*math.sin(t*97);sy+=a*math.cos(t*83);z+=.02
    if sh in('C3','G2','G4','H3','E3'):rot*=.3   # hening: kamera diam
    wb=0
    for q,s_ in CB:
        if -.09<t-q<.17:v=(t-q)/.17 if t>=q else (q-t)/.09;m_=(1-v)**2;sx+=(s_ if t>=q else -s_)*150*m_;z+=.32*m_;wb=70*m_
    c.save();wb>1 and c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(wb,.1,skia.TileMode.kClamp)));c.translate(540+sx,960+sy);c.rotate(rot);c.scale(z,z);c.translate(-540,-960)
    if im:c.drawImageRect(im,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(MM)))
    c.restore();wb>1 and c.restore();c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1250,[0,0,0x3C000000],[0,.55,1])))
    if sh=='D5' and u<.12:c.drawPaint(skia.Paint(Color=skia.Color4f(0,0,0,1-u/.12)))
    if sh=='J1':
        u<.35 and c.drawPaint(skia.Paint(Color=skia.Color4f(0,0,0,1-u/.35)));al=ease((u-.25)/.5)
        def tl(s_,y,sz,cl,sp):
            f_=skia.Font(TF,sz);w_=[f_.measureText(q) for q in s_];x=540-(sum(w_)+sp*(len(s_)-1))/2
            for q,v in zip(s_,w_):c.drawString(q,x,y,f_,skia.Paint(AntiAlias=True,Color=(int(255*al)<<24)|cl));x+=v+sp
        tl('HERLAMBANG',430,98,0xFFFFFF,14);tl('PART 2 SEGERA',520,46,0x6FB4FF,8)
        v=t-SUB+.1
        if v>0:   # tombol subscribe: diklik lalu berubah abu-abu
            kl=D('N11')*.22+.1;on=v>kl;sc=spring(v)*(1-.10*math.exp(-((v-kl)/.06)**2));c.save();c.translate(540,690);c.scale(sc,sc);R_=skia.Rect.MakeXYWH(-250,-62,500,124);c.drawRoundRect(skia.Rect.MakeXYWH(-250,-54,500,124),62,62,skia.Paint(AntiAlias=True,Color=0x90000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14)));c.drawRoundRect(R_,62,62,skia.Paint(AntiAlias=True,Color=0xFF3A3F47 if on else 0xFFE5152B));f_=skia.Font(TF,60);s_='SUBSCRIBED' if on else 'SUBSCRIBE';c.drawString(s_,-f_.measureText(s_)/2,21,f_,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));c.restore()
            if v<kl+.8:   # kursor jari
                q=ease(v/kl);px,py_=760-150*q,900-170*q;k_=skia.Path();[k_.moveTo(0,0),k_.lineTo(0,78),k_.lineTo(18,62),k_.lineTo(31,92),k_.lineTo(45,86),k_.lineTo(32,57),k_.lineTo(56,57),k_.close()];c.save();c.translate(px,py_);c.scale(1.2,1.2);c.drawPath(k_,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF));c.drawPath(k_,skia.Paint(AntiAlias=True,Color=0xFF111111,Style=skia.Paint.kStroke_Style,StrokeWidth=4,StrokeJoin=skia.Paint.kRound_Join));c.restore()
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        big=ws[0][1]==2;size=170 if big else 104 if any(q[1]==1 for q in ws) else 94;fn=skia.Font(TF,size);fe=skia.Font(TE,size*.95);wd=[(fe if '☠' in q[0] else fn).measureText(q[0][:1] if '☠' in q[0] else q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.10)/.10);c.save();c.translate(540,1390);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v);al=ease(v/.09)*(1-out);sc=.72+.28*sp-.08*out;jx=6*math.sin(t*88) if big and v<.5 else 0;c.save();c.translate(X+w_/2+jx,26*(1-min(1,sp))-14*out);c.scale(sc,sc);col=0xFF4FC3FF if q[1] else 0xFFFFFFFF;y=size*.35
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
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-i',FR+'/mix.wav','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(raw,range(round(TOT*FPS)),6):ff.stdin.write(b)
    ff.stdin.close();sys.exit(ff.wait())

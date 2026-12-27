"""python3 gabung.py FOLDER_FRAME FOLDER_SUARA -> terowongan_dengan_suara.mp4, terowongan_tanpa_suara.mp4"""
import sys,os,math,subprocess,random,numpy as np,skia,soundfile as sf
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__));FR,NAR=sys.argv[1],sys.argv[2];W,H,FPS=1080,1920,60;SR=48000
lin=lambda a,b:(lambda u:min(b-1,a+int(u*24)))
def pp(a,m,b):   # maju a..b lalu bolak-balik m..b
    def f(u):
        n=a+int(u*24)
        if n<b:return n
        q=(n-b)%(2*(b-m)-2);return b-2-q if q<b-m-1 else m+q-(b-m-1)+1
    return f
def lp(a,m,b):return lambda u:(lambda n:n if n<b else m+(n-m)%(b-m))(a+int(u*24))
sl=lambda a,b,v:(lambda u:min(b-1,a+int(u*v*24)))
def tahan(d,f,m=8):   # diam dulu d detik (napas pelan bolak-balik), baru jalan
    return lambda u:pp(0,0,m)(u) if u<d else f(u-d)
_K=((0,0),(.2,.18),(.76,.36),(.86,.56),(2.08,1.14),(2.28,1.52),(3.37,2.38),(3.7,2.7))
ibu=lambda u:min(64,int(24*np.interp(u,[k[0] for k in _K],[k[1] for k in _K])))
TL=1.25
SH=[('A','A',2,lin(0,48),1.0,1.10,.55,.52),('B','B',2.95,pp(0,20,60),1.0,1.10,.5,.52),('C','C',2.25,pp(0,24,44),1.0,1.13,.5,.45),('N','N',2.3,pp(72,112,126),1.0,1.0,.5,.52),('D','D',2.45,pp(0,30,42),1.0,1.08,.45,.35),('G','G',28/24,lin(0,28),1.02,1.02,.45,.6),('E','E',62/24,lin(0,62),1.0,1.09,.45,.55),
 ('H0','H',1.35,lambda u:0,1.0,1.05,.45,.6),('H1','H',1.25,lambda u:1,1.05,1.10,.45,.6),('H2','H',1.85,lambda u:2,1.10,1.18,.45,.6),
 ('I','I',2.05,lp(0,10,20),1.0,1.06,.5,.4),('V','V',.75,pp(0,8,22),1.06,1.09,.5,.4),('T','T',1.45,lin(0,40),1.0,1.07,.45,.4),
 ('J','J',2.8,sl(0,64,.95),1.0,1.08,.5,.45),('S1','N2',2.0,pp(0,2,24),1.0,1.09,.4,.35),('K','K',3.3,lp(0,0,24),1.0,1.13,.5,.36),
 ('L','L',3.6,tahan(TL,lin(0,66)),1.0,1.10,.62,.45),('M','M',3.7,pp(0,46,60),1.06,1.16,.62,.42),('O','O',2.35,pp(0,10,20),1.10,1.16,.62,.45),('U','U',2.75,lp(0,0,20),1.0,1.08,.5,.4),
 ('P','P',4.1,lin(0,50),1.0,1.13,.5,.6),('Q','Q',3.6,ibu,1.0,1.08,.5,.4),
 ('R1','R',.92,sl(0,20,.906),1.0,1.03,.6,.55),('R2','kiri/R',.92,sl(0,20,.906),1.0,1.03,.4,.55),('R3','R',.92,sl(0,20,.906),1.08,1.12,.6,.55),('S','S',2.9,pp(0,40,58),1.0,1.14,.5,.42)]
T0=[];t=0
for x in SH:T0.append(t);t+=x[2]
TOT=t;S0={x[0]:q for x,q in zip(SH,T0)}
BD=dict(A=(.22,.27,.86,.88),B=(0,.37,1,.82),C=(0,.24,1,1),N=(0,.36,1,1),D=(.18,.13,.88,.96),G=(.08,.03,1,.96),E=(0,.27,.95,.87))
BD.update(H=(0,0,1,1),I=(.26,.14,.76,.93),V=(.26,.24,.76,.93),T=(.0,.2,.97,.92),J=(.08,.2,.90,1),N2=(.06,.28,.54,.87),K=(0,0,1,1),L=(.0,.22,1,.97),M=(.03,.26,1,.96),O=(.03,.26,1,.96),U=(0,0,1,1),P=(.0,.17,1,.93),Q=(.0,.22,1,1),R=(.0,.09,1,.96),S=(.0,.22,1,1));BD['kiri/R']=BD['R']
BOOM=S0['P']+.07;KET=[S0['L']+TL+x for x in(.45,.85,1.2)]
HIT=[S0['G']+x for x in(.22,.58,.94)];TURN=S0['N']+.25;ASK=S0['N']+.85;THR=[S0['E']+.24+.8*k for k in range(3)]
# (file, potong awal, akhir, mulai di video, "kata|suku kata ...") ; / = ganti kartu, * = kuning, ^ = pink, ! = teks besar
Y=lambda k,d:S0[k]+d
KL=[(1,.13,1.76,Y('A',.2),'Kamu:2 / kebelet:3* pipis:2*'),(1,2.13,3.15,Y('B',.12),'Tapi:2 di:1 / ruang:2 tamu,:2'),(1,3.41,4.90,Y('B',1.26),'ada:2 / dua:2* belas:2* / tamu:2 Ibu!:2.4'),
 (1,5.32,6.33,Y('C',.08),'Kalau:2 kamu:2 / keluar,:3'),(1,6.54,7.43,Y('C',1.24),'pasti:2 ditanya...:3.4'),(5,.98,2.11,ASK,'KAPAN:2! NIKAH?!:3!'),(1,7.80,9.97,Y('D',.12),'Jadi:2 kamu:2 / ambil...:2.6 / sendok.:2.3*'),(1,10.26,11.74,Y('G',.5),'Dan:1 mulai:2 / gali:2 / terowongan!:4.4*'),
 (2,.60,1.69,Y('H0',.1),'Satu:2* jam.:2*'),(2,2.07,3.07,Y('H1',.08),'Tiga:2* jam.:2*'),(2,3.56,5.11,Y('H2',.1),'Tamunya:3 belum:2 / pulang:2 juga.:2.3'),(2,5.57,7.44,Y('I',.08),'Karena:3 gerah,:2.6 / kamu:2 pasang:2 / lampu.:2.3*'),(2,7.72,8.32,Y('T',.05),'Terus:2 AC.:2*'),
 (2,8.72,9.88,Y('J',.08),'Karena:3 capek:2 jalan,:2.4'),(2,10.04,11.29,Y('J',1.36),'kamu:2 bikin:2 / eskalator.:4.3*'),(2,11.56,12.15,Y('S1',.12),'Terus...:2'),(2,12.33,13.27,Y('S1',.83),'stasiun:3* kereta.:3.3*'),(2,13.59,14.62,Y('K',.15),'Keren:2 banget.:2.4'),(2,15.03,16.61,Y('K',1.52),'Tapi:2 kamu:2 / masih:2 kebelet.:3.3*'),
 (3,.07,1.05,Y('L',.08),'Tiba-tiba,:4'),(3,1.24,2.18,Y('L',1.18),'dari:2 balik:2 tembok,:2.4'),(3,2.67,3.79,Y('L',2.32),'ada:2 yang:1 / gali:2* juga.:2.3*'),(3,4.25,5.52,Y('M',.12),'Ternyata:3 dia:2 / anak:2* tamu!:2.3*'),(3,5.87,6.57,Y('M',1.65),'Dipaksa:3 ikut.:2.3'),(3,6.97,8.06,Y('M',2.5),'Dan:1 mau:2 / kabur:2* juga.:2.3*'),
 (3,8.52,9.35,Y('O',.08),'Akhirnya,:3.5'),(3,9.60,10.74,Y('O',1.06),'ada:2 yang:1 / ngerti:2* kamu.:2.3*'),(3,11.18,13.62,Y('U',.12),'Kalian:3 gali:2 / ke:1 atas,:2.4 / menuju:3 / kebebasan!:4.4*'),(4,.12,1.61,Y('P',.42),'Dan:1 kalian:3 keluar...:3.3'),(4,2.38,3.66,Y('P',2.55),'tepat:2 di:1 tengah:2 / ruang:2* tamu.:2.3*'),
 (7,.14,.72,Y('Q',.2),'“Nah,:1^'),(7,.78,2.02,Y('Q',.84),'ini:2^ anaknya!:3.6^'),(7,2.22,2.53,Y('Q',2.28),'Sini,:2^'),(7,2.70,3.31,Y('Q',2.76),'salim:2^ dulu.”:2^'),
 (4,4.33,5.39,Y('R1',.1),'Dua:2 belas:2 tamu,:2.4'),(4,5.84,6.99,Y('R1',1.42),'dua:2* belas:2* salaman.:3.3*'),(4,7.53,8.27,Y('S',.15),'Dan:1 kamu...:2.6'),(4,8.59,9.31,Y('S',1.2),'masih:2 kebelet.:3.3*')]
def rd(f):
    x,sr=sf.read(f'{NAR}/{f}.wav');n=int(len(x)*SR/sr);x=np.interp(np.arange(n)*sr/SR,np.arange(len(x)),x);e=np.where(abs(x)>.02)[0];return x[max(0,e[0]-600):e[-1]+4000],(min(600,e[0]))/SR,(e[-1]-e[0])/SR
_au={}
def klip(f,a,b):
    if f not in _au:_au[f]=sf.read(f'{HERE}/suara_lu/f{f}.wav')[0]
    x=_au[f][max(0,int((a-.05)*SR)):int((b+.12)*SR)].copy();n=int(.03*SR);x[:n]*=np.linspace(0,1,n);n=int(.1*SR);x[-n:]*=np.linspace(1,0,n);return x
CUES=[]
for f,a,b,st,tx in KL:
    x=klip(f,a,b);d=b-a;n=SR//100;e=np.sqrt(np.convolve(x**2,np.ones(2*n)/(2*n),'same')[::n]);cs=[[(w.rsplit(':',1)[0],float(w.rsplit(':',1)[1].strip('*^!')),{'*':1,'!':2,'^':3}.get(w[-1],0)) for w in q.split()] for q in tx.split(' / ')];ws=[w for q in cs for w in q];tot=sum(w[1] for w in ws);c=0;T=[]
    for k,w in enumerate(ws):
        q=d*c/tot
        if k:z=int((q+.05)*100);z=min(range(max(0,z-7),min(len(e),z+8)),key=lambda i:e[i]*(1+abs(i-z)*.04));q=z/100-.05
        T.append(st+q);c+=w[1]
    k=0
    for q in cs:m=k+len(q);CUES.append([q,T[k:m],T[m] if m<len(ws) else st+d+.3]);k=m
for q,r in zip(CUES,CUES[1:]):q[2]=min(q[2],r[1][0]-.04) if q[2]>r[1][0]-.1 and q[2]!=r[1][0] else q[2]
def audio():
    n=int(TOT*SR);R=np.random.default_rng(1);V=np.zeros((n+SR*3,2));X=V.copy();tt=lambda d:np.arange(int(d*SR))/SR
    def add(m,t,w,g=1,p=0):i=int(t*SR);w=w[:len(m)-i];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    def filt(w,lo,hi):F=np.fft.rfft(w);f=np.fft.rfftfreq(len(w),1/SR);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(w))
    def noise(d,lo,hi,dec):w=filt(R.normal(size=len(tt(d))),lo,hi);return w/abs(w).max()*np.exp(-dec*tt(d))
    def sweep(a,b,k,d,dec):q=tt(d);return np.sin(6.283*np.cumsum(b+(a-b)*np.exp(-k*q))/SR)*np.exp(-dec*q)*np.minimum(1,q*900)
    for f,a,b,st,_ in KL:
        if f==5:continue
        x=filt(klip(f,a,b),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());g=(.16/r)**.9 if r<.16 else .16/r;x=x*g;x=np.tanh(x*1.3)/1.3;add(V,st-.05,x)
    for f,a,b,g in((5,.98,2.11,.85),(6,.10,1.27,.85)):
        x=klip(f,a,b);x=x/abs(x).max()
        for v,dl,gg,pn in((1,0,1,.25),(.93,.03,.42,-.6),(1.06,.05,.36,.6),(.87,.06,.3,-.3)):y=np.interp(np.arange(0,len(x)-1,v),np.arange(len(x)),x);add(V,ASK-.05+dl,y,g*gg*.62,pn*(1 if f==5 else -1))
    # gumaman tamu: tumpukan kalimat, disaring biar tidak terbaca
    wal=np.zeros(int(7*SR))
    for i in range(34):x=rd(f'W{i%8}')[0];x=x/abs(x).max();j=int(R.uniform(0,len(wal)-len(x)));wal[j:j+len(x)]+=x*R.uniform(.3,.8)
    w1=filt(wal,120,420)[:int((S0['B'])*SR)];w1/=abs(w1).max();add(X,0,w1,.10);q=int((S0['C']-S0['B'])*SR);w2=filt(wal,150,2300);w2/=abs(w2).max();add(X,S0['B'],w2[SR//2:SR//2+q],.30);w3=filt(wal,120,420);w3/=abs(w3).max();add(X,S0['C'],w3[SR:SR+int((TURN-S0['C'])*SR)],.13)
    for k in range(4):add(X,.1+k*.48,sweep(520,760+60*(k%2),18,.11,22),.10,(-1)**k*.3)   # jinjit
    add(X,S0['B']-.12,noise(.3,500,6000,9),.13);add(X,TURN-.03,noise(.28,700,9000,13),.42);add(X,TURN+.05,sweep(90,48,9,.6,6),.6)
    for k in range(3):add(X,ASK-.34+.0,noise(.02,3000,9000,200),.0)
    for m in():q=tt(.9);f=440*2**((m-69)/12);add(X,ASK,sum(np.sin(6.283*f*k*q)/k for k in range(1,6))*np.exp(-4.5*q)*np.minimum(1,q*400),.11)
    tg=S0['D']+.6
    for f,g in((2637,.16),(3951,.12),(5274,.08),(7040,.05)):q=tt(1.3);add(X,tg,np.sin(6.283*f*q)*np.exp(-4.2*q)*np.minimum(1,q*600),g)
    add(X,S0['D']+.12,noise(.3,900,7000,8),.10)
    for i,h in enumerate(HIT):
        add(X,h,noise(.12,1500,11000,38),.5);add(X,h,sweep(210,80,40,.2,20),.75)
        for f in(3120,4710):add(X,h,sweep(f*(1+.05*i),f,1,.35,16),.10)
        for k in range(6):add(X,h+.12+R.uniform(0,.3),noise(.03,3500,12000,110),.12,R.uniform(-.6,.6))
    for h in THR:
        add(X,h-.12,noise(.22,300,3500,9),.32);add(X,h+.1,noise(.3,500,5000,9),.12,-.5)
        for k in range(8):add(X,h+.5+R.uniform(0,.28),noise(.07,120,1400,45),.26,-.5+R.uniform(-.3,.3))
    efek=globals()['efek'];efek(X,add,noise,sweep,filt,tt,wal,R)
    # lagu pilihan: jalan terus, dibisukan waktu tamu menoleh dan waktu hening di ruang tamu
    LG=sf.read(f'{HERE}/suara_lu/f8.wav')[0][:n];LG=LG/np.sqrt((LG**2).mean())*.13;tm=np.arange(len(LG))/SR
    vol=np.interp(tm,[0,.05,TURN-.06,TURN,S0['D']-.05,S0['D']+.15,BOOM-.05,BOOM,S0['Q']-.05,S0['Q']+.35,TOT-1.1,TOT-.02],[0,1,1,0,0,1,1,0,0,1,1,0])
    LG=LG*vol[:,None]
    d=int(.031*SR);rv=np.zeros_like(X)
    for i in range(1,6):rv[d*i*2:]+=X[:-d*i*2][:,::-1]*.16*.62**i
    X+=rv;env=np.convolve(abs(V).max(1),np.ones(9600)/9600,'same');env=np.clip(env/.05,0,1);env=np.convolve(env,np.hanning(9600)/np.hanning(9600).sum(),'same');M_=np.zeros_like(X);M_[:len(LG)]=LG
    r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9);dk=np.full(len(X),.85)
    for f,a,b,st,_ in KL:i,j=int((st-.12)*SR),int((st+b-a+.12)*SR);dk[i:j]=np.minimum(dk[i:j],10**(min(0,r(V,st,st+b-a)-r(M_,st,st+b-a)-12)/20))
    w=np.hanning(int(.2*SR));dk=np.convolve(np.pad(dk,len(w)//2,'edge'),w/w.sum(),'same')[len(w)//2:][:len(X)];M_*=dk[:,None]
    mix=V*1.0+X*.42*(1-.5*env)[:,None]+M_;m=np.tanh(mix[:n]*1.1);m*=.88/abs(m).max();m[-int(.1*SR):]*=np.linspace(1,0,int(.1*SR))[:,None];sf.write(f'{FR}/final.wav',m,SR)
    print('suara-vs-lagu dB',[round(r(V,st,st+b-a)-r(M_,st,st+b-a)) for f,a,b,st,_ in KL])
def efek(X,add,noise,sweep,filt,tt,wal,R):
    def ting(t,m,g,d=1.2,p=0):
        q=tt(d);f=440*2**((m-69)/12);add(X,t,(np.sin(6.283*f*q)+.35*np.sin(6.283*2.76*f*q)*np.exp(-6*q))*np.exp(-3.6*q)*np.minimum(1,q*500),g,p)
    for i,k in enumerate(('H0','H1','H2')):    # gundukan jatuh + detak jam
        t=S0[k];add(X,t,sweep(150,48,22,.35,9),.8+.1*i);add(X,t,noise(.5,120,2600,8),.42)
        for j in range(12):add(X,t+.08+R.uniform(0,.4),noise(.07,150,1800,45),.2,R.uniform(-.7,.7))
        for j in range(2):add(X,t+.45+.4*j,noise(.03,1800,7000,140),.22,.3-.6*j)
    q=S0['I'];add(X,q,sweep(900,120,9,.35,8),.18)
    for j in range(7):add(X,q+.25+j*.19,noise(.05,2500,9000,80),.13,-.2)     # putar bohlam
    q=S0['V'];add(X,q-.01,noise(.03,1500,9000,170),.6);ting(q+.02,88,.13);ting(q+.09,93,.10)
    d=S0['J']-S0['T'];w=filt(R.normal(size=int(d*SR)),200,2400);w/=abs(w).max();w*=np.minimum(1,np.arange(len(w))/SR/.35);add(X,S0['T'],w,.17);ting(S0['T']+.02,84,.10,.3);ting(S0['T']+.14,91,.10,.4)
    d=S0['S1']-S0['J'];q=tt(d);w=filt(R.normal(size=len(q)),60,500);w=w/abs(w).max()*(.7+.3*np.sin(6.283*8*q))+.25*np.sin(6.283*98*q);add(X,S0['J'],w*np.minimum(1,q*6),.19)
    for i,m in enumerate((67,72,76,79)):ting(S0['S1']+.02+.15*i,m,.17,1.4)    # bel stasiun
    q=S0['K'];z=tt(.62)
    for f in(392,494,587):add(X,q+.02,sum(np.sin(6.283*f*k*z)/k**1.4 for k in range(1,5))*np.minimum(1,z*25)*np.minimum(1,(.62-z)*12),.08)
    j=0
    while q+j*.25<S0['L']-.05:
        add(X,q+j*.25,noise(.06,300,3200,50),.26,.3*(-1)**j);add(X,q+j*.25+.075,noise(.05,300,2600,60),.18,.3*(-1)**j);j+=1
    for i,h in enumerate(KET):                 # garpu menembus tembok
        add(X,h,sweep(170,60,30,.3,13),.8+.1*i);add(X,h,noise(.16,800,7000,24),.36);ting(h+.01,100,.05,.4)
        for j in range(7):add(X,h+.1+R.uniform(0,.45),noise(.06,200,2600,50),.18,.2+R.uniform(-.3,.5))
    q=S0['M'];add(X,q,noise(.9,70,2400,4.5),.75);add(X,q,sweep(120,38,12,.7,5),.9)
    for j in range(20):add(X,q+R.uniform(.05,.8),noise(.08,150,2200,40),.22,R.uniform(-.4,.7))
    for i,m in enumerate((64,67,72)):ting(S0['O']+.3+.09*i,m+12,.09)
    q=S0['U'];j=0
    while q+.12+j*.2083<S0['P']-.05:
        t=q+.12+j*.2083;add(X,t,noise(.12,700,8000,32),.32,.35*(-1)**j);add(X,t,sweep(190,80,35,.16,20),.4);add(X,t+.08,noise(.08,150,1900,40),.16,-.4*(-1)**j);j+=1
    z=tt(.9);add(X,S0['P']-.9,filt(R.normal(size=len(z)),300,5000)*(z/.9)**3*.12,1)
    add(X,BOOM,sweep(110,30,8,1.1,3.6),1.2);add(X,BOOM,noise(1.1,60,6500,5),1.0)
    for j in range(26):add(X,BOOM+R.uniform(.15,1.1),noise(.05,900,9000,70),.20,R.uniform(-.8,.8))
    for j in range(2):                         # hening: jangkrik
        for k in range(4):z=tt(.045);add(X,S0['P']+2.0+j*.28+k*.06,np.sin(6.283*4300*z)*np.sin(3.1416*z/.045),.055,.4)
    w=filt(wal,150,2300);w/=abs(w).max();d=S0['R1']-S0['Q'];q=int(d*SR);add(X,S0['Q'],w[SR:SR+q]*np.linspace(.4,1,q),.14);q=int((S0['S']-S0['R1'])*SR);add(X,S0['R1'],w[2*SR:2*SR+q],.24)
    for i,m in enumerate((72,76,79,84)):ting(S0['Q']+.03+.07*i,m,.10)
    for k in('R1','R2','R3'):add(X,S0[k],noise(.22,500,6000,11),.20);add(X,S0[k]+.29,noise(.05,600,5000,70),.42);add(X,S0[k]+.29,sweep(300,170,30,.12,22),.35)
    q=S0['S'];add(X,q,noise(.25,500,6000,10),.14)
    for i in range(5):add(X,q+.2+i*.42,sweep(700,1500,30,.08,30),.13,.3*(-1)**i)
def load(p):return skia.Image.open(p)
_bg={}
def spring(u):return 0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u)
ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
def frame(n):
    global TF
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(T0) if x<=t);ky,sh,du,ff,z0,z1,px,py=SH[i];u=t-T0[i];f=ff(u);prog=u/du
    if sh not in _bg:
        _bg.clear();q=f'{FR}/{sh}_bg.png';_bg[sh]=load(q if os.path.exists(q) else f'{FR}/{sh}{f:04d}.png')
    bg=_bg[sh];w,h=bg.width(),bg.height();im=load(f'{FR}/{sh}{f:04d}.png');x0=round(BD[sh][0]*w);y0=round(BD[sh][1]*h)
    s=skia.Surface(W,H);c=s.getCanvas();z=z0+(z1-z0)*ease(prog) if sh!='N' else 1+.16*ease((t-TURN)/.16)+.05*max(0,t-TURN-.16)
    sx=sy=0
    for q in HIT+[ASK,BOOM,S0['M']]+KET+[S0['H0'],S0['H1'],S0['H2']]:
        if 0<=t-q<.3:k=(1-(t-q)/.3)**2*(14 if q==ASK else 26 if q==BOOM else 18 if q==S0['M'] else 11);sx+=k*math.sin((t-q)*95);sy+=k*math.cos((t-q)*80)
    if sh=='G':z=1.03
    if ky in('M','P','L') or ky[0]=='H':z=max(z,1.03)
    k=W/w*z;c.save();c.translate(sx+W*px*(1-z),sy+H*py*(1-z));c.scale(k,k);sm=skia.SamplingOptions(skia.CubicResampler.Mitchell());c.drawImage(bg,0,0,sm)
    # tempel area gerak dengan tepi halus
    iw,ih=im.width(),im.height();r=skia.Rect.MakeXYWH(x0,y0,iw,ih);c.saveLayer(r,None);c.drawImage(im,x0,y0,sm);F=14
    for (p0,p1,rr,edge) in(((x0,0),(x0+F,0),skia.Rect.MakeXYWH(x0,y0,F,ih),x0>2),((x0+iw,0),(x0+iw-F,0),skia.Rect.MakeXYWH(x0+iw-F,y0,F,ih),x0+iw<w-2),((0,y0),(0,y0+F),skia.Rect.MakeXYWH(x0,y0,iw,F),y0>2),((0,y0+ih),(0,y0+ih-F),skia.Rect.MakeXYWH(x0,y0+ih-F,iw,F),y0+ih<h-2)):
        if edge:c.drawRect(rr,skia.Paint(Shader=skia.GradientShader.MakeLinear([p0,p1],[0,0xFF000000]),BlendMode=skia.BlendMode.kDstIn))
    c.restore();c.restore()
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1250,[0,0,0x60000000],[0,.55,1])))
    if TURN<=t<ASK:c.drawColor(skia.Color(10,14,40,int(46*ease((t-TURN)/.2))))
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        big=ws[0][2]==2;size=150 if big else 104 if any(q[2]==1 for q in ws) else 92;fn=skia.Font(TF,size);wd=[fn.measureText(q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.10)/.10)
        c.save();c.translate(540,1330 if not big else 520);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v);al=ease(v/.09)*(1-out);sc=.72+.28*sp-.08*out;jx=(7*math.sin(t*88) if big and t-ASK<.5 else 0);c.save();c.translate(X+w_/2+jx,26*(1-min(1,sp))-14*out);c.scale(sc,sc);col=skia.Color(255,170,205) if q[2]==3 else skia.Color(255,206,46) if q[2] else skia.Color(255,255,255);y=size*.35
                c.saveLayerAlpha(None,int(255*al));c.drawString(q[0],-w_/2,y+5,fn,skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=9))
                c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeJoin=skia.Paint.kRound_Join));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=col));c.restore();c.restore()
            X+=w_+gp
        c.restore()
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
def raw(n):return frame(n).tobytes()
TF=skia.Typeface.MakeFromFile(HERE+'/font/Jakarta800.ttf')
if __name__=='__main__':
    for ws,T,e in CUES:print([w[0] for w in ws],[round(x,2) for x in T],round(e,2))
    audio();ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p',FR+'/final_v.mp4'],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(raw,range(round(TOT*FPS)),6):ff.stdin.write(b)
    ff.stdin.close()
    if ff.wait():sys.exit('encode gagal')
    for n in('final',):subprocess.run(['ffmpeg','-y','-loglevel','error','-i',FR+'/final_v.mp4','-i',f'{FR}/{n}.wav','-map','0:v','-map','1:a','-c:v','copy','-af','volume=-1.5dB','-ar','48000','-c:a','aac','-b:a','320k','-movflags','+faststart',f'{HERE}/terowongan_FINAL.mp4'],check=True)

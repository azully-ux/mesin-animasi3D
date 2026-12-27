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
#  kunci shot detik  frame  zoom0 zoom1 pusat(x,y)
SH=[('A','A',2,lin(0,48),1.0,1.10,.55,.52),('B','B',2.5,lin(0,60),1.0,1.10,.5,.52),('C','C',44/24,lin(0,44),1.0,1.13,.5,.45),('N','N',54/24,lin(72,126),1.0,1.0,.5,.52),('D','D',42/24,lin(0,42),1.0,1.08,.45,.35),('G','G',28/24,lin(0,28),1.02,1.02,.45,.6),('E','E',62/24,lin(0,62),1.0,1.09,.45,.55),
 ('H0','H',1.3,lambda u:0,1.0,1.05,.45,.6),('H1','H',1.3,lambda u:1,1.05,1.10,.45,.6),('H2','H',1.85,lambda u:2,1.10,1.18,.45,.6),
 ('I','I',1.6,lp(0,10,20),1.0,1.06,.5,.4),('V','V',.95,pp(0,8,22),1.06,1.09,.5,.4),('T','T',39/24,lin(0,40),1.0,1.07,.45,.4),
 ('J','J',64/24,lin(0,64),1.0,1.08,.5,.45),('S1','N2',2.15,pp(0,2,24),1.0,1.09,.4,.35),('K','K',3.2,lp(0,0,24),1.0,1.13,.5,.36),
 ('L','L',66/24,lin(0,66),1.0,1.10,.62,.45),('M','M',3.55,pp(0,46,60),1.06,1.16,.62,.42),('O','O',2.15,pp(0,10,20),1.10,1.16,.62,.45),('U','U',2.8,lp(0,0,20),1.0,1.08,.5,.4),
 ('P','P',3.5,lin(0,50),1.0,1.13,.5,.6),('Q','Q',65/24,lin(0,65),1.0,1.08,.5,.4),
 ('R1','R',20/24,lin(0,20),1.0,1.03,.6,.55),('R2','kiri/R',20/24,lin(0,20),1.0,1.03,.4,.55),('R3','R',20/24,lin(0,20),1.08,1.12,.6,.55),('S','S',2.4,pp(0,40,58),1.0,1.14,.5,.42)]
T0=[];t=0
for x in SH:T0.append(t);t+=x[2]
TOT=t;S0={x[0]:q for x,q in zip(SH,T0)}
BD=dict(A=(.22,.27,.86,.88),B=(0,.37,1,.82),C=(0,.24,1,1),N=(0,.36,1,1),D=(.18,.13,.88,.96),G=(.08,.03,1,.96),E=(0,.27,.95,.87))
BD.update(H=(0,0,1,1),I=(.26,.14,.76,.93),V=(.26,.24,.76,.93),T=(.0,.2,.97,.92),J=(.08,.2,.90,1),N2=(.06,.28,.54,.87),K=(0,0,1,1),L=(.0,.22,1,.97),M=(.03,.26,1,.96),O=(.03,.26,1,.96),U=(0,0,1,1),P=(.0,.17,1,.93),Q=(.0,.22,1,1),R=(.0,.09,1,.96),S=(.0,.22,1,1));BD['kiri/R']=BD['R']
BOOM=S0['P']+.07;KET=[S0['L']+x for x in(.45,.85,1.2)]
HIT=[S0['G']+x for x in(.22,.58,.94)];TURN=S0['N']+.25;ASK=S0['N']+.85;THR=[S0['E']+.24+.8*k for k in range(3)]
# (berkas, mulai bicara, [(kata, suku kata, penting)], pembagian kartu)
L=[('L1',.35,[('Kamu',2,0),('kebelet',3,1),('pipis',2,1)],[(0,1),(1,3)]),
   ('L2',S0['B']+.2,[('Tapi',2,0),('di',1,0),('ruang',2,0),('tamu,',2,0),('ada',2,0),('dua',2,1),('belas',2,1),('tamu',2,0),('Ibu!',2.4,0)],[(0,2),(2,4),(4,5),(5,7),(7,9)]),
   ('L3',S0['C']+.12,[('Kalau',2,0),('kamu',2,0),('keluar,',3,0),('pasti',2,0),('ditanya...',3.4,0)],[(0,2),(2,3),(3,5)]),
   ('K',ASK,[('KAPAN',2,2),('NIKAH?!',2.3,2)],[(0,2)]),
   ('L4',S0['D']+.25,[('Jadi',2,0),('kamu',2,0),('ambil',2,0),('sendok',2.3,1)],[(0,2),(2,3),(3,4)]),
   ('L5',S0['G']+.55,[('Dan',1,0),('mulai',2,0),('gali',2,0),('terowongan!',4.4,1)],[(0,2),(2,3),(3,4)]),
   ('M1',S0['H0']+.12,[('Sudah',2,0),('satu',2,1),('jam.',1.4,1)],[(0,3)]),('M2',S0['H1']+.12,[('Sudah',2,0),('tiga',2,1),('jam.',1.4,1)],[(0,3)]),('M3',S0['H2']+.12,[('Tamunya',3,0),('belum',2,0),('pulang',2,0),('juga.',2.3,0)],[(0,2),(2,4)]),
   ('M4',S0['I']+.1,[('Karena',3,0),('gerah,',2.6,0),('kamu',2,0),('pasang',2,0),('lampu.',2.3,1)],[(0,2),(2,4),(4,5)]),('M5',S0['T']-.12,[('Terus,',2.4,0),('pasang',2,0),('AC!',2.4,1)],[(0,1),(1,3)]),
   ('M6',S0['J']+.12,[('Karena',3,0),('capek',2,0),('jalan,',2.4,0),('kamu',2,0),('bikin',2,0),('eskalator.',4.3,1)],[(0,3),(3,5),(5,6)]),('M7',S0['S1']+.14,[('Terus,',2.4,0),('bikin',2,0),('stasiun',3,1),('kereta!',3.3,1)],[(0,2),(2,4)]),
   ('M8',S0['K']+.15,[('Wah,',1.5,0),('keren',2,0),('banget!',2.4,0)],[(0,3)]),('M9',S0['K']+1.68,[('Tapi',2,0),('kamu',2,0),('masih',2,0),('kebelet.',3.3,1)],[(0,2),(2,4)]),
   ('M10',S0['L']+.05,[('Tiba-tiba,',4.4,0),('dari',2,0),('balik',2,0),('tembok,',2.4,0),('ada',2,0),('yang',1,0),('gali',2,1),('juga.',2.3,1)],[(0,1),(1,4),(4,6),(6,8)]),
   ('M11',S0['M']+.1,[('Ternyata',3,0),('dia',2,0),('anak',2,1),('tamu!',2.3,1)],[(0,2),(2,4)]),('M12',S0['M']+1.62,[('Dipaksa',3,0),('ikut,',2.4,0),('dan',1,0),('mau',2,0),('kabur',2,1),('juga.',2.3,1)],[(0,2),(2,4),(4,6)]),
   ('M13',S0['O']+.12,[('Akhirnya,',3.5,0),('ada',2,0),('yang',1,0),('ngerti',2,1),('kamu.',2.3,1)],[(0,1),(1,3),(3,5)]),('M14',S0['U']+.1,[('Kalian',3,0),('gali',2,0),('ke',1,0),('atas,',2.4,0),('menuju',3,0),('kebebasan!',4.4,1)],[(0,2),(2,4),(4,5),(5,6)]),
   ('M15',S0['P']+.42,[('Dan',1,0),('kalian',3,0),('keluar...',3.3,0)],[(0,3)]),('M16',S0['P']+1.88,[('tepat',2,0),('di',1,0),('tengah',2,0),('ruang',2,1),('tamu.',2.3,1)],[(0,3),(3,5)]),
   ('IBU',S0['Q']+.2,[('“Nah,',1.6,3),('ini',2,3),('anaknya!',3.6,3),('Sini,',2.4,3),('salim',2,3),('dulu.”',2.3,3)],[(0,3),(3,4),(4,6)]),
   ('M17',S0['R1']+.1,[('Dua',2,0),('belas',2,0),('tamu,',2.5,0),('dua',2,1),('belas',2,1),('salaman.',3.3,1)],[(0,3),(3,6)]),('M18',S0['S']+.15,[('Dan',1,0),('kamu,',2.6,0),('masih',2,0),('kebelet.',3.3,1)],[(0,2),(2,4)])]
def rd(f):
    x,sr=sf.read(f'{NAR}/{f}.wav');n=int(len(x)*SR/sr);x=np.interp(np.arange(n)*sr/SR,np.arange(len(x)),x);e=np.where(abs(x)>.02)[0];return x[max(0,e[0]-600):e[-1]+4000],(min(600,e[0]))/SR,(e[-1]-e[0])/SR
CUES=[]
for f,st,ws,cards in L:
    x,o,d=rd('K1' if f=='K' else f)
    if f=='K':d=.62
    n=SR//100;e=np.sqrt(np.convolve(x**2,np.ones(2*n)/(2*n),'same')[::n]);tot=sum(w[1] for w in ws);c=0;T=[]
    for k,w in enumerate(ws):
        q=d*c/tot
        if k and f!='K':z=int((q+o)*100);z=min(range(max(0,z-4),min(len(e),z+5)),key=lambda i:e[i]*(1+abs(i-z)*.04));q=z/100-o
        T.append(st+q);c+=w[1]
    for a,b in cards:CUES.append((ws[a:b],T[a:b],T[b] if b<len(ws) else st+d+(.28 if f!='K' else .55)))
def audio():
    n=int(TOT*SR);R=np.random.default_rng(1);V=np.zeros((n+SR*3,2));X=V.copy();tt=lambda d:np.arange(int(d*SR))/SR
    def add(m,t,w,g=1,p=0):i=int(t*SR);w=w[:len(m)-i];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    def filt(w,lo,hi):F=np.fft.rfft(w);f=np.fft.rfftfreq(len(w),1/SR);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(w))
    def noise(d,lo,hi,dec):w=filt(R.normal(size=len(tt(d))),lo,hi);return w/abs(w).max()*np.exp(-dec*tt(d))
    def sweep(a,b,k,d,dec):q=tt(d);return np.sin(6.283*np.cumsum(b+(a-b)*np.exp(-k*q))/SR)*np.exp(-dec*q)*np.minimum(1,q*900)
    for f,st,*_ in L:
        if f=='K':continue
        x,o,_=rd(f);x=filt(x,85,15000);x=np.tanh(x/abs(x).max()*1.7)*.8;add(V,st-o,x*(.92 if f=='IBU' else 1))
    for i in range(8):x,o,_=rd(f'K{i}');add(V,ASK-o+.02*(i%4),x/abs(x).max(),.34,(-1)**i*.12*i)
    # gumaman tamu: tumpukan kalimat, disaring biar tidak terbaca
    wal=np.zeros(int(7*SR))
    for i in range(34):x=rd(f'W{i%8}')[0];x=x/abs(x).max();j=int(R.uniform(0,len(wal)-len(x)));wal[j:j+len(x)]+=x*R.uniform(.3,.8)
    w1=filt(wal,120,420)[:int((S0['B'])*SR)];w1/=abs(w1).max();add(X,0,w1,.10);q=int((S0['C']-S0['B'])*SR);w2=filt(wal,150,2300);w2/=abs(w2).max();add(X,S0['B'],w2[SR//2:SR//2+q],.30);w3=filt(wal,120,420);w3/=abs(w3).max();add(X,S0['C'],w3[SR:SR+int((TURN-S0['C'])*SR)],.13)
    for k in range(4):add(X,.1+k*.48,sweep(520,760+60*(k%2),18,.11,22),.10,(-1)**k*.3)   # jinjit
    add(X,S0['B']-.12,noise(.3,500,6000,9),.13);add(X,TURN-.03,noise(.28,700,9000,13),.42);add(X,TURN+.05,sweep(90,48,9,.6,6),.6)
    for k in range(3):add(X,ASK-.34+.0,noise(.02,3000,9000,200),.0)
    for m in(38,45,50,53):q=tt(.9);f=440*2**((m-69)/12);add(X,ASK,sum(np.sin(6.283*f*k*q)/k for k in range(1,6))*np.exp(-4.5*q)*np.minimum(1,q*400),.11)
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
    # musik petik jenaka orisinal, berhenti waktu tamu menoleh
    bt=60/126/2;seq=[45,0,52,57,44,0,52,56,43,0,52,55,42,0,51,54];mel={0:69,3:72,6:71,8:67,10:69,11:67,14:66}
    k=0
    while k*bt<S0['S']+1.35:
        T=k*bt
        if T<TURN-.05 or S0['D']+.2<T<BOOM-.03 or T>S0['Q']+.9:
            m=seq[k%16];act=HIT[0]<T<BOOM or T>S0['R1']-.02;up=2 if S0['U']-.02<T<BOOM else 0;m+=up
            for note,g in((m,.17),(mel.get(k%16,0)+(12 if act else 0)+up,.09)):
                if note>12:q=tt(.32);f=440*2**((note-69)/12);add(X,T,(np.sin(6.283*f*q)+.5*np.sin(12.566*f*q)*np.exp(-8*q)+.25*np.sin(18.85*f*q)*np.exp(-14*q))*np.exp(-11*q)*np.minimum(1,q*700),g)
            if act:add(X,T,noise(.05,5000,12000,80),.05);(k%4==0) and add(X,T,sweep(140,50,30,.2,14),.3)
        k+=1
    d=int(.031*SR);rv=np.zeros_like(X)
    for i in range(1,6):rv[d*i*2:]+=X[:-d*i*2][:,::-1]*.16*.62**i
    X+=rv;env=np.convolve(abs(V).max(1),np.ones(4800)/4800,'same');duck=1-.45*np.clip(env/.12,0,1)
    for name,mix in(('dengan',V*.95+X*.62*duck[:,None]),('tanpa',X*.8)):
        m=np.tanh(mix[:n]*1.15);m*=.88/abs(m).max();m[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))[:,None];sf.write(f'{FR}/{name}.wav',m,SR)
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
    for j in range(3):                         # hening: jangkrik
        for k in range(4):z=tt(.045);add(X,S0['P']+1.25+j*.75+k*.06,np.sin(6.283*4300*z)*np.sin(3.1416*z/.045),.055,.4)
    w=filt(wal,150,2300);w/=abs(w).max();d=S0['R1']-S0['Q'];q=int(d*SR);add(X,S0['Q'],w[SR:SR+q]*np.linspace(.4,1,q),.14);q=int((S0['S']-S0['R1'])*SR);add(X,S0['R1'],w[2*SR:2*SR+q],.24)
    for i,m in enumerate((72,76,79,84)):ting(S0['Q']+.03+.07*i,m,.10)
    for k in('R1','R2','R3'):add(X,S0[k],noise(.22,500,6000,11),.20);add(X,S0[k]+.29,noise(.05,600,5000,70),.42);add(X,S0[k]+.29,sweep(300,170,30,.12,22),.35)
    q=S0['S'];add(X,q,noise(.25,500,6000,10),.14)
    for i in range(5):add(X,q+.2+i*.42,sweep(700,1500,30,.08,30),.13,.3*(-1)**i)
    for i,(m,g) in enumerate(((57,.2),(56,.2),(55,.2),(50,.3))):   # penutup turun
        z=tt(.75 if i==3 else .2);f=440*2**((m-69)/12)*(1+.012*np.sin(6.283*6*z)*(i==3));add(X,q+1.45+i*.16,sum(np.sin(6.283*np.cumsum(np.broadcast_to(f,z.shape))/SR*k)/k**1.2 for k in range(1,7))*np.minimum(1,z*60)*np.exp(-(2.2 if i==3 else 3)*z),g*.55)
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
    audio();ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p',FR+'/penuh.mp4'],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(raw,range(round(TOT*FPS)),6):ff.stdin.write(b)
    ff.stdin.close()
    if ff.wait():sys.exit('encode gagal')
    for n in('dengan','tanpa'):subprocess.run(['ffmpeg','-y','-loglevel','error','-i',FR+'/penuh.mp4','-i',f'{FR}/{n}.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-2.5','-ar','48000','-c:a','aac','-b:a','320k','-movflags','+faststart',f'{HERE}/terowongan_{n}_suara.mp4'],check=True)

"""python3 gabung.py FOLDER_FRAME suara.json keluaran.mp4   (suara.json: kunci -> [berkas, awal, akhir])"""
import re,sys,os,math,json,subprocess,numpy as np,skia,soundfile as sf
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__));FR=sys.argv[1];VO=json.load(open(sys.argv[2]));OUT=sys.argv[3];W,H,FPS=1080,1920,60;SR=48000
_au={}
def klip(k):
    f,a,b=VO[k]
    if f not in _au:
        r=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout;_au[f]=np.frombuffer(r,np.float32).astype(float)
    x=_au[f];i=int((a-.05)*SR);x=np.concatenate([np.zeros(max(0,-i)),x[max(0,i):int((b+.12)*SR)]]).copy();n=int(.03*SR);x[:n]*=np.linspace(0,1,n);n=int(.09*SR);x[-n:]*=np.linspace(1,0,n);return x
D=lambda k:VO[k][2]-VO[k][1]
def lin(a,b):return lambda u:min(b-1,a+int(u*24))
def pp(a,m,b):
    def f(u):
        n=a+int(u*24)
        if n<b:return n
        q=(n-b)%max(1,2*(b-m)-2);return b-2-q if q<b-m-1 else m+q-(b-m-1)+1
    return f
def lp(m,b):return lambda u:m+int(u*24)%(b-m)
def tahan(d,m,f):return lambda u:pp(0,0,m)(u) if u<d else f(u-d)   # tahan pose awal d detik, lalu lanjut
import wave
def _kira():   # suara yang belum ada: durasi dari jumlah suku kata
    src=open(HERE+'/'+CRT).read()
    for k,tx in re.findall(r"omong\('(\w+)',.*?,'([^']*)'\)",src):
        if k in VO:continue
        d=sum(float(w.rsplit(':',1)[1].strip('*^!')) for w in tx.split(' / ') for w in w.split())/(5.6 if k[0]=='N' else 5.2)+.12;p=f'{HERE}/suara/kira_{k}.wav';q_=np.arange(int(d*SR))/SR;sf.write(p,np.random.default_rng(3).normal(size=len(q_))*.05*(.12+abs(np.sin(q_*9))**1.5),SR);VO[k]=[p,0,d];BISU.add(k)
CRT=os.environ.get('CERITA','cerita2.py');JD=json.load(open(HERE+'/jeda.json')) if os.path.exists(HERE+'/jeda.json') else {};GLP=float(os.environ.get('GLP','.62'));BISU=set();_kira()
SH=[];KL=[];EV=[];t=0
def adegan(k,d,ff,z0,z1,px,py):
    global t
    SH.append((k,t,d,ff,z0,z1,px,py));t+=d
def omong(k,dt,tx):KL.append((k,t+dt,tx));return dt+D(k)
ev=lambda n,dt:EV.append((n,t+dt))
# --- susunan cerita
exec(compile(open(HERE+'/'+CRT).read(),'cerita','exec'))
TOT=t;S0={s[0]:s[1] for s in SH}
if OUT=='waktu':
    CRT!='cerita.py' and (print('TOTAL',round(TOT,2)),[print(s[0],round(s[1],2),round(s[2],2)) for s in SH],sys.exit())
    open(HERE+'/waktu.txt','w').write(' '.join(f'{WK[k]:.3f}' for k in('TK3','TK4','TK5','TK1','TK2')));json.dump(VO,open(HERE+'/suara_pakai.json','w'));json.dump(FN,open(HERE+'/jumlah.json','w'))
    for s in SH:print(s[0],round(s[1],2),round(s[2],2),FN[s[0]])
    print('TOTAL',round(TOT,2),'gambar',sum(FN.values()),WK);sys.exit()
CUES=[];GSR=[];ANK={'X2':{2:1.36,7:3.72},'X3':{6:2.33,11:4.80},'X5':{4:2.01,5:2.70,8:4.99}}
for f,st,tx in KL:
    x=klip(f);d=D(f);n=SR//100;e=np.sqrt(np.convolve(x**2,np.ones(2*n)/(2*n),'same')[::n]);cs=[[(w.rsplit(':',1)[0],float(w.rsplit(':',1)[1].strip('*^!')),{'*':1,'!':2,'^':3}.get(w[-1],0)) for w in q.split()] for q in tx.split(' / ')];ws=[w for q in cs for w in q]
    # bobot waktu hanya dihitung saat suara terdengar, jadi jeda di tengah kalimat tidak menggeser kata
    on=(e>max(.004,e.max()*.045)).astype(float);on[:5]=0;on[int((d+.06)*100):]=0;ck=np.cumsum(on);ck=ck/ck[-1];tot=sum(w[1] for w in ws);c=0;T=[]
    for k,w in enumerate(ws):
        z=int(np.searchsorted(ck,c/tot+1e-6))
        if k:z=min(range(max(0,z-6),min(len(e),z+7)),key=lambda i:e[i]*(1+abs(i-z)*.05))
        while k and z<len(on)-1 and not on[z] and z-int(np.searchsorted(ck,c/tot+1e-6))<60:z+=1
        T.append(max(st,st+z/100-.05));c+=w[1]
    if CRT!='cerita.py' and f!='M1':   # kunci kata sesudah tanda baca ke jeda asli rekaman
        v_=[i for i in range(len(on)) if on[i]];J_=[(i,j) for i,j in zip(v_,v_[1:]) if j-i>15];pt=[k for k in range(1,len(ws)) if ws[k-1][0].rstrip('”')[-1] in ',.?!'];A_n=ANK.get(f) or ({k:j/100 for k,(i,j) in zip(pt,J_)} if len(pt)==len(J_) else {})
        if A_n:
            B_=[(0,T[0]-st)]+sorted((int(k),x_-(.05 if f in ANK else .05)) for k,x_ in A_n.items())+[(len(ws),d)];T0_=T[:]
            for (k0,x0_),(k1,x1_) in zip(B_,B_[1:]):
                i0,i1=int(max(0,x0_+.05)*100),int(min(d+.05,x1_+.05)*100);cs_=np.cumsum(on[i0:i1]);cs_=cs_/max(1,cs_[-1]);w_=[w[1] for w in ws[k0:k1]];c_=0
                for q_ in range(k0,k1):T[q_]=st+(x0_ if q_==k0 else (i0+int(np.searchsorted(cs_,c_/sum(w_)+1e-6)))/100-.05);c_+=ws[q_][1]
            GSR.append((f,round(max(abs(a-b) for a,b in zip(T,T0_)),2)))
    k=0
    for q in cs:
        m=k+len(q);e_=T[m] if m<len(ws) else st+d+.28
        if f=='M1':e_=min(e_,KECIL[0]-.03)   # teks Mamah berhenti saat narator masuk
        if not(f=='M1' and T[k]>KECIL[0]-.25):CUES.append([q,T[k:m],e_])
        k=m
for q,r in zip(CUES,CUES[1:]):q[2]=min(q[2],r[1][0]-.02) if q[2]>r[1][0]-.02 and q[2]!=r[1][0] else q[2]
def FC(a,w):
    n=2**math.ceil(math.log2(len(a)+len(w)));o=(len(w)-1)//2;return np.fft.irfft(np.fft.rfft(a,n)*np.fft.rfft(w,n),n)[o:o+len(a)]
def audio():
    n=int(TOT*SR);R=np.random.default_rng(1);V=np.zeros((n+SR*3,2));X=V.copy();tt=lambda d:np.arange(int(d*SR))/SR
    def add(m,t,w,g=1,p=0):i=int(t*SR);w=w[:len(m)-i];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    def filt(w,lo,hi):F=np.fft.rfft(w);f=np.fft.rfftfreq(len(w),1/SR);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(w))
    def noise(d,lo,hi,dec=0):w=filt(R.normal(size=len(tt(d))),lo,hi);return w/abs(w).max()*np.exp(-dec*tt(d))
    def sweep(a,b,k,d,dec):q=tt(d);return np.sin(6.283*np.cumsum(b+(a-b)*np.exp(-k*q))/SR)*np.exp(-dec*q)*np.minimum(1,q*900)
    def ting(t,m,g,d=1.2):q=tt(d);f=440*2**((m-69)/12);add(X,t,(np.sin(6.283*f*q)+.35*np.sin(17.3*f*q)*np.exp(-6*q))*np.exp(-3.6*q)*np.minimum(1,q*500),g)
    def priit(t,g=1,air=0):    # dua nada rapat + getaran bola peluit
        for a,d in((0,.13),(.17,.42)):
            q=tt(d);tr=.55+.45*np.sin(6.283*38*q+1);f=2750+120*np.sin(6.283*38*q)+180*np.minimum(1,q/.05);ph=6.283*np.cumsum(f)/SR;w=(np.sin(ph)+.7*np.sin(ph*1.075)+.25*np.sin(2*ph))*tr+.18*filt(R.normal(size=len(q)),2000,6000);w*=np.minimum(1,q*140)*np.minimum(1,(d-q)*45)
            if air:w=filt(w,80,1500)*3.2*(.6+.4*np.sin(6.283*9*q))
            add(X,t+a,w,.30*g,.15)
    pend=lambda w,a,b:w*np.minimum(1,tt(len(w)/SR+.001)[:len(w)]/a)*np.minimum(1,(len(w)/SR-tt(len(w)/SR+.001)[:len(w)])/b)
    dur={s[1]:s[2] for s in SH};DS=lambda t:next(s[1]+s[2] for s in SH if s[1]-1e-6<=t<s[1]+s[2])-t
    for nm,t in EV:
        d=dur.get(t,1)
        try:z=DS(t+1e-6)
        except StopIteration:z=.5
        def kayu(t,fs,g,p,dc=30):   # benda kayu dipukul: beberapa nada alami yang cepat hilang
            q=tt(.22);w=sum(a_*np.sin(6.283*f*q+i)*np.exp(-dc*(1+.5*i)*q) for i,(f,a_) in enumerate(zip(fs,(1,.6,.35,.2))));add(X,t,w*np.minimum(1,q*2500)+noise(.22,250,2600,95)*.45,g,p)
        if nm=='ketuk3':
            for i,q0 in enumerate((0,.145,.285)):kayu(t+q0,(168,331,518,905),(.24,.27,.22)[i],.3,34)
        if nm=='kain':add(X,t,pend(noise(.30,500,5200),.08,.2),.07,-.2);kayu(t+.33,(120,240,410,600),.10,-.5,40)
        if nm=='ngorok':
            for k in range(1+(z>2.6)):
                q=tt(.80);r_=np.interp(np.arange(len(q)),np.arange(0,len(q),1600),R.uniform(.6,1.2,len(range(0,len(q),1600))));g_=np.abs(np.sin(np.pi*(27*q+1.5*np.sin(3*q))))**3;w=filt(R.normal(size=len(q)),110,900)*(.15+g_)*r_+.35*filt(np.sign(np.sin(6.283*np.cumsum(54+10*np.sin(4*q))/SR)),60,420)*g_;w/=abs(w).max();add(X,t+.06,pend(w,.30,.25),.135);add(X,t+1.0,pend(noise(.55,350,2600),.12,.38),.045)
        if nm=='pintu':kayu(t,(420,910,1500,2300),.12,.4,60);kayu(t+.07,(210,460,800,1300),.12,.4,45);add(X,t+.10,pend(noise(.40,140,900),.12,.2),.06,.4)
        if nm=='langkah':[kayu(t+q0,(85,150,260,400),.07,.4,40) for q0 in(0,.36)]
        if nm=='senter':add(X,t,noise(.012,1800,7000,260),.22,.3);add(X,t+.035,noise(.010,1200,5000,300),.15,.3)
        if nm=='nyamuk':
            a=np.arange(int(min(z,2.9)*SR))/SR;f=470+26*np.sin(6.283*1.7*a)+12*np.sin(6.283*3.1*a+1);w=sum(np.sin(6.283*k_*np.cumsum(f)/SR)/k_**1.1 for k_ in range(1,8));w=filt(w,350,3600);w/=abs(w).max();g_=np.interp(a,[0,.15,.5,.95,1.08],[.25,.7,.55,1,0]);p_=.75*np.cos(6.283*2.3*a);i0=int(t*SR);X[i0:i0+len(a),0]+=w*g_*.030*(1-p_);X[i0:i0+len(a),1]+=w*g_*.030*(1+p_)
        if nm=='jam':
            for i in range(int(min(z,1.55)/.25)):kayu(t+.25*i,(1900 if i%2 else 2300,3600,5200,7000),.035,.15,150)
        if nm=='jatuh':kayu(t+.02,(70,118,190,300),.20,-.3,26);add(X,t+.02,noise(.12,200,2200,34),.08,-.3)
        if nm in('hitung','hitung1','kertas'):
            for k in range(1 if nm=='kertas' else int((min(z,1.05) if nm=='hitung1' else z)/.40)):
                t0=t+.40*k+R.uniform(-.03,.03)+.03;d0=R.uniform(.10,.17);add(X,t0,pend(noise(d0,1500,7500)*(.4+.6*np.abs(noise(d0,20,90))),.02,.07),R.uniform(.05,.08),.45 if nm!='kertas' else R.uniform(-.4,.4))
        if nm=='priitair':priit(t,.9,1)
        if nm=='motor':q=tt(.75);f=95-50*np.minimum(1,q/.6);w=np.sign(np.sin(6.283*np.cumsum(f)/SR))*.5+filt(R.normal(size=len(q)),60,900)*1.2;add(X,t,pend(filt(w,50,1400),.05,.25),.22)
        if nm=='rem':q=tt(.22);add(X,t,pend(np.sin(6.283*(1900-500*q)*q)*.5+noise(.22,1500,5000)*.3,.03,.12),.10);add(X,t+.2,noise(.08,200,2500,50),.3)
        if nm in('pop','semak'):add(X,t-.04,sweep(180,720,14,.22,11),.45)
        if nm=='semak':
            for i in range(9):add(X,t+R.uniform(-.03,.35),noise(.10,1800,9000,26),.24,R.uniform(-.2,.6))
        if nm=='hutan':
            for i in range(int(d/.55)):
                for j in range(3):add(X,t+.1+i*.55+j*.09,sweep(3200+500*(i%2),4300,30,.07,30),.05,(-1)**i*.6)
        if nm=='laut':add(X,t,pend(noise(d,60,420),.2,.2),.20)
        if nm in('laut','gelembung'):
            for i in range(int(d*7) if nm=='laut' else 14):add(X,t+R.uniform(0,d if nm=='laut' else .5),sweep(300+R.uniform(0,300),900+R.uniform(0,500),22,.09,26),.10,R.uniform(-.6,.6))
        if nm=='roket':w=noise(d,40,1100);add(X,t,pend(w*(.8+.2*np.sin(6.283*13*tt(d)[:len(w)])),.12,.15),.42);add(X,t,sweep(90,40,3,1.0,2.5),.6)
        if nm=='bulan':
            for i,m in enumerate((72,79,84,88)):ting(t+.03+.09*i,m,.10,1.6)
        if nm=='dorong':
            k=0
            while k*.2917<d-.1:add(X,t+k*.2917,noise(.16,250,2600,16),.22,-.3);k%2==0 and add(X,t+k*.2917,sweep(120,75,14,.16,14),.35,.2);k+=1
        if nm=='sedih':add(X,t,pend(noise(d,120,520),.4,.4),.05)
        if nm=='jreng':add(X,t,sweep(70,46,6,.9,4),.55);ting(t,60,.12);ting(t,66,.10)
        if nm=='ketuk':add(X,t,noise(.2,500,6000,12),.14)
        if nm=='peluk':add(X,t+.02,noise(.22,200,2400,13),.35);[ting(t+.1+.1*i,m,.08) for i,m in enumerate((76,79,83,88))]
        if nm=='uang':add(X,t,noise(.14,2500,10000,24),.24);ting(t+.06,96,.08,.5);ting(t+.13,101,.08,.7)
        if nm=='ufo':q=tt(2.3);add(X,t,pend(np.sin(6.283*np.cumsum(520+160*np.sin(6.283*5*q))/SR),.2,.6),.05)
        if nm=='klik':add(X,t,noise(.010,1500,7000,320),.30);add(X,t+.045,noise(.009,1100,5000,380),.18)
        if nm=='ambil':kayu(t,(260,610,1100,1700),.13,.1,55);add(X,t+.03,noise(.14,900,5000,26),.06)
        if nm=='meong':
            q=tt(.42);f=620+260*np.sin(np.pi*q/.42)-120*q/.42;ph=6.283*np.cumsum(f)/SR;w=sum(np.sin(k_*ph)*g_ for k_,g_ in((1,.7),(2,1.),(3,.6),(4,.35),(5,.15)));add(X,t,pend(filt(w,400,4200),.07,.16),.045,-.3)
        if nm=='beku':add(X,t,sweep(520,60,9,.45,7),.30)
        if nm=='jatuhbakwan':kayu(t,(150,290,430,700),.16,.1,45);kayu(t+.30,(170,310,450,720),.06,.12,60)
        if nm=='mundur':
            q=tt(.78);f=500+900*(q/.78)+260*np.sign(np.sin(6.283*17*q));w=np.sin(6.283*np.cumsum(f)/SR)*.35+filt(R.normal(size=len(q)),900,5000)*(.55+.45*np.sin(6.283*17*q));add(X,t,pend(w,.05,.12),.075)
        if nm=='cepat':q=tt(.78);w=filt(R.normal(size=len(q)),250,3800)*(q/.78)**1.4;add(X,t,pend(w/abs(w).max(),.05,.04),.34);add(X,t+.78,sweep(110,42,6,.9,4),.42)
        if nm=='mati':add(X,t,sweep(900,120,8,.35,9),.12);add(X,t+.02,noise(.02,600,3000,120),.12)
        if nm=='tepuk':kayu(t,(190,380,640,1000),.16,.1,60);add(X,t,noise(.03,900,4500,90),.08)
        if nm=='tintin':
            for a_,d_ in((0,.13),(.20,.24)):q=tt(d_);w=np.sign(np.sin(6.283*415*q))+np.sign(np.sin(6.283*522*q));add(X,t+a_,pend(filt(w,350,3200),.008,.05),.085,.1)
        if nm=='nyala':ting(t,81,.06,.8);ting(t+.09,88,.06,1.)
        if nm=='tamat':[ting(t+.12*i,m,.12) for i,m in enumerate((67,72,76,84))]
    # suara orang: kerasnya disamakan
    for f,st,_ in KL:
        if f in BISU:continue
        x=filt(klip(f),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());g=(.16/r)**.92
        y=np.tanh(x*g*1.3)/1.3
        if f=='M1':   # dikecilkan lewat remote
            q=st-.05+np.arange(len(y))/SR;a_,b_=KECIL;y=y*np.interp(q,[a_-.1,a_+.1,b_,b_+.03,b_+.35,b_+.38,b_+.75,b_+.78,b_+1.2,b_+1.24],[1,.42,.42,.24,.24,.12,.12,.04,.04,0])
        if f=='B1':y*=.86
        add(V,st-.05,y)
    sys.path.insert(0,HERE)
    T0=S0;import musik_remote as mr;B3_=S0['B3'];W_=dict(tekan=TEKAN,itu=B3_+.03,mati=S0['C1']+WK['TK1'],nyala=NYALA,pilih=PIL[2],tanya=KOMEN)
    TM={**S0,'C1':S0['H3'],'C3':S0['F3'],'A4':S0['D2'] if 'D2' in S0 else S0['A4'],'B1':S0['D3'] if 'D3' in S0 else S0['B1']};y_,g_=mr.lagu(FR,TM,W_,TOT);LG=np.zeros((n+SR*3,2));LG[:len(y_)]+=y_
    q=np.arange(len(LG))/SR;pd=np.interp(q,[BEKU,BEKU+.05,BEKU2-.10,BEKU2+.10],[0,1,1,0])[:,None];LG=LG*(1-pd)+np.stack([filt(LG[:,c],40,420) for c in(0,1)],1)*pd*.38   # waktu dijeda: musik ikut teredam
    g_=g_*np.interp(np.arange(len(g_))/SR,[BSK2-.05,BSK2+.12,S0['C1']-.5,S0['C1'],S0['C2'],S0['C2']+.3],[1,0,0,.5,.5,1])[:,None] if 'H4' in S0 else g_;LG[:len(g_)]+=g_*GLP;LG=LG[:n];print('musik per adegan dB',[(s[0],round(20*np.log10(np.sqrt((LG[int(s[1]*SR):int((s[1]+s[2])*SR)]**2).mean())+1e-9),1)) for s in SH])
    # suasana: rekaman asli (burung CC0, orang berkumpul & jangkrik domain publik)
    def rek(f,mulai,lo,hi):
        x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-ss',str(mulai),'-i','/home/user/animasi/tidur/ambience/'+f+'.ogg','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);k=SR
        while len(x)<n+SR:y=x.copy();w=np.linspace(0,1,k)[:,None];x=np.concatenate([x[:-k],x[-k:]*np.sqrt(1-w)+y[:k]*np.sqrt(w),y[k:]])
        x=np.stack([filt(x[:n,c],lo,hi) for c in(0,1)],1);return x/np.sqrt((x**2).mean())
    def lajur(d,bawaan=0):   # keras-pelan per adegan, pindah halus
        g=np.zeros(n)
        for s_ in SH:g[int(s_[1]*SR):int((s_[1]+s_[2])*SR)]=d.get(s_[0],bawaan)
        w=np.hanning(int(.16*SR));w/=w.sum();return FC(np.pad(g,len(w)//2,'edge'),w)[len(w)//2:][:n][:,None]
    tm=np.arange(n)/SR;sore={k:.013 for k in('A1','A2','A3','A4','D1','E1','F2','F4')};A_=rek('birds',14,180,6500)*lajur({**sore,'A5':.006,'D3':.020,'B8':.007,'B1':.018,'B2':.007,'B3':.004,'B4':.008,'B6':.009,'B7':.020})+rek('coffee-shop',1,140,4200)*lajur({'A1':.022,'B1':.022})+rek('coffee-shop',7,110,900)*lajur({'D3':.012,'B1':.018,'B2':.034,'H3':.034,'B3':.024,'B4':.030,'B8':.024,'B5':.018,'B6':.026,'B9':.026})+rek('summer-night',3,300,7000)*lajur({'D2':.016,'A5':.010,'C1':.013,'H4':.024,'C2':.008,'C3':.022,'F3':.022,'C4':.017})
    A_*=(1-.82*np.interp(tm,[BEKU,BEKU+.04,BEKU2-.05,BEKU2+.05],[0,1,1,0]))[:,None]
    gs_=filt(R.normal(size=n),3200,9500);gs_/=np.sqrt((gs_**2).mean());A_+=(gs_*lajur({'C2':.0075,'C3':.0012,'F3':.0012,'C4':.0032})[:,0])[:,None]*np.array([[1.,.75]])   # desis gas: petunjuk untuk yang pakai headphone
    for nm_,g_ in(('H4',.040),('C1',.018),('C2',.050),('C4',.034),('B3',.030),('B5',.02)):
        s_=next(s for s in SH if s[0]==nm_)
        for i_ in range(int(s_[2])+1):
            q0=s_[1]+(.75 if nm_=='C2' else .1)+i_
            if q0<min(TOT-.1,s_[1]+s_[2]-.03):q=tt(.06);w=sum(np.sin(6.283*f_*q)*np.exp(-(70+30*j_)*q) for j_,f_ in enumerate((1900 if i_%2 else 2300,3600,5200)));add(A_,q0,w*np.minimum(1,q*3000),g_,.15)
    A_*=np.interp(tm,[0,.05,TOT-.12,TOT-.02],[0,1,1,0])[:,None]
    q=tt(.32);ir=R.normal(size=(len(q),2))*np.exp(-17*q)[:,None];ir/=np.sqrt((ir**2).sum(0));X_=np.stack([FC(np.concatenate([np.zeros(len(q)),X[:,c]]),ir[::1,c]) for c in(0,1)],1);k=len(q)-(len(q)-1)//2;X_=np.concatenate([X_[k:],np.zeros((k,2))])[:len(X)];X+=.22*X_   # gema kamar
    r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9);dk=np.full(len(X),.95);sx=np.ones(len(X))
    for f,st,_ in KL:i,j=int((st-.1)*SR),int((st+D(f)+.1)*SR);dk[i:j]=np.minimum(dk[i:j],10**(min(0,r(V,st,st+D(f))-r(np.pad(LG,((0,len(V)-len(LG)),(0,0))),st,st+D(f))-(13 if st<TEKAN else 17))/20));sx[i:j]=.5;dk[i:j]=.45 if f in BISU else dk[i:j]
    w=np.hanning(int(.18*SR));w/=w.sum();sm=lambda q:FC(np.pad(q,len(w)//2,'edge'),w)[len(w)//2:][:len(X)];M_=np.zeros_like(X);M_[:len(LG)]=LG;M_*=sm(dk)[:,None]
    mix=V+X*.8*sm(sx)[:,None]+M_+np.pad(A_,((0,len(V)-n),(0,0)));m=np.tanh(mix[:n]*1.1);m*=.80/abs(m).max();sf.write(FR+'/mix.wav',m,SR)
    print('suara-vs-lagu',[round(r(V,st,st+D(f))-r(M_,st,st+D(f))) for f,st,_ in KL if f not in BISU])
load=lambda p:skia.Image.open(p)
def berkas(sh,f):   # f boleh pecahan: gambar seperempat (_q1.._q3) kalau ada
    i=int(f+1e-6);q=int((f-i)*4+.02);p=f'{FR}/{sh}_{i:04d}_q{q}.png';return p if q and os.path.exists(p) else f'{FR}/{sh}_{min(i+(q>=2 and os.path.exists(f"{FR}/{sh}_{i+1:04d}.png")),99999):04d}.png'
_bg={};_bd={}
def spring(u):return 0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u)
ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
PR=[];GC=[t for n,t in EV if n in('jatuhbakwan','beku','tepuk')]
def frame(n):
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t);sh,ts,du,ff,z0,z1,px,py=SH[i];u=t-ts;f=ff(u)
    if sh not in _bg:_bg.clear();_bg[sh]=load(f'{FR}/{sh}_bg.png');_bd[sh]=json.load(open(f'{FR}/{sh}.json'))
    bg=_bg[sh];w,h=bg.width(),bg.height();im=load(berkas(sh,f));x0=round(_bd[sh][0]*w);y0=h-round((1-_bd[sh][1])*h)
    s=skia.Surface(W,H);c=s.getCanvas();z=z0+(z1-z0)*ease(u/du);sx=sy=0
    for q in PR:
        if 0<=t-q<.35:k=(1-(t-q)/.35)**2;z+=.035*k;sx+=9*k*math.sin((t-q)*95);sy+=9*k*math.cos((t-q)*80)
    for q in GC:
        if 0<=t-q<.30:k=(1-(t-q)/.30)**2;sx+=6*k*math.sin((t-q)*95);sy+=5*k*math.cos((t-q)*80);z+=.02*k
    for q,a_ in PZ:
        if ts<=q+1e-6 and q<=t:v=t-q;z+=a_*(1-math.exp(-16*v)*math.cos(15*v))
    z+=.022;rot=.35*math.sin(t*1.9)+.2*math.sin(t*3.1);sx+=5*math.sin(t*2.3);sy+=5*math.sin(t*2.9+1)   # goyang tangan halus
    if sh=='A5' and t>TEKAN:q=(t-TEKAN)/.8;sx+=9*q*math.sin(t*91);sy+=9*q*math.cos(t*83);z+=.10*q*q
    if sh=='H3' and u>1.08:q=(u-1.08)/.84;sx+=8*q*math.sin(t*91);sy+=6*q*math.cos(t*83);z+=.07*q*q
    if sh=='H4' and u<.35:q=1-u/.35;z+=.05*q*q
    wb=0
    for q,s_ in CB:   # sapuan kamera di potongan
        if -.09<t-q<.17:v=(t-q)/.17 if t>=q else (q-t)/.09;m_=(1-v)**2;sx+=(s_ if t>=q else -s_)*150*m_;z+=.32*m_;wb=70*m_
    k=W/w*z;c.save();wb>1 and c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(wb,.1,skia.TileMode.kClamp)));c.translate(540,960);c.rotate(rot);c.translate(-540,-960);c.translate(sx+W*px*(1-z),sy+H*py*(1-z));c.scale(k,k);sm=skia.SamplingOptions(skia.CubicResampler.CatmullRom());warna=GR(sh,t);c.drawImage(bg,0,0,sm,warna)
    iw,ih=im.width(),im.height();r=skia.Rect.MakeXYWH(x0,y0,iw,ih);c.saveLayer(r,None);c.drawImage(im,x0,y0,sm,warna)
    if sh=='H3' and u>1.30:   # orang-orang menghilang: gambar hari ini masuk berkedip lalu menang
        q=ease((u-1.30)/(du-1.30));q=min(1,max(0,q+.30*math.sin(t*62)*(1-q)*min(1,q*4)));c.saveLayerAlpha(None,int(255*q));c.drawImage(load(berkas('H4',0)),x0,y0,sm,GR('H4',BSK2+1));c.restore()
    F=12
    for (p0,p1,rr,edge) in(((x0,0),(x0+F,0),skia.Rect.MakeXYWH(x0,y0,F,ih),x0>2),((x0+iw,0),(x0+iw-F,0),skia.Rect.MakeXYWH(x0+iw-F,y0,F,ih),x0+iw<w-2),((0,y0),(0,y0+F),skia.Rect.MakeXYWH(x0,y0,iw,F),y0>2),((0,y0+ih),(0,y0+ih-F),skia.Rect.MakeXYWH(x0,y0+ih-F,iw,F),y0+ih<h-2)):
        if edge:c.drawRect(rr,skia.Paint(Shader=skia.GradientShader.MakeLinear([p0,p1],[0,0xFF000000]),BlendMode=skia.BlendMode.kDstIn))
    c.restore();wb>1 and c.restore();c.restore();c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1250,[0,0,0x40000000],[0,.55,1])))
    kotak=lambda x,y,w_,h_,r_,col:c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w_,h_),r_,r_),skia.Paint(AntiAlias=True,Color=col));P_=lambda col:skia.Paint(AntiAlias=True,Color=col)
    tampil(c,sh,u,t,kotak,P_)
    if t>TOT-.10:c.drawPaint(skia.Paint(Color=skia.Color(0,0,0,255)))
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        big=ws[0][2]==2;size=170 if big else 104 if any(q[2]==1 for q in ws) else 94;fn=skia.Font(TF,size);wd=[fn.measureText(q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.10)/.10);c.save();c.translate(540,1390);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v);al=ease(v/.09)*(1-out);sc=.72+.28*sp-.08*out;jx=(6*math.sin(t*88) if big and v<.5 else 0);c.save();c.translate(X+w_/2+jx,26*(1-min(1,sp))-14*out);c.scale(sc,sc);col=skia.Color(255,178,92) if q[2]==3 else skia.Color(255,206,46) if q[2] else skia.Color(255,255,255);y=size*.35
                c.saveLayerAlpha(None,int(255*al));c.drawString(q[0],-w_/2,y+5,fn,skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=9))
                c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=10,StrokeJoin=skia.Paint.kRound_Join));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=col));c.restore();c.restore()
            X+=w_+gp
        c.restore()
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
exec(compile(open(HERE+'/tampil.py').read(),'tampil','exec'))
def raw(n):return frame(n).tobytes()
if __name__=='__main__':
    audio();ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-i',FR+'/mix.wav','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(raw,range(round(TOT*FPS)),6):ff.stdin.write(b)
    ff.stdin.close();sys.exit(ff.wait())

# ---------- suara: rekaman asli + musik kotak (santai) -> musik horor ----------
from scipy.signal import fftconvolve
def filt(w,lo,hi):F=np.fft.rfft(w);f=np.fft.rfftfreq(len(w),1/SR);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(w))
def baca(f,ch=1):x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float);return x.reshape(-1,ch) if ch>1 else x
def ambil(f,a=0,d=None,lo=40,hi=15000):
    x=baca(HERE+'sfx/'+f)
    if a is None:e=np.convolve(x**2,np.ones(480)/480,'same');a=max(0,np.argmax(e>e.max()*.02)/SR-.01)
    x=x[int(a*SR):int((a+d)*SR) if d else None];x=filt(x,lo,hi);n=int(.004*SR);x[:n]*=np.linspace(0,1,n);n=min(len(x)//3,int(.12*SR));x[-n:]*=np.linspace(1,0,n);return x/abs(x).max()
REK=dict(kamera=('kamera_353044.mp3',None,1.4,.42),desis=('desis_146963.mp3',None,1.1,.50),ketuk=('ketuk_268500.mp3',None,None,.55),lembar=('lembar_397548.mp3',None,None,.26),tulang=('tulang_144159.mp3',None,.45,.62),tutup=('tutup_319809.mp3',None,None,.75),wus=('../../kebelet/sfx/cari/wus_169867.mp3',.55,.75,.16),jreng=('../../herlambang/sfx/cari/gebrak_364835.mp3',0,None,.50))
def kotakmusik(d,turun):   # "selamat ulang tahun" versi kotak musik (lagu domain publik); makin lama makin sumbang & melambat
    import mido;B=.50;L=[(67,.75),(67,.25),(69,1),(67,1),(72,1),(71,2),(67,.75),(67,.25),(69,1),(67,1),(74,1),(72,2),(67,.75),(67,.25),(79,1),(76,1),(72,1),(71,1),(69,2),(77,.75),(77,.25),(76,1),(72,1),(74,1),(72,2.5)]
    H_=[(48,55,64),(55,62,65),(55,62,65),(48,55,64),(48,55,64),(53,60,69),(48,55,64),(55,62,65)];m=mido.MidiFile(ticks_per_beat=960);tr=mido.MidiTrack();m.tracks.append(tr);e=[(0,mido.Message('program_change',channel=0,program=10)),(0,mido.Message('program_change',channel=1,program=24)),(0,mido.Message('program_change',channel=2,program=8))];t0=.0
    while t0<d+8:
        t=t0
        for p,l in L:e+=[(t,mido.Message('note_on',channel=0,note=p+12,velocity=74)),(t+l*B*1.6,mido.Message('note_off',channel=0,note=p+12))];t+=l*B
        for i in range(8):
            for j in range(3):
                q=t0+B+(i*3+j)*B;c=H_[i];
                for z in ((c[0],) if j==0 else c[1:]):e+=[(q,mido.Message('note_on',channel=1,note=z,velocity=52 if j==0 else 36)),(q+B*.9,mido.Message('note_off',channel=1,note=z))]
        t0=t+B*.5
    e.sort(key=lambda x:x[0]);w=0
    for a,g in e:k=int(round(a*1920));g.time=k-w;w=k;tr.append(g)
    f=HERE+'jadi/_kotak';m.save(f+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r',str(SR),'-F',f+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',f+'.mid'],check=True,capture_output=True);x,_=sf.read(f+'.wav')
    n=int(d*SR);tt=np.arange(n)/SR;v=np.interp(tt,[0,turun,d],[1,1,.52])*(1+.012*np.sin(2*np.pi*.7*tt)*np.clip((tt-turun)/2,0,1));p=np.cumsum(v);y=np.stack([np.interp(p,np.arange(len(x)),x[:,c]) for c in(0,1)],1);y*=np.interp(tt,[0,.4,d-2.2,d],[0,1,.75,0])[:,None];return y/np.sqrt((y[:turun and int(turun*SR)]**2).mean())
def audio():
    os.makedirs(HERE+'jadi',exist_ok=True);n=int(TOT*SR);R=np.random.default_rng(1);V=np.zeros((n+SR*8,2));X=V.copy();U=V.copy();tt=lambda d:np.arange(int(d*SR))/SR;C={};tm=np.arange(len(V))/SR
    def add(m,t,w,g=1,p=0):
        i=int(t*SR)
        if i<0:w=w[-i:];i=0
        w=w[:len(m)-i];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    for nm,s,g in EV:
        if nm in REK:
            f,a,d,v=REK[nm];w=C.setdefault(nm,ambil(f,a,d));add(X,s,w,v*g);nm in('jreng','tutup','tulang','ketuk') and add(U,s,w,v*g*.6)
        if nm=='dengung':q=tt(2.4);add(X,s,(np.sin(6.283*(46*q-3*q*q))+.4*np.sin(6.283*93.5*q))*np.minimum(1,q/1.3)*np.minimum(1,(2.4-q)/.25),.13)
    for s,g in((T1_+2.55,.5),(X_('X0'),.45),(X_('X1'),.6),(PUNCAK-.02,.75),(FOTO,.5),(TUT,.6)):q=tt(2.2);add(X,s,np.sin(6.283*(54*q-9*q*q))*np.exp(-2.4*q)*np.minimum(1,q*200),g)
    def jantung(a,b,p0,p1,g):   # detak jantung kamu sendiri
        s=a
        while s<b:
            for o_,h in((0,1.),(.19,.65)):q=tt(.24);add(X,s+o_,np.sin(6.283*(56*q-70*q*q))*np.exp(-17*q)*np.minimum(1,q*300),g*h)
            s+=np.interp(s,[a,b],[p0,p1])
    jantung(TJB-3,X_('X1')-.2,.85,.52,.34);jantung(DEK-6,X_('X2')+4.5,.95,.70,.26);jantung(CRM+.3,PUNCAK-.3,.80,.42,.36);jantung(FOTO+.6,TUT-.2,.9,.6,.18)
    for a,b,g in((X_('D1'),X_('D1')+3,.02),(X_('D3'),X_('D4'),.022),(X_('E1'),PUNCAK,.030),(X_('E3'),X_('G1'),.03)):   # napas
        s=a
        while s<b:
            for o_,d_,lo,hi in((0,.8,500,2600),(1.05,1.0,300,1500)):q=tt(d_);w=filt(R.normal(size=len(q)),lo,hi);w/=abs(w).max();add(X,s+o_,w*np.sin(np.pi*q/d_)**2,g*2)
            s+=2.4
    for k,s in KL:
        x=filt(klip(k),80,15500);q=x[abs(x)>.03*abs(x).max()];r=np.sqrt((q**2).mean());g=(.16/r)**.92
        if k in('KM','KN'):x=filt(x,140,1500);g*=1.25     # teriak dari balik kaca
        if k=='T1':g*=.42
        y=np.tanh(x*g*1.3)/1.3;add(V,s-.05,y);hu={'T1':1.3,'T2':.55,'KD':.12,'KM':.35,'KN':.35,'N1':.12,'NH':.2}.get(k,.05 if k[0]!='N' else 0);hu and add(U,s-.05,y,hu)
    q=tt(1.9);ir=R.normal(size=(len(q),2))*np.exp(-3.6*q)[:,None];ir=np.stack([filt(ir[:,c],160,4200) for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));X+=np.stack([fftconvolve(U[:,c],ir[:,c])[:len(U)] for c in(0,1)],1)*.55
    # lagu
    LG=np.zeros_like(V);d=TEG+1.0-S0_;y=kotakmusik(d,ANEH+1-S0_);i=int(S0_*SR);LG[i:i+len(y)]+=y*.080
    hr=baca(HERE+'suara/musik_horor.mp3',2);hr/=np.sqrt((hr**2).mean())
    def horor(a,b,m0,g,fi=1.,fo=.5):   # potongan musik dari user: mulai di detik m0
        i,j=int(a*SR),int(b*SR);x=hr[int(m0*SR):int(m0*SR)+j-i].copy();t=np.arange(len(x))/SR;gg=np.interp(t+a,[p for p,_ in g],[q for _,q in g]);LG[i:i+len(x)]+=x*(gg*np.clip(t/fi,0,1)*np.clip((len(x)/SR-t)/fo,0,1))[:,None]
    horor(0,X_('X0')+4.4,10.,[(0,.03),(3,.07),(5.6,.03),(10,.03)],.6,1.);H0_=X_('B6')+3.;horor(H0_,X_('X1')+.12,49.-(X_('C3')-H0_),[(H0_,.03),(TEG,.075),(MUN,.09),(TJB,.11),(X_('C3'),.17)],2.,.05)
    M0=PUNCAK-97.;st=X_('D1');horor(st,TOT,st-M0,[(st,.05),(X_('D4'),.075),(DEK,.10),(X_('X2')+.2,.045),(CRM,.09),(PUNCAK-.15,.12),(PUNCAK,.27),(PUNCAK+3,.22),(X_('E4')+1.,.13),(X_('E3'),.17),(FOTO,.10),(TUT-1.5,.10),(TUT,.15),(TUT+.6,.05),(TOT,.05)],1.5,1.6)
    # suasana: jam bandul & malam
    J_=ambil('bandul_125968.mp3',0,None);J_=np.tile(J_,int(TOT*SR/len(J_))+2)[:len(V)];md=baca('/home/user/animasi/tidur/ambience/summer-night.ogg',2)[SR*8:];md=np.concatenate([md]*(int(len(V)/len(md))+1))[:len(V)];md/=np.sqrt((md**2).mean())
    lj=lambda P:np.interp(tm,[p for p,_ in P],[q for _,q in P]);jm=lj([(S0_-.1,0),(S0_,.035),(TEG,.05),(X_('C2'),.08),(X_('X1')-.05,.10),(X_('X1'),0),(X_('D1'),.0),(X_('D1')+.1,.05),(X_('E1'),.05),(PUNCAK-.4,.09),(PUNCAK-.3,0),(FOTO,.0),(FOTO+.1,.05),(TUT-.05,.05),(TUT,0)]);am=lj([(0,.006),(S0_,.007),(TEG,.004),(TOT-.5,.004),(TOT,0)])
    X+=J_[:,None]*jm[:,None]*.8;X+=md*am[:,None]
    r=lambda w,a,b:np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9;dk=np.ones(len(V));sx=np.ones(len(V))
    for k,s in KL:i,j=max(0,int((s-.15)*SR)),int((s+D(k)+.15)*SR);m=r(LG,s,min(TOT,s+D(k)));v=r(V,s,s+D(k));dk[i:j]=np.minimum(dk[i:j],min(1,v*10**(-12/20)/m));sx[i:j]=.60
    w=np.hanning(int(.25*SR));w/=w.sum();sm=lambda q:fftconvolve(np.pad(q,len(w)//2,'edge'),w,'valid')[:len(q)]
    mix=(V+X*sm(sx)[:,None]+LG*sm(dk)[:,None])[:n]
    for a in(X_('X1')+.13,):pass
    mix[:int(.004*SR)]*=np.linspace(0,1,int(.004*SR))[:,None];e=int(.5*SR);mix[-e:]*=np.linspace(1,0,e)[:,None];m=np.tanh(mix*1.05);m*=.80/abs(m).max();sf.write(HERE+'jadi/mix0.wav',m,SR)
    # -14 LUFS, puncak < -1,5 dBTP
    def ln(tg,f,o):
        a=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',a)[-1]);subprocess.run(['ffmpeg','-y','-v','error','-i',f,'-af',f'volume={tg-I}dB,alimiter=limit=0.80:attack=3:release=60:level=0','-ar','48000','-c:a','pcm_s24le',o],check=True);return I
    I=ln(-13.6,HERE+'jadi/mix0.wav',HERE+'jadi/mix.wav');b=subprocess.run(['ffmpeg','-hide_banner','-i',HERE+'jadi/mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;print('awal',I,'hasil',re.findall(r'I:\s+(-?[\d.]+) LUFS',b)[-1],'puncak',re.findall(r'Peak:\s+(-?[\d.]+)',b)[-1])
    print('suara vs lagu',' '.join(f'{k}:{20*math.log10(r(V,s,s+D(k))/r(LG*sm(dk)[:,None],s,s+D(k))):.0f}' for k,s in KL))
X_=lambda k:next(s[1] for s in SH if s[0]==k)
if FR=='suara':audio();sys.exit()

# ---------- suara: rekaman asli + musik kotak (santai) -> musik horor ----------
from scipy.signal import fftconvolve
def filt(w,lo,hi):F=np.fft.rfft(w);f=np.fft.rfftfreq(len(w),1/SR);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(w))
def baca(f,ch=1):x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float);return x.reshape(-1,ch) if ch>1 else x
def ambil(f,a=0,d=None,lo=40,hi=15000):
    x=baca(HERE+'sfx/'+f)
    if a is None:e=np.convolve(x**2,np.ones(480)/480,'same');a=max(0,np.argmax(e>e.max()*.02)/SR-.01)
    x=x[int(a*SR):int((a+d)*SR) if d else None];x=filt(x,lo,hi);n=int(.004*SR);x[:n]*=np.linspace(0,1,n);n=min(len(x)//3,int(.12*SR));x[-n:]*=np.linspace(1,0,n);return x/abs(x).max()

REK=dict(derit=('derit_326460.mp3',None,1.6,.16),balon=('balon_235535.mp3',None,None,.30),gedor=('pintu_266682.mp3',None,None,.95),kunci=('kunci_418846.mp3',None,None,.60),saklar=('saklar_404049.mp3',None,None,.75))
def pitch(x,k):return np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x)
def midi_(nm,tr,d):   # tr: [(program,[(t,not,lama,keras)])]
    import mido;m=mido.MidiFile(ticks_per_beat=960);e=[]
    T_=mido.MidiTrack();m.tracks.append(T_)
    for ch,(pg,nt) in enumerate(tr):
        e.append((0,mido.Message('program_change',channel=ch,program=pg)))
        for t,p,l,v in nt:e+=[(t,mido.Message('note_on',channel=ch,note=p,velocity=v)),(t+l,mido.Message('note_off',channel=ch,note=p))]
    e.sort(key=lambda x:x[0]);w=0
    for a,g in e:k=int(round(a*1920));g.time=max(0,k-w);w=max(w,k);T_.append(g)
    f=HERE+'jadi/_'+nm;m.save(f+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r',str(SR),'-F',f+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',f+'.mid'],check=True,capture_output=True);x,_=sf.read(f+'.wav');x=np.concatenate([x,np.zeros((max(0,int(d*SR)-len(x)),2))]);return x
def pasarmalam(d,aneh):   # valse komidi putar buatan sendiri; mulai "aneh" melambat & sumbang
    B=.36;MLD=[(76,1),(79,1),(84,1),(83,2),(79,1),(81,1),(77,1),(74,1),(79,3),(74,1),(77,1),(81,1),(79,2),(76,1),(74,1),(71,1),(74,1),(72,3)];AK=[(48,64,67),(43,62,67),(41,65,69),(48,64,67),(41,65,69),(48,64,67),(43,62,65),(48,64,67)]
    ml=[];ir=[];bs=[];t0=0
    while t0<d+4:
        t=t0
        for p,l in MLD:ml.append((t,p,l*B*.92,80));t+=l*B
        for i,(b,x,y) in enumerate(AK):
            q=t0+i*3*B;bs.append((q,b,B*.9,66))
            for j in(1,2):ir+=[(q+j*B,x,B*.5,46),(q+j*B,y,B*.5,46)]
        t0+=24*B
    x=midi_('valse',[(82,[(a,b,c,int(v*.62)) for a,b,c,v in ml]),(10,ml),(21,ir),(58,[(a,b-12,c,v) for a,b,c,v in bs])],d+4)
    n=int(d*SR);tt=np.arange(n)/SR;v=np.interp(tt,[0,aneh,d],[1,1,.60])*(1+.014*np.sin(2*np.pi*.6*tt)*np.clip((tt-aneh)/3,0,1));p=np.cumsum(v);y=np.stack([np.interp(p,np.arange(len(x)),x[:,c]) for c in(0,1)],1);return y/np.sqrt((y[:int(aneh*SR)]**2).mean())
def dengung(n,R):   # dron tegang: nada rendah bergesek + angin
    tt=np.arange(n)/SR;y=np.zeros((n,2))
    for f,a in((55,.9),(55.6,.8),(82.1,.45),(110.4,.30),(116.2,.20),(164.3,.10),(233.4,.06)):
        for c in(0,1):y[:,c]+=a*np.sin(2*np.pi*f*tt+1.5*np.sin(2*np.pi*(.05+.013*a)*tt+c*1.3))*(.72+.28*np.sin(2*np.pi*(.07+.04*a)*tt+c+f))
    y+=np.stack([filt(R.normal(size=n),180,620)*6*(.5+.5*np.sin(2*np.pi*.045*tt+c)) for c in(0,1)],1)*.10;return y/np.sqrt((y**2).mean())
def lonceng_(k):   # 1..4 makin dekat (makin jernih & keras), 5 = yang kebalik: lebih berat dan sumbang
    f0={1:1870,2:1870,3:1870,4:1870,5:690}[k];q=np.arange(int((2.6 if k<5 else 4.5)*SR))/SR;x=np.zeros(len(q))
    for m,a,d in((1,1,1.6),(2.01,.55,2.4),(2.76,.40,3.2),(4.07,.28,4.6),(5.43,.18,6.5),(.5,.25,1.2)):x+=a*np.sin(2*np.pi*f0*m*q)*np.exp(-d*q*(1 if k<5 else .62))
    if k==5:x+=.8*np.sin(2*np.pi*f0*1.035*q)*np.exp(-.9*q)+.4*np.sin(2*np.pi*f0*.252*q)*np.exp(-1.1*q)
    x*=np.minimum(1,q*900);y=x.copy()
    for d,g in((.13,.55),(.29,.30)) if k<5 else ():i=int(d*SR);y[i:]+=x[:-i]*g       # kerincing kecil
    return filt(y,200,{1:2600,2:4200,3:7000,4:15000,5:9000}[k])/abs(y).max()
def audio():
    os.makedirs(HERE+'jadi',exist_ok=True);n=int(TOT*SR);R=np.random.default_rng(1);V=np.zeros((n+SR*8,2));X=V.copy();U=V.copy();LG=V.copy();tt=lambda d:np.arange(int(d*SR))/SR;C={};tm=np.arange(len(V))/SR;lj=lambda P:np.interp(tm,[p for p,_ in P],[q for _,q in P])
    def add(m,t,w,g=1,p=0):
        i=int(t*SR);w=w[-i:] if i<0 else w;i=max(0,i);w=w[:len(m)-i];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    for nm,s,g in EV:
        if nm in REK:f,a,d,v=REK[nm];w=C.setdefault(nm,ambil(f,a,d));add(X,s,w,v*g);add(U,s,w,v*g*.35)
        elif nm[:5]=='kring':k=int(nm[5]);w=lonceng_(k);v={1:.16,2:.22,3:.30,4:.46,5:.55}[k]*g;pn={1:-.5,2:.45,3:-.35,4:0,5:.3}[k];add(X,s,w,v,pn);add(U,s,w,v*(1.5 if k<4 else .9),pn)
        elif nm=='dengung':q=tt(2.6);add(X,s,(np.sin(6.283*(44*q-2*q*q))+.35*np.sin(6.283*89*q))*np.minimum(1,q/1.3)*np.minimum(1,(2.6-q)/.4),.16)
        elif nm=='duk':q=tt(.9);add(X,s,np.sin(6.283*(62*q-16*q*q))*np.exp(-5*q)*np.minimum(1,q*250),.62*g)
    def loop(f,a,b,g,lo=60,hi=14000,mul=0,fi=.3,fo=.4,k=1.):
        x=C.setdefault(f,baca(HERE+'sfx/'+f));x=filt(x[int(mul*SR):],lo,hi);x=pitch(x,k) if k!=1 else x;m=int((b-a)*SR);x=np.tile(x,m//len(x)+1)[:m];x=x/np.sqrt((x**2).mean());t=np.arange(m)/SR;add(X,a,x*np.clip(t/fi,0,1)*np.clip(((b-a)-t)/fo,0,1),g)
    J=X_('B1');loop('ramai_473586.mp3',X_('A1')-.1,X_('A4')+2.5,.050,150,6500,2,.4,3.5)
    loop('langkah_95733.mp3',JLN,X_('C2')+.7,.030,120,6500);loop('langkah_95733.mp3',X_('D1'),X_('D1')+WK['nengok']-.1,.030,120,6500,4,.2,.1);loop('langkah_95733.mp3',X_('A3'),X_('A4')+1.5,.022,120,5000,2,.4,.8)
    loop('lari_459964.mp3',LRI,X_('G1')+.1,.085,90,9000,1.,.05,.1);loop('napas_260186.mp3',LRI+.2,X_('G1')+1.8,.045,250,8000,1.,.2,.8)
    KB=KRN+WK['berhenti'];loop('keran_515085.mp3',KRN-.2,KB+.05,.030,200,9000,2,.4,.05)
    def jantung(a,b,p0,p1,g):
        s=a
        while s<b:
            for o_,h in((0,1.),(.19,.65)):q=tt(.24);add(X,s+o_,np.sin(6.283*(56*q-70*q*q))*np.exp(-17*q)*np.minimum(1,q*300),g*h)
            s+=np.interp(s,[a,b],[p0,p1])
    jantung(X_('G1')+2.,X_('G1')+5.,.62,.9,.16);jantung(X_('H2')+4.,X_('H3')+.6,.95,.8,.14);jantung(X_('H4')+3.4,MATI-.4,.86,.56,.27)
    for k,s in KL:
        x=filt(klip(k),80,15500) if k not in BISU else None
        if x is None:continue
        q=x[abs(x)>.03*abs(x).max()];g=(.16/np.sqrt((q**2).mean()))**.92
        if k[0]=='B':x=filt(x,60,9000)
        y=np.tanh(x*g*1.3)/1.3;add(V,s-.05,y);add(U,s-.05,y,{'B':.45,'M':.10,'K':.08}.get(k[0],.03))
    q=tt(2.2);ir=R.normal(size=(len(q),2))*np.exp(-3.0*q)[:,None];ir=np.stack([filt(ir[:,c],180,4500) for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));X+=np.stack([fftconvolve(U[:,c],ir[:,c])[:len(U)] for c in(0,1)],1)*.55
    # musik: kiriman user kalau ada (suara/musik_pasar.*, suara/musik_tegang.*), kalau belum: buatan sendiri
    ck=lambda p:next(iter(sorted(glob.glob(HERE+'suara/'+p+'.*'))),None);a0=X_('A1')-.15;a1=X_('B4')+WK['sodor']-.4;d=a1-a0;p=ck('musik_pasar')
    if p:y=baca(p,2);y=np.tile(y,(int(d*SR)//len(y)+1,1))[:int(d*SR)];y/=np.sqrt((y**2).mean())
    else:y=pasarmalam(d,X_('A4')+.5-a0)
    t=np.arange(len(y))/SR+a0;y=y*(np.clip((t-a0)/.5,0,1)*np.interp(t,[a0,X_('A4'),X_('B1'),X_('B3'),a1],[.075,.070,.040,.024,0]))[:,None];jh=np.clip((t-X_('A4'))/6,0,1)[:,None];y=y*(1-jh)+np.stack([filt(y[:,c],150,1500) for c in(0,1)],1)*jh;i=int(a0*SR);LG[i:i+len(y)]+=y
    p=ck('musik_tegang');n2=len(LG)
    if p:g=baca(p,2);g=np.tile(g,(n2//len(g)+1,1))[:n2];g/=np.sqrt((g**2).mean())
    else:g=dengung(n2,R)
    L4_=X_('F1')+.35;LG+=g*lj([(0,0),(.8,.030),(X_('X0')+2.,.030),(a0,0),(X_('A4')+1.,0),(X_('B2'),.030),(X_('B3')+3,.055),(X_('B5')+3,.035),(JLN,.015),(X_('C2'),.022),(X_('C2')+5,.045),(X_('D1'),.040),(X_('D2'),.055),(X_('D3'),.050),(X_('E1'),.070),(X_('E3'),.055),(X_('E5'),.085),(L4_-.05,.085),(L4_,0),(X_('F2')-.2,0),(X_('F2'),.13),(X_('G1')+.3,.13),(X_('G1')+.45,0),(X_('H4')+2.8,0),(X_('H4')+5.5,.045),(MATI-.6,.10),(MATI,.10),(MATI+.02,0),(TOT,0)])[:,None]
    md=baca('/home/user/animasi/tidur/ambience/summer-night.ogg',2)[SR*8:];md=np.concatenate([md]*(int(len(V)/len(md))+1))[:len(V)];md/=np.sqrt((md**2).mean());an=C.setdefault('an',baca(HERE+'sfx/angin_159509.mp3',2)[SR*4:]);an=np.tile(an,(len(V)//len(an)+1,1))[:len(V)];an/=np.sqrt((an**2).mean())
    X+=md*lj([(0,.003),(X_('A1'),.0),(X_('B1'),.004),(X_('B5'),.012),(JLN,.018),(X_('D1')+1,.018),(L1,.004),(X_('D3'),.005),(X_('E1'),.002),(X_('G1')+.3,.002),(X_('G1')+.35,.001),(MATI,.002),(TOT,.002)])[:,None];X+=an*lj([(0,.0),(X_('B1'),.0),(X_('B4'),.010),(JLN,.006),(X_('C2')+3,.014),(X_('D3'),.018),(X_('G1')+.3,.016),(X_('G1')+.36,.0),(X_('H2'),.003),(MATI,.008),(MATI+.05,0),(TOT,0)])[:,None]
    r=lambda w,a,b:np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9;dk=np.ones(len(V));sx=np.ones(len(V))
    for k,s in KL:
        if k in BISU:continue
        i,j=max(0,int((s-.15)*SR)),int((s+D(k)+.15)*SR);dk[i:j]=np.minimum(dk[i:j],min(1,r(V,s,s+D(k))*10**(-13/20)/r(LG,s,min(TOT,s+D(k)))));sx[i:j]=.65
    w=np.hanning(int(.25*SR));w/=w.sum();sm=lambda q:fftconvolve(np.pad(q,len(w)//2,'edge'),w,'valid')[:len(q)]
    mix=(V+X*sm(sx)[:,None]+LG*sm(dk)[:,None])[:n];mix[:int(.004*SR)]*=np.linspace(0,1,int(.004*SR))[:,None];e=int(.4*SR);mix[-e:]*=np.linspace(1,0,e)[:,None];m=np.tanh(mix*1.05);m*=.80/abs(m).max();sf.write(HERE+'jadi/mix0.wav',m,SR)
    uk=lambda f:subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;I=lambda a:float(re.findall(r'I:\s+(-?[\d.]+) LUFS',a)[-1]);g=-14-I(uk(HERE+'jadi/mix0.wav'))
    for _ in range(3):subprocess.run(['ffmpeg','-y','-v','error','-i',HERE+'jadi/mix0.wav','-af',f'volume={g}dB,alimiter=limit=0.79:attack=3:release=60:level=0','-ar','48000','-c:a','pcm_s24le',HERE+'jadi/mix.wav'],check=True);b=uk(HERE+'jadi/mix.wav');g+=-14-I(b)
    print('LUFS',I(b),'puncak',re.findall(r'Peak:\s+(-?[\d.]+)',b)[-1],'naik',round(g,1))
X_=lambda k:next(s[1] for s in SH if s[0]==k)
if FR=='suara':audio();sys.exit()

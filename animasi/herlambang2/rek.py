# nama: (berkas, mulai, lama, keras)
_k='../../kebelet/sfx/cari/';_h='../../herlambang/sfx/cari/';_r='../../remote3/sfx/'
REK=dict(wus=(_k+'wus_169867.mp3',.55,.75,.17),kunyah=(_r+'kunyah_452865.mp3',0,.55,.16),piring=(_k+'sendok_847653.mp3',0,None,.18),pluk=(_k+'jatuh_244259.mp3',0,.35,.45),kriuk=(_h+'kriuk_816237.mp3',0,None,.42),napas=(_r+'napas_716947.mp3',0,1.2,.22),buka=(_h+'buka_364740.mp3',.15,.7,.24),
 langkah=(_r+'langkah_777606.mp3',0,1.2,.20),kain=(_k+'wus_127197.mp3',0,.5,.16),topi=(_k+'kaki_702399.mp3',0,.3,.24),tapak=(_h+'injak_683102.mp3',0,.4,.26),krik=(_h+'jangkrik_543965.mp3',0,1.2,.16),borgol=('cari/borgol_666604.mp3',5.15,1.1,.60),dengung=('cari/dengung_411441.mp3',.15,.7,.10),
 hape=('cari/kaca_608677.mp3',.15,.6,.45),gebrak=(_h+'gebrak_364835.mp3',0,None,.40),tangkap=(_k+'jatuh_244259.mp3',0,.35,.62),tutup=(_r+'tutup_411102.mp3',0,1.2,.55))
def audio():
    n=int(TOT*SR);R=np.random.default_rng(1);V=np.zeros((n+SR*6,2));X=V.copy();LG=V.copy();tt=lambda d:np.arange(int(d*SR))/SR;C={};tm=np.arange(n)/SR
    def add(m,t,w,g=1,p=0):
        i=int(t*SR);w=w[-i:] if i<0 else w;i=max(0,i);w=w[:len(m)-i];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    ujung=lambda s0:next((s[1]+s[2] for s in SH if s[1]-1e-6<=s0<s[1]+s[2]),TOT)
    def rk(nm,s,g=1,p=0):
        f,a,d,v=REK[nm]
        if nm not in C:C[nm]=ambil(f,a,d)
        add(X,s,C[nm],v*g,p)
    def ketuk(t,fs,g,p,dc):q=tt(.22);w=sum(a_*np.sin(6.283*f*q+i)*np.exp(-dc*(1+.5*i)*q) for i,(f,a_) in enumerate(zip(fs,(1,.6,.35,.2))));add(X,t,w*np.minimum(1,q*2500),g,p)
    for nm,s,g in EV:
        if nm=='plak':ketuk(s,(300,520,900,1500),.11*g,0,70)
        elif nm=='detak':
            q0=s
            while q0<ujung(s+.01)-.2:
                for o_,g_ in((0,.30),(.17,.20)):q=tt(.20);add(X,q0+o_,np.sin(6.283*(52*q-60*q*q))*np.exp(-20*q)*np.minimum(1,q*300),g_)
                q0+=.62
        elif nm=='detik':   # jarum jam ngebut lalu berhenti
            q0=s+.08
            while q0<s+1.6:ketuk(q0,(1900,2900,4100,5200),.085,0,170);u=(q0-s)/1.6;q0+=.17-.115*np.sin(np.pi*u)
        elif nm=='dung':q=tt(1.6);add(X,s,(np.sin(6.283*(46*q-6*q*q))+.35*np.sin(6.283*92*q))*np.exp(-2.6*q)*np.minimum(1,q*300),.42*g)
        elif nm=='langkah2':[rk('tapak',s+.02+i*.13,1.) for i in range(3)]
        elif nm=='jalan':
            e=ujung(s+.01);[rk('tapak',s+(i+.0)/1.42,1.1,.15*(-1)**i) for i in range(int((e-s)*1.42)+1) if s+i/1.42<e-.05]
        else:rk(nm,s,g)
        if nm=='gebrak':q=tt(.7);add(X,s,np.sin(6.283*(48*q-14*q*q))*np.exp(-6*q)*np.minimum(1,q*400),.42)
    [rk('tapak',S0['V24']+i/1.42,.9,.12*(-1)**i) for i in range(2)];[rk('tapak',S0['V24']+WK['V24j']+.15+i/1.42,.9,.12*(-1)**i) for i in range(2)]
    def suara_(k):x=filt(klip(k),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());return np.tanh(x*(.16/r)**.92*1.3)/1.3
    for k,s in KL:
        if k not in BISU:add(V,s-.05,suara_(k))
    # satu sekolah: rekaman teriakan digandakan, nada & waktunya diacak, plus gema lapangan
    q=tt(1.1);ir=R.normal(size=(len(q),2))*np.exp(-5.5*q)[:,None];ir/=np.sqrt((ir**2).sum(0));nf=2**math.ceil(math.log2(n+SR*8));gm=lambda x,d:np.stack([np.fft.irfft(np.fft.rfft(x[:,c],nf)*np.fft.rfft(d[:,c],nf),nf)[:len(x)] for c in(0,1)],1)
    Y=np.zeros_like(V);r_=random_=np.random.default_rng(7)
    for i in range(42):
        k=('SPT','SKT','HET','RET','MRT','IBT')[i%6];x=suara_(k);f=r_.uniform(.90,1.16);x=np.interp(np.arange(0,len(x)-1,f),np.arange(len(x)),x);add(Y,SOR-.05+abs(r_.normal(0,.055)),filt(x,120,5500+4000*r_.random()),.13*r_.uniform(.6,1.2),r_.uniform(-.8,.8))
    V+=Y+.55*gm(Y,ir)
    import musik as M;from dingin import dingin as _d;P=FR+'/_';
    def lagu(f,a,b,g=1.,*k):
        x=f(P+'lagu.wav',b-a,*k);x=x[:int((b-a+.5)*SR)].copy();q=min(len(x)//3,int(.35*SR));x[-q:]*=np.linspace(1,0,q)[:,None];i=int(a*SR);LG[i:i+len(x)]+=x[:len(LG)-i]*g
    lagu(M.malam,S0['M2']+.05,S0['M4']+WK['M4t'],1.);lagu(M.malam,S0['M8'],S0['M11']+.8,1.);lagu(_d,S0['M12'],S0['HTM2']-.05,.9,0)
    lagu(M.siang,S0['S1'],S0['S4']+.1);lagu(M.siang,S0['S7'],S0['S10']+WK['S10l'],.9);lagu(_d,S0['S11'],S0['S12']+WK['S12t'],.9,0)
    lagu(M.siang,S0['V1'],S0['V1']+WK['V1m'],.9);lagu(_d,S0['T1w'],S0['V8']+.3,.8,0);lagu(_d,S0['V9'],S0['V13']-.05,.8,0);lagu(_d,S0['T7w'],S0['V24']+WK['V24n']-.05,1.,1);lagu(_d,S0['V25']+.95,TOT-.3,1.,1)
    def rek(f,a,lo,hi):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i','/home/user/animasi/tidur/ambience/'+f+'.ogg','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);k=SR
        while len(x)<n+SR:y=x.copy();w=np.linspace(0,1,k)[:,None];x=np.concatenate([x[:-k],x[-k:]*np.sqrt(1-w)+y[:k]*np.sqrt(w),y[k:]])
        x=np.stack([filt(x[:n,c],lo,hi) for c in(0,1)],1);return x/np.sqrt((x**2).mean())
    w=np.hanning(int(.14*SR));w/=w.sum();hal=lambda g:FC(np.pad(g,len(w)//2,'edge'),w)[len(w)//2:][:n]
    def lajur(d):
        g=np.zeros(n)
        for s in SH:g[int(s[1]*SR):int((s[1]+s[2])*SR)]=d.get(s[0],0)
        return hal(g)[:,None]
    A_=rek('birds',14,180,6500)*lajur({**{'S%d'%i:.009 for i in(1,2,3,4,5,6)},'S3b':.009,**{k[0]:.006 for k in SH if k[0][0]=='V' and k[0]!='V1' or k[0]=='T1w'}})+rek('summer-night',5,180,7000)*lajur({'M10':.010,'M12':.012,'S12':.010,'M9':.002})+rek('wind',8,60,900)*lajur({k:.009 for k in('M11','M12','S7','S8','S9','S10','S11','S12','V5','V13','V14','V15','V21','V22','V23','V24')})
    A_+=rek('city',4,90,5200)*lajur({**{k[0]:.011 for k in SH if k[0] in('S1','S2','S3','S3b','S4','S5','S6','T1w') or k[0][0]=='V' and k[0] not in('V1','V25')},'M10':.006,'M12':.020,'S12':.007})
    q=tt(.30);ir2=R.normal(size=(len(q),2))*np.exp(-18*q)[:,None];ir2/=np.sqrt((ir2**2).sum(0));Z=X[:n]+.16*gm(X[:n],ir2);LG=LG[:n];dk=np.full(n,.80);r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9)
    for k,s in KL:
        i,j=max(0,int((s-.1)*SR)),int((s+D(k)+.1)*SR);l=r(LG,s,min(TOT,s+D(k)))
        if l>-70:dk[i:j]=np.minimum(dk[i:j],10**(min(0,r(V,s,s+D(k))-l-13)/20))
    mix=V[:n]+Z+LG*hal(dk)[:,None]+A_
    import teaser as TS;y=TS.suara();y=np.tanh(y*1.15);y*=.62/abs(y).max();i=int(S0['TSR']*SR);y=y[:n-i];mix[i:i+len(y)]+=y;mix*=np.interp(tm,[0,.02,TOT-.25,TOT-.02],[0,1,1,0])[:,None];G_=1.
    for _ in range(4):
        m=np.tanh(mix*G_/.80)*.80;sf.write(FR+'/mix.wav',m,SR);o=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',FR+'/mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[1];I_=float(re.search(r'I:\s+(-?[\d.]+)',o)[1]);PK=float(re.search(r'Peak:\s+(-?[\d.]+)',o)[1]);G_*=10**((-14-I_)/20)
    print('LUFS',I_,'puncak',PK,' '.join(f'{s[0]}:{r(m,s[1],s[1]+s[2]):.0f}' for s in SH))

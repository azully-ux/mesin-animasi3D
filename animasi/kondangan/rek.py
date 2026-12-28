# nama: (berkas, mulai, lama, keras)
_k='../../kebelet/sfx/cari/';_h='../../herlambang/sfx/cari/';_r='../../remote2/sfx/'
REK=dict(perut=('cari/ngorok_618147.mp3',.25,1.5,.80),ayamkaget=('cari/ayam_727396.mp3',0,1.1,.34),ayam=(_k+'ayam_607245.mp3',.7,None,.34),ayamjerit=('cari/ayam_727396.mp3',0,None,.62),boing=('cari/boing_540790.mp3',0,None,.26),endus=('cari/nangis_467203.mp3',.35,.7,.30),
 wus=(_k+'wus_169867.mp3',.55,.75,.24),jreng=(_h+'gebrak_364835.mp3',0,None,.34),gebrak=(_h+'gebrak_364835.mp3',0,None,.34),kunyah=(_r+'kunyah_452865.mp3',0,.55,.22),piring=('cari/gelas_51117.mp3',1.1,.55,.36),sendawa=('cari/sendawa_12730.mp3',0,None,.80),toleh=(_k+'wus_169867.mp3',.55,.5,.30),
 dengung=('cari/feedback_489566.mp3',.1,.9,.15),nangis=('cari/nangis_278858.mp3',2.8,1.9,.20),ingus=('cari/nangis_157163.mp3',3.1,.8,.30),tepuk=('cari/tepuk_32260.mp3',.2,1.6,.26),kamera=('cari/kamera_232130.mp3',.6,1.0,.42),kaset=(_k+'../../sfx/x',0,1,.4),pop=(_r+'pop_319107.mp3',.80,.25,.40),
 jerit=('cari/panik_343490.mp3',.15,2.4,.30),jeritlucu=('cari/panik_343490.mp3',4.5,2.6,.24),gemuruh=('cari/lari_612143.mp3',1.6,3.0,.55),kelontang=('cari/gelas_51117.mp3',.9,1.7,.26),peluitnaik=('cari/peluit_517633.mp3',0,1.9,.14),klik=(_k+'sendok_847653.mp3',0,.12,.16),mesin=('cari/motor_683250.mp3',.2,1.1,.42),
 ngegas=('cari/gas_408624.mp3',1.2,1.75,.62),ngegas2=('cari/gas_408624.mp3',2.7,1.2,.55),decit=('cari/decit_71740.mp3',2.2,.95,.34),gubrak=('cari/tabrak_13816.mp3',.15,None,.80),gubrak2=('cari/logam_498434.mp3',0,None,.55),peluitjatuh=('cari/peluit_497093.mp3',0,None,.26),plung=('cari/plung_442773.mp3',0,1.7,.75),plung2=('cari/plung_469608.mp3',0,None,.60),blup=('cari/air_456806.mp3',4.,2.6,.24),sorak=('cari/tepuk_182571.mp3',.3,5.,.22))
def audio():
    n=int(TOT*SR);R=np.random.default_rng(1);V=np.zeros((n+SR*6,2));X=V.copy();LG=V.copy();tt=lambda d:np.arange(int(d*SR))/SR;C={};tm=np.arange(n)/SR
    def add(m,t,w,g=1,p=0):
        i=int(t*SR);w=w[-i:] if i<0 else w;i=max(0,i);w=w[:len(m)-i];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    ujung=lambda s0:next((s[1]+s[2] for s in SH if s[1]-1e-6<=s0<s[1]+s[2]),TOT)
    for nm,s,g in EV:
        if nm=='langkahlucu':   # lari kartun: ketukan cepat
            for i in range(9):q=tt(.09);add(X,s+i*.075,np.sin(6.283*(330+60*(i%2))*q)*np.exp(-45*q)*np.minimum(1,q*900),.20,.3*(-1)**i)
            continue
        if nm=='kaset':   # musik dimatikan mendadak: nada turun
            q=tt(.42);f=520*np.exp(-5.5*q)+45;w=np.sign(np.sin(6.283*np.cumsum(f)/SR));add(X,s,filt(w,60,1900)*(1-q/.42)**.6,.20);continue
        f,a,d,v=REK[nm]
        if nm not in C:C[nm]=ambil(f,a,d)
        w=C[nm]
        if nm in('gemuruh','ngegas','ngegas2','decit','tepuk','nangis','jeritlucu','sorak','mesin'):b=ujung(s+1e-3)+.10-s;w=w[:int(b*SR)].copy();q=min(len(w),int(.12*SR));w[-q:]*=np.linspace(1,0,q)
        add(X,s,w,v*g,{'ayam':.3,'pop':0}.get(nm,0))
    for k,s in KL:
        if k in BISU:continue
        x=filt(klip(k),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());y=np.tanh(x*(.16/r)**.92*1.3)/1.3;add(V,s-.05,y)
    # --- lagu kondangan: mulai menit 2:00, bas dinaikin, menggelegar; dari luar kedengeran bas-nya doang ---
    L=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','120','-t',str(TOT+3),'-i',HERE+'sfx/lagu_nikah.mp3','-af','highpass=f=32,bass=g=9:f=95:w=0.7,equalizer=f=55:t=q:w=1:g=4,equalizer=f=350:t=q:w=1:g=-2','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)[:n]
    L=np.pad(L,((0,n-len(L)),(0,0)));L/=np.sqrt((L**2).mean());lo=np.stack([filt(L[:,c],30,140) for c in(0,1)],1);L=L-lo+np.tanh(lo*1.5)*1.0
    q=tt(.55);ir=R.normal(size=(len(q),2))*np.exp(-9*q)[:,None]*(q>.018)[:,None];ir/=np.sqrt((ir**2).sum(0));gm=lambda x,d=ir:np.stack([np.fft.irfft(np.fft.rfft(x[:,c],2**23)*np.fft.rfft(d[:,c],2**23))[:len(x)] for c in(0,1)],1)
    L=L+.32*gm(L);L/=np.sqrt((L**2).mean());JH=np.stack([filt(L[:,c],30,190) for c in(0,1)],1)*1.25;TG=np.stack([filt(L[:,c],30,1100) for c in(0,1)],1)*1.05   # jauh, tengah, dekat
    PT=[(0,0,.16),(MSK-.1,0,.22),(MSK+1.4,.9,.36),(RAME-.05,1.2,.50),(RAME+.08,2,.92),(RAME+1.7,2,.92),(RAME+3.0,2,.34),(SMB-.2,2,.34),(SMB+.3,1.2,.16),(S0['F1']-.1,1.2,.18),(S0['F1']+.15,2,.42),(MATI,2,.42),(MATI+.07,1,0),(KBR-.01,2,0),(KBR+.02,2,.90),(LARI-.05,2,.90),(LARI+.1,1.75,.74),(S0['I1']-.05,1.6,.66),(S0['I1']+.1,2,.62),(NGG-.05,2,.60),(NGG+.1,1.4,.46),(S0['J3'],1.2,.42),(S0['J4']+.8,1.1,.36),(S0['J5'],.6,.30),(AKH-.05,.6,.30),(AKH+.05,2,.62),(TOT-.5,2,.62),(TOT-.02,2,0)]
    T_=[p[0] for p in PT];dk=np.interp(tm,T_,[p[1] for p in PT]);g=np.interp(tm,T_,[p[2] for p in PT]);LG[:n]=(JH*np.clip(1-dk,0,1)[:,None]+TG*(1-abs(np.clip(dk,0,2)-1))[:,None].clip(0)+L*np.clip(dk-1,0,1)[:,None])*(g*.24)[:,None]
    def rek(f,a,lo,hi):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i','/home/user/animasi/tidur/ambience/'+f+'.ogg','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);k=SR
        while len(x)<n+SR:y=x.copy();w=np.linspace(0,1,k)[:,None];x=np.concatenate([x[:-k],x[-k:]*np.sqrt(1-w)+y[:k]*np.sqrt(w),y[k:]])
        x=np.stack([filt(x[:n,c],lo,hi) for c in(0,1)],1);return x/np.sqrt((x**2).mean())
    AMB=lambda f:np.interp(tm,*zip(*f))[:,None]
    A_=rek('birds',14,180,6500)*AMB([(0,.012),(MSK+1,.010),(RAME,.0),(LARI,.0),(LARI+.1,.006),(TOT,.008)])+rek('coffee-shop',7,140,4200)*AMB([(0,0),(MSK,0),(RAME,.030),(SMB,.030),(SMB+.5,.012),(MATI-.05,.014),(MATI+.1,.002),(KBR,.002),(KBR+.1,.02),(LARI+.2,.0),(TOT,0)])
    m_=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',HERE+'sfx/cari/panik_316640.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float);m_=filt(np.tile(m_,1+n//len(m_))[:n],150,7000);m_/=np.sqrt((m_**2).mean());A_+=m_[:,None]*AMB([(0,0),(KBR+.3,0),(KBR+.7,.050),(S0['I1']-.1,.050),(S0['I1']+.1,.018),(NGG,.016),(S0['J3'],.010),(S0['J5'],.004),(AKH,.004),(AKH+.2,.018),(TOT,.018)])
    q=tt(.30);ir2=R.normal(size=(len(q),2))*np.exp(-18*q)[:,None];ir2/=np.sqrt((ir2**2).sum(0));Z=X[:n]+.16*gm(X[:n],ir2)
    dk=np.ones(n);r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9)
    for k,s in KL:
        i,j=max(0,int((s-.1)*SR)),int((s+D(k)+.1)*SR)
        if k not in BISU:l=r(LG,s,min(TOT,s+D(k)));dk[i:j]=np.minimum(dk[i:j],10**(min(0,r(V,s,s+D(k))-l-(9 if s>KBR else 13))/20) if l>-70 else 1)
        else:dk[i:j]=np.minimum(dk[i:j],.72)
    for nm,s,g in EV:   # lagu minggir sebentar biar bunyi lucunya kedengeran
        if nm in('sendawa','perut','gubrak','plung','ayamjerit'):i,j=int((s-.08)*SR),int((s+{'gubrak':.8}.get(nm,.95))*SR);dk[max(0,i):j]*=.35
    w=np.hanning(int(.14*SR));w/=w.sum();dk=FC(np.pad(dk,len(w)//2,'edge'),w)[len(w)//2:][:n];mix=V[:n]+Z+LG[:n]*dk[:,None]+A_
    sf.write(FR+'/mentah.wav',np.clip(mix*.3,-1,1),SR);import re as _re   # samakan ke -14 LUFS
    G_=1.
    for _ in range(3):
        m=np.tanh(mix*G_/.80)*.80;sf.write(FR+'/mix.wav',m,SR);o=subprocess.run(['ffmpeg','-hide_banner','-i',FR+'/mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[1];I_=float(_re.search(r'I:\s+(-?[\d.]+)',o)[1]);PK=float(_re.search(r'Peak:\s+(-?[\d.]+)',o)[1]);G_*=10**((-14-I_)/20)
    print('LUFS',I_,'puncak',PK,'per adegan',[(s[0],round(r(m,s[1],s[1]+s[2]))) for s in SH])

"""Campuran suara: musik kiriman (chat pertama jatuh di 2:02,04), suara tokoh, efek asli CC0, suasana"""
def audio():
    n=int(TOT*SR);R=np.random.default_rng(1);tt=lambda d:np.arange(int(d*SR))/SR;V=np.zeros((n+SR*6,2));X=V.copy();Kn=V.copy();C={};tm=np.arange(n)/SR
    def add(m,t,w,g=1,p=0):
        i=int(t*SR)
        if i<0:w=w[-i:];i=0
        w=w[:max(0,len(m)-i)];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    ujung=lambda s0:next(s[1]+s[2] for s in SH if s[1]-1e-6<=s0<s[1]+s[2]+1e-6)
    for nm,s,g in EV:
        if nm in REK:
            f,a,d,v,*o=REK[nm];o=o[0] if o else {}
            if nm not in C:C[nm]=ambil(f,a,d,o.get('lo',60),o.get('hi',14000))
            w=C[nm]
            if o.get('potong'):w=w[:int((ujung(s+1e-3)-s+o.get('ekor',.1))*SR)].copy();q=min(len(w),int(.25*SR));w[-q:]*=np.linspace(1,0,q)
            if o.get('masuk'):q=min(len(w),int(o['masuk']*SR));w=w.copy();w[:q]*=np.linspace(0,1,q)
            add(X if not o.get('gema') else Kn,s,w,v*g,o.get('p',0))
        if nm=='bedug':   # bedug dari jauh
            for q0,g_ in((0,1),(.95,.9),(1.75,.85),(2.4,.75),(2.9,.65),(3.28,.55),(3.56,.45)):q=tt(1.1);w=np.sin(6.283*(64*q+7*np.exp(-22*q)*-.3))*np.exp(-4.2*q)+.35*np.sin(6.283*101*q)*np.exp(-8*q)+filt(R.normal(size=len(q)),90,700)*np.exp(-38*q)*.5;add(Kn,s+q0,w*np.minimum(1,q*400),.085*g_,-.25)
        if nm=='lampu':   # tik neon lalu dengung halus
            for q0 in(0,.09,.24):q=tt(.05);add(X,s+q0,filt(R.normal(size=len(q)),1800,9000)*np.exp(-120*q),.05,.2)
            q=tt(max(.3,ujung(s+1e-3)-s-.3));add(X,s+.3,(np.sin(6.283*100*q)+.5*np.sin(6.283*200*q)+.3*np.sin(6.283*300*q))*np.minimum(1,q*6)*np.minimum(1,(q[-1]-q)*6),.007,.2)
        if nm=='tendang':q=tt(.35);add(X,s,np.sin(6.283*(92*q-60*q*q))*np.exp(-17*q)*np.minimum(1,q*500),.20*g)
    ting={'D4':.0,'U4':.06,'T5':-.06}
    for k,s in KL:
        if k in BISU:continue
        x=filt(klip(k),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());y=np.tanh(x*(.16/r)**.92*1.3)/1.3
        if k in ting:y=filt(y,170,7500);add(Kn,s-.05,y,.55);add(V,s-.05,y,.80,ting[k])   # suara masa kecil, seperti kenangan
        elif k in('T3','U2'):add(V,s-.05,y,.55,.25 if k=='T3' else -.25)
        else:add(V,s-.05,y)
        if k in('R1','E1','R3','D2'):add(Kn,s-.05,filt(y,250,6000),.28)
    # musik
    m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',HERE+'sfx/lagu.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);LG=np.zeros((n,2));i=int(LAGU*SR)
    if i>=0:y=m[i:i+n]
    else:y=np.concatenate([np.zeros((-i,2)),m])[:n]
    LG[:len(y)]=y;i=int((S0['H2']+1.6)*SR);y=m[int(.0*SR):][:n-i].copy();k=int(1.2*SR);y[:k]*=np.linspace(0,1,k)[:,None];LG[i:i+len(y)]+=y*1.35   # piano pembuka kembali di adegan penutup
    LG/=np.sqrt((m[60*SR:120*SR]**2).mean())/.105
    K_=lambda *p:np.interp(tm,[q[0] for q in p],[q[1] for q in p])
    LG*=K_((0,0),(1.0,.9),(S0['B1'],1.),(S0['D1'],1.),(S0['D1']+1.6,.62),(S0['D3'],.70),(S0['D4'],1.0),(S0['D4']+1.9,.95),(S0['E0']+.1,.10),(S0['E0']+1.2,.10),(S0['E1'],.75),(S0['F1'],1.),(S0['F3'],.70),(S0['G1'],.95),(TOT-1.3,1),(TOT-.05,0))[:,None]
    def rek(f,a,lo,hi):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i',f if f[0]=='/' else '/home/user/animasi/tidur/ambience/'+f+'.ogg','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);k=SR
        while len(x)<n+SR:y=x.copy();w=np.linspace(0,1,k)[:,None];x=np.concatenate([x[:-k],x[-k:]*np.sqrt(1-w)+y[:k]*np.sqrt(w),y[k:]])
        x=np.stack([filt(x[:n,c],lo,hi) for c in(0,1)],1);return x/np.sqrt((x**2).mean())
    def lajur(d):
        g=np.zeros(n)
        for s in SH:g[int(s[1]*SR):int((s[1]+s[2])*SR)]=d.get(s[0],0)
        w=np.hanning(int(.5*SR));w/=w.sum();return FC(np.pad(g,len(w)//2,'edge'),w)[len(w)//2:][:n][:,None]
    sore={k:.0075 for k in('A1','B1','B2','B3','C1','C1b','C2','C3','C4','C5','C6','C7','C8')};mgr={k:.0085 for k in('D1','D2','D3','D4','E3')}
    A_=rek('birds',14,180,7000)*lajur({**sore,'A1':.006,'G1':.006,'G2':.005,'G3':.005,'G4':.005,'H1':.002,'H2':.004,'I1':.004})+rek('summer-night',5,180,7000)*lajur({**mgr,'F1':.013,'F2':.013,'F3':.011,'A1':.004,'I1':.005})+rek('wind',8,60,900)*lajur({'A1':.006,'E0':.013,'E1':.006,'E2':.006,'F3':.004,'G1':.009,'G2':.007,'G3':.008,'G4':.005})
    if 'main_' in RAMAI:A_+=rek(HERE+'sfx/cari/'+RAMAI,RAMAI_A,200,6500)*lajur({'B3':.008,'C1':.010,'C1b':.013,'C2':.010,'C3':.008,'C4':.008,'I1':.0})+rek(HERE+'sfx/cari/'+RAMAI,RAMAI_A+4,250,5000)*(K_((S0['I1']+.8,0),(S0['I1']+2.6,.009),(TOT-1.2,.009),(TOT-.1,0)))[:,None]
    A_*=np.interp(tm,[0,.5,TOT-.6,TOT-.02],[0,1,1,0])[:,None]
    q=tt(1.6);ir=R.normal(size=(len(q),2))*np.exp(-4.2*q)[:,None]
    for c in(0,1):ir[:,c]=filt(ir[:,c],200,5000)
    ir/=np.sqrt((ir**2).sum(0));k_=len(q)-(len(q)-1)//2;gema=lambda x,I_:np.concatenate([np.stack([FC(np.concatenate([np.zeros(len(I_)),x[:,c]]),I_[:,c]) for c in(0,1)],1)[len(I_)-(len(I_)-1)//2:],np.zeros((len(I_)-(len(I_)-1)//2,2))])[:len(x)]
    p=int(.28*SR);pd=ir[:p]*np.linspace(1,0,p)[:,None]*np.exp(-9*q[:p])[:,None];pd/=np.sqrt((pd**2).sum(0));Z=X+.14*gema(X,pd)+Kn*.35+.75*gema(Kn,ir);V[:]=V+.05*gema(V,pd)
    r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9);dk=np.ones(n);sx=np.ones(len(Z))
    for k,s in KL:
        i,j=max(0,int((s-.15)*SR)),int((s+D(k)+.15)*SR);sx[i:j]=.6;tg_=8 if k in ting else 11.5
        if k in BISU:dk[i:j]=.55 if k not in ting else .8
        else:m_=r(LG,s,min(TOT-.01,s+D(k)));dk[i:j]=np.minimum(dk[i:j],10**(min(0,r(V,s,s+D(k))-m_-tg_)/20) if m_>-70 else 1)
    w=np.hanning(int(.40*SR));w/=w.sum();sm=lambda q:FC(np.pad(q,len(w)//2,'edge'),w)[len(w)//2:][:len(q)]
    mix=V[:n]+(Z*sm(sx)[:,None])[:n]+LG*sm(dk)[:,None]+A_;sf.write(FR+'/mentah.wav',np.clip(mix/max(1,abs(mix).max()),-1,1),SR,subtype='FLOAT')
    # volume -14 LUFS, puncak < -1.5
    def ukur(p):o=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[-1];return float(re.search(r'I:\s+(-?[\d.]+)',o).group(1)),float(re.search(r'Peak:\s+(-?[\d.]+)',o).group(1))
    g=1.
    for _ in range(3):
        y=mix*g;ab=np.abs(y).max(1);lm=.80;env=np.minimum(1,lm/np.maximum(ab,1e-9));kk=int(.006*SR);from scipy.ndimage import minimum_filter1d,uniform_filter1d;env=uniform_filter1d(minimum_filter1d(env,2*kk+1),kk);y=y*env[:,None];sf.write(FR+'/mix.wav',np.clip(y,-.82,.82),SR);L_,P_=ukur(FR+'/mix.wav')
        if abs(L_+14)<.3:break
        g*=10**((-14-L_)/20)
    print('LUFS',L_,'puncak',P_);print('per adegan dB',[(s[0],round(r(y,s[1],s[1]+s[2]))) for s in SH])
RAMAI='';RAMAI_A=0;REK={}
exec(open(HERE+'rek.py').read()) if os.path.exists(HERE+'rek.py') else None

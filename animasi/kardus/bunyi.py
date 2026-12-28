"""Campuran suara: musik buatan sendiri (sfx/musik.py, beat di TB), suara tokoh, efek asli CC0, suasana; full/part1/part2 dinormalkan sendiri-sendiri"""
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
    ting={}
    for k,s in KL:
        if k in BISU:continue
        x=filt(klip(k),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());y=np.tanh(x*(.16/r)**.92*1.3)/1.3
        if k in ting:y=filt(y,170,7500);add(Kn,s-.05,y,.55);add(V,s-.05,y,.80,ting[k])   # suara masa kecil, seperti kenangan
        else:add(V,s-.05,y)
    # musik: satu tarikan tanpa putus, tenang di awal lalu naik halus (dB) dari K1 sampai beat di TB
    K_=lambda *p:np.interp(tm,[q[0] for q in p],[q[1] for q in p])[:,None]
    m=sf.read(HERE+'sfx/musik.wav')[0][:n];LG=np.pad(m,((0,n-len(m)),(0,0)));LG=LG*.125/np.sqrt((LG[int(TB*SR):int((TB+9)*SR)]**2).mean())
    dB_=lambda *p:10**(np.interp(tm,[q[0] for q in p],[q[1] for q in p])/20)[:,None];T_=S0
    LG=LG*dB_((0,10),(T_['C1'],10),(T_['D3'],10),(T_['E1'],11),(T_['F1'],12),(TP2,8),(TP2+1,6),(T_['I1'],8),(T_['J1'],8),(T_['K1'],8),(TB-3,4.5),(TB,0),(T_['K7'],0),(T_['K7']+3,5),(TOT,5))*K_((0,0),(.05,1),(TOT-1.2,1),(TOT-.03,0))
    def rek(f,a,lo,hi):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i',f if f[0]=='/' else '/home/user/animasi/tidur/ambience/'+f+'.ogg','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);k=SR
        while len(x)<n+SR:y=x.copy();w=np.linspace(0,1,k)[:,None];x=np.concatenate([x[:-k],x[-k:]*np.sqrt(1-w)+y[:k]*np.sqrt(w),y[k:]])
        x=np.stack([filt(x[:n,c],lo,hi) for c in(0,1)],1);return x/np.sqrt((x**2).mean())
    def lajur(d):
        g=np.zeros(n)
        for s in SH:g[int(s[1]*SR):int((s[1]+s[2])*SR)]=d.get(s[0],0)
        w=np.hanning(int(.5*SR));w/=w.sum();return FC(np.pad(g,len(w)//2,'edge'),w)[len(w)//2:][:n][:,None]
    C_=HERE+'sfx/cari/';ks=lambda v,*k:{q:v for q in k}
    A_=rek(C_+'penjara_477871.mp3',3,80,3500)*lajur({**ks(.0075,'A1','A2','C1','C2','C3','D1','D2','D3','D4','D5'),**ks(.005,'E1','E2','E3','F1','F2','F4','F5','G1','G2','H1','H2','H3','H4','I2','I4'),**ks(.007,'I3','I5')})
    A_=A_+rek(C_+'jangkrik_129678.mp3',1,250,8000)*lajur({**ks(.0022,'E1','E2','E3','F1','F4','F5','G1','I2','I4'),'F3':.005,'I1':.008})
    A_=A_+rek(C_+'burung_164213.mp3',1,300,8000)*lajur({'B1':.005,'B3':.008,'K7':.010,'K8':.007})
    A_=A_+rek(C_+'ruang_675168.mp3',.6,150,5000)*lajur({**ks(.0045,'J1','J2','J3'),'J4':.003,'J5':.0025})
    A_*=np.interp(tm,[0,.5,TOT-.6,TOT-.02],[0,1,1,0])[:,None]
    q=tt(1.6);ir=R.normal(size=(len(q),2))*np.exp(-4.2*q)[:,None]
    for c in(0,1):ir[:,c]=filt(ir[:,c],200,5000)
    ir/=np.sqrt((ir**2).sum(0));k_=len(q)-(len(q)-1)//2;gema=lambda x,I_:np.concatenate([np.stack([FC(np.concatenate([np.zeros(len(I_)),x[:,c]]),I_[:,c]) for c in(0,1)],1)[len(I_)-(len(I_)-1)//2:],np.zeros((len(I_)-(len(I_)-1)//2,2))])[:len(x)]
    p=int(.28*SR);pd=ir[:p]*np.linspace(1,0,p)[:,None]*np.exp(-9*q[:p])[:,None];pd/=np.sqrt((pd**2).sum(0));Z=X+.14*gema(X,pd)+Kn*.35+.75*gema(Kn,ir);V[:]=V+.05*gema(V,pd)
    r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9);dk=np.ones(n);sx=np.ones(len(Z))
    for k,s in KL:
        i,j=max(0,int((s-.15)*SR)),int((s+D(k)+.15)*SR);sx[i:j]=.6;tg_=8 if k in ting else 11.5
        if k in BISU:dk[i:j]=1.
        else:m_=r(LG,s,min(TOT-.01,s+D(k)));dk[i:j]=np.minimum(dk[i:j],10**(min(0,r(V,s,s+D(k))-m_-tg_)/20) if m_>-70 else 1)
    w=np.hanning(int(.40*SR));w/=w.sum();sm=lambda q:FC(np.pad(q,len(w)//2,'edge'),w)[len(w)//2:][:len(q)]
    mix0=V[:n]+(Z*sm(sx)[:,None])[:n]+LG*sm(dk)[:,None]+A_
    # volume -14 LUFS, puncak < -1.5
    def ukur(p):o=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[-1];return float(re.search(r'I:\s+(-?[\d.]+)',o).group(1)),float(re.search(r'Peak:\s+(-?[\d.]+)',o).group(1))
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    for nm,t0,t1 in(('full',0,TOT),('part1',0,TP2),('part2',TP2,TOT)):
        g=1.;mix=mix0[int(t0*SR):int(t1*SR)].copy();q=int(.03*SR);mix[:q]*=np.linspace(0,1,q)[:,None];mix[-q:]*=np.linspace(1,0,q)[:,None]
        for _ in range(4):
            y=mix*g;ab=np.abs(y).max(1);lm=.80;env=np.minimum(1,lm/np.maximum(ab,1e-9));kk=int(.006*SR);env=uniform_filter1d(minimum_filter1d(env,2*kk+1),kk);y=y*env[:,None];sf.write(FR+f'/mix_{nm}.wav',np.clip(y,-.82,.82),SR);L_,P_=ukur(FR+f'/mix_{nm}.wav')
            if abs(L_+14)<.3:break
            g*=10**((-14-L_)/20)
        print(nm,'LUFS',L_,'puncak',P_,flush=True)
    print('per adegan dB',[(s[0],round(r(mix0,s[1],s[1]+s[2]))) for s in SH])
REK={}
exec(open(HERE+'rek.py').read())

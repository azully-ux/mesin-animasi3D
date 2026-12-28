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
    ting={}
    for k,s in KL:
        if k in BISU:continue
        x=filt(klip(k),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());y=np.tanh(x*(.16/r)**.92*1.3)/1.3
        if k in ting:y=filt(y,170,7500);add(Kn,s-.05,y,.55);add(V,s-.05,y,.80,ting[k])   # suara masa kecil, seperti kenangan
        else:add(V,s-.05,y)
        if k=='P3':add(Kn,s-.05,filt(y,250,6000),.30)
        if k in('N5d','N7'):add(Kn,s-.05,filt(y,250,6000),.14)
    # musik: satu tarikan tanpa putus; ditarik mundur dari beat 3:33 (mulai sekitar 2:25), pelan & diredam di awal, penuh tepat di beat
    SY,TB_=WK['sunyi'],S0['F1'];EY=next(s for k,s in KL if k=='N6a');K_=lambda *p:np.interp(tm,[q[0] for q in p],[q[1] for q in p])[:,None]
    def muat(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
    m=muat(HERE+('sfx/piano.wav' if TL else 'sfx/lagu.mp3'));LG=m[0 if TL else int(214.158*SR)-int(TB_*SR):][:n];LG=np.pad(LG,((0,n-len(LG)),(0,0)));LG=LG*(.105 if TL else .125)/np.sqrt((LG[int(TB_*SR):int((TB_+9)*SR)]**2).mean())
    # naik halus: dari "Jadi besoknya" sampai beat, volume (dB) dan kejernihan naik sedikit demi sedikit, tanpa lompatan
    kr=1.9 if TL else 1.;naik=np.clip((tm-(SY+1.2))/(TB_-SY-1.2),0,1);hl=naik*naik*(3-2*naik);dB_=lambda *p:10**(np.interp(tm,[q[0] for q in p],[q[1] for q in p])/20)[:,None]
    RD=np.stack([filt(LG[:,c],40,1100) for c in(0,1)],1);md=np.interp(tm,(0,44,SY-1,SY+.6),(.95,.9,.6,.9))*(1-hl)*(tm<TB_);md=0 if TL else md[:,None];LG=LG*(1-md)+RD*md
    e1=dB_((0,-60),(1.2,-3.6),(44,-3.6),(SY-1.6,-2.6),(SY+.6,-14),(TOT,-14));e2=10**((-14+14*(.55*naik+.45*hl))/20)[:,None];e3=K_((0,1),(S0['G1'],1.),(S0['G1']+1.5,.80),(S0['H1'],.75),(S0['H1']+1,.62),(S0['I1'],.70),(S0['I2'],.85),(TOT-1.6,1.),(TOT-.05,0))
    LG=LG*np.where((tm<SY+1.2)[:,None],e1,e2)*np.where((tm<TB_)[:,None],kr if TL else 1,1)*e3
    def rek(f,a,lo,hi):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i',f if f[0]=='/' else '/home/user/animasi/tidur/ambience/'+f+'.ogg','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);k=SR
        while len(x)<n+SR:y=x.copy();w=np.linspace(0,1,k)[:,None];x=np.concatenate([x[:-k],x[-k:]*np.sqrt(1-w)+y[:k]*np.sqrt(w),y[k:]])
        x=np.stack([filt(x[:n,c],lo,hi) for c in(0,1)],1);return x/np.sqrt((x**2).mean())
    def lajur(d):
        g=np.zeros(n)
        for s in SH:g[int(s[1]*SR):int((s[1]+s[2])*SR)]=d.get(s[0],0)
        w=np.hanning(int(.5*SR));w/=w.sum();return FC(np.pad(g,len(w)//2,'edge'),w)[len(w)//2:][:n][:,None]
    C_=HERE+'sfx/cari/';ks=lambda v,*k:{q:v for q in k}
    A_=rek(C_+'saljuangin_117136.mp3',2,70,1800)*lajur({**ks(.012,'A1','B1'),**ks(.010,'F9','F11','G1'),'F10':.022,'G2':.004,'H1':.013,'B2':.004})
    A_=A_+rek(C_+'burung_460438.mp3',1,300,8000)*lajur({**ks(.008,'C1','D1','E1','E1b','E7a'),'F5':.008,'F3':.006,'I2':.007})
    A_=A_+rek(C_+'hujan_149241.mp3',42,150,9000)*lajur({'C3':.020,'E7b':.024,'F4':.026})
    A_=A_+rek(C_+'stasiun_619010.mp3',4,150,5000)*lajur({**ks(.011,'D1','D2','D2b','D3','E3'),'E1b':.008,'E4':.006,'E5':.005,'E7a':.006,'E7c':.006,'F1':.010,'F3':.013,'F7':.008})
    A_=A_+rek(C_+'jangkrik_45487.mp3',4,250,8000)*lajur({**ks(.007,'E5','E6'),'F2':.008,'F6':.010,'C2':.003,'B4':.003})
    A_=A_+rek(C_+'stasiun_75248.mp3',60,150,7000)*lajur({'I1':.014,'I2':.004})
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
    # selama tanjakan, peredaman di bawah suara ikut lepas perlahan (tidak mendadak naik saat narator selesai)
    a_,b_=int((SY+.6)*SR),int(TB_*SR);dk[a_:b_]=np.maximum(dk[a_:b_],1.)
    w=np.hanning(int(.40*SR));w/=w.sum();sm=lambda q:FC(np.pad(q,len(w)//2,'edge'),w)[len(w)//2:][:len(q)]
    mix=V[:n]+(Z*sm(sx)[:,None])[:n]+LG*sm(dk)[:,None]+A_;sf.write(FR+f'/mentah{TL}.wav',np.clip(mix/max(1,abs(mix).max()),-1,1),SR,subtype='FLOAT')
    # volume -14 LUFS, puncak < -1.5
    def ukur(p):o=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[-1];return float(re.search(r'I:\s+(-?[\d.]+)',o).group(1)),float(re.search(r'Peak:\s+(-?[\d.]+)',o).group(1))
    g=1.
    for _ in range(3):
        y=mix*g;ab=np.abs(y).max(1);lm=.80;env=np.minimum(1,lm/np.maximum(ab,1e-9));kk=int(.006*SR);from scipy.ndimage import minimum_filter1d,uniform_filter1d;env=uniform_filter1d(minimum_filter1d(env,2*kk+1),kk);y=y*env[:,None];sf.write(FR+f'/mix{TL}.wav',np.clip(y,-.82,.82),SR);L_,P_=ukur(FR+f'/mix{TL}.wav')
        if abs(L_+14)<.3:break
        g*=10**((-14-L_)/20)
    print('LUFS',L_,'puncak',P_);print('per adegan dB',[(s[0],round(r(y,s[1],s[1]+s[2]))) for s in SH])
RAMAI='';RAMAI_A=0;REK={}
exec(open(HERE+'rek.py').read()) if os.path.exists(HERE+'rek.py') else None

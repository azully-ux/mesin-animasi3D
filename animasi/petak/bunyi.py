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
        x=filt(klip(k),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());y=np.tanh(x*(.16/r)**.92*1.3)/1.3*(.75 if k=='A7b' else 1)
        if k in ting:y=filt(y,170,7500);add(Kn,s-.05,y,.55);add(V,s-.05,y,.80,ting[k])   # suara masa kecil, seperti kenangan
        else:add(V,s-.05,y)
        if k in('A7b','N8a','N8b','D3','B11'):add(Kn,s-.05,filt(y,250,6000),.30 if k=='A7b' else .16)
    # musik: Part 1 = lagu 1 mulai detik 3:28, berhenti mendadak di KREK. Part 2 = lagu 2 ditarik mundur dari 0:57,93 (tepat di puncak), pelan & lembut dulu lalu naik halus
    TB_=S0['K1'];T2=S0['G1'];KR=S0['E6']+WK['krek'];K_=lambda *p:np.interp(tm,[q[0] for q in p],[q[1] for q in p])[:,None];dB_=lambda *p:10**(np.interp(tm,[q[0] for q in p],[q[1] for q in p])/20)[:,None]
    def muat(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
    pas=lambda x:np.pad(x[:n],((0,max(0,n-len(x))),(0,0)));r0=lambda x,a,b_:np.sqrt((x[int(a*SR):int(b_*SR)]**2).mean())
    L1=pas(muat(HERE+'sfx/lagu1.mp3')[208*SR:]);L1=L1*.088/r0(L1,8,60)*K_((0,0),(.25,1),(KR-.02,1),(KR+.05,0),(TOT,0))*dB_((0,2.),(S0['B1']-1,1.),(S0['C1'],0),(S0['D2'],1.),(S0['E1'],0),(S0['E5'],2.),(TOT,0))
    m2=muat(HERE+'sfx/lagu2.mp3');AW=TB_-57.93;k_=int(AW*SR);L2=np.zeros((n,2));q2=m2[:n-k_];L2[k_:k_+len(q2)]=q2;L2=L2*.150/r0(L2,TB_,TB_+20);RD=np.stack([filt(L2[:,c],40,900) for c in(0,1)],1)
    na=np.clip((tm-(S0['J2']-1))/(TB_-S0['J2']+1),0,1);hl=na*na*(3-2*na);md=(.80*(1-hl)*(tm<TB_))[:,None];L2=L2*(1-md)+RD*md*1.15   # kejernihan ikut naik
    e2=np.where(tm<TB_,-15+15*(.45*na+.55*hl),0)+np.interp(tm,[TB_,TB_+12,TOT],[0,1.2,1.2]);L2=L2*(10**(e2/20))[:,None]*K_((0,0),(AW,0),(AW+4,1),(TOT-1.8,1),(TOT-.05,0));LG=L1+L2
    def rek(f,a,lo,hi):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i',f if f[0]=='/' else '/home/user/animasi/tidur/ambience/'+f+'.ogg','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);k=SR
        while len(x)<n+SR:y=x.copy();w=np.linspace(0,1,k)[:,None];x=np.concatenate([x[:-k],x[-k:]*np.sqrt(1-w)+y[:k]*np.sqrt(w),y[k:]])
        x=np.stack([filt(x[:n,c],lo,hi) for c in(0,1)],1);b=SR//2;m_=np.sqrt(np.array([(x[i:i+b]**2).mean() for i in range(0,n,b)])+1e-12);e_=np.interp(np.arange(n),np.arange(len(m_))*b+b/2,np.convolve(np.pad(m_,2,'edge'),np.ones(5)/5,'valid'));x=x/np.maximum(e_,np.median(m_)*.5)[:,None]**.85*np.median(m_)**-.15;return x/np.sqrt((x**2).mean())   # diratakan: tidak ada gemuruh mendadak
    def lajur(d):
        g=np.zeros(n)
        for s in SH:g[int(s[1]*SR):int((s[1]+s[2])*SR)]=d.get(s[0],0)
        w=np.hanning(int(.5*SR));w/=w.sum();return FC(np.pad(g,len(w)//2,'edge'),w)[len(w)//2:][:n][:,None]
    C_=HERE+'sfx/cari/';al=[s[0] for s in SH];awal=lambda v,*h:{k:v for k in al if k[0] in h}
    A_=rek(C_+'hujan_149241.mp3',42,150,9000)*lajur({**awal(.024,'A','E'),**{k:.021 for k in('G1','G2','G3')},'G4':.017,'G5':.013,'G6':.011,'G7':.011,**{k:.018 for k in('K1','K2','K3','K4')},'K5':.008})
    A_=A_+rek(C_+'hujan_149241.mp3',12,60,900)*lajur({**awal(.022,'C','D'),'X1':.020})
    A_=A_+rek(C_+'burung_460438.mp3',1,300,8000)*lajur({**{k:.008 for k in('B1','B2','B3','B4','B5','B6','I1','I2','I3','J1','J2','J3','J4')},**awal(.009,'H'),**{k:.006 for k in('K6','K7','K8')},'K9':.011})
    A_=A_+rek(C_+'jangkrik_45487.mp3',4,250,8000)*lajur({'I4':.010})
    A_=A_+rek(C_+'angin_176252.mp3',5,120,3500)*lajur({'J4':.006,'J5':.026,'J1':.005,'K9':.010,'I3':.006})
    A_*=np.interp(tm,[0,.5,TOT-.6,TOT-.02],[0,1,1,0])[:,None]
    q=tt(1.6);ir=R.normal(size=(len(q),2))*np.exp(-4.2*q)[:,None]
    for c in(0,1):ir[:,c]=filt(ir[:,c],200,5000)
    ir/=np.sqrt((ir**2).sum(0));k_=len(q)-(len(q)-1)//2;gema=lambda x,I_:np.concatenate([np.stack([FC(np.concatenate([np.zeros(len(I_)),x[:,c]]),I_[:,c]) for c in(0,1)],1)[len(I_)-(len(I_)-1)//2:],np.zeros((len(I_)-(len(I_)-1)//2,2))])[:len(x)]
    p=int(.28*SR);pd=ir[:p]*np.linspace(1,0,p)[:,None]*np.exp(-9*q[:p])[:,None];pd/=np.sqrt((pd**2).sum(0));Z=X+.14*gema(X,pd)+Kn*.35+.75*gema(Kn,ir);V[:]=V+.05*gema(V,pd)
    r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9);dk=np.ones(n);sx=np.ones(len(Z))
    for k,s in KL:
        i,j=max(0,int((s-.15)*SR)),int((s+D(k)+.15)*SR);sx[i:j]=.6;tg_=10.5 if s<TB_ else 4.5 if k in('N8a','N8b') else 6
        if k in BISU:dk[i:j]=.55 if k not in ting else .8
        else:m_=r(LG,s,min(TOT-.01,s+D(k)));dk[i:j]=np.minimum(dk[i:j],10**(min(0,r(V,s,s+D(k))-m_-tg_)/20) if m_>-70 else 1)
    # selama tanjakan, peredaman di bawah suara ikut lepas perlahan (tidak mendadak naik saat narator selesai)
    a_,b_=int(S0['J3']*SR),int(TB_*SR);dk[a_:b_]=np.maximum(dk[a_:b_],.66)
    w=np.hanning(int(.40*SR));w/=w.sum();sm=lambda q:FC(np.pad(q,len(w)//2,'edge'),w)[len(w)//2:][:len(q)]
    if os.environ.get('LAPOR'):
        M_=LG*sm(dk)[:,None];q_=lambda x,a,b_:round(float(20*np.log10(np.sqrt((x[int(a*SR):int(b_*SR)]**2).mean())+1e-7)))
        print('musik/3dtk',[(int(a),q_(M_,a,a+3)) for a in range(0,int(TOT)-3,3)]);print('alam',[(s[0],q_(A_,s[1],s[1]+s[2])) for s in SH]);print('suara-musik',[(k,q_(V,s,s+D(k))-q_(M_,s,s+D(k))) for k,s in KL])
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

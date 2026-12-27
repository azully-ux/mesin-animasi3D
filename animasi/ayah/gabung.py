"""Tangan Ayah. python3 gabung.py FOLDER_FRAME suara.json keluaran.mp4 — bayi muncul tepat di detik 98.80 lagu"""
_p=open('/home/user/animasi/parkir/gabung.py').read()
exec(compile(_p.split("# --- susunan cerita")[0].replace("q=(n-b)%(2*(b-m)-2)","q=(n-b)%max(1,2*(b-m)-2)"),'atas','exec'))
HERE='/home/user/animasi/ayah';BT=.53444;DROP=98.80;XF={}   # XF: indeks adegan -> lama larut dari adegan sebelumnya
WP=[];larut=lambda d:XF.__setitem__(len(SH),d)
ev('pagi',0);x=omong('N1a',.90,'Dulu,:2.4 / aku:1.4 malu:2.4* sama:1.4 / tangan:2 ayahku.:3*');adegan('A0b',x+.35,lin(0,104),1.0,1.0,.5,.5)
ev('pagi',0);x=omong('N1b',.30,'Teman-teman:3 bilang,:2.4 / tangannya:2.6 serem.:2.6*');adegan('A1',x+.45,pp(0,30,44),1.0,1.10,.30,.52)
ev('pagi',0);ev('kain',.55);adegan('A1b',1.50,lin(0,36),1.0,1.02,.5,.5)
ev('pagi',0);x=omong('K1',.40,'“Yah...:2.4^ / jemputnya:2.6^ jangan:2^ / di:1^ depan:2^ sekolah.”:2.8^');adegan('A2',x+.65,pp(0,30,40),1.0,1.14,.80,.52)
larut(.45);ev('jalan',0);x=omong('N2a',.60,'Sejak:2 itu,:2 / Ayah:2 selalu:2 nunggu:2 / di:1 seberang:2.6* jalan.:2.4*');q=x*.52;adegan('A3',q,lp(0,40),1.0,1.05,.55,.45)
WP.append(t);ev('lewat',-.30);ev('hujan',0);adegan('A4',max(2.2,x-q+.45),lp(0,40),1.05,1.10,.55,.45)
WP.append(t);ev('lewat',-.30);ev('jalan',0);adegan('A5',1.35,lp(0,40),1.10,1.14,.55,.45)
ev('jalan',0);x=omong('N2b',.20,'Tangannya:2.6 selalu:2 / di:1 dalam:2 saku.:2.6*');adegan('A5b',max(2.45,x+.45),lin(0,56),1.0,1.03,.5,.5)
larut(.50);ev('sunyi',0);ev('kertas',.35);x=omong('N3a',.70,'Sampai:2.4 aku:1.6 / nemu:2* ini.:2.4*');adegan('A7',6.4,lin(0,154),1.0,1.02,.5,.45)
ev('sunyi',0);x=omong('N3b',.50,'Bayi:2.4 itu...:2.8 / aku.:2.4*');adegan('A6',x+.95,pp(0,38,52),1.0,1.16,.38,.50)
ev('api',0);ev('gemuruh',0);adegan('B0',1.70,lin(0,41),1.0,1.04,.5,.5)
ev('api',0);ev('tangis',.30);ev('batuk',.25);adegan('B1',1.50,lin(0,36),1.0,1.03,.5,.5)
ev('api',0);ev('tangis2',0);ev('dobrak',.215);adegan('B2',1.20,lin(0,30),1.0,1.05,.5,.5)
ev('hening',0);adegan('X',BT,lin(0,1),1,1,.5,.5);TD=t
B4=4*BT
ev('api2',0);adegan('C0',B4,lin(0,53),1.0,1.0,.5,.5)
adegan('C1',B4,lin(0,53),1.0,1.03,.5,.5)
ev('balok',2*BT);adegan('C2',B4,lin(0,53),1.0,1.0,.5,.5)
adegan('C3',B4,lin(0,53),1.0,1.03,.5,.5)
adegan('C4',B4+.35,lin(0,53),1.06,1.13,.45,.22)
larut(.75);ev('wisuda',0);adegan('D0',B4+.35,lin(0,53),1.0,1.03,.5,.42)
adegan('D1',B4,lin(0,53),1.0,1.03,.5,.42)
adegan('D2',5*BT,lin(0,64),1.0,1.02,.5,.45)
adegan('D2b',B4,lin(0,53),1.0,1.05,.5,.4)
larut(.45);x=omong('N5',.85,'“Yah...:2.6 / sekarang:2.6 berdirinya:2.8 / di:1 depan,:2.6* ya.”:2*');adegan('D3',x+2.6,lp(0,50),1.0,1.14,.5,.5)
_c=_p.split("TOT=t;S0=")[1].split("def audio():")[0];exec(compile("TOT=t;S0="+_c,'cues','exec'))
def FF(a,w):n=2**math.ceil(math.log2(len(a)+len(w)));return np.fft.irfft(np.fft.rfft(a,n)*np.fft.rfft(w,n),n)[:len(a)+len(w)]
def FC(a,w):o=(len(w)-1)//2;return FF(a,w)[o:o+len(a)]
def audio():
    n=int(TOT*SR);R=np.random.default_rng(1);V=np.zeros((n+SR*4,2));X=V.copy();Z=V.copy();tt=lambda d:np.arange(int(d*SR))/SR;tm=np.arange(n)/SR
    def add(m,t,w,g=1,p=0):i=max(0,int(t*SR));w=w[:len(m)-i];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    def filt(w,lo,hi):N_=2**math.ceil(math.log2(max(8,len(w))));F=np.fft.rfft(w,N_);f=np.fft.rfftfreq(N_,1/SR);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),N_)[:len(w)]
    def noise(d,lo,hi,dec=0):w=filt(R.normal(size=len(tt(d))),lo,hi);return w/abs(w).max()*np.exp(-dec*tt(d))
    def sweep(a,b,k,d,dec):q=tt(d);return np.sin(6.283*np.cumsum(b+(a-b)*np.exp(-k*q))/SR)*np.exp(-dec*q)*np.minimum(1,q*900)
    pend=lambda w,a,b:w*np.minimum(1,np.arange(len(w))/SR/a)*np.minimum(1,(len(w)-np.arange(len(w)))/SR/b)
    def panjang(lo,hi,seed):q=np.random.default_rng(seed);return np.stack([(lambda w:w/np.sqrt((w**2).mean()))(filt(q.normal(size=n),lo,hi)) for _ in(0,1)],1)
    def kurva(d,l=.35):
        y=np.zeros(n)
        for s in SH:y[int(s[1]*SR):int((s[1]+s[2])*SR)]=d.get(s[0],0)
        w=np.hanning(int(l*SR));return FC(np.pad(y,SR,'edge'),w/w.sum())[SR:SR+n]
    X[:n]+=panjang(250,2200,2)*kurva({'A0b':.010,'A1':.012,'A1b':.010,'A5b':.010,'D2b':.008,'A2':.010,'A3':.014,'A5':.012,'D0':.016,'D1':.014,'D2':.010,'D3':.006})[:,None]   # udara luar
    X[:n]+=panjang(900,9000,3)*kurva({'A4':.055})[:,None];X[:n]+=panjang(120,700,4)*kurva({'A4':.03,'A6':.006,'A7':.006})[:,None]
    ap=kurva({'B0':.075,'B1':.085,'B2':.075,'X':.010,'C0':.045,'C1':.05,'C2':.06,'C3':.04,'C4':.02},.05);gl=1+.35*filt(np.random.default_rng(5).normal(size=n),.5,6)*40;X[:n]+=panjang(45,420,6)*(ap*np.clip(gl,.5,1.6))[:,None];X[:n]+=panjang(1200,6500,7)*(ap*.16)[:,None]
    for s in SH:
        g={'B0':.16,'B1':.24,'B2':.22,'C0':.10,'C1':.12,'C2':.14,'C3':.08}.get(s[0])
        if g:
            for _ in range(int(s[2]*24)):add(X,s[1]+R.uniform(0,s[2]),noise(R.uniform(.01,.035),900,9000,130),g*R.uniform(.3,1),R.uniform(-.8,.8))
    DS=lambda t:next(s[1]+s[2] for s in SH if s[1]-1e-6<=t<s[1]+s[2])-t
    def tangis(t,d,g,hi):   # tangis bayi: nada sengau yang naik-turun
        k=0;o=0
        while o<d-.15:
            L=min(d-o,R.uniform(.55,.75));q=tt(L);u=q/L;f=(430+30*(k%3))*(1+.22*np.sin(np.pi*u**.7)-.10*u)*(1+.018*np.sin(6.283*7.5*q));ph=6.283*np.cumsum(f)/SR;w=sum(np.sin(h*ph)*a for h,a in((1,.5),(2,1),(3,.8),(4,.45),(5,.3),(6,.15)))*(1+.15*filt(R.normal(size=len(q)),20,90)*4)+.10*filt(R.normal(size=len(q)),1500,5000);w=filt(w,300,hi)*np.sin(np.pi*np.minimum(1,u*1.02))**.45;add(Z,t+o,w/abs(w).max(),g,.1);o+=L+.13;k+=1
    def burung(t,p):[add(X,t+.10*j,sweep(3300+R.uniform(-300,500),4400,28,.08,28),.028,p) for j in range(R.integers(2,5))]
    for nm,t in EV:
        d=DS(t)
        if nm in('pagi','jalan','wisuda'):[burung(t+.2+1.1*i+R.uniform(0,.5),R.uniform(-.8,.8)) for i in range(int(d/1.1))]
        if nm=='wisuda':   # tepuk tangan jauh
            z_=TOT-t-3;e=lambda o:min(1,o/.6)*max(.0,1-o/z_)
            for _ in range(int(z_*42)):o=R.uniform(0,z_);add(X,t+o,noise(.03,900,4200,110),.040*e(o),R.uniform(-.9,.9))
        if nm=='kertas':[add(X,t+o,pend(noise(.16,1800,9000,5),.03,.08),.10,-.2) for o in(0,.22,.62)]
        if nm=='kain':add(X,t,pend(noise(.55,500,4200),.2,.3),.05)
        if nm=='lewat':q=tt(1.1);w=filt(R.normal(size=len(q)),60,1100)*np.exp(-((q-.42)/.17)**2);add(X,t-.08,w/abs(w).max(),.26)
        if nm=='gemuruh':q=tt(1.6);add(X,t,sweep(80,34,4,1.6,2.2),.55)
        if nm=='hening':   # rekaman bayi asli (freesound 211527, CC0): jauh di balik pintu -> pintu jebol -> jernih sampai layar hitam
            BY,_s=sf.read(HERE+'/bayi_asli.wav');BY=np.interp(np.arange(0,len(BY)/_s,1/SR),np.arange(len(BY))/_s,BY)
            for mulai,a,b,g,hi in((-4.05,.05,1.05,.075,1500),(-2.95,1.10,1.95,.090,1700),(-2.02,2.02,3.10,.110,2000),(-.93,1.10,1.78,.140,9000),(-.40,2.05,2.93,.105,9000)):
                w=filt(BY[int(a*SR):int(b*SR)],280,hi);q=w[abs(w)>.05*abs(w).max()];w=pend(w/np.sqrt((q**2).mean()),.025,.07);add(Z,t+mulai,w,g*.70,.05)
        if nm=='batuk':[add(X,t+o,pend(noise(.15,250,2300,14),.006,.05),.20) for o in(0,.24,.80)]
        if nm=='dobrak':add(X,t,sweep(130,38,10,.9,4),.85);add(X,t,noise(.28,250,6000,13),.6);[add(X,t+.03+R.uniform(0,.5),noise(.05,700,5000,60),.15,R.uniform(-.7,.7)) for _ in range(14)]
        if nm=='api2':add(X,t,sweep(70,36,5,1.5,2.4),.70)
        if nm=='balok':add(X,t,sweep(115,36,9,1.2,3.2),1.0);add(X,t,noise(.32,120,2600,11),.6);[add(X,t+.02+R.uniform(0,.6),noise(.03,2000,9000,110),.12,R.uniform(-.8,.8)) for _ in range(20)];q=tt(.42);w=filt(R.normal(size=len(q)),300,2200)*np.sin(np.pi*q/.42)**2;add(X,t-.40,w/abs(w).max(),.30)
        if nm=='sunyi':pass
    bs=next(s[1] for s in SH if s[0]=='A6');k=0;o=bs+.4   # detak jantung dari wajah sampai pintu didobrak
    while o<TD-BT:
        u=(o-bs)/(TD-bs);g=.10+.30*u;[add(X,o+dd,sweep(100,46,22,.22,14),g*m_) for dd,m_ in((0,1),(.20,.6))];o+=.95-.35*u
    L_=int(1.6*SR);q=np.arange(L_)/SR;ir=filt(np.random.default_rng(8).normal(size=L_),200,3800)*np.exp(-4.2*q);ir/=np.sqrt((ir**2).sum());X+=Z*.8+np.stack([FF(Z[:,c],ir)[:len(Z)] for c in(0,1)],1)*.5
    for f,st,_ in KL:
        x=filt(klip(f),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());y=np.tanh(x*(.15/r)**.92*1.3)/1.3;add(V,st-.05,y);add(V,st-.05,FF(np.pad(y,(0,SR)),ir),.05)
    # lagu: jauh & teredam selagi bercerita, terbuka penuh tepat saat bayi terlihat
    M0=DROP-TD;print('lagu mulai',round(M0,2),'bayi di',round(TD,3));LG=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-ss',str(M0),'-i',HERE+'/lagu.mp3','-ac','2','-ar',str(SR),'-t',str(TOT+1),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)[:n].astype(float);LG=LG/np.sqrt((LG**2).mean())*.17
    lo=np.stack([filt(LG[:,c],90,850) for c in(0,1)],1);b0=next(s[1] for s in SH if s[0]=='B0');dn=next(s[1] for s in SH if s[0]=='D3');P_=lambda *k:np.interp(tm,[a for a,_ in k],[b for _,b in k])
    buka=P_((0,.12),(b0,.22),(TD-BT-.02,.30),(TD-BT+.05,.06),(TD-.02,.06),(TD,1),(dn,1),(TOT,.9));vol=P_((0,0),(1.4,1.0),(b0,1.0),(b0+2.6,1.0),(TD-BT-.75,.62),(TD-BT-.02,.62),(TD-BT+.05,.42),(TD-.02,.42),(TD,1.50),(TD+8.4,1.50),(TD+10,1.30),(dn-2,1.30),(dn+.6,1.0),(TOT-2.6,1.0),(TOT-.05,0));hd=P_((TD-.02,0),(TD,1),(TD+8.4,1),(TD+10,0));LG=LG+np.stack([filt(LG[:,c],900,4200) for c in(0,1)],1)*(.30*hd)[:,None];LG=(LG*buka[:,None]+lo*1.35*(1-buka[:,None]))*vol[:,None]
    rr=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9);dk=np.ones(n);sx=np.ones(n)
    for f,st,_ in KL:i,j=int((st-.15)*SR),int((st+D(f)+.12)*SR);dk[i:j]=10**(min(0,rr(V,st,st+D(f))-rr(LG,st,st+D(f))-9)/20);sx[i:j]=.6
    w=np.hanning(int(.3*SR));w/=w.sum();sm=lambda q:FC(np.pad(q,SR,'edge'),w)[SR:SR+n];LG*=sm(dk)[:,None]
    mix=V[:n]+X[:n]*(sm(sx)*(1-.5*P_((TD,0),(TD+.35,1),(TD+8.4,1),(TD+10,0))))[:,None]*.9+LG;print('lagu-vs-efek 10 dtk setelah beat',round(rr(LG,TD,TD+10)-rr(mix-LG,TD,TD+10),1));m=np.tanh(mix*1.25)*np.interp(tm,[0,.05,TOT-1.2,TOT-.03],[0,1,1,0])[:,None];m*=.80/abs(m).max();sf.write(FR+'/bayi.wav',Z[:n],SR);sf.write(FR+'/mix.wav',m,SR)
    print('suara-vs-lagu',{f:round(rr(V,st,st+D(f))-rr(LG,st,st+D(f))) for f,st,_ in KL},'sebelum/sesudah beat',round(rr(m,TD-BT,TD-.05),1),round(rr(m,TD,TD+2),1))
load=lambda p:skia.Image.open(p);_bg={};_bd={}
ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
hs=lambda i,a:(math.sin(i*a+1.7)*43758.5453)%1
TF=skia.Typeface.MakeFromFile(HERE+'/font/Jakarta800.ttf');GR=None;CR=skia.SamplingOptions(skia.CubicResampler.CatmullRom());PL=skia.BlendMode.kPlus
def warna(sat,kon,r,g,b,ang=0):   # kejenuhan, kontras, imbangan warna
    L=(.2126,.7152,.0722);M=[]
    for i,k in enumerate((r,g,b)):M+=[k*kon*(L[j]*(1-sat)+(sat if i==j else 0)) for j in range(3)]+[0,(.5-.5*kon)*.62+ang*(1 if i==2 else 0)]
    return skia.ColorFilters.Matrix(M+[0,0,0,1,0])
GRD={'5':warna(1.05,1.12,1.22,1.04,.88,.004),'A':warna(.80,1.10,1.0,1.0,1.02,.010),'4':warna(.62,1.08,.93,1.0,1.10,.012),'6':warna(.86,1.10,1.04,1.0,.98,.008),'B':warna(1.02,1.10,1.0,.97,.96,.006),'C':warna(1.0,1.08,1.02,.99,.97,.006),'D':warna(1.05,1.08,1.05,1.0,.92,.004)}
def gambar(c,i,t):
    sh,ts,du,ff,z0,z1,px,py=SH[i];u=t-ts
    if sh=='X':c.drawPaint(skia.Paint(Color=0xFF030202));return
    if sh not in _bg:
        while len(_bg)>2:_bg.pop(next(iter(_bg)))
        _bg[sh]=load(f'{FR}/{sh}_bg.png');_bd[sh]=json.load(open(f'{FR}/{sh}.json'))
    bg=_bg[sh];w,h=bg.width(),bg.height();im=load(f'{FR}/{sh}_{ff(max(0,u)):04d}.png');x0=round(_bd[sh][0]*w);y0=h-round((1-_bd[sh][1])*h);z=(z0+(z1-z0)*ease(u/du*.5+.25*(u/du)+.0) if 0 else z0+(z1-z0)*min(1.1,u/du))+.012;sx=2.5*math.sin(t*1.1);sy=2.5*math.cos(t*.83)
    for q,g in GC:
        if 0<=t-q<.6:k=(1-(t-q)/.6)**2;z+=.03*k*g;sx+=15*g*k*math.sin((t-q)*88);sy+=15*g*k*math.cos((t-q)*71)
    k=W/w*z;gf=GRD['4' if sh=='A4' else '5' if sh in('A5','A5b') else '6' if sh in('A6','A7') else sh[0]];c.saveLayer(None,skia.Paint(ColorFilter=gf));c.save();c.translate(sx+W*px*(1-z),sy+H*py*(1-z));c.scale(k,k);c.drawImage(bg,0,0,CR)
    iw,ih=im.width(),im.height();r=skia.Rect.MakeXYWH(x0,y0,iw,ih);c.saveLayer(r,None);c.drawImage(im,x0,y0,CR);F=12
    for (p0,p1,rr_,edge) in(((x0,0),(x0+F,0),skia.Rect.MakeXYWH(x0,y0,F,ih),x0>2),((x0+iw,0),(x0+iw-F,0),skia.Rect.MakeXYWH(x0+iw-F,y0,F,ih),x0+iw<w-2),((0,y0),(0,y0+F),skia.Rect.MakeXYWH(x0,y0,iw,F),y0>2),((0,y0+ih),(0,y0+ih-F),skia.Rect.MakeXYWH(x0,y0+ih-F,iw,F),y0+ih<h-2)):
        if edge:c.drawRect(rr_,skia.Paint(Shader=skia.GradientShader.MakeLinear([p0,p1],[0,0xFF000000]),BlendMode=skia.BlendMode.kDstIn))
    c.restore();gw={'B':.30,'C':.26,'D':.16,'A':.10}[sh[0]]   # pendar cahaya lembut
    if sh=='C4':gw=.16
    c.drawImageRect(im,r,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(ImageFilter=skia.ImageFilters.Blur(26*k,26*k,skia.TileMode.kClamp,skia.ImageFilters.ColorFilter(skia.ColorFilters.Matrix([2.0,0,0,0,-1.15,0,1.9,0,0,-1.1,0,0,1.6,0,-.95,0,0,0,1,0]))),BlendMode=PL,Alphaf=gw));c.restore()
    if sh[0] in 'BC':   # asap & bara
        d_={'B0':.45,'B1':1.0,'B2':.8,'C0':.35,'C1':.75,'C2':.5,'C3':.7,'C4':.18}[sh]
        for j in range(15):
            r1,r2,r3=hs(j,12.9898),hs(j,78.233),hs(j,39.425);v=(t*(.10+.07*r3)+r2)%1;al=math.sin(math.pi*v);x=r1*1300-110+90*math.sin(t*.5+j);y=1950-1900*v if sh!='B1' else 900-900*v+260*r3;rad=190+190*r3;col=skia.Color(*((52,32,24) if j%3 else (120,66,36)),int(78*al*d_));c.drawCircle(x,y,rad,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((x,y),rad,[col,skia.ColorSetA(col,int(38*al*d_)),skia.ColorSetA(col,0)],[0,.45,1])))
        for j in range({'C0':34,'C4':20}.get(sh,48)):
            r1,r2,r3=hs(j,12.9898),hs(j,78.233),hs(j,39.425);sl=.55 if sh[0]=='C' else 1;v=(t*sl/(1.9+1.6*r3)+r2)%1;x=r1*1140-30+60*math.sin(t*1.6*sl+j)+80*v;y=1950-1900*v;al=math.sin(math.pi*v);c.drawCircle(x,y,1.4+3.0*r3*r3,skia.Paint(AntiAlias=True,Color=skia.Color(255,int(110+90*r1),42,int(225*al)),BlendMode=PL,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,1.3+1.8*r3)))
    if sh=='A4':
        for j in range(150):r1,r2,r3=hs(j,12.9898),hs(j,78.233),hs(j,39.425);L=30+70*r3;y=(r2*2100+t*(1700+1500*r3))%2150-120;x=(r1*1300-(y*.07))%1300-80;c.drawLine(x,y,x-L*.07,y+L,skia.Paint(AntiAlias=True,Color=skia.Color(205,220,240,int(20+60*r3)),StrokeWidth=1.1+1.6*r3))
    if sh in('A6','A7','D0','D1','D2','D3'):   # debu di cahaya
        for j in range(26):r1,r2,r3=hs(j,12.9898),hs(j,78.233),hs(j,39.425);x=r1*1080+40*math.sin(t*.4+j);y=(r2*1920-t*(14+16*r3))%1920;c.drawCircle(x,y,1.5+3.5*r3,skia.Paint(AntiAlias=True,Color=skia.Color(255,226,180,int((46 if sh[0]=='A' else 64)*(.5+.5*math.sin(t*.9+j*2)))),BlendMode=PL,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,2.2)))
    if sh[0]=='D':c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((60,120),1500,[skia.Color(255,190,110,74),skia.Color(255,170,90,20),0],[0,.5,1]),BlendMode=PL))
    c.restore()
GC=[(t_+0,g) for n_,t_ in EV for k_,g in(('dobrak',.9),('balok',1.0)) if n_==k_]
def frame(n):
    global GR
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t);u=t-SH[i][1];s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000)
    if i in XF and u<XF[i]:gambar(c,i-1,t);c.saveLayerAlpha(None,int(255*ease(u/XF[i])));gambar(c,i,t);c.restore()
    else:gambar(c,i,t)
    for q in WP:   # mobil lewat sangat dekat kamera, menutup pergantian tahun
        v=(t-q+.24)/.48
        if 0<v<1:
            x=1500-v*4400;c.save();c.translate(x,0);bl=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,60)
            c.drawRect(skia.Rect.MakeXYWH(0,-200,1900,2400),skia.Paint(Color=0xFF1B2026,MaskFilter=bl));c.drawRect(skia.Rect.MakeXYWH(60,420,1780,430),skia.Paint(Color=0xFF39434C,MaskFilter=bl));c.drawRect(skia.Rect.MakeXYWH(30,1130,1840,70),skia.Paint(Color=0xFF5A6066,MaskFilter=bl));c.restore()
    vg=0x86000000 if SH[i][0][0] in 'BC' else 0x60000000;c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1240,[0,0,vg],[0,.50,1])))
    if TD<=t<TD+.30:c.drawPaint(skia.Paint(Color=skia.Color(255,196,130,int(120*(1-(t-TD)/.30)**2)),BlendMode=skia.BlendMode.kScreen))
    if GR is None:
        GR=[]
        for k in range(6):a=np.random.default_rng(k).normal(128,26,(960,540)).clip(0,255).astype(np.uint8);GR.append(skia.Image.fromarray(np.dstack([a,a,a,np.full_like(a,255)]).copy(),colorType=skia.kRGBA_8888_ColorType))
    c.save();c.scale(2,2);c.drawImage(GR[(n*24//60)%6],0,0,skia.SamplingOptions(skia.FilterMode.kLinear),skia.Paint(BlendMode=skia.BlendMode.kOverlay,Alphaf=.16));c.restore()
    b0=next(x[1] for x in SH if x[0]=='B0')
    if 0<=t-b0<1.7:   # tahun, menandai kilas balik
        f=skia.Font(TF,54);v=t-b0;tx='14 JUNI 2003';wd=f.measureText(tx);al=ease(v/.25)*(1-ease((v-1.4)/.28));c.drawString(tx,540-wd/2,1420,f,skia.Paint(AntiAlias=True,Color=skia.Color(0,0,0,int(170*al)),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9)));c.drawString(tx,540-wd/2,1420,f,skia.Paint(AntiAlias=True,Color=skia.Color(255,244,228,int(240*al))))
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        size=78;fn=skia.Font(TF,size);wd=[fn.measureText(q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,900/tot);X=-tot/2;out=ease((t-end+.16)/.16);c.save();c.translate(540,1400);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.05
            if v>0:
                al=ease(v/.26)*(1-out);dy=16*(1-ease(v/.34));col=skia.Color(255,190,120) if q[2]==3 else skia.Color(255,214,96) if q[2] else skia.Color(255,255,255);c.saveLayerAlpha(None,int(255*al))
                c.drawString(q[0],X,27+dy+3,fn,skia.Paint(AntiAlias=True,Color=0xD0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,11),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=7));c.drawString(q[0],X,27+dy,fn,skia.Paint(AntiAlias=True,Color=col));c.restore()
            X+=w_+gp
        c.restore()
    hk=max(1-ease(t/.6),ease((t-TOT+1.3)/1.2))
    if hk>0:c.drawPaint(skia.Paint(Color=skia.Color(0,0,0,int(255*hk))))
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
def raw(n):return frame(n).tobytes()
if __name__=='__main__':
    for x in SH:print(x[0],round(x[1],2),round(x[2],2),end=' | ')
    print('TOTAL',round(TOT,2));audio()
    if OUT=='-':sys.exit()
    exec(compile(_p.split("    audio();")[1].replace("\n    ","\n"),'akhir','exec'))

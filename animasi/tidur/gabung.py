"""Pura-pura Tidur. python3 gabung.py FOLDER_FRAME suara.json keluaran.mp4 — mesin parkir/gabung.py, lagu orisinal
suara.json: kunci -> [berkas, awal, akhir]; kunci yang belum ada = waktu perkiraan (tanpa suara)"""
import re
_g=open('/home/user/animasi/parkir/gabung.py').read()
def G(a,b,n=1):
    global _g
    assert _g.count(a)==n,(_g.count(a),a);_g=_g.replace(a,b)
i=_g.index("ev('priit',.03);x=omong('L1'");j=_g.index("TOT=t;S0=")
_g=_g[:i]+'''PZ=[];CB=[];DIAM=[];JAM=[];UANG=[]
tinju=lambda dt,a=.10:PZ.append((t+dt,a))       # hentakan zoom, bertahan sampai adegan ganti
cambuk=lambda s=1:CB.append((t,s))              # potongan kamera menyapu
tahan0=lambda d,f:(lambda u:0 if u<d else f(u-d))
ev('ketuk3',.50);ev('kain',1.12);x=omong('N1',1.02,'Ada:2 / tamu.:2.2*');tinju(.80,.07);adegan('A1',max(1.95,x+.10),lin(0,48),1.0,1.05,.40,.45)
cambuk();ev('ngorok',0);x=omong('N2',.10,'Kamu:2 langsung:2 / pura-pura:4* tidur.:2.2*');adegan('W1',max(1.7,x+.25),lin(0,42),1.0,1.12,.5,.45)
ev('pintu',.06);ev('langkah',.40);x=omong('I1',.84,'“Loh,:1.5^ / tidur?”:2.2^');adegan('B1',x+.20,lin(0,56),1.0,1.10,.75,.45)
tinju(.0,.03);x=omong('I2',.14,'“Tadi:2^ masih:2^ / ketawa.”:3.3^');adegan('B2',x+.35,lin(0,39),1.0,1.10,.5,.36)
cambuk(-1);ev('senter',.42);tinju(.42,.08);x=omong('N3',.12,'Tante:2 kamu:2 / nggak:2 percaya.:3.3');adegan('C1',x+.15,lin(0,44),1.0,1.05,.5,.45)
x=omong('N4',.10,'Mata:2 kamu:2 / disenter.:3.3*');adegan('W2',x+.35,lin(0,42),1.0,1.10,.5,.42)
cambuk();x=omong('N5a',.10,'Sekarang:3 / dua:2* belas:2* tamu:2');adegan('D1',x+.03,lin(0,60),1.0,1.06,.45,.45)
x=omong('N5b',.04,'nontonin:3 / kamu:2 tidur.:2.2*');adegan('P1',x+.35,lin(0,40),1.0,1.08,.5,.5)
x=omong('T1',.14,'“Kasihan,:3^ ya.:1.4^');x=omong('T2',x+.28,'Pantes:2^ / belum:2.2* nikah.”:2.4*');tinju(x-.45,.10);adegan('P2',x+.30,lin(0,96),1.0,1.05,.5,.72)
DIAM.append((t,0));x=omong('N6',.42,'Kamu:2 / pengin:2 jawab.:2.4');x=omong('N7',x+.30,'Tapi:2 kamu:2 / lagi:2 tidur.:2.4*');tinju(x-.30,.05);adegan('W3',x+.35,lin(0,88),1.0,1.12,.5,.36);DIAM[-1]=(DIAM[-1][0],t)
ev('nyamuk',0);JAM.append(t);ev('jam',0);x=omong('N8',.15,'Tiga:2* jam.:2*');x=omong('N9',max(1.2,x+.25),'Kamu:2 / masih:2 bertahan.:3.4*');adegan('W4',x+.35,lin(0,68),1.0,1.12,.5,.50)
x=omong('R1',.24,'“Ini:2^ bukan:2^ / tidur.:2.4^');q=.43;ev('jatuh',q+1.12);DIAM.append((t+q+1.12,0));y=omong('R2',q+1.30,'Ini:2^ / KOMA.”:2.6!');tinju(q+1.62,.08);adegan('H1',max(q+2.35,y+.45),lin(0,68),1.0,1.05,.52,.36);DIAM[-1]=(DIAM[-1][0],t)
cambuk();x=omong('N10',.30,'Kamu:2 / masuk:2* berita.:3.3*');adegan('I1',max(1.8,x+.30),lin(0,48),1.0,1.07,.45,.42)
UANG.append(t);ev('kertas',.10);ev('kertas',.55);ev('kertas',1.05);ev('kertas',1.40);x=omong('N11',.12,'Satu:2 kampung:2 / patungan.:3.4*');UANG.append(t+max(1.1,x-.2));adegan('J1',max(1.75,x+.35),lin(0,44),1.0,1.08,.5,.55);
x=omong('N12',.12,'Oke,:2 cukup.:2.4');q=x+.05;x=omong('N13',x+.20,'Kamu:2 mau:2 / BANGUN.:2.4*');tinju(q+.12,.07);adegan('W5',x+.18,tahan0(q,lin(0,30)),1.0,1.05,.5,.42)
cambuk(-1);x=omong('R3',.16,'“Udah:2^ terkumpul:3.2^ / lima:2* puluh:2* juta,:2* / Bu.”:1.3^');adegan('L1',max(2.3,x+.45),lin(0,67),1.0,1.10,.55,.42)
DIAM.append((t,0));tinju(.05,.10);x=omong('N14',.92,'Kamu:2 / tidur:2* lagi.:2.4*');adegan('W6',x+.40,lin(0,66),1.0,1.06,.5,.42);DIAM[-1]=(DIAM[-1][0],DIAM[-1][0]+.62)
ev('hitung',.0);adegan('W7',1.55,lin(0,39),1.0,1.10,.5,.42)
ev('hitung1',0);x=omong('I3',1.46,'“Jangan:1.7^ / bangun:1.6^ dulu.:3^');x=omong('I4',x+.22,'Besok:2^ / ada:2* tamu:2* lagi.”:2.3*');tinju(1.25,.08);ev('ketuk3',x+.16);adegan('N1',x+.78,lin(0,131),1.0,1.10,.68,.42)
'''+_g[j:]
G("SH=[];KL=[]",'''import wave
def _kira():   # suara yang belum ada: durasi dari jumlah suku kata
    src=open(sys.argv[0]).read()
    for k,tx in re.findall(r"omong\\('(\\w+)',.*?,'([^']*)'\\)",src):
        if k in VO:continue
        d=sum(float(w.rsplit(':',1)[1].strip('*^!')) for w in tx.split(' / ') for w in w.split())/(5.6 if k[0]=='N' else 5.2)+.12;p=f'{FR}/kira_{k}.wav';sf.write(p,np.random.default_rng(3).normal(size=int(d*SR))*.05,SR);VO[k]=[p,0,d];BISU.add(k)
BISU=set();_kira()
SH=[];KL=[]''')
G("q=(n-b)%(2*(b-m)-2)","q=(n-b)%max(1,2*(b-m)-2)")
G("np.convolve(np.pad(q,len(w)//2,'edge'),w,'same')","FC(np.pad(q,len(w)//2,'edge'),w)")
G("    for f,st,_ in KL:\n        x=filt(klip(f),75,16000)","    for f,st,_ in KL:\n        if f in BISU:continue\n        x=filt(klip(f),75,16000)")
G("sx[i:j]=.5","sx[i:j]=.5;dk[i:j]=.6 if f in BISU else dk[i:j]")
G("    dur={s[1]:s[2] for s in SH}\n","    dur={s[1]:s[2] for s in SH};DS=lambda t:next(s[1]+s[2] for s in SH if s[1]-1e-6<=t<s[1]+s[2])-t\n")
G("        if nm=='priit':priit(t)\n",'''        try:z=DS(t+1e-6)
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
''')
# lagu orisinal: pizzicato + tuba + tepuk, energi naik turun mengikuti cerita
a=_g.index("    LG=np.frombuffer(");b=_g.index("    r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR)")
_g=_g[:a]+'''    import musik
    T0=S0;LG=np.zeros((n+SR*3,2));K=lambda q:'/tmp/'+q+'_mus.wav'
    def taruh(q,x,g):i=int(q*SR);x=x[:len(LG)-i];LG[i:i+len(x)]+=x*g
    a_=T0['W1']+.05;taruh(a_,musik.siang(K('a'),T0['W3']-a_-.12),1.35)
    a_=T0['I1'];taruh(a_,musik.heboh(K('b'),T0['W6']-a_-.04,T0['L1']-a_),1.15)
    a_=T0['W6']+1.05;taruh(a_,musik.malam(K('c'),TOT-1.15-a_),1.9)
    LG=LG[:n]*1.05;print('musik rms dB',[round(20*np.log10(np.sqrt((LG[int(p*SR):int(q*SR)]**2).mean())+1e-9),1) for p,q in((3,18),(28,34),(39,45))])
    # suasana: rekaman asli (burung CC0, orang berkumpul & jangkrik domain publik)
    def rek(f,mulai,lo,hi):
        x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-ss',str(mulai),'-i','/home/user/animasi/tidur/ambience/'+f+'.ogg','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float);k=SR
        while len(x)<n+SR:y=x.copy();w=np.linspace(0,1,k)[:,None];x=np.concatenate([x[:-k],x[-k:]*np.sqrt(1-w)+y[:k]*np.sqrt(w),y[k:]])
        x=np.stack([filt(x[:n,c],lo,hi) for c in(0,1)],1);return x/np.sqrt((x**2).mean())
    def lajur(d,bawaan=0):   # keras-pelan per adegan, pindah halus
        g=np.zeros(n)
        for s_ in SH:g[int(s_[1]*SR):int((s_[1]+s_[2])*SR)]=d.get(s_[0],bawaan)
        w=np.hanning(int(.16*SR));w/=w.sum();return FC(np.pad(g,len(w)//2,'edge'),w)[len(w)//2:][:n][:,None]
    siang_=dict(A1=.016,W1=.012,B1=.013,B2=.012,C1=.012,W2=.010,D1=.008,P1=.007,P2=.007,W3=.007,W4=.010,H1=.009,I1=.007,J1=.007,W5=.008,L1=.009,W6=.006)
    A_=rek('birds',14,180,6500)*lajur(siang_)+rek('coffee-shop',1,140,4200)*lajur(dict(D1=.030,P1=.034,P2=.022,H1=.012,I1=.030,J1=.034,L1=.010))+rek('coffee-shop',7,110,520)*lajur(dict(C1=.008,W2=.012,W3=.020,W4=.012,W5=.016,W6=.010))+rek('summer-night',3,300,7000)*lajur(dict(W7=.016,N1=.015))
    h=T0['H1']+2.02;e_=T0['I1'];tm=np.arange(n)/SR;A_*=np.interp(tm,[h,h+.10,e_-.04,e_+.05],[1,.25,.25,1])[:,None]   # semua diam sesudah KOMA
    A_*=np.interp(tm,[0,.05,TOT-.12,TOT-.02],[0,1,1,0])[:,None]
    q=tt(.32);ir=R.normal(size=(len(q),2))*np.exp(-17*q)[:,None];ir/=np.sqrt((ir**2).sum(0));X_=np.stack([FC(np.concatenate([np.zeros(len(q)),X[:,c]]),ir[::1,c]) for c in(0,1)],1);k=len(q)-(len(q)-1)//2;X_=np.concatenate([X_[k:],np.zeros((k,2))])[:len(X)];X+=.22*X_   # gema kamar
'''+_g[b:]
G("def audio():","def FC(a,w):\n    n=2**math.ceil(math.log2(len(a)+len(w)));o=(len(w)-1)//2;return np.fft.irfft(np.fft.rfft(a,n)*np.fft.rfft(w,n),n)[o:o+len(a)]\ndef audio():")
G("PR=[t for n,t in EV if n.startswith('priit')]","PR=[];GC=[t for n,t in EV if n=='jatuh']+[t+.14*i for n,t in EV if n=='ketuk3' for i in(0,1,2)]")
G("    if sh=='D':sx+=3*math.sin(t*70);sy+=3*math.cos(t*61);z+=.012",'''    for q in GC:
        if 0<=t-q<.30:k=(1-(t-q)/.30)**2;sx+=6*k*math.sin((t-q)*95);sy+=5*k*math.cos((t-q)*80);z+=.02*k
    for q,a_ in PZ:
        if ts<=q+1e-6 and q<=t:v=t-q;z+=a_*(1-math.exp(-16*v)*math.cos(15*v))
    z+=.022;rot=.35*math.sin(t*1.9)+.2*math.sin(t*3.1);sx+=5*math.sin(t*2.3);sy+=5*math.sin(t*2.9+1)   # goyang tangan halus
    if sh=='W3' and u>.4:sx+=2.5*math.sin(t*71);sy+=2.5*math.cos(t*63)
    wb=0
    for q,s_ in CB:   # sapuan kamera di potongan
        if -.09<t-q<.17:v=(t-q)/.17 if t>=q else (q-t)/.09;m_=(1-v)**2;sx+=(s_ if t>=q else -s_)*150*m_;z+=.32*m_;wb=70*m_''')
G("k=W/w*z;c.save();c.translate(sx+W*px*(1-z),sy+H*py*(1-z));c.scale(k,k)","k=W/w*z;c.save();wb>1 and c.saveLayer(None,skia.Paint(ImageFilter=skia.ImageFilters.Blur(wb,.1,skia.TileMode.kClamp)));c.translate(540,960);c.rotate(rot);c.translate(-540,-960);c.translate(sx+W*px*(1-z),sy+H*py*(1-z));c.scale(k,k)")
G("    c.restore();c.restore();c.drawPaint(","    c.restore();wb>1 and c.restore();c.restore();c.drawPaint(")
G("0x58000000","0x40000000")
k=_g.index("    for q in PR:   # tulisan PRIIIT");l=_g.index("    for ws,T,end in CUES:")
_g=_g[:k]+'''    kotak=lambda x,y,w_,h_,r_,col:c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w_,h_),r_,r_),skia.Paint(AntiAlias=True,Color=col));P_=lambda col:skia.Paint(AntiAlias=True,Color=col)
    if sh=='I1':   # tampilan berita
        v=ease(u/.28);c.save();c.translate(-1080*(1-v),0);c.clipRect(skia.Rect.MakeXYWH(0,1400,1080,280));kotak(0,1490,1080,120,0,0xF2F4F4F6);kotak(0,1424,372,66,0,0xFFD3121F);c.drawString('BERITA TERKINI',28,1471,skia.Font(TF,38),P_(0xFFFFFFFF));f1=skia.Font(TF,48);c.drawString('PEMUDA TIDUR, TAMU',28,1545,skia.Font(TF,44),P_(0xFF14161C));c.drawString('BELUM MAU PULANG',28,1595,skia.Font(TF,44),P_(0xFFD3121F));kotak(0,1610,1080,62,0,0xFF14213F)
        f2=skia.Font(TF,32);tx='Dokter: "Dia cuma nggak mau salaman"   •   Kue di toples tinggal remah   •   Tamu ke-13 lagi di jalan   •   ';c.drawString(tx,130-230*u,1652,f2,P_(0xFFFFFFFF));c.restore()
        kotak(64,150,152,64,14,0xFFD3121F);c.drawCircle(92,182,8+2*math.sin(t*9),P_(0xFFFFFFFF));c.drawString('LIVE',112,196,skia.Font(TF,40),P_(0xFFFFFFFF));c.drawString('TV KAMPUNG',236,196,skia.Font(TF,36),P_(0xE6FFFFFF))
    if JAM and sh=='W4' and u<1.55:   # jam berputar tiga jam
        v=u;sp=spring(v*1.3);al=1-ease((v-1.3)/.22);c.save();c.translate(540,215);c.scale(.6+.4*sp,.6+.4*sp);c.saveLayerAlpha(None,int(255*al));c.drawCircle(0,6,122,skia.Paint(AntiAlias=True,Color=0x70000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)));c.drawCircle(0,0,118,P_(0xFF15110F));c.drawCircle(0,0,104,P_(0xFFFBF7EE))
        for i in range(12):c.save();c.rotate(30*i);c.drawRect(skia.Rect.MakeXYWH(-3,-94,6,18 if i%3==0 else 10),P_(0xFF15110F));c.restore()
        g=ease(min(1,v/1.05));c.save();c.rotate(1080*g);kotak(-4,-82,8,92,4,0xFF15110F);c.restore();c.save();c.rotate(90*g);kotak(-6,-54,12,64,6,0xFFE0322B);c.restore();c.drawCircle(0,0,10,P_(0xFF15110F));c.restore();c.restore()
    if sh=='J1':   # penghitung donasi
        a_,b_=UANG;v=min(1,(t-a_)/(b_-a_));nv=int(50000000*v**1.7)//50000*50000;tx='Rp'+f'{nv:,}'.replace(',','.');f2=skia.Font(TF,112);kn=max(0,1-(t-b_)/.3) if t>=b_ else 0;w1=f2.measureText('Rp50.000.000');c.save();c.translate(540,250);c.scale(.97+.13*kn,.97+.13*kn)
        c.drawString(tx,-f2.measureText(tx)/2,0,f2,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=16,StrokeJoin=skia.Paint.kRound_Join));c.drawString(tx,-f2.measureText(tx)/2,0,f2,P_(0xFFFFCE2E if v>=1 else 0xFFFFFFFF));c.restore()
    if t>TOT-.10:c.drawPaint(skia.Paint(Color=skia.Color(0,0,0,255)))
'''+_g[l:]
G("c.translate(540,1390)","c.translate(540,1300 if sh=='I1' else 1610 if sh in('J1','L1') else 1390)")
G("+M_;m=np.tanh","+M_+np.pad(A_,((0,len(V)-n),(0,0)));m=np.tanh")
G("-11)/20","-13)/20")
G("HERE+'/font/Jakarta800.ttf'","'/home/user/animasi/parkir/font/Jakarta800.ttf'")
exec(compile(_g,'gabung.py','exec'))

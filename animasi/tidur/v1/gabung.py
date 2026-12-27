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
ev('hp',0);ev('ketuk3',.50);x=omong('N1',1.02,'Ada:2 / tamu.:2.2*');tinju(.80,.07);adegan('A1',max(1.95,x+.10),pp(0,39,44),1.0,1.05,.40,.45)
cambuk();ev('ngorok',0);x=omong('N2',.10,'Kamu:2 langsung:2 / pura-pura:4* tidur.:2.2*');adegan('W1',max(1.7,x+.25),lp(0,24),1.0,1.12,.5,.45)
ev('pintu',.06);x=omong('I1',.84,'“Loh,:1.5^ / tidur?”:2.2^');adegan('B1',x+.20,pp(0,50,56),1.0,1.10,.75,.45)
tinju(.0,.03);x=omong('I2',.14,'“Tadi:2^ masih:2^ / ketawa.”:3.3^');adegan('B2',x+.35,pp(0,26,34),1.0,1.10,.5,.36)
cambuk(-1);ev('senter',.42);tinju(.42,.08);x=omong('N3',.12,'Tante:2 kamu:2 / nggak:2 percaya.:3.3');adegan('C1',x+.15,pp(0,30,44),1.0,1.05,.5,.45)
ev('silau',0);x=omong('N4',.10,'Mata:2 kamu:2 / disenter.:3.3*');adegan('W2',x+.35,lp(0,24),1.0,1.10,.5,.42)
cambuk();ev('gumam',0);x=omong('N5a',.10,'Sekarang:3 / dua:2* belas:2* tamu:2');adegan('D1',x+.03,pp(0,30,48),1.0,1.06,.45,.45)
ev('gumam',0);ev('kriuk',.05);x=omong('N5b',.04,'nontonin:3 / kamu:2 tidur.:2.2*');adegan('P1',x+.35,lp(0,24),1.0,1.08,.5,.5)
ev('decak',.02);x=omong('T1',.14,'“Kasihan,:3^ ya.:1.4^');x=omong('T2',x+.28,'Pantes:2^ / belum:2.2* nikah.”:2.4*');tinju(x-.45,.10);adegan('P2',x+.30,pp(0,84,90),1.0,1.05,.5,.72)
DIAM.append((t,0));ev('gores',0);ev('kedut',.36);x=omong('N6',.42,'Kamu:2 / pengin:2 jawab.:2.4');x=omong('N7',x+.30,'Tapi:2 kamu:2 / lagi:2 tidur.:2.4*');tinju(x-.30,.05);adegan('W3',x+.35,pp(0,12,28),1.0,1.12,.5,.36);DIAM[-1]=(DIAM[-1][0],t)
ev('nyamuk',0);JAM.append(t);ev('jam',0);x=omong('N8',.15,'Tiga:2* jam.:2*');x=omong('N9',max(1.2,x+.25),'Kamu:2 / masih:2 bertahan.:3.4*');adegan('W4',x+.35,pp(0,38,48),1.0,1.12,.5,.50)
x=omong('R1',.24,'“Ini:2^ bukan:2^ / tidur.:2.4^');q=.43;ev('jatuh',q+1.12);DIAM.append((t+q+1.12,0));y=omong('R2',q+1.30,'Ini:2^ / KOMA.”:2.6!');ev('jreng',q+1.62);ev('kaget',q+1.64);tinju(q+1.62,.12);adegan('H1',max(q+2.35,y+.45),pp(0,56,62),1.0,1.05,.52,.36);DIAM[-1]=(DIAM[-1][0],t)
cambuk();ev('berita',0);x=omong('N10',.30,'Kamu:2 / masuk:2* berita.:3.3*');adegan('I1',max(1.8,x+.30),lp(0,48),1.0,1.07,.45,.42)
UANG.append(t);ev('uang',.12);ev('uang',.62);ev('uang',1.12);x=omong('N11',.12,'Satu:2 kampung:2 / patungan.:3.4*');UANG.append(t+max(1.1,x-.2));adegan('J1',max(1.75,x+.35),pp(0,30,36),1.0,1.08,.5,.55);ev('ting3',-.32)
x=omong('N12',.12,'Oke,:2 cukup.:2.4');q=x+.05;ev('semangat',q+.05);x=omong('N13',x+.20,'Kamu:2 mau:2 / BANGUN.:2.4*');tinju(q+.12,.07);adegan('W5',x+.18,tahan0(q,pp(0,19,22)),1.0,1.05,.5,.42)
cambuk(-1);x=omong('R3',.16,'“Udah:2^ terkumpul:3.2^ / lima:2* puluh:2* juta,:2* / Bu.”:1.3^');ev('ting3',max(1.5,x-.45));adegan('L1',max(2.3,x+.45),pp(0,50,56),1.0,1.10,.55,.42)
DIAM.append((t,0));ev('ping',.05);tinju(.05,.10);ev('plek',.62);x=omong('N14',.92,'Kamu:2 / tidur:2* lagi.:2.4*');adegan('W6',x+.40,pp(0,24,28),1.0,1.06,.5,.42);DIAM[-1]=(DIAM[-1][0],DIAM[-1][0]+.62)
ev('malam',0);ev('hitung',.0);ev('kedut',.36);adegan('W7',1.55,pp(0,33,38),1.0,1.10,.5,.42)
ev('malam',0);ev('hitung1',0);x=omong('I3',1.46,'“Jangan:1.7^ / bangun:1.6^ dulu.:3^');x=omong('I4',x+.22,'Besok:2^ / ada:2* tamu:2* lagi.”:2.3*');tinju(1.25,.08);ev('ketuk3',x+.16);adegan('N1',x+.78,pp(0,104,114),1.0,1.10,.68,.42)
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
        if nm=='ketuk3':
            for q0 in(0,.14,.28):add(X,t+q0,sweep(260,150,40,.12,34),.85,.25);add(X,t+q0,noise(.05,300,3200,75),.55,.25)
        if nm=='hp':[ting(t+.06+.11*i,m,.05,.35) for i,m in enumerate((88,91,95))]
        if nm=='ngorok':
            for k in range(int(z/1.)+1):
                q=tt(.52);f=62+16*np.sin(np.pi*q/.52);w=filt(np.sign(np.sin(6.283*np.cumsum(f)/SR))*.6+R.normal(size=len(q))*.5*(np.sin(6.283*31*q)>0),90,900);add(X,t+k*1.+.02,pend(w,.14,.10),.22);q=tt(.34);add(X,t+k*1.+.60,pend(np.sin(6.283*np.cumsum(1150-900*q)/SR)*.25+noise(.34,900,4200)*.18,.04,.18),.16)
        if nm=='pintu':q=tt(.42);f=310+190*q/.42+22*np.sin(6.283*17*q);add(X,t,noise(.04,700,5000,80),.5,.4);add(X,t+.05,pend(filt(np.sign(np.sin(6.283*np.cumsum(f)/SR)),300,2600),.06,.12),.075,.4)
        if nm=='senter':add(X,t,noise(.025,1500,9000,150),.7,.3);ting(t+.02,93,.08,.6)
        if nm=='silau':q=tt(z);add(X,t,pend(np.sin(6.283*2093*q)*.5+np.sin(6.283*2637*q)*.35,.05,.25)*(.7+.3*np.sin(6.283*q)),.035)
        if nm=='gumam':
            for k in range(int(z*17)):
                q=tt(R.uniform(.10,.24));f0=R.choice([115,130,150,205,230,260])*R.uniform(.92,1.1);w=filt(np.sign(np.sin(6.283*f0*q*(1+.05*np.sin(9*q)))),250,R.uniform(700,1700));add(X,t+R.uniform(0,max(.05,z-.26)),pend(w,.03,.06),.045,R.uniform(-.8,.8))
        if nm in('kriuk','gumam'):
            for k in range(int(z*(9 if nm=='kriuk' else 4))):add(X,t+R.uniform(0,max(.05,z-.1)),noise(.05,1200,8000,70),R.uniform(.12,.30),R.uniform(-.8,.8))
        if nm=='decak':pass
        if nm=='gores':q=tt(.42);f=np.interp(q,[0,.12,.22,.42],[500,2600,700,160]);add(X,t,pend(np.sin(6.283*np.cumsum(f)/SR)*.5+filt(R.normal(size=len(q)),600,6000)*.9,.005,.1),.26)
        if nm=='kedut':[add(X,t+.09*i,sweep(520+90*i,760+90*i,30,.08,28),.24) for i in range(3)]
        if nm=='nyamuk':
            a=np.arange(int(min(z,3.)*SR))/SR;f=600+60*np.sin(6.283*2.3*a)+40*np.sin(6.283*.9*a);w=filt(np.sign(np.sin(6.283*np.cumsum(f)/SR)),400,3800);g_=np.interp(a,[0,.1,.95,1.08],[.3,.8,1,0]);p_=.7*np.cos(6.283*2.3*a)
            i0=int(t*SR);X[i0:i0+len(a),0]+=w*g_*.060*np.minimum(1,1-p_);X[i0:i0+len(a),1]+=w*g_*.060*np.minimum(1,1+p_)
        if nm=='jam':
            for i in range(int(z/.125)):add(X,t+.125*i,noise(.02,2200 if i%2 else 3200,9000,190),.22,.3*(-1)**i)
        if nm=='jatuh':add(X,t+.02,sweep(150,60,24,.2,18),.6,-.3);add(X,t+.02,noise(.10,200,2200,40),.3,-.3)
        if nm=='kaget':
            for k in range(9):q=.34;add(X,t+R.uniform(0,.09),pend(noise(q,R.uniform(500,900),R.uniform(2200,4200)),.20,.08),.085,R.uniform(-.8,.8))
        if nm=='berita':
            for q0,m in((0,60),(.14,60),(.28,67),(.42,72)):
                for h_ in(0,4,7):q=tt(.5 if m==72 else .13);f=440*2**((m+h_-69)/12);add(X,t+q0,pend(filt(sum(np.sin(6.283*f*k_*q)/k_ for k_ in range(1,7)),120,4200),.012,.06),.055)
            add(X,t+.42,sweep(110,44,8,.7,5),.5)
        if nm=='semangat':[ting(t+.05*i,m,.10,.9) for i,m in enumerate((72,76,79,84,88))]
        if nm=='ping':ting(t,88,.13,.8);ting(t+.07,95,.12,.9)
        if nm=='plek':add(X,t,sweep(420,130,30,.12,24),.5);add(X,t+.14,sweep(300,900,12,.16,16),.16)
        if nm=='ting3':[ting(t+.08*i,m,.09,.9) for i,m in enumerate((79,84,91))]
        if nm=='malam':
            for k in range(int(z/.62)+1):
                for c_ in range(3):q=tt(.05);add(X,t+.62*k+.075*c_,np.sin(6.283*4300*q)*np.sin(np.pi*q/.05),.040,-.6)
        if nm in('hitung','hitung1'):
            for k in range(int((min(z,1.05) if nm=='hitung1' else z)/.25)):add(X,t+.25*k+.03,noise(.07,1800,9000,42),.24,.55)
''')
# lagu orisinal: pizzicato + tuba + tepuk, energi naik turun mengikuti cerita
a=_g.index("    LG=np.frombuffer(");b=_g.index("    r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR)")
_g=_g[:a]+'''    LV={'A1':1,'W1':2,'B1':1,'B2':1,'C1':2,'W2':2,'D1':3,'P1':3,'P2':2,'W3':0,'W4':1,'H1':2,'I1':3,'J1':4,'W5':3,'L1':1,'W6':4,'W7':5,'N1':5}
    lvl=lambda q:next((LV[s[0]] for s in SH if s[1]<=q+.03<s[1]+s[2]),5);Mz=np.zeros((n+SR*3,2));B=60/124;hz=lambda m:440*2**((m-69)/12)
    def piz(m,d=.42):q=tt(d);f=hz(m);return (np.sin(6.283*f*q)+.55*np.sin(12.566*f*q)*np.exp(-7*q)+.28*np.sin(18.85*f*q)*np.exp(-13*q)+.12*np.sin(25.13*f*q)*np.exp(-20*q))*np.exp(-9*q)*np.minimum(1,q*420)
    def tuba(m,d=.26):q=tt(d);f=hz(m);w=sum(np.sin(6.283*f*k*q)/k**1.5 for k in range(1,6));return w*np.minimum(1,q*70)*np.minimum(1,(d-q)*18)
    def siul(m,d):q=tt(d);f=hz(m)*(1+.007*np.sin(6.283*5.6*q)*np.minimum(1,q*6));return (np.sin(6.283*np.cumsum(f)/SR)+.10*filt(R.normal(size=len(q)),1500,5000))*np.minimum(1,q*40)*np.minimum(1,(d-q)*22)
    AK=[(48,(60,64,67)),(45,(60,64,69)),(41,(60,65,69)),(43,(59,62,67))]       # C Am F G
    ML=[[(0,76),(.5,79),(1,84),(1.5,79),(2.5,81),(3,79)],[(0,76),(.5,79),(1,84),(1.5,88),(2.5,86),(3,84)],[(0,81),(.5,84),(1,89),(1.5,84),(2.5,86),(3,84)],[(0,83),(.5,86),(1,83),(1.5,79),(2.5,81),(3,83)]]
    kk=0
    while kk*B*.5<TOT:
        t_=kk*B*.5+(B*.06 if kk%2 else 0);v=lvl(t_);bt=kk/2;br=int(bt//4);bn=(bt%4);rt,ch=AK[br%4]
        if v in(1,2,3,4):
            if bn%2==0:add(Mz,t_,tuba(rt-(12 if rt>43 else 0)+12),.34)
            elif bn%1==0:add(Mz,t_,tuba(rt-(12 if rt>43 else 0)+19),.26)
            if kk%2 or v>=3:[add(Mz,t_,piz(m),.13,.45*(-1)**i) for i,m in enumerate(ch)]
            if v>=2:
                for b0,m in ML[br%4]:
                    if abs(b0-bn)<.01:add(Mz,t_,piz(m,.5),.30,-.15);v>=3 and add(Mz,t_,piz(m+12,.4),.10,.3);v==4 and add(Mz,t_,siul(m,B*.45),.10,.1)
            if v>=2 and bn%1==0:add(Mz,t_,sweep(120,48,26,.22,14),.55 if bn%2==0 else .0)
            if v>=2 and bn%2==1:[add(Mz,t_+o_,noise(.09,900,6500,45),.30,p_) for o_,p_ in((0,-.3),(.011,.3))]
            if v>=3:add(Mz,t_,noise(.05,6000,14000,75),.13 if kk%2 else .07,.3)
        elif v==5:   # malam: kotak musik pelan
            if kk%2==0:add(Mz,t_,piz(ch[int(bn)%3]+12,.9),.10,.3)
            for b0,m in ML[br%4]:
                if abs(b0-bn)<.01 and bn%1==0:q=tt(1.);add(Mz,t_,np.sin(6.283*hz(m)*q)*np.exp(-4*q)*np.minimum(1,q*400),.16,-.2)
        kk+=1
    d_=int(.027*SR);rv=np.zeros_like(Mz)
    for i in range(1,6):rv[d_*i*2:]+=Mz[:-d_*i*2][:,::-1]*.13*.6**i
    LG=(Mz+rv)[:n];LG=LG/np.sqrt((LG[abs(LG).max(1)>1e-4]**2).mean())*.105;tm=np.arange(len(LG))/SR;vol=np.interp(tm,[0,.02,TOT-.60,TOT-.50],[1,1,1,0])
    for h,h2 in DIAM:vol*=np.interp(tm,[h-.01,h+.03,h2-.02,h2+.02],[1,0,0,1])
    LG=LG*vol[:,None]
'''+_g[b:]
G("def audio():","def FC(a,w):\n    n=2**math.ceil(math.log2(len(a)+len(w)));o=(len(w)-1)//2;return np.fft.irfft(np.fft.rfft(a,n)*np.fft.rfft(w,n),n)[o:o+len(a)]\ndef audio():")
G("PR=[t for n,t in EV if n.startswith('priit')]","PR=[];GC=[t for n,t in EV if n in('jreng','jatuh')]+[t+.14*i for n,t in EV if n=='ketuk3' for i in(0,1,2)]")
G("    if sh=='D':sx+=3*math.sin(t*70);sy+=3*math.cos(t*61);z+=.012",'''    for q in GC:
        if 0<=t-q<.30:k=(1-(t-q)/.30)**2;sx+=10*k*math.sin((t-q)*95);sy+=8*k*math.cos((t-q)*80);z+=.02*k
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
G("HERE+'/font/Jakarta800.ttf'","'/home/user/animasi/parkir/font/Jakarta800.ttf'")
exec(compile(_g,'gabung.py','exec'))
